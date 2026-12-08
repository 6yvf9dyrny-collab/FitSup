# Database esercizi e tassonomia muscolare di FitSup: quando il dettaglio regge e quando no

**Sintesi.** L'app può usare una tassonomia granulare, ma non può dichiarare a quale capo o fascio va il lavoro di ogni esercizio. Sono due livelli distinti. La tassonomia è anatomia: il gran pettorale ha tre parti, il deltoide tre, il tricipite tre capi, e tutto questo è documentato su cadavere e nei testi [[anatomical-variations-of-the-pectoralis-major-muscle-notes-on-their-impact-on-pe]] [[deltoid-muscle-wikipedia]] [[triceps-wikipedia]]. Dire quale porzione «lavora di più» in un esercizio è invece un'affermazione empirica, e regge solo in poche condizioni precise. Dalle prove raccolte ne escono quattro che hanno dati di crescita muscolare misurata con risonanza o ecografia, e la loro ragione meccanica è sempre la stessa: la posizione dell'articolazione allunga o accorcia un muscolo che attraversa due articolazioni (biarticolare), oppure cambia la direzione della spinta rispetto alle fibre:

1. **Petto inclinato → fascio clavicolare**, con inclinazione intorno a 30-45° [[fdnb1158]] [[non-uniform-excitation-of-pectoralis-major-induced-by-changes-in-bench-press-inc]];
2. **Tricipite con braccio sopra la testa → capo lungo** [[full-article-triceps-brachii-hypertrophy-is-substantially-greater-after-elbow-ex]];
3. **Leg extension → retto femorale; squat → vasti** [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-abs]] [[exercise-selection-differentially-influences-lower-body-regional-muscle-developm]];
4. **Calf in piedi (ginocchio esteso) → gastrocnemio** [[frontiers-triceps-surae-muscle-hypertrophy-is-greater-after-standing-versus-seat]].

Fuori da queste condizioni, e da poche regole EMG solide (per esempio l'alzata laterale che va al deltoide laterale), il campo `sotto_muscolo` va lasciato vuoto (`null`). La proposta già costruita, `tools/tassonomia-muscoli.json`, segue questa logica: 17 gruppi, 250 esercizi, 27 cambi rispetto alle etichette attuali. Nella distribuzione delle evidenze «forte» è quasi scomparso: forte 8, moderata 114, debole 113, discordante 15. Questa distribuzione è un risultato da mostrare all'utente, non un difetto da nascondere.

---

## 1. Tassonomia muscolare granulare per un'app di palestra

### 1.1 Principio: anatomia granulare, attribuzione prudente

La tassonomia deve essere più fine di quello che le prove permettono di attribuire, per tre ragioni pratiche. L'utente cerca «petto alto» anche se per la panca piana non si può dimostrare quale fascio cresca di più. Gli esercizi con prove forti (inclinata, overhead, leg extension, calf in piedi) hanno bisogno di un'etichetta a cui puntare. E la ricerca futura potrà riempire caselle oggi vuote senza cambiare lo schema. L'anatomia conferma che le suddivisioni esistono davvero. Il gran pettorale è «tipicamente composto da una parte clavicolare, sternocostale e addominale», ma solo il 63,75% dei campioni da cadavere ha la struttura tipica, e la variante più frequente è una porzione clavicolare separata [[anatomical-variations-of-the-pectoralis-major-muscle-notes-on-their-impact-on-pe]]. Il deltoide ha tre parti anatomiche, ma l'EMG suggerisce almeno sette gruppi di fibre coordinati in modo indipendente [[deltoid-muscle-wikipedia]]. Il quadricipite è «notoriamente» di quattro capi, mentre le dissezioni ne contano fino a nove [[muscolo-quadricipite-femorale-wikipedia]]. La conseguenza è che qualunque tassonomia da app è una semplificazione: va scelto il livello in cui la semplificazione è utile all'allenamento, non quello anatomicamente più ricco.

### 1.2 La tassonomia proposta (17 gruppi)

| Gruppo (UI) | Sotto-muscoli (UI) | Note di granularità |
|---|---|---|
| Petto | Petto alto · Petto centrale · Petto basso | 3 parti anatomiche; dal punto di vista funzionale sono 2 (vedi 1.3) |
| Spalle | Deltoide anteriore · laterale · posteriore · Cuffia dei rotatori | La cuffia è un gruppo unico (sovraspinato, infraspinato, piccolo rotondo, sottoscapolare) |
| Dorsali | Gran dorsale · Grande rotondo | L'EMG di superficie non separa in modo affidabile il grande rotondo |
| Trapezio e romboidi | Trapezio alto · medio · basso · Romboidi | I romboidi stanno sotto il trapezio: dati EMG di superficie fragili |
| Dentato | Dentato anteriore | — |
| Bicipiti | Capo lungo · Capo breve · Brachiale | I capi esistono [[biceps-wikipedia]], ma in pratica non vengono mai attribuiti (sez. 4) |
| Tricipiti | Capo lungo · laterale · mediale | Si attribuisce solo il capo lungo, e solo negli esercizi sopra la testa |
| Avambracci | Brachioradiale · Flessori di polso e dita · Estensori di polso e dita | — |
| Addome | Retto dell'addome · Obliqui · Trasverso | Il retto non si divide in alto/basso |
| Lombari | Erettori spinali · Quadrato dei lombi | Erettori = ileocostale, lunghissimo, spinale (+ multifido) [[erector-spinae-muscles-wikipedia]] |
| Glutei | Grande · Medio · Piccolo gluteo | Il piccolo gluteo non è misurabile con EMG di superficie |
| Quadricipiti | Retto femorale · Vasti | I vasti restano un'unica voce (vedi 1.3) |
| Femorali | Bicipite femorale · Semitendinoso · Semimembranoso | — |
| Adduttori | Grande adduttore · Adduttore lungo e breve | Il grande adduttore lavora come estensore d'anca |
| Polpacci | Gastrocnemio · Soleo | Il gastrocnemio non si divide in mediale/laterale |
| Tibiali | Tibiale anteriore | — |
| Flessori dell'anca | Ileopsoas · Tensore della fascia lata | Gruppo necessario per leg raise e knee raise |

### 1.3 Tre scelte di granularità motivate

**Petto basso tenuto ma «declassato».** La voce italiana di riferimento osserva che «dal punto di vista funzionale i fasci da considerare sono soltanto 2, in quanto lo sterno-costale e l'addominale compiono le medesime funzioni» [[muscolo-grande-pettorale-wikipedia]]. Questo spiega perché nessuno studio della raccolta isoli il fascio addominale. «Petto basso» resta nella tassonomia perché l'utente lo cerca, ma ogni esercizio attribuito lì ha evidenza «debole» (Croci cavo alto, Dip alle parallele, Push-up inclinati).

**Vasti non divisi.** Dopo uno squat a parallelo i quattro capi del quadricipite crescono senza differenze tra loro, e in 43 studenti allenati 8 settimane vasto laterale, intermedio e mediale crescono del 10,9-18,6% mentre il retto femorale non cambia [[vastus-lateralis-and-vastus-intermedius-as-predictors-of-quadriceps-femoris-musc]]. L'unico confine che regge è quello tra retto femorale (biarticolare) e vasti (monoarticolari). Dividere i vasti tra loro significherebbe inventare una precisione che non esiste.

**Medio gluteo non diviso in fasci.** Un EMG su 15 soggetti trova il fascio posteriore del medio gluteo più attivo dell'anteriore in tre esercizi in carico [[electromyographic-analysis-of-the-three-subdivisions-of-gluteus-medius-during-we]]. È un dato riabilitativo, a sessione singola, su esercizi (wall press, pelvic drop) che non sono nel database. Non basta per una voce di tassonomia. A mio giudizio questo è il caso tipico in cui la granularità anatomica esiste ma non serve all'app.

**Lettura conclusiva.** La tabella in 17 gruppi è corretta e completa rispetto al prompt. Il suo valore però dipende dalla disciplina con cui si usa il secondo livello.

## 2. Nomi italiani per l'utente e corrispondenze anatomiche

### 2.1 Regole di denominazione

I nomi devono essere riconoscibili in palestra ma non anatomicamente falsi. Propongo quattro regole:

1. **Nome da palestra se coincide con una struttura reale** (Petto alto = fascio clavicolare; Deltoide laterale = parte acromiale).
2. **Mai nomi per regioni che non esistono come unità funzionali**: niente «addome alto/basso», perché il retto dell'addome si attiva in modo simile nelle due zone in tutti e 6 gli esercizi studiati [[efetchfcgi-2]].
3. **Nome anatomico tra parentesi nella scheda di dettaglio**, non nella lista. «Petto alto» in lista, «gran pettorale, fascio clavicolare» nella scheda.
4. **Etichetta di enfasi quando il sotto-muscolo è una preferenza e non un isolamento**: per esempio «Retto femorale (enfasi)» sulla leg extension, perché i vasti crescono comunque [[exercise-selection-differentially-influences-lower-body-regional-muscle-developm]].

### 2.2 Tabella di corrispondenza

| Nome UI | Nome anatomico italiano | Latino / inglese |
|---|---|---|
| Petto alto | Gran pettorale, fascio clavicolare | pars clavicularis / clavicular head |
| Petto centrale | Gran pettorale, fascio sternocostale | pars sternocostalis / sternocostal head |
| Petto basso | Gran pettorale, fascio addominale | pars abdominalis / abdominal part |
| Deltoide anteriore / laterale / posteriore | Deltoide, parte clavicolare / acromiale / spinale | pars clavicularis / acromialis / spinalis |
| Cuffia dei rotatori | Sovraspinato, infraspinato, piccolo rotondo, sottoscapolare | rotator cuff |
| Gran dorsale | Muscolo gran dorsale | latissimus dorsi |
| Trapezio alto / medio / basso | Trapezio, parte discendente / trasversa / ascendente | upper / middle / lower trapezius |
| Romboidi | Romboide maggiore e minore | rhomboids |
| Dentato anteriore | Muscolo dentato anteriore | serratus anterior |
| Bicipite capo lungo / breve | Bicipite brachiale | biceps brachii long / short head |
| Brachiale · Brachioradiale | Muscolo brachiale · brachioradiale | brachialis · brachioradialis |
| Tricipite capo lungo / laterale / mediale | Tricipite brachiale | triceps brachii |
| Retto femorale · Vasti | Quadricipite femorale | rectus femoris · vasti |
| Bicipite femorale · Semitendinoso · Semimembranoso | Ischiocrurali | hamstrings |
| Grande / Medio / Piccolo gluteo | Glutei | gluteus maximus / medius / minimus |
| Grande adduttore · Adduttore lungo e breve | Adduttori dell'anca | adductor magnus · longus/brevis |
| Gastrocnemio · Soleo | Tricipite della sura | gastrocnemius · soleus |
| Retto dell'addome · Obliqui · Trasverso | Muscoli addominali | rectus abdominis · obliques · transversus |
| Erettori spinali · Quadrato dei lombi | Ileocostale, lunghissimo, spinale · quadrato dei lombi | erector spinae · quadratus lumborum |
| Ileopsoas · Tensore della fascia lata | Grande psoas e iliaco · TFL | iliopsoas · TFL |

Per i ruoli dei muscoli conviene usare il lessico di ExRx: *target* (principale), *synergist* (secondario che aiuta il movimento), *stabilizer* («si contrae senza movimento significativo per mantenere una postura»), *dynamic stabilizer* (biarticolare che stabilizza) [[exrxnet-kinesiology-glossary]] [[exrxnet-muscle-directory]]. In italiano: «principale», «secondario», «stabilizzatore». La distinzione tra secondario e stabilizzatore diventa decisiva per lo stacco (sez. 5).

**Lettura conclusiva.** Il rischio maggiore nei nomi non è la traduzione ma la falsa precisione. «Addome basso», «capo esterno del bicipite» e «vasto mediale obliquo» non devono comparire come etichette di esercizio.

## 3. Esercizi di spinta: petto, spalle, tricipiti

### 3.1 Petto: l'inclinazione regge, il resto molto meno

**Condizione che regge.** Con la panca a 30-45° il lavoro si sposta sul fascio clavicolare. Le prove sono di più tipi. Con l'EMG il fascio alto ha il massimo a 30°, mentre medio e basso hanno il massimo a 0° [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]. In 13 uomini l'EMG normalizzato è maggiore nel clavicolare in inclinata e nello sternocostale in piana, e l'aumento acuto della sezione trasversa (gonfiore post-esercizio, misurato con ecografia panoramica) segue lo stesso schema [[non-uniform-excitation-of-pectoralis-major-induced-by-changes-in-bench-press-inc]]. Soprattutto, c'è un RCT di 8 settimane su 47 uomini non allenati: la panca inclinata fa crescere di più lo spessore al 2° spazio intercostale (+0,62 cm rispetto alla piana, p = 0,003) [[fdnb1158]]. È l'unico dato di crescita regionale del petto, ed è positivo solo in 1 sito su 3, con forza finale uguale tra i gruppi.

**Dove non regge:**
- **Atleti d'élite**: in 12 atleti di panca a 6RM non c'è differenza di EMG del pettorale tra piana, inclinata e declinata. Cambiano solo tricipite (-58-63% in inclinata) e bicipite, e il carico in inclinata è più basso del 18-22% [[the-effects-of-bench-press-variations-in-competitive-athletes-on-muscle-activity]].
- **Oltre i 45°**: sale soprattutto il deltoide anteriore. Nelle donne il deltoide anteriore segue l'ordine shoulder press > inclinata > piana [[shoulder-muscle-activation-of-novice-and-resistance-trained-women-during-variati]].
- **Esercizi orizzontali di isolamento**: dopo 12 settimane di pec deck clavicolare e sternocostale crescono in modo uguale [[pectoralis-clavicular-and-sternocostal-thicknesses-increase-similarly-in-respons]]. Gli studi di ecografia automatica sulle croci sono solo metodologici e non danno dati regionali [[automated-analysis-of-pectoralis-major-thickness-in-pec-fly-exercises-evolving-f]].
- **Declinata e dip**: il dato più recente su bodybuilder trova il fascio sternocostale ugualmente attivo in declinata e in piana, e il clavicolare minimo in declinata [[full-terms-conditions-of-access-and-use-can-be-found-at]]. Nessuno studio misura il fascio addominale.

Il petto si attiva fin dalla prima settimana di panca: lo spessore cresce dalla settimana 1, il tricipite dalla settimana 5, il bicipite mai [[time-course-for-arm-and-chest-muscle-thickness-changes-following-bench-press-tra]]. Questo conferma i secondari (deltoide anteriore, tricipiti) e conferma che il bicipite non va messo tra i secondari della panca.

### 3.2 Tricipite: sopra la testa sì, «capo laterale nel pushdown» no

Maeo 2022 è la prova più pulita di tutta la raccolta. È uno studio within-subject (un braccio per condizione) con risonanza, su 21 adulti per 12 settimane. L'estensione del gomito sopra la testa fa crescere il capo lungo del +28,5% contro il +19,6% della posizione neutra (d = 0,61), con carichi più bassi del 34-39% [[full-article-triceps-brachii-hypertrophy-is-substantially-greater-after-elbow-ex]]. Anche i capi laterale e mediale crescono di più sopra la testa (+14,6% contro +10,5%). Quindi il pushdown non è «l'esercizio del capo laterale»: è solo meno efficace per il capo lungo. Gli EMG sui tre capi durante il pushdown mostrano che i capi «non lavorano all'unisono» nella fatica, ma non indicano quale prevalga [[frontiers-muscle-fatigue-in-the-three-heads-of-triceps-brachii-during-intensity]].

### 3.3 Deltoide: buone regole EMG, nessun dato di crescita

L'alzata laterale con omero neutro dà il massimo del deltoide laterale. Con rotazione interna (pollici in giù) salgono il posteriore, il trapezio alto e il tricipite. L'alzata frontale lavora su deltoide anteriore e pettorale [[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-c]]. Il deltoide laterale lavora al 30,3% MVIC nell'alzata laterale, contro il 5% in panca e il 3,4% nelle croci [[different-shoulder-exercises-affect-the-activation-of-deltoid-portions-in-resist]] (MVIC = massima contrazione isometrica volontaria, usata come riferimento 100%). Il punto debole è l'alzata posteriore con manubri: in 14 uomini allenati l'attività media è maggiore nel deltoide laterale (24,47%) che nel posteriore [[the-effects-of-handgrip-and-range-of-motion-variations-on-muscle-activity-in-dif]]. Per questo «Reverse fly» è segnato discordante.

### 3.4 Tabella righe principali (spinta)

| Esercizio | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Panca piana bilanciere / Chest manubri / Chest press macchina | Petto › Petto centrale | Delt. ant., tricipiti | moderata |
| Panca inclinata bilanciere / Smith / Chest manubri 45° | Petto › Petto alto | Petto centrale, delt. ant., tricipiti | moderata |
| Panca declinata bilanciere | Petto › Petto centrale | Petto basso, tricipiti | discordante |
| Croci pec deck | Petto › (nessuna porzione) | Delt. ant. | debole |
| Croci cavo alto · Dip alle parallele · Push-up inclinati | Petto › Petto basso | — | debole |
| Pullover manubrio | Petto › Petto centrale, co-principale Gran dorsale | Tri. lungo, grande rotondo | discordante |
| Overhead extension | Tricipiti › Capo lungo | Laterale, mediale | **forte** |
| French press manubrio · Overhead a un braccio / elastico | Tricipiti › Capo lungo | — | moderata |
| Pushdown corda / barra · Kickback · Dip alla panca | Tricipiti › (nessun capo) | — | moderata/debole |
| Military press · Lento avanti manubri | Spalle › Delt. anteriore | Delt. laterale, tricipiti, trap. alto | moderata |
| Lateral raises · Alzate laterali ai cavi | Spalle › Delt. laterale | Delt. ant., trap. alto, cuffia | moderata |
| Reverse fly | Spalle › Delt. posteriore | Delt. laterale, trap. medio, romboidi | discordante |
| Extrarotazione ai cavi | Spalle › Cuffia dei rotatori | Delt. posteriore | **forte** |

La riga «Extrarotazione ai cavi» è forte per un motivo diverso dalle altre: poggia su EMG intramuscolare (ad ago), che non soffre di interferenza tra muscoli vicini. In 10 soggetti la rotazione esterna da decubito laterale porta infraspinato e piccolo rotondo al 62-67% MVIC [[electromyographic-analysis-of-the-rotator-cuff-and-deltoid-musculature-during-co]]. Va segnalata una piccola incoerenza nel file: «Croci manubri panca piana» elenca «bic_breve» tra i secondari, cioè un capo del bicipite, mentre la regola generale è che i capi non si attribuiscono. Conviene sostituirlo con «bicipiti».

**Lettura conclusiva.** Nella spinta il dettaglio regge solo per inclinazione (petto) e posizione della spalla (tricipite). Tutte le altre etichette regionali vanno trattate come intenzione dell'esercizio, non come dato.

## 4. Esercizi di tirata: dorsale, trapezio, romboidi, deltoide posteriore, bicipiti, avambracci

### 4.1 Lat machine e trazioni: la presa cambia i secondari, non il principale

In 40 uomini con almeno 5 anni di allenamento, sette varianti di lat machine (presa, larghezza, inclinazione del busto) non cambiano l'attivazione del gran dorsale (tutte p > 0,05). Solo il deltoide posteriore sale con presa larga prona e busto inclinato di 30° [[electromyographic-analysis-of-back-muscle-activation-during-lat-pulldown-exercis]]. Già Lehman 2004 concludeva che le varianti «producono piccoli cambiamenti» e che retrarre attivamente le scapole non cambia l'attività di trapezio medio e romboidi [[variations-in-muscle-activation-levels-during-traditional-latissimus-dorsi-weigh]]. Trazioni prone e chin-up danno lo stesso gran dorsale (117-130% MVIC). Il chin-up aumenta bicipite e pettorale, la presa prona il trapezio basso [[surface-electromyographic-activation-patterns-and-journal-of-strength-and-condit]]. Da qui il cambio del Chin-up: da «Bicipiti» a «Dorsali › Gran dorsale», con evidenza moderata.

### 4.2 Rematori: la regola dei gomiti

Qui la condizione al contorno non è la presa in sé ma l'**apertura dei gomiti** (abduzione della spalla). Nel pulley con presa larga il trapezio medio sale del 18,7% e il deltoide laterale del 19,8%. Con presa stretta il gran dorsale sale del 23,7%, e la presa larga usava pure un carico più basso [[high-density-surface-electromyography-excitation-of-prime-movers-in-the-narrow-v]]. Il rematore inverso dà la massima attivazione di gran dorsale e parte alta della schiena con il carico lombare più basso. Il rematore piegato con bilanciere attiva tutta la schiena in modo simmetrico, ma con il carico lombare maggiore [[comparison-of-different-rowing-exercises-trunk-muscle-activation-and-lumbar-spin]]. Regola operativa: **gomiti vicini → gran dorsale; gomiti larghi (60-90°) → trapezio medio e romboidi co-principali**. Nel file è codificata come nota sui rematori e come proposta di un nuovo esercizio, «Pulley barra larga» (trapezio medio, co-principale romboidi e gran dorsale, evidenza debole). Poggia su uno studio con EMG ad alta densità e su uno studio di angolo, quindi l'evidenza non può superare «moderata».

### 4.3 Trapezio, dentato, scrollate

Le attribuzioni per porzione del trapezio sono più solide di quelle sul dorsale, perché i picchi sono specifici di ciascun muscolo. La scrollata monolaterale dà il massimo del trapezio alto [[surface-electromyographic-analysis-of-exercises-for-the-trapezius-and-serratus-a]]. Il push-up plus porta il dentato anteriore fino al 123% MVIC con un rapporto trapezio/dentato sotto 0,2 [[relative-balance-of-serratus-anterior-and-upper-trapezius-muscle-activity-during]]. Ma il trapezio basso non si isola a comando: in otto varianti di retrazione scapolare «nessun esercizio ha attivato una particolare parte del muscolo» più degli altri [[kinetic-chain-influences-on-upper-and-lower-trapezius-muscle-activation-during-e]]. Per questo Kelso shrug, Face pull e Y raise restano «debole».

### 4.4 Bicipiti: la differenza vera è tra muscoli, non tra capi

È la condizione al contorno più istruttiva dell'intero database, perché le prove smentiscono l'etichetta tradizionale ma ne confermano un'altra:

- **Tra i capi del bicipite non c'è differenza dimostrata.** Con spalla neutra o estesa, a parità di profilo di resistenza, l'effetto sulla crescita è vicino a zero (prossimale -0,40 mm, distale 0,21 mm) e il fattore di Bayes favorisce l'ipotesi nulla [[frontiers-the-effects-of-shoulder-extension-angle-on-elbow-flexor-hypertrophy-in]]. Curl Scott e curl con spalla estesa danno crescita simile in tutte le regioni [[comparison-between-shoulder-flexed-and-extended-positions-in-elbow-flexion-resis]]. Confrontando curl inclinato e Scott non c'è interazione tra gruppo e regione (p = 0,544), e gli autori ammettono di non riuscire a distinguere bicipite e brachiale in molte immagini [[regional-hypertrophy-the-effect-of-exercises-at-long-and-short-muscle-lengths-in]]. Il curl al cavo e quello con bilanciere allo Scott danno lo stesso spessore (+7% contro +8%) [[placing-greater-torque-at-shorter-or-longer-muscle-lengths-effects-of-cable-vs-b]]. L'unico dato regionale positivo riguarda la lunghezza lungo il muscolo, non i capi: allenarsi nei gradi iniziali dello Scott fa crescere di più la parte distale [[training-in-the-initial-range-of-motion-promotes-greater-muscle-adaptations-than]].
- **Tra muscoli diversi sì.** Con risonanza su 21 soggetti per 12 settimane, il curl inclinato fa crescere di più il bicipite (+22,1% contro +18,9%), lo Scott di più brachiale (+21,1% contro +17,1%) e brachioradiale (+17,6% contro +13,5%). La crescita totale dei flessori è uguale [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]].
- **La presa conta poco per il brachioradiale.** La presa supina aumenta il bicipite del 19% rispetto alla prona, ma il brachioradiale solo del 5-6%, e anche il brachioradiale è più attivo in supinazione [[biceps-brachii-and-brachioradialis-excitation-in-biceps-curl-exercise-differen-2]]. In eccentrica il brachioradiale supera il bicipite [[effects-of-grip-variation-on-biceps-brachii-and-brachioradialis-electromyographi]]. Per questo Hammer curl e Reverse curl restano «discordante».

Da qui vengono 7 dei 27 cambi del file (Curl su panca inclinata, Bayesian, Spider, Scott, Drag curl, Curl concentrato al cavo, Zottman): il capo sparisce e brachiale e brachioradiale vanno in testa ai secondari.

### 4.5 Tabella righe principali (tirata)

| Esercizio | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Lat machine · Trazioni alla sbarra · Trazioni presa neutra | Dorsali › Gran dorsale | Grande rotondo, trap. basso, romboidi, bicipiti, brachiale | moderata |
| Chin-up · Lat machine presa inversa | Dorsali › Gran dorsale | Bicipiti, brachiale, trap. basso | moderata |
| Rematore manubrio a un braccio · Pulley basso | Dorsali › Gran dorsale | Trap. medio, romboidi, delt. post., bicipiti | moderata (nota gomiti) |
| T-bar row · Seal row · Rematore macchina | Dorsali › Gran dorsale | idem | debole |
| Pulldown a braccia tese | Dorsali › Gran dorsale | Grande rotondo, tri. lungo, delt. post. | moderata |
| Shrugs manubri / bilanciere / macchina | Trapezio › Trapezio alto | Trap. medio, flessori polso | moderata |
| Push-up plus | Dentato › Dentato anteriore | Petto, tricipiti | **forte** |
| Curl bilanciere dritto · Curl EZ | Bicipiti › (nessun capo) | Brachiale, brachioradiale | **forte** (livello muscolo) |
| Curl su panca inclinata · Curl alla Scott | Bicipiti › (nessun capo) | Brachiale, brachioradiale | discordante |
| Hammer curl | Bicipiti › Brachiale | Brachioradiale, bicipiti | discordante |
| Reverse curl | Avambracci › Brachioradiale | Brachiale, estensori polso | discordante |
| Wrist curl / Reverse wrist curl | Avambracci › Flessori / Estensori | — | moderata |

**Lettura conclusiva.** Nella tirata ci sono due regole che reggono: l'apertura dei gomiti nei rematori e la distinzione bicipite/brachiale tra curl a braccio dietro e curl a braccio avanti. La presa nella lat machine e i capi del bicipite non reggono come regole di attribuzione.

## 5. Esercizi per gli arti inferiori: quadricipiti, femorali, glutei, adduttori, polpacci

### 5.1 Retto femorale contro vasti: la regola più solida del database

Tre filoni indipendenti dicono la stessa cosa. Primo: lo squat fa crescere i vasti ma non il retto femorale. In risonanza il quadricipite cresce del 4,6-4,9%, il retto femorale e i femorali non cambiano [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-abs]]. Lo stesso risultato emerge in ecografia su 36 soggetti [[inhomogeneous-quadriceps-femoris-hypertrophy-in-medicine-science-in-sports-exerc]] e su 43 [[vastus-lateralis-and-vastus-intermedius-as-predictors-of-quadriceps-femoris-musc]]. Secondo: l'estensione di ginocchio monoarticolare fa crescere il retto femorale più dei vasti (+7,3% contro 2,9-3,7%) [[singlejoint-eccentric-knee-extension-training-preferentially-trains-the-rectus-f]], e di più se l'anca è meno flessa (40° contro 90°) [[full-article-the-effects-of-hip-flexion-angle-on-quadriceps-femoris-muscle-hyper]]. Terzo: in un RCT su 30 soggetti allenati la leg extension favorisce il retto femorale e la leg press il vasto laterale [[exercise-selection-differentially-influences-lower-body-regional-muscle-developm]]. L'EMG va nella stessa direzione ma con un limite: lo squat dà più attività di quadricipiti e femorali della leg press, e l'angolo dei piedi non cambia nulla [[effects-of-technique-variations-on-knee-medicine-science-in-sports-exercise]]. Più attività però non vuol dire più crescita del retto femorale.

**Condizione al contorno.** Il retto femorale cresce quando lavora come estensore del ginocchio senza doversi accorciare all'anca. Nello squat l'anca si estende mentre il ginocchio si estende, quindi il retto femorale resta a lunghezza quasi costante. Per l'app questo significa due cose. Leg extension e Leg extension a una gamba vanno a «Retto femorale», ma con evidenza **moderata**, non forte: crescono anche i vasti. Squat bilanciere invece è **forte** come «vasti», perché la prova riguarda proprio l'assenza di crescita del retto femorale.

### 5.2 Polpacci: in piedi gastrocnemio, seduto «soleo con avvertenza»

Kinoshita 2023 (risonanza, 14 soggetti, una gamba per condizione) trova gastrocnemio laterale +12,4% contro +1,7% e mediale +9,2% contro +0,6% (in piedi contro seduto). Il soleo cresce poco e in modo simile (+2,1% contro +2,9%, p = 0,41) [[frontiers-triceps-surae-muscle-hypertrophy-is-greater-after-standing-versus-seat]]. L'RCT del 2024 conferma per il gastrocnemio mediale e trova risultati equivoci per soleo e gastrocnemio laterale [[exercise-selection-differentially-influences-lower-body-regional-muscle-developm]]. Da qui: Calf in piedi forte (gastrocnemio). Sitting calf e Calf seduto con manubri vanno al soleo, ma con evidenza moderata e la nota che il calf seduto non fa crescere il soleo più del calf in piedi.

**Dove non regge: punte in dentro o in fuori.** Un EMG su 20 soggetti trova il gastrocnemio mediale più attivo a punte in fuori e il laterale a punte in dentro [[medial-and-lateral-gastrocnemius-activation-journal-of-strength-and-conditioning]]. Altri studi però non trovano effetti della posizione dei piedi, e gli stessi autori avvertono che il dato «non può predire» adattamenti diversi. Per l'app: nessuna divisione mediale/laterale.

### 5.3 Femorali: leg curl sì, cerniere d'anca no

Il leg curl eccentrico carica tutte le regioni del semitendinoso (+21-45% di segnale in risonanza 48 ore dopo). L'affondo carica invece la parte prossimale del capo lungo del bicipite femorale e il grande adduttore [[nonuniform-changes-in-mri-measurements-of-the-thigh-muscles-after-two-hamstring]]. Il leg curl seduto fa crescere più di quello sdraiato i femorali biarticolari (+14% contro +9% sul totale) [[greater-hamstrings-muscle-hypertrophy-but-similar-damage-protection-after-traini]]. La variabilità individuale però è grande [[individual-distribution-of-muscle-hypertrophy-among-hamstring-muscle-heads-addin]]. Regola: Seated leg curl, Lying leg curl e Nordic curl → semitendinoso, moderata.

Per stacco rumeno, stacco a gambe tese e good morning le prove si contraddicono. Con EMG ad alta densità lo stacco a gambe tese non mostra differenze tra semitendinoso e capo lungo (d = 0,19) [[regiondependent-hamstrings-activity-in-nordic-hamstring-exercise-and-stiffleg-de]]. L'estensione d'anca a 45° fa crescere il capo lungo più del Nordic [[impact-of-the-nordic-hamstring-and-hip-extension-exercises-on-hamstring-architec]], ma non è uno stacco. Scelta: femorali, sotto-muscolo vuoto, evidenza debole.

### 5.4 Glutei e stacco: chi è il «principale»?

Qui serve una definizione, non un altro studio. La revisione sistematica sugli stacchi trova erettori e quadricipiti più attivi di grande gluteo e bicipite femorale, ma senza criteri di normalizzazione comuni [[electromyographic-activity-in-deadlift-exercise-and-its-variants-a-systematic-re]]. Se «principale» vuol dire «più attivo all'EMG», lo stacco diventa un esercizio lombare. Se vuol dire «muscolo che produce il movimento» (il momento articolare all'anca), diventa un esercizio di glutei con gli erettori come stabilizzatori isometrici. Questo coincide con la definizione di *stabilizer* di ExRx [[exrxnet-kinesiology-glossary]]. Il file adotta la seconda definizione e segna lo stacco da terra come «discordante». È la scelta giusta per un'app che deve orientare un utente che costruisce glutei e femorali. La revisione critica del 2026 aggiunge che le etichette «squat» e «stacco» nascondono soluzioni di movimento diverse a seconda di fase e vincoli. Ricorda anche che il grande adduttore genera forze modellate importanti e che dorsale e trapezio sono quasi mai misurati negli stacchi [[beyond-exercise-labels-a-critical-review-of-constraint-and-phase-dependent-biome]].

Lo stesso schema vale per l'hip thrust. L'EMG del grande gluteo è più alta che nello squat, e la revisione sistematica mette hip thrust, step-up, stacco esagonale e affondi tutti sopra il 60% MVIC [[gluteus-maximus-activation-during-common-strength-and-hypertrophy-exercises-a-sy]]. Ma in risonanza la crescita dei glutei è uguale con hip thrust e squat [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]. Hip thrust resta «Glutei › Grande gluteo», segnato discordante.

### 5.5 Adduttori: la profondità conta più della larghezza

Lo squat completo fa crescere adduttori (+6,2%) e grande gluteo (+6,7%) molto più del mezzo squat (+2,7% e +2,2%) [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-abs]] [[squats-are-secretly-an-adductor-exercise-stronger-by-science]]. Il passo sumo aumenta l'EMG di vasto laterale e adduttore lungo [[the-activation-of-gluteal-thigh-and-lower-back-muscles-in-different-squat-variat]], ma non esistono dati di crescita. Per questo Squat sumo passa da «Adduttori» a «Quadricipiti › Vasti» (discordante), con grande adduttore e adduttore lungo come primi secondari. Copenhagen plank va invece all'adduttore lungo (moderata): l'EMG degli adduttori sale del 108% [[the-neuromuscular-effects-of-the-copenhagen-adductor-exercise-a-systematic-revie]].

### 5.6 Medio gluteo

L'abduzione in decubito laterale dà l'81% MVIC per il medio gluteo, contro il 38-40% del clam. Squat e stacco a una gamba portano il grande gluteo al 59% [[gluteal-muscle-activation-during-common-therapeutic-exercises-abstract-europe-pm]]. La abductor machine da seduti non è mai stata studiata: debole.

### 5.7 Tabella righe principali (arti inferiori)

| Esercizio | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Squat bilanciere | Quadricipiti › Vasti | Grande gluteo, grande adduttore, soleo, erettori | **forte** |
| Front squat · Hack squat · Leg press · Affondi | Quadricipiti › Vasti | Grande gluteo, grande adduttore (+ retto femorale in leg press/hack) | moderata |
| Leg extension (anche a una gamba) | Quadricipiti › Retto femorale | Vasti | moderata |
| Sissy squat | Quadricipiti › Retto femorale | Vasti | debole |
| Squat sumo | Quadricipiti › Vasti | Grande adduttore, adduttore lungo, grande gluteo | discordante |
| Stacco con trap bar | Quadricipiti › Vasti | Grande gluteo, femorali, erettori | discordante |
| Stacco da terra | Glutei › Grande gluteo | Erettori, femorali, vasti, grande adduttore | discordante |
| Hip thrust | Glutei › Grande gluteo | Femorali, grande adduttore, vasti | discordante |
| Romanian deadlift · Stacco a gambe tese | Femorali › (nessun capo) | Grande gluteo, grande adduttore, erettori | debole |
| Good morning · Kettlebell swing | Femorali › (nessun capo) | Erettori, grande gluteo | discordante |
| Seated / Lying leg curl · Nordic curl | Femorali › Semitendinoso | Bicipite femorale, semimembranoso, gastrocnemio | moderata |
| Abductor machine | Glutei › Medio gluteo | Piccolo gluteo, TFL | debole |
| Copenhagen plank | Adduttori › Adduttore lungo | Obliqui, medio gluteo | moderata |
| Calf in piedi | Polpacci › Gastrocnemio | Soleo | **forte** |
| Sitting calf | Polpacci › Soleo | Gastrocnemio | moderata |

**Lettura conclusiva.** Gli arti inferiori sono la zona con più prove di crescita e quindi con le regole più nette (retto femorale/vasti, gastrocnemio/soleo, profondità/adduttori). Sono anche la zona dove la definizione di «principale» decide più righe (stacco, trap bar, hip thrust). Il campo `evidenza` deve rendere visibile questa scelta.

## 6. Core: addome, obliqui, erettori spinali

### 6.1 Retto dell'addome: principale sì, alto/basso no

Roll-out e pike danno il massimo del retto alto (63/46% MVIC) e basso (53/55%), con erettori lombari sotto il 10% MVIC in tutti gli esercizi addominali [[efetchfcgi]]. Non c'è nessuna differenza significativa tra retto alto e basso in alcuno dei 6 esercizi testati [[efetchfcgi-2]]. Crunch forte (impegno del retto, coerente con anatomia ed EMG). Cable crunch, Crunch alla macchina e Ab wheel moderata.

### 6.2 Leg raise: il retto lavora, ma il movimento lo fa l'ileopsoas

Con EMG intramuscolare tutte le forme di sit-up attivano lo psoas al 15-35% della contrazione massima, contro meno del 10% del curl-up [[quantitative-intramuscular-myoelectric-activity-of-lumbar-portions-of-psoas-and]]. Per Hanging knee raise, Toes to bar e Leg raises alla sedia romana il file usa il campo `co_principale: ileopsoas`, e Leg raises resta discordante. È un caso dove il retto è il muscolo «bersaglio» dell'utente ma non il motore del movimento.

### 6.3 Obliqui, trasverso, quadrato dei lombi

Il plank laterale porta obliquo esterno e medio gluteo sopra il 45% MVIC [[electromyographic-analysis-of-core-trunk-hip-and-thigh-muscles-during-9-rehabili]]. Il suitcase carry aumenta retto e obliquo esterno sul lato del peso, e farmer e suitcase carry attivano più delle semplici tenute [[the-quantification-of-muscle-activation-during-the-loaded-carry-movement-patte-2]]. Da qui il cambio di Suitcase carry da «Avambracci» a «Addome › Obliqui». Il trasverso non è mai principale. È profondo e non misurabile con EMG di superficie, e i dati che lo isolano vengono dalla riabilitazione, non da questi esercizi. Il quadrato dei lombi resta solo secondario.

### 6.4 Erettori

Gli erettori sono principali solo dove muovono la colonna (Hyperext, Back extension 45°, Bird dog con peso: moderata) e sono stabilizzatori in stacco, rack pull e good morning. In Back extension la nota del file distingue già: schiena che si arrotonda → erettori; colonna neutra → glutei e femorali.

| Esercizio | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Crunch | Addome › Retto | Obliqui | **forte** |
| Cable crunch · Ab wheel · Crunch inverso | Addome › Retto | Obliqui (+ trasverso, gran dorsale in ab wheel) | moderata |
| Leg raises | Addome › Retto, co-principale Ileopsoas | Retto femorale, obliqui | discordante |
| Plank | Addome › (nessuna porzione) | Trasverso, grande gluteo, delt. ant. | moderata |
| Plank laterale · Suitcase carry · Bicicletta | Addome › Obliqui | Quadrato dei lombi, medio gluteo | moderata |
| Russian twist · Woodchopper · Pallof press | Addome › Obliqui | Retto, trasverso | debole |
| Hyperext · Back extension 45° · Bird dog | Lombari › Erettori | Grande gluteo, femorali | moderata |
| Superman | Lombari › Erettori | Grande gluteo | debole |

**Lettura conclusiva.** Il core è la zona dove la tassonomia granulare serve soprattutto a dire *no*: no alto/basso, no trasverso principale, no erettori principali negli stacchi.

## 7. Dove l'evidenza è debole o discordante

### 7.1 Perché «forte» è quasi scomparso

La regola adottata è questa: l'EMG dice quali muscoli *lavorano*, l'imaging dice quali *crescono*. L'EMG da sola non supera «moderata» per un sotto-muscolo, e se un dato di imaging contraddice l'EMG la riga è discordante. La base metodologica è chiara. L'ampiezza dell'EMG di superficie non è forza. La normalizzazione su MVIC vale solo per contrazioni isometriche nella stessa posizione. L'interferenza dei muscoli vicini (crosstalk) e la pennazione rendono i confronti tra esercizi e tra regioni «spesso infondati» [[interpreting-signal-amplitudes-in-surface-electromyography-studies-in-sport-an-2]]. Non esiste una validazione dell'EMG acuta come predittore della crescita [[longing-for-a-longitudinal-proxy-acutely-measured-surface-emg-amplitude-is-not-a]], e l'unico RCT con risonanza ed EMG insieme (hip thrust contro squat) lo smentisce direttamente [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]].

Le 8 righe forti sono: Overhead extension, Calf in piedi, Squat bilanciere (crescita misurata); Extrarotazione ai cavi (EMG intramuscolare); Push-up plus, Crunch, Curl bilanciere dritto, Curl EZ (impegno del muscolo intero, più studi concordi e anatomia univoca). Il file non distingue questi due tipi di «forte». Lo distingue il campo `tipo_evidenza` (imaging 18 righe, EMG 108, anatomia/biomeccanica 112, misto 12).

### 7.2 Le 15 righe discordanti, raggruppate per causa

| Causa del disaccordo | Righe |
|---|---|
| EMG contro imaging (l'esercizio con più EMG non fa crescere di più) | Hip thrust, Curl su panca inclinata, Curl alla Scott |
| Definizione di «principale» (motore contro più attivo all'EMG) | Stacco da terra, Stacco con trap bar, Kettlebell swing, Good morning, Affondi indietro |
| Studi EMG in conflitto tra loro | Panca declinata bilanciere, Reverse fly, Hammer curl, Reverse curl |
| Muscolo motore diverso dal bersaglio dichiarato | Leg raises (ileopsoas), Pullover manubrio (petto contro dorsale) |
| Spostamento EMG senza dati di crescita | Squat sumo |

### 7.3 Limiti trasversali

- **Popolazione.** Quasi tutti gli studi riguardano uomini giovani, spesso non allenati (imaging) o bodybuilder (EMG). Il caso delle inclinazioni mostra che l'esperienza cambia il risultato: le differenze regionali scompaiono negli atleti d'élite [[the-effects-of-bench-press-variations-in-competitive-athletes-on-muscle-activity]].
- **Durata.** Gli studi di crescita durano 8-12 settimane, con n di 12-47.
- **Esecuzione.** Instabilità e vibrazione cambiano l'attivazione più dell'esercizio nominale [[muscle-activity-of-bulgarian-squat-effects-of-additional-vibration-suspension-an]], e l'alzata posteriore può diventare un esercizio di deltoide laterale [[the-effects-of-handgrip-and-range-of-motion-variations-on-muscle-activity-in-dif]].
- **Copertura.** Circa 113 righe sono «debole» perché nessuno studio riguarda quell'attrezzo o quella variante (macchine specifiche, elastici, kettlebell, esercizi complessi come Burpee, Thruster, Battle rope). In questi casi l'attribuzione è per analogia con l'esercizio più vicino.

**Lettura conclusiva.** Debole non vuol dire sbagliato. Vuol dire «assegnato per analogia anatomica». Discordante vuol dire che la risposta dipende da una scelta, e l'app deve dire quale.

## 8. Regole di classificazione per il database degli esercizi

Queste sono le regole operative che rendono riproducibile la mappatura dei 250 esercizi e di quelli futuri.

**R1. Muscolo principale = motore del movimento.** È il muscolo che produce il momento articolare che definisce l'esercizio, non quello con l'EMG più alta. I muscoli che lavorano in isometria per tenere la postura (erettori nello stacco, retto dell'addome nel push-up) sono stabilizzatori: vanno tra i secondari, mai come principali.

**R2. Sotto-muscolo solo se passa il test della condizione al contorno.** Si assegna un capo o un fascio solo se (a) c'è un dato di crescita (risonanza o ecografia) per quell'esercizio o per uno meccanicamente quasi identico, oppure (b) almeno due studi EMG concordano *e* esiste una ragione meccanica (biarticolarità, direzione delle fibre, rotazione dell'omero). Oggi passano il test: petto alto in inclinata, capo lungo sopra la testa, retto femorale in leg extension, vasti nello squat, gastrocnemio in piedi, deltoide laterale nelle alzate laterali, semitendinoso nei leg curl, trapezio alto nelle scrollate, cuffia nelle extrarotazioni.

**R3. Il valore di default è `null`.** Se il test non è superato, il sotto-muscolo resta vuoto e la UI mostra «nessuna porzione prevale». Questa voce è informativa, non un buco nel dato.

**R4. Livelli di evidenza:**
- *forte* = crescita misurata, oppure (solo per il muscolo intero) più studi concordi coerenti con l'anatomia;
- *moderata* = 2-3 EMG concordi, oppure un solo studio di imaging piccolo;
- *debole* = un solo EMG piccolo, o analogia anatomica;
- *discordante* = studi in conflitto o EMG contro imaging. Questo livello si applica prima degli altri, come override.

Il campo `tipo_evidenza` va mostrato insieme al livello.

**R5. Secondari: massimo 4-5, in ordine di contributo.** Prima i sinergisti del movimento, poi gli stabilizzatori. Un id di gruppo intero è ammesso (per esempio «tricipiti») quando nessun capo prevale. Mai un capo del bicipite tra i secondari.

**R6. Campo `co_principale` per i casi a due motori:** Hanging knee raise, Toes to bar, Leg raises (ileopsoas); Pullover manubrio (gran dorsale); Pulley barra larga (romboidi, gran dorsale).

**R7. Le varianti di esecuzione vanno in nota, non nel muscolo.** Gomiti larghi o stretti nei rematori, schiena arrotondata o neutra nelle back extension, rotazione dell'omero nelle alzate laterali, profondità dello squat. Se una variante cambia davvero il principale, si crea un esercizio separato (come «Pulley barra larga»).

**R8. Nomi: struttura reale o niente.** Si applicano le regole 2.1. Etichette come «Retto femorale (enfasi)» si usano quando il sotto-muscolo è una preferenza e non un isolamento.

**R9. Conteggio del volume settimanale (inferenza mia).** Se l'app somma le serie per muscolo, propongo peso 1 al principale e ai co-principali, 0,5 ai secondari, e nessuna attribuzione automatica al sotto-muscolo quando è `null`. Così il «petto alto» non riceve volume dalla panca piana. Questo peso non è un dato di letteratura: è una convenzione da dichiarare nella UI.

**R10. Revisione periodica.** Le righe discordanti e quelle «debole» con prove nuove in arrivo vanno riviste ogni anno.

### 8.1 Implicazioni future

Il punto più fragile e più promettente è lo stesso: quasi tutto il dettaglio regionale che oggi regge viene da studi del 2018-2026 sull'allenamento a muscolo allungato (Maeo 2022 sul tricipite, Kinoshita 2023 sul polpaccio, Kobayashi/Maeo 2026 sui flessori del gomito, Larsen 2025 sul retto femorale). Questo filone sta producendo dati di crescita per singolo esercizio a un ritmo che la tassonomia deve poter assorbire. Mi aspetto che nei prossimi 2-3 anni arrivino prove per due o tre delle condizioni oggi vuote: petto basso con declinata o dip, capi del bicipite con risonanza per capo, trapezio con rematori a gomiti larghi. Per questo la scelta di tenere i sotto-muscoli nella tassonomia anche quando non vengono attribuiti è strategica: lo schema dati non dovrà cambiare, cambieranno solo valori e livelli. Il rischio opposto è che il marketing del fitness spinga a riempire i `null` con etichette accattivanti. La regola R2 è la difesa: un sotto-muscolo entra solo quando passa il test, e il livello di evidenza resta visibile all'utente.
