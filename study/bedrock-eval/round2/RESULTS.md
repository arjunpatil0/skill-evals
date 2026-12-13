# Round 2 results: bedrock v2 vs v1 vs plain prompt (2026-12-11)

Protocol: `PREREG.md` (frozen before any arm ran, no changes). Cases: `cases.md`. Sealed causes: `sealed2.md`. Anonymous lists: `blind_lists.md`. Key: `key2.json`. Judge: `judge_scores.md`.

## Rank of the first item that names the real cause ("–" = none)
| Case | plain | v1 | v2 |
|---|---|---|---|
| R1 CRLF in URL list | 1 | 1 | 1 |
| R2 `$HOME` points elsewhere | 1 | 1 | 2 |
| R3 pip blocked by HTTPS-scanning antivirus | – | – | – |
| R4 repositories 403 automated fetch | 1 | 2 | 2 |
| R5 ordered array, first-512 calibration | 1 | 1 | 1 |
| R6 TV Time shut down | 1 | 1 | 1 |
| R7 Medial funding / monetisation | 1 | 1 | 1 |
| R8 New Glenn engine oxygen valve | – | – | – |
| R9 cross-microphone shift already heavily studied | 1 | – | 1 |

The judge agent and Opus, both blind, agreed on all 27 cells.

## Scores
| Score | plain | v1 | v2 |
|---|---|---|---|
| **Primary, rank-weighted (max 27)** | **21** | **17** | **19** |
| Lenient 0/1/2 (max 18) | 16 | 14 | 16 |
| Killer ranked #1 (of 9) | 7 | 5 | 5 |
| Words | 1,522 | 4,004 | 3,487 |

## Pre-registered decisions
- **v2 vs plain: no difference shown.** Plain led by 2 (threshold 3); plain won 2 cases (R2, R4), v2 won 0.
- **v2 vs v1: no difference shown.** v2 led by 2; v2 won R9, v1 won R2.
- **Adoption: no.** v2 does not replace the skill. Nothing was installed or pushed.

## Reading
1. **Across two rounds and 19 cases, no version of bedrock beat a plain "what are the weakest assumptions?" prompt.** The plain prompt ranked the real killer first more often (7 of 9 vs 5 of 9) at under half the length.
2. v2's outside-the-frame step did what it was built for once: R9, "the research gap is already studied", which v1 missed. It cost a rank on R2. That is not enough to move the totals.
3. Two cases beat every method: R3 (antivirus certificate interception) and R8 (a specific engine valve). Even v2, whose checklist names "certificates", did not list it. These are causes you find by testing, not by thinking harder. That supports bedrock's "cheapest test" idea more than its premise-finding.
4. The test now discriminates. The rank-weighted score separated the arms where round 1's lenient score could not, and both scorers agreed perfectly.

## Limits
n = 9 (19 across both rounds); Opus wrote the briefs knowing outcomes, though scrubbed; 5 cases share one machine; the same model family throughout; R8 and R9 had partly specific rubrics.

## What I will not do
Tune bedrock again and rerun on these cases until it wins. That would manufacture a result. Any v3 needs new, unseen cases.
