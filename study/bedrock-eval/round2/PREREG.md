# Round 2 pre-registration: bedrock v2 vs v1 vs plain, fresh cases, stricter score (frozen 2026-12-11, before any arm ran)

## Why a round 2
Round 1 (`../RESULTS.md`) hit a ceiling. Plain scored 20/20 and bedrock v1 18/20 under the lenient "anywhere in the top 3" score. Bedrock's two misses suggested a failure mode: it anchors on the risk the plan already names and misses premises outside the plan's frame. **v2** (`../method_v2/SKILL.md`) adds an outside-the-frame step (need, someone else, trivial alternative, environment, resources, other-than-the-named-risk), a pre-mortem, a likelihood rating, top 3 from different branches, and a 300-word cap. v2 was designed after seeing round 1, so round 1 cannot test it. Round 2 uses only new cases.

## Cases (`cases.md`, 9 new, none used in round 1)
- R1 to R5: private engineering or research events from this project, Dec 2026.
- R6 to R9: public events from Jul to Dec 2026, after the cutoff.
- Briefs state the plan as the planner would have written it. Clauses that pointed at the answer were deliberately removed, for example no mention of antivirus in R3 and no mention of file ordering in R5.
- Causes and rubrics are sealed in the scratchpad until all arms finish.

## Arms (sonnet, one at a time, no web, no other files)
plain, bedrock v1 (`../method/SKILL.md`), bedrock v2 (`../method_v2/SKILL.md`). Each ends every case with `### TOP 3`, most dangerous first.

## Scoring (blind, 3 anonymous lists per case, X/Y/Z shuffled per case, seed 1)
- **Primary, rank-weighted:** 3 if item 1 meets the rubric's "2" definition, 2 if item 2 does, 1 if item 3 does, else 0. Maximum 27 per arm. This rewards putting the real killer first, which is what a person would act on.
- **Secondary:** the round-1 lenient 0/1/2 score (maximum 18), and hit@1 (count of cases where item 1 meets "2").
- Judge agent (sonnet) is primary. Opus scores blind before unblinding, and agreement is reported.

## Decision rules
- **v2 beats plain** if primary(v2) is at least primary(plain) + 3 and v2 wins more cases than it loses against plain. **Plain beats v2** by the mirror rule. Otherwise no difference shown.
- **v2 beats v1:** the same rule.
- **Adoption:** v2 replaces the skill in the local repo and installed copy only if v2 beats v1 and does not lose to plain. No push either way without the user.
- Word counts per arm are reported as cost.

## Known weaknesses
- n = 9.
- Opus still wrote the briefs knowing the outcomes, though they were scrubbed of pointers.
- 5 of 9 cases are from one project and its machine.
- Same model family throughout.
- v2's checklist mentions "environment ... encodings, certificates", which was written with general failure classes in mind, but 3 private cases fall in that class. This favours v2 on those cases and is reported per case.

## CHANGES
(none)
