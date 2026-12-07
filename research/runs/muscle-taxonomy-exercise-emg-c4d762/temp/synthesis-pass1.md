# Database esercizi e tassonomia muscolare di FitSup: dettaglio anatomico, attribuzione basata sulle prove

**Sintesi.** FitSup può avere una tassonomia anatomica granulare: 17 gruppi e circa 45 sotto-muscoli, cioè i tre fasci del pettorale, le tre parti del deltoide e del trapezio, i capi di bicipite e tricipite, retto femorale e vasti, i tre femorali, i tre glutei, gastrocnemio e soleo, retto, obliqui e trasverso, erettori e quadrato dei lombi. L'anatomia di queste suddivisioni non è in discussione. In discussione è l'attribuzione: dire che un certo esercizio fa lavorare o crescere di più un certo capo è un'affermazione empirica, e la letteratura la sostiene in pochi casi. Le prove vanno pesate in quest'ordine: crescita misurata con risonanza magnetica (RM) o ecografia; poi elettromiografia (EMG, il segnale elettrico del muscolo registrato con elettrodi) ben normalizzata e replicata; poi anatomia e biomeccanica. Il «muscolo principale» è il motore primario, cioè il muscolo che produce il momento articolare (la forza di rotazione attorno all'articolazione) che definisce il movimento, e non il muscolo con l'EMG più alta. Applicate ai 250 esercizi, queste regole producono la proposta in `tools/tassonomia-muscoli.json`: 27 etichette cambiate (18 di gruppo, 9 di sotto-muscolo) e una distribuzione dell'evidenza in cui il «forte» è raro: **forte 5, moderata 117, debole 113, discordante 15**. Le cinque righe forti poggiano tutte su crescita misurata: Overhead extension (capo lungo del tricipite), Squat bilanciere (vasti), Calf in piedi (gastrocnemio), Curl bilanciere dritto e Curl EZ (bicipite intero, senza capo). Quasi tutto il resto (capi del bicipite, capo laterale e mediale del tricipite, «petto basso», addome alto/basso, singoli vasti, capi del gastrocnemio) resta al livello del muscolo intero. Il database deve quindi conservare tutto il dettaglio anatomico, ma l'app deve mostrare il sotto-muscolo come bersaglio solo dove le prove lo distinguono.

## 1. Tassonomia muscolare granulare per un'app di palestra

### 1.1 Due livelli: catalogo anatomico e attribuzione per esercizio

Una tassonomia muscolare per un'app svolge due funzioni diverse. La prima è descrittiva: elenca le parti del corpo che l'utente può allenare, filtrare e sommare nel volume settimanale. La seconda è predittiva: collega ogni esercizio alla parte che lavora di più. La prima dipende dall'anatomia, che è stabile; la seconda dipende da misure, che spesso non distinguono tra porzioni dello stesso muscolo. Tenere separati i due livelli permette di avere un catalogo completo senza promettere all'utente più di quanto la ricerca sappia.

Le suddivisioni del catalogo esistono davvero. Il gran pettorale è «tipicamente composto da una parte clavicolare, sternocostale e addominale», anche se solo il 63,75% dei campioni da cadavere presenta la struttura tipica [[anatomical-variations-of-the-pectoralis-major-muscle-notes-on-their-impact-on-pe]]. Il deltoide ha tre parti anatomiche, ma l'EMG suggerisce almeno sette gruppi di fibre coordinati in modo indipendente [[deltoid-muscle-wikipedia]], e il quadricipite, «notoriamente» di quattro capi, nelle dissezioni ne conta fino a nove [[muscolo-quadricipite-femorale-wikipedia]]. Qualunque tassonomia da app è quindi una semplificazione: il livello giusto è quello utile all'allenamento, non il più ricco. Il caso del petto mostra perché i livelli vanno distinti. I tre fasci esistono, ma l'unico studio cronico sul pec deck trova crescita uguale di fascio clavicolare (+17-18%) e sternocostale (+21%) [[pectoralis-clavicular-and-sternocostal-thicknesses-increase-similarly-in-respons]]: il fascio resta nel catalogo, ma il pec deck non viene attribuito a nessuna zona.

### 1.2 I 17 gruppi proposti

| Gruppo (app) | Sotto-muscoli nel catalogo | Attribuibile agli esercizi? |
|---|---|---|
| Petto | Petto alto, centrale, basso | Solo «alto» nelle spinte inclinate 30-45°; «basso» mai misurato |
| Spalle | Deltoide anteriore, laterale, posteriore; Cuffia dei rotatori | Anteriore e laterale sì (EMG); posteriore incerto |
| Dorsali | Gran dorsale, Grande rotondo | Gran dorsale come muscolo; grande rotondo non separabile con EMG di superficie |
| Trapezio e romboidi | Trapezio alto, medio, basso; Romboidi | Alto nelle scrollate; medio e basso deboli; romboidi coperti dal trapezio |
| Dentato | Dentato anteriore | Sì (push-up plus) |
| Bicipiti | Capo lungo, Capo breve, Brachiale | Capi no; bicipite contro brachiale sì, a livello di muscolo |
| Tricipiti | Capo lungo, laterale, mediale | Solo capo lungo, negli esercizi sopra la testa |
| Avambracci | Brachioradiale; Flessori; Estensori di polso e dita | Flessori ed estensori nei wrist curl; brachioradiale discordante |
| Addome | Retto, Obliqui, Trasverso | Retto e obliqui sì; alto/basso no; trasverso mai principale |
| Lombari | Erettori spinali, Quadrato dei lombi | Erettori come muscolo; quadrato non misurabile in superficie |
| Glutei | Grande, medio, piccolo | Grande e medio; piccolo non misurabile |
| Quadricipiti | Retto femorale, Vasti | Sì: la divisione più solida |
| Femorali | Bicipite femorale, Semitendinoso, Semimembranoso | Semitendinoso nei leg curl; nelle cerniere nessun capo |
| Adduttori | Grande adduttore; Adduttore lungo e breve | Soprattutto come gruppo; Copenhagen → adduttore lungo |
| Polpacci | Gastrocnemio, Soleo | Gastrocnemio in piedi; mediale/laterale no |
| Tibiali | Tibiale anteriore | Muscolo intero |
| Flessori dell'anca | Ileopsoas, Tensore della fascia lata | Muscoli interi (co-principali nei leg raise) |

### 1.3 Tre scelte di granularità motivate

**I vasti restano uniti.** Dopo lo squat i quattro capi del quadricipite crescono senza differenze tra loro (F = 0,638) [[does-back-squat-exercise-lead-to-regional-hypertrophy-among-quadriceps-femoris-m]], e in 43 soggetti vasto laterale, intermedio e mediale crescono del 10,9-18,6% mentre il retto femorale non cambia [[vastus-lateralis-and-vastus-intermedius-as-predictors-of-quadriceps-femoris-musc]]. Il confine che regge è quello tra retto femorale, biarticolare (attraversa anca e ginocchio), e vasti, monoarticolari. Attribuire il «vasto mediale» a un esercizio significherebbe inventare un dato.

**Il gastrocnemio resta unico.** Un EMG su 20 soggetti trova che le punte in fuori spostano l'attività sul capo mediale e le punte in dentro sul laterale, ma gli autori avvertono che il dato non può prevedere adattamenti diversi [[medial-and-lateral-gastrocnemius-activation-journal-of-strength-and-conditioning]], e in RM i due capi crescono in parallelo [[frontiers-triceps-surae-muscle-hypertrophy-is-greater-after-standing-versus-seat]].

**Il petto basso resta, ma declassato.** Dal punto di vista funzionale «i fasci da considerare sono soltanto 2, in quanto lo sterno-costale e l'addominale compiono le medesime funzioni» [[muscolo-grande-pettorale-wikipedia]]. Nessuno studio raccolto isola il fascio addominale; i tre esercizi attribuiti al petto basso (Croci cavo alto, Dip alle parallele, Push-up inclinati) hanno evidenza debole. Lo stesso criterio esclude dal catalogo i fasci del medio gluteo: un EMG su 15 soggetti trova il fascio posteriore più attivo dell'anteriore, ma in esercizi riabilitativi assenti dal database [[electromyographic-analysis-of-the-three-subdivisions-of-gluteus-medius-during-we]].

Nel JSON il valore `sotto_muscolo: null` significa «nessuna porzione prevale in modo dimostrato», non «dato mancante». È un'informazione, e va mostrata come tale.

## 2. Nomi italiani per l'utente e corrispondenze anatomiche

### 2.1 Regole di denominazione

I nomi mostrati devono essere quelli della palestra italiana («petto alto», «dorsali», «femorali», «polpacci»), mentre il termine anatomico sta nel campo `anatomia`, visibile nella scheda di dettaglio. Quattro regole guidano la scelta:

1. **Nome da palestra solo se corrisponde a una struttura reale**: Petto alto = fascio clavicolare; Deltoide laterale = parte acromiale.
2. **Nessun nome per regioni che non sono unità funzionali**: niente «addome alto/basso», perché il retto si attiva in modo simile nelle due zone in tutti e sei gli esercizi studiati [[efetchfcgi-2]]; niente «capo esterno del bicipite» o «vasto mediale obliquo» come bersaglio.
3. **Niente anglicismi** («lats», «delts», «hamstrings») nella lista; l'equivalente inglese resta nella scheda.
4. **Etichetta «enfasi» quando il sotto-muscolo è una preferenza e non un isolamento**, come «Retto femorale (enfasi)» nella leg extension, dove i vasti crescono comunque [[exercise-selection-differentially-influences-lower-body-regional-muscle-developm]].

Per i ruoli conviene adottare il lessico di ExRx: *target* (principale), *synergist* (secondario che aiuta il movimento), *stabilizer* (muscolo che «si contrae senza movimento significativo per mantenere una postura») [[exrxnet-kinesiology-glossary]]. In italiano: principale, secondario, stabilizzatore.

### 2.2 Corrispondenze

| Nome per l'utente | Nome anatomico italiano | Latino / inglese |
|---|---|---|
| Petto alto / centrale / basso | Gran pettorale, fascio clavicolare / sternocostale / addominale | pars clavicularis / sternocostalis / abdominalis |
| Deltoide anteriore / laterale / posteriore | Deltoide, parte clavicolare / acromiale / spinale | anterior / lateral / posterior deltoid |
| Cuffia dei rotatori | Sovraspinato, infraspinato, piccolo rotondo, sottoscapolare | rotator cuff |
| Gran dorsale · Grande rotondo | M. gran dorsale · M. grande rotondo | latissimus dorsi · teres major |
| Trapezio alto / medio / basso · Romboidi | Trapezio, parte discendente / trasversa / ascendente · romboide maggiore e minore | upper / middle / lower trapezius · rhomboids |
| Dentato anteriore | M. dentato anteriore | serratus anterior |
| Bicipite capo lungo / breve · Brachiale | Bicipite brachiale · m. brachiale | biceps brachii · brachialis |
| Tricipite capo lungo / laterale / mediale | Tricipite brachiale | triceps brachii |
| Brachioradiale · Flessori · Estensori | Brachioradiale; flessori ed estensori del carpo e delle dita | brachioradialis; wrist flexors / extensors |
| Retto femorale · Vasti | Quadricipite femorale | rectus femoris · vasti |
| Bicipite femorale · Semitendinoso · Semimembranoso | Ischiocrurali | hamstrings |
| Grande / medio / piccolo gluteo | Mm. glutei | gluteus maximus / medius / minimus |
| Grande adduttore · Adduttore lungo e breve | Adduttori dell'anca (con pettineo e gracile) | adductor magnus · longus / brevis |
| Gastrocnemio · Soleo | Tricipite della sura | gastrocnemius · soleus |
| Retto dell'addome · Obliqui · Trasverso | Muscoli della parete addominale | rectus abdominis · obliques · transversus |
| Erettori spinali · Quadrato dei lombi | Ileocostale, lunghissimo, spinale, multifido · quadrato dei lombi | erector spinae · quadratus lumborum |
| Tibiale anteriore · Ileopsoas · TFL | M. tibiale anteriore · grande psoas e iliaco · tensore della fascia lata | tibialis anterior · iliopsoas · TFL |

### 2.3 Migrazione dalle 24 etichette attuali e i 27 cambi

La mappa vecchie→nuove etichette è quasi biunivoca: «Schiena» diventa «Dorsali», «Trapezio» diventa «Trapezio e romboidi», «Deltoidi anteriori/laterali/posteriori» diventano i sotto-muscoli di «Spalle». Le etichette «Bicipiti (capo lungo)» e «Bicipiti (capo breve)» restano nel catalogo, ma nessun esercizio le riceve più come sotto-muscolo. «Altro» sparisce: i 9 esercizi che lo usavano ricevono un gruppo reale (flag `corpo_intero` per i movimenti globali).

| Cambio | Esercizi | Evidenza |
|---|---|---|
| Capo del bicipite → bicipite intero | Curl su panca inclinata, Curl alla Scott (discordanti); Bayesian curl ai cavi, Spider curl, Drag curl, Curl concentrato al cavo | Discordante / debole |
| Brachiale → bicipite intero | Curl Zottman | Debole |
| Bicipiti → Dorsali › Gran dorsale | Chin-up | Moderata |
| Schiena → Glutei › Grande gluteo | Stacco da terra (discordante), Rack pull (debole) | — |
| Femorali → Quadricipiti › Vasti | Stacco con trap bar | Discordante |
| Lombari → Femorali / Glutei | Good morning (discordante); Iperestensioni inverse (debole) | — |
| Adduttori → Quadricipiti › Vasti | Squat sumo | Discordante |
| Petto basso → Petto centrale | Panca declinata bilanciere | Discordante |
| Trapezio → Deltoide laterale | Tirata al mento con cavo | Moderata |
| Deltoide posteriore → Cuffia | Extrarotazione ai cavi | Moderata |
| Avambracci → Addome › Obliqui | Suitcase carry | Moderata |
| Altro → gruppo reale | Tibialis raise (Tibiali, moderata); Turkish get-up, Battle rope (Spalle); Kettlebell clean, Kettlebell snatch, Clean con bilanciere (Glutei); Thruster, Burpee, Sled push (Quadricipiti) | Debole salvo tibialis raise |

## 3. Esercizi di spinta: petto, spalle, tricipiti

Le spinte sono i movimenti in cui le mani si allontanano dal busto: panche e croci per il petto, spinte sopra la testa e alzate per le spalle, estensioni del gomito per i tricipiti. Qui la domanda pratica è se l'angolo di spinta o la posizione del braccio spostino il lavoro tra porzioni dello stesso muscolo. La risposta è sì in due casi, l'inclinazione della panca e il braccio sopra la testa per il tricipite, perché entrambi cambiano la linea d'azione o la lunghezza di una porzione. Negli altri casi le prove non distinguono.

### 3.1 Petto: l'inclinazione sposta il lavoro, il pec deck no

Le prove EMG concordano nella direzione. Il fascio clavicolare ha il massimo a 30°, mentre le porzioni media e bassa hanno il massimo a 0° [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]. Con l'HD-EMG (EMG ad alta densità, una griglia di molti elettrodi) il baricentro dell'attività si sposta verso il clavicolare passando dalla piana a 45° [[nonuniform-excitation-of-the-pectoralis-major-muscle-during-flat-and-inclined-be]], e in 13 uomini il gonfiore acuto misurato con ecografia segue lo stesso schema [[non-uniform-excitation-of-pectoralis-major-induced-by-changes-in-bench-press-inc]]. L'unica prova di crescita è un RCT (studio randomizzato controllato) di 8 settimane su 47 uomini non allenati: l'inclinata fa crescere di più lo spessore al 2° spazio intercostale (+0,62 cm, p = 0,003), ma solo in uno dei tre siti misurati [[fdnb1158]].

Il quadro ha limiti precisi. In un altro studio il petto alto differisce tra inclinazioni solo nel tratto centrale della fase concentrica [[influence-of-bench-angle-on-upper-extremity-muscular-activation-during-bench-pre]]. Negli atleti di panca d'élite l'inclinazione non cambia l'EMG del pettorale, mentre il tricipite cala del 58,5-62,6% [[the-effects-of-bench-press-variations-in-competitive-athletes-on-muscle-activity]]. Oltre i 45° sale soprattutto il deltoide anteriore [[shoulder-muscle-activation-of-novice-and-resistance-trained-women-during-variati]]. E il pec deck fa crescere i fasci in modo uniforme. La lettura che tiene insieme questi dati è meccanica: la porzione favorita cambia quando cambia la direzione della spinta rispetto al busto, mentre l'abduzione orizzontale del pec deck carica tutte le fibre lungo la stessa linea.

La panca declinata passa da «Petto basso» a «Petto centrale»: nei bodybuilder il fascio sternocostale lavora in declinata quanto in piana, mentre clavicolare e deltoide anteriore lavorano meno [[full-terms-conditions-of-access-and-use-can-be-found-at]], e nessuno studio misura il fascio addominale. Nella panca piana il petto cresce dalla prima settimana, il tricipite dalla quinta, il bicipite mai [[time-course-for-arm-and-chest-muscle-thickness-changes-following-bench-press-tra]]: tricipiti e deltoide anteriore sono i secondari corretti, non il bicipite.

| Esercizi (esempi) | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Panca piana, Chest manubri, Chest press, Push-up | Petto › Petto centrale | Deltoide anteriore, tricipiti | Moderata (EMG) |
| Panca inclinata, Chest manubri 45° | Petto › Petto alto | Petto centrale, deltoide anteriore, tricipiti | Moderata (imaging, 1 sito su 3) |
| Croci cavi bassi, Croci inclinata | Petto › Petto alto | Deltoide anteriore | Debole (fibre) |
| Croci pec deck | Petto › nessuna porzione | Deltoide anteriore | Debole (crescita uniforme) |
| Panca declinata | Petto › Petto centrale | Petto basso, tricipiti | Discordante |
| Croci cavo alto, Dip alle parallele, Push-up inclinati | Petto › Petto basso | Petto centrale, tricipiti | Debole (solo fibre) |
| Pullover manubrio | Petto › Petto centrale, co-principale gran dorsale | Tricipite capo lungo, grande rotondo | Discordante |

Il pullover va al petto con il gran dorsale come co-principale: con il bilanciere il pettorale è più attivo, mentre il pulldown a braccia tese dà più dorsale e tricipite [[comparison-of-electromyographic-activity-during-barbell-pullover-and-straight-ar]].

### 3.2 Spalle: il deltoide laterale regge, il posteriore meno

Il deltoide laterale lavora al 30,3% della MVIC (massima contrazione isometrica volontaria, usata come riferimento 100%) nell'alzata laterale, contro il 5% della panca e il 3,4% delle croci; la spinta sopra la testa porta il deltoide anteriore al 33,3% [[different-shoulder-exercises-affect-the-activation-of-deltoid-portions-in-resist]]. La spinta davanti alla testa favorisce il deltoide anteriore (ES = 1,03), quella dietro la nuca sposta il lavoro su posteriore, trapezio alto e tricipite [[high-density-surface-electromyography-excitation-in-front-vs-back-overhead-press]]. Ruotare l'omero all'interno durante l'alzata laterale sposta il picco su deltoide posteriore, trapezio alto e tricipite [[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-c]]: l'attribuzione dipende da un dettaglio esecutivo. Il dato scomodo riguarda l'alzata posteriore con manubri, dove in 14 uomini allenati l'attività media è maggiore nel deltoide laterale (24,47%) che nel posteriore [[the-effects-of-handgrip-and-range-of-motion-variations-on-muscle-activity-in-dif]]. Per questo «Reverse fly» è discordante, mentre il reverse pec deck resta al posteriore con evidenza moderata.

Due righe cambiano gruppo. La tirata al mento con cavo passa da «Trapezio» a «Deltoide laterale», perché allargando la presa crescono deltoide e trapezio e cala il bicipite [[effect-of-grip-width-on-electromyographic-activity-during-the-upright-row-abstra]]. L'extrarotazione ai cavi passa a «Cuffia dei rotatori»: con EMG intramuscolare (elettrodi ad ago, che raggiungono i muscoli profondi), la rotazione esterna da decubito laterale porta infraspinato e piccolo rotondo al 62% e 67% della MVIC [[electromyographic-analysis-of-the-rotator-cuff-and-deltoid-musculature-during-co]]. È moderata, non forte: misura impegno, non crescita.

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Military press, Lento avanti, Shoulder press, Arnold, Kettlebell press | Spalle › Deltoide anteriore | Deltoide laterale, tricipiti, trapezio alto | Moderata |
| Alzate frontali | Spalle › Deltoide anteriore | Petto alto, deltoide laterale | Moderata |
| Lateral raises, Alzate laterali ai cavi, Tirata al mento con cavo | Spalle › Deltoide laterale | Deltoide anteriore, trapezio alto, cuffia | Moderata |
| Lateral machine | Spalle › Deltoide laterale | Trapezio alto, cuffia | Debole |
| Reverse pec deck | Spalle › Deltoide posteriore | Trapezio medio, romboidi | Moderata |
| Reverse fly | Spalle › Deltoide posteriore | Deltoide laterale, trapezio medio, romboidi | Discordante |
| Face pull | Spalle › Deltoide posteriore | Trapezio medio e basso, romboidi, cuffia | Debole |
| Extrarotazione ai cavi | Spalle › Cuffia dei rotatori | Deltoide posteriore | Moderata |

### 3.3 Tricipiti: solo il capo lungo è attribuibile

Il capo lungo del tricipite è biarticolare: attraversa spalla e gomito, e con il braccio sopra la testa lavora allungato. In uno studio con RM su 21 adulti, un braccio per condizione per 12 settimane, l'estensione sopra la testa ha fatto crescere il capo lungo del 28,5% contro il 19,6% del braccio neutro (d = 0,61), anche con carichi inferiori del 34-39% [[full-article-triceps-brachii-hypertrophy-is-substantially-greater-after-elbow-ex]]. Lo stesso studio smonta l'etichetta opposta: anche con il braccio neutro il capo che cresce di più resta il lungo, e i capi laterale e mediale crescono più sopra la testa che nel pushdown. Il pushdown non «colpisce il capo laterale»; fa crescere meno tutto il tricipite. Il capo mediale, profondo, non è nemmeno registrabile con elettrodi di superficie.

| Esercizi | Principale › sotto-muscolo | Evidenza |
|---|---|---|
| Overhead extension (cavo) | Tricipiti › Capo lungo | **Forte (RM)** |
| French press manubrio, Overhead a un braccio, con elastico | Tricipiti › Capo lungo | Moderata (estrapolazione) |
| Pushdown (corda, barra, singolo), Panca presa stretta | Tricipiti › nessun capo | Moderata |
| Kickback, Dip, Skull breaker, JM press | Tricipiti › nessun capo | Debole |

## 4. Esercizi di tirata: dorsale, trapezio, romboidi, deltoide posteriore, bicipiti, avambracci

Nelle tirate le mani si avvicinano al busto: dall'alto (lat machine, trazioni), di fronte (rematori), oppure con il solo gomito (curl). Gli atleti attribuiscono grande importanza alla presa, convinti che larghezza e orientamento delle mani cambino il muscolo allenato. Le prove dicono che la presa cambia soprattutto i secondari, che l'apertura dei gomiti nei rematori è la sola regola con qualche sostegno, e che nel braccio la differenza dimostrata è tra muscoli, non tra capi.

### 4.1 Tirate verticali: la presa cambia i secondari

In 40 uomini allenati, sette varianti di lat machine (presa, larghezza, inclinazione del busto) non hanno cambiato l'attivazione del gran dorsale; è salito solo il deltoide posteriore, con presa larga prona e busto inclinato di 30° [[electromyographic-analysis-of-back-muscle-activation-during-lat-pulldown-exercis]]. Trazioni prone e supine danno lo stesso dorsale (117-130% MVIC); il chin-up aumenta bicipite e pettorale, la trazione prona il trapezio basso [[surface-electromyographic-activation-patterns-and-journal-of-strength-and-condit]]. Valori oltre il 100% della «massima» mostrano anche quanto la normalizzazione cambi la scala da studio a studio. La lat machine davanti al viso dà più dorsale della versione dietro la nuca nella discesa [[high-density-electromyography-excitation-in-front-vs-back-lat-pull-down-prime-mo]], e una revisione narrativa del 2026 su 23 studi indica la traiettoria anteriore come l'unica configurazione costantemente associata a più dorsale [[electromyographic-analysis-of-latissimus-dorsi-activation-during-common-resistan]]. Il chin-up passa quindi da «Bicipiti» a «Dorsali › Gran dorsale»: il bicipite lavora molto (78-96% MVIC), ma il motore resta l'estensione e adduzione della spalla.

### 4.2 Rematori: la regola dei gomiti

Con HD-EMG la presa stretta al pulley aumenta il gran dorsale del 23,7%; la presa larga aumenta il trapezio (alto, medio e basso) del 17-19% e il deltoide laterale del 19,8%, pur con un carico più leggero [[high-density-surface-electromyography-excitation-of-prime-movers-in-the-narrow-v]]. Retrarre volontariamente le scapole non cambia trapezio medio e romboidi, e le varianti producono solo «piccoli cambiamenti» [[variations-in-muscle-activation-levels-during-traditional-latissimus-dorsi-weigh]]. Il rematore inverso dà il dorsale più alto con il carico lombare più basso [[comparison-of-different-rowing-exercises-trunk-muscle-activation-and-lumbar-spin]]. La regola operativa è: **gomiti vicini al busto → gran dorsale; gomiti larghi (60-90°) → trapezio medio e romboidi co-principali**. Poggia su un solo studio ad alta densità più dati concordanti sull'angolo di abduzione, quindi resta al massimo «moderata»; il file la codifica come nota sui rematori e propone un esercizio nuovo, «Pulley barra larga» (trapezio medio, co-principali romboidi e gran dorsale, debole).

Gli esercizi scapolari hanno picchi più specifici. La scrollata dà il massimo del trapezio alto [[surface-electromyographic-analysis-of-exercises-for-the-trapezius-and-serratus-a]], mentre prone row e prone cobra massimizzano il basso [[selective-recruitment-of-the-lower-fibers-of-the-trapezius-muscle-pubmed]]. Il push-up plus porta il dentato anteriore fino al 123% MVIC con un rapporto trapezio/dentato sotto 0,2 [[relative-balance-of-serratus-anterior-and-upper-trapezius-muscle-activity-during]]. Ma in otto varianti di retrazione «nessun esercizio ha attivato una particolare parte» del trapezio più degli altri [[kinetic-chain-influences-on-upper-and-lower-trapezius-muscle-activation-during-e]]: Kelso shrug, Face pull e Y raise restano deboli.

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Lat machine, Trazioni (prona, neutra), Chin-up | Dorsali › Gran dorsale | Grande rotondo, trapezio basso, romboidi, bicipiti, brachiale | Moderata |
| Rematore bilanciere, manubrio, Pulley basso | Dorsali › Gran dorsale | Trapezio medio, romboidi, deltoide posteriore, bicipiti | Moderata (nota gomiti) |
| T-bar, Low row, Kettlebell rematore, rematori a macchina | Dorsali › Gran dorsale | Come sopra | Debole |
| Pulldown a braccia tese, Pullover ai cavi | Dorsali › Gran dorsale | Grande rotondo, tricipite capo lungo | Moderata |
| Shrugs (manubri, bilanciere, macchina) | Trapezio › Trapezio alto | Trapezio medio, flessori del polso | Moderata |
| Push-up plus, Serratus punch | Dentato › Dentato anteriore | Petto centrale, deltoide anteriore | Moderata |
| Kelso shrug, Y raise | Trapezio › medio / basso | Romboidi | Debole |

### 4.3 Bicipiti, brachiale, brachioradiale: i capi escono, i muscoli restano

I flessori del gomito sono tre: bicipite (che attraversa anche la spalla), brachiale e brachioradiale. La credenza diffusa è che il curl inclinato, con il braccio dietro il busto, colpisca il capo lungo e lo Scott il capo breve. Quattro studi di crescita la mettono alla prova:

- curl inclinato contro Scott in 38 donne (ecografia): cresce in modo significativo solo la regione distale del gruppo Scott, ma senza interazione gruppo × regione (p = 0,367) [[regional-hypertrophy-the-effect-of-exercises-at-long-and-short-muscle-lengths-in]];
- Scott contro Bayesian al cavo in 15 soggetti: crescita uguale in tutte le regioni di bicipite e brachiale [[comparison-between-shoulder-flexed-and-extended-positions-in-elbow-flexion-resis]];
- spalla neutra contro estesa in 24 soggetti: il fattore di Bayes favorisce l'assenza di differenze [[frontiers-the-effects-of-shoulder-extension-angle-on-elbow-flexor-hypertrophy-in]];
- curl inclinato contro Scott con RM su 21 soggetti per 12 settimane: il bicipite cresce di più con l'inclinato (+22,1% contro +18,9%, g = 0,33), brachiale (+21,1% contro +17,1%) e brachioradiale (+17,6% contro +13,5%) con lo Scott, e la crescita totale dei flessori è uguale [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]].

Nessuno dei quattro misura separatamente capo lungo e capo breve. La differenza dimostrata è tra muscoli: braccio dietro il corpo, un po' più bicipite; braccio davanti, più brachiale e brachioradiale. Da qui 7 dei 27 cambi: sei curl perdono il capo (lungo o breve) e lo Zottman perde il brachiale; nei curl a braccio avanti brachiale e brachioradiale vanno in testa ai secondari. Scott e inclinato sono discordanti perché i due studi di imaging leggono in modo opposto la posizione della spalla.

Sulla presa, l'EMG contraddice la convenzione. La supinazione aumenta il bicipite del 19% rispetto alla presa prona e del 12% rispetto alla neutra, ma anche il brachioradiale è più attivo in supinazione, di appena il 5-6% [[biceps-brachii-and-brachioradialis-excitation-in-biceps-curl-exercise-differen-2]]. Il reverse curl e l'hammer curl «colpiscono il brachioradiale» soprattutto perché tolgono lavoro al bicipite; in eccentrica il brachioradiale può superare il bicipite [[effects-of-grip-variation-on-biceps-brachii-and-brachioradialis-electromyographi]]. Restano discordanti, e il brachiale non è comunque registrabile in superficie. Per i muscoli dell'avambraccio la rotazione cambia l'attività dei singoli flessori ed estensori del polso [[effects-of-forearm-rotation-on-wrist-flexor-and-extensor-muscle-activities-journ]], ma non esistono studi di crescita: wrist curl e reverse wrist curl sono moderati per anatomia univoca, farmer walk e prese statiche deboli.

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Curl bilanciere dritto, Curl EZ | Bicipiti › nessun capo | Brachiale, brachioradiale | **Forte** (muscolo intero) |
| Curl manubri, ai cavi, con elastico | Bicipiti › nessun capo | Brachiale, brachioradiale | Moderata |
| Curl su panca inclinata, Curl alla Scott | Bicipiti › nessun capo | Brachiale, brachioradiale | Discordante |
| Bayesian, Spider, Drag, Concentrato, Zottman | Bicipiti › nessun capo | Brachiale, brachioradiale | Debole |
| Hammer curl | Bicipiti › Brachiale | Brachioradiale, bicipiti | Discordante |
| Reverse curl | Avambracci › Brachioradiale | Brachiale, estensori, bicipiti | Discordante |
| Wrist curl / Reverse wrist curl | Avambracci › Flessori / Estensori | — | Moderata |
| Farmer walk | Avambracci › Flessori | Trapezio alto, obliqui, quadrato dei lombi | Debole |

## 5. Esercizi per gli arti inferiori: quadricipiti, femorali, glutei, adduttori, polpacci

Gli arti inferiori sono la zona con più studi di crescita misurata, e quindi quella in cui la granularità è meglio giustificata. Il meccanismo ricorrente è la biarticolarità: un muscolo che attraversa due articolazioni cambia lunghezza, e quindi stimolo, a seconda della posizione dell'altra articolazione. È anche la zona in cui la definizione di «principale» decide più righe, perché squat, stacchi e hip thrust coinvolgono molti muscoli insieme.

### 5.1 Quadricipiti: retto femorale contro vasti

È la divisione regionale con più repliche indipendenti. Lo squat completo e il mezzo squat fanno crescere gli estensori del ginocchio del 4,9% e 4,6% in RM, mentre retto femorale e femorali non cambiano [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-abs]]; in ecografia su 36 soggetti il retto femorale non cresce in nessun punto [[inhomogeneous-quadriceps-femoris-hypertrophy-in-medicine-science-in-sports-exerc]]. All'inverso, la leg extension eccentrica fa crescere il retto femorale del 7,3% contro il 2,9-3,7% dei vasti [[singlejoint-eccentric-knee-extension-training-preferentially-trains-the-rectus-f]], con lo schienale reclinato (anca a 40° invece di 90°) il retto femorale cresce di più [[full-article-the-effects-of-hip-flexion-angle-on-quadriceps-femoris-muscle-hyper]], e in soggetti allenati la leg extension favorisce il retto femorale e la leg press il vasto laterale [[exercise-selection-differentially-influences-lower-body-regional-muscle-developm]]. Il meccanismo è semplice: nello squat il retto femorale si accorcia all'anca mentre si allunga al ginocchio e resta a lunghezza quasi costante; nella leg extension l'anca è ferma.

Il limite è un gradino più in basso. Nella leg extension il retto femorale cresce del 17%, ma anche il vasto laterale del 10-11% [[regional-and-muscle-specific-adaptations-in-knee-extensor-hypertrophy-using-flyw]]: la riga è moderata, con etichetta «enfasi». Lo squat bilanciere è invece forte come «vasti», perché la prova riguarda proprio l'assenza di crescita del retto femorale. Lo squat profondo aggiunge crescita di grande gluteo (+6,7%) e adduttori (+6,2%) rispetto al mezzo squat (+2,2% e +2,7%) [[squats-are-secretly-an-adductor-exercise-stronger-by-science]], e i modelli indicano il grande adduttore come estensore d'anca importante in fondo al movimento [[hip-adductor-muscle-forces-during-strength-medicine-science-in-sports-exercise]]: grande adduttore è secondario fisso degli squat, i femorali no.

### 5.2 Femorali: ginocchio contro anca

I femorali estendono l'anca e flettono il ginocchio. La regola dimostrata è articolare. Nella flessione del ginocchio la RM acuta (aumento del segnale T2, un indice dell'uso del muscolo) mostra che il leg curl carica semitendinoso (+60-69%) e capo breve del bicipite femorale (+41-71%) [[mri-based-regional-muscle-use-during-hamstring-strengthening-exercises-in-elite]], e il leg curl eccentrico carica tutto il semitendinoso [[nonuniform-changes-in-mri-measurements-of-the-thigh-muscles-after-two-hamstring]]. Nel Nordic l'HD-EMG dà il semitendinoso molto sopra il capo lungo (d = 1,06) [[regiondependent-hamstrings-activity-in-nordic-hamstring-exercise-and-stiffleg-de]]. Il leg curl da seduti fa crescere più di quello da proni l'intero gruppo (+14% contro +9%) e i biarticolari, ma non il capo breve [[greater-hamstrings-muscle-hypertrophy-but-similar-damage-protection-after-traini]]. Leg curl e Nordic vanno quindi al semitendinoso, con evidenza moderata.

Nelle cerniere d'anca le prove non convergono. L'estensione d'anca è l'unico esercizio con prevalenza EMG del bicipite femorale [[highdensity-electromyography-activity-in-various-hamstring-exercises-hegyi-2019]], e in un RCT con RM fa crescere il capo lungo più del Nordic (d = 1,03) [[impact-of-the-nordic-hamstring-and-hip-extension-exercises-on-hamstring-architec]]. Ma nello stacco a gambe tese la differenza tra semitendinoso e capo lungo è trascurabile (d = 0,19) [[regiondependent-hamstrings-activity-in-nordic-hamstring-exercise-and-stiffleg-de]], la revisione sugli stacchi dà il semitendinoso solo «leggermente» sopra [[electromyographic-activity-in-deadlift-exercise-and-its-variants-a-systematic-re]], e nel Nordic i picchi di forza modellati coincidono con EMG bassa di capo lungo e semimembranoso [[muscle-forces-and-fascicle-behavior-during-three-hamstring-exercises-van-hooren]]. Infine, la distribuzione della crescita tra i capi «varia molto tra individui» [[individual-distribution-of-muscle-hypertrophy-among-hamstring-muscle-heads-addin]]. L'unico studio di crescita riguarda l'iperestensione a 45°, non lo stacco: Romanian deadlift e stacco a gambe tese vanno ai femorali senza capo, evidenza debole.

### 5.3 Glutei e stacchi: il motore primario

L'hip thrust è la dimostrazione più chiara che l'EMG non decide la crescita. La revisione sistematica (12 studi) trova grande gluteo più attivo che nello squat [[barbell-hip-thrust-muscular-activation-and-performance-a-systematic-review-pmc]]. L'RCT con RM su 34 soggetti per 9 settimane trova invece crescita dei glutei simile, e l'EMG della prima seduta prevede male la crescita (r da −0,03 a 0,50 nelle diverse regioni); lo squat in più fa crescere quadricipiti e adduttori [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]. La meta-analisi sulla crescita del grande gluteo conferma che hip thrust, squat completo, leg press ed estensioni d'anca funzionano tutti [[frontiers-the-impact-of-resistance-training-on-gluteus-maximus-hypertrophy-a-sys]]. L'hip thrust resta «Glutei › Grande gluteo», ma discordante.

Lo stacco da terra passa da «Schiena» a «Glutei › Grande gluteo», ed è la decisione più contestabile della mappa. La revisione EMG conclude che erettori spinali e quadricipiti sono più attivi di grande gluteo e bicipite femorale, ma non riuscì a fare una meta-analisi per l'eterogeneità della normalizzazione [[electromyographic-activity-in-deadlift-exercise-and-its-variants-a-systematic-re]]. Se «principale» vuol dire «più attivo all'EMG», lo stacco diventa un esercizio lombare. Se vuol dire «muscolo che produce il movimento», è un esercizio di glutei: gli erettori lavorano in isometria per tenere ferma la colonna, cioè sono *stabilizer* nel senso di ExRx [[exrxnet-kinesiology-glossary]], mentre il momento che solleva il bilanciere è l'estensione d'anca. Per un utente che costruisce glutei e femorali la seconda definizione orienta meglio; la riga resta discordante perché nessuno dei due lati ha dati di crescita. Una revisione critica del 2026 aggiunge che le etichette «squat» e «stacco» nascondono soluzioni di movimento diverse e che dorsale e trapezio sono quasi mai misurati negli stacchi [[beyond-exercise-labels-a-critical-review-of-constraint-and-phase-dependent-biome]]. Lo stacco con trap bar va ai vasti, sempre discordante: rispetto al bilanciere il bicipite femorale lavora molto meno [[electromyographic-comparison-of-barbell-deadlift-journal-of-strength-and-conditi]].

Per il medio gluteo il massimo è l'abduzione in decubito laterale (81% MVIC), contro il 38-40% del clam [[gluteal-muscle-activation-during-common-therapeutic-exercises-abstract-europe-pm]]; la abductor machine da seduti non è mai stata studiata direttamente ed è debole.

### 5.4 Adduttori e polpacci

Gli adduttori crescono soprattutto con la profondità dello squat, non con la larghezza. Il passo sumo aumenta l'EMG di vasto laterale e adduttore lungo in 10 bodybuilder [[the-activation-of-gluteal-thigh-and-lower-back-muscles-in-different-squat-variat]], ma senza dati di crescita: lo squat sumo passa da «Adduttori» a «Quadricipiti › Vasti» (discordante), con grande adduttore e adduttore lungo come primi secondari. Il Copenhagen plank va all'adduttore lungo (moderata), con EMG degli adduttori +108% [[the-neuromuscular-effects-of-the-copenhagen-adductor-exercise-a-systematic-revie]]; adductor machine, adduzioni ai cavi e cossack squat restano deboli.

Per i polpacci la RM dà una sola divisione solida. Il calf in piedi fa crescere il gastrocnemio laterale del 12,4% contro l'1,7% da seduti, il mediale del 9,2% contro lo 0,6%; il soleo cresce poco e in modo simile (+2,1% contro +2,9%, p = 0,41) [[frontiers-triceps-surae-muscle-hypertrophy-is-greater-after-standing-versus-seat]]. Il calf seduto esclude il gastrocnemio, ma non fa crescere il soleo meglio: resta al soleo, il muscolo che lavora, con evidenza moderata e una nota esplicita.

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Squat bilanciere | Quadricipiti › Vasti | Grande gluteo, grande adduttore, soleo, erettori | **Forte (RM)** |
| Front squat, Hack squat, Leg press, Affondi, Bulgarian | Quadricipiti › Vasti | Grande gluteo, grande adduttore (+ retto femorale in leg press, hack) | Moderata |
| Leg extension (anche a una gamba) | Quadricipiti › Retto femorale | Vasti | Moderata (imaging) |
| Squat sumo, Stacco con trap bar | Quadricipiti › Vasti | Grande adduttore, grande gluteo, femorali | Discordante |
| Seated / Lying leg curl, Nordic | Femorali › Semitendinoso | Bicipite femorale, semimembranoso, gastrocnemio | Moderata (imaging) |
| Romanian deadlift, Stacco a gambe tese | Femorali › nessun capo | Grande gluteo, grande adduttore, erettori | Debole |
| Good morning, Kettlebell swing | Femorali › nessun capo | Erettori, grande gluteo | Discordante |
| Stacco da terra, Hip thrust, Affondi indietro | Glutei › Grande gluteo | Erettori/femorali, grande adduttore, vasti | Discordante |
| Glute bridge, Step-up | Glutei › Grande gluteo | Femorali, vasti, medio gluteo | Moderata |
| Abductor machine, Abduzioni | Glutei › Medio gluteo | Piccolo gluteo, TFL | Debole |
| Copenhagen plank | Adduttori › Adduttore lungo | Obliqui, medio gluteo | Moderata |
| Calf in piedi | Polpacci › Gastrocnemio | Soleo | **Forte (RM)** |
| Calf al Smith, su gradino, con manubri, Donkey | Polpacci › Gastrocnemio | Soleo | Moderata |
| Sitting calf, Calf seduto con manubri | Polpacci › Soleo | Gastrocnemio | Moderata (con avvertenza) |

## 6. Core: addome, obliqui, erettori spinali

Il core comprende i muscoli che flettono, ruotano e stabilizzano il tronco: retto dell'addome, obliqui esterno e interno, trasverso, erettori spinali e quadrato dei lombi. A differenza degli arti, qui le fonti raccolte non contengono un solo studio di crescita: tutto è EMG. La tassonomia granulare serve quindi soprattutto a dire che cosa non va diviso.

### 6.1 Retto dell'addome: un solo muscolo

In nessuno di sei esercizi addominali c'è differenza significativa tra retto alto e retto basso [[efetchfcgi-2]]. Roll-out e pike danno i valori più alti di retto e obliqui, con i paravertebrali lombari sotto il 10% MVIC [[efetchfcgi]]; il crunch è tra i migliori per il retto e i sit-up alzano molto il retto femorale [[an-electromyographic-analysis-of-commercial-and-common-abdominal-exercises-impli]]. Crunch, cable crunch, crunch alla macchina e ab wheel vanno al retto con evidenza moderata: più studi concordano sul *quale* muscolo, nessuno misura la crescita.

### 6.2 Leg raise: il retto stabilizza, l'ileopsoas muove

Con EMG intramuscolare lo psoas lavora al 15-35% della contrazione massima nei sit-up, contro meno del 10% nel curl-up [[quantitative-intramuscular-myoelectric-activity-of-lumbar-portions-of-psoas-and]]. Knee raise appeso e crunch inverso inclinato massimizzano retto e obliqui ma alzano molto anche il retto femorale [[electromyographic-analysis-of-traditional-and-nontraditional-abdominal-exercises]]. Nei sollevamenti delle gambe il retto resta principale per uso pratico, perché è il bersaglio dell'utente, ma l'ileopsoas è co-principale (campo `co_principale`): è lui a muovere il femore, mentre il retto tiene fermo il bacino. Leg raises resta discordante.

### 6.3 Obliqui, trasverso, quadrato dei lombi

Il plank laterale supera il 45% MVIC in obliquo esterno e medio gluteo [[electromyographic-analysis-of-core-trunk-hip-and-thigh-muscles-during-9-rehabili]]. Il suitcase carry aumenta retto e obliquo esterno dal lato del peso [[the-quantification-of-muscle-activation-during-the-loaded-carry-movement-patte-2]], e passa quindi da «Avambracci» ad «Addome › Obliqui». Nello yoke walk il quadrato dei lombi compensa la forza insufficiente degli abduttori d'anca [[comparison-of-different-strongman-events-trunk-muscle-activation-and-lumbar-spin]], ma è profondo e quasi mai misurato: resta secondario. Il trasverso non è principale in nessun esercizio: non si misura in superficie, e nei modelli di stabilità «non c'è una ragione meccanica» per isolarlo, perché il bracing (contrazione globale della parete) stabilizza più del risucchio addominale [[quantification-of-lumbar-stability-by-using-2-different-abdominal-activation-str]].

### 6.4 Erettori

Gli erettori sono principali solo dove muovono la colonna: Hyperext, Back extension 45° e Bird dog (moderata), Superman (debole). Nelle cerniere d'anca sono stabilizzatori; per questo il good morning passa ai femorali e le iperestensioni inverse, con busto fermo e anca che si estende, ai glutei. Con l'anca flessa a 40° alla sedia romana il bicipite femorale lavora meno [[effect-of-pelvic-stabilization-and-hip-position-on-trunk-extensor-activity-durin]], e la nota del file lo traduce: schiena che si arrotonda, erettori; colonna neutra, glutei e femorali.

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Crunch, Cable crunch, Crunch inverso, Ab wheel | Addome › Retto | Obliqui (gran dorsale nell'ab wheel) | Moderata |
| Hanging knee raise, Toes to bar | Addome › Retto, co-principale ileopsoas | Obliqui, retto femorale | Moderata |
| Leg raises | Addome › Retto, co-principale ileopsoas | Retto femorale, obliqui | Discordante |
| Plank | Addome › nessuna porzione | Trasverso, grande gluteo | Moderata |
| Plank laterale, Suitcase carry, Bicicletta | Addome › Obliqui | Quadrato dei lombi, medio gluteo | Moderata |
| Russian twist, Woodchopper, Pallof, Windmill | Addome › Obliqui | Retto, trasverso | Debole |
| Dragon flag, Hollow, Dead bug | Addome › Retto | Obliqui, ileopsoas | Debole |
| Hyperext, Back extension 45°, Bird dog | Lombari › Erettori | Grande gluteo, femorali | Moderata |
| Superman | Lombari › Erettori | Grande gluteo | Debole |

## 7. Dove l'evidenza è debole o discordante

### 7.1 Perché l'EMG non basta

L'EMG di superficie dice quali muscoli lavorano, non quanto cresceranno. Le ragioni sono quattro. Primo, l'ampiezza non è forza: un muscolo può attivarsi molto indipendentemente dalla forza prodotta, che dipende anche da lunghezza e velocità delle fibre, e le conclusioni tratte dal confronto delle ampiezze tra esercizi sono «spesso infondate» [[interpreting-signal-amplitudes-in-surface-electromyography-studies-in-sport-an-2]]. Secondo, la normalizzazione sulla MVIC vale solo per contrazioni isometriche nella stessa posizione; le revisioni su stacchi e glutei lamentano criteri disomogenei, e quella sul grande gluteo ammette che almeno 16 varianti raggiungono livelli simili «forse per la grande variabilità dei metodi di normalizzazione» [[gluteus-maximus-activation-during-common-strength-and-hypertrophy-exercises-a-sy]]. Terzo, il cross-talk (segnale dei muscoli vicini captato dall'elettrodo) e i muscoli profondi falsano i confronti tra regioni: brachiale, tricipite mediale, romboidi, piccolo gluteo, trasverso e quadrato dei lombi non sono registrabili in modo affidabile. Quarto, una coppia di elettrodi campiona una zona piccola di muscoli grandi e pennati, proprio quelli (petto, deltoide, dorsale) in cui si vorrebbero distinguere le porzioni. Una seconda revisione conclude che l'ampiezza EMG acuta non è un predittore validato della crescita [[longing-for-a-longitudinal-proxy-acutely-measured-surface-emg-amplitude-is-not-a]].

L'argomento opposto merita una risposta. L'EMG è l'unica misura disponibile per la maggior parte dei 250 esercizi, e alcuni schemi si ripetono tra laboratori. Per questo resta la prova di riferimento per dire *quale* muscolo lavora. Ma dieci studi che replicano la stessa misura non validata producono precisione, non validità. Nei casi in cui l'EMG è stata messa alla prova contro la crescita misurata, ha sbagliato o sopravvalutato la differenza:

| Previsione dall'EMG | Esito con RM o ecografia |
|---|---|
| Hip thrust > squat per il gluteo | Crescita del gluteo simile [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| Gluteo meno attivo sotto il parallelo | Lo squat profondo fa crescere di più gluteo e adduttori [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-abs]] |
| Fasci del pettorale reclutati in modo diverso | Pec deck: crescita uniforme dei fasci [[pectoralis-clavicular-and-sternocostal-thicknesses-increase-similarly-in-respons]] |
| Spalla estesa = capo lungo del bicipite | Nessuna differenza regionale [[comparison-between-shoulder-flexed-and-extended-positions-in-elbow-flexion-resis]] |
| Calf seduto = soleo | Il soleo non cresce più che in piedi [[frontiers-triceps-surae-muscle-hypertrophy-is-greater-after-standing-versus-seat]] |

Dove la granularità regge (quadricipiti, polpacci, capo lungo del tricipite), regge perché c'è la risonanza. Per questo la mappa non porta mai a «forte» un'attribuzione basata solo sull'EMG.

### 7.2 Le 15 righe discordanti, raggruppate per causa

| Causa | Righe | Lettura adottata |
|---|---|---|
| EMG o imaging contro crescita misurata | Hip thrust, Curl su panca inclinata, Curl alla Scott | Gluteo principale; per i curl nessun capo |
| Definizione di «principale» (motore contro più attivo) | Stacco da terra, Stacco con trap bar, Good morning, Kettlebell swing, Affondi indietro | Motore primario; lo stabilizzatore tra i secondari |
| Studi EMG in conflitto | Panca declinata, Reverse fly, Hammer curl, Reverse curl | Porzione più prudente o muscolo intero |
| Motore diverso dal bersaglio dell'utente | Leg raises, Pullover manubrio | Co-principali |
| Spostamento EMG senza dati di crescita | Squat sumo | Principale per meccanica, nota sull'esecuzione |

### 7.3 Debolezze strutturali e lacune

Gli studi riguardano quasi sempre 7-30 giovani uomini, non allenati negli studi di imaging e spesso bodybuilder in quelli EMG; gli studi di crescita durano 8-12 settimane. L'esperienza cambia i risultati, come mostra la scomparsa delle differenze di inclinazione negli atleti d'élite. L'esecuzione cambia l'attivazione più del nome dell'esercizio: instabilità e vibrazione nel bulgarian split squat alzano l'EMG senza cambiare il bersaglio [[muscle-activity-of-bulgarian-squat-effects-of-additional-vibration-suspension-an]]. Mancano del tutto studi di crescita su hack squat, affondi, macchine per abduttori e adduttori, avambracci e dorsale per tipo di presa; l'ecografia automatizzata del petto è promettente ma per ora solo metodologica [[automated-analysis-of-pectoralis-major-thickness-in-pec-fly-exercises-evolving-f]]. Le 113 righe deboli non sono quindi un fallimento della mappa: sono la descrizione corretta di esercizi che nessuno ha studiato, e vanno mostrate come attribuzioni «per analogia» con l'esercizio più vicino.

## 8. Regole di classificazione per il database degli esercizi

### 8.1 Le regole

**R1. Principale = motore primario.** È il muscolo che produce il momento articolare che definisce il movimento. Gli stabilizzatori isometrici (erettori negli stacchi, retto dell'addome nei leg raise e nel push-up) vanno tra i secondari anche quando hanno l'EMG più alta.

**R2. Sotto-muscolo solo se le prove separano le porzioni.** Serve uno studio di crescita (RM o ecografia) su quell'esercizio o su uno meccanicamente quasi identico, oppure almeno due-tre studi EMG concordanti con una ragione meccanica (biarticolarità, direzione delle fibre, rotazione dell'omero). Oggi passano il test: petto alto in inclinata, capo lungo sopra la testa, retto femorale in leg extension, vasti nello squat, gastrocnemio in piedi, deltoide laterale nelle alzate, semitendinoso nei leg curl, trapezio alto nelle scrollate, cuffia nelle extrarotazioni.

**R3. Default `null`.** Se il test non è superato, il sotto-muscolo resta vuoto e l'app mostra «tutto il muscolo».

**R4. Scala dell'evidenza, con `tipo_evidenza` sempre visibile.** Forte = crescita misurata; moderata = due-tre EMG concordanti o un solo studio di imaging piccolo o estrapolato; debole = un solo EMG, sola anatomia o analogia con una variante; discordante = prove in conflitto o EMG contro imaging, applicato prima degli altri livelli. Una riga solo EMG non supera «moderata». Nel JSON `tipo_evidenza` vale anatomia/biomeccanica in 112 righe, EMG in 108, imaging in 18, misto in 12.

**R5. Secondari: al massimo 4-5, in ordine di contributo.** Prima i sinergisti, poi gli stabilizzatori. Un gruppo intero («tricipiti», «bicipiti») è ammesso quando nessun capo prevale; mai un capo del bicipite tra i secondari.

**R6. Campo `co_principale`** per i casi a due motori: Leg raises, Hanging knee raise, Toes to bar (ileopsoas); Pullover manubrio (gran dorsale); Pulley barra larga (romboidi, gran dorsale).

**R7. Varianti di esecuzione in nota, non nel muscolo.** Gomiti nei rematori, schiena arrotondata o neutra nelle back extension, rotazione dell'omero nelle alzate, profondità dello squat. Se una variante cambia davvero il principale, diventa un esercizio separato.

**R8. Movimenti globali** con flag `corpo_intero` e principale assegnato al motore dominante (Thruster, Burpee, Sled push ai vasti; Clean e Kettlebell clean/snatch al grande gluteo).

**R9. Volume settimanale (convenzione, non dato di letteratura).** Peso 1 al principale e ai co-principali, 0,5 ai secondari, nessuna attribuzione automatica al sotto-muscolo quando è `null`: il «petto alto» non riceve volume dalla panca piana. Va dichiarato nella UI.

**R10. Revisione annuale** delle righe discordanti e di quelle deboli per cui arrivano studi nuovi, con un campo `versione` e le fonti legate a ogni riga.

### 8.2 Livello memorizzato e livello mostrato

Il database memorizza il sotto-muscolo; l'app decide quanto mostrarne. La regola proposta:

| Livello mostrato | Quando | Esempi |
|---|---|---|
| Sotto-muscolo come bersaglio | Evidenza forte, o moderata con dati di crescita | Squat → vasti; Overhead extension → capo lungo; Calf in piedi → gastrocnemio; Leg curl → semitendinoso |
| Sotto-muscolo come «enfasi» | Moderata con EMG concordante e ragione meccanica | Panca inclinata → petto alto; Alzate laterali → deltoide laterale; Leg extension → retto femorale |
| Solo gruppo, dettaglio «dedotto» a richiesta | Debole, oppure sotto-muscolo `null` | Panca piana, pushdown, curl, lat machine, Romanian deadlift, crunch |
| Gruppo con nota di discordanza | Discordante | Hip thrust, stacco, trap bar, calf seduto (nota), pullover |

Lo stesso schema serve agli esercizi personalizzati creati dall'utente. Un selettore a due livelli chiede prima il gruppo e solo facoltativamente il sotto-muscolo; regole nome→muscolo propongono un default (proposta di progetto, non dato di letteratura): «inclinata» → Petto alto; «sopra la testa», «overhead», «french» → Tricipite capo lungo; «leg curl», «nordic» → Semitendinoso; «calf» con «seduto» → Soleo, altrimenti Gastrocnemio; «rematore» → Gran dorsale con nota gomiti; «curl» → Bicipiti senza capo; «stacco» → Grande gluteo. L'utente può sempre correggere.

### 8.3 Implicazioni future

Quasi tutto il dettaglio regionale che oggi regge viene da studi del 2018-2026 sull'allenamento a muscolo allungato: tricipite con il braccio sopra la testa, polpaccio in piedi, flessori del gomito, retto femorale con l'anca estesa. Questo filone produce dati di crescita per singolo esercizio a un ritmo che la mappa deve poter assorbire, e ogni studio ha cambiato almeno una riga. Nei prossimi anni sono plausibili prove su petto basso con declinata o dip, sui capi del bicipite con risonanza per capo, sul trapezio nei rematori a gomiti larghi e sulle alzate laterali; l'HD-EMG combinata con modelli muscolo-scheletrici renderà più solide le attribuzioni di dorsale e trapezio. È altrettanto probabile che molte divisioni restino «nessuna differenza»: gli studi recenti più rigorosi sul bicipite sono nulli o piccoli (g = 0,33), e nei femorali la variabilità tra individui supera l'effetto dell'esercizio. Per FitSup la scelta strategica è costruire ora uno schema che permetta di promuovere una porzione quando arriva la prova, invece di doverla ritirare dopo averla promessa: sotto-muscoli nel catalogo anche quando non attribuiti, livello mostrato separato dal livello memorizzato, fonti e versione per ogni riga. Così un nuovo studio di imaging aggiorna in blocco tutti gli esercizi meccanicamente identici. Il rischio opposto è la pressione del marketing a riempire i `null` con etichette accattivanti; la regola R2 è la difesa, e un'app che dice apertamente «qui le prove sono deboli» si distingue in un mercato dove ogni curl «isola il capo lungo».
