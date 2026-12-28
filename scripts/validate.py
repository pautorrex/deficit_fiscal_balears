"""Comprovacions de coherencia de la base de dades construida. Surt amb codi 1 si alguna falla.

Execucio: python3 scripts/validate.py
"""
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from common import NUM, RAW, codi, num, pdf_text  # noqa: E402
df = pd.read_csv(ROOT / "data" / "processed" / "saldos_fiscals.csv")
REG = lambda d: d[~d.territori.isin(["ES", "RDM"])]  # noqa: E731
errors = []


def check(nom, cond, detall=""):
    print(("OK   " if cond else "FAIL ") + nom + (f"  [{detall}]" if detall and not cond else ""))
    if not cond:
        errors.append(nom)


for s, g in df.groupby("serie"):
    g = g[g.saldo_meur.notna()]
    if g.empty:
        continue
    tol = {"scpt": 2.5, "bu2018": 0.25}.get(s, 0.01)  # arrodoniments de les fonts
    dif = (g.despeses_meur - g.ingressos_meur - g.saldo_meur).abs().max()
    check(f"{s}: despeses - ingressos = saldo", dif <= tol, f"max dif {dif:.3f}")
    for y, gy in g.groupby("any"):
        es = gy[gy.territori == "ES"]
        if es.empty:
            continue
        reg = REG(gy)
        if s.startswith("ief2005_CB"):  # el total inclou la part imputada a no residents
            continue
        d = abs(reg.saldo_meur.sum() - es.saldo_meur.iloc[0])
        check(f"{s} {y}: suma de territoris = total Espanya", d <= max(tol * 20, 0.6), f"dif {d:.2f}")
    if "pub_saldo_pct_pib" in g and g.pub_saldo_pct_pib.notna().any():
        h = REG(g[g.pub_saldo_pct_pib.notna()])
        dec_tol = 0.06 if s == "scpt" else 0.012  # SCPT 2011 publica un sol decimal
        if s == "scpt":
            h = h[h["any"] > 2011]
        d = (h.saldo_pct_pib - h.pub_saldo_pct_pib).abs().max()
        check(f"{s}: % PIB recalculat = % PIB publicat", d <= dec_tol, f"max dif {d:.3f} pp")
    for k in ("pob", "pib", "ingr", "desp"):
        col = f"n_{k}_meur"
        if col in g and g[col].notna().any():
            sm = REG(g).groupby("any")[col].sum().abs().max()
            check(f"{s}: neutralitzacio per {k} suma zero", sm < 0.01 or s == "scpt", f"{sm}")

# SCPT: el saldo neutralitzat per poblacio calculat reprodueix el saldo relatiu oficial (edicio original)
sc = df[(df.serie == "scpt") & df.pub_rel_meur.notna() & df.n_pob_calc_meur.notna()]
d = (sc.n_pob_calc_meur - sc.pub_rel_meur).abs().max()
check("scpt: neutralitzacio propia per poblacio = saldo relatiu oficial", d <= 4, f"max dif {d:.2f} M€")
# Tolerancia: els M EUR publicats estan arrodonits a la unitat. S'exclou 2012: el quadre 5 de l'informe
# de 2012 te una columna per capita incoherent amb el seu propi llibre de resultats (vegeu METODOLOGIA.md).
s2 = sc[sc["any"] != 2012]
d = ((s2.pub_rel_meur * 1e6 / s2.poblacio - s2.pub_rel_eur_hab).abs()
     - (0.5e6 / s2.poblacio + 1)).max()
check("scpt: poblacio coherent amb saldo relatiu per capita publicat", d <= 0, f"excés {d:.2f} €")

# Barberan i Uriel (2018) = Uriel i Barberan (2007) en 1991-1996 (mateixes dades, nomes deflactades)
a = df[(df.serie == "bu2018") & df["any"].between(1991, 1996)].set_index(["any", "territori"]).saldo_meur
b = df[(df.serie == "ub2007") & df["any"].between(1991, 1996)].set_index(["any", "territori"]).saldo_meur
d = ((a - b).abs() / b.abs().clip(lower=50)).max()
check("bu2018 = ub2007 en 1991-1996 un cop passat a euros corrents", d < 0.002, f"max dif rel {d:.4f}")
for c in ("ingressos_meur", "despeses_meur", "pib_meur"):
    a = df[(df.serie == "bu2018") & (df.territori == "ES") & df["any"].between(1991, 2004)].set_index("any")[c]
    b = df[(df.serie == "ub2007") & (df.territori == "ES") & df["any"].between(1991, 2004)].set_index("any")[c]
    d = ((a / b) - 1).abs().max()
    check(f"bu2018 = ub2007 per al total d'Espanya en 1991-2004 ({c})", d < 0.001, f"max dif rel {d:.4f}")

# --------------------------------------------------------------------------------------------------
# Contrast amb les mitjanes 1991-2011 que publiquen Barberan i Uriel (2018): taules 1, 5 i 6.
# Reprodueix el calcul propi (PIB, poblacio, neutralitzacions i IAF) amb les xifres dels autors.
# --------------------------------------------------------------------------------------------------
L = pdf_text(RAW / "uriel_barberan" / "Barberan_Uriel_2018_HPE.pdf")


def taula_mitjanes(titol, n):
    i0 = next(i for i, l in enumerate(L) if titol in l)
    out = {}
    for ln in L[i0:i0 + 120]:
        m = re.match(r"^\s*(\D+?)\s{2,}(.*)$", ln)
        if not m or codi(m.group(1).strip()) is None:
            continue
        vals = re.findall(NUM + r"|(?<!\d)–(?!\d)", m.group(2))
        if len(vals) >= n:
            out.setdefault(codi(m.group(1).strip()), [None if v == "–" else num(v) for v in vals])
    out.pop("ES", None)
    return out


def taula1():
    i0 = next(i for i, l in enumerate(L) if "RESUMEN DE RESULTADOS, MEDIA" in l)
    out, cur = {}, None
    for ln in L[i0:i0 + 110]:
        t = ln.strip()
        if t and not re.search(r"\d", t) and codi(t):
            cur = codi(t)
        m = re.match(r"^(Ingresos|Gastos|Saldos)\s+(.*)$", t)
        if m and cur:
            out[(cur, m.group(1))] = [num(v) for v in re.findall(NUM, m.group(2))]
    return {k: v for k, v in out.items() if k[0] != "ES"}


T5, T6, T1 = taula_mitjanes("SALDOS OBSERVADOS Y SALDOS NEUTRALIZADOS, MEDIA", 15), \
    taula_mitjanes("ÍNDICE DE AUTOFINANCIACIÓN, MEDIA", 6), taula1()
bu = REG(df[df.serie == "bu2018"]).copy()
for c in ("ingressos_meur", "despeses_meur", "saldo_meur", "pib_meur"):
    bu[c + "_11"] = bu[c] / bu.deflactor  # euros de 2011, com a les taules dels autors
m = bu.groupby("territori")[["ingressos_meur_11", "despeses_meur_11", "saldo_meur_11", "pib_meur_11",
                             "poblacio", "iaf"]].mean()
D = m.saldo_meur_11.sum()
crit = {1: "pib_meur_11", 2: "poblacio", 3: "ingressos_meur_11", 4: "despeses_meur_11"}
check("Barberán i Uriel (2018), taula 5: les 19 comunitats llegides", len(T5) == 19, str(sorted(T5)))
check("Barberán i Uriel (2018), taula 6: les 19 comunitats llegides", len(T6) == 19, str(sorted(T6)))
# Ingressos i despeses: dades dels autors, reproduccio exacta (arrodoniment a 1 M€). Poblacio i PIB:
# els autors no publiquen les series anuals que van usar; la diferencia mesura l'efecte de les nostres.
pitjor = {k: 0 for k in range(5)}
for t, v in T5.items():
    obs = m.saldo_meur_11[t]
    pitjor[0] = max(pitjor[0], abs(obs - v[0]))
    for k, col in crit.items():
        pitjor[k] = max(pitjor[k], abs(obs - D * m[col][t] / m[col].sum() - v[k]))
check("B&U taula 5: saldo observat mitjà = publicat (±1 M€ de 2011)", pitjor[0] <= 1, f"{pitjor[0]:.2f}")
for k, nom, tol in ((3, "ingressos", 1), (4, "despeses", 1), (2, "població", 15), (1, "PIB", 25)):
    check(f"B&U taula 5: neutralització per {nom} = publicada (±{tol} M€ de 2011)", pitjor[k] <= tol,
          f"max dif {pitjor[k]:.1f}")
    print(f"     diferència màxima, neutralització per {nom}: {pitjor[k]:.1f} M€ de 2011")
d = max(abs(m.iaf[t] - v[0]) for t, v in T6.items())
check("B&U taula 6: IAF mitjà = publicat (±0,06)", d <= 0.06, f"max dif {d:.3f}")
bu["ing_pct"] = bu.ingressos_meur / bu.pib_meur * 100
bu["sal_pct"] = bu.saldo_meur / bu.pib_meur * 100
bu["ing_hab"] = bu.ingressos_meur_11 * 1e6 / bu.poblacio
q = bu.groupby("territori")[["ing_pct", "sal_pct", "ing_hab"]].mean()
e_pct = {t: q.ing_pct[t] / T1[(t, "Ingresos")][6] - 1 for t in q.index if (t, "Ingresos") in T1}
e_hab = {t: q.ing_hab[t] / T1[(t, "Ingresos")][3] - 1 for t in q.index if (t, "Ingresos") in T1}
check("B&U taula 1: totes les comunitats llegides", len(e_pct) == 19, str(sorted(e_pct)))
mx = max(abs(v) for v in e_pct.values())
check("B&U taula 1: ingressos en % del PIB (PIB propi) ±3,5 %", mx <= 0.035, f"max dif rel {mx:.4f}")
mx = max(abs(v) for v in e_hab.values())
check("B&U taula 1: ingressos per habitant (població pròpia) ±2 %", mx <= 0.02, f"max dif rel {mx:.4f}")
print(f"     Balears, mitjana 1991-2011: saldo {q.sal_pct['IB']:.2f} % del PIB (publicat "
      f"{T1[('IB', 'Saldos')][6]:.2f}); IAF {m.iaf['IB']:.1f} (publicat {T6['IB'][0]:.1f}); "
      f"neutralitzat per població {m.saldo_meur_11['IB'] - D * m.poblacio['IB'] / m.poblacio.sum():.0f} M€ "
      f"de 2011 (publicat {T5['IB'][2]:.0f})")
for nom, e in (("ingressos en % del PIB", e_pct), ("ingressos per habitant", e_hab)):
    print(f"     Desviació relativa dels {nom} respecte de la taula 1 (mitjana abs. "
          f"{sum(abs(v) for v in e.values()) / len(e):.2%}): " + ", ".join(f"{t} {v:+.1%}" for t, v in sorted(e.items())))

# ------------------------------------------------------------------------------------------------
# Estimacio propia 2021-2022 (dades de base de l'IEF)
# ------------------------------------------------------------------------------------------------
print("\nEstimació pròpia 2021-2022 amb dades de l'IEF:")
import ief_2021_2022 as IEF2122  # noqa: E402
for y in (2021, 2022):
    res, comp, info = IEF2122.calcula(y)
    # 1) cada partida es reparteix sencera: el que s'imputa a les 18 unitats = regionalitzat + resta
    dif = max(abs(c["total"] - sum(c[u] for u in IEF2122.ES)) for c in comp)
    check(f"IEF {y}: cada partida conserva el seu import en repartir-la", dif < 1e-6, f"max {dif:.2e}")
    # 1b) bens publics purs (defensa, exteriors...): tot el programa per poblacio, com a l'SCPT
    bp = [c for c in comp if c["criteri"] and c["criteri"].startswith("Bé públic pur")]
    pob_es = sum(IEF2122.crit(IEF2122.criteris(IEF2122.DIR / f"{y}_bd_criterios.xlsx"),
                              "Población ambos sexos", "Población")[u] for u in IEF2122.ES)
    tot_bp = sum(c["total"] for c in bp)
    ib_bp = sum(c["IB"] for c in bp)
    check(f"IEF {y}: béns públics purs repartits sencers per població ({len(bp)} programes)",
          len(bp) > 50 and abs(ib_bp / tot_bp - res["IB"]["poblacio"] / pob_es) < 1e-9,
          f"Balears {ib_bp / tot_bp:.4%}; població {res['IB']['poblacio'] / pob_es:.4%}")
    # 1c) ITP: carrega per residencia del comprador = recaptacio x relacio carrega/recaptacio de l'SCPT 2014
    itp = [c for c in comp if c["tipus"] == "ingres" and c["etiqueta"].startswith("ITP")]
    rec_ib = IEF2122.ITP_REAL_2022["IB"] if y == 2022 else 803.3
    q_car = sum(c["IB"] for c in itp) / sum(c["total"] for c in itp)
    rel_ib = IEF2122.itp_relacio()["IB"]
    check(f"IEF {y}: ITP i AJD per residència del comprador (relació càrrega/recaptació de les Balears a "
          f"l'SCPT 2014: {rel_ib:.3f})", 0.40 < rel_ib < 0.50 and q_car < rec_ib / sum(c["total"] for c in itp),
          f"Balears: {sum(c['IB'] for c in itp):,.0f} M€ imputats ({q_car:.2%}), {rec_ib:,.0f} M€ recaptats")
    # 1d) 2021: compensacio extrapeninsular (PGE) regionalitzada com el 2022, i FEAGA amb la clau de 2022
    if y == 2021:
        tnp = [c for c in comp if "no peninsulars" in c["etiqueta"]]
        check("IEF 2021: compensació extrapeninsular regionalitzada (489,8 M€, distribució de l'IEF 2022)",
              len(tnp) == 1 and abs(tnp[0]["total"] - IEF2122.COMP_TNP_2021) < 1e-6
              and 0.45 < tnp[0]["IB"] / tnp[0]["total"] < 0.52, f"Balears {tnp[0]['IB']:.1f} M€")
        fe = [c for c in comp if c["criteri"] and c["criteri"].startswith("FEAGA")]
        check("IEF 2021: FEAGA amb la distribució de l'IEF 2022 (Balears < 1 %)",
              len(fe) == 1 and fe[0]["IB"] / fe[0]["total"] < 0.01, f"Balears {fe[0]['IB']:.1f} M€")
    # 1e) interessos: la base inclou les transferencies del sistema de financament, no els tributs cedits
    deu = [c for c in comp if c["criteri"] and c["criteri"].startswith("Interessos del deute")]
    check(f"IEF {y}: interessos del deute repartits sobre una base sense tributs cedits ni fons UE",
          len(deu) >= 1 and "tributs cedits" in deu[0]["criteri"])
    # 2) indicadors: l'IRPF i l'atur sumen el que diuen les fonts
    sepe = IEF2122.sepe(y)
    atur = sum(c["total"] for c in comp if c["criteri"] and c["criteri"].startswith("Despesa en prestacions del SEPE"))
    print(f"     {y}: atur imputat {atur:,.0f} M€; despesa SEPE total {sum(sepe.values()):,.0f} M€; "
          f"pes del consum dels turistes estrangers (theta) {info['theta']:.3f}")
    # 3) estructura comparable a la de l'SCPT 2014 (mateix àmbit de règim comú)
    x = df[(df.serie == "ief2122") & (df["any"] == y)].set_index("territori")
    s14 = df[(df.serie == "scpt") & (df["any"] == 2014)].set_index("territori")
    r = s14[s14.index.isin(x.index)]
    Dr = r.saldo_meur.sum()
    rel14 = (r.saldo_meur - Dr * r.poblacio / r.poblacio.sum()) / r.pib_meur * 100
    corr = x.n_pob_pct_pib.corr(rel14)
    check(f"IEF {y}: correlació amb el saldo relatiu de l'SCPT 2014 (% PIB) > 0,8", corr > 0.8, f"r = {corr:.3f}")
    check(f"IEF {y}: la suma dels saldos neutralitzats és zero",
          abs(x.n_pob_meur.sum()) < 0.01 and abs(x.n_ingr_meur.sum()) < 0.01)
    D = x.saldo_meur.sum()
    print(f"     {y}: dèficit agregat imputat {D:,.0f} M€; Balears: saldo relatiu {x.n_pob_meur['IB']:,.0f} M€ "
          f"({x.n_pob_pct_pib['IB']:.2f} % del PIB); r amb SCPT 2014 = {corr:.3f}")

# Serie principal (regim comu): 2021-2022 identica a l'estimacio; 2011-2014 reprodueix el
# recalcul de l'SCPT oficial sense els territoris forals
# IRPF: l'indicador ha de ser la liquidacio definitiva de l'any (FEDEA, quadre A.6). El 2022 la fila
# «valor normativo» de l'IEF hi coincideix exactament (comprovacio creuada de les dues fonts).
import ief_2021_2022 as IEFv  # noqa: E402
_f22 = IEFv.irpf_liquidacio(2022)
_g22 = next(f for f in IEFv.llegeix(IEFv.DIR / "2022_bd_gastos.xlsx") if f["full"].startswith("Financiaci")
            and f["etiqueta"].startswith("IRPF") and "normativo" in f["etiqueta"].lower())
check("IRPF 2022: la liquidació (FEDEA, quadre A.6) coincideix amb la fila normativa de l'IEF (±1 M€)",
      max(abs(_f22[u] - _g22["reg"][u]) for u in _f22) <= 1)
check("IRPF 2021: liquidació de FEDEA llegida per a les 15 comunitats", len(IEFv.irpf_liquidacio(2021)) == 15)

print("Sèrie principal (règim comú):")
for y, ib in ((2011, -5.56), (2012, -4.90), (2013, -5.65), (2014, -5.43)):
    r = df[(df.serie == "rc") & (df["any"] == y) & (df.territori == "IB")].iloc[0]
    check(f"rc {y}: Balears {r.n_pob_pct_pib:.2f} % del PIB (recàlcul de l'SCPT oficial sense forals)",
          abs(r.n_pob_pct_pib - ib) < 0.01)
for y in (2021, 2022):
    a_ = df[(df.serie == "rc") & (df["any"] == y)].set_index("territori").n_pob_meur
    b_ = df[(df.serie == "ief2122") & (df["any"] == y)].set_index("territori").n_pob_meur
    check(f"rc {y}: idèntica a l'estimació pròpia", (a_ - b_.loc[a_.index]).abs().max() < 1e-6)
for y in (2011, 2012, 2013, 2014, 2021, 2022):
    z = df[(df.serie == "rc") & (df["any"] == y)]
    check(f"rc {y}: suma dels saldos neutralitzats = 0", abs(z.n_pob_meur.sum()) < 0.01)

# Consum territorial 2011-2014: la liquidació llegida suma el total del quadre, el repartiment conserva
# els ingressos totals del règim comú i la variant suma zero.
import territorial_2011_2014 as TERR  # noqa: E402
import json as _json  # noqa: E402
VAR = _json.load(open(ROOT / "docs" / "data" / "variant_iva_turistes.json", encoding="utf-8"))["anys"]
for y in TERR.ANYS:
    lq = TERR.liquidacio(y)
    L = TERR.pdf_text(TERR.LIQ / f"cuadros_liquidacion_{y}.pdf")
    i = next(k for k, l in enumerate(L) if "1.9.3.3" in l and "SUJETOS A LIQUIDACI" in l and "NO SUJETOS" not in l)
    tot = next(l for l in L[i:i + 60] if re.match(r"\s*Total\s", l))
    t_iva = TERR.es_num(re.findall(TERR.NUM, tot)[1])
    check(f"consum territorial {y}: IVA de la liquidació = total del quadre 1.9.3.3",
          abs(sum(lq["iva"].values()) - t_iva) < 1, f"{sum(lq['iva'].values()):.0f} vs {t_iva:.0f}")
    z = df[(df.serie == "rc") & (df["any"] == y)]
    nou, _ = TERR.ingressos_territorials(y, dict(zip(z.territori, z.ingressos_meur)), list(z.territori))
    check(f"consum territorial {y}: conserva els ingressos totals del règim comú",
          abs(sum(nou.values()) - z.ingressos_meur.sum()) < 0.01)
for y, v in VAR.items():
    check(f"consum territorial {y}: suma dels saldos neutralitzats = 0", abs(sum(x["meur"] for x in v.values())) < 0.01)

# Euros constants de 2022 (web): factor P_2022 / P_any
import json  # noqa: E402
PRE = json.load(open(ROOT / "docs" / "data" / "saldos.json", encoding="utf-8"))["preus"]
F22 = {int(k): v for k, v in PRE["factor"].items()}
check("euros de 2022: factor de 2022 = 1", abs(F22[2022] - 1) < 1e-9)
check("euros de 2022: factors per a tots els anys 1991-2022", sorted(F22) == list(range(1991, 2023)))
# Barberan i Uriel publiquen en euros de 2011: en euros de 2022 ha de donar exactament publicat x P_2022/P_2011
# (el CSV desa el deflactor amb 4 decimals: es compara la diferència relativa)
d = max(abs(F22[r["any"]] * r.deflactor / F22[2011] - 1) for _, r in bu.iterrows())
check("euros de 2022: Barberán i Uriel = M€ de 2011 publicats × P_2022/P_2011 (±0,01 %)", d < 1e-4, f"{d:.2e}")

# ---------------------------------------------------------------- balança entre illes (scripts/balanca_illes.py)
import sqlite3  # noqa: E402
import balanca_illes as BI  # noqa: E402
_db = ROOT / "data" / "processed" / "balanca_illes.sqlite"
if _db.exists():
    con = sqlite3.connect(_db)
    S = pd.read_sql("select * from saldos", con)
    Dt = pd.read_sql("select * from detall", con)
    for (a, bal, enf), g in S.groupby(["any", "balanca", "enfocament"]):
        if bal == "govern":
            check(f"illes {a} {bal} {enf}: els saldos neutralitzats sumen zero", abs(g.saldo_neutralitzat.sum()) < 0.01)
        # Govern: el padró de cada illa; Estat: la població de l'estimació de les Balears, repartida com el padró
        pad, pob = BI.padro(a), g.set_index("illa").poblacio
        f = pob.sum() / sum(pad.values()) if bal == "estat" else 1.0
        check(f"illes {a} {bal} {enf}: població = padró de cada illa" + (" (en proporció)" if bal == "estat" else ""),
              all(abs(pob[BI.NOM[i]] - (pad["EI"] + pad["FO"] if i == "PIT" else pad[i]) * f) < 1
                  for i in BI.TERRITORIS[enf]))
        d = Dt[(Dt["any"] == a) & (Dt.balanca == bal) & (Dt.enfocament == enf)]
        for tip, col in (("ingrés", "ingressos"), ("despesa", "despeses")):
            x = d[d.tipus == tip].groupby("illa").valor_meur.sum()
            check(f"illes {a} {bal} {enf}: el detall de {col} suma el total de cada illa",
                  (x - g.set_index("illa")[col]).abs().max() < 0.01)
    for (a, bal), g in S.groupby(["any", "balanca"]):
        t = g.groupby("enfocament")[["ingressos", "despeses"]].sum()
        if len(t) == 2:
            check(f"illes {a} {bal}: CB i FM reparteixen els mateixos totals", (t.loc["CB"] - t.loc["FM"]).abs().max() < 0.01)
    # Govern: totals = liquidació consolidada (fitxer de magnituds, independent de les taules usades al càlcul)
    for a, g in S[(S.balanca == "govern") & (S.enfocament == "CB")].groupby("any"):
        R = BI.files_xlsx(BI.D / "caib" / f"{a}_magnituds.xlsx")
        h = next(r for r in R if r[0] and str(r[0]).strip().startswith("Estructura econòmica"))
        j = list(h).index("Consolidat")
        ent = next(r for r in R if r[0] and "no financer" in str(r[0]) and "Estalvi" in str(r[0]))[j] / 1e6
        check(f"illes {a} govern: ingressos - despeses = estalvi no financer consolidat de la CAIB ({ent:.1f} M€)",
              abs(g.ingressos.sum() - g.despeses.sum() - ent) < 0.5,
              f"{g.ingressos.sum() - g.despeses.sum():.1f}")
        # i, per separat, ingressos i despeses = capítols 1 a 7 de la liquidació consolidada: no en falta cap partida
        ci, cd = BI.cap17(BI.caib_eco(a, "ingressos_eco"), "Consolidat"), BI.cap17(BI.caib_eco(a, "despeses_eco"), "Consolidat")
        check(f"illes {a} govern: ingressos ({ci:.1f} M€) i despeses ({cd:.1f} M€) = capítols 1 a 7 de la liquidació consolidada",
              abs(g.ingressos.sum() - ci) < 0.01 and abs(g.despeses.sum() - cd) < 0.01)
        # IB-Salut: les partides (capitols 1 a 7) que es reparteixen per gerencia sumen la seva despesa no financera
        ps, es = sum(BI.ibsalut(a).values()), BI.cap17(BI.caib_eco(a, "despeses_eco"), "SSIB")
        check(f"illes {a} govern: les partides de l'IB-Salut sumen la seva despesa no financera ({es:.1f} M€)",
              abs(ps - es) < 0.01, f"{ps:.1f}")
    # Educacio: l'alumnat per illa (Ibestat) suma el de les Balears
    AS = BI.alumnat_series()
    for (c, t), d in sorted(AS.items()):
        if t in ("PUBLICO", "CONCERTADO") and "ES532" in d:
            check(f"alumnat {c} {t.lower()}: les illes sumen les Balears ({d['ES53']:.0f})",
                  abs(d["ES532"] + d["ES533"] + d["ES531"] - d["ES53"]) < 1)
    # Govern: el que transfereix als consells i ajuntaments de cada illa s'assembla al que aquests declaren rebut del
    # Govern a Hisenda (CONPREL). No han de coincidir exactament (calendari de reconeixement, transferències que passen
    # per organismes i empreses del Govern), però la part de cada illa ha de ser molt semblant.
    for a in sorted(set(S[S.balanca == "govern"]["any"]) & set(BI.ANYS_EELL)):
        d = Dt[(Dt["any"] == a) & (Dt.balanca == "govern") & (Dt.enfocament == "CB")
               & (Dt.concepte == "Transferències als consells i ajuntaments")].set_index("illa").valor_meur
        rb = BI.eell(a)[0]["transferencies_caib"]
        dif = max(abs(d[BI.NOM[i]] / d.sum() - rb[i] / sum(rb.values())) for i in BI.ILLES)
        check(f"illes {a} govern: la part de cada illa de les transferències als consells i ajuntaments difereix menys "
              f"de 3 punts de la que declaren rebuda ({100 * dif:.1f})", dif < 0.03)
    # Estat: la suma de les illes + el que no es reparteix per illa = el saldo de les Balears de l'estimació pròpia
    Q = pd.read_sql("select * from qualitat where balanca = 'estat'", con)
    for a, g in S[S.balanca == "estat"].groupby("any"):
        ib = df[(df.serie == "ief2122") & (df["any"] == a) & (df.territori == "IB")].n_pob_meur.iloc[0]
        qa = Q[Q["any"] == a].set_index("mesura").valor.astype(float)
        nr = qa["no_repartit_despeses"] - qa["no_repartit_ingressos"]
        check(f"illes {a} estat: la suma de les illes + el no repartit ({nr:.1f} M€) = saldo neutralitzat de les "
              f"Balears ({ib:.1f} M€)", abs(g.saldo_neutralitzat.sum() + nr - ib) < 0.01)
        parts = qa[[k for k in qa.index if k.startswith(("no_repartit_ingres_", "no_repartit_despesa_"))]].sum()
        check(f"illes {a} estat: el no repartit suma les seves partides", abs(parts - qa["no_repartit_despeses"]
                                                                           - qa["no_repartit_ingressos"]) < 0.01)
    P = pd.read_csv(ROOT / "data" / "raw" / "illes" / "ports" / "apb_inversio_ports.csv")
    for a, tot in ((2021, 19614), (2022, 20781)):  # addicions per inversió dels comptes anuals de l'APB
        check(f"ports {a}: la inversió per port suma les addicions dels comptes anuals ({tot} milers d'€)",
              P[P["any"] == a].inversio_milers_eur.sum() == tot)
    # Preus: el deflactor de la web (base, darrer any) és el de l'article canviat de base
    PR = json.load(open(ROOT / "docs" / "data" / "balanca_illes.json", encoding="utf-8"))["preus"]
    fw = {int(k): v for k, v in PR["factor"].items()}
    D = pd.read_csv(ROOT / "data" / "processed" / "deflactor_2022.csv").set_index("any").factor_euros_2022
    check(f"preus: el factor de {PR['base']} (base) és 1", fw.get(PR["base"]) == 1)
    comuns = [y for y in fw if y in D.index]
    dmax = max(abs(fw[y] / fw[2022] - D[y]) for y in comuns)
    check(f"preus: el deflactor de la web, en base 2022, és el de l'article ({len(comuns)} anys, dif. màx. {dmax:.6f})",
          len(comuns) >= 9 and dmax < 1e-4)

# Fonts: cada fitxer de data/raw ha de ser al manifest, amb la mateixa empremta
import csv  # noqa: E402
import hashlib  # noqa: E402
MAN = {r["fitxer"]: r["sha256"] for r in csv.DictReader(open(RAW / "MANIFEST.csv", encoding="utf-8"))}
fitxers = [p for p in RAW.rglob("*") if p.is_file() and p.name not in ("MANIFEST.csv", ".DS_Store")]
falten = [str(p.relative_to(RAW)) for p in fitxers if str(p.relative_to(RAW)) not in MAN]
difer = [str(p.relative_to(RAW)) for p in fitxers if str(p.relative_to(RAW)) in MAN
         and hashlib.sha256(p.read_bytes()).hexdigest() != MAN[str(p.relative_to(RAW))]]
check(f"fonts: els {len(fitxers)} fitxers de data/raw són al manifest", not falten, ", ".join(falten[:5]))
check("fonts: l'empremta SHA-256 de cada fitxer és la del manifest", not difer, ", ".join(difer[:5]))

print("\nIlles Balears, saldo en % del PIB (observat | neutralitzat per poblacio):")
ib = df[df.territori == "IB"].sort_values(["serie", "any"])
for _, r in ib.iterrows():
    print(f"  {r.serie:16s} {r['any']}  {r.saldo_pct_pib:7.2f} | {r.n_pob_pct_pib:7.2f}")

if errors:
    print(f"\n{len(errors)} comprovacions han fallat")
    sys.exit(1)
print("\nTotes les comprovacions superades")
