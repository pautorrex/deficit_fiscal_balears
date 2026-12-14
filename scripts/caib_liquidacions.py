"""Descarrega la liquidacio del pressupost de la CAIB de cada any (web d'estadistiques pressupostaries del Govern).

Execucio:  python3 scripts/caib_liquidacions.py            # els anys d'ANYS que no hi siguin
           python3 scripts/caib_liquidacions.py 2022 2023
           python3 scripts/caib_liquidacions.py --nomes partides_ssib 2014 2015   # nomes un fitxer
Escriu data/raw/illes/caib/<any>_<fitxer>.xlsx (o .xls, segons el format original):
  magnituds          principals magnituds pressupostaries del sector public administratiu consolidat
  ingressos_eco      drets reconeguts per classificacio economica (consolidat)
  despeses_eco       obligacions reconegudes per classificacio economica (consolidat)
  partides_agib      totes les partides de despesa de l'Administracio general (amb el codi territorial)
  ibsalut_organica   obligacions de l'IB-Salut per centre gestor (gerencies)
  partides_ssib      totes les partides de despesa de l'IB-Salut (centre gestor, codi territorial i concepte)
"""
import html
import re
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import RAW  # noqa: E402

WEB = "https://www.caib.es/sites/estadistiques/ca/{}/"
# Pagina de la liquidacio de cada any (el nom de la pagina no segueix cap patro)
PAGINA = {2014: "2014", 2015: "2015", 2016: "2016_0", 2017: "2017_0", 2018: "liquidacio_2018", 2019: "2019p",
          2020: "2020_0_0", 2021: "2021_0_0", 2022: "2022_0_0", 2023: "2023_0_0", 2024: "2024_0", 2025: "2025_0"}
ANYS = sorted(PAGINA)
# Errades d'enllac de la web: el 2016, l'estructura organica de les despeses de l'IB-Salut enllaca la dels ingressos
CORRECCIONS = {(2016, "ibsalut_organica"):
               "https://www.caib.es/sites/estadistiques/ca/2016_0/archivopub.do?ctrl=MCRST5726ZI236975&id=236975"}
DIR = RAW / "illes" / "caib"


def get(url, binari=False):
    for i in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            b = urllib.request.urlopen(req, timeout=180).read()
            return b if binari else b.decode("utf-8", "replace")
        except Exception:
            if i == 3:
                raise
            time.sleep(3 * (i + 1))


def enllacos(any_):
    """{(seccio, part, titol): url}: seccio I-IV, part '', INGRESSOS o DESPESES."""
    t = get(WEB.format(PAGINA[any_]))
    t = re.sub(r"<script.*?</script>", "", t, flags=re.S)
    t = re.sub(r'<a [^>]*href="([^"]*archivopub\.do\?ctrl=[A-Z0-9]+&(?:amp;)?id=\d+)"[^>]*>', r"\n[[\1]] ", t)
    L = [x.strip() for x in html.unescape(re.sub(r"<[^>]+>", "\n", t)).split("\n") if x.strip()]
    i = next(k for k, x in enumerate(L) if re.match(r"LIQUIDACI\S+ (DEL )?PRESSUPOST\S* \d{4}", x.upper()))
    assert str(any_) in L[i], (any_, L[i])
    out, sec, part = {}, None, ""
    for x in L[i + 1:]:
        m = re.match(r"(I|II|III|IV)\. ", x)
        if m:
            sec, part = m.group(1), ""
            continue
        if re.match(r"\d\. ?(INGRESSOS|DESPESES)", x.upper()):
            part = "INGRESSOS" if "INGRESSOS" in x.upper() else "DESPESES"
            continue
        m = re.match(r"\[\[(.*?)\]\] (.*)", x)
        if m and sec:
            u = m.group(1).strip()
            u = u if u.startswith("http") else "https://www.caib.es/sites/estadistiques/ca/" + PAGINA[any_] + "/" + u
            out.setdefault((sec, part, m.group(2).lower()), u.replace("&amp;", "&"))
        if x.startswith("Informació actualitzada"):
            break
    return out


def tria(E, sec, part, *paraules):
    c = [u for (s, p, t), u in E.items() if s == sec and p == part and all(w in t for w in paraules)]
    assert len(c) >= 1, (sec, part, paraules, [k for k in E if k[0] == sec])
    return c[0]


def descarrega(any_, noms=None):
    E = enllacos(any_)
    fitxers = {
        "magnituds": tria(E, "I", "", "magnituds"),
        "ingressos_eco": tria(E, "I", "INGRESSOS", "econ"),
        "despeses_eco": tria(E, "I", "DESPESES", "econ"),
        "partides_agib": tria(E, "II", "DESPESES", "partides"),
        "ibsalut_organica": tria(E, "IV", "DESPESES", "org"),
        "partides_ssib": tria(E, "IV", "DESPESES", "partides"),
    }
    if noms:
        fitxers = {k: v for k, v in fitxers.items() if k in noms}
    DIR.mkdir(parents=True, exist_ok=True)
    for nom, u in fitxers.items():
        u = CORRECCIONS.get((any_, nom), u)
        b = get(u, binari=True)
        ext = "xlsx" if b[:2] == b"PK" else "xls" if b[:4] == b"\xd0\xcf\x11\xe0" else None
        assert ext, (any_, nom, u, b[:40])
        (DIR / f"{any_}_{nom}.{ext}").write_bytes(b)
        print(any_, nom, ext, len(b), u)


if __name__ == "__main__":
    arg, noms = sys.argv[1:], None
    if arg[:1] == ["--nomes"]:
        noms, arg = {arg[1]}, arg[2:]
    for a in arg or [a for a in ANYS if not list(DIR.glob(f"{a}_magnituds.*"))]:
        descarrega(int(a), noms)
