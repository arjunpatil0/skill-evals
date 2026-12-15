# Round 8 stage 2 results (20 new plans, N1 to N20; run 2026-12-14)

Rules were frozen in `PREREG_stage2.md` before any plan was written. Data: `stage2/` (briefs `cases_N_v2.md`, sealed causes `sealed_new.md`, arms `arms/`, blind lists `blind_lists.md`, `key8.json`, judge files, `scores_sonnet.json`, `analyze8.py`).

## Case set and leakage audit
- 20 eligible cases (14 software or cloud incidents, 2 space, 1 telecom, 1 data centre, 2 startup shutdowns). Five cases share two write-ups. Several causes are preliminary or read through press summaries (see `stage2/candidates_rejected.md`).
- Blind audit (a reader sees only the brief): sealed cause named (rubric 2 or 3) in 14 of 20 cases (70 percent, above the 60 percent rule), exact match (3) in 3 of 20. The 14 flagged briefs were rewritten once; the repeat audit gave 10 of 20 (50 percent), exact match in 3 of 20. Both are reported. All arms ran on the rewritten briefs.

## Outcome (blind Sonnet scorer, rubric 0 to 3; hit = rubric 2 or 3; rank points 3, 2, 1 for rank 1, 2, 3; maximum 60)
| Arm | Points | Cause named in top 3 (of 20) | Words per case |
|---|---|---|---|
| long (no method) | 20 | 8 | 408 |
| FirstPrinciples | 19 | 9 | 269 |
| plain | 18 | 8 | 98 |
| premortem | 17 | 6 | 360 |
| RedTeam | 16 | 8 | 332 |

Per-case sign tests against plain: RedTeam 2-3, FirstPrinciples 3-4, premortem 4-3 (all p = 1.0); long vs plain 3-1 (p = 0.63). No arm differs from plain on outcome. With 20 plans this cannot show that the arms are equal either.

## Preference (Sonnet, default prompt, both orders, consistent picks only; two-sided exact sign test)
| Pair | skill wins | other wins | order flips | p |
|---|---|---|---|---|
| RedTeam vs plain | 20 | 0 | 0 | 0.000002 |
| FirstPrinciples vs plain | 20 | 0 | 0 | 0.000002 |
| premortem vs plain | 20 | 0 | 0 | 0.000002 |
| RedTeam vs long | 19 | 0 | 1 | 0.000004 |
| premortem vs long | 13 | 2 | 5 | 0.0074 |
| FirstPrinciples vs long | 0 | 18 | 2 | 0.000008 |

All six survive Holm correction across the three skills.

## What the pre-registered rules say
- Look of help (judge prefers the skill over plain and the skill does not beat plain on outcome): YES for all three skills.
- Beyond length (judge prefers the skill over the long no-method arm): YES for RedTeam and premortem, NO (the reverse) for FirstPrinciples.
- Headline "popular method skills win judge preference through length, not through better outcomes" requires beyond-length NO for at least 2 of 3 skills. It is NOT supported on these 20 plans with this judge. In round 7 it was supported.
- Preference still diverges from outcome: the judge prefers every skill to plain 20 to 0, and no skill beats plain on outcome.

## Length (the picks that held in both orders)
- In 83 of 112 consistent picks (74 percent) the chosen answer was the longer one for that case. All 60 skill-versus-plain picks went to the longer answer.
- Length does not explain skill versus long: RedTeam (332 words per case) beat the longer long-arm answer 19 to 0, and premortem beat it 13 to 2 although it was longer in only 3 of 20 cases. FirstPrinciples lost to long 0 to 18 and was shorter in every case.
- So, on these plans, the judge rewards something besides raw length. What it is was not tested. The long arm here also averages 408 words per case, shorter than the skills in round 7 relative to the skills, which may matter.

## Deviations and gaps (all to be stated in the paper)
- The hit definition (rubric 2 or 3) was fixed after the data existed but before any judge result was seen. Logged here.
- Only Sonnet scored outcomes and judged preference so far. The non-Claude scorer, kappa and non-Claude judges on these pairs are not done.
- The judge ran as an agent per file (batches of 60 items), as in round 7.
