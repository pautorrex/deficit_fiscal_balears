"""Descarrega les liquidacions dels pressuposts de les entitats locals de les Illes Balears (consells insulars,
ajuntaments, mancomunitats i entitats locals menors) de la base de dades CONPREL del Ministeri d'Hisenda.

Execucio:  python3 scripts/conprel_eell.py            # els anys d'ANYS que no hi siguin
           python3 scripts/conprel_eell.py 2022
Necessita mdbtools (mdb-export) per llegir la base de dades Access de cada any (uns 50 MB comprimits, tot Espanya).
Escriu, nomes amb les entitats de les Balears (codi que comenca per 07):
  data/raw/illes/conprel/<any>_inventari.csv        entitats (id de l'entitat principal, codi, nom, poblacio, estat
                                                     de la informacio: C = completa, N = no enviada...)
  data/raw/illes/conprel/<any>_economica_cons.csv   ingressos (I) i despeses (G) per classificacio economica,
                                                     consolidats per entitat principal (amb els seus organismes);
                                                     importer = drets / obligacions reconeguts nets, en euros
"""
import csv
import io
import subprocess
import sys
import tempfile
import time
import urllib.request
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import RAW  # noqa: E402

URL = ("https://serviciostelematicosext.hacienda.gob.es/SGFAL/CONPREL/Consulta/DescargaFichero"
       "?CCAA=&TipoDato=Liquidaciones&Ejercicio={}&TipoPublicacion=Access")
ANYS = range(2014, 2025)
DIR = RAW / "illes" / "conprel"


def export(db, taula):
    out = subprocess.run(["mdb-export", str(db), taula], capture_output=True, check=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(out)))


def descarrega(any_):
    with tempfile.TemporaryDirectory() as tmp:
        z = Path(tmp) / "liq.zip"
        for i in range(4):
            try:
                req = urllib.request.Request(URL.format(any_), headers={"User-Agent": "Mozilla/5.0"})
                z.write_bytes(urllib.request.urlopen(req, timeout=900).read())
                break
            except Exception:
                if i == 3:
                    raise
                time.sleep(10 * (i + 1))
        with zipfile.ZipFile(z) as f:
            nom = next(n for n in f.namelist() if n.lower().endswith((".accdb", ".mdb")))
            f.extract(nom, tmp)
        z.unlink()
        db = Path(tmp) / nom
        inv = [{k: v.strip() for k, v in r.items()} for r in export(db, "tb_inventario")
               if r["codbdgel"].startswith("07")]
        ids = {r["id"] for r in inv}
        eco = [{k: v.strip() for k, v in r.items()} for r in export(db, "tb_economica_cons") if r["id"] in ids]
    DIR.mkdir(parents=True, exist_ok=True)
    for nom, rows in (("inventari", inv), ("economica_cons", eco)):
        with open(DIR / f"{any_}_{nom}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    print(any_, len({r['id'] for r in inv}), "entitats,", len(eco), "files economiques")


if __name__ == "__main__":
    for a in sys.argv[1:] or [a for a in ANYS if not (DIR / f"{a}_economica_cons.csv").exists()]:
        try:
            descarrega(int(a))
        except Exception as e:
            print(a, "no descarregat:", repr(e)[:300])
