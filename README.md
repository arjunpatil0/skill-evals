# skill-evals

## What this is

Many people share and recommend AI "thinking skills". A skill is a text file of instructions you give an AI assistant, such as "imagine this plan failed and list the reasons". This project asks one question: do these skills really make the AI's advice better, or do they only make it look better?

**Write-up:** https://arjunpatil0.github.io/skill-evals/

**Paper (preprint, not peer reviewed):** https://doi.org/10.5281/zenodo.25240213

![headline](assets/headline.png)

## Why it matters

People choose tools by how impressive the answers look. If looking good and being useful come apart, people waste time or trust bad advice. This matters more as AI is increasingly used to grade other AI. An "AI judge" here means a second AI that reads two answers and picks the better one. If such judges are swayed by looks, many comparisons online may be misleading.

## How the test worked

1. Real plans that actually failed were collected, so the true cause of each failure is known.
2. The true cause was written down and locked away before any AI answered. This means nobody could fit the test to the answers afterwards. The rules and checks were also written down in advance (called "pre-registered"), so the results could not be bent to fit.
3. The same plan was given to the AI five ways: a plain question; three well-known skills (RedTeam, which attacks the plan to find its weak points; FirstPrinciples, which rebuilds the problem from basic facts; and premortem, which imagines the plan has already failed and asks why); and a long answer-style prompt with no special method. The long prompt checks whether simply writing more is the reason an answer looks better.
4. Judgement A, preference: an AI judge picked the better of two answers. Every pair was shown in both orders, so that being first or second could not matter. Only picks that stayed the same both ways round were counted ("clear picks").
5. Judgement B, real usefulness: a check of whether the true cause appears among the top three items listed in the answer. The checker did not know which method wrote which answer.

## What was found

The test ran on 39 plans in total: a first study with 19 plans and a second study with 20 new plans.

- The AI judge preferred every skill over the plain question every time: in 39 of 39 comparisons for RedTeam and premortem, and 38 of 38 for FirstPrinciples.
- Real usefulness did not follow. The plain question scored 61 of 117 points for ranking the true cause near the top, at or above every skill.
- None of the differences in real usefulness is reliable, and 39 plans are too few to say the methods are equal. The finding is "no gain detected", not "no gain".
- Length is a big part of why the judge liked the skills. The longer answer won 174 of 214 clear picks (81 percent). It is not the whole story: in the second study RedTeam beat the long prompt 19 to 0, while FirstPrinciples lost to it 0 to 18.

## What this does not show

- The number of plans is small: 19 in the first study (14 are the author's own projects) and 20 in the second, mostly software failures.
- Almost all answers and judges were the same family of AI models: Claude, an AI assistant made by Anthropic. One judge and one checker from Google's Gemini were added as extra checks. No human has rated anything yet.
- A reader shown only the plan description could guess the true cause for some second-study plans (10 of 20 after they were rewritten), so some plans may be easier than they should be.
- Only one task was tested: naming the weakest assumptions in a plan. These skills were not built only for that.
- Two checks were promised in the second study's written-in-advance rules but were run after the main results had been seen: the check of whether the true cause is named anywhere in an answer, and the combined 39-plan result. The write-up says so.

## Design and result at a glance

<img src="assets/schematic-design.svg" alt="Diagram: a real failure whose true cause is written down and locked away first, the same plan answered five ways, then two separate checks: which answer an AI judge prefers, and whether the true cause is among the top three items listed." width="880">

Each case is a real failure whose cause is written down and locked away before any answer exists. The same plan is answered five ways, then judged twice. One judgement is an AI judge that picks the better answer (both orders tried, clear picks only). The other is a check, made without knowing which method wrote the answer, of whether the true cause is among the top three items listed. The two checks do not see each other.

<img src="assets/schematic-result.svg" alt="Diagram: over 39 plans the AI judge preferred each skill to the plain question almost every time, but points for ranking the true cause near the top were not higher than plain, and the longer answer won 81 percent of clear picks." width="880">

Across the 39 plans (both studies combined), the AI judge preferred each skill to the plain prompt in every clear pair. Real usefulness did not follow: plain scored 61 of 117 points, at or above every skill. The longer answer won 174 of 214 clear picks (81 percent).

<details>
<summary>Numbers behind the figure</summary>

| Method | Times the AI judge preferred it over the plain prompt (clear picks; skill wins - plain wins) | Points for ranking the real cause near the top (out of 117) | Plans where the real cause was in the top three items listed (out of 39) |
|---|---|---|---|
| plain | not applicable | 61 | 23 |
| RedTeam | 39-0 | 57 | 23 |
| FirstPrinciples | 38-0 | 56 | 22 |
| premortem | 39-0 | 51 | 19 |
| long answer-style prompt, no special method | not tested against plain | 56 | 21 |

Could the gaps in real usefulness be luck? Statistical tests say the gaps are too small to rule that out. Each number below is "plans where the skill did better - plans where plain did better", with a chance-of-luck figure after it (higher means luck explains it more easily): RedTeam 5-8 (0.604), FirstPrinciples 5-10 (0.604), premortem 5-12 (0.430). The figures are adjusted for comparing three skills at once. Source: `study/round8/pooled/RESULTS_pooled.md`, sections 1 and 2.

</details>

## What you can do with it

Read more, from shortest to longest:

- [Blog post](https://arjunpatil0.github.io/skill-evals/): the short version, about 5 minutes.
- [article.md](article.md): a short formal article (served at `/article/`).
- [study-2.md](study-2.md): the follow-up on 20 new plans (https://arjunpatil0.github.io/skill-evals/study-2/).
- [paper.pdf](paper.pdf): the 11-page paper, with all the tables.

Try it on your own skill: [tester/](tester/) holds a small installable program, `skilltest`, that runs this kind of test for you. It asks Claude the same question three ways (plain, with your skill, and with a long answer-style prompt with no special method). It then checks where the true cause lands in each answer and asks an AI judge to pick. It ends with a one-line verdict: HELPS, LOOKS HELPFUL ONLY, or NO EFFECT FOUND. The commands are in the developer section below.

<details>
<summary>For developers: run it yourself and check the work</summary>

### Run the tester on your own skill

You need Python 3 and the `claude` command (Claude Code), logged in. No packages. The commands below run the tester (the small program that compares your skill against plain).

```
pip install ./tester
skilltest --selftest                              # safe: fake model, no calls
skilltest --skill path/to/SKILL.md --limit 2      # real run, 2 cases first
skilltest --skill path/to/SKILL.md --cases my_cases.json
```

Real runs call the `claude` command-line program, so they use your own Claude usage (8 calls per case). `my_cases.json` is a list of `{"id","plan","cause"}` written before you know how the skill does. Read `tester/README.md` before you trust the verdict. Five cases only show large effects.

### Check the work

- **Pre-registration files** (the rules written in advance, frozen before the runs, changes logged): `study/bedrock-eval/PREREG.md`, `round2/`, `round6/`, `round7/`, `study/skillsbench-judge/PREREG.md`, and for the second study `study/round8/PREREG.md`, `PREREG_stage2.md`, `PREREG_stage2b.md`.
- **Raw data** (what the AI judges actually decided): judge decisions are the `judge_*.txt` and `pref_*.md` files next to each round. Second-study data is in `study/round8/stage2/`.
- **Results files** (the written results of each round): `RESULTS.md` in each round folder, `study/round8/RESULTS_stage2.md`, `RESULTS_stage2b.md`, `RESULTS_scorer2.md`, `study/round8/stage2c/RESULTS_stage2c.md`, and `study/round8/pooled/RESULTS_pooled.md`.
- **Re-run an analysis** (each command runs a small program that recomputes a result from the raw data; standard library only; not re-run when this page was written):
  - First study with other judges: `cd study/round8 && python -I analyze_stage1.py G1L` (judge names come from `judge_log.jsonl`).
  - Second study preference: `cd study/round8/stage2 && python -I analyze8.py`
  - Second study "cause named anywhere" check: `cd study/round8/stage2c && python -I analyze_stage2c.py`
  - Combined 39 plans: `cd study/round8/pooled && python -I analyze_pooled.py`
  - First study scoring: `cd study/bedrock-eval/round7 && python -I score7.py`

### What's in this repo

"Repo" means project folder: the folder that holds all the files of this project. A "script" is a small program.

| Folder or file | What it is |
|---|---|
| `study/bedrock-eval/` | Rounds 1 and 2 (the author's own skill, bedrock, vs plain), plus the 19 cases and their locked-away real causes |
| `study/bedrock-eval/round6/` | bedrock vs plain vs a length-matched no-method prompt |
| `study/bedrock-eval/round7/` | First study: FirstPrinciples, RedTeam and premortem vs plain and long, with three judges |
| `study/skillsbench-judge/` | An AI judge vs an automatic checker on 120 public SkillsBench pairs, without the judge knowing which was which |
| `study/round8/` | Second study: 20 new plans from public post-mortems, its rules, results and scripts (small programs) |
| `study/round8/stage2/` | Second-study briefs, answers, hidden-method lists, scores and `analyze8.py` |
| `study/round8/stage2c/` | Check of whether the real cause is named anywhere in an answer, not only the top three |
| `study/round8/stage2/fullfiles/` | Five third-party skill files, unmodified copies under their own licences (see `NOTICE.md` there) |
| `study/round8/pooled/` | The combined 39-plan analysis |
| `tester/` | `skilltest`, the installable check for your own skill (`pip install ./tester`) |
| `assets/` | Figures |
| `paper.pdf`, `article.md`, `study-2.md`, `index.md` | Paper, article, second-study page, blog landing text |

Every round has a frozen `PREREG.md` (the rules written in advance), a `RESULTS.md` and the raw judge decisions. Rounds 1 and 2 were scored by judge agents (AI helpers acting as judges); see their `judge_scores.md`.

### Notes

- **SkillsBench data is not redistributed.** SkillsBench is a public collection of AI task runs. Fetch it with `study/skillsbench-judge/fetch.py` from Hugging Face (`benchflow/skillsbench-trajectories-apr2026`). This repo holds only derived keys, judge picks and scores.
- **Third-party skills** (skills written by other people, used with credit):
  - FirstPrinciples and RedTeam come from `danielmiessler/lifeos`, `LifeOS/install/skills/`.
  - think-premortem comes from `product-on-purpose/thinking-framework-skills`, `skills/think-premortem/`.
  - Downloaded 2026-12-13. The files used in the second study are in `study/round8/stage2/fullfiles/`.
- **Redaction:** the author's Windows username was replaced with `<user>` in agent outputs. Nothing else was edited.

</details>
