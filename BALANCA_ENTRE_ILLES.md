# Es pot calcular una balança fiscal entre illes?

Nota de recerca (desembre del 2026). Explora si es pot calcular el saldo fiscal de Mallorca, Menorca, Eivissa i Formentera: què aporta cada illa al sector públic i què en rep. Diu què s'ha fet fins ara, quines dades hi ha i com es podria fer.

## 1. Resposta curta

- **No s'ha fet.** No he trobat cap balança fiscal per illes de les Balears, ni oficial ni acadèmica. L'únic antecedent quantitatiu és parcial: un estudi del Departament d'Economia del Consell de Mallorca, citat pel CES el 2006, que compara els ingressos per habitant dels consells insulars (§2.1).
- **Fora de les Balears, sí que s'ha fet amb unitats més petites que una comunitat.** Hi ha balances de la comunitat autònoma amb cada província a l'Aragó (Barberán i Espuelas, 2005) i a Andalusia (Hierro et al., 2009). A Canàries, la Universitat de Las Palmas va redactar el 2018 una metodologia per fer-les per illes, però no les va calcular (§2.2).
- **Es pot fer.** El mètode és el mateix que el de les balances amb l'Estat: s'imputa cada ingrés i cada despesa a una illa amb un criteri. A les Balears hi ha més dades per illa que en altres comunitats, perquè les illes i els consells insulars són unitats administratives i estadístiques. Hi ha dades sobre la població present (IPH), la despesa turística i l'IRPF per municipi, i la llei fixa amb una fórmula el finançament de cada consell.
- **Algunes dades no es publiquen.** La CAIB no publica per illes els ingressos ni la major part de la despesa corrent (personal de sanitat i educació). Amb dades públiques es pot fer una estimació amb indicadors, com les primeres balances amb l'Estat. Per tenir una xifra sòlida caldria demanar dades a la CAIB, l'IB-Salut i l'ATIB (§7).
- **Resultat (2014–2025, §9).** Amb dades públiques i indicadors, en càrrega-benefici el Govern, els consells i els ajuntaments gasten per habitant de manera semblant a totes les illes. Menorca (uns +500 €/hab l'any de mitjana) i Formentera (uns +1.300) hi surten beneficiades, i Mallorca (uns −60) i Eivissa (uns −35) hi aporten un poc més que no reben. En flux monetari, Mallorca hi surt amb saldo positiu (serveis centrals) i les Pitiüses, negatiu (turisme). Amb l'Estat, el 2021 i el 2022 totes les illes tenen saldo negatiu: el 2022, de −1.208 €/hab (Menorca) a −3.036 €/hab (Eivissa). No hi entren els fons europeus, la inversió d'ENAIRE i Aena, les carreteres i la inversió dels ports sense port assignat (716 M€ el 2022), perquè no es publica a quina illa s'executen (§9.6). La base de dades amb la sèrie és a `data/processed/balanca_illes.sqlite`.
- **Recomanació:** començar per la balança del **Govern de les Illes Balears amb cada illa**, amb els dos enfocaments, càrrega-benefici i flux monetari. És la pregunta del debat polític, les dades en depenen menys de l'Estat i es pot comprovar: la suma de les quatre illes ha de donar el pressupost liquidat de la CAIB. Després s'hi poden afegir els consells, els ajuntaments i l'Estat (§3).

## 2. Què s'ha fet

### 2.1 A les Balears

**Estudi del Consell de Mallorca sobre els ingressos dels consells (c. 2004–2005).** El cita el *Dictamen 4/2006 del CES*, sobre l'avantprojecte de llei municipal i de règim local, en una nota a peu de pàgina (p. 10–11):

> «El Departament d'Economia del Consell Insular de Mallorca ha fet un estudi sobre els ingressos fiscals per càpita dels Consells Insulars, on es demostra que el Consell d'Eivissa i Formentera gestiona més del doble d'ingressos per habitant que el Consell de Mallorca […] ingressos de 647,12 i 572,12 Euros per càpita, respectivament, mentre que el Consell de Mallorca just disposa de 293,31 Euros per càpita. […] En els cas dels ingressos tributaris insulars cada mallorquí paga 5,32 Euros anuals, […] els menorquins […] 20,44 Euros, i […] els eivissencs i formenterencs […] 32,10 Euros per càpita. En el cas de les transferències, el Consell Insular d'Eivissa i Formentera rep 611 Euros per càpita, Menorca 482 i Mallorca només 249.»

No és una balança fiscal. Només mira els consells insulars (una part petita de la despesa pública a les illes), només per l'ingrés, i no imputa la càrrega a les persones. Però mostra que el debat sobre el repartiment entre illes ja hi era fa vint anys i que s'hi han fet xifres per càpita.

**Debat polític sense xifres de saldo.** Cada any es publiquen comparacions parcials:

- inversió del Govern per habitant a cada illa (per exemple, Eivissa contra Menorca al pressupost del 2022);
- repartiment de l'impost de turisme sostenible (ITS) per illes. Els fons del 2024–2025 es van repartir així: Mallorca, 63,35 %; Eivissa, 18,66 %; Menorca, 14,85 %; Formentera, 3,14 %.

Segons la premsa, la Conselleria d'Hisenda va dir que no tenia la recaptació de l'ITS per illes. Per tant, del costat de l'ingrés de l'ITS no hi ha cap dada per illa publicada. Cap d'aquests debats no arriba a calcular un saldo.

**El sistema de finançament dels consells ja reparteix amb criteris territorials explícits.** La *Llei 3/2014, del sistema de finançament definitiu dels consells insulars*, reparteix dos fons amb una fórmula:

- el **fons interinsular de finançament de serveis**: 178 M€ el 2012;
- el **fons de compensació interinsular**: 30 M€.

La fórmula té en compte:

- la població de dret;
- la **població ampliada**, definida com «la mitjana anual de la càrrega demogràfica d'un territori, segons l'índex de pressió humana»;
- la superfície, la dispersió, la població de 65 anys o més, la població aturada…;
- un **factor d'insularitat**: 1 per a Mallorca, 1,4 per a Menorca i Eivissa i 1,6 per a Formentera.

Al fons de serveis, les quotes del 2012 són:

| Illa | Quota del fons |
|---|---|
| Mallorca | 74,82 % |
| Menorca | 10,68 % |
| Eivissa | 13,03 % |
| Formentera | 1,47 % |

No és una balança, però és una regla de redistribució entre illes ja aprovada. La balança n'hauria de mostrar l'efecte.

### 2.2 Fora de les Balears: balances d'una comunitat amb les seves parts

| Estudi | Àmbit | Enfocament | Què en podem aprofitar |
|---|---|---|---|
| Barberán i Espuelas (2005), FUNDEAR DT 24/2005; versió revisada a *Investigaciones Regionales* 10 (2007) | Govern d'Aragó amb Saragossa, Osca i Terol, 1999–2001 | Càrrega-benefici | És el model més directe. Imputa els ingressos autonòmics amb indicadors d'incidència (IRPF per rendes primàries, ITP per renda de les llars…) i la despesa per beneficiaris. Resultat: Saragossa té dèficit i les altres dues províncies, superàvit. |
| Hierro, Patiño, Sánchez Maldonado, Gómez Sala i Jaén (2009), *Revista de Estudios Regionales* 84 | Junta d'Andalusia amb les vuit províncies | Balança provincial | Exemple d'una comunitat gran amb serveis centrals a la capital. |
| Melián i Dorta (2018), conveni de la Conselleria d'Hisenda de Canàries amb la ULPGC | Comunitat Autònoma de Canàries amb cada illa | Metodologia (càrrega-benefici com a referència); no en calcula cap saldo | És el document més útil per a les Balears (vegeu-ne el resum més avall). |

El document canari es va escriure en resposta a un dictamen del Cabildo de Gran Canaria (abril del 2018) sobre «possibles desequilibris perjudicials» per a l'illa. N'interessen quatre idees:

1. **És un cas nou.** «La utilización de las islas como unidad territorial sería un supuesto nuevo que no ha sido abordado».
2. **Proposa adaptar les cinc categories de despesa de l'SCPT** al pressupost autonòmic:
   - administració general i béns públics de la comunitat;
   - despesa territorialitzable;
   - despesa de lògica personal;
   - regulació i promoció econòmica;
   - interessos del deute.
3. **Mesura quanta despesa es pot assignar a cada illa amb el Compte General.** El 2016 eren el 65,4 % de les obligacions no financeres:
   - capítol 4: el 85 %;
   - capítols 6 i 7: el 76 %;
   - el Servei Canari de Salut, gairebé sencer, perquè té una gerència per illa o per hospital.

   No hi havia res per illa de personal docent (només per província) ni d'**ingressos**.
4. **Conclou que es pot fer, però que no és senzill.** No es pot fer sencer amb informació pública, i sense la col·laboració del Govern alguns programes no es poden assignar a cap illa. Recomana fer-ho amb els dos enfocaments i amb criteris transparents.

## 3. Què vol dir «balança entre illes»: tres perímetres

Una balança fiscal sempre és la d'un nivell de govern amb un territori. Per a les illes hi ha tres preguntes diferents:

| Perímetre | Pregunta | Qui hi entra |
|---|---|---|
| **A. Govern amb cada illa** | Redistribueix el Govern de les Illes Balears entre illes? | CAIB i el seu sector públic: IB-Salut, organismes, empreses públiques, UIB. Les transferències als consells i als ajuntaments compten com a despesa de la CAIB a l'illa on van. |
| **B. Sector públic balear amb cada illa** | Què aporta i què rep cada illa del conjunt de les administracions de les Balears? | A, més els consells insulars i els ajuntaments, consolidats: s'eliminen les transferències entre administracions. |
| **C. Totes les administracions amb cada illa** | Quin és el saldo de cada illa amb tot el sector públic, Estat inclòs? | B, més l'Administració central i la Seguretat Social. |

La suma de les quatre illes en C és el saldo de les Balears amb l'Estat que ja calcula aquest repositori, més el saldo de les administracions balears.

Recomano començar per **A**, i el repositori podria fer **C** de seguida per una via més curta (§6, fase 3).

En tots tres perímetres s'hi apliquen les tres decisions de `METODOLOGIA.md`:

- l'enfocament: càrrega-benefici o flux monetari;
- la neutralització del dèficit o superàvit del Govern;
- l'àmbit institucional.

Amb el **flux monetari**, Palma (i Mallorca) concentra la despesa dels serveis centrals: conselleries, Parlament, Son Espases, campus de la UIB. Amb **càrrega-benefici**, aquesta despesa es reparteix entre els residents de totes les illes segons l'ús que en fan. La diferència entre els dos enfocaments serà gran, com ho és entre Madrid i la resta de comunitats a les balances amb l'Estat.

## 4. Dades per illa disponibles

Llegenda de la qualitat:

- **Directa**: la dada ja ve per illa.
- **Indicador**: s'ha de repartir amb una variable aproximada.
- **No publicada**: existeix a l'Administració, però cal demanar-la.

### 4.1 Ingressos

| Flux | Font | Qualitat |
|---|---|---|
| IRPF (tram autonòmic i estatal) | AEAT, *Estadística de los declarantes del IRPF por municipios*: quota resultant de l'autoliquidació per municipi. | **Directa**. Els municipis de menys de 1.000 habitants surten agregats, però a les Balears tots són de Mallorca, de manera que el total per illa queda complet. |
| IVA i impostos especials (part cedida i part estatal) | Consum de les llars per illa: no hi ha EPF per illa. Es pot aproximar amb la renda disponible de l'Atles de distribució de renda de les llars (ADRH) de l'INE, per municipi. Despesa dels turistes per illa: EGATUR d'Ibestat (Mallorca, Menorca, Eivissa i Formentera). | **Indicador**. El consum dels no residents decideix el resultat (§5.1). |
| ITP i AJD, successions i donacions, patrimoni | ATIB: liquidacions amb la ubicació de l'immoble o el domicili del causant. | **No publicada**. Indicadors provisionals: compravendes d'habitatges per illa (Ibestat i Notariat), amb el preu, i la renda. |
| ITS | ATIB: declaracions per establiment, i per tant per municipi. | **No publicada** (el Govern diu que no la té per illes). Indicador: pernoctacions per illa (Ibestat). |
| Cànon de sanejament, taxes i preus públics | Liquidació de la CAIB per organisme; el cànon, per consum d'aigua. | Indicador o no publicada. |
| Recursos del sistema de finançament: fons de garantia, de suficiència i de convergència | Liquidació de l'SFA. | Les Balears hi aporten (el 2015, la transferència de garantia va ser de –197 M€). Amb càrrega-benefici, s'imputen amb la incidència dels tributs que el financen, com proposa el document canari. |
| Impostos i taxes dels consells i dels ajuntaments (perímetre B) | Liquidacions de les entitats locals del Ministeri d'Hisenda (CONPREL) i comptes de cada consell. | **Directa**, per entitat. |
| Cotitzacions socials (perímetre C) | Afiliació per municipi (Seguretat Social i Ibestat) per la base mitjana. | Indicador fiable. |

### 4.2 Despeses

| Flux | Font | Qualitat |
|---|---|---|
| Transferències de la CAIB als consells | Llei 3/2014 i pressuposts: import per consell. | **Directa**. |
| Inversions reals de la CAIB | Annex d'inversions del pressupost. L'Ordre 21/2025 en demana el desglossament per illa (i per Palma i Eivissa ciutat). Les dades liquidades, a la Intervenció General. | **Directa** en el pressupost; la liquidació no es publica. |
| Sanitat (IB-Salut, el capítol més gran) | Pressupost i memòria per gerència: Àrea de Salut de Menorca, Àrea de Salut d'Eivissa i Formentera, Atenció Primària de Mallorca, hospitals de Mallorca (Son Espases, Son Llàtzer, Manacor, Inca), 061, serveis centrals. | **Directa** per flux monetari. Per càrrega-benefici cal repartir Son Espases i els trasllats de pacients segons la residència dels pacients: CMBD amb el municipi de residència, que té l'IB-Salut i no es publica. Les Pitiüses surten juntes. |
| Educació no universitària | Conselleria: alumnes, centres i professors per municipi (publicat). Nòmina per centre: no publicada. Concerts per centre: als pressuposts i al BOIB. | Indicador bo: alumnes per cost mitjà per etapa. |
| UIB | Alumnes per illa d'origen (UIB) i seus de Menorca i Eivissa. | Indicador. |
| Serveis socials, dependència | Gestionats en bona part pels consells: prestacions per beneficiari (IMAS, consells). | Directa o indicador. |
| Transport | TIB (Mallorca), ferrocarril (SFM, Mallorca), connexions marítimes entre illes. | Directa per illa en la major part. |
| Administració general, Parlament, deute | No es poden repartir: béns públics de la comunitat. | Per població: càrrega-benefici. Al lloc on es gasta: flux monetari. Vegeu §5.3. |
| Despesa de l'Estat (perímetre C): pensions, atur, ajuda al transport de residents, personal | Pensions: INSS per província; les dades per municipi existeixen (secret estadístic als petits), però no està clar que es publiquin a les Balears. Atur: SEPE per província i aturats registrats per municipi (SOIB). Bonificació de residents al transport aeri i marítim: per ruta (ministeri). Participació en els tributs de l'Estat dels consells i dels ajuntaments: per entitat. | Directa o indicador, segons la partida. |
| Població | Padró i Estadística Continua de Població per illa (resident). **IPH diari per illa** (Ibestat): població present, amb turistes i temporers no empadronats. | **Directa**. |
| PIB per illa | Ibestat no publica una sèrie oficial actualitzada de PIB per illa. | Cal aproximar-lo amb renda i afiliació, si es vol expressar el saldo en % del PIB. Per càpita no cal. |

## 5. Problemes de mètode propis de les Balears

### 5.1 El turisme i qui paga els impostos

La major part de l'IVA, els impostos especials, l'ITS i una part de l'ITP la paguen persones no residents. Els dos enfocaments ho tracten diferent:

- **Càrrega-benefici** (criteri de l'SCPT): la part pagada pels no residents no és de cap illa. Surt de la balança o es reparteix per població. Les illes amb més turisme per habitant **no** hi apareixen com a més aportadores.
- **Flux monetari**: la recaptació va a l'illa on es consumeix. Eivissa i Formentera hi apareixen com a molt aportadores. Per habitant, la despesa turística de les Pitiüses és molt més alta que la de Mallorca, i la de Mallorca, més que la de Menorca.

Aquesta és la mateixa discussió que el repositori ja documenta a escala de comunitat (consum dels residents contra consum territorial, METODOLOGIA.md §2.3). Entre illes és més intensa, perquè la proporció de turistes per resident varia molt d'una illa a l'altra.

### 5.2 Quina població: residents o població present?

La despesa sanitària i molts serveis atenen també turistes i temporers no empadronats. A Eivissa i Formentera són molts. Si es divideix per la població de dret, la despesa per càpita d'aquestes illes surt inflada.

Proposta: presentar els saldos per resident i, com a sensibilitat, per població present (IPH). És el que ja fa la Llei 3/2014 amb la «població ampliada».

### 5.3 Serveis centrals a Palma

Són el cor de la diferència entre els dos enfocaments. Amb **càrrega-benefici** es poden fer servir indicadors d'ús:

- **Son Espases i les unitats de referència**: pacients atesos per illa de residència.
- **Trasllats de pacients** de Menorca i les Pitiüses a Mallorca: despesa en benefici dels residents d'aquestes illes, encara que el pagament es faci a Mallorca o a les navilieres.
- **UIB**: alumnes per illa d'origen.
- **Administració general i Parlament**: per població, com els béns públics purs a l'SCPT.

### 5.4 Les Pitiüses i Formentera

- **Dades agregades.** Diverses fonts donen Eivissa i Formentera juntes: EGATUR, l'Àrea de Salut i el model antic de consell. Caldrà presentar «Pitiüses» com a unitat, o repartir-ne les dades amb indicadors i dir-ho.
- **Doble paper del Consell de Formentera.** Fa alhora de consell insular i d'ajuntament. En el perímetre B no és un problema perquè es consolida, però en comparar consells (perímetre A) no és homogeni.

### 5.5 Costos fixos i insularitat

Una illa petita necessita un hospital, un port, una depuradora i una administració pròpia encara que tingui pocs habitants. L'Estatut i la Llei 3/2014 ho reconeixen com a doble insularitat. Per tant, un saldo per càpita favorable a Menorca o a Formentera no vol dir necessàriament un tracte de favor: pot ser el cost de prestar el mateix servei en una illa petita.

La balança mesura qui rep més per habitant, no si el repartiment és just. Per a això caldria un indicador de **necessitat de despesa** per illa, com la població ajustada de l'SFA o l'índex d'usuaris potencials de la Llei 3/2014. Les balances amb l'Estat ja tenen aquest límit (vegeu el document canari, conclusions).

### 5.6 Neutralització

El Govern pot tenir dèficit o superàvit en un any concret. Igual que a les balances amb l'Estat, cal neutralitzar-lo perquè la suma dels saldos de les illes sigui zero. Es pot repartir de dues maneres:

- per població (criteri d'Hisenda);
- per ingressos: equivalent a l'índex d'autofinançament.

El codi del repositori ja té les dues variants.

## 6. Proposta de càlcul per fases

Notació de la fórmula:

- *i*: l'illa (Mallorca, Menorca, Eivissa, Formentera, o Pitiüses juntes);
- *j*: els conceptes d'ingrés;
- *k*: els programes de despesa.

Saldo de cada illa (abans de neutralitzar):

```
saldo_i = Σ_k G_k · g_{k,i}  −  Σ_j I_j · t_{j,i}
```

- `G_k` i `I_j` són els imports liquidats.
- `g_{k,i}` i `t_{j,i}` són les quotes de cada illa: la dada directa, si n'hi ha, o un indicador.
- Les quotes de cada concepte sumen 1, de manera que `Σ_i saldo_i` és el saldo pressupostari de l'administració. Després es neutralitza.

Les validacions serien les mateixes que a `scripts/validate.py`: sumes i identitats comptables.

**Fase 1. Perímetre A amb dades públiques (estimació).**

1. Liquidació consolidada de la CAIB en termes de comptabilitat nacional (IGAE, per subsector) o en termes pressupostaris, per capítols i per programes.
2. Imputació:
   - **Directa**: transferències als consells, inversions de l'annex, gerències de l'IB-Salut.
   - **Indicador**: tota la resta, amb les fonts de la §4.
   - Cada partida es marca amb el tipus de criteri, com ja es fa a les sèries del repositori.
3. Dos enfocaments:
   - **Càrrega-benefici**: Son Espases, trasllats i UIB per l'ús que en fan els residents de cada illa; impostos dels no residents fora de la balança.
   - **Flux monetari**: lloc de la despesa i lloc de la recaptació.
4. Sensibilitats: població resident contra IPH; les Pitiüses juntes o separades.

**Fase 2. Perímetre B.** S'hi afegeixen els consells insulars i els ajuntaments a partir de les liquidacions de les entitats locals (CONPREL), consolidant les transferències. Les dades ja vénen per entitat: és la part més fàcil i més fiable.

**Fase 3. Perímetre C: repartir entre illes la balança amb l'Estat.** El repositori ja té el saldo de les Balears amb l'Estat per partides (estimació del 2021–2022 amb dades de base de l'IEF, `scripts/ief_2021_2022.py`). Es pot repartir partida per partida amb indicadors insulars:

| Partida | Indicador insular |
|---|---|
| IRPF | AEAT per municipi |
| IVA i especials | Renda disponible de les llars (ADRH) i, en flux monetari, EGATUR |
| Cotitzacions | Afiliació per municipi |
| Pensions | Pensionistes per illa (si es poden obtenir) o població de 65 anys o més |
| Atur | Aturats registrats per municipi |
| Bonificació de residents | Per ruta |
| Participació en els tributs de l'Estat de consells i ajuntaments | Per entitat |
| Béns públics | Per població |

Amb aquesta restricció, la suma per illes reprodueix exactament la xifra de les Balears ja publicada. És la forma més ràpida d'obtenir un primer resultat i encaixa amb el que el repositori ja fa.

## 7. Dades a demanar

Es poden demanar amb el dret d'accés a la informació pública (Llei 19/2013):

1. **Intervenció General de la CAIB**: liquidació del pressupost de despeses amb la classificació territorial (codi d'illa), per capítol i programa, de tot el sector públic administratiu, amb l'IB-Salut i els ens dependents. També la liquidació de l'annex d'inversions per illa.
2. **ATIB**: recaptació per illa (o per municipi) de l'ITP i l'AJD, successions i donacions, patrimoni, l'ITS i el cànon de sanejament.
3. **IB-Salut**: despesa per gerència i, per a Son Espases, Son Llàtzer i les unitats de referència, altes i activitat per illa de residència del pacient (CMBD). Despesa en trasllats de pacients per illa d'origen.
4. **Conselleria d'Educació**: despesa de personal docent i concerts per illa.
5. **UIB**: alumnes per illa de residència familiar.
6. **INSS i SEPE** (perímetre C): import de pensions i de prestacions d'atur per illa o per municipi de residència.
7. **Consell de Formentera** (o el Ministeri d'Hisenda): les liquidacions del pressupost que no ha enviat a CONPREL (2014, 2017–2020, 2022 i 2023).
8. **Ministeri de Transports**: import de la bonificació de residents al transport aeri i marítim per illa de residència.

## 8. Conclusió

Fins ara ningú no havia calculat una balança fiscal entre les illes Balears (aquesta nota en fa una primera estimació a la §9). Hi ha antecedents parcials (l'estudi del Consell de Mallorca sobre els ingressos dels consells i el debat sobre la inversió i l'ITS per illes) i metodologies d'altres comunitats que s'hi poden aplicar directament: Aragó, Andalusia i Canàries.

Es pot fer, i les Balears tenen avantatges respecte d'altres llocs:

- l'IRPF per municipi cobreix totes les illes;
- hi ha estadístiques de població present (IPH) i de despesa turística per illa;
- la sanitat s'organitza per àrees insulars;
- el finançament dels consells es reparteix amb una fórmula legal.

Les dues dificultats principals són de criteri més que de dades:

- **com tractar els impostos que paguen els turistes**: càrrega-benefici o flux monetari;
- **com repartir els serveis centrals situats a Palma**.

Les dues s'han de presentar en paral·lel, com ja fa aquest repositori amb les balances amb l'Estat. Amb dades públiques s'obté una estimació, i per fer-ne una de sòlida cal la liquidació amb la classificació territorial i les dades fiscals de l'ATIB.

## 9. Resultats: sèrie 2014–2025

Càlcul: `scripts/balanca_illes.py`. Base de dades: `data/processed/balanca_illes.sqlite` (i les mateixes taules en CSV, `data/processed/balanca_illes_*.csv`). Web: [`docs/illes.html`](https://pautorres.cat/deficit_fiscal_balears/illes.html), amb les dades a `docs/data/balanca_illes.json`. Comprovacions: `scripts/validate.py` (§9.7).

És una **estimació amb dades públiques**: serveix per veure l'ordre de magnitud, l'evolució i quines hipòtesis pesen més, no per donar una xifra definitiva (§9.8).

### 9.1 Tres balances, que no se sumen

| Balança | Què mesura | Anys | Enfocaments |
|---|---|---|---|
| `govern` | Què aporta cada illa al Govern de les Illes Balears (sector públic administratiu consolidat: Administració general, ATIB i IB-Salut) i què en rep | 2014–2025 | CB i FM |
| `govern_eell` | El mateix amb el Govern, els consells insulars, els ajuntaments i les mancomunitats consolidats | 2014–2024 | CB i FM |
| `estat` | El saldo de les Balears amb l'Administració central (estimació pròpia d'aquesta web amb les dades de l'IEF), repartit entre les illes | 2021–2022 | CB |

Les balances `govern` i `govern_eell` són alternatives: la segona inclou la primera. La balança `estat` **no s'hi pot sumar**: compta com a despesa de l'Estat a cada illa el finançament que transfereix al Govern i a les entitats locals, i aquest mateix finançament és el que gasten a les altres dues.

Taules de la base de dades:

| Taula | Contingut |
|---|---|
| `saldos` | Per any, balança, enfocament i illa: població (padró), població present (IPH), ingressos, despeses, saldo, neutralització, saldo neutralitzat (M€), per habitant i per persona present (€) |
| `detall` | El mateix per concepte d'ingrés i de despesa, amb el criteri de repartiment (M€) |
| `indicadors` | Els indicadors de repartiment de cada any i illa (població, renda, IRPF, pensions, turistes…) |
| `qualitat` | Per any: part de la despesa amb dada directa d'illa, pes dels turistes en el consum, entitats locals imputades, transferències entre administracions, anys de cada font… |
| `sensibilitat` | Saldo per habitant amb un 0, un 3 i un 10 % de l'activitat de Son Espases per a residents d'altres illes |

### 9.2 Dades per illa i anys que falten

| Dada | Per illa? | Anys amb dada | Anys que falten i què es fa | Font |
|---|---|---|---|---|
| Liquidació del Govern (consolidat, partides de l'Administració general, IB-Salut per gerències) | Sí, en part | 2014–2025 | — | CAIB, Intervenció General |
| Codi d'illa de les partides del Govern | Sí: entre el 18 i el 29 % de la despesa de l'Administració general | 2014–2023 | 2024 i 2025: la CAIB no el publica (tot és «00»). S'aplica l'estructura del 2023 per programa i subconcepte | CAIB |
| Liquidacions de les entitats locals | Sí, per entitat | 2014–2024 | 2025: encara no publicades (la balança consolidada arriba al 2024). Cada any hi ha entitats que no envien la liquidació: s'imputen (fins al 7 % de la despesa local; Formentera, 2014, 2017–2020, 2022 i 2023) | Ministeri d'Hisenda, CONPREL |
| IRPF per municipi (quota, renda, rendes del capital i d'activitats) | Sí | 2013–2024 | 2025: el del 2024 | AEAT |
| Renda neta, salaris, pensions, atur, població per edats | Sí | 2015–2024 | 2014: el del 2015; 2025: el del 2024 | INE, Atles de distribució de renda de les llars |
| Població resident | Sí | 2012–2026 | — (mitjana de l'1 de gener de l'any i del següent) | INE, padró municipal |
| Població present (IPH) | Sí | 1997–2025 | Eivissa i Formentera, separades només des del 2016: abans, la proporció del 2016 | Ibestat |
| Despesa turística | Mallorca, Menorca i Pitiüses | 2016–2025 | 2014 i 2015: la del 2016 escalada amb la presència de turistes (IPH menys padró). Les Pitiüses se separen amb la presència de turistes de cada illa | Ibestat (EGATUR) |
| Consum de les llars residents (per al pes dels turistes en l'IVA) | No (Balears) | 2021–2022 | Altres anys: el de l'any més proper escalat amb la renda neta de les llars | IEF, indicadors de les balances |
| Dades de base de les balances amb l'Estat | No (Balears) | 2021–2022 | Altres anys: no es calcula la balança amb l'Estat | IEF |
| Inversió de l'Autoritat Portuària de Balears | Sí, per port | 2021–2022 (plans d'empresa 2023 i 2024, inversió real) | — (només el fa servir la balança amb l'Estat) | Autoritat Portuària de Balears |
| Consum final d'electricitat | Sí | 2021–2022 (descarregats; el Govern en publica des del 2004) | — (només el fa servir la balança amb l'Estat) | Govern, Direcció General d'Energia (dades de REE i de les distribuïdores) |
| Recaptació de l'ATIB (ITP, successions, ITS, cànon) | **No** | — | Indicadors (renda, rendes del capital, població) | — |
| Personal docent i resta de despesa corrent sense codi | **No** | — | Indicadors (població de menys de 18 anys, població, atur…) | — |
| Activitat de Son Espases per illa de residència | **No** | — | Supòsit: 6 % per a residents d'altres illes | — |
| Bonificació de residents al transport, per illa | **No** | — | Població | — |

En total, la part de la despesa del Govern que s'assigna amb una dada directa d'illa (codi d'illa de partides que no són serveis centrals i gerències de l'IB-Salut) és d'entre el 35 i el 44 % segons l'any (taula `qualitat`, mesura `despesa_amb_dada_illa`). De l'ingrés del Govern, només l'IRPF té una dada directa (la quota per municipi). A la balança consolidada, en canvi, tota la despesa i els ingressos propis dels consells i dels ajuntaments tenen illa.

### 9.3 Com es tracten els serveis centrals

Els serveis centrals (conselleries, Son Espases, la UIB, el 061, la direcció de l'IB-Salut) són a Palma, però serveixen tothom. Els dos enfocaments ho resolen de manera diferent, i el resultat de Mallorca canvia de signe segons quin s'usi:

- **Càrrega-benefici (CB):** la despesa s'imputa a qui se'n beneficia. L'administració general, la UIB i els serveis centrals de l'IB-Salut, per població, encara que la partida porti el codi de Palma o de Mallorca. Son Espases és hospital de referència de totes les illes: se suposa que un **6 %** de la seva activitat atén residents de Menorca, Eivissa i Formentera (proves amb el 0, el 3 i el 10 %, taula `sensibilitat`). Els impostos que paguen els turistes, per població: no són una càrrega de cap illa.
- **Flux monetari (FM):** la despesa s'imputa on es fa (els serveis centrals, a Mallorca) i els impostos, on es paguen (la part dels turistes, segons la despesa turística de cada illa).

**Hi ha una estratègia «justa»?** No n'hi ha una de neutral: cada enfocament respon una pregunta diferent. El CB diu qui paga i qui se'n beneficia; el FM, on entren i on surten els doblers. El més honest és presentar-los tots dos, com fa aquesta web amb les balances amb l'Estat, i mostrar quant pesen les hipòtesis. Per jutjar si un saldo és «just» cal comparar-lo, a més, amb un indicador de necessitat: per exemple, els usuaris potencials de la Llei 3/2014 o el cost de la doble insularitat. Un saldo positiu per a Formentera no és un privilegi si correspon al cost fix de tenir un hospital i un institut per a 12.000 habitants.

### 9.4 A. El Govern de les Illes Balears amb cada illa

Liquidació del sector públic administratiu consolidat (Administració general, ATIB i IB-Salut): drets i obligacions reconeguts, capítols 1 a 7. El superàvit o el dèficit es neutralitza per població, de manera que la suma de les quatre illes és zero. Saldo = despesa que rep l'illa − ingressos que hi paga (positiu: l'illa rep més del que aporta).

Saldo neutralitzat, euros per habitant, **càrrega-benefici**:

| Any | Mallorca | Menorca | Eivissa | Formentera |
|---|---:|---:|---:|---:|
| 2014 | −91 | +405 | +200 | +1.026 |
| 2015 | −77 | +488 | +87 | +786 |
| 2016 | −79 | +478 | +103 | +832 |
| 2017 | −61 | +481 | −8 | +841 |
| 2018 | −118 | +512 | +302 | +1.064 |
| 2019 | −58 | +565 | −87 | +990 |
| 2020 | −108 | +504 | +247 | +1.087 |
| 2021 | −47 | +465 | −75 | +869 |
| 2022 | −51 | +518 | −114 | +1.257 |
| 2023 | −36 | +553 | −223 | +1.249 |
| 2024 | −53 | +614 | −155 | +1.224 |
| 2025 | −59 | +658 | −191 | +1.825 |
| **Mitjana** | **−70** | **+520** | **+7** | **+1.087** |


**Flux monetari**:

| Any | Mallorca | Menorca | Eivissa | Formentera |
|---|---:|---:|---:|---:|
| 2014 | +43 | +135 | −344 | −118 |
| 2015 | +61 | +152 | −449 | −244 |
| 2016 | +58 | +145 | −430 | −171 |
| 2017 | +102 | +125 | −649 | −561 |
| 2018 | +66 | +102 | −433 | −415 |
| 2019 | +126 | +126 | −790 | −651 |
| 2020 | +37 | −69 | −171 | −95 |
| 2021 | +137 | −58 | −679 | −1.286 |
| 2022 | +173 | −50 | −928 | −862 |
| 2023 | +218 | −1 | −1.190 | −1.343 |
| 2024 | +145 | +221 | −944 | −707 |
| 2025 | +171 | +113 | −1.052 | −280 |
| **Mitjana** | **+111** | **+78** | **−672** | **−561** |


Lectura:

- **En CB, els saldos són petits i estables per a Mallorca i Menorca.** El Govern gasta per habitant de manera semblant a totes les illes, i els ingressos segueixen la renda. Mallorca hi aporta un poc més del que rep (entre −118 i −36 €/hab) i Menorca en rep més (entre +405 i +658 €/hab): hi paga menys IRPF per habitant (998 € el 2023, contra 1.245 a Mallorca) i en rep més despesa sanitària i més transferències al consell.
- **Formentera és la que més en rep per habitant** (entre +786 i +1.825 €/hab): els costos fixos (hospital, institut, consell) es reparteixen entre molt pocs habitants.
- **Eivissa passa de rebre a aportar.** Fins al 2020 el saldo és sovint positiu, sobretot els anys d'inversions grosses amb codi d'illa: 30 M€ d'infraestructures el 2014, 88 M€ d'ordenació del territori el 2018 i 55 M€ de carreteres el 2020. Des del 2021 hi aporta sempre més del que rep: hi paga tant d'IRPF per habitant com Mallorca i més impostos sobre el capital (successions i patrimoni), i en rep menys despesa sanitària i educativa per habitant.
- **En FM, Mallorca hi surt amb saldo positiu** perquè hi són els serveis centrals, i **les Pitiüses, amb un saldo negatiu gran**, perquè hi pesa més la despesa dels turistes (IVA, impostos especials, ITS, ITP de no residents).
- **El 2020** (covid) els turistes hi pesen molt menys, i el saldo negatiu de les Pitiüses en FM es redueix molt.

### 9.5 Govern, consells i ajuntaments

Liquidacions de les entitats locals (Ministeri d'Hisenda, CONPREL, dades consolidades de cada entitat amb els seus organismes): els 67 ajuntaments, l'entitat local menor de Palmanyola, els tres consells insulars i les mancomunitats. Formentera és consell i ajuntament alhora.

- **Ingressos.** Els tributs i els ingressos propis de cada entitat, a la seva illa. Les transferències de l'Estat, de la Seguretat Social i de la UE (articles 42, 43, 49, 72, 73 i 79), per població, com al Govern.
- **Despeses.** Capítols 1 a 7 de cada entitat, a la seva illa. No es compten com a despesa de l'illa les transferències a l'Estat, a la Seguretat Social, a l'exterior, dins la mateixa entitat ni al Govern: el Govern ja compta el que en fa.
- **Consolidació.** El que una administració transfereix a una altra només es compta una vegada, com a despesa de qui ho gasta. Les transferències del Govern als consells i als ajuntaments i les que es fan entre entitats locals es resten **tal com les declara l'entitat que les rep** (articles 45, 46, 75 i 76 d'ingressos), a la seva illa. Això inclou les que fan els organismes i les empreses del Govern, que al seu pressupost no surten com a transferències a entitats locals. El que les entitats locals transfereixen al Govern no es compta com a ingrés del Govern.
- **Entitats sense liquidació.** Si un ajuntament o un consell no ha enviat la liquidació d'un any, s'imputa la de l'any més proper, escalada amb el creixement de la despesa de les entitats que tenen tots dos anys. Les mancomunitats sense dades no s'imputen: es financen amb aportacions dels ajuntaments, que ja es compten.

Saldo neutralitzat, euros per habitant, **càrrega-benefici**:

| Any | Mallorca | Menorca | Eivissa | Formentera |
|---|---:|---:|---:|---:|
| 2014 | −85 | +373 | +133 | +1.655 * |
| 2015 | −55 | +460 | −85 | +1.443 |
| 2016 | −59 | +472 | −21 | +902 |
| 2017 | −49 | +463 | −66 | +846 * |
| 2018 | −115 | +637 | +203 | +1.084 * |
| 2019 | −36 | +555 | −247 | +1.422 * |
| 2020 | −119 | +517 | +279 | +1.430 * |
| 2021 | −53 | +518 | −98 | +1.208 |
| 2022 | −49 | +553 | −173 | +1.583 * |
| 2023 | −40 | +420 | −114 | +1.281 * |
| 2024 | −33 | +484 | −203 | +1.344 |
| **Mitjana** | **−63** | **+496** | **−36** | **+1.291** |

\* Liquidació del Consell de Formentera imputada (no enviada a Hisenda).


**Flux monetari**:

| Any | Mallorca | Menorca | Eivissa | Formentera |
|---|---:|---:|---:|---:|
| 2014 | +49 | +103 | −411 | +512 * |
| 2015 | +83 | +124 | −621 | +414 |
| 2016 | +78 | +139 | −553 | −100 |
| 2017 | +113 | +106 | −707 | −556 * |
| 2018 | +69 | +227 | −532 | −395 * |
| 2019 | +148 | +116 | −950 | −219 * |
| 2020 | +26 | −56 | −140 | +247 * |
| 2021 | +131 | −6 | −702 | −946 |
| 2022 | +175 | −14 | −987 | −536 * |
| 2023 | +213 | −134 | −1.081 | −1.311 * |
| 2024 | +166 | +90 | −992 | −587 |
| **Mitjana** | **+114** | **+63** | **−698** | **−316** |

\* Liquidació del Consell de Formentera imputada (no enviada a Hisenda).


Lectura: afegir-hi els consells i els ajuntaments no canvia l'ordre de les illes. Menorca i Formentera continuen sent les que en reben més per habitant, i Mallorca i Eivissa les que hi aporten. La xifra de Formentera s'ha de llegir amb molta prudència: el Consell de Formentera només ha enviat a Hisenda la liquidació del 2015, el 2016, el 2021 i el 2024, i els altres anys s'imputa.

### 9.6 B. L'Administració central amb cada illa

Es reparteix entre les illes, partida per partida, el saldo de les Balears que calcula aquesta web per al 2021 i el 2022 (càrrega-benefici, `scripts/ief_2021_2022.py`): **−397 M€ el 2021 i −2.054 M€ el 2022**, neutralitzat. Les partides de despesa sense cap dada publicada de l'illa on s'executen no es reparteixen (vegeu més avall): la suma de les quatre illes més aquestes partides dóna exactament la xifra de les Balears. La neutralització és la mateixa que a l'article (el dèficit de l'Administració central es reparteix per població) i, dins les Balears, per població de cada illa.

| Any | Mallorca | Menorca | Eivissa | Formentera | Suma de les illes (M€) | No repartit (M€) | Balears (M€) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021 | −1.024 | −297 | −1.692 | −1.141 | −1.246 | +849 | −397 |
| 2022 | −2.364 | −1.208 | −3.036 | −1.964 | −2.770 | +716 | −2.054 |

Euros per habitant, saldo neutralitzat. Les tres darreres columnes, en M€: la suma de les illes, la despesa que no es reparteix per illa i el saldo de les Balears.

Criteris:

- **Ingressos.** IRPF: quota per municipi. IVA i especials: renda neta (consum dels residents, com a l'article). ITP: renda bruta. Successions, patrimoni i dipòsits: rendes del capital. Cotitzacions socials: salaris (ADRH); les dels autònoms, rendes d'activitats (AEAT). Societats: un terç consum, un terç rendes del capital i d'activitats, un terç salaris. Resta: població.
- **Despeses.** Pensions de jubilació, viduïtat i invalidesa: pensions per municipi (ADRH). Atur: prestacions d'atur per municipi (ADRH). Complements a mínims de les pensions, ingrés mínim vital, protecció familiar i altres prestacions de la Seguretat Social: ingressos per «altres prestacions» per municipi (ADRH). Incapacitat temporal i maternitat: salaris. Classes passives: població de 65 anys o més. Compensació del sobrecost elèctric dels sistemes no peninsulars (programa 425A): consum final d'electricitat de cada illa (Govern, estadístiques energètiques), amb el mateix sobrecost per MWh a totes les illes. Finançament autonòmic: com es reparteix la despesa del Govern entre illes (balança A, CB). Finançament local: transferències de l'Estat a cada consell i ajuntament (CONPREL). Inversió de Puertos del Estado i l'Autoritat Portuària de Balears: la que l'Autoritat Portuària localitza a cada port (Palma i Alcúdia, Mallorca; Maó, Menorca; Eivissa; la Savina, Formentera), segons la inversió real de cada any dels seus plans d'empresa (vegeu més avall). Interessos del deute: com la resta de la despesa. Resta (béns públics, transport, bonificació de residents...): població.
- **No es reparteix per illa** (despesa de l'Estat a les Balears de la qual no es publica a quina illa s'executa): fons europeus (668 M€ el 2021 i 543 M€ el 2022), inversió d'ENAIRE, que consolida Aena (158 i 138 M€), carreteres (programes 453B i 453C, 15 i 27 M€) i la part de la inversió dels ports sense port assignat (8 i 9 M€). En total, 849 M€ el 2021 i 716 M€ el 2022 (717 i 608 € per habitant de les Balears). Abans es repartien per població. Es varen cercar dades per illa de cada partida:
  - *Fons europeus.* El Govern i el Ministeri d'Hisenda publiquen els fons del Pla de Recuperació per comunitat, no per illa. L'única xifra per illa que s'ha trobat és una de premsa, acumulada fins al 2025 i només dels fons de recuperació que gestiona el Govern: no és el mateix període ni el mateix perímetre.
  - *ENAIRE i Aena.* Aena publica la inversió prevista de cada aeroport als documents de regulació aeroportuària (DORA), no la inversió executada cada any. A més, la xifra de l'IEF inclou ENAIRE (navegació aèria), que no es pot localitzar per aeroport.
  - *Carreteres.* No s'ha trobat el repartiment per illa de la despesa del conveni de carreteres de l'Estat amb la CAIB el 2021 i el 2022.
  - *Ports.* L'Autoritat Portuària de Balears publica als plans d'empresa la inversió real de cada any per port. Se'n fa servir la del 2021 (pla d'empresa 2023) i la del 2022 (pla d'empresa 2024), que quadren amb les addicions per inversió dels comptes anuals (19,6 i 20,8 M€). La part localitzada en un port (60 % el 2021 i 54 % el 2022) es reparteix per illa; la resta (inversions genèriques i menors, expropiacions i immobilitzat intangible) no es reparteix. Les dades són a `data/raw/illes/ports/apb_inversio_ports.csv`.

  Les illes, per tant, no sumen el saldo de les Balears: totes surten més negatives del que serien si es repartís aquesta despesa. Si es repartís per població, com abans, cada illa tindria 717 € (2021) i 608 € (2022) per habitant més de saldo; si es repartís d'una altra manera, l'ordre entre les illes podria canviar.

Lectura: **el 2021 i el 2022, totes les illes tenen saldo negatiu amb l'Estat**, sense comptar la despesa no repartida. Eivissa és la que hi aporta més per habitant, sobretot perquè té menys pensionistes (el 2022 rep 1.696 € per habitant en pensions, contra 2.440 a Mallorca) i hi paga més impostos sobre les rendes d'activitats, del capital i de societats. Menorca és la que menys, perquè hi paga menys IRPF (2.221 € per habitant, contra 2.816 a Mallorca) i rep més pensions. La diferència entre el 2021 i el 2022 ve de la de les Balears: el 2021 el dèficit de l'Estat era molt alt (covid) i, un cop neutralitzat, el saldo de les Balears és petit (−397 M€). Aquell any, Menorca, que paga menys IRPF i rep més pensions i més despesa del Govern per habitant, és prop de l'equilibri (−297 €/hab).

Revisió de desembre de 2026: es revisaren totes les partides de l'Estat a les Balears (417 el 2021 i 517 el 2022). Es va corregir un error: el 2021 el full de tributs cedits de l'IEF té un altre nom («Tributos ced. o comp.») i l'IRPF, l'ITP, successions i patrimoni (uns 3.400 M€) es repartien per població; ara, com el 2022, per la quota d'IRPF, la renda i les rendes del capital. Si un full de l'IEF no és conegut, el càlcul s'atura. Es reparteixen per població el 3,9 % (2021) i el 6,0 % (2022) dels ingressos i el 12 i el 14 % de les despeses repartides, sobretot béns públics (defensa, justícia, seguretat, serveis generals), la bonificació del transport de residents i la resta d'inversions de l'Estat. Després, els fons europeus, ENAIRE i Aena, les carreteres i la inversió genèrica dels ports es deixaren de repartir, i la inversió localitzada dels ports es reparteix per port (vegeu més amunt).

### 9.7 Comprovacions

`scripts/validate.py` comprova, per a cada any:

- que els saldos neutralitzats de les quatre illes sumen zero (balances `govern` i `govern_eell`);
- que ingressos menys despeses del Govern és l'estalvi no financer consolidat del fitxer de magnituds de la CAIB, un fitxer independent dels que s'usen per calcular;
- que el detall per concepte suma els totals de cada illa, i que el CB i el FM reparteixen els mateixos totals;
- que la balança consolidada és el Govern més les entitats locals menys les transferències entre administracions;
- que la població és el padró de cada illa;
- que la suma de les illes de la balança amb l'Estat, més la despesa no repartida per illa, és el saldo de les Balears de l'estimació d'aquesta web;
- que la inversió de l'Autoritat Portuària per port suma les addicions per inversió dels seus comptes anuals.

Altres comprovacions fetes a mà:

- Les transferències del Govern a les entitats locals (articles 46 i 76 del Govern) quadren amb les que les entitats declaren haver rebut de la comunitat autònoma (articles 45 i 75): per exemple, 536 i 537 M€ el 2019. Les diferències d'altres anys (fins a 63 M€, el 2022) són de calendari i de perímetre: una part de les transferències del Govern va a empreses municipals, com l'EMT de Palma, que no són a CONPREL. El criteri de restar el que declara el receptor ho tracta bé: el que va a una empresa municipal es continua comptant com a despesa a l'illa.
- Les transferències entre entitats locals no quadren tant: els pagadors declaren entre 15 i 35 M€ més del que declaren els receptors (el 2021, quasi el mateix), sobretot per les aportacions a consorcis i a mancomunitats que no envien dades. Aquesta diferència es compta com a despesa del pagador.
- Els codis d'illa de la CAIB: 10 i 11 (Mallorca; l'11 és Palma, on hi ha, per exemple, la Llei de capitalitat), 20 (Menorca), 30 i 31 (Eivissa; el 31 és Vila), 40 (Formentera), 00 (sense illa).
- L'impost de turisme sostenible no surt a la liquidació consolidada del 2016, l'any que va començar (juliol): la primera recaptació hi és el 2017.

### 9.8 Limitacions

1. **Indicadors, no dades.** Només l'IRPF, les entitats locals, les transferències i inversions amb codi d'illa i les gerències de l'IB-Salut tenen una dada d'illa. La resta s'imputa amb indicadors (renda, població, edat), i això tendeix a aplanar les diferències: si una partida es reparteix per població, totes les illes en reben el mateix per habitant.
2. **Entre el 74 i el 82 % de la despesa de l'Administració general no té codi d'illa** (el 100 % el 2024 i el 2025, que s'imputen amb l'estructura del 2023). El personal docent, per exemple, es reparteix per població de menys de 18 anys: no recull que a les illes petites hi hagi més docents per alumne.
3. **Impostos de l'ATIB per proxy.** No hi ha recaptació per illa de l'ITP, successions, l'ITS ni el cànon. L'ITP de no residents (25 %) i la part turística de l'IVA són supòsits.
4. **Son Espases i els trasllats.** La proporció de l'activitat de Son Espases per als residents d'altres illes (6 %) és un supòsit. Amb el CMBD per illa de residència es podria substituir per una dada.
5. **Les Pitiüses.** La despesa turística i l'àrea de salut són d'Eivissa i Formentera juntes; se separen amb la població. Formentera té tan poca població que qualsevol error d'imputació hi pesa molt per habitant, i la seva liquidació local s'imputa en set dels onze anys.
6. **Inversions puntuals.** Una inversió grossa amb codi d'illa fa pujar el saldo d'aquell any (Eivissa, 2014, 2018 i 2020). És correcte com a flux d'un any, però per comparar illes és millor mirar la mitjana de diversos anys.
7. **Balança amb l'Estat: només 2021 i 2022, només càrrega-benefici, i hereta totes les hipòtesis de l'estimació de les Balears.** L'IEF no ha publicat dades de base d'altres anys. Els fons europeus, la inversió d'ENAIRE i Aena, les carreteres i la inversió dels ports sense port assignat (716 M€ el 2022) no es reparteixen per illa, perquè no se'n publica la despesa executada a cada illa (§9.6); per això les illes no sumen el saldo de les Balears. Altres partides de l'Estat que no són uniformes es reparteixen per població, perquè tampoc no hi ha dades per illa: la bonificació del transport aeri (219 M€ el 2022) i marítim (57 M€) de residents i la resta d'inversions de l'Estat. Ni el Ministeri de Transports ni el Govern publiquen la bonificació per illa. Això probablement subestima la despesa de l'Estat a les illes petites, sobretot a Formentera.
8. **No es poden sumar la balança amb l'Estat i les altres dues** (§9.1).

Per passar d'aquesta estimació a una xifra sòlida, les dades més importants a demanar són, per aquest ordre: la recaptació de l'ATIB per illa, la despesa de personal docent per illa, l'activitat de Son Espases per illa de residència, la bonificació de residents per illa i les liquidacions del Consell de Formentera (§7).

## 10. Fonts

- Consell Econòmic i Social de les Illes Balears (2006). *Dictamen 4/2006 sobre l'Avantprojecte de llei municipal i de règim local de les Illes Balears*, nota 5. https://www.caib.es/sites/ces/f/406
- Melián González, A. i Dorta Velázquez, J. A. (2018). *Comentarios sobre el «Dictamen de la Comisión del Pleno Especial sobre posibles desequilibrios perjudiciales para Gran Canaria» en el marco de un análisis territorial de los flujos financieros de la Comunidad Autónoma de Canarias*. Conveni entre la Conselleria d'Hisenda del Govern de Canàries i la ULPGC. https://catedraref.ulpgc.es/wp-content/uploads/2024/03/20180723-territorializacion-CAC.pdf
- Barberán, R. i Espuelas, M. L. (2005). *Incidencia territorial de los ingresos y gastos públicos de la Comunidad Autónoma de Aragón*. FUNDEAR, DT 24/2005. https://www.aragon.es/documents/20127/674325/Documento_trabajo_24.pdf/72b1d076-cde0-8705-ebdd-74336cfcc217
- Hierro, L. A. et al. (2009). La incidencia territorial del presupuesto de la Junta de Andalucía. Un ejercicio de balanza fiscal provincial. *Revista de Estudios Regionales*, 84, 19–52.
- Llei 3/2014, de 17 de juny, del sistema de finançament definitiu dels consells insulars (text consolidat). https://www.boe.es/buscar/pdf/2014/BOE-A-2014-7535-consolidado.pdf
- AEAT. *Estadística de los declarantes del IRPF por municipios*. https://sede.agenciatributaria.gob.es/AEAT/Contenidos_Comunes/La_Agencia_Tributaria/Estadisticas/Publicaciones/sites/irpfmunicipios/2022/doc-printf42539b366c23a4b25e9e12da806d70bd2136953a.html
- Ibestat. Indicador de pressió humana per illes i dia. https://datos.gob.es/ca/catalogo/a04027063-indicador-de-presion-humana-iph-illes-balears-islas-y-dia
- Govern de les Illes Balears. Indicadors de demanda turística per illes (FRONTUR/EGATUR). https://www.caib.es/sites/estadistiquesdelturisme/ca/per_illes-27994/
- Ordre 21/2025, de 17 de juliol, per la qual es dicten les normes per elaborar els pressuposts generals de la CAIB per al 2026 (annex d'inversions per illes).
- Hosteltur. Repartiment per illes dels fons de l'ITS 2024–2025. https://www.hosteltur.com/166618_el-impuesto-turistico-balear-financiara-79-proyectos-de-sostenibilidad.html
- La Voz de Ibiza. «El Govern oculta la recaudación de la 'ecotasa' por islas». https://lavozdeibiza.com/actualidad/el-govern-oculta-la-recaudacion-de-la-ecotasa-por-islas-para-evitar-criticas-por-agravios/
- Autoritat Portuària de Balears. *Memoria del Plan de Empresa 2023* i *2024* (plans d'inversions, inversió real del 2021 i del 2022). https://www.portsdebalears.com/sites/default/files/MEMORIA%20PLAN%20DE%20EMPRESA%202023%20AP%20BALEARES%20firmado%20Ap%20PdE.pdf i https://portsdebalears.com/sites/default/files/Memoria%20Plan%20de%20Empresa%202024%20AP%20BALEARES_FINAL%20Para%20firma_firmado%20Presidente%20APB_signed.pdf
- Autoritat Portuària de Balears. *Cuentas anuales 2022*. https://www.portsdebalears.com/sites/default/files/cuentas_anuales_apb_2022.pdf
- Periódico de Ibiza (2021). «Inversión en Ibiza: la isla recibirá menos que Menorca». https://www.periodicodeibiza.es/pitiusas/ibiza/2021/11/15/1318857/inversion-ibiza-isla-recibira-menos-menorca.html
