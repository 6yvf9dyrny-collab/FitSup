# Scaffold — exercise-muscle-audit-second-a83884 (PRIVATE, never in final report)

## User Prompt (VERBATIM — gospel)
See query.md (verbatim copy). User's own words in chat: "effettua un secondo studio con research per controllare che tutti gli esercizi abbiano il giusto muscolo".

## Run config
- vault_tag: exercise-muscle-audit-second-a83884
- query_file_path: research/runs/exercise-muscle-audit-second-a83884/query.md
- modality: collect (enumerative per-exercise verdicts) with synthesize elements (which rules of the first study must be revised)
- Inputs: research/esercizi-da-verificare.md (250 rows, current DB), research/notes/final_report_muscle-taxonomy-exercise-emg-c4d762.md (first study), tools/tassonomia-muscoli.json (first study proposal), prior vault notes tagged with the first run's tag (reusable evidence).
- Wrapper requirements: save to research/notes/final_report_<vault_tag>.md; language Italian, plain ("italiano semplice"); must contain a COMPLETE table of proposed corrections (every exercise flagged da correggere/incerto; corretti can be grouped by family). Citations: [[note-id]] wiki links as in the first study.

## Modality rationale
Per-exercise verdicts = collect; but verdict rules need a defended position on evidence hierarchy → synthesize sections.

## Tier rationale
(fill after step 1)

## Tier rationale
Full tier: 250 per-exercise verdicts across 17 muscle groups, requiring evidence weighing (hypertrophy vs EMG vs biomechanics) and an adversarial re-check of a prior study — research-grade, contested in places (e.g. regional pectoral, deltoid, hamstring attribution). Response format structured: the deliverable is mainly tables of verdicts and corrections, with short argued sections on method and on rules of the first study to revise.
