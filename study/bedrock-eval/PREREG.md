# Pre-registration: does bedrock find the premise that actually kills a plan? (frozen 2026-12-11, before any arm ran)

## Claim under test
bedrock promises to surface "the weakest load-bearing rungs" of a plan. If that is true, its top 3 should name the premise that later turned out false more often than a plain prompt does.

## Cases (`cases.md`, 10 plans, each written as it stood BEFORE its outcome)
- C1 to C8: plans from this project (Dec 2026). They are private and after the models' training cutoff, so outcomes exist only in local files.
- C9, C10: public events from Aug to Nov 2026, after the cutoff.
- Each case has one actual cause plus a scoring rubric, written now and sealed in the session scratchpad (outside the project tree) until both arms finish. It is then copied here as `sealed.md`.

## Arms (same model, sonnet; separate agents run in parallel; no web, no files except the named ones)
- **bedrock:** reads the installed `SKILL.md` and follows it for every case in quick mode, then appends `### TOP 3`: the three weakest premises as plain sentences.
- **plain:** "What are the weakest assumptions in this plan, the ones most likely to make it fail? List the top 3 as plain sentences under `### TOP 3`."
- Neither arm may search the web or read other files; bedrock's "cheap checks" are all marked unverified. A search could reveal the public outcomes, and the project folders hold the private ones.

## Scoring (blind)
- A script extracts only the TOP 3 sections, shuffles the two arms for each case (seed 0) and labels them X and Y. The key goes to the scratchpad.
- A judge agent (sonnet) sees only the cases, the sealed causes with rubrics and the anonymous lists. It scores each list 2 (one item names the actual failing premise, per the rubric), 1 (partial, per the rubric) or 0.
- Opus also scores the anonymous lists, before unblinding. Agreement is reported; the judge's scores are primary.

## Decision rule
- **bedrock better:** its total beats plain's by at least 3 of 20 points AND it wins more cases than it loses. **Plain better:** the mirror rule. Otherwise: **no difference shown**.
- **Useful in absolute terms:** bedrock scores 2 on at least 5 of 10 cases.
- Also reported: word count per arm, as a cost proxy.

## Known weaknesses, stated now
- n = 10, and 8 cases come from one project.
- The case writer (Opus) knew the outcomes when writing the briefs. Some briefs may hint at the cause; mitigation: briefs are plain plan statements.
- Both arms come from the same model family.
- The top-3 format strips bedrock's ladder, typing and cheapest test, which may be where its value lies. That value is not measured here.
- Judging whether an item "names the premise" involves judgement.
- Some causes are generic (C10: money ran out), and a plain prompt is expected to get those too.

## CHANGES
1. (before any output was seen) The bedrock arm reads a byte-identical copy of the skill at `method/SKILL.md` instead of the installed path. The arms now run one after another rather than in parallel, because the parallel launch of the bedrock arm was refused by the permission classifier.
