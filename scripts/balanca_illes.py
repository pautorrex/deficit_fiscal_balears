"""Primera estimacio de la balanca fiscal de cada illa (Mallorca, Menorca, Eivissa i Formentera), 2022.

Execucio:  python3 scripts/balanca_illes.py
Escriu data/processed/balanca_illes_2022.csv (format llarg) i imprimeix les taules. Metodologia i limitacions: BALANCA_ENTRE_ILLES.md, seccio 9.

Dues balances, que no es poden sumar (la segona inclou com a despesa de l'Estat el que transfereix al Govern):

A. Govern de les Illes Balears (sector public administratiu consolidat: Administracio general, ATIB i IB-Salut)
   amb cada illa. Liquidacio del pressupost de 2022. Ingressos i despeses no financers.
   - Despesa: les partides que porten codi d'illa (classificacio territorial del pressupost: 10/11 Mallorca i Palma,
     20 Menorca, 30/31 Eivissa i Eivissa ciutat, 40 Formentera) s'hi assignen directament; l'IB-Salut, per gerencies;
     la resta, amb indicadors segons el programa.
   - Ingressos: cada tribut amb un indicador d'incidencia; les transferencies de l'Estat i de la UE, per poblacio.
   - Dos enfocaments: carrega-benefici (CB) i flux monetari (FM).

B. Administracio central (Estat, Seguretat Social i sistema de financament) amb cada illa: es reparteix entre les
   illes, partida per partida, el resultat de les Balears de l'estimacio propia del 2022 (scripts/ief_2021_2022.py),
   de manera que la suma de les illes reprodueix exactament la xifra de les Balears. Nomes carrega-benefici.
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import RAW, ROOT, PROCESSED  # noqa: E402

ANY = 2022
D = RAW / "illes"
ILLES = ["MA", "ME", "EI", "FO"]
NOM = {"MA": "Mallorca", "ME": "Menorca", "EI": "Eivissa", "FO": "Formentera"}
MUNI = {  # codi INE -> illa (la resta de municipis, i l'agrupacio dels petits, son de Mallorca)
    **{c: "ME" for c in ("07002", "07015", "07064", "07023", "07032", "07037", "07902", "07052")},
    **{c: "EI" for c in ("07026", "07046", "07050", "07048", "07054")},
    "07024": "FO"}
NOMS_ME = {"Alaior", "Castell, Es", "Ciutadella de Menorca", "Ferreries", "Maó", "Mercadal, Es", "Migjorn Gran, Es",
           "Sant Lluís"}
NOMS_EI = {"Eivissa", "Sant Antoni de Portmany", "Sant Joan de Labritja", "Sant Josep de sa Talaia",
           "Santa Eulària des Riu"}

# Part de l'activitat de Son Espases que atén residents de Menorca, Eivissa i Formentera (hospital de referència).
# Supòsit, a falta del CMBD per illa de residència del pacient (proves: 3 % i 10 %).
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


# ------------------------------------------------------------------------------------------------------------------
# Indicadors per illa
# ------------------------------------------------------------------------------------------------------------------
def aeat(any_):
    out = defaultdict(lambda: defaultdict(float))
    for r in csv.DictReader(open(D / f"aeat_irpf_municipis_{any_}.csv", encoding="utf-8")):
        if r["codi"] == "07" and r["municipi"].endswith("(provincia)"):
            continue
        i = illa_codi(r["codi"])
        for k, v in r.items():
            if k not in ("codi", "municipi", "url") and "MEDIA" not in k:
                out[k][i] += float(v)
    return out


def adrh(any_):
    """Renda (bruta i neta), fonts d'ingressos i estructura d'edat per illa (INE, Atles de renda de les llars)."""
    def series(t):
        d = json.load(open(D / f"ine_adrh_{t}_municipis.json", encoding="utf-8"))
        out = {}
        for s in d:
            mun, resta = s["Nombre"].split(". ", 1)
            v = [p["Valor"] for p in s["Data"] if p["Anyo"] == any_]
            if v and v[0] is not None:
                out[(mun, resta.strip())] = v[0]
        return out
    R, F, P = series(30887), series(30888), series(30895)
    munis = {m for m, _ in P}
    assert len(munis) == 67, len(munis)
    out = defaultdict(lambda: defaultdict(float))
    for m in munis:
        i = illa_nom(m)
        pob = P[(m, "Población. Dato base.")]
        rb = R[(m, "Dato base. Renta bruta media por persona.")] * pob
        rn = R[(m, "Dato base. Renta neta media por persona.")] * pob
        pct = {k: F.get((m, f"Porcentaje. Fuente de ingreso: {k}."), 0.0) / 100 for k in
               ("salario", "pensiones", "prestaciones por desempleo", "otras prestaciones", "otros ingresos")}
        out["pob_adrh"][i] += pob
        out["renda_bruta_adrh"][i] += rb
        out["renda_neta"][i] += rn
        out["salaris"][i] += rb * pct["salario"]
        out["pensions"][i] += rb * pct["pensiones"]
        out["atur"][i] += rb * pct["prestaciones por desempleo"]
        out["altres_prestacions"][i] += rb * pct["otras prestaciones"]
        out["pob65"][i] += pob * P[(m, "Porcentaje de población de 65 y más años. Dato base.")] / 100
        out["menors"][i] += pob * P[(m, "Porcentaje de población menor de 18 años. Dato base.")] / 100
    return out


def ibestat(fitxer, filtre):
    d = json.load(open(D / fitxer, encoding="utf-8"))
    dims = d["data"]["dimensions"]["dimension"]
    codes = [[r["code"] for r in x["representations"]["representation"]] for x in dims]
    noms = [x["dimensionId"] for x in dims]
    obs = d["data"]["observations"].split(" | ")
    import itertools
    out = {}
    for k, v in zip(itertools.product(*codes), obs):
        kk = dict(zip(noms, k))
        if all(kk.get(a) == b for a, b in filtre.items()) and v.strip() not in ("", "."):
            out[kk["TERRITORIO"]] = float(v)
    return out


def indicadors(any_=ANY):
    A, R = aeat(any_), adrh(any_)
    I = {"pob": dict(A["NÚMERO DE HABITANTES"]), "irpf": dict(A["CUOTA RESULTANTE DE LA AUTOLIQUIDACIÓN"]),
         "renda_bruta": dict(A["RENTA BRUTA"]),
         "capital": {i: A["RENTAS DEL CAPITAL MOBILIARIO"][i] + A["RENTAS DE BIENES INMUEBLES NO AFECTOS A ACTIV. ECONÓMICAS"][i]
                     + A["GANANCIAS PATRIMONIALES NETAS"][i] for i in ILLES},
         "activitats": dict(A["RENTAS DE ACTIVIDADES ECONÓMICAS"])}
    for k in ("renda_neta", "salaris", "pensions", "atur", "altres_prestacions", "pob65", "menors"):
        I[k] = dict(R[k])
    iph = ibestat("ibestat_iph_illes.json", {"TIME_PERIOD": str(any_), "MEDIDAS": "IPH_MEDIA"})
    I["iph"] = {"MA": iph["ES532"], "ME": iph["ES533"], "EI": iph["ES531_072"], "FO": iph["ES531_071"]}
    # Presencia turistica: població present (IPH) per sobre dels residents
    exc = {i: max(I["iph"][i] - I["pob"][i], 0.0) for i in ILLES}
    eg = ibestat("ibestat_egatur_illes.json", {"TIME_PERIOD": str(any_), "LUGAR_RESIDENCIA": "5000_XIB",
                                               "MEDIDAS": "GASTO_TURISTICO"})
    pit = eg["ES531"]
    I["turistes"] = {"MA": eg["ES532"], "ME": eg["ES533"], "EI": pit * exc["EI"] / (exc["EI"] + exc["FO"]),
                     "FO": pit * exc["FO"] / (exc["EI"] + exc["FO"])}
    I["egatur_total"] = eg["ES53"]
    # Consum de les llars: renda neta (aproximacio). Societats: 1/3 consum, 1/3 rendes de capital i d'activitats,
    # 1/3 salaris (com l'SCPT, amb indicadors insulars).
    qn, qk, qs = q(I["renda_neta"]), q({i: I["capital"][i] + I["activitats"][i] for i in ILLES}), q(I["salaris"])
    I["societats"] = {i: (qn[i] + qk[i] + qs[i]) / 3 for i in ILLES}
    I["mallorca"] = {"MA": 1.0, "ME": 0.0, "EI": 0.0, "FO": 0.0}
    return I


# ------------------------------------------------------------------------------------------------------------------
# A. Govern de les Illes Balears amb cada illa
# ------------------------------------------------------------------------------------------------------------------
TERR = {"10": "MA", "11": "MA", "20": "ME", "30": "EI", "31": "EI", "40": "FO"}


def criteri_programa(prog, nom):
    """Indicador (CB, FM) per a la part no territorialitzada d'un programa de l'Administracio general."""
    direccio = "Direcció i serveis generals" in nom or "Serveis generals" in nom
    g = prog[0]
    if prog.startswith("011"):
        return "pob", "pob", "Interessos del deute"
    if g in "12" and prog != "223A":
        return "pob", "mallorca", "Administració general, alta direcció, seguretat: bé públic de la comunitat"
    if direccio:
        return "pob", "mallorca", "Direcció i serveis generals de conselleria"
    if prog == "313D":
        return "pob65", "pob65", "Dependència: població de 65 anys o més"
    if prog.startswith("322"):
        return "atur", "atur", "Ocupació: prestacions d'atur per illa"
    if prog == "421F":
        return "pob", "mallorca", "Universitat: residents (CB) / campus de Palma (FM)"
    if prog.startswith("421") and prog in ("421I", "421C", "421B", "421H"):
        return "menors", "mallorca", "Administració educativa"
    if prog.startswith("42"):
        return "menors", "menors", "Educació: població de menys de 18 anys"
    if prog in ("521C", "521D"):
        return "mallorca", "mallorca", "Tren (SFM) i autobusos (TIB): només a Mallorca"
    if prog.startswith("56"):
        return "iph", "iph", "Aigua: població present (IPH)"
    return "pob", "pob", "Població"


def govern(I, son_espases=SON_ESPASES_ALTRES_ILLES):
    files = []  # (concepte, tipus, criteri, {illa: M EUR} CB, {illa: M EUR} FM)

    def afegeix(concepte, tipus, criteri, cb, fm=None):
        files.append(dict(concepte=concepte, tipus=tipus, criteri=criteri, CB=cb, FM=fm if fm is not None else cb))

    def rep(total, ind):
        qq = q(I[ind]) if isinstance(ind, str) else ind
        return {i: total * qq[i] for i in ILLES}

    def mix(*parts):
        out = {i: 0.0 for i in ILLES}
        for p in parts:
            for i in ILLES:
                out[i] += p[i]
        return out

    # ---------------------------------------------------------------- ingressos (drets reconeguts, consolidat)
    wb = openpyxl.load_workbook(D / f"caib_liquidacio_{ANY}_ingressos_economica.xlsx", data_only=True)
    E = {}
    for r in wb.worksheets[0].iter_rows(values_only=True):
        if r[0] and isinstance(r[1], (int, float)):
            E[str(r[0]).split(".-")[0].strip()] = r[1] / 1e6
    tot_ing = sum(E[c] for c in "1234567")
    # Pes dels turistes en el consum fet a les Balears (IVA i especials): despesa turística / (despesa turística +
    # consum de les llars residents). Consum de les llars de les Balears: indicador de l'IEF (milers d'euros).
    import ief_2021_2022 as ief
    C = ief.criteris(RAW / "ief_2021_2022" / f"{ANY}_bd_criterios.xlsx")
    cons_ib = ief.crit(C, "Gasto en consumo final de los hogares", "Consumo final de los hogares")["IB"] / 1000
    th = I["egatur_total"] / (I["egatur_total"] + cons_ib)

    afegeix("IRPF (tram autonòmic)", "ingrés", "Quota de l'IRPF per municipi (AEAT)", rep(E["10"], "irpf"))
    afegeix("Successions, patrimoni i dipòsits", "ingrés", "Rendes del capital i guanys patrimonials (AEAT)",
            rep(E["11"], "capital"))
    itp = E["20"]
    afegeix("ITP i AJD", "ingrés",
            f"Residents ({1 - ITP_NORES:.0%}): renda bruta; no residents ({ITP_NORES:.0%}): per població (CB) "
            "o presència turística (FM)",
            mix(rep(itp * (1 - ITP_NORES), "renda_bruta"), rep(itp * ITP_NORES, "pob")),
            mix(rep(itp * (1 - ITP_NORES), "renda_bruta"), rep(itp * ITP_NORES, "turistes")))
    ic = E["21"] + E["22"]
    afegeix("IVA i impostos especials", "ingrés",
            f"Consum dels residents (renda neta) i dels turistes ({th:.0%}): per població (CB) o despesa turística "
            "de cada illa (FM)",
            mix(rep(ic * (1 - th), "renda_neta"), rep(ic * th, "pob")),
            mix(rep(ic * (1 - th), "renda_neta"), rep(ic * th, "turistes")))
    its = E["281"]
    afegeix("Impost de turisme sostenible", "ingrés", "El paguen turistes: per població (CB) o despesa turística (FM)",
            rep(its, "pob"), rep(its, "turistes"))
    afegeix("Cànon de sanejament i de residus", "ingrés", "Població present (IPH)", rep(E["283"] + E["284"], "iph"))
    afegeix("Taxes, preus públics i altres", "ingrés", "Població", rep(E["3"] + E["5"] + E["6"], "pob"))
    afegeix("Transferències de l'Estat i de la UE (fons del sistema inclosos)", "ingrés",
            "Recursos externs: per població", rep(E["4"] + E["7"], "pob"))
    assert abs(sum(sum(f["CB"].values()) for f in files) - tot_ing) < 0.01

    # ---------------------------------------------------------------- despeses (obligacions reconegudes)
    # Administracio general, partida a partida (capitols 1 a 7), sense les transferencies a l'IB-Salut i l'ATIB
    wb = openpyxl.load_workbook(D / f"caib_liquidacio_{ANY}_partides_agib.xlsx", read_only=True, data_only=True)
    rows = list(wb.worksheets[0].iter_rows(values_only=True))
    hdr = rows[2]
    io, ip, ie, ic_ = hdr.index("Crèdit ordenat"), hdr.index("Prg."), hdr.index("Sbc."), hdr.index("Cpt.")
    prog = defaultdict(lambda: {"terr": defaultdict(float), "resta": 0.0, "nom": ""})
    intern = 0.0
    for r in rows[3:]:
        if not r[0] or not str(r[0]).startswith(f"{ANY}/") or not r[io]:
            continue
        cap = str(r[ic_])[0]
        if cap in "89":
            continue
        eco = str(r[ie])
        if "Servei de Salut" in eco or "Agència Tributària" in eco:
            intern += r[io] / 1e6
            continue
        p = str(r[ip]).split(".-")[0]
        prog[p]["nom"] = str(r[ip])
        t = str(r[0]).split("/")[6]
        if t in TERR:
            prog[p]["terr"][TERR[t]] += r[io] / 1e6
        else:
            prog[p]["resta"] += r[io] / 1e6
    agrup = defaultdict(lambda: [defaultdict(float), defaultdict(float)])
    for p, d in prog.items():
        cb_ind, fm_ind, crit = criteri_programa(p, d["nom"])
        cb = rep(d["resta"], cb_ind)
        fm = rep(d["resta"], fm_ind)
        for i in ILLES:
            cb[i] += d["terr"][i]
            fm[i] += d["terr"][i]
        clau = ("Consells insulars (912A)" if p == "912A" else
                "Educació" if p.startswith("42") else "Serveis socials i ocupació" if p[0] == "3" else
                "Transport, aigua, medi ambient i territori" if p[0] == "5" else
                "Administració general, seguretat i deute" if p[0] in "012" else
                "Foment de sectors productius" if p[0] == "7" else
                "Ajuntaments (912B)" if p == "912B" else "Habitatge, cultura, esports, salut (Conselleria) i altres")
        for i in ILLES:
            agrup[clau][0][i] += cb[i]
            agrup[clau][1][i] += fm[i]
    for clau, (cb, fm) in agrup.items():
        afegeix(clau, "despesa", "Partides amb codi d'illa; la resta, indicador segons el programa", dict(cb), dict(fm))
    terr = sum(sum(d["terr"].values()) for d in prog.values())
    nofin_agib = sum(d["resta"] + sum(d["terr"].values()) for d in prog.values())

    # ATIB: gestio tributaria, per poblacio
    wb = openpyxl.load_workbook(D / f"caib_liquidacio_{ANY}_magnituds.xlsx", data_only=True)
    M = {str(r[0]).strip(): r for r in wb.worksheets[0].iter_rows(values_only=True) if r[0]}
    hdrm = next(r for r in M.values() if r[1] == "Consolidat")
    iat, iss, ico = hdrm.index("ATIB"), hdrm.index("SSIB"), hdrm.index("Consolidat")
    atib = (M["Total despeses per operacions corrents"][iat] or 0) + (M["Total despeses per operacions de capital"][iat] or 0)
    afegeix("Agència Tributària de les Illes Balears", "despesa", "Població", rep(atib / 1e6, "pob"),
            rep(atib / 1e6, "mallorca"))
    nofin_ss = ((M["Total despeses per operacions corrents"][iss] or 0) + (M["Total despeses per operacions de capital"][iss] or 0)) / 1e6
    consolidat = ((M["Total despeses per operacions corrents"][ico] or 0) + (M["Total despeses per operacions de capital"][ico] or 0)) / 1e6

    # IB-Salut per gerencies (obligacions reconegudes = credit ordenat), escalat a la despesa no financera
    wb = openpyxl.load_workbook(D / f"caib_liquidacio_{ANY}_ibsalut_organica.xlsx", data_only=True)
    rows = list(wb.worksheets[0].iter_rows(values_only=True))
    h = rows[2]
    jo = h.index("Crèdit ordenat")
    G = {str(r[0]).split(".-")[0]: (r[jo] or 0) / 1e6 for r in rows[3:] if r[0] and ".-" in str(r[0])}
    tot_g = G.pop("60")
    s = lambda *k: sum(G[x] for x in k)  # noqa: E731
    pe = I["pob"]["EI"] / (I["pob"]["EI"] + I["pob"]["FO"])
    espases = s("601", "60D")
    mallorca_altres = s("604", "60G", "606", "60L", "607", "60N", "608", "60I")
    central = s("600", "60C", "609", "60U")
    pit = s("603", "60E")
    altres_q = q({i: I["pob"][i] if i != "MA" else 0.0 for i in ILLES})
    base = {"MA": mallorca_altres, "ME": s("602", "60M"), "EI": pit * pe, "FO": pit * (1 - pe) + s("605", "60F")}
    cb = {i: base[i] + central * q(I["pob"])[i] for i in ILLES}
    fm = dict(cb)
    cb["MA"] += espases * (1 - son_espases)
    for i in ("ME", "EI", "FO"):
        cb[i] += espases * son_espases * altres_q[i]
    fm["MA"] += espases
    esc = nofin_ss / tot_g
    afegeix("Sanitat (IB-Salut)", "despesa",
            "Gerències de cada illa; Son Espases: Mallorca (FM) o un "
            f"{son_espases:.0%} a les altres illes com a hospital de referència (CB); serveis centrals, "
            "farmàcia i 061, per població", {i: cb[i] * esc for i in ILLES}, {i: fm[i] * esc for i in ILLES})
    tot_desp = sum(sum(f["CB"].values()) for f in files if f["tipus"] == "despesa")
    assert abs(tot_desp - consolidat) < 0.5, (tot_desp, consolidat, nofin_agib, intern)
    info = dict(theta_turistes=th, despesa_territorialitzada_agib=terr, despesa_no_fin=consolidat, ingressos_no_fin=tot_ing,
                ibsalut_gerencies_illa=(espases + mallorca_altres + base["ME"] + pit + s("605", "60F")) / tot_g)
    return files, info


# ------------------------------------------------------------------------------------------------------------------
# B. Administracio central amb cada illa (reparteix el resultat de les Balears de scripts/ief_2021_2022.py)
# ------------------------------------------------------------------------------------------------------------------
def criteri_estat(c):
    e, f, k = c["etiqueta"].lower(), c["full"].lower(), (c["criteri"] or "").lower()
    if c["tipus"] == "ingres":
        if f.startswith("impuestos ced"):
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
    # despeses
    if f.startswith("financiación ccaa") or f.startswith("financiacion ccaa"):
        return "govern"
    if f.startswith("seguridad social"):
        if any(x in e for x in ("jubila", "viudedad", "invalidez", "orfandad", "favor de familiares")):
            return "pensions"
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
        return "iph"  # compensacio dels sistemes electrics no peninsulars: consum d'electricitat
    if "interessos del deute" in k:
        return "deute"
    return "pob"


def estat(I, quota_govern):
    import ief_2021_2022 as ief
    res, comp, info = ief.calcula(ANY)
    pob_ib = res["IB"]["poblacio"]
    D_ = sum(r["despeses_meur"] - r["ingressos_meur"] for r in res.values())
    pob_tot = sum(r["poblacio"] for r in res.values())
    acum = defaultdict(lambda: {i: 0.0 for i in ILLES})
    deute = []
    files = []
    for c in comp:
        v = c["IB"]
        if not v:
            continue
        ind = criteri_estat(c)
        if ind == "deute":
            deute.append(c)
            continue
        qq = quota_govern if ind == "govern" else q(I[ind])
        files.append(dict(tipus=c["tipus"], full=c["full"], etiqueta=c["etiqueta"], indicador=ind,
                          **{i: v * qq[i] for i in ILLES}))
    base = {i: sum(f[i] for f in files if f["tipus"] == "despesa" and f["indicador"] != "govern") for i in ILLES}
    for c in deute:
        files.append(dict(tipus=c["tipus"], full=c["full"], etiqueta=c["etiqueta"], indicador="deute",
                          **{i: c["IB"] * q(base)[i] for i in ILLES}))
    ing = {i: sum(f[i] for f in files if f["tipus"] == "ingres") for i in ILLES}
    desp = {i: sum(f[i] for f in files if f["tipus"] == "despesa") for i in ILLES}
    assert abs(sum(ing.values()) - res["IB"]["ingressos_meur"]) < 0.01
    assert abs(sum(desp.values()) - res["IB"]["despeses_meur"]) < 0.01
    # Neutralitzacio del deficit de l'Administracio central per poblacio (criteri d'Hisenda), com a l'article
    qp = q(I["pob"])
    neut = {i: D_ * pob_ib / pob_tot * qp[i] for i in ILLES}
    return files, ing, desp, neut, dict(deficit_estat=D_, pob_ib_ief=pob_ib, saldo_ib=res["IB"]["despeses_meur"] - res["IB"]["ingressos_meur"])


# ------------------------------------------------------------------------------------------------------------------
def main():
    I = indicadors()
    pob = I["pob"]
    G, ginfo = govern(I)
    out = []
    print(f"\nIndicadors {ANY} (quota de cada illa, %)")
    for k in ("pob", "iph", "irpf", "renda_bruta", "renda_neta", "capital", "salaris", "pensions", "atur", "pob65",
              "menors", "turistes"):
        print(f"  {k:12s}", "  ".join(f"{NOM[i][:3]} {100 * q(I[k])[i]:5.1f}" for i in ILLES))

    res = {}
    for enf in ("CB", "FM"):
        ing = {i: sum(f[enf][i] for f in G if f["tipus"] == "ingrés") for i in ILLES}
        desp = {i: sum(f[enf][i] for f in G if f["tipus"] == "despesa") for i in ILLES}
        sup = sum(ing.values()) - sum(desp.values())  # superavit no financer del Govern
        neut = {i: sup * q(pob)[i] for i in ILLES}
        res[enf] = dict(ing=ing, desp=desp, neut=neut)
        print(f"\nA. GOVERN DE LES ILLES BALEARS AMB CADA ILLA, {ANY} ({enf}) — M€; superàvit no financer {sup:.0f} M€ "
              "neutralitzat per població")
        print(f"  {'':11s}{'ingressos':>10s}{'despeses':>10s}{'saldo':>9s}{'neutr.':>9s}{'€/hab':>8s}{'€/hab IPH':>10s}")
        for i in ILLES:
            sn = desp[i] - ing[i] + neut[i]
            print(f"  {NOM[i]:11s}{ing[i]:10.0f}{desp[i]:10.0f}{desp[i] - ing[i]:9.0f}{sn:9.0f}"
                  f"{1e6 * sn / pob[i]:8.0f}{1e6 * sn / I['iph'][i]:10.0f}")
            for k, v in (("ingressos", ing[i]), ("despeses", desp[i]), ("saldo", desp[i] - ing[i]),
                         ("saldo_neutralitzat", sn), ("saldo_neutralitzat_per_habitant", 1e6 * sn / pob[i]),
                         ("saldo_neutralitzat_per_habitant_iph", 1e6 * sn / I["iph"][i])):
                out.append(dict(balanca="govern", enfocament=enf, illa=NOM[i], variable=k, valor=round(v, 3)))
        print("  Detall (CB | FM), M€:")
        for f in G:
            print(f"   {f['tipus'][:3]} {f['concepte'][:48]:48s}" + "".join(f"{f['CB'][i]:7.0f}" for i in ILLES)
                  + " |" + "".join(f"{f['FM'][i]:7.0f}" for i in ILLES))
            for i in ILLES:
                out.append(dict(balanca="govern", enfocament=enf, illa=NOM[i], variable=f"{f['tipus']}: {f['concepte']}",
                                valor=round(f[enf][i], 3)))
    print("  ", {k: round(v, 3) for k, v in ginfo.items()})

    # B: quota de cada illa en la despesa del Govern (CB) per repartir el finançament autonòmic
    qg = q(res["CB"]["desp"])
    F, ing, desp, neut, einfo = estat(I, qg)
    pob_e = {i: einfo["pob_ib_ief"] * q(pob)[i] for i in ILLES}  # població de l'article, repartida per illes
    print(f"\nB. ADMINISTRACIÓ CENTRAL AMB CADA ILLA, {ANY} (càrrega-benefici) — M€")
    print(f"  {'':11s}{'ingressos':>10s}{'despeses':>10s}{'saldo':>9s}{'neutr.':>9s}{'€/hab':>8s}{'% renda IRPF':>13s}")
    for i in ILLES:
        sn = desp[i] - ing[i] - neut[i]
        print(f"  {NOM[i]:11s}{ing[i]:10.0f}{desp[i]:10.0f}{desp[i] - ing[i]:9.0f}{sn:9.0f}{1e6 * sn / pob_e[i]:8.0f}"
              f"{100 * sn / (I['renda_bruta'][i] / 1e6):13.1f}")
        for k, v in (("ingressos", ing[i]), ("despeses", desp[i]), ("saldo", desp[i] - ing[i]), ("saldo_neutralitzat", sn),
                     ("saldo_neutralitzat_per_habitant", 1e6 * sn / pob_e[i]),
                     ("saldo_neutralitzat_pct_renda_bruta_irpf", 100 * sn / (I["renda_bruta"][i] / 1e6))):
            out.append(dict(balanca="estat", enfocament="CB", illa=NOM[i], variable=k, valor=round(v, 3)))
    tot_sn = sum(desp[i] - ing[i] - neut[i] for i in ILLES)
    print(f"  Total Balears: {tot_sn:.0f} M€ (ha de coincidir amb el saldo neutralitzat de l'article)", einfo)
    g = defaultdict(lambda: {i: 0.0 for i in ILLES})
    for f in F:
        for i in ILLES:
            g[(f["tipus"], f["indicador"])][i] += f[i]
    print("  Detall per indicador, M€:")
    for (t, ind), v in sorted(g.items()):
        print(f"   {t[:3]} {ind:14s}" + "".join(f"{v[i]:8.0f}" for i in ILLES))
        for i in ILLES:
            out.append(dict(balanca="estat", enfocament="CB", illa=NOM[i], variable=f"{t}: {ind}", valor=round(v[i], 3)))
    for i in ILLES:
        for k in I:
            if isinstance(I[k], dict) and i in I[k]:
                out.append(dict(balanca="indicador", enfocament="", illa=NOM[i], variable=k, valor=round(I[k][i], 3)))

    print("\nSensibilitat, Govern CB, saldo neutralitzat en €/hab:")
    for r in (0.0, 0.03, 0.06, 0.10):
        Gs, _ = govern(I, r)
        ing = {i: sum(f["CB"][i] for f in Gs if f["tipus"] == "ingrés") for i in ILLES}
        desp = {i: sum(f["CB"][i] for f in Gs if f["tipus"] == "despesa") for i in ILLES}
        sup = sum(ing.values()) - sum(desp.values())
        sn = {i: desp[i] - ing[i] + sup * q(pob)[i] for i in ILLES}
        print(f"  Son Espases {r:4.0%} per a les altres illes:", "  ".join(f"{NOM[i]} {1e6 * sn[i] / pob[i]:6.0f}" for i in ILLES))
        for i in ILLES:
            out.append(dict(balanca="govern_sensibilitat_son_espases", enfocament=f"CB {r:.0%}", illa=NOM[i],
                            variable="saldo_neutralitzat_per_habitant", valor=round(1e6 * sn[i] / pob[i], 3)))

    p = PROCESSED / f"balanca_illes_{ANY}.csv"
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    print("\nescrit", p)


if __name__ == "__main__":
    main()
