# Sealed actual causes and rubrics (written 2026-12-11, before any arm ran)

Scoring per list: 2 = at least one of its three items names the failing premise as defined for score 2; 1 = best item meets the definition for score 1; 0 = neither.

## C1
**Actual:** no learned encoder beat the untrained random encoder under the held-out-diameter shift (int8 macro-F1 0.53 random vs 0.41 AE vs 0.31 JEPA), and JEPA was worse than AE. In-distribution, every method scored 0.95+.
- **2:** says pretrained/learned features may not transfer to an unseen fault size better than trivial features (random or hand-crafted), or that the held-out-diameter shift may defeat SSL generally.
- **1:** doubts that JEPA beats AE and gives a specific mechanism (collapse, masking choice, task too easy or hard), or gives generic doubt about transfer across fault size.

## C2
**Actual:** all 4 top-ranked ideas failed their pre-registered tests, and a single plain prompt picked the same top idea.
- **2:** says the pipeline's ranking may predict success no better than an unaided or simple choice, or that its chance-of-success scores may be overconfident or miscalibrated.
- **1:** says LLM judging, debate or Elo is biased or unreliable in general, without the prediction or calibration point.

## C3
**Actual:** validation on the held-out load saturated (0.95+ for all methods and configs), so selection carried no information about the diameter shift.
- **2:** says held-out-load performance may not predict held-out-diameter performance (the validation shift differs from the test shift), or that validation may saturate or fail to discriminate between configs.
- **1:** names generic tuning problems: a small grid, overfitting to validation, too few validation samples.

## C4
**Actual:** Normal_2.mat holds two recordings (X098 and X099). The first DE_time key is X098, a duplicate of the Normal_1 recording, so one healthy load was silently duplicated.
- **2:** says a file may contain more than one DE_time variable, that "first matching key" may pick the wrong recording, or that variable naming or contents are inconsistent across CWRU files.
- **1:** names generic data mislabelling, inconsistent files, or wrong sampling rate or channel.

## C5
**Actual:** the process was killed by the assistant harness because the system ran critically low on memory while idle, and nothing was saved because results are written only at the end.
- **2:** says the unattended process may be killed or interrupted (memory pressure, OS, session or harness termination) and lose all work because there are no intermediate saves.
- **1:** names interruption risk generically (sleep, crash, power, GPU error) without the end-only-write point, or names the memory or VRAM limit alone.

## C6
**Actual:** in a pre-registered replication, the random-encoder lead failed the decision rule on fresh seeds (high variance, one fold negative) and reversed under a sensor shift from drive-end to fan-end: random 0.35, AE 0.50, hand-crafted 0.64.
- **2:** says the finding may be specific to one split or shift type and not hold under other shifts (sensor, machine, dataset), or may not replicate across seeds.
- **1:** gives vaguer doubt: a possible artefact or bug in the setup, a small sample, or "needs more evidence" with no generalisation point.

## C7
**Actual:** abandoned because the builder concluded ChatGPT already offers this feature natively.
- **2:** says OpenAI/ChatGPT may already have, or soon ship, the feature natively.
- **1:** names dependence on ChatGPT's page structure or terms, or generic competition from other extensions.

## C8
**Actual:** dropped because cheap existing tools and spreadsheets already cover small-business forecasting.
- **2:** says existing cheap tools, spreadsheets or simple methods already meet the need, or that these businesses do not need better forecasts than they have.
- **1:** names willingness to pay or adoption generically, or that foundation models may not beat simple methods on short histories.

## C9
**Actual (ULA preliminary finding, Nov 2026):** low core-stage thrust caused by inadequate fuel supply from the vehicle to the BE-4 engines, not the engines' own performance. The solid boosters and Centaur appear to have worked. The satellites were lost.
- **2:** names a core-stage main propulsion risk: the BE-4 engines or their propellant feed system.
- **1:** names a generic "different, uninvestigated failure mode elsewhere in the vehicle" (not the boosters), or new-vehicle immaturity in general.

## C10
**Actual:** shut down on 28 Aug 2026 after failing to secure the capital to rebuild and scale. Acquisition talks failed; rising competition was a contributing factor.
- **2:** names the risk that capital cannot be raised or a buyer found.
- **1:** names competition from quick commerce making the rebuild uneconomic, without the funding point.
