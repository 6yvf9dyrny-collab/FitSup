---
title: Interim report — emg-vs-hypertrophy-evidence-hierarchy
id: interim-report-emg-vs-hypertrophy-evidence-hierarchy
tags:
- muscle-taxonomy-exercise-emg-c4d762
- locus-emg-vs-hypertrophy-evidence-hierarchy
created: '2026-12-05T08:43:53.261990Z'
updated: '2026-12-07T16:41:29.619550Z'
status: evergreen
type: interim
deprecated: false
summary: EMG = evidence of engagement, imaging = evidence of growth; EMG-only caps
  at moderata for sub-muscle claims; any imaging disagreement forces discordante
---

# Interim report: emg-vs-hypertrophy-evidence-hierarchy

**Locus question:** Quale regola di evidenza usare quando EMG acuta e crescita regionale (RM/ecografia) divergono, per assegnare forte/moderata/debole/discordante ai 250 esercizi?
**Flavor:** dialectical

## What the corpus already said

The vault holds ~100 EMG papers and a handful of longitudinal imaging studies. The methodological critiques are [[interpreting-signal-amplitudes-in-surface-electromyography-studies-in-sport-and]] (Vigotsky 2018) and [[longing-for-a-longitudinal-proxy-acutely-measured-surface-emg-amplitude-is-not-a]] (Vigotsky 2022; only abstract/paywall text). The imaging side includes [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]], [[does-back-squat-exercise-lead-to-regional-hypertrophy-among-quadriceps-femoris-m]], [[inhomogeneous-quadriceps-femoris-hypertrophy-in-medicine-science-in-sports-exerc]], [[individual-distribution-of-muscle-hypertrophy-among-hamstring-muscle-heads-addin]], [[regional-and-muscle-specific-adaptations-in-knee-extensor-hypertrophy-using-flyw]], [[fdnb1158]] (Chaves 2020), and [[pectoralis-clavicular-and-sternocostal-thicknesses-increase-similarly-in-respons]]. The current draft `nota` in tools/tassonomia-muscoli.json defines forte = imaging OR multiple concordant EMG studies, which already puts EMG on par with imaging; that is the crux.

## What the new sources say

Fetch budget used: 0 new vault notes created (the Wakahara 2013 and Hirono 2022 abstracts were read via the Europe PMC REST API; they are not stored as vault notes, cite as DOI). Re-read full text of four vault notes.

**Vigotsky 2018** [[interpreting-signal-amplitudes-in-surface-electromyography-studies-in-sport-and]]: amplitude is not force; "any activation can occur regardless of the muscle's normalized force output"; MVIC normalisation holds only "for some isometric muscle actions when performed in the same position to which sEMG has been normalized", not for dynamic exercises; surface electrodes under-sample motor units in pennate muscles ("sEMG amplitudes detected locally likely provide an unrepresentative..."). Crosstalk and normalisation are listed as further confounds. This undercuts between-exercise and between-region amplitude comparisons.

**Vigotsky 2022** [[longing-for-a-longitudinal-proxy-acutely-measured-surface-emg-amplitude-is-not-a]]: "Given the limited evidence validating the amplitude of surface electromyograms as a predictor of longitudinal hypertrophic adaptations, coupled with its weak mechanistic foundation, we suggest that acute comparative studies that wish to assess stimulus potency be met with scrutiny." (abstract only available).

**Plotkin 2023** [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]]: n=34, 9 weeks, MRI. Hip thrust gave greater sEMG at all gluteal sites, yet gluteal mCSA growth was similar (lower -1.6 +/-2.1 cm2, mid -0.5, upper -0.5, CIs spanning zero), and squat grew quadriceps (+3.6 cm2) and adductors (+2.5 cm2) more. sEMG forecast of growth: "generally poor and variable" (mean sEMG r = 0.18, -0.03, 0.50 [0.03,0.81], 0.28 for lower/mid/upper/med+min). Direct counterexample: higher EMG did not mean more growth, and EMG-silent-ish regions (adductors, quads) grew under the squat.

**Wakahara 2013** (MSSE, doi 10.1249/mss.0b013e3182995349, Europe PMC abstract): n=12, 12 wk of a multijoint elbow-extension exercise; T2-MRI "percent activated area" in session 1 was higher in the middle than the most proximal region of triceps, and CSA growth was likewise greater mid than proximally; they conclude "nonuniform muscle hypertrophy ... is due to the region-specific muscle activation." This is the best pro-concordance case, but the activation index is T2-mfMRI (metabolic, not sEMG), n=12, one muscle, regionalisation along the length (not between heads).

**Hirono 2022** (JSCR, doi 10.1519/jsc.0000000000003478): acute swelling after session 1 correlated with 6-week quadriceps thickness gain only moderately (rho = 0.443, p = 0.039, n=22). Acute-to-chronic coupling exists but is weak.

**Quadriceps / hamstrings / pec imaging.** Back squat 7 wk: all four quadriceps muscles grew with no between-muscle difference (F = 0.638), only VL growth correlated with 1RM gain (r = 0.717) [[does-back-squat-exercise-lead-to-regional-hypertrophy-among-quadriceps-femoris-m]]; heavy squat gave no RF hypertrophy at any site despite regional vasti differences [[inhomogeneous-quadriceps-femoris-hypertrophy-in-medicine-science-in-sports-exerc]], consistent with EMG showing lower RF activity in closed chain. Hamstrings: leg curl + stiff-leg deadlift gave ST +26.5% (HL) vs SM +21.6% (LL-BFR) with "magnitude of the selective hypertrophy ... varied greatly between individuals" [[individual-distribution-of-muscle-hypertrophy-among-hamstring-muscle-heads-addin]]. Pec: Chaves 2020 incline vs flat vs combined gave similar strength; thickness differed at only 1 of 3 sites (second intercostal space, favouring incline, +0.62 cm) [[fdnb1158]], and clavicular/sternocostal thickness rose similarly in another study [[pectoralis-clavicular-and-sternocostal-thicknesses-increase-similarly-in-respons]], whereas multiple EMG studies show non-uniform clavicular/sternal excitation by bench angle. Flywheel vs weight stack knee extension: identical regional hypertrophy (VL 10 vs 11%, RF 17 vs 17%) [[regional-and-muscle-specific-adaptations-in-knee-extensor-hypertrophy-using-flyw]].

**Krause Neto 2026** [[beyond-exercise-labels-a-critical-review-of-constraint-and-phase-dependent-biome]]: exercise labels hide phase- and constraint-dependent variability; ischiocondylar adductor magnus may carry substantial modeled force in squat/deadlift; lats and trapezius are "markedly underrepresented" in deadlift measurement; longitudinal RDL morphology is "predominantly hamstring-centered". Implication: label-level assignments (a 'squat' row) are themselves uncertain, and absence of data is not absence of involvement.

## Evidence synthesis

Position A (EMG is a usable, graded proxy): sEMG is the only measure available for most of the 250 exercises, has face validity (recruitment precedes force), shows reproducible between-region patterns (clavicular vs sternal pec by angle, vasti vs RF, deltoid heads, biceps femoris vs medial hamstrings by exercise), and in the two cases where activation was imaged (Wakahara 2013; Hirono 2022) acute and chronic regional patterns were positively related. Position B (EMG amplitude is not validated): between-subject and between-exercise prediction was poor in the only head-to-head MRI trial with EMG (Plotkin), imaging often shows near-uniform growth where EMG shows regional differences (pec, quadriceps), and the normalisation/crosstalk/pennation problems are intrinsic.

The two positions are partly a definitional confusion. EMG supports "which regions/muscles are mechanically engaged in this movement" (a statement about use, repeated across studies, strongest for gross muscle identity and for large contrasts such as RF vs vasti, or hamstring medial vs lateral under hip- vs knee-dominant tasks). It does not support "which exercise yields more growth in that region" (a stimulus-potency statement). Imaging data say the second statement is frequently false or undetectable at 7-12 weeks with n of 12-47, and that individual variability in regional growth is large. For an app that must label 'sotto-muscolo più coinvolto', the use-claim is what is needed; for implicit claims such as "fa crescere il capo lungo", only imaging counts.

## Committed position

EMG should be graded as evidence of *engagement*, imaging as evidence of *growth*, and the label on each row must say which claim it supports; EMG concordance can never by itself reach "forte" for a growth-flavoured sub-muscle claim. The load-bearing reason: the one direct MRI+sEMG RCT (Plotkin 2023) found sEMG-favoured hip thrust no better for glute growth and r ~0 to 0.5 predictive power, so multiple concordant EMG studies replicate the same unvalidated proxy rather than independent confirmation. The current `nota` ("forte = ipertrofia misurata o più studi EMG concordi") is therefore half wrong: it conflates replication of a measure with validation of an inference. Recommended rule for the mapping:
1. **forte** = (a) imaging (MRI/US) showing regional growth in that muscle/head for that exercise or a mechanically near-identical one, OR (b) for the *engagement* claim only, a systematic review/>=3 independent EMG studies with normalisation, agreeing, and concordant with anatomy/moment-arm modeling (e.g. gluteus maximus in hip extension, vasti > RF in squat, long head of biceps femoris vs semitendinosus in hip-extension). Case (b) should be shown in the data as "forte (impegno)" vs "forte (crescita)", or a flag field `tipo_evidenza: imaging|emg|biomeccanica|anatomia`.
2. **moderata** = 2-3 EMG studies concordant, OR one imaging study with n<20/short duration, OR one EMG plus musculoskeletal-model agreement; sub-muscle assignment by EMG alone caps here.
3. **debole** = single EMG study, n<~15, non-normalised amplitude, anatomical inference only, or extrapolation from a different exercise variant (Krause Neto label problem).
4. **discordante** = EMG and imaging disagree (pec incline: EMG clavicular > sternal, imaging near-uniform; hip thrust vs squat for glutes), or EMG studies conflict. Discordante should be assigned *before* weighing, as an override: whenever any imaging study contradicts concordant EMG, the row is discordante, and the assigned sub-muscle should be null or the imaging result.
Rows where imaging shows near-uniform growth across heads (squat quadriceps, pec bench) should keep `sotto_muscolo: null` rather than the EMG-favoured head.

- **Position:** Grade EMG as evidence of muscle engagement and imaging as evidence of growth; EMG-only evidence caps at "moderata" for sub-muscle/growth claims, and any imaging disagreement forces "discordante".
- **Confidence:** medium-high (~75%): the critique and the Plotkin null are solid, but imaging evidence covers perhaps 15-20 of 250 exercises, small n, mostly untrained men, and one EMG-activation concordance exists (Wakahara).
- **Boundary conditions:** Holds for dynamic gym exercises with surface EMG and untrained/recreational lifters, 6-12 wk outcomes. Does not apply to isolation moves with a single dominant prime mover where anatomy alone fixes the answer (curl -> biceps), where EMG is harmless confirmation; nor to the "engagement" claim, where EMG remains reasonable.
- **What would change this position:** A multi-exercise MRI/US study with within-subject design showing regional sEMG (normalised) predicts regional growth with r > ~0.6, or a meta-analysis of EMG-hypertrophy concordance across >=10 studies; or conversely, more imaging nulls would further demote EMG.
- **Evidence weight:** 1 direct MRI+sEMG RCT contradicts predictive power (Plotkin); 2 critical reviews (Vigotsky 2018/2022, conceptual); 2 acute-chronic concordance studies mildly support (Wakahara n=12 T2, Hirono n=22 rho 0.44, neither uses sEMG); about 5 imaging studies show near-uniform or head-specific growth; 1 2026 review on label variability. No large-N validation either way.

## Open questions
- Full text of Vigotsky 2022 was paywalled, so its specific counter-evidence was not read; Plotkin's regional (within-subject) mixed-model result was not quoted.
- Maeo 2021 (hamstrings), Maeo 2022 (triceps), Kinoshita 2023 (calf) were not re-read for this locus; they are the best imaging anchors and should be explicitly tagged 'forte (crescita)'.
- No quantitative threshold for "normalised EMG" quality (e.g. MVIC normalisation, n>=15) was found in the corpus; the n cutoffs above are my judgement.
- Whether an LLM-assisted mapping can reliably flag per-row which of the 250 have any imaging coverage.

## Sources
1. [[interpreting-signal-amplitudes-in-surface-electromyography-studies-in-sport-and]] Vigotsky 2018
2. [[longing-for-a-longitudinal-proxy-acutely-measured-surface-emg-amplitude-is-not-a]] Vigotsky 2022
3. [[frontiers-hip-thrust-and-back-squat-training-elicit-similar-gluteus-muscle-hyper]] Plotkin 2023
4. [[beyond-exercise-labels-a-critical-review-of-constraint-and-phase-dependent-biome]] Krause Neto 2026
5. [[does-back-squat-exercise-lead-to-regional-hypertrophy-among-quadriceps-femoris-m]]
6. [[inhomogeneous-quadriceps-femoris-hypertrophy-in-medicine-science-in-sports-exerc]]
7. [[individual-distribution-of-muscle-hypertrophy-among-hamstring-muscle-heads-addin]]
8. [[regional-and-muscle-specific-adaptations-in-knee-extensor-hypertrophy-using-flyw]]
9. [[fdnb1158]] Chaves 2020; [[pectoralis-clavicular-and-sternocostal-thicknesses-increase-similarly-in-respons]]
10. Wakahara 2013, doi 10.1249/mss.0b013e3182995349 (Europe PMC abstract only); Hirono 2022, doi 10.1519/jsc.0000000000003478 (abstract only)
