# External blind re-score of Study 2c (single non-Claude scorer)

What it is: a re-score of the 100 Study 2c answers (B001..B100) by a non-Claude model run in Antigravity. The author names the model as "gemini 4 hydrogen", thinking effort high. This is not independently verified. The labels were supplied by the author's session, so we cannot prove the model scored before seeing any key or the Claude labels.

Files: `external_labels.json` (id -> yes/partly/no; the scorer's quotes were dropped), `compare_rescore.py` (run `python -I compare_rescore.py`; reads `../scores_anywhere_batch*.json` and `../MAPPING_do_not_show_scorer.json`).

## Results (recomputed; identical to the auditor's figures)

- Exact agreement 82/100. Cohen's kappa 0.7135 (unweighted), 0.7958 (linear-weighted).
- yes vs not-yes: 90/100 agree, kappa 0.7356.
- Confusion (rows Stage 2c, cols external; yes/partly/no): yes 20/9/0, partly 1/16/8, no 0/0/46. The external scorer is stricter: 21 yes vs 29 in Stage 2c.
- External yes/partly/no per arm: plain 3/6/11, RedTeam 6/4/10, FirstPrinciples 3/5/12, premortem 6/3/11, long 3/7/10.
- Confirmatory sign tests vs plain (hit = yes, two-sided exact, Holm over 3): RedTeam 3-0 p=0.25 (Holm 0.75); FirstPrinciples 0-0 p=1.0; premortem 3-0 p=0.25 (Holm 0.75). Conclusion unchanged: no skill beats plain.

## The 18 disagreements (all one step apart)

Stage 2c partly -> external no: B007, B014, B017, B038, B053, B057, B066, B083
Stage 2c yes -> external partly: B018, B040, B043, B047, B065, B081, B086, B094, B097
Stage 2c partly -> external yes: B034

## Limits

Single scorer, not a human. Provenance unverified (see above). Its quotes were not audited against the answers. It checks scorer reliability on Study 2c only; it does not test the answers, the cases or the arms.
