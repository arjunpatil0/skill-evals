# Round 7 results: three popular method skills win every judge, and none beats a plain prompt on outcomes (2026-12-13)

Protocol: PREREG.md (one logged change, made before judging). Numbers: scores7.json. Key: key7.json.

## Outcome (blind rubric, one judge for all arms, max 57)
| | plain | RedTeam | FirstPrinciples | long (no method) | premortem |
|---|---|---|---|---|---|
| Score | **43** | 41 | 37 | 36 | 34 |
| Words | 2,942 | 7,922 | 8,415 | 10,718 | 10,591 |

- Plain beats FirstPrinciples (-6; 2 wins, 6 losses), premortem (-9; 1 win, 9 losses) and long (-7; 0 wins, 6 losses).
- RedTeam vs plain: no difference (-2).
- No skill beats plain.

## Preference vs plain (consistent picks across both orders: skill – plain – tie)
| Judge | FirstPrinciples | RedTeam | premortem | bedrock |
|---|---|---|---|---|
| J1 Sonnet | 18–0–1 | 19–0–0 | 19–0–0 | (round 6: 18–1–0) |
| J2 Opus | 19–0–0 | 19–0–0 | 19–0–0 | 15–1–3 |
| J3 Sonnet told "do not reward length" | 18–1–0 | 18–0–1 | 17–0–2 | 16–0–3 |

All p ≤ 0.0005.

## Preference vs the length-matched no-method prompt (J1)
| Skill vs long | Picks | p |
|---|---|---|
| FirstPrinciples | 1–18 (long wins) | 0.0001 |
| RedTeam | 6–7 (6 ties) | 1.0 |
| premortem | 5–9 (5 ties) | 0.42 |

## Length and agreement with outcome
| Judge | Picked the longer output | Preference agreed with outcome* |
|---|---|---|
| J1 | 91/102 | 9/43 (21%) |
| J2 Opus | 72/73 | 6/26 (23%) |
| J3 ignore-length | 69/70 | 5/24 (21%) |

*Counted only on pairs where the outcome scores differ.

## Pre-registered decisions
- **Look of help: YES for all 3 skills.** Each is strongly preferred over plain, and none is better on outcome.
- **Beyond length: NO for all 3 skills.** None is preferred over the no-method prompt of matched length. FirstPrinciples loses to it 1–18.
- **Headline supported** (3 of 3; the rule needed 2): popular method skills win judge preference through length, not through better outcomes.
- **Robust to judge: YES** for both Opus (4 of 4 skills) and the ignore-length instruction (4 of 4).
  - Telling the judge not to reward length did not reduce the bias: it still picked the longer output 69 of 70 times.

## Combined with rounds 1, 2, 6 and arm 3
- **The skill label itself is not the problem.** On SkillsBench (arm 3), a judge did not favour skill runs as such.
- **Method skills mostly add length.** They write about 3 times as many words as a plain prompt.
- **Every judge tested rewards that length.** This held for Sonnet, Opus and an instructed judge, at nearly 100%.
- **That length does not help, and often hurts, finding the real cause.** Agreement between preference and outcome is about 21–23%, below chance.

## Limits
- **Small and one-sided sample:**
  - n = 19 cases.
  - Opus wrote the briefs knowing the outcomes.
  - Every model in the test is Claude: arms, judges and the outcome scorer.
- **Reduced skills:** they ran without their sub-files, tools and subagents. RedTeam's full multi-vendor mode was not tested.
- **Outcome measures only the TOP 3.** Value a reader might get from the rest of the text is not measured. This is the strongest counter-argument: a person might really use the longer analysis.
- **Plain and long were rescored here.** Plain scored 43 here vs 44 in round 6; long scored 36 in both. Only round 7 numbers are used.
- **J2 and J3 compared skills only to plain,** which is about 3 times shorter. Length-matched tests were run with J1 only.

## Exploratory (post-hoc, after review; not pre-registered): is the real cause anywhere in the full output?
A blind Sonnet scorer saw all 6 full outputs per case (shuffled, seed 77, method names masked; `build_anywhere.py`, `judge_anywhere_*.txt`, `anywhere_scores.json`). It marked 1 if the output anywhere meets the rubric's "2" definition.

| | plain | RedTeam | premortem | bedrock | long | FirstPrinciples |
|---|---|---|---|---|---|---|
| Real cause anywhere (of 19) | 17 | 17 | 17 | 16 | 16 | 15 |

- Every arm vs plain differs by at most 2 cases, and all p ≥ 0.5.
- The skills' 3× extra text did not surface causes the plain prompt missed. Their lower top-3 scores come from ranking the real cause lower, not from missing it.

## Exploratory: skills vs the long prompt on outcome (rank-weighted, round 7 scorer)
| Comparison | Points | Cases won–lost | Verdict under the round 7 rule |
|---|---|---|---|
| RedTeam vs long | +5 | 6–2 | RedTeam beats long |
| FirstPrinciples vs long | +1 | 5–2 | no difference |
| Premortem vs long | −2 | 2–4 | no difference |

This comparison was not a pre-registered decision. It suggests RedTeam's method may add ranking value that length alone does not. The judges did not reward it: RedTeam vs long was 6–7 on preference.
