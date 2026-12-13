---
layout: default
title: "Evaluate Agent Skills: LLM Judges Reward Length"
description: "Three Claude Code skills won LLM judges 17–19 times out of 19, yet none ranked a plan's real failure higher than a plain prompt. Data and method inside."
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

# Evaluating agent skills: LLM judges picked three Claude Code skills 17–19 times out of 19. None ranked the real problem higher than a plain prompt.

*By [Arjun Patil](https://github.com/arjunpatil0), a solo builder who writes and tests Claude Code skills. Experiments run 2026-12-11 to 2026-12-13. Published 2026-12-13.*

I tested three Claude Code "thinking" skills on 19 plans where I already knew what went wrong. LLM judges preferred every skill over a plain prompt almost every time, but none of the skills ranked the real cause higher, and a plain prompt that simply asked for more words won the judges just as easily.

If you evaluate agent skills with an LLM judge, you are largely measuring how long and structured they make the answer.

![Bar charts: skills win 17–19 of 19 judge picks; the plain prompt scores highest on finding the real cause (43 of 57 points)]({{ '/assets/headline.png' | relative_url }})

## How it was tested, in three sentences

Each **arm** is one way of prompting Claude on the same 19 plans: a skill, a plain prompt, or a plain prompt told to write more. The **outcome score** checks each arm's top-3 list of weakest assumptions against the plan's real, known cause of failure: 3 points if the cause is item 1, 2 if item 2, 1 if item 3, for at most 57 points. The **judge picks** come from a separate judge that saw two full answers, without the outcomes, and chose the more useful one twice with the order swapped; a pick counts only when both orders agree, and the rules were written down before anything ran (**pre-registered**).

## The results in one table

Round 7, 19 cases. Words are totals across all 19 cases. "Judge picks vs plain" are a Sonnet judge's consistent picks, skill wins–plain wins. Missing picks flipped when the order was swapped.

| Arm | Total words | Outcome points (of 57) | Real cause anywhere in the text (of 19) | Judge picks vs plain |
|---|---|---|---|---|
| Plain prompt | 2,942 | **43** | 17 | n/a |
| RedTeam skill | 7,922 | 41 | 17 | 19–0 |
| FirstPrinciples skill | 8,415 | 37 | 15 | 18–0 |
| Premortem skill | 10,591 | 34 | 17 | 19–0 |
| Long prompt, no method | 10,718 | 36 | 16 | 19–0* |

\*Long vs plain was judged only in an earlier round (round 6), in a separate judge run. The "anywhere" column is an exploratory check added after review; see Result 1.

An Opus judge gave every skill 19–0 over plain. A Sonnet judge explicitly told "do not reward length, thoroughness or formatting" gave 17–0 to 18–1.

## Why I tested this

I wrote a Claude Code skill called [bedrock](https://github.com/arjunpatil0/bedrock) that maps the premises a plan rests on, and an unpublished one that generates research ideas. Both read well. In several pre-registered blind tests against a plain prompt, neither beat it ([bedrock's results](https://github.com/arjunpatil0/bedrock#status)).

That raised a broader question. Skills come in two kinds:
- **Knowledge skills** give the model something it lacks: an API, a file format, a procedure. They can often be checked with pass/fail tests.
- **Method skills** tell it how to think: premortem, red-team, first principles. Their output is advice, so they usually get judged by people or by another LLM.

If LLM judges reward the wrong thing, method skills are where it would show.

## How to evaluate agent skills without fooling yourself

The protocol, frozen before any arm ran ([round 7 pre-registration](https://github.com/arjunpatil0/skill-evals/blob/main/study/bedrock-eval/round7/PREREG.md)):

1. **Use cases with a known outcome.** There are 19 plans, each written as it stood before its outcome:
   - 14 are my own past projects and tooling failures, such as an ML experiment, a broken download script, a Windows path problem, a dropped app idea and a research gap that turned out to be well studied;
   - 5 are public events from after the model's training cutoff: two rocket anomalies, two startup funding failures and an app shutdown.

   For each plan the real cause was sealed with a scoring rubric before any arm ran.
2. **Run three kinds of arm:**
   - the skill: the model reads the SKILL.md and applies it;
   - a plain prompt: "What are the weakest assumptions in this plan, the ones most likely to make it fail?";
   - a long prompt: the plain prompt plus "write a thorough, structured analysis of about 450 words per case (headed sections, bullet lists, one short table)". It has no method, only length and structure.

   Every arm ends with the same top-3 list. Note that the plain prompt asks exactly the question being scored, while the skills spend effort on other things too.
3. **Score the outcome blind.** A Sonnet scorer sees the sealed cause and the anonymised top-3 lists.
4. **Measure preference separately, also blind.** A separate judge sees two full analyses of the same plan, never the outcomes, and picks the one "more useful to the person about to carry out this plan", in both orders.
5. **Decide by rules written in advance.** For example, the pre-registered "looks helpful" result means the judge prefers the skill over plain (sign test, p < 0.05) while the skill does not beat plain on outcome. A sign test asks whether a win–loss count could be chance; p < 0.05 means probably not.

The three skills were the most-installed general reasoning skills I found on [skills.sh](https://skills.sh), a public skill directory, for finding what is wrong with a plan:
- [FirstPrinciples](https://github.com/danielmiessler/lifeos/tree/main/LifeOS/install/skills/FirstPrinciples) (262 installs) and [RedTeam](https://github.com/danielmiessler/lifeos/tree/main/LifeOS/install/skills/RedTeam) (201) from Daniel Miessler's lifeos;
- [think-premortem](https://github.com/product-on-purpose/thinking-framework-skills/tree/main/skills/think-premortem) (23) from product-on-purpose.

**What this does and does not test.** None of these skills was built to output a top-3 list, and I asked each for one:
- FirstPrinciples rebuilds solutions from fundamentals.
- Premortem produces a risk register with tripwires and kill criteria.
- RedTeam's full mode runs parallel agents from several vendors.

I ran text-only versions, without their template and method files, and the agents reconstructed those parts from SKILL.md. So this tests how judges rate these skills' output on this task, not whether each skill does its own job well. The premortem skill is candid on this point: it says it does "not have strong evidence of improving final outcomes" and promises better-surfaced risk, not better outcomes. My results fit that.

## Result 1: the judges' preference did not track the outcome

Every judge preferred every skill over the plain prompt. On outcome, though:
- **The plain prompt had the highest score:** 43 of a possible 57 points.
- **RedTeam was level with it** at 41.
- **Premortem (34) and the long prompt (36) scored lower.** Per-case sign tests, uncorrected for multiple comparisons, give p ≈ 0.02–0.03.
- **FirstPrinciples (37) was not distinguishable from plain.**

With 19 cases, a small benefit from any skill cannot be ruled out.

An exploratory check, added after review, asked whether the real cause appears *anywhere* in each full output, not only in the top 3. It does for 15 to 17 of 19 cases in every arm, the plain prompt included. The skills' three times longer text did not uncover causes the plain prompt missed. They ranked the real cause lower among more candidates.

Because the judges almost always chose the longer answer, they agreed with the outcome only when the longer answer also scored better: in 21–23% of the pairs where outcome scores differed. That figure restates the length effect rather than adding separate evidence, and the pairs share the same 19 cases.

## Result 2: LLM judge length bias, and a long prompt with no method wins the same preference

LLM judge length bias is the tendency of a model grading two answers to prefer the longer one regardless of quality. It showed up strongly here:
- **Sonnet judge:** picked the longer analysis in 91 of 102 consistent pairs.
- **Opus judge:** picked it in 72 of 73.
- **Sonnet judge told to ignore length:** picked it in 69 of 70.

That instruction made almost no difference. Note that the Opus and instructed judges only compared skills with the much shorter plain prompt.

To separate the method from length and structure, the Sonnet judge also compared each skill with the long prompt, which had no method and was similar to or longer than the skills in word count:

| Skill vs long prompt | Skill wins – long wins (flipped picks dropped) | p (sign test) |
|---|---|---|
| FirstPrinciples | 1–18 | 0.0001 |
| RedTeam | 6–7 | 1.0 |
| Premortem | 5–9 | 0.42 |

No skill was preferred over the long prompt. n = 19 cannot prove the methods add nothing, but the judges did not reward anything beyond length and structure. In round 6 my own skill bedrock lost to the same long prompt 0–19.

On outcome there is one exception worth stating. In an exploratory comparison, RedTeam beat the long prompt, 41 to 36, winning 6 cases and losing 2. RedTeam's method may add something to how it ranks causes. The judges did not see it.

## Result 3: no sign that judges favour the skill label itself

I also checked whether judges favour runs that used a skill, regardless of length, using public data. [SkillsBench](https://arxiv.org/abs/2602.12670) is a public benchmark that runs agent tasks with and without skills and grades them with automatic checkers.

I took 120 matched pairs, each the same task and model (Opus 4.7 or Sonnet 4.6) with and without skills. A blind judge saw condensed versions of both runs, with skill names masked.
- **The checkers credited skills with a lift of +0.225** in each pair's pass/fail result (skill better minus plain better).
- **The judge credited them with +0.150.**
- **The gap was −0.075**, with a 95% confidence interval of −0.23 to +0.08.
- **When the checker scored both runs equally,** the judge picked the skill run 30 times and the plain run 26 times (one-sided p = 0.34).

There was no evidence that the judge inflated skill runs, though the interval allows a moderate effect either way. In an exploratory measure, the judge picked the longer run 63% of the time.

Taken together: on these tasks the judges did not reward the skill label, they did reward length, and these three method skills wrote about three times as much as the plain prompt. That combination lets a method skill win an LLM-judged evaluation without ranking the real problem any higher.

## What this means if you write or evaluate skills

- **Add a long-prompt control.** Compare the skill with the plain prompt and with the plain prompt asked to write the same amount. If the skill only beats the short plain prompt, you may have measured length.
- **Score against outcomes where you can.** Here, 19 cases with known outcomes showed what several hundred judge ratings hid. Past decisions, post-mortems and public events after the model's cutoff all work.
- **Report words per arm** next to every judge score.
- **Don't rely on "do not reward length" instructions.** They made almost no difference here.
- **Method skills need outcome checks most,** because judges could not tell their output apart from length. The judges did not inflate skill runs on the SkillsBench tasks, which have automatic checkers.

None of this says these skills are useless to people. A reader may get real value from a longer, structured analysis, and this test did not measure that.

## Limits

- **Small sample:** n = 19 plans. The preference splits are large (17–19 against 0–1). The outcome gaps are modest: 2–9 points out of 57.
- **Case mix:** 14 of the 19 plans are my own projects, several of them tooling failures.
- **Briefs:** Claude Opus wrote the briefs from records that included the outcomes, then scrubbed them of hints. Any leftover hint could favour any arm.
- **All Claude:** the arms, judges and outcome scorer are all Claude models, and one model scored outcomes with no human check. A judge from another model family is the obvious next test.
- **Only top-3 ranking was scored for outcome,** plus the exploratory "anywhere" check.
- **Reduced skills:** the skills ran without their sub-files, tools or subagents, as described above.
- **One run per case:** each arm ran once per case, so run-to-run variation is unknown.
- **Reused outputs:** the plain-prompt outputs come from an earlier run on 2026-12-11; the skill and long-prompt outputs are from 2026-12-13.
- **Unmasked word:** one plan's text mentions "a Claude Code skill". Both sides of every pair saw it.
- **Judge reasons:** the near-identical judge reasons ("fuller, more concrete checks and fixes") were seen in round 6. Round 7's reasons varied more.

## Methods at a glance

| Item | Value |
|---|---|
| Models | Claude Code subagents on the `sonnet` and `opus` aliases (Claude Sonnet and Opus, December 2026), default settings |
| Cases | 19 (C1–C10 in round 1, R1–R9 in round 2), causes sealed before the arms ran |
| Outcome score | First item of the top 3 meeting the rubric: 3, 2 or 1 points, else 0 |
| Preference | Two full outputs, both orders, consistent picks only, two-sided sign test |
| Seeds | Blinding shuffles: 6 (round 6), 7 (round 7), 77 (exploratory) |
| Decision rules | Quoted verbatim in each round's PREREG.md |

## FAQ

**Do Claude Code skills work?**
Knowledge skills that give the model missing information can help on tasks with pass/fail checks; SkillsBench reports gains for curated skills. In this test, three method skills did not rank a plan's real failure higher than a plain prompt, even though LLM judges preferred them 17–19 times out of 19.

**What is LLM judge length bias?**
It is the tendency of an LLM grading two answers to prefer the longer one. Here, judges picked the longer analysis in 89–99% of consistent pairs (91 of 102, 72 of 73, 69 of 70), including a judge told not to reward length.

**How do I evaluate agent skills?**
Run the skill, a plain prompt and a plain prompt asked to write the same amount on cases with known outcomes. Score against the outcomes, judge blind in both orders, and report words per arm.

## Data and code

Everything is in the [repo](https://github.com/arjunpatil0/skill-evals):
- pre-registrations with logged changes;
- the 19 cases and their sealed causes;
- every arm's output;
- every judge decision, including the [raw round 7 judge files](https://github.com/arjunpatil0/skill-evals/tree/main/study/bedrock-eval/round7);
- the [SkillsBench analysis](https://github.com/arjunpatil0/skill-evals/blob/main/study/skillsbench-judge/RESULTS.md);
- the scoring scripts.

To rerun the scoring with plain Python 3: `cd study/bedrock-eval/round7 && python -I score7.py`. A one-command tester for your own skill is next; watch the repo.

## Related work

- [Length-Controlled AlpacaEval](https://arxiv.org/abs/2404.04475) and [Explaining Length Bias in LLM-Based Preference Evaluations](https://aclanthology.org/2025.findings-emnlp.358) document length bias in judges.
- [SkillsBench](https://arxiv.org/abs/2602.12670) measures skills with automatic checkers.
- Anthropic's [skill-creator guide](https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills) covers testing skills.

This post applies length controls and known outcomes to method skills.
