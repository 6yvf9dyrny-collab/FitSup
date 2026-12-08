# Synthesis plan

## Core thesis
La tassonomia può e deve essere anatomicamente granulare (17 gruppi, ~45 sotto-muscoli, nomi italiani chiari), ma l'attribuzione di un capo/fascio a un esercizio regge solo in pochi casi dimostrati con misure di crescita (RM/ecografia): negli altri il database registra il muscolo intero e segnala l'evidenza come moderata, debole o discordante. Il risultato è la proposta in `tools/tassonomia-muscoli.json`: 250 esercizi, 27 cambi, forte 5 / moderata 117 / debole 113 / discordante 15.

## Strongest beats
1. **EMG ≠ crescita** (A, B): hip thrust vs squat, pec deck uniforme, calf seduto; quindi EMG da sola = massimo «moderata».
2. **Motore primario, non EMG massima** (A): stacco → grande gluteo (discordante), erettori stabilizzatori; leg raise → ileopsoas co-principale.
3. **Bicipite: muscoli sì, capi no** (C): Kobayashi/Maeo 2026; Zabaleta-Korta 2023; 8 curl perdono il capo.
4. **Le divisioni che reggono** (C): panca inclinata 30-45° → fascio clavicolare; overhead extension → capo lungo; leg extension → retto femorale, squat → vasti; calf in piedi → gastrocnemio.
5. **Due livelli: catalogo vs mostrato** (B): l'app memorizza il sotto-muscolo ma mostra il muscolo intero dove l'evidenza è debole; proporre campo/regola.
6. **Regola dei gomiti nei rematori** (A, C): gomiti stretti → gran dorsale; larghi → trapezio medio/romboidi (Padovan 2025); pulley barra larga.

## Section structure
Use the 8 required_section_headings literally, in order. Short executive summary under the H1 title before section 1 (no extra H2).

## Per-section commitments
- §1: tabella dei 17 gruppi con sotto-muscoli e nome anatomico; spiegare i tre fasci del pettorale (Haładaj 2019) e perché il gastrocnemio non si divide mediale/laterale, i capi del bicipite restano in catalogo ma non si attribuiscono.
- §2: regole di denominazione italiana + tabella di migrazione dalle 24 etichette attuali; elenco dei 27 cambi (compatto).
- §3: petto (inclinata sì, pec deck no, declinata = piana per lo sternocostale, petto basso = inferenza anatomica), spalle (deltoide laterale solido; tirata al mento al cavo → deltoide laterale), tricipiti (solo capo lungo sopra la testa).
- §4: tirate verticali (presa cambia i secondari, Lu 2026), rematori (gomiti), bicipiti (beat 3), avambracci (anatomia, nessun EMG specifico; reverse curl discordante).
- §5: quadricipiti (beat 4), femorali (leg curl → semitendinoso; cerniere senza capo), glutei/stacco (beat 2), adduttori (squat profondo e sumo → vasti principale; grande adduttore), polpacci, medio gluteo (Hoch 2025).
- §6: retto dell'addome unico (no alto/basso), obliqui, trasverso mai principale, plank → addome, erettori.
- §7: perché l'EMG non basta (cross-talk, normalizzazione, ampiezza); le 15 discordanti raggruppate per causa; lacune (hack squat, affondi, macchine abduttori/adduttori, avambracci, dorsale per presa con imaging).
- §8: regole R1-R10 operative per il database (motore primario; sotto-muscolo solo se le prove distinguono; scala evidenza e tipo_evidenza; co-principali; corpo intero; varianti di esecuzione; riconoscimento esercizi personalizzati con regole nome→muscolo e selettore a due livelli); implicazioni future.

## Where drafts disagreed
- Granularità mostrata: A difende la granularità del database, B vuole meno dettaglio mostrato. **Commit**: catalogo granulare + visualizzazione che mostra il sotto-muscolo solo se evidenza ≥ moderata e tipo distinto; B trattato come vincolo di interfaccia, non come rifiuto della tassonomia.
- Numeri «forte»: usare 5 (vedi conflicts).

## Length target
- structured. Pass 1 ≤ 6000 words; pass 2 final 4500-5000 words (hard ceiling 5200). Keep tables compact: no table listing all 250 exercises — refer to the mapping file for the complete list and show representative rows per family.
