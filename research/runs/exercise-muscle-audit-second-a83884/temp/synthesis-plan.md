# Synthesis plan

## Core thesis (1-2 sentences)
The FitSup database almost always names the right main muscle: only a handful of rows change group. Its real errors are structural: the «altri principali» column is essentially unused, the sub-muscle detail does not follow the evidence (heads named without data, hamstring heads not separable where MRI separates them), twin rows are coded differently, and a few plain data errors (cuffia label, double-counted codes). Several first-study decisions never reached the database, and a few first-study rules are overturned by growth data.

## The strongest argumentative beats
1. **What «principale» means** — from Draft B §1.2 and comparisons Tension 1. Measured growth > replicated normalized EMG > joint moment. EMG %MVIC is never compared between different muscles. This single definition decides every contested row.
2. **Kinoshita 2026 / Kubo 2019 MRI** — from Draft B. Leg press: glutes +147 cm³ vs whole quadriceps +84 cm³; grande adduttore +35 ≈ vasto laterale +36; rectus femoris does not grow in leg press (+1.1%, n.s.) but grows in leg extension (+13.2%). Hence gluteo_grande co-principal in heavy deep squats/leg press, retto_femorale out of multi-joint secondaries, leg extension = vasti + retto_femorale.
3. **The automated code check** — from Draft C §1.4. No invalid codes; 35 rows use a group id in the sub-muscle field («whole muscle» convention); «altri principali» used in 5 rows, always double-counted in the secondaries; cuffia printed as «Deltoidi posteriori» in 8 rows.
4. **First-study decisions never applied** — from Draft A §7.1. 19 of 27 applied; 7 not (biceps heads #31–34, #150, #151; Tibialis raise still «Altro»); 1 halfway (Extrarotazione #143).
5. **One granularity rule** — from comparisons Tension 3. Name a sub-muscle only where growth or replicated EMG separates it. This removes biceps heads, petto_basso as primary, adduttore_lungo on machines, and argues for splitting biceps femoris into long/short head (taxonomy 43 → 44) as a proposal.
6. **Hip thrust: high EMG, no growth** — from Draft B. VL EMG high but quadriceps do not grow ⇒ remove vasti from hip-thrust secondaries; EMG predicts growth poorly.
7. **Priority batches** — from Draft C. P1 data errors, P2 growth-backed changes, P3 EMG/biomechanics changes, P4 descriptions/names.

## Section structure (required, exact, in order)
## 1. Metodo: come sono stati verificati i muscoli
## 2. Verdetti in sintesi
## 3. Verifica esercizio per esercizio, per gruppo muscolare
## 4. Errori evidenti
## 5. Secondari mancanti o superflui
## 6. Nomi ambigui
## 7. Dove il primo studio va rivisto
## 8. Tabella completa delle correzioni proposte

H1 title + a short bold «Sintesi» paragraph before section 1.

## Per-section commitments
### Section 1
- Evidence hierarchy, definition of «principale», verdict labels (corretto / da correggere / incerto), evidence grades (forte / moderata / debole), priority labels P1–P4, limits (no growth data for back, shoulders, trunk). Plain-language primer first. ~450 words.
### Section 2
- One count table of verdicts (recounted from the final §8 table) and a short list of the 6 conclusions that matter. Tension 2 (empty co-primary column) leads. ~400 words.
### Section 3
- One short subsection per muscle group (17 groups; small groups may be merged). For each: the row numbers judged corretto (compact list, numbers only), then one or two sentences on the rows to fix or uncertain, pointing to §8. Do NOT repeat the per-row corrections here. ~1,300 words.
### Section 4
- Consolidated list of plain errors: wrong group (#76, #79), twin rows coded differently (#76/#247, #79/#204, #18/#106/#102/#122 pullover, dips #8/#43, «Kickback» triceps vs glute), cuffia label (8 rows + #143), double-counted codes (#53, #102, #176–178), stiff-leg description backwards (#72), French press label (#42), #86 label. One resolution each. ~450 words.
### Section 5
- Superfluous (vasti in hip thrust, retto_femorale in squats/leg press, bic_breve/bic_lungo pairs, delt_post added by mistake) and missing (gluteo_grande and grande_adduttore co-principal in deep squats/leg press, brachiale in Scott curl, tricipiti co-principal in dips, gran_dorsale co-principal in barbell pullover). ~450 words.
### Section 6
- Ambiguous names: dips, kickback, pullover pair, hyperext/back extension/reverse hyper, «Chest manubri», «30–45°», glute bridge vs hip thrust. Proposed names. ~300 words.
### Section 7
- Two lists (comparisons Tension 5): (a) first-study decisions never applied; (b) first-study rules overturned or downgraded by evidence (glute/adductor co-principal, leg extension vasti+RF, incline = moderata and ~30°, soleus parity seated vs standing with correct attribution to Kinoshita/Maeo 2023, hamstring head split, stiff-leg). Plus (c) confirmed rules. ~550 words.
### Section 8
- ONE table with every row that is «da correggere» or «incerto» (about 100–115 rows), ordered by priority then row number. Columns: Pr. | # | Esercizio | Attuale (breve) | Verdetto | Correzione proposta | Grado | Fonte. Cells terse (≤ 15 words); ONE wikilink per row. Close with one line: «Tutte le altre righe sono corrette: vedi §3». ~2,300 words.

## Where drafts disagreed
See synthesis-conflicts.md — its verdicts are binding. Commit, do not hedge.

## Length target — HARD
- response_format: structured. The ship gate counts words with str.split() over the whole report (tables and wikilinks included) and fails above 6,000.
- Pass 1 target: ≤ 7,000 words.
- Pass 2 final target: 5,000–5,600 words. Never above 5,800.
- To fit: §8 lists only rows to fix/uncertain; correct rows appear only as numbers in §3; one citation per table row; no prose repetition between §3 and §8.

## Language
Plain Italian, full accents (è, può, perché), «caporali» for quotes. No English pipeline vocabulary in the prose (no «draft», «interim», «locus», «pipeline»). Wikilink ids are fine.
