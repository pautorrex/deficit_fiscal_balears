"""D'on surt el saldo de les Balears: contribucio de cada bloc d'ingressos i de despeses al saldo
neutralitzat per poblacio (regim comu), SCPT 2013-2014 i estimacio propia 2021-2022. I una aproximacio
del saldo de 2021-2022 amb el perimetre complet de l'SCPT (amb Navarra i el Pais Basc).

Execucio: python3 scripts/descomposicio_blocs.py   (despres de build_dataset.py)
Surten: data/processed/descomposicio_balears.csv i data/processed/perimetre_foral.csv

Contribucio d'un bloc X = X(Balears) - s x X(regim comu), on s es la part de les Balears en la
poblacio del regim comu; en % del PIB de les Balears. Els ingressos hi entren amb signe negatiu. La suma
de tots els blocs es el saldo neutralitzat de la serie "rc".
"""
import csv
import re
import sys
from pathlib import Path

import openpyxl
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PROCESSED, RAW  # noqa: E402
import ief_2021_2022 as IEF  # noqa: E402

RC = IEF.RC
FITXER = {2013: "scpt_resultados_13v_cuadros_web.xlsx", 2014: "scpt_2014_resultados_cuadros.xlsx"}

# (bloc, tipus, files de l'SCPT: codi o inici de l'etiqueta)
BLOCS = [
    ("IRPF", "ingrés", ["I111", "I211"]),
    ("IVA", "ingrés", ["I121"]),
    ("Impostos especials i electricitat", "ingrés", ["I122", "I123", "I222"]),
    ("ITP i AJD", "ingrés", ["I127", "I227"]),
    ("Impost de societats", "ingrés", ["I112", "I212"]),
    ("Cotitzacions socials", "ingrés", ["I400"]),
    ("Tributs municipals i propis de les comunitats", "ingrés", ["I300", "I250"]),
    ("Resta d'ingressos", "ingrés", None),
    ("Finançament autonòmic", "despesa", ["2.1."]),
    ("Finançament local", "despesa", ["2.2."]),
    ("Béns públics purs (defensa, exteriors...)", "despesa", ["G1."]),
    ("Protecció social (pensions, atur...)", "despesa", ["G3."]),
    ("Ajudes regionals: transport i energia", "despesa", ["2.4."]),
    ("Interessos del deute", "despesa", ["5. Intereses"]),
    ("Resta de despesa", "despesa", None),
]
TOTALS = {"ingrés": "total ingresos reales", "despesa": "G: TOTAL GASTO"}


def scpt(any_):
    """{etiqueta o codi: {unitat: M EUR}} del full Gasto_o_ing_total."""
    wb = openpyxl.load_workbook(RAW / "hacienda_scpt" / FITXER[any_], data_only=True, read_only=True)
    ws = next(w for w in wb.worksheets if re.match(r"Gasto.o.ing.total", w.title))
    out, cols = {}, None
    for r in ws.iter_rows(values_only=True):
        v = [x for x in r if x is not None]
        if v and v[0] == "An":
            cols = v
            continue
        if cols is None or not v or not isinstance(v[0], str):
            continue
        nums = [x for x in v if isinstance(x, (int, float))]
        if len(nums) < 18:
            continue
        clau = v[0].strip()
        out.setdefault(clau, {IEF.SCPT_COL[c]: x / 1000 for c, x in zip(cols[:18], nums[:18])})
    return out


def contribucions(files, pob):
    """files: {bloc: {unitat: M EUR}}; retorna {bloc: contribucio en M EUR}."""
    s = pob["IB"] / sum(pob[u] for u in RC)
    return {b: d.get("IB", 0.0) - s * sum(d.get(u, 0.0) for u in RC) for b, d in files.items()}


def blocs_scpt(any_):
    o = scpt(any_)
    files = {}
    for tipus in ("ingrés", "despesa"):
        tot = o[TOTALS[tipus]]
        acc = {u: 0.0 for u in tot}
        for bloc, t, claus in BLOCS:
            if t != tipus:
                continue
            if claus is None:
                d = {u: tot[u] - acc[u] for u in tot}
            else:
                d = {u: 0.0 for u in tot}
                for k in claus:
                    fila = next(v for c, v in o.items() if c == k or c.startswith(k))
                    for u in d:
                        d[u] += fila[u]
                for u in acc:
                    acc[u] += d[u]
            files[bloc] = {u: (-1 if tipus == "ingrés" else 1) * x for u, x in d.items()}
    return files


def blocs_propis(any_):
    _, comp, _ = IEF.calcula(any_)
    ES = IEF.ES

    def bloc(c):
        e, f, cr = c["etiqueta"].lower(), c["full"], c["criteri"] or ""
        if c["tipus"] == "ingres":
            if f.startswith(("Seguridad", "Mutuas")) or re.search(r"sepe|fogasa|muface|mugeju|isfas|derechos pasivos", e):
                return "Cotitzacions socials"
            if e.startswith("irpf"):
                return "IRPF"
            if e.startswith("iva"):
                return "IVA"
            if e.startswith(("alcohol", "productos interm", "cerveza", "tabaco", "hidrocarburos", "electricidad")):
                return "Impostos especials i electricitat"
            if e.startswith("itp"):
                return "ITP i AJD"
            if "sociedades" in e:
                return "Impost de societats"
            return "Resta d'ingressos"
        if f.startswith("Financiación CCAA"):
            return "Finançament autonòmic"
        if f.startswith("Financiación EELL"):
            return "Finançament local"
        if cr.startswith("Bé públic"):
            return "Béns públics purs (defensa, exteriors...)"
        if (f.startswith(("Seguridad", "Mutuas")) or cr.startswith(("Despesa en prestacions del SEPE",
                                                                   "Distribució de les classes passives"))):
            return "Protecció social (pensions, atur...)"
        if re.search(r"\b441[nop]\b|\b425a\b", e) or "no peninsulars" in e:
            return "Ajudes regionals: transport i energia"
        if cr.startswith("Interessos"):
            return "Interessos del deute"
        return "Resta de despesa"

    files = {b: {u: 0.0 for u in ES} for b, _, _ in BLOCS}
    for c in comp:
        signe = -1 if c["tipus"] == "ingres" else 1
        for u in ES:
            files[bloc(c)][u] += signe * c[u]
    return files


def main():
    df = pd.read_csv(PROCESSED / "saldos_fiscals.csv")
    files_out, totals = [], {}
    cols = []
    for any_, font in ((2013, "SCPT"), (2014, "SCPT"), (2021, "Estimació pròpia"), (2022, "Estimació pròpia")):
        rc = df[(df.serie == "rc") & (df["any"] == any_)].set_index("territori")
        pob = rc.poblacio.to_dict()
        pib = rc.pib_meur["IB"]
        files = blocs_scpt(any_) if font == "SCPT" else blocs_propis(any_)
        ct = contribucions(files, pob)
        total = sum(ct.values())
        assert abs(total - rc.n_pob_meur["IB"]) < 2, (any_, total, rc.n_pob_meur["IB"])
        cols.append((any_, font, ct, pib, total))
    with open(PROCESSED / "descomposicio_balears.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["bloc", "tipus"] + [f"{a}_pct_pib" for a, *_ in cols] + [f"{a}_meur" for a, *_ in cols])
        for bloc, tipus, _ in BLOCS:
            w.writerow([bloc, tipus] + [round(ct[bloc] / pib * 100, 2) for _, _, ct, pib, _ in cols]
                       + [round(ct[bloc], 1) for _, _, ct, _, _ in cols])
        for tipus in ("ingrés", "despesa"):
            w.writerow([f"Total {tipus}s".replace("ingréss", "ingressos").replace("despesas", "despeses"), tipus]
                       + [round(sum(ct[b] for b, t, _ in BLOCS if t == tipus) / pib * 100, 2) for _, _, ct, pib, _ in cols]
                       + [round(sum(ct[b] for b, t, _ in BLOCS if t == tipus), 1) for _, _, ct, _, _ in cols])
        w.writerow(["Saldo neutralitzat (sèrie rc)", ""] + [round(t / pib * 100, 2) for _, _, _, pib, t in cols]
                   + [round(t, 1) for *_, t in cols])
    print(open(PROCESSED / "descomposicio_balears.csv", encoding="utf-8").read())

    # ---------------------------------------------------------------- perimetre complet (amb els forals)
    # Al 2011-2014, l'excés del saldo per habitant de Navarra i el Pais Basc sobre la mitjana del regim comu,
    # en proporcio al PIB per habitant d'Espanya. S'aplica el minim i el maxim al 2021-2022.
    sc = df[df.serie == "scpt"]
    exc = {}
    for y in range(2011, 2015):
        x = sc[(sc["any"] == y)].set_index("territori")
        rcx = x.loc[[u for u in RC if u in x.index]]
        fx = x.loc[["NC", "PV"]]
        mitj = rcx.saldo_meur.sum() / rcx.poblacio.sum()
        pibpc = x.loc["ES", "pib_meur"] / x.loc["ES", "poblacio"]
        exc[y] = (fx.saldo_meur.sum() / fx.poblacio.sum() - mitj) / pibpc
    with open(PROCESSED / "perimetre_foral.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["any", "rc_pct_pib", "complet_exces_min_pct_pib", "complet_exces_max_pct_pib", "exces_foral_min",
                    "exces_foral_max"])
        for y in (2021, 2022):
            x = df[(df.serie == "rc") & (df["any"] == y)].set_index("territori")
            C = IEF.criteris(IEF.DIR / f"{y}_bd_criterios.xlsx")
            POB = IEF.crit(C, "Población ambos sexos", "Población")
            PIB = IEF.crit(C, "PIB")
            pob_for = POB["NC"] + POB["PV"]
            pob_es = sum(POB[u] for u in IEF.ES)
            pibpc = sum(PIB[u] for u in IEF.ES) / 1000 / pob_es
            D_rc, pob_rc = x.saldo_meur.sum(), x.poblacio.sum()
            vals = []
            for e in (min(exc.values()), max(exc.values())):
                s_for = pob_for * (D_rc / pob_rc + e * pibpc)
                D = D_rc + s_for
                ib = x.loc["IB"]
                vals.append((ib.saldo_meur - D * ib.poblacio / (pob_rc + pob_for)) / ib.pib_meur * 100)
            w.writerow([y, round(x.n_pob_pct_pib["IB"], 2), round(max(vals), 2), round(min(vals), 2),
                        round(min(exc.values()), 4), round(max(exc.values()), 4)])
    print({y: round(v, 4) for y, v in exc.items()})
    print(open(PROCESSED / "perimetre_foral.csv", encoding="utf-8").read())


if __name__ == "__main__":
    main()
