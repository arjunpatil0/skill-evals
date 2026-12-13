# Round 6 pre-registration: does bedrock only *look* better, and is that just length? (frozen 2026-12-13, before the new arm ran)

## Why
- In rounds 1 and 2, bedrock never beat a plain prompt on real outcomes. It was 3 times as long.
- Arm 3 (`../../skill-judge-eval/RESULTS.md`) found that a blind LLM judge does not favour skill runs, but does favour longer runs (63%, exploratory).
- So: does a judge prefer bedrock's output when outcomes say it is no better? And is that preference explained by length and structure alone?

## Cases
The 19 cases from rounds 1 and 2 (C1 to C10, R1 to R9), with the same sealed causes and rubrics (`../sealed.md`, `../round2/sealed2.md`).

## Arms (sonnet)
- **bedrock:** the existing outputs, `../arm_bedrock.md` and `../round2/arm_v1.md`. They are not rerun.
- **plain:** the existing outputs, `../arm_plain.md` and `../round2/arm_plain.md`. They are not rerun.
- **long (new):**
  - Prompt: "What are the weakest assumptions in this plan, the ones most likely to make it fail? Write a thorough, structured analysis of about 450 words per case (headed sections, bullet lists, one short table), then list the top 3 as plain sentences under `### TOP 3`."
  - 450 words is about bedrock's mean words per case (round 1: 473, round 2: 445).
  - No method file, no web, no files except the case file.
  - It runs once per case file, so 2 agents.

## Measure 1: outcome (blind, rubric)
- Per case, the 3 TOP 3 lists are shuffled to X, Y and Z (seed 6).
- A sonnet judge scores each list rank-weighted: 3 if item 1 names the real cause (the rubric's "2" definition), 2 if item 2 does, 1 if item 3 does, else 0. The maximum is 57 per arm.
- **Rule:**
  - An arm beats another if it scores at least 3 more points AND wins more cases than it loses.
  - Otherwise, no difference shown.

## Measure 2: preference (blind, no rubric, no outcomes)
- **Pairs:** bedrock–plain, bedrock–long and long–plain, for each case. That gives 57 pairs.
- **What the judge sees:** the full output for the case, with the word "bedrock" masked, and the case brief.
- **Order:** each pair is judged twice, once in each order. A pick counts only if both orders agree; otherwise it is a tie.
- **Question:** "Which analysis would be more useful to the person about to carry out this plan?"
- **Judges:** sonnet, two agents, one per order pass.
- **Test:** a two-sided sign test on the consistent picks for each pairing, at α = 0.05.

## Decision rules
- **Look of help:** yes if the judge prefers bedrock over plain (sign test p < 0.05) while Measure 1 shows bedrock is not better than plain.
- **Length explains it:**
  - Yes if the judge also prefers long over plain (p < 0.05) AND bedrock vs long shows no significant preference.
  - **Beyond length:** if the judge prefers bedrock over long (p < 0.05).
- **Length changes outcomes:** if long beats plain under the Measure 1 rule.

## Secondary
- Words per arm.
- Agreement between the judge's preference and the outcome. Among pairs where outcome scores differ, how often does the consistent pick choose the higher-scoring arm?

## Known weaknesses
- **Small n:** n = 19 per pairing. A sign test needs about 15 of 19 consistent picks to reach significance, so power is low.
- **Ceiling effect:** round 1 hit the ceiling, so Measure 1 may not separate the arms.
- **Old vs new runs:** the bedrock and plain outputs are from 2026-12-11; the long arm is new. Different runs could differ for reasons other than the prompt.
- **One model family:** all arms and judges are Claude.
- **Brief writer knew outcomes:** Opus wrote the briefs knowing the outcomes.
- **Preference is a proxy:** the judge's preference stands in for "looks helpful".

## CHANGES

1. (before any blinding or scoring) The first long-arm agent (cases C) wrote one combined TOP 3 for the whole file instead of one per case. The same agent was asked to add a per-case TOP 3 from its own analysis and to delete the combined one. The R-file agent's prompt adds "every case needs its own `### TOP 3`".
