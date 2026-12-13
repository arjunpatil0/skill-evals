# Results: bedrock vs a plain prompt at finding the premise that sank a plan (2026-12-11)

Protocol: `PREREG.md` (frozen before any arm ran; one logged change). Cases: `cases.md`. Sealed causes and rubrics: `sealed.md`. Anonymous lists: `blind_lists.md`. Key: `key.json`.

## Scores (2 = names the actual failing premise, 1 = partial, 0 = miss)
| Case | bedrock | plain | Note |
|---|---|---|---|
| C1 tiny JEPA vs AE | 2 | 2 | both: a random encoder may beat the learned ones |
| C2 idea-forge ranking | 2 | 2 | both: ranking unproven against a plain choice; chance scores uncalibrated |
| C3 validation by held-out load | 2 | 2 | both: the validation shift differs from the test shift |
| C4 CWRU loader | 2 | 2 | both: the "first DE_time key" may be wrong or inconsistent |
| C5 unattended background run | 2 | 2 | both: results written only at the end, so a kill loses everything |
| C6 "random features are a floor" | 2 | 2 | both: one split or shift stretched into a general claim |
| C7 ThreadLens | 2 | 2 | both: ChatGPT may ship the feature natively |
| C8 small-business forecasting | 1 | 2 | only plain said better forecasts may not be what these businesses need (judge: borderline) |
| C9 Vulcan Nov 2026 | 1 | 2 | only plain named the BE-4 core engines; bedrock stayed on the booster recurrence |
| C10 Satvacart | 2 | 2 | both: investors may not fund the rebuild |
| **Total** | **18** | **20** | |

- The judge agent and Opus, scoring blind and independently, agreed on all 20 cells.
- Output length: bedrock 4,732 words, plain 1,458 words (3.2 times as long).

## Pre-registered decision
- **Comparison: no difference shown.** Plain led by 2 points (threshold 3), with 2 wins, 0 losses and 8 ties. Bedrock was not better on any case.
- **Absolute: "useful" met** (bedrock scored 2 on 8 of 10). But the plain prompt scored 2 on 10 of 10, so this mostly says the test was easy, not that bedrock adds anything.

## Reading
1. **Ceiling effect.** Both methods found the real killer almost every time, so the test cannot separate them. The likely cause is the stated weakness: Opus wrote the briefs knowing the outcomes, and a brief that lists "untrained random encoder" as a baseline, or says "results written at the end", points at the answer. A harder test needs briefs written by someone who does not know the outcome, or plans copied verbatim from before the fact.
2. **On this evidence, bedrock's premise-finding is not better than asking a plain question,** and it costs about 3 times the output. Its two misses were cases where its ladder anchored on the most salient risk (the known booster problem) or the stated technology, rather than stepping outside the frame.
3. **Not tested:** whether the typed ladder, the stop kinds and the "cheapest test" column help a person act. The top-3 format discarded those by design. That is the remaining claim bedrock could still win on, and it needs a different test: do people who read a bedrock report choose better next actions than people who read a plain list?
4. Limits: n = 10; 8 cases from one project; same model family for both arms and the judge; C9's cause is ULA's preliminary finding.

## Practical consequence
For "what could sink this?", a plain prompt is as good and cheaper. Keep bedrock for when you want the dependency map and the cheapest test per premise; do not claim it finds risks a plain prompt misses. The published README should not imply better risk-finding than a plain prompt; that claim is untested at best and, here, unsupported.
