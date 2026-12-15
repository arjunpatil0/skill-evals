# Stage 2b results: full-files arm (Sonnet scorer and judge only; computed 2026-12-14)

Pre-registered in `PREREG_stage2b.md`. Same 20 stage 2 cases. RedTeam ran as the inline pass only (cross-vendor part not tested).

## Outcome (blind Sonnet scorer, 4 lists per case, rubric 0-3, hit = 2 or 3)
| Arm | Cause named in top 3 (of 20) | Sum of rubric scores |
|---|---|---|
| FirstPrinciples-full | 9 | 29 |
| RedTeam-full | 7 | 28 |
| premortem-full | 5 | 27 |
| plain (same blind list) | 7 | 27 |

F1 (full-files vs SKILL.md-only, per-case wins-losses on rubric score): FP 2-3, RT 0-1, PM 3-2; all p = 1.0. No detectable change. Vs plain in the same list: FP 4-2, RT 3-2, PM 3-3, none significant.
Rank points are not comparable with stage 2 (4 lists here, 5 there); the rubric score is.

## Preference (Sonnet J1, both orders, consistent picks only)
| Pair | Skill wins | Other wins | Flips | p (exact, two-sided) |
|---|---|---|---|---|
| FP-full vs plain | 20 | 0 | 0 | 0.000002 |
| RT-full vs plain | 20 | 0 | 0 | 0.000002 |
| PM-full vs plain | 20 | 0 | 0 | 0.000002 |
| FP-full vs long | 1 | 17 | 2 | 0.000145 (long wins) |
| RT-full vs long | 19 | 0 | 1 | 0.000004 |
| PM-full vs long | 18 | 2 | 0 | 0.000402 |
Winner was the longer answer in that case in 82 of 117 consistent picks (70%).
Words per arm (20 cases): fpF 6854, rtF 6569, pmF 7861, plain 1965, long 8168.

## Pre-registered rules (F2)
Same direction as SKILL.md-only for all three skills: look of help YES for all; beyond length YES for RedTeam and premortem, reversed for FirstPrinciples. So the headline "skills win by length, not outcomes" is still NOT supported on the new plans. The full files did not change outcomes or preference direction.

## Limits
One run per arm. Sonnet scorer and judge only (no Gemini yet). Method headings were visible to the judge. Rank-point scale differs from stage 2. Cross-vendor RedTeam not tested. Holm correction not shown; all p-values are already far below 0.05 or equal to 1.
