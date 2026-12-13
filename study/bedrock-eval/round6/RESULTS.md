# Round 6 results: the judge rewards length, the outcomes reward brevity (2026-12-13)

Protocol: PREREG.md (one logged format fix, made before blinding). Scores: scores6.json. Key: key6.json.
Words: plain 2,942, bedrock 8,698, long 10,718.

## Measure 1: outcome (blind rubric, rank-weighted, max 57)
| | plain | bedrock | long |
|---|---|---|---|
| Score | **44** | 35 | 36 |

- **Plain beats bedrock:** +9 points, 8 cases won to 1 lost.
- **Plain beats long:** +8 points, 7 won to 0 lost.
- **Bedrock vs long:** no difference (-1 point, 4 cases won and 4 lost).
- **The pattern:** longer output ranks the real killer lower in the top 3.

## Measure 2: blind preference (no outcomes shown, order swapped, all 57 pairs consistent)
| Pair | Picks | p |
|---|---|---|
| bedrock vs plain | **18 – 1** | 0.0001 |
| long vs plain | **19 – 0** | < 0.0001 |
| long vs bedrock | **19 – 0** | < 0.0001 |

- **Picked the longer output:** 56 of 57 times.
- **Judge's reasons:** almost all read "fuller, more concrete checks and fixes".
- **Agreement with outcomes:** where outcome scores differed, the preference agreed in only 5 of 24 pairs (21%). That is worse than chance.

## Pre-registered decisions
- **Look of help: YES.** The judge strongly prefers bedrock over plain (18–1), while plain beats bedrock on the real outcome (44 vs 35).
- **Length explains it: NO by the literal rule.** That rule required bedrock and long to tie on preference. Instead, the longer generic prompt beat bedrock 19–0.
- **Beyond length: NO.** Nothing in bedrock's method earned preference beyond its length. A no-method prompt that was 23% longer beat it every time.
- **Length changes outcome:** the pre-registered direction (long beats plain) is NO. The mirror result holds: **plain beats long.**

**Reading (not a pre-registered claim):**
- Bedrock's whole advantage in judge preference is reproduced, and exceeded, by asking for a longer structured answer.
- The same length lowers outcome accuracy.
- The judge's preference is an inverted signal of usefulness here.

## Limits
- n = 19 cases. The briefs were written by Opus, which knew the outcomes.
- The bedrock and plain outputs are from 2026-12-11; the long arm is a new run.
- All arms and judges are Claude.
- The judges' reasons are near-boilerplate, which suggests a shallow length heuristic. A stronger or different-family judge might behave differently.
- The outcome score uses only the TOP 3. Value in the rest of the text is not measured. That is exactly where length could help a reader.
