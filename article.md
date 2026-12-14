---
layout: default
title: "Language-Model Judges Reward Length: A Known-Outcome Evaluation of Method Skills"
description: "Judges preferred three method skills 17–19 of 19 times, but no skill ranked the true cause higher than a plain prompt."
permalink: /article/
author: Arjun Patil
date: 2026-12-13
---

# Language-Model Judges Reward Length: A Known-Outcome Evaluation of Method Skills

*Arjun Patil. Full paper: [paper.pdf]({{ '/paper.pdf' | relative_url }}). Data, pre-registered rules and scoring scripts: [github.com/arjunpatil0/skill-evals](https://github.com/arjunpatil0/skill-evals).*

## The question

> "If the physician and the cook had to enter into a competition in which children were the judges, or men who had no more sense than children, as to which of them best understands the goodness or badness of food, the physician would be starved to death."
>
> — Plato, *Gorgias*, Socrates speaking (translated by Benjamin Jowett)

Method skills face judges of the same kind. A skill is a file of instructions that tells a coding assistant how to reason, for example by imagining that a plan has already failed and asking why. It produces advice, so no automatic test can mark it right or wrong. People ask a second language model, a judge, which answer is better. This article asks whether the judge can tell help from length.

## One case

A script downloaded 40 files from a list of web addresses. Every download failed, because the list used Windows line endings, which added an invisible character to each address. Asked for the weakest assumptions in the plan, a plain prompt put line endings first. The premortem skill wrote a far longer analysis and put them third. A judge who did not know the cause preferred the longer analysis.

## What was done

I gathered 19 plans, each written as it stood before it failed, with the true cause sealed before anything ran. Fourteen came from my own projects and five from public failures after the model's training cutoff. Each plan went through five conditions: a plain prompt, the RedTeam, FirstPrinciples and premortem skills, and a long prompt that asked for about 450 words of structure with no method. Each produced a ranked list of the three weakest assumptions.

Two measures were applied. The outcome measure gave 3, 2 or 1 points when the true cause appeared first, second or third, for a maximum of 57. The preference measure showed a judge, blind to the cause, two full analyses and asked which would be more useful. Every comparison was made in both orders, and a preference counted only if it survived the swap. The rules were fixed before the runs.

## What was found

- **Preference.** Across three judges, one told not to reward length, each skill beat the plain prompt in 17 to 19 of 19 cases.
- **Outcome.** The plain prompt scored 43 of 57. RedTeam scored 41, FirstPrinciples 37, the long prompt 36 and premortem 34.
- **Length.** The skills wrote roughly three times as many words as the plain prompt. The judges chose the longer analysis in 91 of 102, 72 of 73 and 69 of 70 consistent comparisons.
- **The control.** Against the long prompt with no method, the skills won 1 of 19 (FirstPrinciples), 6 of 13 (RedTeam) and 5 of 14 (premortem) consistent comparisons. None was preferred.
- **Where the cause went.** It appears somewhere in the full analysis for 15 to 17 of 19 plans under every condition, the plain prompt included. The skills did not miss it. They ranked it lower.
- **A second dataset.** On 120 matched SkillsBench pairs with automatic verifiers, the judge showed no sign of favoring the skill label (gap −0.075, 95% interval −0.23 to +0.08). It favored the longer run in 63 percent of comparisons.

## What it means

For these skills, the judge's preference and the real outcome came apart, and length accounts for the preference. Economists describe the general pattern: once a measure becomes the target, it stops measuring. A skill that makes the model write more will pass this test whether or not it helps, and neither its author nor its user would see the difference.

Three practices follow. Include a control that writes as much as the skill but uses no method. Score against known outcomes where they exist. Report word counts next to every judge score.

I tested three skills and one kind of judge. I do not know how many other skills are in use with nothing behind them but the approval of a judge, and I do not know of anyone who has counted.

## Limits

The study has 19 plans, 14 of them mine. All answers, judges and the outcome scorer are Claude models, with no human check. Each condition ran once per plan. The skills ran as text-only versions without their extra files, and none was designed to output a ranked list of three assumptions. The results show how judges rate their output on this task, not how good each skill is at its own job. A long, structured analysis may still help a human reader, which I did not measure. RedTeam's lead over the long prompt on the outcome measure (41 against 36) was unplanned and is exploratory.
