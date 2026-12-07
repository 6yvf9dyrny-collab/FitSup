# FitSup, secondo studio: verifica dei muscoli dei 250 esercizi

**Sintesi.** Il database di FitSup sceglie quasi sempre il muscolo principale giusto. Su 250 esercizi, **141 sono corretti, 57 da correggere e 52 incerti**, e solo due righe cambiano gruppo, per coerenza: Affondi indietro (#76) e Step-up (#79) passano ai Quadricipiti, come i loro gemelli #247 e #204. Gli errori veri sono di struttura. La colonna «altri principali» è piena in 5 righe su 250, e in tutte lo stesso muscolo è contato anche tra i secondari. I sotto-muscoli non seguono le prove: i capi del bicipite compaiono in 6 righe senza che nessuno studio li abbia misurati, mentre i capi del bicipite femorale, che la risonanza separa, non esistono nella tassonomia. Ci sono poi righe gemelle codificate in modo diverso e alcuni errori di dati. Le correzioni più solide vengono dagli studi di crescita: nello squat profondo e nella leg press crescono anche grande gluteo e grande adduttore, mentre il retto femorale cresce poco e in modo incostante. Il primo studio va rivisto in due modi: alcune sue decisioni non sono mai arrivate al database, altre sono superate da prove nuove.

## 1. Metodo: come sono stati verificati i muscoli

Per ogni esercizio l'app dice quale muscolo lavora di più (il principale) e quali aiutano (i secondari). Qui ogni scelta è stata ricontrollata sulle ricerche, riga per riga, senza dare per buone le conclusioni del primo studio (file research/notes/final_report_muscle-taxonomy-exercise-emg-c4d762.md).

### A. Quali prove contano di più

1. **Crescita misurata** con risonanza magnetica (RM) o ecografia dopo settimane di allenamento: è la prova diretta che un esercizio fa crescere un muscolo.
2. **Revisioni sistematiche e meta-analisi**, che riassumono molti studi (quasi sempre di EMG): per questo pesano più di un singolo EMG.
3. **EMG ben normalizzata e replicata.** L'elettromiografia (EMG) misura il segnale elettrico del muscolo; *normalizzata* vuol dire espressa in percentuale della contrazione massima volontaria (MVIC) dello stesso muscolo.
4. **Biomeccanica:** il momento articolare, cioè la forza di rotazione che un muscolo produce attorno a un'articolazione. Decide quando mancano i dati.
5. **Anatomia** e cataloghi di esercizi, solo come appoggio debole.

**La crescita vince sull'EMG** perché le due misure a volte divergono. Nell'hip thrust il vasto laterale ha un'EMG simile a quella dello squat (99,5% contro 110% MVIC) [[a-comparison-of-gluteus-maximus-biceps-femoris-and-vastus-lateralis-electromyogr]], eppure in 9 settimane lo squat fa crescere i quadricipiti molto più dell'hip thrust [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]. Quando concordano, come per retto femorale e grande gluteo nella leg press [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]], l'EMG resta un'indicazione utile.

Una seconda regola vale ovunque: la percentuale di MVIC non si confronta tra muscoli diversi, perché i test massimi di due muscoli non sono equivalenti. Dove l'unico dato è un confronto tra muscoli, serve solo a spareggiare e il grado resta «debole». Si confronta invece lo stesso muscolo tra esercizi diversi, come fa lo studio che misura ogni muscolo della schiena in otto esercizi [[electromyographic-analysis-of-the-back-muscles-during-various-back-exercises]].

### B. Che cosa vuol dire «principale»

Il database non definisce il campo, e così la stessa parola indica cose diverse in righe diverse. Qui vale questa definizione.

- **Principale:** dove esistono studi di crescita, il muscolo che cresce di più; dove mancano, il muscolo con il momento articolare principale, con l'EMG confrontata solo dentro lo stesso muscolo.
- **Altri principali (co-principali):** muscoli che crescono in misura confrontabile, con prova almeno moderata. Con la sola EMG l'aggiunta resta facoltativa, così la colonna non si gonfia.
- **Secondari:** sinergisti (aiutano il movimento) e stabilizzatori (lavorano fermi, come gli erettori nello squat).
- **Sotto-muscolo:** solo se crescita o EMG replicata separano davvero le porzioni; altrimenti il muscolo intero.

La definizione conta perché l'app calcola il volume settimanale: il primo studio dà 1 serie a principale e co-principali e ½ ai secondari. Un muscolo segnato per errore riceve volume che non lo fa crescere; uno che cresce ma non è segnato viene sottostimato.

### C. Verdetti, gradi e priorità

|Voce|Significato|
|---|---|
|corretto|Principale, sotto-muscolo e secondari reggono; al massimo una nota facoltativa|
|da correggere|Almeno un campo è contraddetto dalle prove o incoerente con un esercizio identico|
|incerto|Mancano dati diretti; la proposta è provvisoria|
|forte|Due o più studi di crescita concordi, oppure errore di dati evidente|
|moderata|Uno studio di crescita, crescita su un esercizio quasi identico, o più EMG concordi con una ragione meccanica|
|debole|Un solo EMG, sola biomeccanica, anatomia o analogia|
|P1|Errori di dati e righe gemelle incoerenti: costano poco e falsano subito volume e filtri|
|P2|Correzioni sostenute da crescita misurata|
|P3|Correzioni da EMG o biomeccanica, e casi incerti|
|P4|Descrizioni e nomi|

### D. Controllo dei codici

Ogni riga è stata confrontata con i 17 gruppi e i 43 sotto-muscoli del primo studio. Nessun codice è inventato. In 35 righe il sotto-muscolo è un id di gruppo («petto», «bicipiti», «addome»…). Non è un errore: vuol dire «tutto il muscolo», come il valore vuoto del primo studio. Basta scrivere la convenzione e verificare che l'app la legga così.

### E. Limiti

Quasi tutti gli studi di crescita seguono giovani poco allenati per 6-12 settimane. Mancano del tutto per rematori, lat machine, spinte sopra la testa, trapezio, dentato, addome, adduttori alle macchine, avambracci, affondi e step-up. Lì nessun verdetto supera il grado «moderata». Alcuni studi chiave sono stati letti solo nel riassunto, tra cui quello sullo squat a diverse profondità [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]] e quello di Zebis sui femorali [[kettlebell-swing-targets-semitendinosus-and-supine-leg-curl-targets-biceps-femor]].

## 2. Verdetti in sintesi

Più della metà degli esercizi è già a posto, e quasi tutte le correzioni toccano i muscoli che aiutano, non quello principale.

|Gruppo (etichetta attuale)|Righe|Corretti|Da correggere|Incerti|
|---|---|---|---|---|
|Petto (anche «Petto alto/basso»)|26|16|4|6|
|Spalle (i tre «Deltoidi»)|30|13|11|6|
|Dorsali (oggi «Schiena»)|28|23|1|4|
|Trapezio e romboidi|4|4|0|0|
|Dentato|4|3|0|1|
|Bicipiti (anche «Brachiale»)|19|9|7|3|
|Tricipiti|19|15|3|1|
|Avambracci|8|5|0|3|
|Addome|23|10|8|5|
|Lombari|4|1|0|3|
|Glutei|25|11|5|9|
|Quadricipiti|30|11|13|6|
|Femorali|13|10|1|2|
|Adduttori|7|2|2|3|
|Polpacci|9|8|1|0|
|Tibiali (oggi «Altro»)|1|0|1|0|
|**Totale**|**250**|**141**|**57**|**52**|

Il gruppo «Flessori dell'anca» non è principale in nessuna riga: l'ileopsoas compare solo come co-principale nei sollevamenti delle gambe.

Sei conclusioni contano più dei numeri.

1. **La colonna «altri principali» è il difetto più grande.** Oggi contiene solo codici doppi (capitolo 4), mentre le prove chiedono di riempirla, con grado almeno moderato, in 8 righe: squat profondi, leg press e leg extension.
2. **Il principale è giusto quasi ovunque:** due cambi per coerenza con le righe gemelle (#76, #79), tre proposte incerte (#223, #224, #229), due righe che passano ai Femorali se la schiena resta neutra (#58, #190) e cinque gruppi scritti male (#86, #143, #35, #153, #154).
3. **Nelle gambe la crescita misurata corregge l'EMG**, ed è lì che si concentrano le correzioni con le prove migliori.
4. **Una sola regola per i sotto-muscoli** toglie i capi del bicipite, il petto basso come principale e l'adduttore lungo alle macchine, e chiede invece di separare i capi del bicipite femorale.
5. **Le righe gemelle discordi** sono l'errore più dannoso per l'utente, perché mandano il volume dello stesso gesto in gruppi diversi.
6. **Gli incerti sono quasi tutti esercizi mai studiati** (macchine, kettlebell, esercizi globali, varianti del core), non casi in cui le prove si contraddicono.

## 3. Verifica esercizio per esercizio, per gruppo muscolare

Per ogni gruppo ci sono i numeri delle righe corrette e le prove che decidono. Le righe da correggere o incerte, con la correzione, sono nella tabella finale.

### A. Petto (26 righe)

**Corrette** (grado moderato): 1, 2, 3, 7, 9, 87, 88, 89, 90, 92, 93, 95, 96, 100, 101, 103.

Il gran pettorale come principale di panche, croci e push-up non è in discussione; il dubbio riguarda la porzione. A 30° di inclinazione il fascio alto (clavicolare, codice petto_alto) ha il picco di EMG, oltre i 45° prevale il deltoide anteriore [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]. La meta-analisi di 23 studi trova però che l'inclinata riduce il fascio sternale (la parte centrale e bassa, codici petto_medio e petto_basso) senza alzare in modo significativo il fascio alto, e che la declinata aumenta lo sternale, non il fascio basso [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]].

L'unico studio di crescita (47 non allenati, letto nel riassunto) dà più crescita alta con l'inclinata in un sito su tre [[12]]; croci e panca crescono allo stesso modo in ogni sito [[dumbbell-bench-press-and-dumbbell-fly-elicit-journal-of-strength-conditioning-re]]. «Petto alto» regge quindi solo per le spinte a circa 30°, con prova moderata; «petto basso» non regge come principale in nessuna riga.

**Il pullover con manubrio (#102)** resta al petto: confrontando lo stesso muscolo, il pettorale lavora di più nel pullover libero, mentre dorsale e tricipite hanno il massimo nel pulldown a braccia tese, che quindi resta ai dorsali (#18, #106) [[comparison-of-electromyographic-activity-during-barbell-pullover-and-straight-ar]]. Il problema è solo il nome comune.

### B. Spalle (30 righe)

**Corrette** (grado moderato, senza crescita misurata): 20, 21, 22, 26, 28, 127, 129, 131, 132, 133, 139, 140, 249.

Le alzate laterali sono l'unico esercizio di spalla con crescita misurata: il deltoide laterale cresce del 3,3-4,6% con manubri e con cavi, senza differenze tra i due [[frontiers-dumbbell-versus-cable-lateral-raises-for-lateral-deltoid-hypertrophy-a]]. La rotazione dell'omero sposta però il lavoro tra i capi: ruotato in fuori domina l'anteriore (~80%), ruotato in dentro il posteriore (~85%) [[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-2]]. Nelle spinte sopra la testa anteriore e laterale lavorano insieme (33% e 28% MVIC) [[different-shoulder-exercises-affect-the-activation-of-deltoid-portions-in-resist]], e dietro la nuca salgono laterale e posteriore [[frontiers-front-vs-back-and-barbell-vs-machine-overhead-press-an-electromyograph]], ma senza crescita misurata il laterale resta secondario.

Le righe da correggere sono quasi tutte di dati. Nell'Extrarotazione (#143) il motore è l'infraspinato, un muscolo della cuffia dei rotatori (codice cuffia) [[selective-activation-of-the-infraspinatus-during-various-shoulder-external-rotat]], confermato anche con elettrodi ad ago [[regional-electromyography-of-the-infraspinatus-and-supraspinatus-muscles-during]].

### C. Dorsali, oggi «Schiena» (28 righe)

**Corrette** (grado moderato): 10, 11, 12, 13, 14, 15, 16, 17, 37, 104, 105, 106, 107, 108, 109, 110, 111, 113, 115, 117, 118, 119, 248.

Per dorsale, trapezio e romboidi non esiste alcuno studio di crescita. Il gran dorsale resta principale di lat machine, trazioni e rematori: nelle tirate lavora più del bicipite [[calculating-set-volume-for-the-limb-muscles-with-the-performance-of-multi-joint]], e la presa prona lo attiva più della supina a ogni larghezza [[grip-width-and-forearm-orientation-effects-on-journal-of-strength-and-conditioni]].

Per i rematori la tesi del trapezio medio ha un argomento serio: confrontando lo stesso muscolo tra otto esercizi, il trapezio medio ha i valori più alti nei rematori e il dorsale nelle trazioni [[electromyographic-analysis-of-the-back-muscles-during-various-back-exercises]]. Nel rematore seduto la presa stretta alza il dorsale del 23,7%, quella larga il trapezio del 17-19% con un carico più leggero [[high-density-surface-electromyography-excitation-of-prime-movers-in-the-narrow-v]]. Basta per tenere trapezio medio e romboidi primi secondari nei rematori a presa prona (#13, #17, #110 lo sono già). Farne co-principali sarebbe difendibile, ma qui ogni co-principale richiede crescita misurata, anche dove il principale si regge sul momento articolare, per non gonfiare il volume. La stessa soglia tiene secondario il deltoide laterale nelle spinte. Va rivista alla prima RM sui rematori. Nei rematori a petto appoggiato o alla macchina decide l'apertura dei gomiti, che il database non indica.

### D. Trapezio e romboidi (4 righe), dentato (4 righe)

**Corrette** (grado moderato): 19, 123, 124, 125; 50, 51, 172.

La scrollata dà l'attivazione più alta del trapezio alto [[intramuscular-activation-of-scapular-stabilizing-muscles-during-shrug-exercise-a]]. Il dentato è massimo nel push-up plus (con spinta finale delle scapole in avanti) e nel push-up inclinato [[shoulder-electromyography-activity-during-push-up-variations-a-scoping-review-ka]]. Il «Serratus al cavo» (#171) è incerto solo perché il nome non dice il gesto.

### E. Bicipiti, compreso il gruppo «Brachiale» (19 righe)

**Corrette** (grado moderato): 30, 36, 144, 145, 146, 147, 148, 149, 152.

Nessuno studio misura separatamente capo lungo e capo breve. Nello studio con RM più preciso il curl inclinato fa crescere un po' di più il bicipite (+22,1% contro +18,9%), lo Scott il brachiale (+21,1% contro +17,1%) e il brachioradiale (+17,6% contro +13,5%), con crescita totale uguale [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]]. Gli studi che usano lo stesso profilo di resistenza non trovano differenze tra spalla flessa ed estesa [[comparison-between-shoulder-flexed-and-extended-positions-in-elbow-flexion-res-2]], nemmeno nel brachiale tra Scott e curl Bayesian [[comparison-between-shoulder-flexed-and-extended-positions-in-elbow-flexion-resis]].

La posizione della spalla sposta quindi pochi punti tra muscoli diversi, non tra i capi dello stesso muscolo: le 6 righe con un capo tornano a «bicipiti». Il vantaggio del brachiale nello Scott (4 punti, g=0,33, un solo studio, profili di resistenza diversi) non basta per un co-principale: resta primo secondario in tutti i curl. Gli hammer curl restano incerti, perché il brachiale non si misura con l'EMG di superficie e nessuna RM ha studiato la presa neutra.

### F. Tricipiti (19 righe)

**Corrette** (grado moderato): 38, 39, 40, 41, 44, 155, 156, 157, 158, 159, 160, 161, 162, 164, 165.

Qui c'è la prova di sotto-muscolo più forte del braccio: con il braccio sopra la testa il capo lungo cresce del 28,5% contro il 19,6% a braccio neutro, pur con carichi più leggeri del 34-39% [[full-article-triceps-brachii-hypertrophy-is-substantially-greater-after-elbow-ex]]. Push-up stretto, kickback e dip danno l'EMG del tricipite più alta [[electromyographic-analysis-of-the-triceps-brachii-muscle-during-a-variety-of-tri]], e nel dip alla panca prevale il tricipite [[bench-bar-and-ring-dips-do-kinematics-and-muscle-activity-differ]]. **La panca presa stretta (#45)** resta incerta: in panca pettorale e tricipite hanno EMG simile [[a-systematic-review-of-surface-electromyography-analyses-of-the-bench-press-move]], ma è un confronto tra muscoli. Dentro lo stesso muscolo la presa larga usa più il pettorale [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]], quindi la stretta lo usa meno.

### G. Avambracci (8 righe)

**Corrette** (grado debole: sola anatomia): 46, 47, 49, 166, 169.

Non esiste alcuno studio di crescita sugli avambracci. Per flessione ed estensione del polso basta l'anatomia; reverse curl, wrist roller e appeso alla sbarra restano incerti.

### H. Addome (23 righe) e lombari (4 righe)

**Corrette** (grado moderato, sola EMG): 52, 55, 56, 170, 173, 175, 179, 180, 185, 186; 189.

Per il tronco ci sono solo dati EMG. Il retto dell'addome arriva all'81% MVIC nel curl-up e al 78% nel plank [[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]. Retto alto e basso si attivano allo stesso modo (69,6% contro 67,1%) e non si separano [[electromyographic-comparison-of-a-variety-of-abdominal-exercises-to-the-traditio]]. Nel plank laterale il retto lavora poco (5,7-6,8% MVIC) [[electromyographic-analysis-of-abdominal-muscle-activation-during-side-bridge-var]], mentre il medio gluteo supera il 69% MVIC in tre varianti su quattro [[surface-electromyographic-analysis-of-core-trunk-and-hip-muscles-during-selected]].

Il caso più discusso sono **le iperestensioni (#58, #190)**. Con la schiena neutra, come chiede la descrizione, la colonna resta ferma e il movimento è un'estensione d'anca, che attiva in modo selettivo i femorali lunghi [[impact-of-exercise-selection-on-hamstring-muscle-activation-british-journal-of-s]]. Lo conferma una RM: in 10 settimane l'estensione d'anca a 45° fa crescere il capo lungo del bicipite femorale più del Nordic (d=1,03), e anche il semitendinoso [[impact-of-the-nordic-hamstring-and-hip-extension-exercises-on-hamstring-architec]] (studio letto nel riassunto; glutei ed erettori non misurati). I femorali hanno quindi prova moderata; restano incerti il grande gluteo, possibile co-principale, e il ruolo degli erettori. Se FitSup vuole davvero la schiena neutra, le righe diventano «Femorali + Glutei».

### I. Glutei (25 righe)

**Corrette** (grado forte per hip thrust e ponte, moderato per le abduzioni, debole per le altre): 75, 77, 78, 188, 216, 217, 218, 219, 220, 221, 225.

L'hip thrust fa crescere il grande gluteo in RM quanto lo squat [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]; aggiunto a leg press e stacco a gambe tese lo porta da +6,0% a +9,3% [[addition-of-the-barbell-hip-thrust-elicits-greater-increases-in-gluteus-maximus]]. Un solo studio su donne allenate, letto nel riassunto, trova però che lo squat fa crescere il gluteo più dell'hip thrust (9,4% contro 3,7%) [[thieme-e-journals-international-journal-of-sports-medicine-abstract]]. L'hip thrust resta un esercizio da glutei, ma non il migliore.

Il medio gluteo nelle abduzioni è confermato dall'EMG con elettrodi ad ago [[rehabilitation-exercises-for-the-gluteus-medius-muscle-segments-an-electromyogra]]. Il pull-through resta ai glutei anche se lo stacco rumeno è ai femorali: il cavo carica l'anca vicino all'estensione completa, dove lavora il gluteo. Rispetto al rumeno abbassa erettori e femorali (−11% e −13%) [[zaoj6139]]. Stacchi, clean e snatch restano «Glutei» per il momento d'anca, ma senza dati di crescita sono incerti.

### J. Quadricipiti (30 righe)

**Corrette** (grado moderato per squat e presse, debole per affondi e step-up): 66, 67, 198, 199, 200, 202, 204, 212, 241, 245, 247.

È il gruppo con più crescita misurata, e due studi con RM decidono molte righe.

- **Leg press contro leg extension, 12 settimane.** Con la leg press il grande gluteo cresce del 15,4%: i glutei guadagnano 147 cm³, più degli 84 cm³ dell'intero quadricipite. Il grande adduttore cresce del 6,2% (+35 cm³), quanto il vasto laterale (+36 cm³). Il retto femorale cresce solo dell'1,1%, non significativo, contro il 13,2% della leg extension, mentre i vasti crescono in modo simile con i due esercizi (+4,4-6,2% contro +5,0-7,2%). Nella leg extension, in volume assoluto, i vasti guadagnano circa 89 cm³ e il retto circa 31 [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]].
- **Squat completo contro mezzo squat, 10 settimane.** Nel completo crescono adduttori (+6,2%) e grande gluteo (+6,7%), nel mezzo squat solo +2,7% e +2,2%; retto femorale e femorali non cambiano in nessuno dei due [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]].

Il meccanismo spiega il retto femorale. Attraversa anca e ginocchio: quando l'anca si estende insieme al ginocchio, le due azioni si contrastano e il muscolo lavora poco [[unique-activation-of-the-quadriceps-femoris-during-single-and-multi-joint-exerci]]. Ne seguono tre regole: grande gluteo e grande adduttore co-principali negli squat profondi con carico e nella leg press, non negli squat leggeri o al Smith; retto femorale fuori dai multi-articolari; vasti co-principali nella leg extension. Due studi brevi trovano invece crescita del retto con lo squat (ecografia, 7 settimane [[does-back-squat-exercise-lead-to-regional-hypertrophy-among-quadriceps-femoris-m]]; RM, squat con volano, 4 settimane [[frontiers-early-functional-and-morphological-muscle-adaptations-during-short-ter]]): la regola resta, con grado moderato.

Alla lettera, la regola della crescita farebbe della leg press un esercizio da glutei. Ma le percentuali non si confrontano tra muscoli di volume molto diverso, lo studio è uno e il carico è al ginocchio: il gluteo resta co-principale. Il belt squat resta incerto, perché una versione a 90° di ginocchio non ha fatto crescere il gluteo [[frontiers-the-impact-of-resistance-training-on-gluteus-maximus-hypertrophy-a-sys]].

**Gli affondi** seguono una sola regola, Quadricipiti › vasti con il grande gluteo primo secondario. Il passo lungo alza il lavoro del gluteo [[effects-of-step-length-and-stride-variation-during-forward-lunges-on-lower-extre]], ma senza crescita misurata non ne fa un co-principale. Lo stesso vale per lo step-up, anche se una revisione lo mette tra gli esercizi che più attivano il grande gluteo [[gluteus-maximus-activation-during-common-strength-and-hypertrophy-exercises-a-sy]]. Gli studi su #76 e #79 misurano solo la coscia: il passaggio ai Quadricipiti è una scelta di coerenza, decisa dal momento al ginocchio (grado debole). Il gluteo in «altri principali» resta un'opzione.

### K. Femorali (13 righe)

**Corrette** (grado forte per leg curl e Nordic, con più RM concordi; moderato per le altre): 59, 69, 70, 71, 73, 206, 208, 209, 210, 213.

Il semitendinoso come sotto-muscolo di tutti i leg curl e del Nordic è confermato dalla RM. Da seduti cresce di più tutto il gruppo (+14% contro +9%), e la differenza sta nei biarticolari, i muscoli che attraversano anca e ginocchio (+8-24% contro +4-19%) [[greater-hamstrings-muscle-hypertrophy-but-similar-medicine-science-in-sports-exe]]. Il Nordic fa crescere soprattutto semitendinoso e capo breve [[hamstring-muscle-architecture-and-microstructure-changes-following-nordic-hamstr]], il curl ad anca flessa il capo lungo (+19% contro +5%) [[hamstrings-hypertrophy-is-specific-to-the-medicine-science-in-sports-exercise]].

Lo studio contrario di Zebis (bicipite femorale nel curl a pancia in su) usa l'EMG di superficie, che non vede il capo breve, molto attivo nel curl. L'EMG ad alta densità [[highdensity-electromyography-activity-in-various-hamstring-exercises-hegyi-2019]] e la RM non lo confermano. La sua parte sullo swing (più semitendinoso) è invece replicata [[medio-lateral-hamstring-muscle-activity-in-unilateral-vs-bilateral-strength-exer]]. Nei #69 e #70 la nota per capi aspetta la divisione del bicipite femorale (capitolo 7).

**Lo stacco rumeno** fa crescere i femorali del 10% circa, quanto il Nordic [[hamstrings-muscle-architecture-and-morphology-medicine-science-in-sports-exercis]]. **Lo stacco a gambe tese (#72)** ha la descrizione al contrario: rispetto al rumeno eccita di più il grande gluteo e meno il semitendinoso [[an-electromyographic-analysis-of-romanian-step-romanian-and-stiff-leg-deadlift-i]]. Con l'ecografia fa crescere i femorali del 7%, soprattutto il semimembranoso, mentre il Nordic dà l'11%, soprattutto nel semitendinoso (+24%) [[minimal-role-of-hamstring-hypertrophy-in-strength-journal-of-strength-conditioni]].

### L. Adduttori (7), polpacci (9) e tibiali (1)

**Corrette** (grado moderato): 230, 231; 83, 84, 85, 232, 233, 234, 235, 236.

Il grande adduttore lavora come estensore d'anca a ogni angolo, l'adduttore lungo soprattutto quando l'anca flette partendo da estesa [[effect-of-hip-angle-on-neuromuscular-activation-of-the-adductor-longus-and-adduc]]. Lo squeeze con pallone attiva l'adduttore lungo più del Copenhagen [[adductor-longus-activation-during-two-common-hip-adduction-exercises-british-jou]]: è corretto come adduttore lungo. Un modello muscolo-scheletrico guidato dall'EMG, letto nel riassunto, mette invece il Copenhagen a leva lunga ai massimi per tutti gli adduttori, e squat e step-up ai massimi per il grande adduttore [[hip-adductor-muscle-forces-during-strength-medicine-science-in-sports-exercise]]. Copenhagen, cavi ed elastico vanno al gruppo intero.

Il calf in piedi fa crescere il gastrocnemio del 9-12% contro l'1-2% del seduto, e il soleo del 2-3% in entrambi [[frontiers-triceps-surae-muscle-hypertrophy-is-greater-after-standing-versus-seat]]: i calf seduti restano al soleo, con questa nota. Il Tibialis raise (#86) va solo spostato nel gruppo Tibiali.

## 4. Errori evidenti

Sono errori che non dipendono da come si definisce «principale»: si correggono comunque, e quasi tutti costano una sola modifica.

|Errore|Righe|Correzione|
|---|---|---|
|Stesso gesto, principale diverso: affondo indietro|#76 Glutei; #247 e #198 Quadricipiti|Tutti Quadricipiti › vasti|
|Stesso gesto, principale diverso: step-up|#79 Glutei; #204 Quadricipiti|Entrambi Quadricipiti › vasti|
|Due «Dip alle parallele» con principali diversi e petto basso senza prove|#8, #43|#8 Petto senza porzione; nomi distinti|
|Pullover: due righe identiche, e principali opposti con lo stesso nome|#18 = #106; #102 contro #122|Unire #18 e #106; nome con attrezzo e muscolo|
|Curl concentrato con due codici|#36 bicipiti; #151 bic_breve|Entrambi «bicipiti»|
|«Rematore alto al cavo» con gli stessi codici del Face pull|#141, #27|Unire il #141 al #27|
|Codice `cuffia` stampato «Deltoidi posteriori» nel testo dei secondari|23, 24, 25, 134, 135, 136, 238, 250|Una sola modifica: «Cuffia dei rotatori»|
|Gruppo sbagliato o fuori tassonomia|#143 «Deltoidi posteriori»; #86 «Altro»; #35, #153, #154 «Brachiale»|Cuffia; Tibiali; Bicipiti › brachiale|
|Etichetta che contraddice il codice|#42 «Tricipiti» con tri_lungo|«Tricipiti (capo lungo)», come #41|
|Codice contato due volte (1,5 serie invece di 1)|#53, #176, #177, #178 ileopsoas; #102 gran dorsale|Toglierlo dai secondari|
|Descrizione al contrario|#72 «più femorali»|«Più glutei, meno semitendinoso del rumeno»|
|Descrizioni non provate o smentite (nella pressa i piedi non cambiano l'EMG dei quadricipiti [[muscle-activation-and-kinematic-analysis-during-the-inclined-leg-press-exercise]])|#64 «piedi alti = glutei»; #61 «i piedi cambiano il muscolo»; #4 «30-45°»; #18 «isola il dorsale»|Togliere; «circa 30°»|

L'etichetta della cuffia è il più facile: è un errore di mappatura, non di scienza.

## 5. Secondari mancanti o superflui

Con troppi secondari l'app conta volume che non serve; se ne mancano, sottostima un muscolo che lavora davvero.

### A. Superflui

- **Vasti nell'hip thrust** (#74, #214, #215): lavorano molto, ma non crescono.
- **Retto femorale** in hack squat, leg press e wall sit (#61, #64, #196, #203).
- **Soleo negli squat** (#62, #63, #191, #192, #193, #201): nessuna prova di crescita né di lavoro rilevante.
- **Capi del bicipite come secondari** (#31-#34, #150, #151): sono lo stesso muscolo del principale.
- **Stabilizzatori scritti come sinergisti:** deltoide anteriore nel curl EZ (#29), bicipite nelle tirate al mento (#126, #137), retto dell'addome nel front squat (#63), medio gluteo nel Pallof press (#57), grande gluteo alla macchina adduttori (#80).
- **Porzioni senza dati:** petto alto nello Svend press (#97), petto basso nei dip (#43, #163).

Un caso a parte è **il deltoide posteriore nelle alzate laterali**. Il testo dice «Deltoidi posteriori» solo per l'errore di etichetta della cuffia, ma il capo lavora davvero. Con l'omero neutro la sua EMG è vicina a quella del laterale, e con il pollice in giù domina [[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-2]]. La sua crescita non è mai stata misurata (lo studio con ecografia guarda solo il laterale [[frontiers-dumbbell-versus-cable-lateral-raises-for-lateral-deltoid-hypertrophy-a]]). Va aggiunto come secondario facoltativo, di grado debole.

### B. Mancanti

- **Co-principali sostenuti dalla crescita:** grande gluteo e grande adduttore negli squat profondi e nella leg press (#61-#64, #82, #196); vasti nella leg extension (#65, #197).
- **Secondari veri assenti:** grande adduttore nel Copenhagen (#81); brachioradiale nei curl con il braccio dietro (#31, #32, #150); retto femorale nel crunch inverso (#174); ileopsoas nel dead bug (#183); dentato anteriore nel push-up inclinato (#99) e nella Y raise (#138); trapezio alto nella shoulder press alla macchina (#128).
- **Co-principali solo facoltativi** (EMG senza crescita, grado debole; fonti nel capitolo 3 e nella tabella): deltoide laterale nelle spinte sopra la testa, trapezio medio e romboidi nei rematori a presa prona, trapezio alto nelle tirate al mento, trapezio basso nella Y raise, tricipiti nel dip alle parallele, grande gluteo in affondi e step-up, e nello stacco rumeno a una gamba [[frontiers-effects-of-loading-positions-on-the-activation-of-trunk-and-hip-muscle]].

## 6. Nomi ambigui

Il nome è il primo filtro dell'utente: se è ambiguo, si sceglie un esercizio per un muscolo e l'app conta il volume su un altro.

|Righe|Problema|Nome proposto|
|---|---|---|
|44, 161 / 78, 219|«Kickback» indica un esercizio per i tricipiti e uno per i glutei|«Kickback tricipiti ai cavi / manubrio»; «Kickback glutei ai cavi / alla macchina»|
|8 / 43|Due «Dip alle parallele»|«… busto inclinato» / «… busto dritto»|
|18, 106 / 102, 122|«Pullover» con principali opposti; #18 e #106 uguali|Tenere «Pulldown a braccia tese»; «Pullover manubrio (petto)»|
|58, 190 / 188, 226|Iperestensioni, back extension e reverse hyper si confondono; il #226 è un kickback|«Iperestensioni a 45° (corpo libero / con peso)»; #226 «Kickback glutei a busto inclinato»|
|1, 4|«Chest manubri» non dice la panca; «45°» va oltre l'angolo utile|«Panca piana manubri», «Panca inclinata manubri (30°)»|
|77, 217 / 74|Glute bridge e hip thrust: l'appoggio non è nel nome|Precisare «schiena a terra» o «schiena sulla panca»|
|141 / 27|«Rematore alto» si confonde con face pull e tirata al mento|Unire il #141 al «Face pull» (stessi codici, stesso gesto)|
|53, 178|«Sedia romana» indica anche la panca delle iperestensioni|«Leg raise a terra»; «Knee raise alla sedia verticale»|
|75 / 80|«Abductor» e «Adductor machine» quasi uguali|«Macchina abduttori» / «Macchina adduttori»|
|42|«French press» indica spesso lo skull breaker|«Estensione sopra la testa con manubrio»|
|192 / 193|Lo stesso gesto|«Goblet squat (manubrio / kettlebell)»|
|135|Su un fianco o prono?|«Alzata laterale sdraiato su un fianco»|
|86, 237, 186|Inglese o poco chiari|«Sollevamento delle punte (tibiale)», «Saltelli sulle punte», «Crunch bicicletta»|

## 7. Dove il primo studio va rivisto

Il primo studio ha costruito la tassonomia e quasi tutte le sue scelte reggono.

### A. Decisioni del primo studio mai applicate

Dei 27 cambi proposti dal primo studio, 19 sono nel database; gli 8 mancanti si raccolgono in cinque punti.

- **I capi del bicipite** (#31-#34, #150, #151): il primo studio li aveva tolti, ma sono tornati come «enfasi» senza prove nuove.
- **Il Tibialis raise** (#86), ancora in «Altro».
- **L'Extrarotazione** (#143), applicata a metà: sotto-muscolo cuffia, gruppo ancora «Deltoidi posteriori».
- **La migrazione dalle 24 vecchie etichette ai 17 gruppi.** Nella colonna del muscolo compaiono ancora «Schiena», «Deltoidi anteriori», «Petto alto», «Brachiale», «Altro»; gli errori dei #42, #86 e #143 nascono da qui.
- **Il campo co-principale**, applicato solo a leg raise e pullover, con il codice doppio (capitolo 4).

### B. Regole da cambiare alla luce delle prove

|Regola del primo studio|Revisione|Grado|
|---|---|---|
|«Principale» = motore primario, inteso come momento articolare|Prima la crescita misurata, poi il momento articolare|moderata|
|Grande gluteo e grande adduttore solo secondari in squat e leg press|Co-principali negli squat profondi e nella leg press|moderata (gluteo e adduttore: tre RM e un modello di forze)|
|Leg extension: retto femorale principale, vasti secondari|Vasti co-principali; il retto femorale resta il sotto-muscolo|moderata|
|Hip thrust «discordante»|Grande gluteo con prova forte|forte|
|Un solo bicipite femorale|Dividerlo in capo lungo e capo breve (da 43 a 44 sotto-muscoli), o almeno una nota nei leg curl: la RM li separa per esercizio|moderata|
|Stacco rumeno «debole»|«Moderata», con una prova di crescita|moderata|
|Curl inclinato e Scott «discordanti»|Non discordanti: gli studi misurano cose diverse|moderata|
|Copenhagen all'adduttore lungo|Tutto il gruppo degli adduttori [[hip-adductor-muscle-forces-during-strength-medicine-science-in-sports-exercise]]|moderata|
|Panca inclinata «forte» a 30-45°|«Moderata», a circa 30°|moderata|
|Dip alle parallele al petto basso|Petto senza porzione|debole|
|Rematori a gomiti larghi: trapezio medio co-principale|Solo primo secondario finché manca la crescita|debole|
|Calf in piedi meglio del seduto, attribuito a Kassiano 2023|Il dato è di Kinoshita/Maeo 2023 [[frontiers-triceps-surae-muscle-hypertrophy-is-greater-after-standing-versus-seat]]|fonte|

### C. Regole confermate

Restano valide:

- sotto-muscolo solo dove le prove separano le porzioni;
- capo lungo del tricipite sopra la testa;
- gastrocnemio nei calf in piedi;
- retto dell'addome senza divisione alto/basso;
- semitendinoso in tutti i curl;
- pesi del volume (1 ai principali, ½ ai secondari).

### D. Che cosa aspettarsi nei prossimi anni

Quasi tutte le correzioni forti vengono da risonanze del 2019-2026 sull'arto inferiore. Rematori, spalle, core e adduttori restano senza studi di crescita. Conviene quindi salvare per ogni riga grado e fonte, così una nuova RM sui rematori o sugli affondi aggiornerà in blocco tutte le righe meccanicamente uguali. Le promozioni basate sulla sola EMG vanno trattate come reversibili: la ricerca recente ha già ridimensionato l'EMG con l'hip thrust e con il curl di Zebis. La direzione probabile è meno sotto-muscoli nella parte alta del corpo e più co-principali in quella bassa.

## 8. Tabella completa delle correzioni proposte

Le 109 righe da correggere (57) o incerte (52) sono in ordine di priorità e poi di numero. «Attuale» riporta solo i campi che cambiano (gruppo › sotto-muscolo; «altri» = altri principali; «sec.» = sotto-muscoli secondari). Il segno «—» nella fonte indica che non esiste uno studio diretto e la proposta viene da anatomia, analogia o da un errore di dati.

|Pr.|#|Esercizio|Attuale|Verdetto|Correzione proposta|Grado|Fonte|
|---|---|---|---|---|---|---|---|
|P1|8|Dip alle parallele|Petto basso › petto_basso|correggere|Petto › petto (tutto); nome «busto inclinato»|debole|[[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]]|
|P1|18|Pullover ai cavi|Schiena › gran_dorsale; sec. petto_medio; «isola il dorsale»|correggere|Unire al #106; petto senza porzione; togliere «isola il dorsale»|moderata|[[comparison-of-electromyographic-activity-during-barbell-pullover-and-straight-ar]]|
|P1|23|Lateral raises|cuffia stampata «Deltoidi posteriori»|correggere|Etichetta «Cuffia dei rotatori»; delt_post secondario facoltativo|forte|[[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-2]]|
|P1|24|Alzate laterali ai cavi|come #23|correggere|come #23|forte|[[frontiers-dumbbell-versus-cable-lateral-raises-for-lateral-deltoid-hypertrophy-a]]|
|P1|25|Lateral machine|come #23|correggere|come #23; nome «Alzate laterali alla macchina»|forte|[[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-2]]|
|P1|31|Curl su panca inclinata|Bicipiti (capo lungo) › bic_lungo; sec. bic_breve, brachiale|correggere|Bicipiti › bicipiti; sec. brachiale, brachioradiale|moderata|[[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]]|
|P1|32|Bayesian curl ai cavi|Bicipiti (capo lungo) › bic_lungo|correggere|come #31|moderata|[[comparison-between-shoulder-flexed-and-extended-positions-in-elbow-flexion-res-2]]|
|P1|33|Spider curl|Bicipiti (capo breve) › bic_breve|correggere|Bicipiti › bicipiti; sec. brachiale, brachioradiale (analogia con lo Scott)|moderata|[[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]]|
|P1|34|Curl alla Scott|Bicipiti (capo breve) › bic_breve|correggere|Bicipiti › bicipiti; sec. brachiale (primo), brachioradiale|moderata|[[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]]|
|P1|35|Hammer curl|Brachiale › brachiale|incerto|Gruppo Bicipiti › brachiale; muscolo da confermare|debole|—|
|P1|42|French press manubrio|etichetta «Tricipiti», codice tri_lungo|correggere|Etichetta «Tricipiti (capo lungo)»|forte|[[full-article-triceps-brachii-hypertrophy-is-substantially-greater-after-elbow-ex]]|
|P1|43|Dip alle parallele (tricipiti)|sec. petto_basso, delt_ant|correggere|Petto senza porzione; nome «busto dritto»|debole|[[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]]|
|P1|53|Leg raises|altri ileopsoas; sec. ileopsoas, retto_femorale, obliqui|correggere|Togliere ileopsoas dai secondari|moderata|—|
|P1|72|Stacco a gambe tese|descrizione «più femorali»|correggere|«Più glutei, meno semitendinoso del rumeno»|moderata|[[an-electromyographic-analysis-of-romanian-step-romanian-and-stiff-leg-deadlift-i]]|
|P1|76|Affondi indietro|Glutei › gluteo_grande; sec. vasti|correggere|Quadricipiti › vasti, per coerenza con #247; gluteo_grande primo secondario o in «altri»|debole|[[comparative-analysis-of-quadriceps-electromyography-during-bodyweight-strength-e]]|
|P1|79|Step-up|Glutei › gluteo_grande; sec. vasti|correggere|come #76 (uguale al #204); la fonte misura solo la coscia|debole|[[comparison-of-thigh-muscle-activations-in-single-leg-exercises-bench-squat-step]]|
|P1|86|Tibialis raise|Altro › tibiale_ant|correggere|Gruppo Tibiali|moderata|—|
|P1|102|Pullover manubrio|altri gran_dorsale; sec. gran_dorsale|correggere|Togliere gran_dorsale dai secondari (è già in «altri»)|moderata|[[effects-of-the-pullover-exercise-on-the-pectoralis-major-and-latissimus-dorsi-mu]]|
|P1|134|Alzate laterali sedute|come #23|correggere|come #23|forte|[[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-2]]|
|P1|136|Alzate laterali con elastico|come #23|correggere|come #23|forte|[[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-2]]|
|P1|141|Rematore alto al cavo|codici uguali al #27|correggere|Unire al #27 (stessi codici, stesso gesto)|debole|—|
|P1|143|Extrarotazione ai cavi|Deltoidi posteriori › cuffia|correggere|Gruppo Spalle › Cuffia dei rotatori|moderata|[[selective-activation-of-the-infraspinatus-during-various-shoulder-external-rotat]]|
|P1|150|Drag curl|Bicipiti (capo lungo) › bic_lungo|correggere|come #31|moderata|[[similar-regional-hypertrophy-of-the-elbow-flexor-muscles-in-response-to-low-load]]|
|P1|151|Curl concentrato al cavo|Bicipiti (capo breve) › bic_breve|correggere|Bicipiti › bicipiti, come il #36 (analogia con lo Scott)|debole|[[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]]|
|P1|153|Hammer curl alla corda|Brachiale › brachiale|incerto|come #35|debole|—|
|P1|154|Cross body hammer curl|Brachiale › brachiale|incerto|come #35|debole|—|
|P1|176|Hanging knee raise|altri ileopsoas; sec. ileopsoas|correggere|come #53|moderata|—|
|P1|177|Toes to bar|altri ileopsoas; sec. ileopsoas|correggere|come #53|moderata|—|
|P1|178|Leg raises alla sedia romana|altri ileopsoas; sec. ileopsoas|correggere|come #53|moderata|—|
|P2|61|Hack squat|sec. gluteo_grande, grande_adduttore, retto_femorale|correggere|Gluteo_grande e grande_adduttore in «altri»; togliere retto_femorale e «i piedi cambiano il muscolo»|moderata|[[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]]|
|P2|62|Squat bilanciere|sec. gluteo_grande, grande_adduttore, soleo, erettori|correggere|Gluteo_grande e grande_adduttore in «altri» (almeno al parallelo); togliere soleo (senza dati)|moderata|[[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]]|
|P2|63|Front squat|sec. come #62 più retto_addome|correggere|come #62; togliere anche retto_addome (stabilizza)|moderata|[[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]|
|P2|64|Leg press|sec. retto_femorale, gluteo_grande, grande_adduttore|correggere|come #61; togliere «piedi alti = glutei»|moderata|[[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]]|
|P2|65|Leg extension|Quadricipiti › retto_femorale; sec. vasti|correggere|Vasti in «altri»; descrizione: schienale reclinato|moderata|[[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]]|
|P2|68|Sissy squat|Quadricipiti › retto_femorale; sec. vasti|incerto|come #65, senza dati diretti|debole|[[full-article-the-effects-of-hip-flexion-angle-on-quadriceps-femoris-muscle-hyper]]|
|P2|74|Hip thrust|sec. femorali, grande_adduttore, vasti|correggere|Togliere vasti|moderata|[[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]|
|P2|82|Squat sumo|sec. grande_adduttore, adduttore_lungo, gluteo_grande|correggere|Gluteo_grande e grande_adduttore in «altri»|moderata|[[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]]|
|P2|194|Pendulum squat|sec. gluteo_grande, grande_adduttore|incerto|Co-principali come #61 se profondo e pesante|debole|[[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]]|
|P2|195|Belt squat|come #194|incerto|come #194|debole|[[frontiers-the-impact-of-resistance-training-on-gluteus-maximus-hypertrophy-a-sys]]|
|P2|196|Leg press a un piede|sec. retto_femorale, gluteo_grande, gluteo_medio|correggere|Togliere retto_femorale; gluteo_grande e grande_adduttore in «altri»|moderata|[[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]]|
|P2|197|Leg extension a una gamba|come #65|correggere|come #65|moderata|[[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]]|
|P2|203|Wall sit|sec. retto_femorale|correggere|Togliere retto_femorale|moderata|[[unique-activation-of-the-quadriceps-femoris-during-single-and-multi-joint-exerci]]|
|P2|214|Hip thrust macchina|sec. vasti|correggere|Togliere vasti|moderata|[[a-comparison-of-gluteus-maximus-biceps-femoris-and-vastus-lateralis-electromyogr]]|
|P2|215|Hip thrust Smith|sec. vasti|correggere|Togliere vasti|moderata|[[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]|
|P3|5|Croci cavo alto|Petto basso › petto_basso|incerto|Petto › petto_medio; petto_basso solo secondario|debole|[[dumbbell-bench-press-and-dumbbell-fly-elicit-journal-of-strength-conditioning-re]]|
|P3|6|Croci cavi bassi|Petto alto › petto_alto|incerto|Petto › petto_medio; petto_alto secondario|debole|[[dumbbell-bench-press-and-dumbbell-fly-elicit-journal-of-strength-conditioning-re]]|
|P3|27|Face pull|Deltoidi posteriori › delt_post|incerto|Tenere; nessuno studio diretto|debole|[[effect-of-hand-position-on-emg-activity-of-the-journal-of-strength-and-condition]]|
|P3|29|Curl bilanciere EZ|sec. delt_ant|correggere|Togliere delt_ant (assente negli altri curl)|debole|—|
|P3|45|Panca presa stretta|Tricipiti; sec. petto_medio|incerto|Tenere; petto co-principale solo facoltativo|debole|[[a-systematic-review-of-surface-electromyography-analyses-of-the-bench-press-move]]|
|P3|48|Reverse curl|Avambracci › brachioradiale|incerto|Tenere per convenzione (presa prona: il brachioradiale non sale)|debole|[[biceps-brachii-and-brachioradialis-excitation-in-biceps-curl-exercise-different]]|
|P3|54|Dragon flag|Addome › retto_addome|incerto|Tenere; analogia con l'ab wheel|debole|[[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]|
|P3|57|Pallof press|sec. gluteo_medio|correggere|Togliere gluteo_medio (stabilizza, non muove)|debole|—|
|P3|58|Hyperext|Lombari › erettori; sec. femorali, gluteo_grande|incerto|Femorali in «altri» (crescita misurata), gluteo_grande possibile; con schiena neutra Femorali + Glutei|moderata (femorali), debole (glutei)|[[impact-of-the-nordic-hamstring-and-hip-extension-exercises-on-hamstring-architec]]|
|P3|60|Superman|Lombari › erettori|incerto|Tenere; nessun dato|debole|—|
|P3|80|Adductor machine|sec. gluteo_grande|correggere|Togliere gluteo_grande (stabilizza, non adduce)|debole|[[joint-torque-and-electromyographic-activity-during-eccentric-exercise-for-hip-ad]]|
|P3|81|Copenhagen plank|Adduttori › adduttore_lungo|correggere|Sotto adduttori (gruppo); aggiungere grande_adduttore|moderata|[[hip-adductor-muscle-forces-during-strength-medicine-science-in-sports-exercise]]|
|P3|91|Chest press inclinata macchina|Petto alto › petto_alto|incerto|Tenere; angolo della macchina ignoto|debole|[[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]|
|P3|94|Croci manubri panca inclinata|Petto alto › petto_alto|incerto|Tenere come enfasi debole|debole|[[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]|
|P3|97|Svend press|sec. petto_alto|incerto|Togliere petto_alto (nessun dato sulla porzione)|debole|—|
|P3|98|Push-up declinati|Petto alto › petto_alto|incerto|Gruppo Petto; petto_alto solo enfasi|debole|[[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]|
|P3|99|Push-up inclinati|Petto basso › petto_basso|correggere|Petto › petto_medio; aggiungere dentato_ant|debole|[[shoulder-electromyography-activity-during-push-up-variations-a-scoping-review-ka]]|
|P3|112|Rematore manubri su panca inclinata|Schiena › gran_dorsale|incerto|Indicare l'apertura dei gomiti|debole|[[electromyographic-analysis-of-the-back-muscles-during-various-back-exercises]]|
|P3|114|Rematore macchina|come #112|incerto|come #112|debole|[[comparación-de-la-actividad-electromiográfica-de-los-músculos-implicados-en-el-r]]|
|P3|116|Seal row|come #112|incerto|come #112|debole|[[technique-or-body-proportions-segment-lengths-execution-variants-and-muscle-acti]]|
|P3|120|Stacco da terra|Glutei › gluteo_grande|incerto|Tenere; nessuna crescita misurata|debole|—|
|P3|121|Rack pull|Glutei › gluteo_grande|incerto|come #120|debole|—|
|P3|122|Pullover macchina|Schiena › gran_dorsale|incerto|Tenere; macchina mai misurata|debole|[[syal7537]]|
|P3|126|Tirata al mento con cavo|sec. trap_sup, delt_ant, bicipiti|correggere|Togliere bicipiti; trap_sup co-principale facoltativo (presa larga: più deltoide e trapezio, meno bicipite)|debole|[[effect-of-grip-width-on-electromyographic-activity-during-the-upright-row-abstra]]|
|P3|128|Shoulder press macchina|sec. delt_lat, tricipiti|correggere|Aggiungere trap_sup, come negli altri lenti|debole|[[frontiers-front-vs-back-and-barbell-vs-machine-overhead-press-an-electromyograph]]|
|P3|130|Landmine press|Deltoidi anteriori › delt_ant|incerto|Petto_alto possibile co-principale|debole|[[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]|
|P3|135|Alzate laterali su panca inclinata|Deltoidi laterali › delt_lat|incerto|Precisare la posizione; etichetta cuffia|debole|[[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-2]]|
|P3|137|Tirata al mento manubri|come #126|correggere|come #126|debole|[[effect-of-grip-width-on-electromyographic-activity-during-the-upright-row-abstra]]|
|P3|138|Y raise ai cavi|sec. trap_inf, delt_post|correggere|Aggiungere dentato_ant (anatomia); trap_inf co-principale facoltativo|debole|[[electromyographic-analysis-of-the-back-muscles-during-various-back-exercises]]|
|P3|142|Face pull con elastico|come #27|incerto|come #27|debole|[[effect-of-hand-position-on-emg-activity-of-the-journal-of-strength-and-condition]]|
|P3|163|Dip alla macchina|sec. petto_basso|correggere|Petto senza porzione|debole|[[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]]|
|P3|167|Wrist roller|Avambracci › flessori_polso|incerto|Estensori_polso possibile co-principale|debole|—|
|P3|168|Appeso alla sbarra|sec. gran_dorsale, trap_inf|incerto|Dorsale e trapezio solo se appeso *attivo*|debole|—|
|P3|171|Serratus al cavo|Dentato › dentato_ant|incerto|Nome che dica il gesto|debole|[[shoulder-electromyography-activity-during-push-up-variations-a-scoping-review-ka]]|
|P3|174|Crunch inverso|sec. obliqui, ileopsoas|correggere|Aggiungere retto_femorale|debole|—|
|P3|181|Plank laterale|sec. quadrato_lombi, trasverso, gluteo_medio, retto_addome|correggere|Gluteo_medio primo secondario; retto_addome ultimo o via|debole|[[surface-electromyographic-analysis-of-core-trunk-and-hip-muscles-during-selected]]|
|P3|182|Hollow hold|Addome › retto_addome|incerto|Tenere; nessun EMG|debole|[[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]|
|P3|183|Dead bug con peso|sec. obliqui, trasverso|correggere|Aggiungere ileopsoas|debole|—|
|P3|184|Mountain climber|Addome › retto_addome|incerto|Ileopsoas possibile co-principale|debole|—|
|P3|187|Plank con tocco della spalla|Addome › obliqui|incerto|Forse retto principale, come nel plank|debole|[[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]|
|P3|190|Back extension 45° con peso|come #58|incerto|come #58|moderata (femorali), debole (glutei)|[[impact-of-the-nordic-hamstring-and-hip-extension-exercises-on-hamstring-architec]]|
|P3|191|Squat Smith|sec. soleo|correggere|Togliere soleo|debole|—|
|P3|192|Goblet squat|sec. soleo|correggere|Togliere soleo|debole|—|
|P3|193|Squat con kettlebell|sec. soleo|correggere|Togliere soleo; unire al #192|debole|—|
|P3|201|Squat a corpo libero|sec. soleo|correggere|Togliere soleo|debole|—|
|P3|205|Spanish squat con elastico|sec. retto_femorale|incerto|Retto_femorale possibile co-principale (solo EMG, ma 91,5% contro 36,5% MVIC dello squat)|debole|[[differences-in-the-muscle-activities-of-the-quadriceps-femoris-and-hamstrings-wh]]|
|P3|207|Stacco rumeno a una gamba|sec. gluteo_grande, gluteo_medio|incerto|Gluteo_grande possibile co-principale (solo EMG: gluteo alto al 105-169% del massimo)|debole|[[frontiers-effects-of-loading-positions-on-the-activation-of-trunk-and-hip-muscle]]|
|P3|211|Kettlebell swing|Femorali › femorali; sec. gluteo_grande|incerto|Gluteo_grande possibile co-principale (non misurato)|debole|[[kettlebell-swing-targets-semitendinosus-and-supine-leg-curl-targets-biceps-femor]]|
|P3|222|Frog pump|Glutei › gluteo_grande|incerto|Tenere; nessuno studio, analogia con il ponte|debole|—|
|P3|223|Affondi laterali|Glutei › gluteo_grande; sec. vasti, adduttori|incerto|Quadricipiti › vasti; sec. gluteo_grande, grande_adduttore|debole|—|
|P3|224|Curtsy lunge|Glutei › gluteo_grande|incerto|come #223|debole|—|
|P3|226|Reverse hyper ai cavi|Glutei › gluteo_grande|incerto|Gesto da kickback: rinominare «Kickback glutei a busto inclinato» (scelta di nome)|debole|[[effect-of-load-on-muscle-activity-kinematics-and-force-production-during-the-rev]]|
|P3|227|Adduzioni ai cavi|Adduttori › adduttore_lungo|incerto|Sotto adduttori (gruppo)|debole|[[effect-of-hip-angle-on-neuromuscular-activation-of-the-adductor-longus-and-adduc]]|
|P3|228|Adduzioni con elastico|Adduttori › adduttore_lungo|incerto|come #227|debole|[[joint-torque-and-electromyographic-activity-during-eccentric-exercise-for-hip-ad]]|
|P3|229|Cossack squat con peso|Adduttori › grande_adduttore|incerto|Quadricipiti › vasti; grande_adduttore in «altri»|debole|—|
|P3|237|Saltelli sul posto|Polpacci › polpacci; sec. vasti, gluteo_grande|correggere|Sotto gastrocnemio; togliere vasti e gluteo_grande|debole|—|
|P3|238|Turkish get-up|Deltoidi anteriori › delt_ant|incerto|Segnarlo «corpo intero»; etichetta cuffia|debole|—|
|P3|239|Kettlebell clean|Glutei › gluteo_grande|incerto|Tenere; analogia con lo swing|debole|[[antagonist-muscle-co-activation-during-kettlebell-single-arm-swing-exercise]]|
|P3|240|Kettlebell snatch|Glutei › gluteo_grande|incerto|come #239|debole|[[antagonist-muscle-co-activation-during-kettlebell-single-arm-swing-exercise]]|
|P3|242|Burpee|Quadricipiti › vasti|incerto|Segnarlo «corpo intero»|debole|—|
|P3|243|Sled push|Quadricipiti › vasti|incerto|«Corpo intero»; gluteo_grande possibile co-principale|debole|—|
|P3|244|Battle rope|Deltoidi anteriori › delt_ant|incerto|«Corpo intero» o condizionamento|debole|—|
|P3|246|Clean con bilanciere|Glutei › gluteo_grande|incerto|Tenere; vasti possibili co-principali|debole|—|
|P3|250|Windmill con kettlebell|Addome › obliqui|incerto|Muscolo da confermare; etichetta cuffia|debole|—|
|P4|4|Chest manubri 45°|Petto alto › petto_alto; descrizione «30-45°»|correggere|Descrizione «circa 30°»; nome «Panca inclinata manubri»|moderata|[[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]|

Tutte le altre 141 righe sono corrette: i loro numeri sono elencati per gruppo nel capitolo 3.
