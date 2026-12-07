## Coverage Matrix — query phrase → atomic item mapping

| Query phrase (verbatim) | Mapped atomic item(s) | Scope check | Gap? |
|---|---|---|---|
| "tassonomia muscolare granulare e anatomicamente corretta" | Sub-Q1, heading 1 | OK | No |
| "adatta a un'app di allenamento in palestra" | scope_conditions | OK | No |
| "gruppi principali e sotto-muscoli/capi" | Sub-Q1, entities | OK | No |
| "petto: fasci clavicolare/sternale/addominale" | Entity petto | OK | No |
| "deltoide: anteriore/laterale/posteriore" | Entity deltoide | OK | No |
| "dorsale" | Entity dorsale | OK | No |
| "trapezio superiore/medio/inferiore, romboidi" | Entity trapezio | OK | No |
| "bicipite capo lungo/breve, brachiale, brachioradiale" | Entity bicipite | OK | No |
| "tricipite capo lungo/laterale/mediale" | Entity tricipite | OK | No |
| "quadricipite con retto femorale e vasti" | Entity quadricipite | OK | No |
| "femorali" | Entity femorali | OK | No |
| "glutei grande/medio/piccolo" | Entity glutei | OK | No |
| "adduttori" | Entity adduttori | OK | No |
| "polpacci gastrocnemio/soleo" | Entity polpacci | OK | No |
| "addome retto/obliqui/trasverso" | Entity addome | OK | No |
| "erettori spinali" | Entity erettori | OK | No |
| "dentato anteriore" | Entity dentato | OK | No |
| "avambracci flessori/estensori…" | Entity avambracci; ellipsis → open to others (rotator cuff, tibiale ant., ileopsoas) | broadened in Sub-Q1 | No |
| "nomi italiani chiari per l'utente" | Sub-Q2, heading 2 | OK | No |
| "250 esercizi" (nome, muscolo, attrezzo, descrizione) | Entity dataset, headings 3-6 | OK | No |
| "muscolo principale, sotto-muscolo/capo più coinvolto e muscoli secondari" | Sub-Q3-5 | OK | No |
| "studi EMG, revisioni sistematiche, testi di anatomia/biomeccanica" | Sub-Q6, domain_notes | OK | No |
| "segnalando dove l'evidenza è debole o discordante" | Sub-Q7, heading 7 | OK | No |
