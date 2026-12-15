# Round 8 pre-registration, stage 2: new plans (frozen 2026-12-14, before any new plan was written or run)

## Why
Round 7 has 19 plans, 14 of them the author's own, and the briefs were written knowing the outcomes. Stage 2 adds new plans from public post-mortems, built under rules that limit hindsight, and tests whether the round 7 pattern repeats on plans nobody tuned the method to.

## Plan selection (a builder agent works from public sources; no result is seen by the builder)
A case is eligible only if all four hold:
1. The failure happened, and its post-mortem was published, after 2026-06-30 (after the answering models' training data).
2. The organisation itself, or a primary investigation, names one main cause in a retrievable document (URL recorded).
3. A plan can be written from facts known BEFORE the failure, with no hint of the cause, its symptoms or the outcome.
4. The cause is a single sentence a rubric can check.
All eligible cases found are included, in the order found, up to 30. No case is dropped after any answer or judge result is seen. If fewer than 20 qualify, stage 2 is reported as underpowered.

## Case files (same format as rounds 6 and 7)
- Brief: plan as it stood, 80 to 200 words.
- Sealed cause and a 0 to 3 rubric, written and saved BEFORE any arm runs, in `sealed_new.md` (not shown to arm agents, judges or the answer scorer).
- Leakage audit (before arms): a blind agent sees only the brief and lists the 3 weakest assumptions. If its list contains the sealed cause for more than 60 percent of cases, that is reported as a leakage risk and the briefs are rewritten ONCE with no change to the cause.

## Arms (same prompts as round 7; Sonnet, one agent per arm per case file, run one after another)
plain, RedTeam, FirstPrinciples, premortem (text-only SKILL.md versions, hashes recorded), long no-method. Every arm ends with `### TOP 3`. Plain is run in the same session as the others (fixes a round 7 weakness).

## Measures
- Outcome: rank-weighted top-3 score, 3/2/1, maximum 3 x N. Two scorers: blind Sonnet (as before) and a blind non-Claude scorer (Gemini). Primary outcome is Sonnet; Cohen's kappa between scorers on the 0 to 3 rubric is reported.
- Preference: Sonnet J1 (as round 7) plus the non-Claude judges of stage 1.
- Words per arm.

## Decision rules (the same as round 7, applied to the NEW plans alone; the pooled 19 + N result is reported second and labelled pooled)
- Look of help: a judge prefers skill S over plain (two-sided exact sign test, p < 0.05, consistent picks only) AND S does not beat plain on outcome by at least 3 points with more wins than losses.
- Beyond length: a judge prefers S over long (p < 0.05).
- Headline replicates if look of help is YES and beyond length is NO for at least 2 of 3 skills.
- Found-then-buried (previously exploratory): a blind scorer checks whether the sealed cause appears anywhere in each full answer; now pre-registered as confirmatory for the new plans.

## What each result means
- If it replicates: the paper's claim stands on 19 + N plans with new, less author-tuned cases.
- If it does not: the paper says the round 7 pattern did not replicate on new plans, and reports the numbers beside round 7.
- Multiple comparisons: Holm correction is applied across the 3 skills and reported next to uncorrected p.

## Known weaknesses
Briefs are still written by an AI agent from public documents. Post-mortems may state causes in hindsight that were partly visible earlier. Cases are skewed to publicly documented failures. All answers are Claude; judges include non-Claude families.

## CHANGES
1. (2026-12-14, after the blind audit) The audit lists were scored with the sealed rubric, counting rubric 2 or 3 as "contains the sealed cause". 14 of 20 cases (70 percent) did, above the 60 percent threshold; only 3 of 20 (15 percent) scored a full 3. The rule says rewrite once, so the 14 flagged briefs are rewritten once (`cases_N_v2.md`, with a removal log), the cause unchanged, and the blind audit is repeated on the rewritten set. Both audit results are reported. No second rewrite.
