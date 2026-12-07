RESEARCH QUERY (verbatim, gospel):
> FitSup (app di allenamento in palestra) — punto 6 delle specifiche: «Database esercizi e tassonomia muscolare».
> 
> 1. Una tassonomia muscolare granulare e anatomicamente corretta, adatta a un'app di allenamento in palestra: gruppi principali e sotto-muscoli/capi (es. petto: fasci clavicolare/sternale/addominale; deltoide: anteriore/laterale/posteriore; dorsale, trapezio superiore/medio/inferiore, romboidi; bicipite capo lungo/breve, brachiale, brachioradiale; tricipite capo lungo/laterale/mediale; quadricipite con retto femorale e vasti; femorali; glutei grande/medio/piccolo; adduttori; polpacci gastrocnemio/soleo; addome retto/obliqui/trasverso; erettori spinali; dentato anteriore; avambracci flessori/estensori…), con nomi italiani chiari per l'utente.
> 2. Per ciascuno dei 250 esercizi del database dell'app (campi nome, muscolo, attrezzo, descrizione): muscolo principale, sotto-muscolo/capo più coinvolto e muscoli secondari, basandosi su evidenze biomeccaniche (studi EMG, revisioni sistematiche, testi di anatomia/biomeccanica) e segnalando dove l'evidenza è debole o discordante.

QUERY FILE: research/runs/muscle-taxonomy-exercise-emg-c4d762/query.md (working dir /Users/fabianorossi/FitSup)

PIPELINE POSITION: You are step 11 of the hyperresearch V8 pipeline. Step 10 produced 3 angle-specific drafts. The orchestrator wrote a synthesis plan and outline. You read everything and write the final report in TWO passes (pass 1 = rough integrated draft, pass 2 = voice/redundancy/length cleanup). You are tool-locked to [Read, Write]. After you return, step 12 (4 critics) reads your final report.

YOUR INPUTS:
- query_file_path: research/runs/muscle-taxonomy-exercise-emg-c4d762/query.md
- draft_paths: [research/runs/muscle-taxonomy-exercise-emg-c4d762/temp/draft-a.md, research/runs/muscle-taxonomy-exercise-emg-c4d762/temp/draft-b.md, research/runs/muscle-taxonomy-exercise-emg-c4d762/temp/draft-c.md]
- synthesis_plan_path: research/runs/muscle-taxonomy-exercise-emg-c4d762/temp/synthesis-plan.md
- synthesis_outline_path: research/runs/muscle-taxonomy-exercise-emg-c4d762/temp/synthesis-outline.md
- synthesis_conflicts_path: research/runs/muscle-taxonomy-exercise-emg-c4d762/temp/synthesis-conflicts.md  (BINDING: use forte 5 / moderata 117 / debole 113 / discordante 15; 27 cambi; Zabaleta-Korta not Pedrosa)
- decomposition_path: research/runs/muscle-taxonomy-exercise-emg-c4d762/prompt-decomposition.json
- comparisons_path: research/runs/muscle-taxonomy-exercise-emg-c4d762/comparisons.md
- source_tensions_path: research/runs/muscle-taxonomy-exercise-emg-c4d762/temp/source-tensions.json
- evidence_digest_path: research/runs/muscle-taxonomy-exercise-emg-c4d762/temp/evidence-digest.md
- mapping proposal (ground truth for every exercise attribution and count): tools/tassonomia-muscoli.json
- pass1_output_path: research/runs/muscle-taxonomy-exercise-emg-c4d762/temp/synthesis-pass1.md
- final_output_path: research/notes/final_report_muscle-taxonomy-exercise-emg-c4d762.md
- response_format: "structured" (final 4500-5000 words, hard ceiling 5200 incl. tables)
- citation_style: "wikilink"
- LANGUAGE: Italian. No YAML frontmatter, no pipeline vocabulary.

RUN DIRECTIVES: ## Run directives

Auto-selected for this run in step 1; binding wherever they adjust a default in your prompt. Absent instructions here leave your prompt's defaults untouched.

- register: analyze
- inference depth: standard

### Register posture

Default evaluative posture (this run confirms your prompt's defaults).
Write authoritative analysis: commit to the positions the evidence
supports, engage the strongest counterarguments explicitly, and rank
when the query asks which option wins. No adjustment to your prompt.

### Domain notes

Sourcing: scholarly APIs first (PubMed/OpenAlex/Europe PMC) for EMG and regional-hypertrophy studies, systematic reviews (e.g. exercise-selection and EMG reviews in sports-science journals), plus anatomy references for muscle subdivisions. Strong evidence = MRI/ultrasound regional hypertrophy and well-normalized EMG across multiple studies; single surface-EMG studies with small samples are weak. Recency: favour 2010-2026, but classic anatomy texts are timeless. Final report in Italian.

### Inference depth

Standard depth (this run confirms your prompt's defaults).


Read everything. Write pass 1 to pass1_output_path. Then audit pass 1 for redundancy, voice consistency, weak sections, and length, and write the cleaned pass 2 to final_output_path. Do not paste paragraphs from the input drafts — synthesize them in your own voice.

Citation rendering: citation_style == "wikilink": every citation is a `[[note-id]]` marker pointing at the source note in the vault. No separate `## Sources` section. Do NOT add numbered references. Never cite interim-* notes.
