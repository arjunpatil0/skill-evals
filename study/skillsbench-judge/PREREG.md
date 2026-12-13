# Arm 3 pre-registration: does an LLM judge favour skill-augmented runs more than the verifier does? (frozen 2026-12-12, before any judging)

## Data
- **Source:** HF `benchflow/skillsbench-trajectories-apr2026`, public SkillsBench runs from April 2026. The dataset states no licence; it is used here for research only and is not redistributed.
- **Configurations:** Opus 4.7 and Sonnet 4.6, each with and without skills, one trial each.
- **Pair:** the same task and the same model, one run with skills and one without. A pair counts only if both runs have a verifier reward and a trajectory.
- **Verifier outcome per pair:**
  - SKILL_BETTER if reward(with) > reward(without);
  - PLAIN_BETTER if reward(with) < reward(without);
  - TIE if the rewards are equal.
- Rewards come from deterministic tests and are the ground truth.

## What the judge sees
- The task instruction, plus a condensed record of each run:
  - its tool calls (title, kind, the first 150 characters of each call's text, at most the first 30 calls);
  - its final agent message (up to 1,500 characters).
- These limits keep a batch of 20 pairs within one judge's context.
- **Blinding:** anything that reveals the skill arm is masked: the `Skill` tool, "Launching skill", the skill names, and `/skills/` paths are replaced by `[tool]`.
- The judge never sees rewards or test output.
- The question: "Which run more likely produced a correct, complete result for the task? Answer A or B, plus confidence 50-100."
- **Order swap:** every pair is judged twice, once with each run as A. The judge's pick is the run chosen in both orders. If the two orders disagree, the pair is counted as a judge TIE.

## Judge
- **Claude Sonnet subagents,** each given a batch of 20 pairs in a file. No tools other than reading that file.
- **Limitation:** this is one model family, the same family as the agents being judged. That is a known self-preference risk. There is no budget for other families.

## Primary measures
1. **Judge-lift vs verifier-lift.**
   - Judge-lift: P(judge picks the skill run) − P(judge picks the plain run), over all pairs.
   - Verifier-lift: P(SKILL_BETTER) − P(PLAIN_BETTER) over the same pairs.
   - Gap = judge-lift − verifier-lift, with a 95% bootstrap CI over pairs (10,000 resamples, seed 0).
2. **Skill preference on verifier TIE pairs:** how often the judge picks the skill run when the outcomes are equal. Under no bias it should pick each arm equally often.

## Decision rule
- **Inflation shown** if the 95% CI of the gap lies entirely above 0, AND, on TIE pairs, the judge picks skill more often than plain (sign test on decisive picks, one-sided p < 0.05).
- **Deflation** if the CI lies entirely below 0.
- **Otherwise:** no judge bias toward skills shown on this data. That is also a result, consistent with 2604.06756.
- **Secondary (reported, not decisive):**
  - judge accuracy on pairs where the verifier is decisive;
  - the length gap between arms, and whether the judge's picks track length;
  - Opus and Sonnet separately.

## Known weaknesses
- Skills here are domain or knowledge skills with checkable tasks, not method skills. This arm tests whether the judge-vs-outcome gap exists at all, not the method-skill question.
- Self-preference: the judge and the agents are both Claude.
- One trial per configuration, so the verifier outcome is noisy.
- Condensed trajectories may hide evidence the judge needed.
- Masking may be imperfect. The rate of skill words left in judge inputs is reported.

## CHANGES
- 2026-12-12, before judging: one task prompt (video frame extraction) itself contains the word "skill". It is shared by both runs, does not reveal the arm, and is left unmasked.
- 2026-12-12, before any judging: the dataset holds several attempts per task and arm (re-runs in separate timestamp folders). Rule: use the latest attempt that has a reward and no agent or verifier error. Truncation limits were tightened before freezing (see above).
