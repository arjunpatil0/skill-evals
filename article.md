---
layout: default
title: "Language-Model Judges Reward Length: A Known-Outcome Evaluation of Method Skills"
description: "Formal summary: judges preferred three method skills 17–19 of 19 times, but no skill ranked the true cause higher than a plain prompt."
permalink: /article/
author: Arjun Patil
date: 2026-12-13
---

# Language-Model Judges Reward Length: A Known-Outcome Evaluation of Method Skills

*Arjun Patil. Full paper: [paper.pdf]({{ '/paper.pdf' | relative_url }}). Data, pre-registered rules and scoring scripts: [github.com/arjunpatil0/skill-evals](https://github.com/arjunpatil0/skill-evals).*

## Summary

Method skills are instruction files that direct a coding assistant to reason in a prescribed way, for example by conducting a premortem. Because their output is advice, no automatic pass/fail test exists, and they are commonly evaluated by a second language model acting as a judge. We tested whether judge preference tracks real benefit. Across 19 plans with known causes of failure, judges preferred three widely used skills over a plain prompt in 17 to 19 cases out of 19. No skill ranked the true cause of failure higher than the plain prompt did. The judges favoured the longer answer in 89 to 99 percent of their consistent picks, and no skill was preferred over a long prompt that specified no method.

## Illustrative case

A script downloads 40 files using a loop that reads web addresses from a text file. Every download failed because the file used Windows line endings, which appended an invisible character to each address. Given the plan and asked for its weakest assumptions, a plain prompt listed line endings first. The premortem skill produced a considerably longer analysis that listed them third. A judge without access to the true cause preferred the longer analysis.

## Method

We assembled 19 plans, each written as it stood before failure, with the true cause sealed before any condition was run: 14 from the author's own projects and 5 from public failures after the model's training cutoff. Each plan was analysed under five conditions: a plain prompt; the RedTeam, FirstPrinciples and premortem skills; and a long prompt requesting a structured analysis of approximately 450 words with no prescribed method. Every condition produced a ranked list of the three weakest assumptions.

Two measures were applied. The outcome measure awards 3, 2 or 1 points when the true cause appears first, second or third in the list (maximum 57). The preference measure presents a judge, blind to the true cause, with two full analyses and asks which would be more useful to the person carrying out the plan. Each comparison was made in both orders, and a preference was retained only if it was unchanged under reversal. Decision rules were fixed before the experiments were run.

## Results

- **Preference.** Judge preference favoured each skill over the plain prompt in 17 to 19 of 19 cases, across three judges, one of which was instructed not to reward length.
- **Outcome.** The plain prompt scored 43 of 57. RedTeam scored 41, FirstPrinciples 37, the long prompt 36 and the premortem skill 34.
- **Length.** The skills produced roughly three times as many words as the plain prompt. The judges selected the longer analysis in 91 of 102, 72 of 73 and 69 of 70 consistent comparisons.
- **Length control.** Against the long no-method prompt, the skills won 1 of 19 (FirstPrinciples), 6 of 13 (RedTeam) and 5 of 14 (premortem) consistent comparisons; none was preferred.
- **Localisation.** The true cause appears somewhere in the full analysis for 15 to 17 of 19 plans under every condition, including the plain prompt. The skills therefore do not omit the cause; they rank it lower.
- **Benchmark check.** On 120 matched SkillsBench pairs with automatic verifiers, we found no evidence that the judge favours the skill label (gap −0.075, 95% interval −0.23 to +0.08), though it favoured the longer run in 63 percent of comparisons.

## Discussion

Judge preference and real outcome diverge for these skills, and length accounts for the judges' preference. We therefore recommend that evaluations of method skills include a length-matched control without method, score against known outcomes where these exist, and report word counts alongside every judge score.

## Limitations

The study comprises 19 plans, 14 of them the author's own. All answers, judges and the outcome scorer are Claude models, with no human verification. Each condition was run once per plan. The skills were executed as text-only versions without their auxiliary files, and none was designed to output a ranked list of three assumptions; the results therefore characterise how judges rate their output on this task, not the merit of each skill for its intended purpose. A long, structured analysis may still benefit a human reader, which was not measured. The RedTeam advantage over the long prompt on the outcome measure (41 versus 36) was unplanned and should be regarded as exploratory.
