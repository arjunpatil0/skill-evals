# Notes (2026-12-15)

## Script fixes made 2026-12-15 (reproducibility, found by an external auditor; no result numbers changed)
1. `../analyze_stage1.py`: round 7 data path was hardcoded to `~/startup/bedrock-eval/round7`; it now resolves relative to the script (`../bedrock-eval/round7`). Output of `python -I analyze_stage1.py G1L` is identical before and after (key line: longer answer chosen 102/107 = 0.95).
2. `../stage2/analyze8.py`: the length line used arm-level totals ([80, 112] 0.714). Added a second line using per-case word counts from the pairwise files, which reproduces the 83/112 = 0.741 reported in RESULTS_stage2.md. Both lines are kept and labelled; all other output is unchanged.
3. `scripts_stage2c/build_blind.py`: (a) added a `__main__` guard; it now needs an output directory argument, or `--write-default` to write `blind_input/` and the mapping; with no argument or `--help` it prints usage and writes nothing. (b) It now strips the prefix "Mode: RedTeam quick inline pass (no agents). " from N1's RedTeam answer (PREREG_stage2.md entry 3(b)) and writes RUBRIC.md with the same text as the file used for scoring. Files are written with LF line endings.

## Incident
`blind_input/` was accidentally rewritten once at 17:53 on 2026-12-15 by an external auditor running `build_blind.py --help` (the old script had no main guard). B028.md and RUBRIC.md were restored. The fixed script's regenerated output (written to a scratch directory) was compared against all 101 files in `blind_input/` used for scoring: identical except line endings (CRLF vs LF); the regenerated mapping JSON equals MAPPING_do_not_show_scorer.json.

## Independent re-score (reported by the auditor; not yet verified by us)
External blind re-score (run in Antigravity; the model was named to us by the author as "gemini 4 hydrogen" with the thinking effort set to high, not independently verified; a non-Claude model, so a cross-family check on the Claude scorer; 100 answers): exact agreement 82/100, kappa 0.71 (binary yes vs not-yes 90/100, kappa 0.74); labels in my_scores.json outside the repo; the 18 disagreements were all adjacent (partly vs yes/no), concentrated in cases N7, N17, N5, N13, N8, N4; confirmatory sign tests unchanged in conclusion (all non-significant).
