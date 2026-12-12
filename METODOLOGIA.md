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
| PIB | PIB regional / PIB total | Criteri alternatiu, inclòs aquí com a anàlisi de sensibilitat (càlcul propi) |
| Ingressos | Ingressos imputats / total | Criteri alternatiu: el dèficit es «paga» en proporció a la contribució (càlcul propi) |
| Despeses | Despesa imputada / total | Criteri alternatiu: el dèficit es reparteix segons el benefici rebut (càlcul propi) |
| Sense neutralitzar | `N_i = S_i` | Saldo observat, tal com el publiquen les fonts. És el que publiquen l'IEF (2008), que declara expressament que «no se introduce ajuste alguno» per compensar el dèficit o superàvit central, i Uriel i Barberán |

**Estatus de cada xifra:**
- **SCPT, població.** La web mostra el **saldo relatiu oficial publicat**, en la darrera revisió disponible (vegeu 6.4). El càlcul propi amb la fórmula anterior el reprodueix amb una diferència de 4 M€ o menys. Es conserva a la columna `n_pob_calc_meur` com a validació.
- **Totes les altres neutralitzacions** (tots els criteris per a Uriel–Barberán i l'IEF, i PIB/ingressos/despeses per a l'SCPT) són **càlcul propi** a partir dels saldos absoluts publicats.

### 3.1 Índex d'autofinançament (IAF)

```
IAF_i = (I_i / Σ I) / (G_i / Σ G) × 100
```

- `I` són els ingressos imputats i `G` la despesa imputada.
- Si `IAF > 100`, el territori aporta una proporció dels ingressos més gran que la proporció de la despesa que rep: és contribuent net.
- L'IAF és **independent del dèficit central** i no necessita cap criteri de neutralització.
- El recomanen **Barberán i Uriel (2018)** com a indicador sintètic de comparació.
- **Estatus:** càlcul propi a la web per a totes les sèries, amb la fórmula dels autors.

---

## 4. Tercera decisió: l'àmbit institucional

Cada font defineix de manera diferent quines administracions formen el «sector públic central»:

| Font | Àmbit |
|---|---|
| Uriel i Barberán (2007), Barberán i Uriel (2018) | **Administració Pública Central** segons la comptabilitat nacional de la IGAE: Estat, organismes de l'Administració central i Seguretat Social |
| IEF (2008) | **Sector públic estatal**: l'anterior més les empreses públiques inversores i els fluxos amb la Unió Europea |
| SCPT (Hisenda) | **«Administració central augmentada»**: gairebé tot el sector públic. El finançament autonòmic i local hi apareix com a despesa i els tributs cedits com a ingrés |

**Conseqüència:** les xifres de fonts diferents **no s'han d'empalmar** en una sola sèrie. La web dibuixa cada font com una línia separada.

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
| Saldo relatiu (neutralitzat per població), M€, % PIB i €/hab | O | Quadre 12 (2011) o quadre 5 (2012–2014). Revisions: quadre 7 de l'informe de l'any següent |
| Població | O | Llibre de resultats (Excel), full «Resumen» |
| PIB 2011, 2013 i 2014 | O | Llibre de resultats, full «Resumen» |
| PIB 2012 | P | No figura al llibre de resultats. S'infereix com a `saldo_relatiu_M€ / (saldo_relatiu_%PIB / 100)` del quadre 5 |
| Saldo relatiu de 2005 | A | Estimació de de la Fuente, Barberán i Uriel amb la mateixa metodologia, recollida al quadre 14 de l'informe SCPT 2011 |
| Neutralitzacions per PIB, ingressos o despeses; IAF | P | Fórmules de la secció 3 |

**Notes:**
- Ceuta i Melilla s'hi presenten agregades.
- Per al 2005 només hi ha el saldo relatiu. La població de 2005 (per al càlcul en €/hab) és la mitjana del padró de l'INE.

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
| Població | P | Padró de l'INE: mitjana de l'1-1-2005 i l'1-1-2006 |
| Neutralitzacions i IAF | P | Fórmules de la secció 3, sobre la suma de les 19 comunitats i ciutats autònomes. «Resto del Mundo» queda exclòs |

**Sobre la transcripció.**
- Els quadres del PDF de l'IEF són imatges, de manera que s'han transcrit a mà.
- S'ha verificat, per a cada variant i territori, que `despesa − ingrés = saldo` i que la suma de les files dona el total publicat.
- També s'ha verificat que el percentatge sobre el PIB recalculat coincideix amb el publicat (secció 7).

### 5.3 Barberán i Uriel (2018): 1991–2011

**Autoria.** Ramón Barberán (Universitat de Saragossa) i Ezequiel Uriel (Universitat de València). *Balanzas fiscales y redistribución territorial en España, 1991–2011*, *Hacienda Pública Española / Review of Public Economics* 224, pàgines 37–85.

**Estatus.** Estimació acadèmica, no oficial, en una revista amb revisió per experts. Enfocament càrrega-benefici. Àmbit: Administració Pública Central.

**Origen de les variables:**

| Variable | Estatus | Origen |
|---|---|---|
| Ingressos, despeses i saldo en M€ **de 2011** | A | Taula A1 de l'article |
| Ingressos, despeses i saldo en euros corrents | P | M€ de 2011 × deflactor (vegeu més avall) |
| PIB 2000–2011 | O | INE, Comptabilitat Regional d'Espanya, vintage vigent (taula 82284) |
| PIB 1991–1999 | P | Retropolació (vegeu més avall) |
| Població 1991–2005 | A | Implícita d'Uriel i Barberán (2007): quadre 5.2 / quadre 5.4 |
| Població 2006–2011 | O | Padró de l'INE, mitjana anual (taula 2853) |
| Neutralitzacions i IAF | P | Secció 3 |

**Deflactor (P_t / P_2011).** Els autors publiquen en euros constants de 2011 amb el deflactor del PIB. Per tornar a euros corrents (i així poder calcular el % del PIB):

- **1991–1996.** Per a aquests anys, els M€ corrents d'Uriel i Barberán (2007) i els M€ de 2011 de l'article de 2018 són les mateixes dades, només deflactades.
  - El quocient `corrent_2007 / constant_2018` és el mateix per a totes les comunitats, amb una diferència inferior a 0,002. Es comprova amb un `assert`.
  - Aquest quocient és, doncs, el deflactor exacte dels autors.
- **1997–1999.**
  - El llibre de 2007 també dona els valors en euros de 2005. D'aquí s'obté el deflactor P_t/P_2005 dels autors.
  - S'enllaça amb la base 2011 amb el factor K = mitjana de 1991–1996 de (P_t/P_2011) / (P_t/P_2005).
  - Resulta K ≈ 0,903. El deflactor de l'INE dona 0,902 (P_2005/P_2011).
- **2000–2011.**
  - Deflactor implícit del PIB d'Espanya de l'INE (Comptabilitat Regional): PIB nominal (taula 82284) / índex de volum encadenat construït amb les taxes de variació en volum (taula 82286).
  - Base 2011 = 1.

**Retropolació del PIB 1991–1999.**

```
PIB_i,t = PIB_UB2007_i,t × PIB_INE_i,2000 / PIB_UB2007_i,2000
```

- El PIB implícit d'Uriel i Barberán (2007) és ingressos (quadre 5.1) / ingressos en % del PIB (quadre 5.6).
- Es fa així perquè el PIB vigent de l'INE és un 2–3 % més alt que el de la base antiga i no arriba abans del 2000.
- L'escalat per comunitat evita un salt artificial l'any 2000.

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

**IEF, març de 2024.** L'IEF va publicar dades de base territorialitzades de 2021 (nota de premsa d'Hisenda, 12-3-2024), però **no les balances**. Calcular-les requeriria fer tota la imputació, cosa que queda fora d'aquesta versió.

**Generalitat de Catalunya.** Publica balances per FM i CB, però **només per a Catalunya**. No permet comparar les Balears.

**Ángel de la Fuente (FEDEA).** Els seus treballs s'han consultat per a la discussió metodològica i no aporten sèries noves per a les Balears:
- EEE 2017/20 (*¿Qué nos dicen las Cuentas Territorializadas?*);
- EEE 2019/08 (*Balanzas fiscales: ¿qué son y para qué sirven?*);
- AP 2024/19 (*Las balanzas fiscales y algunas cuestiones relacionadas*).

---

## 6. Incidències de les fonts

### 6.1 No hi ha dades homogènies després del 2014
L'SCPT es va interrompre i cap institució ha publicat després balances per a totes les comunitats. Les xifres més recents per a les Balears són de 2014.

### 6.2 El flux monetari només existeix per al 2005
És l'únic any amb FM oficial per a totes les comunitats (IEF 2008).

### 6.3 Errada al quadre 5 de l'informe SCPT 2012
Els valors en €/hab del saldo relatiu no són coherents amb els M€ i la població del mateix informe. Per exemple:

- Navarra: 573 €/hab al quadre 5 de l'informe.
- El llibre de resultats en Excel i el càlcul propi (M€ / població) donen 417 €/hab.

En canvi, el valor de les Balears (−1.189,8 €/hab, saldo relatiu original) coincideix en totes tres fonts. La web fa servir el càlcul coherent (M€ / població).

### 6.4 Revisions de l'SCPT
Cada informe revisa el saldo relatiu de l'any anterior (quadre 7). La web mostra la **darrera revisió**; el valor original es conserva a `pub_rel_orig_*`. El cas més rellevant per a les Balears:

| SCPT 2012 | Saldo relatiu |
|---|---|
| Original | −1.327 M€ (−5,07 % del PIB) |
| Revisat a l'informe de 2013 | −1.658 M€ (−6,34 %) |

### 6.5 Règims forals
El País Basc i Navarra tenen concert i conveni econòmic. Els seus saldos depenen del càlcul del cupo i de l'aportació, i no són comparables amb els de règim comú. A la web es marquen amb un asterisc.

---

## 7. Validacions automàtiques (`scripts/validate.py`)

Cada vegada que es reconstrueix la base de dades es comprova:

1. **Identitat comptable.** `despesa − ingrés = saldo`. Toleràncies:

   | Font | Tolerància |
   |---|---|
   | SCPT | 2,5 M€ (arrodoniment dels informes) |
   | Barberán i Uriel (2018) | 0,25 M€ |
   | Resta | 0,01 |

2. **Suma de territoris = total d'Espanya publicat.** Excepte en el CB de l'IEF, on hi ha «Resto del Mundo».
3. **Saldo en % del PIB recalculat = publicat.**
   - Tolerància de 0,012 punts.
   - Per a l'SCPT 2012–2014, 0,06 punts, perquè el PIB del llibre de resultats pot ser d'un vintage lleugerament diferent.
4. **Les neutralitzacions sumen zero** entre territoris.
5. **La neutralització per població pròpia reprodueix el saldo relatiu oficial de l'SCPT**, amb una diferència de 4 M€ o menys.
6. **La població de l'SCPT és coherent amb els €/hab publicats.** L'any 2012 queda exclòs per l'errada 6.3.
7. **Barberán i Uriel (2018) = Uriel i Barberán (2007) per a 1991–1996**, un cop deflactat (diferència relativa inferior a 0,2 %).

Resultat actual: **totes les comprovacions superades**.

---

## 8. Resum de resultats per a les Illes Balears

Saldo en % del PIB regional. Negatiu = dèficit.

| Font | Any | Observat | Neutralitzat per població |
|---|---|---|---|
| Uriel i Barberán (2007) | 1991–2001 | −0,7 a −6,8 | −6,0 a −7,1 |
| Uriel i Barberán (2007) | 2002–2005 | −4,0 a −6,1 | −3,7 a −4,8 |
| Barberán i Uriel (2018) | 2006–2008 | −6,3 / −6,5 / −1,9 | −4,6 / −4,3 / −3,8 |
| Barberán i Uriel (2018) | 2009–2011 | +6,9 / +4,1 / +2,5 | −1,0 / −0,7 / −0,8 |
| IEF CB (4 variants) | 2005 | −7,5 a −8,6 | −6,4 a −7,3 |
| IEF FM (2 variants) | 2005 | −14,2 / −14,0 | −13,0 / −12,8 |
| SCPT | 2005 | — | −7,4 (A) |
| SCPT | 2011–2014 | −1,4 / −1,6 / −1,2 / −2,5 | −5,7 / −6,3 / −5,9 / −5,8 |

**Lectura.** Amb qualsevol font i enfocament, i un cop neutralitzat el dèficit central, les Balears tenen un saldo fiscal negatiu. En el darrer any oficial (SCPT 2014) són la segona comunitat més deficitària en % del PIB, després de Madrid. La magnitud depèn molt de l'enfocament:

| Enfocament (2005) | Saldo neutralitzat |
|---|---|
| Càrrega-benefici | ≈ −6 a −7 % |
| Flux monetari | ≈ −13 % |

---

## 9. Referències

- Barberán, R. i Uriel, E. (2018). Balanzas fiscales y redistribución territorial en España, 1991–2011. *Hacienda Pública Española / Review of Public Economics*, 224, 37–85.
- Comisión de expertos (2006). *Informe sobre metodología de cálculo de las balanzas fiscales*. Madrid: Instituto de Estudios Fiscales (publicat el 2008).
- de la Fuente, Á., Barberán, R. i Uriel, E. (2014). *Un sistema de cuentas públicas territorializadas para España: metodología y resultados para 2011*. FEDEA, EEE 2014/03.
- de la Fuente, Á., Barberán, R. i Uriel, E. *Un sistema de cuentas públicas territorializadas para España: metodología y resultados para 2005*. FEDEA.
- de la Fuente, Á. (2017). ¿Qué nos dicen las Cuentas Territorializadas? FEDEA, EEE 2017/20.
- de la Fuente, Á. (2019). Balanzas fiscales: ¿qué son y para qué sirven? FEDEA, EEE 2019/08.
- de la Fuente, Á. (2024). Las balanzas fiscales y algunas cuestiones relacionadas. FEDEA, Apuntes 2024/19.
- Instituto de Estudios Fiscales (2008). *Las balanzas fiscales de las CC.AA. españolas con las AA.PP. centrales 2005*. Madrid, 15-7-2008.
- Ministerio de Hacienda. *Sistema de Cuentas Públicas Territorializadas*, informes i llibres de resultats de 2011, 2012, 2013 i 2014.
- Uriel, E. i Barberán, R. (2007). *Las balanzas fiscales de las comunidades autónomas con la Administración Pública Central (1991–2005)*. Bilbao: Fundación BBVA.
- INE. Comptabilitat Regional d'Espanya (taules 82284 i 82286) i Padró municipal (taula 2853), via l'API `servicios.ine.es/wstempus`.
