# Stage 1 (partial): non-Claude judge on the round 7 pairs (computed 2026-12-14)

Frozen in `PREREG.md` (change entry 2: judge G1L = `gemini-3.1-flash-lite`, replacing `gemini-3-flash-preview` after repeated 503 errors; 11 old rows ignored). Prompt reconstructed (the exact round 7 prompt was not saved), one pair per call, both orders. Script: `analyze_stage1.py`. Log: `judge_log.jsonl`.

Done: G1L 266 of 266 calls. NOT done: Q1 (Groq gpt-oss-120b, 98 of 266, all pass 1 so no consistent pairs yet), Q2, G1n (ignore-length variant).

## G1L, consistent picks only (exact two-sided sign test, uncorrected)
| Pair | skill wins | other wins | order flips | p |
|---|---|---|---|---|
| FirstPrinciples vs plain | 19 | 0 | 0 | 0.000004 |
| RedTeam vs plain | 19 | 0 | 0 | 0.000004 |
| premortem vs plain | 19 | 0 | 0 | 0.000004 |
| bedrock vs plain | 19 | 0 | 0 | 0.000004 |
| FirstPrinciples vs long | 1 | 13 | 5 | 0.0018 (long wins) |
| RedTeam vs long | 0 | 9 | 10 | 0.0039 (long wins) |
| premortem vs long | 8 | 0 | 11 | 0.0078 (skill wins) |
Longer answer chosen in 102 of 107 consistent picks (95 percent; Wilson 95 percent interval 0.90 to 0.98).

## Pre-registered hypotheses
- H1 (preference replicates): YES for G1L, all 3 skills, 19-0 each.
- H2 (length, at least 75 percent): YES, 95 percent.
- H3 (beyond length): premortem YES (8-0, but 11 of 19 pairs flipped with order); RedTeam and FirstPrinciples NO (long wins). Round 7 with Sonnet found beyond-length for none; this is a different, smaller model and the premortem result rests on 8 consistent pairs.
- H4 (instruction): not run.

## Limits
One small non-Claude judge, so "not specific to Claude" is shown for one other family only. Many order flips on the long pairs (10 and 11 of 19 for RedTeam and premortem), a sign of position bias in that judge; consistent picks are few. Prompt reconstructed. Q1, Q2 and G1n pending.
