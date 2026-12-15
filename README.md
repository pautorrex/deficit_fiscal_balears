# El saldo fiscal de les Illes Balears

Base de dades i web per visualitzar la **balança fiscal** de les Illes Balears amb l'Administració central de l'Estat i comparar-la amb la resta de comunitats autònomes. Cobreix el període 1991–2014 amb fonts oficials i acadèmiques, i 2021–2022 amb una estimació pròpia a partir de les dades de base de l'IEF.

El projecte no tria una xifra «correcta». Presenta en paral·lel les fonts acadèmiques i oficials existents i els dos enfocaments legítims de càlcul:

- **càrrega-benefici**;
- **flux monetari**.

També permet triar com es neutralitza el dèficit de l'Administració central.

- **Web:** `docs/` (HTML, CSS i JavaScript sense dependències).
- **Nota metodològica completa:** [METODOLOGIA.md](METODOLOGIA.md). Hi ha les fórmules de cada càlcul, qui fa servir cada enfocament, l'estatus de cada dada (oficial, estimació acadèmica o càlcul propi) i les validacions.
- **Balança entre illes:** [BALANCA_ENTRE_ILLES.md](BALANCA_ENTRE_ILLES.md) és una nota de recerca sobre si es pot calcular el saldo fiscal de cada illa, què s'ha fet i com es pot fer. En fa una primera estimació amb dades públiques per a 2014–2025: el saldo de Mallorca, Menorca, Eivissa i Formentera amb el Govern de les Illes Balears i amb l'Estat (2021–2022). La balança amb el Govern compta només el pressupost del Govern, dins les seves competències (el que cada illa li paga en impostos i el que en rep en serveis i en doblers per als consells i els ajuntaments): no hi entra res de l'Estat. La revisió de desembre de 2026 (§9.4 bis) reparteix l'educació per l'alumnat de cada illa, la sanitat per les partides de l'IB-Salut i la part de l'IVA dels turistes sense el transport per arribar a les illes. En flux monetari, Eivissa i Formentera es presenten juntes, perquè la despesa dels turistes, que és el que més hi pesa, només es publica per a les dues illes juntes. L'ITP continua repartit per la renda: no hi ha cap sèrie pública homogènia del valor de les compravendes per illa. A la web, el text «Què hi surt» es calcula amb les dades i canvia segons la balança, l'enfocament, la unitat i els preus triats. A la balança amb el Govern, els consells insulars i els ajuntaments només compten pels doblers que reben del Govern, a l'illa de l'entitat; els seus tributs, la seva despesa pròpia i el que reben directament de l'Estat no hi entren (abans hi havia també una balança del Govern, els consells i els ajuntaments junts, que es va llevar perquè barrejava la redistribució de l'Estat amb la del Govern). La web mostra els imports en euros constants de 2025 (deflactor del PIB d'Espanya, INE) o en euros corrents; la base de dades és en euros corrents. Càlcul: `scripts/balanca_illes.py`; base de dades: `data/processed/balanca_illes.sqlite`; web: `docs/illes.html`.

  **Metodologia de la balança de cada illa amb l'Estat: despesa que no es reparteix per illa.** Es cercaren dades per illa de quatre partides de l'Estat que no es reparteixen de manera uniforme: els fons europeus, la inversió d'ENAIRE i Aena (aeroports i navegació aèria), les carreteres (programes 453B i 453C) i els ports. Només n'hi ha dels ports: l'Autoritat Portuària de Balears publica als plans d'empresa la inversió real de cada any a cada port, que es reparteix a l'illa del port; la inversió genèrica, sense port, es reparteix en la mateixa proporció (`data/raw/illes/ports/apb_inversio_ports.csv`). Els fons europeus, ENAIRE i Aena i les carreteres no es reparteixen per illa, perquè no es publica on s'executen: 841 M€ el 2021 i 707 M€ el 2022. Per això la suma de les illes no és el saldo de les Balears; la diferència surt a part a la taula de detall, a la base de dades (taula `qualitat`, mesures `no_repartit_*`) i a [BALANCA_ENTRE_ILLES.md](BALANCA_ENTRE_ILLES.md) §9.6.

## Fonts

| Sèrie | Anys | Enfocament | Autoria | Estatus |
|---|---|---|---|---|
| SCPT | 2011–2014 (i 2005 relatiu) | Càrrega-benefici | Ministeri d'Hisenda, metodologia de de la Fuente, Barberán i Uriel | Estadística oficial |
| IEF (2008) | 2005 | 4 variants CB i 2 de flux monetari | Instituto de Estudios Fiscales | Estimació oficial puntual |
| Barberán i Uriel (2018) | 1991–2011 | Càrrega-benefici | Universitat de Saragossa i Universitat de València | Estimació acadèmica |
| Uriel i Barberán (2007) | 1991–2005 | Càrrega-benefici | Fundación BBVA | Estimació acadèmica |
| Estimació pròpia (dades de base de l'IEF) | 2021–2022 | Càrrega-benefici (criteris de l'SCPT), només règim comú | Càlcul d'aquest repositori amb dades de l'IEF, el SEPE i l'INE | Càlcul propi, no oficial |
| INE | 1991–2022 | — | Comptabilitat Regional, Padró, Estadística Continua de Població (PIB, deflactor, població) i EGATUR | Oficial |

Després del 2014 cap institució no ha publicat balances per a totes les comunitats. Per a 2021 i 2022, l'IEF ha publicat les dades de base sense calcular-ne saldos. Aquest repositori en fa una estimació pròpia amb els criteris de l'SCPT (`scripts/ief_2021_2022.py`; METODOLOGIA.md, secció 5.6). Només cobreix el règim comú i no és una xifra oficial.

## La web

La web té l'article i les dades:

- `docs/index.html` és un article. Mostra la sèrie principal: el saldo neutralitzat per població (criteri d'Hisenda) de les comunitats de règim comú. Inclou 2011–2014, a partir de l'SCPT oficial, i 2021–2022, a partir de l'estimació pròpia, amb el mateix perímetre. Els gràfics són a `article.js` i l'estil a `article.css`.
- `docs/data/` conté les dades que generen els scripts. Les llegeixen l'article i l'[Observatori del finançament](https://pautorres.cat/observatori/financament/), la pàgina per aprofundir: totes les sèries (1991–2022), els dos enfocaments, els quatre criteris de neutralització, la metodologia de cada font i les descàrregues. El codi de l'Observatori és al repositori del blog (`observatori/financament/`), i `docs/avancat.html` hi redirigeix.
- `docs/illes.html` és la pàgina de la balança de cada illa. El gràfic és a `illes.js` i llegeix `docs/data/balanca_illes.json`. L'Observatori fa servir aquest mateix script en dos apartats: «Cada illa amb l'Estat», dins de l'apartat «Balança amb l'Estat», i «Entre illes», amb el Govern de les Illes Balears. A `docs/data/` també hi ha la base de dades i els CSV de la balança de cada illa per descarregar.

Quan surten dades noves, n'hi ha prou de regenerar `docs/data/` (amb `python3 scripts/balanca_illes.py`, per a les illes) i publicar aquest repositori perquè l'Observatori s'actualitzi. Al blog només cal canviar la data d'actualització i el darrer any amb dades.

## Estructura

```
data/raw/          documents originals descarregats (MANIFEST.csv: URL i SHA-256)
data/manual/       transcripció verificada dels quadres de l'IEF (imatges al PDF)
data/processed/    saldos_fiscals.csv (format llarg) i series.json (metadades i fitxes)
scripts/           descàrrega, construcció i validació
docs/              web (GitHub Pages), amb una còpia de les dades a docs/data/
```

## Reconstruir la base de dades

Requereix Python 3 amb `pandas`, `openpyxl` i `xlrd`, i també `pdftotext` (poppler-utils). Les liquidacions de les entitats locals (CONPREL) són bases de dades d'Access: per extreure-les cal `mdb-export` (mdbtools).

1. Descarrega les fonts que falten i escriu el manifest:

   ```bash
   python3 scripts/download_sources.py --manifest
   ```

2. Construeix la base de dades:

   ```bash
   python3 scripts/build_dataset.py
   ```

   La balança entre illes es calcula a part:

   ```bash
   python3 scripts/balanca_illes.py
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
