# FitSup, secondo studio: verifica dei muscoli dei 250 esercizi

**Sintesi.** Il database regge nel complesso, ma va corretto in molte righe. Su 250 esercizi, **133 sono corretti, 67 da correggere e 50 incerti**. Dei 67 da correggere, 26 sono correzioni lievi: un secondario, una descrizione, un nome o un codice. Solo 4 esercizi hanno il muscolo principale sbagliato nel merito: Affondi indietro (#76), Step-up (#79), Affondi laterali (#223) e Cossack squat (#229) sono gesti con il ginocchio piegato sotto carico, quindi il principale sono i quadricipiti (vasti), non i glutei o gli adduttori. Gli errori più diffusi sono di altro tipo, e sono quattro.

1. **La colonna «altri principali» è vuota in 245 righe su 250.** Nei grandi esercizi multi-articolari un solo principale non basta. Le prove chiedono di riempirla in almeno 27 righe: il grande gluteo negli squat profondi e nella leg press, il deltoide laterale nelle spinte sopra la testa, trapezio medio e romboidi nei rematori a presa prona, il trapezio alto nelle tirate al mento.
2. **Sotto-muscoli troppo fini dove mancano i dati, troppo grossolani dove i dati ci sono.** I capi del bicipite (6 righe), il petto basso nei dip e nei push-up inclinati e l'adduttore lungo nelle macchine non hanno prove. I capi del bicipite femorale, invece, sono separati dalla risonanza magnetica ma non dalla tassonomia.
3. **Lo stesso gesto è codificato in due modi.** Succede con lo step-up (#79 contro #204), con gli affondi (#76 contro #198 e #247) e con il pullover (#102 contro #18 e #122).
4. **Errori di dati.** L'ileopsoas compare due volte in 4 righe, il gran dorsale due volte nel pullover. La cuffia dei rotatori appare nel testo come «Deltoidi posteriori» in 9 righe. «Extrarotazione» e «Tibialis raise» hanno ancora il gruppo sbagliato.

Il primo studio va rivisto in due modi diversi. Alcune sue regole vanno cambiate alla luce della crescita misurata: il grande gluteo è co-principale negli squat profondi, nella leg extension lavorano i vasti oltre al retto femorale, il Copenhagen allena tutti gli adduttori. Altre sue decisioni erano giuste ma non sono mai arrivate nel database: i capi del bicipite ancora presenti in 6 righe, il Tibialis raise ancora in «Altro», la regola dei gomiti nei rematori.

## 1. Metodo: come sono stati verificati i muscoli

### 1.1 Che cosa è stato controllato

Per ognuna delle 250 righe di `esercizi-da-verificare.md` sono stati verificati cinque campi: il muscolo principale (gruppo), il sotto-muscolo principale, gli «altri principali», i sotto-muscoli secondari e il testo dei secondari. La verifica è indipendente dal primo studio: le sue conclusioni sono state ricontrollate sulle fonti, non date per buone [[final_report_muscle-taxonomy-exercise-emg-c4d762]]. Il lavoro è stato diviso in sei controlli tematici: gambe [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]], catena posteriore [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]], petto [[interim-report-pec-regional-and-pullover]], schiena e spalle [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]], braccia [[interim-report-arms-elbow-flexors-and-triceps-heads]], polpacci, adduttori, tronco e nomi [[interim-report-calves-adductors-trunk-and-ambiguous-names]]. Dove due controlli davano verdetti diversi sulla stessa riga, la tabella del §8 riporta una sola decisione, motivata.

### 1.2 Quali prove contano di più

Le prove sono state pesate in quest'ordine.

1. **Crescita misurata** con risonanza magnetica (RM) o ecografia. È la prova diretta che un esercizio allena un muscolo. Esempio: la leg press fa crescere il grande gluteo del 15,4% e il retto femorale solo dell'1,1% [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]].
2. **EMG ben normalizzata e replicata.** L'elettromiografia (EMG) misura il segnale elettrico del muscolo; «normalizzata» vuol dire espressa in % della contrazione massima volontaria (MVIC, il 100% di riferimento). Vale soprattutto per confrontare varianti dello stesso muscolo, per esempio il deltoide laterale con l'omero ruotato in dentro o in fuori [[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-2]].
3. **Revisioni sistematiche e meta-analisi.** Riassumono molti studi, ma quasi sempre di EMG. La meta-analisi sul petto, per esempio, ridimensiona l'effetto della panca inclinata sulla porzione alta [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]].
4. **Biomeccanica.** Il momento articolare è la forza di rotazione attorno all'articolazione: decide il principale quando mancano i dati.
5. **Anatomia.** Serve per gli esercizi che nessuno ha studiato.

Un limite pesa su tutto il lavoro: l'EMG di muscoli diversi non si può mettere in classifica. Il 60% MVIC del trapezio medio e il 60% del gran dorsale non indicano lo stesso lavoro, perché i test massimi dei due muscoli sono molto diversi [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]]. L'EMG può anche sbagliare direzione: l'hip thrust ha l'EMG del gluteo più alta dello squat, ma in RM i due esercizi fanno crescere il gluteo in modo simile [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]. Per questo la crescita misurata prevale sempre sull'EMG.

### 1.3 Che cosa vuol dire «principale»

Nel database il campo «principale» non ha una definizione scritta, e così la stessa parola indica cose diverse in righe diverse. Questo studio usa una definizione esplicita.

- **Principale:** il muscolo che produce il momento articolare principale del movimento. Dove esiste crescita misurata, è il muscolo che cresce di più.
- **Altri principali:** muscoli con crescita misurata simile, oppure con un momento articolare paragonabile confermato da EMG su più varianti. La colonna si riempie solo con evidenza almeno moderata, oppure per coerenza tra varianti meccanicamente identiche.
- **Secondari:** muscoli che aiutano il movimento (sinergisti) o lo stabilizzano senza muovere l'articolazione (stabilizzatori isometrici, per esempio gli erettori nello squat).
- **Sotto-muscolo:** si indica solo se uno studio di crescita, o più EMG concordanti con una ragione meccanica, separano davvero le porzioni. Altrimenti si usa il muscolo intero. È la regola R2 del primo studio [[final_report_muscle-taxonomy-exercise-emg-c4d762]], qui applicata in modo coerente.

### 1.4 Verdetti e gradi di evidenza

| Verdetto | Significato |
|---|---|
| corretto | Principale, sotto-muscolo e secondari reggono. Sono ammesse note facoltative. |
| da correggere | Almeno un campo è contraddetto dalle prove o incoerente con un esercizio identico. |
| da correggere (lieve) | Il principale regge; cambia solo un secondario, una descrizione, un nome o un codice. |
| incerto | Mancano dati diretti; la proposta è provvisoria e va rivista quando arrivano studi. |

| Grado | Quando |
|---|---|
| forte | Crescita misurata (RM/ecografia) sull'esercizio o su uno quasi identico. |
| moderata | Crescita su un esercizio meccanicamente vicino, oppure 2 o più EMG normalizzati concordanti con una ragione meccanica. |
| debole | Un solo EMG, sola biomeccanica o anatomia, oppure analogia. |

### 1.5 Limiti

Quasi tutti gli studi di crescita riguardano giovani, spesso non allenati, seguiti per 6-12 settimane. Non esiste alcuno studio di crescita per rematori, lat machine, spinte sopra la testa, trapezio, dentato, addome, adduttori su macchina e avambracci [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] [[interim-report-calves-adductors-trunk-and-ambiguous-names]]. Per questo 113 righe hanno grado «debole» (un solo EMG, biomeccanica o analogia), 11 «debole-moderata», 109 «moderata» e solo 17 «forte». Il grado lo dichiara apertamente.

## 2. Verdetti in sintesi

### 2.1 I numeri

| Verdetto | Esercizi | Quota |
|---|---|---|
| corretto | 133 | 53% |
| da correggere | 41 | 16% |
| da correggere (lieve) | 26 | 10% |
| incerto | 50 | 20% |
| **Totale** | **250** | 100% |

Gradi di evidenza assegnati: forte 17, moderata 109, debole-moderata 11, debole 113. Il primo studio aveva solo 5 righe «forti» [[final_report_muscle-taxonomy-exercise-emg-c4d762]]. Qui salgono a 17, soprattutto per i nuovi studi di crescita su leg curl, Nordic, leg extension, hip thrust e alzate laterali.

### 2.2 Per gruppo muscolare (gruppo attuale nel database)

| Gruppo | Righe | Corretti | Da correggere | Incerti | Problema principale |
|---|---|---|---|---|---|
| Petto | 26 | 16 | 4 | 6 | Petto basso/alto senza dati regionali; dip; pullover |
| Spalle | 30 | 7 | 16 | 7 | Deltoide laterale co-principale nelle spinte; etichetta della cuffia |
| Dorsali (oggi «Schiena») | 28 | 20 | 4 | 4 | Trapezio medio e romboidi nei rematori a presa prona |
| Trapezio e romboidi | 4 | 4 | 0 | 0 | Nessuno |
| Dentato | 4 | 3 | 0 | 1 | Nome del «Serratus al cavo» |
| Bicipiti (incl. «Brachiale») | 19 | 9 | 7 | 3 | Capi del bicipite in 6 righe |
| Tricipiti | 19 | 16 | 2 | 1 | Petto basso nei dip |
| Avambracci | 8 | 4 | 1 | 3 | Reverse curl e wrist roller senza dati |
| Addome | 23 | 9 | 9 | 5 | Ileopsoas doppio; codice «addome» nel plank |
| Lombari | 4 | 1 | 0 | 3 | Iperestensioni: sono anche un esercizio d'anca |
| Glutei | 25 | 13 | 3 | 9 | Affondi e step-up con principale incoerente |
| Quadricipiti | 30 | 11 | 14 | 5 | Retto femorale e soleo superflui; glutei co-principali |
| Femorali | 13 | 10 | 2 | 1 | Descrizione invertita dello stacco a gambe tese |
| Adduttori | 7 | 2 | 3 | 2 | Adduttore lungo usato come sotto-muscolo senza prove |
| Polpacci | 9 | 8 | 1 | 0 | Codice «polpacci» nei saltelli |
| Tibiali (oggi «Altro») | 1 | 0 | 1 | 0 | Gruppo sbagliato |
| Flessori dell'anca | 0 | — | — | — | Mai principale; co-principale in 4 leg raise |

### 2.3 Le sei conclusioni che contano

1. **Il muscolo principale è giusto in circa 9 righe su 10.** I cambi di gruppo veri sono pochi. Quattro sono di merito (#76, #79, #223, #229 passano ai Quadricipiti). Gli altri sono etichette: #143 da «Deltoidi posteriori» a Cuffia, #86 da «Altro» a Tibiali, #35, #153 e #154 da «Brachiale» a Bicipiti.
2. **La colonna «altri principali» va riempita in 27 righe** con evidenza almeno moderata o per coerenza tra varianti. Oggi è usata solo in 5 righe: i quattro leg raise e il pullover manubrio.
3. **Gambe: la crescita misurata corregge l'EMG.** Il retto femorale non cresce con squat e leg press (+1,1%) e va tolto dai loro secondari. Il grande gluteo cresce quanto o più di un singolo vasto (+15,4% nella leg press, +6,7% nello squat completo) e diventa co-principale [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]].
4. **Femorali: il semitendinoso regge in tutti i leg curl** (crescita in RM tra +19% e +27%). Il rumeno (RDL) passa da «debole» a «moderata» grazie a un RCT con ecografia [[greater-hamstrings-muscle-hypertrophy-but-similar-medicine-science-in-sports-exe]] [[hamstrings-hypertrophy-is-specific-to-the-medicine-science-in-sports-exercise]] [[hamstrings-muscle-architecture-and-morphology-medicine-science-in-sports-exercis]].
5. **Braccia: i capi del bicipite non hanno alcuna base.** Il capo lungo del tricipite sopra la testa ha invece una prova forte [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]] [[interim-report-arms-elbow-flexors-and-triceps-heads]].
6. **Petto: solo l'inclinata a ~30° regge come «petto alto», con evidenza moderata.** Il petto basso come principale non ha prove [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]] [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]].

## 3. Verifica esercizio per esercizio, per gruppo muscolare

Ogni sottosezione riguarda un gruppo così come è oggi nel database. Riporta tutte le righe con il loro verdetto (C = corretto, D = da correggere, I = incerto), le prove decisive e la lettura che ne segue. Il dettaglio riga per riga è nel §8.

### 3.1 Petto (26 righe)

- **C (16):** 1, 2, 3, 7, 9, 87, 88, 89, 90, 92, 93, 95, 96, 100, 101, 103.
- **D (4):** 4, 8, 99, 102.
- **I (6):** 5, 6, 91, 94, 97, 98.

Il gran pettorale come principale di panche, croci e push-up è fuori discussione. Nel push-up standard pettorale e tricipite sono i muscoli più attivi [[shoulder-electromyography-activity-during-push-up-variations-a-scoping-review-ka]]. A pari carico relativo il push-up somiglia alla panca [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]]. Croci e panca con manubri fanno crescere il petto allo stesso modo, in tutte le zone misurate [[interim-report-pec-regional-and-pullover]]. Il problema è la porzione. A 30° la porzione alta ha il picco di EMG, e oltre i 45° prende il sopravvento il deltoide anteriore [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]. Ma la meta-analisi di 23 studi trova che l'inclinata riduce soprattutto la porzione sternale, senza alzare quella alta rispetto alla piana [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]]. L'unico RCT di crescita vede un vantaggio dell'inclinata in 1 sito su 3 [[interim-report-pec-regional-and-pullover]].

Lettura: «petto alto» regge solo per le spinte inclinate a ~30° (87, 90, 4 con la descrizione corretta), con evidenza moderata e non forte. La declinata resta «petto medio» con il basso come secondario (88). Il petto basso come principale (5, 8, 99) e il petto alto nelle croci e nei push-up declinati (6, 94, 98) poggiano solo sull'orientamento delle fibre: vanno declassati a secondario o lasciati senza porzione. Il pullover con manubrio resta al petto, perché due EMG normalizzati danno pettorale ≥ dorsale [[effects-of-the-pullover-exercise-on-the-pectoralis-major-and-latissimus-dorsi-mu]]. Il gran dorsale scritto due volte nel #102 è invece un errore di dati.

### 3.2 Spalle (30 righe)

- **C (7):** 22, 26, 28, 132, 133, 139, 140.
- **D (16):** 20, 21, 23, 24, 25, 126, 127, 128, 129, 131, 134, 136, 137, 138, 143, 249.
- **I (7):** 27, 130, 135, 141, 142, 238, 244.

L'unico dato di crescita su un capo del deltoide è un RCT con ecografia: alzate laterali con manubrio e al cavo fanno crescere il deltoide laterale del 3,3-4,6%, senza differenze tra i due attrezzi [[frontiers-dumbbell-versus-cable-lateral-raises-for-lateral-deltoid-hypertrophy-a]]. L'assegnazione delle alzate laterali è quindi solida. La rotazione dell'omero, però, sposta il lavoro di 30-50 punti: ruotato in fuori domina l'anteriore (~80%), ruotato in dentro il posteriore (~85%) [[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-2]]. La descrizione dovrebbe dire «pollici in avanti, piano della scapola».

Nelle spinte sopra la testa anteriore (33%) e laterale (28% MVIC) lavorano insieme. Spingere dietro la nuca alza laterale e posteriore, spingere davanti alza il pettorale [[frontiers-front-vs-back-and-barbell-vs-machine-overhead-press-an-electromyograph]] [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]]. Per questo il deltoide laterale va in «altri principali» in tutte le spinte verticali (20, 21, 127, 128, 129, 131, 249). Nelle tirate al mento a presa larga il trapezio alto lavora quanto il deltoide e il bicipite cala (126, 137). Nella Y raise, sopra i 90°, il deltoide perde leva e il trapezio basso sale (138). Cinque righe di alzate laterali (23, 24, 25, 134, 136), più il #135 incerto, hanno lo stesso difetto di dati: il codice «cuffia» compare nel testo come «Deltoidi posteriori». L'Extrarotazione (143) ha il sotto-muscolo giusto (cuffia) ma il gruppo sbagliato. Nella rotazione esterna il motore è l'infraspinato, con il deltoide posteriore secondario [[selective-activation-of-the-infraspinatus-during-various-shoulder-external-rotat]]. Face pull, rematore alto al cavo, landmine press, Turkish get-up e battle rope non hanno alcuno studio diretto: restano incerti.

### 3.3 Dorsali, oggi «Schiena» (28 righe)

- **C (20):** 10, 11, 12, 14, 15, 16, 37, 104, 105, 106, 107, 108, 109, 111, 113, 115, 117, 118, 119, 248.
- **D (4):** 13, 17, 18, 110.
- **I (4):** 112, 114, 116, 122.

Nessuno studio di crescita esiste per dorsale, trapezio o romboidi [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]]. Il gran dorsale resta comunque il principale di lat machine, trazioni e rematori a gomiti stretti. Sette varianti di presa del lat machine non lo spostano, e prona e supina gli danno la stessa attivazione nelle trazioni [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]]. Nelle tirate il dorsale lavora più del bicipite, e la differenza si riduce con la presa supina perché il dorsale lavora meno, non perché il bicipite lavori di più [[calculating-set-volume-for-the-limb-muscles-with-the-performance-of-multi-joint]].

La regola dei gomiti, già scritta dal primo studio, va finalmente applicata. Con i gomiti larghi (60-90°) e la presa prona salgono trapezio medio e romboidi, che vanno in «altri principali» (13, 17, 110). Con la presa stretta il dorsale sale del 23,7% [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]]. Un preprint recente sul pulley conferma che la tecnica cambia l'attività soprattutto in eccentrica: il trapezio medio sale quando si tengono le scapole addotte [[technique-or-body-proportions-segment-lengths-execution-variants-and-muscle-acti]]. Per le macchine e i rematori con il petto appoggiato (112, 114, 116) decide la traiettoria dei gomiti, che il database non indica: incerti. Il «Pullover ai cavi» (18) è di fatto il pulldown a braccia tese del #106. Va unito o distinto, e va tolto «isola il dorsale».

### 3.4 Trapezio e romboidi (4 righe)

- **C (4):** 19, 123, 124, 125.

La scrollata dà il massimo dell'attivazione del trapezio alto, anche rispetto agli schemi di elevazione della scapola [[intramuscular-activation-of-scapular-stabilizing-muscles-during-shrug-exercise-a]]. Le tre scrollate sono corrette. Il Kelso shrug (125) è corretto ma debole: in otto varianti di retrazione nessuna isola una parte del trapezio [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]].

### 3.5 Dentato (4 righe)

- **C (3):** 50, 51, 172.
- **I (1):** 171.

Il dentato è massimo nel push-up plus e nel push-up inclinato [[shoulder-electromyography-activity-during-push-up-variations-a-scoping-review-ka]]. Serratus punch e push-up plus sono corretti. Il «Serratus al cavo» (171) va descritto meglio, perché il nome non dice il gesto. Nel wall slide (172) il trapezio alto andrebbe ridotto tra i secondari.

### 3.6 Bicipiti, compreso il gruppo «Brachiale» (19 righe)

- **C (9):** 30, 36, 144, 145, 146, 147, 148, 149, 152.
- **D (7):** 29, 31, 32, 33, 34, 150, 151.
- **I (3):** 35, 153, 154.

Nessuno studio misura separatamente capo lungo e capo breve, e l'EMG di superficie non li distingue [[interim-report-arms-elbow-flexors-and-triceps-heads]]. Lo studio con RM più preciso confronta il curl inclinato e lo Scott. Il bicipite cresce un po' di più con l'inclinato (+22,1% contro +18,9%), brachiale e brachioradiale un po' di più con lo Scott (+21,1% e +17,6%). La crescita totale dei flessori è uguale [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]]. Tre studi ecografici con lo stesso profilo di resistenza non trovano differenze tra regioni del bicipite [[interim-report-arms-elbow-flexors-and-triceps-heads]]. Le due serie di studi non si contraddicono: la posizione della spalla sposta 3-4 punti di crescita tra muscoli diversi, non tra i capi dello stesso muscolo.

Lettura: le 6 righe con bic_lungo o bic_breve (31, 32, 33, 34, 150, 151) diventano «bicipiti» interi, con brachiale e brachioradiale come secondari. Il brachiale non diventa mai principale di un curl supinato. Hammer curl e varianti (35, 153, 154) restano incerti: in presa neutra il bicipite cala ma il brachioradiale non sale, e il brachiale non si misura con l'EMG di superficie [[interim-report-arms-elbow-flexors-and-triceps-heads]]. Il gruppo «Brachiale» non esiste tra i 17 e va scritto «Bicipiti › brachiale». Il deltoide anteriore nel curl EZ (29) è superfluo e incoerente con gli altri curl.

### 3.7 Tricipiti (19 righe)

- **C (16):** 38, 39, 40, 41, 42, 44, 155, 156, 157, 158, 159, 160, 161, 162, 164, 165.
- **D (2):** 43, 163.
- **I (1):** 45.

Qui il sotto-muscolo ha la prova più forte di tutto il database. Con il braccio sopra la testa il capo lungo cresce del 28,5% contro il 19,6% a braccio neutro, con carichi inferiori del 34-39% [[interim-report-arms-elbow-flexors-and-triceps-heads]] [[final_report_muscle-taxonomy-exercise-emg-c4d762]]. Overhead extension (41) e le sue varianti (42, 157, 158) restano «capo lungo». Pushdown e skull breaker restano «tricipiti» interi. Il pushdown non isola il capo laterale: fa crescere un po' meno tutto il muscolo [[interim-report-arms-elbow-flexors-and-triceps-heads]]. All'EMG push-up stretto, kickback e dip sono i più attivi [[electromyographic-analysis-of-the-triceps-brachii-muscle-during-a-variety-of-tri]], e nel dip alla panca prevale il tricipite [[bench-bar-and-ring-dips-do-kinematics-and-muscle-activity-differ]]. I due dip (43, 163) hanno il petto basso tra i secondari senza alcun dato: va scritto petto medio, o petto senza porzione. La panca presa stretta (45) è incerta: nelle fonti non c'è un EMG diretto, e il petto medio potrebbe essere co-principale.

### 3.8 Avambracci (8 righe)

- **C (4):** 46, 47, 49, 166.
- **D (1):** 169.
- **I (3):** 48, 167, 168.

Non c'è alcuno studio di crescita: wrist curl e reverse wrist curl si giudicano con l'anatomia e il momento al polso, e sono corretti [[interim-report-arms-elbow-flexors-and-triceps-heads]]. Il reverse curl (48) mette il brachioradiale come principale per convenzione. L'EMG mostra però che in presa prona il bicipite cala senza che il brachioradiale salga [[interim-report-arms-elbow-flexors-and-triceps-heads]]: incerto. Nella presa a pinza (169) lavorano i flessori delle dita e del pollice, non quelli del polso: va corretta la descrizione del sotto-muscolo.

### 3.9 Addome (23 righe)

- **C (9):** 52, 56, 170, 173, 175, 179, 180, 185, 186.
- **D (9):** 53, 55, 57, 174, 176, 177, 178, 181, 183.
- **I (5):** 54, 182, 184, 187, 250.

Per l'addome ci sono solo dati EMG. La revisione sistematica dà il retto all'81% MVIC nel curl-up e al 78% nel plank frontale [[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]. Retto alto e basso non si separano [[final_report_muscle-taxonomy-exercise-emg-c4d762]]. Crunch, cable crunch, crunch alla macchina e ab wheel sono corretti. Nei leg raise dinamici il retto lavora poco (~21%) e il carico è dei flessori dell'anca [[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]. È giusto che l'ileopsoas stia in «altri principali» (53, 176, 177, 178), ma in quelle quattro righe compare anche tra i secondari: è un doppione. Nel plank laterale il retto è al 5,7-6,8% MVIC e l'obliquo esterno al 12-15% [[electromyographic-analysis-of-abdominal-muscle-activation-during-side-bridge-var]]. Gli obliqui sono quindi giusti come principale, il medio gluteo va promosso a secondario forte e il retto ridotto a debole (181). Il plank (55) ha un codice di gruppo («addome») al posto del sotto-muscolo: va scritto retto_addome. Nel Pallof press (57) il medio gluteo è superfluo. Al crunch inverso (174) manca il retto femorale, al dead bug (183) l'ileopsoas.

### 3.10 Lombari (4 righe)

- **C (1):** 189.
- **I (3):** 58, 60, 190.

Le iperestensioni alla panca romana (58, 190) sono un'estensione d'anca con gli erettori al lavoro. La posizione del bacino non cambia l'EMG di schiena e glutei [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]]. Il grande gluteo va quindi aggiunto in «altri principali». Restano incerte finché non esiste una misura di crescita. Il bird dog (189) è corretto (multifido ~39% MVIC [[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]). Il superman (60) non ha dati.

### 3.11 Glutei (25 righe)

- **C (13):** 74, 75, 77, 78, 188, 214, 215, 216, 217, 219, 220, 221, 225.
- **D (3):** 76, 79, 223.
- **I (9):** 120, 121, 218, 222, 224, 226, 239, 240, 246.

L'hip thrust fa crescere il grande gluteo in RM quanto lo squat [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]. Aggiunto a leg press e stacco, lo fa crescere di più [[interim-report-calves-adductors-trunk-and-ambiguous-names]]. È un principale «forte» per crescita misurata, non «discordante» come nel primo studio. Le varianti (214, 215, 216, 217) seguono per analogia. Abduzioni, macchina abduttori e monster walk sono corretti sul medio gluteo. L'EMG con elettrodi ad ago trova attività alta di medio gluteo nell'abduzione da sdraiati e nello squat a una gamba, molto bassa nel clam [[rehabilitation-exercises-for-the-gluteus-medius-muscle-segments-an-electromyogra]].

Gli errori sono di coerenza. Affondi indietro (76), step-up (79) e affondi laterali (223) hanno «Glutei» come principale, mentre gesti uguali hanno «Quadricipiti»: Affondi in avanti (198), Kettlebell goblet lunge (247), Step-up frontale alto (204). Nell'affondo indietro i vasti lavorano al 60-75% MVIC [[comparative-analysis-of-quadriceps-electromyography-during-bodyweight-strength-e]]. Passano ai Quadricipiti con il grande gluteo co-principale o secondario forte. Stacco da terra, rack pull, clean e snatch restano «Glutei» per il momento d'anca, ma senza dati di crescita: incerti [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]]. Il «Reverse hyper ai cavi» (226) è in realtà un kickback a busto inclinato e doppia il #188.

### 3.12 Quadricipiti (30 righe)

- **C (11):** 66, 67, 82, 198, 199, 200, 202, 212, 241, 245, 247.
- **D (14):** 61, 62, 63, 64, 65, 191, 192, 193, 196, 197, 201, 203, 204, 205.
- **I (5):** 68, 194, 195, 242, 243.

È la famiglia con più crescita misurata, e la crescita corregge il database in tre punti.

- **Retto femorale fuori da squat e leg press.** Nella leg press cresce dell'1,1% (non significativo) contro il 13,2% della leg extension [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]]. Nello squat non cresce affatto [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]]. La ragione è meccanica: quando l'anca estende, il retto femorale viene «spento» [[unique-activation-of-the-quadriceps-femoris-during-single-and-multi-joint-exerci]]. Va tolto da hack (61), leg press (64, 196) e wall sit (203).
- **Grande gluteo co-principale negli squat profondi e nelle presse.** Cresce del 15,4% nella leg press, circa 131 cm³, più di ogni singolo vasto [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]]. Cresce del 6,7% nello squat completo contro il 2,2% del mezzo squat, e quanto con l'hip thrust [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]] [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]. Va in «altri principali» in 61, 62, 63, 64 e 196, e come proposta in 194 e 195. Non va promosso dove il carico è basso o la profondità ridotta (191, 192, 193, 201). Il grande adduttore cresce del 6,2% e resta secondario forte.
- **Leg extension: retto femorale e vasti principali insieme.** Il retto cresce più in percentuale (+13,2%), ma i vasti crescono comunque del 5-7%, con più volume assoluto [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]]. Il sotto-muscolo resta retto_femorale («enfasi») e i vasti vanno in «altri principali» (65, 197). Lo Spanish squat ha il retto al 91,5% MVIC contro il 36,5% dello squat [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]]: retto femorale co-principale (205).

Il soleo nei secondari degli squat (62, 63, 191, 192, 193, 201) non ha prove di crescita né EMG: va tolto. I femorali sono giustamente assenti da tutti gli squat: non crescono [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]. Gli affondi restano ai vasti. Il passo lungo alza il grande gluteo in discesa [[effects-of-step-length-and-stride-variation-during-forward-lunges-on-lower-extre]], e nello split squat bulgaro i vasti arrivano all'85% MVIC [[comparative-analysis-of-quadriceps-electromyography-during-bodyweight-strength-e]]. Burpee, sled push e box jump sono esercizi globali: vanno segnati «corpo intero».

### 3.13 Femorali (13 righe)

- **C (10):** 59, 69, 70, 71, 73, 206, 208, 209, 210, 213.
- **D (2):** 72, 207.
- **I (1):** 211.

Il semitendinoso come sotto-muscolo di tutti i leg curl e del Nordic è confermato dalla RM. Nel leg curl seduto cresce del 23,6%, da prono del 19,3% [[greater-hamstrings-muscle-hypertrophy-but-similar-medicine-science-in-sports-exe]]. Nel leg curl ad anca flessa del 27%, nel Nordic del 20% [[hamstrings-hypertrophy-is-specific-to-the-medicine-science-in-sports-exercise]]. Quello che cambia con l'anca sono gli altri capi. Da seduti crescono di più il capo lungo del bicipite femorale (+14,4% contro +6,5%) e il semimembranoso (+8,2% contro +3,6%) [[greater-hamstrings-muscle-hypertrophy-but-similar-medicine-science-in-sports-exe]]. Nel Nordic cresce il capo breve (+22%) e quasi niente il capo lungo (+5%) [[hamstrings-hypertrophy-is-specific-to-the-medicine-science-in-sports-exercise]]. I codici di 69, 70 e 73 sono quindi già giusti. Manca solo, nella tassonomia, la distinzione tra capo lungo e capo breve del bicipite femorale (vedi §7).

Il rumeno (71, 206) resta «Femorali». In un RCT con ecografia l'RDL fa crescere capo lungo, semimembranoso e semitendinoso del ~10%, quanto il Nordic [[hamstrings-muscle-architecture-and-morphology-medicine-science-in-sports-exercis]]. Nello stacco a gambe tese (72) la descrizione «più femorali» è sbagliata al contrario: rispetto al rumeno eccita di più il grande gluteo e meno il semitendinoso [[an-electromyographic-analysis-of-romanian-step-romanian-and-stiff-leg-deadlift-i]]. Nel rumeno a una gamba (207) il grande gluteo arriva al 105-169% MVIC: co-principale [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]]. Lo swing (211) va trattato allo stesso modo, ma resta incerto.

### 3.14 Adduttori (7 righe)

- **C (2):** 230, 231.
- **D (3):** 80, 81, 229.
- **I (2):** 227, 228.

Il grande adduttore lavora come estensore d'anca a ogni angolo. L'adduttore lungo lavora soprattutto quando l'anca flette partendo da estesa [[effect-of-hip-angle-on-neuromuscular-activation-of-the-adductor-longus-and-adduc]]. Nessuno studio assegna un capo specifico a macchina, cavi o elastico. Il dato migliore è un modello guidato da EMG: il Copenhagen carica tutti gli adduttori [[interim-report-calves-adductors-trunk-and-ambiguous-names]]. Lettura: il sotto-muscolo «adduttore_lungo» va sostituito dal gruppo nel Copenhagen (81) e nelle adduzioni ai cavi e con elastico (227, 228). Il grande gluteo va tolto dalla macchina adduttori (80). Il Cossack squat (229) è un gesto con il ginocchio piegato sotto carico: passa ai Quadricipiti, con grande adduttore e grande gluteo co-principali.

### 3.15 Polpacci (9 righe)

- **C (8):** 83, 84, 85, 232, 233, 234, 235, 236.
- **D (1):** 237.

In RM il calf in piedi fa crescere il gastrocnemio del 9-12%, contro l'1-2% del calf seduto. Il soleo cresce poco e in modo simile nei due casi (+2,1% contro +2,9%, non significativo) [[interim-report-calves-adductors-trunk-and-ambiguous-names]]. Tutti i calf a ginocchio teso sono corretti sul gastrocnemio. I calf seduti (84, 236) restano al soleo, con una nota: non lo fanno crescere più del calf in piedi. Nei saltelli (237) il sotto-muscolo «polpacci» è un codice di gruppo: va scritto gastrocnemio.

### 3.16 Tibiali, oggi «Altro» (1 riga)

- **D (1):** 86.

Il tibiale anteriore è l'unico dorsiflessore principale. Il gruppo «Tibiali» esiste nella tassonomia, quindi «Altro» va eliminato [[final_report_muscle-taxonomy-exercise-emg-c4d762]] [[interim-report-calves-adductors-trunk-and-ambiguous-names]].

### 3.17 Flessori dell'anca (nessuna riga come principale)

Nessun esercizio ha i flessori dell'anca come gruppo principale. L'ileopsoas è co-principale in quattro leg raise. Andrebbe valutato anche nel mountain climber (184), e aggiunto come secondario nel dead bug (183) e nel crunch inverso (174, insieme al retto femorale) [[interim-report-calves-adductors-trunk-and-ambiguous-names]] [[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]].

## 4. Errori evidenti

Sono gli errori che non dipendono da come si definisce «principale». Sono incoerenze di dati o attribuzioni contraddette da prove dirette. Diversi controlli indipendenti hanno trovato le stesse coppie di righe, e questo rende probabile che si tratti di errori di inserimento e non di scelte discutibili.

| # | Errore | Righe | Correzione | Evidenza |
|---|---|---|---|---|
| 1 | Capi del bicipite (bic_lungo, bic_breve) come sotto-muscolo, mai misurati da nessuno studio | 31, 32, 33, 34, 150, 151 | Bicipiti › bicipiti; secondari brachiale, brachioradiale | moderata [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]] [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 2 | Stesso gesto, principale diverso: step-up | 79 (Glutei) contro 204 (Quadricipiti) | Entrambi Quadricipiti › vasti, gluteo_grande in «altri principali» | debole [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 3 | Stesso gesto, principale diverso: affondo indietro | 76 (Glutei) contro 198 e 247 (Quadricipiti) | Quadricipiti › vasti, gluteo_grande secondario forte | debole-moderata [[comparative-analysis-of-quadriceps-electromyography-during-bodyweight-strength-e]] |
| 4 | Affondi laterali e Cossack squat con principale d'anca, ma il carico è sul ginocchio piegato | 223, 229 | Quadricipiti › vasti, co-principali gluteo/adduttore | debole [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 5 | Retto femorale tra i secondari di gesti che non lo fanno crescere | 61, 64, 196, 203 | Togliere | moderata [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] [[unique-activation-of-the-quadriceps-femoris-during-single-and-multi-joint-exerci]] |
| 6 | Ileopsoas scritto due volte (in «altri principali» e tra i secondari) | 53, 176, 177, 178 | Togliere dai secondari | — (errore di dati) |
| 7 | Gran dorsale scritto due volte | 102 | Togliere dai secondari | — (errore di dati) |
| 8 | Il codice «cuffia» è mostrato come «Deltoidi posteriori» nel testo dei secondari | 23, 24, 25, 134, 135, 136, 143, 238, 250 | Mappare «cuffia» → «Cuffia dei rotatori» (gruppo Spalle) | — (errore di dati) [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 9 | Gruppo sbagliato: Extrarotazione registrata come «Deltoidi posteriori» | 143 | Spalle › cuffia | moderata [[selective-activation-of-the-infraspinatus-during-various-shoulder-external-rotat]] |
| 10 | Gruppo inesistente: «Altro» per il Tibialis raise; «Brachiale» come gruppo | 86; 35, 153, 154 | Tibiali › tibiale_ant; Bicipiti › brachiale | moderata (anatomia) [[final_report_muscle-taxonomy-exercise-emg-c4d762]] |
| 11 | Codici di gruppo al posto del sotto-muscolo dove serve una porzione | 55 («addome»), 237 («polpacci») | retto_addome; gastrocnemio | moderata/debole [[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]] [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 12 | Descrizione invertita: «Gambe quasi tese, più femorali» | 72 | «Più glutei, meno semitendinoso del rumeno» | moderata [[an-electromyographic-analysis-of-romanian-step-romanian-and-stiff-leg-deadlift-i]] |
| 13 | Descrizioni non provate: «piedi alti = glutei», «la posizione dei piedi cambia il muscolo» | 64, 61 | Togliere | moderata [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 14 | Pullover con lo stesso nome e principale opposto; due righe identiche | 102 contro 18 e 122; 18 e 106 | Nome con l'attrezzo e il muscolo; unire 18 e 106 | moderata [[effects-of-the-pullover-exercise-on-the-pectoralis-major-and-latissimus-dorsi-mu]] [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 15 | Panca «30-45°» nella descrizione della panca inclinata manubri | 4 | ~30° | moderata [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]] |

Il caso più grave per l'utente è il n. 2. Due esercizi che si fanno allo stesso modo mandano il volume settimanale in gruppi diversi, e falsano proprio il calcolo che l'app usa per bilanciare le schede. Il n. 8 è il più facile da sistemare: è un errore di mappatura, non di scienza. Basta correggere l'etichetta del codice «cuffia» in un solo punto.

## 5. Secondari mancanti o superflui

### 5.1 Secondari superflui (da togliere)

| Secondario | Righe | Perché | Evidenza |
|---|---|---|---|
| soleo | 62, 63, 191, 192, 193, 201 | Nessuna crescita o EMG negli squat; il carico è su ginocchio e anca | debole [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| retto_femorale | 61, 64, 196, 203 | Non cresce con leg press e squat (+1,1%); è poco attivo con l'anca flessa | moderata [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] [[unique-activation-of-the-quadriceps-femoris-during-single-and-multi-joint-exerci]] |
| bicipiti | 126, 137 | Nella tirata al mento a presa larga il bicipite cala | moderata [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| bic_breve / bic_lungo come secondari | 31, 32, 33, 34, 150, 151 | Stesso muscolo del principale; capi non misurati | moderata [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| delt_ant | 29 | Stabilizzatore; assente in tutti gli altri curl | debole [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| gluteo_grande | 80 | Nessun dato sulla macchina adduttori | debole [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| gluteo_medio | 57 | Nessun dato nel Pallof press | debole [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| retto_addome | 63 | Stabilizzatore senza dati | debole [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| ileopsoas (doppione) | 53, 176, 177, 178 | Già in «altri principali» | — |
| gran_dorsale (doppione) | 102 | Già in «altri principali» | — |
| petto_alto | 97 | Nessun dato sullo Svend press | debole [[interim-report-pec-regional-and-pullover]] |
| petto_basso come porzione | 43, 163 (e 18: petto_medio) | Nessun dato regionale nei dip e nel gesto a braccia tese | debole [[interim-report-pec-regional-and-pullover]] |
| vasti, gluteo_grande | 237 | Nei saltelli piccoli lavora soprattutto la caviglia | debole [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |

Facoltativi (si possono togliere, l'effetto è piccolo): delt_lat nelle alzate frontali (22, 132), trap_medio nel lat machine stretto (104, meglio trap_inf), trap_sup nel wall slide (172), gran_dorsale e trap_inf nell'appeso passivo (168) [[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-2]] [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] [[interim-report-arms-elbow-flexors-and-triceps-heads]].

### 5.2 Secondari mancanti (da aggiungere)

| Da aggiungere | Righe | Dove | Evidenza |
|---|---|---|---|
| delt_lat in «altri principali» | 20, 21, 127, 128, 129, 131, 249 | Spinte sopra la testa | moderata/debole [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] [[frontiers-front-vs-back-and-barbell-vs-machine-overhead-press-an-electromyograph]] |
| trap_medio + romboidi in «altri principali» | 13, 17, 110 (proposta per 112, 114, 116) | Rematori a presa prona o a gomiti larghi | moderata-debole [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| trap_sup in «altri principali» | 126, 137 | Tirate al mento | moderata [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| trap_inf in «altri principali»; dentato_ant | 138 | Y raise | debole [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| gluteo_grande in «altri principali» | 61, 62, 63, 64, 196, 207, 79, 204, 223, 229 | Squat profondi, presse, RDL a una gamba, step-up | moderata/debole [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]] [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| vasti in «altri principali» | 65, 197 | Leg extension | forte [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| retto_femorale in «altri principali» | 205 | Spanish squat | moderata [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| tricipiti in «altri principali» | 8 | Dip alle parallele | debole [[bench-bar-and-ring-dips-do-kinematics-and-muscle-activity-differ]] |
| grande_adduttore | 81, 196 (e in «altri principali» in 229) | Copenhagen, leg press a una gamba | moderata [[interim-report-calves-adductors-trunk-and-ambiguous-names]] [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| brachioradiale | 31, 32, 150 | Curl con il braccio dietro | moderata [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]] |
| retto_femorale | 174 | Crunch inverso | moderata [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| ileopsoas | 183 | Dead bug | debole [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| dentato_ant | 99 | Push-up inclinati | moderata [[shoulder-electromyography-activity-during-push-up-variations-a-scoping-review-ka]] |
| trap_sup | 128 | Shoulder press macchina (presente nelle altre spinte) | debole [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |

Facoltativi: delt_post nelle alzate laterali (Coratella lo trova al ~52% in rotazione neutra, ma una parte è probabilmente crosstalk) [[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-2]]; tfl nelle abduzioni con elastico (221); erettori nel farmer walk (49); semimembranoso nel glute ham raise (210); grande_adduttore nel thruster (241).

Una regola chiude questa sezione. I secondari dovrebbero essere al massimo 4-5, prima i sinergisti e poi gli stabilizzatori [[final_report_muscle-taxonomy-exercise-emg-c4d762]]. Il soleo negli squat e il bicipite nella tirata al mento sono stabilizzatori, o meno ancora, scritti come sinergisti.

## 6. Nomi ambigui

| Righe | Nome attuale | Problema | Proposta |
|---|---|---|---|
| 44, 161 / 78, 219 | Kickback ai cavi, Kickback manubrio / Cable kickback glutei, Kickback alla macchina | «Kickback» indica sia un esercizio per i tricipiti sia uno per i glutei | «Kickback tricipiti ai cavi/manubrio»; «Kickback glutei ai cavi/alla macchina» |
| 8, 43 | Dip alle parallele / Dip alle parallele (tricipiti) | Stesso attrezzo, principali diversi | «Dip parallele busto inclinato» / «Dip parallele busto dritto» |
| 1, 4 | Chest manubri / Chest manubri 45° | Non dice «panca piana»; «45°» contraddice la descrizione (30°) | «Panca piana manubri» / «Panca inclinata manubri» |
| 18, 106, 102, 122 | Pullover ai cavi / Pulldown a braccia tese / Pullover manubrio / Pullover macchina | Stesso nome, principali opposti; 18 e 106 sono lo stesso gesto | «Pullover manubrio (petto)»; unire 18 e 106 |
| 58, 190, 188, 226 | Hyperext / Back extension 45° / Iperestensioni inverse / Reverse hyper ai cavi | Tre nomi per gesti simili; 226 non è un reverse hyper | «Iperestensioni panca romana», «Iperestensioni 45° con peso»; 226 → «Kickback glutei a busto inclinato» |
| 53, 176, 177, 178 | Leg raises / Leg raises alla sedia romana | «Sedia romana» indica anche la panca delle iperestensioni | «Leg raise a terra»; «Knee raise alla sedia (captain's chair)» |
| 71, 72, 206 | Romanian deadlift / Stacco a gambe tese / Stacco rumeno manubri | Inglese e italiano misti; «gambe tese» trattato come rumeno | «Stacco rumeno bilanciere/manubri», «Stacco a gambe tese» con descrizione distinta |
| 41, 42, 157 | Overhead extension / French press manubrio | In Italia «French press» indica spesso lo skull breaker da sdraiati | «Estensione sopra la testa …» |
| 135 | Alzate laterali su panca inclinata | Su un fianco (laterale) o prono (posteriore)? | Indicare la posizione |
| 141, 27, 126 | Rematore alto al cavo / Face pull / Tirata al mento | «Rematore alto» si confonde con la tirata al mento | «Rematore alto al cavo, gomiti larghi» |
| 171 | Serratus al cavo | Non dice il gesto | «Spinta del dentato al cavo» |
| 83, 84, 236, 234 | Calf in piedi / Sitting calf / Calf seduto con manubri / Calf con manubri | Inglese e italiano nello stesso gruppo; 234 non dice «in piedi» | «Calf seduto alla macchina», «Calf in piedi con manubri» |
| 237 | Saltelli sul posto | Punte, jumping jack o corda? | «Saltelli sulle punte» |
| 86 | Tibialis raise | Inglese; gruppo «Altro» | «Sollevamento delle punte (tibiale)» |
| 75, 80 | Abductor machine / Adductor machine | Nomi quasi uguali, facili da confondere | «Macchina abduttori» / «Macchina adduttori» |
| 56, 185 | Ab wheel / Ab wheel in ginocchio | Non dice in piedi o in ginocchio; attrezzo diverso | «Ab wheel in piedi»; stesso attrezzo |
| 186 | Bicicletta | Può sembrare cardio | «Crunch bicicletta» |
| 192, 193 | Goblet squat / Squat con kettlebell | Stesso gesto | Unire o «Squat con kettlebell al petto» |
| 217, 74 | Glute bridge con bilanciere / Hip thrust | Differenza (schiena a terra o sulla panca) non nel nome | Precisare l'appoggio |
| 12, 37, 107 | Trazioni alla sbarra / Chin-up / Trazioni presa neutra | Presa non indicata nel primo; italiano e inglese misti | «Trazioni presa prona / supina / neutra» |
| 20, 21, 128, 129, 249 | Lento avanti / Military press / Shoulder press / Kettlebell press | Sinonimi mescolati | «Lento avanti + attrezzo» |
| 23, 25 | Lateral raises / Lateral machine | Inglese; «Lateral machine» poco chiaro | «Alzate laterali manubri / alla macchina» |
| 15, 16 | Low row 45° / Pulley basso | Gesti simili, «45°» non spiegato | «Rematore ai cavi bassi seduto» / «… a 45°» |
| 96 | Croce al cavo singolo | Singolare, incoerente con le altre «Croci» | «Croci al cavo singolo» |
| 225 | Monster walk | Passi avanti o laterali? | Precisare la direzione |
| 180 | Woodchopper ai cavi | Direzione (dall'alto o dal basso) | Precisare |
| 231, 168, 169 | Squeeze con pallone / Appeso alla sbarra / Pinch grip | Il nome non dice il muscolo | Aggiungere «(adduttori)», «(presa)» |

Fonti per questa tabella: [[interim-report-calves-adductors-trunk-and-ambiguous-names]] [[interim-report-arms-elbow-flexors-and-triceps-heads]] [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] [[interim-report-pec-regional-and-pullover]] [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]].

## 7. Dove il primo studio va rivisto

Le revisioni sono di due tipi diversi e vanno tenute separate. Nel primo tipo il primo studio aveva deciso bene, ma la decisione non è mai arrivata nel database. Nel secondo tipo le prove nuove, o rilette, cambiano una sua regola.

### 7.1 Decisioni del primo studio mai applicate al database

Il primo studio proponeva 27 cambi [[final_report_muscle-taxonomy-exercise-emg-c4d762]]. Confrontandoli riga per riga con il database, 19 sono stati applicati: chin-up al dorsale, stacco e rack pull ai glutei, trap bar ai vasti, good morning ai femorali, iperestensioni inverse ai glutei, squat sumo ai vasti, panca declinata al petto medio, tirata al mento al deltoide laterale, suitcase carry agli obliqui, Zottman al bicipite intero, e gli 8 esercizi di «Altro» passati a un gruppo reale. Ne mancano 8.

- **I sei curl con il capo del bicipite** (31, 32, 33, 34, 150, 151). La regola R5 del primo studio, «mai un capo del bicipite», è violata.
- **Il Tibialis raise** (86), ancora in «Altro».
- **L'Extrarotazione** (143): ha il sotto-muscolo cuffia, ma il gruppo è ancora «Deltoidi posteriori».

Altre tre decisioni strutturali non si vedono nel database.

- **La regola dei gomiti nei rematori** (gomiti larghi → trapezio medio e romboidi co-principali) e l'esercizio proposto «Pulley barra larga».
- **Il campo co-principale (R6)**: oggi è usato solo per leg raise e pullover, e anche lì con doppioni.
- **La migrazione dalle 24 vecchie etichette ai 17 gruppi.** Nella colonna «muscolo» compaiono ancora «Schiena», «Trapezio», «Deltoidi anteriori/laterali/posteriori», «Petto alto/basso», «Bicipiti (capo lungo/breve)», «Brachiale» e «Altro». Lo stesso vale per il testo dei secondari, dove la cuffia resta «Deltoidi posteriori». Va verificato nel codice dell'app se la conversione avviene solo in visualizzazione.

### 7.2 Regole da cambiare alla luce delle prove

| Regola del primo studio | Revisione | Prova decisiva |
|---|---|---|
| Squat, hack, leg press: grande gluteo e grande adduttore solo secondari | Grande gluteo in «altri principali» negli squat profondi e nelle presse; grande adduttore secondario forte | RM: gluteo +15,4% nella leg press, +6,7% nello squat completo [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]] [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| Leg extension e sissy: retto femorale principale, vasti secondari | Retto femorale (enfasi) + vasti in «altri principali» | Vasti +5-7%, più volume assoluto del retto [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| Hip thrust «discordante» | Grande gluteo «forte»: due studi di crescita, anche se l'EMG ne sopravvaluta il vantaggio sullo squat | [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| Femorali: 3 sotto-muscoli (bicipite femorale unico) | Valutare di dividere il bicipite femorale in capo lungo e capo breve, oppure scriverlo nelle note. La RM li separa: il Nordic fa crescere il capo breve, il curl da seduti il capo lungo | [[greater-hamstrings-muscle-hypertrophy-but-similar-medicine-science-in-sports-exe]] [[hamstrings-hypertrophy-is-specific-to-the-medicine-science-in-sports-exercise]] |
| Leg curl e Nordic «moderata» | «Forte» per il semitendinoso (RM in più disegni) | [[greater-hamstrings-muscle-hypertrophy-but-similar-medicine-science-in-sports-exe]] [[hamstrings-hypertrophy-is-specific-to-the-medicine-science-in-sports-exercise]] |
| Romanian deadlift «debole» | «Moderata»: RCT con ecografia, crescita di tutti e tre i femorali | [[hamstrings-muscle-architecture-and-morphology-medicine-science-in-sports-exercis]] |
| Curl inclinato e Scott «discordanti» | Non discordanti: «debole-moderata» a livello di muscolo, con brachiale e brachioradiale in cima ai secondari dello Scott | [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]] [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| Copenhagen → adduttore lungo (moderata) | Gruppo adduttori: un modello EMG mostra che li carica tutti | [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| Dip alle parallele → petto basso | Petto senza porzione (o medio), tricipiti co-principali | [[bench-bar-and-ring-dips-do-kinematics-and-muscle-activity-differ]] [[interim-report-pec-regional-and-pullover]] |
| Spinte sopra la testa: deltoide laterale secondario | Deltoide laterale in «altri principali» | [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] [[frontiers-front-vs-back-and-barbell-vs-machine-overhead-press-an-electromyograph]] |
| Tirata al mento con cavo → deltoide laterale | Confermato, con trapezio alto co-principale | [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| Hyperext e back extension → erettori | Erettori + grande gluteo co-principali (incerto) | [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |

### 7.3 Regole del primo studio confermate

Restano valide: il principale come motore primario e non come muscolo con l'EMG più alta (R1), il sotto-muscolo solo dove le prove separano le porzioni (R2), il capo lungo del tricipite sopra la testa, il gastrocnemio nei calf in piedi, il soleo nei calf seduti con la nota sulla crescita, il retto addominale senza divisione alto/basso e il trasverso mai principale [[final_report_muscle-taxonomy-exercise-emg-c4d762]] [[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]. Va corretta una sola citazione: il risultato «calf in piedi meglio del seduto» viene da Kinoshita/Maeo 2023, non da Kassiano 2023 [[interim-report-calves-adductors-trunk-and-ambiguous-names]].

### 7.4 Che cosa aspettarsi in futuro

Quasi tutte le correzioni forti di questo studio vengono da lavori del 2019-2026 con RM sull'allenamento a muscolo allungato. Sono gli studi su leg extension contro leg press, leg curl da seduti, Nordic, overhead extension e calf in piedi. È probabile che la prossima ondata di studi riguardi proprio le zone oggi «deboli»: rematori (dorsale o trapezio medio?), spinte sopra la testa (quanto cresce il deltoide laterale?), adduttori su macchina, affondi e step-up. Il database dovrebbe quindi registrare per ogni riga la fonte e la versione, come già suggeriva il primo studio. Così un nuovo RCT potrà aggiornare in blocco tutte le varianti meccanicamente identiche: per esempio i 7 rematori incerti, o le 7 spinte con il deltoide laterale co-principale. Le due scelte da fare subito, perché cambiano il calcolo del volume settimanale, sono la definizione scritta di «principale» (§1.3) e l'uso coerente della colonna «altri principali». Una terza scelta riguarda la tassonomia: dividere o no il bicipite femorale.

## 8. Tabella completa delle correzioni proposte

Tutte le 250 righe, nell'ordine del database. Le righe «corretto» hanno «—» oppure una nota facoltativa nella colonna della correzione. «Altri principali» indica la colonna del database oggi quasi sempre vuota. Le sigle dei sotto-muscoli sono quelle del database. Gradi: forte = crescita misurata; moderata = crescita per analogia stretta o più EMG concordanti; debole = un EMG, biomeccanica o analogia.

| # | Esercizio | Attuale (gruppo › sotto; altri principali; secondari) | Verdetto | Correzione proposta | Evidenza | Motivo e fonte |
|---|---|---|---|---|---|---|
| 1 | Chest manubri | Petto › petto_medio; sec: delt_ant, tricipiti | corretto | Nessuna sui muscoli; rinominare «Panca piana manubri» | forte (muscolo), moderata (porzione) | A 0° le porzioni media e bassa sono al massimo [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]; push-up e panca simili a pari carico relativo [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]] |
| 2 | Panca piana bilanciere | Petto › petto_medio; sec: delt_ant, tricipiti | corretto | — | forte (muscolo), moderata (porzione) | In piana la porzione sternale lavora più che in inclinata [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]] [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]] |
| 3 | Chest press macchina | Petto › petto_medio; sec: delt_ant, tricipiti | corretto | — | moderata | Stesso gesto della panca piana su guida fissa, per analogia [[interim-report-pec-regional-and-pullover]] |
| 4 | Chest manubri 45° | Petto alto › petto_alto; sec: delt_ant, tricipiti, petto_medio | da correggere (lieve) | Descrizione: panca a ~30°, non 30-45°; delt_ant primo secondario; nome «Panca inclinata manubri» | moderata | Petto alto al massimo a 30°; oltre 45° prevale il deltoide anteriore [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]] |
| 5 | Croci cavo alto | Petto basso › petto_basso; sec: petto_medio, delt_ant | incerto | Gruppo Petto (non «Petto basso») › petto_medio; petto_basso solo secondario o vuoto | debole | Nessun EMG né crescita regionale sulle croci ai cavi; croci e panca crescono uguale in tutte le zone [[interim-report-pec-regional-and-pullover]] |
| 6 | Croci cavi bassi | Petto alto › petto_alto; sec: delt_ant, petto_medio | incerto | Gruppo Petto › petto_medio; petto_alto solo secondario | debole | Solo orientamento delle fibre, nessun dato regionale [[interim-report-pec-regional-and-pullover]] |
| 7 | Croci pec deck | Petto › petto; sec: delt_ant | corretto | Codice «petto» = tutto il petto: tenerlo solo se l'app lo riconosce, altrimenti vuoto | moderata | Nel pec deck porzione alta e sternale crescono in modo simile [[final_report_muscle-taxonomy-exercise-emg-c4d762]] |
| 8 | Dip alle parallele | Petto basso › petto_basso; sec: tricipiti, delt_ant | da correggere | Gruppo Petto › petto_medio o vuoto; tricipiti in «altri principali»; nome «Dip alle parallele (busto inclinato)» | debole | Nessun dato che il dip colpisca il petto basso; il tricipite è molto attivo nei dip [[bench-bar-and-ring-dips-do-kinematics-and-muscle-activity-differ]] [[interim-report-pec-regional-and-pullover]] |
| 9 | Push-up | Petto › petto_medio; sec: tricipiti, delt_ant, dentato_ant, retto_addome | corretto | — | forte (muscolo) | Pettorale e tricipite i più attivi nel push-up standard [[shoulder-electromyography-activity-during-push-up-variations-a-scoping-review-ka]]; simile alla panca [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]] |
| 10 | Lat machine | Schiena › gran_dorsale; sec: grande_rotondo, trap_inf, romboidi, bicipiti, brachiale, delt_post | corretto | — | moderata | Presa e larghezza non spostano il gran dorsale [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]]; il dorsale supera il bicipite nelle tirate [[calculating-set-volume-for-the-limb-muscles-with-the-performance-of-multi-joint]] |
| 11 | Pulldown cavo singolo | Schiena › gran_dorsale; sec: grande_rotondo, trap_inf, bicipiti | corretto | — | moderata | Stessa azione del lat machine, a un braccio [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 12 | Trazioni alla sbarra | Schiena › gran_dorsale; sec: grande_rotondo, trap_inf, romboidi, bicipiti, brachiale, brachioradiale | corretto | — | moderata | Gran dorsale 117-130% MVIC, uguale con presa prona e supina [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 13 | Rematore con bilanciere | Schiena › gran_dorsale; sec: trap_medio, romboidi, delt_post, bicipiti, erettori | da correggere | Altri principali: trap_medio + romboidi (il gran dorsale resta principale) | moderata-debole | Presa prona e gomiti larghi alzano il trapezio medio senza calo del dorsale; solo EMG [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] [[technique-or-body-proportions-segment-lengths-execution-variants-and-muscle-acti]] |
| 14 | Rematore manubrio a un braccio | Schiena › gran_dorsale; sec: trap_medio, romboidi, delt_post, bicipiti | corretto | — | moderata | Gomito vicino al busto: favorito il gran dorsale [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 15 | Low row 45° | Schiena › gran_dorsale; sec: trap_medio, romboidi, delt_post, bicipiti | corretto | — | moderata | «Gomiti vicini al busto»: dorsale principale [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 16 | Pulley basso | Schiena › gran_dorsale; sec: trap_medio, romboidi, delt_post, bicipiti | corretto | Con barra larga vedi regola dei gomiti | moderata | Presa stretta: dorsale +23,7%; presa larga: trapezio medio +18,7% [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] [[technique-or-body-proportions-segment-lengths-execution-variants-and-muscle-acti]] |
| 17 | T-bar row | Schiena › gran_dorsale; sec: trap_medio, romboidi, delt_post, bicipiti, erettori | da correggere | Altri principali: trap_medio + romboidi | debole | Per analogia con il rematore pronato; nessuno studio sul T-bar [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 18 | Pullover ai cavi | Schiena › gran_dorsale; sec: grande_rotondo, tri_lungo, petto_medio | da correggere (lieve) | Togliere «isola il dorsale»; petto tra i secondari senza porzione; unire con #106 o distinguerli | moderata | Nel gesto a braccia tese vincono dorsale e tricipite; il pettorale prevale solo nel pullover libero [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] [[effects-of-the-pullover-exercise-on-the-pectoralis-major-and-latissimus-dorsi-mu]] |
| 19 | Shrugs con manubri | Trapezio › trap_sup; sec: flessori_polso, trap_medio | corretto | — | moderata | La scrollata dà il massimo del trapezio alto [[intramuscular-activation-of-scapular-stabilizing-muscles-during-shrug-exercise-a]] [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 20 | Lento avanti manubri | Deltoidi anteriori › delt_ant; sec: delt_lat, tricipiti, trap_sup, dentato_ant | da correggere | Altri principali: delt_lat | moderata | Anteriore 33% e laterale 28% MVIC: i due capi spingono insieme [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] [[frontiers-front-vs-back-and-barbell-vs-machine-overhead-press-an-electromyograph]] |
| 21 | Military press | Deltoidi anteriori › delt_ant; sec: delt_lat, tricipiti, trap_sup, dentato_ant, retto_addome | da correggere | Altri principali: delt_lat; retto_addome facoltativo | moderata | Come #20 [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] [[frontiers-front-vs-back-and-barbell-vs-machine-overhead-press-an-electromyograph]] |
| 22 | Alzate frontali | Deltoidi anteriori › delt_ant; sec: petto_alto, delt_lat, trap_sup, dentato_ant | corretto | Facoltativo: togliere delt_lat | moderata | Alzata frontale: massimo deltoide anteriore e petto alto, laterale minimo [[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-2]] |
| 23 | Lateral raises | Deltoidi laterali › delt_lat; sec: delt_ant, trap_sup, cuffia, dentato_ant | da correggere (lieve) | Testo dei secondari: «cuffia» appare come «Deltoidi posteriori»; descrizione «pollici avanti, piano della scapola»; nome «Alzate laterali manubri» | forte | Crescita ecografica del deltoide laterale +3,3-4,6% [[frontiers-dumbbell-versus-cable-lateral-raises-for-lateral-deltoid-hypertrophy-a]]; la rotazione dell'omero sposta il capo [[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-2]] |
| 24 | Alzate laterali ai cavi | Deltoidi laterali › delt_lat; sec: delt_ant, trap_sup, cuffia | da correggere (lieve) | Come #23 (etichetta della cuffia) | forte | Cavo e manubrio fanno crescere uguale il deltoide laterale [[frontiers-dumbbell-versus-cable-lateral-raises-for-lateral-deltoid-hypertrophy-a]] |
| 25 | Lateral machine | Deltoidi laterali › delt_lat; sec: trap_sup, cuffia | da correggere (lieve) | Come #23; nome «Alzate laterali alla macchina» | moderata | Per analogia con l'alzata laterale [[frontiers-dumbbell-versus-cable-lateral-raises-for-lateral-deltoid-hypertrophy-a]] |
| 26 | Reverse fly | Deltoidi posteriori › delt_post; sec: delt_lat, trap_medio, romboidi, cuffia | corretto | Facoltativo: delt_lat primo secondario | debole (prove in conflitto) | Con manubri il laterale può superare il posteriore (probabile crosstalk) [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 27 | Face pull | Deltoidi posteriori › delt_post; sec: trap_medio, trap_inf, romboidi, cuffia | incerto | Tenere delt_post; trap_medio, romboidi e cuffia secondari forti | debole | Nessuno studio diretto sul face pull, solo biomeccanica [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 28 | Reverse pec deck | Deltoidi posteriori › delt_post; sec: trap_medio, romboidi | corretto | — | moderata | Abduzione orizzontale a braccia tese: deltoide posteriore, trapezio medio, romboidi [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 29 | Curl bilanciere EZ | Bicipiti › bicipiti; sec: brachiale, brachioradiale, delt_ant | da correggere (lieve) | Togliere delt_ant (assente negli altri curl) | forte (muscolo) | Il bicipite cresce con il curl; il deltoide stabilizza soltanto [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 30 | Curl manubri alternato | Bicipiti › bicipiti; sec: brachiale, brachioradiale | corretto | — | forte (muscolo) | In supinazione il bicipite lavora il 19% più che in presa prona [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 31 | Curl su panca inclinata | Bicipiti (capo lungo) › bic_lungo; sec: bic_breve, brachiale | da correggere | Gruppo Bicipiti › bicipiti (nessun capo); secondari brachiale, brachioradiale | moderata (muscolo), nessuna (capi) | Inclinato: bicipite +22,1% contro +18,9% dello Scott; nessuno studio misura i capi [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]] [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 32 | Bayesian curl ai cavi | Bicipiti (capo lungo) › bic_lungo; sec: bic_breve, brachiale | da correggere | Bicipiti › bicipiti; secondari brachiale, brachioradiale | debole | Bayesian e Scott crescono uguale; capi mai misurati [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 33 | Spider curl | Bicipiti (capo breve) › bic_breve; sec: bic_lungo, brachiale, brachioradiale | da correggere | Bicipiti › bicipiti; secondari brachiale, brachioradiale | debole | Braccio davanti come nello Scott; capi mai misurati [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]] [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 34 | Curl alla Scott | Bicipiti (capo breve) › bic_breve; sec: bic_lungo, brachiale, brachioradiale | da correggere | Bicipiti › bicipiti; brachiale e brachioradiale in cima ai secondari | moderata (muscolo) | Scott: brachiale +21,1% e brachioradiale +17,6%, ma il bicipite cresce comunque +18,9% [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]] |
| 35 | Hammer curl | Brachiale › brachiale; sec: brachioradiale, bicipiti | incerto | Gruppo Bicipiti (non «Brachiale») › brachiale; brachioradiale e bicipiti secondari | debole | In presa neutra il bicipite cala e il brachioradiale non sale; il brachiale non si misura in superficie [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 36 | Curl concentrato | Bicipiti › bicipiti; sec: brachiale, brachioradiale | corretto | Togliere «picco di contrazione» dalla descrizione | moderata | Flessione del gomito in supinazione; il «picco» non è provato [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 37 | Chin-up | Schiena › gran_dorsale; sec: bicipiti, brachiale, petto_basso, trap_inf | corretto | — | moderata | Dorsale uguale alla trazione prona; il bicipite è il secondario più forte [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 38 | Skull breaker | Tricipiti › tricipiti; sec: nessuno | corretto | — | debole-moderata | Capo lungo plausibile ma non misurato in questa posizione [[interim-report-arms-elbow-flexors-and-triceps-heads]] [[electromyographic-analysis-of-the-triceps-brachii-muscle-during-a-variety-of-tri]] |
| 39 | Pushdown alla corda | Tricipiti › tricipiti; sec: nessuno | corretto | Non usare tri_laterale | moderata | A braccio neutro cresce meno tutto il tricipite; il capo lungo resta il più cresciuto [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 40 | Single pushdown | Tricipiti › tricipiti; sec: nessuno | corretto | — | moderata | Come #39 [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 41 | Overhead extension | Tricipiti (capo lungo) › tri_lungo; sec: tri_laterale, tri_mediale | corretto | — | forte | Sopra la testa: capo lungo +28,5% contro +19,6% a braccio neutro [[interim-report-arms-elbow-flexors-and-triceps-heads]] [[final_report_muscle-taxonomy-exercise-emg-c4d762]] |
| 42 | French press manubrio | Tricipiti › tri_lungo; sec: tri_laterale, tri_mediale | corretto | Nome «Estensione sopra la testa con manubrio» | moderata | Stessa posizione della spalla di #41 [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 43 | Dip alle parallele (tricipiti) | Tricipiti › tricipiti; sec: petto_basso, delt_ant | da correggere (lieve) | Secondario petto_basso → petto_medio o petto senza porzione; nome «Dip alle parallele (busto dritto)» | moderata (tricipiti) | Tricipite molto attivo nei dip [[bench-bar-and-ring-dips-do-kinematics-and-muscle-activity-differ]] [[electromyographic-analysis-of-the-triceps-brachii-muscle-during-a-variety-of-tri]]; nessun dato sul petto basso [[interim-report-pec-regional-and-pullover]] |
| 44 | Kickback ai cavi | Tricipiti › tricipiti; sec: delt_post | corretto | Nome «Kickback tricipiti ai cavi» | debole-moderata | Kickback tra i più attivi per il tricipite all'EMG [[electromyographic-analysis-of-the-triceps-brachii-muscle-during-a-variety-of-tri]] |
| 45 | Panca presa stretta | Tricipiti › tricipiti; sec: petto_medio, delt_ant | incerto | Tricipiti principale; petto_medio possibile altro principale | debole | Presa stretta: più momento al gomito; nessun EMG diretto [[interim-report-arms-elbow-flexors-and-triceps-heads]] [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]] |
| 46 | Wrist curl | Avambracci › flessori_polso; sec: nessuno | corretto | — | moderata (anatomia) | Momento di flessione del polso [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 47 | Reverse wrist curl | Avambracci › estensori_polso; sec: nessuno | corretto | — | moderata (anatomia) | Estensori del polso attivi in pronazione [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 48 | Reverse curl | Avambracci › brachioradiale; sec: brachiale, estensori_polso, bicipiti | incerto | Brachioradiale solo per convenzione; ordine secondari: brachiale, bicipiti, estensori_polso | debole | In presa prona il bicipite cala ma il brachioradiale non sale [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 49 | Farmer walk | Avambracci › flessori_polso; sec: trap_sup, obliqui, quadrato_lombi, gluteo_medio | corretto | Facoltativo: erettori tra i secondari; descrivere «flessori di polso e dita» | debole | Presa isometrica; nessuno studio di crescita [[interim-report-arms-elbow-flexors-and-triceps-heads]] [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 50 | Serratus punch | Dentato › dentato_ant; sec: delt_ant, petto_medio | corretto | — | moderata | Protrazione della scapola: dentato [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 51 | Push-up plus | Dentato › dentato_ant; sec: petto_medio, tricipiti, delt_ant | corretto | — | moderata | Dentato al massimo nel push-up plus [[shoulder-electromyography-activity-during-push-up-variations-a-scoping-review-ka]] [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 52 | Cable crunch | Addome › retto_addome; sec: obliqui | corretto | — | moderata | Il crunch è tra i migliori esercizi per il retto [[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]] |
| 53 | Leg raises | Addome › retto_addome; altri: ileopsoas; sec: ileopsoas, retto_femorale, obliqui | da correggere | Togliere ileopsoas dai secondari (è già in «altri principali»); nome «Leg raise a terra» | moderata | Doppione; nel leg raise lavorano i flessori dell'anca, retto ~21% MVIC [[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]] [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 54 | Dragon flag | Addome › retto_addome; sec: obliqui, gran_dorsale, ileopsoas | incerto | — | debole | Nessun EMG; analogia con l'ab wheel [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 55 | Plank | Addome › addome; sec: trasverso, gluteo_grande, delt_ant | da correggere (lieve) | Sotto «addome» → retto_addome; obliqui tra i secondari; gluteo_grande debole | moderata | Plank frontale: retto ~78% MVIC [[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]] |
| 56 | Ab wheel | Addome › retto_addome; sec: obliqui, trasverso, gran_dorsale, delt_ant | corretto | Attrezzo come #185; nome «Ab wheel in piedi» | moderata | Roll-out: retto e obliqui molto attivi [[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]] [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 57 | Pallof press | Addome › obliqui; sec: trasverso, retto_addome, gluteo_medio | da correggere (lieve) | Togliere gluteo_medio | debole | Anti-rotazione; nessun dato sul medio gluteo [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 58 | Hyperext | Lombari › erettori; sec: femorali, gluteo_grande | incerto | gluteo_grande in «altri principali»; femorali secondari; nome «Iperestensioni alla panca romana» | debole | È un'estensione d'anca; la posizione del bacino non cambia l'EMG di schiena e glutei [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| 59 | Good morning | Femorali › femorali; sec: erettori, gluteo_grande, grande_adduttore | corretto | Erettori come secondario forte | debole | Cerniera d'anca con alto carico lombare [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| 60 | Superman | Lombari › erettori; sec: gluteo_grande, trap_inf, delt_post | incerto | — | debole | Nessun dato, solo anatomia [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| 61 | Hack squat | Quadricipiti › vasti; sec: gluteo_grande, grande_adduttore, retto_femorale | da correggere | Togliere retto_femorale; gluteo_grande in «altri principali»; descrizione: i piedi non cambiano il muscolo | debole (per analogia) | Retto femorale +1,1% nella leg press [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]]; nessuna RM sull'hack [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 62 | Squat bilanciere | Quadricipiti › vasti; sec: gluteo_grande, grande_adduttore, soleo, erettori | da correggere (lieve) | gluteo_grande in «altri principali» (squat almeno al parallelo); togliere soleo; tenere erettori | moderata | RM: glutei +6,7%, adduttori +6,2%; retto femorale e femorali invariati [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]] [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| 63 | Front squat | Quadricipiti › vasti; sec: gluteo_grande, grande_adduttore, soleo, erettori, retto_addome | da correggere (lieve) | Come #62; togliere anche retto_addome | debole-moderata | Per analogia con lo squat [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]] [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 64 | Leg press | Quadricipiti › vasti; sec: retto_femorale, gluteo_grande, grande_adduttore | da correggere | Togliere retto_femorale; gluteo_grande in «altri principali»; descrizione «piedi alti = glutei» non provata | moderata | RM: grande gluteo +15,4%, grande adduttore +6,2%, retto femorale +1,1% [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] [[unique-activation-of-the-quadriceps-femoris-during-single-and-multi-joint-exerci]] |
| 65 | Leg extension | Quadricipiti › retto_femorale; sec: vasti | da correggere | Sotto retto_femorale + vasti in «altri principali»; descrizione: schienale reclinato per il retto | forte | RM: retto +13,2% ma vasti +5-7%, con più volume assoluto [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| 66 | Affondi camminati | Quadricipiti › vasti; sec: gluteo_grande, grande_adduttore, gluteo_medio | corretto | Nota: passo lungo = più glutei | moderata (EMG) | Il passo lungo alza il grande gluteo in discesa [[effects-of-step-length-and-stride-variation-during-forward-lunges-on-lower-extre]] |
| 67 | Bulgarian split squat | Quadricipiti › vasti; sec: gluteo_grande, grande_adduttore, gluteo_medio | corretto | Nota: busto inclinato = più glutei | moderata | Vasti al massimo (VM 85%, VL 68% MVIC) [[comparative-analysis-of-quadriceps-electromyography-during-bodyweight-strength-e]] |
| 68 | Sissy squat | Quadricipiti › retto_femorale; sec: vasti | incerto | Come #65: retto_femorale + vasti principali | debole | Nessun dato diretto sul sissy squat [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 69 | Seated leg curl | Femorali › semitendinoso; sec: bic_femorale, semimembranoso, gastrocnemio | corretto | Nota: bicipite femorale (capo lungo) e semimembranoso sono secondari forti | forte | RM: semitendinoso +23,6%; da seduti capo lungo +14,4% contro +6,5%, semimembranoso +8,2% contro +3,6% [[greater-hamstrings-muscle-hypertrophy-but-similar-medicine-science-in-sports-exe]] |
| 70 | Lying leg curl | Femorali › semitendinoso; sec: bic_femorale, semimembranoso, gastrocnemio | corretto | Nota: semimembranoso debole; il bicipite femorale che cresce è soprattutto il capo breve | forte | RM: semitendinoso +19,3%, capo lungo +6,5%, semimembranoso +3,6% [[greater-hamstrings-muscle-hypertrophy-but-similar-medicine-science-in-sports-exe]] |
| 71 | Romanian deadlift | Femorali › femorali; sec: gluteo_grande, grande_adduttore, erettori | corretto | Ordine secondari: gluteo_grande, grande_adduttore, erettori | moderata | RDL come il Nordic: capo lungo, semimembranoso e semitendinoso +10% circa [[hamstrings-muscle-architecture-and-morphology-medicine-science-in-sports-exercis]] |
| 72 | Stacco a gambe tese | Femorali › femorali; sec: gluteo_grande, grande_adduttore, erettori | da correggere (lieve) | Descrizione: non «più femorali» ma «più glutei, meno semitendinoso del rumeno» | moderata | Gambe tese: più grande gluteo, meno semitendinoso del rumeno [[an-electromyographic-analysis-of-romanian-step-romanian-and-stiff-leg-deadlift-i]] |
| 73 | Nordic curl | Femorali › semitendinoso; sec: bic_femorale, gastrocnemio | corretto | Nota: il bicipite femorale che lavora è il capo breve; semimembranoso giustamente assente | forte | RM: semitendinoso +20%, capo breve +22%, capo lungo +5% [[hamstrings-hypertrophy-is-specific-to-the-medicine-science-in-sports-exercise]] |
| 74 | Hip thrust | Glutei › gluteo_grande; sec: femorali, grande_adduttore, vasti | corretto | — | forte | RM: crescita del grande gluteo simile allo squat [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| 75 | Abductor machine | Glutei › gluteo_medio; sec: gluteo_piccolo, gluteo_grande, tfl | corretto | Nome «Macchina abduttori»; medio e piccolo gluteo non separabili | debole | Nessun EMG sulla macchina; abduzione d'anca [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 76 | Affondi indietro | Glutei › gluteo_grande; sec: vasti, grande_adduttore, gluteo_medio | da correggere | Gruppo Quadricipiti › vasti; gluteo_grande secondario forte (come #198 e #247) | debole-moderata | Affondo indietro: vasti al 60-75% MVIC [[comparative-analysis-of-quadriceps-electromyography-during-bodyweight-strength-e]]; incoerente con gli altri affondi [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 77 | Glute bridge | Glutei › gluteo_grande; sec: femorali | corretto | — | moderata | Ponte: grande gluteo principale [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 78 | Cable kickback glutei | Glutei › gluteo_grande; sec: femorali, gluteo_medio | corretto | Nome «Kickback glutei ai cavi» | moderata | Estensione d'anca in quadrupedia: grande gluteo ~60% MVIC [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 79 | Step-up | Glutei › gluteo_grande; sec: vasti, gluteo_medio, grande_adduttore | da correggere | Uniformare con #204: Quadricipiti › vasti con gluteo_grande in «altri principali» | debole | Step-up tra i più alti per il gluteo, ma il quadricipite non lavora meno; stesso gesto di #204 con principale diverso [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 80 | Adductor machine | Adduttori › adduttori; sec: gluteo_grande | da correggere | Togliere gluteo_grande; sotto «adduttori» (gruppo) ok; nome «Macchina adduttori» | debole | Nessun EMG sulla macchina; l'angolo d'anca non cambia l'EMG dell'adduttore lungo [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 81 | Copenhagen plank | Adduttori › adduttore_lungo; sec: obliqui, gluteo_medio | da correggere (lieve) | Sotto = adduttori (gruppo); aggiungere grande_adduttore ai secondari | moderata | Modello guidato da EMG: il Copenhagen carica tutti gli adduttori [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 82 | Squat sumo | Quadricipiti › vasti; sec: grande_adduttore, adduttore_lungo, gluteo_grande | corretto | Nota: gluteo_grande e grande_adduttore come nello squat; adduttore_lungo debole | debole-moderata | Piedi larghi: più vasto laterale e adduttore lungo (n=10) [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 83 | Calf in piedi | Polpacci › gastrocnemio; sec: soleo | corretto | — | forte | RM: gastrocnemio +9-12% in piedi contro +1-2% da seduti [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 84 | Sitting calf | Polpacci › soleo; sec: gastrocnemio | corretto | Nome «Calf seduto alla macchina»; nota: il soleo non cresce più che in piedi | moderata | Soleo +2,9% da seduti contro +2,1% in piedi, differenza non significativa [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 85 | Calf alla leg press | Polpacci › gastrocnemio; sec: soleo | corretto | — | moderata | Ginocchio teso come nel calf in piedi [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 86 | Tibialis raise | Altro › tibiale_ant; sec: nessuno | da correggere | Gruppo Tibiali › tibiale_ant (non «Altro»); nome in italiano | moderata (anatomia) | Unico dorsiflessore principale; il gruppo Tibiali esiste già [[interim-report-calves-adductors-trunk-and-ambiguous-names]] [[final_report_muscle-taxonomy-exercise-emg-c4d762]] |
| 87 | Panca inclinata bilanciere | Petto alto › petto_alto; sec: petto_medio, delt_ant, tricipiti | corretto | — | moderata | Petto alto al massimo a 30° [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]; la meta-analisi frena: porzione alta pari alla piana [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]] |
| 88 | Panca declinata bilanciere | Petto › petto_medio; sec: petto_basso, tricipiti | corretto | — | moderata | Declinata: meno porzione alta, più sternale [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]] |
| 89 | Panca piana Smith | Petto › petto_medio; sec: delt_ant, tricipiti | corretto | — | moderata | Come #2 [[interim-report-pec-regional-and-pullover]] |
| 90 | Panca inclinata Smith | Petto alto › petto_alto; sec: petto_medio, delt_ant, tricipiti | corretto | — | moderata | Come #87 [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]] |
| 91 | Chest press inclinata macchina | Petto alto › petto_alto; sec: delt_ant, tricipiti | incerto | Tenere petto_alto ma con evidenza debole (angolo della macchina variabile) | debole | Oltre 45° prevale il deltoide anteriore [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]] |
| 92 | Chest press a un braccio | Petto › petto_medio; sec: delt_ant, tricipiti, obliqui | corretto | — | debole (obliqui) | Stabilizzazione anti-rotazione plausibile [[interim-report-pec-regional-and-pullover]] |
| 93 | Croci manubri panca piana | Petto › petto_medio; sec: delt_ant, bicipiti | corretto | — | moderata | Croci e panca con manubri fanno crescere il petto in modo uguale [[interim-report-pec-regional-and-pullover]] |
| 94 | Croci manubri panca inclinata | Petto alto › petto_alto; sec: delt_ant, petto_medio | incerto | Tenere petto_alto, evidenza debole | debole | Nessuna differenza regionale nelle croci [[interim-report-pec-regional-and-pullover]] |
| 95 | Croci ai cavi a metà altezza | Petto › petto_medio; sec: delt_ant | corretto | — | moderata | Come #93 [[interim-report-pec-regional-and-pullover]] |
| 96 | Croce al cavo singolo | Petto › petto_medio; sec: delt_ant | corretto | Nome «Croci al cavo singolo» | moderata | Come #93 [[interim-report-pec-regional-and-pullover]] |
| 97 | Svend press | Petto › petto_medio; sec: petto_alto, delt_ant | incerto | Togliere petto_alto dai secondari | debole | Nessun dato [[interim-report-pec-regional-and-pullover]] |
| 98 | Push-up declinati | Petto alto › petto_alto; sec: delt_ant, tricipiti, dentato_ant | incerto | Gruppo Petto › petto_alto (debole); delt_ant primo secondario | debole | Spinta verso l'alto: sale il deltoide; nessun dato regionale [[interim-report-pec-regional-and-pullover]] [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]] |
| 99 | Push-up inclinati | Petto basso › petto_basso; sec: tricipiti, delt_ant | da correggere | Gruppo Petto › petto_medio; petto_basso secondario o vuoto; aggiungere dentato_ant | debole | Dentato al massimo nel push-up inclinato [[shoulder-electromyography-activity-during-push-up-variations-a-scoping-review-ka]]; nessun dato sul petto basso [[interim-report-pec-regional-and-pullover]] |
| 100 | Push-up presa larga | Petto › petto_medio; sec: delt_ant, tricipiti | corretto | — | moderata | Presa larga (fino a 2 volte la larghezza delle spalle): più pettorale [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]] |
| 101 | Floor press manubri | Petto › petto_medio; sec: tricipiti, delt_ant | corretto | — | debole | Escursione corta: inferenza [[interim-report-pec-regional-and-pullover]] |
| 102 | Pullover manubrio | Petto › petto_medio; altri: gran_dorsale; sec: gran_dorsale, tri_lungo, grande_rotondo, dentato_ant | da correggere (lieve) | Togliere gran_dorsale dai secondari (doppione, è già in «altri principali»); nome «Pullover manubrio (petto)» | moderata | Pullover libero: pettorale sopra il dorsale all'EMG normalizzato [[effects-of-the-pullover-exercise-on-the-pectoralis-major-and-latissimus-dorsi-mu]] [[interim-report-pec-regional-and-pullover]] |
| 103 | Chest press con elastico | Petto › petto_medio; sec: delt_ant, tricipiti, dentato_ant | corretto | — | debole | Analogia con la chest press [[interim-report-pec-regional-and-pullover]] |
| 104 | Lat machine presa stretta | Schiena › gran_dorsale; sec: romboidi, trap_medio, bicipiti, grande_rotondo | corretto | Facoltativo: trap_medio → trap_inf | moderata | Nelle tirate verticali lavora il trapezio basso [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 105 | Lat machine presa inversa | Schiena › gran_dorsale; sec: bicipiti, brachiale, trap_inf | corretto | Bicipiti secondario forte | moderata | Presa supina: meno dorsale, più bicipite, ma il dorsale resta principale [[calculating-set-volume-for-the-limb-muscles-with-the-performance-of-multi-joint]] [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 106 | Pulldown a braccia tese | Schiena › gran_dorsale; sec: grande_rotondo, tri_lungo, delt_post, petto_basso | corretto | Unire con #18 o distinguerli | moderata | Dorsale e tricipite al massimo nel pulldown a braccia tese [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 107 | Trazioni presa neutra | Schiena › gran_dorsale; sec: grande_rotondo, trap_inf, romboidi, bicipiti, brachiale, brachioradiale | corretto | — | moderata | Per analogia con trazioni prone e supine [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 108 | Trazioni assistite | Schiena › gran_dorsale; sec: grande_rotondo, trap_inf, romboidi, bicipiti, brachiale | corretto | — | moderata | Stesso gesto con aiuto [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 109 | Trazioni negative | Schiena › gran_dorsale; sec: grande_rotondo, trap_inf, romboidi, bicipiti, brachiale | corretto | — | moderata | Stesso muscolo in eccentrica [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 110 | Rematore Pendlay | Schiena › gran_dorsale; sec: trap_medio, romboidi, delt_post, bicipiti, erettori | da correggere | Altri principali: trap_medio + romboidi (come #13) | debole | Variante del rematore pronato [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 111 | Rematore Yates | Schiena › gran_dorsale; sec: bicipiti, trap_medio, romboidi, erettori | corretto | — | debole | Busto alto e presa supina: dorsale e bicipite [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 112 | Rematore manubri su panca inclinata | Schiena › gran_dorsale; sec: trap_medio, romboidi, delt_post, bicipiti | incerto | Con gomiti larghi (60-90°): trap_medio + romboidi in «altri principali» | debole | Decide l'apertura dei gomiti, non l'attrezzo [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 113 | Rematore al cavo a un braccio | Schiena › gran_dorsale; sec: trap_medio, romboidi, delt_post, bicipiti | corretto | — | moderata | Come il rematore a un braccio [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 114 | Rematore macchina | Schiena › gran_dorsale; sec: trap_medio, romboidi, delt_post, bicipiti | incerto | Dorsale con maniglie neutre e basse; trapezio medio co-principale con maniglie larghe e alte | debole | Dipende dalla traiettoria dei gomiti [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 115 | Rematore macchina a un braccio | Schiena › gran_dorsale; sec: trap_medio, romboidi, delt_post, bicipiti | corretto | — | debole | Un braccio, gomito vicino al busto [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 116 | Seal row | Schiena › gran_dorsale; sec: trap_medio, romboidi, delt_post, bicipiti | incerto | trap_medio + romboidi in «altri principali» se i gomiti si aprono | debole | Rematore prono: sale il trapezio [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 117 | Rematore inverso | Schiena › gran_dorsale; sec: trap_medio, romboidi, delt_post, bicipiti, retto_addome | corretto | — | moderata | Rematore inverso: dorsale alto [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 118 | Meadows row | Schiena › gran_dorsale; sec: trap_medio, romboidi, delt_post, bicipiti | corretto | — | debole | Gomito verso l'anca [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 119 | Rematore con elastico | Schiena › gran_dorsale; sec: trap_medio, romboidi, delt_post, bicipiti | corretto | — | debole | Stessa azione del pulley [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 120 | Stacco da terra | Glutei › gluteo_grande; sec: erettori, femorali, vasti, grande_adduttore, trap_sup, flessori_polso | incerto | Tenere Glutei; esercizio multi-muscolo, nessuna crescita misurata | debole (prove in conflitto) | All'EMG erettori e quadricipiti superano glutei e femorali; il momento d'anca è il più alto [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] [[final_report_muscle-taxonomy-exercise-emg-c4d762]] |
| 121 | Rack pull | Glutei › gluteo_grande; sec: erettori, trap_sup, femorali, flessori_polso | incerto | Tenere | debole | Nessuno studio diretto [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| 122 | Pullover macchina | Schiena › gran_dorsale; sec: grande_rotondo, tri_lungo, petto_basso | incerto | Tenere Schiena ma segnalare l'incoerenza con #102 | debole | Nessun EMG sulla macchina [[interim-report-pec-regional-and-pullover]] [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 123 | Shrugs con bilanciere | Trapezio › trap_sup; sec: flessori_polso, trap_medio | corretto | — | moderata | Come #19 [[intramuscular-activation-of-scapular-stabilizing-muscles-during-shrug-exercise-a]] |
| 124 | Shrugs alla macchina | Trapezio › trap_sup; sec: trap_medio | corretto | — | moderata | Come #19 [[intramuscular-activation-of-scapular-stabilizing-muscles-during-shrug-exercise-a]] |
| 125 | Kelso shrug | Trapezio › trap_medio; sec: romboidi, trap_inf, delt_post | corretto | Romboidi possibile altro principale | debole | Retrazione: trapezio medio e romboidi [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 126 | Tirata al mento con cavo | Deltoidi laterali › delt_lat; sec: trap_sup, delt_ant, bicipiti | da correggere | Altri principali: trap_sup; togliere bicipiti | moderata | Presa larga: deltoide e trapezio salgono, bicipite cala [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 127 | Arnold press | Deltoidi anteriori › delt_ant; sec: delt_lat, tricipiti, trap_sup | da correggere | Altri principali: delt_lat | debole | Come #20, per analogia [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 128 | Shoulder press macchina | Deltoidi anteriori › delt_ant; sec: delt_lat, tricipiti | da correggere | Altri principali: delt_lat; aggiungere trap_sup ai secondari | debole | Come #20 [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] [[frontiers-front-vs-back-and-barbell-vs-machine-overhead-press-an-electromyograph]] |
| 129 | Lento avanti Smith | Deltoidi anteriori › delt_ant; sec: delt_lat, tricipiti, trap_sup | da correggere | Altri principali: delt_lat; nome con «davanti» | moderata | Davanti: più anteriore e pettorale; dietro: più laterale e posteriore [[frontiers-front-vs-back-and-barbell-vs-machine-overhead-press-an-electromyograph]] |
| 130 | Landmine press | Deltoidi anteriori › delt_ant; sec: petto_alto, tricipiti, dentato_ant | incerto | delt_ant principale; petto_alto possibile altro principale | debole | Spinta obliqua; nessun EMG [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 131 | Push press | Deltoidi anteriori › delt_ant; sec: tricipiti, delt_lat, trap_sup, vasti, gluteo_grande | da correggere | Altri principali: delt_lat; tenere vasti e glutei | debole | Come #20 per le braccia [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 132 | Alzate frontali ai cavi | Deltoidi anteriori › delt_ant; sec: petto_alto, delt_lat | corretto | Facoltativo: togliere delt_lat | moderata | Come #22 [[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-2]] |
| 133 | Pike push-up | Deltoidi anteriori › delt_ant; sec: tricipiti, petto_alto, trap_sup, dentato_ant | corretto | — | debole | Spinta verticale a testa in giù; nessun EMG [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 134 | Alzate laterali sedute | Deltoidi laterali › delt_lat; sec: delt_ant, trap_sup, cuffia | da correggere (lieve) | Come #23 (etichetta della cuffia) | moderata | Come #23 [[frontiers-dumbbell-versus-cable-lateral-raises-for-lateral-deltoid-hypertrophy-a]] |
| 135 | Alzate laterali su panca inclinata | Deltoidi laterali › delt_lat; sec: cuffia, trap_sup | incerto | Nome: chiarire se su un fianco (laterale) o prono (posteriore); aggiungere delt_ant se su un fianco | debole | La posizione cambia il capo; nessuno studio [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 136 | Alzate laterali con elastico | Deltoidi laterali › delt_lat; sec: delt_ant, trap_sup, cuffia | da correggere (lieve) | Come #23 (etichetta della cuffia) | debole | Stessa azione [[frontiers-dumbbell-versus-cable-lateral-raises-for-lateral-deltoid-hypertrophy-a]] |
| 137 | Tirata al mento manubri | Deltoidi laterali › delt_lat; sec: trap_sup, delt_ant, bicipiti | da correggere | Altri principali: trap_sup; togliere bicipiti | moderata | Come #126 [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 138 | Y raise ai cavi | Deltoidi laterali › delt_lat; sec: trap_inf, delt_post | da correggere | Altri principali: trap_inf; aggiungere dentato_ant | debole | Sopra i 90° il deltoide perde leva; nella Y prona lavora il trapezio basso [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 139 | Reverse fly ai cavi | Deltoidi posteriori › delt_post; sec: trap_medio, romboidi, cuffia | corretto | — | debole | Come #26 [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 140 | Reverse fly su panca inclinata | Deltoidi posteriori › delt_post; sec: trap_medio, romboidi, cuffia | corretto | — | debole | Come #26 [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 141 | Rematore alto al cavo | Deltoidi posteriori › delt_post; sec: trap_medio, trap_inf, romboidi, cuffia | incerto | Nome ambiguo (face pull o rematore alto?); trap_medio in «altri principali» | debole | Gomiti larghi e alti: trapezio medio e romboidi [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 142 | Face pull con elastico | Deltoidi posteriori › delt_post; sec: trap_medio, trap_inf, romboidi, cuffia | incerto | Come #27 | debole | Come #27 [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 143 | Extrarotazione ai cavi | Deltoidi posteriori › cuffia; sec: delt_post | da correggere | Gruppo Spalle › cuffia (non «Deltoidi posteriori») | moderata | Infraspinato principale nella rotazione esterna [[selective-activation-of-the-infraspinatus-during-various-shoulder-external-rotat]] [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 144 | Curl bilanciere dritto | Bicipiti › bicipiti; sec: brachiale, brachioradiale | corretto | — | forte (muscolo) | Come #29 [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 145 | Curl manubri simultaneo | Bicipiti › bicipiti; sec: brachiale, brachioradiale | corretto | — | forte (muscolo) | Come #30 [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 146 | Curl ai cavi | Bicipiti › bicipiti; sec: brachiale, brachioradiale | corretto | — | moderata | Curl al cavo: +7-9% di spessore [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 147 | Curl al cavo singolo | Bicipiti › bicipiti; sec: brachiale, brachioradiale | corretto | — | moderata | Come #146 [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 148 | Curl alla macchina | Bicipiti › bicipiti; sec: brachiale, brachioradiale | corretto | — | moderata | Curl alla macchina, tipo Scott [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 149 | Curl con elastico | Bicipiti › bicipiti; sec: brachiale, brachioradiale | corretto | — | debole | Stessa flessione del gomito [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 150 | Drag curl | Bicipiti (capo lungo) › bic_lungo; sec: bic_breve, brachiale | da correggere | Bicipiti › bicipiti; secondari brachiale, brachioradiale | debole | Capi mai misurati [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 151 | Curl concentrato al cavo | Bicipiti (capo breve) › bic_breve; sec: bic_lungo, brachiale, brachioradiale | da correggere | Bicipiti › bicipiti | debole | Come #33 [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 152 | Curl Zottman | Bicipiti › bicipiti; sec: brachioradiale, brachiale, estensori_polso | corretto | — | debole-moderata | In eccentrica prona il brachioradiale supera il bicipite [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 153 | Hammer curl alla corda | Brachiale › brachiale; sec: brachioradiale, bicipiti | incerto | Come #35 | debole | Come #35 [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 154 | Cross body hammer curl | Brachiale › brachiale; sec: brachioradiale, bicipiti | incerto | Come #35 | debole | Come #35 [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 155 | Pushdown barra dritta | Tricipiti › tricipiti; sec: nessuno | corretto | — | moderata | Come #39 [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 156 | Pushdown presa inversa | Tricipiti › tricipiti; sec: nessuno | corretto | — | debole-moderata | La presa supina riduce il carico, non cambia il muscolo [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 157 | Overhead extension manubrio a un braccio | Tricipiti (capo lungo) › tri_lungo; sec: tri_laterale, tri_mediale | corretto | — | moderata | Come #41 [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 158 | Overhead extension con elastico | Tricipiti (capo lungo) › tri_lungo; sec: tri_laterale, tri_mediale | corretto | Evidenza debole: l'elastico carica a muscolo accorciato | debole | Profilo di resistenza diverso da #41 [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 159 | Skull breaker manubri | Tricipiti › tricipiti; sec: nessuno | corretto | — | debole-moderata | Come #38 [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 160 | JM press | Tricipiti › tricipiti; sec: petto_medio, delt_ant | corretto | — | debole | A metà tra panca stretta e skull breaker [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 161 | Kickback manubrio | Tricipiti › tricipiti; sec: delt_post | corretto | Nome «Kickback tricipiti manubrio» | debole-moderata | Come #44 [[electromyographic-analysis-of-the-triceps-brachii-muscle-during-a-variety-of-tri]] |
| 162 | Dip alla panca | Tricipiti › tricipiti; sec: delt_ant | corretto | Nota sulla spalla molto estesa | moderata | Nel dip alla panca prevale il tricipite [[bench-bar-and-ring-dips-do-kinematics-and-muscle-activity-differ]] |
| 163 | Dip alla macchina | Tricipiti › tricipiti; sec: petto_basso, delt_ant | da correggere (lieve) | Secondario petto_basso → petto_medio o vuoto | debole | Nessuna specificità del petto basso [[interim-report-pec-regional-and-pullover]] |
| 164 | Push-up presa stretta | Tricipiti › tricipiti; sec: petto_medio, delt_ant, dentato_ant | corretto | — | moderata | Push-up stretto: il più attivo per il tricipite [[electromyographic-analysis-of-the-triceps-brachii-muscle-during-a-variety-of-tri]] |
| 165 | Tricipiti alla macchina | Tricipiti › tricipiti; sec: nessuno | corretto | — | debole | Estensione del gomito isolata [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 166 | Wrist curl dietro la schiena | Avambracci › flessori_polso; sec: nessuno | corretto | — | moderata (anatomia) | Come #46 [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 167 | Wrist roller | Avambracci › flessori_polso; sec: estensori_polso, delt_ant | incerto | estensori_polso in «altri principali» | debole | Si arrotola nei due sensi; nessuno studio [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 168 | Appeso alla sbarra | Avambracci › flessori_polso; sec: gran_dorsale, trap_inf | incerto | Tenere i flessori; gran_dorsale e trap_inf solo se appeso «attivo» | debole | Presa isometrica [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 169 | Pinch grip con dischi | Avambracci › flessori_polso; sec: nessuno | da correggere (lieve) | Descrivere «flessori di dita e pollice»: nella presa a pinza il polso non flette | debole | Anatomia [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 170 | Suitcase carry | Addome › obliqui; sec: quadrato_lombi, flessori_polso, trap_sup, gluteo_medio | corretto | — | moderata | Carry con un peso: obliqui e retto del lato del peso [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 171 | Serratus al cavo | Dentato › dentato_ant; sec: delt_ant, petto_medio | incerto | Nome ambiguo: chiarire che è una spinta in protrazione | debole | Nessun dato specifico [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 172 | Wall slide con foam roller | Dentato › dentato_ant; sec: trap_inf, trap_sup | corretto | Ridurre trap_sup | debole | Dentato e trapezio basso stabilizzano la scapola [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 173 | Crunch | Addome › retto_addome; sec: obliqui | corretto | — | moderata | Curl-up: retto ~81% MVIC [[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]] |
| 174 | Crunch inverso | Addome › retto_addome; sec: obliqui, ileopsoas | da correggere (lieve) | Aggiungere retto_femorale ai secondari | moderata | Retto femorale alto nel crunch inverso [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 175 | Crunch alla macchina | Addome › retto_addome; sec: obliqui | corretto | — | moderata | Per analogia con il crunch [[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]] |
| 176 | Hanging knee raise | Addome › retto_addome; altri: ileopsoas; sec: ileopsoas, obliqui, retto_femorale, flessori_polso | da correggere | Togliere ileopsoas dai secondari (doppione) | moderata | Come #53 [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 177 | Toes to bar | Addome › retto_addome; altri: ileopsoas; sec: ileopsoas, obliqui, gran_dorsale, flessori_polso | da correggere | Togliere ileopsoas dai secondari; gran_dorsale debole | debole | Come #53 [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 178 | Leg raises alla sedia romana | Addome › retto_addome; altri: ileopsoas; sec: ileopsoas, obliqui | da correggere | Togliere ileopsoas dai secondari; nome «Knee raise alla sedia (captain's chair)» | moderata | Come #53 [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 179 | Russian twist | Addome › obliqui; sec: retto_addome, ileopsoas | corretto | — | debole | Rotazione del busto: obliqui [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 180 | Woodchopper ai cavi | Addome › obliqui; sec: retto_addome, trasverso, delt_ant | corretto | Indicare la direzione (dall'alto o dal basso) | debole | Rotazione del busto: obliqui [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 181 | Plank laterale | Addome › obliqui; sec: quadrato_lombi, trasverso, gluteo_medio, retto_addome | da correggere (lieve) | gluteo_medio secondario forte; retto_addome debole | moderata | Plank laterale: retto 5,7-6,8% MVIC, obliquo esterno 12-15% [[electromyographic-analysis-of-abdominal-muscle-activation-during-side-bridge-var]] |
| 182 | Hollow hold | Addome › retto_addome; sec: obliqui, trasverso, ileopsoas | incerto | — | debole | Nessun EMG [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 183 | Dead bug con peso | Addome › retto_addome; sec: obliqui, trasverso | da correggere (lieve) | Aggiungere ileopsoas ai secondari | debole | Le gambe si muovono sull'anca [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 184 | Mountain climber | Addome › retto_addome; sec: ileopsoas, delt_ant, obliqui | incerto | ileopsoas forse in «altri principali» come nei leg raise | debole | Nessun dato [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 185 | Ab wheel in ginocchio | Addome › retto_addome; sec: obliqui, trasverso, gran_dorsale | corretto | — | moderata | Come #56 [[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]] |
| 186 | Bicicletta | Addome › obliqui; sec: retto_addome, ileopsoas | corretto | Nome «Crunch bicicletta» | moderata | Obliqui alti nella torsione [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 187 | Plank con tocco della spalla | Addome › obliqui; sec: trasverso, retto_addome, delt_ant, gluteo_medio | incerto | Forse retto principale come nel plank, obliqui secondari | debole | Nessun EMG [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 188 | Iperestensioni inverse | Glutei › gluteo_grande; sec: femorali, erettori | corretto | Unire o distinguere da #226; erettori secondario forte | moderata | Reverse hyper sopra l'iperestensione per erettori, grande gluteo e bicipite femorale [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| 189 | Bird dog con peso | Lombari › erettori; sec: gluteo_grande, gluteo_medio, obliqui, delt_post | corretto | — | moderata | Bird dog: multifido ~39% MVIC [[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]] |
| 190 | Back extension 45° con peso | Lombari › erettori; sec: femorali, gluteo_grande | incerto | Come #58: gluteo_grande in «altri principali» | debole | Come #58 [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| 191 | Squat Smith | Quadricipiti › vasti; sec: gluteo_grande, grande_adduttore, soleo | da correggere (lieve) | Togliere soleo | debole | Analogia con lo squat [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]] |
| 192 | Goblet squat | Quadricipiti › vasti; sec: gluteo_grande, grande_adduttore, soleo, erettori | da correggere (lieve) | Togliere soleo; erettori facoltativo | debole | Analogia con lo squat [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| 193 | Squat con kettlebell | Quadricipiti › vasti; sec: gluteo_grande, grande_adduttore, soleo, erettori | da correggere (lieve) | Come #192; valutare l'unione con #192 | debole | Analogia [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 194 | Pendulum squat | Quadricipiti › vasti; sec: gluteo_grande, grande_adduttore | incerto | Come squat profondo: gluteo_grande in «altri principali» | debole | Nessun dato specifico [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 195 | Belt squat | Quadricipiti › vasti; sec: gluteo_grande, grande_adduttore | incerto | Come #194 | debole | Stessa meccanica dello squat [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 196 | Leg press a un piede | Quadricipiti › vasti; sec: retto_femorale, gluteo_grande, gluteo_medio | da correggere | Togliere retto_femorale; aggiungere grande_adduttore; gluteo_grande in «altri principali» | moderata | Come #64 [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| 197 | Leg extension a una gamba | Quadricipiti › retto_femorale; sec: vasti | da correggere | Come #65 | forte | Come #65 [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| 198 | Affondi in avanti | Quadricipiti › vasti; sec: gluteo_grande, grande_adduttore, gluteo_medio | corretto | — | moderata (EMG) | Passo lungo: più grande gluteo [[effects-of-step-length-and-stride-variation-during-forward-lunges-on-lower-extre]] |
| 199 | Affondi statici | Quadricipiti › vasti; sec: gluteo_grande, grande_adduttore, gluteo_medio | corretto | — | debole-moderata | Stesso schema a piedi fermi [[effects-of-step-length-and-stride-variation-during-forward-lunges-on-lower-extre]] |
| 200 | Affondi al Smith | Quadricipiti › vasti; sec: gluteo_grande, grande_adduttore | corretto | — | debole | Analogia [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 201 | Squat a corpo libero | Quadricipiti › vasti; sec: gluteo_grande, grande_adduttore, soleo | da correggere (lieve) | Togliere soleo | debole | Carico basso; analogia [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]] |
| 202 | Pistol squat | Quadricipiti › vasti; sec: gluteo_grande, gluteo_medio, grande_adduttore | corretto | — | moderata | Squat a una gamba: medio e grande gluteo alti [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 203 | Wall sit | Quadricipiti › vasti; sec: retto_femorale | da correggere | Togliere retto_femorale | moderata | Wall squat: retto femorale 29,5 contro vasto laterale 47,5 (%MVIC) [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 204 | Step-up frontale alto | Quadricipiti › vasti; sec: gluteo_grande, gluteo_medio | da correggere (lieve) | gluteo_grande in «altri principali» (come #79) | debole | Gradino alto = più lavoro d'anca [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 205 | Spanish squat con elastico | Quadricipiti › vasti; sec: retto_femorale | da correggere | retto_femorale in «altri principali» con i vasti | moderata | Spanish squat: retto femorale 91,5% contro 36,5% dello squat [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 206 | Stacco rumeno manubri | Femorali › femorali; sec: gluteo_grande, grande_adduttore, erettori | corretto | — | moderata | Come #71 [[hamstrings-muscle-architecture-and-morphology-medicine-science-in-sports-exercis]] |
| 207 | Stacco rumeno a una gamba | Femorali › femorali; sec: gluteo_grande, gluteo_medio | da correggere | gluteo_grande in «altri principali» con i femorali | moderata-debole | RDL a una gamba: grande gluteo 105-169% MVIC contro bicipite femorale 70-122% [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| 208 | Leg curl in piedi | Femorali › semitendinoso; sec: bic_femorale, gastrocnemio | corretto | — | moderata | Anca estesa come nel leg curl prono [[greater-hamstrings-muscle-hypertrophy-but-similar-medicine-science-in-sports-exe]] |
| 209 | Leg curl con fitball | Femorali › semitendinoso; sec: bic_femorale, gluteo_grande, gastrocnemio | corretto | — | debole | Ponte più curl [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| 210 | Glute ham raise | Femorali › semitendinoso; sec: bic_femorale, gastrocnemio, gluteo_grande | corretto | Facoltativo: semimembranoso tra i secondari | moderata-debole | Simile al Nordic con estensione d'anca finale [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] [[hamstrings-hypertrophy-is-specific-to-the-medicine-science-in-sports-exercise]] |
| 211 | Kettlebell swing | Femorali › femorali; sec: gluteo_grande, erettori | incerto | gluteo_grande in «altri principali» con i femorali | debole | Swing: semitendinoso sopra il bicipite femorale all'EMG; nessun dato di crescita [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| 212 | Stacco con trap bar | Quadricipiti › vasti; sec: gluteo_grande, femorali, erettori, trap_sup, flessori_polso | corretto | Nota: resta una cerniera mista | moderata-debole | Trap bar: più vasto laterale, meno bicipite femorale [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| 213 | Leg curl con elastico | Femorali › semitendinoso; sec: bic_femorale, gastrocnemio | corretto | — | debole | Prono, come #70 [[greater-hamstrings-muscle-hypertrophy-but-similar-medicine-science-in-sports-exe]] |
| 214 | Hip thrust macchina | Glutei › gluteo_grande; sec: femorali, grande_adduttore, vasti | corretto | — | moderata | Per analogia con #74 [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| 215 | Hip thrust Smith | Glutei › gluteo_grande; sec: femorali, grande_adduttore, vasti | corretto | — | moderata | Per analogia con #74 [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| 216 | Hip thrust a una gamba | Glutei › gluteo_grande; sec: gluteo_medio, femorali | corretto | — | moderata | A una gamba lavora di più il medio gluteo [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 217 | Glute bridge con bilanciere | Glutei › gluteo_grande; sec: femorali, grande_adduttore | corretto | Nome: distinguere dall'hip thrust | debole | Stesso gesto con la schiena a terra [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 218 | Pull-through al cavo | Glutei › gluteo_grande; sec: femorali, erettori | incerto | Tenere Glutei; femorali in «altri principali» come nello swing | debole | Pull-through: erettori -11%, bicipite femorale -13% rispetto al rumeno [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| 219 | Kickback alla macchina | Glutei › gluteo_grande; sec: femorali, gluteo_medio | corretto | Nome «Kickback glutei alla macchina» | debole | Come #78 [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 220 | Abduzioni ai cavi | Glutei › gluteo_medio; sec: gluteo_piccolo, gluteo_grande, tfl | corretto | — | moderata | Abduzione: medio gluteo 33-81% MVIC secondo la posizione [[interim-report-calves-adductors-trunk-and-ambiguous-names]] [[rehabilitation-exercises-for-the-gluteus-medius-muscle-segments-an-electromyogra]] |
| 221 | Abduzioni con elastico | Glutei › gluteo_medio; sec: gluteo_grande, gluteo_piccolo | corretto | Facoltativo: aggiungere tfl | debole | Come #220 [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 222 | Frog pump | Glutei › gluteo_grande; sec: gluteo_medio | incerto | — | debole | Nessuno studio [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 223 | Affondi laterali | Glutei › gluteo_grande; sec: vasti, adduttori | da correggere | Quadricipiti › vasti; gluteo_grande in «altri principali»; «adduttori» → grande_adduttore | debole | Momento al ginocchio dominante; nessuno studio diretto [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 224 | Curtsy lunge | Glutei › gluteo_grande; sec: gluteo_medio, vasti, adduttori | incerto | Come #223; «adduttori» → grande_adduttore | debole | Nessun EMG [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 225 | Monster walk | Glutei › gluteo_medio; sec: gluteo_piccolo, tfl, gluteo_grande | corretto | Nome: chiarire passi avanti o laterali | moderata | Camminata con elastico: medio gluteo ~61% MVIC [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 226 | Reverse hyper ai cavi | Glutei › gluteo_grande; sec: femorali, erettori | incerto | Nome: è un kickback a busto inclinato, non la macchina reverse hyper; unire o rinominare | debole | Nessun dato [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 227 | Adduzioni ai cavi | Adduttori › adduttore_lungo; sec: grande_adduttore | incerto | Sotto = adduttori (gruppo) | debole | Nessuno studio sul gesto [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 228 | Adduzioni con elastico | Adduttori › adduttore_lungo; sec: grande_adduttore | incerto | Come #227 | debole | Come #227 [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 229 | Cossack squat con peso | Adduttori › grande_adduttore; sec: vasti, gluteo_grande, adduttore_lungo | da correggere | Quadricipiti › vasti; grande_adduttore e gluteo_grande in «altri principali» | debole | Il carico è sulla gamba piegata; la gamba tesa allunga soltanto gli adduttori [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] [[effect-of-hip-angle-on-neuromuscular-activation-of-the-adductor-longus-and-adduc]] |
| 230 | Adduzioni a terra | Adduttori › adduttore_lungo; sec: grande_adduttore | corretto | Nome «Adduzione da sdraiato su un fianco» | moderata | Adduzione da sdraiati: soprattutto adduttore lungo e breve [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 231 | Squeeze con pallone | Adduttori › adduttore_lungo; sec: grande_adduttore | corretto | — | moderata | Squeeze con pallone: adduttore lungo più che nel Copenhagen (n=9) [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 232 | Calf al Smith | Polpacci › gastrocnemio; sec: soleo | corretto | — | moderata | Allo Smith i gastrocnemi lavorano di più [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 233 | Calf su gradino a una gamba | Polpacci › gastrocnemio; sec: soleo | corretto | — | moderata | Escursione completa: più gastrocnemio [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 234 | Calf con manubri | Polpacci › gastrocnemio; sec: soleo | corretto | Nome «Calf in piedi con manubri» | debole | Per analogia con #83 [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 235 | Donkey calf | Polpacci › gastrocnemio; sec: soleo | corretto | — | debole | Ginocchio teso [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 236 | Calf seduto con manubri | Polpacci › soleo; sec: gastrocnemio | corretto | Come #84; possibile doppione di #84 | moderata | Come #84 [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 237 | Saltelli sul posto | Polpacci › polpacci; sec: vasti, gluteo_grande | da correggere | Sotto «polpacci» → gastrocnemio; vasti e gluteo_grande deboli o via; nome «Saltelli sulle punte» | debole | Nei salti piccoli il lavoro è alla caviglia [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 238 | Turkish get-up | Deltoidi anteriori › delt_ant; sec: cuffia, obliqui, gluteo_grande, tricipiti, trap_sup | incerto | Esercizio di stabilità: flag «corpo intero»; etichetta della cuffia | debole | Nessun dato [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 239 | Kettlebell clean | Glutei › gluteo_grande; sec: femorali, trap_sup, erettori, flessori_polso | incerto | Tenere | debole | Analogia con lo swing [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| 240 | Kettlebell snatch | Glutei › gluteo_grande; sec: femorali, delt_ant, trap_sup, erettori | incerto | Tenere; spalla tra i secondari | debole | Analogia con lo swing [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| 241 | Thruster | Quadricipiti › vasti; sec: delt_ant, tricipiti, gluteo_grande, trap_sup | corretto | Facoltativo: grande_adduttore | debole | Front squat più spinta, per analogia [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 242 | Burpee | Quadricipiti › vasti; sec: petto_medio, tricipiti, delt_ant, gluteo_grande, polpacci | incerto | Flag «corpo intero» | debole | Esercizio composito [[interim-report-pec-regional-and-pullover]] [[final_report_muscle-taxonomy-exercise-emg-c4d762]] |
| 243 | Sled push | Quadricipiti › vasti; sec: gluteo_grande, gastrocnemio, delt_ant, tricipiti | incerto | Flag «corpo intero»; gluteo_grande possibile altro principale; delt_ant e tricipiti solo stabilizzatori | debole | Nessuno studio; spinta di anca, ginocchio e caviglia (biomeccanica) [[final_report_muscle-taxonomy-exercise-emg-c4d762]] |
| 244 | Battle rope | Deltoidi anteriori › delt_ant; sec: delt_lat, bicipiti, tricipiti, obliqui, avambracci | incerto | delt_ant + delt_lat, oppure gruppo «condizionamento» | debole | Nessun dato [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 245 | Box jump | Quadricipiti › vasti; sec: gluteo_grande, gastrocnemio, soleo | corretto | Flag «corpo intero» | debole | Salto: estensione di anca, ginocchio e caviglia (biomeccanica) [[final_report_muscle-taxonomy-exercise-emg-c4d762]] |
| 246 | Clean con bilanciere | Glutei › gluteo_grande; sec: femorali, vasti, trap_sup, erettori, gastrocnemio | incerto | Valutare vasti in «altri principali» | debole | Tripla estensione; nessuna fonte diretta [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| 247 | Kettlebell goblet lunge | Quadricipiti › vasti; sec: gluteo_grande, grande_adduttore, gluteo_medio | corretto | — | debole-moderata | Affondo indietro: vasti al 60-75% MVIC [[comparative-analysis-of-quadriceps-electromyography-during-bodyweight-strength-e]] |
| 248 | Kettlebell rematore | Schiena › gran_dorsale; sec: trap_medio, romboidi, delt_post, bicipiti | corretto | — | debole | Come il rematore a un braccio [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 249 | Kettlebell press | Deltoidi anteriori › delt_ant; sec: delt_lat, tricipiti, trap_sup, dentato_ant | da correggere | Altri principali: delt_lat | debole | Come #20 [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| 250 | Windmill con kettlebell | Addome › obliqui; sec: gluteo_medio, femorali, quadrato_lombi, cuffia | incerto | Muscolo incerto (mobilità, cerniera laterale); etichetta della cuffia | debole | Nessun dato [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
