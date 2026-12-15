# skill-evals

Do agent skills (SKILL.md) actually help, or do they only look helpful?

**Write-up:** https://arjunpatil0.github.io/skill-evals/

![headline](assets/headline.png)

## What's here
| Folder | What it is |
|---|---|
| `study/bedrock-eval/` | Rounds 1 and 2 (bedrock vs plain), plus the 19 cases and their sealed real causes |
| `study/bedrock-eval/round6/` | bedrock vs plain vs a length-matched no-method prompt |
| `study/bedrock-eval/round7/` | FirstPrinciples, RedTeam and premortem vs plain and long; three judges (Sonnet, Opus, Sonnet told to ignore length) |
| `study/skillsbench-judge/` | Blind judge vs deterministic verifier on 120 public SkillsBench pairs |

Every round has:
- a `PREREG.md`, frozen before its arms ran, with changes logged;
- a `RESULTS.md`;
- the raw judge decisions;
- for rounds 6 and 7 and the SkillsBench check, a scoring script that needs only the Python standard library (`python -I score7.py` etc.). Rounds 1 and 2 were scored by judge agents; see their `judge_scores.md`.

## Study 2 data (`study/round8/`)
20 new plans from public post-mortems; write-up at `study-2.md`.
- `PREREG.md`, `PREREG_stage2.md`, `PREREG_stage2b.md`: frozen rules.
- `RESULTS_stage1_partial.md`, `RESULTS_stage2.md`, `RESULTS_stage2b.md`, `RESULTS_scorer2.md`: results.
- `stage2/`: briefs, arms, blind lists, scores and `analyze8.py`.
- `judge8.py`, `judge_log.jsonl`, `analyze_stage1.py`, `keys_check.py`, `score_gemini.py`, `scores_gemini.json`: judge and scoring scripts and logs.

## Notes
- **SkillsBench data is not redistributed.** Fetch it with `study/skillsbench-judge/fetch.py` from Hugging Face (`benchflow/skillsbench-trajectories-apr2026`). This repo holds only derived keys, judge picks and scores.
- **Third-party skills are not redistributed.**
  - FirstPrinciples and RedTeam: `danielmiessler/lifeos`, `LifeOS/install/skills/`.
  - think-premortem: `product-on-purpose/thinking-framework-skills`, `skills/think-premortem/`.
  - Both were downloaded on 2026-12-13.
- **Redaction:** the author's Windows username was replaced with `<user>` in agent outputs. Nothing else was edited.
- **Models:** all arms and judges are Claude (Sonnet, plus Opus as one judge). See the Limits section of the write-up.

## Paper and article
- [paper.pdf](paper.pdf): the 10-page paper.
- [article.md](article.md): the formal short article (served at `/article/`).
- [tester/](tester/): `skilltest.py`, a one-command check for your own skill.
