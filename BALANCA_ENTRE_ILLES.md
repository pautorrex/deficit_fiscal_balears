# Balança fiscal de cada illa

Aquesta nota explica com he calculat el saldo fiscal de Mallorca, Menorca, Eivissa i Formentera: què aporta cada illa al Govern de les Illes Balears i què en rep (2014–2025), i com es reparteix entre les illes el saldo de les Balears amb l'Estat (2021–2022).

**És una estimació meva.** No l'ha feta cap institució i no reprodueix cap càlcul oficial; no he trobat cap balança fiscal per illes de les Balears, ni oficial ni acadèmica (apartat 8). Faig servir dades públiques i el mètode de les balances oficials, però els criteris per repartir entre les illes tot el que no té dada d'illa, que és més de la meitat de la despesa del Govern, són meus. Amb altres criteris raonables les xifres canviarien. Les conclusions generals resisteixen els canvis que he provat; les xifres concretes s'han de llegir com un ordre de magnitud.

- Web: [pautorres.cat/deficit_fiscal_balears/illes.html](https://pautorres.cat/deficit_fiscal_balears/illes.html) i l'article [Qui aporta i qui rep entre les illes](https://pautorres.cat/deficit_fiscal_balears/cada-illa.html).
- Càlcul: `scripts/balanca_illes.py`. Comprovacions: `scripts/validate.py`.
- Resultats: `data/processed/balanca_illes.sqlite` i els CSV `data/processed/balanca_illes_*.csv`.

Darrera revisió: desembre de 2026.

## 1. Què surt

- **Amb el Govern, en càrrega-benefici**, el Govern gasta per habitant de manera semblant a totes les illes. Menorca (+564 €/hab l'any de mitjana, euros corrents) i Formentera (+1.050) en reben més del que hi aporten; Mallorca hi aporta una mica més del que en rep (−76) i Eivissa queda prop de zero (+19): positiu fins al 2020 i negatiu des del 2021.
- **Les diferències vénen sobretot de tres partides**: el finançament dels consells, la despesa sanitària i l'IRPF (apartat 4.2).
- **En flux monetari**, Mallorca surt amb saldo positiu, perquè hi ha els serveis centrals, i Eivissa i Formentera, juntes, amb un saldo negatiu gran, perquè hi pesen molt els impostos que paguen els turistes.
- **Amb l'Estat**, el 2021 i el 2022 totes les illes tenen saldo negatiu: el 2022, de −1.147 €/hab (Menorca) a −2.995 €/hab (Eivissa). No hi entren els fons europeus, la inversió d'ENAIRE i Aena ni les carreteres (707 M€ el 2022), perquè no es publica a quina illa s'executen.

## 2. Què mesura

### 2.1 Dues balances, que no se sumen

| Balança | Què mesura | Anys | Enfocaments |
|---|---|---|---|
| `govern` | Què aporta cada illa al Govern de les Illes Balears i què en rep. Sector públic administratiu consolidat: Administració general, ATIB i IB-Salut | 2014–2025 | Càrrega-benefici (CB) i flux monetari (FM) |
| `estat` | El saldo de les Balears amb l'Administració central (la meva estimació a partir de les dades de l'IEF, `scripts/ief_2021_2022.py`), repartit entre les illes | 2021–2022 | CB |

No es poden sumar. La balança amb l'Estat compta com a despesa de l'Estat a cada illa el finançament que transfereix al Govern, i aquests mateixos doblers són els que el Govern gasta a la seva balança: es comptarien dues vegades.

**Què entra a la balança amb el Govern.** Tota la liquidació no financera consolidada: capítols 1 a 7 d'ingressos i de despeses (drets i obligacions reconeguts). La suma de les illes és cada any exactament aquesta liquidació. No hi entren les operacions financeres (capítols 8 i 9: préstecs, aportacions de capital a empreses públiques, entre 16 i 109 M€ l'any, i deute) ni els ingressos i les despeses propis de les empreses públiques, les fundacions, els consorcis i la UIB (bitllets del tren, taxes dels ports…). Sí que hi entra tot el que el Govern els transfereix. Les transferències que el Govern rep dels consells i ajuntaments (articles 46 i 76: menys d'1 M€ la majoria d'anys i 23 M€ el 2025) es reparteixen per població.

**Consells i ajuntaments.** Només compten pels doblers que reben del Govern (finançament dels consells, convenis, subvencions: articles 46 i 76 de la liquidació), com a despesa del Govern a l'illa de l'entitat que els rep. Els seus tributs i la seva despesa pròpia no hi entren, perquè es paguen i es gasten a la mateixa illa. Tampoc el que reben directament de l'Estat, que és redistribució de l'Estat i va a la balança amb l'Estat.

### 2.2 Els dos enfocaments

Els serveis centrals (conselleries, Son Espases, la UIB, el 061, la direcció de l'IB-Salut) són a Palma però serveixen tothom, i bona part de l'IVA i dels impostos especials la paguen turistes. Cada enfocament ho resol d'una manera:

- **Càrrega-benefici (CB)**: qui paga i qui se'n beneficia. L'administració general, la UIB i els serveis centrals de l'IB-Salut es reparteixen per població, encara que la partida porti el codi de Palma o de Mallorca. De Son Espases, que és l'hospital de referència de totes les illes, suposo que un 6 % de l'activitat atén residents de Menorca, Eivissa i Formentera (he provat el 0, el 3 i el 10 %: taula `sensibilitat`). Els impostos que paguen els turistes es reparteixen per població, com a les balances amb l'Estat, perquè no són una càrrega de cap resident.
- **Flux monetari (FM)**: on entren i on surten els doblers. Els serveis centrals compten a Mallorca, i els impostos, allà on es paguen; la part dels turistes, segons la despesa turística de cada illa.

No n'hi ha cap de neutral: responen preguntes diferents, i per això els presento tots dos. Una alternativa defensable en CB seria atribuir els impostos dels turistes a l'illa on es paguen, perquè hi sostenen l'economia; és, en part, el que fa el FM.

**Eivissa i Formentera, juntes en FM.** La despesa dels turistes només es publica per a les dues illes juntes (EGATUR, Ibestat), i en FM és el que més hi pesa. Per separar-la caldria un supòsit, i el que havia fet servir (la població present per sobre de la resident) movia molt Formentera: el 2021 li donava el 17 % dels turistes de les Pitiüses, i no el 12 % habitual. En CB els impostos dels turistes es reparteixen per població i les dues illes es poden presentar separades.

### 2.3 Neutralització i signe

El Govern té dèficit o superàvit segons l'any. El reparteixo per població, de manera que la suma de les quatre illes és zero, com fa Hisenda a les balances amb l'Estat. A la balança amb l'Estat, el dèficit de l'Administració central es reparteix per població com a l'article, i dins les Balears, per població de cada illa.

```
saldo_i = Σ_k G_k · g_{k,i}  −  Σ_j I_j · t_{j,i}  −  població_i / població_Balears · (Σ_k G_k − Σ_j I_j)
```

`G_k` i `I_j` són els imports liquidats de cada despesa i de cada ingrés; `g_{k,i}` i `t_{j,i}` són la part de cada illa, que sumen 1. **Positiu: l'illa rep més del que aporta.** Com que el saldo és la diferència amb la mitjana, una partida repartida per població no canvia el saldo de cap illa: només compten les partides en què una illa paga o rep, per habitant, més o menys que la mitjana.

Els saldos es donen per habitant (padró) i per persona present (IPH de l'Ibestat, que hi compta turistes i temporers).

### 2.4 Preus

La base de dades i aquesta nota són en **euros corrents**. La web els mostra per defecte en **euros constants de 2025**, el darrer any amb dades del PIB: l'import de cada any es multiplica per P₂₀₂₅ / Pₐₙᵧ, on P és el deflactor del PIB d'Espanya (PIB a preus corrents entre PIB en volum encadenat, INE, taules 82284 i 82286). És el mateix mètode de l'article (`data/processed/deflactor_2022.csv`) amb una altra base. Els factors són a `docs/data/balanca_illes.json` (clau `preus`): d'1,28 el 2014 a 1 el 2025. En euros de 2025, la mitjana 2014–2025 en CB és de −84 €/hab a Mallorca, +608 a Menorca, +21 a Eivissa i +1.261 a Formentera.

## 3. Dades i criteris

### 3.1 Dades per illa i anys que falten

| Dada | Per illa? | Anys amb dada | Anys que falten i què faig | Font |
|---|---|---|---|---|
| Liquidació del Govern (consolidat, partides de l'Administració general, partides de l'IB-Salut amb la gerència) | Sí, en part | 2014–2025 | — | CAIB, Intervenció General |
| Codi d'illa de les partides del Govern | Sí: entre el 18 i el 29 % de la despesa de l'Administració general | 2014–2023 | 2024 i 2025: la CAIB no el publica (tot és «00»). Aplico l'estructura del 2023 per programa i subconcepte, com a molt fins a l'import que tenia la cel·la aquell any; l'excés va per l'indicador del programa | CAIB |
| Alumnat de règim general per illa i titularitat (públic, concertat) | Mallorca, Menorca i Pitiüses | Cursos 2020-2021 a 2024-2025 | Abans: l'estructura del curs 2020-2021. Les Pitiüses se separen amb la població menor d'edat | Ibestat |
| IRPF per municipi (quota, renda, rendes del capital i d'activitats) | Sí | 2013–2024 | 2025: el del 2024 | AEAT |
| Renda neta, salaris, pensions, atur, població per edats | Sí | 2015–2024 | 2014: el del 2015; 2025: el del 2024 | INE, Atles de distribució de renda de les llars |
| Població resident | Sí | 2012–2026 | — (mitjana de l'1 de gener de l'any i del següent) | INE, padró municipal |
| Població present (IPH) | Sí | 1997–2025 | Eivissa i Formentera, separades només des del 2016: abans, la proporció del 2016 | Ibestat |
| Despesa turística, sense el transport fora del paquet | Mallorca, Menorca i Pitiüses | 2016–2025 | 2014 i 2015: la del 2016 escalada amb la presència de turistes (IPH menys padró) | Ibestat (EGATUR, per partida de despesa) |
| Consum de les llars residents (per al pes dels turistes en l'IVA) | No (Balears) | 2021–2022 | Altres anys: el de l'any més proper escalat amb la renda neta de les llars | IEF, indicadors de les balances |
| Liquidacions de les entitats locals | Sí, per entitat | 2014–2024 | Només per a la balança amb l'Estat i per comprovar les transferències del Govern. Si una entitat no envia la liquidació d'un any, faig servir la de l'any més proper | Ministeri d'Hisenda, CONPREL |
| Dades de base de les balances amb l'Estat | No (Balears) | 2021–2022 | Altres anys: no calculo la balança amb l'Estat | IEF |
| Inversió de l'Autoritat Portuària de Balears | Sí, per port | 2021–2022 | — (només per a la balança amb l'Estat) | Autoritat Portuària de Balears, plans d'empresa 2023 i 2024 |
| Consum final d'electricitat | Sí | 2021–2022 | — (només per a la balança amb l'Estat) | Govern, Direcció General d'Energia |
| Recaptació de l'ATIB (ITP, successions, ITS, cànon) | **No** | — | Indicadors (renda, rendes del capital, població) | — |
| Personal docent i resta de despesa corrent sense codi | **No** | — | Indicadors (alumnat, població de menys de 18 anys, població, atur…) | — |
| Activitat de Son Espases per illa de residència | **No** | — | Supòsit: 6 % per a residents d'altres illes | — |
| Bonificació de residents al transport, per illa | **No** | — | Població | — |

La part de la despesa del Govern que s'assigna amb una dada directa d'illa (codi d'illa de partides que no són serveis centrals, i gerències de l'IB-Salut) és d'entre el 35 i el 44 % segons l'any (taula `qualitat`, mesura `despesa_amb_dada_illa`). De l'ingrés, només l'IRPF té una dada directa.

Els codis d'illa de la CAIB són: 10 i 11, Mallorca (l'11 és Palma); 20, Menorca; 30 i 31, Eivissa (el 31 és Vila); 40, Formentera; 00, sense illa.

### 3.2 Balança amb el Govern

**Ingressos.**

- IRPF: la quota de cada municipi (AEAT).
- Successions, patrimoni i dipòsits: les rendes del capital.
- ITP i AJD: la renda bruta. El 25 % que paguen compradors no residents, per població (CB) o segons la despesa turística (FM). L'indicador bo seria el valor de les compravendes de cada illa, però no n'hi ha cap sèrie pública homogènia: l'Ibestat publica el nombre de compravendes d'habitatges per illa, sense el valor i amb Eivissa i Formentera juntes, i les taules del Ministeri d'Habitatge per municipi no s'han pogut descarregar. El nombre sol no serveix: Menorca té un 12 % de les compravendes i un 7 % de la renda, probablement perquè els habitatges hi valen menys i hi compra més gent de fora.
- IVA i impostos especials: la part dels residents, segons la renda neta; la part dels turistes, per població (CB) o segons la despesa turística de cada illa (FM). La part dels turistes és la seva despesa entre la despesa total feta a les Illes: entre un 40 i un 48 % els anys normals. La despesa turística és la de l'EGATUR sense el transport fora del paquet (sobretot els vols per arribar-hi, un 20 % del total), que no és consum fet a les illes.
- Impost de turisme sostenible: com l'IVA.
- Transferències de l'Estat i de la UE: per població.

**Despeses.**

- Partides amb codi d'illa: a l'illa, llevat dels serveis centrals en CB.
- Sanitat: les partides de cada gerència de l'IB-Salut (capítols 1 a 7). Son Espases, a Mallorca (FM) o un 6 % a les altres illes (CB). Dels serveis centrals de l'IB-Salut (receptes, concerts, 061…), les partides amb codi d'illa, a l'illa (inversions en centres concrets, entre 10 i 65 M€ l'any; el 2024 i el 2025 no tenen codi i, com que són inversions d'un any, no hi aplico l'estructura d'un altre any), i la resta per població. L'àrea de salut d'Eivissa i Formentera se separa per població.
- Educació pública (programa 422A) i serveis complementaris (423B, 421K i 421L: menjadors, transport escolar, innovació): segons l'alumnat dels centres públics de cada illa. Concertada (422B): segons l'alumnat dels concertats. La resta de l'educació, per població de menys de 18 anys.
- Dependència: població de 65 anys o més. Ocupació: prestacions d'atur.
- Tren i autobusos interurbans: Mallorca.
- Administració general i serveis centrals: per població (CB) o a Mallorca (FM).
- Transferències als consells insulars i als ajuntaments: a l'illa de l'entitat.

**Alternatives que he descartat.**

- *GSAIB* (Hospital General, Joan March i Psiquiàtric, tots a Mallorca): les transferències de l'IB-Salut només s'identifiquen des del 2020. Per no crear un salt a la sèrie, van per població amb la resta dels serveis centrals.
- *Receptes* (uns 280 M€): per població. La despesa farmacèutica depèn de l'edat, però no hi ha receptes per illa.
- *Projectes de l'impost de turisme sostenible*: la Comissió els aprova per illa, però no n'hi ha cap sèrie publicada en un format reutilitzable.
- *ITP per nombre de compravendes*: vegeu més amunt.

### 3.3 Balança amb l'Estat

Reparteixo entre les illes, partida per partida, el saldo de les Balears de la meva estimació del 2021 i el 2022 (CB, `scripts/ief_2021_2022.py`): **−397 M€ el 2021 i −2.054 M€ el 2022**, neutralitzat. He revisat totes les partides de l'Estat a les Balears (417 el 2021 i 517 el 2022).

- **Ingressos.** IRPF: quota per municipi. IVA i especials: renda neta (consum dels residents, com a l'article). ITP: renda bruta. Successions, patrimoni i dipòsits: rendes del capital. Cotitzacions socials: salaris (ADRH); les dels autònoms, rendes d'activitats (AEAT). Societats: un terç consum, un terç rendes del capital i d'activitats, un terç salaris. Resta: població.
- **Despeses.** Pensions de jubilació, viduïtat i invalidesa: pensions per municipi (ADRH). Atur: prestacions d'atur per municipi (ADRH). Complements a mínims, ingrés mínim vital, protecció familiar i altres prestacions de la Seguretat Social: «altres prestacions» per municipi (ADRH). Incapacitat temporal i maternitat: salaris. Classes passives: població de 65 anys o més. Compensació del sobrecost elèctric dels sistemes no peninsulars (programa 425A): consum final d'electricitat de cada illa, amb el mateix sobrecost per MWh a totes. Finançament autonòmic: com es reparteix la despesa del Govern entre illes (balança amb el Govern, CB). Finançament local: transferències de l'Estat a cada consell i ajuntament (CONPREL). Inversió de Puertos del Estado i l'Autoritat Portuària: la que l'Autoritat Portuària localitza a cada port (Palma i Alcúdia, Mallorca; Maó, Menorca; Eivissa; la Savina, Formentera), segons la inversió real dels plans d'empresa; la genèrica, en la mateixa proporció (`data/raw/illes/ports/apb_inversio_ports.csv`). Interessos del deute: com la resta de la despesa. Resta (béns públics, transport, bonificació de residents…): població.
- **No es reparteix per illa** la despesa de l'Estat a les Balears de la qual no es publica on s'executa: fons europeus (668 M€ el 2021 i 543 M€ el 2022), inversió d'ENAIRE, que consolida Aena (158 i 138 M€), i carreteres (programes 453B i 453C, 15 i 27 M€). En total, 841 M€ el 2021 i 707 M€ el 2022 (711 i 601 € per habitant de les Balears). Vaig cercar dades per illa de cada una:
  - *Fons europeus.* El Govern i el Ministeri d'Hisenda publiquen els fons del Pla de Recuperació per comunitat, no per illa. L'única xifra per illa que he trobat és de premsa, acumulada fins al 2025 i només dels fons que gestiona el Govern: no és el mateix període ni el mateix perímetre.
  - *ENAIRE i Aena.* Aena publica la inversió prevista de cada aeroport (DORA), no l'executada cada any, i la xifra de l'IEF inclou ENAIRE (navegació aèria), que no es pot localitzar per aeroport.
  - *Carreteres.* No he trobat el repartiment per illa del conveni de carreteres de l'Estat amb la CAIB.
  - *Ports.* Sí que n'hi ha: vegeu més amunt. Les xifres quadren amb les addicions per inversió dels comptes anuals de l'Autoritat Portuària (19,6 i 20,8 M€). La part localitzada en un port és el 60 % el 2021 i el 54 % el 2022.

Per tant, les illes no sumen el saldo de les Balears: totes surten més negatives del que sortirien si es repartís aquesta despesa. Si es repartís per població, cada illa tindria 711 € (2021) i 601 € (2022) per habitant més de saldo; d'una altra manera, l'ordre entre les illes podria canviar.

## 4. Resultats

### 4.1 Balança amb el Govern

Saldo neutralitzat, euros corrents per habitant, **càrrega-benefici**:

| Any | Mallorca | Menorca | Eivissa | Formentera |
|---|---:|---:|---:|---:|
| 2014 | −96 | +418 | +223 | +1.037 |
| 2015 | −84 | +501 | +118 | +795 |
| 2016 | −87 | +503 | +133 | +838 |
| 2017 | −70 | +521 | +23 | +850 |
| 2018 | −125 | +549 | +324 | +1.064 |
| 2019 | −64 | +610 | −76 | +989 |
| 2020 | −120 | +566 | +277 | +1.080 |
| 2021 | −55 | +519 | −64 | +876 |
| 2022 | −57 | +586 | −118 | +1.266 |
| 2023 | −34 | +599 | −276 | +1.422 |
| 2024 | −58 | +683 | −164 | +1.137 |
| 2025 | −60 | +708 | −176 | +1.241 |
| **Mitjana** | **−76** | **+564** | **+19** | **+1.050** |

**Flux monetari** (Eivissa i Formentera, juntes):

| Any | Mallorca | Menorca | Eivissa i Formentera |
|---|---:|---:|---:|
| 2014 | +25 | +142 | −230 |
| 2015 | +42 | +163 | −336 |
| 2016 | +38 | +168 | −311 |
| 2017 | +74 | +158 | −505 |
| 2018 | +43 | +121 | −310 |
| 2019 | +105 | +174 | −686 |
| 2020 | +19 | +50 | −132 |
| 2021 | +114 | +60 | −667 |
| 2022 | +141 | +73 | −821 |
| 2023 | +190 | +70 | −1.089 |
| 2024 | +117 | +287 | −811 |
| 2025 | +146 | +166 | −896 |
| **Mitjana** | **+88** | **+136** | **−566** |

- **En CB, Mallorca i Menorca tenen saldos petits i estables.** Mallorca hi aporta una mica més del que rep (entre −125 i −34 €/hab) i Menorca en rep més (entre +418 i +708): hi paga menys IRPF per habitant i en rep més despesa sanitària i més transferències al consell.
- **Formentera és la que més en rep per habitant** (entre +795 i +1.422): els costos fixos (hospital, institut, consell) es reparteixen entre molt pocs habitants.
- **Eivissa passa de rebre a aportar.** Fins al 2020 el saldo és sovint positiu, sobretot els anys d'inversions grosses amb codi d'illa: 30 M€ d'infraestructures el 2014, 88 M€ d'ordenació del territori el 2018 i 55 M€ de carreteres el 2020. Des del 2021 hi aporta sempre més del que rep: hi paga tant d'IRPF per habitant com Mallorca, més impostos sobre el capital, i en rep menys despesa sanitària i educativa per habitant.
- **En FM, Mallorca surt amb saldo positiu** per la despesa dels serveis centrals, i **Eivissa i Formentera, amb un saldo negatiu gran**, per la despesa dels turistes (IVA, especials, ITS, ITP de no residents). El 2020, amb la covid, els turistes hi pesen molt menys i aquest saldo es redueix molt.
- **Eivissa i Formentera en CB.** Fins al 2020 els saldos semblen anar junts (correlació de 0,57 en euros de 2025), però per causes diferents que coincideixen: a Eivissa, els anys d'inversions grosses; a Formentera, el finançament del Consell; a totes dues, la caiguda de l'IRPF del 2020. Des del 2021 van en direcció contrària (−0,75): Eivissa ja no té inversions tan grosses i hi paga tant d'IRPF per habitant com la mitjana o més; Formentera rep més finançament per al Consell (de +460 €/hab el 2020 a entre +650 i +880 des del 2022) i més despesa sanitària. Amb tan pocs anys, aquestes correlacions són només indicatives.

### 4.2 Per què difereixen les illes

Contribució de cada partida a la diferència de cada illa amb la mitjana de les Balears, CB, euros de 2025 per habitant, mitjana 2014–2025 (positiu: hi suma). Només les partides que passen de 5 €:

| Partida | Mallorca | Menorca | Eivissa | Formentera |
|---|---:|---:|---:|---:|
| Transferències als consells i ajuntaments | −42 | +305 | +13 | +620 |
| Sanitat (IB-Salut) | +1 | +78 | −104 | +592 |
| Educació | +6 | +30 | −38 | −193 |
| Transport, aigua, medi ambient i territori | −15 | −108 | +166 | −94 |
| IRPF (pagar-ne menys suma) | −40 | +260 | +54 | +273 |
| ITP i AJD | −11 | +54 | +23 | +111 |
| Successions, patrimoni i dipòsits | +5 | +39 | −51 | −54 |
| Cànon de sanejament | +2 | −6 | −8 | −29 |
| IVA i impostos especials | +4 | −6 | −22 | +3 |
| **Saldo** | **−91** | **+658** | **+36** | **+1.225** |

- **El finançament dels consells** és la primera causa. La Llei 3/2014 i els convenis donen més per habitant a les illes petites: un consell té costos fixos que es reparteixen entre poca gent. A Formentera, a més, el Consell fa també d'ajuntament.
- **La sanitat** és la segona a Formentera (+592): té hospital propi per a 12.000 habitants i li toca la seva part de l'àrea de salut d'Eivissa i Formentera. Menorca en rep una mica més que la mitjana (+78) i Eivissa, menys (−104).
- **L'IRPF** és la tercera: el 2023, la quota declarada per habitant era de 3.002 € a Mallorca i a Eivissa, 2.695 a Formentera i 2.407 a Menorca (AEAT). L'impost és progressiu, i on hi ha menys rendes altes se'n paga menys. Es nota també a l'ITP, que segueix la renda.
- **Eivissa** s'acosta a zero perquè té inversions grosses amb codi d'illa (depuració d'aigües, carreteres, ordenació del territori: +166 €/hab de mitjana), però rep menys despesa sanitària i educativa per habitant i paga més impostos sobre el capital.
- **En FM** compten els turistes. A Eivissa i Formentera, juntes, l'IVA i els especials resten 260 €/hab (euros de 2025), l'educació 187 i la sanitat 171 (amb els serveis centrals a Mallorca, hi pesen menys que en CB). Els serveis centrals de Palma sumen a Mallorca (+34 €/hab de serveis generals, +45 d'educació, +35 de sanitat).

Un saldo positiu no vol dir un tracte de favor. Una illa petita necessita un hospital, un port, una depuradora i una administració pròpia encara que tingui pocs habitants, i l'Estatut i la Llei 3/2014 ho reconeixen. La balança diu qui rep més per habitant, no si el repartiment és just: per a això caldria comparar-la amb un indicador de necessitat de despesa.

### 4.3 Balança amb l'Estat

| Any | Mallorca | Menorca | Eivissa | Formentera | Suma de les illes (M€) | No repartit (M€) | Balears (M€) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021 | −1.029 | −225 | −1.665 | −1.005 | −1.238 | +841 | −397 |
| 2022 | −2.369 | −1.147 | −2.995 | −1.954 | −2.761 | +707 | −2.054 |

Euros corrents per habitant, saldo neutralitzat; les tres darreres columnes, en M€.

Totes les illes hi aporten més del que en reben. Eivissa és la que més per habitant, sobretot perquè té menys pensionistes (el 2022 rep 1.696 € per habitant en pensions, contra 2.440 a Mallorca) i hi paga més impostos sobre les rendes d'activitats, del capital i de societats. Menorca és la que menys, perquè hi paga menys IRPF (2.221 € per habitant, contra 2.816 a Mallorca) i rep més pensions. El 2021 el dèficit de l'Estat era molt alt (covid) i, un cop neutralitzat, el saldo de les Balears és petit: aquell any Menorca és prop de l'equilibri.

## 5. Comprovacions

`scripts/validate.py` comprova, per a cada any:

- que els saldos neutralitzats de les quatre illes sumen zero;
- que ingressos menys despeses del Govern és l'estalvi no financer consolidat del fitxer de magnituds de la CAIB, un fitxer que no faig servir per calcular;
- que els ingressos i les despeses de la balança són, per separat, els capítols 1 a 7 de la liquidació consolidada;
- que el detall per concepte suma els totals de cada illa, i que el CB i el FM reparteixen els mateixos totals;
- que la part de cada illa de les transferències del Govern als consells i ajuntaments difereix menys de 3 punts de la que aquests declaren haver rebut (CONPREL);
- que la població és el padró de cada illa;
- que la suma de les illes a la balança amb l'Estat, més la despesa no repartida, és el saldo de les Balears;
- que la inversió de l'Autoritat Portuària per port suma les addicions per inversió dels seus comptes anuals;
- que el deflactor de la web val 1 el 2025 i és el de l'article canviat de base;
- que les partides de l'IB-Salut (capítols 1 a 7) sumen la seva despesa no financera de la liquidació consolidada;
- que l'alumnat per illa de l'Ibestat suma el de les Balears.

Altres comprovacions que he fet a mà:

- Les transferències del Govern a les entitats locals quadren amb les que les entitats declaren haver rebut de la comunitat autònoma (articles 45 i 75 dels seus ingressos): per exemple, 536 i 537 M€ el 2019. Les diferències d'altres anys (fins a 63 M€, el 2022) són de calendari i de perímetre: una part va a empreses municipals, com l'EMT de Palma, que no són a CONPREL.
- L'impost de turisme sostenible no surt a la liquidació consolidada del 2016, l'any que va començar (juliol): la primera recaptació és del 2017.

## 6. Limitacions

1. **Indicadors, no dades.** Només l'IRPF, les partides amb codi d'illa i les gerències de l'IB-Salut tenen una dada d'illa. La resta va amb indicadors (renda, població, edat, alumnat), i això tendeix a aplanar les diferències.
2. **Entre el 74 i el 82 % de la despesa de l'Administració general no té codi d'illa**, i el 2024 i el 2025, cap partida. El personal docent, per exemple, es reparteix per alumne: no recull que a les illes petites hi hagi més docents per alumne.
3. **Impostos de l'ATIB per indicador.** No hi ha recaptació per illa de l'ITP, successions, l'ITS ni el cànon. L'ITP de no residents (25 %) i la part turística de l'IVA són supòsits.
4. **Son Espases.** El 6 % de l'activitat per a residents d'altres illes és un supòsit. Amb un 0 %, Eivissa surt a −82 €/hab de mitjana en euros de 2025; amb un 10 %, a +114. **El signe d'Eivissa no es pot afirmar.** Menorca (entre +541 i +737) i Formentera (entre +1.107 i +1.303) en reben més del que hi aporten amb qualsevol supòsit.
5. **Eivissa i Formentera.** La despesa turística i l'àrea de salut són de les dues illes juntes. Formentera té tan poca població que qualsevol error hi pesa molt per habitant.
6. **Inversions puntuals.** Una inversió grossa amb codi d'illa fa pujar el saldo d'aquell any. Per comparar illes és millor mirar la mitjana de diversos anys.
7. **Balança amb l'Estat: només 2021 i 2022, només CB, i hereta totes les hipòtesis de l'estimació de les Balears.** A més, la bonificació del transport aeri (219 M€ el 2022) i marítim (57 M€) de residents i la resta d'inversions de l'Estat es reparteixen per població, perquè no hi ha dades per illa. Això probablement subestima la despesa de l'Estat a les illes petites, sobretot a Formentera.

Les dades que més milloraria tenir, per aquest ordre, es poden demanar amb la Llei 19/2013 de transparència:

1. ATIB: recaptació per illa o per municipi de l'ITP i l'AJD, successions, patrimoni, l'ITS i el cànon de sanejament.
2. Conselleria d'Educació: despesa de personal docent i concerts per illa.
3. IB-Salut: activitat de Son Espases i de les unitats de referència per illa de residència del pacient (CMBD) i despesa en trasllats per illa d'origen.
4. Ministeri de Transports: bonificació de residents al transport aeri i marítim per illa de residència.
5. Intervenció General de la CAIB: el codi d'illa de les partides del 2024 i el 2025, i la liquidació de l'annex d'inversions per illa.
6. INSS i SEPE: pensions i prestacions d'atur per illa.

## 7. Com reproduir-ho

Les dades originals són al repositori (`data/raw/illes/` i la resta de `data/raw/`), amb l'URL i l'empremta SHA-256 de cada fitxer a `data/raw/MANIFEST.csv`. Amb Python 3 i `pandas`, `openpyxl` i `xlrd` (`requirements.txt`), i `pdftotext`:

```bash
python3 scripts/build_dataset.py   # sèries de les comunitats i estimació 2021-2022
python3 scripts/balanca_illes.py   # balança de cada illa (uns 15 segons)
python3 scripts/validate.py        # comprovacions
```

`balanca_illes.py` escriu la base de dades i la còpia per a la web (`docs/data/balanca_illes.json`). El resultat és el mateix cada vegada que s'executa. Taules de la base de dades:

| Taula | Contingut |
|---|---|
| `saldos` | Per any, balança, enfocament i illa: població (padró), població present (IPH), ingressos, despeses, saldo, neutralització, saldo neutralitzat (M€), per habitant i per persona present (€) |
| `detall` | El mateix per concepte d'ingrés i de despesa, amb el criteri de repartiment (M€) |
| `indicadors` | Els indicadors de repartiment de cada any i illa (població, renda, IRPF, pensions, turistes…) |
| `qualitat` | Per any: part de la despesa amb dada directa d'illa, pes dels turistes en el consum, transferències als consells i ajuntaments i les que aquests declaren rebudes, anys de cada font… |
| `sensibilitat` | Saldo per habitant amb un 0, un 3 i un 10 % de l'activitat de Son Espases per a residents d'altres illes |

Per canviar un criteri: a `scripts/balanca_illes.py`, la funció `criteri_programa` tria l'indicador de cada programa de despesa del Govern, `govern` fa el repartiment de la balança amb el Govern, `criteri_estat` tria el de cada partida de l'Estat i `indicadors` calcula els indicadors de cada any. La columna `criteri` de la taula `detall` diu quin s'ha fet servir a cada concepte.

## 8. Precedents

No he trobat cap balança fiscal per illes de les Balears, ni oficial ni acadèmica. El que hi ha és parcial:

- **Un estudi del Consell de Mallorca (c. 2004–2005)** sobre els ingressos per habitant dels consells insulars, citat pel CES al *Dictamen 4/2006* (p. 10–11): el Consell d'Eivissa i Formentera gestionava 647 € per habitant; el de Menorca, 572; el de Mallorca, 293. No és una balança: només mira els consells, només els ingressos.
- **Comparacions parcials de cada any** a la premsa i al Parlament: la inversió del Govern per habitant a cada illa, o el repartiment dels fons de l'impost de turisme sostenible (2024–2025: Mallorca, 63,35 %; Eivissa, 18,66 %; Menorca, 14,85 %; Formentera, 3,14 %). Segons la premsa, la Conselleria d'Hisenda va dir que no tenia la recaptació de l'ITS per illes.
- **La Llei 3/2014 de finançament dels consells** ja reparteix entre illes amb una fórmula: població, població ampliada (IPH), superfície, població gran i un factor d'insularitat (1 Mallorca; 1,4 Menorca i Eivissa; 1,6 Formentera).

Fora de les Balears hi ha balances d'una comunitat amb les seves parts, que m'han servit de referència:

- Barberán i Espuelas (2005), Govern d'Aragó amb Saragossa, Osca i Terol (1999–2001), en càrrega-benefici. És el model més semblant.
- Hierro et al. (2009), Junta d'Andalusia amb les vuit províncies.
- Melián i Dorta (2018), per a la Conselleria d'Hisenda de Canàries: una metodologia per fer-ho per illes, sense calcular-ne cap saldo. Hi diuen que les illes com a unitat «sería un supuesto nuevo que no ha sido abordado», que el 65 % de la despesa no financera es podia assignar a una illa amb el Compte General, i que sense la col·laboració del Govern no es pot fer sencer.

## 9. Canvis

**Desembre de 2026.** Vaig revisar si la balança amb el Govern deixava fora cap ingrés o despesa rellevant (no: suma exactament els capítols 1 a 7) i si els criteris eren els millors amb les dades públiques. Canvis:

1. **Educació, per alumnat**, en lloc de per població de menys de 18 anys. La concertada és molt més de Mallorca (89 % de l'alumnat) que la població menor (79 %). Efecte, junt amb el canvi següent, en CB: Menorca, entre +11 i +73 €/hab segons l'any; Eivissa, entre −48 i +32; Formentera, entre −8 i +29 (llevat del 2023); Mallorca, entre −11 i +1.
2. **IB-Salut, per partides**, en lloc de la liquidació per centre gestor. Efecte petit, llevat del 2023 (+186 €/hab a Formentera per una obra de 2,6 M€).
3. **Turistes, sense el transport per arribar a les illes.** La part de l'IVA dels turistes baixa uns 5 punts. Efecte gran només en FM: Formentera passa de −561 a −334 €/hab de mitjana; Eivissa, de −672 a −577.
4. **Codi d'illa del 2024 i el 2025, amb límit.** Abans, si una cel·la havia crescut molt, tot el creixement anava a l'illa del 2023: la de família (313G, subconcepte 46101) era de 0,04 M€ el 2023, tota per al Consell de Formentera, i de 4,7 M€ el 2025 per a diversos consells. Efecte en CB: Formentera passa de +1.842 a +1.241 €/hab el 2025 i de +1.223 a +1.137 el 2024; la resta d'illes canvia menys de 25 €/hab.
5. **Eivissa i Formentera, juntes en FM** (apartat 2.2). La suma de les dues illes no canvia.
6. **Balança amb l'Estat.** Vaig corregir un error: el 2021 el full de tributs cedits de l'IEF té un altre nom i l'IRPF, l'ITP, successions i patrimoni (uns 3.400 M€) es repartien per població. Ara, si un full de l'IEF no és conegut, el càlcul s'atura. Els fons europeus, ENAIRE i Aena i les carreteres es deixaren de repartir per població, i la inversió dels ports es reparteix per port.
7. **Vaig llevar la balança del Govern, els consells i els ajuntaments junts.** Els tributs i la despesa pròpia dels consells i els ajuntaments es paguen i es gasten a la mateixa illa i gairebé no mouen doblers entre illes; el que sí que la movia eren les transferències que reben directament de l'Estat, que és redistribució de l'Estat. Formentera, per exemple, hi sortia uns 270 €/hab més beneficiada, sobretot per aquests doblers. A més, el Consell de Formentera no va enviar la liquidació de set dels onze anys.

## 10. Fonts

- Consell Econòmic i Social de les Illes Balears (2006). *Dictamen 4/2006 sobre l'Avantprojecte de llei municipal i de règim local de les Illes Balears*, nota 5. https://www.caib.es/sites/ces/f/406
- Melián González, A. i Dorta Velázquez, J. A. (2018). *Comentarios sobre el «Dictamen de la Comisión del Pleno Especial sobre posibles desequilibrios perjudiciales para Gran Canaria» en el marco de un análisis territorial de los flujos financieros de la Comunidad Autónoma de Canarias*. Conveni entre la Conselleria d'Hisenda del Govern de Canàries i la ULPGC. https://catedraref.ulpgc.es/wp-content/uploads/2024/03/20180723-territorializacion-CAC.pdf
- Barberán, R. i Espuelas, M. L. (2005). *Incidencia territorial de los ingresos y gastos públicos de la Comunidad Autónoma de Aragón*. FUNDEAR, DT 24/2005. https://www.aragon.es/documents/20127/674325/Documento_trabajo_24.pdf/72b1d076-cde0-8705-ebdd-74336cfcc217
- Hierro, L. A. et al. (2009). La incidencia territorial del presupuesto de la Junta de Andalucía. Un ejercicio de balanza fiscal provincial. *Revista de Estudios Regionales*, 84, 19–52.
- Llei 3/2014, de 17 de juny, del sistema de finançament definitiu dels consells insulars (text consolidat). https://www.boe.es/buscar/pdf/2014/BOE-A-2014-7535-consolidado.pdf
- AEAT. *Estadística de los declarantes del IRPF por municipios*. https://sede.agenciatributaria.gob.es/AEAT/Contenidos_Comunes/La_Agencia_Tributaria/Estadisticas/Publicaciones/sites/irpfmunicipios/2022/doc-printf42539b366c23a4b25e9e12da806d70bd2136953a.html
- Ibestat. Indicador de pressió humana per illes i dia. https://datos.gob.es/ca/catalogo/a04027063-indicador-de-presion-humana-iph-illes-balears-islas-y-dia
- Ibestat. Alumnat matriculat en ensenyaments no universitaris de règim general, per illa (R00031A_000003). https://ibestat.es/edatos/apis/statistical-resources/v1.0/datasets/IBESTAT/R00031A_000003/~latest.json
- Ibestat. Despesa total dels turistes per lloc de residència i partida de despesa, per illa (EGATUR, 000059A_000008). https://ibestat.es/edatos/apis/statistical-resources/v1.0/datasets/IBESTAT/000059A_000008/~latest.json
- Govern de les Illes Balears. Indicadors de demanda turística per illes (FRONTUR/EGATUR). https://www.caib.es/sites/estadistiquesdelturisme/ca/per_illes-27994/
- Ordre 21/2025, de 17 de juliol, per la qual es dicten les normes per elaborar els pressuposts generals de la CAIB per al 2026 (annex d'inversions per illes).
- Hosteltur. Repartiment per illes dels fons de l'ITS 2024–2025. https://www.hosteltur.com/166618_el-impuesto-turistico-balear-financiara-79-proyectos-de-sostenibilidad.html
- La Voz de Ibiza. «El Govern oculta la recaudación de la 'ecotasa' por islas». https://lavozdeibiza.com/actualidad/el-govern-oculta-la-recaudacion-de-la-ecotasa-por-islas-para-evitar-criticas-por-agravios/
- Autoritat Portuària de Balears. *Memoria del Plan de Empresa 2023* i *2024* (inversió real del 2021 i del 2022). https://www.portsdebalears.com/sites/default/files/MEMORIA%20PLAN%20DE%20EMPRESA%202023%20AP%20BALEARES%20firmado%20Ap%20PdE.pdf i https://portsdebalears.com/sites/default/files/Memoria%20Plan%20de%20Empresa%202024%20AP%20BALEARES_FINAL%20Para%20firma_firmado%20Presidente%20APB_signed.pdf
- Autoritat Portuària de Balears. *Cuentas anuales 2022*. https://www.portsdebalears.com/sites/default/files/cuentas_anuales_apb_2022.pdf
- Periódico de Ibiza (2021). «Inversión en Ibiza: la isla recibirá menos que Menorca». https://www.periodicodeibiza.es/pitiusas/ibiza/2021/11/15/1318857/inversion-ibiza-isla-recibira-menos-menorca.html
