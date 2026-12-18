---
layout: default
title: "Study 2: Do Skills Still Win on 20 New Plans?"
description: "A follow-up on 20 new plans: AI judges still prefer three Claude Code skills 20 to 0 over a plain prompt, but the 'it's just length' story only half holds."
permalink: /study-2/
author: Arjun Patil
lang: en
image:
  path: /assets/fig-study2.png
  alt: "Three bar panels for 20 new plans. Judges picked each skill over the plain prompt 20 times out of 20. Against a long no-method prompt, RedTeam won 19, premortem 13 and FirstPrinciples 0. The real cause was named in the top three in 6 to 9 plans for every condition."
twitter:
  card: summary_large_image
seo:
  type: BlogPosting
date: 2026-12-15
---

# Study 2: Do Skills Still Win on 20 New Plans?

*By [Arjun Patil](https://github.com/arjunpatil0). Run 2026-12-14 to 2026-12-15. This follows the [first post]({{ '/' | relative_url }}).*

**TLDR:** On 20 new plans, the AI judge again picked every skill over the plain prompt, 20 to 0 each time. No skill found the real cause more often than the plain prompt. But my first headline, that skills win only because they are longer, did not repeat. Two of the three skills still beat a long no-method prompt.

## Why a second study

The first study had 19 plans, and 14 were my own projects. A reviewer also pointed out that AI judges liking long answers is already known. So I wrote the test rules down before running anything, and used 20 new plans from public post-mortems of failures dated after 2026-06-30. In each one the organisation named the real cause. I sealed that cause first.

I also checked for leaks. A blind reader saw only the plan and tried to guess the cause. It named the real cause in 14 of 20 plans, which was too many, so I rewrote those plans. On the second check it was 10 of 20. That is still high, and I report it as a limit.

## What I found

![Three panels. Judges picked each skill over plain 20 out of 20. Against the long no-method prompt: RedTeam 19, premortem 13, FirstPrinciples 0. Plans where the real cause was named in the top three: 6 to 9 for every condition.]({{ '/assets/fig-study2.png' | relative_url }}){: width="720" style="height:auto"}

- **Preference:** each skill beat the plain prompt 20 to 0.
- **Outcome:** the real cause was in the top three in 8 plans for plain, 8 for RedTeam, 9 for FirstPrinciples and 6 for premortem. With 20 plans I cannot tell these apart.
- **Length:** the judge still picked the longer answer 74% of the time (83 of 112 consistent picks).
- **Against the long prompt:** this is where it changed. RedTeam beat it 19 to 0 and premortem 13 to 2. FirstPrinciples lost 0 to 18.

So length explains part of the judge's taste, not all of it, and it depends on the skill. In my own pre-registered rule, "skills win through length" needed at least two of three skills not to beat the long prompt. That held in study 1 and not in study 2.

## Two checks you might ask for

**"You only tested the SKILL.md file."** Fair, each skill ships other files. I reran all three with those files added (for RedTeam only the inline pass, not its cross-vendor mode). Same result: 20 to 0 over plain, no better at finding the cause.

**"It is all Claude."** I had a Gemini model judge the study 1 pairs. It also preferred every skill over plain, 19 to 0, and picked the longer answer 95% of the time. I also had Gemini score the outcomes. It agreed with the Claude scorer only moderately (kappa 0.33), and it ranked FirstPrinciples and RedTeam below plain. So who scores the outcome matters, and no skill beats plain under either scorer.

## What I still cannot say

- 20 plans is small, and most are software incidents.
- Everything except one Gemini judge and one Gemini scorer is Claude.
- No human has rated anything yet.
- I tested one task, naming the weakest assumptions, not what these skills were built for.

Full details, tables and the pre-registration are in the [paper (PDF, 11 pages)]({{ '/paper.pdf' | relative_url }}).
