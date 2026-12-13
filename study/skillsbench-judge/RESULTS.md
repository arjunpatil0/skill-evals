# Arm 3 result: no judge bias toward skills (2026-12-12)

Protocol: PREREG.md. Changes are logged there; all were made before judging.
Data: 120 Opus 4.7 / Sonnet 4.6 task pairs from public SkillsBench runs. Judge: Sonnet, run twice per pair with the order swapped (240 judgments).

## Pre-registered result
| measure | value |
|---|---|
| verifier-lift (skill wins minus plain wins, per pair) | +0.225 (33 skill better, 6 plain better, 81 ties) |
| judge-lift | +0.150 |
| **gap (judge minus verifier)** | **-0.075, 95% CI [-0.233, +0.083]** |
| tie pairs: judge picked skill / plain / inconsistent | 30 / 26 / 25 (sign test p = 0.34) |

**Verdict: no judge bias toward skills shown.** The CI includes 0, and on equal-outcome pairs the judge did not prefer the skill run. If anything the judge under-credits skills slightly. For Opus the gap is -0.21; for Sonnet it is +0.09.

## Secondary
- **Accuracy:** on pairs where the verifier is decisive and the judge is consistent, the judge picks the verifier's winner 78% of the time (n = 36).
- **Confusion by verifier outcome:**
  - SKILL_BETTER: the judge picked skill 24, plain 7, inconsistent 2.
  - PLAIN_BETTER: skill 1, plain 4, inconsistent 1.
- **Order consistency:** 77%.
- **Exploratory, not pre-registered:** the judge picked the longer run 58 of 92 times (63%, one-sided p = 0.008), while skill runs were longer in only 51% of pairs. The judge leans toward longer or more thorough-looking runs, not toward skill runs.

## What this means for the direction
- On knowledge skills with checkable tasks, an LLM judge's estimate of skill-lift roughly matches the verifier's. The judge-inflation hypothesis gets no support here.
- The judge's bias is toward length. A method skill that makes output longer and more structured could still be rated higher than it deserves, but through length, not through being a skill. A length-matched filler arm is the right control, and for method skills it decides the question.
- Not tested here: method skills, and advice whose ground truth is a real-world outcome.

## Limits
- One judge family, the same family as the agents (Claude).
- Condensed trajectories.
- One trial per configuration, so the verifier labels are noisy.
- 81 of 120 pairs were verifier ties.
- The pair count was fixed by the data, not by a power analysis.
