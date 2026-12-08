# FitSup, secondo studio: verifica dei muscoli dei 250 esercizi

**Sintesi.** Il database di FitSup sceglie quasi sempre il muscolo principale giusto. Su 250 esercizi, **141 sono corretti, 56 da correggere e 53 incerti**. Solo due righe da correggere cambiano gruppo nel merito: Affondi indietro (#76) e Step-up (#79) passano ai Quadricipiti, come i loro gemelli #247 e #204. Gli errori veri sono di struttura. La colonna «altri principali» è piena in 5 righe su 250, e in tutte e 5 lo stesso muscolo è contato anche tra i secondari. I sotto-muscoli non seguono le prove: i capi del bicipite compaiono in 6 righe senza che nessuno studio li abbia mai misurati, mentre i capi del bicipite femorale, che la risonanza separa, non esistono nella tassonomia. Ci sono poi righe gemelle codificate in modo diverso e alcuni errori di dati: la cuffia dei rotatori stampata come «Deltoidi posteriori», codici contati due volte, una descrizione che dice il contrario delle prove. Le correzioni più solide vengono dagli studi di crescita: nello squat profondo e nella leg press crescono anche grande gluteo e grande adduttore, mentre il retto femorale non cresce. Il primo studio va rivisto in due modi: alcune sue decisioni non sono mai arrivate al database, altre sono superate da prove nuove.

## 1. Metodo: come sono stati verificati i muscoli

Per ogni esercizio l'app dice quale muscolo lavora di più (il principale) e quali aiutano (i secondari). Qui ogni scelta è stata ricontrollata sulle ricerche, riga per riga, senza dare per buone le conclusioni del primo studio [[final_report_muscle-taxonomy-exercise-emg-c4d762]].

### A. Quali prove contano di più

1. **Crescita misurata** con risonanza magnetica (RM) o ecografia dopo settimane di allenamento. È la prova diretta che un esercizio fa crescere un muscolo.
2. **Revisioni sistematiche e meta-analisi**, che riassumono molti studi, quasi sempre di EMG.
3. **EMG ben normalizzata e replicata.** L'elettromiografia (EMG) misura il segnale elettrico del muscolo. «Normalizzata» vuol dire espressa in percentuale della contrazione massima volontaria (MVIC) dello stesso muscolo.
4. **Biomeccanica:** il momento articolare, cioè la forza di rotazione che un muscolo produce attorno a un'articolazione. Decide quando mancano i dati.
5. **Anatomia** e cataloghi di esercizi, solo come appoggio debole.

La crescita vince sull'EMG perché le due misure a volte divergono. Nell'hip thrust il vasto laterale ha un'EMG simile a quella dello squat (99,5% contro 110% MVIC) [[a-comparison-of-gluteus-maximus-biceps-femoris-and-vastus-lateralis-electromyogr]], eppure in 9 settimane lo squat fa crescere i quadricipiti molto più dell'hip thrust [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]. Una seconda regola vale ovunque: la percentuale di MVIC non si confronta tra muscoli diversi, perché i test massimi di due muscoli non sono equivalenti. Si confronta invece lo stesso muscolo tra esercizi diversi, come fa lo studio che misura ogni muscolo della schiena in otto esercizi [[electromyographic-analysis-of-the-back-muscles-during-various-back-exercises]].

### B. Che cosa vuol dire «principale»

Il database non definisce il campo, e così la stessa parola indica cose diverse in righe diverse. Questo studio usa una definizione esplicita.

- **Principale:** dove esistono studi di crescita, il muscolo che cresce di più. Dove mancano, il muscolo che produce il momento articolare principale, con l'EMG confrontata solo dentro lo stesso muscolo.
- **Altri principali (co-principali):** muscoli che crescono in misura confrontabile, con prova almeno moderata. Con la sola EMG l'aggiunta resta facoltativa, così la colonna non si gonfia.
- **Secondari:** sinergisti (aiutano il movimento) e stabilizzatori (lavorano fermi, come gli erettori nello squat).
- **Sotto-muscolo:** si indica solo se crescita o EMG replicata separano davvero le porzioni. Altrimenti si usa il muscolo intero.

La definizione conta perché l'app calcola il volume settimanale: il primo studio dà 1 serie a principale e co-principali e ½ ai secondari [[final_report_muscle-taxonomy-exercise-emg-c4d762]]. Un muscolo segnato per errore riceve volume che non lo fa crescere. Un muscolo che cresce ma non è segnato viene sottostimato.

### C. Verdetti, gradi e priorità

| Voce | Significato |
|---|---|
| corretto | Principale, sotto-muscolo e secondari reggono; al massimo una nota facoltativa |
| da correggere | Almeno un campo è contraddetto dalle prove o incoerente con un esercizio identico |
| incerto | Mancano dati diretti; la proposta è provvisoria |
| forte | Due o più studi di crescita concordi, oppure errore di dati evidente |
| moderata | Uno studio di crescita, crescita su un esercizio quasi identico, o più EMG concordi con una ragione meccanica |
| debole | Un solo EMG, sola biomeccanica, anatomia o analogia |
| P1 | Errori di dati e righe gemelle incoerenti: costano poco e falsano subito volume e filtri |
| P2 | Correzioni sostenute da crescita misurata |
| P3 | Correzioni da EMG o biomeccanica, e casi incerti |
| P4 | Descrizioni e nomi |

### D. Controllo dei codici

Tutte le righe sono state confrontate con i 17 gruppi e i 43 sotto-muscoli del primo studio.

- **Nessun codice è inventato:** ogni sotto-muscolo è una voce valida oppure un id di gruppo.
- **In 35 righe il sotto-muscolo è un id di gruppo** («petto», «bicipiti», «addome», «femorali»…). Non è un errore: vuol dire «tutto il muscolo», come il valore vuoto del primo studio. Va solo scritta la convenzione, e verificato che l'app la legga così.
- **«Altri principali» è pieno in 5 righe** (#53, #102, #176, #177, #178), e in tutte il codice è ripetuto tra i secondari.
- **Il codice `cuffia` viene stampato come «Deltoidi posteriori»** nel testo dei secondari di 8 righe.

### E. Limiti

Quasi tutti gli studi di crescita seguono giovani poco allenati per 6-12 settimane. Mancano del tutto studi di crescita per rematori, lat machine, spinte sopra la testa, trapezio, dentato, addome, adduttori alle macchine, avambracci, affondi e step-up: lì nessun verdetto supera il grado «moderata». Alcuni studi chiave sono stati letti solo nel riassunto, tra cui quello sullo squat a diverse profondità [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]] e quello di Zebis sui femorali [[kettlebell-swing-targets-semitendinosus-and-supine-leg-curl-targets-biceps-femor]].

## 2. Verdetti in sintesi

Più della metà degli esercizi è già a posto, e quasi tutte le correzioni toccano i muscoli che aiutano, non quello principale.

| Gruppo (etichetta attuale) | Righe | Corretti | Da correggere | Incerti |
|---|---|---|---|---|
| Petto (anche «Petto alto/basso») | 26 | 16 | 4 | 6 |
| Spalle (i tre «Deltoidi») | 30 | 13 | 10 | 7 |
| Dorsali (oggi «Schiena») | 28 | 23 | 1 | 4 |
| Trapezio e romboidi | 4 | 4 | 0 | 0 |
| Dentato | 4 | 3 | 0 | 1 |
| Bicipiti (anche «Brachiale») | 19 | 9 | 7 | 3 |
| Tricipiti | 19 | 15 | 3 | 1 |
| Avambracci | 8 | 5 | 0 | 3 |
| Addome | 23 | 10 | 8 | 5 |
| Lombari | 4 | 1 | 0 | 3 |
| Glutei | 25 | 11 | 5 | 9 |
| Quadricipiti | 30 | 11 | 13 | 6 |
| Femorali | 13 | 10 | 1 | 2 |
| Adduttori | 7 | 2 | 2 | 3 |
| Polpacci | 9 | 8 | 1 | 0 |
| Tibiali (oggi «Altro») | 1 | 0 | 1 | 0 |
| **Totale** | **250** | **141** | **56** | **53** |

Il gruppo «Flessori dell'anca» non è principale in nessuna riga: l'ileopsoas compare solo come co-principale nei sollevamenti delle gambe.

Sei conclusioni contano più dei numeri.

1. **La colonna «altri principali» è il difetto più grande.** Oggi è usata in 5 righe e sempre con un doppione. Le prove chiedono di riempirla, con grado almeno moderato, in 9 righe: squat profondi e leg press, leg extension e curl alla Scott.
2. **Il principale è giusto quasi ovunque.** Due cambi di merito (#76, #79), due proposte incerte (#223, #229) e cinque etichette fuori tassonomia (#86, #143, #35, #153, #154).
3. **Nelle gambe la crescita misurata corregge l'EMG**, ed è qui che si concentrano le correzioni sostenute da prove migliori.
4. **Una sola regola per i sotto-muscoli** toglie i capi del bicipite, il petto basso come principale e l'adduttore lungo alle macchine, e chiede invece di separare i capi del bicipite femorale.
5. **Le righe gemelle discordi** sono l'errore più dannoso per l'utente, perché mandano il volume dello stesso gesto in gruppi diversi.
6. **Gli incerti sono quasi tutti esercizi mai studiati** (macchine, kettlebell, esercizi globali, varianti del core), non casi in cui le prove si contraddicono.

## 3. Verifica esercizio per esercizio, per gruppo muscolare

Per ogni gruppo sono elencati i numeri delle righe corrette; tutte le altre righe, con la correzione proposta, sono nella tabella del capitolo 8. Il commento spiega le prove che decidono.

### A. Petto (26 righe)

**Corrette:** 1, 2, 3, 7, 9, 87, 88, 89, 90, 92, 93, 95, 96, 100, 101, 103.

Il gran pettorale come principale di panche, croci e push-up non è in discussione; il problema è la porzione. A 30° di inclinazione il fascio alto ha il picco di EMG, e oltre i 45° prende il sopravvento il deltoide anteriore [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]. La meta-analisi di 23 studi frena: la piana attiva lo sternale molto più dell'inclinata (SMD 1,80), ma l'inclinata non alza in modo significativo il fascio alto, e la declinata aumenta lo sternale, non il costale [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]]. Quindi «petto alto» regge solo per le spinte a circa 30°, con prova moderata, mentre «petto basso» non regge come principale in nessuna riga. Lo studio che trova croci e panca uguali in tutte le zone misura siti mediali e laterali, non alti e bassi, e non decide la questione [[dumbbell-bench-press-and-dumbbell-fly-elicit-journal-of-strength-conditioning-re]]. Il pullover con manubrio (#102) resta al petto: nel pullover libero il pettorale supera il dorsale all'EMG normalizzata [[effects-of-the-pullover-exercise-on-the-pectoralis-major-and-latissimus-dorsi-mu]].

### B. Spalle (30 righe)

**Corrette:** 20, 21, 22, 26, 28, 127, 129, 131, 132, 133, 139, 140, 249.

Le alzate laterali sono l'unico esercizio di spalla con crescita misurata: con manubri e con cavi il deltoide laterale cresce del 3,3-4,6% in persone allenate, senza differenze tra gli attrezzi [[frontiers-dumbbell-versus-cable-lateral-raises-for-lateral-deltoid-hypertrophy-a]]. La rotazione dell'omero sposta però il lavoro tra i capi: ruotato in fuori domina l'anteriore (~80%), ruotato in dentro il posteriore (~85%) [[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-2]]. Le spinte sopra la testa restano al deltoide anteriore. Il laterale lavora molto, soprattutto nella spinta dietro la nuca [[frontiers-front-vs-back-and-barbell-vs-machine-overhead-press-an-electromyograph]], ma senza crescita misurata la sua promozione a co-principale resta facoltativa. Le righe da correggere sono quasi tutte di dati: l'etichetta della cuffia e l'Extrarotazione (#143), dove il motore è l'infraspinato [[selective-activation-of-the-infraspinatus-during-various-shoulder-external-rotat]]. Face pull, landmine press, Turkish get-up e battle rope non hanno studi diretti.

### C. Dorsali, oggi «Schiena» (28 righe)

**Corrette:** 10, 11, 12, 13, 14, 15, 16, 17, 37, 104, 105, 106, 107, 108, 109, 110, 111, 113, 115, 117, 118, 119, 248.

Nessuno studio di crescita esiste per dorsale, trapezio o romboidi. Il gran dorsale resta principale di lat machine, trazioni e rematori: nelle tirate lavora più del bicipite [[calculating-set-volume-for-the-limb-muscles-with-the-performance-of-multi-joint]], e la presa prona lo attiva più della supina a ogni larghezza [[grip-width-and-forearm-orientation-effects-on-journal-of-strength-and-conditioni]]. La tesi del trapezio medio ha un argomento serio: confrontando lo stesso muscolo tra otto esercizi, il trapezio medio ha i valori più alti proprio nei rematori, il dorsale nelle trazioni [[electromyographic-analysis-of-the-back-muscles-during-various-back-exercises]]. Basta per tenere trapezio medio e romboidi come primi secondari dei rematori a presa prona (#13, #17, #110, già così), non per farne co-principali senza crescita misurata. Nei rematori a petto appoggiato o alla macchina decide l'apertura dei gomiti, che il database non indica.

### D. Trapezio e romboidi (4 righe), dentato (4 righe)

**Corrette:** 19, 123, 124, 125; 50, 51, 172.

La scrollata dà l'attivazione più alta del trapezio alto [[intramuscular-activation-of-scapular-stabilizing-muscles-during-shrug-exercise-a]]. Il dentato è massimo nel push-up plus e nel push-up inclinato [[shoulder-electromyography-activity-during-push-up-variations-a-scoping-review-ka]]. Il «Serratus al cavo» (#171) è incerto solo perché il nome non dice il gesto.

### E. Bicipiti, compreso il gruppo «Brachiale» (19 righe)

**Corrette:** 30, 36, 144, 145, 146, 147, 148, 149, 152.

Nessuno studio misura separatamente capo lungo e capo breve. Lo studio con RM più preciso confronta curl inclinato e Scott: l'inclinato fa crescere un po' di più il bicipite (+22,1% contro +18,9%), lo Scott il brachiale (+21,1% contro +17,1%) e il brachioradiale (+17,6% contro +13,5%), con crescita totale uguale [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]]. Tre studi che usano lo stesso profilo di resistenza non trovano differenze tra spalla flessa ed estesa [[comparison-between-shoulder-flexed-and-extended-positions-in-elbow-flexion-res-2]] [[frontiers-the-effects-of-shoulder-extension-angle-on-elbow-flexor-hypertrophy-in]]. Le due serie di studi non si contraddicono: la posizione della spalla sposta pochi punti di crescita tra muscoli diversi, non tra i capi dello stesso muscolo. Le 6 righe con un capo tornano a «bicipiti»; nello Scott il brachiale cresce quanto il bicipite e diventa co-principale. Gli hammer curl restano incerti: il brachiale non si misura con l'EMG di superficie e nessuna RM ha studiato la presa neutra.

### F. Tricipiti (19 righe)

**Corrette:** 38, 39, 40, 41, 44, 155, 156, 157, 158, 159, 160, 161, 162, 164, 165.

Qui c'è la prova di sotto-muscolo più forte del braccio: con il braccio sopra la testa il capo lungo cresce del 28,5% contro il 19,6% a braccio neutro [[final_report_muscle-taxonomy-exercise-emg-c4d762]]. Push-up stretto, kickback e dip sono gli esercizi con l'EMG del tricipite più alta [[electromyographic-analysis-of-the-triceps-brachii-muscle-during-a-variety-of-tri]], e nel dip alla panca prevale il tricipite [[bench-bar-and-ring-dips-do-kinematics-and-muscle-activity-differ]]. Restano da sistemare un'etichetta (#42) e il «petto basso» nei dip (#43, #163). La panca presa stretta (#45) è incerta perché in panca pettorale e tricipite hanno EMG simile [[a-systematic-review-of-surface-electromyography-analyses-of-the-bench-press-move]].

### G. Avambracci (8 righe)

**Corrette:** 46, 47, 49, 166, 169.

Non esiste alcuno studio di crescita sugli avambracci. Per flessione ed estensione del polso basta l'anatomia; reverse curl, wrist roller e appeso alla sbarra restano incerti.

### H. Addome (23 righe) e lombari (4 righe)

**Corrette:** 52, 55, 56, 170, 173, 175, 179, 180, 185, 186; 189.

Per il tronco ci sono solo dati EMG. La revisione sistematica dà il retto dell'addome all'81% MVIC nel curl-up e al 78% nel plank, ma intorno al 21% nei sollevamenti delle gambe, dove il carico è dei flessori dell'anca [[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]. Retto alto e retto basso si attivano allo stesso modo (69,6% contro 67,1%), quindi non si separano [[electromyographic-comparison-of-a-variety-of-abdominal-exercises-to-the-traditio]]. Nel plank laterale il retto è al 5,7-6,8% MVIC e l'obliquo esterno al 12-15% [[electromyographic-analysis-of-abdominal-muscle-activation-during-side-bridge-var]]. Le iperestensioni (#58, #190) sono il caso più discusso. Con la schiena neutra, come chiede la descrizione, la colonna resta ferma e il movimento è un'estensione d'anca; l'estensione d'anca a 45° è l'esercizio che attiva di più i femorali lunghi [[impact-of-exercise-selection-on-hamstring-muscle-activation-british-journal-of-s]]. Mancano però misure di crescita, quindi restano incerte: se FitSup vuole davvero la schiena neutra, diventano «Femorali + Glutei».

### I. Glutei (25 righe)

**Corrette:** 75, 77, 78, 188, 216, 217, 218, 219, 220, 221, 225.

L'hip thrust fa crescere il grande gluteo in RM quanto lo squat [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]. Aggiunto a leg press e stacco a gambe tese lo porta da +6,0% a +9,3%, anche se quel gruppo faceva più serie [[addition-of-the-barbell-hip-thrust-elicits-greater-increases-in-gluteus-maximus]]. Il primo studio lo chiamava «discordante»; con due studi di crescita è una prova forte. Il medio gluteo nelle abduzioni è confermato dall'EMG con elettrodi ad ago [[rehabilitation-exercises-for-the-gluteus-medius-muscle-segments-an-electromyogra]]. Il pull-through al cavo resta ai glutei anche se lo stacco rumeno è ai femorali: il cavo carica l'anca vicino all'estensione completa, dove lavora il gluteo. Stacchi, clean e snatch restano «Glutei» per il momento d'anca, ma senza dati di crescita sono incerti.

### J. Quadricipiti (30 righe)

**Corrette:** 66, 67, 198, 199, 200, 202, 204, 212, 241, 245, 247.

È il gruppo con più crescita misurata, e la crescita corregge il database in tre punti. Il meccanismo va spiegato, perché decide molte righe.

- **Leg press, RM, una gamba per condizione, 12 settimane.** Il grande gluteo cresce del 15,4%: il gruppo dei glutei guadagna 147 cm³, più dei 84 cm³ dell'intero quadricipite. Il grande adduttore cresce del 6,2% (+35 cm³), quanto il vasto laterale (+36 cm³). Il retto femorale cresce dell'1,1%, non significativo, contro il 13,2% della leg extension, mentre i vasti crescono in modo simile con i due esercizi (+5,0-7,2% contro +4,4-6,2%) [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]].
- **Squat completo contro mezzo squat, RM, 10 settimane.** Nello squat completo crescono adduttori (+6,2%) e grande gluteo (+6,7%); nel mezzo squat solo +2,7% e +2,2%. Retto femorale e femorali non cambiano in nessuno dei due [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]].
- **Perché il retto femorale non cresce.** Attraversa anca e ginocchio. Quando l'anca si estende insieme al ginocchio, la sua azione all'anca contrasta quella al ginocchio e il muscolo viene quasi «spento» [[unique-activation-of-the-quadriceps-femoris-during-single-and-multi-joint-exerci]].

Ne seguono tre regole. Grande gluteo e grande adduttore diventano co-principali negli squat profondi con carico e nella leg press, non negli squat leggeri o al Smith; il belt squat resta incerto perché una versione a 90° di ginocchio non ha fatto crescere il gluteo [[frontiers-the-impact-of-resistance-training-on-gluteus-maximus-hypertrophy-a-sys]]. Il retto femorale esce dai secondari degli esercizi multi-articolari. Nella leg extension i vasti diventano co-principali. Gli affondi seguono una sola regola: Quadricipiti › vasti, con il grande gluteo primo secondario; il passo lungo alza il lavoro del gluteo [[effects-of-step-length-and-stride-variation-during-forward-lunges-on-lower-extre]], ma senza crescita misurata non diventa co-principale.

### K. Femorali (13 righe)

**Corrette:** 59, 69, 70, 71, 73, 206, 208, 209, 210, 213.

Il semitendinoso come sotto-muscolo di tutti i leg curl e del Nordic è confermato dalla RM. Da seduti cresce di più tutto il gruppo (+14% contro +9%), e la differenza sta nei muscoli biarticolari [[greater-hamstrings-muscle-hypertrophy-but-similar-medicine-science-in-sports-exe]]. Il Nordic fa crescere soprattutto semitendinoso e capo breve [[hamstring-muscle-architecture-and-microstructure-changes-following-nordic-hamstr]], mentre il curl ad anca flessa fa crescere il capo lungo del bicipite femorale del 19% contro il 5% [[hamstrings-hypertrophy-is-specific-to-the-medicine-science-in-sports-exercise]]. Lo studio contrario di Zebis («il leg curl allena il bicipite femorale») usa la sola EMG su 16 atlete e un curl a pancia in su, diverso dalla macchina del #70: perde contro quattro studi di crescita [[kettlebell-swing-targets-semitendinosus-and-supine-leg-curl-targets-biceps-femor]]. Lo stacco rumeno fa crescere i femorali del 10% circa, quanto il Nordic [[hamstrings-muscle-architecture-and-morphology-medicine-science-in-sports-exercis]]. Lo stacco a gambe tese (#72) ha la descrizione al contrario: rispetto al rumeno eccita di più il grande gluteo e meno il semitendinoso [[an-electromyographic-analysis-of-romanian-step-romanian-and-stiff-leg-deadlift-i]].

### L. Adduttori (7), polpacci (9) e tibiali (1)

**Corrette:** 230, 231; 83, 84, 85, 232, 233, 234, 235, 236.

Il grande adduttore lavora come estensore d'anca a ogni angolo, l'adduttore lungo soprattutto quando l'anca flette partendo da estesa [[effect-of-hip-angle-on-neuromuscular-activation-of-the-adductor-longus-and-adduc]]. Lo squeeze con pallone attiva l'adduttore lungo più del Copenhagen [[adductor-longus-activation-during-two-common-hip-adduction-exercises-british-jou]]: è corretto come adduttore lungo, mentre Copenhagen, cavi ed elastico vanno al gruppo intero. Nei polpacci il calf in piedi fa crescere il gastrocnemio molto più del calf seduto, e il soleo cresce poco e in modo simile nei due [[final_report_muscle-taxonomy-exercise-emg-c4d762]]: i calf seduti restano al soleo con questa nota. Il Tibialis raise (#86) va solo spostato nel gruppo Tibiali.

## 4. Errori evidenti

Sono gli errori che non dipendono da come si definisce «principale»: si correggono comunque, e quasi tutti costano una sola modifica.

| Errore | Righe | Correzione |
|---|---|---|
| Stesso gesto, principale diverso: affondo indietro | #76 Glutei, #247 e #198 Quadricipiti | Tutti Quadricipiti › vasti |
| Stesso gesto, principale diverso: step-up | #79 Glutei, #204 Quadricipiti | Entrambi Quadricipiti › vasti |
| Due «Dip alle parallele» con principali diversi e petto basso senza prove | #8, #43 | #8 Petto senza porzione; nomi «busto inclinato / busto dritto» |
| Pullover: due righe identiche, stesso nome con principali opposti | #18 = #106; #102 contro #122 | Unire #18 e #106; nome con attrezzo e muscolo |
| Curl concentrato con due codici | #36 bicipiti, #151 bic_breve | Entrambi «bicipiti» |
| «Rematore alto al cavo» con gli stessi codici del Face pull | #141, #27 | Unire o distinguere |
| Codice `cuffia` stampato «Deltoidi posteriori» | 23, 24, 25, 134, 135, 136, 238, 250 | Una sola modifica: «Cuffia dei rotatori» |
| Gruppo sbagliato o fuori tassonomia | #143 «Deltoidi posteriori», #86 «Altro», #35, #153, #154 «Brachiale» | Cuffia; Tibiali; Bicipiti › brachiale |
| Etichetta che contraddice il codice | #42 «Tricipiti» con tri_lungo | «Tricipiti (capo lungo)» come #41 |
| Codice contato due volte (1,5 serie invece di 1) | #53, #176, #177, #178 ileopsoas; #102 gran dorsale | Toglierlo dai secondari |
| Descrizione al contrario | #72 «più femorali» | «Più glutei, meno semitendinoso del rumeno» |
| Descrizioni non provate | #64 «piedi alti = glutei», #61 «i piedi cambiano il muscolo», #4 «30-45°», #18 «isola il dorsale» | Togliere; «circa 30°» |

Le righe gemelle sono l'errore più dannoso, perché lo stesso gesto manda il volume in gruppi diversi e falsa il bilanciamento della scheda. L'etichetta della cuffia è il più facile: è un errore di mappatura, non di scienza, e non va corretto aggiungendo il deltoide posteriore. Due cose invece non sono errori: gli id di gruppo usati come sotto-muscolo, che indicano «tutto il muscolo», e le vecchie etichette come «Schiena» o «Deltoidi anteriori», che dipendono da una migrazione mai fatta (capitolo 7).

## 5. Secondari mancanti o superflui

I secondari sono i muscoli che aiutano. Se ce ne sono troppi l'app conta volume che non serve; se ne mancano, sottostima un muscolo che lavora davvero.

### A. Superflui

- **Vasti nell'hip thrust** (#74, #214, #215). È il caso più istruttivo: EMG alta, crescita quasi nulla della coscia [[a-comparison-of-gluteus-maximus-biceps-femoris-and-vastus-lateralis-electromyogr]].
- **Retto femorale** nei multi-articolari (#61, #64, #196, #203): non cresce con squat e leg press.
- **Soleo negli squat** (#62, #63, #191, #192, #193, #201): nessuna prova di crescita né di lavoro rilevante.
- **Capi del bicipite come secondari** (#31-#34, #150, #151): sono lo stesso muscolo del principale.
- **Stabilizzatori scritti come sinergisti:** deltoide anteriore nel curl EZ (#29), bicipite nelle tirate al mento (#126, #137), retto dell'addome nel front squat (#63), medio gluteo nel Pallof press (#57), grande gluteo alla macchina adduttori (#80).
- **Porzioni senza dati:** petto alto nello Svend press (#97), petto basso nei dip (#43, #163).
- **Doppioni:** ileopsoas nei sollevamenti delle gambe e gran dorsale nel pullover, già in «altri principali».

Un falso secondario mancante non va corretto: il deltoide posteriore nelle alzate laterali. Il testo dice «Deltoidi posteriori» solo per l'errore di etichetta della cuffia, e aggiungerlo darebbe volume a un capo che non ha crescita misurata.

### B. Mancanti

- **Co-principali sostenuti dalla crescita:** grande gluteo e grande adduttore negli squat profondi e nella leg press (#61-#64, #82, #196); vasti nella leg extension (#65, #197); brachiale nel curl alla Scott (#34).
- **Secondari veri assenti:** grande adduttore nella leg press a un piede (#196) e nel Copenhagen (#81); brachioradiale nei curl con il braccio dietro (#31, #32, #150); retto femorale nel crunch inverso (#174); ileopsoas nel dead bug (#183); dentato anteriore nel push-up inclinato (#99) e nella Y raise (#138); trapezio alto nella shoulder press alla macchina (#128).
- **Co-principali solo facoltativi** (EMG senza crescita, grado debole): deltoide laterale nelle spinte sopra la testa, trapezio medio e romboidi nei rematori a presa prona, trapezio alto nelle tirate al mento, trapezio basso nella Y raise, tricipiti nel dip alle parallele, grande gluteo negli affondi e nello stacco rumeno a una gamba.

## 6. Nomi ambigui

Il nome è il primo filtro dell'utente: se è ambiguo, si sceglie un esercizio per un muscolo e l'app conta il volume su un altro.

| Righe | Problema | Nome proposto |
|---|---|---|
| 44, 161 / 78, 219 | «Kickback» indica un esercizio per i tricipiti e uno per i glutei | «Kickback tricipiti ai cavi / manubrio»; «Kickback glutei ai cavi / alla macchina» |
| 8 / 43 | Due «Dip alle parallele» | «… busto inclinato» / «… busto dritto» |
| 18, 106 / 102, 122 | «Pullover» con principali opposti; 18 e 106 uguali | Tenere «Pulldown a braccia tese»; «Pullover manubrio (petto)» |
| 58, 190 / 188, 226 | Iperestensioni, back extension e reverse hyper si confondono; il #226 è un kickback | «Iperestensioni a 45° (corpo libero / con peso)»; #226 «Kickback glutei a busto inclinato» |
| 1, 4 | «Chest manubri» non dice la panca; «45°» contraddice i 30° | «Panca piana manubri», «Panca inclinata manubri (30°)» |
| 77, 217 / 74 | Glute bridge e hip thrust: l'appoggio non è nel nome | Precisare «schiena a terra» o «schiena sulla panca» |
| 141 / 27 | «Rematore alto» si confonde con face pull e tirata al mento | Unire, oppure «Rematore alto al cavo, gomiti larghi» |
| 53, 178 | «Sedia romana» indica anche la panca delle iperestensioni | «Leg raise a terra»; «Knee raise alla sedia verticale» |
| 75 / 80 | «Abductor» e «Adductor machine» quasi uguali | «Macchina abduttori» / «Macchina adduttori» |
| 42 | «French press» indica spesso lo skull breaker | «Estensione sopra la testa con manubrio» |
| 192 / 193 | Lo stesso gesto | «Goblet squat (manubrio / kettlebell)» |
| 135 | Su un fianco o prono? | «Alzata laterale sdraiato su un fianco» |
| 86, 237, 186 | Inglese o poco chiari | «Sollevamento delle punte (tibiale)», «Saltelli sulle punte», «Crunch bicicletta» |

## 7. Dove il primo studio va rivisto

Il primo studio ha costruito la tassonomia e quasi tutte le sue scelte reggono. Le revisioni sono di due tipi diversi e vanno tenute separate: decisioni giuste mai arrivate al database, e regole che le prove nuove cambiano.

### A. Decisioni del primo studio mai applicate

Il primo studio proponeva 27 cambi [[final_report_muscle-taxonomy-exercise-emg-c4d762]]. Confrontandoli riga per riga con il database, 19 sono stati applicati, 7 no e 1 a metà.

- **I capi del bicipite** (#31-#34, #150, #151). Il primo studio li aveva tolti; nel database sono tornati come «enfasi» senza prove nuove.
- **Il Tibialis raise** (#86), ancora in «Altro».
- **L'Extrarotazione** (#143), a metà: sotto-muscolo cuffia, ma gruppo ancora «Deltoidi posteriori».
- **La migrazione dalle 24 vecchie etichette ai 17 gruppi.** Nella colonna del muscolo compaiono ancora «Schiena», «Deltoidi anteriori», «Petto alto», «Brachiale», «Altro». Gli errori dei #42, #86 e #143 nascono da qui.
- **Il campo co-principale:** applicato solo a leg raise e pullover, e copiando il codice anche tra i secondari, contro la regola del volume dello stesso studio.

### B. Regole da cambiare alla luce delle prove

| Regola del primo studio | Revisione | Grado |
|---|---|---|
| «Principale» = motore primario, inteso come momento articolare | Prima la crescita misurata, poi il momento articolare | moderata |
| Grande gluteo e grande adduttore solo secondari in squat e leg press | Co-principali negli squat profondi e nella leg press | moderata (gluteo), debole-moderata (adduttore) |
| Leg extension: retto femorale principale, vasti secondari | Vasti co-principali; retto femorale resta il sotto-muscolo | moderata |
| Hip thrust «discordante» | Grande gluteo con prova forte (due studi di crescita) | forte |
| Femorali con un solo bicipite femorale | Dividerlo in capo lungo e capo breve (da 43 a 44 sotto-muscoli), oppure una nota nei leg curl | moderata |
| Stacco rumeno «debole» | «Moderata»: una prova di crescita | moderata |
| Curl inclinato e Scott «discordanti» | Non discordanti: misurano cose diverse | moderata |
| Copenhagen all'adduttore lungo | Tutto il gruppo degli adduttori | moderata |
| Panca inclinata «forte» e «30-45°» | «Moderata» e circa 30° | moderata |
| Dip alle parallele al petto basso | Petto senza porzione | debole |
| Rematori a gomiti larghi: trapezio medio co-principale | Solo primo secondario finché manca la crescita | debole |
| Calf in piedi meglio del seduto attribuito a Kassiano 2023 | Il dato è di Kinoshita/Maeo 2023 | correzione di fonte |

Il bicipite femorale merita una nota. È l'unico caso in cui la regola del primo studio («sotto-muscolo solo dove le prove separano le porzioni») chiede più dettaglio invece di meno: la RM separa i due capi per esercizio, con il capo lungo che cresce nel curl da seduti e il capo breve nel Nordic.

### C. Regole confermate

Restano valide: il sotto-muscolo solo dove le prove separano le porzioni, il capo lungo del tricipite sopra la testa, il gastrocnemio nei calf in piedi, il retto dell'addome senza divisione alto/basso, il semitendinoso in tutti i curl, la rimozione dei capi del bicipite e i pesi del volume (1 ai principali, ½ ai secondari).

### D. Che cosa aspettarsi nei prossimi anni

Quasi tutte le correzioni forti di questo studio vengono da risonanze del 2019-2026 sull'arto inferiore. Le zone con più righe deboli, cioè rematori, spalle, core e adduttori, sono proprio quelle senza studi di crescita, ed è lì che arriverà la prossima ondata di ricerche. Il database dovrebbe quindi salvare per ogni riga grado e fonte, così una nuova RM sui rematori o sugli affondi aggiorna in blocco tutte le righe meccanicamente uguali. Le promozioni basate sulla sola EMG vanno trattate come reversibili: la ricerca recente ha già ridimensionato l'EMG più di una volta, con l'hip thrust e con i capi del bicipite. La direzione probabile è meno sotto-muscoli nella parte alta del corpo e più co-principali in quella bassa.

## 8. Tabella completa delle correzioni proposte

La tabella elenca tutte le 109 righe da correggere (56) o incerte (53), in ordine di priorità e poi di numero. «Attuale» riporta solo i campi che cambiano: gruppo › sotto-muscolo; «altri» = altri principali; «sec.» = sotto-muscoli secondari. «—» nella fonte indica che non esiste uno studio diretto e la proposta viene da anatomia o analogia.

|Pr.|#|Esercizio|Attuale|Verdetto|Correzione proposta|Grado|Fonte|
|---|---|---|---|---|---|---|---|
|P1|8|Dip alle parallele|Petto basso › petto_basso|correggere|Petto › petto (tutto); nome «busto inclinato»|debole|[[bench-bar-and-ring-dips-do-kinematics-and-muscle-activity-differ]]|
|P1|18|Pullover ai cavi|Schiena › gran_dorsale; sec. petto_medio; «isola il dorsale»|correggere|Unire al #106; petto senza porzione; togliere «isola il dorsale»|moderata|[[effects-of-the-pullover-exercise-on-the-pectoralis-major-and-latissimus-dorsi-mu]]|
|P1|23|Lateral raises|testo: cuffia stampata «Deltoidi posteriori»|correggere|Etichetta «Cuffia dei rotatori»; non aggiungere delt_post|forte|[[final_report_muscle-taxonomy-exercise-emg-c4d762]]|
|P1|24|Alzate laterali ai cavi|come #23|correggere|come #23|forte|[[frontiers-dumbbell-versus-cable-lateral-raises-for-lateral-deltoid-hypertrophy-a]]|
|P1|25|Lateral machine|come #23|correggere|come #23; nome «Alzate laterali alla macchina»|forte|[[final_report_muscle-taxonomy-exercise-emg-c4d762]]|
|P1|31|Curl su panca inclinata|Bicipiti (capo lungo) › bic_lungo; sec. bic_breve, brachiale|correggere|Bicipiti › bicipiti; sec. brachiale, brachioradiale|moderata|[[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]]|
|P1|32|Bayesian curl ai cavi|Bicipiti (capo lungo) › bic_lungo|correggere|come #31|moderata|[[comparison-between-shoulder-flexed-and-extended-positions-in-elbow-flexion-res-2]]|
|P1|33|Spider curl|Bicipiti (capo breve) › bic_breve|correggere|Bicipiti › bicipiti; sec. brachiale, brachioradiale|moderata|[[frontiers-the-effects-of-shoulder-extension-angle-on-elbow-flexor-hypertrophy-in]]|
|P1|34|Curl alla Scott|Bicipiti (capo breve) › bic_breve|correggere|Bicipiti › bicipiti; brachiale in «altri»; sec. brachioradiale|moderata|[[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]]|
|P1|35|Hammer curl|Brachiale › brachiale|incerto|Gruppo Bicipiti › brachiale; muscolo da confermare|debole|[[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]]|
|P1|42|French press manubrio|etichetta «Tricipiti», codice tri_lungo|correggere|Etichetta «Tricipiti (capo lungo)»|forte|[[final_report_muscle-taxonomy-exercise-emg-c4d762]]|
|P1|43|Dip alle parallele (tricipiti)|sec. petto_basso, delt_ant|correggere|Petto senza porzione; nome «busto dritto»|moderata|[[electromyographic-analysis-of-the-triceps-brachii-muscle-during-a-variety-of-tri]]|
|P1|53|Leg raises|altri ileopsoas; sec. ileopsoas, retto_femorale, obliqui|correggere|Togliere ileopsoas dai secondari|forte|[[final_report_muscle-taxonomy-exercise-emg-c4d762]]|
|P1|72|Stacco a gambe tese|descrizione «più femorali»|correggere|«Più glutei, meno semitendinoso del rumeno»|moderata|[[an-electromyographic-analysis-of-romanian-step-romanian-and-stiff-leg-deadlift-i]]|
|P1|76|Affondi indietro|Glutei › gluteo_grande; sec. vasti|correggere|Quadricipiti › vasti; gluteo_grande primo secondario|moderata|[[comparative-analysis-of-quadriceps-electromyography-during-bodyweight-strength-e]]|
|P1|79|Step-up|Glutei › gluteo_grande; sec. vasti|correggere|come #76 (uguale al #204)|moderata|[[comparison-of-thigh-muscle-activations-in-single-leg-exercises-bench-squat-step]]|
|P1|86|Tibialis raise|Altro › tibiale_ant|correggere|Gruppo Tibiali|forte|[[final_report_muscle-taxonomy-exercise-emg-c4d762]]|
|P1|102|Pullover manubrio|altri gran_dorsale; sec. gran_dorsale|correggere|Togliere gran_dorsale dai secondari|forte|[[effects-of-the-pullover-exercise-on-the-pectoralis-major-and-latissimus-dorsi-mu]]|
|P1|134|Alzate laterali sedute|come #23|correggere|come #23|forte|[[final_report_muscle-taxonomy-exercise-emg-c4d762]]|
|P1|136|Alzate laterali con elastico|come #23|correggere|come #23|forte|[[final_report_muscle-taxonomy-exercise-emg-c4d762]]|
|P1|141|Rematore alto al cavo|codici uguali al #27|incerto|Unire al #27 o distinguere nome e descrizione|debole|—|
|P1|143|Extrarotazione ai cavi|Deltoidi posteriori › cuffia|correggere|Gruppo Spalle › Cuffia dei rotatori|moderata|[[selective-activation-of-the-infraspinatus-during-various-shoulder-external-rotat]]|
|P1|150|Drag curl|Bicipiti (capo lungo) › bic_lungo|correggere|come #31|moderata|[[similar-regional-hypertrophy-of-the-elbow-flexor-muscles-in-response-to-low-load]]|
|P1|151|Curl concentrato al cavo|Bicipiti (capo breve) › bic_breve|correggere|Bicipiti › bicipiti, come il #36|moderata|[[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]]|
|P1|153|Hammer curl alla corda|Brachiale › brachiale|incerto|come #35|debole|[[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]]|
|P1|154|Cross body hammer curl|Brachiale › brachiale|incerto|come #35|debole|[[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]]|
|P1|176|Hanging knee raise|altri ileopsoas; sec. ileopsoas|correggere|come #53|forte|[[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]|
|P1|177|Toes to bar|altri ileopsoas; sec. ileopsoas|correggere|come #53|forte|[[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]|
|P1|178|Leg raises alla sedia romana|altri ileopsoas; sec. ileopsoas|correggere|come #53|forte|[[final_report_muscle-taxonomy-exercise-emg-c4d762]]|
|P2|61|Hack squat|sec. gluteo_grande, grande_adduttore, retto_femorale|correggere|Gluteo_grande e grande_adduttore in «altri»; togliere retto_femorale e «i piedi cambiano il muscolo»|moderata|[[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]]|
|P2|62|Squat bilanciere|sec. gluteo_grande, grande_adduttore, soleo, erettori|correggere|Gluteo_grande e grande_adduttore in «altri» (almeno al parallelo); togliere soleo|moderata|[[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]]|
|P2|63|Front squat|sec. come #62 più retto_addome|correggere|come #62; togliere anche retto_addome|moderata|[[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]|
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
|P3|29|Curl bilanciere EZ|sec. delt_ant|correggere|Togliere delt_ant (assente negli altri curl)|debole|[[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]]|
|P3|45|Panca presa stretta|Tricipiti; sec. petto_medio|incerto|Petto possibile co-principale|debole|[[a-systematic-review-of-surface-electromyography-analyses-of-the-bench-press-move]]|
|P3|48|Reverse curl|Avambracci › brachioradiale|incerto|Tenere per convenzione|debole|—|
|P3|54|Dragon flag|Addome › retto_addome|incerto|Tenere; analogia con l'ab wheel|debole|[[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]|
|P3|57|Pallof press|sec. gluteo_medio|correggere|Togliere gluteo_medio|debole|—|
|P3|58|Hyperext|Lombari › erettori; sec. femorali, gluteo_grande|incerto|Gluteo_grande e femorali in «altri»; con schiena neutra Femorali + Glutei|debole|[[impact-of-exercise-selection-on-hamstring-muscle-activation-british-journal-of-s]]|
|P3|60|Superman|Lombari › erettori|incerto|Tenere; nessun dato|debole|—|
|P3|80|Adductor machine|sec. gluteo_grande|correggere|Togliere gluteo_grande|debole|[[joint-torque-and-electromyographic-activity-during-eccentric-exercise-for-hip-ad]]|
|P3|81|Copenhagen plank|Adduttori › adduttore_lungo|correggere|Sotto adduttori (gruppo); aggiungere grande_adduttore|moderata|[[adductor-longus-activation-during-two-common-hip-adduction-exercises-british-jou]]|
|P3|91|Chest press inclinata macchina|Petto alto › petto_alto|incerto|Tenere; angolo della macchina ignoto|debole|[[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]|
|P3|94|Croci manubri panca inclinata|Petto alto › petto_alto|incerto|Tenere come enfasi debole|debole|[[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]|
|P3|97|Svend press|sec. petto_alto|incerto|Togliere petto_alto|debole|—|
|P3|98|Push-up declinati|Petto alto › petto_alto|incerto|Gruppo Petto; petto_alto solo enfasi|debole|[[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]|
|P3|99|Push-up inclinati|Petto basso › petto_basso|correggere|Petto › petto_medio; aggiungere dentato_ant|debole|[[shoulder-electromyography-activity-during-push-up-variations-a-scoping-review-ka]]|
|P3|112|Rematore manubri su panca inclinata|Schiena › gran_dorsale|incerto|Indicare l'apertura dei gomiti|debole|[[electromyographic-analysis-of-the-back-muscles-during-various-back-exercises]]|
|P3|114|Rematore macchina|come #112|incerto|come #112|debole|[[comparación-de-la-actividad-electromiográfica-de-los-músculos-implicados-en-el-r]]|
|P3|116|Seal row|come #112|incerto|come #112|debole|[[technique-or-body-proportions-segment-lengths-execution-variants-and-muscle-acti]]|
|P3|120|Stacco da terra|Glutei › gluteo_grande|incerto|Tenere; nessuna crescita misurata|debole|[[final_report_muscle-taxonomy-exercise-emg-c4d762]]|
|P3|121|Rack pull|Glutei › gluteo_grande|incerto|come #120|debole|[[final_report_muscle-taxonomy-exercise-emg-c4d762]]|
|P3|122|Pullover macchina|Schiena › gran_dorsale|incerto|Tenere; macchina mai misurata|debole|[[syal7537]]|
|P3|126|Tirata al mento con cavo|sec. trap_sup, delt_ant, bicipiti|correggere|Togliere bicipiti; trap_sup co-principale facoltativo|debole|—|
|P3|128|Shoulder press macchina|sec. delt_lat, tricipiti|correggere|Aggiungere trap_sup, come negli altri lenti|debole|[[frontiers-front-vs-back-and-barbell-vs-machine-overhead-press-an-electromyograph]]|
|P3|130|Landmine press|Deltoidi anteriori › delt_ant|incerto|Petto_alto possibile co-principale|debole|[[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]|
|P3|135|Alzate laterali su panca inclinata|Deltoidi laterali › delt_lat|incerto|Precisare la posizione; etichetta cuffia|debole|[[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-2]]|
|P3|137|Tirata al mento manubri|come #126|correggere|come #126|debole|—|
|P3|138|Y raise ai cavi|sec. trap_inf, delt_post|correggere|Aggiungere dentato_ant; trap_inf co-principale facoltativo|debole|[[electromyographic-analysis-of-the-back-muscles-during-various-back-exercises]]|
|P3|142|Face pull con elastico|come #27|incerto|come #27|debole|[[effect-of-hand-position-on-emg-activity-of-the-journal-of-strength-and-condition]]|
|P3|163|Dip alla macchina|sec. petto_basso|correggere|Petto senza porzione|debole|[[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]]|
|P3|167|Wrist roller|Avambracci › flessori_polso|incerto|Estensori_polso possibile co-principale|debole|—|
|P3|168|Appeso alla sbarra|sec. gran_dorsale, trap_inf|incerto|Dorsale e trapezio solo se appeso «attivo»|debole|—|
|P3|171|Serratus al cavo|Dentato › dentato_ant|incerto|Nome che dica il gesto|debole|[[shoulder-electromyography-activity-during-push-up-variations-a-scoping-review-ka]]|
|P3|174|Crunch inverso|sec. obliqui, ileopsoas|correggere|Aggiungere retto_femorale|debole|[[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]|
|P3|181|Plank laterale|sec. quadrato_lombi, trasverso, gluteo_medio, retto_addome|correggere|Gluteo_medio primo; retto_addome ultimo o via|moderata|[[electromyographic-analysis-of-abdominal-muscle-activation-during-side-bridge-var]]|
|P3|182|Hollow hold|Addome › retto_addome|incerto|Tenere; nessun EMG|debole|[[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]|
|P3|183|Dead bug con peso|sec. obliqui, trasverso|correggere|Aggiungere ileopsoas|debole|[[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]|
|P3|184|Mountain climber|Addome › retto_addome|incerto|Ileopsoas possibile co-principale|debole|[[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]|
|P3|187|Plank con tocco della spalla|Addome › obliqui|incerto|Forse retto principale, come nel plank|debole|[[core-muscle-activity-during-physical-fitness-exercises-a-systematic-review]]|
|P3|190|Back extension 45° con peso|come #58|incerto|come #58|debole|[[impact-of-exercise-selection-on-hamstring-muscle-activation-british-journal-of-s]]|
|P3|191|Squat Smith|sec. soleo|correggere|Togliere soleo|debole|[[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]]|
|P3|192|Goblet squat|sec. soleo|correggere|Togliere soleo|debole|[[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]]|
|P3|193|Squat con kettlebell|sec. soleo|correggere|Togliere soleo; valutare unione con #192|debole|[[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]]|
|P3|201|Squat a corpo libero|sec. soleo|correggere|Togliere soleo|debole|[[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]]|
|P3|205|Spanish squat con elastico|sec. retto_femorale|incerto|Retto_femorale possibile co-principale (solo EMG)|debole|[[unique-activation-of-the-quadriceps-femoris-during-single-and-multi-joint-exerci]]|
|P3|207|Stacco rumeno a una gamba|sec. gluteo_grande, gluteo_medio|incerto|Gluteo_grande possibile co-principale (solo EMG)|debole|[[frontiers-effects-of-loading-positions-on-the-activation-of-trunk-and-hip-muscle]]|
|P3|211|Kettlebell swing|Femorali › femorali; sec. gluteo_grande|incerto|Gluteo_grande possibile co-principale|debole|[[kettlebell-swing-targets-semitendinosus-and-supine-leg-curl-targets-biceps-femor]]|
|P3|222|Frog pump|Glutei › gluteo_grande|incerto|Tenere; nessuno studio|debole|—|
|P3|223|Affondi laterali|Glutei › gluteo_grande; sec. vasti, adduttori|incerto|Quadricipiti › vasti; sec. gluteo_grande, grande_adduttore|debole|[[comparison-of-thigh-muscle-activations-in-single-leg-exercises-bench-squat-step]]|
|P3|224|Curtsy lunge|Glutei › gluteo_grande|incerto|come #223|debole|[[hip-muscle-activation-during-the-lunge-single-leg-squat-and-step-up-and-over-exe]]|
|P3|226|Reverse hyper ai cavi|Glutei › gluteo_grande|incerto|È un kickback: unire o rinominare|debole|[[effect-of-load-on-muscle-activity-kinematics-and-force-production-during-the-rev]]|
|P3|227|Adduzioni ai cavi|Adduttori › adduttore_lungo|incerto|Sotto adduttori (gruppo)|debole|[[effect-of-hip-angle-on-neuromuscular-activation-of-the-adductor-longus-and-adduc]]|
|P3|228|Adduzioni con elastico|Adduttori › adduttore_lungo|incerto|come #227|debole|[[joint-torque-and-electromyographic-activity-during-eccentric-exercise-for-hip-ad]]|
|P3|229|Cossack squat con peso|Adduttori › grande_adduttore|incerto|Quadricipiti › vasti; grande_adduttore in «altri»|debole|[[effect-of-hip-angle-on-neuromuscular-activation-of-the-adductor-longus-and-adduc]]|
|P3|237|Saltelli sul posto|Polpacci › polpacci; sec. vasti, gluteo_grande|correggere|Sotto gastrocnemio; togliere vasti e gluteo_grande|debole|[[final_report_muscle-taxonomy-exercise-emg-c4d762]]|
|P3|238|Turkish get-up|Deltoidi anteriori › delt_ant|incerto|Segnarlo «corpo intero»; etichetta cuffia|debole|—|
|P3|239|Kettlebell clean|Glutei › gluteo_grande|incerto|Tenere; analogia con lo swing|debole|[[antagonist-muscle-co-activation-during-kettlebell-single-arm-swing-exercise]]|
|P3|240|Kettlebell snatch|Glutei › gluteo_grande|incerto|come #239|debole|[[antagonist-muscle-co-activation-during-kettlebell-single-arm-swing-exercise]]|
|P3|242|Burpee|Quadricipiti › vasti|incerto|Segnarlo «corpo intero»|debole|—|
|P3|243|Sled push|Quadricipiti › vasti|incerto|«Corpo intero»; gluteo_grande possibile co-principale|debole|—|
|P3|244|Battle rope|Deltoidi anteriori › delt_ant|incerto|«Corpo intero» o condizionamento|debole|—|
|P3|246|Clean con bilanciere|Glutei › gluteo_grande|incerto|Tenere; vasti possibili co-principali|debole|—|
|P3|250|Windmill con kettlebell|Addome › obliqui|incerto|Muscolo da confermare; etichetta cuffia|debole|—|
|P4|4|Chest manubri 45°|Petto alto › petto_alto; «30-45°»|correggere|Descrizione «circa 30°»; nome «Panca inclinata manubri»|moderata|[[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]|

Tutte le altre 141 righe sono corrette: i loro numeri sono elencati per gruppo nel capitolo 3.
