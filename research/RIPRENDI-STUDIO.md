# Riprendere lo studio in pausa: verifica dei muscoli degli esercizi

Guida per il Claude che continua lo studio su un altro computer.

## Cos'è

È il **secondo studio di verifica** dei muscoli dei 250 esercizi di FitSup, fatto con la pipeline hyperresearch V8 (16 passi).

- Vault tag: `exercise-muscle-audit-second-a83884`
- Domanda (vincolante): `research/runs/exercise-muscle-audit-second-a83884/query.md`
- Database da verificare: `research/esercizi-da-verificare.md`
- Primo studio, usato come base: `research/notes/final_report_muscle-taxonomy-exercise-emg-c4d762.md` e `research/runs/muscle-taxonomy-exercise-emg-c4d762/`
- Classificazione: tier `full`, formato `structured`, citazioni `wikilink`
- Il report finale va in italiano semplice, con la tabella completa delle correzioni.

## A che punto è

**Studio completato il 7/12/2026.** Tutti i 16 passi sono fatti e il controllo finale (`run finish`) è superato.

- Report finale: `research/notes/final_report_exercise-muscle-audit-second-a83884.md` (5.703 parole). Verdetti: 141 corretto, 57 da correggere, 52 incerto.
- Prossimo passo: leggere il report e poi applicare le correzioni al database in `public/index.html`, in una PR a parte.

Il resto di questa guida serve solo se bisogna rifare o controllare un passo.

| Passo | Stato |
|---|---|
| 1–9 (scomposizione, raccolta fonti, contraddizioni, loci, 6 indagini, riconciliazione, tensioni, critica del corpus, digest delle prove) | fatti |
| 10–16 (tre bozze, sintesi, critici, gap-fetch, patcher, cite-check, rifinitura, leggibilità) | fatti il 7/12/2026 |

Gli angoli e le liste di fonti del passo 10 sono già pronti, quindi non vanno ricalcolati:

- `temp/draft-angles.md`: angolo A (copertura di tutte le 250 righe), B (approfondimento dei casi contestati), C (azioni pratiche sul database)
- `temp/draft-a-source-list.md`, `temp/draft-b-source-list.md`, `temp/draft-c-source-list.md`: gli id delle note da leggere

Altri file utili, tutti in `research/runs/exercise-muscle-audit-second-a83884/`:

- `temp/orchestrator-notes.md`: appunti di lavoro, con i risultati di ogni batch
- `temp/interim-report-*.md`: le 6 indagini con le tabelle dei verdetti
- `comparisons.md`, `temp/source-tensions.json`, `temp/evidence-digest.md`, `loci.json`, `prompt-decomposition.json`

## Preparazione (una volta sola)

1. Installa hyperresearch alla **stessa versione** (0.13.3):

   ```bash
   uv tool install hyperresearch==0.13.3
   ```

   Oppure `pip install hyperresearch==0.13.3`.

2. Dalla cartella della repo, crea il database e installa skill e agenti. Il database `.hyperresearch/` e le cartelle `.claude/skills/hyperresearch*` e `.claude/agents/hyperresearch-*` **non sono nella repo**: contenevano percorsi del primo computer, e questi comandi li rigenerano con i tuoi.

   ```bash
   hyperresearch install . --profile full --json
   ```

   `install` crea anche il database (fa `init`) e aggiunge le istruzioni di hyperresearch in `CLAUDE.md`. Non tocca le note che esistono già in `research/`. Se chiede di sovrascrivere qualcosa in `research/`, rispondi di no.

3. Ricostruisci l'indice dalle note su disco (273 file in `research/notes/`):

   ```bash
   hyperresearch sync --force -j
   hyperresearch claims ingest --tag exercise-muscle-audit-second-a83884 -j
   hyperresearch sources score --tag exercise-muscle-audit-second-a83884 -j
   hyperresearch graph rank -j
   ```

4. Controlla che tutto sia tornato:

   ```bash
   hyperresearch note list --tag exercise-muscle-audit-second-a83884 --all -j
   hyperresearch run status exercise-muscle-audit-second-a83884 -j
   ```

   Le note delle 6 indagini devono esserci (`--type interim`), e il run deve risultare con i passi 1–9 `done`.

5. Facoltativo: in `.hyperresearch/config.toml` imposta `contact_email` con un tuo indirizzo, per usare Unpaywall.

## Ripresa

1. Di' a Claude: **«riprendi lo studio»**. Deve leggere `.claude/skills/hyperresearch/SKILL.md` e poi invocare `Skill(skill: "hyperresearch-10-triple-draft")`.
2. Al passo 10 **non** si rifà la cura delle fonti: si usano gli angoli e le liste già pronte e si rilanciano i 3 `hyperresearch-draft-orchestrator` in parallelo, con il modello di prompt della skill del passo 10. Le bozze vanno in `temp/draft-{a,b,c}.md`.
3. Si prosegue con i passi 11 → 12 → 13 → 14 → 14.5 → 15 → 16, poi `hyperresearch run finish exercise-muscle-audit-second-a83884 --json`.
4. Il report finale va in `research/notes/final_report_exercise-muscle-audit-second-a83884.md`.
5. Durante il lavoro, registra i passaggi con `hyperresearch run step exercise-muscle-audit-second-a83884 <N> --status running|done -j`. Se il contesto si perde, `hyperresearch run resume exercise-muscle-audit-second-a83884 -j` dice da dove ripartire.

## Avvertenze

- Il passo 10 era segnato `running` quando si è fermato; ripartire da lì è corretto.
- Il fetch usa crawl4ai: se una pagina è bloccata finisce in coda (`hyperresearch escalation list --status queued -j`). I CAPTCHA e i login li fa sempre una persona.
- Nelle cartelle del primo studio (`muscle-taxonomy-…`) ci sono vecchi prompt con percorsi del primo computer. Sono solo archivio e non vanno eseguiti.
- Quando lo studio è finito, apri una PR con le note nuove e il report. Le correzioni al database degli esercizi in `public/index.html` vanno fatte in una PR a parte, dopo aver letto il report.
