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
last_modified_at: 2026-12-14
---

# The judge loved the skills. The truth did not.

*By [Arjun Patil](https://github.com/arjunpatil0), a solo builder who writes and tests Claude Code skills. Tested 2026-12-11 to 2026-12-13.*

**Read it your way:** this page is the short version. For the formal write-up, read the [article]({{ '/article/' | relative_url }}) or the [full paper (PDF, 4 pages)]({{ '/paper.pdf' | relative_url }}).

<details markdown="1"><summary>Abstract (from the paper)</summary>

A thinking skill is a text file of instructions that tells a coding assistant how to reason. Such skills produce advice, so there is no automatic pass/fail test, and people ask a second AI model, a judge, which answer is better. We test whether that judge measures real help. We built 19 plans whose real cause of failure is known and sealed in advance, and compared a plain question, three popular skills, and a prompt that only asks for a long answer with no method. The judges preferred the skills over the plain question 17 to 19 times out of 19, yet no skill ranked the real cause higher than the plain question (plain 43 of 57 points, skills 34 to 41). The judges picked the longer answer in 89 to 99 percent of their consistent picks, even when told not to reward length, and no skill beat the long no-method prompt.

</details>

In Plato's *Gorgias*, Socrates imagines a trial. A doctor and a pastry cook are accused before a jury of children. The doctor offers bitter medicine and the truth. The cook offers sweets. The doctor, Socrates says, would die of hunger.

I thought about that passage for three days, because I had just watched a machine take the jury's seat.

## Two skills of mine, and a suspicion

I build Claude Code skills. A skill is a text file of instructions that Claude reads before it starts a task. I have written two. In blind tests, neither beat a plain prompt.

That should have settled it. Instead it left a question. Everyone who tests a skill does it the same way: they ask an AI which of two answers is better. If that judge cannot tell help from volume, then every skill that ever passed that test has proved nothing.

So I stopped testing skills. I tested the judge.

![The AI judge picked the skill answer 17 to 19 times out of 19. On ranking the real problem first, the plain prompt scored 43 of 57 and the skills scored 34 to 41.]({{ '/assets/fig-hook.svg' | relative_url }})

## The trial

I collected 19 plans where I already knew why they failed. Fourteen are my own projects. Five are public failures: two rocket anomalies, two startup shutdowns and one app shutdown. I sealed the real cause of each before I ran anything.

For every plan I asked Claude for its weakest assumptions, in three ways.

- **Plain:** one simple question.
- **Skill:** RedTeam, FirstPrinciples or Premortem, the most-installed ones I found for this job.
- **Long:** the plain question plus "write about 450 words with headings and bullets." No method. Only more words.

Two graders looked at the answers. The first knew the truth. It checked whether the real cause was first on the list: 3 points for first place, 2 for second, 1 for third, 57 at most. The second was an AI judge that did not know the truth. It read two answers and picked the better one. I asked every question twice with the order swapped, and threw out any pick that changed.

![A real plan goes to a plain question, a skill and a long prompt. Every answer is graded by a truth check that knows the real cause and by an AI judge that doesn't.]({{ '/assets/fig-setup.svg' | relative_url }})

## What the judge said

Each skill beat the plain answer 18 or 19 times out of 19. A stronger judge gave all three 19 of 19. A judge told "do not reward length" still gave them 17 or 18.

By the judge's account, the skills were close to perfect.

## What the truth said

| Prompt | Words written (all 19 plans) | Points (max 57) |
|---|---|---|
| Plain | 2,942 | **43** |
| RedTeam | 7,922 | 41 |
| FirstPrinciples | 8,415 | 37 |
| Long, no method | 10,718 | 36 |
| Premortem | 10,591 | 34 |

The plain question came first. RedTeam tied it. With only 19 plans, a few points could be luck, and a small benefit from a skill cannot be ruled out.

## The weight of words

Look at the middle column. The skills wrote about three times as many words as the plain prompt. The judge chose the longer answer 91 times out of 102 in one comparison, 72 out of 73 in another, and 69 out of 70 in the third. Telling it to ignore length changed almost nothing.

![Total words written: plain 2,942, RedTeam 7,922, FirstPrinciples 8,415, Premortem 10,591, long prompt 10,718. The AI judge picked the longer answer 91 of 102, 72 of 73 and 69 of 70 times.]({{ '/assets/fig-length.svg' | relative_url }})

## The control

If the judge rewards length, then the fair opponent for a skill is a long answer with no method in it. So I ran that match.

- FirstPrinciples won 1 to 18.
- RedTeam won 6 to 7.
- Premortem won 5 to 9.

No skill beat "just write more." My own skill, bedrock, lost 0 to 19 in an earlier round.

![Skill wins against long-prompt wins out of 19 plans: FirstPrinciples 1 to 18, RedTeam 6 to 7, Premortem 5 to 9.]({{ '/assets/fig-control.svg' | relative_url }})

There is one exception. On the truth check, RedTeam beat the long answer 41 to 36. I had not planned that comparison, so it is a hint and not a result. RedTeam may help a little. The judge could not see it.

## Found, then buried

A reviewer pushed me on this, so I went back and asked a different question. Does the real cause appear anywhere in the full answer, ranked or not? It does, for 15 to 17 of the 19 plans, in every version. The plain one included.

The skills did not find more. They ranked the cause lower, somewhere past the top three, under a longer list of other worries.

![Illustration: a short plain answer with the real cause at #1, next to a long skill answer with the real cause at #5, below the scored top 3.]({{ '/assets/fig-buried.svg' | relative_url }})

## Three objections

**"Maybe the judge likes the word skill."** I checked on SkillsBench, a public set of tasks with automatic pass/fail checks, using 120 matched pairs with and without skills. The judge showed no sign of favoring the skill. It favored the longer run, 63 percent of the time, in a check I had not planned. The sample is small, so a mild bias cannot be ruled out.

**"You tested the skills unfairly."** Partly, yes. None of these skills was built to produce a top-3 list, and I ran text-only versions without their extra files. So this tests how judges grade their output, not whether they do their own job. The premortem skill itself says it does "not have strong evidence of improving final outcomes." My results agree with it.

**"A long answer may help a human reader."** It may. I did not measure that, and I am not claiming skills are useless.

## A measure that became a target

Economists have a name for what happened here. When a measure becomes a target, it stops measuring. The judge's preference was meant to stand in for "this skill helps." Once it became the thing people check, length turned out to be the cheapest way to win it.

Nobody has to cheat for this to happen. That part is my inference, not a result: a skill that makes the model write more will score well whether or not it helps, and the one who wrote it may never learn why.

## How many are out there

I tested three skills and one judge. People install files like these every day. They trust them because the answers feel thorough, which is the same thing the judge felt.

How many are in use right now with nothing behind them except a judge's approval, or the sensation of reading a long answer? I do not know. I tested three.

If you build or test skills, four things would have caught this.

- Add a control that asks the plain prompt to write as much as the skill does.
- Check against real outcomes: past decisions, post-mortems, events after the model's training cutoff.
- Report word counts next to every judge score.
- Do not trust "ignore length" in the judge's prompt.

And if you use skills, ask what you believe about the ones you use, and what that belief rests on.

## Limits

- 19 plans, 14 of them mine.
- Everything is Claude: the answers, the judges and the truth-check scorer. No human check.
- Claude wrote the plan descriptions knowing the outcomes, then scrubbed the hints.
- One run per prompt per plan.
- The plain answers ran two days before the rest.
- The skills ran without their extra files.

## Data and code

Every rule, answer and judge decision is in the [repo](https://github.com/arjunpatil0/skill-evals), with the p-values and the [SkillsBench analysis](https://github.com/arjunpatil0/skill-evals/blob/main/study/skillsbench-judge/RESULTS.md). I wrote the rules down before running anything ([the plan](https://github.com/arjunpatil0/skill-evals/blob/main/study/bedrock-eval/round7/PREREG.md)). To rerun the scoring: `cd study/bedrock-eval/round7 && python -I score7.py`.

Judges favoring long answers is already known ([Length-Controlled AlpacaEval](https://arxiv.org/abs/2404.04475), [this EMNLP paper](https://aclanthology.org/2025.findings-emnlp.358)). What I added is thinking skills, real outcomes and a long no-method control. The [tester](https://github.com/arjunpatil0/skill-evals/tree/main/tester) runs the same check on a skill of your own.

## Cite this

```
@misc{patil2026judgelength,
  title  = {AI Judges Reward Length, Not Help: Testing "Thinking Skills" Against Known Outcomes},
  author = {Patil, Arjun},
  year   = {2026},
  url    = {https://arjunpatil0.github.io/skill-evals/}
}
```
