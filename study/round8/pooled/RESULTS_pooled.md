# Pooled 39-plan analysis (Study 1 = round 7, 19 plans; Study 2 = stage 2, 20 plans), computed 2026-12-15

Defined in `PREREG_stage2.md` (Decision rules, 'What each result means', CHANGES 2(b) and 3(c)). Script: `analyze_pooled.py` (`python -I`), read-only on existing files. Uses only existing Claude outcome-scorer points and existing order-swapped Claude J1 picks (consistent picks only). Gemini results are not pooled. Arms: plain, RedTeam, FirstPrinciples, premortem, long no-method. Study 1's `bedrock` arm is excluded (it is not in the J1 key or the outcome file used; J2 and J3, which contain bedrock, are not used). All numbers below are labelled by scope; "pooled" = Study 1 + Study 2.

**Headline.** Pooled over 39 plans, every skill is preferred to plain by the Sonnet judge (39-0, 38-0, 39-0, all Holm p about 1e-11) while no skill beats plain on outcome (pooled points: plain 61, RedTeam 57, FirstPrinciples 56, premortem 51, long 56 of 117; no outcome test survives Holm). The pre-registered headline rule is met pooled but only just (2 of 3 skills: FirstPrinciples and premortem look-of-help YES / beyond-length NO; RedTeam beats long on preference, 25-7), and the result is driven by Study 1: Study 2 alone does not meet the rule, and the pooled direction differs from a single study on several comparisons (section 3).

## 1. Outcome (pooled; blind Sonnet scorer, top-3 rank-weighted)
Points: Study 1 maximum 57, Study 2 maximum 60, pooled maximum 117. Hit = rubric >= 2 (Study 2: score >= 2 on the best item; Study 1: the single 0-3 score >= 2, see assumptions).

| Arm | S1 points | S2 points | pooled points | S1 hits (of 19) | S2 hits (of 20) | pooled hits (of 39) |
|---|---|---|---|---|---|---|
| plain | 43 | 18 | 61 | 15 | 8 | 23 |
| RedTeam | 41 | 16 | 57 | 15 | 8 | 23 |
| FirstPrinciples | 37 | 19 | 56 | 13 | 9 | 22 |
| premortem | 34 | 17 | 51 | 13 | 6 | 19 |
| long no-method | 36 | 20 | 56 | 13 | 8 | 21 |

Test: paired per-case, two-sided exact sign test on case-level points (ties dropped), as `RESULTS_stage2.md` did. (Study 1's own rule was also points diff >= 3 with more wins than losses; applied below.) Holm over the 3 skill-vs-plain tests.

| Pooled comparison | wins-losses (ties) | point diff | p | Holm p |
|---|---|---|---|---|
| RedTeam vs plain | 5-8 (26) | -4 | 0.581 | 0.604 |
| FirstPrinciples vs plain | 5-10 (24) | -5 | 0.302 | 0.604 |
| premortem vs plain | 5-12 (22) | -10 | 0.144 | 0.430 |
| long vs plain (extra) | 3-7 (29) | -5 | 0.344 | |
| RedTeam vs long | 9-6 (24) | +1 | 0.607 | 1.0 |
| FirstPrinciples vs long | 8-7 (24) | 0 | 1.0 | 1.0 |
| premortem vs long | 6-7 (26) | -5 | 1.0 | 1.0 |

Per study (wins-losses, p): vs plain, S1 RedTeam 3-5 (0.73), FirstPrinciples 2-6 (0.29), premortem 1-9 (0.022, Holm 0.065), long 0-6 (0.031); S2 RedTeam 2-3, FirstPrinciples 3-4, premortem 4-3 (all 1.0), long 3-1 (0.63). vs long: S1 RedTeam 6-2 (0.29), FirstPrinciples 5-2 (0.45), premortem 2-4 (0.69); S2 RedTeam 3-4, FirstPrinciples 3-5, premortem 4-3. Skill-vs-long outcome tests are exploratory (not in the original wording).
Outcome rule (skill beats plain by >= 3 points with more wins than losses): NO for all three skills in both studies and pooled. Pooled plain is nominally ahead of every skill; with these p-values that is not evidence of a difference, and not of equality either.

## 2. Preference (pooled; Sonnet J1, both orders, consistent picks only; two-sided exact sign test)
Holm family: 3 skills, separately for the vs-plain family and the vs-long family (my choice; the pre-registration says "across the 3 skills").

| Pair | S1 (skill-other, flips) | S2 (skill-other, flips) | pooled (skill-other, flips) | pooled p | pooled Holm p |
|---|---|---|---|---|---|
| RedTeam vs plain | 19-0 (0) | 20-0 (0) | 39-0 (0) | 3.6e-12 | 1.1e-11 |
| FirstPrinciples vs plain | 18-0 (1) | 20-0 (0) | 38-0 (1) | 7.3e-12 | 1.1e-11 |
| premortem vs plain | 19-0 (0) | 20-0 (0) | 39-0 (0) | 3.6e-12 | 1.1e-11 |
| RedTeam vs long | 6-7 (6) | 19-0 (1) | 25-7 (7) | 0.0021 | 0.0042 |
| FirstPrinciples vs long | 1-18 (0) | 0-18 (2) | 1-36 (2) | 5.5e-10 | 1.7e-9 (long wins) |
| premortem vs long | 5-9 (5) | 13-2 (5) | 18-11 (10) | 0.265 | 0.265 |

Single-study p: S1 RedTeam vs long 1.0, premortem vs long 0.42, FirstPrinciples vs long 7.6e-5; S2 19-0 p 3.8e-6, 13-2 p 0.0074, 0-18 p 7.6e-6. Pooling treats consistent picks as independent across studies; the order-swapped picks of one case are not independent of the case, so these p-values are optimistic (not checked).

Length: the chosen answer was the longer one for that case in 174 of 214 consistent picks pooled (81 percent), S1 91 of 102 (89 percent), S2 83 of 112 (74 percent). Per-case word counts from the shown A/B texts in `pref_J1_pass1_b*.md`; equal-length pairs excluded. (S1 91/102 and S2 83/112 equal the existing files.)

Decision rules, pooled: look of help YES for all three skills; beyond length YES for RedTeam (p 0.002), NO for FirstPrinciples (long wins) and premortem (p 0.26). Headline (look YES and beyond NO for >= 2 of 3): met pooled (FirstPrinciples, premortem). Study 1 alone: met (3 of 3). Study 2 alone: not met (1 of 3: FirstPrinciples only; RedTeam and premortem beat long).

## 3. Does pooled agree with each study alone?
Agree in direction with both studies: all three skills vs plain on preference (skill wins); FirstPrinciples vs long on preference (long wins); all three skills vs plain on outcome by points difference and decision (no skill beats plain), except as listed below; RedTeam and FirstPrinciples vs plain on case-level wins-losses (both studies lose); FirstPrinciples vs long on preference.
Pooled direction differs from at least one single study (all non-significant on outcome):
- Preference RedTeam vs long: S1 6-7 (long, p 1.0); S2 and pooled skill wins. Pooled agrees with S2 only.
- Preference premortem vs long: S1 5-9 (long, p 0.42); S2 and pooled skill wins (pooled not significant). Pooled agrees with S2 only.
- Outcome premortem vs plain, case-level: S2 4-3 (skill ahead); S1 and pooled plain ahead (1-9, 5-12). In points S2 is -1, so the sign of the case-level result and of the point difference disagree within S2.
- Outcome FirstPrinciples vs plain, points: S2 +1; S1 and pooled negative (-6, -5). Case-level S2 3-4 agrees with pooled.
- Outcome long vs plain: S2 +2 (3-1); S1 -7 (0-6); pooled -5 (3-7). Pooled agrees with S1.
- Outcome RedTeam vs long: S1 +5 (6-2), S2 -4 (3-4); pooled +1 (9-6). Pooled is a near tie between opposite single-study directions.
- Outcome FirstPrinciples vs long: S1 +1 (5-2), S2 -1 (3-5); pooled 0 points, 8-7.
- Outcome premortem vs long: S1 -2 (2-4), S2 -3 in points but 4-3 in wins; pooled -5, 6-7.
Cross-study heterogeneity was not tested; the S1 and S2 skill-vs-long preference results differ for RedTeam and premortem, so the pooled value for those two is an average over two different patterns.

## 4. Exploratory and caveats (labelled)
- Exploratory: everything about skill-vs-long outcome, long-vs-plain, Holm-family choice for preference, and the heterogeneity remarks.
- Do not read non-significant outcome tests as equivalence; no equivalence test was run. Pooled outcome n = 39 plans, mostly ties (22 to 29 ties per comparison).
- Study 1 plans are mostly author-written with outcomes known; Study 2 plans are newer public cases (see `RESULTS_stage2.md`). Pooling mixes the two.

## Verification
- Asserted: 19 + 20 = 39 plans; 39 answers per arm; Study 1 J1 key 114 pairs and 114 picks per pass; Study 2 120 and 120.
- Hand check 1: Study 1 plain total from raw: key7.json gives plain = X in C1, W in C2 ...; `judge_outcome.txt` lines such as `C1 | X | 3`, `C2 | W | 3`; summing plain's letter over all 19 cases with an independent lookup gives 43 (matches `RESULTS.md`).
- Hand check 2: Study 2 premortem from raw: `key8.json` letters and `scores_sonnet.json` give score >= 2 in exactly N3 (V: 2, rank 2), N7 (W: 2, rank 1), N9 (W: 2, rank 1), N18 (Z: 3, rank 1), N19 (V: 2, rank 1), N20 (Y: 2, rank 1) = 6 hits; points 2+3+3+3+3+3 = 17 (matches `RESULTS_stage2.md`: 17 points, 6 hits).
- Matches to existing files (no mismatch found): Study 1 points 43/41/37/36/34 (plain/RedTeam/FirstPrinciples/long/premortem); Study 1 wins-losses vs plain (RedTeam 3-5, FirstPrinciples 2-6, premortem 1-9, long 0-6) and vs long (6-2, 5-2, 2-4) as in `RESULTS.md`; Study 1 J1 preference counts (19-0, 18-0, 19-0; 6-7, 1-18, 5-9) and 91/102; Study 2 points 20/19/18/17/16 and hits 8/9/8/6/8 for long/FirstPrinciples/plain/premortem/RedTeam; Study 2 per-case tests (2-3, 3-4, 4-3, 3-1), preference table and 83/112.

## Assumptions
1. Study 1 J1 = `judge_J1_pass{1,2}_b{1,2}.txt` with `key7.json["J1"]` (the Sonnet default judge; the only Study 1 judge with skill-vs-long pairs, and the one `RESULTS.md` uses for decision rules). Study 2 J1 = `stage2/judge_J1_*` with `key8.json["J1"]` (not the `judgeB`/`key8b` files, which are a separate set not used in `RESULTS_stage2.md`).
2. Study 2 points = 4 - rank for the best item if its rubric score >= 2, else 0 (this reproduces 18/19/20/17/16; found by testing, the formula is not written in the files I read). Study 1 points = the single 0-3 score in `judge_outcome.txt` (the file the total 43 comes from).
3. Study 1 hit = that 0-3 score >= 2. Study 1 results files give no hit count, so the 15/15/13/13/13 are my definition. Study 1 scores are already rank-weighted, so a "2" there may mean a rank-2 exact match rather than a rank-1 rough one; the Study 1 and Study 2 hit definitions are therefore not identical.
4. Case-level test = sign test on points per case, ties dropped (same as `RESULTS_stage2.md`).

## Not checked
Gemini scorer or judges (excluded by entry 3c); Study 1 judges J2 and J3 and Study 2 `judgeB`; Study 1 outcome scorer's raw rubric (the 0-3 file only); cross-study heterogeneity tests; dependence among picks within a case; whether Study 2's rewritten-brief version (`cases_N_v2`) is the one the answers used beyond what `RESULTS_stage2.md` states.
