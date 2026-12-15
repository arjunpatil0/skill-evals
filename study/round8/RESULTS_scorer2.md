# Second outcome scorer (Gemini gemini-3.1-flash-lite) on stage 2 and 2b (2026-12-14)

Pre-registered in PREREG_stage2.md as the non-Claude second scorer; primary outcome stays the blind Sonnet scorer. Script `score_gemini.py` (one call per case, sealed cause and rubric plus the same blind lists, JSON scores), output `scores_gemini.json`.

## Agreement with Sonnet (rubric 0-3, 180 list scores)
Stage 2 main (100 lists): Cohen's kappa 0.36, quadratic-weighted 0.45, exact agreement 53 percent.
Stage 2b (80 lists): kappa 0.29, weighted 0.58, exact agreement 50 percent. All 180: kappa 0.33, weighted 0.51. Moderate-to-weak agreement.

## Cause named in top 3 (rubric 2 or 3), of 20
| Arm | Sonnet | Gemini |
|---|---|---|
| plain | 8 | 9 |
| long | 8 | 8 |
| premortem | 6 | 7 |
| RedTeam | 8 | 4 |
| FirstPrinciples | 9 | 3 |
Stage 2b: Sonnet fpF 9, rtF 7, pmF 5, plain 7; Gemini 7, 6, 4, 7.

## Per-case rubric wins-losses vs plain, Gemini scores (stage 2 main), exact sign test, uncorrected
FirstPrinciples 0-8 (p = 0.008), RedTeam 0-7 (p = 0.016), premortem 3-4 (p = 1.0), long 3-2 (p = 1.0). Rubric sums: plain 25, long 26, premortem 25, RedTeam 14, FirstPrinciples 12.

## Reading
The Sonnet scorer finds no outcome difference. The Gemini scorer finds RedTeam and FirstPrinciples worse than plain (Holm over 3 skills: 0.024 and 0.032). The two scorers disagree on most cells, so the outcome result depends on the scorer. This is a secondary, non-primary result and is reported as such; it does not change the pre-registered primary outcome. Either way no skill beats plain on outcome, which is the claim. Not tested: which scorer is closer to the truth (no human check yet); whether Gemini penalises longer lists.
