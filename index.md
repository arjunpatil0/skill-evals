---
layout: default
title: "Evaluate Agent Skills: AI Judges Mostly Reward Length"
description: "AI judges picked three Claude Code skills 17–19 times out of 19. A plain prompt still ranked the real problem highest. Full data inside."
author: Arjun Patil
lang: en
image:
  path: /assets/headline.png
  alt: "Bar charts: skills win 17–19 of 19 AI judge picks; the plain prompt scores highest on ranking the real problem first (43 of 57 points)"
twitter:
  card: summary_large_image
seo:
  type: BlogPosting
date: 2026-12-13
last_modified_at: 2026-12-13
---

# The AI judge loved three Claude skills. The real results didn't.

*By [Arjun Patil](https://github.com/arjunpatil0), a solo builder who writes and tests Claude Code skills. Tested 2026-12-11 to 2026-12-13.*

**Read it your way:** this page is the 30-second version. For the formal write-up, read the [article]({{ '/article/' | relative_url }}) or the [full paper (PDF, 4 pages)]({{ '/paper.pdf' | relative_url }}).

<details markdown="1"><summary>Abstract (from the paper)</summary>

A thinking skill is a text file of instructions that tells a coding assistant how to reason. Such skills produce advice, so there is no automatic pass/fail test, and people ask a second AI model, a judge, which answer is better. We test whether that judge measures real help. We built 19 plans whose real cause of failure is known and sealed in advance, and compared a plain question, three popular skills, and a prompt that only asks for a long answer with no method. The judges preferred the skills over the plain question 17 to 19 times out of 19, yet no skill ranked the real cause higher than the plain question (plain 43 of 57 points, skills 34 to 41). The judges picked the longer answer in 89 to 99 percent of their consistent picks, even when told not to reward length, and no skill beat the long no-method prompt.

</details>

I build Claude Code skills. I don't trust one until I've tested it. My own two never beat a plain prompt.

So I went after how everyone tests skills: asking an AI which answer is better. It's broken. Here's the proof.

![The AI judge picked the skill answer 17 to 19 times out of 19. On ranking the real problem first, the plain prompt scored 43 of 57 and the skills scored 34 to 41.]({{ '/assets/fig-hook.svg' | relative_url }})

## The test

19 plans where I already knew why they failed. 14 are my own projects. 5 are public failures: two rocket anomalies, two startup shutdowns, one app shutdown. I sealed the real cause of each before I ran anything.

For each plan I asked Claude for the weakest assumptions, three ways:

- **Plain:** one simple question.
- **Skill:** RedTeam, FirstPrinciples or Premortem. The most-installed ones I found for this job. A skill is a text file of instructions Claude loads for a task.
- **Long:** the plain question plus "write about 450 words with headings and bullets". No method. Just more words.

Two graders:

- **Truth check:** is the real cause #1 on the list? 3 points for #1, 2 for #2, 1 for #3. Max 57.
- **AI judge:** reads two answers, doesn't know the truth, picks the better one. I ask twice with the order swapped. If the pick changes, I throw it out.

![A real plan goes to a plain question, a skill and a long prompt. Every answer is graded by a truth check that knows the real cause and by an AI judge that doesn't.]({{ '/assets/fig-setup.svg' | relative_url }})

## The judge loved the skills

Each skill beat the plain answer 18 or 19 times out of 19. A stronger judge: 19 of 19 for all three. A judge told "do not reward length": still 17 or 18 of 19.

## The truth check didn't

| Prompt | Words written (all 19 plans) | Points (max 57) |
|---|---|---|
| Plain | 2,942 | **43** |
| RedTeam | 7,922 | 41 |
| FirstPrinciples | 8,415 | 37 |
| Long, no method | 10,718 | 36 |
| Premortem | 10,591 | 34 |

Plain won. RedTeam tied it. With only 19 plans, small gaps could be luck, and a small benefit from a skill can't be ruled out.

## Why: the judge likes long answers

The skills wrote three times more words. The judge picked the longer answer about 9 times out of 10 (91 of 102, 72 of 73, 69 of 70). Telling it to ignore length changed almost nothing.

![Total words written: plain 2,942, RedTeam 7,922, FirstPrinciples 8,415, Premortem 10,591, long prompt 10,718. The AI judge picked the longer answer 91 of 102, 72 of 73 and 69 of 70 times.]({{ '/assets/fig-length.svg' | relative_url }})

## The fair test: skill vs "just write more"

If the judge likes length, test the skill against a long answer with no method. Skill wins first:

- FirstPrinciples: 1 to 18.
- RedTeam: 6 to 7.
- Premortem: 5 to 9.

No skill beat "just write more". My own skill, bedrock, lost 0 to 19 in an earlier round.

![Skill wins against long-prompt wins out of 19 plans: FirstPrinciples 1 to 18, RedTeam 6 to 7, Premortem 5 to 9.]({{ '/assets/fig-control.svg' | relative_url }})

One exception. On the truth check, RedTeam beat the long answer 41 to 36. I didn't plan that comparison, so it's a hint, not a result. RedTeam may help a little. The judge couldn't see it.

## They found it, then buried it

After a reviewer pushed me, I checked whether the real cause shows up anywhere in the full answer. It does, for 15 to 17 of 19 plans, in every version. Plain included.

The skills didn't find more. They ranked it lower.

![Illustration: a short plain answer with the real cause at #1, next to a long skill answer with the real cause at #5, below the scored top 3.]({{ '/assets/fig-buried.svg' | relative_url }})

## Is it the word "skill"?

I checked on SkillsBench, a public set of tasks with automatic pass/fail checks. 120 matched pairs, with and without skills. The judge didn't favor the skill runs. It favored the longer runs: 63%, in a check I hadn't planned. The data is small, so a mild bias can't be ruled out.

## Fair to the skill authors

None of these skills was built to produce a top-3 list. I ran text-only versions without their extra files. So this tests how judges grade them, not whether they do their own job. The premortem skill itself says it does "not have strong evidence of improving final outcomes". My results fit that.

I'm not saying skills are useless. A long, structured answer may help a human reader. I didn't measure that.

## If you build or test skills

- Add a control that asks the plain prompt to write as much as the skill does.
- Check against real outcomes: past decisions, post-mortems, events after the model's training cutoff.
- Report word counts next to every judge score.
- Don't trust "ignore length" in the judge's prompt.

## Limits

- 19 plans, 14 of them mine.
- Everything is Claude: the answers, the judges, the truth-check scorer. No human check.
- Claude wrote the plan descriptions knowing the outcomes, then scrubbed the hints.
- One run per prompt per plan.
- The plain answers ran two days before the rest.
- The skills ran without their extra files.

## Data and code

Every rule, answer and judge decision is in the [repo](https://github.com/arjunpatil0/skill-evals), with the p-values and the [SkillsBench analysis](https://github.com/arjunpatil0/skill-evals/blob/main/study/skillsbench-judge/RESULTS.md). I wrote the rules down before running anything ([the plan](https://github.com/arjunpatil0/skill-evals/blob/main/study/bedrock-eval/round7/PREREG.md)). Rerun the scoring: `cd study/bedrock-eval/round7 && python -I score7.py`.

Judges favoring long answers is already known ([Length-Controlled AlpacaEval](https://arxiv.org/abs/2404.04475), [this EMNLP paper](https://aclanthology.org/2025.findings-emnlp.358)). What I added: thinking skills, real outcomes, and a long no-method control. A tool to test your own skill is next. Watch the repo.

## Cite this

```
@misc{patil2026judgelength,
  title  = {AI Judges Reward Length, Not Help: Testing "Thinking Skills" Against Known Outcomes},
  author = {Patil, Arjun},
  year   = {2026},
  url    = {https://arjunpatil0.github.io/skill-evals/}
}
```
