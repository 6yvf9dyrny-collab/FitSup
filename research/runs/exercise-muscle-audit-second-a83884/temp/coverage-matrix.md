## Coverage Matrix — query phrase → atomic item mapping

| Query phrase (verbatim) | Mapped atomic item(s) | Scope check | Gap? |
|---|---|---|---|
| "secondo studio di verifica dei muscoli degli esercizi" | Sub-Q1–3, entity 250 esercizi | OK | No |
| "database attuale (250 esercizi) ... research/esercizi-da-verificare.md" | scope_conditions[0], entity 250 esercizi | OK — all 250 | No |
| "muscolo principale" | Sub-Q1, required_fields | OK | No |
| "sotto-muscolo/capo principale" | Sub-Q2 | OK | No |
| "eventuali altri principali" | Sub-Q2, required_fields "altri principali" | OK | No |
| "sotto-muscoli secondari e muscoli secondari" | Sub-Q3 | OK | No |
| "primo studio ... tassonomia (17 gruppi, 43 sotto-muscoli)" | entity primo studio, scope_conditions[1], Sub-Q7 | OK | No |
| "indipendente" | scope_conditions[2] | OK | No |
| "studi di ipertrofia con RM/ecografia, EMG ben normalizzata, revisioni sistematiche, biomeccanica/momento articolare, testi di anatomia" | entity tipi di evidenza, Sub-Q8 | OK — all five | No |
| "verdetto (corretto / da correggere / incerto)" | Sub-Q4, required_formats[2] | OK | No |
| "correzione proposta e il grado di evidenza" | Sub-Q4, required_fields | OK | No |
| "errori evidenti" | Sub-Q5, heading 4 | OK | No |
| "secondari mancanti o superflui" | Sub-Q3, heading 5 | OK | No |
| "nomi ambigui" | Sub-Q6, heading 6 | OK | No |
| "casi in cui il primo studio va rivisto" | Sub-Q7, heading 7 | OK | No |
| "report in italiano semplice" | required_formats[0] | OK | No |
| "tabella completa delle correzioni proposte" | required_formats[1], heading 8 | OK | No |
