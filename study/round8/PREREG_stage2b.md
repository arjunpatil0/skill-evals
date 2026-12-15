# Stage 2b: full-files arm (frozen 2026-12-14, before any run)

Why: stage 2 and round 7 used only the SKILL.md text. All three skills route to files that ship with them. A reviewer can say we tested a thinner skill than the installed one.

## Files (public GitHub, downloaded into `stage2/fullfiles/`, read before use; hashes in `hashes.txt`)
- FirstPrinciples-full: SKILL.md + `Intents/Challenge.md` + `Intents/Deconstruct.md` (the two intents RedTeam's own file names for finding weak assumptions).
- RedTeam-full: SKILL.md + `Intents/ParallelAnalysis.md`.
- premortem-full: SKILL.md + `references/TEMPLATE.md`.
- Same SKILL.md hashes as stage 2 (`arms/skill_hashes.txt`).

## Deviation we cannot remove
RedTeam's full pass dispatches attackers across vendors with `Inference.ts` and the FirstPrinciples skill. We have neither. The agent is told to run the inline pass (the file defines it: one model, no spawn). The cross-vendor part is NOT tested; the paper must say so. Skipped on purpose: `Setup.md`, `TestIdea.md`, `AdversarialValidation.md` (need world models or other tasks).

## Design
- Same 20 stage 2 cases (v2 briefs), same task wording as stage 2: "Read ONLY the files listed. They are a method skill. For EACH case apply that method as written, then end with `### TOP 3`: the three weakest assumptions most likely to make the plan fail, most dangerous first."
- Sonnet, one agent per arm, run one after another. No agent sees sealed causes.
- Scoring: same blind Sonnet scorer and rubric, scored in a blind list that mixes the new arm lists with plain (the stage 2 plain lists reused). Same rank-weighted top-3 score.
- Preference: new arms vs plain and vs long, same Sonnet judge, both orders.

## Hypotheses (confirmatory)
- F1: each full-files arm differs from its SKILL.md-only arm on outcome (two-sided exact sign test, per-case wins and losses, Holm over 3).
- F2: the stage 2 pre-registered rule outcomes (look of help, beyond length) are unchanged, in the same direction, for each skill.
- Report words per case. Everything else is exploratory.

## What each result means
- No change: the SKILL.md-only result stands for the installed skill, apart from the untested cross-vendor RedTeam part.
- Change: the paper reports the full-files version as the main skill result and the SKILL.md-only result beside it.

## Known limits
One run per arm. Inline RedTeam only. Same cases as stage 2, so no new case set.

CHANGES
(none yet)
- 2026-12-14, before scoring: arms run and blinded with `build8b.py` (seed 9). Outcome lists (V-Y) show TOP 3 only. Preference items show full answers with only the stage 2 mask ("bedrock", "skill(s)", "SKILL.md"), so method headings (e.g. STEELMAN, Constraint Analysis) are visible to the judge, as in stage 2. Word counts per arm: fpF 6854, rtF 6569, pmF 7861, plain 1965, long 8168.
- 2026-12-14: results in `RESULTS_stage2b.md`. Holm not applied to preference p-values (all below 0.001 or equal to 1); stated there.
