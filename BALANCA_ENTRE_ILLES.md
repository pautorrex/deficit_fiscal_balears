# Es pot calcular una balança fiscal entre illes?

Nota de recerca (desembre del 2026). Explora si es pot calcular el saldo fiscal de Mallorca, Menorca, Eivissa i Formentera: què aporta cada illa al sector públic i què en rep. Diu què s'ha fet fins ara, quines dades hi ha i com es podria fer.

## 1. Resposta curta

- **No s'ha fet.** No he trobat cap balança fiscal per illes de les Balears, ni oficial ni acadèmica. L'únic antecedent quantitatiu és parcial: un estudi del Departament d'Economia del Consell de Mallorca, citat pel CES el 2006, que compara els ingressos per habitant dels consells insulars (§2.1).
- **Fora de les Balears, sí que s'ha fet amb unitats més petites que una comunitat.** Hi ha balances de la comunitat autònoma amb cada província a l'Aragó (Barberán i Espuelas, 2005) i a Andalusia (Hierro et al., 2009). A Canàries, la Universitat de Las Palmas va redactar el 2018 una metodologia per fer-les per illes, però no les va calcular (§2.2).
- **Es pot fer.** El mètode és el mateix que el de les balances amb l'Estat: s'imputa cada ingrés i cada despesa a una illa amb un criteri. A les Balears hi ha més dades per illa que en altres comunitats, perquè les illes i els consells insulars són unitats administratives i estadístiques. Hi ha dades sobre la població present (IPH), la despesa turística i l'IRPF per municipi, i la llei fixa amb una fórmula el finançament de cada consell.
- **Algunes dades no es publiquen.** La CAIB no publica per illes els ingressos ni la major part de la despesa corrent (personal de sanitat i educació). Amb dades públiques es pot fer una estimació amb indicadors, com les primeres balances amb l'Estat. Per tenir una xifra sòlida caldria demanar dades a la CAIB, l'IB-Salut i l'ATIB (§7).
- **Resultat (2014–2025, §9).** Amb dades públiques i indicadors, en càrrega-benefici el Govern gasta per habitant de manera semblant a totes les illes. Menorca (uns +564 €/hab l'any de mitjana, en euros corrents) i Formentera (uns +1.050) hi surten beneficiades, Mallorca (uns −76) hi aporta un poc més que no rep i Eivissa queda prop de zero (+19), amb saldo positiu fins al 2020 i negatiu des del 2021. Les diferències vénen sobretot del finançament dels consells, de la despesa sanitària i de l'IRPF (§9.4). En flux monetari, Mallorca hi surt amb saldo positiu (serveis centrals) i les Pitiüses, negatiu (turisme); Eivissa i Formentera s'hi presenten juntes, perquè la despesa dels turistes només es publica per a les dues illes juntes. Amb l'Estat, el 2021 i el 2022 totes les illes tenen saldo negatiu: el 2022, de −1.147 €/hab (Menorca) a −2.995 €/hab (Eivissa). No hi entren els fons europeus, la inversió d'ENAIRE i Aena i les carreteres (707 M€ el 2022), perquè no es publica a quina illa s'executen (§9.6). La base de dades amb la sèrie és a `data/processed/balanca_illes.sqlite`.
- **Recomanació:** començar per la balança del **Govern de les Illes Balears amb cada illa**, amb els dos enfocaments, càrrega-benefici i flux monetari. És la pregunta del debat polític, les dades en depenen menys de l'Estat i es pot comprovar: la suma de les quatre illes ha de donar el pressupost liquidat de la CAIB. Després s'hi pot afegir l'Estat (§3). Els consells i els ajuntaments només hi compten pels doblers que reben del Govern (§9.5).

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

Decisió presa (desembre de 2026): la web calcula **A** i el repartiment entre illes de la balança amb l'Estat. **B** es va calcular i es va llevar (§9.5).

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
| IVA i impostos especials (part cedida i part estatal) | Consum de les llars per illa: no hi ha EPF per illa. Es pot aproximar amb la renda disponible de l'Atles de distribució de renda de les llars (ADRH) de l'INE, per municipi. Despesa dels turistes per illa: EGATUR d'Ibestat (Mallorca, Menorca, i Eivissa i Formentera juntes). | **Indicador**. El consum dels no residents decideix el resultat (§5.1). |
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

**Preus.** Les xifres d'aquesta nota i de la base de dades són en **euros corrents**. La web les mostra per defecte en **euros constants de 2025**, el darrer any amb dades del PIB, i un botó permet tornar als corrents. L'import de cada any es multiplica per P₂₀₂₅ / Pₐₙᵧ, on P és el deflactor del PIB d'Espanya (PIB a preus corrents entre PIB en volum encadenat, INE, taules 82284 i 82286). És el mateix mètode que el de l'article (`data/processed/deflactor_2022.csv`), amb una altra base. Els factors són a `docs/data/balanca_illes.json` (clau `preus`): d'1,28 el 2014 a 1 el 2025. En euros de 2025, per exemple, la mitjana 2014–2025 del saldo amb el Govern en càrrega-benefici és de +608 euros per habitant a Menorca, +1.261 a Formentera, −84 a Mallorca i +21 a Eivissa.

### 9.1 Dues balances, que no se sumen

| Balança | Què mesura | Anys | Enfocaments |
|---|---|---|---|
| `govern` | Què aporta cada illa al Govern de les Illes Balears (sector públic administratiu consolidat: Administració general, ATIB i IB-Salut) i què en rep | 2014–2025 | CB i FM |
| `estat` | El saldo de les Balears amb l'Administració central (estimació pròpia d'aquesta web amb les dades de l'IEF), repartit entre les illes | 2021–2022 | CB |

La balança `estat` **no es pot sumar a la del Govern**: compta com a despesa de l'Estat a cada illa el finançament que transfereix al Govern, i aquest mateix finançament és el que gasta el Govern.

Taules de la base de dades:

| Taula | Contingut |
|---|---|
| `saldos` | Per any, balança, enfocament i illa (en flux monetari, Eivissa i Formentera juntes): població (padró), població present (IPH), ingressos, despeses, saldo, neutralització, saldo neutralitzat (M€), per habitant i per persona present (€) |
| `detall` | El mateix per concepte d'ingrés i de despesa, amb el criteri de repartiment (M€) |
| `indicadors` | Els indicadors de repartiment de cada any i illa (població, renda, IRPF, pensions, turistes…) |
| `qualitat` | Per any: part de la despesa amb dada directa d'illa, pes dels turistes en el consum, transferències del Govern als consells i ajuntaments i les que aquests declaren rebudes, anys de cada font… |
| `sensibilitat` | Saldo per habitant amb un 0, un 3 i un 10 % de l'activitat de Son Espases per a residents d'altres illes |

### 9.2 Dades per illa i anys que falten

| Dada | Per illa? | Anys amb dada | Anys que falten i què es fa | Font |
|---|---|---|---|---|
| Liquidació del Govern (consolidat, partides de l'Administració general, partides de l'IB-Salut amb la gerència) | Sí, en part | 2014–2025 | — | CAIB, Intervenció General |
| Alumnat de règim general per illa i titularitat (públic, concertat) | Mallorca, Menorca i Pitiüses | Cursos 2020-2021 a 2024-2025 | Abans: l'estructura per illa del curs 2020-2021. Les Pitiüses se separen amb la població menor d'edat | Ibestat |
| Codi d'illa de les partides del Govern | Sí: entre el 18 i el 29 % de la despesa de l'Administració general | 2014–2023 | 2024 i 2025: la CAIB no el publica (tot és «00»). S'aplica l'estructura del 2023 per programa i subconcepte, com a molt fins a l'import que tenia la cel·la aquell any; l'excés, amb l'indicador del programa | CAIB |
| Liquidacions de les entitats locals | Sí, per entitat | 2014–2024 | Només les fan servir la balança amb l'Estat (per repartir el que l'Estat transfereix als consells i ajuntaments) i la comprovació de les transferències del Govern. Les entitats que no envien la liquidació d'un any s'imputen amb la de l'any més proper | Ministeri d'Hisenda, CONPREL |
| IRPF per municipi (quota, renda, rendes del capital i d'activitats) | Sí | 2013–2024 | 2025: el del 2024 | AEAT |
| Renda neta, salaris, pensions, atur, població per edats | Sí | 2015–2024 | 2014: el del 2015; 2025: el del 2024 | INE, Atles de distribució de renda de les llars |
| Població resident | Sí | 2012–2026 | — (mitjana de l'1 de gener de l'any i del següent) | INE, padró municipal |
| Població present (IPH) | Sí | 1997–2025 | Eivissa i Formentera, separades només des del 2016: abans, la proporció del 2016 | Ibestat |
| Despesa turística, sense el transport fora del paquet | Mallorca, Menorca i Pitiüses | 2016–2025 | 2014 i 2015: la del 2016 escalada amb la presència de turistes (IPH menys padró). Les Pitiüses se separen amb la presència de turistes de cada illa | Ibestat (EGATUR, per partida de despesa) |
| Consum de les llars residents (per al pes dels turistes en l'IVA) | No (Balears) | 2021–2022 | Altres anys: el de l'any més proper escalat amb la renda neta de les llars | IEF, indicadors de les balances |
| Dades de base de les balances amb l'Estat | No (Balears) | 2021–2022 | Altres anys: no es calcula la balança amb l'Estat | IEF |
| Inversió de l'Autoritat Portuària de Balears | Sí, per port | 2021–2022 (plans d'empresa 2023 i 2024, inversió real) | — (només el fa servir la balança amb l'Estat) | Autoritat Portuària de Balears |
| Consum final d'electricitat | Sí | 2021–2022 (descarregats; el Govern en publica des del 2004) | — (només el fa servir la balança amb l'Estat) | Govern, Direcció General d'Energia (dades de REE i de les distribuïdores) |
| Recaptació de l'ATIB (ITP, successions, ITS, cànon) | **No** | — | Indicadors (renda, rendes del capital, població) | — |
| Personal docent i resta de despesa corrent sense codi | **No** | — | Indicadors (alumnat de cada illa, població de menys de 18 anys, població, atur…) | — |
| Activitat de Son Espases per illa de residència | **No** | — | Supòsit: 6 % per a residents d'altres illes | — |
| Bonificació de residents al transport, per illa | **No** | — | Població | — |

En total, la part de la despesa del Govern que s'assigna amb una dada directa d'illa (codi d'illa de partides que no són serveis centrals i gerències de l'IB-Salut) és d'entre el 35 i el 44 % segons l'any (taula `qualitat`, mesura `despesa_amb_dada_illa`). De l'ingrés del Govern, només l'IRPF té una dada directa (la quota per municipi).

### 9.3 Com es tracten els serveis centrals

Els serveis centrals (conselleries, Son Espases, la UIB, el 061, la direcció de l'IB-Salut) són a Palma, però serveixen tothom. Els dos enfocaments ho resolen de manera diferent, i el resultat de Mallorca canvia de signe segons quin s'usi:

- **Càrrega-benefici (CB):** la despesa s'imputa a qui se'n beneficia. L'administració general, la UIB i els serveis centrals de l'IB-Salut, per població, encara que la partida porti el codi de Palma o de Mallorca. Son Espases és hospital de referència de totes les illes: se suposa que un **6 %** de la seva activitat atén residents de Menorca, Eivissa i Formentera (proves amb el 0, el 3 i el 10 %, taula `sensibilitat`). Els impostos que paguen els turistes, per població: no són una càrrega de cap illa.
- **Flux monetari (FM):** la despesa s'imputa on es fa (els serveis centrals, a Mallorca) i els impostos, on es paguen (la part dels turistes, segons la despesa turística de cada illa).

**Hi ha una estratègia «justa»?** No n'hi ha una de neutral: cada enfocament respon una pregunta diferent. El CB diu qui paga i qui se'n beneficia; el FM, on entren i on surten els doblers. El més honest és presentar-los tots dos, com fa aquesta web amb les balances amb l'Estat, i mostrar quant pesen les hipòtesis. Per jutjar si un saldo és «just» cal comparar-lo, a més, amb un indicador de necessitat: per exemple, els usuaris potencials de la Llei 3/2014 o el cost de la doble insularitat. Un saldo positiu per a Formentera no és un privilegi si correspon al cost fix de tenir un hospital i un institut per a 12.000 habitants.

### 9.4 A. El Govern de les Illes Balears amb cada illa

Liquidació del sector públic administratiu consolidat (Administració general, ATIB i IB-Salut): drets i obligacions reconeguts, capítols 1 a 7. Els ingressos i les despeses de la balança sumen exactament aquests capítols cada any (§9.7): no en queda cap partida fora. No hi entren, per disseny, les operacions financeres (capítols 8 i 9: préstecs i aportacions de capital a empreses públiques, entre 16 i 109 M€ l'any, i deute) ni els ingressos i les despeses propis de les empreses públiques, les fundacions, els consorcis i la UIB (bitllets del tren, taxes dels ports…); sí que hi entra tot el que el Govern els transfereix. Les transferències que el Govern rep dels consells i ajuntaments (articles 46 i 76, menys d'1 M€ la majoria d'anys i 23 M€ el 2025) es reparteixen per població. El superàvit o el dèficit es neutralitza per població, de manera que la suma de les quatre illes és zero. Saldo = despesa que rep l'illa − ingressos que hi paga (positiu: l'illa rep més del que aporta).

Saldo neutralitzat, euros per habitant, **càrrega-benefici**:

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


**Flux monetari** (Eivissa i Formentera, juntes: vegeu més avall):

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


Lectura:

- **En CB, els saldos són petits i estables per a Mallorca i Menorca.** El Govern gasta per habitant de manera semblant a totes les illes, i els ingressos segueixen la renda. Mallorca hi aporta un poc més del que rep (entre −125 i −34 €/hab) i Menorca en rep més (entre +418 i +708 €/hab): hi paga menys IRPF per habitant (998 € el 2023, contra 1.245 a Mallorca) i en rep més despesa sanitària i més transferències al consell.
- **Formentera és la que més en rep per habitant** (entre +795 i +1.422 €/hab): els costos fixos (hospital, institut, consell) es reparteixen entre molt pocs habitants.
- **Eivissa passa de rebre a aportar.** Fins al 2020 el saldo és sovint positiu, sobretot els anys d'inversions grosses amb codi d'illa: 30 M€ d'infraestructures el 2014, 88 M€ d'ordenació del territori el 2018 i 55 M€ de carreteres el 2020. Des del 2021 hi aporta sempre més del que rep: hi paga tant d'IRPF per habitant com Mallorca i més impostos sobre el capital (successions i patrimoni), i en rep menys despesa sanitària i educativa per habitant.
- **En FM, Mallorca hi surt amb saldo positiu** perquè hi són els serveis centrals, i **les Pitiüses, amb un saldo negatiu gran**, perquè hi pesa més la despesa dels turistes (IVA, impostos especials, ITS, ITP de no residents).
- **El 2020** (covid) els turistes hi pesen molt menys, i el saldo negatiu de les Pitiüses en FM es redueix molt.
- **Eivissa i Formentera.** En FM es presenten juntes. El que més hi pesa és l'IVA i els altres impostos dels turistes, i la despesa turística només es publica per a les Pitiüses juntes (EGATUR, Ibestat). Separar-la amb la població present per sobre de la resident era un supòsit que movia molt Formentera: els dos saldos anaven junts gairebé tots els anys (correlació de 0,96 sense el 2021, en euros de 2025), però el 2021 a Formentera li tocava el 17 % dels turistes de les Pitiüses, i no el 12 % habitual, i el seu saldo queia molt més (−1.068 €/hab, contra −636 a Eivissa, en euros corrents). En CB els impostos dels turistes es reparteixen per població, i les dues illes se separen. Fins al 2020 els saldos semblen anar junts (0,57), però per causes diferents que coincideixen: a Eivissa, els anys d'inversions grosses (2014, 2018 i 2020); a Formentera, el finançament del Consell; a les dues, la caiguda de l'IRPF del 2020. Des del 2021 van en direcció contrària (−0,75): Eivissa ja no té inversions tan grosses i, recuperada la renda, hi paga tant d'IRPF per habitant com la mitjana o més; Formentera rep més finançament per al Consell (de +460 €/hab el 2020 a entre +650 i +880 des del 2022) i més despesa sanitària. Amb tan pocs anys, aquestes correlacions són només indicatives.

**Per què difereixen les illes.** Amb la neutralització, una partida que es reparteix per població no canvia el saldo de cap illa: només compten les partides en què una illa paga o rep, per habitant, més o menys que la mitjana. Contribució de cada partida a la diferència de cada illa amb la mitjana de les Balears, euros de 2025 per habitant, mitjana 2014–2025 (positiu: hi suma). Només les partides que passen de 5 €:

*Càrrega-benefici*

| Partida | Mallorca | Menorca | Eivissa | Formentera |
|---|---:|---:|---:|---:|
| Transferències als consells i ajuntaments | −42 | +305 | +13 | +620 |
| Sanitat (IB-Salut) | +1 | +78 | −104 | +592 |
| Educació | +6 | +30 | −38 | −193 |
| Transport, aigua, medi ambient i territori | −15 | −108 | +166 | −94 |
| IRPF (menys IRPF pagat: positiu) | −40 | +260 | +54 | +273 |
| ITP i AJD | −11 | +54 | +23 | +111 |
| Successions, patrimoni i dipòsits | +5 | +39 | −51 | −54 |
| Cànon de sanejament | +2 | −6 | −8 | −29 |
| IVA i impostos especials | +4 | −6 | −22 | +3 |
| **Saldo** | **−91** | **+658** | **+36** | **+1.225** |

- **El finançament dels consells** és la primera causa. La Llei 3/2014 i els convenis donen més per habitant a les illes petites: un consell, amb les seves competències (carreteres, serveis socials, patrimoni, residus), té costos fixos que es reparteixen entre poca gent. A Formentera, a més, el Consell fa també d'ajuntament.
- **La sanitat** és la segona a Formentera (+592): té hospital propi per a 12.000 habitants, i a més li toca la seva part de l'àrea de salut d'Eivissa i Formentera. Menorca en rep una mica més que la mitjana (+78). Eivissa, menys (−104): la seva àrea de salut gasta menys per habitant que la resta.
- **L'IRPF** és la tercera: el 2023, la quota declarada per habitant era de 3.002 € a Mallorca i a Eivissa, 2.695 a Formentera i 2.407 a Menorca (AEAT). L'impost és progressiu, i on hi ha menys rendes altes se'n paga menys. Es nota també a les transmissions (ITP), que segueixen la renda.
- **Eivissa** s'acosta a zero perquè té inversions grosses amb codi d'illa (depuració d'aigües, carreteres, ordenació del territori: +166 €/hab de mitjana) però rep menys despesa sanitària i educativa per habitant i paga més impostos sobre el capital.
- **En flux monetari** entren en joc els turistes: l'IVA, els impostos especials, l'ITS i l'ITP de no residents compten a l'illa on es paguen. A Eivissa i Formentera, juntes, l'IVA i els especials resten 260 €/hab (euros de 2025), l'educació 187 i la sanitat 171 (amb els serveis centrals a Mallorca, hi pesen menys que en CB). I els serveis centrals de Palma sumen a Mallorca (+34 €/hab de serveis generals, +45 d'educació, +35 de sanitat).

### 9.4 bis Revisió de la metodologia (desembre de 2026)

Es va revisar si la balança amb el Govern deixa fora cap ingrés o despesa rellevant i si els criteris de repartiment són els millors amb les dades públiques. **No en queda res fora**: ingressos i despeses sumen exactament els capítols 1 a 7 consolidats cada any (§9.7). Es canviaren quatre criteris i la presentació del flux monetari:

1. **Educació, per alumnat.** L'educació pública (programa 422A, de 440 a 850 M€ l'any entre el 2014 i el 2025) i la concertada (422B, de 140 a 230 M€) no tenen codi d'illa i es repartien per població de menys de 18 anys. Ara es reparteixen segons l'alumnat de règim general dels centres públics i dels concertats de cada illa (Ibestat, des del curs 2020-2021; els anys anteriors, amb l'estructura d'aquell curs; Eivissa i Formentera se separen per població menor d'edat). També els serveis complementaris (423B, 421K i 421L: menjadors, transport escolar, innovació), segons l'alumnat públic. La concertada és molt més de Mallorca (89 % de l'alumnat) que la població menor (79 %), i la pública, una mica menys (75 %). Efecte d'aquest canvi i del següent junts, en càrrega-benefici: Menorca, entre +11 i +73 €/hab segons l'any; Eivissa, entre −48 i +32; Formentera, entre −8 i +29 (llevat del 2023, vegeu el punt 2); Mallorca, entre −11 i +1.
2. **IB-Salut, per partides.** Abans es feia servir la liquidació per centre gestor (tots els capítols, escalada a la despesa no financera). Ara es fa servir la relació de partides de l'IB-Salut (capítols 1 a 7, que sumen exactament la seva despesa no financera), i les partides dels serveis centrals amb codi d'illa (inversions en centres concrets: entre 10 i 65 M€ l'any) van a l'illa. El 2024 i el 2025 no es publica el codi d'illa i, com que són inversions d'un any, no s'imputa l'estructura d'un altre any. La resta dels serveis centrals (receptes, concerts, 061...) continua per població. Efecte: petit, llevat del 2023 (+186 €/hab a Formentera per una obra de 2,6 M€ a l'illa).
3. **Turistes, sense el transport.** La despesa turística de l'EGATUR inclou el transport fora del paquet (sobretot els vols per arribar-hi, un 20 % del total), que no és consum fet a les illes. Ara s'exclou, amb les dades de l'Ibestat per illa i partida de despesa, tant per calcular la part de l'IVA i dels especials que paguen els turistes (uns 5 punts menys: ara, entre un 40 i un 48 % els anys normals) com per repartir-la entre illes. Efecte gran només en flux monetari: Formentera passa de −561 a −334 €/hab de mitjana; Eivissa, de −672 a −577.
4. **Codi d'illa del 2024 i el 2025, amb límit.** Aquests dos anys la CAIB publica les partides sense codi d'illa, i se'ls aplica el repartiment per illa del 2023 de cada programa i subconcepte. Si una cel·la havia crescut molt, tot el creixement anava a l'illa del 2023: la de família (313G, subconcepte 46101) era de 0,04 M€ el 2023, tota per al Consell de Formentera, i el 2025 és de 4,7 M€ en projectes nous per a diversos consells; amb residus (571A) i transport (521B) passava una cosa semblant. Ara el repartiment del 2023 s'aplica com a molt a l'import que tenia la cel·la aquell any, i l'excés va per l'indicador del programa. Efecte, en càrrega-benefici: Formentera passa de +1.842 a +1.241 €/hab el 2025 i de +1.223 a +1.137 el 2024 (mitjana 2014–2025: de +1.107 a +1.050); la resta d'illes canvia menys de 25 €/hab. En flux monetari, Formentera passa de +28 a −573 el 2025.
5. **Eivissa i Formentera, juntes en flux monetari.** La despesa dels turistes només es publica per a les Pitiüses juntes, i en FM és el que més hi pesa (IVA, impostos especials, ITS i ITP de no residents). Abans se separava entre les dues illes amb la població present per sobre de la resident, un supòsit que el 2021 donava a Formentera el 17 % dels turistes de les Pitiüses, i no el 12 % habitual. Ara, en FM, es presenten juntes (saldo mitjà de −566 €/hab, en euros corrents). En CB els impostos dels turistes es reparteixen per població i les dues illes se separen. Els repartiments interns no canvien: la suma d'Eivissa i Formentera és la mateixa que abans.

Es varen considerar i descartar altres canvis:

- **GSAIB** (Hospital General, Joan March i Psiquiàtric, tots a Mallorca): les transferències de l'IB-Salut només s'identifiquen des del 2020, i abans es pagaven per altres vies que no es poden separar. Per no crear un salt a la sèrie, continua per població amb la resta dels serveis centrals.
- **Receptes** (uns 280 M€): per població. La despesa farmacèutica depèn de l'edat, però no hi ha dades de receptes per illa.
- **Projectes de l'impost de turisme sostenible**: la Comissió els aprova per illa, però no hi ha cap sèrie publicada en format reutilitzable; per població.
- **ITP per compravendes.** L'ITP (un 14 % dels ingressos) es reparteix per la renda bruta. L'indicador bo seria el valor de les compravendes de cada illa, però no n'hi ha cap sèrie pública homogènia: l'Ibestat publica el nombre de compravendes d'habitatges per illa (a partir de l'INE, des del 2007), però sense el valor i amb Eivissa i Formentera juntes, i les taules del Ministeri d'Habitatge per municipi no s'han pogut descarregar (el servidor no hi responia). El nombre sol no serveix: Menorca té un 12 % de les compravendes de les Balears però un 7 % de la renda, probablement perquè els habitatges hi valen menys i hi compra més gent de fora; repartir l'ITP per nombre de compravendes li atribuiria molt més impost del que paga.
- **Impostos dels turistes en càrrega-benefici**: per població, com a les balances amb l'Estat (no són una càrrega de cap resident). Una alternativa defensable seria atribuir-los a l'illa on es paguen, perquè hi sostenen l'economia; és el que fa el flux monetari.

### 9.5 Els consells i els ajuntaments

A la balança amb el Govern, els consells insulars i els ajuntaments **només compten pels doblers que reben del Govern** (articles 46 i 76 de la liquidació del Govern: el finançament dels consells, els convenis, les subvencions), que són despesa del Govern a l'illa de l'entitat que els rep. Els seus tributs i la seva despesa pròpia no hi entren, ni el que reben directament de l'Estat.

El que el càlcul reparteix a cada illa s'assembla al que els consells i els ajuntaments declaren haver rebut del Govern a Hisenda (CONPREL): la part de cada illa no en difereix més de 2,3 punts cap any (§9.7).

Fins al desembre de 2026 la web publicava també una balança del **Govern, els consells i els ajuntaments junts**, consolidant les transferències entre administracions. Es va llevar perquè no respon la pregunta de la relació de cada illa amb el Govern:

- Els tributs i la despesa pròpia dels consells i dels ajuntaments (l'IBI, per exemple) es paguen i es gasten a la mateixa illa: gairebé no mouen doblers entre illes.
- El que sí que la canviava eren les transferències que els consells i els ajuntaments reben directament de l'Estat (la participació en els tributs de l'Estat), repartides com a ingrés per població. Això és redistribució de l'Estat, no del Govern. Per exemple, Formentera hi sortia uns 270 €/hab l'any més beneficiada que a la balança del Govern (mitjana 2014–2024, càrrega-benefici: +1.291 contra +1.020), sobretot per aquests doblers.
- Depenia de les liquidacions de les entitats locals, i el Consell de Formentera no va enviar la de set dels onze anys: s'havia d'imputar.

Aquestes transferències de l'Estat als consells i ajuntaments sí que es compten a la balança amb l'Estat (§9.6).

### 9.6 B. L'Administració central amb cada illa

Es reparteix entre les illes, partida per partida, el saldo de les Balears que calcula aquesta web per al 2021 i el 2022 (càrrega-benefici, `scripts/ief_2021_2022.py`): **−397 M€ el 2021 i −2.054 M€ el 2022**, neutralitzat. Les partides de despesa sense cap dada publicada de l'illa on s'executen no es reparteixen (vegeu més avall): la suma de les quatre illes més aquestes partides dóna exactament la xifra de les Balears. La neutralització és la mateixa que a l'article (el dèficit de l'Administració central es reparteix per població) i, dins les Balears, per població de cada illa.

| Any | Mallorca | Menorca | Eivissa | Formentera | Suma de les illes (M€) | No repartit (M€) | Balears (M€) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021 | −1.029 | −225 | −1.665 | −1.005 | −1.238 | +841 | −397 |
| 2022 | −2.369 | −1.147 | −2.995 | −1.954 | −2.761 | +707 | −2.054 |

Euros per habitant, saldo neutralitzat. Les tres darreres columnes, en M€: la suma de les illes, la despesa que no es reparteix per illa i el saldo de les Balears.

Criteris:

- **Ingressos.** IRPF: quota per municipi. IVA i especials: renda neta (consum dels residents, com a l'article). ITP: renda bruta. Successions, patrimoni i dipòsits: rendes del capital. Cotitzacions socials: salaris (ADRH); les dels autònoms, rendes d'activitats (AEAT). Societats: un terç consum, un terç rendes del capital i d'activitats, un terç salaris. Resta: població.
- **Despeses.** Pensions de jubilació, viduïtat i invalidesa: pensions per municipi (ADRH). Atur: prestacions d'atur per municipi (ADRH). Complements a mínims de les pensions, ingrés mínim vital, protecció familiar i altres prestacions de la Seguretat Social: ingressos per «altres prestacions» per municipi (ADRH). Incapacitat temporal i maternitat: salaris. Classes passives: població de 65 anys o més. Compensació del sobrecost elèctric dels sistemes no peninsulars (programa 425A): consum final d'electricitat de cada illa (Govern, estadístiques energètiques), amb el mateix sobrecost per MWh a totes les illes. Finançament autonòmic: com es reparteix la despesa del Govern entre illes (balança A, CB). Finançament local: transferències de l'Estat a cada consell i ajuntament (CONPREL). Inversió de Puertos del Estado i l'Autoritat Portuària de Balears: la que l'Autoritat Portuària localitza a cada port (Palma i Alcúdia, Mallorca; Maó, Menorca; Eivissa; la Savina, Formentera), segons la inversió real de cada any dels seus plans d'empresa; la inversió genèrica, sense port, en la mateixa proporció (vegeu més avall). Interessos del deute: com la resta de la despesa. Resta (béns públics, transport, bonificació de residents...): població.
- **No es reparteix per illa** (despesa de l'Estat a les Balears de la qual no es publica a quina illa s'executa): fons europeus (668 M€ el 2021 i 543 M€ el 2022), inversió d'ENAIRE, que consolida Aena (158 i 138 M€), i carreteres (programes 453B i 453C, 15 i 27 M€). En total, 841 M€ el 2021 i 707 M€ el 2022 (711 i 601 € per habitant de les Balears). Abans es repartien per població. Es varen cercar dades per illa de cada partida:
  - *Fons europeus.* El Govern i el Ministeri d'Hisenda publiquen els fons del Pla de Recuperació per comunitat, no per illa. L'única xifra per illa que s'ha trobat és una de premsa, acumulada fins al 2025 i només dels fons de recuperació que gestiona el Govern: no és el mateix període ni el mateix perímetre.
  - *ENAIRE i Aena.* Aena publica la inversió prevista de cada aeroport als documents de regulació aeroportuària (DORA), no la inversió executada cada any. A més, la xifra de l'IEF inclou ENAIRE (navegació aèria), que no es pot localitzar per aeroport.
  - *Carreteres.* No s'ha trobat el repartiment per illa de la despesa del conveni de carreteres de l'Estat amb la CAIB el 2021 i el 2022.
  - *Ports.* L'Autoritat Portuària de Balears publica als plans d'empresa la inversió real de cada any per port. Se'n fa servir la del 2021 (pla d'empresa 2023) i la del 2022 (pla d'empresa 2024), que quadren amb les addicions per inversió dels comptes anuals (19,6 i 20,8 M€). La part localitzada en un port (60 % el 2021 i 54 % el 2022) es reparteix a l'illa del port; la resta (inversions genèriques i menors, expropiacions i immobilitzat intangible) es reparteix en la mateixa proporció que la localitzada. Les dades són a `data/raw/illes/ports/apb_inversio_ports.csv`.

  Les illes, per tant, no sumen el saldo de les Balears: totes surten més negatives del que serien si es repartís aquesta despesa. Si es repartís per població, com abans, cada illa tindria 711 € (2021) i 601 € (2022) per habitant més de saldo; si es repartís d'una altra manera, l'ordre entre les illes podria canviar.

Lectura: **el 2021 i el 2022, totes les illes tenen saldo negatiu amb l'Estat**, sense comptar la despesa no repartida. Eivissa és la que hi aporta més per habitant, sobretot perquè té menys pensionistes (el 2022 rep 1.696 € per habitant en pensions, contra 2.440 a Mallorca) i hi paga més impostos sobre les rendes d'activitats, del capital i de societats. Menorca és la que menys, perquè hi paga menys IRPF (2.221 € per habitant, contra 2.816 a Mallorca) i rep més pensions. La diferència entre el 2021 i el 2022 ve de la de les Balears: el 2021 el dèficit de l'Estat era molt alt (covid) i, un cop neutralitzat, el saldo de les Balears és petit (−397 M€). Aquell any, Menorca, que paga menys IRPF i rep més pensions i més despesa del Govern per habitant, és prop de l'equilibri (−225 €/hab).

Revisió de desembre de 2026: es revisaren totes les partides de l'Estat a les Balears (417 el 2021 i 517 el 2022). Es va corregir un error: el 2021 el full de tributs cedits de l'IEF té un altre nom («Tributos ced. o comp.») i l'IRPF, l'ITP, successions i patrimoni (uns 3.400 M€) es repartien per població; ara, com el 2022, per la quota d'IRPF, la renda i les rendes del capital. Si un full de l'IEF no és conegut, el càlcul s'atura. Es reparteixen per població el 3,9 % (2021) i el 6,0 % (2022) dels ingressos i el 12 i el 14 % de les despeses repartides, sobretot béns públics (defensa, justícia, seguretat, serveis generals), la bonificació del transport de residents i la resta d'inversions de l'Estat. Després, els fons europeus, ENAIRE i Aena i les carreteres es deixaren de repartir, i la inversió dels ports es reparteix per port (vegeu més amunt).

### 9.7 Comprovacions

`scripts/validate.py` comprova, per a cada any:

- que els saldos neutralitzats de les quatre illes sumen zero (balança `govern`);
- que ingressos menys despeses del Govern és l'estalvi no financer consolidat del fitxer de magnituds de la CAIB, un fitxer independent dels que s'usen per calcular;
- que els ingressos i les despeses del Govern de la balança són, per separat, els capítols 1 a 7 de la liquidació consolidada;
- que el detall per concepte suma els totals de cada illa, i que el CB i el FM reparteixen els mateixos totals;
- que la part de cada illa de les transferències del Govern als consells i ajuntaments difereix menys de 3 punts de la que aquests declaren haver rebut (CONPREL);
- que la població és el padró de cada illa;
- que la suma de les illes de la balança amb l'Estat, més la despesa no repartida per illa, és el saldo de les Balears de l'estimació d'aquesta web;
- que la inversió de l'Autoritat Portuària per port suma les addicions per inversió dels seus comptes anuals;
- que el deflactor de la web val 1 el 2025 i és el mateix de l'article canviat de base (`deflactor_2022.csv`);
- que les partides de l'IB-Salut (capítols 1 a 7) sumen la seva despesa no financera de la liquidació consolidada;
- que l'alumnat per illa de l'Ibestat suma el de les Balears.

Altres comprovacions fetes a mà:

- Les transferències del Govern a les entitats locals (articles 46 i 76 del Govern) quadren amb les que les entitats declaren haver rebut de la comunitat autònoma (articles 45 i 75): per exemple, 536 i 537 M€ el 2019. Les diferències d'altres anys (fins a 63 M€, el 2022) són de calendari i de perímetre: una part de les transferències del Govern va a empreses municipals, com l'EMT de Palma, que no són a CONPREL.
- Els codis d'illa de la CAIB: 10 i 11 (Mallorca; l'11 és Palma, on hi ha, per exemple, la Llei de capitalitat), 20 (Menorca), 30 i 31 (Eivissa; el 31 és Vila), 40 (Formentera), 00 (sense illa).
- L'impost de turisme sostenible no surt a la liquidació consolidada del 2016, l'any que va començar (juliol): la primera recaptació hi és el 2017.

### 9.8 Limitacions

1. **Indicadors, no dades.** Només l'IRPF, les transferències i inversions amb codi d'illa i les gerències de l'IB-Salut tenen una dada d'illa. L'educació es reparteix per alumne de cada illa, sense saber si una plaça costa més a les illes petites. La resta s'imputa amb indicadors (renda, població, edat), i això tendeix a aplanar les diferències: si una partida es reparteix per població, totes les illes en reben el mateix per habitant.
2. **Entre el 74 i el 82 % de la despesa de l'Administració general no té codi d'illa** (el 100 % el 2024 i el 2025, que s'imputen amb l'estructura del 2023 fins a l'import que tenia cada partida aquell any). El personal docent, per exemple, es reparteix per alumne dels centres públics de cada illa: no recull que a les illes petites hi hagi més docents per alumne.
3. **Impostos de l'ATIB per proxy.** No hi ha recaptació per illa de l'ITP, successions, l'ITS ni el cànon. L'ITP de no residents (25 %) i la part turística de l'IVA són supòsits.
4. **Son Espases i els trasllats.** La proporció de l'activitat de Son Espases per als residents d'altres illes (6 %) és un supòsit. Amb el CMBD per illa de residència es podria substituir per una dada.
5. **Les Pitiüses.** La despesa turística i l'àrea de salut són d'Eivissa i Formentera juntes. L'àrea de salut se separa amb la població; la despesa turística no cal separar-la en CB (s'hi reparteix per població), i en FM les dues illes es presenten juntes. Formentera té tan poca població que qualsevol error d'imputació hi pesa molt per habitant.
6. **Inversions puntuals.** Una inversió grossa amb codi d'illa fa pujar el saldo d'aquell any (Eivissa, 2014, 2018 i 2020). És correcte com a flux d'un any, però per comparar illes és millor mirar la mitjana de diversos anys.
7. **Balança amb l'Estat: només 2021 i 2022, només càrrega-benefici, i hereta totes les hipòtesis de l'estimació de les Balears.** L'IEF no ha publicat dades de base d'altres anys. Els fons europeus, la inversió d'ENAIRE i Aena i les carreteres (707 M€ el 2022) no es reparteixen per illa, perquè no se'n publica la despesa executada a cada illa (§9.6); per això les illes no sumen el saldo de les Balears. Altres partides de l'Estat que no són uniformes es reparteixen per població, perquè tampoc no hi ha dades per illa: la bonificació del transport aeri (219 M€ el 2022) i marítim (57 M€) de residents i la resta d'inversions de l'Estat. Ni el Ministeri de Transports ni el Govern publiquen la bonificació per illa. Això probablement subestima la despesa de l'Estat a les illes petites, sobretot a Formentera.
8. **No es poden sumar la balança amb l'Estat i la del Govern** (§9.1).

Per passar d'aquesta estimació a una xifra sòlida, les dades més importants a demanar són, per aquest ordre: la recaptació de l'ATIB per illa, la despesa de personal docent per illa, l'activitat de Son Espases per illa de residència i la bonificació de residents per illa (§7).

## 10. Fonts

- Consell Econòmic i Social de les Illes Balears (2006). *Dictamen 4/2006 sobre l'Avantprojecte de llei municipal i de règim local de les Illes Balears*, nota 5. https://www.caib.es/sites/ces/f/406
- Melián González, A. i Dorta Velázquez, J. A. (2018). *Comentarios sobre el «Dictamen de la Comisión del Pleno Especial sobre posibles desequilibrios perjudiciales para Gran Canaria» en el marco de un análisis territorial de los flujos financieros de la Comunidad Autónoma de Canarias*. Conveni entre la Conselleria d'Hisenda del Govern de Canàries i la ULPGC. https://catedraref.ulpgc.es/wp-content/uploads/2024/03/20180723-territorializacion-CAC.pdf
- Barberán, R. i Espuelas, M. L. (2005). *Incidencia territorial de los ingresos y gastos públicos de la Comunidad Autónoma de Aragón*. FUNDEAR, DT 24/2005. https://www.aragon.es/documents/20127/674325/Documento_trabajo_24.pdf/72b1d076-cde0-8705-ebdd-74336cfcc217
- Hierro, L. A. et al. (2009). La incidencia territorial del presupuesto de la Junta de Andalucía. Un ejercicio de balanza fiscal provincial. *Revista de Estudios Regionales*, 84, 19–52.
- Llei 3/2014, de 17 de juny, del sistema de finançament definitiu dels consells insulars (text consolidat). https://www.boe.es/buscar/pdf/2014/BOE-A-2014-7535-consolidado.pdf
- AEAT. *Estadística de los declarantes del IRPF por municipios*. https://sede.agenciatributaria.gob.es/AEAT/Contenidos_Comunes/La_Agencia_Tributaria/Estadisticas/Publicaciones/sites/irpfmunicipios/2022/doc-printf42539b366c23a4b25e9e12da806d70bd2136953a.html
- Ibestat. Indicador de pressió humana per illes i dia. https://datos.gob.es/ca/catalogo/a04027063-indicador-de-presion-humana-iph-illes-balears-islas-y-dia
- Ibestat. Alumnat matriculat en ensenyaments no universitaris de règim general segons tipus d'ensenyament, titularitat del centre i sexe, per illa (R00031A_000003). https://ibestat.es/edatos/apis/statistical-resources/v1.0/datasets/IBESTAT/R00031A_000003/~latest.json
- Ibestat. Despesa total dels turistes per lloc de residència i partida de despesa, per illa (EGATUR, 000059A_000008). https://ibestat.es/edatos/apis/statistical-resources/v1.0/datasets/IBESTAT/000059A_000008/~latest.json
- Govern de les Illes Balears. Indicadors de demanda turística per illes (FRONTUR/EGATUR). https://www.caib.es/sites/estadistiquesdelturisme/ca/per_illes-27994/
- Ordre 21/2025, de 17 de juliol, per la qual es dicten les normes per elaborar els pressuposts generals de la CAIB per al 2026 (annex d'inversions per illes).
- Hosteltur. Repartiment per illes dels fons de l'ITS 2024–2025. https://www.hosteltur.com/166618_el-impuesto-turistico-balear-financiara-79-proyectos-de-sostenibilidad.html
- La Voz de Ibiza. «El Govern oculta la recaudación de la 'ecotasa' por islas». https://lavozdeibiza.com/actualidad/el-govern-oculta-la-recaudacion-de-la-ecotasa-por-islas-para-evitar-criticas-por-agravios/
- Autoritat Portuària de Balears. *Memoria del Plan de Empresa 2023* i *2024* (plans d'inversions, inversió real del 2021 i del 2022). https://www.portsdebalears.com/sites/default/files/MEMORIA%20PLAN%20DE%20EMPRESA%202023%20AP%20BALEARES%20firmado%20Ap%20PdE.pdf i https://portsdebalears.com/sites/default/files/Memoria%20Plan%20de%20Empresa%202024%20AP%20BALEARES_FINAL%20Para%20firma_firmado%20Presidente%20APB_signed.pdf
- Autoritat Portuària de Balears. *Cuentas anuales 2022*. https://www.portsdebalears.com/sites/default/files/cuentas_anuales_apb_2022.pdf
- Periódico de Ibiza (2021). «Inversión en Ibiza: la isla recibirá menos que Menorca». https://www.periodicodeibiza.es/pitiusas/ibiza/2021/11/15/1318857/inversion-ibiza-isla-recibira-menos-menorca.html
