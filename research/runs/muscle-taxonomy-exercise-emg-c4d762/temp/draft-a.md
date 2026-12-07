# Database esercizi e tassonomia muscolare di FitSup: classificazione guidata dalla gerarchia delle prove

**Sintesi.** FitSup può e deve avere una tassonomia anatomica granulare: 17 gruppi e circa 45 sotto-muscoli (fasci del pettorale, tre porzioni del deltoide, tre parti del trapezio, capi di bicipite e tricipite, retto femorale e vasti, i tre femorali, i tre glutei, gastrocnemio e soleo, retto, obliqui e trasverso, erettori e quadrato dei lombi). Una cosa però è la tassonomia, che descrive l'anatomia, e un'altra è l'attribuzione esercizio per esercizio, che è un'affermazione empirica. Questa seconda deve scendere al livello del sotto-muscolo **solo quando le prove separano davvero le porzioni**. Le prove vanno pesate in quest'ordine: crescita misurata con risonanza magnetica o ecografia, poi EMG (elettromiografia, cioè il segnale elettrico del muscolo) ben normalizzata e replicata, poi anatomia e biomeccanica. Il «muscolo principale» è il **motore primario**, cioè il muscolo che produce il momento articolare (la forza di rotazione) che definisce il movimento, e non il muscolo con l'EMG più alta. Applicando queste due regole ai 250 esercizi si ottiene la proposta in `tools/tassonomia-muscoli.json`: 27 etichette cambiate. L'evidenza risulta **forte** per 8 righe, **moderata** per 114, **debole** per 113 e **discordante** per 15. Che il «forte» sia così raro non è un difetto della mappa. È il risultato più onesto che la letteratura permette, e va mostrato all'utente.

Le attribuzioni regionali che reggono sono cinque e meritano di stare in evidenza nell'app:
- estensioni del gomito sopra la testa → capo lungo del tricipite [[full-article-triceps-brachii-hypertrophy-is-substantially-greater-after-elbow-ex]];
- squat e leg press → vasti e non retto femorale; leg extension → retto femorale [[vastus-lateralis-and-vastus-intermedius-as-predictors-of-quadriceps-femoris-musc]] [[exercise-selection-differentially-influences-lower-body-regional-muscle-developm]];
- calf in piedi → gastrocnemio [[frontiers-triceps-surae-muscle-hypertrophy-is-greater-after-standing-versus-seat]];
- leg curl → semitendinoso, con più crescita da seduti [[greater-hamstrings-muscle-hypertrophy-but-similar-damage-protection-after-traini]];
- panca inclinata → petto alto, con cautela [[fdnb1158]].

Quasi tutto il resto (capi del bicipite, capo laterale o mediale del tricipite, «petto basso», addome alto/basso, singoli vasti, capi del gastrocnemio) resta al livello del muscolo intero.

---

## 1. Tassonomia muscolare granulare per un'app di palestra

### 1.1 Principio: due livelli, non un compromesso

La tassonomia deve essere **anatomicamente completa**, perché serve all'utente per capire che cosa allena e all'app per sommare il volume settimanale per distretto. L'attribuzione per esercizio invece deve essere **empiricamente prudente**. Non c'è contraddizione: l'anatomia descrive porzioni che esistono, mentre le prove dicono se un esercizio ne privilegia una. Il gran pettorale, per esempio, ha davvero tre parti (clavicolare, sternocostale e addominale) [[anatomical-variations-of-the-pectoralis-major-muscle-notes-on-their-impact-on-pe]]. Ma l'unico studio cronico sul pec deck non trova crescita regionale: clavicolare +17-18%, sternocostale +21% [[pectoralis-clavicular-and-sternocostal-thicknesses-increase-similarly-in-respons]]. Il petto basso resta quindi nella tassonomia, ma il pec deck non va attribuito a nessuna zona.

### 1.2 Struttura proposta (17 gruppi)

| Gruppo (UI) | Sotto-muscoli nella tassonomia | Note di granularità |
|---|---|---|
| Petto | Petto alto, Petto centrale, Petto basso | La divisione alto/centrale è sostenuta da EMG e da un RCT ecografico; il basso è solo anatomia |
| Spalle | Deltoide anteriore, laterale, posteriore; Cuffia dei rotatori | Cuffia come voce unica (4 muscoli) |
| Dorsali | Gran dorsale, Grande rotondo | Il grande rotondo non è separabile all'EMG di superficie: compare solo come secondario |
| Trapezio e romboidi | Trapezio alto, medio, basso; Romboidi | Porzioni del trapezio ben distinte all'EMG |
| Dentato | Dentato anteriore | Gruppo autonomo: ha esercizi dedicati |
| Bicipiti | Capo lungo, Capo breve, Brachiale | I capi restano nella tassonomia ma non vengono attribuiti agli esercizi |
| Tricipiti | Capo lungo, laterale, mediale | Solo il capo lungo è attribuibile |
| Avambracci | Brachioradiale; Flessori di polso e dita; Estensori di polso e dita | |
| Addome | Retto, Obliqui, Trasverso | Il retto non si divide in alto/basso |
| Lombari | Erettori spinali, Quadrato dei lombi | |
| Glutei | Grande, medio, piccolo gluteo | Il piccolo gluteo non è misurabile con elettrodi di superficie |
| Quadricipiti | Retto femorale, Vasti | I tre vasti sono raggruppati |
| Femorali | Bicipite femorale, Semitendinoso, Semimembranoso | |
| Adduttori | Grande adduttore; Adduttore lungo e breve | |
| Polpacci | Gastrocnemio, Soleo | Il gastrocnemio non si divide in mediale/laterale |
| Tibiali | Tibiale anteriore | Nuovo gruppo: sostituisce «Altro» |
| Flessori dell'anca | Ileopsoas, Tensore della fascia lata | Necessario per leg raise e abduzioni |

Tre scelte vanno motivate. **I vasti restano uniti** perché, dopo lo squat, i quattro capi crescono senza differenze tra loro (F = 0,638) [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]]. Vasto laterale e intermedio, inoltre, sono i migliori indicatori della crescita dell'intero quadricipite (ICC 0,88-0,92), mentre il retto femorale non cresce [[vastus-lateralis-and-vastus-intermedius-as-predictors-of-quadriceps-femoris-musc]]. Assegnare il «vasto mediale» a un esercizio significherebbe inventare un dato.

**Il gastrocnemio resta unico.** Esiste uno studio EMG secondo cui ruotare i piedi verso l'esterno sposta l'attivazione sul capo mediale e ruotarli verso l'interno su quello laterale [[medial-and-lateral-gastrocnemius-activation-journal-of-strength-and-conditioning]]. Gli autori stessi però scrivono che i loro dati non possono prevedere gli adattamenti, e la risonanza mostra crescita dei due capi in parallelo (+12,4% e +9,2% in piedi) [[frontiers-triceps-surae-muscle-hypertrophy-is-greater-after-standing-versus-seat]].

**I flessori dell'anca diventano un gruppo** perché nei sollevamenti delle gambe sono loro a produrre il movimento. Con l'EMG intramuscolare (elettrodi ad ago, che arrivano ai muscoli profondi) lo psoas raggiunge il 15-35% della contrazione massima nei sit-up, contro meno del 10% nel curl-up [[quantitative-intramuscular-myoelectric-activity-of-lumbar-portions-of-psoas-and]].

**Posizione:** la tassonomia a 17 gruppi è completa e anatomicamente corretta. Ciò che la rende utilizzabile è la regola che la accompagna: il valore `sotto_muscolo: null` significa «nessuna porzione prevale in modo dimostrato» e non «dato mancante».

---

## 2. Nomi italiani per l'utente e corrispondenze anatomiche

### 2.1 Criterio di denominazione

I nomi devono essere quelli che un frequentatore di palestra italiano già usa («petto alto», «dorsali», «femorali», «polpacci»). Il nome anatomico va nel campo `anatomia`, consultabile con un tocco. Si evitano i termini inglesi («lats», «delts», «hamstrings») e gli anglicismi ibridi.

| Nome UI | Nome anatomico (Terminologia Anatomica, IT) | Equivalente inglese |
|---|---|---|
| Petto alto | Gran pettorale, parte clavicolare | Clavicular head of pectoralis major |
| Petto centrale | Gran pettorale, parte sternocostale | Sternocostal head |
| Petto basso | Gran pettorale, parte addominale | Abdominal part |
| Deltoide anteriore / laterale / posteriore | Deltoide, parte clavicolare / acromiale / spinale | Anterior / lateral / posterior deltoid |
| Cuffia dei rotatori | Sovraspinato, infraspinato, piccolo rotondo, sottoscapolare | Rotator cuff |
| Gran dorsale | M. latissimo del dorso | Latissimus dorsi |
| Trapezio alto / medio / basso | Trapezio, parte discendente / trasversa / ascendente | Upper / middle / lower trapezius |
| Romboidi | Romboide maggiore e minore | Rhomboids |
| Dentato anteriore | M. dentato anteriore | Serratus anterior |
| Bicipite capo lungo / breve | Bicipite brachiale, capo lungo / breve | Biceps brachii long / short head |
| Brachiale / Brachioradiale | M. brachiale / M. brachioradiale | Brachialis / Brachioradialis |
| Tricipite capo lungo / laterale / mediale | Tricipite brachiale | Triceps brachii heads |
| Retto femorale / Vasti | Quadricipite femorale | Rectus femoris / Vasti |
| Bicipite femorale, Semitendinoso, Semimembranoso | Ischiocrurali | Hamstrings |
| Grande / medio / piccolo gluteo | Mm. glutei | Gluteus maximus / medius / minimus |
| Grande adduttore; Adduttore lungo e breve | Mm. adduttori | Adductor magnus; longus/brevis |
| Gastrocnemio / Soleo | Tricipite della sura | Gastrocnemius / Soleus |
| Retto dell'addome, Obliqui, Trasverso | Mm. della parete addominale | Rectus abdominis, obliques, TrA |
| Erettori spinali; Quadrato dei lombi | Ileocostale, lunghissimo, spinale, multifido; quadrato dei lombi | Erector spinae; QL |

### 2.2 Migrazione dalle etichette attuali

La mappa vecchie→nuove etichette nel JSON è quasi biunivoca. «Schiena» diventa «Dorsali» e «Trapezio» diventa «Trapezio e romboidi». Le etichette con il capo («Bicipiti (capo lungo)», «Bicipiti (capo breve)») restano disponibili nella tassonomia, ma nessun esercizio le riceve più come sotto-muscolo. «Altro» sparisce: i 10 esercizi a corpo intero (Turkish get-up, kettlebell clean/snatch, thruster, burpee, sled push, battle rope, clean, tibialis raise) ricevono un gruppo reale, con evidenza debole tranne il tibialis raise.

**Posizione:** nomi correnti in UI e nomi anatomici in secondo piano. Il prezzo di questa semplicità è nullo, perché il campo `anatomia` preserva la corrispondenza esatta.

---

## 3. Esercizi di spinta: petto, spalle, tricipiti

### 3.1 Petto: l'inclinazione sposta il lavoro, il pec deck no

È il caso esemplare del metodo. Le prove EMG concordano: il fascio clavicolare raggiunge il massimo a 30° di inclinazione, mentre le porzioni media e bassa danno il massimo a 0°. Oltre 45° prevale il deltoide anteriore [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]. Uno studio che combina EMG ed ecografia mostra che l'inclinata a 45° aumenta acutamente la sezione del clavicolare e la piana quella dello sternocostale [[non-uniform-excitation-of-pectoralis-major-induced-by-changes-in-bench-press-inc]]. La sola prova di crescita è un RCT su 47 uomini: l'inclinata ha fatto crescere di più il petto alto (+0,62 cm al secondo spazio intercostale), ma **solo in uno dei tre siti** misurati [[fdnb1158]]. Il pec deck, invece, fa crescere il petto in modo uniforme [[pectoralis-clavicular-and-sternocostal-thicknesses-increase-similarly-in-respons]].

Da qui una lettura che le singole fonti non danno: lo spostamento regionale dipende dalla **direzione della spinta rispetto al busto**, non da un'idea generica di «isolamento». L'abduzione orizzontale del pec deck carica tutte le fibre lungo la stessa linea d'azione e non sposta nulla; l'inclinazione della panca cambia la linea d'azione e quindi la porzione favorita. La panca piana fa crescere il petto fin dalla prima settimana e il tricipite dalla quinta, mentre il bicipite non cresce [[time-course-for-arm-and-chest-muscle-thickness-changes-following-bench-press-tra]]. Questo conferma tricipiti e deltoide anteriore come secondari, e non il bicipite.

| Esercizi (cluster) | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Panca piana bilanciere/Smith, Chest manubri, Chest press macchina/elastico, Push-up, Push-up presa larga | Petto › Petto centrale | Deltoide anteriore, tricipiti (dentato nel push-up) | Moderata (EMG) |
| Panca inclinata bilanciere, Chest manubri 45° | Petto › Petto alto | Petto centrale, deltoide anteriore, tricipiti | Moderata (imaging, 1 sito su 3) |
| Panca inclinata Smith; Chest press inclinata; Croci inclinata; Push-up declinati; Croci cavi bassi | Petto › Petto alto | Deltoide anteriore | Moderata/debole (estrapolazione) |
| Croci pec deck | Petto › nessuna porzione | Deltoide anteriore | Debole per il sotto-muscolo (l'imaging dice «uniforme») |
| Panca declinata | Petto › Petto centrale | Petto basso, tricipiti | **Discordante** |
| Croci cavo alto, Dip alle parallele, Push-up inclinati | Petto › Petto basso | Petto centrale/tricipiti | Debole (solo orientamento delle fibre) |
| Pullover manubrio | Petto › Petto centrale, **co-principale gran dorsale** | Tricipite capo lungo, grande rotondo, dentato | **Discordante** |

La **panca declinata** è stata spostata da «Petto basso» a «Petto centrale». Sulla declinata il fascio sternocostale lavora quanto sulla piana, mentre clavicolare e deltoide anteriore lavorano meno [[full-terms-conditions-of-access-and-use-can-be-found-at]]. Nessuno studio misura una porzione addominale separata. Lo studio sulle cinque inclinazioni dà la porzione bassa al massimo a 0° e non in declinata [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]].

**Posizione:** «petto alto» è l'unica attribuzione regionale del petto che merita di essere mostrata. «Petto basso» va mostrato con un'icona «dedotto dall'anatomia».

### 3.2 Spalle: il deltoide laterale è solido, il posteriore meno di quanto si creda

L'alzata laterale porta al deltoide laterale (circa 30% della contrazione massima isometrica, MVIC), e la spinta sopra la testa al deltoide anteriore (33%) [[different-shoulder-exercises-affect-the-activation-of-deltoid-portions-in-resist]]. La rotazione interna dell'omero durante l'alzata sposta il lavoro su deltoide posteriore, trapezio e tricipite [[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-c]]. Il dato scomodo riguarda le alzate posteriori con manubri: uno studio misura più attività media nel deltoide **laterale** che nel posteriore [[the-effects-of-handgrip-and-range-of-motion-variations-on-muscle-activity-in-dif]]. Per questo «Reverse fly» è segnato come discordante. Il pec deck inverso e le varianti ai cavi, dove il braccio lavora sul piano orizzontale con la spalla a 90°, restano invece al posteriore con evidenza moderata.

La tirata al mento con cavo passa da «Trapezio» a «Deltoide laterale»: aumentando la larghezza della presa crescono deltoide laterale e posteriore e trapezio, mentre cala il bicipite [[effect-of-grip-width-on-electromyographic-activity-during-the-upright-row-abstra]]. L'extrarotazione ai cavi passa da «Deltoide posteriore» a «Cuffia dei rotatori». Con l'EMG intramuscolare, l'extrarotazione sul fianco attiva l'infraspinato al 62% e il piccolo rotondo al 67%. Il deltoide posteriore raggiunge l'88% solo nell'abduzione orizzontale prona a 100° [[electromyographic-analysis-of-the-rotator-cuff-and-deltoid-musculature-during-co]].

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Lento avanti manubri/Smith, Military, Shoulder press, Kettlebell press, Arnold, Landmine, Push press, Pike push-up | Spalle › Deltoide anteriore | Deltoide laterale, tricipiti, trapezio alto | Moderata (EMG) / debole (varianti) |
| Alzate frontali (manubri, cavi) | Spalle › Deltoide anteriore | Petto alto, deltoide laterale | Moderata |
| Lateral raises, alzate ai cavi, sedute; tirata al mento manubri/cavo | Spalle › Deltoide laterale | Deltoide anteriore, trapezio alto, cuffia | Moderata |
| Lateral machine, alzate su panca inclinata o con elastico, Y raise | Spalle › Deltoide laterale | Trapezio, cuffia | Debole |
| Reverse pec deck, Reverse fly ai cavi o su panca inclinata | Spalle › Deltoide posteriore | Trapezio medio, romboidi | Moderata |
| Reverse fly (manubri) | Spalle › Deltoide posteriore | Deltoide laterale | **Discordante** |
| Face pull, rematore alto al cavo | Spalle › Deltoide posteriore | Trapezio medio/basso, romboidi, cuffia | Debole |
| Extrarotazione ai cavi | Spalle › Cuffia | Deltoide posteriore | Forte (impegno, EMG intramuscolare) |

### 3.3 Tricipiti: solo il capo lungo è attribuibile

Questa è la riga più robusta dell'arto superiore. In uno studio con risonanza, 12 settimane di estensioni sopra la testa hanno prodotto una crescita del capo lungo 1,5 volte maggiore rispetto alle estensioni a braccio neutro (+28,5% contro +19,6%; d = 0,61). L'effetto c'era anche con carichi assoluti inferiori del 34-39% [[full-article-triceps-brachii-hypertrophy-is-substantially-greater-after-elbow-ex]]. Lo stesso studio scardina però l'idea inversa, cioè «pushdown = capo laterale»: anche nel braccio neutro il capo lungo cresce più dei capi laterale e mediale (+19,6% contro +10,5%). Il pushdown non privilegia il capo laterale. Fa crescere meno tutto il tricipite.

| Esercizi | Principale › sotto-muscolo | Evidenza |
|---|---|---|
| Overhead extension (cavo) | Tricipiti › Capo lungo | **Forte (crescita)** |
| Overhead a un braccio, con elastico, French press manubrio | Tricipiti › Capo lungo | Moderata (estrapolazione meccanica) |
| Pushdown (corda, barra, singolo, presa inversa), Kickback, Dip alla panca o alla macchina, Tricipiti alla macchina | Tricipiti › nessuna porzione | Moderata/debole |
| Skull breaker (bilanciere, manubri), JM press | Tricipiti › nessuna porzione | Debole |
| Panca presa stretta, Push-up presa stretta | Tricipiti › nessuna porzione; secondari petto centrale, deltoide anteriore | Moderata |

**Posizione:** l'app deve smettere di promettere il «capo mediale» con la presa inversa. Il capo mediale non è nemmeno registrabile in modo affidabile con l'EMG di superficie.

---

## 4. Esercizi di tirata: dorsale, trapezio, romboidi, deltoide posteriore, bicipiti, avambracci

### 4.1 Tirate verticali: la presa cambia i secondari, non il principale

In 40 uomini allenati, sette varianti di lat machine (presa e larghezza diverse, busto inclinato) non hanno modificato l'attivazione del gran dorsale. È cambiato solo il deltoide posteriore, con presa larga prona e busto inclinato di 30° [[electromyographic-analysis-of-back-muscle-activation-during-lat-pulldown-exercis]]. Trazioni prone e supine danno lo stesso dorsale (117-130% MVIC); il chin-up aumenta bicipite e pettorale, la trazione prona il trapezio basso [[surface-electromyographic-activation-patterns-and-journal-of-strength-and-condit]]. La lat machine davanti al viso dà più dorsale della versione dietro la nuca nella fase di discesa [[high-density-electromyography-excitation-in-front-vs-back-lat-pull-down-prime-mo]]. Una revisione narrativa del 2026 su 23 studi conclude che la traiettoria anteriore è l'unica configurazione costantemente associata a un dorsale più alto [[electromyographic-analysis-of-latissimus-dorsi-activation-during-common-resistan]].

La conseguenza più visibile è il **chin-up, spostato da «Bicipiti» a «Dorsali › Gran dorsale»**. Il bicipite lavora molto (78-96% MVIC), ma il motore resta l'estensione e adduzione della spalla, dove il dorsale non differisce dalle trazioni prone [[surface-electromyographic-activation-patterns-and-journal-of-strength-and-condit]].

### 4.2 Rematori: la regola dei gomiti

Per i rematori orizzontali c'è invece una regola utile. Con l'EMG ad alta densità (molti elettrodi sulla superficie del muscolo), la presa stretta al pulley aumenta il gran dorsale del 23,7%. La presa larga aumenta trapezio alto, medio e basso del 17-19% e il deltoide laterale del 20%, anche con un carico più leggero [[high-density-surface-electromyography-excitation-of-prime-movers-in-the-narrow-v]]. Nel rematore da seduti, trapezio medio e romboidi danno il massimo, mentre la retrazione volontaria delle scapole non cambia nulla [[variations-in-muscle-activation-levels-during-traditional-latissimus-dorsi-weigh]]. Il rematore inverso dà il dorsale più alto con il carico lombare più basso [[comparison-of-different-rowing-exercises-trunk-muscle-activation-and-lumbar-spin]]. Le trazioni sono invece le tirate con il carico spinale più alto [[muscle-activity-and-spine-load-during-pulling-exercises-influence-of-stable-and]].

La regola è quindi **gomiti vicini al busto = gran dorsale; gomiti larghi (60-90°) = trapezio medio e romboidi co-principali**. È fondata su uno studio ad alta densità più dati concordanti sull'angolo di abduzione. Per questo resta al massimo «moderata», e su gran parte dei rematori a macchina è «debole» perché estrapolata.

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Lat machine (tutte le prese), Trazioni (prona, neutra, assistite, negative), Chin-up | Dorsali › Gran dorsale | Grande rotondo, trapezio basso, romboidi, bicipiti (++ nel chin-up), brachiale | Moderata |
| Pulldown cavo singolo | Dorsali › Gran dorsale | Grande rotondo, bicipiti | Debole |
| Pulldown a braccia tese, Pullover ai cavi, Pullover macchina | Dorsali › Gran dorsale | Grande rotondo, tricipite capo lungo, petto | Moderata / debole |
| Rematori a gomiti vicini: bilanciere, manubrio, pulley basso, inverso | Dorsali › Gran dorsale | Trapezio medio, romboidi, deltoide posteriore, bicipiti | Moderata |
| Altri rematori (T-bar, Pendlay, Yates, Seal, Meadows, macchina, cavo, kettlebell, elastico, low row) | Dorsali › Gran dorsale | Come sopra | Debole |
| Pulley barra larga (nuovo esercizio proposto) | Trapezio › Trapezio medio, co-principali romboidi e gran dorsale | Trapezio basso, deltoidi posteriore e laterale | Debole |
| Shrugs (manubri, bilanciere, macchina) | Trapezio › Trapezio alto | Trapezio medio | Moderata |
| Kelso shrug | Trapezio › Trapezio medio | Romboidi, trapezio basso | Debole |

Il **pullover con manubrio** va al petto con il dorsale co-principale. L'EMG mostra più attività del gran pettorale (soprattutto sternale e basso) nel pullover con bilanciere, mentre il pulldown a braccia tese dà più dorsale e tricipite [[comparison-of-electromyographic-activity-during-barbell-pullover-and-straight-ar]]. La revisione del 2026 concorda [[electromyographic-analysis-of-latissimus-dorsi-activation-during-common-resistan]].

### 4.3 Bicipiti, brachiale, brachioradiale: i capi escono, i muscoli restano

Qui la gerarchia delle prove produce la correzione più grande: **8 esercizi perdono il capo del bicipite**. Le prove di crescita sono quattro:
- curl inclinato contro Scott: cresce in modo significativo solo la regione distale del gruppo Scott, senza interazione gruppo×regione (p = 0,367) [[regional-hypertrophy-the-effect-of-exercises-at-long-and-short-muscle-lengths-in]];
- Bayesian contro Scott: crescita uguale in tutte le regioni [[comparison-between-shoulder-flexed-and-extended-positions-in-elbow-flexion-resis]];
- spalla neutra contro estesa al cavo: la statistica bayesiana (fattore di Bayes) favorisce l'assenza di differenze [[frontiers-the-effects-of-shoulder-extension-angle-on-elbow-flexor-hypertrophy-in]];
- curl inclinato contro Scott con risonanza su 21 soggetti: il bicipite cresce un po' di più con l'inclinato (+22,1% contro +18,9%; g = 0,33), mentre brachiale (+21,1% contro +17,1%) e brachioradiale (+17,6% contro +13,5%) crescono di più con lo Scott [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]].

Nessuno dei quattro misura i capi lungo e breve separatamente. La differenza dimostrata è **tra muscoli**, non tra capi.

Di qui la scelta che ritengo più importante della mappa. Curl inclinato, Bayesian, Spider, Scott, drag curl, curl concentrato e curl alla macchina vanno a «Bicipiti › nessuna porzione», con **brachiale e brachioradiale in testa ai secondari** negli esercizi a braccio avanti. Scott e curl inclinato sono «discordanti», perché due studi di imaging leggono in modo opposto la posizione della spalla.

Sulla presa, l'EMG mostra che la supinazione aumenta il bicipite del 19% rispetto alla presa prona e del 12% rispetto alla neutra, mentre il brachioradiale cambia solo del 5-6% [[biceps-brachii-and-brachioradialis-excitation-in-biceps-curl-exercise-differen-2]]. Ne segue che il reverse curl e il curl a martello «colpiscono il brachioradiale» soprattutto perché tolgono lavoro al bicipite, non perché ne aggiungano al brachioradiale. Restano quindi discordanti.

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Curl bilanciere dritto, Curl EZ | Bicipiti › nessuna porzione | Brachiale, brachioradiale | Forte (crescita, livello muscolo) |
| Curl manubri (alternato, simultaneo), ai cavi, cavo singolo, elastico | Bicipiti › nessuna porzione | Brachiale, brachioradiale | Moderata |
| Curl inclinato, Scott | Bicipiti › nessuna porzione | Brachiale, brachioradiale | **Discordante** |
| Bayesian, Spider, Drag, Concentrato (anche al cavo), Macchina, Zottman | Bicipiti › nessuna porzione | Brachiale, brachioradiale | Debole |
| Hammer curl | Bicipiti › Brachiale | Brachioradiale, bicipite | **Discordante** |
| Hammer alla corda, Cross body | Bicipiti › Brachiale | Brachioradiale | Debole |
| Reverse curl | Avambracci › Brachioradiale | Brachiale, estensori | **Discordante** |
| Wrist curl / reverse wrist curl | Avambracci › Flessori / Estensori | — | Moderata |
| Farmer walk, Wrist roller, Pinch grip, Appeso alla sbarra | Avambracci › Flessori | Trapezio alto, gran dorsale | Debole / moderata |

**Posizione:** chi vuole «allenare il capo lungo» con il curl inclinato non trova prove che lo sostengano. Chi vuole allenare brachiale e brachioradiale con lo Scott le trova, anche se piccole (g circa 0,5).

---

## 5. Esercizi per gli arti inferiori: quadricipiti, femorali, glutei, adduttori, polpacci

### 5.1 Quadricipiti: la divisione meglio dimostrata del corpo

Che squat e spinte a catena chiusa (piede appoggiato) facciano crescere i vasti e non il retto femorale è la divisione regionale con più repliche indipendenti:
- squat completo e mezzo squat: estensori del ginocchio +4,9% e +4,6%, retto femorale invariato [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-abs]];
- ecografia su 36 soggetti: nessuna crescita del retto femorale in alcun punto [[inhomogeneous-quadriceps-femoris-hypertrophy-in-medicine-science-in-sports-exerc]];
- ecografia su 43 soggetti: vasti +10,9-18,6%, retto femorale invariato [[vastus-lateralis-and-vastus-intermedius-as-predictors-of-quadriceps-femoris-musc]];
- 8 settimane in soggetti allenati: per il retto femorale vince l'esercizio monoarticolare (leg extension, probabilità a posteriori 0,91-0,99), per il vasto laterale la leg press (0,875-0,994) [[exercise-selection-differentially-influences-lower-body-regional-muscle-developm]];
- leg extension eccentrica: retto femorale +7,3% contro vasti +2,9-3,7% [[singlejoint-eccentric-knee-extension-training-preferentially-trains-the-rectus-f]];
- con l'anca più estesa (schienale reclinato) il retto femorale cresce di più [[full-article-the-effects-of-hip-flexion-angle-on-quadriceps-femoris-muscle-hyper]].

L'interpretazione meccanica è semplice. Il retto femorale è biarticolare: nello squat si accorcia all'anca mentre si allunga al ginocchio, e la sua lunghezza resta quasi costante. Nella leg extension, invece, l'anca è ferma.

Lo squat profondo aggiunge crescita di grande gluteo (+6,7%) e adduttori (+6,2%) rispetto al mezzo squat (+2,2% e +2,7%), mentre i femorali non crescono [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-abs]]. Anche la parte anteriore della coscia cresce del 4-7% in più con lo squat profondo [[effect-of-range-of-motion-in-heavy-load-squatting-on-muscle-and-tendon-adaptatio]]. Le analisi modellistiche indicano il grande adduttore come estensore d'anca importante in fondo allo squat [[squats-are-secretly-an-adductor-exercise-stronger-by-science]]. Per questo il grande adduttore è secondario fisso nella famiglia squat. I femorali no.

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Squat bilanciere | Quadricipiti › Vasti | Grande gluteo, grande adduttore, soleo, erettori | **Forte (crescita)** |
| Front squat, Smith, Goblet, Kettlebell, Corpo libero, Hack squat | Quadricipiti › Vasti | Come sopra | Moderata |
| Leg press | Quadricipiti › Vasti | Retto femorale, grande gluteo, grande adduttore | Moderata (imaging) |
| Pendulum, Belt squat, Leg press a un piede, Pistol, Wall sit, Spanish squat, Step-up frontale alto | Quadricipiti › Vasti | Glutei | Debole (estrapolazione) |
| Affondi (avanti, camminati, statici, Smith, goblet), Bulgarian split squat | Quadricipiti › Vasti | Grande gluteo, grande adduttore, medio gluteo | Moderata |
| Leg extension (anche a una gamba) | Quadricipiti › Retto femorale | Vasti | Moderata (imaging) |
| Sissy squat | Quadricipiti › Retto femorale | Vasti | Debole |
| Squat sumo | Quadricipiti › Vasti | Grande adduttore, adduttore lungo, grande gluteo | **Discordante** |
| Thruster, Burpee, Sled push, Box jump | Quadricipiti › Vasti | Vari | Debole |

La leg extension è declassata da forte a moderata. Le prove dicono che il retto femorale cresce **più che nello squat**, non che i vasti non crescano: nella leg extension il retto femorale cresce del 17%, ma anche il vasto laterale cresce del 10-11%. Lo **squat sumo** passa da «Adduttori» a «Quadricipiti»: il passo largo aumenta un po' vasto laterale e adduttore lungo [[the-activation-of-gluteal-thigh-and-lower-back-muscles-in-different-squat-variat]], ma gli adduttori crescono soprattutto con la profondità, non con la larghezza.

### 5.2 Femorali: ginocchio contro anca

La regola dimostrata è articolare.
- **La flessione del ginocchio** (leg curl, Nordic) carica soprattutto semitendinoso e capo breve del bicipite femorale. Nella risonanza acuta il leg curl alza il segnale T2 (un indice di uso del muscolo) del 60-69% nel semitendinoso e del 41-71% nel capo breve, il Nordic solo in questi due muscoli [[mri-based-regional-muscle-use-during-hamstring-strengthening-exercises-in-elite]]. Il leg curl eccentrico carica tutto il semitendinoso [[nonuniform-changes-in-mri-measurements-of-the-thigh-muscles-after-two-hamstring]]. Nel Nordic l'EMG ad alta densità dà semitendinoso molto sopra il capo lungo (d = 1,06) [[regiondependent-hamstrings-activity-in-nordic-hamstring-exercise-and-stiffleg-de]].
- **Il leg curl da seduti** fa crescere di più dei femorali da proni l'intero gruppo (+14% contro +9%) e i muscoli biarticolari, ma non il capo breve (+10% contro +9%) [[greater-hamstrings-muscle-hypertrophy-but-similar-damage-protection-after-traini]].
- **L'estensione d'anca** è l'unico esercizio con prevalenza del bicipite femorale all'EMG (d circa 0,3) [[highdensity-electromyography-activity-in-various-hamstring-exercises-hegyi-2019]]. In un RCT con risonanza fa crescere il capo lungo più del Nordic (d = 1,03) [[impact-of-the-nordic-hamstring-and-hip-extension-exercises-on-hamstring-architec]]. I modelli muscolo-scheletrici concordano: Nordic su capo breve e semitendinoso, stacco a una gamba e Roman chair su capo lungo e semimembranoso [[muscle-forces-and-fascicle-behavior-during-three-hamstring-exercises-van-hooren]].

Per lo **stacco rumeno e a gambe tese** le prove però non convergono. L'EMG ad alta densità trova una differenza trascurabile tra semitendinoso e capo lungo (d = 0,19) [[regiondependent-hamstrings-activity-in-nordic-hamstring-exercise-and-stiffleg-de]]. La revisione sistematica sugli stacchi dà il semitendinoso «leggermente» sopra [[electromyographic-activity-in-deadlift-exercise-and-its-variants-a-systematic-re]]. L'unico studio di crescita riguarda l'iperestensione a 45°, non lo stacco. Infine, con leg curl seduto più stacco a gambe tese, la crescita si distribuisce in modo molto diverso da persona a persona: semitendinoso +26,5% con carichi alti, semimembranoso +21,6% con carichi bassi e restrizione del flusso, bicipite femorale invariato [[individual-distribution-of-muscle-hypertrophy-among-hamstring-muscle-heads-addin]]. La conclusione corretta è «femorali, nessun capo prevale».

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Seated leg curl, Lying leg curl | Femorali › Semitendinoso | Bicipite femorale, semimembranoso, gastrocnemio | Moderata (imaging) |
| Nordic curl | Femorali › Semitendinoso | Bicipite femorale, gastrocnemio | Moderata (imaging + EMG) |
| Leg curl con fitball, Glute ham raise | Femorali › Semitendinoso | Bicipite femorale, gastrocnemio, grande gluteo | Moderata |
| Leg curl in piedi o con elastico | Femorali › Semitendinoso | — | Debole |
| Romanian deadlift, Stacco rumeno manubri o a una gamba, Stacco a gambe tese | Femorali › nessuna porzione | Grande gluteo, grande adduttore, erettori | Debole |
| Good morning, Kettlebell swing | Femorali › nessuna porzione | Erettori, grande gluteo | **Discordante** |

### 5.3 Glutei e stacchi: il caso emblematico del «motore primario»

Il **hip thrust** è la dimostrazione più chiara che l'EMG non decide la crescita. La revisione sistematica (12 studi) trova grande gluteo e bicipite femorale più attivi che nello squat [[barbell-hip-thrust-muscular-activation-and-performance-a-systematic-review-pmc]]. Il picco EMG del gluteo è più alto che in squat e split squat [[activation-of-the-gluteus-maximus-during-journal-of-strength-conditioning-resear]], e il gluteo è più attivo che nello stacco con hex bar [[electromyographic-comparison-of-barbell-deadlift-journal-of-strength-and-conditi]]. Eppure l'RCT con risonanza su 34 soggetti trova **crescita dei glutei simile** tra hip thrust e squat, con l'EMG che «non ha previsto in modo coerente» la crescita. Lo squat in più ha fatto crescere quadricipiti e adduttori [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]. La meta-analisi sulla crescita del grande gluteo (SMD 0,71) conferma che hip thrust, squat completo, leg press ed estensioni d'anca funzionano tutti [[frontiers-the-impact-of-resistance-training-on-gluteus-maximus-hypertrophy-a-sys]]. L'hip thrust resta «Glutei › Grande gluteo», ma con evidenza **discordante**.

Lo **stacco da terra** passa da «Schiena» a «Glutei › Grande gluteo». È la decisione più contestabile della mappa e la difendo apertamente. La revisione EMG conclude che «erettori spinali e quadricipiti sono più attivati di grande gluteo e bicipite femorale» [[electromyographic-activity-in-deadlift-exercise-and-its-variants-a-systematic-re]]. Gli erettori però lavorano **in isometria** per tenere ferma la colonna, mentre il momento che solleva il bilanciere è l'estensione d'anca. Se l'app classificasse lo stacco come esercizio per i lombari, chi lo usa per glutei e femorali verrebbe indirizzato male. La stessa revisione non poté fare una meta-analisi perché i metodi di normalizzazione erano eterogenei. La critica metodologica avverte inoltre che i confronti di ampiezza EMG tra esercizi e muscoli sono «spesso non giustificati» [[interpreting-signal-amplitudes-in-surface-electromyography-studies-in-sport-an-2]]. Lo **stacco con trap bar** va ai vasti, sempre come discordante: rispetto al bilanciere dritto il bicipite femorale lavora molto meno (-28%) [[electromyographic-comparison-of-barbell-deadlift-journal-of-strength-and-conditi]].

Lo stacco rumeno, a parità di carico, attiva il gluteo quanto l'hip thrust (ES 0,49, n.s.), mentre lo squat attiva di più il vasto laterale [[comparison-between-back-squat-romanian-deadlift-journal-of-strength-and-conditio]]. Per il medio gluteo il massimo è l'abduzione in decubito laterale (81% MVIC), mentre squat e stacco su una gamba arrivano al 59% nel grande gluteo [[gluteal-muscle-activation-during-common-therapeutic-exercises-abstract-europe-pm]]. Nel bulgarian split squat l'instabilità e la vibrazione cambiano l'attivazione, ma non danno una gerarchia tra i muscoli [[muscle-activity-of-bulgarian-squat-effects-of-additional-vibration-suspension-an]]. Resta quindi ai vasti per la meccanica del ginocchio, con evidenza moderata.

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Hip thrust (bilanciere) | Glutei › Grande gluteo | Femorali, grande adduttore, vasti | **Discordante** |
| Hip thrust macchina/Smith/una gamba, Glute bridge (anche con bilanciere) | Glutei › Grande gluteo | Femorali, grande adduttore | Moderata |
| Stacco da terra | Glutei › Grande gluteo | Erettori, femorali, vasti, grande adduttore | **Discordante** |
| Rack pull, Kettlebell clean/snatch, Clean | Glutei › Grande gluteo | Erettori, trapezio alto, femorali | Debole |
| Stacco con trap bar | Quadricipiti › Vasti | Grande gluteo, femorali, erettori | **Discordante** |
| Affondi indietro | Glutei › Grande gluteo | Vasti, grande adduttore | **Discordante** |
| Step-up | Glutei › Grande gluteo | Vasti, medio gluteo | Moderata |
| Kickback (cavo, macchina), Pull-through, Reverse hyper, Iperestensioni inverse, Frog pump, Affondi laterali, Curtsy | Glutei › Grande gluteo | Femorali | Debole |
| Abductor machine, Abduzioni (cavi, elastico) | Glutei › Medio gluteo | Piccolo gluteo, TFL | Debole |
| Monster walk | Glutei › Medio gluteo | Piccolo gluteo, TFL | Moderata |

### 5.4 Adduttori e polpacci

Il Copenhagen plank porta all'adduttore lungo (moderata). Adductor machine, adduzioni ai cavi o con elastico e cossack squat restano deboli: l'adduttore più attivo cambia con l'angolo dell'anca e i dati sono scarsi.

Per i polpacci la risonanza dà una divisione sola. Il calf in piedi fa crescere i gastrocnemi (laterale +12,4%, mediale +9,2%), quello seduto quasi per niente (+1,7% e +0,6%). Il soleo cresce poco in entrambe le posizioni, senza differenze (+2,1% contro +2,9%, p = 0,41) [[frontiers-triceps-surae-muscle-hypertrophy-is-greater-after-standing-versus-seat]]. Nei soggetti allenati il calf a gamba tesa favorisce il gastrocnemio mediale [[exercise-selection-differentially-influences-lower-body-regional-muscle-developm]]. Il calf seduto resta al soleo, perché è il muscolo che lavora, con evidenza moderata. La nota è esplicita: **non** fa crescere il soleo più del calf in piedi.

| Esercizi | Principale › sotto-muscolo | Evidenza |
|---|---|---|
| Calf in piedi | Polpacci › Gastrocnemio | **Forte (crescita)** |
| Calf al Smith, alla leg press, su gradino, con manubri, donkey | Polpacci › Gastrocnemio | Moderata |
| Sitting calf, Calf seduto con manubri | Polpacci › Soleo | Moderata (con avvertenza) |
| Saltelli sul posto | Polpacci › nessuna porzione | Debole |
| Tibialis raise | Tibiali › Tibiale anteriore | Moderata |

---

## 6. Core: addome, obliqui, erettori spinali

### 6.1 Retto dell'addome: un solo muscolo

In nessuno di sei esercizi addominali ci sono differenze significative tra retto alto e retto basso [[efetchfcgi-2]]. Roll-out e pike danno il retto e gli obliqui più alti, con i paravertebrali lombari sotto il 10% MVIC [[efetchfcgi]]. Knee raise appeso e crunch inverso inclinato massimizzano retto e obliqui, ma alzano molto anche il retto femorale [[electromyographic-analysis-of-traditional-and-nontraditional-abdominal-exercises]]. Ne derivano due regole. Il retto non si divide. Nei sollevamenti delle gambe (leg raises, knee raise, toes to bar, leg raises alla sedia romana) il retto è principale per uso pratico, ma l'**ileopsoas è co-principale**, perché è lui a muovere il femore [[quantitative-intramuscular-myoelectric-activity-of-lumbar-portions-of-psoas-and]]. Il retto lavora soprattutto per tenere fermo il bacino.

### 6.2 Obliqui, trasverso, quadrato dei lombi

Il plank laterale supera il 45% MVIC in obliquo esterno e medio gluteo [[electromyographic-analysis-of-core-trunk-hip-and-thigh-muscles-during-9-rehabili]]. Il suitcase carry aumenta retto e obliquo esterno dal lato del peso, e il farmer carry attiva più della semplice tenuta lunghissimo, multifido, retto e obliquo esterno [[the-quantification-of-muscle-activation-during-the-loaded-carry-movement-patte-2]]. Il suitcase carry passa così da «Avambracci» ad «Addome › Obliqui». Nello yoke walk il quadrato dei lombi compensa la forza insufficiente degli abduttori d'anca [[comparison-of-different-strongman-events-trunk-muscle-activation-and-lumbar-spin]]. Il quadrato dei lombi è profondo e quasi mai misurato direttamente, quindi resta secondario.

Il **trasverso non è principale in nessun esercizio**. Non si misura con l'EMG di superficie, e nel modello di stabilità spinale contribuisce per lo 0,14%: l'attivazione «a blocco» di tutta la parete (bracing) stabilizza più del risucchio addominale (hollowing) [[quantification-of-lumbar-stability-by-using-2-different-abdominal-activation-str]].

### 6.3 Erettori

Gli erettori sono principali solo dove muovono la colonna: hyperext, back extension 45° e bird dog (moderata), superman (debole). Nelle cerniere d'anca sono stabilizzatori. Per questo il good morning passa a «Femorali» e le iperestensioni inverse (busto fermo, anca che si estende) a «Glutei».

| Esercizi | Principale › sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|
| Crunch | Addome › Retto | Obliqui | Forte (impegno, EMG concorde) |
| Cable crunch, Crunch alla macchina, Crunch inverso, Ab wheel (anche in ginocchio) | Addome › Retto | Obliqui (gran dorsale nell'ab wheel) | Moderata |
| Hanging knee raise, Toes to bar, Leg raises alla sedia romana | Addome › Retto, co-principale ileopsoas | Obliqui, retto femorale | Moderata |
| Leg raises | Addome › Retto, co-principale ileopsoas | Retto femorale | **Discordante** |
| Plank | Addome › nessuna porzione | Trasverso, grande gluteo | Moderata |
| Plank laterale, Suitcase carry, Bicicletta | Addome › Obliqui | Quadrato dei lombi, medio gluteo | Moderata |
| Dragon flag, Hollow, Dead bug, Mountain climber | Addome › Retto | Obliqui, trasverso, ileopsoas | Debole |
| Russian twist, Woodchopper, Pallof, Plank con tocco, Windmill | Addome › Obliqui | Retto, trasverso | Debole |
| Hyperext, Back extension 45°, Bird dog | Lombari › Erettori | Grande gluteo, femorali | Moderata |
| Superman | Lombari › Erettori | Grande gluteo | Debole |

---

## 7. Dove l'evidenza è debole o discordante

### 7.1 Perché l'EMG non basta

L'EMG di superficie dice **quali muscoli lavorano**, non **quanto cresceranno**. L'ampiezza del segnale non è forza. La normalizzazione sulla contrazione massima isometrica vale solo per contrazioni isometriche nella stessa posizione in cui è stata registrata, mentre crosstalk (segnale captato dai muscoli vicini) e muscoli pennati falsano i confronti tra regioni [[interpreting-signal-amplitudes-in-surface-electromyography-studies-in-sport-an-2]]. Una seconda revisione critica conclude che l'ampiezza EMG acuta non è un indicatore validato della crescita a lungo termine [[longing-for-a-longitudinal-proxy-acutely-measured-surface-emg-amplitude-is-not-a]]. Una revisione del 2026 aggiunge che le etichette degli esercizi nascondono una grande variabilità di fase e di vincolo, e che dorsale e trapezio sono poco misurati negli stacchi [[beyond-exercise-labels-a-critical-review-of-constraint-and-phase-dependent-biome]]. La prova empirica decisiva resta l'RCT su hip thrust e squat: l'EMG più alta non si è tradotta in più crescita [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]].

C'è un punto che le fonti non esplicitano. **Molti studi EMG concordanti non sono molte conferme indipendenti**: replicano la stessa misura non validata. Per questo la mappa non promuove mai a «forte» un'attribuzione di sotto-muscolo basata solo sull'EMG.

### 7.2 I 15 casi discordanti, raggruppati per tipo di disaccordo

| Tipo di disaccordo | Esercizi | Lettura adottata |
|---|---|---|
| EMG contro crescita misurata | Hip thrust | Gluteo principale; crescita uguale allo squat |
| EMG contro meccanica (chi muove e chi stabilizza) | Stacco da terra, Stacco con trap bar, Good morning, Kettlebell swing, Leg raises | Motore primario; lo stabilizzatore va tra i secondari |
| Imaging contro imaging | Curl inclinato, Curl alla Scott | Nessun capo; differenza tra bicipite e brachiale |
| EMG contro EMG | Panca declinata, Reverse fly, Hammer curl, Reverse curl | Muscolo intero o porzione più prudente |
| Quota quadricipiti/glutei/adduttori | Squat sumo, Affondi indietro | Principale per meccanica, nota sull'esecuzione |
| Funzione mista petto/dorsale | Pullover manubrio | Co-principali |

### 7.3 Debolezze strutturali della letteratura

Sono quattro:
- **Campioni piccoli e omogenei.** Quasi sempre 7-30 giovani uomini. Lo studio sui rematori aveva 7 soggetti [[comparison-of-different-rowing-exercises-trunk-muscle-activation-and-lumbar-spin]], quello sullo squat profondo 8 contro 9 [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-abs]].
- **Grande variabilità individuale.** La stessa scheda produce distribuzioni diverse della crescita da persona a persona [[individual-distribution-of-muscle-hypertrophy-among-hamstring-muscle-heads-addin]].
- **Muscoli non misurabili.** Brachiale, capo mediale del tricipite, trasverso, piccolo gluteo, quadrato dei lombi, romboidi (che stanno sotto il trapezio).
- **Strumenti senza conseguenze pratiche.** L'ecografia automatizzata del petto è promettente, ma per ora è solo un lavoro metodologico, senza esiti di allenamento [[automated-analysis-of-pectoralis-major-thickness-in-pec-fly-exercises-evolving-f]].

**Posizione:** le 113 righe «deboli» non sono un fallimento della ricerca. Sono la descrizione corretta di esercizi che nessuno ha studiato. L'app deve mostrarle come attribuzioni «per analogia», non nasconderle.

---

## 8. Regole di classificazione per il database degli esercizi

### 8.1 Le regole

1. **Muscolo principale = motore primario.** È il muscolo che produce il momento articolare che definisce il movimento. Gli stabilizzatori isometrici (erettori negli stacchi, retto nei leg raise) vanno tra i secondari anche se hanno l'EMG più alta.
2. **Sotto-muscolo solo se le prove separano le porzioni.** Serve almeno uno studio di crescita (risonanza o ecografia), oppure almeno tre studi EMG normalizzati concordanti e coerenti con l'anatomia. Altrimenti `null`, mostrato come «tutto il muscolo».
3. **Scala delle prove.**
   - Forte (crescita): imaging su quell'esercizio o su uno meccanicamente identico.
   - Forte (impegno): revisione o almeno tre EMG concordanti, solo per dire *quale muscolo* lavora.
   - Moderata: 2-3 EMG, oppure un solo studio di imaging piccolo o estrapolato.
   - Debole: un solo EMG, o sola anatomia, o estrapolazione da una variante.
   - Discordante: quando le prove si contraddicono, e prevale su tutte le altre.
4. **L'imaging prevale sull'EMG.** Se uno studio di crescita contraddice EMG concordanti, la riga diventa discordante e il sotto-muscolo segue l'imaging.
5. **Campo `co_principale` opzionale** per pullover, sollevamenti delle gambe e rematori a gomiti larghi.
6. **Campo `tipo_evidenza`** (imaging / emg / misto / anatomia-biomeccanica), così l'utente vede *di che tipo* è la prova. Nel JSON: 112 anatomia, 108 EMG, 18 imaging, 12 misto.
7. **Il volume settimanale** si conta pieno sul principale e ridotto sui secondari. Non lo si conta mai su un sotto-muscolo `null`.

### 8.2 Ricaduta sulla mappa

Delle 8 righe «forte», 5 sono crescita misurata: curl bilanciere dritto ed EZ (a livello di muscolo), overhead extension, squat con bilanciere, calf in piedi. Le altre 3 sono impegno con EMG concordante o intramuscolare: push-up plus [[relative-balance-of-serratus-anterior-and-upper-trapezius-muscle-activity-during]], extrarotazione ai cavi [[electromyographic-analysis-of-the-rotator-cuff-and-deltoid-musculature-during-co]] e crunch. Raccomando di mostrare in UI questa distinzione: un «forte» basato sull'EMG non promette crescita.

### 8.3 Implicazioni future

Il punto debole della mappa è anche la sua opportunità. Gli studi con risonanza degli ultimi tre anni (tricipite, polpaccio, femorali, flessori del gomito) vengono quasi tutti dallo stesso filone sulla lunghezza muscolare, e ognuno ha cambiato una riga della mappa. Si possono aspettare studi su rematori, alzate laterali e affondi. Con ogni probabilità l'EMG ad alta densità renderà più solide le attribuzioni regionali di dorsale e trapezio, mentre le promesse sui capi del bicipite verranno smentite. Per FitSup questo significa versionare la mappa (campo `versione`) e legare ogni riga alle sue fonti. Così un nuovo studio di imaging aggiorna automaticamente il livello di evidenza di tutto il gruppo di esercizi meccanicamente identici, senza rifare la classificazione a mano. C'è anche un vantaggio di prodotto: un'app che dice «qui le prove sono deboli» si distingue in un mercato dove ogni curl «isola il capo lungo».

**Posizione finale:** la gerarchia «crescita misurata > EMG normalizzata > anatomia», con il motore primario come definizione di «principale», è l'unico criterio che produce una mappa allo stesso tempo granulare, verificabile e onesta. Le 27 modifiche proposte ne sono la conseguenza diretta, non scelte di gusto.
