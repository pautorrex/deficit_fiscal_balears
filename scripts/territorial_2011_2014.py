"""Criteri del consum territorial per al 2011-2014 (sèrie "rc", règim comú).

L'SCPT d'Hisenda imputa l'IVA, els impostos especials i l'ITP i AJD segons el consum i les compres
d'habitatge dels residents (criteri del consum dels residents); el que paguen els turistes i compradors
estrangers es reparteix per població. Amb el criteri del consum territorial, el de la balança de la
Generalitat, aquests impostos compten allà on es paguen. Aquí es manté l'import total que l'SCPT imputa a
les comunitats de règim comú (i Ceuta i Melilla) i se'n canvia només el repartiment:

  - IVA: rendiment definitiu de la cessió de l'IVA de la liquidació del sistema de finançament de l'any
    (índex de consum territorial certificat per l'INE). Canàries, Ceuta i Melilla: zero, com al 2021-2022.
  - Impostos especials (sense electricitat): rendiment definitiu de la liquidació (alcohol, productes
    intermedis, cervesa, tabac i hidrocarburs; índexs de consum, vendes i lliuraments). Ceuta i Melilla
    conserven la part que els dona l'SCPT.
  - ITP i AJD: recaptació real de cada comunitat (de la Fuente, quadre A.4.b de les notes sobre la
    liquidació de cada any). Del 2013 no s'ha trobat el desglossament: es fa servir la mitjana dels pesos
    del 2012 i el 2014. Ceuta i Melilla conserven la part de l'SCPT.

Fonts: Ministeri d'Hisenda, liquidacions del sistema de finançament 2011-2014 (Cuadros, 1.8.2 i 1.9.3.3);
SCPT, llibres de resultats (files I121, I122 i I127); de la Fuente (2013, 2014 i 2016).
"""
import re
from pathlib import Path

import pandas as pd

from common import pdf_text

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
LIQ = RAW / "hacienda_liquidacions"
ANYS = (2011, 2012, 2013, 2014)

NOM_HAC = {"Cataluña": "CT", "Galicia": "GA", "Andalucía": "AN", "Principado de Asturias": "AS",
           "Cantabria": "CB", "La Rioja": "RI", "Región de Murcia": "MC", "C. Valenciana": "VC",
           "Aragón": "AR", "Castilla-La Mancha": "CM", "Canarias": "CN", "Extremadura": "EX",
           "Illes Balears": "IB", "Madrid": "MD", "Castilla y León": "CL"}
NOM_FEDEA = {"Cataluña": "CT", "Galicia": "GA", "Andalucía": "AN", "Asturias": "AS", "Cantabria": "CB",
             "La Rioja": "RI", "Murcia": "MC", "Valencia": "VC", "Aragón": "AR", "C-Mancha": "CM",
             "Canarias": "CN", "Extremadura": "EX", "Baleares": "IB", "Madrid": "MD", "Cast. y León": "CL"}
CCAA = list(NOM_HAC.values())
SCPT_COL = {"An": "AN", "Ar": "AR", "As": "AS", "Ba": "IB", "Cana": "CN", "Cnt": "CB", "CyL": "CL",
            "C-M": "CM", "Cat": "CT", "Va": "VC", "Ex": "EX", "Ga": "GA", "Ma": "MD", "Mu": "MC",
            "Na": "NC", "PV": "PV", "Ri": "RI", "CyMel": "CEML"}
SCPT_FITXER = {2011: "scpt_2011_resultados.xls", 2012: "scpt_2012_resultados.xls",
               2013: "scpt_resultados_13v_cuadros_web.xlsx", 2014: "scpt_2014_resultados_cuadros.xlsx"}
ITP_FEDEA = {2011: "delafuente_liq2011_iae.pdf", 2012: "bbva_wp14-22_liq2012.pdf", 2014: "eee2016-28.pdf"}

NUM = r"(-?[\d.]+,\d+)"
es_num = lambda s: float(s.replace(".", "").replace(",", "."))  # noqa: E731


def _files(L, inici, n, col, fi=60):
    """Files de les 15 comunitats d'un quadre de la liquidació (miles d'euros): valor de la columna col."""
    out = {}
    for l in L[inici:inici + fi]:
        for nom, c in NOM_HAC.items():
            m = re.match(r"\s*" + re.escape(nom) + r"\s+" + r"\s+".join([NUM] * n) + r"\s*$", l)
            if m and c not in out:
                out[c] = es_num(m.group(col + 1))
    assert set(out) == set(CCAA), (inici, sorted(set(CCAA) - set(out)))
    return out


def liquidacio(any_):
    """{'iva': {...}, 'iiee': {...}} en milers d'euros: rendiments definitius de la liquidació de l'any.
    Impostos especials sense electricitat (II.EE. del quadre 1.9.3.3 menys el quadre 1.8.2)."""
    L = pdf_text(LIQ / f"cuadros_liquidacion_{any_}.pdf")
    i = next(k for k, l in enumerate(L) if "1.9.3.3" in l and "SUJETOS A LIQUIDACI" in l and "NO SUJETOS" not in l)
    iva = _files(L, i, 4, 1)
    iiee = _files(L, i, 4, 2)
    e = next(k for k, l in enumerate(L) if "1.8.2" in l and "ELECTRICIDAD" in l)
    elec = _files(L, e, 4, 1)  # (1) índex, (2) valor definitiu, (3) entregues a compte, (4) liquidació
    return {"iva": iva, "iiee": {c: iiee[c] - elec[c] for c in CCAA}}


def itp_real(any_):
    """Recaptació real de l'ITP i AJD per comunitat (M EUR), quadre A.4.b de de la Fuente."""
    L = pdf_text(RAW / "fedea" / ITP_FEDEA[any_])
    i = next(k for k, l in enumerate(L) if "Recaudación real" in l and "extra" in l)
    out, tot = {}, None
    for l in L[i:i + 30]:
        for nom, c in NOM_FEDEA.items():
            m = re.match(r"\s*" + re.escape(nom) + r"\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", l)
            if m and c not in out:
                out[c] = float(m.group(4).replace(".", ""))
        m = re.match(rf"\s*Total {any_}\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", l)
        if m:
            tot = float(m.group(4).replace(".", ""))
    assert set(out) == set(CCAA) and abs(sum(out.values()) - tot) <= 8, (any_, out, tot)
    return out


def itp_pesos(any_):
    if any_ == 2013:  # sense desglossament publicat: mitjana dels pesos del 2012 i el 2014
        a, b = quotes(itp_real(2012), CCAA), quotes(itp_real(2014), CCAA)
        return {c: (a[c] + b[c]) / 2 for c in CCAA}
    return quotes(itp_real(any_), CCAA)


def scpt_impostos(any_):
    """{'I121'|'I122'|'I127': {codi: M EUR}} imputats per l'SCPT (llibre de resultats de l'any)."""
    x = pd.ExcelFile(RAW / "hacienda_scpt" / SCPT_FITXER[any_])
    sh = next(s for s in x.sheet_names if re.match(r"Gasto.o.ing.total", s))
    d = x.parse(sh, header=None)
    h = next(i for i in range(len(d)) if "CyMel" in [str(v).strip() for v in d.iloc[i].values])
    cols = {j: SCPT_COL[str(v).strip()] for j, v in enumerate(d.iloc[h].values) if str(v).strip() in SCPT_COL}
    out = {}
    for i in range(h, len(d)):
        cel = [str(v).strip() for v in d.iloc[i].values[:3]]
        for k in ("I121", "I122", "I127"):
            if k in cel and k not in out:
                out[k] = {c: float(d.iat[i, j]) / 1000 for j, c in cols.items()}
    assert set(out) == {"I121", "I122", "I127"}, (any_, out.keys())
    return out


def quotes(v, regions):
    s = sum(v.get(r, 0.0) for r in regions)
    return {r: v.get(r, 0.0) / s for r in regions}


def ingressos_territorials(any_, ingressos, rc):
    """Ingressos de les comunitats de rc amb l'IVA, els especials i l'ITP repartits allà on es paguen.
    ingressos: {codi: M EUR} de l'SCPT. Retorna (ingressos nous, detall per impost)."""
    sc = scpt_impostos(any_)
    lq = liquidacio(any_)
    nou = dict(ingressos)
    detall = {}
    for k, pes in (("I121", quotes(lq["iva"], rc)),
                   ("I122", None),
                   ("I127", None)):
        tot = sum(sc[k][r] for r in rc)
        if k == "I121":
            q = pes  # Canàries, Ceuta i Melilla: zero (no hi ha IVA)
        else:
            base = quotes(lq["iiee"], CCAA) if k == "I122" else itp_pesos(any_)
            p_ceml = sc[k]["CEML"] / tot  # Ceuta i Melilla conserven la part de l'SCPT
            q = {r: base.get(r, 0.0) * (1 - p_ceml) for r in rc}
            q["CEML"] = p_ceml
        for r in rc:
            nou[r] += tot * q[r] - sc[k][r]
        detall[k] = {r: (sc[k][r], tot * q[r]) for r in rc}
    return nou, detall


if __name__ == "__main__":
    rc = CCAA + ["CEML"]
    for y in ANYS:
        lq = liquidacio(y)
        sc = scpt_impostos(y)
        print(y, "IVA liq IB %.1f%%" % (100 * quotes(lq["iva"], rc)["IB"]),
              "SCPT IB %.1f%%" % (100 * sc["I121"]["IB"] / sum(sc["I121"][r] for r in rc)),
              "| IIEE liq IB %.1f%%" % (100 * quotes(lq["iiee"], CCAA)["IB"]),
              "SCPT IB %.1f%%" % (100 * sc["I122"]["IB"] / sum(sc["I122"][r] for r in rc)),
              "| ITP real IB %.1f%%" % (100 * itp_pesos(y)["IB"]),
              "SCPT IB %.1f%%" % (100 * sc["I127"]["IB"] / sum(sc["I127"][r] for r in rc)))
