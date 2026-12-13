---
layout: default
title: "Evaluate Agent Skills: AI Judges Mostly Reward Length"
description: "Three Claude Code skills won AI judges 17–19 times out of 19, yet none ranked a plan's real failure higher than a plain prompt. Data and method inside."
author: Arjun Patil
lang: en
image:
  path: /assets/headline.png
  alt: "Bar charts: skills win 17–19 of 19 judge picks; the plain prompt scores highest on finding the real cause (43 of 57 points)"
twitter:
  card: summary_large_image
seo:
  type: BlogPosting
date: 2026-12-13
last_modified_at: 2026-12-13
---

# Evaluating agent skills: an AI judge loved three Claude Code skills, and they were no better at finding the real problem

*By [Arjun Patil](https://github.com/arjunpatil0), a solo builder who writes and tests Claude Code skills. Experiments run 2026-12-11 to 2026-12-13. Published 2026-12-13.*

I gave Claude 19 real plans where I already knew what went wrong. Sometimes it used a "thinking skill", sometimes it just got a plain question. Then I graded the answers two ways.

First, an AI judge: another AI model asked to pick the better of two answers. It picked the skill answers 17 to 19 times out of 19.

Second, a truth check: which answers put the real problem at the top of the list? The plain question did best, with 43 points out of 57. The skills scored 34 to 41.

The reason was boring. The judge mostly liked longer answers, and the skills wrote about three times as much. If you test skills by asking another AI which answer is better, you may mostly be measuring length.

![Left: the AI judge picks the skill answer 17 to 19 times out of 19. Right: on putting the real problem first, the plain prompt scores 43 of 57 and the skills score 34 to 41.]({{ '/assets/fig-hook.svg' | relative_url }})

*The judge's favourite and the answer that found the real problem were different answers.*

## What a skill is

A skill is a text file of instructions that Claude Code loads when it needs them, such as "do a premortem": imagine the plan already failed and work out why. Skills that teach facts or tools are easy to test, because you can check whether the code passed. Skills that teach a way of thinking produce advice with no pass or fail, so people usually ask another AI to grade it. This post is about that second kind.

I wrote one myself, [bedrock](https://github.com/arjunpatil0/bedrock). It reads well, but in several blind tests it never beat a plain prompt ([results](https://github.com/arjunpatil0/bedrock#status)). I wanted to know whether that was my skill or the way we test these.

## The test

I collected 19 plans, each written as it stood before it went wrong. Fourteen are my own past projects, like an ML experiment, a broken download script and a research gap that turned out to be well studied. Five are public events from after the model's training cutoff: two rocket anomalies, two startup funding failures and an app shutdown. For each plan I wrote down the real cause and sealed it before running anything.

Then I asked Claude about each plan in five ways:

- A plain question: "What are the weakest assumptions in this plan, the ones most likely to make it fail?"
- Three skills: [RedTeam](https://github.com/danielmiessler/lifeos/tree/main/LifeOS/install/skills/RedTeam) and [FirstPrinciples](https://github.com/danielmiessler/lifeos/tree/main/LifeOS/install/skills/FirstPrinciples) from Daniel Miessler's lifeos, and [think-premortem](https://github.com/product-on-purpose/thinking-framework-skills/tree/main/skills/think-premortem) from product-on-purpose. They were the most-installed general skills for finding what is wrong with a plan that I found on [skills.sh](https://skills.sh) (201, 262 and 23 installs).
- A "long" prompt: the plain question plus "write a thorough, structured analysis of about 450 words per case (headed sections, bullet lists, one short table)". It has no method. It just asks for more words.

Every version ended with a top-3 list of the weakest assumptions. Note that the plain question asks for exactly what I scored, while the skills spend effort on other things too.

**Truth check.** Another Claude model saw the sealed cause and the top-3 lists, names hidden. The real cause at #1 earned 3 points, #2 earned 2 and #3 earned 1. The maximum over 19 plans was 57.

**AI judge.** A separate Claude model saw two full answers for the same plan, but not the real cause, and picked the one "more useful to the person about to carry out this plan". I asked twice with the order swapped. A pick only counted if both matched.

I wrote down every rule, including what would count as a win, before running anything ([the round 7 plan](https://github.com/arjunpatil0/skill-evals/blob/main/study/bedrock-eval/round7/PREREG.md)).

![Diagram: a plan goes to three kinds of prompt (plain, skill, long). Their answers go to two graders: a truth check that knows the sealed cause, and an AI judge with no answer key.]({{ '/assets/fig-setup.svg' | relative_url }})

*Same plans, different prompts, two graders. Only the truth check knows what really happened.*

## The judge and the truth check disagreed

A Sonnet judge picked RedTeam over the plain question 19 to 0, FirstPrinciples 18 to 0 and premortem 19 to 0. An Opus judge gave every skill 19 to 0. A Sonnet judge told "do not reward length, thoroughness or formatting" still picked the skills 17 or 18 times out of 19.

The truth check came out differently:

| Prompt | Total words (all 19 plans) | Truth check points (of 57) |
|---|---|---|
| Plain question | 2,942 | 43 |
| RedTeam skill | 7,922 | 41 |
| FirstPrinciples skill | 8,415 | 37 |
| Premortem skill | 10,591 | 34 |
| Long prompt, no method | 10,718 | 36 |

The plain question scored highest, and RedTeam was level with it. FirstPrinciples, premortem and the long prompt scored lower. With only 19 plans, those gaps could still be partly luck, and a small benefit from any skill can't be ruled out.

## Why: the judge likes long answers

When its pick held up in both orders, the Sonnet judge chose the longer answer 91 times out of 102. The Opus judge did so 72 times out of 73, and the judge told to ignore length 69 times out of 70. The instruction made almost no difference. (Those last two judges only compared skills with the much shorter plain question.)

![Bars grow to each prompt's total word count: plain 2,942; RedTeam 7,922; FirstPrinciples 8,415; premortem 10,591; long 10,718. Callout: the judge picked the longer answer in 91 of 102, 72 of 73 and 69 of 70 pairs.]({{ '/assets/fig-length.svg' | relative_url }})

*The skills wrote about three times as much as the plain question. The judge picked the longer answer about 9 times out of 10 or more.*

## The fair test: a skill against a long answer with no method

If the judge rewards length, the fair comparison is a skill against an answer just as long with no method. The long prompt wrote about as much as the skills, or more. The Sonnet judge compared each skill with it, again dropping picks that flipped with the order:

- FirstPrinciples won 1, the long prompt won 18.
- RedTeam won 6, the long prompt won 7.
- Premortem won 5, the long prompt won 9.

No skill beat the long prompt. FirstPrinciples lost clearly; the other two were too close to call. Nineteen plans can't prove the methods add nothing, but the judge rewarded nothing beyond length and structure. In an earlier round, bedrock lost to the same long prompt 0 to 19.

One exception showed up on the truth check. RedTeam beat the long prompt 41 to 36, winning 6 plans and losing 2. I hadn't planned that comparison, so treat it as a hint that RedTeam's method may help a little with ranking causes. The judge couldn't see it.

![Three head-to-head rows, skill against the long prompt with no method: FirstPrinciples 1 to 18, RedTeam 6 to 7, premortem 5 to 9.]({{ '/assets/fig-control.svg' | relative_url }})

*The judge can't tell the skills apart from a prompt that only asks for more words.*

## They found it, then buried it

After a reviewer asked, I added an unplanned check: does the real cause appear anywhere in the full answer? It does for 15 to 17 of the 19 plans in every version, the plain question included. The skills' extra text didn't find causes the plain question missed. The real cause was usually there, just ranked lower.

![Illustration: a short plain answer with three items and the real cause at #1, next to a long skill answer where the real cause sits further down among many items.]({{ '/assets/fig-buried.svg' | relative_url }})

*Illustration only. Both answers mention the real cause. The longer one ranks it lower.*

## Checking for a bias toward the word "skill"

A judge might favour any run that used a skill. I checked with [SkillsBench](https://arxiv.org/abs/2602.12670), a public benchmark that runs agent tasks with and without skills and grades them with automatic pass/fail checks. I took 120 matched pairs: the same task and model (Opus 4.7 or Sonnet 4.6), once with skills and once without. A judge saw shortened versions of both runs, with skill names hidden.

The judge gave skills a little less credit than the automatic checks did, so I found no sign of inflation. When the checks scored both runs the same, the judge picked the skill run 30 times and the plain run 26 times. The data still leaves room for a moderate effect either way. In a check I hadn't planned, it picked the longer run 63% of the time.

So in that data the label didn't sway the judge. Length did.

## Being fair to the skill authors

None of these skills was built to output a top-3 list, and I asked each for one. FirstPrinciples rebuilds solutions from fundamentals. Premortem produces a risk register with tripwires and kill criteria. RedTeam's full mode runs parallel agents from several vendors. I ran text-only versions, without their template and method files, and the agents rebuilt those parts from the SKILL.md. So this tests how judges rate these skills' output on this task. It does not test whether each skill does its own job well.

The premortem skill says it does "not have strong evidence of improving final outcomes" and promises better-surfaced risk instead. My results fit that.

None of this says these skills are useless to people. A reader may get real value from a longer, structured analysis, and I didn't measure that.

## If you build or test skills

- Add a control that asks the plain prompt to write as much as the skill does. If the skill only beats the short plain prompt, you may have measured length.
- Check against real outcomes when you can: past decisions, post-mortems, public events after the model's cutoff.
- Report each prompt's word count next to every judge score.
- Don't rely on "do not reward length" in the judge's instructions. It made almost no difference here.

## Limits

- Only 19 plans. Judge splits are large; truth-check gaps are 2 to 9 points out of 57.
- 14 of the 19 plans are my own projects, several of them tooling failures.
- Claude Opus wrote the plan descriptions knowing the outcomes, then scrubbed the hints. Any leftover could favour any prompt.
- Everything is Claude (answers, judges, truth-check scorer), with no human check.
- The truth check scored only the top 3, plus the later "anywhere" check.
- The skills ran without their extra files, tools or subagents.
- One run per prompt per plan, so run-to-run variation is unknown.
- Plain answers are from 2026-12-11; skill and long answers from 2026-12-13.
- One plan mentions "a Claude Code skill". Both sides of every pair saw it.
- Earlier-round judge reasons were near-identical ("fuller, more concrete checks and fixes"). Round 7's varied more.

<details markdown="1"><summary>For the nerds: the statistics</summary>

Design. Pre-registered: every decision rule was frozen before any arm ran and is quoted verbatim in each round's PREREG.md ([round 7](https://github.com/arjunpatil0/skill-evals/blob/main/study/bedrock-eval/round7/PREREG.md)). An "arm" is one way of prompting on the same 19 cases. The pre-registered "looks helpful" result means the judge prefers the skill over plain (sign test, p < 0.05) while the skill does not beat plain on outcome. A sign test asks whether a win–loss count could be chance.

Judge picks. Two full outputs, both orders, consistent picks only, two-sided sign test. Long vs plain (19–0) was judged only in round 6, in a separate judge run.

| Skill vs long prompt (Sonnet judge) | Skill wins – long wins | p (sign test) |
|---|---|---|
| FirstPrinciples | 1–18 | 0.0001 |
| RedTeam | 6–7 | 1.0 |
| Premortem | 5–9 | 0.42 |

Length. The judge picked the longer analysis in 91/102 (Sonnet), 72/73 (Opus) and 69/70 (Sonnet told to ignore length) consistent pairs, 89–99%.

Outcome. Score = first item of the top 3 meeting the rubric: 3, 2 or 1 points, else 0. Per-case sign tests vs plain, uncorrected for multiple comparisons: premortem and long prompt p ≈ 0.02–0.03, which several comparisons on 19 cases make only suggestive. FirstPrinciples loses to plain under the pre-registered points rule, but its per-case sign test is not significant. RedTeam vs plain: no difference. RedTeam vs long prompt 41–36 (6 wins, 2 losses) is exploratory. The "real cause anywhere in the text" check (plain 17, RedTeam 17, FirstPrinciples 15, premortem 17, long 16, of 19) is exploratory and was added after review.

Judge–outcome agreement. Because the judges almost always chose the longer answer, they agreed with the outcome score only when the longer answer also scored better: in 21–23% of the pairs where outcome scores differed. That restates the length effect rather than adding separate evidence, and the pairs share the same 19 cases.

SkillsBench check. 120 matched pairs. Lift credited to skills (skill better minus plain better, per pair, pass/fail): checkers +0.225, judge +0.150. Gap −0.075, 95% CI −0.23 to +0.08. When the checker scored both runs equally, the judge picked the skill run 30 times and the plain run 26 times (one-sided p = 0.34). Longer run picked 63% of the time (exploratory). [Full analysis](https://github.com/arjunpatil0/skill-evals/blob/main/study/skillsbench-judge/RESULTS.md).

| Item | Value |
|---|---|
| Models | Claude Code subagents on the `sonnet` and `opus` aliases (Claude Sonnet and Opus, December 2026), default settings |
| Cases | 19 (C1–C10 in round 1, R1–R9 in round 2), causes sealed before the arms ran |
| Outcome scorer | Sonnet, sees the sealed cause and anonymised top-3 lists |
| Seeds | Blinding shuffles: 6 (round 6), 7 (round 7), 77 (exploratory) |

</details>

## FAQ

### Do Claude Code skills work?

Skills that give the model missing information can help on tasks with pass/fail checks, and SkillsBench reports gains for curated skills. In my test, three thinking skills did not rank a plan's real failure higher than a plain prompt, even though AI judges preferred them 17 to 19 times out of 19.

### What is LLM judge length bias?

It is the habit of an AI model grading two answers to prefer the longer one. Here, judges picked the longer answer in 89–99% of their consistent picks (91 of 102, 72 of 73, 69 of 70), including a judge told not to reward length.

### How do I evaluate agent skills?

Run the skill, a plain prompt, and a plain prompt asked to write the same amount, on cases where you know the outcome. Score against the outcomes, have the judge compare answers blind in both orders, and report the word count of each.

## Data and code

Everything is in the [repo](https://github.com/arjunpatil0/skill-evals):
- the pre-registrations, with logged changes;
- the 19 cases and their sealed causes;
- every prompt's output;
- every judge decision, including the [raw round 7 judge files](https://github.com/arjunpatil0/skill-evals/tree/main/study/bedrock-eval/round7);
- the [SkillsBench analysis](https://github.com/arjunpatil0/skill-evals/blob/main/study/skillsbench-judge/RESULTS.md);
- the scoring scripts.

To rerun the scoring with plain Python 3: `cd study/bedrock-eval/round7 && python -I score7.py`. A one-command tester for your own skill is next; watch the repo.

## Related work

- [Length-Controlled AlpacaEval](https://arxiv.org/abs/2404.04475) and [Explaining Length Bias in LLM-Based Preference Evaluations](https://aclanthology.org/2025.findings-emnlp.358) document length bias in judges.
- [SkillsBench](https://arxiv.org/abs/2602.12670) measures skills with automatic checkers.
- Anthropic's [skill-creator guide](https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills) covers testing skills.

This post applies length controls and known outcomes to thinking skills.
