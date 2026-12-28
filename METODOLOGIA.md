# Nota metodològica

Aquest document explica, per a cada xifra que mostra la web:

1. què es mesura i amb quina fórmula;
2. qui ha fet servir aquell enfocament (institució, acadèmic o grup);
3. d'on surten les dades i quin estatus tenen (oficial, estimació acadèmica o càlcul propi d'aquest repositori).

Tot el que es descriu aquí es pot reproduir amb els scripts de `scripts/`. Els fitxers originals són a `data/raw/`, amb URL i empremta SHA-256 a `data/raw/MANIFEST.csv`.

---

## 1. Definició

La **balança fiscal** d'un territori amb l'Administració central és la diferència entre:

- la despesa pública central que s'imputa als residents del territori;
- els ingressos públics centrals que s'imputen a aquests mateixos residents.

```
saldo_i = despesa_imputada_i − ingressos_imputats_i
```

- Un saldo **negatiu** és un **dèficit fiscal**: el territori aporta més del que rep.
- Un saldo positiu és un superàvit.

Ni la despesa ni els ingressos «estan» en un territori de manera natural: s'hi han d'**imputar** amb algun criteri. Per això no hi ha una única balança fiscal «correcta». Hi ha tres decisions metodològiques que en canvien el resultat (seccions 2, 3 i 4).

---

## 2. Primera decisió: l'enfocament d'imputació

### 2.1 Càrrega-benefici (CB)

**Què fa.**
- Els **ingressos** s'imputen al territori on resideixen les persones que **suporten econòmicament** l'impost (incidència econòmica). Per exemple, l'IVA s'imputa als consumidors residents, no al lloc on es recapta.
- La **despesa** s'imputa al territori on resideixen els **beneficiaris**.
- Els béns públics purs es reparteixen entre tota la població. Exemples: la defensa, l'acció exterior o els interessos del deute.

**Qui el fa servir:**

| Qui | Tipus | Obra | Ús |
|---|---|---|---|
| Comissió d'experts sobre metodologia de les balances fiscals (2006) | Grup d'experts | *Informe sobre metodología de cálculo de las balanzas fiscales* | Defineix els dos enfocaments i els criteris d'imputació de cadascun |
| Instituto de Estudios Fiscales (IEF), Ministeri d'Economia i Hisenda | Institució pública | Balances de 2005 (publicades el 2008) | Quatre variants CB (CB-1A, CB-1B, CB-2A, CB-2B) |
| Ezequiel Uriel (Universitat de València, Ivie) i Ramón Barberán (Universitat de Saragossa) | Acadèmics | Fundación BBVA (2007); *Hacienda Pública Española* (2018) | Únic enfocament |
| Ángel de la Fuente (FEDEA, IAE-CSIC), amb Barberán i Uriel | Acadèmics | Metodologia de l'SCPT (FEDEA, *Estudios sobre la Economía Española* 2014/03) | Únic enfocament |
| Ministeri d'Hisenda | Institució pública | *Sistema de Cuentas Públicas Territorializadas* (SCPT), 2011–2014 | Únic enfocament; estadística oficial |

**Interpretació.** Segons la Comissió d'experts (2006, objectiu 6), el CB «persigue valorar los efectos que la actuación de las instituciones del sector público central ocasiona al bienestar de las personas que residen en un determinado territorio» i el seu saldo «se interpreta en términos de análisis redistributivo personal». És l'enfocament que fan servir totes les sèries acadèmiques i l'estadística oficial de l'SCPT. De la Fuente (FEDEA EEE 2019/08 i AP 2024/19) en defensa la idoneïtat per analitzar la redistribució.

### 2.2 Flux monetari (FM)

**Què fa.**
- Els **ingressos** s'imputen al territori on es localitza la **capacitat tributària gravada** o on es genera l'activitat.
- La **despesa** s'imputa al territori on **es materialitza físicament**: on es paguen els salaris o on es fa la inversió.

**Qui el fa servir:**

| Qui | Tipus | Ús |
|---|---|---|
| Generalitat de Catalunya, Departament d'Economia i Hisenda | Govern autonòmic | Enfocament principal de les seves balances (només per a Catalunya); també en publica el CB |
| Instituto de Estudios Fiscales (2008) | Institució pública | Dues variants (FM-1, FM-2) per a totes les comunitats, només per a 2005 |
| Comissió d'experts (2006) | Grup d'experts | En defineix els criteris d'imputació (capítol 5.2) al costat dels del CB |

**Interpretació.** Segons la Comissió d'experts (2006), el FM valora els efectes de l'activitat del sector públic central «sobre la actividad económica en un determinado territorio, [...] independientemente de la residencia de quienes soportan la carga y de quienes obtienen los beneficios». La mateixa Comissió adverteix que en aquest enfocament «no es tan importante el valor del saldo en sí mismo cuanto el de cada una de las partidas que lo componen». És més sensible a on se situen les seus, les infraestructures i les bases imposables.

### 2.3 Per què a les Balears la diferència entre els dos enfocaments és tan gran

El turisme estranger hi té un pes molt alt. Els impostos que paguen els no residents (IVA, impostos especials…) es tracten de manera diferent segons l'enfocament.

- **Flux monetari.** Es queden a les Balears, perquè és on es genera la base imposable.
- **Càrrega-benefici, IEF (2008).** Es posen en una fila «Resto del Mundo» que no s'assigna a cap comunitat.
- **Càrrega-benefici, SCPT.** Es reparteixen entre totes les comunitats segons la població. L'informe SCPT 2011 ho justifica perquè «la imputación de los impuestos pagados por los extranjeros no distorsione la distribución territorial de la carga fiscal que soportan los residentes».

Resultat per al 2005 (IEF, saldo observat sobre el PIB regional):

| Enfocament | Saldo de les Balears |
|---|---|
| CB-1A | −7,47 % |
| FM-1 | −14,20 % |

**Ni una xifra ni l'altra són «la vertadera».** Responen preguntes diferents:
- el CB respon quanta renda transfereixen els *residents*;
- el FM respon quanta renda surt del *territori*.

La web mostra totes dues xifres.

---

## 3. Segona decisió: la neutralització del dèficit de l'Administració central

**El problema.** Si l'Administració central té dèficit, la suma dels saldos regionals és positiva. Tots els territoris semblen rebre més del que aporten, perquè la diferència es finança amb deute. Si té superàvit passa el contrari. Per comparar anys i territoris, aquest saldo agregat es reparteix amb algun criteri.

**Notació:**
- `S_i`: saldo observat del territori `i`.
- `D = Σ S_i`: saldo agregat, sumat només sobre els territoris regionals (19 a l'IEF i a Uriel–Barberán, 18 a l'SCPT, que agrupa Ceuta i Melilla). Exclou «Resto del Mundo».
- `w_i`: participació del territori en el criteri escollit (`Σ w_i = 1`).

```
N_i = S_i − D · w_i
```

Per construcció, `Σ N_i = 0`.

| Criteri a la web | `w_i` | Qui l'utilitza |
|---|---|---|
| **Població** (per defecte) | Població / població total | És el «saldo fiscal relativo» oficial de l'SCPT (Ministeri d'Hisenda; de la Fuente, Barberán i Uriel 2014) |
| PIB | PIB regional / PIB total | Barberán i Uriel (2018), taula 5 (mitjana 1991–2011) |
| Ingressos | Ingressos imputats / total | Barberán i Uriel (2018), taula 5. Segons aquests autors, és un dels dos criteris «más habitualmente utilizados en España» (citen la Generalitat de Catalunya, 2014) |
| Despeses | Despesa imputada / total | Barberán i Uriel (2018), taula 5; l'altre criteri més habitual segons els mateixos autors |
| Sense neutralitzar | `N_i = S_i` | Saldo observat, tal com el publiquen les fonts. És el que publica l'IEF (2008), que declara expressament que «no se introduce ajuste alguno» per compensar el dèficit o superàvit central. També és el que publiquen Uriel i Barberán, que consideren que els saldos neutralitzats depenen d'un criteri «ad hoc» i porten a equívocs |

**Estatus de cada xifra:**
- **SCPT, població.** La web mostra el **saldo relatiu oficial publicat al mateix informe** que la resta de xifres de l'any (vegeu 6.4 sobre les revisions). El càlcul propi amb la fórmula anterior el reprodueix amb una diferència de 4 M€ o menys. Es conserva a la columna `n_pob_calc_meur` com a validació.
- **Totes les altres neutralitzacions** (tots els criteris per a Uriel–Barberán i l'IEF, i PIB/ingressos/despeses per a l'SCPT) són **càlcul propi** a partir dels saldos absoluts publicats.

**Validació de la fórmula.** La fórmula s'ha contrastat amb dues fonts que publiquen saldos neutralitzats:

| Font | Què es reprodueix | Resultat |
|---|---|---|
| SCPT (Hisenda), 2011–2014 | Saldo relatiu oficial (criteri de població), totes les comunitats | Diferència ≤ 4 M€ (arrodoniments) |
| Barberán i Uriel (2018), taula 5 | Mitjana 1991–2011 dels quatre criteris, totes les comunitats | Ingressos i despeses: diferència ≤ 0,5 M€ de 2011, és a dir, exacta. Població: ≤ 12 M€. PIB: ≤ 19 M€. Per a les Balears, per població: −963 M€ (publicat: −965) |

Les petites diferències en els criteris de població i PIB no venen de la fórmula sinó de les dades: els autors no publiquen les sèries anuals de població i PIB que van fer servir, i aquí s'han hagut d'aproximar (secció 5.3). Barberán i Uriel neutralitzen les mitjanes del període; la web, en canvi, neutralitza cada any amb el seu propi saldo agregat, que és el que fa l'SCPT.

**Neutralització quan hi ha «Resto del Mundo» (IEF, càrrega-benefici).** El total d'Espanya inclou la part imputada a no residents, sobretot impostos pagats per turistes. La neutralització es fa sobre la suma de les 19 comunitats (`D = Σ S_i` sense «Resto del Mundo»). Amb el criteri de població, això és **algebraicament idèntic** a la convenció de l'SCPT, que primer reparteix per població el que paguen els no residents i després neutralitza el total:

```
S_i + R·w_i − (Σ S_j + R)·w_i = S_i − (Σ S_j)·w_i
```

on `R` és el saldo de «Resto del Mundo». Amb els altres criteris, la part dels no residents queda repartida implícitament segons aquell criteri.

### 3.1 Índex d'autofinançament (IAF)

```
IAF_i = (I_i / Σ I) / (G_i / Σ G) × 100
```

- `I` són els ingressos imputats i `G` la despesa imputada.
- Si `IAF > 100`, el territori aporta una proporció dels ingressos més gran que la proporció de la despesa que rep: és contribuent net.
- L'IAF és **independent del dèficit central** i no necessita cap criteri de neutralització.
- El proposa Barberán (2001, 2006b) i el recomanen **Barberán i Uriel (2018)** com a indicador preferible als saldos neutralitzats: «es la opción que nosotros recomendamos utilizar».
- **Estatus:** càlcul propi a la web per a totes les sèries, amb la fórmula dels autors. Les sumes `Σ I` i `Σ G` es fan sobre les comunitats i ciutats autònomes (sense «Resto del Mundo»).
- **Validació:** la mitjana 1991–2011 de l'IAF anual calculat aquí reprodueix la taula 6 de Barberán i Uriel (2018) per a totes les comunitats, amb una diferència màxima de ±0,05 (arrodoniment a un decimal). Per a les Balears: 120,5, igual que el publicat.

---

## 4. Tercera decisió: l'àmbit institucional

Cada font defineix de manera diferent quines administracions formen el «sector públic central»:

| Font | Àmbit |
|---|---|
| Uriel i Barberán (2007), Barberán i Uriel (2018) | **Administració Pública Central** segons la comptabilitat nacional de la IGAE: Estat, organismes de l'Administració central i Seguretat Social |
| IEF (2008) | **Sector públic estatal**: l'anterior més les empreses públiques inversores i els fluxos amb la Unió Europea |
| SCPT (Hisenda) | **«Administració central augmentada»**: gairebé tot el sector públic. El finançament autonòmic i local hi apareix com a despesa i els tributs cedits com a ingrés |

**Conseqüència:** les xifres de fonts diferents **no s'han d'empalmar** en una sola sèrie. La web dibuixa cada font com una línia separada.

### 4.1 Euros corrents i euros constants de 2022

La base de dades (`saldos_fiscals.csv`) és en **euros corrents**, com les fonts. Barberán i Uriel (2018), que publiquen en euros de 2011, s'hi passa a corrents (vegeu 5.3).

A l'Observatori del finançament, els imports en euros per habitant i en milions d'euros es mostren per defecte en **euros constants de 2022**, perquè siguin comparables entre anys. Un botó permet veure'ls en corrents. És càlcul propi:

- **Factor:** P_2022 / P_any, amb el deflactor del PIB d'Espanya (`data/processed/deflactor_2022.csv` i camp `preus` de `docs/data/saldos.json`).
- **1991–2004:** el deflactor implícit de Barberán i Uriel, el mateix que s'usa per reconstruir-ne la sèrie en corrents (5.3).
- **2005–2022:** INE, Comptabilitat Regional d'Espanya: PIB a preus corrents (taula 82284) i taxa de variació en volum (taula 82286).
- **Conseqüència:** per a Barberán i Uriel, els euros de 2022 són exactament els euros de 2011 publicats multiplicats per P_2022 / P_2011 = 1,138. `validate.py` ho comprova.

No canvien ni el % del PIB ni l'IAF, que no depenen de la inflació. Tampoc l'ordre de les comunitats d'un mateix any, perquè totes es multipliquen pel mateix factor. Les taules de dades de la web mostren sempre euros corrents, perquè es puguin contrastar amb els documents originals. Quan hi hagi dades d'un any posterior, la base es podrà moure a aquell any: totes les xifres en euros constants canviaran en la mateixa proporció.

---

## 5. Les sèries, una per una

La taula següent diu l'estatus de cada variable:
- **O**: oficial, publicada per una institució pública.
- **A**: estimació acadèmica publicada.
- **P**: càlcul propi d'aquest repositori.

### 5.1 SCPT – Ministeri d'Hisenda (2011–2014; 2005 només relatiu)

**Autoria.**
- Informes publicats pel Ministeri d'Hisenda. Part de les dades venen de la Secretaria General de Coordinació Autonòmica i Local.
- La metodologia és d'Ángel de la Fuente (FEDEA, IAE-CSIC), Ramón Barberán i Ezequiel Uriel (FEDEA EEE 2014/03; informe de 2005 a FEDEA).

**Estatus.**
- Estadística oficial: operació inclosa al Pla Estadístic Nacional 2017–2020 (RD 410/2016).
- Hisenda la va deixar de publicar després de l'exercici 2014.

**Dades de base de l'SCPT.** Liquidació dels Pressuposts Generals de l'Estat i de la Seguretat Social, recaptació tributària (AEAT i hisendes forals), inversions d'empreses públiques i fons europeus.

**Origen de les variables:**

| Variable | Estatus | Origen |
|---|---|---|
| Ingressos, despeses i saldo absolut (M€) | O | Informe de cada any: quadre 11 (2011) o quadre 4 (2012–2014) |
| Saldo absolut en % del PIB | O | Mateixos quadres |
| Saldo relatiu (neutralitzat per població), M€, % PIB i €/hab | O | Quadre 12 (2011) o quadre 5 (2012–2014) del **mateix informe de l'any** |
| Saldo relatiu revisat (M€ i % PIB) | O | Quadre 7 de l'informe de l'any següent. Es mostra com a dada complementària (vegeu 6.4) |
| Població | O | Llibre de resultats (Excel), full «Resumen» |
| PIB 2011, 2013 i 2014 | O | Llibre de resultats, full «Resumen» |
| PIB 2012 | P | No figura al llibre de resultats. S'infereix com a `saldo_relatiu_M€ / (saldo_relatiu_%PIB / 100)` del quadre 5. Error màxim per arrodoniment del percentatge: 0,1 % per a les Balears i per sota del 0,35 % per a totes les comunitats excepte Múrcia (1,4 %) i La Rioja (0,9 %), que tenen saldos relatius molt petits |
| Saldo relatiu de 2005 | A | Estimació de de la Fuente, Barberán i Uriel amb la mateixa metodologia, recollida al quadre 14 de l'informe SCPT 2011 |
| Neutralitzacions per PIB, ingressos o despeses; IAF | P | Fórmules de la secció 3 |

**Notes:**
- Ceuta i Melilla s'hi presenten agregades.
- Per al 2005 només hi ha el saldo relatiu. La població de 2005 (per al càlcul en €/hab) és la mitjana del padró de l'INE.
- Cada informe fa servir el PIB regional vigent en el moment de publicar-se. L'informe de 2011 usa una versió anterior de la Comptabilitat Regional a la dels informes de 2012–2014. Per això, per exemple, el PIB de Madrid «creix» un 4,4 % del 2011 al 2012. Els percentatges sobre el PIB de cada any són coherents amb el seu informe, però el canvi de versió afecta lleugerament la comparació entre el 2011 i els anys següents.

### 5.2 Instituto de Estudios Fiscales (2008): balances de 2005

**Autoria.**
- L'IEF, organisme del Ministeri d'Economia i Hisenda, amb un grup de treball de diversos organismes de l'Administració central.
- Aplica la metodologia de la Comissió d'experts de 2006.

**Estatus.**
- Estimació oficial, publicada una sola vegada, per a l'any 2005.
- És l'**única font oficial que calcula el flux monetari per a totes les comunitats**.

**Dades de base de l'IEF.** Comptabilitat nacional (IGAE i INE), sector públic empresarial estatal i fluxos amb la UE.

**Variants:**

| Variant | Enfocament | Supòsit diferencial |
|---|---|---|
| CB-1A | CB | Impost de societats: 70 % accionistes, 30 % consumidors. Interessos del deute per població |
| CB-1B | CB | Impost de societats 70/30. Interessos del deute segons l'estalvi |
| CB-2A | CB | Impost de societats 50/50. Interessos per població |
| CB-2B | CB | Impost de societats 50/50. Interessos segons l'estalvi |
| FM-1 | FM | Impost de societats imputat 1/3 per remuneració d'assalariats, 1/3 per VAB i 1/3 per inversió |
| FM-2 | FM | Impost de societats imputat 50 % per remuneració d'assalariats, 25 % per VAB i 25 % per inversió |

**Origen de les variables:**

| Variable | Estatus | Origen |
|---|---|---|
| Ingressos, despeses, saldo (k€) i saldo en % del PIB | O | Quadres 1–6 del document de l'IEF. Transcripció manual a `data/manual/ief2005_balances.csv` |
| PIB 2005 | O | «Pro memoria» del quadre 1 (`data/manual/ief2005_pib.csv`) |
| Població | P | Padró de l'INE: mitjana de l'1-1-2005 i l'1-1-2006, la mateixa convenció de població que l'SCPT. L'IEF no publica valors per habitant |
| Neutralitzacions i IAF | P | Fórmules de la secció 3, sobre la suma de les 19 comunitats i ciutats autònomes. «Resto del Mundo» queda exclòs: amb el criteri de població, equival a la convenció de l'SCPT (secció 3) |

**Sobre la transcripció.**
- Els quadres del PDF de l'IEF són imatges, de manera que s'han transcrit a mà.
- S'ha verificat, per a cada variant i territori, que `despesa − ingrés = saldo` i que la suma de les files dona el total publicat.
- També s'ha verificat que el percentatge sobre el PIB recalculat coincideix amb el publicat (secció 7).

### 5.3 Barberán i Uriel (2018): 1991–2011

**Autoria.** Ramón Barberán (Universitat de Saragossa) i Ezequiel Uriel (Universitat de València). *Balanzas fiscales y redistribución territorial en España, 1991–2011*, *Hacienda Pública Española / Review of Public Economics* 224, pàgines 37–85.

**Estatus.** Estimació acadèmica, no oficial, en una revista amb revisió per experts. Enfocament càrrega-benefici. Àmbit: Administració Pública Central.

**Què publiquen els autors.**
- Valors anuals: ingressos, despeses i saldo de cada comunitat, en **M€ constants de 2011** (taula A1).
- Mitjanes 1991–2011: % del PIB i euros per habitant (taula 1), saldos neutralitzats amb quatre criteris (taula 5) i IAF (taula 6).
- **No publiquen** els valors anuals en euros corrents, ni en % del PIB, ni per habitant, ni el PIB, la població o el deflactor anuals que van fer servir.

Per mostrar la sèrie anual en % del PIB i per habitant cal, doncs, reconstruir aquestes tres peces. Cada peça s'ha triat de manera que reprodueixi el que publiquen els autors, i s'ha comprovat contra les seves taules 1, 5 i 6.

**Origen de les variables:**

| Variable | Estatus | Origen |
|---|---|---|
| Ingressos, despeses i saldo en M€ **de 2011** | A | Taula A1 de l'article |
| Ingressos, despeses i saldo en euros corrents | P | M€ de 2011 × deflactor (vegeu més avall) |
| PIB 1991–2005 | A | El dels mateixos autors, implícit a Uriel i Barberán (2007): ingressos (quadre 5.1) / ingressos en % del PIB (quadre 5.6) |
| PIB 2006–2011 | P | PIB dels autors de 2005 × creixement nominal del PIB de cada comunitat segons l'INE (Comptabilitat Regional d'Espanya, taula 82284) |
| Població 1991–2005 | A | La dels mateixos autors, implícita a Uriel i Barberán (2007): quadre 5.2 / quadre 5.4 |
| Població 2006–2011 | O | INE, Estadística Continua de Població, població a 1 de juliol (taula 56940) |
| Neutralitzacions i IAF | P | Secció 3 |

**Deflactor (P_t / P_2011).** Els autors publiquen en euros constants de 2011, deflactats amb el deflactor del PIB. Per tornar a euros corrents:

- **1991–2004: deflactor exacte dels autors.**
  - Per al 1991–1996, les dades de l'article de 2018 són les mateixes que les del llibre de 2007, només deflactades. El quocient «M€ corrents de 2007 / M€ de 2011 de 2018» és el mateix per a totes les comunitats. L'script ho comprova.
  - Per al 1997–2004, els autors van revisar lleugerament la imputació entre comunitats, però els **totals d'Espanya** són idèntics. El quocient és el mateix per als ingressos i per a les despeses, amb una diferència inferior al 0,1 %.
  - El deflactor de cada any és, per tant, `(I + G)_Espanya, 2007 / (I + G)_Espanya, 2018`.
- **2005–2011: deflactor del PIB d'Espanya de l'INE.**
  - Les dades d'aquests anys són diferents de les de 2007, perquè es van revisar en l'actualització d'Uriel i Barberán (2015). Per tant, no es pot obtenir el deflactor exacte.
  - Es fa servir el deflactor implícit de la Comptabilitat Regional vigent: PIB nominal (taula 82284) / índex de volum encadenat (taula 82286), amb base 2011 = 1.
  - On es poden comparar (1997–2004), el deflactor de l'INE vigent i el dels autors difereixen com a màxim un 0,4 %. Aquest és l'ordre de l'error possible en 2005–2010 (en 2011 és zero per definició).
- **Efecte sobre els resultats.** El deflactor només afecta els M€ corrents i els percentatges del PIB. Un error de 0,4 % en el deflactor canvia un saldo del −6 % del PIB en ±0,02 punts. No afecta l'IAF ni els euros per habitant de 2011.

**PIB.**
- Els autors no diuen quin PIB fan servir. S'han provat dues opcions i s'han comparat amb la mitjana 1991–2011 dels ingressos en % del PIB de la taula 1:

  | Opció | Desviació mitjana | Balears, saldo % PIB (publicat −3,04) |
  |---|---|---|
  | PIB vigent de l'INE (Comptabilitat Regional actual) | 2,5 % | −2,97 |
  | **PIB dels autors fins al 2005, enllaçat amb el creixement de l'INE** | **0,9 %** | **−3,04** |

- S'ha adoptat la segona opció. La primera subestima sistemàticament els percentatges, perquè el PIB vigent de l'INE, després de les revisions estadístiques posteriors, és més alt que el de la versió amb què van treballar els autors. Per al 2005, la diferència és del 2,7 % per al conjunt d'Espanya i del 3,0 % per a les Balears.
- Amb aquesta opció, el saldo en % del PIB del 1991–1996 és idèntic al d'Uriel i Barberán (2007), com ha de ser, perquè les dades són les mateixes.
- Desviació màxima respecte de la taula 1: ±1,4 % del valor en les comunitats, i fins al 3 % a Ceuta i Melilla. Per a les Balears, 0,0 %.

**Població.**
- Fins al 2005, la dels autors.
- Per al 2006–2011, la sèrie oficial actual de l'INE (Estadística Continua de Població, 1 de juliol), que és la continuació de les estimacions de població que van usar els autors.
- Comprovació amb la taula 1: els ingressos per habitant (mitjana 1991–2011) difereixen dels publicats en un 0,5 % de mitjana i en un 1,5 % com a màxim. Per a les Balears la diferència és del 0,9 %.

**Advertiment sobre 2009–2011.**
- Neutralitzat per població, el saldo de les Balears d'aquesta sèrie és ≈ −1 % del PIB.
- Per al 2011, l'SCPT dona −5,7 %.
- Cap de les dues fonts explica la discrepància. Hi intervenen l'àmbit institucional diferent i el tractament de les transferències a les comunitats en plena crisi.
- **No s'han d'empalmar.**

### 5.4 Uriel i Barberán (2007): 1991–2005

**Autoria.** Ezequiel Uriel (Universitat de València, Ivie) i Ramón Barberán (Universitat de Saragossa). *Las balanzas fiscales de las comunidades autónomas con la Administración Pública Central (1991–2005)*. Bilbao: Fundación BBVA.

**Estatus.** Estimació acadèmica, no oficial. Enfocament càrrega-benefici. Àmbit: Administració Pública Central. Euros corrents.

**Origen de les variables:**

| Variable | Estatus | Origen |
|---|---|---|
| Ingressos, despeses i saldo (M€ corrents) | A | Quadre 5.1 |
| Saldo en % del PIB | A | Quadre 5.6 |
| PIB | P | Ingressos (5.1) / ingressos en % del PIB (5.6). És el PIB de l'INE que van fer servir els autors (base antiga) |
| Població | P | Quadre 5.2 (euros) / quadre 5.4 (euros per habitant) |
| Neutralitzacions i IAF | P | Secció 3 |

### 5.5 Fonts consultades però no incorporades

**IEF, 2024 i 2025.** L'IEF va publicar les dades de base territorialitzades de 2021 (nota de premsa d'Hisenda, 12-3-2024) i de 2022, però **no les balances**. Aquesta web en fa una estimació pròpia: vegeu la secció 5.6.

**Generalitat de Catalunya, 2021–2022.** L'annex 1 de l'informe econòmic del projecte de pressupostos de 2026 ([Generalitat, 2025](https://aplicacions.economia.gencat.cat/wpres/AppPHP/2026/pdf/VOL_P_IEF.pdf)) publica la balança de Catalunya del 2021 i del 2022 pels dos enfocaments. Per a la despesa de l'Estat també parteix de les dades de base de l'IEF, i la completa amb la localització de partides concretes del pressupost i amb indicadors. Fa servir la metodologia del Grup de Treball del 2013 i neutralitza escalant els ingressos («equilibri ingressos», el criteri que prefereix) o les despeses. Exclou els fons del Mecanisme de Recuperació i Resiliència.

| Catalunya, % del PIB | 2021 | 2022 |
|---|---|---|
| Generalitat, càrrega-benefici, equilibri ingressos | −6,9 | −5,7 |
| Aquesta web, neutralització per ingressos (n_ingr) | −6,4 | −4,8 |
| Generalitat, càrrega-benefici, equilibri despeses | −5,6 | −5,2 |
| Aquesta web, neutralització per despeses (n_desp) | −5,0 | −4,3 |
| Generalitat, flux monetari, equilibri ingressos | −9,6 | −8,2 |

Amb el mateix criteri de neutralització, la Generalitat dona per a Catalunya un saldo entre 0,5 i 0,9 punts més negatiu. Una part de la diferència és el perímetre. El dèficit de les operacions que considera la Generalitat és de 72.240 M€ (2021) i de 33.567 M€ (2022). En aquesta web és de 109.909 M€ i de 57.282 M€, perquè compta el finançament autonòmic com a despesa (Administració central augmentada) i no hi ha Navarra ni el País Basc. L'altra part són indicadors propis i les localitzacions que la Generalitat fa només per a Catalunya. La Generalitat no publica les xifres de les altres comunitats.


**Ángel de la Fuente (FEDEA).** Els seus treballs s'han consultat per a la discussió metodològica i no aporten sèries noves per a les Balears:
- EEE 2017/20 (*¿Qué nos dicen las Cuentas Territorializadas?*);
- EEE 2019/08 (*Balanzas fiscales: ¿qué son y para qué sirven?*);
- AP 2024/19 (*Las balanzas fiscales y algunas cuestiones relacionadas*).

### 5.6 Estimació pròpia 2021–2022 amb les dades de base de l'IEF

**Què és.** Una balança càrrega-benefici de 2021 i 2022 **calculada per aquesta web**. No és cap xifra oficial ni acadèmica: ni Hisenda, ni l'IEF ni cap autor acadèmic no han publicat saldos per comunitats posteriors al 2014. Es mostra perquè, segons les fonts consultades, és l'única manera de tenir una perspectiva posterior al 2014 per a totes les comunitats.

**Dades de base.** L'Instituto de Estudios Fiscales (IEF) ha publicat la «primera fase» de les cuentas territorializadas de 2021 (2024) i de 2022 (2025):
- tres llibres per any: ingressos, despeses i indicadors de repartiment (fitxers `data/raw/ief_2021_2022/`);
- ingressos i despeses de l'Estat, els organismes autònoms, la Seguretat Social i les mútues;
- el finançament autonòmic, en valor normatiu i en valor real;
- en milers d'euros, en termes pressupostaris (drets i obligacions reconeguts). Les despeses són, per tant, **despesa executada** (obligacions reconegudes), no crèdits pressupostats: la despesa pressupostada que no s'arriba a executar no hi compta. Les inversions de les entitats amb pressupost estimatiu i de les empreses públiques són les regionalitzades per l'IEF.

Per a cada partida, l'IEF dona la part que ja sap atribuir a cada comunitat i la deixa sense repartir en quatre columnes: «varias comunidades», «servicios centrales», «extranjero» i «no regionalizado». **No calcula cap saldo** i no publica els ingressos de les hisendes forals.

**Mètode.** S'apliquen els criteris de l'SCPT (de la Fuente, Barberán i Uriel 2014, quadres 8 i 9), amb aquestes regles. El codi és a `scripts/ief_2021_2022.py`.

1. **El que l'IEF ja regionalitza es manté tal com ve**, excepte en els béns públics purs (vegeu més avall). Només es reparteix la part no regionalitzada, o la fila sencera si només porta el total. Cada partida conserva exactament el seu import (validació automàtica).
2. **Ingressos.** Es fan servir les hipòtesis d'incidència de l'SCPT:

| Ingrés | Indicador |
|---|---|
| IRPF | Residència del contribuent: rendiment normatiu del tram autonòmic a la **liquidació definitiva de l'any** del sistema de finançament (quadre A.6 de de la Fuente, EEE 2023/25 per al 2021 i EEE 2024/26 per al 2022). El 2022 coincideix exactament amb la fila «IRPF, valor normativo» de l'IEF (Balears 1.708 M€, total 57.704 M€). El 2021 no hi coincideix, perquè aquella fila és pressupostària (entregues a compte): vegeu més avall |
| IVA i impostos especials | Consum dels residents (indicador de l'IEF). La part dels turistes estrangers (θ) es reparteix per població, com a l'SCPT. θ = despesa dels turistes (INE, EGATUR) ÷ (aquesta despesa + consum dels residents) |
| Societats | 1/3 consum, 1/3 excedent brut d'explotació, 1/3 remuneració d'assalariats |
| Cotitzacions | Ingressos regionalitzats de la Seguretat Social (residència del treballador) |
| ITP i AJD | Com a l'SCPT, segons la residència del comprador. L'SCPT l'imputava pel consum i les compres d'habitatge dels residents (quadre 9), no on es recapta: a l'SCPT 2014, la quota de càrrega de les Balears (2,79 % del règim comú) és el 45 % de la seva quota de recaptació (6,13 %). Aquí, la recaptació de l'any de cada comunitat es multiplica per aquesta relació de l'SCPT 2014 (càrrega ÷ recaptació, comunitat per comunitat) i s'escala al total. Les Balears hi passen de recaptar el 8,2 % de l'ITP del règim comú el 2022 a suportar-ne el 3,8 % (461 M€ de 990 M€; el 2021, 371 M€ de 803 M€). El 2022, recaptació real de cada comunitat (FEDEA, EEE 2024/26, quadre A.4): la fila de l'IEF hi porta la normativa en sis comunitats, entre elles les Balears (426 M€ en lloc de 990 M€). Com que la recaptació entra sencera al finançament autonòmic (el que rep la comunitat), el que pesa en el saldo és la diferència entre recaptació i càrrega |
| Altres tributs cedits (successions, patrimoni, joc…) | On els recapta cada comunitat, que és on resideix el contribuent |
| IRNR i ingressos no assignables | Població |
| Altres | Indicador específic de l'IEF: primes d'assegurances, loteries i apostes, vehicles, ocupats públics (MUFACE, MUGEJU, ISFAS, drets passius)… |

3. **Despeses.**
   - **Atur (programa 251M):** despesa real del SEPE per comunitat de l'any. És la mateixa informació que fa servir l'SCPT, i sí que n'hi ha per al 2021 i el 2022.
   - **Interessos del deute (951M):** en proporció a la despesa que es pot finançar amb deute, com a l'SCPT (quadre 8): no hi compten els tributs cedits a comunitats i ajuntaments ni els fons europeus; sí les transferències del sistema de finançament (fons de garantia, de suficiència, de convergència, participació dels ajuntaments, fons COVID).
   - **Classes passives (211N, 211O, 219N):** la distribució de les pensions de classes passives de l'SCPT 2014.
   - **Béns públics purs:** defensa, relacions exteriors, alta direcció de l'Estat, administració general, recerca bàsica… Són els programes que l'SCPT 2014 reparteix 100 % per població: el seu document metodològic diu que «todas estas partidas se distribuirán en proporción a la población media». Es detecten perquè la seva distribució a l'SCPT 2014 coincideix amb la de la població (la del programa 121M, defensa); n'hi ha 87, que són 91 files de l'IEF el 2021 i 89 el 2022. **Es reparteixen sencers per la població de l'any, com a l'SCPT**, també la part que l'IEF localitza on hi ha les bases, els centres de recerca o les seus (el 2022, 4.454 M€ de 29.193 M€): situar la despesa on es fa és un criteri de flux monetari, i en càrrega-benefici el benefici de la defensa o de la diplomàcia és el mateix per a tots els residents. Mantenir la localització de l'IEF és a les proves de sensibilitat.
   - **Programes de l'Estat i dels organismes que també eren a l'SCPT 2014:** la part no regionalitzada es reparteix amb la distribució que l'SCPT 2014 va fer d'aquell programa.
   - **Energia (425A).** El 2022 l'IEF regionalitza dins aquest programa la compensació dels sobrecostos dels sistemes elèctrics no peninsulars (782 M€: Balears 380, Canàries 381, Ceuta i Melilla 21). El 2021 no ho fa i el programa ve sencer sense repartir (4.457 M€). Perquè els dos anys siguin coherents, el 2021 se'n separen els 489,8 M€ que els PGE de 2021 hi destinen (crèdit 23.03.000X.739, segons la CNMC) i es reparteixen amb la distribució de l'IEF de 2022 (Balears, 238 M€). La resta del programa (ajudes i transferències al sistema energètic d'àmbit estatal: 11.140 M€ el 2022) es reparteix per població: la distribució de l'SCPT 2014 del 425A correspon a un programa de 358 M€ de contingut diferent.
   - **FEAGA del 2021.** El 2021 l'IEF no regionalitza el fons agrícola europeu (412M, 5.409 M€). Es fa servir la distribució que l'IEF en fa el 2022 (Balears, 0,30 %), en lloc de la població (2,6 %).
   - **La resta:** Seguretat Social, mútues, fons europeus, inversions d'empreses públiques i programes nous. Es fa servir la part regionalitzada de la mateixa fila si és almenys la meitat de la fila, i la població si no ho és.
4. **Consolidació amb la UE, com a l'SCPT.** No es compten ni l'aportació al pressupost de la UE (programa 943M) ni els fons que se'n reben. Sí que es compta la despesa que financen.
5. **Finançament autonòmic.** En **valor real**, la quantitat efectivament transferida aquell any. L'SCPT també segueix aquest criteri. Inclou els fons COVID del 2021: el fons extraordinari de 13.500 M€ i la línia d'ajuts a empreses de 7.000 M€, de la qual corresponen 856 M€ a les Balears.

**Àmbit.** Són les 15 comunitats de règim comú més Ceuta i Melilla, agregades com a l'SCPT. Navarra i el País Basc en queden fora perquè l'IEF no en publica els ingressos. La part de la despesa no regionalitzada que els correspondria es descompta amb el mateix indicador. Per tant, la neutralització i la «mitjana» són les del règim comú.

**Homogeneïtzació del 2021.** Al llibre de la Seguretat Social del 2021 hi falten files que sí que hi ha al del 2022:
- les transferències no contributives: complements a mínims, ingrés mínim vital, protecció familiar, farmàcia…;
- la despesa de personal i de funcionament;
- alguns ingressos menors.

En total són 21.561 M€ de despesa i 1.112 M€ d'ingressos. S'hi afegeixen amb la distribució territorial del 2022, escalades amb la relació 2021/2022 de les files comunes (0,958 per a la despesa i 0,949 per als ingressos). Sense aquest ajust, el saldo de les Balears del 2021 seria de +0,43 % del PIB en lloc de −0,30 %.

**IRPF del 2021.** Segons la presentació de l'IEF, els valors del finançament autonòmic són pressupostaris: entregues a compte de l'any més la liquidació de l'any n−2. El 2022, la fila «IRPF, valor normativo» coincideix exactament amb la liquidació definitiva de l'any (FEDEA, quadre A.6). El 2021, en canvi, no hi coincideix:

| Balears, 2021 | IRPF | Quota |
|---|---|---|
| Fitxer de l'IEF | 1.498 M€ | 3,0 % |
| Liquidació definitiva | 1.394 M€ | 2,7 % |

Comprovat en una revisió posterior: per repartir l'IRPF segons la residència del contribuent, l'indicador correcte és la liquidació de l'any. Per això s'usa la liquidació per als dos anys. Amb la fila de l'IEF, el saldo de les Balears del 2021 seria de −1,15 % del PIB.

**Proves de sensibilitat** (Balears, saldo neutralitzat per població, % del PIB):

| Variant | 2021 | 2022 |
|---|---|---|
| Base | −0,30 | −5,02 |
| Turistes estrangers no separats (θ = 0) | −0,38 | −5,21 |
| Atur amb la distribució de l'SCPT 2014, en lloc del SEPE de l'any | −2,44 | −5,49 |
| Tots els programes no regionalitzats per població | −0,42 | −4,93 |
| IRPF amb la fila pressupostària de l'IEF, en lloc de la liquidació | −1,15 | −5,02 |
| 2021 sense homogeneïtzar la Seguretat Social | +0,43 | — |
| Béns públics purs: mantenint la part que l'IEF localitza (bases, seus) | −0,38 | −5,27 |
| Sense la despesa del Mecanisme de Recuperació i Resiliència ni de REACT-UE (com la Generalitat) | −0,30 | −5,17 |
| ITP amb la distribució de la càrrega de l'SCPT 2014 tal com ve (sense la recaptació de l'any) | −0,04 | −4,68 |
| ITP: criteri anterior (només el 25 % de les Balears, per població) | −1,09 | −5,80 |
| ITP on es recapta, sense cap correcció | −1,74 | −6,44 |
| ITP del 2022 amb la fila de l'IEF (normativa per a les Balears) | — | −5,81 |
| 2021: compensació extrapeninsular amb la distribució de l'SCPT 2014 (programa 492M, Balears 21 %) | −0,78 | — |
| 2021: compensació extrapeninsular sense regionalitzar (criteri anterior) | −1,10 | — |
| 2021: FEAGA per població (criteri anterior) | +0,11 | — |
| Resta del 425A amb la distribució de l'SCPT 2014 (criteri anterior) | −0,23 | −4,87 |
| Interessos sense les transferències del finançament a la base (criteri anterior) | −0,21 | −4,91 |
| Tots els criteris anteriors a la revisió independent de desembre de 2026 | −1,32 | −5,53 |
| IVA i especials segons el consum territorial (turistes inclosos), com la Generalitat de Catalunya | −3,75 | −7,77 |

**Revisió independent (desembre de 2026).** Un revisor independent va comprovar que el 2011–2014 reprodueix exactament els quadres oficials de l'SCPT i va trobar, en l'estimació 2021–2022, tres desviacions respecte del criteri de l'SCPT i dues claus poc representatives. S'han corregit totes cinc:
- l'ITP es repartia corregint només un 25 % del de les Balears;
- el 2021 la compensació extrapeninsular no es regionalitzava;
- el 2021 el FEAGA es repartia per població;
- la resta del 425A es repartia amb una clau de 2014 d'un programa diferent;
- la base dels interessos excloïa tot el finançament territorial.

L'efecte conjunt sobre les Balears és de +1,02 punts el 2021 (de −1,32 a −0,30 %) i de +0,51 el 2022 (de −5,53 a −5,02 %). La fila «tots els criteris anteriors» de la taula reprodueix les xifres publicades abans.

**Impostos sobre el consum: consum dels residents o consum territorial.** L'SCPT atribueix l'IVA i els especials segons el **consum dels residents** i reparteix per població el que paguen els turistes estrangers. La Generalitat de Catalunya fa servir, en els dos enfocaments de la seva balança, els indicadors amb què el sistema de finançament cedeix aquests impostos, que mesuren el **consum territorial** (el que es consumeix al territori, turistes inclosos). Al seu quadre A.I.2, l'IVA i els impostos especials imputats a Catalunya són idèntics en els dos enfocaments (2022: 10.008 M€ d'IVA, el 19,8 %). Amb el consum territorial (quadre A.6 de FEDEA, liquidació de l'any), les Balears hi aporten el 3,7 % de l'IVA del 2022 en lloc del 3,1 %. El 2021 l'indicador dona el 4,0 %, més que el 2022 malgrat la caiguda del turisme, perquè no és del tot contemporani. És la diferència de criteri que més pesa per a les Balears. L'article mostra el saldo de les Balears i el rànquing de tots els anys amb tots dos criteris (per al 2011–2014, vegeu més avall) (`docs/data/variant_iva_turistes.json`, generat per `build_dataset.py`).

L'única hipòtesi de càrrega-benefici que pesa és la de l'atur. Per això es fa servir la despesa real de l'any. La quota de les Balears en la despesa d'atur va ser del 4,94 % el 2021 (ERTO en un any de turisme molt baix), del 3,56 % el 2022 i del 2,64 % el 2014.

**Validacions** (`scripts/validate.py`):
1. Cada partida conserva el seu import en repartir-la.
2. La despesa d'atur imputada és coherent amb la despesa total del SEPE: 27.298 M€ davant 26.360 M€ el 2021, i 20.653 M€ davant 20.786 M€ el 2022.
3. Els saldos relatius per comunitat tenen una correlació amb els de l'SCPT 2014 (% del PIB) de 0,961 el 2021 i de 0,992 el 2022.
4. La suma dels saldos neutralitzats és zero.
5. L'IRPF de la liquidació del 2022 (FEDEA) coincideix amb el de l'IEF, comunitat per comunitat.
6. Els béns públics purs es reparteixen exactament per població.
7. L'ITP i AJD de les Balears s'imputa amb la relació càrrega/recaptació de l'SCPT 2014 (0,454).
8. El 2021, la compensació extrapeninsular (489,8 M€) es regionalitza amb la distribució de l'IEF 2022, i el FEAGA amb la del 2022.
9. Els interessos es reparteixen sobre la despesa sense tributs cedits ni fons europeus.

**Desviacions respecte de l'SCPT.** El mètode segueix l'SCPT allà on les dades ho permeten: els béns públics purs es reparteixen sencers per població i l'ITP s'imputa per la residència del comprador. Les diferències que queden, totes amb prova de sensibilitat o quantificades, són:
- **ITP i AJD:** l'SCPT feia servir el consum i les compres d'habitatge per residència del comprador (dades notarials). Aquí s'aplica a la recaptació de l'any la relació càrrega/recaptació que en resulta a l'SCPT 2014, comunitat per comunitat (vegeu les limitacions).
- **Impost de societats:** el terç del capital es reparteix per l'excedent brut d'explotació de cada comunitat, perquè no hi ha dades de rendes de fons propis per residència del propietari. Probablement sobreestima una mica la càrrega de les Balears, on l'activitat turística és en part propietat de no residents.
- **Neutralització:** només entre les comunitats de règim comú (vegeu el contrast amb el 2014).
- **IRPF:** amb la quota normativa de la liquidació del sistema de finançament, en lloc de la quota líquida per residència; tots dos mesuren la càrrega dels residents.
- **Distribucions de 2014:** la part no regionalitzada dels programes es reparteix com ho feia l'SCPT 2014, perquè no hi ha indicadors més recents per programa.

**Contrast amb el 2011–2014: l'efecte del perímetre.** Recalculant l'SCPT oficial només amb el règim comú, el saldo de les Balears queda menys negatiu que l'oficial: 0,15 punts el 2011, 0,17 el 2012, 0,19 el 2013 i 0,34 el 2014 (−5,43 % davant −5,77 %). No és una prova del mètode d'imputació, sinó l'efecte d'excloure Navarra i el País Basc de la neutralització. Per al 2021–2022 se'n fa una aproximació (`scripts/descomposicio_blocs.py`, `data/processed/perimetre_foral.csv`): al 2011–2014, el saldo per habitant dels dos territoris forals supera el de la mitjana del règim comú en un 2,7–5,9 % del PIB per habitant d'Espanya. Aplicant aquest interval al 2021–2022, el saldo de les Balears amb el perímetre complet de l'SCPT seria:

| Balears, % del PIB | 2021 | 2022 |
|---|---|---|
| Règim comú (sèrie de la web) | −0,30 | −5,02 |
| Perímetre complet, aproximat | −0,47 a −0,66 | −5,17 a −5,35 |

**D'on surt el saldo** (`data/processed/descomposicio_balears.csv`). Aportació de cada bloc al saldo neutralitzat de les Balears (règim comú), en punts del PIB de les Balears. Els ingressos resten. Els blocs sumen el saldo.

| Bloc | SCPT 2013 | SCPT 2014 | Estimació 2021 | Estimació 2022 |
|---|---|---|---|---|
| IRPF | +0,12 | −0,14 | −0,22 | −0,93 |
| IVA | −0,54 | −0,55 | −1,17 | −0,98 |
| Impostos especials i electricitat | −0,24 | −0,28 | −0,28 | −0,21 |
| ITP i AJD | −0,06 | −0,06 | −0,31 | −0,39 |
| Impost de societats | −0,01 | −0,09 | −0,11 | −0,24 |
| Cotitzacions socials | −0,82 | −1,10 | −0,13 | −1,20 |
| Tributs municipals i propis de les comunitats | −0,85 | −0,99 | — | — |
| Resta d'ingressos | +0,04 | +0,01 | −0,30 | −0,23 |
| **Ingressos** | **−2,37** | **−3,19** | **−2,52** | **−4,19** |
| Finançament autonòmic | +0,40 | +0,69 | +3,63 | +1,47 |
| Finançament local | +0,25 | +0,32 | −0,30 | −0,28 |
| Protecció social (pensions, atur…) | −2,72 | −2,60 | −1,45 | −2,39 |
| Ajudes regionals: transport i energia | +0,47 | +0,84 | +1,36 | +1,62 |
| Interessos del deute | −0,57 | −0,60 | −0,14 | −0,23 |
| Resta de despesa | −1,11 | −0,89 | −0,88 | −1,02 |
| **Despeses** | **−3,29** | **−2,24** | **+2,22** | **−0,83** |
| **Saldo** | **−5,65** | **−5,43** | **−0,30** | **−5,02** |

Els béns públics purs no hi apareixen perquè, repartits per població, la seva aportació és zero.

El saldo total del 2022 s'assembla al del 2013–2014, però la composició és diferent: els ingressos hi pesen uns 1,0 punts més en contra que el 2014 i les despeses, uns 1,4 punts més a favor. Les diferències principals:
- **Tributs municipals i propis de les comunitats.** No són a les dades de l'IEF. Entren alhora als ingressos i al finançament, i per això no afecten el saldo, però sí la composició.
- **IRPF i IVA.** Pesen més en contra. La quota de les Balears en l'IRPF de la liquidació puja del 2,5 % al 2,9 %, i en l'IVA, del 2,8 % al 3,1 %.
- **Finançament autonòmic.** Hi aporta +1,47 punts, davant +0,69 el 2014.
- **Ajudes a l'energia i al transport.** Aporten +1,62 punts, davant +0,84 el 2014, sobretot per la compensació extrapeninsular.

El 2021 és atípic: la Línia COVID d'ajuts a empreses aporta +2,3 punts, i els ERTO redueixen les cotitzacions i augmenten l'atur.

**Resultats** (saldo neutralitzat per població, % del PIB):

| | 2021 | 2022 |
|---|---|---|
| Illes Balears | −0,3 (−90 M€) | −5,0 (−1.866 M€; −1.586 €/hab) |
| Madrid | −11,4 | −10,2 |
| Catalunya | −4,7 | −4,2 |
| País Valencià | −1,4 | −1,8 |
| Andalusia | +6,0 | +5,4 |
| IAF de les Balears | 102,1 | 115,6 |
| Balears amb el consum territorial | −3,7 (−1.125 M€) | −7,8 (−2.889 M€; −2.456 €/hab) |

Amb aquesta estimació, el 2022 les Balears tornen a ser la segona comunitat més deficitària del règim comú, després de Madrid, en un nivell molt semblant al de l'SCPT 2011–2014. Sobre el mateix perímetre, els anys 2011–2014 van entre −4,9 % i −5,7 %. El 2021 són la quarta, després de Madrid, Catalunya i el País Valencià, amb un saldo pròxim a zero. El 2021 és un any excepcional: hi pesen la COVID, la caiguda del turisme (que redueix els impostos sobre el consum imputats a les Illes), els ERTO i els fons extraordinaris.

**Sèrie de l'article (règim comú, 2011–2022).** Perquè l'estimació tingui perspectiva temporal, la web la mostra al costat dels anys 2011–2014 de l'SCPT oficial, recalculats sobre el mateix perímetre. Es fan servir els ingressos i les despeses oficials de cada comunitat, i el saldo neutralitzat per població es recalcula sense Navarra ni el País Basc. No es modifica cap dada oficial: només canvia el conjunt de comunitats entre les quals es reparteix el dèficit de l'Estat.

| Balears, % del PIB | 2011 | 2012 | 2013 | 2014 |
|---|---|---|---|---|
| Oficial | −5,71 | −5,07 | −5,84 | −5,77 |
| Règim comú | −5,56 | −4,90 | −5,65 | −5,43 |
| Oficial revisat l'any següent | — | −6,34 | −5,91 | — |

El PIB del 2011 és el que fa servir l'informe per als percentatges publicats, inferit dels saldos publicats (M€ ÷ %). El llibre de resultats en dona un de revisat, entre un 0 i un 3 % més alt segons la comunitat (Balears: 26.633 M€ davant ~25.972 M€). Amb aquell PIB, l'oficial seria del −5,57 %. La revisió del 2012 que va publicar l'informe del 2013 és 1,27 punts més negativa per a les Balears (vegeu 6.4); la web en mostra l'edició original, que és la que té ingressos i despeses.

Els dos trams segueixen la mateixa metodologia, però el 2011–2014 la imputació la va fer Hisenda i el 2021–2022 aquesta web. Al codi, la sèrie s'anomena `rc`.

**Consum territorial, 2011–2014.** Hisenda només va publicar el criteri del consum dels residents. Per poder comparar tota la sèrie amb els dos criteris, `scripts/territorial_2011_2014.py` calcula el consum territorial dels anys de l'SCPT amb el mateix enfocament que el 2021–2022:
- Es mantenen els totals de règim comú que va repartir l'SCPT de l'IVA (I121), dels impostos especials (I122, sense l'electricitat ni el de matriculació) i de l'ITP i AJD (I127). Només canvia com es reparteixen.
- **IVA:** segons l'índice de consumo territorial de la liquidació del sistema de finançament de cada any (Ministeri d'Hisenda, quadre 1.9.3.3, columna 2). Canàries i Ceuta i Melilla hi tenen pes zero, perquè no hi ha IVA.
- **Especials:** segons la columna 3 del mateix quadre (alcohol, cervesa, productes intermedis, hidrocarburs i tabac), menys l'electricitat del quadre 1.8.2. Ceuta i Melilla mantenen la seva part de l'SCPT.
- **ITP i AJD:** segons la recaptació real de cada comunitat (de la Fuente, quadre A.4.b de les notes sobre la liquidació de 2011, 2012 i 2014). No s'ha trobat la del 2013: s'hi fa servir la mitjana de les quotes del 2012 i el 2014. Ceuta i Melilla mantenen la seva part de l'SCPT.
- Després es torna a neutralitzar per població sobre el règim comú.

| Balears | 2011 | 2012 | 2013 | 2014 |
|---|---|---|---|---|
| Quota de l'IVA, consum dels residents (SCPT) | 2,8 % | 2,9 % | 2,8 % | 2,8 % |
| Quota de l'IVA, consum territorial (liquidació) | 4,1 % | 4,0 % | 3,5 % | 3,5 % |
| Quota de l'ITP, recaptació real | 4,1 % | 5,0 % | 5,5 % | 6,0 % |
| Saldo, consum dels residents (% del PIB) | −5,56 | −4,90 | −5,65 | −5,43 |
| Saldo, consum territorial (% del PIB) | −8,69 | −7,73 | −8,02 | −8,08 |
| Saldo, consum territorial (M€) | −2.256 | −2.024 | −2.075 | −2.124 |
| Lloc entre les 15 comunitats | 1a | 2a | 2a | 2a |

L'IVA explica la major part de la diferència (entre 1,5 i 2,5 punts de PIB), l'ITP entre 0,3 i 0,6 punts i els especials entre 0,2 i 0,4. Amb aquest criteri, el 2011 les Balears van ser la comunitat més deficitària, per davant de Madrid (−8,09 %). Validacions: l'IVA de la liquidació llegit comunitat per comunitat coincideix amb el total del quadre, els ingressos totals del règim comú es conserven i els saldos neutralitzats sumen zero cada any. Fonts a `data/raw/hacienda_liquidacions/` i `data/raw/fedea/`.

**Limitacions conegudes:**
- **Termes pressupostaris.** El finançament autonòmic és el que es va pagar aquell any, que inclou liquidacions d'anys anteriors.
- **Dèficit agregat del 2021.** És de 109.909 M€, superior al dèficit de l'Administració central en comptabilitat nacional. Hi influeixen el criteri de caixa, la consolidació amb la UE i la homogeneïtzació. Per això el 2021 s'ha de llegir amb prudència, sobretot el saldo sense neutralitzar.
- **Indicadors del 2022 aplicats al 2021.** Alguns indicadors només són al llibre del 2022 (ocupats públics, primes, loteries, vehicles). L'indicador de consum de l'IEF del 2021 és de 2019.
- **ITP i AJD.** L'SCPT repartia l'ITP i l'AJD segons la residència del comprador (consum i compres d'habitatge, amb dades notarials), i les compres dels estrangers, per població. No hi ha dades publicades de l'import pagat per no residents a cada comunitat. Per això s'aplica a la recaptació de cada comunitat la relació entre la seva quota de càrrega i la de recaptació a l'SCPT 2014 (Balears: 0,454; la comunitat que en té una de més baixa). Equival a suposar que la part de l'ITP de cada comunitat que paguen residents d'altres llocs o estrangers és la mateixa que el 2014. A les Balears, els estrangers fan prop del 34 % de les compres d'habitatge (Registradores, 2022) i els no residents un 28 % (MITMA, segon trimestre de 2022), i paguen preus més alts; per tant, és plausible. Proves: la distribució de la càrrega de l'SCPT 2014 tal com ve (+0,34 punts el 2022) i el criteri anterior, que només treia el 25 % de les Balears (−0,78 punts). Amb el criteri del consum territorial no s'aplica, perquè aquest criteri compta els impostos allà on es paguen.
- **Fons europeus de recuperació.** S'inclou la despesa del MRR, com l'SCPT incloïa les ajudes europees. La Generalitat l'exclou. Treure-la fa el saldo de les Balears del 2022 0,14 punts més negatiu, perquè les Illes en van rebre més que la seva part de població; el 2021 l'efecte és nul perquè l'IEF gairebé no el regionalitza.
- **Mútues.** Les «otras transferencias corrientes» de les mútues (4.100 M€ el 2022) poden ser en part transferències internes. Treure-les canviaria el saldo de les Balears en uns −26 M€.
- **Ceuta i Melilla.** El seu saldo varia molt entre anys (+23 % del PIB el 2021 i +34 % el 2022), sobretot per la cobertura diferent de l'INGESA en els llibres de la Seguretat Social. No s'hi ha de donar importància.


---

## 6. Incidències de les fonts

### 6.1 No hi ha dades oficials després del 2014
L'SCPT es va interrompre i cap institució ha publicat després balances per a totes les comunitats. Les xifres oficials més recents per a les Balears són de 2014. Del 2015 al 2020 no hi ha cap dada, ni oficial ni pròpia. Per al 2021 i el 2022 hi ha l'estimació pròpia de la secció 5.6, que no s'ha d'empalmar amb l'SCPT.

### 6.2 El flux monetari només existeix per al 2005
És l'únic any amb FM oficial per a totes les comunitats (IEF 2008).

### 6.3 Errada al quadre 5 de l'informe SCPT 2012
Els valors en €/hab del saldo relatiu no són coherents amb els M€ i la població del mateix informe. Per exemple:

- Navarra: 573 €/hab al quadre 5 de l'informe.
- El llibre de resultats en Excel i el càlcul propi (M€ / població) donen 417 €/hab.

En canvi, el valor de les Balears (−1.189,8 €/hab, saldo relatiu original) coincideix en totes tres fonts. La web fa servir el càlcul coherent (M€ / població).

### 6.4 Revisions de l'SCPT
Cada informe revisa el saldo relatiu de l'any anterior (quadre 7). Segons l'informe de 2013, les dades de 2012 «han sido revisados para incorporar ciertas mejoras metodológicas menores y a la corrección de algunos errores». Per a les Balears:

| Any | Informe original | Revisió de l'any següent |
|---|---|---|
| 2011 | −1.483 M€ (−5,71 % del PIB) | Sense canvis |
| 2012 | −1.327 M€ (−5,07 %) | −1.658 M€ (−6,34 %), informe de 2013 |
| 2013 | −1.511 M€ (−5,84 %) | −1.530 M€ (−5,91 %), informe de 2014 |
| 2014 | −1.516 M€ (−5,77 %) | No hi ha informe posterior |

**Quina xifra mostra la web.** Les revisions només publiquen el saldo relatiu, no els ingressos, les despeses ni el saldo absolut. Si es mostrés la revisió, la mateixa fila de dades barrejaria dues edicions. Per exemple, les Balears 2012 donarien −6,34 % amb el criteri de població però ≈ −5,1 % amb els altres criteris, només pel canvi d'edició. Per això:
- els gràfics i les neutralitzacions fan servir sempre **l'informe original de cada any**, internament coherent;
- el valor revisat apareix al quadre emergent i a la taula de la web, i a les columnes `pub_rel_rev_meur` i `pub_rel_rev_pct_pib` de les dades.

### 6.5 Règims forals
El País Basc i Navarra tenen concert i conveni econòmic. Els seus saldos depenen del càlcul del cupo i de l'aportació, i no són comparables amb els de règim comú. A la web es marquen amb un asterisc.

---

## 7. Validacions automàtiques (`scripts/validate.py`)

Cada vegada que es reconstrueix la base de dades es fan aquestes comprovacions. Si alguna falla, l'script s'atura amb error.

### 7.1 Coherència interna de les dades publicades

1. **Identitat comptable.** `despesa − ingrés = saldo`. Toleràncies:

   | Font | Tolerància |
   |---|---|
   | SCPT | 2,5 M€ (arrodoniment dels informes) |
   | Barberán i Uriel (2018) | 0,25 M€ |
   | Resta | 0,01 |

2. **Suma de territoris = total d'Espanya publicat.** Excepte en el CB de l'IEF, on hi ha «Resto del Mundo».
3. **Saldo en % del PIB recalculat = publicat.** Tolerància de 0,012 punts. Per a l'SCPT 2012–2014, 0,06 punts, perquè el PIB del llibre de resultats pot ser d'una versió lleugerament diferent de la de l'informe.
4. **La població de l'SCPT és coherent amb els €/hab publicats.** L'any 2012 queda exclòs per l'errada 6.3.

### 7.2 Comprovació dels càlculs propis contra xifres publicades

5. **Les neutralitzacions sumen zero** entre territoris, any per any.
6. **SCPT.** La neutralització per població calculada aquí reprodueix el saldo relatiu oficial de cada informe, amb una diferència de 4 M€ o menys.
7. **Barberán i Uriel (2018) = Uriel i Barberán (2007)** un cop passat a euros corrents:
   - per comunitat, en 1991–1996 (diferència relativa inferior al 0,2 %);
   - per al total d'Espanya, en 1991–2004: ingressos, despeses i PIB (inferior al 0,1 %).
8. **Barberán i Uriel (2018), taula 5.** Saldos neutralitzats, mitjana 1991–2011, totes les comunitats:

   | Criteri | Tolerància | Diferència màxima actual |
   |---|---|---|
   | Ingressos | 1 M€ de 2011 | 0,5 |
   | Despeses | 1 M€ de 2011 | 0,4 |
   | Població | 15 M€ de 2011 | 11,8 |
   | PIB | 25 M€ de 2011 | 18,6 |

9. **Barberán i Uriel (2018), taula 6.** IAF mitjà 1991–2011 de totes les comunitats, ±0,06.
10. **Barberán i Uriel (2018), taula 1.** Mitjanes 1991–2011:
    - ingressos en % del PIB, ±3,5 % (desviació mitjana actual: 0,9 %);
    - ingressos per habitant, ±2 % (desviació mitjana actual: 0,5 %).
11. **Euros de 2022 (4.1).** Hi ha factor per a tots els anys 1991–2022, el de 2022 és 1, i per a Barberán i Uriel l'import en euros de 2022 és el publicat en euros de 2011 × P_2022/P_2011 (±0,01 %).

Resultat actual: **totes les comprovacions superades**.

### 7.2 bis Estimació 2021–2022
Per a cada any es comprova:
- que cada partida conserva el seu import en repartir-la;
- que la suma dels saldos neutralitzats és zero;
- que la correlació amb el saldo relatiu de l'SCPT 2014 és superior a 0,8.

També s'imprimeixen la despesa d'atur imputada davant la del SEPE i el pes dels turistes estrangers (θ). Detall a la secció 5.6.

### 7.3 Grau d'exactitud de cada càlcul propi

| Càlcul | Exactitud |
|---|---|
| Fórmula de neutralització | Reprodueix exactament l'SCPT i la taula 5 de Barberán i Uriel (ingressos i despeses, a la unitat) |
| IAF | Reprodueix exactament la taula 6 de Barberán i Uriel |
| Barberán i Uriel 1991–2004 en euros corrents | Exacte: deflactor dels autors |
| Barberán i Uriel 2005–2011 en euros corrents | Error possible ≤ 0,4 % (deflactor de l'INE) |
| Barberán i Uriel, % del PIB | Desviació mitjana de 0,9 % respecte de les mitjanes publicades; 0,0 % per a les Balears |
| Barberán i Uriel, per habitant | Desviació mitjana de 0,5 %; 0,9 % per a les Balears |
| SCPT 2012, PIB inferit | Error ≤ 0,1 % per a les Balears |
| Uriel i Barberán (2007), PIB i població implícits | Error d'arrodoniment inferior al 0,05 % |
| IEF i SCPT, per habitant | Població del padró, la mateixa que usa l'SCPT. L'IEF no en publica |
| Estimació 2021–2022 (secció 5.6) | Sense xifra oficial per comparar. Correlació de 0,96–0,99 amb l'SCPT 2014. Amb el règim comú sol, el saldo de les Balears queda entre 0,15 i 0,34 punts per sota (menys negatiu) del de l'SCPT complet (2011–2014); aproximació amb el perímetre complet a la secció 5.6 |

---

## 8. Resum de resultats per a les Illes Balears

Saldo en % del PIB regional. Negatiu = dèficit.

| Font | Any | Observat | Neutralitzat per població |
|---|---|---|---|
| Uriel i Barberán (2007) | 1991–2001 | −0,7 a −6,8 | −6,0 a −7,1 |
| Uriel i Barberán (2007) | 2002–2005 | −4,0 a −6,1 | −3,7 a −4,8 |
| Barberán i Uriel (2018) | 2006–2008 | −6,5 / −6,7 / −2,0 | −4,8 / −4,5 / −3,9 |
| Barberán i Uriel (2018) | 2009–2011 | +7,1 / +4,2 / +2,6 | −0,9 / −0,7 / −0,8 |
| Barberán i Uriel (2018) | mitjana 1991–2011 | −3,0 | IAF 120,5 |
| IEF CB (4 variants) | 2005 | −7,5 a −8,6 | −6,4 a −7,3 |
| IEF FM (2 variants) | 2005 | −14,2 / −14,0 | −13,0 / −12,8 |
| SCPT | 2005 | — | −7,4 (A) |
| SCPT | 2011–2014 | −1,4 / −1,6 / −1,2 / −2,5 | −5,7 / −5,1 / −5,8 / −5,8 |
| SCPT, revisat l'any següent | 2012–2013 | — | −6,3 / −5,9 |
| Estimació pròpia, dades de l'IEF (secció 5.6) | 2021 / 2022 | +9,4 / −1,0 | −0,3 / −5,0 |

**Lectura.** Amb qualsevol font i enfocament, i un cop neutralitzat el dèficit central, les Balears tenen un saldo fiscal negatiu. També tenen sempre un IAF superior a 100, és a dir, són contribuents nets. En el darrer any oficial (SCPT 2014) són la segona comunitat més deficitària en % del PIB, després de Madrid. La magnitud depèn molt de l'enfocament:

| Enfocament (2005) | Saldo neutralitzat |
|---|---|
| Càrrega-benefici | ≈ −6 a −7 % |
| Flux monetari | ≈ −13 % |

---

## 9. Referències

- Barberán, R. (2001). *Variaciones metodológicas y resultados en el cálculo de balanzas fiscales regionales*. Madrid: Instituto de Estudios Fiscales.
- Barberán, R. (2006b). Las balanzas fiscales regionales. *Economistas*, 108, 206–211.
- Barberán, R. i Uriel, E. (2018). Balanzas fiscales y redistribución territorial en España, 1991–2011. *Hacienda Pública Española / Review of Public Economics*, 224, 37–85.
- Comisión de expertos (2006). *Informe sobre metodología de cálculo de las balanzas fiscales*. Madrid: Instituto de Estudios Fiscales (publicat el 2008).
- de la Fuente, Á., Barberán, R. i Uriel, E. (2014). *Un sistema de cuentas públicas territorializadas para España: metodología y resultados para 2011*. FEDEA, EEE 2014/03.
- de la Fuente, Á., Barberán, R. i Uriel, E. *Un sistema de cuentas públicas territorializadas para España: metodología y resultados para 2005*. FEDEA.
- de la Fuente, Á. (2017). ¿Qué nos dicen las Cuentas Territorializadas? FEDEA, EEE 2017/20.
- de la Fuente, Á. (2019). Balanzas fiscales: ¿qué son y para qué sirven? FEDEA, EEE 2019/08.
- de la Fuente, Á. (2024). Las balanzas fiscales y algunas cuestiones relacionadas. FEDEA, Apuntes 2024/19.
- Instituto de Estudios Fiscales (2008). *Las balanzas fiscales de las CC.AA. españolas con las AA.PP. centrales 2005*. Madrid, 15-7-2008.
- Ministerio de Hacienda. *Sistema de Cuentas Públicas Territorializadas*, informes i llibres de resultats de 2011, 2012, 2013 i 2014.
- Generalitat de Catalunya (2014). *Metodología y cálculo de la balanza fiscal de Cataluña con el sector público central en 2011*. Monografies 16/2014 (citada per Barberán i Uriel 2018).
- Uriel, E. i Barberán, R. (2015). *Las balanzas fiscales de las comunidades autónomas con la Administración Pública Central, 1991–2011*. València: Publicacions de la Universitat de València.
- Uriel, E. i Barberán, R. (2007). *Las balanzas fiscales de las comunidades autónomas con la Administración Pública Central (1991–2005)*. Bilbao: Fundación BBVA.
- INE. Comptabilitat Regional d'Espanya (taules 82284 i 82286), Padró municipal (taula 2853), Estadística Continua de Població (taula 56940) i EGATUR (taula 75714), via l'API `servicios.ine.es/wstempus`.
- Instituto de Estudios Fiscales. *Cuentas territorializadas, primera fase: datos de base* de 2021 (2024) i 2022 (2025). https://www.ief.es/investigacion/saldosFiscales.vbhtml
- Servicio Público de Empleo Estatal. *Gasto en prestaciones por desempleo* (dades obertes), 2014, 2021 i 2022.
- de la Fuente, Á. *La liquidación de 2021 del sistema de financiación de las comunidades autónomas de régimen común*. FEDEA, EEE 2023/25.
- de la Fuente, Á. *La liquidación de 2022 del sistema de financiación de las comunidades autónomas de régimen común*. FEDEA, EEE 2024/26.
