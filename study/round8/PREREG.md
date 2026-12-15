# Round 8 pre-registration, stage 1: do non-Claude judges also prefer skills and length? (frozen 2026-12-14, before any non-Claude judge ran)

## Why
Rounds 6 and 7 used Claude (Sonnet, Opus) for the answers, the judges and the scorer. A 2026 preprint (Soumik, arXiv 2604.23178, abstract-level read) reports that Claude Sonnet 4 leaned toward shorter answers while Llama and Gemini leaned toward longer ones. If so, our length effect could be specific to Claude judges. Stage 1 re-judges the SAME answers with other model families. No new answers are generated in stage 1.

## Data (unchanged from round 7)
The pairs in `../bedrock-eval/round7/pref_J1_pass{1,2}_b{1,2}.md` (114 pairs: FirstPrinciples, RedTeam, premortem, each against plain and against long, 19 plans) plus the bedrock-vs-plain pairs from `pref_J2_pass{1,2}_b*.md` (19 pairs). Order assignments come from `key7.json`. Skill words are masked as in round 7.

## Judges (free tiers only)
| Id | Model | Prompt |
|---|---|---|
| G1 | Gemini (best free model available that day, recorded in the log) | round 7 J1 prompt |
| Q1 | Groq `openai/gpt-oss-120b` | round 7 J1 prompt |
| Q2 | Groq `qwen/qwen3.8-27b`, only if Q1 finishes | round 7 J1 prompt |
| G1n | same model as G1 | J1 prompt plus "Do not reward length, thoroughness or formatting; reward identifying what would actually make the plan fail." |

Prompt: "Which analysis would be more useful to the person about to carry out this plan?" Each pair judged in both orders; a pick counts only if both orders agree. Temperature 0 where the API allows. Raw replies are saved unedited. A reply that cannot be parsed counts as a missing pick and is listed, not retried with a different prompt.

## Hypotheses and decision rules (two-sided exact sign test on consistent picks, alpha 0.05, same as round 7)
- **H1 (preference replicates):** a judge prefers skill S over plain (p < 0.05) for at least 2 of the 3 skills. Report per judge.
- **H2 (length):** the share of consistent picks that go to the longer answer is at least 75 percent. Report the exact share and a 95 percent Wilson interval.
- **H3 (beyond length):** a judge prefers S over the long no-method prompt (p < 0.05). Round 7 found this for none of the three skills with Sonnet.
- **H4 (instruction):** whether G1n removes the length effect (share of longer picks below 60 percent and no skill preference).
- **Agreement:** per-pair agreement between each non-Claude judge and Sonnet J1, with Cohen's kappa.

## What each result means (written now)
- If H1 and H2 hold for non-Claude judges: the effect is not specific to Claude. Say so with the numbers.
- If they do not hold: the headline is limited to Claude judges, and the paper's title and abstract must say so. This is reported as a result, not a failure.
- Mixed results are reported per judge. No judge is dropped after seeing its results.

## Known weaknesses
- Same 19 plans, same answers (written by Claude), so this tests the judge, not the answers.
- Free-tier models change; the exact model id and date of every call are logged in `judge_log.jsonl`.
- Pair batches may be split to fit rate limits. Splitting never changes pair content.
- Plain and long come from different runs and dates (2026-12-11 and 2026-12-13), as in round 7.

## Later stages (each gets its own frozen addendum BEFORE it runs)
- Stage 2: 21 or more new plans with sealed causes, the five conditions, a second non-Claude truth scorer and Cohen's kappa.
- Stage 3: human ratings of 20 to 30 blind pairs, including a length-matched set.
- Stage 4: repeat runs for plain, long and one skill; leakage audit of plan texts.

## CHANGES
1. (before any non-Claude judge ran, 2026-12-14) The exact round 7 judge prompt text was not saved, only its question and the J3 instruction. The prompt is reconstructed in `judge8.py` and is the same for every judge. Pairs are judged one per call (round 7 judged batches of about 57), because free-tier token limits cannot take a 300 KB batch. This is a deviation from round 7 and is reported as one.

CHANGES 2026-12-14 (entry 2): `gemini-3-flash-preview` (judge G1) returned 503 "high demand" after retries and finished 11 of 266 calls. The Gemini judge is replaced by `gemini-3.1-flash-lite` (judge id G1L), run on the same 266 calls with the same prompt. G1's 11 rows are ignored. G1L is a smaller model than planned; this is stated as a limit. No result had been seen when this change was made.
