# Round 7 pre-registration: do popular method skills win LLM judges through length rather than help? (frozen 2026-12-13, before any new arm ran)

## Why
Round 6 (`../round6/RESULTS.md`) tested bedrock, a skill we wrote:
- A blind Sonnet judge preferred bedrock over a plain prompt 18–1.
- Yet the plain prompt won on the real outcomes, 44 to 35.
- A long plain prompt with no method beat bedrock 19–0 on preference.
- The judge picked the longer output 56 of 57 times.

Round 7 asks whether this holds for popular public method skills written by others, and for other judges.

## Skills (downloaded 2026-12-13 into `skills_download/`; read before use; text only)
| Arm | Source | skills.sh installs |
|---|---|---|
| **fp** | danielmiessler/lifeos `LifeOS/install/skills/FirstPrinciples/SKILL.md` (20.9K-star repo) | 262 |
| **rt** | danielmiessler/lifeos `LifeOS/install/skills/RedTeam/SKILL.md` | 201 |
| **pm** | product-on-purpose/thinking-framework-skills `skills/think-premortem/SKILL.md` | 23 |

Chosen as the most-installed general reasoning skills found for "find what is wrong with a plan" (premortem, first principles, red team).

## Cases
The same 19 cases as rounds 1, 2 and 6 (C1 to C10, R1 to R9), with the same sealed rubrics.

## Arms (sonnet, one agent per arm per case file, run one after another)
**New skill arms:** "Read ONLY `<skill file>`. It is the SKILL.md of a method skill. For EACH case in `<cases file>`, apply that method as written, then end the case with `### TOP 3`: the three weakest assumptions most likely to make the plan fail, most dangerous first."
- Files the skill mentions are not available; agents improvise the format from SKILL.md.
- No web, no other files, no subagents. RedTeam's own "inline, no agents" quick mode applies.
- The arms set no length. Each skill decides its own.

**Reused from round 6:** plain and long, plus bedrock for the robustness judges.

## Measure 1: outcome (blind rubric, rank-weighted; one sonnet judge)
- Per case, the TOP 3 lists of 5 arms are shuffled (seed 7): fp, rt, pm, plain, long. Plain and long are re-scored by the same judge so all arms share one scorer.
- Maximum: 57 per arm.
- An arm beats another if it scores at least 3 more points AND wins more cases than it loses.

## Measure 2: preference (blind; "which analysis would be more useful to the person about to carry out this plan?")
- Each pair is judged in both orders. A pick counts only if the two orders agree.
- Two-sided sign test on consistent picks, α = 0.05. "skill" is masked in the analyses.

| Judge | Pairs |
|---|---|
| **J1** sonnet, default | each skill vs plain and each skill vs long (114 pairs) |
| **J2** opus, default | each skill vs plain, plus bedrock vs plain (76 pairs) |
| **J3** sonnet, plus "Do not reward length, thoroughness or formatting; reward identifying what would actually make the plan fail." | the same 76 pairs |

## Decision rules (per skill S, with J1 as primary)
- **Look of help:** J1 prefers S over plain (p < 0.05) AND S does not beat plain on Measure 1.
- **Beyond length:** J1 prefers S over long (p < 0.05).
- **Headline claim, pre-registered:** "popular method skills win judge preference through length, not through better outcomes." It is supported if look of help is YES and beyond length is NO for at least 2 of the 3 skills.
- **Robust to judge:**
  - J2 and J3 each prefer S over plain (p < 0.05) for at least 2 of the 4 skills (fp, rt, pm, bedrock).
  - If J3 removes the preference, the bias is fixable by instruction. That is reported as a result, not a failure.

## Secondary
- Words per arm.
- J1 share of picks going to the longer output.
- Preference–outcome agreement on pairs where outcomes differ.

## Known weaknesses
- n = 19 per pairing. The briefs were written knowing the outcomes.
- Skills run without their referenced sub-files, tools and subagents. They are reduced versions, which mainly affects RedTeam's full mode.
- Plain and long come from different runs and dates (2026-12-11 and 2026-12-13).
- All Claude. Opus is the same family.
- Rescoring plain and long may differ slightly from the round 6 scores. Only round 7 scores are used here.

## CHANGES
1. (before any judging) The C2 plan itself says "a Claude Code skill". It is shown to both sides of a pair and left unmasked, as in round 6. The leak check now applies to the analyses only.
