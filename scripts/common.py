"""Utilitats compartides: territoris, lectura de PDF i numeros en format espanyol."""
import re
import subprocess
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
MANUAL = ROOT / "data" / "manual"
PROCESSED = ROOT / "data" / "processed"

# Codis ISO 3166-2:ES (sense prefix). "CEML" = Ceuta i Melilla agregades (com fa l'SCPT).
TERRITORIS = [
    ("AN", "Andalusia"), ("AR", "Aragó"), ("AS", "Astúries"), ("IB", "Illes Balears"),
    ("CN", "Canàries"), ("CB", "Cantàbria"), ("CL", "Castella i Lleó"), ("CM", "Castella-la Manxa"),
    ("CT", "Catalunya"), ("VC", "País Valencià"), ("EX", "Extremadura"), ("GA", "Galícia"),
    ("MD", "Madrid"), ("MC", "Múrcia"), ("NC", "Navarra"), ("PV", "País Basc"), ("RI", "La Rioja"),
    ("CE", "Ceuta"), ("ML", "Melilla"), ("CEML", "Ceuta i Melilla"),
]
NOM = dict(TERRITORIS)
FORALS = {"NC", "PV"}

_ALIES = {
    "andalucia": "AN", "aragon": "AR", "asturias": "AS", "principadodeasturias": "AS",
    "baleares": "IB", "illesbalears": "IB", "canarias": "CN", "cantabria": "CB",
    "castillayleon": "CL", "castilla-lamancha": "CM", "cast.-lamancha": "CM", "c.-lamancha": "CM",
    "castillalamancha": "CM", "cataluna": "CT", "valencia": "VC", "comunitatvalenciana": "VC",
    "c.valenciana": "VC", "com.valenciana": "VC", "extremadura": "EX", "galicia": "GA", "madrid": "MD",
    "comunidaddemadrid": "MD", "murcia": "MC", "regiondemurcia": "MC", "navarra": "NC",
    "comunidadforaldenavarra": "NC", "paisvasco": "PV", "larioja": "RI", "rioja": "RI",
    "ceuta": "CE", "ciudaddeceuta": "CE", "melilla": "ML", "ciudaddemelilla": "ML",
    "ceutaymelilla": "CEML", "espana": "ES", "total": "ES", "restodelmundo": "RDM",
    # grafies de l'INE
    "asturias,principadode": "AS", "balears,illes": "IB", "madrid,comunidadde": "MD",
    "murcia,regionde": "MC", "navarra,comunidadforalde": "NC", "rioja,la": "RI",
    "totalnacional": "ES", "castillaylamancha": "CM",
}


def _clau(nom: str) -> str:
    s = unicodedata.normalize("NFKD", nom).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", "", s).lower()


def codi(nom: str):
    """Codi de territori a partir d'un nom en qualsevol de les grafies de les fonts (o None)."""
    return _ALIES.get(_clau(nom))


NUM = r"[–−-]?\d{1,3}(?:\.\d{3})*(?:,\d+)?%?"


def num(s: str) -> float:
    s = s.replace("–", "-").replace("−", "-").rstrip("%").replace(".", "").replace(",", ".")
    return float(s)


def pdf_text(pdf: Path) -> list:
    """Text del PDF amb pdftotext -layout, amb espais estranys normalitzats."""
    out = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, check=True).stdout
    t = out.decode("utf-8", "replace").replace("\t", " ").replace("\r", " ").replace("\xa0", " ")
    return t.split("\n")


def taula_territoris(lines, capcalera_regex, n_min, max_linies=40, inici=0):
    """Cerca la primera linia que coincideix amb capcalera_regex a partir d'`inici` i
    llegeix les files seguents que comencen amb un nom de territori.
    Retorna (dict codi -> llista de numeros, index de la capcalera)."""
    pat = re.compile(capcalera_regex)
    for i in range(inici, len(lines)):
        if pat.search(lines[i]):
            break
    else:
        raise ValueError(f"No trobo la capcalera {capcalera_regex!r}")
    res = {}
    for ln in lines[i + 1:i + 1 + max_linies]:
        m = re.match(r"^\s*(\D+?)\s+(" + NUM + r"(?:\s+" + NUM + r")*)\s*$", ln)
        if not m:
            continue
        c = codi(m.group(1).strip())
        if c is None:
            continue
        vals = [num(x) for x in re.findall(NUM, m.group(2))]
        if len(vals) >= n_min and c not in res:
            res[c] = vals
        if c == "ES" and len(res) >= 19:
            break
    return res, i
