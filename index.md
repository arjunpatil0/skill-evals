---
layout: default
title: "Agent Skills: AI Judges Reward Length"
description: "AI judges preferred three Claude Code skills over a plain prompt in every clear pick across 39 plans in two studies, yet a plain prompt ranked the real cause as well as any skill. Full data inside."
author: Arjun Patil
lang: en
image:
  path: /assets/headline.png
  alt: "The question 'Can an AI judge tell true from long?' above a balance scale in a hall of Greek columns. The scale tips toward a tall stack of pages while a short plain answer with its key line in orange sits high, lit by a glow."
twitter:
  card: summary_large_image
seo:
  type: BlogPosting
date: 2026-12-13
last_modified_at: 2026-12-14
---

# Agent Skills: AI Judges Reward Length

*By [Arjun Patil](https://github.com/arjunpatil0), a solo builder who writes and tests Claude Code skills. Tested 2026-12-11 to 2026-12-13.*

**Read it your way:** this page is the short version. For the formal write-up, read the [article]({{ '/article/' | relative_url }}) or the [full paper (PDF, 11 pages)]({{ '/paper.pdf' | relative_url }}). A follow-up on 20 new plans is in [Study 2]({{ '/study-2/' | relative_url }}).

<details markdown="1"><summary>Abstract (from the paper)</summary>

A thinking skill is a text file of instructions that tells a coding assistant how to reason. Such skills produce advice, so there is no automatic pass/fail test, and people ask a second AI model, a judge, which answer is better. We test whether that judge measures real help. We built 19 plans whose real cause of failure is known and sealed in advance, and compared a plain question, three popular skills, and a prompt that only asks for a long answer with no method. The judges preferred the skills over the plain question 17 to 19 times out of 19, yet no skill ranked the real cause higher than the plain question (plain 43 of 57 points, skills 34 to 41). The judges picked the longer answer in 89 to 99 percent of their consistent picks, even when told not to reward length, and no skill beat the long no-method prompt.

</details>

> "If the physician and the cook had to enter into a competition in which children were the judges, or men who had no more sense than children, as to which of them best understands the goodness or badness of food, the physician would be starved to death."
>
> — Plato, *Gorgias*, Socrates speaking (translated by Benjamin Jowett)

**TLDR:** I asked an AI judge to compare answers written with three popular Claude Code skills against answers from a plain prompt. The judge picked the skills almost every time. Then I checked the answers against what really happened, and the plain prompt did best. In Study 1 the judge was mostly picking the longer answer. [Study 2]({{ '/study-2/' | relative_url }}) repeated the test on 20 new plans. The judge again picked every skill over plain 20 to 0, and no skill beat plain on the real cause. But length explained only part of it: the longer answer won 74% of consistent picks, and against a long no-method prompt RedTeam won 19 to 0, premortem 13 to 2 and FirstPrinciples lost 0 to 18.

I write Claude Code skills. A skill is a text file of instructions that Claude reads before it starts a task. I've written two, and in blind tests neither beat a plain prompt. The usual way to test a skill is to show two answers to an AI and ask which is better. If that judge can't tell a good answer from a long one, a pass on that test tells you very little. I tested the judge instead.

![The AI judge picked the skill answer 17 to 19 times out of 19. On ranking the real problem first, the plain prompt scored 43 of 57 and the skills scored 34 to 41.]({{ '/assets/fig-hook.svg' | relative_url }}){: width="720" height="500" style="height:auto"}

## Setup

I collected 19 plans where I already knew why they failed. 14 are my own projects. 5 are public failures: two rocket anomalies, two startup shutdowns and one app shutdown. I wrote down the real cause of each one before running anything.

For each plan I asked Claude for the weakest assumptions, three ways:

- **Plain:** one simple question.
- **Skill:** RedTeam, FirstPrinciples or Premortem. These were the most-installed skills I could find for this job.
- **Long:** the plain question plus "write about 450 words with headings and bullets". There's no method in it, just more words.

Then two graders:

- **Truth check.** It knows the real cause and checks whether it's first on the list. 3 points for first, 2 for second, 1 for third, so 57 is the maximum.
- **AI judge.** It doesn't know the truth. It reads two answers and picks the better one. I asked every question twice with the order swapped, and threw out the picks that changed.

![A real plan goes to a plain question, a skill and a long prompt. Every answer is graded by a truth check that knows the real cause and by an AI judge that doesn't.]({{ '/assets/fig-setup.svg' | relative_url }}){: width="720" height="440" style="height:auto"}

## Judge results

Each skill beat the plain answer 18 or 19 times out of 19. A stronger judge picked all three skills 19 out of 19. A judge told "do not reward length" still picked them 17 or 18 times.

## Truth check results

| Prompt | Words written (all 19 plans) | Points (max 57) |
|---|---|---|
| Plain | 2,942 | **43** |
| RedTeam | 7,922 | 41 |
| FirstPrinciples | 8,415 | 37 |
| Long, no method | 10,718 | 36 |
| Premortem | 10,591 | 34 |

Plain came first and RedTeam tied it. With only 19 plans a few points could be luck, so I can't rule out that a skill helps a little.

## Length

The middle column shows it. The skills wrote about three times as many words as the plain prompt. The judge picked the longer answer 91 times out of 102 in one comparison, 72 out of 73 in another and 69 out of 70 in the third. Telling it to ignore length barely moved those numbers.

![Total words written: plain 2,942, RedTeam 7,922, FirstPrinciples 8,415, Premortem 10,591, long prompt 10,718. The AI judge picked the longer answer 91 of 102, 72 of 73 and 69 of 70 times.]({{ '/assets/fig-length.svg' | relative_url }}){: width="720" height="440" style="height:auto"}

## Skills against a long prompt

If the judge likes length, the fair opponent for a skill is a long answer with no method. So I ran that. Skill wins to long-prompt wins:

- FirstPrinciples: 1 to 18.
- RedTeam: 6 to 7.
- Premortem: 5 to 9.

No skill beat the long answer. My own skill, bedrock, lost 0 to 19 in an earlier round.

![Skill wins against long-prompt wins out of 19 plans: FirstPrinciples 1 to 18, RedTeam 6 to 7, Premortem 5 to 9.]({{ '/assets/fig-control.svg' | relative_url }}){: width="720" height="360" style="height:auto"}

One exception. On the truth check RedTeam beat the long answer 41 to 36. I hadn't planned that comparison, so it's a hint and not a result. RedTeam might help a little, and the judge couldn't see it.

## Where the real cause ranked

A reviewer pushed me on this, so I checked whether the real cause shows up anywhere in the full answer, ranked or not. It does, for 15 to 17 of the 19 plans, in every version, plain included.

So the skills didn't find more. They put the cause lower, below the top three, under a longer list of other worries.

![Illustration: a short plain answer with the real cause at #1, next to a long skill answer with the real cause at #5, below the scored top 3.]({{ '/assets/fig-buried.svg' | relative_url }}){: width="720" height="520" style="height:auto"}

## Objections

**Maybe the judge just likes the word "skill".** I checked on SkillsBench, a public set of tasks with automatic pass/fail checks. 120 matched pairs, with and without skills. The judge showed no sign of favoring the skill. It favored the longer run 63% of the time, in a check I hadn't planned. The sample is small, so a mild bias is still possible.

**You tested the skills unfairly.** Partly. None of these skills was built to produce a top-3 list, and I ran text-only versions without their extra files. So this tests how judges grade their output, not whether they do their own job. The premortem skill itself says it does "not have strong evidence of improving final outcomes". My results agree with that.

**A long answer might help a human reader.** It might. I didn't measure it, and I'm not saying skills are useless.

## Why

The judge's preference was supposed to stand in for "this skill helps". Once you optimize for it, writing more is the cheapest way to win. That's Goodhart's law: when a measure becomes a target, it stops measuring. Nobody has to cheat for this to happen. That last part is my inference, not a result: a skill that makes the model write more will score well whether or not it helps, and its author may never find out.

I tested three skills and one kind of judge. People install files like these every day and trust them because the answers feel thorough, which is also what the judge felt. How many are in use with nothing behind them but a judge's approval? I don't know.

## If you build or test skills

- Add a control that asks the plain prompt to write as much as the skill does.
- Check against real outcomes: past decisions, post-mortems, events after the model's training cutoff.
- Report word counts next to every judge score.
- Don't trust "ignore length" in the judge's prompt.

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
