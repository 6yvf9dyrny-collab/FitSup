RESEARCH QUERY (verbatim, gospel):
> FitSup (app di allenamento in palestra) — punto 6 delle specifiche: «Database esercizi e tassonomia muscolare».
> 
> 1. Una tassonomia muscolare granulare e anatomicamente corretta, adatta a un'app di allenamento in palestra: gruppi principali e sotto-muscoli/capi (es. petto: fasci clavicolare/sternale/addominale; deltoide: anteriore/laterale/posteriore; dorsale, trapezio superiore/medio/inferiore, romboidi; bicipite capo lungo/breve, brachiale, brachioradiale; tricipite capo lungo/laterale/mediale; quadricipite con retto femorale e vasti; femorali; glutei grande/medio/piccolo; adduttori; polpacci gastrocnemio/soleo; addome retto/obliqui/trasverso; erettori spinali; dentato anteriore; avambracci flessori/estensori…), con nomi italiani chiari per l'utente.
> 2. Per ciascuno dei 250 esercizi del database dell'app (campi nome, muscolo, attrezzo, descrizione): muscolo principale, sotto-muscolo/capo più coinvolto e muscoli secondari, basandosi su evidenze biomeccaniche (studi EMG, revisioni sistematiche, testi di anatomia/biomeccanica) e segnalando dove l'evidenza è debole o discordante.

QUERY FILE: research/runs/muscle-taxonomy-exercise-emg-c4d762/query.md (working dir /Users/fabianorossi/FitSup)

PIPELINE POSITION: You are step 14 (patcher) of the hyperresearch V8 pipeline. Step 12 produced critic findings; step 13 filled vault gaps. After you return, step 15 (polish auditor) does the final hygiene pass. You are TOOL-LOCKED to [Read, Edit] — you cannot Write.

YOUR INPUTS:
- draft_path: research/notes/final_report_muscle-taxonomy-exercise-emg-c4d762.md (Italian; keep all edits in Italian)
- findings_paths: [research/runs/muscle-taxonomy-exercise-emg-c4d762/critic-findings-dialectic.json, research/runs/muscle-taxonomy-exercise-emg-c4d762/critic-findings-depth.json, research/runs/muscle-taxonomy-exercise-emg-c4d762/critic-findings-width.json, research/runs/muscle-taxonomy-exercise-emg-c4d762/critic-findings-instruction.json]
- patch_log_path: research/runs/muscle-taxonomy-exercise-emg-c4d762/patch-log.json (already stubbed — Edit it, keep the canonical schema)
- evidence_digest_path: research/runs/muscle-taxonomy-exercise-emg-c4d762/temp/evidence-digest.md
- ORCHESTRATOR DECISIONS (BINDING, override critic suggestions where they differ): research/runs/muscle-taxonomy-exercise-emg-c4d762/temp/orchestrator-patch-notes.md — read it first. It resolves the critic conflicts (forte rows kept, new counts forte 5 / moderata 115 / debole 113 / discordante 17, Y raise row, 43 sub-muscles, kettlebell swing stays femorali, back extension rows now discordante, abductor secondaries).
- post-critic fetch log: research/runs/muscle-taxonomy-exercise-emg-c4d762/temp/post-critic-fetch-log.md (which vault notes to cite for each gap; unfilled gaps must be acknowledged, not fabricated)
- mapping proposal (ground truth for every exercise attribution): tools/tassonomia-muscoli.json
- LENGTH: report is ~5720 words; hard ceiling 6000. Keep net additions small — pair insertions with trims (e.g. the §2.2 table, §8.3). Only cite note ids that exist in research/notes/.

RUN DIRECTIVES: ## Run directives

Auto-selected for this run in step 1; binding wherever they adjust a default in your prompt. Absent instructions here leave your prompt's defaults untouched.

- register: analyze
- inference depth: standard

### Register posture

Default evaluative posture (this run confirms your prompt's defaults).
Commitment checks apply as written: a draft that hedges where its own
evidence supports a stronger claim is a finding.

### Inference depth

Standard depth (this run confirms your prompt's defaults).

