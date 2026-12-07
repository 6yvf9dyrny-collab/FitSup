# Scaffold — muscle-taxonomy-exercise-emg-c4d762

## User Prompt (VERBATIM — gospel)
See query.md (verbatim).

## Run config
- vault_tag: muscle-taxonomy-exercise-emg-c4d762
- query_file_path: research/runs/muscle-taxonomy-exercise-emg-c4d762/query.md
- modality: collect (enumerative taxonomy + per-exercise mapping), with synthesize elements (evidence strength judgments)
- Language of final report: Italian (user speaks Italian; muscle names in Italian with Latin/English anatomical names)

## Wrapper requirements
- Final report saved at research/notes/final_report_muscle-taxonomy-exercise-emg-c4d762.md
- Separate deliverable outside the pipeline: tools/tassonomia-muscoli.json with per-exercise mapping for all 250 exercises of public/esercizi.json (produced by orchestrator after report, from report evidence). Exercise list: /private/tmp/claude-501/s/932833599863/scratchpad/esercizi.txt
- Do NOT modify public/index.html or public/esercizi.json.
- Citation format: inline [[note-id]] wiki links / numbered sources per pipeline default.

## Modality rationale
The query asks to enumerate a taxonomy and to classify exercises (collect), while weighing EMG evidence quality (synthesize where evidence conflicts).

## Tier rationale
(filled after step 1)

## Tier rationale (step 1)
Full tier, structured format. The query requires synthesizing a large and partly conflicting EMG/hypertrophy literature across ~16 muscle groups and many exercise families, with explicit evidence-strength judgments — adversarial review adds value. Structured format because the deliverable is coverage (taxonomy + per-exercise tables), not a single thesis.
