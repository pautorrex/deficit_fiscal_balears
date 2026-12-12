# El saldo fiscal de les Illes Balears

Base de dades i web per visualitzar la **balança fiscal** de les Illes Balears amb l'Administració central de l'Estat i comparar-la amb la resta de comunitats autònomes. Cobreix el període 1991–2014.

El projecte no tria una xifra «correcta». Presenta en paral·lel les fonts acadèmiques i oficials existents i els dos enfocaments legítims de càlcul:

- **càrrega-benefici**;
- **flux monetari**.

També permet triar com es neutralitza el dèficit de l'Administració central.

- **Web:** `docs/` (HTML, CSS i JavaScript sense dependències).
- **Nota metodològica completa:** [METODOLOGIA.md](METODOLOGIA.md). Hi ha les fórmules de cada càlcul, qui fa servir cada enfocament, l'estatus de cada dada (oficial, estimació acadèmica o càlcul propi) i les validacions.

## Fonts

| Sèrie | Anys | Enfocament | Autoria | Estatus |
|---|---|---|---|---|
| SCPT | 2011–2014 (i 2005 relatiu) | Càrrega-benefici | Ministeri d'Hisenda, metodologia de de la Fuente, Barberán i Uriel | Estadística oficial |
| IEF (2008) | 2005 | 4 variants CB i 2 de flux monetari | Instituto de Estudios Fiscales | Estimació oficial puntual |
| Barberán i Uriel (2018) | 1991–2011 | Càrrega-benefici | Universitat de Saragossa i Universitat de València | Estimació acadèmica |
| Uriel i Barberán (2007) | 1991–2005 | Càrrega-benefici | Fundación BBVA | Estimació acadèmica |
| INE | 1991–2014 | — | Comptabilitat Regional, Padró i Estadística Continua de Població (PIB, deflactor, població) | Oficial |

Després del 2014 no hi ha balances homogènies per a totes les comunitats.

## Estructura

```
data/raw/          documents originals descarregats (MANIFEST.csv: URL i SHA-256)
data/manual/       transcripció verificada dels quadres de l'IEF (imatges al PDF)
data/processed/    saldos_fiscals.csv (format llarg) i series.json (metadades i fitxes)
scripts/           descàrrega, construcció i validació
docs/              web (GitHub Pages), amb una còpia de les dades a docs/data/
```

## Reconstruir la base de dades

Requereix Python 3 amb `pandas`, `openpyxl` i `xlrd`, i també `pdftotext` (poppler-utils).

1. Descarrega les fonts que falten i escriu el manifest:

   ```bash
   python3 scripts/download_sources.py --manifest
   ```

2. Construeix la base de dades:

   ```bash
   python3 scripts/build_dataset.py
   ```

3. Comprova-la (identitats comptables, sumes, coherència amb les xifres publicades):

   ```bash
   python3 scripts/validate.py
   ```

## Veure la web en local

```bash
cd docs && python3 -m http.server 8000
```

Després obre `http://localhost:8000`.

## Publicar-la amb GitHub Pages

Al repositori, ves a *Settings → Pages* i tria la branca amb la carpeta `/docs`.
