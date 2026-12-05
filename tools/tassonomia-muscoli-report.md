<!-- Copia del report HyperResearch (research/notes/final_report_muscle-taxonomy-exercise-emg-c4d762.md, cartella research/ esclusa da git). I riferimenti [[...]] sono le note delle fonti in quella cartella. -->

# Database esercizi e tassonomia muscolare di FitSup: dettaglio anatomico, attribuzione basata sulle prove

**Sintesi.** FitSup può adottare una tassonomia granulare, 17 gruppi e 43 sotto-muscoli, perché le suddivisioni anatomiche sono reali. Attribuire un capo o un fascio a un esercizio è invece un'affermazione empirica, e la letteratura la sostiene in pochi casi. Le prove vanno pesate in quest'ordine: crescita misurata con risonanza magnetica (RM) o ecografia; elettromiografia (EMG, il segnale elettrico del muscolo) ben normalizzata e replicata; anatomia e biomeccanica. Il muscolo principale è il motore primario, cioè il muscolo che produce il momento articolare (la forza di rotazione attorno all'articolazione) del movimento, non quello con l'EMG più alta. Applicate ai 250 esercizi, queste regole producono la proposta in `tools/tassonomia-muscoli.json`: 27 cambi (18 di gruppo, 9 di sotto-muscolo) ed evidenza **forte 5, moderata 115, debole 113, discordante 17**. Il JSON contiene tutte le 250 righe (gruppo, sotto_muscolo, secondari, co_principale, evidenza, tipo_evidenza, nota); le tabelle del report le raggruppano per famiglia, e ogni esercizio non nominato segue la riga della sua variante meccanicamente più vicina. Le cinque righe forti poggiano su crescita misurata: Overhead extension (capo lungo), Squat bilanciere (vasti), Calf in piedi (gastrocnemio), due curl al bilanciere (bicipite intero). Il database conserva tutto il dettaglio; l'app mostra il sotto-muscolo come bersaglio solo dove le prove lo distinguono.

## 1. Tassonomia muscolare granulare per un'app di palestra

### 1.1 Due livelli: catalogo e attribuzione

Una tassonomia per un'app descrive le parti che l'utente può allenare e filtrare, e collega ogni esercizio alla parte che lavora di più. La prima dipende dall'anatomia, stabile; la seconda da misure che spesso non distinguono tra porzioni dello stesso muscolo. Già l'anatomia semplifica: il gran pettorale ha tipicamente una parte clavicolare, una sternocostale e una addominale, ma solo il 63,75% dei campioni da cadavere ha la struttura tipica [[anatomical-variations-of-the-pectoralis-major-muscle-notes-on-their-impact-on-pe]].

### 1.2 I 17 gruppi

| Gruppo | Sotto-muscoli nel catalogo | Attribuibile agli esercizi? |
|---|---|---|
| Petto | Petto alto, centrale, basso | «Alto» nelle spinte inclinate; «basso»: nessun dato di crescita, EMG discordante |
| Spalle | Deltoide anteriore, laterale, posteriore; Cuffia dei rotatori | Anteriore e laterale sì; posteriore incerto |
| Dorsali | Gran dorsale, Grande rotondo | Gran dorsale; grande rotondo non separabile |
| Trapezio e romboidi | Trapezio alto, medio, basso; Romboidi | Alto nelle scrollate; medio e basso deboli |
| Dentato | Dentato anteriore | Sì |
| Bicipiti | Capo lungo, Capo breve, Brachiale | Capi no; bicipite contro brachiale sì |
| Tricipiti | Capo lungo, laterale, mediale | Solo capo lungo sopra la testa |
| Avambracci | Brachioradiale; Flessori; Estensori di polso e dita | Flessori ed estensori; brachioradiale (flette il gomito, qui per convenzione da palestra) discordante |
| Addome | Retto, Obliqui, Trasverso | Retto e obliqui; trasverso mai principale |
| Lombari | Erettori spinali, Quadrato dei lombi | Erettori |
| Glutei | Grande, medio, piccolo | Grande e medio |
| Quadricipiti | Retto femorale, Vasti | Sì: la divisione più solida |
| Femorali | Bicipite femorale, Semitendinoso, Semimembranoso | Semitendinoso nei leg curl |
| Adduttori | Grande adduttore; Adduttore lungo e breve | Soprattutto come gruppo |
| Polpacci | Gastrocnemio, Soleo | Gastrocnemio in piedi |
| Tibiali | Tibiale anteriore | Muscolo intero |
| Flessori dell'anca | Ileopsoas, Tensore della fascia lata | Co-principali nei leg raise |

### 1.3 Tre scelte di granularità

**Vasti uniti.** In 43 soggetti i vasti crescono del 10,9-18,6% mentre il retto femorale non cambia [[vastus-lateralis-and-vastus-intermedius-as-predictors-of-quadriceps-femoris-musc]]; uno studio ecografico più piccolo (Kojic 2022, n = 18) vede invece crescere in modo uguale tutti e quattro i capi, retto femorale compreso [[does-back-squat-exercise-lead-to-regional-hypertrophy-among-quadriceps-femoris-m]]. Nessuno dei due separa i vasti tra loro. Il confine reale separa il retto femorale, biarticolare (attraversa anca e ginocchio), dai vasti monoarticolari.

**Gastrocnemio unico.** Un EMG su 20 soggetti lega le punte in fuori al capo mediale e le punte in dentro al laterale, ma gli autori avvertono che il dato non prevede adattamenti diversi [[medial-and-lateral-gastrocnemius-activation-journal-of-strength-and-conditioning]], e un altro EMG non trova alcun effetto della posizione dei piedi [[activation-of-triceps-surae-during-exercises-on-leg-press-smith-and-seated-calf]].

**Petto basso declassato.** Funzionalmente «i fasci da considerare sono soltanto 2, in quanto lo sterno-costale e l'addominale compiono le medesime funzioni» [[muscolo-grande-pettorale-wikipedia]]; i tre esercizi attribuiti al petto basso hanno evidenza debole. Per lo stesso criterio i fasci del medio gluteo restano fuori: l'unico EMG che li distingue usa esercizi riabilitativi assenti dal database [[electromyographic-analysis-of-the-three-subdivisions-of-gluteus-medius-during-we]].

Nel JSON `sotto_muscolo: null` significa che nessuna porzione prevale in modo dimostrato, non che il dato manca.

## 2. Nomi italiani per l'utente e corrispondenze anatomiche

### 2.1 Regole di denominazione

In lista compaiono i nomi della palestra italiana; il termine anatomico sta nel campo `anatomia`, visibile nella scheda. Le regole sono quattro:

- **Nome da palestra solo se corrisponde a una struttura reale** (Petto alto = fascio clavicolare).
- **Nessun nome per regioni che non sono unità funzionali**, quindi niente «addome alto/basso», perché il retto si attiva in modo simile nelle due zone in tutti e sei gli esercizi studiati [[efetchfcgi-2]].
- **Niente anglicismi** («lats», «delts») in lista.
- **Etichetta «enfasi»** quando il sotto-muscolo è una preferenza e non un isolamento, come «Retto femorale (enfasi)» nella leg extension [[exercise-selection-differentially-influences-lower-body-regional-muscle-developm]], dove i vasti crescono comunque [[regional-and-muscle-specific-adaptations-in-knee-extensor-hypertrophy-using-flyw]].

Per i ruoli conviene il lessico di ExRx: principale, secondario e stabilizzatore (si contrae senza muovere l'articolazione) [[exrxnet-kinesiology-glossary]].

### 2.2 Corrispondenze

| Nome per l'utente | Nome anatomico |
|---|---|
| Petto alto / centrale / basso | Gran pettorale, fascio clavicolare / sternocostale / addominale |
| Deltoide anteriore / laterale / posteriore | Deltoide, parte clavicolare / acromiale / spinale |
| Cuffia dei rotatori | Sovraspinato, infraspinato, piccolo rotondo, sottoscapolare |
| Trapezio alto / medio / basso | Trapezio, parte discendente / trasversa / ascendente |
| Vasti | Vasto laterale, mediale, intermedio |
| Erettori spinali | Ileocostale, lunghissimo, spinale, multifido |

Gli altri sotto-muscoli hanno il nome anatomico italiano (gran dorsale, brachiale, soleo…).

### 2.3 Migrazione dalle 24 etichette attuali e i 27 cambi

La mappa vecchie→nuove etichette è quasi biunivoca: «Schiena» diventa «Dorsali», «Trapezio» diventa «Trapezio e romboidi», i tre «Deltoidi» diventano sotto-muscoli di «Spalle». Le etichette con il capo del bicipite restano nel catalogo, ma nessun esercizio le riceve. «Altro» sparisce: i suoi 9 esercizi ricevono un gruppo reale, con flag `corpo_intero` per i movimenti globali.

| Cambio | Esercizi | Evidenza |
|---|---|---|
| Capo del bicipite → bicipite intero | Curl su panca inclinata, Curl alla Scott; Bayesian ai cavi, Spider, Drag, Concentrato al cavo | Discordante (i primi due) / debole |
| Brachiale → bicipite intero | Curl Zottman | Debole |
| Bicipiti → Gran dorsale | Chin-up | Moderata |
| Schiena → Grande gluteo | Stacco da terra; Rack pull | Discordante; debole |
| Femorali → Vasti | Stacco con trap bar | Discordante |
| Lombari → Femorali; → Grande gluteo | Good morning; Iperestensioni inverse | Discordante; debole |
| Adduttori → Vasti | Squat sumo | Discordante |
| Petto basso → Petto centrale | Panca declinata bilanciere | Discordante |
| Trapezio → Deltoide laterale | Tirata al mento con cavo | Moderata |
| Deltoide posteriore → Cuffia | Extrarotazione ai cavi | Moderata |
| Avambracci → Obliqui | Suitcase carry | Moderata |
| Altro → gruppo reale | Tibialis raise (Tibiali); Turkish get-up, Battle rope (Spalle); Kettlebell clean e snatch, Clean (Glutei); Thruster, Burpee, Sled push (Quadricipiti) | Debole; tibialis raise moderata |

## 3. Esercizi di spinta: petto, spalle, tricipiti

Angolo di spinta o posizione del braccio spostano il lavoro tra porzioni dello stesso muscolo in due casi, l'inclinazione della panca e il braccio sopra la testa per il tricipite, perché cambiano la linea d'azione o la lunghezza di una porzione.

### 3.1 Petto: l'inclinazione sposta il lavoro, il pec deck no

L'EMG concorda sulla direzione: il fascio clavicolare ha il massimo a 30°, le porzioni media e bassa a 0° [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]. Con l'HD-EMG (EMG ad alta densità, una griglia di elettrodi) il baricentro dell'attività si sposta verso il clavicolare passando a 45° [[nonuniform-excitation-of-the-pectoralis-major-muscle-during-flat-and-inclined-be]], e il gonfiore acuto in ecografia segue lo stesso schema [[non-uniform-excitation-of-pectoralis-major-induced-by-changes-in-bench-press-inc]]. L'unica prova di crescita è un RCT (studio randomizzato controllato) su 47 uomini non allenati: l'inclinata aumenta di più lo spessore al 2° spazio intercostale (+0,62 cm, p = 0,003), ma solo in uno dei tre siti misurati [[fdnb1158]]. EMG e imaging concordano: la riga è moderata, non discordante.

Negli atleti d'élite l'inclinazione non cambia l'EMG del pettorale e riduce il tricipite del 58,5-62,6% [[the-effects-of-bench-press-variations-in-competitive-athletes-on-muscle-activity]] (l'etichetta vale quindi per chi non è avanzato). Oltre i 45° sale soprattutto il deltoide anteriore [[shoulder-muscle-activation-of-novice-and-resistance-trained-women-during-variati]]. Dopo 12 settimane di pec deck clavicolare (+17-18%) e sternocostale (+21%) crescono in modo uguale [[pectoralis-clavicular-and-sternocostal-thicknesses-increase-similarly-in-respons]]. La lettura unitaria è meccanica: la porzione favorita cambia con la direzione della spinta rispetto al busto, mentre l'abduzione orizzontale del pec deck carica tutte le fibre lungo la stessa linea.

La panca declinata passa a «Petto centrale», perché il fascio sternocostale lavora quanto in piana mentre clavicolare e deltoide anteriore lavorano meno [[full-terms-conditions-of-access-and-use-can-be-found-at]]. Uno studio più vecchio (Glass e Armstrong, n = 15) trova invece più attivo il fascio basso in declinata [[electromyographical-activity-of-the-pectoralis-journal-of-strength-and-condition]], mentre a −15° Lauver non vede differenze dalla piana (100,4% contro 100,1% MVIC) [[influence-of-bench-angle-on-upper-extremity-muscular-activation-during-bench-pre]]: da qui la riga discordante.

In panca piana pettorale e tricipite superano il deltoide anteriore [[a-systematic-review-of-surface-electromyography-analyses-of-the-bench-press-move]]; il petto cresce dalla prima settimana, il tricipite dalla quinta, il bicipite mai [[time-course-for-arm-and-chest-muscle-thickness-changes-following-bench-press-tra]]. Il pullover va al petto con il gran dorsale co-principale: con il bilanciere prevale il pettorale, nel pulldown a braccia tese dorsale e tricipite [[comparison-of-electromyographic-activity-during-barbell-pullover-and-straight-ar]].

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Panca piana, Chest manubri, Chest press, Push-up | Petto › centrale | Delt. anteriore, tricipiti | Moderata |
| Panca inclinata, Chest manubri 45° | Petto › alto | Petto centrale, delt. anteriore, tricipiti | Moderata (imaging, 1 sito su 3) |
| Croci cavi bassi | Petto › alto | Delt. anteriore | Debole |
| Croci pec deck | Petto › nessuna porzione | Delt. anteriore | Debole |
| Panca declinata | Petto › centrale | Petto basso, tricipiti | Discordante |
| Croci cavo alto, Dip alle parallele, Push-up inclinati | Petto › basso | Tricipiti, delt. anteriore | Debole (solo fibre) |
| Pullover manubrio | Petto › centrale; co-principale gran dorsale | Tricipite capo lungo | Discordante |

### 3.2 Spalle: il deltoide laterale regge, il posteriore meno

Il deltoide laterale lavora al 30,3% della MVIC (massima contrazione isometrica volontaria, riferimento 100%) nell'alzata laterale, contro il 5% della panca; la spinta sopra la testa porta l'anteriore al 33,3% [[different-shoulder-exercises-affect-the-activation-of-deltoid-portions-in-resist]]. Dietro la nuca il lavoro si sposta su posteriore, trapezio alto e tricipite [[high-density-surface-electromyography-excitation-in-front-vs-back-overhead-press]], e ruotare l'omero all'interno nell'alzata laterale fa lo stesso [[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-c]]. Nell'alzata posteriore con manubri l'attività media è maggiore nel deltoide laterale (24,47%) che nel posteriore [[the-effects-of-handgrip-and-range-of-motion-variations-on-muscle-activity-in-dif]]: il Reverse fly è discordante, il reverse pec deck resta moderato.

La tirata al mento con cavo passa al deltoide laterale perché allargando la presa crescono deltoide e trapezio e cala il bicipite [[effect-of-grip-width-on-electromyographic-activity-during-the-upright-row-abstra]]. L'extrarotazione passa alla cuffia: con EMG intramuscolare (elettrodi ad ago) infraspinato e piccolo rotondo arrivano al 62% e al 67% della MVIC [[electromyographic-analysis-of-the-rotator-cuff-and-deltoid-musculature-during-co]]; resta moderata, perché misura impegno e non crescita.

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Military press, Lento avanti, Shoulder press, Arnold, Alzate frontali | Spalle › delt. anteriore | Delt. laterale, tricipiti, trapezio alto | Moderata |
| Lateral raises, Alzate ai cavi, Tirata al mento con cavo | Spalle › delt. laterale | Delt. anteriore, trapezio alto, cuffia | Moderata |
| Lateral machine | Spalle › delt. laterale | Trapezio alto, cuffia | Debole |
| Y raise ai cavi | Spalle › delt. laterale | Trapezio basso, delt. posteriore | Debole |
| Reverse pec deck | Spalle › delt. posteriore | Trapezio medio, romboidi | Moderata |
| Reverse fly | Spalle › delt. posteriore | Delt. laterale, trapezio medio | Discordante |
| Face pull | Spalle › delt. posteriore | Trapezio medio e basso, cuffia | Debole |
| Extrarotazione ai cavi | Spalle › cuffia | Delt. posteriore | Moderata |

### 3.3 Tricipiti: solo il capo lungo

Il capo lungo è biarticolare e con il braccio sopra la testa lavora allungato. In RM su 21 adulti, un braccio per condizione per 12 settimane, l'estensione sopra la testa ha fatto crescere il capo lungo del 28,5% contro il 19,6% del braccio neutro (d = 0,61; d e g sono dimensioni dell'effetto: 0,2 piccola, 0,5 media, 0,8 grande), con carichi inferiori del 34-39% [[full-article-triceps-brachii-hypertrophy-is-substantially-greater-after-elbow-ex]]. Uno studio ecografico più piccolo (Stasinaki 2018, n = 9, 6 settimane) va nella stessa direzione senza significatività e senza misurare i capi [[triceps-brachii-muscle-strength-and-architectural-adaptations-with-resistance-tr]]: è sottodimensionato, non contrario. Anche a braccio neutro il capo che cresce di più resta il lungo: il pushdown non privilegia il capo laterale, fa crescere meno tutto il tricipite (laterale e mediale +10,5% contro +14,6% sopra la testa).

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Overhead extension | Tricipiti › capo lungo | Capo laterale e mediale | **Forte** |
| French press, Overhead a un braccio | Tricipiti › capo lungo | Capo laterale e mediale | Moderata (estrapolata) |
| Pushdown; Panca presa stretta | Tricipiti › nessun capo | Nessuno (isolamento); petto centrale, delt. anteriore | Moderata |
| Skull breaker, Kickback, Dip, JM press | Tricipiti › nessun capo | Nessuno nello skull breaker; delt. posteriore (kickback); petto basso, delt. anteriore (dip) | Debole |

## 4. Esercizi di tirata: dorsale, trapezio, romboidi, deltoide posteriore, bicipiti, avambracci

Nelle tirate la presa cambia soprattutto i secondari, l'apertura dei gomiti nei rematori è l'unica regola sostenuta e nel braccio la differenza dimostrata è tra muscoli, non tra capi.

### 4.1 Tirate verticali

In 40 uomini allenati, sette varianti di lat machine non hanno cambiato l'attivazione del gran dorsale; è salito solo il deltoide posteriore con presa larga e busto a 30° [[electromyographic-analysis-of-back-muscle-activation-during-lat-pulldown-exercis]]. Trazioni prone e supine danno lo stesso dorsale (117-130% MVIC); il chin-up aumenta bicipite (78-96%) e pettorale, la trazione prona il trapezio basso [[surface-electromyographic-activation-patterns-and-journal-of-strength-and-condit]]. L'unica configurazione costantemente associata a più dorsale è la traiettoria davanti al viso [[electromyographic-analysis-of-latissimus-dorsi-activation-during-common-resistan]]. Il chin-up passa quindi a «Dorsali › Gran dorsale»: il bicipite lavora molto, ma il motore è l'estensione e adduzione della spalla. Lusk 2010 trova anzi meno dorsale con presa supina: la riga poggia su R1, non sulla parità EMG.

### 4.2 Rematori, trapezio, dentato

Con HD-EMG la presa stretta al pulley aumenta il gran dorsale del 23,7%, la presa larga il trapezio del 17-19% e il deltoide laterale del 19,8% [[high-density-surface-electromyography-excitation-of-prime-movers-in-the-narrow-v]]. Retrarre volontariamente le scapole non cambia trapezio medio e romboidi [[variations-in-muscle-activation-levels-during-traditional-latissimus-dorsi-weigh]], e il rematore inverso dà il dorsale più alto con il carico lombare più basso [[comparison-of-different-rowing-exercises-trunk-muscle-activation-and-lumbar-spin]].

La regola è: **gomiti vicini al busto → gran dorsale; gomiti larghi (60-90°) → trapezio medio e romboidi co-principali**. La sostengono lo studio ad alta densità, dove la presa larga era più leggera (41,4 contro 50,2 kg all'8RM, quindi niente artefatto di carico), e uno sull'angolo di abduzione da cui viene la soglia di 60-90° (de Abreu Vasconcelos 2023, riportato in [[electromyographic-analysis-of-latissimus-dorsi-activation-during-common-resistan]]). Il dorsale resta alto con entrambe le prese, e senza crescita misurata la regola non supera «moderata»; il file la codifica come nota sui rematori e propone l'esercizio «Pulley barra larga» (trapezio medio, co-principali romboidi e gran dorsale, debole).

Gli esercizi scapolari hanno picchi più specifici:

- **Trapezio alto:** la scrollata [[surface-electromyographic-analysis-of-exercises-for-the-trapezius-and-serratus-a]].
- **Trapezio basso:** prone row, prone cobra ed esercizi proni o sul fianco [[selective-recruitment-of-the-lower-fibers-of-the-trapezius-muscle-pubmed]] [[rehabilitation-of-scapular-muscle-balance-ann-m-cools-vincent-dewitte-frederick]].
- **Dentato:** il push-up plus (fino al 123% MVIC, rapporto trapezio/dentato sotto 0,2) [[relative-balance-of-serratus-anterior-and-upper-trapezius-muscle-activity-during]].

Ma in otto varianti di retrazione nessun esercizio ha attivato selettivamente una parte del trapezio [[kinetic-chain-influences-on-upper-and-lower-trapezius-muscle-activation-during-e]]: Kelso shrug, Face pull e Y raise restano deboli.

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Lat machine, Trazioni, Chin-up | Dorsali › gran dorsale | Grande rotondo, trapezio basso, bicipiti, brachiale | Moderata |
| Rematore bilanciere o manubrio, Pulley basso | Dorsali › gran dorsale | Trapezio medio, romboidi, delt. posteriore, bicipiti | Moderata (nota gomiti) |
| T-bar, Low row, rematori a macchina o kettlebell | Dorsali › gran dorsale | Come sopra | Debole |
| Pulldown a braccia tese, Pullover ai cavi | Dorsali › gran dorsale | Grande rotondo, tricipite capo lungo | Moderata |
| Shrugs | Trapezio › alto | Trapezio medio | Moderata |
| Push-up plus, Serratus punch | Dentato › anteriore | Petto, delt. anteriore | Moderata |
| Kelso shrug | Trapezio › medio / basso | Romboidi | Debole |

### 4.3 Bicipiti, brachiale, brachioradiale: i capi escono, i muscoli restano

I flessori del gomito sono bicipite (che attraversa anche la spalla), brachiale e brachioradiale. Secondo la credenza diffusa il curl inclinato colpisce il capo lungo e lo Scott il breve. Quattro studi di crescita la mettono alla prova:

- inclinato contro Scott in 38 donne: cresce in modo significativo solo la regione distale del gruppo Scott, senza interazione gruppo × regione (p = 0,367) [[regional-hypertrophy-the-effect-of-exercises-at-long-and-short-muscle-lengths-in]];
- Scott contro Bayesian in 15 soggetti: crescita uguale in tutte le regioni [[comparison-between-shoulder-flexed-and-extended-positions-in-elbow-flexion-resis]];
- spalla neutra contro estesa in 24 soggetti: il fattore di Bayes favorisce l'assenza di differenze [[frontiers-the-effects-of-shoulder-extension-angle-on-elbow-flexor-hypertrophy-in]];
- inclinato contro Scott in RM su 21 soggetti: più bicipite con l'inclinato (+22,1% contro +18,9%, g = 0,33), più brachiale e brachioradiale con lo Scott, crescita totale uguale [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]].

Nessuno misura separatamente i due capi. La differenza dimostrata è tra muscoli: braccio dietro il corpo, un po' più bicipite; braccio davanti, più brachiale e brachioradiale. Da qui 7 dei 27 cambi (sei curl perdono il capo, lo Zottman il brachiale); Scott e inclinato sono discordanti perché i due studi di imaging leggono in modo opposto la posizione della spalla.

Sulla presa l'EMG contraddice la convenzione: la supinazione aumenta il bicipite del 19% rispetto alla prona, ma anche il brachioradiale è più attivo in supinazione, di appena il 5-6% [[biceps-brachii-and-brachioradialis-excitation-in-biceps-curl-exercise-differen-2]]. Reverse curl e hammer curl spostano il lavoro sul brachioradiale soprattutto perché tolgono lavoro al bicipite, benché in eccentrica il brachioradiale possa superarlo [[effects-of-grip-variation-on-biceps-brachii-and-brachioradialis-electromyographi]]. Restano discordanti, e nell'hammer curl il brachiale, che l'EMG di superficie non raggiunge, è un'attribuzione anatomica. Negli avambracci la rotazione modifica l'attività dei flessori ed estensori del polso [[effects-of-forearm-rotation-on-wrist-flexor-and-extensor-muscle-activities-journ]], ma mancano studi di crescita.

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Curl bilanciere dritto, Curl EZ | Bicipiti › nessun capo | Brachiale, brachioradiale | **Forte** (muscolo intero) |
| Curl manubri, ai cavi | Bicipiti › nessun capo | Brachiale, brachioradiale | Moderata |
| Curl su panca inclinata, Curl alla Scott | Bicipiti › nessun capo | Brachiale, brachioradiale | Discordante |
| Bayesian, Spider, Drag, Concentrato, Zottman | Bicipiti › nessun capo | Brachiale, brachioradiale | Debole |
| Hammer curl | Bicipiti › brachiale | Brachioradiale, bicipiti | Discordante |
| Reverse curl | Avambracci › brachioradiale | Brachiale, estensori | Discordante |
| Wrist curl / Reverse wrist curl | Avambracci › flessori / estensori | Nessuno (isolamento) | Moderata |
| Farmer walk | Avambracci › flessori | Trapezio alto, obliqui | Debole |

## 5. Esercizi per gli arti inferiori: quadricipiti, femorali, glutei, adduttori, polpacci

Gli arti inferiori hanno più studi di crescita di ogni altra zona, quindi la granularità meglio giustificata. Il meccanismo ricorrente è la biarticolarità: un muscolo che attraversa due articolazioni cambia lunghezza, e stimolo, secondo la posizione dell'altra.

### 5.1 Quadricipiti: retto femorale contro vasti

Lo squat fa crescere gli estensori del ginocchio del 4,6-4,9% in RM senza crescita del retto femorale [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-abs]], risultato replicato in ecografia su 36 soggetti [[inhomogeneous-quadriceps-femoris-hypertrophy-in-medicine-science-in-sports-exerc]]. All'inverso, la leg extension eccentrica fa crescere il retto femorale del 7,3% contro il 2,9-3,7% dei vasti [[singlejoint-eccentric-knee-extension-training-preferentially-trains-the-rectus-f]], di più con lo schienale reclinato (anca a 40° invece di 90°) [[full-article-the-effects-of-hip-flexion-angle-on-quadriceps-femoris-muscle-hyper]]. In soggetti allenati la leg extension favorisce il retto femorale, la leg press il vasto laterale [[exercise-selection-differentially-influences-lower-body-regional-muscle-developm]]. Nello squat il retto femorale si accorcia all'anca mentre si allunga al ginocchio e resta a lunghezza quasi costante; nella leg extension l'anca è ferma.

Ma nella leg extension cresce anche il vasto laterale (10-11% contro il 17% del retto femorale) [[regional-and-muscle-specific-adaptations-in-knee-extensor-hypertrophy-using-flyw]]: la riga è moderata, con etichetta «enfasi», mentre lo squat è forte come «vasti» perché tutti gli studi di imaging vedono crescere i vasti. Kojic 2022, che vede crescere anche il retto femorale, smentisce che lo squat lo risparmi, non l'attribuzione principale. Lo squat fa crescere anche grande gluteo (+6,7%) e adduttori (+6,2%) [[squats-are-secretly-an-adductor-exercise-stronger-by-science]], e i modelli indicano il grande adduttore come estensore d'anca in fondo al movimento [[hip-adductor-muscle-forces-during-strength-medicine-science-in-sports-exercise]]: è secondario fisso degli squat, i femorali no.

### 5.2 Femorali: ginocchio contro anca

Nella flessione del ginocchio la RM acuta (aumento del segnale T2, indice dell'uso del muscolo) mostra il leg curl concentrato su semitendinoso (+60-69%) e capo breve del bicipite femorale (+41-71%) [[mri-based-regional-muscle-use-during-hamstring-strengthening-exercises-in-elite]]. Nel Nordic l'HD-EMG dà il semitendinoso molto sopra il capo lungo (d = 1,06) [[regiondependent-hamstrings-activity-in-nordic-hamstring-exercise-and-stiffleg-de]]. Il leg curl da seduti fa crescere più di quello da proni l'intero gruppo (+14% contro +9%) [[greater-hamstrings-muscle-hypertrophy-but-similar-damage-protection-after-traini]]. Leg curl e Nordic vanno al semitendinoso (moderata), con il capo breve del bicipite femorale subito dietro; è un dato di impegno, perché in RM cronica il leg curl seduto fa crescere tutti i biarticolari e il vantaggio del semitendinoso compare solo con carichi alti [[individual-distribution-of-muscle-hypertrophy-among-hamstring-muscle-heads-addin]].

Nelle cerniere d'anca le prove divergono. L'estensione d'anca fa crescere il capo lungo più del Nordic in RM (d = 1,03) [[impact-of-the-nordic-hamstring-and-hip-extension-exercises-on-hamstring-architec]], un EMG vede il semitendinoso sopra il bicipite femorale in tutte le cerniere [[muscle-activation-during-various-hamstring-journal-of-strength-and-conditioning]]. Ma nello stacco a gambe tese la differenza tra semitendinoso e capo lungo è trascurabile (d = 0,19) [[regiondependent-hamstrings-activity-in-nordic-hamstring-exercise-and-stiffleg-de]], la revisione sugli stacchi dà il semitendinoso solo leggermente sopra [[electromyographic-activity-in-deadlift-exercise-and-its-variants-a-systematic-re]]. Nel Nordic i picchi di forza modellati coincidono con EMG bassa del capo lungo [[muscle-forces-and-fascicle-behavior-during-three-hamstring-exercises-van-hooren]].

La distribuzione della crescita tra i capi, poi, varia molto tra individui [[individual-distribution-of-muscle-hypertrophy-among-hamstring-muscle-heads-addin]]. Romanian deadlift e stacco a gambe tese vanno ai femorali senza capo (debole). Good morning e kettlebell swing, a ginocchia quasi tese, restano ai femorali (nello swing a cerniera l'EMG dei femorali è massimo [[hamstring-myoelectrical-activity-during-three-journal-of-strength-and-conditioni]]) ma discordanti: resta aperto quale estensore d'anca sia primario.

### 5.3 Glutei e stacchi: il motore primario

L'hip thrust è la prova più chiara che l'EMG non decide la crescita. La revisione sistematica trova il grande gluteo più attivo che nello squat [[barbell-hip-thrust-muscular-activation-and-performance-a-systematic-review-pmc]]. Ma l'RCT con RM su 34 soggetti trova crescita dei glutei simile, con EMG iniziale poco predittiva (r da −0,03 a 0,50), e più crescita di quadricipiti e adduttori con lo squat [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]; anche la meta-analisi trova che hip thrust, squat, leg press ed estensioni d'anca fanno tutti crescere il grande gluteo [[frontiers-the-impact-of-resistance-training-on-gluteus-maximus-hypertrophy-a-sys]]. L'hip thrust resta al grande gluteo, ma discordante.

Lo stacco da terra passa da «Schiena» a «Glutei › Grande gluteo», la decisione più contestabile della mappa. La revisione EMG trova erettori e quadricipiti più attivi di gluteo e femorali, senza meta-analisi perché sette studi normalizzano sulla MVIC, tre sul picco e due non normalizzano [[electromyographic-activity-in-deadlift-exercise-and-its-variants-a-systematic-re]]. Se principale significa più attivo all'EMG, lo stacco è un esercizio lombare; se significa motore del movimento, è un esercizio di glutei. Con schiena neutra gli erettori tengono ferma la colonna, da stabilizzatori (lettura biomeccanica, R1), mentre il momento che solleva il bilanciere è l'estensione d'anca, più alto nello stacco convenzionale che nel sumo [[frontiers-biomechanical-analysis-of-conventional-and-sumo-deadlift]]. I modelli danno una quota ampia anche al grande adduttore [[hip-adductor-muscle-forces-during-strength-medicine-science-in-sports-exercise]]. La riga resta discordante perché nessuno dei due lati ha dati di crescita.

Lo stacco con trap bar va ai vasti per analogia con lo squat, perché anca e ginocchio estendono insieme; il bicipite femorale lavora meno che con il bilanciere [[electromyographic-comparison-of-barbell-deadlift-journal-of-strength-and-conditi]], ma l'anca resta co-motrice, gli studi usano la barra esagonale e i carichi assoluti più alti gonfiano l'EMG [[differences-in-muscle-activation-and-joint-kinematics-between-deadlift-styles-wh]]: la riga resta discordante.

Per il medio gluteo il massimo è l'abduzione in decubito laterale (81% MVIC) [[gluteal-muscle-activation-during-common-therapeutic-exercises-abstract-europe-pm]]. Sulla abductor machine manca l'EMG, ma bloccando i nervi la forza di abduzione scende da 220 a 83 N senza medio e piccolo gluteo, a 97 N senza grande gluteo e solo a 187 N senza TFL [[tensor-fasciae-latae-and-gluteus-maximus-muscles-do-they-contribute-to-hip-abduc]]: la riga resta debole.

### 5.4 Adduttori e polpacci

Gli adduttori crescono con la profondità dello squat più che con la larghezza. Il passo sumo aumenta l'EMG di vasto laterale e adduttore lungo in 10 bodybuilder [[the-activation-of-gluteal-thigh-and-lower-back-muscles-in-different-squat-variat]], senza dati di crescita: lo squat sumo passa ai vasti (discordante), con grande adduttore e adduttore lungo primi secondari. Il Copenhagen plank va all'adduttore lungo (moderata; EMG degli adduttori +108%) [[the-neuromuscular-effects-of-the-copenhagen-adductor-exercise-a-systematic-revie]]; macchine e cavi per adduttori restano deboli.

Il calf in piedi fa crescere il gastrocnemio laterale del 12,4% contro l'1,7% da seduti e il mediale del 9,2% contro lo 0,6%, mentre il soleo cresce poco e in modo simile (+2,1% contro +2,9%, p = 0,41) [[frontiers-triceps-surae-muscle-hypertrophy-is-greater-after-standing-versus-seat]]. Il calf seduto esclude il gastrocnemio ma non fa crescere meglio il soleo: resta al soleo (moderata) con una nota esplicita, e non è discordante perché nessun EMG dice che il soleo lavori di più da seduti, e piegare il ginocchio non sposta la fatica verso il soleo [[influence-of-knee-flexion-angle-and-age-on-journal-of-strength-and-conditioning]].

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Squat bilanciere | Quadricipiti › vasti | Grande gluteo, grande adduttore, soleo, erettori | **Forte** |
| Front squat, Hack squat, Leg press, Affondi, Bulgarian | Quadricipiti › vasti | Grande gluteo, grande adduttore | Moderata |
| Leg extension, Sissy squat | Quadricipiti › retto femorale | Vasti | Moderata; debole |
| Squat sumo, Stacco con trap bar | Quadricipiti › vasti | Grande adduttore, grande gluteo, femorali | Discordante |
| Seated / Lying leg curl, Nordic | Femorali › semitendinoso | Bicipite femorale, semimembranoso, gastrocnemio | Moderata |
| Romanian deadlift, Stacco a gambe tese | Femorali › nessun capo | Grande gluteo, grande adduttore, erettori | Debole |
| Good morning, Kettlebell swing | Femorali › nessun capo | Erettori, grande gluteo | Discordante |
| Stacco da terra, Hip thrust, Affondi indietro | Glutei › grande gluteo | Erettori o femorali, grande adduttore, vasti | Discordante |
| Glute bridge, Step-up | Glutei › grande gluteo | Femorali, vasti | Moderata |
| Abductor machine, Abduzioni ai cavi | Glutei › medio gluteo | Piccolo gluteo, grande gluteo, TFL | Debole |
| Copenhagen plank | Adduttori › adduttore lungo | Obliqui | Moderata |
| Calf in piedi; Calf al Smith, su gradino, Donkey | Polpacci › gastrocnemio | Soleo | **Forte**; moderata |
| Calf seduto | Polpacci › soleo | Gastrocnemio | Moderata (con nota) |

## 6. Core: addome, obliqui, erettori spinali

Le fonti non contengono un solo studio di crescita su questi muscoli: tutto è EMG. La tassonomia granulare serve quindi soprattutto a dire che cosa non va diviso.

In nessuno di sei esercizi c'è differenza significativa tra retto alto e basso [[efetchfcgi-2]]. Roll-out e pike danno i valori più alti di retto e obliqui, con i paravertebrali sotto il 10% MVIC [[efetchfcgi]], e il crunch è tra i migliori per il retto [[an-electromyographic-analysis-of-commercial-and-common-abdominal-exercises-impli]]. Nei sollevamenti delle gambe il motore è un altro: con EMG intramuscolare lo psoas lavora al 15-35% della contrazione massima nei sit-up, contro meno del 10% nel curl-up [[quantitative-intramuscular-myoelectric-activity-of-lumbar-portions-of-psoas-and]]. Il knee raise appeso alza molto il retto femorale [[electromyographic-analysis-of-traditional-and-nontraditional-abdominal-exercises]]. Il retto resta principale perché è il bersaglio dell'utente, ma l'ileopsoas, che muove il femore, è co-principale; Leg raises è discordante.

Il plank laterale supera il 45% MVIC in obliquo esterno e medio gluteo [[electromyographic-analysis-of-core-trunk-hip-and-thigh-muscles-during-9-rehabili]], e il suitcase carry aumenta retto e obliquo esterno dal lato del peso [[the-quantification-of-muscle-activation-during-the-loaded-carry-movement-patte-2]], quindi passa agli obliqui. Il quadrato dei lombi compensa gli abduttori nello yoke walk [[comparison-of-different-strongman-events-trunk-muscle-activation-and-lumbar-spin]], ma è profondo e resta secondario. Il trasverso non è mai principale: non si misura in superficie, e nel modello il bracing (contrazione globale della parete) aumenta la stabilità del 32%, il trasverso da solo dello 0,14%, senza ragione meccanica per isolarlo [[quantification-of-lumbar-stability-by-using-2-different-abdominal-activation-str]].

Gli erettori sono principali solo dove muovono la colonna; nelle cerniere sono stabilizzatori (R1), per cui good morning e iperestensioni inverse passano a femorali e glutei. Alla sedia romana, con l'anca flessa a 40° il bicipite femorale lavora meno [[effect-of-pelvic-stabilization-and-hip-position-on-trunk-extensor-activity-durin]], e un'estensione d'anca analoga fa crescere il capo lungo dei femorali [[impact-of-the-nordic-hamstring-and-hip-extension-exercises-on-hamstring-architec]]. Hyperext e back extension a 45° restano agli erettori, che lavorano soprattutto se la schiena si arrotonda, ma come righe discordanti.

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Crunch, Cable crunch, Crunch inverso, Ab wheel | Addome › retto | Obliqui | Moderata |
| Hanging knee raise, Toes to bar; Leg raises | Addome › retto; co-principale ileopsoas | Retto femorale, obliqui | Moderata; discordante |
| Plank | Addome › nessuna porzione | Trasverso, grande gluteo | Moderata |
| Plank laterale, Suitcase carry, Bicicletta | Addome › obliqui | Quadrato dei lombi, medio gluteo | Moderata |
| Russian twist, Pallof; Dragon flag, Dead bug | Addome › obliqui; retto | Trasverso | Debole |
| Hyperext, Back extension 45° con peso | Lombari › erettori | Femorali, grande gluteo | Discordante |
| Bird dog; Superman | Lombari › erettori | Grande gluteo | Moderata; debole |

## 7. Dove l'evidenza è debole o discordante

### 7.1 Perché l'EMG non basta

L'EMG di superficie dice quali muscoli lavorano, non quanto cresceranno. L'ampiezza non è forza, che dipende anche da lunghezza e velocità delle fibre, e confrontare le ampiezze tra esercizi porta spesso a conclusioni infondate [[interpreting-signal-amplitudes-in-surface-electromyography-studies-in-sport-an-2]]. La normalizzazione sulla MVIC vale solo per contrazioni isometriche nella stessa posizione: la revisione sul grande gluteo attribuisce i livelli simili di 16 varianti forse alla variabilità dei metodi di normalizzazione [[gluteus-maximus-activation-during-common-strength-and-hypertrophy-exercises-a-sy]]. Il cross-talk (segnale dei muscoli vicini) e la profondità rendono inaffidabili i muscoli profondi, come brachiale e trasverso. Una coppia di elettrodi, inoltre, campiona poco dei muscoli grandi e pennati (con fibre oblique rispetto al tendine), proprio quelli (petto, deltoide, dorsale) che si vorrebbero dividere. L'ampiezza acuta non è un predittore validato della crescita [[longing-for-a-longitudinal-proxy-acutely-measured-surface-emg-amplitude-is-not-a]].

L'obiezione più forte è che l'EMG è l'unica misura per la maggior parte dei 250 esercizi e che alcuni schemi si ripetono tra laboratori. Nei confronti diretti con la crescita l'EMG a volte concorda (petto alto nella panca inclinata, vasti più del retto femorale nello squat) e a volte sbaglia direzione o entità (hip thrust contro squat, fasci nel pec deck, spalla nel curl). Dove la granularità regge, regge perché c'è la risonanza, e nessuna attribuzione solo EMG arriva a forte.

### 7.2 Le 17 righe discordanti, per causa

| Causa | Righe | Lettura adottata |
|---|---|---|
| Crescita misurata contro EMG o altro imaging | Hip thrust, Curl su panca inclinata, Curl alla Scott, Hyperext, Back extension 45° con peso | Gluteo principale; nei curl nessun capo; erettori con femorali secondari |
| Definizione di principale | Stacco da terra, Stacco con trap bar, Good morning, Kettlebell swing, Affondi indietro | Motore primario; stabilizzatore tra i secondari |
| Studi EMG in conflitto | Panca declinata, Reverse fly, Hammer curl, Reverse curl | Porzione più prudente o muscolo intero |
| Motore diverso dal bersaglio | Leg raises, Pullover manubrio | Co-principali |
| Spostamento EMG senza crescita | Squat sumo | Principale per meccanica |

### 7.3 Lacune

Gli studi citati riguardano soprattutto piccoli campioni di giovani uomini seguiti per poche settimane. L'esperienza cambia i risultati (le differenze di inclinazione spariscono negli atleti d'élite [[the-effects-of-bench-press-variations-in-competitive-athletes-on-muscle-activity]]), e instabilità o vibrazione alzano l'EMG senza cambiare il bersaglio [[muscle-activity-of-bulgarian-squat-effects-of-additional-vibration-suspension-an]]. Mancano studi di crescita su hack squat, affondi, macchine per abduttori e adduttori, avambracci, dorsale per tipo di presa, trapezio, romboidi, dentato anteriore, cuffia dei rotatori ed erettori, e mancano perfino EMG su macchine per abduttori e adduttori e sui wrist curl. Le 113 righe deboli descrivono esercizi che nessuno ha studiato e vanno mostrate come attribuzioni per analogia.

## 8. Regole di classificazione per il database degli esercizi

### 8.1 Le regole

- **R1. Principale = motore primario.** Gli stabilizzatori isometrici (erettori negli stacchi, retto nei leg raise e nel push-up) vanno tra i secondari anche con l'EMG più alta.
- **R2. Sotto-muscolo solo se le prove separano le porzioni**: uno studio di crescita sull'esercizio o su uno meccanicamente quasi identico, oppure due-tre EMG concordanti con una ragione meccanica (biarticolarità, direzione delle fibre, rotazione dell'omero).
- **R3. Default `null`**, mostrato come «tutto il muscolo».
- **R4. Scala dell'evidenza.** Forte = crescita misurata; moderata = due-tre EMG concordanti o un solo studio di imaging piccolo o estrapolato; debole = un EMG, sola anatomia o analogia; discordante = prove in conflitto, applicato prima degli altri livelli quando la prova contraria è di qualità comparabile e riguarda l'attribuzione principale; uno studio contrario più piccolo o sottodimensionato viene nominato, non usato per declassare. Solo EMG non supera «moderata». Il campo `tipo_evidenza` (anatomia/biomeccanica, EMG, imaging, misto) va mostrato accanto al livello.
- **R5. Secondari: al massimo 4-5**, prima i sinergisti poi gli stabilizzatori; un gruppo intero è ammesso quando nessun capo prevale, mai un capo del bicipite.
- **R6. Campo `co_principale`**: leg raise, knee raise e toes to bar (ileopsoas); pullover manubrio (gran dorsale); pulley barra larga (romboidi, gran dorsale).
- **R7. Varianti di esecuzione in nota** (gomiti nei rematori, schiena nelle back extension, rotazione dell'omero, profondità dello squat); se una variante cambia il principale diventa un esercizio separato.
- **R8. Movimenti globali** con flag `corpo_intero` e principale al motore dominante.
- **R9. Volume settimanale come convenzione dichiarata**: peso 1 a principale e co-principali, 0,5 ai secondari, niente volume al sotto-muscolo quando è `null`, così il petto alto non riceve volume dalla panca piana.
- **R10. Revisione annuale** delle righe discordanti e deboli, con campo `versione` e fonti per riga.

### 8.2 Livello memorizzato e livello mostrato

| Livello mostrato | Quando | Esempi |
|---|---|---|
| Sotto-muscolo come bersaglio | Forte, o moderata con dati di crescita | Squat → vasti; Overhead extension → capo lungo; Calf in piedi → gastrocnemio |
| Sotto-muscolo come «enfasi» | Moderata con EMG concordante e ragione meccanica | Panca inclinata → petto alto; Alzate laterali → deltoide laterale; Leg extension → retto femorale; Leg curl → semitendinoso; Shrugs → trapezio alto |
| Solo gruppo, dettaglio «dedotto» a richiesta | Debole o `null` | Panca piana, pushdown, curl, lat machine, Romanian deadlift |
| Gruppo con nota | Discordante | Hip thrust, stacco, trap bar, pullover; calf seduto con nota |

Per gli esercizi creati dall'utente un selettore chiede il gruppo e, facoltativamente, il sotto-muscolo; regole nome→muscolo (scelta di progetto) propongono un default correggibile: «inclinata» → Petto alto; «overhead» o «french» → Tricipite capo lungo; «calf» con «seduto» → Soleo, altrimenti Gastrocnemio; «curl» → Bicipiti senza capo.

### 8.3 Implicazioni future

Quasi tutto il dettaglio regionale che oggi regge viene da studi del 2018-2026 sull'allenamento a muscolo allungato (tricipite sopra la testa, polpaccio in piedi, flessori del gomito, retto femorale con l'anca estesa), e molte divisioni potrebbero restare senza differenze, come già nel bicipite. Lo schema serve a promuovere una porzione quando arriva la prova, invece di ritirarla dopo averla promessa: con fonti e versione per riga, un nuovo studio aggiorna in blocco gli esercizi meccanicamente identici.
