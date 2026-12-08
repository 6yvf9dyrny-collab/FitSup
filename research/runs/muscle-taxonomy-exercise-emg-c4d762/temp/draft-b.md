# FitSup: tassonomia muscolare e mappatura dei 250 esercizi. Quanta granularità si può davvero dimostrare?

**Sintesi esecutiva.** FitSup può e deve avere una tassonomia anatomica granulare: 17 gruppi con capi, fasci e porzioni, cioè petto alto/centrale/basso, tre deltoidi, tre parti del trapezio, capi di bicipite e tricipite, retto femorale e vasti, i tre femorali, grande/medio/piccolo gluteo, adduttori, gastrocnemio e soleo, retto, obliqui e trasverso, erettori. L'anatomia di questi nomi non è in discussione. Diverso è attribuire un capo o un fascio a un singolo esercizio: lì la letteratura regge molto meno di quanto si creda. La tesi di questa bozza è che l'elettromiografia di superficie (sEMG, elettrodi sulla pelle che registrano l'attività elettrica del muscolo sottostante) misura un «coinvolgimento» locale e rumoroso. Non misura la forza prodotta da quel capo né la crescita che ne seguirà. Gli studi con risonanza magnetica o ecografia, gli unici che misurano la crescita, smentiscono l'EMG più spesso di quanto la confermino. La conseguenza pratica è che l'app dovrebbe **mostrare all'utente meno dettaglio di quanto ne contenga il database**. Per default si vede il muscolo intero. Il sotto-muscolo compare solo dove una misura della crescita, o un insieme concorde di prove con biomeccanica coerente, lo giustifica.

Nella proposta attuale (`tools/tassonomia-muscoli.json`: 250 esercizi, 27 cambi rispetto alle etichette attuali, evidenza forte 8 / moderata 114 / debole 113 / discordante 15) **62 esercizi assegnano una porzione interna a un muscolo**: fascio del pettorale, parte del deltoide, capo del tricipite, parte del trapezio. Di questi, **uno solo è «forte»** (overhead extension → capo lungo del tricipite). Solo tre poggiano su dati di crescita e **26 su sola inferenza anatomica**. Le divisioni che reggono sono poche e vanno valorizzate. Sono retto femorale contro vasti, gastrocnemio contro soleo, capo lungo del tricipite nelle estensioni sopra la testa, bicipite contro brachiale/brachioradiale a livello di muscolo, fascio clavicolare nella panca inclinata (con cautela) e deltoide laterale nelle alzate laterali. Il resto va mostrato come «tutto il muscolo».

## 1. Tassonomia muscolare granulare per un'app di palestra

### 1.A Due livelli che non vanno confusi

La difficoltà è tutta qui. La tassonomia (quali parti ha un muscolo) è materia anatomica e stabile: il gran pettorale è «tipicamente composto da una parte clavicolare, sternocostale e addominale». L'attribuzione (quale parte lavora di più in un esercizio) è invece una domanda empirica, e le misure disponibili rispondono male. Le revisioni metodologiche lo dicono esplicitamente. Le conclusioni tratte dal confronto delle ampiezze sEMG tra esercizi «are frequently unsubstantiated and unwarranted» [[interpreting-signal-amplitudes-in-surface-electromyography-studies-in-sport-an-2]]. L'ampiezza sEMG acuta «is not a validated predictor of muscle hypertrophy» [[longing-for-a-longitudinal-proxy-acutely-measured-surface-emg-amplitude-is-not-a]]. Per FitSup il dato deve quindi avere due livelli: anatomia completa nel catalogo, attribuzione al livello più fine *dimostrato* per ogni esercizio.

### 1.B Tassonomia proposta, con il livello attribuibile per esercizio

| Gruppo (app) | Sotto-muscoli nel catalogo | Divisione attribuibile agli esercizi? |
|---|---|---|
| Petto | alto (clavicolare), centrale (sternocostale), basso (addominale) | Solo «alto» nelle spinte inclinate 30-45°, con cautela; basso mai dimostrato |
| Spalle | deltoide anteriore, laterale, posteriore; cuffia dei rotatori | Sì per alzate laterali (laterale) e spinte sopra la testa (anteriore); posteriore incerto |
| Dorsali | gran dorsale, grande rotondo | Gran dorsale sì come muscolo; grande rotondo non separabile in sEMG |
| Trapezio e romboidi | alto, medio, basso; romboidi | Alto nelle scrollate; medio/basso solo in esercizi scapolari specifici; romboidi non misurabili sotto il trapezio |
| Dentato | dentato anteriore | Sì (push-up plus) |
| Bicipiti | capo lungo, capo breve, brachiale | Capi no; bicipite contro brachiale sì (a livello di muscolo) |
| Tricipiti | capo lungo, laterale, mediale | Solo capo lungo nelle estensioni sopra la testa; laterale/mediale no |
| Avambracci | brachioradiale, flessori, estensori di polso | Flessori/estensori sì per i wrist curl; brachioradiale debole |
| Addome | retto, obliqui, trasverso | Retto e obliqui sì; retto alto/basso no; trasverso mai principale |
| Lombari | erettori spinali, quadrato dei lombi | Erettori come muscolo; quadrato non misurabile in superficie |
| Glutei | grande, medio, piccolo | Grande e medio come muscoli; piccolo non misurabile |
| Quadricipiti | retto femorale, vasti | Sì: la divisione più solida del database |
| Femorali | bicipite femorale, semitendinoso, semimembranoso | Parziale: solo nei leg curl (semitendinoso); nelle cerniere no |
| Adduttori | grande adduttore, adduttore lungo/breve | Solo come gruppo, salvo Copenhagen |
| Polpacci | gastrocnemio, soleo | Sì per gastrocnemio (in piedi); mediale/laterale no |
| Tibiali, flessori dell'anca | tibiale anteriore; ileopsoas, TFL | Come muscoli interi |

**Giudizio.** La tassonomia della proposta va mantenuta così com'è: serve per la ricerca, per il filtro «cosa allena questo muscolo» e per la curiosità dell'utente. La colonna di destra va però resa visibile nel dato. Un sotto-muscolo che non è attribuibile agli esercizi non dovrebbe comparire come bersaglio di nessun esercizio.

## 2. Nomi italiani per l'utente e corrispondenze anatomiche

I nomi mostrati devono essere quelli della palestra italiana, con il termine anatomico come dettaglio. La proposta lo fa già bene. Qui suggerisco solo dove il nome rischia di promettere più di quanto la scienza mantenga.

| Nome per l'utente | Nome anatomico (it.) | Inglese / latino | Nota sul nome |
|---|---|---|---|
| Petto alto | Gran pettorale, fascio clavicolare | Pectoralis major, clavicular head | Va bene; da usare solo per le spinte inclinate |
| Petto centrale | Fascio sternocostale | Sternocostal head | Meglio mostrarlo come «Petto» |
| Petto basso | Fascio addominale | Abdominal part | Termine anatomico corretto, senza esercizi con prove; non usarlo come bersaglio |
| Deltoide anteriore / laterale / posteriore | Parte clavicolare / acromiale / spinale | Anterior / lateral / posterior deltoid | «Spalla davanti/laterale/dietro» come alternativa per principianti |
| Gran dorsale | Latissimus dorsi | Latissimus dorsi | «Dorsali» per l'utente |
| Trapezio alto / medio / basso | Parte discendente / trasversa / ascendente | Upper / middle / lower trapezius | Va bene |
| Bicipite capo lungo / breve | Biceps brachii, caput longum / breve | Long / short head | Nel catalogo sì, negli esercizi no |
| Brachiale | Brachialis | Brachialis | Va bene |
| Tricipite capo lungo / laterale / mediale | Triceps brachii | Long / lateral / medial head | Solo il capo lungo è attribuibile |
| Retto femorale / Vasti | Rectus femoris / vastus lateralis, medialis, intermedius | — | «Vasti» va bene come gruppo, senza dividere i singoli vasti |
| Femorali | Bicipite femorale, semitendinoso, semimembranoso | Hamstrings | Va bene |
| Grande / medio / piccolo gluteo | Gluteus maximus / medius / minimus | — | Il piccolo non è misurabile con sEMG |
| Gastrocnemio / Soleo | Gastrocnemius / soleus | — | «Polpaccio» e «soleo (polpaccio profondo)» |
| Retto dell'addome / Obliqui / Trasverso | Rectus / obliquus externus et internus / transversus abdominis | — | Evitare «addominali alti/bassi» |
| Erettori spinali | Ileocostale, lunghissimo, spinale, multifido | Erector spinae | «Lombari» per l'utente |

**Giudizio.** I nomi che preoccupano di più sono «petto basso» e «bicipite capo lungo/breve». Sono anatomicamente corretti, ma nell'app diventano promesse implicite («questo esercizio fa crescere il petto basso») che nessuno studio di crescita sostiene. Vanno lasciati nel catalogo e tolti dalle schede degli esercizi.

## 3. Esercizi di spinta: petto, spalle, tricipiti

### 3.A Petto: l'inclinazione sposta l'EMG, la crescita è quasi uniforme

A favore delle porzioni ci sono prove reali. Con l'HD-EMG (EMG ad alta densità, una griglia di molti elettrodi), il «baricentro» dell'attività si sposta verso il fascio clavicolare passando dalla panca piana a 45° [[nonuniform-excitation-of-the-pectoralis-major-muscle-during-flat-and-inclined-be]]. Il gonfiore acuto misurato in ecografia segue lo stesso schema [[non-uniform-excitation-of-pectoralis-major-induced-by-changes-in-bench-press-inc]]. Il massimo EMG del fascio alto cade intorno a 30° [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]. Ma se si guarda da vicino il quadro si restringe. Lo studio HD-EMG ha 8 soggetti, quello con ecografia 13 e misura gonfiore, non crescita. Con Lauver 2016 il petto alto non differisce tra inclinazioni sull'intera fase concentrica: la differenza (122-124% contro 96-98% della MVIC) compare solo nel tratto 26-50% del movimento [[influence-of-bench-angle-on-upper-extremity-muscular-activation-during-bench-pre]]. Un altro studio vede l'attività cambiare dentro la stessa ripetizione tanto quanto cambia tra panche [[distinct-activation-patterns-of-the-clavicular-and-sternal-regions-of-the-pector]]. Negli atleti di alto livello l'inclinazione non cambia l'EMG del pettorale [[the-effects-of-bench-press-variations-in-competitive-athletes-on-muscle-activity]].

Sul lato della crescita, l'unico RCT con ecografia sul pettorale per fasci (12 settimane di pec deck) trova clavicolare +17/18% e sternocostale +21%. La conclusione degli autori è che i dati «do not support regional hypertrophy» [[pectoralis-clavicular-and-sternocostal-thicknesses-increase-similarly-in-respons]]. Lo studio sulla panca inclinata trova un vantaggio solo in uno dei tre punti misurati (+0,62 cm al secondo spazio intercostale) [[fdnb1158]]. Anche la misura ecografica dello spessore cambia con la sola istruzione data al soggetto (il biofeedback in tempo reale rende uniforme la risposta) [[automated-analysis-of-pectoralis-major-thickness-in-pec-fly-exercises-evolving-f]]: la «regione» è sensibile perfino a come si esegue e si misura.

| Esercizi (esempi dal database) | Principale | Sotto-muscolo da mostrare | Secondari | Evidenza |
|---|---|---|---|---|
| Panca inclinata bilanciere/Smith, Chest manubri 45° | Petto | Petto alto | Deltoide anteriore, tricipiti | Moderata (EMG concorde + 1 ecografia parziale) |
| Panca piana, Chest manubri, Chest press, Push-up, Floor press | Petto | Nessuno (tutto il petto) | Deltoide anteriore, tricipiti | Moderata per il gruppo |
| Panca declinata bilanciere | Petto | Nessuno | Tricipiti | Discordante |
| Croci cavo alto, Dip alle parallele, Push-up inclinati («petto basso») | Petto | Nessuno | Tricipiti, deltoide anteriore | Debole (solo orientamento delle fibre) |
| Croci pec deck, Croci ai cavi, Svend press | Petto | Nessuno | Deltoide anteriore | Debole; crescita uniforme nel pec deck |
| Pullover manubrio | Petto + gran dorsale (co-principali) | Nessuno | Tricipite capo lungo | Discordante |

**Giudizio.** Il petto alto nelle spinte inclinate è l'unica porzione che merita di comparire, e solo come «enfasi». Il «petto basso» assegnato a croci dall'alto, dip e push-up inclinati (3 esercizi nel database) è dedotto dall'orientamento delle fibre e nessuna misura lo conferma. Per le 15 righe «petto centrale» non c'è motivo di mostrare all'utente un fascio diverso dal petto intero.

### 3.B Spalle: il deltoide laterale regge, il posteriore no

Le alzate laterali sono l'attribuzione di porzione più solida della spalla. Nei soggetti allenati il deltoide laterale raggiunge il 30,3% della MVIC nell'alzata laterale e il 27,9% nella spinta sopra la testa, contro il 5% della panca e il 3,4% delle croci [[different-shoulder-exercises-affect-the-activation-of-deltoid-portions-in-resist]]. Nello stesso studio, però, il deltoide *posteriore* registra il 24% nell'alzata laterale, più che in qualunque altro esercizio testato. È un valore difficile da spiegare con la sola anatomia, compatibile con la tecnica o con il cross-talk (il segnale di un muscolo vicino che «contamina» l'elettrodo). Nei bodybuilder basta ruotare l'omero all'interno per spostare il picco su deltoide posteriore, trapezio alto e tricipite [[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-c]]. L'attribuzione dipende quindi da un dettaglio esecutivo che l'app non può controllare. Nella spinta sopra la testa davanti alla testa prevale il deltoide anteriore (ES 1,03), mentre dietro la nuca si sposta verso posteriore, trapezio alto e tricipite [[high-density-surface-electromyography-excitation-in-front-vs-back-overhead-press]]. Il dato più scomodo riguarda l'alzata posteriore con manubri, dove l'attività media è *maggiore nel deltoide laterale* (24,47%) che nel posteriore [[the-effects-of-handgrip-and-range-of-motion-variations-on-muscle-activity-in-dif]].

| Esercizi | Principale | Sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|---|
| Lateral raises, Alzate laterali ai cavi/sedute, Lateral machine | Spalle | Deltoide laterale | Deltoide anteriore e posteriore, trapezio alto | Moderata (EMG; nessun dato di crescita) |
| Military press, Lento avanti, Shoulder press macchina, Arnold, Landmine | Spalle | Deltoide anteriore | Deltoide laterale (vicino), tricipiti | Moderata |
| Alzate frontali | Spalle | Deltoide anteriore | Petto alto | Moderata |
| Reverse fly, Reverse pec deck, Face pull, Rematore alto al cavo | Spalle | Nessuno (deltoidi posteriori e laterali insieme) | Trapezio medio, romboidi, cuffia | Discordante / debole |
| Tirata al mento (presa larga) | Spalle | Deltoide laterale | Trapezio alto | Moderata |
| Extrarotazione ai cavi | Spalle | Cuffia | Deltoide posteriore | Moderata (non forte: solo EMG) |

**Giudizio.** «Deltoide posteriore» come bersaglio dichiarato di 7 esercizi è un'attribuzione basata sull'intenzione dell'esercizio più che sui dati. Proporrei di mostrare «Spalla posteriore e alta schiena» senza capo specifico. L'«extrarotazione ai cavi» classificata «forte» con prove solo EMG va riportata a «moderata», per coerenza con la regola della sezione 8.

### 3.C Tricipiti: un capo dimostrato, due presunti

Qui c'è la prova migliore dell'intero arto superiore. Dodici settimane di estensioni sopra la testa danno al capo lungo una crescita 1,5 volte maggiore che con il braccio lungo il corpo (+28,5% contro +19,6%) [[full-article-triceps-brachii-hypertrophy-is-substantially-greater-after-elbow-ex]]. Lo stesso dato, però, smonta l'attribuzione opposta: anche nel pushdown il capo che cresce di più resta il lungo. L'etichetta «pushdown = capo laterale» non ha quindi base, e il capo mediale, profondo, non è registrabile con elettrodi di superficie.

| Esercizi | Principale | Sotto-muscolo | Evidenza |
|---|---|---|---|
| Overhead extension (cavo) | Tricipiti | Capo lungo | Forte (risonanza) |
| Overhead a un braccio / con elastico, French press | Tricipiti | Capo lungo | Moderata (estrapolazione) |
| Pushdown (corda, barra, inversa, singolo), Kickback, Dip, JM press, Panca presa stretta, Skull breaker | Tricipiti | Nessuno | Moderata per il gruppo; debole per qualsiasi capo |

**Giudizio.** Il database fa già bene a togliere «laterale» e «mediale». Da qui viene la lezione generale: un singolo studio di crescita ben fatto vale più di dieci studi EMG concordi, perché misura la cosa che all'utente interessa.

## 4. Esercizi di tirata: dorsale, trapezio, romboidi, deltoide posteriore, bicipiti, avambracci

### 4.A Dorsale: la presa cambia poco o nulla

È il settore in cui la credenza di palestra è più lontana dai dati. In 40 uomini allenati, sette varianti di lat machine (larghezza e tipo di presa, inclinazione del busto) **non hanno prodotto alcuna differenza** nell'EMG del gran dorsale. Cambiava solo il deltoide posteriore, con presa larga prona e busto inclinato a 30° [[electromyographic-analysis-of-back-muscle-activation-during-lat-pulldown-exercis]]. Nelle trazioni prone e supine il dorsale risulta identico (117-130% della MVIC); con il chin-up aumentano bicipite e pettorale, con il pull-up il trapezio basso [[surface-electromyographic-activation-patterns-and-journal-of-strength-and-condit]]. Valori sopra il 100% della MVIC mostrano peraltro un punto metodologico: la contrazione di riferimento non è un massimo reale, e la normalizzazione cambia la scala da studio a studio. Lo studio classico sulle varianti dei rematori registra solo porzioni isometriche, su una sola zona del dorsale, e gli autori ricordano che esiste «functional differentiation within the latissimus dorsi». Le varianti producono solo «small changes» [[variations-in-muscle-activation-levels-during-traditional-latissimus-dorsi-weigh]].

L'unica regola di classificazione con un minimo di sostegno riguarda i rematori orizzontali. Con presa stretta il dorsale lavora circa il 24% in più. Con presa larga (gomiti aperti) trapezio medio, basso e alto aumentano del 17-19% e il deltoide laterale del 20% [[high-density-surface-electromyography-excitation-of-prime-movers-in-the-narrow-v]]. È però un solo studio con 14 soggetti, e misura uno spostamento di quota, non un'esclusione.

| Esercizi | Principale | Sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|---|
| Lat machine (tutte le prese), Trazioni (tutte), Pulldown | Dorsali | Gran dorsale (come muscolo) | Bicipiti (più con presa supina), trapezio basso | Moderata |
| Rematori con gomiti stretti (manubrio, pulley presa stretta, inverso) | Dorsali | Gran dorsale | Trapezio medio, romboidi, deltoide posteriore, bicipiti | Moderata / debole |
| Rematori con gomiti larghi (Pulley barra larga proposto) | Trapezio medio + gran dorsale (co-principali) | — | Deltoide posteriore/laterale | Debole (1 studio) |
| Pulldown a braccia tese, Pullover ai cavi | Dorsali | Gran dorsale | Tricipite capo lungo | Moderata / debole |

**Giudizio.** Per i 28 esercizi «dorsali» la scelta del gran dorsale come principale è giusta, ma «grande rotondo» e «romboidi» nei secondari sono inferenze anatomiche. I romboidi stanno sotto il trapezio e non sono separabili in superficie. Qui la granularità aggiunge solo parole.

### 4.B Trapezio, romboidi, dentato: buoni rapporti, magnitudini fragili

Gli esercizi scapolari hanno la base più coerente tra le porzioni, perché studi diversi trovano picchi specifici. Scrollate per il trapezio alto; prone row, cobra e lat machine per il basso [[selective-recruitment-of-the-lower-fibers-of-the-trapezius-muscle-pubmed]]. Extrarotazione da sdraiati, flessione da sdraiati, abduzione orizzontale prona ed estensione prona danno rapporti alto/basso e alto/medio favorevoli [[rehabilitation-of-scapular-muscle-balance-ann-m-cools-vincent-dewitte-frederick]]. Ma le fragilità si vedono. Arlotta 2011 riporta picchi in millivolt non normalizzati e schemi diversi tra uomini e donne. Per il rapporto trapezio alto/dentato, Cools 2007 non trova *nessun* esercizio favorevole. La sola correzione cosciente della scapola alza tutte e tre le parti del trapezio senza cambiarne i rapporti [[conscious-correction-of-scapular-orientation-in-overhead-athletes-performing-sel]]. Per il dentato anteriore, il push-up plus in protrazione è coerente tra gli studi, anche se uno di essi conta 10 soggetti [[surface-emg-during-the-push-up-plus-exercise-on-a-stable-support-or-swiss-ball-s]].

**Giudizio.** Trapezio alto per le scrollate e dentato per il push-up plus sono attribuzioni da mostrare. «Trapezio medio» per Kelso shrug e «trapezio basso» per le Y raise sono plausibili ma vanno etichettate come deboli. Il «forte» del push-up plus va ridotto a «moderata»: è una prova di coinvolgimento, non di crescita.

### 4.C Bicipiti e avambracci: muscoli sì, capi no

Il caso più istruttivo dell'intero database. Tre studi di crescita indipendenti non trovano differenze regionali nel bicipite tra spalla flessa ed estesa: preacher contro Bayesian, 15 soggetti, nessuna differenza in nessuna regione [[comparison-between-shoulder-flexed-and-extended-positions-in-elbow-flexion-resis]]; spalla neutra contro estesa, 24 soggetti, Bayes factor a favore dell'ipotesi nulla [[frontiers-the-effects-of-shoulder-extension-angle-on-elbow-flexor-hypertrophy-in]]; curl inclinato contro preacher in 38 donne, interazione gruppo × regione p = 0,367 [[regional-hypertrophy-the-effect-of-exercises-at-long-and-short-muscle-lengths-in]]. Nessuno di questi studi misura i capi lungo e breve separatamente. La differenza dimostrata è tra *muscoli*. Con la risonanza, il curl inclinato fa crescere di più il bicipite (+22,1% contro +18,9%, g = 0,33), il preacher brachiale e brachioradiale, e la crescita totale dei flessori non cambia [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]].

Sul brachioradiale l'EMG contraddice la convenzione. Con presa supina il bicipite sale del 19% rispetto alla prona, e anche il brachioradiale è più attivo in supinazione, non in pronazione, anche se di poco (+5-6%) [[biceps-brachii-and-brachioradialis-excitation-in-biceps-curl-exercise-differen-2]] [[biceps-brachii-and-brachioradialis-excitation-in-biceps-curl-exercise-different]]. Il reverse curl «da brachioradiale» e l'hammer curl «da brachiale» non trovano conferma in questi dati, e il brachiale non è comunque registrabile con elettrodi di superficie.

| Esercizi | Principale | Sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|---|
| Curl bilanciere, EZ, manubri, cavi, macchina, concentrato, drag | Bicipiti | Nessuno | Brachiale, brachioradiale | Moderata / forte per il gruppo |
| Curl inclinato, Bayesian | Bicipiti | Nessuno (bicipite un po' più del brachiale) | Brachiale, brachioradiale | Moderata a livello di muscolo |
| Curl alla Scott, Spider | Bicipiti | Nessuno | Brachiale e brachioradiale in testa ai secondari | Moderata a livello di muscolo |
| Hammer curl, Reverse curl, Zottman | Bicipiti / avambracci | Nessuno | Brachioradiale, brachiale | Discordante |
| Wrist curl / Reverse wrist curl | Avambracci | Flessori / estensori di polso | — | Moderata (anatomia univoca) |

Una nota per il revisore: i «motivi» dei cambi nella proposta citano «Pedrosa 2023 vs 2025». Lo studio con curl inclinato contro preacher presente nelle fonti è Zabaleta-Korta 2023, in cui cresce solo la regione distale con il *preacher*. L'attribuzione va verificata prima di pubblicare il testo.

**Giudizio.** Nel database i capi del bicipite vanno tolti dalle schede (la proposta lo fa già per 19 esercizi). Al loro posto serve un'informazione più utile e dimostrata: «braccio dietro il corpo = più bicipite; braccio davanti = più brachiale».

## 5. Esercizi per gli arti inferiori: quadricipiti, femorali, glutei, adduttori, polpacci

### 5.A Quadricipiti: l'unica divisione regionale replicata

Qui la granularità è dimostrata e va mostrata. Lo squat fa crescere i vasti e non il retto femorale: in 43 soggetti VL, VI e VM crescono del 10,9-18,6% e il retto femorale non cambia [[vastus-lateralis-and-vastus-intermedius-as-predictors-of-quadriceps-femoris-musc]]; lo stesso risultato emerge con l'ecografia [[inhomogeneous-quadriceps-femoris-hypertrophy-in-medicine-science-in-sports-exerc]] e con la risonanza [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]]. All'inverso, l'estensione di ginocchio fa crescere di più il retto femorale [[singlejoint-eccentric-knee-extension-training-preferentially-trains-the-rectus-f]]. In un RCT su soggetti allenati la leg press favorisce il vasto laterale e la leg extension il retto femorale [[exercise-selection-differentially-influences-lower-body-regional-muscle-developm]]. Il limite sta un gradino più in basso: i singoli vasti non si distinguono tra loro, e il modello muscoloscheletrico trova un'attività del quadricipite simile tra squat e leg press [[frontiers-comparison-of-joint-and-muscle-biomechanics-in-maximal-flywheel-squat]]. Anche l'aumento di VL e adduttore lungo nello squat sumo (10 bodybuilder) [[the-activation-of-gluteal-thigh-and-lower-back-muscles-in-different-squat-variat]] non basta per un vasto «bersaglio».

### 5.B Glutei e adduttori: dove l'EMG sbaglia direzione

L'esempio più netto contro l'EMG come guida viene da qui. La revisione sistematica sull'hip thrust (12 studi) trova più EMG del grande gluteo che nello squat [[barbell-hip-thrust-muscular-activation-and-performance-a-systematic-review-pmc]]; lo conferma uno studio su 8 uomini [[comparison-between-back-squat-romanian-deadlift-journal-of-strength-and-conditio]]. Poi l'RCT con risonanza (34 soggetti, 9 settimane) trova una crescita del gluteo **simile**. L'EMG della prima seduta prevedeva la crescita in modo scarso: r = 0,18, −0,03, 0,50 e 0,28 per le regioni bassa, media, alta e per medio + piccolo gluteo. Lo squat ha fatto crescere di più quadricipiti (+3,6 cm²) e adduttori (+2,5 cm²) [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]. Lo squat profondo offre un secondo controesempio. L'EMG del gluteo cala sotto il parallelo, eppure lo squat completo fa crescere gluteo (+6,7%) e adduttori (+6,2%) più del mezzo squat, mentre i femorali crescono meno dell'1% [[squats-are-secretly-an-adductor-exercise-stronger-by-science]] [[does-squat-depth-matter-for-growth-stronger-by-science]]. La revisione sul grande gluteo (16 studi) ammette che almeno 16 varianti raggiungono livelli massimi simili, «possibly due to the wide variation of methods used for EMG normalization» [[gluteus-maximus-activation-during-common-strength-and-hypertrophy-exercises-a-sy]].

### 5.C Femorali e cerniere: tre letture incompatibili

Nello stacco a gambe tese la differenza tra semitendinoso e capo lungo del bicipite femorale è «trivial» (d = 0,19), mentre nel Nordic il semitendinoso domina (d = 1,06) [[regiondependent-hamstrings-activity-in-nordic-hamstring-exercise-and-stiffleg-de]]. Dopo il Nordic, nel modello muscoloscheletrico i picchi di forza coincidono con una *bassa* attivazione EMG di capo lungo e semimembranoso [[muscle-forces-and-fascicle-behavior-during-three-hamstring-exercises-van-hooren]]: il caso diretto in cui EMG e forza divergono. La revisione su 29 studi e 507 partecipanti mette in cima Nordic e isocinetici per il capo lungo [[biceps-femoris-activation-during-hamstring-strength-exercises-a-systematic-revie]]. Quella sugli stacchi trova il semitendinoso «slightly» sopra il bicipite femorale, senza criteri di normalizzazione unificati [[electromyographic-activity-in-deadlift-exercise-and-its-variants-a-systematic-re]]. Sul fronte della crescita, l'estensione d'anca fa crescere il capo lungo più del Nordic [[impact-of-the-nordic-hamstring-and-hip-extension-exercises-on-hamstring-architec]], e il leg curl da seduti più di quello da sdraiati [[greater-hamstrings-muscle-hypertrophy-but-similar-damage-protection-after-traini]]. Ma la distribuzione della crescita tra i capi «varied greatly between individuals» [[individual-distribution-of-muscle-hypertrophy-among-hamstring-muscle-heads-addin]].

### 5.D Polpacci: una divisione sì, l'altra no

Il calf in piedi fa crescere il gastrocnemio laterale del 12,4% contro l'1,7% da seduti, il mediale del 9,2% contro lo 0,6%. Il soleo cresce in modo simile nelle due posizioni (2,1% contro 2,9%, p = 0,41) [[frontiers-triceps-surae-muscle-hypertrophy-is-greater-after-standing-versus-seat]]. Il calf da seduti *esclude* il gastrocnemio, ma non allena il soleo meglio. La divisione mediale/laterale con le punte ruotate poggia invece su un solo studio sEMG (20 soggetti), che non può dire «whether muscle-activation differences … will translate into greater training adaptations» [[medial-and-lateral-gastrocnemius-activation-journal-of-strength-and-conditioning]]. Nell'RCT su soggetti allenati, per gastrocnemio laterale e soleo i risultati sono «equivocal» [[exercise-selection-differentially-influences-lower-body-regional-muscle-developm]].

| Esercizi | Principale | Sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|---|
| Squat (bilanciere, Smith, goblet, front), Leg press, Hack, Affondi, Bulgarian, Step-up frontale | Quadricipiti | Vasti | Grande gluteo, grande adduttore | Forte (squat) / moderata (varianti) |
| Leg extension (anche a una gamba) | Quadricipiti | Retto femorale (enfasi) | Vasti | Moderata |
| Hip thrust (tutte), Glute bridge | Glutei | Grande gluteo | Femorali, grande adduttore | Discordante (EMG > squat, crescita uguale) |
| Stacco da terra, Rack pull | Glutei | Grande gluteo | Erettori, femorali, vasti, adduttori | Discordante / debole |
| Stacco con trap bar | Quadricipiti + glutei | Vasti | Grande gluteo, femorali | Discordante |
| Romanian deadlift, Stacco a gambe tese, Good morning, Swing | Femorali | Nessuno | Grande gluteo, grande adduttore, erettori | Debole / discordante |
| Leg curl seduto/sdraiato, Nordic | Femorali | Semitendinoso | Bicipite femorale, gastrocnemio | Moderata |
| Abductor machine, Abduzioni | Glutei | Medio gluteo | (piccolo gluteo solo come inferenza) | Debole |
| Adductor machine, Adduzioni, Copenhagen | Adduttori | Nessuno / adduttore lungo (Copenhagen) | — | Debole / moderata |
| Calf in piedi, Smith, gradino, donkey, leg press | Polpacci | Gastrocnemio | Soleo | Forte (in piedi) / moderata |
| Calf seduto | Polpacci | Soleo | — | Moderata (esclude il gastrocnemio, non dà più crescita al soleo) |

**Giudizio.** Negli arti inferiori la granularità è più giustificata che altrove: retto femorale/vasti e gastrocnemio/soleo sono le due divisioni più solide del database. Le «dimostrazioni» EMG di glutei e femorali sono invece quelle smentite più spesso dalla crescita misurata. La regola che ne segue è chiara: dove EMG e risonanza divergono, l'app mostra il risultato della risonanza o nulla.

## 6. Core: addome, obliqui, erettori spinali

Per l'addome non esiste un solo studio di crescita nelle fonti: tutto è sEMG. Nei 18 soggetti di Escamilla 2010, roll-out e pike portano il retto alto al 63/46% della MVIC, il retto basso al 53/55% e l'obliquo esterno al 46/84%, mentre i paravertebrali lombari restano sotto il 10% in ogni esercizio [[efetchfcgi]]. Lo studio sugli attrezzi commerciali (14 soggetti) conferma il crunch tra i migliori per il retto e mostra un retto femorale alto nei sit-up [[an-electromyographic-analysis-of-commercial-and-common-abdominal-exercises-impli]]. La distinzione retto alto/basso non trova differenze in nessuno di sei esercizi [[efetchfcgi-2]]. Il trasverso è profondo, non si misura in superficie, e nei modelli contribuisce in modo trascurabile alla stabilità: il bracing (contrazione globale) batte l'«hollowing» (risucchio) [[quantification-of-lumbar-stability-by-using-2-different-abdominal-activation-str]]. Nei sit-up lo psoas lavora al 15-35% della MVC, contro meno del 10% nel curl-up [[quantitative-intramuscular-myoelectric-activity-of-lumbar-portions-of-psoas-and]]: le alzate delle gambe sono in buona parte esercizi per i flessori dell'anca.

| Esercizi | Principale | Sotto-muscolo | Secondari | Evidenza |
|---|---|---|---|---|
| Crunch, Cable crunch, Crunch macchina, Crunch inverso, Ab wheel | Addome | Retto (senza alto/basso) | Obliqui | Moderata (il «forte» del crunch va ridotto: solo EMG) |
| Leg raises, Hanging knee raise, Toes to bar | Addome + flessori dell'anca | Retto | Ileopsoas, retto femorale | Discordante / moderata |
| Plank laterale, Suitcase carry, Bicicletta | Addome | Obliqui | Quadrato dei lombi (inferenza), medio gluteo | Moderata |
| Plank, Dead bug, Hollow, Pallof | Addome | Nessuno | Trasverso solo come secondario | Debole / moderata |
| Hyperext, Back extension 45°, Bird dog | Lombari | Erettori | Grande gluteo, femorali | Moderata |
| Superman, Iperestensioni inverse | Lombari / glutei | — | — | Debole |

**Giudizio.** Nel core la sola granularità difendibile è retto contro obliqui. «Addominali bassi» non deve esistere come etichetta. Il trasverso non può essere principale in nessun esercizio, e la presenza del crunch tra le 8 righe «forti» è l'esempio più chiaro di come la regola attuale («forte = più studi EMG concordi») gonfi la fiducia.

## 7. Dove l'evidenza è debole o discordante

### 7.A Cinque motivi per cui l'EMG di superficie non risolve i capi

1. **Ampiezza ≠ forza.** L'attivazione può avvenire «regardless of the muscle's normalized force output», perché la forza dipende anche da lunghezza e velocità della fibra [[interpreting-signal-amplitudes-in-surface-electromyography-studies-in-sport-an-2]]. Il Nordic lo mostra direttamente: picco di forza con EMG bassa [[muscle-forces-and-fascicle-behavior-during-three-hamstring-exercises-van-hooren]].
2. **Normalizzazione.** Il riferimento alla MVIC (contrazione isometrica massimale) vale al più per contrazioni isometriche nella stessa posizione. «In the context of dynamic exercises … this relationship does not hold» [[interpreting-signal-amplitudes-in-surface-electromyography-studies-in-sport-an-2]]. Le revisioni su stacchi e glutei lamentano criteri disomogenei [[electromyographic-activity-in-deadlift-exercise-and-its-variants-a-systematic-re]] [[gluteus-maximus-activation-during-common-strength-and-hypertrophy-exercises-a-sy]], e le trazioni arrivano al 117-130% della «massima» [[surface-electromyographic-activation-patterns-and-journal-of-strength-and-condit]].
3. **Cross-talk e muscoli profondi.** «There will always be a possible risk of crosstalk from surrounding muscles» [[electromyographic-comparison-of-barbell-deadlift-journal-of-strength-and-conditi]]. Brachiale, tricipite mediale, romboidi, piccolo gluteo, trasverso e quadrato dei lombi sono profondi o coperti da altri muscoli.
4. **Campionamento locale.** Una coppia di elettrodi dà «an unrepresentative view of the actual degree of muscle excitation» nei muscoli grandi e pennati [[interpreting-signal-amplitudes-in-surface-electromyography-studies-in-sport-an-2]]. Ed è proprio il caso di petto, deltoide e dorsale, dove la proposta divide le porzioni.
5. **Campioni piccoli e popolazioni speciali.** 8-20 soggetti, spesso bodybuilder [[an-electromyographic-analysis-of-lateral-raise-variations-and-frontal-raise-in-c]] [[the-activation-of-gluteal-thigh-and-lower-back-muscles-in-different-squat-variat]]; gli atleti d'élite smentiscono le differenze viste nei dilettanti [[the-effects-of-bench-press-variations-in-competitive-athletes-on-muscle-activity]]. Con l'instabilità o la vibrazione l'EMG sale senza che cambi il bersaglio [[muscle-activity-of-bulgarian-squat-effects-of-additional-vibration-suspension-an]].

### 7.B Dove la crescita misurata smentisce o ridimensiona l'EMG

| Previsione dall'EMG | Esito con risonanza o ecografia | Fonte |
|---|---|---|
| Hip thrust > squat per il gluteo | Crescita del gluteo simile; r EMG-crescita da −0,03 a 0,50 | [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| Gluteo meno attivo sotto il parallelo | Lo squat profondo fa crescere di più gluteo e adduttori | [[squats-are-secretly-an-adductor-exercise-stronger-by-science]] |
| Fasci del pettorale reclutati in modo diverso | Pec deck: crescita uniforme dei fasci | [[pectoralis-clavicular-and-sternocostal-thicknesses-increase-similarly-in-respons]] |
| Spalla estesa = capo lungo | Nessuna differenza regionale (3 RCT) | [[comparison-between-shoulder-flexed-and-extended-positions-in-elbow-flexion-resis]] [[frontiers-the-effects-of-shoulder-extension-angle-on-elbow-flexor-hypertrophy-in]] |
| Calf seduto = soleo | Il soleo non cresce più che in piedi | [[frontiers-triceps-surae-muscle-hypertrophy-is-greater-after-standing-versus-seat]] |

### 7.C Il controcaso più forte, preso sul serio

L'argomento opposto merita una risposta. L'EMG è l'unica misura disponibile per la maggior parte dei 250 esercizi. Alcuni schemi si ripetono tra laboratori: clavicolare con l'inclinazione, vasti contro retto femorale, deltoide laterale nelle alzate. E l'utente vuole sapere «cosa lavora». Tutto vero, e per questo l'EMG va tenuta come prova di **coinvolgimento**. Ma replicare dieci volte la stessa misura non convalidata produce precisione, non validità. I cinque casi della tabella 7.B sono gli unici in cui l'EMG è stata messa alla prova contro la crescita, e in nessuno ha previsto correttamente la differenza. Dove la granularità regge (quadricipiti, polpacci, tricipite capo lungo), regge perché c'è la risonanza, non l'EMG.

### 7.D Dove la proposta attuale è troppo granulare

- 62 esercizi con porzione interna a un muscolo: 1 forte, 32 moderate (30 solo EMG), 26 deboli per sola anatomia, 3 discordanti.
- 3 delle 8 righe «forti» (Crunch, Push-up plus, Extrarotazione ai cavi) poggiano solo su EMG. Con la regola della sezione 8 scendono a «moderata», e le righe forti diventano 5, tutte con misure di crescita.
- «Petto basso», «deltoide posteriore» nelle alzate posteriori, «grande rotondo» e «romboidi» nei secondari: attribuzioni dedotte dall'anatomia, presentate come se fossero misurate.
- La revisione 2026 sugli «exercise labels» ricorda che lo stesso nome nasconde soluzioni meccaniche diverse e che dorsale e trapezio sono «markedly underrepresented» negli studi sullo stacco [[beyond-exercise-labels-a-critical-review-of-constraint-and-phase-dependent-biome]]: l'etichetta di riga è già incerta prima di parlare di capi.

### 7.E Implicazioni future

I prossimi anni sposteranno probabilmente il confine in due direzioni. L'HD-EMG, insieme a modelli muscoloscheletrici e a studi intra-soggetto con risonanza, ha già prodotto i dati più convincenti degli ultimi tre anni [[nonuniform-excitation-of-the-pectoralis-major-muscle-during-flat-and-inclined-be]] [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]]. Le divisioni oggi deboli (petto basso, deltoide posteriore, femorali nelle cerniere) potranno essere promosse o eliminate. È però probabile che molte restino «nessuna differenza». Gli studi recenti più rigorosi sul bicipite sono tutti nulli o piccoli (g = 0,33), e la variabilità tra individui nei femorali supera l'effetto dell'esercizio. Per FitSup conviene costruire ora un modello dati che permetta di *promuovere* una porzione quando arriva la prova, invece di doverla ritirare dopo averla promessa. Un campo `livello_mostrato` separato dal `sotto_muscolo` lo consente senza migrazioni.

## 8. Regole di classificazione per il database degli esercizi

1. **Principale = il muscolo che produce il momento articolare del movimento**, non quello con l'EMG più alta. Gli erettori nello stacco lavorano in isometria e sono stabilizzatori [[electromyographic-activity-in-deadlift-exercise-and-its-variants-a-systematic-re]]; dove EMG e meccanica divergono la riga è «discordante».
2. **Sotto-muscolo solo con prova di crescita, oppure con almeno tre studi EMG normalizzati concordi e coerenti con anatomia e braccio di leva.** Altrimenti `sotto_muscolo: null`.
3. **Due tipi di «forte».** Distinguere `tipo_evidenza: imaging | emg | biomeccanica | anatomia`. Una riga solo EMG non supera «moderata». Una riga in cui la crescita misurata contraddice l'EMG diventa «discordante» prima di ogni altra valutazione, e il sotto-muscolo segue la crescita, o resta null.
4. **Mostrato contro memorizzato.** L'app mostra il sotto-muscolo solo se l'evidenza è «forte», o «moderata» con dati di crescita. Negli altri casi mostra il gruppo, con il dettaglio disponibile a richiesta e l'etichetta «inferito».
5. **Divisioni vietate come bersaglio:** retto alto/basso, gastrocnemio mediale/laterale, capi del bicipite, tricipite laterale/mediale, singoli vasti, piccolo gluteo, trasverso come principale, petto basso.
6. **Co-principali espliciti** (campo `co_principale`) per pullover, rematori a gomiti larghi, trap bar e alzate delle gambe, dove due muscoli condividono il lavoro.
7. **Etichette oneste per l'utente:** «enfasi» invece di «isola» (petto alto, retto femorale), e una riga di testo sui casi discordanti (hip thrust, stacco, calf seduto).

| Livello mostrato (proposta) | Esempi | Base |
|---|---|---|
| Sotto-muscolo | Squat → vasti; Leg extension → retto femorale; Calf in piedi → gastrocnemio; Overhead extension → capo lungo | Risonanza/ecografia |
| Sotto-muscolo come «enfasi» | Panca inclinata → petto alto; Alzate laterali → deltoide laterale; Leg curl → semitendinoso | EMG concorde + crescita parziale |
| Solo gruppo | Panca piana, pushdown, curl, lat machine, RDL, crunch | Porzioni non distinguibili |
| Gruppo + nota di discordanza | Hip thrust, stacco, trap bar, calf seduto, pullover | EMG e crescita o meccanica in disaccordo |

**Giudizio finale.** Una buona tassonomia per FitSup è granulare nel catalogo e parca nelle schede. Con meno dettaglio la credibilità dell'app sale: ogni volta che lo schermo mostrerà «petto alto» o «vasti», l'informazione sarà vera nel senso che conta per chi si allena, cioè quello che cresce.
