"""Descarrega les dades de l'IRPF per municipi de les Illes Balears de l'Estadistica de declarants de l'IRPF
per municipis de l'AEAT (llocs web estatics "jrubik", una pagina per filtre).

Execucio:  python3 scripts/aeat_irpf_municipis.py 2021 2022   (sense arguments: tots els anys d'ANYS que no hi siguin)
Escriu data/raw/illes/aeat_irpf_municipis_<any>.csv (una fila per municipi, mes la de la provincia i
l'"Agrupacion municipios pequenos-07", que agrega els de menys de 1.000 habitants: tots son de Mallorca).
Els imports son en euros, tal com els publica l'AEAT.
"""
import csv
import html
import re
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import RAW  # noqa: E402

BASE = "https://sede.agenciatributaria.gob.es/AEAT/Contenidos_Comunes/La_Agencia_Tributaria/Estadisticas/Publicaciones/sites/irpfmunicipios/{}/"
# Pagina d'entrada de cada any: des d'aqui se segueixen els menus
ENTRADA = "home.html"
ANYS = range(2013, 2025)
VARS = ["NÚMERO DE DECLARACIONES", "NÚMERO DE HABITANTES", "RENTA BRUTA MEDIA", "RENTA DISPONIBLE MEDIA",
        "RENTAS DEL TRABAJO", "RENTAS DEL CAPITAL MOBILIARIO", "RENTAS DE BIENES INMUEBLES NO AFECTOS A ACTIV. ECONÓMICAS",
        "RENTAS DE ACTIVIDADES ECONÓMICAS", "GANANCIAS PATRIMONIALES NETAS", "RENTAS EXENTAS", "RENTA BRUTA",
        "COTIZACIONES SOCIALES DE LA SEGURIDAD SOCIAL", "CUOTA RESULTANTE DE LA AUTOLIQUIDACIÓN", "RENTA DISPONIBLE"]


# Variables que hi ha tots els anys (les altres, si no hi son, queden en blanc)
OBLIGATORIES = ["NÚMERO DE HABITANTES", "RENTA BRUTA", "RENTAS DEL TRABAJO", "RENTAS DEL CAPITAL MOBILIARIO",
                "RENTAS DE BIENES INMUEBLES NO AFECTOS A ACTIV. ECONÓMICAS", "RENTAS DE ACTIVIDADES ECONÓMICAS",
                "GANANCIAS PATRIMONIALES NETAS", "CUOTA RESULTANTE DE LA AUTOLIQUIDACIÓN"]


def get(url):
    for i in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            return urllib.request.urlopen(req, timeout=120).read().decode("utf-8", "ignore")
        except Exception:
            if i == 3:
                raise
            time.sleep(3 * (i + 1))


def enllacos(s):
    return [(h, html.unescape(re.sub("<[^>]+>", "", t)).strip())
            for h, t in re.findall(r'<a href="((?:jrubik|home)[^"]+)"[^>]*>(.*?)</a>', s, re.S)]


def text(s):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", s, flags=re.S)
    t = html.unescape(re.sub("<[^>]+>", "\n", t))
    return [x.strip() for x in t.split("\n") if x.strip()]


def valors(s):
    L = text(s)
    i = L.index("Esquina") if "Esquina" in L else L.index("NÚMERO DE DECLARACIONES")  # fins al 2016 no hi ha "Esquina"
    out = {}
    for k, v in zip(L[i:], L[i + 1:]):
        if k in VARS and k not in out and re.fullmatch(r"-?[\d.]+", v):
            out[k] = int(v.replace(".", ""))
    falten = set(VARS) - set(out)
    assert not falten & set(OBLIGATORIES), falten
    return {k: out.get(k, "") for k in VARS}


def descarrega(any_):
    b = BASE.format(any_)
    s = get(b + ENTRADA)
    mapa = re.search(r'href="(mapa[^"]+\.html)"', s).group(1)
    s = get(b + mapa)
    amb = next(h for h, t in enllacos(s) if t.startswith("Datos municipales por ámbito territorial"))
    s = get(b + amb)
    nom = ("Balears, Illes", "Illes Balears")  # fins al 2015, "Illes Balears"
    ccaa = next(h for h, t in enllacos(s) if t in nom)
    s = get(b + ccaa)
    # el menu de provincies apareix despres del de comunitats: l'enllac "Balears, Illes" que no es el de la comunitat
    prov = next(h for h, t in enllacos(s) if t in nom and h != ccaa)
    s = get(b + prov)
    files = [dict(codi="07", municipi="Balears, Illes (provincia)", url=b + prov, **valors(s))]
    munis = [(h, t) for h, t in enllacos(s) if re.search(r"-07\d{3}$|pequeños-07$", t)]
    for h, t in munis:
        m = re.match(r"(.*)-(07\d{3}|07)$", t)
        files.append(dict(codi=m.group(2), municipi=m.group(1), url=b + h, **valors(get(b + h))))
        time.sleep(0.2)
    # comprovacio: la suma dels municipis i de l'agrupacio dona el total de la provincia
    for v in ("NÚMERO DE HABITANTES", "CUOTA RESULTANTE DE LA AUTOLIQUIDACIÓN", "RENTA BRUTA"):
        s_m = sum(f[v] for f in files[1:])
        assert abs(s_m - files[0][v]) <= 0.001 * files[0][v], (any_, v, s_m, files[0][v])
    p = RAW / "illes" / f"aeat_irpf_municipis_{any_}.csv"
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(files[0]))
        w.writeheader()
        w.writerows(files)
    print(any_, len(files) - 1, "municipis i agrupacions ->", p)


if __name__ == "__main__":
    for a in sys.argv[1:] or [a for a in ANYS if not (RAW / "illes" / f"aeat_irpf_municipis_{a}.csv").exists()]:
        try:
            descarrega(int(a))
        except Exception as e:  # p. ex., un any encara no publicat
            print(a, "no descarregat:", repr(e)[:200])
