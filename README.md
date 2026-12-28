# El saldo fiscal de les Illes Balears

Les dades i el codi de dues coses que he publicat a [pautorres.cat](https://pautorres.cat):

- **[Les Balears aporten a l'Estat més del que en reben](https://pautorres.cat/deficit_fiscal_balears/)**: el saldo fiscal de cada comunitat amb l'Administració central, amb les xifres oficials d'Hisenda (2011–2014) i una estimació meva per al 2021 i el 2022.
- **[La balança fiscal de cada illa](https://pautorres.cat/deficit_fiscal_balears/illes.html)**: què aporta i què rep Mallorca, Menorca, Eivissa i Formentera del Govern (2014–2025) i de l'Estat (2021–2022).

Totes les sèries, amb les dues maneres de comptar-les i els gràfics interactius, són a l'[Observatori del finançament](https://pautorres.cat/observatori/financament/).

## Què és oficial i què és meu

| Xifra | Qui l'ha calculada |
|---|---|
| Saldo de les comunitats amb l'Estat, 2011–2014 | Ministeri d'Hisenda (SCPT). Jo només hi refaig la neutralització sense Navarra ni el País Basc |
| Saldo de les comunitats, 2005 i 1991–2011 | IEF (2008) i Barberán i Uriel (2007 i 2018) |
| Saldo de les comunitats, 2021–2022 | **Estimació meva.** Aplico el mètode d'Hisenda a les dades de base que publica l'IEF, que no en calcula els saldos |
| IVA dels turistes on es paga (consum territorial), tots els anys | **Estimació meva** |
| Saldo de cada illa, amb el Govern i amb l'Estat | **Estimació meva.** Ningú no ho havia calculat. Els criteris per repartir entre illes el que no té dada d'illa són meus |

Les estimacions meves fan servir dades públiques i el mètode de les balances oficials, però no són xifres oficials ni reprodueixen el càlcul de cap institució. Amb altres criteris raonables sortirien diferents. Per això explico cada criteri i deixo el codi aquí.

## Metodologia

- [METODOLOGIA.md](METODOLOGIA.md): les balances amb l'Estat. Els dos enfocaments (càrrega-benefici i flux monetari), la neutralització, cada font i com faig l'estimació del 2021–2022 (apartat 5.6).
- [BALANCA_ENTRE_ILLES.md](BALANCA_ENTRE_ILLES.md): la balança de cada illa. Quines dades hi ha per illa, com reparteixo cada partida, resultats, comprovacions i limitacions.

## Com reproduir-ho

Les dades originals ja són al repositori, a `data/raw/`. A `data/raw/MANIFEST.csv` hi ha l'URL d'on les vaig baixar, la data i l'empremta SHA-256 de cada fitxer. No cal baixar res per refer els càlculs.

Cal Python 3 i `pdftotext` (paquet `poppler-utils`):

```bash
pip install -r requirements.txt
```

```bash
python3 scripts/build_dataset.py
```

```bash
python3 scripts/balanca_illes.py
```

```bash
python3 scripts/validate.py
```

1. `build_dataset.py` llegeix les fonts i escriu les sèries de les comunitats: `data/processed/saldos_fiscals.csv` i, per a la web, `docs/data/saldos.json`. També escriu la descomposició del saldo de les Balears per blocs (`data/processed/descomposicio_balears.csv`) i l'aproximació amb Navarra i el País Basc (`data/processed/perimetre_foral.csv`). Tarda uns segons.
2. `balanca_illes.py` calcula la balança de cada illa: `data/processed/balanca_illes.sqlite`, els CSV `data/processed/balanca_illes_*.csv` i `docs/data/balanca_illes.json`. Tarda uns 15 segons.
3. `validate.py` comprova els resultats: que les sumes quadrin, que les identitats comptables es compleixin i que les xifres que copio de les fonts coincideixin amb les publicades. Si alguna falla, s'atura i diu quina.

Executats sobre un clon net, aquests tres passos donen exactament els fitxers que hi ha al repositori.

Per tornar a baixar les fonts (per exemple, quan l'INE revisa una sèrie):

```bash
python3 scripts/download_sources.py
```

Baixa el que falta i avisa si l'empremta d'un fitxer ha canviat. Les liquidacions de les entitats locals (`scripts/conprel_eell.py`) venen en bases de dades d'Access i necessiten `mdb-export` (paquet `mdbtools`).

## On és cada cosa

```
data/raw/        fitxers originals, tal com es van baixar (MANIFEST.csv: URL i SHA-256)
data/manual/     quadres de l'IEF 2005 copiats a mà, perquè al PDF són imatges
data/processed/  resultats: sèries de les comunitats i base de dades de les illes
scripts/         descàrrega, càlcul i comprovacions
docs/            la web (GitHub Pages), amb una còpia de les dades a docs/data/
```

Scripts principals:

| Script | Què fa |
|---|---|
| `build_dataset.py` | Construeix totes les sèries de les comunitats |
| `ief_2021_2022.py` | Estimació del 2021 i el 2022 a partir de les dades de base de l'IEF |
| `territorial_2011_2014.py` | IVA dels turistes on es paga, 2011–2014 |
| `descomposicio_blocs.py` | D'on surt el saldo de les Balears, per blocs, i saldo amb el perímetre complet |
| `parse_ub.py` | Llegeix les taules de Barberán i Uriel dels PDF |
| `balanca_illes.py` | Balança de cada illa |
| `validate.py` | Comprovacions |
| `download_sources.py`, `caib_liquidacions.py`, `aeat_irpf_municipis.py`, `conprel_eell.py` | Descàrrega de les fonts |

La web és HTML, CSS i JavaScript sense dependències. Per veure-la en local:

```bash
cd docs && python3 -m http.server 8000
```

i obre `http://localhost:8000`. El codi de l'Observatori és al repositori del blog, però llegeix les dades de `docs/data/` d'aquest.

## Quan surten dades noves

Baixa les fonts noves, torna a executar els tres scripts i publica. L'Observatori s'actualitza sol, perquè llegeix les dades d'aquí.

## Errors

Si trobes un error o una dada que no quadra, obre una [incidència](https://github.com/pautorrex/deficit_fiscal_balears/issues).
