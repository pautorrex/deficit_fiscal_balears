"""Balanca fiscal de cada illa (Mallorca, Menorca, Eivissa i Formentera): serie temporal.

Execucio:  python3 scripts/balanca_illes.py
Escriu la base de dades data/processed/balanca_illes.sqlite (taules saldos, detall, indicadors, qualitat i
sensibilitat), les mateixes taules en CSV (data/processed/balanca_illes_<taula>.csv) i docs/data/balanca_illes.json
per a la web (amb copies de la base de dades i dels CSV de saldos i detall per descarregar). Metodologia i limitacions: BALANCA_ENTRE_ILLES.md.

Dues balances (no es poden sumar entre elles: vegeu la nota):

  govern       Govern de les Illes Balears (sector public administratiu consolidat: Administracio general, ATIB i
               IB-Salut) amb cada illa. Liquidacio del pressupost, 2014-2025. Ingressos i despeses no financers.
               Carrega-benefici (CB) i flux monetari (FM).
  estat        Administracio central (Estat, Seguretat Social i sistema de financament) amb cada illa: es reparteix
               entre les illes, partida per partida, el saldo de les Balears de l'estimacio propia d'aquesta web
               (scripts/ief_2021_2022.py), de manera que la suma reprodueix la xifra de les Balears. 2021-2022, CB.

Nota: la balanca amb l'Estat compta com a despesa de l'Estat a cada illa el financament que transfereix al Govern i
a les entitats locals, i el financament del Govern es el que despen la balanca govern.

Els consells i els ajuntaments compten a la balanca govern nomes per les transferencies que reben del Govern (a l'illa
de l'entitat). Els seus tributs i la seva despesa propia no hi entren, ni les transferencies que reben directament de
l'Estat: no son part de la relacio de cada illa amb el Govern. Les liquidacions de les entitats locals (CONPREL)
nomes s'usen per repartir entre illes, a la balanca estat, el que l'Estat transfereix als consells i ajuntaments.

Signe: saldo = despesa que rep l'illa - ingressos que hi paga (positiu: l'illa rep mes del que aporta).
"""
import csv
import itertools
import json
import shutil
import sqlite3
import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import RAW, ROOT, PROCESSED  # noqa: E402

D = RAW / "illes"
ILLES = ["MA", "ME", "EI", "FO"]
NOM = {"MA": "Mallorca", "ME": "Menorca", "EI": "Eivissa", "FO": "Formentera", "PIT": "Eivissa i Formentera"}
# En flux monetari, Eivissa i Formentera es presenten juntes: el que mes hi pesa (l'IVA i els altres impostos dels
# turistes) depen de la despesa turistica, que nomes es publica per a les Pitiuses juntes (EGATUR, Ibestat).
TERRITORIS = {"CB": ILLES, "FM": ["MA", "ME", "PIT"]}
ANYS_GOVERN = range(2014, 2026)
ANYS_ESTAT = (2021, 2022)
MUNI = {  # codi INE -> illa (la resta de municipis, i l'agrupacio dels petits, son de Mallorca)
    **{c: "ME" for c in ("07002", "07015", "07064", "07023", "07032", "07037", "07902", "07052")},
    **{c: "EI" for c in ("07026", "07046", "07050", "07048", "07054")},
    "07024": "FO"}
NOMS_ME = {"Alaior", "Castell, Es", "Ciutadella de Menorca", "Ferreries", "Maó", "Mercadal, Es", "Migjorn Gran, Es",
           "Sant Lluís"}
NOMS_EI = {"Eivissa", "Sant Antoni de Portmany", "Sant Joan de Labritja", "Sant Josep de sa Talaia",
           "Santa Eulària des Riu"}

# Part de l'activitat de Son Espases que atén residents de Menorca, Eivissa i Formentera (hospital de referència).
# Supòsit, a falta del CMBD per illa de residència del pacient (sensibilitat: 0, 3 i 10 %).
SON_ESPASES_ALTRES_ILLES = 0.06
# Part de l'ITP i AJD que paguen compradors no residents a les Illes (mateix supòsit que scripts/ief_2021_2022.py)
ITP_NORES = 0.25


def illa_codi(codi):
    return MUNI.get(codi, "MA")


def illa_nom(nom):
    return "ME" if nom in NOMS_ME else "EI" if nom in NOMS_EI else "FO" if nom == "Formentera" else "MA"


def q(ind):
    s = sum(ind[i] for i in ILLES)
    return {i: ind[i] / s for i in ILLES}


def zero():
    return {i: 0.0 for i in ILLES}


def mes_proper(any_, disponibles):
    """L'any disponible mes proper (a igual distancia, el mes recent)."""
    return min(disponibles, key=lambda a: (abs(a - any_), -a))


def files_xlsx(p):
    wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
    return list(wb.worksheets[0].iter_rows(values_only=True))


def codi(cel):
    return str(cel).split(".-")[0].strip()


# ------------------------------------------------------------------------------------------------------------------
# Indicadors per illa (cada font, l'any mes proper al calculat si no n'hi ha de l'any)
# ------------------------------------------------------------------------------------------------------------------
ANYS_AEAT = sorted(int(p.stem[-4:]) for p in D.glob("aeat_irpf_municipis_*.csv"))


@lru_cache(None)
def aeat(any_):
    out = defaultdict(lambda: defaultdict(float))
    for r in csv.DictReader(open(D / f"aeat_irpf_municipis_{any_}.csv", encoding="utf-8")):
        if r["codi"] == "07" and r["municipi"].endswith("(provincia)"):
            continue
        i = illa_codi(r["codi"])
        for k, v in r.items():
            if k not in ("codi", "municipi", "url") and "MEDIA" not in k and v != "":
                out[k][i] += float(v)
    return out


@lru_cache(None)
def adrh_series():
    def series(t):
        d = json.load(open(D / f"ine_adrh_{t}_municipis.json", encoding="utf-8"))
        out = defaultdict(dict)
        for s in d:
            mun, resta = s["Nombre"].split(". ", 1)
            for p in s["Data"]:
                if p["Valor"] is not None:
                    out[p["Anyo"]][(mun, resta.strip())] = p["Valor"]
        return out
    return series(30887), series(30888), series(30895)


@lru_cache(None)
def adrh(any_):
    """Renda (bruta i neta), fonts d'ingressos i estructura d'edat per illa (INE, Atles de renda de les llars)."""
    R, F, P = (s[any_] for s in adrh_series())
    munis = {m for m, k in P if k == "Población. Dato base."}
    assert len(munis) == 67, (any_, len(munis))
    out = defaultdict(lambda: defaultdict(float))
    for m in sorted(munis):  # ordre fix: la suma de decimals no depèn de l'ordre del conjunt
        i = illa_nom(m)
        pob = P[(m, "Población. Dato base.")]
        rb = R[(m, "Dato base. Renta bruta media por persona.")] * pob
        rn = R[(m, "Dato base. Renta neta media por persona.")] * pob
        pct = {k: F.get((m, f"Porcentaje. Fuente de ingreso: {k}."), 0.0) / 100 for k in
               ("salario", "pensiones", "prestaciones por desempleo", "otras prestaciones")}
        out["renda_neta"][i] += rn
        out["salaris"][i] += rb * pct["salario"]
        out["pensions"][i] += rb * pct["pensiones"]
        out["atur"][i] += rb * pct["prestaciones por desempleo"]
        out["altres_prestacions"][i] += rb * pct["otras prestaciones"]
        out["pob65"][i] += pob * P[(m, "Porcentaje de población de 65 y más años. Dato base.")] / 100
        out["menors"][i] += pob * P[(m, "Porcentaje de población menor de 18 años. Dato base.")] / 100
    return out


@lru_cache(None)
def padro_series():
    """{any: {illa: habitants a 1 de gener}} (INE, padro municipal)."""
    out = defaultdict(lambda: defaultdict(float))
    for s in json.load(open(D / "ine_padro_2860_municipis.json", encoding="utf-8")):
        mun, sexe = s["Nombre"].split(". ")[:2]
        if sexe != "Total" or mun == "Balears, Illes":
            continue
        for p in s["Data"]:
            out[p["Anyo"]][illa_nom(mun)] += p["Valor"]
    return out


def padro(any_):
    """Poblacio mitjana de l'any: mitjana del padro a 1 de gener de l'any i del seguent."""
    P = padro_series()
    anys = [a for a in (any_, any_ + 1) if a in P]
    assert anys, any_
    return {i: sum(P[a][i] for a in anys) / len(anys) for i in ILLES}


@lru_cache(None)
def ibestat(fitxer):
    d = json.load(open(D / fitxer, encoding="utf-8"))
    dims = d["data"]["dimensions"]["dimension"]
    codes = [[r["code"] for r in x["representations"]["representation"]] for x in dims]
    noms = [x["dimensionId"] for x in dims]
    obs = d["data"]["observations"].split(" | ")
    out = []
    for k, v in zip(itertools.product(*codes), obs):
        if v.strip() not in ("", "."):
            out.append((dict(zip(noms, k)), float(v)))
    return out


@lru_cache(None)
def egatur_destinacio():
    """{any: {territori: M EUR}}: despesa dels turistes no residents a les Balears (EGATUR, Ibestat) sense la de
    transport fora del paquet turistic (sobretot els vols per arribar-hi), que no es consum fet a les illes."""
    T = ibestat_any("ibestat_egatur_partides_illes.json", {"LUGAR_RESIDENCIA": "5000_XIB", "MEDIDAS": "GASTO_TURISTICO",
                                                           "PARTIDA_GASTO_TURISTICO": "GASTO_TURISTICO_TOTAL"})
    R = ibestat_any("ibestat_egatur_partides_illes.json", {"LUGAR_RESIDENCIA": "5000_XIB", "MEDIDAS": "GASTO_TURISTICO",
                                                           "PARTIDA_GASTO_TURISTICO": "GASTO_TURISTICO_TRANSPORTE"})
    return {a: {t: v - R[a][t] for t, v in d.items()} for a, d in T.items() if a in R and len(d) == 4}


def ibestat_any(fitxer, filtre):
    """{any: {territori: valor}} de les observacions anuals que compleixen el filtre."""
    out = defaultdict(dict)
    for kk, v in ibestat(fitxer):
        t = kk["TIME_PERIOD"]
        if len(t) == 4 and all(kk.get(a) == b for a, b in filtre.items()):
            out[int(t)][kk["TERRITORIO"]] = v
    return out


@lru_cache(None)
def alumnat_series():
    """{(curs, titularitat): {territori: alumnes}} de regim general (Ibestat). El curs t es el que acaba l'any t."""
    out = defaultdict(dict)
    for kk, v in ibestat("ibestat_alumnat_illes.json"):
        if kk["SEXO"] == "_T" and kk["ENSENIANZAS_NO_UNIVERSITARIAS"] == "REGIMEN_GENERAL":
            out[(int(kk["TIME_PERIOD"]), kk["TITULARIDAD_CENTRO_ENSENIANZA"])][kk["TERRITORIO"]] = v
    return out


def alumnat(any_, menors):
    """Alumnes de centres publics i concertats de cada illa. L'Ibestat dona les illes des del curs 2020-2021 (Eivissa i
    Formentera juntes): els anys anteriors, l'estructura per illa del primer curs que en te; les Pitiuses es
    reparteixen amb la poblacio menor de 18 anys."""
    S = alumnat_series()
    out = {}
    for k, t in (("alumnes_public", "PUBLICO"), ("alumnes_concertat", "CONCERTADO")):
        cursos = [c for (c, tt), d in S.items() if tt == t and "ES532" in d]
        d = S[(mes_proper(any_, cursos), t)]
        pe = menors["EI"] / (menors["EI"] + menors["FO"])
        out[k] = {"MA": d["ES532"], "ME": d["ES533"], "EI": d["ES531"] * pe, "FO": d["ES531"] * (1 - pe)}
    return out


def consum_llars_ib(any_, renda_neta_ib):
    """Consum final de les llars residents a les Balears (M EUR): indicador de l'IEF (2021 i 2022); els altres
    anys, el de l'any de l'IEF mes proper, escalat amb la renda neta de les llars (ADRH)."""
    import ief_2021_2022 as ief
    a = mes_proper(any_, (2021, 2022))
    C = ief.criteris(RAW / "ief_2021_2022" / f"{a}_bd_criterios.xlsx")
    c = ief.crit(C, "Gasto en consumo final de los hogares", "Consumo final de los hogares")["IB"] / 1000
    return c if a == any_ else c * renda_neta_ib(any_) / renda_neta_ib(a)


def renda_neta_ib(any_):
    """Renda neta de les llars de les Balears (ADRH, M EUR). Els anys sense ADRH, la de l'any mes proper escalada amb
    la renda bruta declarada a l'IRPF (AEAT)."""
    anys = sorted(adrh_series()[2])
    a = mes_proper(any_, anys)
    rn = sum(adrh(a)["renda_neta"].values()) / 1e6
    if a == any_:
        return rn
    rb = lambda x: sum(aeat(mes_proper(x, ANYS_AEAT))["RENTA BRUTA"].values())  # noqa: E731
    return rn * rb(any_) / rb(a)


ANYS_ELEC = sorted(int(p.stem[-4:]) for p in (D / "energia").glob("caib_electricitat_*.xlsx"))


@lru_cache(None)
def electricitat(any_):
    """Consum final d'electricitat de cada illa, MWh (Govern, estadistiques energetiques: REE i distribuidores)."""
    ws = openpyxl.load_workbook(D / "energia" / f"caib_electricitat_{any_}.xlsx", read_only=True, data_only=True)["Hoja1"]
    for r in ws.iter_rows(values_only=True):
        v = [x for x in r if x is not None]
        if v and v[0] == "Consum final":
            # columnes MWh i tep alternades: Mallorca, Menorca, Eivissa, Formentera, total
            mwh = dict(zip(ILLES, v[1:9:2]))
            assert abs(sum(mwh.values()) - v[9]) < 1, (any_, v)
            return mwh
    raise ValueError(f"sense consum final d'electricitat el {any_}")


@lru_cache(None)
def indicadors(any_):
    a_aeat = mes_proper(any_, ANYS_AEAT)
    a_adrh = mes_proper(any_, sorted(adrh_series()[2]))
    iph = ibestat_any("ibestat_iph_illes.json", {"MEDIDAS": "IPH_MEDIA"})
    a_iph = mes_proper(any_, list(iph))
    eg = egatur_destinacio()
    a_eg = mes_proper(any_, [a for a in eg if a >= 2016])  # el 2015 nomes hi ha l'ultim trimestre
    A, R = aeat(a_aeat), adrh(a_adrh)
    I = {"pob": padro(any_), "irpf": dict(A["CUOTA RESULTANTE DE LA AUTOLIQUIDACIÓN"]),
         "renda_bruta": dict(A["RENTA BRUTA"]),
         "capital": {i: A["RENTAS DEL CAPITAL MOBILIARIO"][i] + A["RENTAS DE BIENES INMUEBLES NO AFECTOS A ACTIV. ECONÓMICAS"][i]
                     + A["GANANCIAS PATRIMONIALES NETAS"][i] for i in ILLES},
         "activitats": dict(A["RENTAS DE ACTIVIDADES ECONÓMICAS"])}
    for k in ("renda_neta", "salaris", "pensions", "atur", "altres_prestacions", "pob65", "menors"):
        I[k] = dict(R[k])
    I["electricitat"] = electricitat(mes_proper(any_, ANYS_ELEC))
    for k, v in alumnat(any_, I["menors"]).items():
        I[k] = v
    p = iph[a_iph]
    # Fins al 2015 l'IPH de les Pitiüses no se separa: es reparteix amb la proporció del primer any que ho fa
    s = iph[mes_proper(a_iph, [a for a in iph if "ES531_072" in iph[a]])]
    fe = s["ES531_072"] / (s["ES531_072"] + s["ES531_071"])
    pe, pf = (p["ES531_072"], p["ES531_071"]) if "ES531_072" in p else (p["ES531"] * fe, p["ES531"] * (1 - fe))
    I["iph"] = {"MA": p["ES532"], "ME": p["ES533"], "EI": pe, "FO": pf}
    # Despesa turística: la de les Pitiüses es reparteix segons la població present per sobre de la resident
    exc = {i: max(I["iph"][i] - I["pob"][i], 0.0) for i in ILLES}
    e = dict(eg[a_eg])
    if a_eg != any_:
        # Sense EGATUR de l'any (abans del 2016): la despesa del 2016 escalada amb la presencia de turistes (IPH menys
        # padro) de cada territori. Entre el 2014 i el 2016 els preus de consum quasi no varien.
        P = padro_series()
        def presencia(a, t):
            pob = {"ES53": sum(P[a].values()), "ES531": P[a]["EI"] + P[a]["FO"], "ES532": P[a]["MA"],
                   "ES533": P[a]["ME"]}[t]
            return iph[a][t] - pob
        e = {t: v * presencia(any_, t) / presencia(a_eg, t) for t, v in e.items()}
    I["turistes"] = {"MA": e["ES532"], "ME": e["ES533"], "EI": e["ES531"] * exc["EI"] / (exc["EI"] + exc["FO"]),
                     "FO": e["ES531"] * exc["FO"] / (exc["EI"] + exc["FO"])}
    qn, qk, qs = q(I["renda_neta"]), q({i: I["capital"][i] + I["activitats"][i] for i in ILLES}), q(I["salaris"])
    I["societats"] = {i: (qn[i] + qk[i] + qs[i]) / 3 for i in ILLES}
    I["mallorca"] = {"MA": 1.0, "ME": 0.0, "EI": 0.0, "FO": 0.0}
    # Pes dels turistes en el consum fet a les Balears (IVA i especials)
    c = consum_llars_ib(any_, renda_neta_ib)
    theta = e["ES53"] / (e["ES53"] + c)
    anys_font = {"aeat": a_aeat, "adrh": a_adrh, "iph": a_iph, "egatur": a_eg, "electricitat": mes_proper(any_, ANYS_ELEC)}
    return I, theta, anys_font


# ------------------------------------------------------------------------------------------------------------------
# Liquidacio de la CAIB
# ------------------------------------------------------------------------------------------------------------------
def caib_eco(any_, nom):
    """{codi economic: {columna: M EUR}} de ingressos_eco o despeses_eco (columnes Consolidat, AGIB, ATIB, SSIB)."""
    R = files_xlsx(D / "caib" / f"{any_}_{nom}.xlsx")
    hi = next(i for i, r in enumerate(R) if "Consolidat" in r)
    cols = {str(c).strip(): j for j, c in enumerate(R[hi]) if c}
    out = {}
    for r in R[hi + 1:]:
        if r[0] and ".-" in str(r[0]):
            out.setdefault(codi(r[0]), {k: (r[j] or 0) / 1e6 for k, j in cols.items() if k in
                                        ("Consolidat", "AGIB", "ATIB", "SSIB")})
    return out


def cap17(E, col):
    return sum(E.get(c, {}).get(col, 0.0) for c in "1234567")


TERR = {"10": "MA", "11": "MA", "20": "ME", "30": "EI", "31": "EI", "40": "FO"}


@lru_cache(None)
def partides(any_):
    """Partides de despesa no financera de l'Administracio general: llista de dicts."""
    R = files_xlsx(D / "caib" / f"{any_}_partides_agib.xlsx")
    hi = next(i for i, r in enumerate(R) if r[0] and str(r[0]).strip() in
              ("Codi partida pressupostària", "Partida pressupostària"))
    h = [str(c).strip() if c else "" for c in R[hi]]
    io, ip, ic, ia, ie = (h.index(x) for x in ("Crèdit ordenat", "Prg.", "Cpt.", "Art.", "Sbc."))
    out = []
    for r in R[hi + 1:]:
        if not r[0] or not str(r[0]).startswith(f"{any_}/") or not r[io]:
            continue
        cap = codi(r[ic])
        if cap not in "1234567":
            continue
        sbc = str(r[ie])
        out.append(dict(prog=codi(r[ip])[:4], nomprog=str(r[ip]), terr=str(r[0]).split("/")[6], sbc=codi(sbc),
                        valor=r[io] / 1e6, art=codi(r[ia]),
                        # transferencies internes: a l'IB-Salut (articles 42 i 72) i a l'ATIB
                        intern=codi(r[ia]) in ("42", "72") or "Agència Tributària" in sbc))
    return out


@lru_cache(None)
def estructura_territorial(any_):
    """{(programa, subconcepte): {codi territorial: M EUR}} d'un any amb codis d'illa."""
    out = defaultdict(lambda: defaultdict(float))
    for p in partides(any_):
        out[(p["prog"], p["sbc"])][p["terr"]] += p["valor"]
    return out


def anys_amb_codi():
    return [a for a in ANYS_GOVERN if any(p["terr"] != "00" for p in partides(a))]


def criteri_programa(prog, nom):
    """Indicador (CB, FM) per a la part no territorialitzada d'un programa de l'Administracio general."""
    direccio = "Direcció i serveis generals" in nom or "Serveis generals" in nom
    g = prog[0]
    if prog.startswith("011"):
        return "pob", "pob"
    if g in "12" and prog != "223A":
        return "pob", "mallorca"  # administracio general, alta direccio, seguretat: be public de la comunitat
    if direccio:
        return "pob", "mallorca"
    if prog == "313D":
        return "pob65", "pob65"  # dependencia
    if prog.startswith("322"):
        return "atur", "atur"  # ocupacio
    if prog == "421F":
        return "pob", "mallorca"  # universitat: residents (CB) / campus de Palma (FM)
    if prog in ("421I", "421C", "421B", "421H"):
        return "menors", "mallorca"  # administracio educativa
    if prog in ("422A", "423B", "421K", "421L"):
        return "alumnes_public", "alumnes_public"  # centres publics i els seus serveis (menjador, transport...)
    if prog == "422B":
        return "alumnes_concertat", "alumnes_concertat"  # concerts educatius
    if prog.startswith("42"):
        return "menors", "menors"
    if prog in ("521C", "521D"):
        return "mallorca", "mallorca"  # tren (SFM) i autobusos (TIB)
    if prog.startswith("56"):
        return "iph", "iph"  # aigua
    return "pob", "pob"


def grup_programa(prog):
    return ("Educació" if prog.startswith("42") else "Serveis socials i ocupació" if prog[0] == "3" else
            "Transport, aigua, medi ambient i territori" if prog[0] == "5" else
            "Administració general, seguretat i deute" if prog[0] in "0129" else
            "Foment de sectors productius" if prog[0] == "7" else
            "Habitatge, cultura, esports i altres")


GERENCIA = {"601": "SE", "60D": "SE", "60A": "MA", "604": "MA", "60G": "MA", "606": "MA", "60L": "MA", "607": "MA",
            "60N": "MA", "608": "MA", "60I": "MA", "602": "ME", "60M": "ME", "603": "PIT", "60E": "PIT",
            "605": "FO", "60F": "FO"}  # la resta (600, 60B, 60C, 609, 60U): serveis centrals, central de compres, 061


@lru_cache(None)
def partides_ssib(any_):
    """Partides de despesa no financera de l'IB-Salut: llista de (gerencia, codi territorial, subconcepte, M EUR)."""
    R = files_xlsx(D / "caib" / f"{any_}_partides_ssib.xlsx")
    hi = next(i for i, r in enumerate(R) if r[0] and str(r[0]).strip() in
              ("Codi partida pressupostària", "Partida pressupostària"))
    h = [str(c).strip() if c else "" for c in R[hi]]
    io, ig, ic, ie = (h.index(x) for x in ("Crèdit ordenat", "Cgs.", "Cpt.", "Sbc."))
    return [(GERENCIA.get(codi(r[ig]), "central"), str(r[0]).split("/")[6], codi(r[ie]), r[io] / 1e6)
            for r in R[hi + 1:] if r[0] and str(r[0]).startswith(f"{any_}/") and r[io] and codi(r[ic]) in "1234567"]


def ibsalut(any_):
    """{gerencia: M EUR} de l'IB-Salut (capitols 1 a 7). Les partides dels serveis centrals (i la central de compres i
    el 061) amb codi d'illa van a l'illa ("central_<illa>"): son inversions en centres concrets. La resta dels serveis
    centrals queda a "central". El 2024 i el 2025 no es publica el codi d'illa: com que les partides amb codi son
    inversions d'un any, no s'imputa l'estructura d'un altre any i tot queda a "central"."""
    G = defaultdict(float)
    for g, t, _, v in partides_ssib(any_):
        G[g if g != "central" else "central_" + TERR[t] if t in TERR else "central"] += v
    return G


def govern(any_, I, theta, son_espases=SON_ESPASES_ALTRES_ILLES):
    """Files {concepte, tipus, criteri, CB, FM, eell} del Govern amb cada illa. eell: transferencies a entitats
    locals (s'eliminen en consolidar amb els consells i els ajuntaments)."""
    files = []

    def rep(total, ind):
        qq = q(I[ind])
        return {i: total * qq[i] for i in ILLES}

    def mix(*parts):
        return {i: sum(p[i] for p in parts) for i in ILLES}

    def afegeix(concepte, tipus, criteri, cb, fm=None, eell=False):
        files.append(dict(concepte=concepte, tipus=tipus, criteri=criteri, CB=cb, FM=fm if fm is not None else cb,
                          eell=eell))

    # ---------------------------------------------------------------- ingressos (drets reconeguts, consolidat)
    E = {k: v["Consolidat"] for k, v in caib_eco(any_, "ingressos_eco").items()}
    g = lambda *k: sum(E.get(x, 0.0) for x in k)  # noqa: E731
    tot = g(*"1234567")
    its = g("281")
    afegeix("IRPF (tram autonòmic)", "ingrés", "Quota de l'IRPF per municipi (AEAT)", rep(g("10"), "irpf"))
    afegeix("Successions, patrimoni i dipòsits", "ingrés", "Rendes del capital (AEAT)", rep(g("11"), "capital"))
    itp = g("20")
    afegeix("ITP i AJD", "ingrés", f"{1 - ITP_NORES:.0%} renda bruta; {ITP_NORES:.0%} (no residents) per població (CB) "
            "o despesa turística (FM)",
            mix(rep(itp * (1 - ITP_NORES), "renda_bruta"), rep(itp * ITP_NORES, "pob")),
            mix(rep(itp * (1 - ITP_NORES), "renda_bruta"), rep(itp * ITP_NORES, "turistes")))
    ic = g("21", "22")
    afegeix("IVA i impostos especials", "ingrés", f"Residents: renda neta; turistes ({theta:.0%}): població (CB) o "
            "despesa turística (FM)",
            mix(rep(ic * (1 - theta), "renda_neta"), rep(ic * theta, "pob")),
            mix(rep(ic * (1 - theta), "renda_neta"), rep(ic * theta, "turistes")))
    afegeix("Impost de turisme sostenible", "ingrés", "Població (CB) o despesa turística (FM)", rep(its, "pob"),
            rep(its, "turistes"))
    afegeix("Cànon de sanejament i altres imposts indirectes propis", "ingrés", "Població present (IPH)",
            rep(g("28") - its, "iph"))
    afegeix("Altres tributs, taxes i ingressos", "ingrés", "Població",
            rep(g("1", "2", "3", "5", "6") - g("10", "11", "20", "21", "22", "28"), "pob"))
    afegeix("Transferències de l'Estat, de la UE i altres (fons del sistema inclosos)", "ingrés",
            "Recursos externs: per població", rep(g("4", "7") - g("46", "76"), "pob"))
    afegeix("Transferències dels consells i ajuntaments", "ingrés", "Població",
            rep(g("46", "76"), "pob"), eell=True)
    assert abs(sum(sum(f["CB"].values()) for f in files) - tot) < 0.01

    # ---------------------------------------------------------------- despeses (obligacions reconegudes)
    Dsp = caib_eco(any_, "despeses_eco")
    cons, atib, ssib = cap17(Dsp, "Consolidat"), cap17(Dsp, "ATIB"), cap17(Dsp, "SSIB")
    agib_ext = cons - atib - ssib  # Administracio general sense les transferencies internes
    P = [p for p in partides(any_) if not p["intern"]]
    esc_agib = agib_ext / sum(p["valor"] for p in P)
    # Codi d'illa: el de la partida; si l'any no en publica (2024 i 2025), l'estructura del darrer any que en te
    ref = None if any(p["terr"] != "00" for p in P) else max(a for a in anys_amb_codi() if a < any_)
    # Imputacio: el repartiment per illa de l'any de referencia s'aplica com a molt a l'import que la cel·la
    # (programa i subconcepte) tenia aquell any; si la cel·la ha crescut, l'excés va per l'indicador del programa
    # (una partida de 0,04 M EUR per a un consell no pot repartir 4,7 M EUR de projectes nous per a tots els consells).
    cella = defaultdict(float)
    for p in P:
        cella[(p["prog"], p["sbc"])] += p["valor"]
    grups = defaultdict(lambda: [zero(), zero()])
    terr_tot = 0.0
    for p in P:
        v = p["valor"] * esc_agib
        directe = zero()
        if ref is None:
            if p["terr"] in TERR:
                directe[TERR[p["terr"]]] = v
        else:
            s = estructura_territorial(ref).get((p["prog"], p["sbc"]))
            if s:
                tt = sum(s.values())
                f = min(1.0, tt / cella[(p["prog"], p["sbc"])]) if tt > 0 else 0.0
                for t, x in s.items():
                    if t in TERR:
                        directe[TERR[t]] += v * f * x / tt
        resta = v - sum(directe.values())
        cb_ind, fm_ind = criteri_programa(p["prog"], p["nomprog"])
        # Serveis centrals (alta direccio, administracio general, UIB, administracio educativa...): el codi d'illa diu
        # on es fa la despesa (FM), pero en carrega-benefici en treuen profit tots els residents
        central = fm_ind == "mallorca" and cb_ind != "mallorca"
        if not central:
            terr_tot += sum(directe.values())
        eell = p["art"] in ("46", "76")
        clau = "Transferències als consells i ajuntaments" if eell else grup_programa(p["prog"])
        for k, ind in ((0, cb_ind), (1, fm_ind)):
            if k == 0 and central:
                d, r = zero(), rep(v, ind)
            else:
                d, r = directe, rep(resta, ind)
            for i in ILLES:
                grups[clau][k][i] += d[i] + r[i]
    for clau, (cb, fm) in grups.items():
        afegeix(clau, "despesa", "Partides amb codi d'illa; la resta, indicador segons el programa", cb, fm,
                eell=clau.startswith("Transferències als consells"))
    afegeix("Agència Tributària de les Illes Balears", "despesa", "Població (CB); Mallorca (FM)", rep(atib, "pob"),
            rep(atib, "mallorca"))
    # IB-Salut per gerencies (partides dels capitols 1 a 7: sumen la despesa no financera del Servei de Salut)
    G = ibsalut(any_)
    esc = ssib / sum(G.values())
    assert abs(esc - 1) < 1e-6, (any_, esc)
    pe = I["pob"]["EI"] / (I["pob"]["EI"] + I["pob"]["FO"])
    qp = q(I["pob"])
    altres = q({i: I["pob"][i] if i != "MA" else 0.0 for i in ILLES})
    base = {"MA": G["MA"], "ME": G["ME"], "EI": G["PIT"] * pe, "FO": G["PIT"] * (1 - pe) + G["FO"]}
    base = {i: base[i] + G["central_" + i] for i in ILLES}
    cb = {i: base[i] + G["central"] * qp[i] for i in ILLES}
    fm = dict(cb)
    cb["MA"] += G["SE"] * (1 - son_espases)
    for i in ("ME", "EI", "FO"):
        cb[i] += G["SE"] * son_espases * altres[i]
    fm["MA"] += G["SE"]
    afegeix("Sanitat (IB-Salut)", "despesa", f"Gerències de cada illa; Son Espases: Mallorca (FM) o un "
            f"{son_espases:.0%} a les altres illes (CB); serveis centrals i 061: les partides amb codi d'illa, a "
            "l'illa, i la resta per població",
            {i: cb[i] * esc for i in ILLES}, {i: fm[i] * esc for i in ILLES})
    td = sum(sum(f["CB"].values()) for f in files if f["tipus"] == "despesa")
    assert abs(td - cons) < 0.5, (any_, td, cons)
    qual = dict(ingressos_no_fin=tot, despeses_no_fin=cons, theta_turistes=theta,
                escala_partides_agib=esc_agib, escala_ibsalut=esc,
                despesa_amb_dada_illa=(terr_tot + sum(G.values()) - G["central"]) / cons,
                codi_illa_imputat_any=ref or 0)
    return files, qual


# ------------------------------------------------------------------------------------------------------------------
# Entitats locals (CONPREL)
# ------------------------------------------------------------------------------------------------------------------
ANYS_EELL = sorted(int(p.name[:4]) for p in (D / "conprel").glob("*_economica_cons.csv"))


def illa_entitat(cod, nom):
    tip = cod[5:7]
    n = nom.lower()
    if tip in ("AA", "AE"):
        return illa_codi(cod[:5])
    if "formentera" in n:
        return "FO"
    if "ibiza" in n or "eivissa" in n:
        return "EI"
    if "menorca" in n:
        return "ME"
    return "MA"


@lru_cache(None)
def conprel(any_):
    """{codi entitat: (illa, nom, {(I|G, codi economic): M EUR})} de les entitats principals amb dades."""
    inv = {r["id"]: r for r in csv.DictReader(open(D / "conprel" / f"{any_}_inventari.csv", encoding="utf-8"))
           if r["id"] == r["idente"]}
    eco = defaultdict(dict)
    for r in csv.DictReader(open(D / "conprel" / f"{any_}_economica_cons.csv", encoding="utf-8")):
        eco[r["id"]][(r["tipreig"], r["cdcta"])] = float(r["importer"] or 0) / 1e6
    out = {}
    for id_, r in inv.items():
        e = eco.get(id_, {})
        if sum(v for (t, c), v in e.items() if t == "G" and len(c) == 1) > 0:
            out[r["codbdgel"]] = (illa_entitat(r["codbdgel"], r["nombreppal"]), r["nombreppal"], e)
    return out


INTERN_I = ("40", "41", "45", "46", "70", "71", "75", "76")  # de la propia entitat, de la CA i d'altres ens locals
EXTERN_I = ("42", "43", "49", "72", "73", "79")  # de l'Estat, de la Seguretat Social i de l'exterior (UE)
# Despesa que no es de l'illa: transferencies dins l'entitat, al Govern (el Govern ja compta el que en fa), a l'Estat,
# a la Seguretat Social i a l'exterior. Les transferencies a altres entitats locals (46 i 76) es compten com a despesa
# del pagador i es resta el que declaren haver rebut les entitats receptores (com amb les del Govern).
INTERN_G = ("40", "41", "42", "43", "45", "49", "70", "71", "72", "73", "75", "79")


def eell(any_):
    """Entitats locals per illa: ingressos propis, transferencies externes, transferencies de l'Estat, transferencies
    rebudes de la CAIB i despesa no financera consolidada. Els ajuntaments i els consells sense dades de l'any
    s'imputen amb les de l'any mes proper que en tengui, escalades amb el creixement de la despesa de les entitats que
    en tenen tots dos anys."""
    totes = {}
    for a in ANYS_EELL:
        for c, (i, n, _) in conprel(a).items():
            totes.setdefault(c, (i, n))
    dades = conprel(any_)
    out = defaultdict(zero)
    imputades = []

    def g17(e):
        return sum(v for (t, c), v in e.items() if t == "G" and c in tuple("1234567"))

    for c, (illa, nom) in totes.items():
        if c in dades:
            e, f = dades[c][2], 1.0
        elif c[5:7] == "MM":
            # Les mancomunitats sense dades no s'imputen: es financen amb aportacions dels ajuntaments, que ja es
            # compten com a despesa del municipi que les paga (articles 46 i 76)
            continue
        else:
            ref = mes_proper(any_, [a for a in ANYS_EELL if c in conprel(a)])
            comuns = sorted(set(conprel(ref)) & set(dades))
            f = sum(g17(dades[k][2]) for k in comuns) / sum(g17(conprel(ref)[k][2]) for k in comuns)
            e = conprel(ref)[c][2]
            imputades.append(f"{nom} ({ref})")
            out["despesa_imputada"][illa] += f * g17(e)
        v = lambda t, *k: f * sum(e.get((t, x), 0.0) for x in k)  # noqa: E731
        ing = v("I", *"1234567")
        ext, intern = v("I", *EXTERN_I), v("I", *INTERN_I)
        tipus = "consells" if c[5:7] == "DD" else "ajuntaments"
        out[f"ingressos_propis_{tipus}"][illa] += ing - ext - intern
        out["transferencies_externes"][illa] += ext
        out["transferencies_estat"][illa] += v("I", "42", "72")
        out["transferencies_caib"][illa] += v("I", "45", "75")
        out["transferencies_eell_rebudes"][illa] += v("I", "46", "76")
        out["transferencies_eell_fetes"][illa] += v("G", "46", "76")
        out[f"despesa_{tipus}"][illa] += v("G", *"1234567") - v("G", *INTERN_G)
        out["despesa_total"][illa] += v("G", *"1234567")
    return out, imputades


# ------------------------------------------------------------------------------------------------------------------
# Balances
# ------------------------------------------------------------------------------------------------------------------
def ajunta_pitiuses(s):
    """Saldos {illa: {...}} amb Eivissa i Formentera sumades a "PIT" (els imports i les poblacions se sumen; els saldos
    per habitant es recalculen)."""
    out = {i: s[i] for i in ("MA", "ME")}
    p = {k: s["EI"][k] + s["FO"][k] for k in s["EI"] if not k.startswith("per_habitant")}
    p["per_habitant"] = 1e6 * p["saldo_neutralitzat"] / p["poblacio"]
    p["per_habitant_iph"] = 1e6 * p["saldo_neutralitzat"] / p["poblacio_iph"]
    out["PIT"] = p
    return out


def saldos(files, I, enf):
    pob = I["pob"]
    ing = {i: sum(f[enf][i] for f in files if f["tipus"] == "ingrés") for i in ILLES}
    desp = {i: sum(f[enf][i] for f in files if f["tipus"] == "despesa") for i in ILLES}
    sup = sum(ing.values()) - sum(desp.values())
    out = {}
    for i in ILLES:
        neut = sup * q(pob)[i]
        sn = desp[i] - ing[i] + neut
        out[i] = dict(poblacio=pob[i], poblacio_iph=I["iph"][i], ingressos=ing[i], despeses=desp[i],
                      saldo=desp[i] - ing[i], neutralitzacio=neut, saldo_neutralitzat=sn,
                      per_habitant=1e6 * sn / pob[i], per_habitant_iph=1e6 * sn / I["iph"][i])
    return out


# Fulls de les dades de base de l'IEF (els noms canvien d'un any a l'altre: el 2021, "Tributos ced. o comp."; el 2022,
# "Impuestos ced y comp"). Un full que no sigui aqui atura el calcul, perque no se'n reparteixi cap partida per poblacio
# per error.
FULLS_IEF = ("impuestos ced", "tributos ced", "otros ingresos", "ingresos ooaa", "seguridad social", "mutuas",
             "financiación ccaa", "financiacion ccaa", "financiación eell", "financiacion eell", "fondos europeos",
             "gastos age", "gastos ooaa", "inv")


def criteri_estat(c):
    e, f, k = c["etiqueta"].lower(), c["full"].lower(), (c["criteri"] or "").lower()
    assert f.startswith(FULLS_IEF), f"full de l'IEF desconegut: {c['full']}"
    if c["tipus"] == "ingres":
        if f.startswith(("impuestos ced", "tributos ced")):
            if e.startswith("irpf"):
                return "irpf"
            if e.startswith("itp"):
                return "renda_bruta"
            if e.startswith(("isd", "impuesto sobre el patrimonio", "impuestos sobre dep")):
                return "capital"
            if e.startswith(("tributos sobre el juego", "iedmt", "tasas")):
                return "pob"
            return "renda_neta"  # IVA i especials: consum dels residents
        if "sociedades" in e:
            return "societats"
        if "consum" in k or "primes" in k:
            return "renda_neta"
        if "excedent" in k:
            return "capital"
        if f.startswith(("seguridad", "mutuas")):
            if "autónomos" in e or "autonomos" in e:
                return "activitats"
            if "tasas" in e:
                return "pob"
            return "salaris"
        if "cotitzacions" in k:
            return "salaris"
        return "pob"
    if f.startswith(("financiación ccaa", "financiacion ccaa")):
        return "govern"
    if f.startswith(("financiación eell", "financiacion eell")):
        return "eell_estat"
    # Sense dades publicades de la despesa executada a cada illa: no es reparteixen (vegeu NO_REPARTIT)
    if f.startswith("fondos europeos"):
        return "no_repartit"
    if e.startswith("enaire"):
        return "no_repartit"  # inversio d'ENAIRE i Aena als aeroports i a la navegacio aeria
    if c["etiqueta"].startswith(("453B", "453C")):
        return "no_repartit"  # carreteres (conveni de l'Estat amb la CAIB)
    if e.startswith("puertos del estado"):
        return "ports"  # inversio de l'Autoritat Portuaria de Balears, port per port (la generica, en proporcio)
    if f.startswith("seguridad social"):
        if any(x in e for x in ("jubila", "viudedad", "invalidez", "orfandad", "favor de familiares")):
            return "pensions"
        if e.startswith("otras transferencias corrientes"):
            # complements a minims, ingres minim vital, proteccio familiar i altres prestacions socials
            return "altres_prestacions"
        if any(x in e for x in ("incapacidad", "maternidad")):
            return "salaris"
        return "pob"
    if f.startswith("mutuas"):
        return "salaris"
    if c["etiqueta"].startswith(("251M", "241A")) or "251m" in k:
        return "atur"
    if c["etiqueta"].startswith(("211N", "211O", "219N")):
        return "pob65"
    if c["etiqueta"].startswith("425A"):
        return "electricitat"  # compensacio del sobrecost dels sistemes electrics no peninsulars
    if "interessos del deute" in k:
        return "deute"
    return "pob"


NOM_IND = {"govern": "com la despesa del Govern a cada illa", "eell_estat": "transferències de l'Estat a cada consell "
           "i ajuntament (CONPREL)", "deute": "com la resta de la despesa", "pob": "població",
           "iph": "població present (IPH)", "irpf": "quota de l'IRPF", "renda_bruta": "renda bruta declarada",
           "renda_neta": "renda neta de les llars", "capital": "rendes del capital", "activitats": "rendes d'activitats",
           "salaris": "salaris", "pensions": "pensions", "atur": "prestacions d'atur", "altres_prestacions": "altres prestacions socials (ingrés mínim vital, "
           "complements a mínims, protecció familiar)", "electricitat": "consum d'electricitat",
           "ports": "inversió de l'Autoritat Portuària a cada port", "pob65": "població de 65 anys o més",
           "societats": "consum, rendes del capital i d'activitats i salaris"}


@lru_cache(None)
def deflactor():
    """(base, {any: P_base / P_any}): factor per passar d'euros corrents a euros constants del darrer any amb dades,
    amb el deflactor del PIB d'Espanya (INE, Comptabilitat Regional: PIB a preus corrents, taula 82284, i taxa de
    variacio en volum, taula 82286). El mateix metode que l'article (scripts/build_dataset.py), amb una altra base."""
    def serie(t, filtre):
        d = json.load(open(RAW / "ine" / f"tabla_{t}.json", encoding="utf-8"))
        s = next(s for s in d if s["Nombre"].startswith("Total Nacional") and filtre in s["Nombre"])
        return {int(x["Anyo"]): x["Valor"] for x in s["Data"] if x["Valor"] is not None}
    pib, vol = serie(82284, "Dato base. Producto interior bruto"), serie(82286, "Tasa de Variación Interanual")
    real = {min(pib): 1.0}
    for y in range(min(pib) + 1, max(pib) + 1):
        real[y] = real[y - 1] * (1 + vol[y] / 100)
    p = {y: pib[y] / real[y] for y in real}
    base = max(p)
    return base, {y: p[base] / p[y] for y in p}


def ports(any_):
    """Inversio de l'Autoritat Portuaria de Balears (milers d'euros), per illa i sense port assignat."""
    out = dict(zero(), sense=0.0)
    with open(D / "ports" / "apb_inversio_ports.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if int(r["any"]) == any_:
                out[r["illa"] or "sense"] += float(r["inversio_milers_eur"])
    return out


def estat(any_, I, quota_govern, eell_estat):
    import ief_2021_2022 as ief
    res, comp, info = ief.calcula(any_)
    pob_ib = res["IB"]["poblacio"]
    Dft = sum(r["despeses_meur"] - r["ingressos_meur"] for r in res.values())
    pob_tot = sum(r["poblacio"] for r in res.values())
    acum = defaultdict(lambda: [zero(), ""])
    deute = []
    no_rep = defaultdict(float)  # (tipus, partida) -> M EUR de les Balears que no es reparteixen per illa
    P = ports(any_)
    for c in comp:
        v = c["IB"]
        if not v:
            continue
        ind = criteri_estat(c)
        if ind == "deute":
            deute.append(v)
            continue
        if ind == "no_repartit":
            e = c["etiqueta"].lower()
            no_rep[(c["tipus"], "fons_europeus" if c["full"].lower().startswith("fondos europeos") else
                    "enaire_aena" if e.startswith("enaire") else "carreteres")] += v
            continue
        qq = quota_govern if ind == "govern" else eell_estat if ind == "eell_estat" else \
            q({i: P[i] for i in ILLES}) if ind == "ports" else q(I[ind])  # la inversio generica, com la localitzada
        for i in ILLES:
            acum[(c["tipus"], ind)][0][i] += v * qq[i]
    base = q({i: sum(x[0][i] for (t, ind), x in acum.items() if t == "despesa" and ind != "govern") for i in ILLES})
    for i in ILLES:
        acum[("despesa", "deute")][0][i] += sum(deute) * base[i]
    files = [dict(concepte=f"{'Ingressos repartits' if t == 'ingres' else 'Despeses repartides'} per: {NOM_IND.get(ind, ind)}",
                  tipus="ingrés" if t == "ingres" else "despesa", criteri=ind, CB=v, FM=v, eell=False)
             for (t, ind), (v, _) in sorted(acum.items())]
    ing = sum(sum(f["CB"].values()) for f in files if f["tipus"] == "ingrés")
    desp = sum(sum(f["CB"].values()) for f in files if f["tipus"] == "despesa")
    nr_ing = sum(v for (t, _), v in no_rep.items() if t == "ingres")
    nr_desp = sum(v for (t, _), v in no_rep.items() if t == "despesa")
    assert abs(ing + nr_ing - res["IB"]["ingressos_meur"]) < 0.01 and abs(desp + nr_desp - res["IB"]["despeses_meur"]) < 0.01
    # Neutralitzacio: el deficit de l'Administracio central es reparteix per poblacio, com a l'article.
    # Poblacio de l'article (INE) repartida entre les illes en la mateixa proporcio que el padro municipal (INE).
    qp = q(I["pob"])
    out = {}
    for i in ILLES:
        ii = sum(f["CB"][i] for f in files if f["tipus"] == "ingrés")
        dd = sum(f["CB"][i] for f in files if f["tipus"] == "despesa")
        neut = -Dft * pob_ib / pob_tot * qp[i]
        sn = dd - ii + neut
        out[i] = dict(poblacio=pob_ib * qp[i], poblacio_iph=I["iph"][i], ingressos=ii, despeses=dd, saldo=dd - ii,
                      neutralitzacio=neut, saldo_neutralitzat=sn, per_habitant=1e6 * sn / (pob_ib * qp[i]),
                      per_habitant_iph=1e6 * sn / I["iph"][i])
    # El saldo de les Balears = la suma de les illes + el que no es reparteix per illa
    return files, out, dict(deficit_administracio_central=Dft, saldo_neutralitzat_illes=sum(
        x["saldo_neutralitzat"] for x in out.values()), no_repartit_ingressos=nr_ing, no_repartit_despeses=nr_desp,
        saldo_neutralitzat_balears=sum(x["saldo_neutralitzat"] for x in out.values()) + nr_desp - nr_ing,
        **{f"no_repartit_{t}_{k}": v for (t, k), v in sorted(no_rep.items())})


# ------------------------------------------------------------------------------------------------------------------
def main():
    T = {k: [] for k in ("saldos", "detall", "indicadors", "qualitat", "sensibilitat")}

    def desa(any_, bal, files, enfs=("CB", "FM"), S=None, I=None):
        for enf in enfs:
            s = S or saldos(files, I, enf)
            ter = TERRITORIS[enf]
            if "PIT" in ter:
                s = ajunta_pitiuses(s)
            for i in ter:
                T["saldos"].append(dict(any=any_, balanca=bal, enfocament=enf, illa=NOM[i],
                                        **{k: round(v, 4) for k, v in s[i].items()}))
            for f in files:
                v = dict(f[enf], PIT=f[enf]["EI"] + f[enf]["FO"])
                for i in ter:
                    T["detall"].append(dict(any=any_, balanca=bal, enfocament=enf, illa=NOM[i], tipus=f["tipus"],
                                            concepte=f["concepte"], criteri=f["criteri"], valor_meur=round(v[i], 4)))

    def qual(any_, bal, d):
        for k, v in d.items():
            T["qualitat"].append(dict(any=any_, balanca=bal, mesura=k, valor=v if isinstance(v, str) else round(v, 6)))

    for a in ANYS_GOVERN:
        I, theta, anys_font = indicadors(a)
        G, qg = govern(a, I, theta)
        desa(a, "govern", G, I=I)
        qual(a, "govern", {**qg, **{f"any_{k}": v for k, v in anys_font.items()}})
        for r in (0.0, 0.03, 0.10):
            s = saldos(govern(a, I, theta, r)[0], I, "CB")
            for i in ILLES:
                T["sensibilitat"].append(dict(any=a, balanca="govern", enfocament="CB", supòsit=f"Son Espases {r:.0%}",
                                              illa=NOM[i], per_habitant=round(s[i]["per_habitant"], 2)))
        for k in ("pob", "iph", "irpf", "renda_bruta", "renda_neta", "capital", "activitats", "salaris", "pensions",
                  "atur", "pob65", "menors", "turistes"):
            for i in ILLES:
                T["indicadors"].append(dict(any=a, illa=NOM[i], indicador=k, valor=round(I[k][i], 2)))
        if a in ANYS_EELL:
            # Control: el que el Govern transfereix a les entitats locals de cada illa i el que elles declaren rebut
            E, _ = eell(a)
            trans_g = sum(sum(f["CB"].values()) for f in G if f["eell"] and f["tipus"] == "despesa")
            qual(a, "govern", dict(transferencies_govern_a_eell=trans_g,
                                   transferencies_caib_rebudes_eell=sum(E["transferencies_caib"].values())))
        if a in ANYS_ESTAT:
            qg_cb = q({i: sum(f["CB"][i] for f in G if f["tipus"] == "despesa") for i in ILLES})
            Ee = q(eell(a)[0]["transferencies_estat"]) if a in ANYS_EELL else q(I["pob"])
            F, S, qe = estat(a, I, qg_cb, Ee)
            desa(a, "estat", F, enfs=("CB",), S=S)
            qual(a, "estat", qe)

    PROCESSED.mkdir(parents=True, exist_ok=True)
    db = PROCESSED / "balanca_illes.sqlite"
    db.unlink(missing_ok=True)
    con = sqlite3.connect(db)
    for nom, rows in T.items():
        cols = list(rows[0])
        con.execute(f"CREATE TABLE {nom} ({', '.join(f'\"{c}\"' for c in cols)})")
        con.executemany(f"INSERT INTO {nom} VALUES ({', '.join('?' * len(cols))})", [tuple(r.values()) for r in rows])
        with open(PROCESSED / f"balanca_illes_{nom}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            w.writerows(rows)
    con.commit()
    con.close()
    # Web: el mateix, compacte. saldos[balanca|enfocament][any][illa] i detall[balanca|enfocament|any] = files
    # [tipus, concepte, criteri, [un valor per territori]]. territoris[balanca|enfocament]: Mallorca, Menorca, Eivissa i
    # Formentera; en flux monetari, Eivissa i Formentera juntes
    web = {"illes": [NOM[i] for i in ILLES], "saldos": defaultdict(dict), "detall": defaultdict(list),
           "qualitat": defaultdict(dict),
           "territoris": {f"{b}|{e}": [NOM[i] for i in TERRITORIS[e]]
                          for b, e in sorted({(r["balanca"], r["enfocament"]) for r in T["saldos"]})}}
    for r in T["saldos"]:
        web["saldos"][f"{r['balanca']}|{r['enfocament']}"].setdefault(r["any"], {})[r["illa"]] = {
            # milions d'euros amb tres decimals (milers d'euros): amb un sol decimal, el saldo per habitant de
            # Formentera calculat a la taula de detall es desviaria uns euros del de la serie
            **{k: round(r[k], 3) for k in ("ingressos", "despeses", "saldo", "neutralitzacio", "saldo_neutralitzat")},
            **{k: round(r[k], 1) for k in ("poblacio", "poblacio_iph")},
            **{k: round(r[k], 2) for k in ("per_habitant", "per_habitant_iph")}}
    det = defaultdict(dict)
    for r in T["detall"]:
        det[(r["balanca"], r["enfocament"], r["any"], r["tipus"], r["concepte"], r["criteri"])][r["illa"]] = r["valor_meur"]
    for (b, e, a, t, c, k), v in det.items():
        web["detall"][f"{b}|{e}|{a}"].append([t, c, k, [round(v[NOM[i]], 3) for i in TERRITORIS[e]]])
    for r in T["qualitat"]:
        web["qualitat"][f"{r['balanca']}|{r['any']}"][r["mesura"]] = r["valor"]
    # Euros constants: la web multiplica els imports de cada any per aquest factor
    base, fd = deflactor()
    anys_web = sorted({r["any"] for r in T["saldos"]})
    assert all(a in fd for a in anys_web), "falta el deflactor d'algun any"
    web["preus"] = {"base": base, "factor": {str(a): round(fd[a], 5) for a in anys_web},
                    "descripcio": f"Multiplicador per passar d'euros corrents de cada any a euros constants de {base}: "
                                  "P_base / P_any, amb el deflactor del PIB d'Espanya (INE, Comptabilitat Regional)."}
    (ROOT / "docs" / "data" / "balanca_illes.json").write_text(json.dumps(web, ensure_ascii=False, separators=(",", ":")),
                                                               encoding="utf-8")
    # Copies per descarregar des de la web i l'Observatori
    for nom in ("balanca_illes.sqlite", "balanca_illes_saldos.csv", "balanca_illes_detall.csv"):
        shutil.copyfile(PROCESSED / nom, ROOT / "docs" / "data" / nom)
    # Resum per pantalla
    for bal, enf in (("govern", "CB"), ("govern", "FM"), ("estat", "CB")):
        print(f"\n{bal} {enf}: saldo neutralitzat, €/habitant")
        ter = TERRITORIS[enf]
        print("       " + "".join(f"{NOM[i]:>11s}" for i in ter))
        anys = sorted({r["any"] for r in T["saldos"] if r["balanca"] == bal})
        for a in anys:
            v = {r["illa"]: r["per_habitant"] for r in T["saldos"] if (r["any"], r["balanca"], r["enfocament"]) == (a, bal, enf)}
            print(f"  {a}" + "".join(f"{v[NOM[i]]:11.0f}" for i in ter))
    print("\nqualitat:")
    for r in T["qualitat"]:
        if r["mesura"] in ("despesa_amb_dada_illa", "escala_partides_agib", "escala_ibsalut", "theta_turistes",
                           "codi_illa_imputat_any", "transferencies_govern_a_eell", "transferencies_caib_rebudes_eell",
                           "transferencies_entre_eell_fetes", "transferencies_entre_eell_rebudes",
                           "saldo_neutralitzat_balears",
                           "saldo_neutralitzat_illes", "no_repartit_despeses"):
            print(" ", r["any"], r["balanca"], r["mesura"], r["valor"] if isinstance(r["valor"], str) else round(r["valor"], 3))
    print("\nescrit", db)


if __name__ == "__main__":
    main()
