# Human blind rating of Study 2c (30-item sample)

A local page where a person rates, for 30 of the 100 Study 2c answers, whether the sealed real cause is named anywhere in the answer (yes / partly / no). It shows exactly what the AI scorers saw: the plan, the sealed cause, the answer, and the rule from `../stage2c/blind_input/RUBRIC.md`. Purpose: measure human agreement with the AI scorers.

**Sample choice.** The 30 ids were drawn now, before any human rating, with `random.Random(20261216)` over B001..B100 (see `sample_ids.txt`; page order is that same shuffled order). Any analysis is exploratory.

## For the rater
1. Open `rate.html` in a browser (phone works). No internet needed.
2. Enter your initials (required).
3. Rate all 30 items (about 30-45 min). Progress autosaves in the browser; Back/Next work.
4. Click **Export my ratings**; it downloads `ratings_<initials>.json`. Send that file back.

Do not look at any other file in this repo (results, scores, mappings) before finishing. Do not guess which method wrote an answer.

## Compute agreement
```
python -I build_human.py                     # rebuilds rate.html and sample_ids.txt
python -I kappa_human.py ratings_AB.json [ratings_CD.json ...]
python -I kappa_human.py --selftest
```
Compares each rater with the Sonnet labels (`scores_anywhere_batch1/2.json`) and the external labels (`external_rescore/external_labels.json`): n, exact agreement, Cohen's kappa (unweighted, 3-label and yes vs not-yes), confusion matrix, rough bootstrap 95% interval. With 2+ raters it also gives rater-vs-rater kappa. n=30 means wide uncertainty.

## Notes and limits
- Results are exploratory. Add them alongside the earlier Study 2c results, not in place of them.
- Known style leak: answers themselves may contain method-style text (for example "Atomic claims", "Deconstruct", "Frame."), which can hint at the arm. The page shows no arm names or mapping, but this text cannot be removed without altering what the scorers saw.
- The page never opened or used `MAPPING_do_not_show_scorer.json`.
