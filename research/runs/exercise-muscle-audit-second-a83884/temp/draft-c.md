# Secondo studio sui muscoli degli esercizi di FitSup: che cosa cambiare nel database, riga per riga

**Sintesi.** Il database di FitSup sbaglia raramente il muscolo principale. Su 250 righe solo due hanno il gruppo principale sbagliato in modo evidente: «Affondi indietro» (n. 76) e «Step-up» (n. 79) sono segnati Glutei, mentre i loro gemelli n. 247 e n. 204 sono segnati Quadricipiti. Altre tre righe hanno un'etichetta che contraddice il proprio codice: n. 42 French press, n. 86 Tibialis raise ancora «Altro», n. 143 Extrarotazione mostrata come «Deltoidi posteriori». Gli errori veri stanno altrove: nei co-principali, nei secondari e nella coerenza tra righe simili. Il verdetto complessivo è **141 righe corrette, 66 da correggere e 43 incerte**. Le 66 correzioni si dividono in quattro blocchi di lavoro:

- **P1, errori di dati (21 righe), da fare subito.** Comprendono codici contati due volte nella stessa riga, doppioni, etichette sbagliate, righe gemelle codificate in modo diverso e i capi del bicipite tornati senza prove.
- **P2, correzioni sostenute da crescita misurata (24 da correggere più 8 incerte).** Il retto femorale va tolto da pressa, hack squat e wall sit. Gluteo grande e grande adduttore diventano co-principali negli squat profondi e nella pressa. I vasti diventano co-principali nella leg extension. La regola vale per tutti gli affondi.
- **P3, ritocchi basati su EMG o biomeccanica (20 da correggere più 35 incerte).**
- **P4, descrizioni.**

La colonna «altri principali» è il punto debole strutturale. È usata in sole 5 righe, e in tutte e 5 lo stesso codice compare anche tra i secondari. Se la mappa del volume dà 1 serie ai principali e ½ ai secondari, ileopsoas e gran dorsale ricevono 1,5 serie dove dovrebbero riceverne 1. Il primo studio va rivisto su due fronti. Il primo riguarda decisioni che non sono mai arrivate al database. Il secondo riguarda prove nuove: le risonanze del 2023-2026 sui glutei, sul grande adduttore e sul retto femorale.

## 1. Metodo: come sono stati verificati i muscoli

### 1.1 Gerarchia delle prove

| Livello | Tipo di prova | Che cosa decide | Esempio usato |
|---|---|---|---|
| 1 | Crescita misurata con risonanza magnetica (RM) o ecografia | Il principale e i co-principali, quando esiste | Pressa: gluteo grande +15,4%, retto femorale +1,1% [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| 2 | Revisioni sistematiche e meta-analisi | La forza di una regola (per esempio panca inclinata) | Inclinata: il fascio alto non aumenta in modo significativo rispetto alla piana [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]] |
| 3 | EMG (segnale elettrico del muscolo) normalizzata sulla contrazione massima e replicata | Confronti dentro lo stesso muscolo tra varianti | Picco del petto alto a 30° di inclinazione [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]] |
| 4 | Biomeccanica (momento articolare, cioè la forza di rotazione attorno all'articolazione) | Il principale quando mancano i dati | Pull-through: il cavo orizzontale carica l'anca in estensione |
| 5 | Anatomia | Solo i casi senza altre prove | Tibiale anteriore nel Tibialis raise |

La crescita misurata vince sull'EMG perché le due misure a volte divergono. L'hip thrust ha un'EMG del gluteo più alta dello squat, ma in 9 settimane i due esercizi fanno crescere il gluteo in modo simile [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]. Un'EMG alta dice che il muscolo lavora, non che crescerà.

### 1.2 Che cosa vuol dire «principale»

Il **principale** è il motore primario del movimento. La letteratura distingue il motore primario, il sinergista (si contrae insieme a lui), lo stabilizzatore (lavora fermo, in isometria) e l'antagonista [[calculating-set-volume-for-the-limb-muscles-with-the-performance-of-multi-joint]]. Questo studio rende la definizione operativa così:

1. **Dove esiste crescita misurata**, il principale è il muscolo che cresce di più. Un muscolo che cresce in misura confrontabile diventa **co-principale** e va nella colonna «altri principali».
2. **Dove manca**, decide il momento articolare, confermato da EMG confrontata dentro lo stesso muscolo e mai tra muscoli diversi, perché le percentuali della contrazione massima di due muscoli non sono confrontabili.
3. **Gli stabilizzatori** (erettori negli stacchi, retto dell'addome nei sollevamenti delle gambe) stanno tra i secondari anche quando la loro EMG è la più alta.

Questa definizione serve a FitSup per un motivo pratico: la mappa del volume conta le serie per muscolo. Se il gluteo grande cresce con lo squat quanto con l'hip thrust, metterlo tra i secondari dello squat sottostima le serie per i glutei di chi fa squat.

### 1.3 Gradi di evidenza

- **Forte:** crescita misurata nell'esercizio stesso.
- **Moderata:** crescita misurata in un esercizio meccanicamente quasi identico, oppure due o tre EMG concordanti con una ragione meccanica.
- **Debole:** un solo EMG, sola biomeccanica o anatomia, oppure analogia.

Una correzione con grado debole non va applicata alla cieca: indica la proposta più ragionevole, non una certezza.

### 1.4 Controllo automatico dei codici

Ogni riga è stata confrontata con i 43 sotto-muscoli e i 17 gruppi del primo studio, e con la proposta del primo studio riga per riga [[final_report_muscle-taxonomy-exercise-emg-c4d762]]. Il risultato è utile per capire dove intervenire.

- **Nessun codice è inventato.** Ogni codice è un sotto-muscolo valido oppure un id di gruppo.
- **In 35 righe il campo sotto-muscolo contiene un id di gruppo**, cioè «petto», «bicipiti», «tricipiti», «addome», «femorali», «adduttori» o «polpacci». Nel primo studio quel campo era `null`, cioè «nessuna porzione prevale». Non è un errore, ma una convenzione da scrivere e da verificare nel codice dell'app: un id di gruppo nel sotto-muscolo deve essere letto come «tutto il muscolo».
- **I problemi reali sono di quattro tipi:**
  - etichette del muscolo che contraddicono il codice (n. 42, 86, 143);
  - codici ripetuti nella stessa riga (n. 53, 102, 176, 177, 178);
  - righe gemelle codificate in modo diverso;
  - il testo dei secondari, dove il codice `cuffia` viene stampato come «Deltoidi posteriori» (n. 23, 24, 25, 134, 135, 136, 238, 250).
- **Con un'eccezione, il database coincide con la proposta del primo studio**, codice per codice. L'unica riga che differisce è il Tibialis raise. Gli errori del database sono quindi in gran parte errori ereditati dal primo studio.

### 1.5 Priorità

| Priorità | Che cosa | Perché prima |
|---|---|---|
| P1 | Errori di dati e incoerenze tra righe | Costano poco, non dipendono da prove discutibili e falsano subito volume e filtri |
| P2 | Correzioni sostenute da crescita misurata | Prova forte o moderata, molte righe insieme con una sola regola |
| P3 | Correzioni da EMG o biomeccanica | Prova debole-moderata, si possono rimandare |
| P4 | Descrizioni | Testo per l'utente |

## 2. Verdetti in sintesi

| Gruppo (17 del primo studio) | Corretti | Da correggere | Incerti | Righe |
|---|---|---|---|---|
| Petto | 16 | 4 | 6 | 26 |
| Spalle | 19 | 6 | 5 | 30 |
| Dorsali | 20 | 4 | 4 | 28 |
| Trapezio e romboidi | 4 | 0 | 0 | 4 |
| Dentato | 4 | 0 | 0 | 4 |
| Bicipiti | 9 | 7 | 3 | 19 |
| Tricipiti | 16 | 3 | 0 | 19 |
| Avambracci | 5 | 0 | 3 | 8 |
| Addome (con i flessori dell'anca) | 10 | 8 | 5 | 23 |
| Lombari | 1 | 0 | 3 | 4 |
| Glutei | 14 | 3 | 8 | 25 |
| Quadricipiti | 4 | 24 | 2 | 30 |
| Femorali | 9 | 3 | 1 | 13 |
| Adduttori | 2 | 2 | 3 | 7 |
| Polpacci | 8 | 1 | 0 | 9 |
| Tibiali | 0 | 1 | 0 | 1 |
| **Totale** | **141** | **66** | **43** | **250** |

I gruppi sono assegnati secondo l'etichetta attuale. Nessun esercizio ha come principale il gruppo «Flessori dell'anca», che compare solo come co-principale nei sollevamenti delle gambe.

Tre letture contano più dei numeri.

- **I Quadricipiti hanno quasi tutte le righe da correggere (24 su 30), ma con poche regole.** Si toglie il retto femorale dove non cresce, si toglie il soleo, si aggiungono gluteo grande e grande adduttore come co-principali negli squat profondi e nella pressa, si aggiungono i vasti come co-principali nella leg extension e si applica una sola regola a tutti gli affondi. Sono cinque operazioni.
- **Nella parte alta del corpo gli errori sono pochi e di dati:** capi del bicipite, etichette, doppioni.
- **Gli incerti sono quasi tutti esercizi che nessuno ha studiato:** macchine, kettlebell, esercizi globali, varianti del core. Non sono incerti perché le prove si contraddicono.

**Le dieci azioni da fare per prime, in ordine:**

1. Togliere i doppioni tra «altri principali» e secondari nei n. 53, 176, 177, 178 (ileopsoas) e nel n. 102 (gran dorsale).
2. Correggere le etichette dei n. 86 (Tibiali), 143 (Cuffia dei rotatori) e 42 (Tricipiti, capo lungo).
3. Correggere la stampa del codice `cuffia`, oggi «Deltoidi posteriori», in «Cuffia dei rotatori». È un'unica modifica e corregge il testo di 8 righe.
4. Allineare le coppie gemelle: n. 76 con n. 247 e n. 79 con n. 204, entrambe sotto Quadricipiti › vasti con gluteo grande co-principale.
5. Riportare a «bicipiti» (tutto il muscolo) i n. 31, 32, 33, 34, 150 e 151.
6. Unire i doppioni n. 18 con n. 106 e n. 141 con n. 27.
7. Togliere il retto femorale dai n. 61, 64, 196 e 203.
8. Aggiungere gluteo grande e grande adduttore in «altri principali» negli squat profondi e nella pressa (n. 61, 62, 63, 64, 82, 192-196).
9. Aggiungere i vasti in «altri principali» nei n. 65 e 197, e il retto femorale nel n. 205.
10. Correggere la descrizione del n. 72, che oggi dice il contrario delle prove.

## 3. Verifica esercizio per esercizio, per gruppo muscolare

Per ogni gruppo sono elencate le righe corrette e il commento sulle altre. Le azioni precise per le righe da correggere e incerte stanno nella tabella della sezione 8.

### 3.1 Petto (26 righe)

**Corretti (16):**

| N. | Esercizio |
|---|---|
| 1 | Chest manubri |
| 2 | Panca piana bilanciere |
| 3 | Chest press macchina |
| 7 | Croci pec deck |
| 9 | Push-up |
| 87 | Panca inclinata bilanciere |
| 88 | Panca declinata bilanciere |
| 89 | Panca piana Smith |
| 90 | Panca inclinata Smith |
| 92 | Chest press a un braccio |
| 93 | Croci manubri panca piana |
| 95 | Croci ai cavi a metà altezza |
| 96 | Croce al cavo singolo |
| 100 | Push-up presa larga |
| 101 | Floor press manubri |
| 103 | Chest press con elastico |

- **Il gran pettorale è il principale di tutte le spinte orizzontali e di tutte le croci, e su questo le prove concordano.** La piana porta al massimo il fascio centrale e quello basso [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]. Le croci con manubri fanno crescere il petto quanto la panca, senza differenze tra zone [[interim-report-pec-regional-and-pullover]].
- **Petto alto: la regola regge solo per la spinta inclinata a circa 30° e solo come «moderata».** Lì il fascio alto ha il suo picco EMG. Oltre 45° prevale il deltoide anteriore [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]]. La meta-analisi su 23 studi trova però che l'inclinata riduce lo sternale senza alzare in modo significativo il clavicolare [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]]. Per questo il n. 4, descritto «30-45°», va riportato a circa 30°.
- **Il petto basso non ha alcuna prova come principale.** La declinata alza lo sternale, cioè il nostro petto_medio [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]]. Le righe che oggi hanno petto_basso come principale (n. 5, 8, 99) vanno riportate a petto_medio o a tutto il petto, con petto_basso tra i secondari. È la stessa scelta che il database fa già per la panca declinata (n. 88), che resta corretta.
- **Pullover manubrio (n. 102).** Il principale Petto con gran dorsale co-principale è giusto: con il bilanciere il pettorale lavora più del dorsale [[effects-of-the-pullover-exercise-on-the-pectoralis-major-and-latissimus-dorsi-mu]]. L'errore è di dati: il gran dorsale è scritto due volte.

**La mia lettura:** il database è corretto sul muscolo e troppo preciso sulle zone. Il rimedio è togliere il dettaglio dove manca la prova, senza cambiare gruppo a nessuna riga.

### 3.2 Spalle (30 righe)

**Corretti (19):**

| N. | Esercizio |
|---|---|
| 20 | Lento avanti manubri |
| 21 | Military press |
| 22 | Alzate frontali |
| 23 | Lateral raises |
| 24 | Alzate laterali ai cavi |
| 25 | Lateral machine |
| 26 | Reverse fly |
| 28 | Reverse pec deck |
| 127 | Arnold press |
| 129 | Lento avanti Smith |
| 131 | Push press |
| 132 | Alzate frontali ai cavi |
| 133 | Pike push-up |
| 134 | Alzate laterali sedute |
| 135 | Alzate laterali su panca inclinata |
| 136 | Alzate laterali con elastico |
| 139 | Reverse fly ai cavi |
| 140 | Reverse fly su panca inclinata |
| 249 | Kettlebell press |

- **Alzate laterali.** Sono l'unico esercizio di spalla con crescita misurata. Manubri e cavi fanno crescere il deltoide laterale del 3,3-4,6% in persone allenate, e i fattori di Bayes favoriscono l'assenza di differenze tra i due [[frontiers-dumbbell-versus-cable-lateral-raises-for-lateral-deltoid-hypertrophy-a]]. Le sei righe di alzate laterali sono quindi corrette.
- **Il testo delle alzate laterali dice «Deltoidi posteriori» per un errore di stampa.** Il motivo non è un secondario mancante: è il codice `cuffia` stampato con l'etichetta sbagliata. La correzione giusta è cambiare quell'etichetta, non aggiungere `delt_post` alle sei righe.
- **Lenti: deltoide anteriore principale e deltoide laterale secondario, come oggi.** Non propongo di promuovere il laterale a co-principale. Non c'è crescita misurata, e nella spinta davanti l'anteriore resta più attivo [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]]. Il volume a ½ serie per il laterale è già la convenzione onesta.
- **Da correggere:**
  - le tirate al mento (n. 126 e 137): trapezio alto co-principale e niente bicipiti;
  - lo Y raise (n. 138): trapezio basso co-principale;
  - l'Extrarotazione (n. 143): un'etichetta da correggere. L'infraspinato è il motore della rotazione esterna, e il deltoide posteriore lavora meno, salvo con il braccio abdotto [[selective-activation-of-the-infraspinatus-during-various-shoulder-external-rotat]] [[regional-electromyography-of-the-infraspinatus-and-supraspinatus-muscles-during]];
  - il «Rematore alto al cavo» (n. 141): è un doppione del Face pull.
- **Incerti:** Face pull, Landmine press, Turkish get-up e Battle rope, perché nessuno studio li misura.

### 3.3 Dorsali (28 righe)

**Corretti (20):**

| N. | Esercizio |
|---|---|
| 10 | Lat machine |
| 11 | Pulldown cavo singolo |
| 12 | Trazioni alla sbarra |
| 14 | Rematore manubrio a un braccio |
| 15 | Low row 45° |
| 16 | Pulley basso |
| 37 | Chin-up |
| 104 | Lat machine presa stretta |
| 105 | Lat machine presa inversa |
| 106 | Pulldown a braccia tese |
| 107 | Trazioni presa neutra |
| 108 | Trazioni assistite |
| 109 | Trazioni negative |
| 111 | Rematore Yates |
| 113 | Rematore al cavo a un braccio |
| 115 | Rematore macchina a un braccio |
| 117 | Rematore inverso |
| 118 | Meadows row |
| 119 | Rematore con elastico |
| 248 | Kettlebell rematore |

- **Nelle tirate verticali il gran dorsale è il principale in ogni presa.** La presa prona attiva il dorsale più della supina, indipendentemente dalla larghezza [[grip-width-and-forearm-orientation-effects-on-journal-of-strength-and-conditioni]]. Lat machine e rematore attivano il dorsale più del bicipite [[calculating-set-volume-for-the-limb-muscles-with-the-performance-of-multi-joint]]. Il bicipite resta quindi un secondario anche nel chin-up.
- **Rematori.** L'unica regola sostenuta è che i gomiti larghi alzano trapezio medio e romboidi senza abbassare il dorsale [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]]. Propongo trapezio medio e romboidi in «altri principali» solo nei rematori con bilanciere e presa prona: n. 13, 17 e 110. Il grado è moderato-debole, perché non esiste alcuno studio di crescita su dorsale, trapezio o romboidi.
- **Pullover ai cavi (n. 18) e Pulldown a braccia tese (n. 106).** Sono lo stesso esercizio con secondari diversi: vanno uniti.
- **Pullover macchina (n. 122).** Resta incerto, perché nessuno lo ha misurato.

### 3.4 Trapezio e romboidi, Dentato (8 righe)

**Corretti (8):**

| N. | Esercizio |
|---|---|
| 19 | Shrugs con manubri |
| 123 | Shrugs con bilanciere |
| 124 | Shrugs alla macchina |
| 125 | Kelso shrug |
| 50 | Serratus punch |
| 51 | Push-up plus |
| 171 | Serratus al cavo |
| 172 | Wall slide con foam roller |

- **Trapezio alto nelle scrollate e dentato nel push-up plus sono le attribuzioni scapolari più solide.**
- **Nella famiglia del dentato le catene chiuse aumentano l'attività di trapezio basso e infraspinato** rispetto alle catene aperte [[electromyography-activation-of-shoulder-and-trunk-muscles-is-greater-during-clos]]. Questo sostiene i secondari scapolari scritti nei push-up.
- **Nessuna correzione.** Kelso shrug e Wall slide restano deboli, perché nessuno studio li misura.

### 3.5 Bicipiti (19 righe)

**Corretti (9):**

| N. | Esercizio |
|---|---|
| 30 | Curl manubri alternato |
| 36 | Curl concentrato |
| 144 | Curl bilanciere dritto |
| 145 | Curl manubri simultaneo |
| 146 | Curl ai cavi |
| 147 | Curl al cavo singolo |
| 148 | Curl alla macchina |
| 149 | Curl con elastico |
| 152 | Curl Zottman |

- **Questo è il punto più delicato, perché tocca una scelta recente.** Il primo studio aveva tolto i capi del bicipite. Il 5 dicembre sono stati reintrodotti come «enfasi con prove deboli»: capo lungo per inclinato, Bayesian e drag curl; capo breve per Scott, spider e concentrato al cavo.
- **Le prove non sono cambiate.** L'unica RM sui flessori del gomito misura il bicipite intero, non i capi. L'inclinato fa crescere il bicipite un po' di più (+22,1% contro +18,9%). Lo Scott fa crescere di più il brachiale (+21,1% contro +17,1%) e il brachioradiale. La crescita totale è uguale [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]].
- **La differenza dimostrata è tra muscoli, non tra capi.** Propongo «bicipiti» come sotto-muscolo nelle sei righe con un capo. Nel Curl alla Scott (n. 34) il brachiale va in «altri principali», perché lì cresce quanto o più del bicipite.
- **Doppione di codifica.** Il Curl concentrato (n. 36) è «bicipiti», mentre il Curl concentrato al cavo (n. 151) è «capo breve». Lo stesso gesto ha due codifiche diverse.
- **Curl bilanciere EZ (n. 29).** Va tolto il deltoide anteriore: è l'unico curl che lo ha.
- **Incerti:** Hammer curl e varianti. Il brachiale non si misura con EMG di superficie e nessuna RM ha studiato la presa neutra.

### 3.6 Tricipiti (19 righe)

**Corretti (16):**

| N. | Esercizio |
|---|---|
| 38 | Skull breaker |
| 39 | Pushdown alla corda |
| 40 | Single pushdown |
| 41 | Overhead extension |
| 44 | Kickback ai cavi |
| 45 | Panca presa stretta |
| 155 | Pushdown barra dritta |
| 156 | Pushdown presa inversa |
| 157 | Overhead extension manubrio a un braccio |
| 158 | Overhead extension con elastico |
| 159 | Skull breaker manubri |
| 160 | JM press |
| 161 | Kickback manubrio |
| 162 | Dip alla panca |
| 164 | Push-up presa stretta |
| 165 | Tricipiti alla macchina |

- **Il capo lungo sopra la testa è l'unico capo con crescita misurata in tutto il braccio.** Cresce +28,5% contro +19,6% a braccio neutro [[interim-report-arms-elbow-flexors-and-triceps-heads]]. Le righe con braccio sopra la testa sono quindi corrette.
- **Dip alla panca (n. 162).** È soprattutto un esercizio per il tricipite [[bench-bar-and-ring-dips-do-kinematics-and-muscle-activity-differ]].
- **Da correggere:**
  - il n. 42, French press manubrio, ha il codice del capo lungo ma l'etichetta «Tricipiti»;
  - i n. 43 e 163 indicano petto_basso tra i secondari, senza prova.

### 3.7 Avambracci (8 righe)

**Corretti (5):**

| N. | Esercizio |
|---|---|
| 46 | Wrist curl |
| 47 | Reverse wrist curl |
| 49 | Farmer walk |
| 166 | Wrist curl dietro la schiena |
| 169 | Pinch grip con dischi |

- **Non esiste alcuno studio di crescita sugli avambracci.** Le attribuzioni si basano sull'anatomia, e per gli esercizi di flessione ed estensione del polso è sufficiente.
- **Incerti:** Reverse curl, Wrist roller e Appeso alla sbarra.

### 3.8 Addome e flessori dell'anca (23 righe)

**Corretti (10):**

| N. | Esercizio |
|---|---|
| 52 | Cable crunch |
| 55 | Plank |
| 56 | Ab wheel |
| 170 | Suitcase carry |
| 173 | Crunch |
| 175 | Crunch alla macchina |
| 179 | Russian twist |
| 180 | Woodchopper ai cavi |
| 185 | Ab wheel in ginocchio |
| 186 | Bicicletta |

- **Retto dell'addome principale nei crunch.** In 16 esercizi il retto alto e il retto basso si attivano allo stesso modo (69,6% contro 67,1% della contrazione massima). Nessun esercizio supera il crunch tradizionale [[electromyographic-comparison-of-a-variety-of-abdominal-exercises-to-the-traditio]]. La scelta di non dividere l'addome in alto e basso è confermata.
- **Sollevamenti delle gambe (n. 53, 176, 177, 178).** L'ileopsoas co-principale è giusto, ma è contato due volte.
- **Plank laterale (n. 181).** Va dato più peso al medio gluteo che al retto [[comparing-the-electromyography-activity-of-core-muscles-during-side-plank-exerci]]. Nel plank laterale con abduzione il medio gluteo arriva al 103% della contrazione massima [[electromyographic-analysis-of-gluteus-medius-and-gluteus-maximus-during-rehabili]].
- **Incerti:** Dragon flag, Hollow hold, Mountain climber, Plank con tocco della spalla e Windmill. Nessuno di questi esercizi è stato misurato.

### 3.9 Lombari (4 righe)

**Corretto (1):**

| N. | Esercizio |
|---|---|
| 189 | Bird dog con peso |

- **Hyperext (n. 58) e Back extension 45° (n. 190) sono incerti.** Alla panca romana si estende soprattutto l'anca, quindi il gluteo grande andrebbe in «altri principali» [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]].
- **Superman (n. 60).** Resta incerto, perché nessuno studio lo misura.

### 3.10 Glutei (25 righe)

**Corretti (14):**

| N. | Esercizio |
|---|---|
| 74 | Hip thrust |
| 75 | Abductor machine |
| 77 | Glute bridge |
| 78 | Cable kickback glutei |
| 188 | Iperestensioni inverse |
| 214 | Hip thrust macchina |
| 215 | Hip thrust Smith |
| 216 | Hip thrust a una gamba |
| 217 | Glute bridge con bilanciere |
| 218 | Pull-through al cavo |
| 219 | Kickback alla macchina |
| 220 | Abduzioni ai cavi |
| 225 | Monster walk |
| 226 | Reverse hyper ai cavi |

- **Hip thrust.** Le crescite misurate gli danno il gluteo grande come principale [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]].
- **Medio gluteo principale nelle abduzioni.** È confermato dall'EMG normalizzata [[electromyographic-analysis-of-gluteus-medius-and-gluteus-maximus-during-rehabili]].
- **Iperestensioni inverse (n. 188).** L'attribuzione ai glutei regge: gluteo grande ed erettori aumentano con il carico [[effect-of-load-on-muscle-activity-kinematics-and-force-production-during-the-rev]].
- **Pull-through al cavo (n. 218).** Sembra incoerente con lo stacco rumeno (n. 71, Femorali), ma non lo è. Il cavo tira in orizzontale e carica l'anca quando è quasi estesa, dove lavora il gluteo. Nel rumeno il carico è verticale e pesa di più ad anca flessa, con i femorali allungati. Il n. 218 resta Glutei, con grado debole.
- **Da correggere:**
  - i n. 76 e 79, che hanno lo stesso gesto delle righe 247 e 204 ma un principale diverso;
  - il n. 221, a cui manca il TFL (tensore della fascia lata).
- **Incerti:** stacchi e strappi (n. 120, 121, 239, 240, 246), Frog pump, Affondi laterali e Curtsy lunge.

### 3.11 Quadricipiti (30 righe)

**Corretti (4):**

| N. | Esercizio |
|---|---|
| 212 | Stacco con trap bar |
| 241 | Thruster |
| 243 | Sled push |
| 245 | Box jump |

È il gruppo dove le prove nuove pesano di più. In questa zona i dati sono quasi tutti di crescita.

1. **Il retto femorale non cresce con squat e pressa.** Nella pressa cresce +1,1%, non significativo, contro +13,2% nella leg extension [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]]. Nello squat non cambia [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]]. Va tolto dai secondari dei n. 61, 64, 196 e 203.
2. **Gluteo grande e grande adduttore crescono con squat profondo e pressa** quanto o più dei vasti. Lo squat completo fa crescere il gluteo del 6,7% e gli adduttori del 6,2% [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]]. La pressa fa crescere il gluteo del 15,4% e il grande adduttore del 6,2% [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]]. Squat e hip thrust fanno crescere il gluteo in modo simile [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]. Per la definizione della sezione 1.2 sono co-principali.
3. **La leg extension fa crescere anche i vasti (+5-7%).** Il retto femorale resta l'«enfasi», ma i vasti vanno in «altri principali».
4. **Il soleo negli squat non ha alcuna prova.** Va tolto.
5. **Tutti gli affondi e gli step-up seguono una regola unica:** Quadricipiti › vasti, con gluteo grande in «altri principali». Il passo lungo e il busto inclinato alzano il gluteo [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]]. Nello squat a una gamba il gluteo lavora più che nell'affondo [[hip-muscle-activation-during-the-lunge-single-leg-squat-and-step-up-and-over-exe]]. Negli esercizi a una gamba i quadricipiti dominano [[comparison-of-thigh-muscle-activations-in-single-leg-exercises-bench-squat-step]]. Affondo indietro e affondo in avanti differiscono soprattutto nel busto: nell'affondo indietro lavorano di più gli erettori spinali [[effect-of-backward-versus-forward-lunge-exercises-on-trunk-muscle-activities-in]]. Non è un motivo per dare ai due esercizi principali diversi.

Le eccezioni sono tre:

- lo Squat Smith (n. 191), perché i piedi avanti tolgono anca;
- lo Squat a corpo libero (n. 201), perché il carico è basso; per entrambi si toglie solo il soleo;
- il Sissy squat (n. 68), che resta incerto perché nessuno lo ha misurato.

**La mia lettura:** 24 righe da correggere sembrano molte, ma sono una sola idea applicata in modo coerente. Il quadricipite resta il principale di tutti gli esercizi di spinta delle gambe. La colonna «altri principali» deve dire che squat e pressa sono anche esercizi per i glutei e per il grande adduttore.

### 3.12 Femorali (13 righe)

**Corretti (9):**

| N. | Esercizio |
|---|---|
| 59 | Good morning |
| 70 | Lying leg curl |
| 71 | Romanian deadlift |
| 73 | Nordic curl |
| 206 | Stacco rumeno manubri |
| 208 | Leg curl in piedi |
| 209 | Leg curl con fitball |
| 210 | Glute ham raise |
| 213 | Leg curl con elastico |

- **Semitendinoso nei leg curl: le risonanze lo sostengono.** Il Nordic fa crescere di più i flessori del ginocchio che non estendono l'anca. Il curl ad anca flessa fa crescere di più il capo lungo del bicipite femorale (+19% contro +5%) [[hamstrings-hypertrophy-is-specific-to-the-medicine-science-in-sports-exercise]].
- **Leg curl seduto (n. 69).** Fa crescere i biarticolari più di quello da prono [[greater-hamstrings-muscle-hypertrophy-but-similar-medicine-science-in-sports-exe]]. Per questo il semimembranoso e il bicipite femorale vanno in testa ai suoi secondari.
- **Stacco rumeno.** Ai femorali è confermato da crescita misurata: il rumeno fa crescere i femorali quanto il Nordic, circa +10% [[hamstrings-muscle-architecture-and-morphology-medicine-science-in-sports-exercis]].
- **Good morning (n. 59).** La rotazione dell'anca sposta il lavoro tra semitendinoso e bicipite femorale, ma non cambia il principale [[differences-in-muscle-activation-of-hip-extensors-and-erector-spinae-during-the]].
- **Da correggere:**
  - lo Stacco a gambe tese (n. 72), la cui descrizione oggi dice il contrario delle prove;
  - lo Stacco rumeno a una gamba (n. 207), che ha il gluteo grande co-principale.
- **Kettlebell swing (n. 211).** Resta incerto.

### 3.13 Adduttori (7 righe)

**Corretti (2):**

| N. | Esercizio |
|---|---|
| 230 | Adduzioni a terra |
| 231 | Squeeze con pallone |

- **Nessuno studio assegna un capo degli adduttori a macchina, cavi o elastico.** Nei n. 81, 227 e 228 il codice «adduttore_lungo» va sostituito con il gruppo «adduttori», che il n. 80 usa già. L'angolo d'anca cambia la forza, non l'EMG dell'adduttore lungo [[joint-torque-and-electromyographic-activity-during-eccentric-exercise-for-hip-ad]].
- **Squeeze con pallone (n. 231).** È invece corretto come adduttore lungo, perché attiva quel muscolo più del Copenhagen [[adductor-longus-activation-during-two-common-hip-adduction-exercises-british-jou]].
- **Il Cossack squat (n. 229) resta incerto.**

### 3.14 Polpacci e Tibiali (10 righe)

**Corretti (8):**

| N. | Esercizio |
|---|---|
| 83 | Calf in piedi |
| 84 | Sitting calf |
| 85 | Calf alla leg press |
| 232 | Calf al Smith |
| 233 | Calf su gradino a una gamba |
| 234 | Calf con manubri |
| 235 | Donkey calf |
| 236 | Calf seduto con manubri |

- **Gastrocnemio in piedi e soleo da seduti reggono** [[interim-report-calves-adductors-trunk-and-ambiguous-names]]. Per i calf seduti serve una nota: da seduti il soleo non cresce più che in piedi.
- **Saltelli sul posto (n. 237).** È da correggere: il sotto-muscolo «polpacci» va sostituito con gastrocnemio.
- **Tibialis raise (n. 86).** È da correggere: è ancora nel gruppo «Altro».

## 4. Errori evidenti

Per ogni errore c'è una sola azione e una priorità.

| # | Errore | Righe | Azione | Priorità | Prova |
|---|---|---|---|---|---|
| 4.1 | Lo stesso codice compare in «altri principali» e tra i secondari, quindi conta 1,5 serie invece di 1 | 53, 176, 177, 178 (ileopsoas); 102 (gran dorsale) | Togliere il codice dai sotto-secondari | P1 | Il primo studio stesso dà peso 1 ai co-principali e ½ ai secondari [[final_report_muscle-taxonomy-exercise-emg-c4d762]] |
| 4.2 | L'etichetta del muscolo contraddice il codice | 86 «Altro» con tibiale_ant; 143 «Deltoidi posteriori» con cuffia; 42 «Tricipiti» con tri_lungo | Usare Tibiali; Spalle › Cuffia dei rotatori; Tricipiti (capo lungo) | P1 | [[selective-activation-of-the-infraspinatus-during-various-shoulder-external-rotat]] [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| 4.3 | Il codice `cuffia` viene stampato come «Deltoidi posteriori» nel testo dei secondari | 23, 24, 25, 134, 135, 136, 238, 250 | Cambiare l'etichetta di `cuffia` in «Cuffia dei rotatori» (una sola modifica) | P1 | [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| 4.4 | Affondi indietro con due principali diversi | 76 (Glutei) e 247 (Quadricipiti) | Entrambi Quadricipiti › vasti con gluteo grande co-principale | P1 | [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| 4.5 | Step-up con due principali diversi | 79 (Glutei) e 204 (Quadricipiti) | Come la riga 4.4 | P1 | [[comparison-of-thigh-muscle-activations-in-single-leg-exercises-bench-squat-step]] |
| 4.6 | Capi del bicipite senza alcuna misura dei capi | 31, 32, 33, 34, 150, 151 | Sotto «bicipiti»; brachiale co-principale solo nel n. 34 | P1 | [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]] |
| 4.7 | Doppioni con codici diversi o identici | 18 = 106; 141 = 27 | Unire, oppure rinominare per distinguerli | P1 | [[effects-of-the-pullover-exercise-on-the-pectoralis-major-and-latissimus-dorsi-mu]] |
| 4.8 | Descrizione contraria alle prove: lo stacco a gambe tese «più femorali» | 72 | «Più glutei, meno semitendinoso del rumeno» | P1 | [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| 4.9 | Due dip alle parallele con principali diversi e il petto basso inventato | 8 (Petto basso) e 43 (Tricipiti) | Il n. 8 diventa Petto (tutto) con tricipiti co-principale; nomi con «busto inclinato/dritto» | P1 | [[bench-bar-and-ring-dips-do-kinematics-and-muscle-activity-differ]] |
| 4.10 | Retto femorale come secondario dove non cresce | 61, 64, 196, 203 | Togliere | P2 | [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| 4.11 | Glutei e grande adduttore solo secondari negli squat profondi e nella pressa | 61, 62, 63, 64, 82, 192-196 | Spostarli in «altri principali» | P2 | [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]] [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| 4.12 | Vasti solo secondari nella leg extension | 65, 197 | Spostarli in «altri principali» | P2 | [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |

**La mia lettura:** gli errori evidenti non riguardano quasi mai l'anatomia. Riguardano la tenuta del dato. Le righe sbagliate sono quelle nate per copia da un gemello e poi modificate a mano, oppure quelle dove una decisione è stata applicata a metà. Per questo conviene correggerle per prime: costano poco e non dipendono da prove discutibili.

## 5. Secondari mancanti o superflui

| Tipo | Codice | Righe | Azione | Grado | Prova |
|---|---|---|---|---|---|
| Superfluo | retto_femorale | 61, 64, 196, 203 | Togliere | Forte (RM) | Pressa +1,1% contro leg extension +13,2% [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| Superfluo | soleo | 62, 63, 191, 192, 193, 201 | Togliere | Debole | Nessuna prova a favore; le RM degli squat misurano quadricipiti, glutei, adduttori e femorali, non il soleo [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]] |
| Superfluo | retto_addome | 63 (front squat) | Togliere | Debole | Nessun dato |
| Superfluo | bicipiti | 126, 137 (tirate al mento) | Togliere | Moderata (EMG) | Con presa larga il bicipite cala [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| Superfluo | delt_ant | 29 (Curl EZ) | Togliere, per coerenza con gli altri curl | Debole | [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| Superfluo | gluteo_grande | 80 (Adductor machine) | Togliere | Debole | [[joint-torque-and-electromyographic-activity-during-eccentric-exercise-for-hip-ad]] |
| Superfluo | gluteo_medio | 57 (Pallof) | Togliere | Debole | Nessun EMG [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| Superfluo | petto_alto | 97 (Svend press) | Togliere | Debole | Nessun dato |
| Superfluo | bic_breve, bic_lungo | 31-34, 150, 151 | Togliere (stesso muscolo) | Debole-moderata | [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]] |
| Superfluo | vasti, gluteo_grande | 237 (Saltelli) | Togliere o segnare deboli | Debole | Nei saltelli bassi lavora la caviglia |
| Superfluo | gran_dorsale, trap_inf | 168 (Appeso) | Togliere salvo «appeso attivo» | Debole | Solo anatomia |
| Mancante | grande_adduttore | 196 (Leg press a un piede) | Aggiungere | Moderata | Come la pressa [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| Mancante | grande_adduttore | 81 (Copenhagen) | Aggiungere | Moderata (modello) | Copenhagen lungo = tutti gli adduttori [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| Mancante | brachioradiale | 31, 32, 150 | Aggiungere | Moderata (RM) | Anche il brachioradiale cresce nei curl [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]] |
| Mancante | retto_femorale | 174 (Crunch inverso) | Aggiungere | Moderata (EMG) | [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| Mancante | ileopsoas | 183 (Dead bug) | Aggiungere | Debole | Le gambe si muovono sull'anca |
| Mancante | dentato_ant | 99 (Push-up inclinati), 138 (Y raise) | Aggiungere | Debole-moderata | Dentato alto nel push-up inclinato e sopra i 120° [[interim-report-pec-regional-and-pullover]] |
| Mancante | trap_sup | 128 (Shoulder press macchina) | Aggiungere | Debole | Coerenza con gli altri lenti |
| Mancante | tfl | 221 (Abduzioni con elastico) | Aggiungere | Debole | Coerenza con i n. 75 e 220 |
| Da riordinare | semimembranoso, bic_femorale | 69 (Leg curl seduto) | In testa ai secondari | Forte (RM) | Capo lungo +14,4% contro +6,5% da prono [[greater-hamstrings-muscle-hypertrophy-but-similar-medicine-science-in-sports-exe]] |
| Da riordinare | gluteo_medio, retto_addome | 181 (Plank laterale) | Medio gluteo primo; retto ultimo o via | Moderata (EMG) | [[electromyographic-analysis-of-gluteus-medius-and-gluteus-maximus-during-rehabili]] [[comparing-the-electromyography-activity-of-core-muscles-during-side-plank-exerci]] |

**Un falso secondario mancante da non correggere:** `delt_post` nelle alzate laterali. Il testo dice «Deltoidi posteriori» perché stampa il codice `cuffia` con l'etichetta sbagliata (sezione 4.3). Se si aggiungesse `delt_post` alle sei righe, il volume del deltoide posteriore aumenterebbe senza alcuna prova di crescita. L'unica crescita misurata nelle alzate laterali è quella del laterale [[frontiers-dumbbell-versus-cable-lateral-raises-for-lateral-deltoid-hypertrophy-a]].

## 6. Nomi ambigui

| Righe | Problema | Nome proposto | Priorità |
|---|---|---|---|
| 44, 161 / 78, 219 | «Kickback» indica sia un esercizio per i tricipiti sia uno per i glutei | «Kickback tricipiti ai cavi / con manubrio»; «Kickback glutei ai cavi / alla macchina» | P1 |
| 8 / 43 | Due «Dip alle parallele» con principali diversi | «Dip alle parallele, busto inclinato» / «Dip alle parallele, busto dritto» | P1 |
| 18 / 106 | Lo stesso gesto con due nomi | Tenere «Pulldown a braccia tese», togliere «Pullover ai cavi» | P1 |
| 141 / 27 | «Rematore alto al cavo» ha la stessa descrizione e gli stessi codici del Face pull | Unire, oppure «Face pull alla corda» | P1 |
| 36 / 151 | Due curl concentrati codificati in modo diverso | Stesso sotto-muscolo; nomi già chiari | P1 |
| 102 / 122 | «Pullover» con principali opposti | «Pullover manubrio (petto)»; «Pullover macchina (dorsali)» | P4 |
| 1, 4 | «Chest manubri 45°»: inglese e angolo sbagliato | «Panca piana manubri», «Panca inclinata manubri (30°)» | P4 |
| 42 | In Italia «French press» indica spesso lo skull breaker da sdraiati | «Estensione sopra la testa con manubrio, seduto» | P4 |
| 72 / 206 / 71 | «Gambe tese» e «rumeno» trattati come uguali | Tenere distinti; correggere la descrizione del n. 72 | P4 |
| 53, 178 | «Sedia romana» indica sia la sedia per i leg raise sia la panca per le iperestensioni | «Leg raise a terra»; «Knee raise alla sedia verticale» | P4 |
| 58 / 190 | Hyperext e Back extension 45°: lo stesso gesto con due nomi | «Iperestensioni a 45° (corpo libero / con peso)» | P4 |
| 226 | «Reverse hyper ai cavi» non è un reverse hyper ma un kickback a gamba tesa | «Kickback a gamba tesa ai cavi» | P4 |
| 15 / 16 | «Low row 45°» e «Pulley basso»: gesti simili, «45°» poco chiaro | «Rematore ai cavi seduto (presa neutra)» e «(busto a 45°)» | P4 |
| 75 / 80 | «Abductor / Adductor machine» si confondono facilmente | «Macchina abduttori» / «Macchina adduttori» | P4 |
| 84 / 236 | «Sitting» accanto a «seduto» | «Calf seduto alla macchina» / «Calf seduto con manubri» | P4 |
| 86 | «Tibialis raise», in inglese | «Sollevamento delle punte (tibiale)» | P4 |
| 237 | «Saltelli» non dice se sulle punte | «Saltelli sulle punte» | P4 |
| 186 | «Bicicletta» può sembrare cardio | «Crunch bicicletta» | P4 |
| 135 | «Alzate laterali su panca inclinata»: la descrizione dice «su un fianco» | «Alzata laterale sdraiato su un fianco» | P4 |
| 12, 37, 107 | La presa compare solo in due nomi su tre | «Trazioni presa prona / supina / neutra» | P4 |
| 20, 21, 128, 249 | Lento avanti, Military, Shoulder press, Kettlebell press: sinonimi mescolati | «Lento avanti + attrezzo» | P4 |
| 192 / 193 | Goblet squat e Squat con kettlebell al petto: lo stesso gesto | «Goblet squat (manubrio / kettlebell)» | P4 |
| 56 / 185 | Ab wheel con attrezzo «Corpo libero» in un caso e «Altro» nell'altro | Stesso attrezzo; «Ab wheel in piedi» | P4 |

**La mia lettura:** il nome è il primo filtro dell'utente. «Kickback» e i due «Dip» producono errori nella scheda: l'utente sceglie l'esercizio per un muscolo e l'app conta il volume su un altro. Per questo sono P1. Gli altri nomi sono questione di chiarezza.

## 7. Dove il primo studio va rivisto

Le revisioni sono di due tipi diversi e vanno tenute distinte. Le prime sono decisioni del primo studio che non sono arrivate al database o ci sono arrivate a metà. Si applicano senza nuove prove. Le seconde sono punti in cui le prove, nuove o rilette, chiedono di cambiare la decisione.

### 7.1 Decisioni del primo studio non applicate, o applicate a metà

1. **Migrazione delle etichette.** Il primo studio passa da 24 etichette a 17 gruppi: «Schiena» diventa Dorsali, i tre «Deltoidi» diventano Spalle, «Altro» sparisce [[final_report_muscle-taxonomy-exercise-emg-c4d762]]. Il database usa ancora le 24 etichette. Le contraddizioni dei n. 42, 86 e 143 nascono tutte da qui.
2. **Tibialis raise → Tibiali.** È l'unico dei 27 cambi del primo studio rimasto fuori dal database.
3. **Campo co-principale (regola R6).** È stato applicato a leg raise e pullover, ma copiando il codice anche tra i secondari, in contrasto con la regola R9 sul volume. L'esercizio proposto «Pulley barra larga» non è mai stato aggiunto.
4. **Capi del bicipite.** Il primo studio li aveva tolti. Il 5 dicembre sono tornati come «enfasi». Questo studio conferma la decisione originale (sezione 3.5).
5. **Regola R2** («sotto-muscolo solo se le prove separano le porzioni»). Non è stata applicata alle righe del petto basso (n. 5, 8, 99), che il primo studio stesso giudicava «deboli, solo fibre».

### 7.2 Decisioni da cambiare alla luce delle prove

1. **Glutei e grande adduttore negli squat e nella pressa: da secondari a co-principali.** Il primo studio li metteva tra i secondari «fissi». La RM del 2026 sulla pressa (gluteo +15,4%, grande adduttore +6,2%) [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] si somma a quelle sullo squat [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]] [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]. Il grado è moderato per il gluteo e debole-moderato per il grande adduttore, che ha due sole RM.
2. **Leg extension: anche i vasti sono principali.** Il retto femorale resta l'enfasi.
3. **Retto femorale e soleo da togliere dai secondari degli squat** (sezione 5).
4. **Il bicipite femorale va diviso in capo lungo e capo breve.** Le RM separano i due capi: il curl seduto fa crescere il capo lungo, Nordic e curl da prono il capo breve [[hamstrings-hypertrophy-is-specific-to-the-medicine-science-in-sports-exercise]] [[greater-hamstrings-muscle-hypertrophy-but-similar-medicine-science-in-sports-exe]]. Per la regola R2 del primo studio, questo basta a creare due sotto-muscoli: la tassonomia passerebbe da 43 a 44 voci. Se non si vuole toccare la tassonomia, basta una nota sui leg curl.
5. **Copenhagen plank: tutto il gruppo degli adduttori, non l'adduttore lungo.** Lo squeeze con pallone attiva l'adduttore lungo più del Copenhagen [[adductor-longus-activation-during-two-common-hip-adduction-exercises-british-jou]].
6. **Curl inclinato e Scott: «debole-moderata» invece di «discordante».** Gli studi misurano cose diverse e non si contraddicono: la RM confronta i muscoli, le ecografie le regioni del bicipite.
7. **Affondi e step-up: una regola sola.** Il primo studio metteva Affondi indietro e Step-up sotto Glutei, e gli altri affondi sotto Quadricipiti, senza una prova che li separasse.
8. **Definizione di «principale» (regola R1).** Va riscritta come nella sezione 1.2: prima la crescita misurata, poi il momento articolare. Con «motore primario» inteso solo come momento articolare, il gluteo dello squat resta secondario anche se cresce quanto con l'hip thrust.

### 7.3 Che cosa aspettarsi nei prossimi anni

Quasi tutte le correzioni forti di questo studio vengono da risonanze del 2019-2026 sull'arto inferiore. Le zone con più righe deboli, cioè rematori, spalle, core e adduttori, sono proprio quelle senza alcuno studio di crescita. Due conseguenze pratiche:

1. **Conviene salvare per ogni riga il grado e la fonte**, come già prevede la regola R10 del primo studio. Così una nuova RM su rematori o affondi aggiorna in blocco tutte le righe meccanicamente uguali.
2. **Le promozioni a co-principale proposte qui su base EMG vanno tenute come reversibili.** Riguardano trapezio medio nei rematori, trapezio alto nelle tirate e trapezio basso nello Y raise. La ricerca recente ha già ridimensionato più di una volta l'EMG: hip thrust contro squat, capi del bicipite.

La direzione probabile è meno sotto-muscoli in alto e più co-principali in basso. Il database deve poterla seguire senza riscrivere le righe a mano.

## 8. Tabella completa delle correzioni proposte

La tabella contiene tutte le 109 righe da correggere o incerte, in ordine di priorità e poi di numero. Le altre 141 righe sono corrette e sono elencate per gruppo nella sezione 3.

Legenda:

- **Pr.:** priorità (P1 errori di dati, P2 crescita misurata, P3 EMG o biomeccanica, P4 descrizioni).
- **Attuale:** etichetta del muscolo / sotto-muscolo / altri principali, se presenti / secondari.
- **«Altri principali»:** la colonna dei co-principali.

| Pr. | # | Esercizio | Attuale (muscolo / sotto / secondari) | Verdetto | Azione proposta | Grado | Motivo e fonti |
|---|---|---|---|---|---|---|---|
| P1 | 8 | Dip alle parallele | Petto basso / petto_basso / sec.: tricipiti, delt_ant | da correggere | sotto «petto» (tutto il muscolo); altri principali: tricipiti; togliere petto_basso; nome «Dip alle parallele, busto inclinato» | debole | nessun dato sul petto basso nei dip; tricipite molto attivo alla sbarra (1,04 mV) [[bench-bar-and-ring-dips-do-kinematics-and-muscle-activity-differ]]; incoerente con il n. 43 [[interim-report-pec-regional-and-pullover]] |
| P1 | 18 | Pullover ai cavi | Schiena / gran_dorsale / sec.: grande_rotondo, tri_lungo, petto_medio | da correggere | unire con il n. 106 (stesso gesto); secondari: grande_rotondo, tri_lungo, petto (gruppo) | moderata | nel pulldown a braccia tese dorsale e tricipite sono massimi; il pullover col bilanciere carica più il petto [[effects-of-the-pullover-exercise-on-the-pectoralis-major-and-latissimus-dorsi-mu]] [[interim-report-pec-regional-and-pullover]] |
| P1 | 31 | Curl su panca inclinata | Bicipiti (capo lungo) / bic_lungo / sec.: bic_breve, brachiale | da correggere | sotto bicipiti (nessun capo); secondari brachiale, brachioradiale; togliere bic_breve | debole-moderata | l’RM misura il bicipite intero (+22,1% vs +18,9% del curl Scott), non i capi [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]] |
| P1 | 32 | Bayesian curl ai cavi | Bicipiti (capo lungo) / bic_lungo / sec.: bic_breve, brachiale | da correggere | sotto bicipiti; secondari brachiale, brachioradiale | debole | nessuno studio separa i capi [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]] [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| P1 | 33 | Spider curl | Bicipiti (capo breve) / bic_breve / sec.: bic_lungo, brachiale, brachioradiale | da correggere | sotto bicipiti; secondari brachiale, brachioradiale (in quest’ordine) | debole | braccio davanti = più brachiale, non più capo breve [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]] |
| P1 | 34 | Curl alla Scott | Bicipiti (capo breve) / bic_breve / sec.: bic_lungo, brachiale, brachioradiale | da correggere | sotto bicipiti; altri principali: brachiale; secondari brachioradiale | debole-moderata (1 RM) | nel curl Scott il brachiale cresce +21,1%, il bicipite +18,9% [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]] |
| P1 | 42 | French press manubrio | Tricipiti / tri_lungo / sec.: tri_laterale, tri_mediale | da correggere | etichetta «Tricipiti (capo lungo)» come i n. 41 e 157 (il sotto è già tri_lungo) | moderata (estrapolata) | braccio sopra la testa: capo lungo +28,5% vs +19,6% [[interim-report-arms-elbow-flexors-and-triceps-heads]] [[final_report_muscle-taxonomy-exercise-emg-c4d762]] |
| P1 | 53 | Leg raises | Addome / retto_addome / altri princ.: ileopsoas / sec.: ileopsoas, retto_femorale, obliqui | da correggere | togliere ileopsoas dai sotto-secondari (è già in «altri principali») | moderata | codice contato due volte; il carico è dei flessori dell’anca [[interim-report-calves-adductors-trunk-and-ambiguous-names]] [[final_report_muscle-taxonomy-exercise-emg-c4d762]] |
| P1 | 72 | Stacco a gambe tese | Femorali / femorali / sec.: gluteo_grande, grande_adduttore, erettori | da correggere | correggere la descrizione: non «più femorali» ma «più glutei, meno semitendinoso del rumeno» | moderata (EMG) | l’affermazione attuale è al contrario [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| P1 | 76 | Affondi indietro | Glutei / gluteo_grande / sec.: vasti, grande_adduttore, gluteo_medio | da correggere | muscolo Quadricipiti › vasti; altri principali: gluteo_grande (stessa riga del n. 247) | debole-moderata | due affondi indietro con principali diversi (n. 76 Glutei, n. 247 Quadricipiti) [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]]; vasti 60-75% MVIC nell’affondo indietro [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| P1 | 79 | Step-up | Glutei / gluteo_grande / sec.: vasti, gluteo_medio, grande_adduttore | da correggere | come il n. 204: Quadricipiti › vasti; altri principali: gluteo_grande | debole-moderata | stesso gesto con due principali (n. 79 vs n. 204) [[interim-report-calves-adductors-trunk-and-ambiguous-names]]; quadricipiti molto attivi nello step-up [[comparison-of-thigh-muscle-activations-in-single-leg-exercises-bench-squat-step]] |
| P1 | 86 | Tibialis raise | Altro / tibiale_ant / sec.: - | da correggere | muscolo Tibiali › tibiale anteriore (oggi «Altro») | moderata (anatomia) | cambio già deciso nel primo studio e mai applicato [[final_report_muscle-taxonomy-exercise-emg-c4d762]] |
| P1 | 102 | Pullover manubrio | Petto / petto_medio / altri princ.: gran_dorsale / sec.: gran_dorsale, tri_lungo, grande_rotondo, dentato_ant | da correggere | togliere gran_dorsale dai sotto-secondari (è già in «altri principali») | moderata (EMG) | codice contato due volte; nel pullover libero il pettorale supera il dorsale [[effects-of-the-pullover-exercise-on-the-pectoralis-major-and-latissimus-dorsi-mu]] |
| P1 | 141 | Rematore alto al cavo | Deltoidi posteriori / delt_post / sec.: trap_medio, trap_inf, romboidi, cuffia | da correggere | doppione del Face pull (n. 27): stessi codici e stessa descrizione; unire o rinominare «Face pull alla corda» | debole | codici identici al n. 27 [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| P1 | 143 | Extrarotazione ai cavi | Deltoidi posteriori / cuffia / sec.: delt_post | da correggere | etichetta muscolo: Spalle › Cuffia dei rotatori (oggi «Deltoidi posteriori»); delt_post resta secondario | moderata (EMG) | in extrarotazione lavora l’infraspinato più del deltoide posteriore [[selective-activation-of-the-infraspinatus-during-various-shoulder-external-rotat]] [[regional-electromyography-of-the-infraspinatus-and-supraspinatus-muscles-during]] |
| P1 | 150 | Drag curl | Bicipiti (capo lungo) / bic_lungo / sec.: bic_breve, brachiale | da correggere | sotto bicipiti; secondari brachiale, brachioradiale | debole | come il n. 31 [[full-article-exercise-specific-preferential-hypertrophy-of-individual-elbow-flex]] |
| P1 | 151 | Curl concentrato al cavo | Bicipiti (capo breve) / bic_breve / sec.: bic_lungo, brachiale, brachioradiale | da correggere | sotto bicipiti (come il Curl concentrato, n. 36) | debole | due righe dello stesso gesto con capi diversi [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| P1 | 176 | Hanging knee raise | Addome / retto_addome / altri princ.: ileopsoas / sec.: ileopsoas, obliqui, retto_femorale, flessori_polso | da correggere | togliere ileopsoas dai sotto-secondari (è già in «altri principali») | moderata | codice contato due volte; il carico è dei flessori dell’anca [[interim-report-calves-adductors-trunk-and-ambiguous-names]] [[final_report_muscle-taxonomy-exercise-emg-c4d762]] |
| P1 | 177 | Toes to bar | Addome / retto_addome / altri princ.: ileopsoas / sec.: ileopsoas, obliqui, gran_dorsale, flessori_polso | da correggere | togliere ileopsoas dai sotto-secondari (è già in «altri principali») | moderata | codice contato due volte; il carico è dei flessori dell’anca [[interim-report-calves-adductors-trunk-and-ambiguous-names]] [[final_report_muscle-taxonomy-exercise-emg-c4d762]] |
| P1 | 178 | Leg raises alla sedia romana | Addome / retto_addome / altri princ.: ileopsoas / sec.: ileopsoas, obliqui | da correggere | togliere ileopsoas dai sotto-secondari (è già in «altri principali») | moderata | codice contato due volte; il carico è dei flessori dell’anca [[interim-report-calves-adductors-trunk-and-ambiguous-names]] [[final_report_muscle-taxonomy-exercise-emg-c4d762]] |
| P1 | 204 | Step-up frontale alto | Quadricipiti / vasti / sec.: gluteo_grande, gluteo_medio | da correggere | altri principali: gluteo_grande (stessa riga del n. 79) | debole-moderata | [[comparison-of-thigh-muscle-activations-in-single-leg-exercises-bench-squat-step]] [[hip-muscle-activation-during-the-lunge-single-leg-squat-and-step-up-and-over-exe]] |
| P2 | 35 | Hammer curl | Brachiale / brachiale / sec.: brachioradiale, bicipiti | incerto | etichetta gruppo Bicipiti › brachiale (non «Brachiale»); tenere | debole | il brachiale non si misura con EMG di superficie; nessuna RM con presa neutra [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| P2 | 61 | Hack squat | Quadricipiti / vasti / sec.: gluteo_grande, grande_adduttore, retto_femorale | da correggere | togliere retto_femorale; altri principali: gluteo_grande, grande_adduttore; descrizione: la posizione dei piedi non cambia il muscolo | moderata (analogia con la pressa) | nella pressa il retto femorale cresce solo +1,1%, gluteo +15,4%, grande adduttore +6,2% [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| P2 | 62 | Squat bilanciere | Quadricipiti / vasti / sec.: gluteo_grande, grande_adduttore, soleo, erettori | da correggere | altri principali: gluteo_grande, grande_adduttore; togliere soleo | forte (RM) | squat profondo: gluteo +6,7%, adduttori +6,2%, retto femorale e femorali fermi [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]] [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| P2 | 63 | Front squat | Quadricipiti / vasti / sec.: gluteo_grande, grande_adduttore, soleo, erettori, retto_addome | da correggere | altri principali: gluteo_grande, grande_adduttore; togliere soleo e retto_addome | moderata | come lo squat [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]] |
| P2 | 64 | Leg press | Quadricipiti / vasti / sec.: retto_femorale, gluteo_grande, grande_adduttore | da correggere | togliere retto_femorale; altri principali: gluteo_grande, grande_adduttore; descrizione: «piedi alti = glutei» non provato | forte (RM) | [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| P2 | 65 | Leg extension | Quadricipiti / retto_femorale / sec.: vasti | da correggere | altri principali: vasti (toglierli dai secondari); sotto retto_femorale come «enfasi»; descrizione: schienale reclinato | forte (RM) | retto femorale +13,2%, ma anche i vasti crescono +5-7% [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| P2 | 66 | Affondi camminati | Quadricipiti / vasti / sec.: gluteo_grande, grande_adduttore, gluteo_medio | da correggere | altri principali: gluteo_grande (regola unica per affondi e split squat) | debole-moderata (EMG + analogia) | passo lungo e busto inclinato alzano il gluteo [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]]; lo squat profondo fa crescere il gluteo quanto l’hip thrust [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| P2 | 67 | Bulgarian split squat | Quadricipiti / vasti / sec.: gluteo_grande, grande_adduttore, gluteo_medio | da correggere | altri principali: gluteo_grande (regola unica per affondi e split squat) | debole-moderata (EMG + analogia) | passo lungo e busto inclinato alzano il gluteo [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]]; lo squat profondo fa crescere il gluteo quanto l’hip thrust [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| P2 | 68 | Sissy squat | Quadricipiti / retto_femorale / sec.: vasti | incerto | come il n. 65 (retto_femorale + vasti) | debole | nessun dato sul sissy squat [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| P2 | 69 | Seated leg curl | Femorali / semitendinoso / sec.: bic_femorale, semimembranoso, gastrocnemio | da correggere | secondari nell’ordine: semimembranoso, bic_femorale (capo lungo), gastrocnemio; nota sul capo lungo | forte (RM) | da seduti crescono di più i biarticolari: capo lungo +14,4% vs +6,5% [[greater-hamstrings-muscle-hypertrophy-but-similar-medicine-science-in-sports-exe]] |
| P2 | 81 | Copenhagen plank | Adduttori / adduttore_lungo / sec.: obliqui, gluteo_medio | da correggere | sotto adduttori (tutto il gruppo) invece di adduttore_lungo; aggiungere grande_adduttore ai secondari | moderata (modello) | Copenhagen lungo = primo livello per tutti gli adduttori [[interim-report-calves-adductors-trunk-and-ambiguous-names]]; lo squeeze attiva l’adduttore lungo più del Copenhagen [[adductor-longus-activation-during-two-common-hip-adduction-exercises-british-jou]] |
| P2 | 82 | Squat sumo | Quadricipiti / vasti / sec.: grande_adduttore, adduttore_lungo, gluteo_grande | da correggere | altri principali: gluteo_grande, grande_adduttore; adduttore_lungo resta secondario | moderata | come lo squat [[effects-of-squat-training-with-different-depths-on-lower-limb-muscle-volumes-eur]] [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]; passo largo: più adduttore lungo all’EMG [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| P2 | 153 | Hammer curl alla corda | Brachiale / brachiale / sec.: brachioradiale, bicipiti | incerto | come il n. 35 | debole | come il n. 35 [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| P2 | 154 | Cross body hammer curl | Brachiale / brachiale / sec.: brachioradiale, bicipiti | incerto | come il n. 35 | debole | come il n. 35 [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| P2 | 192 | Goblet squat | Quadricipiti / vasti / sec.: gluteo_grande, grande_adduttore, soleo, erettori | da correggere | altri principali: gluteo_grande, grande_adduttore; togliere soleo | debole (analogia) | come lo squat, carico più basso [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| P2 | 193 | Squat con kettlebell | Quadricipiti / vasti / sec.: gluteo_grande, grande_adduttore, soleo, erettori | da correggere | altri principali: gluteo_grande, grande_adduttore; togliere soleo | debole (analogia) | come lo squat, carico più basso [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| P2 | 194 | Pendulum squat | Quadricipiti / vasti / sec.: gluteo_grande, grande_adduttore | da correggere | altri principali: gluteo_grande, grande_adduttore | debole (analogia) | come la pressa e l’hack [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| P2 | 195 | Belt squat | Quadricipiti / vasti / sec.: gluteo_grande, grande_adduttore | da correggere | altri principali: gluteo_grande, grande_adduttore | debole (analogia) | come la pressa e l’hack [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| P2 | 196 | Leg press a un piede | Quadricipiti / vasti / sec.: retto_femorale, gluteo_grande, gluteo_medio | da correggere | togliere retto_femorale; altri principali: gluteo_grande, grande_adduttore | moderata | come la pressa [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| P2 | 197 | Leg extension a una gamba | Quadricipiti / retto_femorale / sec.: vasti | da correggere | come il n. 65 | forte (RM) | [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]] |
| P2 | 198 | Affondi in avanti | Quadricipiti / vasti / sec.: gluteo_grande, grande_adduttore, gluteo_medio | da correggere | altri principali: gluteo_grande (regola unica per affondi e split squat) | debole-moderata (EMG + analogia) | passo lungo e busto inclinato alzano il gluteo [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]]; lo squat profondo fa crescere il gluteo quanto l’hip thrust [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| P2 | 199 | Affondi statici | Quadricipiti / vasti / sec.: gluteo_grande, grande_adduttore, gluteo_medio | da correggere | altri principali: gluteo_grande (regola unica per affondi e split squat) | debole-moderata (EMG + analogia) | passo lungo e busto inclinato alzano il gluteo [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]]; lo squat profondo fa crescere il gluteo quanto l’hip thrust [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| P2 | 200 | Affondi al Smith | Quadricipiti / vasti / sec.: gluteo_grande, grande_adduttore | da correggere | altri principali: gluteo_grande (regola unica per affondi e split squat) | debole-moderata (EMG + analogia) | passo lungo e busto inclinato alzano il gluteo [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]]; lo squat profondo fa crescere il gluteo quanto l’hip thrust [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| P2 | 202 | Pistol squat | Quadricipiti / vasti / sec.: gluteo_grande, gluteo_medio, grande_adduttore | da correggere | altri principali: gluteo_grande | debole-moderata | nello squat a una gamba il gluteo grande è più attivo che nell’affondo [[hip-muscle-activation-during-the-lunge-single-leg-squat-and-step-up-and-over-exe]] |
| P2 | 203 | Wall sit | Quadricipiti / vasti / sec.: retto_femorale | da correggere | togliere retto_femorale | moderata | il retto femorale non cresce con anca e ginocchio che estendono insieme [[hypertrophic-effects-of-single-versus-medicine-science-in-sports-exercise]]; basso nel wall squat [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| P2 | 205 | Spanish squat con elastico | Quadricipiti / vasti / sec.: retto_femorale | da correggere | altri principali: retto_femorale (toglierlo dai secondari) | moderata (EMG) | retto femorale 91,5% MVIC nello Spanish squat contro 36,5 nello squat [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| P2 | 207 | Stacco rumeno a una gamba | Femorali / femorali / sec.: gluteo_grande, gluteo_medio | da correggere | altri principali: gluteo_grande | moderata-debole (EMG) | gluteo grande alto quanto o più del bicipite femorale [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| P2 | 211 | Kettlebell swing | Femorali / femorali / sec.: gluteo_grande, erettori | incerto | altri principali: gluteo_grande; sotto femorali | debole | EMG alta di semitendinoso e glutei; nessuna RM [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| P2 | 223 | Affondi laterali | Glutei / gluteo_grande / sec.: vasti, adduttori | incerto | Quadricipiti › vasti; altri principali: gluteo_grande, grande_adduttore; «adduttori» → grande_adduttore | debole | nessuno studio; carico su ginocchio e anca [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| P2 | 224 | Curtsy lunge | Glutei / gluteo_grande / sec.: gluteo_medio, vasti, adduttori | incerto | stessa logica del n. 223; «adduttori» → grande_adduttore | debole | nessuno studio [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| P2 | 229 | Cossack squat con peso | Adduttori / grande_adduttore / sec.: vasti, gluteo_grande, adduttore_lungo | incerto | Quadricipiti › vasti; altri principali: grande_adduttore, gluteo_grande | debole | nessuno studio; stessa logica del n. 223 [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| P2 | 247 | Kettlebell goblet lunge | Quadricipiti / vasti / sec.: gluteo_grande, grande_adduttore, gluteo_medio | da correggere | altri principali: gluteo_grande (regola unica per affondi e split squat) | debole-moderata (EMG + analogia) | passo lungo e busto inclinato alzano il gluteo [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]]; lo squat profondo fa crescere il gluteo quanto l’hip thrust [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] |
| P3 | 5 | Croci cavo alto | Petto basso / petto_basso / sec.: petto_medio, delt_ant | incerto | sotto petto_medio; petto_basso tra i secondari (come la panca declinata, n. 88) | debole | nessun dato regionale sulle croci; la direzione «dall’alto» somiglia alla declinata, che carica lo sternale [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]] |
| P3 | 6 | Croci cavi bassi | Petto alto / petto_alto / sec.: delt_ant, petto_medio | incerto | tenere petto_alto ma come enfasi debole; nessun cambio di codice | debole | nessun dato sulle croci ai cavi; il picco clavicolare è documentato solo per la spinta a ~30° [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]] |
| P3 | 13 | Rematore con bilanciere | Schiena / gran_dorsale / sec.: trap_medio, romboidi, delt_post, bicipiti, erettori | da correggere | altri principali: trap_medio, romboidi (gran_dorsale resta principale) | moderata-debole (solo EMG) | con gomiti larghi sale il trapezio medio senza calo del dorsale; nessuno studio di crescita [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| P3 | 17 | T-bar row | Schiena / gran_dorsale / sec.: trap_medio, romboidi, delt_post, bicipiti, erettori | da correggere | altri principali: trap_medio, romboidi | debole | per analogia con il n. 13 [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| P3 | 27 | Face pull | Deltoidi posteriori / delt_post / sec.: trap_medio, trap_inf, romboidi, cuffia | incerto | lasciare delt_post; nessuna promozione finché non ci sono dati | debole | nessuno studio sul face pull; solo biomeccanica [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| P3 | 29 | Curl bilanciere EZ | Bicipiti / bicipiti / sec.: brachiale, brachioradiale, delt_ant | da correggere | togliere delt_ant dai secondari (manca in tutti gli altri curl) | debole | il deltoide anteriore stabilizza soltanto [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| P3 | 43 | Dip alle parallele (tricipiti) | Tricipiti / tricipiti / sec.: petto_basso, delt_ant | da correggere | petto_basso → petto (gruppo) nei secondari; nome «busto dritto» | debole | nessun dato sul petto basso nei dip [[bench-bar-and-ring-dips-do-kinematics-and-muscle-activity-differ]] [[interim-report-pec-regional-and-pullover]] |
| P3 | 48 | Reverse curl | Avambracci / brachioradiale / sec.: brachiale, estensori_polso, bicipiti | incerto | tenere brachioradiale «per convenzione»; ordine secondari: brachiale, bicipiti, estensori_polso | debole | con presa prona il bicipite cala ma il brachioradiale non sale [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| P3 | 54 | Dragon flag | Addome / retto_addome / sec.: obliqui, gran_dorsale, ileopsoas | incerto | lasciare | debole | nessun EMG [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| P3 | 57 | Pallof press | Addome / obliqui / sec.: trasverso, retto_addome, gluteo_medio | da correggere | togliere gluteo_medio dai secondari | debole | nessun EMG sul Pallof; anti-rotazione del busto [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| P3 | 58 | Hyperext | Lombari / erettori / sec.: femorali, gluteo_grande | incerto | altri principali: gluteo_grande; erettori restano sotto | debole | alla panca romana si estende soprattutto l’anca [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| P3 | 60 | Superman | Lombari / erettori / sec.: gluteo_grande, trap_inf, delt_post | incerto | lasciare | debole | nessun dato [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| P3 | 80 | Adductor machine | Adduttori / adduttori / sec.: gluteo_grande | da correggere | togliere gluteo_grande dai secondari | debole | nessun EMG sulla macchina; l’angolo d’anca non cambia l’adduttore lungo [[joint-torque-and-electromyographic-activity-during-eccentric-exercise-for-hip-ad]] |
| P3 | 91 | Chest press inclinata macchina | Petto alto / petto_alto / sec.: delt_ant, tricipiti | incerto | tenere petto_alto; segnalare che con schienale oltre 45° lavora di più il deltoide anteriore | debole | oltre 45° sale il deltoide e cala il pettorale [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]] |
| P3 | 94 | Croci manubri panca inclinata | Petto alto / petto_alto / sec.: delt_ant, petto_medio | incerto | tenere petto_alto come enfasi debole | debole | estrapolato dalla panca a 30°; nessun dato sulle croci [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]] [[interim-report-pec-regional-and-pullover]] |
| P3 | 97 | Svend press | Petto / petto_medio / sec.: petto_alto, delt_ant | incerto | togliere petto_alto dai secondari | debole | nessuno studio sullo Svend press [[interim-report-pec-regional-and-pullover]] |
| P3 | 98 | Push-up declinati | Petto alto / petto_alto / sec.: delt_ant, tricipiti, dentato_ant | incerto | tenere petto_alto (debole); delt_ant primo secondario | debole | piedi rialzati = spinta inclinata, solo per analogia [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]] |
| P3 | 99 | Push-up inclinati | Petto basso / petto_basso / sec.: tricipiti, delt_ant | da correggere | sotto petto_medio; petto_basso secondario; aggiungere dentato_ant | debole | mani rialzate = spinta declinata, che carica lo sternale [[electromyographic-activity-of-the-pectoralis-major-muscle-during-traditional-ben]]; dentato alto nel push-up inclinato [[interim-report-pec-regional-and-pullover]] |
| P3 | 110 | Rematore Pendlay | Schiena / gran_dorsale / sec.: trap_medio, romboidi, delt_post, bicipiti, erettori | da correggere | altri principali: trap_medio, romboidi | debole | variante del n. 13 [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| P3 | 112 | Rematore manubri su panca inclinata | Schiena / gran_dorsale / sec.: trap_medio, romboidi, delt_post, bicipiti | incerto | se i gomiti si aprono a 60-90°: trap_medio e romboidi in altri principali; altrimenti lasciare | debole | decide l’apertura dei gomiti, non l’attrezzo [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| P3 | 114 | Rematore macchina | Schiena / gran_dorsale / sec.: trap_medio, romboidi, delt_post, bicipiti | incerto | come il n. 112: dipende dalle maniglie (neutre = dorsale; larghe = trapezio medio) | debole | nessun dato sulla macchina [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| P3 | 116 | Seal row | Schiena / gran_dorsale / sec.: trap_medio, romboidi, delt_post, bicipiti | incerto | probabile trap_medio + romboidi in altri principali (bilanciere, gomiti larghi) | debole | nessun dato diretto [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| P3 | 120 | Stacco da terra | Glutei / gluteo_grande / sec.: erettori, femorali, vasti, grande_adduttore, trap_sup, flessori_polso | incerto | tenere Glutei (momento d’anca), senza promettere più delle prove | debole | EMG: erettori e quadricipiti più alti, ma lavorano da stabilizzatori; nessuna RM [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| P3 | 121 | Rack pull | Glutei / gluteo_grande / sec.: erettori, trap_sup, femorali, flessori_polso | incerto | tenere Glutei (momento d’anca), senza promettere più delle prove | debole | EMG: erettori e quadricipiti più alti, ma lavorano da stabilizzatori; nessuna RM [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| P3 | 122 | Pullover macchina | Schiena / gran_dorsale / sec.: grande_rotondo, tri_lungo, petto_basso | incerto | tenere Dorsali; dichiarare l’incoerenza con il pullover manubrio (n. 102) | debole | nessun EMG sulla macchina; nel pullover libero il petto domina [[effects-of-the-pullover-exercise-on-the-pectoralis-major-and-latissimus-dorsi-mu]] |
| P3 | 126 | Tirata al mento con cavo | Deltoidi laterali / delt_lat / sec.: trap_sup, delt_ant, bicipiti | da correggere | altri principali: trap_sup; togliere bicipiti | moderata (EMG) | con presa larga lavorano deltoide e trapezio, il bicipite cala [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| P3 | 128 | Shoulder press macchina | Deltoidi anteriori / delt_ant / sec.: delt_lat, tricipiti | da correggere | aggiungere trap_sup ai secondari (come gli altri lenti) | debole | coerenza con i n. 20, 127, 129 [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| P3 | 130 | Landmine press | Deltoidi anteriori / delt_ant / sec.: petto_alto, tricipiti, dentato_ant | incerto | tenere delt_ant; petto_alto possibile co-principale | debole | spinta obliqua, nessun EMG [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| P3 | 137 | Tirata al mento manubri | Deltoidi laterali / delt_lat / sec.: trap_sup, delt_ant, bicipiti | da correggere | altri principali: trap_sup; togliere bicipiti | moderata (EMG) | come il n. 126 [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| P3 | 138 | Y raise ai cavi | Deltoidi laterali / delt_lat / sec.: trap_inf, delt_post | da correggere | altri principali: trap_inf; aggiungere dentato_ant | debole | sopra 90° il deltoide perde leva; Y prono = trapezio basso [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| P3 | 142 | Face pull con elastico | Deltoidi posteriori / delt_post / sec.: trap_medio, trap_inf, romboidi, cuffia | incerto | come il n. 27 | debole | come il n. 27 [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| P3 | 163 | Dip alla macchina | Tricipiti / tricipiti / sec.: petto_basso, delt_ant | da correggere | petto_basso → petto (gruppo) | debole | come il n. 43 [[interim-report-pec-regional-and-pullover]] |
| P3 | 167 | Wrist roller | Avambracci / flessori_polso / sec.: estensori_polso, delt_ant | incerto | estensori_polso in altri principali (si arrotola nei due sensi) | debole | solo anatomia [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| P3 | 168 | Appeso alla sbarra | Avambracci / flessori_polso / sec.: gran_dorsale, trap_inf | incerto | togliere gran_dorsale e trap_inf, salvo «appeso attivo» | debole | presa isometrica; solo anatomia [[interim-report-arms-elbow-flexors-and-triceps-heads]] |
| P3 | 174 | Crunch inverso | Addome / retto_addome / sec.: obliqui, ileopsoas | da correggere | aggiungere retto_femorale ai secondari | moderata (EMG) | retto femorale alto nel crunch inverso [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| P3 | 181 | Plank laterale | Addome / obliqui / sec.: quadrato_lombi, trasverso, gluteo_medio, retto_addome | da correggere | gluteo_medio primo secondario; retto_addome ultimo o via | moderata (EMG) | plank laterale: obliqui e medio gluteo alti, retto basso [[electromyographic-analysis-of-gluteus-medius-and-gluteus-maximus-during-rehabili]] [[comparing-the-electromyography-activity-of-core-muscles-during-side-plank-exerci]] [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| P3 | 182 | Hollow hold | Addome / retto_addome / sec.: obliqui, trasverso, ileopsoas | incerto | lasciare | debole | nessun EMG [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| P3 | 183 | Dead bug con peso | Addome / retto_addome / sec.: obliqui, trasverso | da correggere | aggiungere ileopsoas ai secondari | debole | le gambe si muovono sull’anca [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| P3 | 184 | Mountain climber | Addome / retto_addome / sec.: ileopsoas, delt_ant, obliqui | incerto | valutare ileopsoas in altri principali come nei leg raise | debole | nessun dato [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| P3 | 187 | Plank con tocco della spalla | Addome / obliqui / sec.: trasverso, retto_addome, delt_ant, gluteo_medio | incerto | principale probabile retto_addome come il plank; obliqui secondari | debole | nessun dato [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| P3 | 190 | Back extension 45° con peso | Lombari / erettori / sec.: femorali, gluteo_grande | incerto | come il n. 58 | debole | come il n. 58 [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| P3 | 191 | Squat Smith | Quadricipiti / vasti / sec.: gluteo_grande, grande_adduttore, soleo | da correggere | togliere soleo; glutei e adduttori restano secondari (piedi avanti) | debole | nessun dato sullo Smith [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| P3 | 201 | Squat a corpo libero | Quadricipiti / vasti / sec.: gluteo_grande, grande_adduttore, soleo | da correggere | togliere soleo | debole | carico basso; nessun dato [[interim-report-leg-compounds-vasti-rf-glutes-adductors-hamstrings]] |
| P3 | 221 | Abduzioni con elastico | Glutei / gluteo_medio / sec.: gluteo_grande, gluteo_piccolo | da correggere | aggiungere tfl ai secondari (come i n. 75 e 220) | debole | coerenza tra abduzioni [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| P3 | 222 | Frog pump | Glutei / gluteo_grande / sec.: gluteo_medio | incerto | lasciare | debole | nessuno studio [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| P3 | 227 | Adduzioni ai cavi | Adduttori / adduttore_lungo / sec.: grande_adduttore | incerto | sotto adduttori (gruppo) invece di adduttore_lungo | debole | nessuno studio sul gesto; l’angolo d’anca non decide il capo [[joint-torque-and-electromyographic-activity-during-eccentric-exercise-for-hip-ad]] |
| P3 | 228 | Adduzioni con elastico | Adduttori / adduttore_lungo / sec.: grande_adduttore | incerto | sotto adduttori (gruppo) invece di adduttore_lungo | debole | nessuno studio sul gesto; l’angolo d’anca non decide il capo [[joint-torque-and-electromyographic-activity-during-eccentric-exercise-for-hip-ad]] |
| P3 | 237 | Saltelli sul posto | Polpacci / polpacci / sec.: vasti, gluteo_grande | da correggere | sotto gastrocnemio (soleo secondario); togliere vasti e gluteo_grande o segnarli deboli | debole | nei salti bassi lavora soprattutto la caviglia [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| P3 | 238 | Turkish get-up | Deltoidi anteriori / delt_ant / sec.: cuffia, obliqui, gluteo_grande, tricipiti, trap_sup | incerto | esercizio di stabilità: segnare «corpo intero»; delt_ant solo per convenzione | debole | nessun dato [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| P3 | 239 | Kettlebell clean | Glutei / gluteo_grande / sec.: femorali, trap_sup, erettori, flessori_polso | incerto | tenere; segnare «corpo intero» | debole | nessuno studio [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| P3 | 240 | Kettlebell snatch | Glutei / gluteo_grande / sec.: femorali, delt_ant, trap_sup, erettori | incerto | tenere; segnare «corpo intero» | debole | nessuno studio [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| P3 | 242 | Burpee | Quadricipiti / vasti / sec.: petto_medio, tricipiti, delt_ant, gluteo_grande, polpacci | incerto | segnare «corpo intero/condizionamento» | debole | esercizio composito [[interim-report-pec-regional-and-pullover]] |
| P3 | 244 | Battle rope | Deltoidi anteriori / delt_ant / sec.: delt_lat, bicipiti, tricipiti, obliqui, avambracci | incerto | segnare «corpo intero/condizionamento»; delt_ant + delt_lat plausibili | debole | nessun dato [[interim-report-back-and-shoulders-rows-pulldowns-deltoid-heads]] |
| P3 | 246 | Clean con bilanciere | Glutei / gluteo_grande / sec.: femorali, vasti, trap_sup, erettori, gastrocnemio | incerto | tenere; segnare «corpo intero»; valutare vasti in altri principali | debole | nessuno studio [[interim-report-posterior-chain-hamstring-heads-and-hinge-primaries]] |
| P3 | 250 | Windmill con kettlebell | Addome / obliqui / sec.: gluteo_medio, femorali, quadrato_lombi, cuffia | incerto | lasciare Addome › obliqui; la cuffia oggi appare come «Deltoidi posteriori» nel testo | debole | nessun dato [[interim-report-calves-adductors-trunk-and-ambiguous-names]] |
| P4 | 4 | Chest manubri 45° | Petto alto / petto_alto / sec.: delt_ant, tricipiti, petto_medio | da correggere | descrizione «panca a circa 30°» (non 30-45°); muscolo e sotto restano | moderata | picco del petto alto a 30°, oltre 45° prevale il deltoide anteriore [[effect-of-five-bench-inclinations-on-the-electromyographic-activity-of-the-pecto]] |
