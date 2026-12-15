# skill-evals

A "skill" here is a text file of instructions that tells an AI coding assistant how to think, for example "imagine this plan failed and list why". I asked whether popular skills really help, or only look like they help to an AI judge (a second AI model that reads two answers and picks the better one). The judge preferred the skills every time, but in my tests none of them found the real cause of a failure more often than a plain prompt did.

**Write-up:** https://arjunpatil0.github.io/skill-evals/

![headline](assets/headline.png)

## The short answer

- I took real failed plans where I knew the true cause. I wrote that cause down and sealed it before any AI answered.
- The AI judge preferred every skill over a plain prompt in every consistent comparison: 39 of 39 plans for RedTeam and premortem, 38 of 38 for FirstPrinciples. This pools Study 1 (19 plans) and Study 2 (20 plans).
- Then I checked whether each answer ranked the real cause in its top 3. None of the skills did better than the plain prompt. Plain scored 61 of 117 points, at or above every skill. I found no detectable gain in 39 plans, but that is not proof the arms are equal.
- Length is a big part of why the judge liked the skills. The longer answer won 174 of 214 consistent picks (81 percent). It is not the whole story: in Study 2 RedTeam beat a long no-method prompt 19 to 0, while FirstPrinciples lost to it 0 to 18.
- Limits: small (19 + 20 plans), almost all Claude models, no human raters yet.

"Sealed" means I wrote the rules and the true causes down before running anything (a pre-registration). "Blind" means the checker did not know which answer came from which method.

## Design and result at a glance

<img src="assets/schematic-design.svg" alt="Schematic: a real failure with a sealed cause, the same plan answered five ways, then two independent checks, an AI judge's preference and a blind outcome check." width="880">

Each case is a real failure whose cause is written down and sealed before any answer exists. The same plan is answered five ways, then scored twice. One score is an AI judge that picks the better answer (order swapped, consistent picks only). The other is a blind check of whether the sealed cause is ranked in the top 3. The two checks do not see each other.

<img src="assets/schematic-result.svg" alt="Schematic: over 39 plans the judge preferred each skill to plain almost every time, but outcome points were not higher than plain, and the longer answer won 81 percent of consistent picks." width="880">

Pooled over 39 plans (Study 1 and Study 2), the judge preferred each skill to the plain prompt in every consistent pair. Outcome did not follow: plain scored 61 of 117 points, at or above every skill. None of the outcome differences survives correction, and 39 plans cannot show that the arms are equal. The longer answer won 174 of 214 consistent picks (81 percent).

<details>
<summary>Numbers behind the figure</summary>

| Arm | Judge wins vs plain (consistent picks) | Outcome points (of 117) | Outcome hits (of 39) |
|---|---|---|---|
| plain | n/a | 61 | 23 |
| RedTeam | 39-0 | 57 | 23 |
| FirstPrinciples | 38-0 | 56 | 22 |
| premortem | 39-0 | 51 | 19 |
| long, no method | not tested vs plain | 56 | 21 |

Outcome tests vs plain (paired sign test, Holm over the 3 skills): RedTeam 5-8 (p 0.604), FirstPrinciples 5-10 (p 0.604), premortem 5-12 (p 0.430). Source: `study/round8/pooled/RESULTS_pooled.md`, sections 1 and 2.

</details>

## How to read this

- [Blog post](https://arjunpatil0.github.io/skill-evals/): the short version, about 5 minutes.
- [article.md](article.md): the formal short article (served at `/article/`).
- [study-2.md](study-2.md): the follow-up on 20 new plans (https://arjunpatil0.github.io/skill-evals/study-2/).
- [paper.pdf](paper.pdf): the 10-page paper, with all the tables.

## Try it on your own skill

[tester/](tester/) holds `skilltest.py`. It asks Claude the same question three ways (plain, with your skill, and with a long no-method prompt). Then it scores where the real cause lands and asks a judge to pick. It ends with a one-line verdict: HELPS, LOOKS HELPFUL ONLY, or NO EFFECT FOUND. You need Python 3 and the `claude` command (Claude Code), logged in. No packages.

```
cd tester
python skilltest.py --selftest                              # safe: fake model, no calls
python skilltest.py --skill path/to/SKILL.md --limit 2      # real run, 2 cases first
python skilltest.py --skill path/to/SKILL.md --cases my_cases.json
```

Real runs call the `claude` CLI, so they use your own Claude usage (8 calls per case). `my_cases.json` is a list of `{"id","plan","cause"}` written before you know how the skill does. Read `tester/README.md` before you trust the verdict. Five cases only show large effects.

## Check my work

- **Pre-registrations** (frozen before the runs, changes logged): `study/bedrock-eval/PREREG.md`, `round2/`, `round6/`, `round7/`, `study/skillsbench-judge/PREREG.md`, and for Study 2 `study/round8/PREREG.md`, `PREREG_stage2.md`, `PREREG_stage2b.md`.
- **Raw data:** judge decisions are the `judge_*.txt` and `pref_*.md` files next to each round. Study 2 data is in `study/round8/stage2/`.
- **Results files:** `RESULTS.md` in each round folder, `study/round8/RESULTS_stage2.md`, `RESULTS_stage2b.md`, `RESULTS_scorer2.md`, `study/round8/stage2c/RESULTS_stage2c.md`, and `study/round8/pooled/RESULTS_pooled.md`.
- **Re-run an analysis** (standard library only; I did not run these while writing this):
  - Study 1 with other judges: `cd study/round8 && python -I analyze_stage1.py G1L` (judge names come from `judge_log.jsonl`).
  - Study 2 preference: `cd study/round8/stage2 && python -I analyze8.py`
  - Study 2 "cause named anywhere" check: `cd study/round8/stage2c && python -I analyze_stage2c.py`
  - Pooled 39 plans: `cd study/round8/pooled && python -I analyze_pooled.py`
  - Study 1 scoring: `cd study/bedrock-eval/round7 && python -I score7.py`

## What's in this repo

| Folder or file | What it is |
|---|---|
| `study/bedrock-eval/` | Rounds 1 and 2 (my own skill, bedrock, vs plain), plus the 19 cases and their sealed real causes |
| `study/bedrock-eval/round6/` | bedrock vs plain vs a length-matched no-method prompt |
| `study/bedrock-eval/round7/` | Study 1: FirstPrinciples, RedTeam and premortem vs plain and long, with three judges |
| `study/skillsbench-judge/` | Blind judge vs an automatic checker on 120 public SkillsBench pairs |
| `study/round8/` | Study 2: 20 new plans from public post-mortems, its rules, results and scripts |
| `study/round8/stage2/` | Study 2 briefs, answers, blind lists, scores and `analyze8.py` |
| `study/round8/stage2c/` | Check of whether the real cause is named anywhere in an answer, not only the top 3 |
| `study/round8/stage2/fullfiles/` | Five third-party skill files, unmodified copies under their own licences (see `NOTICE.md` there) |
| `study/round8/pooled/` | The pooled 39-plan analysis |
| `tester/` | `skilltest.py`, the check for your own skill |
| `assets/` | Figures |
| `paper.pdf`, `article.md`, `study-2.md`, `index.md` | Paper, article, Study 2 page, blog landing text |

Every round has a frozen `PREREG.md`, a `RESULTS.md` and the raw judge decisions. Rounds 1 and 2 were scored by judge agents; see their `judge_scores.md`.

## Limits

- Small: 19 plans in Study 1 (14 are my own projects) and 20 in Study 2, mostly software incidents.
- Almost everything is Claude: the answers, the judges and the main scorer. One Gemini judge and one Gemini scorer were added as checks. No human has rated anything yet.
- A blind reader could guess the sealed cause from some Study 2 plans (10 of 20 after I rewrote them), so some plans may be easier than they should be.
- I tested one task, naming the weakest assumptions. These skills were not built only for that.
- The "named anywhere" check and the pooled 39-plan result were promised in the Study 2 rules but run after I had seen the main results. The write-up says so.
- "No detectable gain" is not "no gain". 39 plans cannot show the skills are equal to plain.

## Notes

- **SkillsBench data is not redistributed.** Fetch it with `study/skillsbench-judge/fetch.py` from Hugging Face (`benchflow/skillsbench-trajectories-apr2026`). This repo holds only derived keys, judge picks and scores.
- **Third-party skills:**
  - FirstPrinciples and RedTeam come from `danielmiessler/lifeos`, `LifeOS/install/skills/`.
  - think-premortem comes from `product-on-purpose/thinking-framework-skills`, `skills/think-premortem/`.
  - Downloaded 2026-12-13. The files used in Study 2 are in `study/round8/stage2/fullfiles/`.
- **Redaction:** the author's Windows username was replaced with `<user>` in agent outputs. Nothing else was edited.
