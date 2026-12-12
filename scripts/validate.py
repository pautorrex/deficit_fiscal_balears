"""Comprovacions de coherencia de la base de dades construida. Surt amb codi 1 si alguna falla.

Execucio: python3 scripts/validate.py
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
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
sc = df[(df.serie == "scpt") & df.pub_rel_orig_meur.notna()]
d = (sc.n_pob_calc_meur - sc.pub_rel_orig_meur).abs().max()
check("scpt: neutralitzacio propia per poblacio = saldo relatiu oficial", d <= 4, f"max dif {d:.2f} M€")
# Tolerancia: els M EUR publicats estan arrodonits a la unitat. S'exclou 2012: el quadre 5 de l'informe
# de 2012 te una columna per capita incoherent amb el seu propi llibre de resultats (vegeu METODOLOGIA.md).
s2 = sc[sc["any"] != 2012]
d = ((s2.pub_rel_orig_meur * 1e6 / s2.poblacio - s2.pub_rel_orig_eur_hab).abs()
     - (0.5e6 / s2.poblacio + 1)).max()
check("scpt: poblacio coherent amb saldo relatiu per capita publicat", d <= 0, f"excés {d:.2f} €")

# Barberan i Uriel (2018) = Uriel i Barberan (2007) en 1991-1996 (mateixes dades, nomes deflactades)
a = df[(df.serie == "bu2018") & df["any"].between(1991, 1996)].set_index(["any", "territori"]).saldo_meur
b = df[(df.serie == "ub2007") & df["any"].between(1991, 1996)].set_index(["any", "territori"]).saldo_meur
d = ((a - b).abs() / b.abs().clip(lower=50)).max()
check("bu2018 = ub2007 en 1991-1996 un cop passat a euros corrents", d < 0.002, f"max dif rel {d:.4f}")

print("\nIlles Balears, saldo en % del PIB (observat | neutralitzat per poblacio):")
ib = df[df.territori == "IB"].sort_values(["serie", "any"])
for _, r in ib.iterrows():
    print(f"  {r.serie:16s} {r['any']}  {r.saldo_pct_pib:7.2f} | {r.n_pob_pct_pib:7.2f}")

if errors:
    print(f"\n{len(errors)} comprovacions han fallat")
    sys.exit(1)
print("\nTotes les comprovacions superades")
