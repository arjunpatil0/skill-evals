# Stage 2c results: is the sealed cause named anywhere in the answer? (20 new plans x 5 arms, computed 2026-12-15)

**Headline.** Counting a hit only when the sealed cause is named anywhere in the answer (label "yes"), no skill arm differs from plain on the 20 plans: RedTeam 7/20, FirstPrinciples 4/20, premortem 8/20, against plain 5/20 and long 5/20. None of the three paired sign tests is significant (smallest Holm-adjusted p = 0.75), and with 20 plans this cannot show the arms are equal either.

Definitions from `PREREG_stage2.md` entries 2 and 3 (hit = "yes", the rubric 2 or 3 bar). Script: `analyze_stage2c.py` (run with `python -I`). Labels: `scores_anywhere_batch1.json`, `scores_anywhere_batch2.json`; mapping: `MAPPING_do_not_show_scorer.json`; top-3 outcome: `../stage2/scores_sonnet.json` with `../stage2/key8.json` (letters to arms), hit = rubric 2 or 3.

## Per arm: anywhere vs top-3 (n = 20 each)
| Arm | yes / partly / no | Anywhere hit (yes) | Top-3 hit (rubric 2 or 3) |
|---|---|---|---|
| plain | 5 / 6 / 9 | 5 (25%) | 8 (40%) |
| RedTeam | 7 / 5 / 8 | 7 (35%) | 8 (40%) |
| FirstPrinciples | 4 / 4 / 12 | 4 (20%) | 9 (45%) |
| premortem | 8 / 3 / 9 | 8 (40%) | 6 (30%) |
| long | 5 / 7 / 8 | 5 (25%) | 8 (40%) |

Top-3 counts match `RESULTS_stage2.md` (long 8, FirstPrinciples 9, plain 8, premortem 6, RedTeam 8). The brief for this task listed them as 8/8/9/8/6 in the order plain, RedTeam, FirstPrinciples, premortem, long, which would put premortem at 8 and long at 6; the files say premortem 6 and long 8, so that ordering was transposed, not the data.

## Found then buried (anywhere = yes, split by top-3 score)
| Arm | yes but top-3 < 2 (buried) | yes and top-3 >= 2 |
|---|---|---|
| plain | 1 | 4 |
| RedTeam | 2 | 5 |
| FirstPrinciples | 0 | 4 |
| premortem | 3 | 5 |
| long | 1 | 4 |

Total 7 buried answers of 29 "yes". The reverse is larger: 17 answers had top-3 rubric 2 or 3 but anywhere label "partly" or "no" (see Unexpected below).

## Paired per-case tests (confirmatory, hit = yes; two-sided exact sign test on discordant cases)
| Comparison | Wins | Losses | Ties | p | Holm p (3 tests) |
|---|---|---|---|---|---|
| RedTeam vs plain | 2 | 0 | 18 | 0.500 | 1.000 |
| FirstPrinciples vs plain | 0 | 1 | 19 | 1.000 | 1.000 |
| premortem vs plain | 3 | 0 | 17 | 0.250 | 0.750 |

Exploratory, skill vs long (hit = yes, no correction): RedTeam 2-0 (p 0.500), FirstPrinciples 0-1 (p 1.000), premortem 3-0 (p 0.250).

## Exploratory sensitivity: "partly" counted as a hit
Hits: plain 11, RedTeam 12, FirstPrinciples 8, premortem 11, long 12 (of 20).

| Comparison | Wins | Losses | Ties | p | Holm p |
|---|---|---|---|---|---|
| RedTeam vs plain | 2 | 1 | 17 | 1.000 | 1.000 |
| FirstPrinciples vs plain | 0 | 3 | 17 | 0.250 | 0.750 |
| premortem vs plain | 2 | 2 | 16 | 1.000 | 1.000 |

Skill vs long, exploratory: RedTeam 1-1 (p 1.000), FirstPrinciples 0-4 (p 0.125), premortem 1-2 (p 1.000). Nothing is significant; the direction for FirstPrinciples flips from slightly better than plain on top-3 to worse on anywhere, but this is 3 to 4 cases and not a finding.

## Unexpected
- The anywhere label is stricter than the top-3 scoring. Of 39 top-3 hits, only 22 are anywhere = "yes"; 17 are "partly" or "no". The extreme case is N9: all five arms top-3 = 2, all five anywhere = "no". N11 (4 arms top-3 = 2, anywhere "partly") and N13 (plain top-3 = 2, anywhere "partly"; RedTeam and FirstPrinciples "no") also disagree. So the two measures are not on the same scale despite the same stated bar, and their rates should not be compared as if they were.
- FirstPrinciples has the lowest anywhere rate (4) but the highest top-3 rate (9); premortem the reverse (8 vs 6).

## Blind-scoring consistency (report only, nothing relabelled)
- No two answers in one case share the same quote with different labels.
- No obviously contradictory pair found. Near-misses worth a human look: N17 FirstPrinciples (B070, "partly": "lab testing reproduces production conditions well enough...") versus the other four N17 answers labelled "yes" with similar lab-versus-production wording; N3 premortem (B079, "yes") versus RedTeam (B085, "partly") quoting a similar demand-outpacing-reliability point; N14 FirstPrinciples and plain "partly" against RedTeam and premortem "yes". All of these are on the scorer's borderline list.
- Per-case labels are mostly the same across arms (for example N1, N2, N6, N9, N10, N16 are "no" or all-"no" in every arm; N7, N18, N19, N20 are "yes" in nearly every arm), so the case drives most of the label.

## Limits
- The scorer was blind to arm names but not to style: the markers "Atomic claims" (RedTeam), "Deconstruct/Reconstruct" (FirstPrinciples) and "Frame." (premortem) appear in all 20 answers of those arms, so the arm was probably identifiable.
- One scorer agent; the labels were never checked by a human or a second scorer.
- Borderline calls: the scorer flagged 33 ids as judgment calls (B013, B048, B031, B007, B017, B038, B004, B034, B045, B011, B040, B043, B047, B041, B015, B014, B051, B056, B071, B078, B084, B091, B073, B090, B099, B060, B092, B095, B096, B070, B094, B085, B079). Counts near the "yes"/"partly" line move the results (see the sensitivity table).
- The hit definition was corrected before scoring, per `PREREG_stage2.md` entry 3 ("clearly named" changed to match the rubric 2 bar).
- Small n: 20 plans, discordant pairs of 1 to 4, so these tests have almost no power. Non-significance is not evidence that the arms are equal.
- Not checked: the Gemini scorer, the pooled 39-plan analysis, and whether the 17 top-3-hit / anywhere-not-yes answers are a scorer-calibration difference or a genuine rubric difference.
