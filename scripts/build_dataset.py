"""Construeix la base de dades unificada de saldos fiscals regionals a partir de les fonts originals.

Execucio:  python3 scripts/build_dataset.py
Sortides:  data/processed/saldos_fiscals.csv  (format llarg, una fila per serie x any x territori)
           data/processed/series.json         (metadades de cada serie)
           docs/data/saldos.json              (el mateix, compacte, per a la web)

Totes les xifres publicades es llegeixen dels fitxers de data/raw (o de la transcripcio manual
verificada de data/manual). Les xifres calculades (neutralitzacions, per capita, conversions de
preus) es documenten a METODOLOGIA.md i es marquen a series.json.
"""
import datetime
import json
import math
import re
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (MANUAL, NOM, PROCESSED, RAW, ROOT, codi, num, pdf_text,  # noqa: E402
                    taula_territoris)
from parse_ub import CCAA_2007, parse_block, parse_bu2018_table  # noqa: E402

REGIONS_SEP = ["AN", "AR", "AS", "IB", "CN", "CB", "CL", "CM", "CT", "VC", "EX", "GA", "MD", "MC",
               "NC", "PV", "RI", "CE", "ML"]
REGIONS_SCPT = REGIONS_SEP[:-2] + ["CEML"]


# --------------------------------------------------------------------------------------------
# INE
# --------------------------------------------------------------------------------------------
def ine_taula(id_taula, filtre):
    d = json.load(open(RAW / "ine" / f"tabla_{id_taula}.json", encoding="utf-8"))
    out = {}
    for s in d:
        if filtre not in s["Nombre"]:
            continue
        c = codi(s["Nombre"].split(".")[0])
        if c is None or c in out:
            continue
        out[c] = {int(p["Anyo"]): p["Valor"] for p in s["Data"] if p["Valor"] is not None}
    return out


PIB_INE = {c: {y: v / 1000 for y, v in s.items()}  # milers d'EUR -> M EUR
           for c, s in ine_taula(82284, "Dato base. Producto interior bruto").items()}
VOL_INE = ine_taula(82286, "Tasa de Variación Interanual")
PADRO = ine_taula(2853, "Total. Total habitantes")


def padro_mitja(c, y):
    """Poblacio mitjana de l'any (mitjana de l'1 de gener de y i y+1), com fa l'SCPT."""
    s = PADRO[c]
    if y in s and (y + 1) in s:
        return (s[y] + s[y + 1]) / 2
    raise KeyError((c, y))


def deflactor_ine(fi=2011):
    """P_t / P_2011 del PIB espanyol (INE, Comptabilitat Regional, vintage actual), 2000-fi."""
    real = {2000: 1.0}
    for y in range(2001, fi + 1):
        real[y] = real[y - 1] * (1 + VOL_INE["ES"][y] / 100)
    p = {y: PIB_INE["ES"][y] / real[y] for y in real}
    return {y: p[y] / p[2011] for y in p}


# --------------------------------------------------------------------------------------------
# Calculs comuns
# --------------------------------------------------------------------------------------------
def completa(df, regions):
    """Afegeix per capita, % PIB, neutralitzacions i IAF a un DataFrame d'un any i una serie.
    Columnes d'entrada: territori, ingressos_meur, despeses_meur, saldo_meur, poblacio, pib_meur."""
    df = df.copy()
    r = df["territori"].isin(regions)
    tot = df[r]
    D = tot["saldo_meur"].sum()  # deficit (+) o superavit (-) de l'administracio central imputat
    df["saldo_eur_hab"] = df["saldo_meur"] * 1e6 / df["poblacio"]
    df["saldo_pct_pib"] = df["saldo_meur"] / df["pib_meur"] * 100
    crit = {"pob": "poblacio", "pib": "pib_meur", "ingr": "ingressos_meur", "desp": "despeses_meur"}
    for k, col in crit.items():
        if tot[col].isna().any():
            continue
        share = df[col] / tot[col].sum()
        n = df["saldo_meur"] - D * share
        df.loc[r, f"n_{k}_meur"] = n[r]
        df.loc[r, f"n_{k}_pct_pib"] = (n / df["pib_meur"] * 100)[r]
        df.loc[r, f"n_{k}_eur_hab"] = (n * 1e6 / df["poblacio"])[r]
    if not tot[["ingressos_meur", "despeses_meur"]].isna().any().any():
        df.loc[r, "iaf"] = ((df["ingressos_meur"] / tot["ingressos_meur"].sum())
                            / (df["despeses_meur"] / tot["despeses_meur"].sum()) * 100)[r]
    return df


SERIES = {}
FILES = []


def afegeix(serie_id, meta, df):
    SERIES[serie_id] = meta
    df = df.copy()
    df.insert(0, "serie", serie_id)
    FILES.append(df)


# --------------------------------------------------------------------------------------------
# 1. Uriel i Barberan (2007): 1991-2005, carrega-benefici, APC, euros corrents
# --------------------------------------------------------------------------------------------
L7 = pdf_text(RAW / "uriel_barberan" / "NBF2007.pdf")


def cuadro_2007(n_ini, n_fi):
    a = next(i for i, l in enumerate(L7) if l.strip().startswith(f"CUADRO {n_ini}:"))
    b = next(i for i, l in enumerate(L7) if l.strip().startswith(f"CUADRO {n_fi}:"))
    d = {}
    for c, k, v in parse_block(L7, CCAA_2007, None, a, b):
        d.setdefault((codi(c), k), []).extend(v)
    assert all(len(v) == 15 for v in d.values()), n_ini
    assert len(d) == 60, (n_ini, len(d))
    return d


c51, c52, c54, c56 = (cuadro_2007("5.1", "5.2"), cuadro_2007("5.2", "5.3"),
                      cuadro_2007("5.4", "5.5"), cuadro_2007("5.6", "5.7"))
UB = {}
for t, y in enumerate(range(1991, 2006)):
    recs = []
    for c in REGIONS_SEP + ["ES"]:
        ing, gas, sal = (c51[(c, k)][t] / 1000 for k in ("Ingresos", "Gastos", "Saldos"))
        pib = c51[(c, "Ingresos")][t] / (c56[(c, "Ingresos")][t] / 100) / 1000
        pob = c52[(c, "Ingresos")][t] * 1000 / c54[(c, "Ingresos")][t]
        recs.append(dict(territori=c, any=y, ingressos_meur=ing, despeses_meur=gas, saldo_meur=sal,
                         poblacio=pob, pib_meur=pib, pub_saldo_pct_pib=c56[(c, "Saldos")][t]))
    UB[y] = completa(pd.DataFrame(recs), REGIONS_SEP)
afegeix("ub2007", dict(
    nom="Uriel i Barberán (2007)", enfocament="carrega_benefici",
    ambit="Administració Pública Central: Estat, organismes de l'Administració Central i Seguretat Social",
    anys=[1991, 2005], preus="euros corrents",
    font="Uriel, E. i Barberán, R. (2007). Las balanzas fiscales de las comunidades autónomas con la "
         "Administración Pública Central (1991-2005). Bilbao: Fundación BBVA. Quadres 5.1, 5.2, 5.4 i 5.6.",
    url="https://www.uv.es/uriel/publicaciones/NBF2007.pdf",
    publicat=["ingressos_meur", "despeses_meur", "saldo_meur", "pub_saldo_pct_pib"],
    calculat={"poblacio": "Quadre 5.2 / quadre 5.4 (població implícita dels autors)",
              "pib_meur": "Ingressos (quadre 5.1) / ingressos en % del PIB (quadre 5.6)",
              "neutralitzacions": "Càlcul propi (vegeu METODOLOGIA.md)"},
), pd.concat(UB.values()))

# --------------------------------------------------------------------------------------------
# 2. Barberan i Uriel (2018): 1991-2011, carrega-benefici, APC, M EUR de 2011 -> euros corrents
# --------------------------------------------------------------------------------------------
L18 = pdf_text(RAW / "uriel_barberan" / "Barberan_Uriel_2018_HPE.pdf")
a = next(i for i, l in enumerate(L18) if l.startswith("Tabla A1. INGRESOS"))
b = next(i for i, l in enumerate(L18) if l.startswith("Tabla A2. INGRESOS"))
A1 = {(codi(c), k): v for (c, k), v in parse_bu2018_table(L18, a, b).items()}

# Deflactor P_t/P_2011 dels autors.
# 1991-1996: les dades regionals son identiques a les d'Uriel i Barberan (2007), nomes deflactades: el
#   quocient corrent/constant es el mateix per a totes les comunitats.
# 1997-2004: els totals d'Espanya tambe son identics (les comunitats canvien lleugerament per revisions
#   d'imputacio): el quocient dels totals d'Espanya es el deflactor exacte dels autors.
# 2005-2011: les dades es van revisar (Uriel i Barberan 2015); s'usa el deflactor del PIB de l'INE.
DEF = {}
for t, y in enumerate(range(1991, 1997)):
    rat = [c51[(c, "Ingresos")][t] / 1000 / A1[(c, "Ingresos")][t] for c in REGIONS_SEP + ["ES"]]
    assert max(rat) - min(rat) < 2e-3, (y, rat)  # dades identiques, nomes deflactades
for t, y in enumerate(range(1991, 2005)):
    ri = c51[("ES", "Ingresos")][t] / 1000 / A1[("ES", "Ingresos")][t]
    rg = c51[("ES", "Gastos")][t] / 1000 / A1[("ES", "Gastos")][t]
    assert abs(ri / rg - 1) < 1e-3, (y, ri, rg)  # mateix factor per a ingressos i despeses
    DEF[y] = (c51[("ES", "Ingresos")][t] + c51[("ES", "Gastos")][t]) / 1000 / (
        A1[("ES", "Ingresos")][t] + A1[("ES", "Gastos")][t])
DEF_INE = deflactor_ine()
DEF.update({y: DEF_INE[y] for y in range(2005, 2012)})

# Factor per passar d'euros corrents a euros constants de 2022 (P_2022 / P_t), per a la web.
# Mateix deflactor del PIB que el de la serie de Barberan i Uriel: el dels autors fins al 2004 i el de
# l'INE des del 2005, encadenat amb l'INE fins al 2022. Per a Barberan i Uriel, doncs, els euros de 2022
# son exactament els euros de 2011 que publiquen multiplicats per P_2022 / P_2011 de l'INE.
BASE_PREUS = 2022
DEF_INE_22 = deflactor_ine(BASE_PREUS)
F_2022 = {y: DEF_INE_22[BASE_PREUS] / DEF[y] for y in range(1991, 2005)}
F_2022.update({y: DEF_INE_22[BASE_PREUS] / DEF_INE_22[y] for y in range(2005, BASE_PREUS + 1)})


def ecp_juliol():
    """Poblacio a 1 de juliol, Estadistica Continua de Poblacio (INE, taula 56940)."""
    out = {}
    for o in json.load(open(RAW / "ine" / "ecp_56940_ccaa.json", encoding="utf-8")):
        n = o["Nombre"]
        c = codi(n.split(".")[2].strip() if n.startswith("Total.") else "Total Nacional")
        for p in o["Data"]:
            dt = datetime.datetime.fromtimestamp(p["Fecha"] / 1000 + 7200, datetime.timezone.utc).date()
            if dt.month == 7 and dt.day == 1:
                out.setdefault(c, {})[dt.year] = p["Valor"]
    return out


ECP = ecp_juliol()
UBi = {y: UB[y].set_index("territori") for y in UB}

BU = {}
for t, y in enumerate(range(1991, 2012)):
    recs = []
    for c in REGIONS_SEP + ["ES"]:
        real = {k: A1[(c, k)][t] for k in ("Ingresos", "Gastos", "Saldos")}
        # PIB: el que van fer servir els mateixos autors (implicit a Uriel i Barberan 2007) fins al 2005;
        # 2006-2011, enllacat amb el creixement nominal del PIB de l'INE (Comptabilitat Regional)
        if y <= 2005:
            pib = UBi[y].loc[c, "pib_meur"]
        else:
            pib = UBi[2005].loc[c, "pib_meur"] * PIB_INE[c][y] / PIB_INE[c][2005]
        # Poblacio: la dels autors fins al 2005; 2006-2011, INE (Estadistica Continua de Poblacio, 1 de juliol)
        if y <= 2005:
            pob = UBi[y].loc[c, "poblacio"]
        elif c == "ES":
            pob = ECP["ES"][y]
        else:
            pob = ECP[c][y]
        recs.append(dict(territori=c, any=y, ingressos_meur=real["Ingresos"] * DEF[y],
                         despeses_meur=real["Gastos"] * DEF[y], saldo_meur=real["Saldos"] * DEF[y],
                         poblacio=pob, pib_meur=pib, pub_saldo_meur_2011=real["Saldos"],
                         pub_ingressos_meur_2011=real["Ingresos"], pub_despeses_meur_2011=real["Gastos"],
                         deflactor=DEF[y]))
    BU[y] = completa(pd.DataFrame(recs), REGIONS_SEP)
afegeix("bu2018", dict(
    nom="Barberán i Uriel (2018)", enfocament="carrega_benefici",
    ambit="Administració Pública Central: Estat, organismes de l'Administració Central i Seguretat Social",
    anys=[1991, 2011], preus="publicat en euros de 2011; convertit a euros corrents",
    font="Barberán, R. i Uriel, E. (2018). Balanzas fiscales y redistribución territorial en España, "
         "1991-2011. Hacienda Pública Española / Review of Public Economics, 224, 37-85. Taula A1.",
    url="https://www.uv.es/uriel/publicaciones/197%202018%20HPE.pdf",
    publicat=["pub_saldo_meur_2011", "pub_ingressos_meur_2011", "pub_despeses_meur_2011"],
    calculat={"ingressos_meur/despeses_meur/saldo_meur": "M€ de 2011 publicats x deflactor del PIB "
              "(1991-2004: el dels mateixos autors, exacte; 2005-2011: INE, Comptabilitat Regional)",
              "pib_meur": "1991-2005: el dels autors (implícit a Uriel i Barberán 2007); 2006-2011: enllaçat "
                          "amb el creixement nominal del PIB de l'INE (Comptabilitat Regional)",
              "poblacio": "1991-2005: la dels autors (implícita a Uriel i Barberán 2007); 2006-2011: INE, "
                          "Estadística Continua de Població (1 de juliol)",
              "neutralitzacions": "Càlcul propi"},
), pd.concat(BU.values()))

# --------------------------------------------------------------------------------------------
# 3. IEF (2008): balances oficials de 2005, carrega-benefici (4 variants) i flux monetari (2)
# --------------------------------------------------------------------------------------------
ief = pd.read_csv(MANUAL / "ief2005_balances.csv", comment="#")
pibief = pd.read_csv(MANUAL / "ief2005_pib.csv", comment="#")
ief["territori"] = ief["ccaa"].map(codi)
pibief["territori"] = pibief["ccaa"].map(codi)
VERSIONS = {
    "CB-1A": "impost de societats 70% accionistes / 30% consumidors; interessos del deute per població",
    "CB-1B": "impost de societats 70/30; interessos del deute segons l'estalvi",
    "CB-2A": "impost de societats 50/50; interessos del deute per població",
    "CB-2B": "impost de societats 50/50; interessos del deute segons l'estalvi",
    "FM-1": "impost de societats imputat 1/3 remuneració d'assalariats, 1/3 VAB, 1/3 inversió",
    "FM-2": "impost de societats imputat 50% remuneració d'assalariats, 25% VAB, 25% inversió",
}
for v, desc in VERSIONS.items():
    d = ief[(ief.versio == v) & ief.territori.isin(REGIONS_SEP + ["ES"])].copy()
    d = d.merge(pibief[["territori", "pib_keur"]], on="territori", how="left")
    recs = pd.DataFrame(dict(
        territori=d.territori, any=2005, ingressos_meur=d.ingressos_keur / 1000,
        despeses_meur=d.despeses_keur / 1000, saldo_meur=d.saldo_keur / 1000,
        pib_meur=d.pib_keur / 1000, pub_saldo_pct_pib=d.saldo_pct_pib))
    recs["poblacio"] = [padro_mitja(c, 2005) for c in recs.territori]
    afegeix(f"ief2005_{v}", dict(
        nom=f"IEF – Ministeri d'Economia i Hisenda (2008), versió {v}",
        enfocament="flux_monetari" if v.startswith("FM") else "carrega_benefici",
        variant=desc,
        ambit="Sector públic estatal: Administració Central, Seguretat Social, empreses públiques "
              "inversores i relacions amb la UE",
        anys=[2005, 2005], preus="euros corrents",
        font="Instituto de Estudios Fiscales (2008). Las balanzas fiscales de las CC.AA. españolas con "
             "las AA.PP. centrales 2005. Madrid, 15-07-2008. Quadres 1-6 (transcripció verificada).",
        url="https://www.hacienda.gob.es/GabineteMinistro/Varios/BalanzasFiscalesCCAA.pdf",
        publicat=["ingressos_meur", "despeses_meur", "saldo_meur", "pub_saldo_pct_pib", "pib_meur"],
        calculat={"poblacio": "Padró INE, mitjana 2005-2006", "neutralitzacions": "Càlcul propi"},
        nota="En càrrega-benefici, la part dels ingressos i despeses imputada a no residents ('Resto del "
             "Mundo') no s'assigna a cap comunitat; la neutralització es fa sobre la suma de les 19.",
    ), completa(recs, REGIONS_SEP))

# --------------------------------------------------------------------------------------------
# 4. SCPT del Ministeri d'Hisenda: 2011-2014 (i 2005 relatiu), carrega-benefici
# --------------------------------------------------------------------------------------------
SC = RAW / "hacienda_scpt"
INFORMES = {
    2011: ("scpt_2011_informe.pdf", r"Cuadro 11: Gastos e ingresos totales", r"Cuadro 12: Saldos fiscales relativos", None),
    2012: ("scpt_2012_informe.pdf", r"Cuadro 4: Gastos e ingresos totales", r"Cuadro 5: Saldos fiscales relativos", r"Cuadro 7: Saldos relativos regionales"),
    2013: ("informe_del_ministerio_scpt_13vf.pdf", r"Cuadro 4: Gastos e ingresos totales", r"Cuadro 5: Saldos fiscales relativos", r"Cuadro 7: Saldos relativos regionales"),
    2014: ("informe_ministerio_scpt_2014.pdf", r"Cuadro 4: Gastos e ingresos totales", r"Cuadro 5: Saldos fiscales relativos", r"Cuadro 7: Saldos relativos regionales"),
}


def excel_col(f, full, fila0, col_val, col_nom=None):
    d = pd.read_excel(SC / f, sheet_name="Resumen", header=None)
    out = {}
    for k, i in enumerate(range(fila0, fila0 + 18)):
        c = codi(str(d.iat[i, col_nom])) if col_nom is not None else REGIONS_SCPT[k]
        out[c] = float(d.iat[i, col_val])
    assert set(out) == set(REGIONS_SCPT), (f, out.keys())
    return out


POB_SCPT = {
    2011: excel_col("scpt_2011_resultados.xls", None, 8, 0, 1),
    2012: excel_col("scpt_2012_resultados.xls", None, 8, 0, 1),
    2013: excel_col("scpt_resultados_13v_cuadros_web.xlsx", None, 6, 2, 5),
    2014: excel_col("scpt_2014_resultados_cuadros.xlsx", None, 6, 2, 5),
}
PIB_SCPT = {
    2011: excel_col("scpt_2011_resultados.xls", None, 84, 30),  # M EUR, ordre estandard
    2013: {k: v / 1000 for k, v in excel_col("scpt_resultados_13v_cuadros_web.xlsx", None, 110, 29, 27).items()},
    2014: {k: v / 1000 for k, v in excel_col("scpt_2014_resultados_cuadros.xlsx", None, 110, 29, 27).items()},
}

abs_, rel, revisio = {}, {}, {}
for y, (f, h_abs, h_rel, h_rev) in INFORMES.items():
    L = pdf_text(SC / f)
    abs_[y], _ = taula_territoris(L, h_abs, 4)
    rel[y], _ = taula_territoris(L, h_rel, 4)
    if h_rev:  # revisio de l'any anterior publicada a l'informe de l'any y
        r, _ = taula_territoris(L, h_rev, 5)
        revisio[y - 1] = {c: (v[0], v[3]) for c, v in r.items()}
    if y == 2011:  # l'informe de 2011 compara amb l'SCPT de 2005 (de la Fuente, Barberan i Uriel 2014)
        r, _ = taula_territoris(L, r"Cuadro 14: Saldos relativos regionales, 2011 vs. 2005", 5)
        revisio[2005] = {c: (v[0], v[3]) for c, v in r.items()}
# PIB 2012: no figura al llibre de resultats; s'infereix del saldo relatiu publicat (M EUR / % PIB)
PIB_SCPT[2012] = {c: rel[2012][c][2] / (rel[2012][c][3] / 100) for c in REGIONS_SCPT}
# PIB 2011: el llibre de resultats porta un PIB revisat, entre un 0 i un 3 % mes alt que el que fa servir
# l'informe per als percentatges publicats (Balears: 26.633 M EUR davant ~25.972; -1.483 M EUR son el -5,71 %
# publicat, i no el -5,57 %). Perque els percentatges calculats i els publicats es refereixin al mateix
# PIB, s'infereix el de l'informe: del saldo relatiu (M EUR / % amb dos decimals) o, si aquest es petit,
# del saldo absolut (% amb un decimal), triant el que te menys error d'arrodoniment.
PIB_LLIBRE_2011 = PIB_SCPT[2011]
PIB_SCPT[2011] = {}
for c in REGIONS_SCPT:
    m_rel, p_rel, m_abs, p_abs = rel[2011][c][2], rel[2011][c][3], abs_[2011][c][2], abs_[2011][c][3]
    err_rel = 0.005 / abs(p_rel) if p_rel else 1.0
    err_abs = 0.05 / abs(p_abs) if p_abs else 1.0
    PIB_SCPT[2011][c] = m_rel / (p_rel / 100) if err_rel <= err_abs else m_abs / (p_abs / 100)
assert all(0.9 < PIB_SCPT[2011][c] / PIB_LLIBRE_2011[c] < 1.02 for c in REGIONS_SCPT), PIB_SCPT[2011]

recs_all = []
for y in range(2011, 2015):
    recs = []
    for c in REGIONS_SCPT:
        a_, r_ = abs_[y][c], rel[y][c]
        rv = revisio.get(y, {}).get(c)
        recs.append(dict(
            territori=c, any=y, ingressos_meur=a_[0], despeses_meur=a_[1], saldo_meur=a_[2],
            poblacio=POB_SCPT[y][c], pib_meur=PIB_SCPT[y][c], pub_saldo_pct_pib=a_[3],
            pub_rel_meur=r_[2], pub_rel_pct_pib=r_[3], pub_rel_eur_hab=r_[6],
            pub_rel_rev_meur=rv[0] if rv else None, pub_rel_rev_pct_pib=rv[1] if rv else None,
            edicio_rev=y + 1 if rv else None))
    a_ = abs_[y]["ES"]
    recs.append(dict(territori="ES", any=y, ingressos_meur=a_[0], despeses_meur=a_[1], saldo_meur=a_[2],
                     poblacio=sum(POB_SCPT[y].values()), pib_meur=sum(PIB_SCPT[y].values()),
                     pub_saldo_pct_pib=a_[3]))
    df = completa(pd.DataFrame(recs), REGIONS_SCPT)
    recs_all.append(df)
# 2005: nomes el saldo relatiu (publicat a l'informe SCPT 2011, quadre 14)
r05 = pd.DataFrame([dict(territori=c, any=2005, pub_rel_meur=v[0], pub_rel_pct_pib=v[1],
                         poblacio=sum(padro_mitja(x, 2005) for x in ("CE", "ML")) if c == "CEML"
                         else padro_mitja(c, 2005))
                    for c, v in revisio[2005].items() if c in REGIONS_SCPT])
recs_all.append(r05)
scpt = pd.concat(recs_all, ignore_index=True)
# El saldo neutralitzat per poblacio de l'SCPT es el saldo relatiu oficial publicat AL MATEIX INFORME que
# els ingressos, les despeses, la poblacio i el PIB de l'any (coherencia interna de cada fila). La revisio
# publicada l'any seguent es conserva a pub_rel_rev_* (no se'n publiquen ingressos ni despeses revisats).
m = scpt["pub_rel_meur"].notna()
scpt.loc[m, "n_pob_calc_meur"] = scpt.loc[m, "n_pob_meur"]
scpt.loc[m, "n_pob_meur"] = scpt.loc[m, "pub_rel_meur"]
scpt.loc[m, "n_pob_pct_pib"] = scpt.loc[m, "pub_rel_pct_pib"]
scpt.loc[m, "n_pob_eur_hab"] = scpt.loc[m, "pub_rel_meur"] * 1e6 / scpt.loc[m, "poblacio"]
afegeix("scpt", dict(
    nom="SCPT – Ministeri d'Hisenda", enfocament="carrega_benefici",
    ambit="'Administració central augmentada': gairebé tot el sector públic; el finançament autonòmic "
          "i local hi apareix com a despesa i els tributs cedits com a ingrés",
    anys=[2005, 2014], preus="euros corrents",
    font="Ministerio de Hacienda. Sistema de Cuentas Públicas Territorializadas, informes i llibres de "
         "resultats 2011, 2012, 2013 i 2014. El valor de 2005 és el de de la Fuente, Barberán i Uriel "
         "(2014) recollit a l'informe de 2011.",
    url="https://www.hacienda.gob.es/es-ES/CDI/Paginas/OtraInformacionEconomica/Sistema-cuentas-territorializadas.aspx",
    publicat=["ingressos_meur", "despeses_meur", "saldo_meur", "pub_saldo_pct_pib", "pub_rel_meur",
              "pub_rel_pct_pib", "pub_rel_eur_hab", "pub_rel_rev_meur", "pub_rel_rev_pct_pib", "poblacio"],
    calculat={"n_pob_*": "És el saldo relatiu oficial publicat al mateix informe de l'any; el càlcul propi "
                         "(n_pob_calc_meur) el reprodueix. La revisió de l'any següent és a pub_rel_rev_*",
              "pib_meur": "Llibres de resultats (2013, 2014); 2011 i 2012, el de l'informe, inferit dels saldos publicats (M€ / % del PIB)",
              "altres neutralitzacions": "Càlcul propi a partir del saldo absolut publicat"},
    nota="Ceuta i Melilla s'hi presenten agregades. Hisenda va deixar de publicar l'SCPT després del "
         "exercici 2014.",
), scpt)

# --------------------------------------------------------------------------------------------
# 5. Estimacio propia 2021-2022 amb les dades de base de l'IEF (metodologia SCPT)
# --------------------------------------------------------------------------------------------
import ief_2021_2022 as IEF2122  # noqa: E402

recs = []
for y in (2021, 2022):
    res, _, info = IEF2122.calcula(y)
    df = pd.DataFrame([dict(territori=c, any=y, **v) for c, v in res.items()])
    df["saldo_meur"] = df["despeses_meur"] - df["ingressos_meur"]
    recs.append(completa(df, IEF2122.RC))
afegeix("ief2122", dict(
    nom="Estimació pròpia amb les dades de base de l'IEF (2021-2022)", enfocament="carrega_benefici",
    ambit="'Administració central augmentada' com a l'SCPT (el finançament autonòmic i local hi apareix "
          "com a despesa i els tributs cedits com a ingrés), consolidada amb la UE; només les 15 comunitats "
          "de règim comú i Ceuta i Melilla",
    anys=[2021, 2022], preus="euros corrents",
    font="Instituto de Estudios Fiscales (2024 i 2025). Bases de datos de ingresos, gastos y criterios de "
         "imputación territorial, 2021 i 2022. Complementat amb: liquidació del sistema de finançament "
         "(quota normativa de l'IRPF, inclosa a les mateixes dades de l'IEF), SEPE (despesa en prestacions "
         "d'atur per província), INE (EGATUR, despesa dels turistes internacionals) i SCPT 2014 "
         "(distribució territorial de cada programa).",
    url="https://www.ief.es/investigacion/saldosFiscales.vbhtml",
    publicat=[],
    calculat={"ingressos_meur/despeses_meur": "Càlcul propi: la part que l'IEF regionalitza es manté; la resta "
              "es reparteix amb els criteris de l'SCPT (vegeu METODOLOGIA.md, 5.6). Els béns públics purs (defensa, "
              "relacions exteriors, administració general...), sencers per població, com a l'SCPT. L'ITP de les Balears pagat per "
              "compradors no residents (25 %), per població. L'IRPF, amb la liquidació definitiva "
              "del finançament autonòmic de cada any (FEDEA, quadre A.6). El 2021 s'hi afegeixen, "
              "estimades, les partides de la Seguretat Social que aquell fitxer no inclou",
              "pib_meur/poblacio": "Indicadors del mateix fitxer de criteris de l'IEF (INE)",
              "neutralitzacions": "Càlcul propi, sobre la suma de les 15 comunitats de règim comú i Ceuta i Melilla"},
    nota="Ni oficial ni acadèmica: és un càlcul d'aquesta web. L'IEF només ha publicat les dades de base, "
         "en una «primera fase», sense saldos. No inclou Navarra ni el País Basc, i per això el saldo relatiu "
         "no és idèntic al de l'SCPT (amb les dades de 2014, el de les Balears hi surt 0,3 punts de PIB menys "
         "negatiu). El 2021 és un any de COVID (ERTO, fons extraordinaris). Aquí l'IVA i els impostos especials "
         "es reparteixen segons el consum dels residents; a l'article també hi ha el resultat amb el consum "
         "territorial, allà on es paguen, turistes inclosos (Balears 2022: −7,5% del PIB).",
), pd.concat(recs, ignore_index=True))

# --------------------------------------------------------------------------------------------
# 6. Serie principal de la web: regim comu (15 comunitats + Ceuta i Melilla) amb la metodologia de
#    l'SCPT. 2011-2014: ingressos i despeses oficials de l'SCPT, sense Navarra ni el Pais Basc (nomes
#    canvia el perimetre de la neutralitzacio). 2021-2022: l'estimacio propia de la seccio 5.
# --------------------------------------------------------------------------------------------
_prev = pd.concat(FILES, ignore_index=True)
_cols = ["territori", "any", "ingressos_meur", "despeses_meur", "poblacio", "pib_meur"]
recs = []
for y in (2011, 2012, 2013, 2014, 2021, 2022):
    src = "scpt" if y <= 2014 else "ief2122"
    z = _prev[(_prev.serie == src) & (_prev["any"] == y) & _prev.territori.isin(IEF2122.RC)][_cols].copy()
    assert sorted(z.territori) == sorted(IEF2122.RC), (y, sorted(z.territori))
    z["saldo_meur"] = z["despeses_meur"] - z["ingressos_meur"]
    recs.append(completa(z, IEF2122.RC))
afegeix("rc", dict(
    nom="Sèrie de l'article: règim comú amb la metodologia de l'SCPT (2011-2014 oficial; 2021-2022 estimació pròpia)",
    enfocament="carrega_benefici",
    ambit="'Administració central augmentada' de l'SCPT; 15 comunitats de règim comú i Ceuta i Melilla",
    anys=[2011, 2022], preus="euros corrents",
    font="2011-2014: Ministeri d'Hisenda, Sistema de Cuentas Públicas Territorializadas (ingressos i despeses "
         "per comunitat). 2021-2022: estimació pròpia amb les dades de base de l'IEF (vegeu-ne la fitxa).",
    url="https://www.ief.es/investigacion/saldosFiscales.vbhtml",
    publicat=[],
    calculat={"2011-2014": "Ingressos i despeses oficials de l'SCPT; el saldo neutralitzat es recalcula sense "
              "Navarra ni el País Basc, per tenir el mateix perímetre que el 2021-2022",
              "2021-2022": "Estimació pròpia (sèrie ief2122)"},
    nota="Els dos trams segueixen la mateixa metodologia (de la Fuente, Barberán i Uriel, 2014) i el mateix "
         "perímetre, però el 2011-2014 la imputació la va fer Hisenda i el 2021-2022 aquesta web. Del 2015 al "
         "2020 no hi ha dades. A l'article hi ha també, per a tots els anys, el resultat amb el consum territorial "
         "(IVA, especials i ITP allà on es paguen); per al 2011-2014 és un càlcul propi amb la liquidació del "
         "sistema de finançament.",
    autoria="2011-2014: Ministeri d'Hisenda (SCPT). 2021-2022: càlcul propi d'aquesta web amb dades de l'IEF",
    tipus_autor="institució pública i càlcul propi",
    estatus="2011-2014: dades oficials, perímetre ajustat. 2021-2022: estimació pròpia, no oficial",
    metodologia="de la Fuente, Barberán i Uriel (2014), FEDEA EEE 2014-03",
    dades_base="SCPT (2011-2014); IEF, SEPE i INE (2021-2022)",
), pd.concat(recs, ignore_index=True))

# --------------------------------------------------------------------------------------------
# Fitxa de cada serie: qui l'elabora, quin estatus te la xifra i d'on surten les dades de base
# --------------------------------------------------------------------------------------------
FITXA_IEF = dict(
    autoria="Instituto de Estudios Fiscales (IEF), organisme del Ministeri d'Economia i Hisenda, amb un "
            "grup de treball de diversos organismes de l'Administració Central",
    tipus_autor="institució pública (Govern d'Espanya)",
    estatus="Estimació oficial publicada una sola vegada (any 2005), per mandat parlamentari",
    metodologia="Comissió d'experts sobre metodologia de les balances fiscals (Informe de 2006, publicat per l'IEF el 2008)",
    dades_base="Comptabilitat Nacional (IGAE i INE), sector públic empresarial estatal i fluxos amb la UE",
)
FITXES = {
    "ub2007": dict(
        autoria="Ezequiel Uriel (Universitat de València) i Ramón Barberán (Universitat de Saragossa), publicat per la Fundación BBVA",
        tipus_autor="acadèmic",
        estatus="Estimació acadèmica (no oficial)",
        metodologia="Pròpia dels autors, enfocament càrrega-benefici, inspirada en la literatura i en la "
                    "Comissió d'experts de 2006",
        dades_base="Cuentas de las Administraciones Públicas de la IGAE (comptabilitat nacional) i "
                   "indicadors de repartiment territorial (INE, AEAT, Seguretat Social, etc.)"),
    "bu2018": dict(
        autoria="Ramón Barberán (Universitat de Saragossa) i Ezequiel Uriel (Universitat de València)",
        tipus_autor="acadèmic",
        estatus="Estimació acadèmica (no oficial), article amb revisió per experts a Hacienda Pública Española (IEF)",
        metodologia="La mateixa d'Uriel i Barberán (2007), actualitzada i estesa fins al 2011 a Uriel i Barberán (2015)",
        dades_base="Cuentas de las Administraciones Públicas de la IGAE (comptabilitat nacional) i "
                   "indicadors de repartiment territorial"),
    "scpt": dict(
        autoria="Ministeri d'Hisenda (informes publicats pel Ministeri; part de les dades provenen de la "
                "Secretaria General de Coordinació Autonòmica i Local), amb la metodologia d'Ángel de la "
                "Fuente (FEDEA / IAE-CSIC), Ramón Barberán i Ezequiel Uriel",
        tipus_autor="institució pública (Govern d'Espanya) amb metodologia acadèmica",
        estatus="Estadística oficial: operació inclosa al Pla Estadístic Nacional 2017-2020 (RD 410/2016); "
                "el valor de 2005 és una estimació acadèmica amb la mateixa metodologia",
        metodologia="de la Fuente, Barberán i Uriel (2014), FEDEA EEE 2014-03",
        dades_base="Liquidació dels Pressuposts Generals de l'Estat i de la Seguretat Social, recaptació "
                   "tributària (AEAT i hisendes forals), inversions d'empreses públiques (AENA, ADIF, Ports...) "
                   "i fons europeus"),
    "ief2122": dict(
        autoria="Càlcul propi d'aquesta web a partir de les dades de base de l'Instituto de Estudios Fiscales "
                "(Ministeri d'Hisenda), seguint la metodologia de l'SCPT",
        tipus_autor="càlcul propi",
        estatus="Estimació pròpia, no oficial ni acadèmica: l'IEF ha publicat les dades de base però no cap saldo",
        metodologia="de la Fuente, Barberán i Uriel (2014), adaptada a les dades disponibles (METODOLOGIA.md, 5.6)",
        dades_base="Obligacions i drets reconeguts de l'Estat, organismes, Seguretat Social, mútues, empreses "
                   "públiques inversores i fons europeus, amb la regionalització parcial de l'IEF"),
}
for v in VERSIONS:
    FITXES[f"ief2005_{v}"] = FITXA_IEF
for k, f in FITXES.items():
    SERIES[k].update(f)

# --------------------------------------------------------------------------------------------
# Sortides
# --------------------------------------------------------------------------------------------
tot = pd.concat(FILES, ignore_index=True)
tot["territori_nom"] = tot["territori"].map(lambda c: "Espanya (total)" if c == "ES" else NOM.get(c, c))
cols_ini = ["serie", "any", "territori", "territori_nom"]
tot = tot[cols_ini + [c for c in tot.columns if c not in cols_ini]]
PROCESSED.mkdir(parents=True, exist_ok=True)
tot.sort_values(["serie", "any", "territori"]).to_csv(PROCESSED / "saldos_fiscals.csv", index=False,
                                                       float_format="%.4f")
json.dump(SERIES, open(PROCESSED / "series.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# JSON compacte per a la web
web_cols = ["serie", "any", "territori", "ingressos_meur", "despeses_meur", "poblacio", "pib_meur",
            "saldo_meur", "saldo_pct_pib", "saldo_eur_hab", "iaf"] + [
    f"n_{k}_{u}" for k in ("pob", "pib", "ingr", "desp") for u in ("meur", "pct_pib", "eur_hab")] + [
    "pub_rel_rev_meur", "pub_rel_rev_pct_pib"]
w = tot[[c for c in web_cols if c in tot.columns]]
out = {"series": SERIES, "territoris": {c: n for c, n in NOM.items()}, "columnes": list(w.columns),
       "files": [[None if (isinstance(v, float) and math.isnan(v)) else (round(v, 4) if isinstance(v, float) else v)
                  for v in row] for row in w.itertuples(index=False)]}
out["preus"] = {
    "base": BASE_PREUS,
    "factor": {str(y): round(f, 5) for y, f in sorted(F_2022.items())},
    "descripcio": "Multiplicador per passar d'euros corrents de cada any a euros constants de 2022: P_2022 / P_any, "
                  "amb el deflactor del PIB d'Espanya. 1991-2004: deflactor implicit de Barberan i Uriel (exacte); "
                  "2005-2022: INE, Comptabilitat Regional (PIB a preus corrents i taxa de variacio en volum).",
}
pd.DataFrame({"any": sorted(F_2022), "factor_euros_2022": [round(F_2022[y], 5) for y in sorted(F_2022)],
              "font": ["Barberan i Uriel (deflactor implicit)" if y < 2005 else "INE (deflactor del PIB)" for y in sorted(F_2022)]}
             ).to_csv(PROCESSED / "deflactor_2022.csv", index=False)
(ROOT / "docs" / "data").mkdir(parents=True, exist_ok=True)
json.dump(out, open(ROOT / "docs" / "data" / "saldos.json", "w", encoding="utf-8"), ensure_ascii=False,
          separators=(",", ":"))
import shutil  # noqa: E402
shutil.copy(PROCESSED / "saldos_fiscals.csv", ROOT / "docs" / "data" / "saldos_fiscals.csv")
shutil.copy(PROCESSED / "series.json", ROOT / "docs" / "data" / "series.json")

# Variant per a l'article: IVA i especials amb l'indicador de consum del sistema de financament
# (consum fet al territori, turistes inclosos), com la balança de la Generalitat.
# 2011-2014: ingressos de l'SCPT amb l'IVA, els especials i l'ITP repartits allà on es paguen
# (territorial_2011_2014.py). 2021-2022: estimació pròpia amb la variant iva_territorial.
import territorial_2011_2014 as TERR  # noqa: E402
var = {}
for y in TERR.ANYS:
    z = _prev[(_prev.serie == "scpt") & (_prev["any"] == y) & _prev.territori.isin(IEF2122.RC)][_cols].copy()
    nou, _ = TERR.ingressos_territorials(y, dict(zip(z.territori, z.ingressos_meur)), IEF2122.RC)
    z["ingressos_meur"] = z.territori.map(nou)
    z["saldo_meur"] = z["despeses_meur"] - z["ingressos_meur"]
    df = completa(z, IEF2122.RC).set_index("territori")
    var[y] = {t: dict({u: round(float(df.loc[t, f"n_pob_{u}"]), 4) for u in ("meur", "pct_pib", "eur_hab")},
                      ingressos_meur=round(float(df.loc[t, "ingressos_meur"]), 4),
                      despeses_meur=round(float(df.loc[t, "despeses_meur"]), 4))
              for t in df.index}
for y in (2021, 2022):
    res, _, _ = IEF2122.calcula(y, ("iva_territorial",))
    df = pd.DataFrame([dict(territori=c, any=y, **v) for c, v in res.items()])
    df["saldo_meur"] = df["despeses_meur"] - df["ingressos_meur"]
    df = completa(df, IEF2122.RC).set_index("territori")
    var[y] = {t: dict({u: round(float(df.loc[t, f"n_pob_{u}"]), 4) for u in ("meur", "pct_pib", "eur_hab")},
                      ingressos_meur=round(float(df.loc[t, "ingressos_meur"]), 4),
                      despeses_meur=round(float(df.loc[t, "despeses_meur"]), 4))
              for t in df.index}
json.dump({"descripcio": "Saldo neutralitzat per població (règim comú) amb l'IVA, els impostos especials i l'ITP "
                         "imputats allà on es paguen, turistes inclosos, com la Generalitat. 2011-2014: ingressos "
                         "de l'SCPT amb aquests impostos repartits amb els indicadors de la liquidació del sistema "
                         "de finançament i la recaptació real de l'ITP; 2021-2022: estimació pròpia",
           "anys": var}, open(ROOT / "docs" / "data" / "variant_iva_turistes.json", "w", encoding="utf-8"),
          ensure_ascii=False, separators=(",", ":"))
print(f"{len(tot)} files, {tot.serie.nunique()} series -> {PROCESSED / 'saldos_fiscals.csv'}")

# D'on surt el saldo de les Balears (blocs) i aproximacio amb el perimetre complet: descomposicio_blocs.py
import descomposicio_blocs  # noqa: E402

descomposicio_blocs.main()
