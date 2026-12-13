# Premortem risk registers, cases C1 to C10

Method per case: frame plan and horizon, declare the failure in the past tense, list causes broadly, rank them (L = likelihood, I = impact), convert each top cause to tripwire, mitigation, owner and kill criterion, then summarise.

## C1

**Plan and horizon.** A 50k-parameter JEPA encoder is claimed to beat a same-size MAE on CWRU fault features under leave-one-diameter-out. Horizon: two months from now, at write-up.

**The failure, declared.** It is February 2027. The result is dead. The random untrained encoder and the hand-crafted features scored as well as or better than both pretrained models. JEPA versus MAE differed by less than the seed spread over only three folds. After int8 quantisation the JEPA features collapsed. Nobody trusts that the lab result says anything about a cheap sensor.

**Summary.** The comparison can only show JEPA beating MAE, and the baselines may make that irrelevant. With three folds the statistics are thin. CWRU is a clean lab set whose faults are often separable by simple features. The rationale (latent prediction ignores noise) is untested here, because CWRU has little sensor noise.

| Rank | Cause (past tense) | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | The random encoder and hand-crafted features matched or beat the trained models, so the premise "pretraining helps" never held | H | H | Random-encoder macro-F1 within 0.03 of JEPA in the first fold | Run the baselines first and fix the target margin before training | Builder | If random or handcrafted is not beaten by more than the seed std on all 3 folds, drop the claim |
| 2 | Only 3 folds and 5 seeds, so the JEPA-MAE gap sat inside the noise | H | H | Std across seeds above half the mean gap | Add folds (also leave-one-load-out), report paired bootstrap over seeds | Builder | A gap that is not significant on a paired test is reported as null |
| 3 | JEPA collapsed or was fragile at 50k parameters (EMA and predictor settings) and the MAE got better tuning | M | H | Embedding variance near zero, or effective rank under 5 | Monitor rank and variance, give both methods equal tuning budget | Builder | Collapse that persists after the equal tuning budget ends the JEPA arm |
| 4 | The int8 quantisation step hurt one method more, which confounded the comparison | M | M | F1 drop after quantisation differs by more than 0.03 between methods | Report float and int8 side by side | Builder | None. Report as a separate finding |
| 5 | The CWRU result did not transfer to a cheap sensor (different sampling rate, noise, mounting), so the product goal was unsupported | H | M | No second dataset in the plan | Add noise-injection and one more dataset (Paderborn or similar) | Builder | Drop the product claim if no second dataset agrees |
| 6 | Windows from the same recording leaked across train and test, or pretraining on unlabelled data included the held-out diameter | M | H | Pretraining set is not split by fold | Pretrain per fold on training diameters only, no overlapping windows across splits | Builder | Any leakage found invalidates the results, rerun |

### TOP 3
1. The plan assumes pretraining beats the free baselines (random encoder, kurtosis and band-energy features), and on CWRU that is exactly where it is most likely to fail.
2. The plan assumes three leave-one-diameter-out folds with 5 seeds are enough to separate JEPA from MAE, when the gap is probably inside the noise.
3. The plan assumes a clean lab dataset speaks for a noisy cheap sensor, and the noise-robustness rationale for JEPA is never actually tested on noise.

## C2

**Plan and horizon.** An LLM-run idea-forge pipeline picks the research idea for the next weeks. Horizon: end of the builder's chosen weeks, when the ideas have been run.

**The failure, declared.** It is January 2027. The builder spent three weeks on the top-ranked idea and it failed its test. A coin flip or the builder's own pick would have done as well. The stated 3 to 4 out of 5 chance of success was wrong on most ideas. The elaborate scoring, debate and Elo ranking had only formalised one model's taste.

**Summary.** Every stage uses the same LLM, so the stages are correlated and not independent checks. The probability estimates are uncalibrated, and nothing in the plan checks them against outcomes.

| Rank | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | The "chance of positive result" figures were uncalibrated guesses, and the builder committed weeks on the strength of them | H | H | Top ideas all get 3 to 4 out of 5 | Run a one-hour pilot per top idea against a strong simple baseline before committing | Builder | Drop any idea whose pilot shows no signal over the baseline |
| 2 | Debate, tournament and rubric were one model agreeing with itself, so they added the look of rigour and no independent information | H | H | Roles in the debate converge quickly, Elo order matches the rubric order | Add an external check (a human, another model family, or data) | Builder | If rubric, Elo and the builder's blind pick agree, the pipeline added nothing, so stop paying for it |
| 3 | Novelty kill-searches missed prior work (or killed ideas wrongly), so the winner was already done or a good idea was lost | M | H | A fresh manual search finds the same idea | Manually check the top 3 against Google Scholar and arXiv | Builder | Any top idea found already published is dropped |
| 4 | The comparison "better than unaided" was never measured, so success was unfalsifiable | H | M | No unaided pick written before running | Write the unaided top 3 first, compare after | Builder | If the two lists overlap on 2 of 3, use the cheaper one |
| 5 | The pipeline favoured ideas that are easy to describe and not easy to run on an 8 GB machine | M | M | Top ideas need data or compute the builder lacks | Add a feasibility gate | Builder | Drop ideas needing over 20 hours GPU |
| 6 | Sunk cost: after the pipeline ran, the builder could not abandon its picks | M | M | Two failed pilots but still going | Pre-set a stop rule | Builder | Two failed pilots end the direction |

### TOP 3
1. The plan assumes the LLM's own success-probability estimates (3 to 4 out of 5) are roughly right, and they were never calibrated against any outcome.
2. The plan assumes a multi-stage pipeline run by one model gives independent checks, when its stages share the same blind spots and biases.
3. The plan assumes the pipeline's picks beat the builder's unaided picks, and no measurement is planned to test that.

## C3

**Plan and horizon.** Tune each method on a 6-point grid, selecting on held-out load 2 using training diameters, then report on the held-out diameter. Horizon: when the C1 numbers are reported.

**The failure, declared.** It is the write-up date. A reviewer showed that the selected settings favoured one method, the held-out diameter result was not independent after all, and the chosen configurations did not transfer. The ranking of JEPA and MAE flipped under a different selection rule.

**Summary.** The claim "the held-out diameter is never touched" is true only for labels in the tuning step. The selection signal (a load shift) measures a different shift than the test (a diameter shift), and the grid is small and may be unequally suited to the two methods.

| Rank | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Validation under a load shift does not predict a diameter shift, so the chosen configs were arbitrary for the test | H | H | Validation rank across the grid does not correlate with test rank | Also report all 6 settings on the test as a sensitivity table (not for selection) | Builder | If the validation and test rankings disagree in sign, report the claim as setting-dependent |
| 2 | Pretraining data (unlabelled) included the held-out diameter, so it leaked outside the tuning loop | M | H | Pretrain set built before the fold split | Build per-fold pretraining sets | Builder | Any leak means rerun |
| 3 | The 6-point grid suited one method better (masking ratio does not exist for JEPA the same way) | M | H | The best grid point lies on a grid edge | Give both methods equal numbers of trials and widen the grid if the best is at the edge | Builder | Edge optimum means extend the grid before reporting |
| 4 | Load 2 validation from only a few files was noisy, so selection picked noise | M | M | Validation F1 differences smaller than seed std | Average over seeds and pick by mean | Builder | If differences are within noise, pick the default and say so |
| 5 | The random encoder and hand-crafted baselines had no tuning, which made the comparison asymmetric | M | M | Baselines use defaults only | Give the baselines a matching budget | Builder | None. State the asymmetry |

### TOP 3
1. The plan assumes that picking settings by a load shift gives settings that are good for a diameter shift, and the two shifts are different problems.
2. The plan assumes "never touched" holds for the whole pipeline, when unlabelled pretraining data or normalisation may still include the held-out diameter.
3. The plan assumes a 6-point grid is equally fair to both methods, and it may sit on an edge or suit one method's parameters better.

## C4

**Plan and horizon.** Load CWRU 12 kHz drive-end files with loadmat, take the first "DE_time" variable, cut 2048-sample windows. Horizon: the first training run.

**The failure, declared.** It is the first full run. The classifier scored near-perfect on healthy versus faulty because it was reading the sampling rate or the file, and the numbers were meaningless. Some files loaded the wrong channel or failed outright.

**Summary.** The loading rule is simple and breaks at known CWRU quirks. The healthy "Normal" recordings are in the CWRU set at 48 kHz, not 12 kHz, as I recall, so the healthy class may sit on a different sampling rate than the faults. A rule of "first matching variable" depends on the dictionary order and on every file having exactly one such key.

| Rank | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | The Normal files were sampled at 48 kHz while faults were 12 kHz, so the "healthy" class was a different signal domain and classifiers learned the sampling rate | M | H | Spectral content of Normal windows extends well above 6 kHz while faults do not | Check the file sample rate and resample or drop the 48 kHz data | Builder | Do not train until all classes share one verified rate |
| 2 | A file had no `DE_time` key, or more than one, or a differently named key, so the first match was wrong or missing | M | H | Per-file count of matching keys is not exactly 1 | Assert exactly one match per file, fail loudly | Builder | Any file with a count other than 1 stops the load |
| 3 | Overlapping windows from the same recording went into both train and test | M | H | Window overlap or file ids appear on both sides | Split by file or fold before windowing | Builder | Any file in both sets invalidates the run |
| 4 | Normal has only 4 files (one per load) and no fault diameter, so the leave-one-diameter-out fold had no healthy samples to hold out or a skewed class balance | H | M | Class counts per fold | Define how Normal is assigned to folds | Builder | None |
| 5 | Files differ in length and amplitude per load and fault, so windows carry file-level identity (a shortcut) | M | M | A file-id probe scores above chance | Per-window standardisation, check for a shortcut | Builder | If a file-id probe is high, redo normalisation |

### TOP 3
1. The plan assumes the Normal files share the 12 kHz sampling rate of the fault files, when the healthy baseline files were recorded at a different rate, so the model could learn that and not faults.
2. The plan assumes "first variable ending in DE_time" picks exactly one correct signal in every file, with no check.
3. The plan assumes windowing leaves no overlap or file identity shared between training and test splits.

## C5

**Plan and horizon.** Launch a 20-minute GPU study unattended overnight on a Windows laptop from an assistant session. Horizon: the next morning.

**The failure, declared.** It is the next morning. The results file does not exist. The laptop slept or the session ended and killed the process at minute 7. Nothing was written because the script only saves at the end, and there is no log to say where it stopped.

**Summary.** The cheap failure is losing a night. Every cause is about the process lifetime and invisibility, so the fixes are cheap.

| Rank | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | The process was a child of the assistant session and died when the session idled out or closed | H | H | Process absent a few minutes after launch | Launch detached (own process, not tied to the session) and confirm it survives closing the session | Builder | If it dies on a closed session, do not leave it unattended |
| 2 | Windows sleep, hibernate or an update reboot paused or killed the job | H | H | Power plan shows sleep on battery or idle | Disable sleep, plug in, defer updates | Builder | If sleep cannot be disabled, run in daytime |
| 3 | Results were written only at the end, so any crash lost everything | H | H | No partial output after 5 minutes | Write per-fold results and a log as it goes, with resumable checkpoints | Builder | None. Do not launch without incremental saves |
| 4 | 8 GB VRAM or 16 GB RAM ran out on one fold, or thermal throttling stretched the run | M | M | Memory growth in the log | Test one fold first, log memory | Builder | OOM on the test fold means fix before launching |
| 5 | The pre-registered config was changed or a bug was found late, wasting the single run | M | M | No dry run | A tiny dry run of the full pipeline first | Builder | None |

### TOP 3
1. The plan assumes a background process started from an assistant session outlives that session's idle time or close, and it may be killed with it.
2. The plan assumes the laptop stays awake for the whole run, when Windows sleep or an update reboot can stop it silently.
3. The plan assumes writing results only at the end is safe, so any interruption loses the whole run with no trace.

## C6

**Plan and horizon.** Treat "random conv features are a strong floor under shift" as a finding, and use it for a write-up and the product encoder. Horizon: six months, after the write-up and early pilots.

**The failure, declared.** It is June 2027. A reader reran it on a second dataset and the random encoder lost badly. The "finding" turned out to reflect that the trained MAE was weak (0.41 is low) and that BN statistics set from data used the test domain. The product encoder performed poorly in the field.

**Summary.** The result is one dataset, one shift type, 3 folds and a possibly under-trained comparator. The BN step may be a transductive leak. Generalising from this to "a strong, robust floor" and a product default is a large jump.

| Rank | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | The result was CWRU-only, and CWRU is easy and special, so the claim did not generalise | H | H | No second dataset yet | Replicate on at least two other datasets and other shift types | Builder | If it fails on a second dataset, drop the "robust floor" wording |
| 2 | BN statistics were set from data that included the held-out diameter, so the random encoder had a test-domain advantage | M | H | BN stats computed on a pool including test | Recompute BN from training diameters only and compare | Builder | If the advantage vanishes, retract |
| 3 | The MAE was under-tuned (0.41 is weak), so beating it showed little | H | M | MAE below hand-crafted features | Tune the MAE properly, include the hand-crafted baseline | Builder | If hand-crafted features beat random, the floor is not the random encoder |
| 4 | The random encoder's score varied widely across init seeds, so the average hid fragility | M | M | Seed std over 0.05 | Report many init seeds, not just 5 | Builder | None |
| 5 | The product was built on the default encoder before any field validation | M | H | Product design depends on the encoder | Keep the encoder swappable and test on real sensor data | Builder | If field F1 is under the hand-crafted features, change the default |

### TOP 3
1. The plan assumes a single-dataset result on CWRU, with 3 folds, generalises to "a strong, robust floor" for tiny vibration models in general.
2. The plan assumes data-derived BN statistics did not leak information from the held-out diameter into the random encoder.
3. The plan assumes the 0.41 MAE is a fair trained comparator, when it is probably under-tuned and so makes the random encoder look better.

## C7

**Plan and horizon.** Ship ThreadLens, a Chrome extension adding side threads to chatgpt.com, free first. Horizon: three months after the store launch.

**The failure, declared.** It is March 2027. The extension has about forty installs and no retention. ChatGPT changed its page markup twice and broke the selectors, and OpenAI shipped its own native threads or branching. The 80 passing tests were against mocks and said nothing about the live site.

**Summary.** Main risks are platform dependence (a site you do not control, whose DOM changes), the platform owner building the feature, and no evidence of demand before building. Also, by the builder's own records this idea was dropped earlier, so the plan may be stale.

| Rank | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Nobody wanted it enough to install and keep it, and demand was never tested before building | H | H | Fewer than 100 installs or under 20 percent week-2 retention | Put up a landing page and a demo video first, get 20 users to commit | Builder | If under 20 signups from targeted posts in two weeks, stop |
| 2 | OpenAI shipped native branching or side-conversation features, which removed the reason to install | M | H | A product release note or a beta spotted | Check the release notes and watch the beta features monthly | Builder | If the native feature covers over 70 percent of the use, stop |
| 3 | DOM changes on chatgpt.com broke selection and the panel repeatedly | H | M | Breakage within a month | Isolate selectors, add live smoke tests, a daily check | Builder | If it breaks more than twice a month with no time to fix, stop |
| 4 | Store review, permission scope or terms of service concerns stopped or limited distribution | M | M | Review rejection or a warning | Minimise permissions, read the terms | Builder | A ban ends it |
| 5 | A free tool with no path to revenue gave the solo builder no reason or funds to continue | H | M | No paid-intent signal | Define the paid trigger in advance | Builder | If no paid intent by month 3, stop |
| 6 | Privacy worries about storing or reading conversations deterred users | M | M | Reviews mention privacy | Local-only storage, clear statement | Builder | None |

### TOP 3
1. The plan assumes enough ChatGPT users want side threads to install and keep a third-party extension, and no demand evidence exists, even though the code is mostly built.
2. The plan assumes OpenAI will not ship a native equivalent, when branching and follow-up features are an obvious thing for the platform to add.
3. The plan assumes chatgpt.com's markup stays stable enough for the extension to keep working, when the builder does not control it and the 80 tests do not exercise the live site.

## C8

**Plan and horizon.** Sell an app to small Indian shops and manufacturers that forecasts demand from months of history using time-series foundation models. Horizon: twelve months after launch.

**The failure, declared.** It is December 2027. Few shops use it. Those who did saw forecasts no better than "same as last month", so they stopped. Data was on paper, in notebooks or spread across WhatsApp and billing apps, and entering it was too much work. Willingness to pay was a few hundred rupees a month, and acquiring each customer cost more than that.

**Summary.** The bottleneck is probably data capture, trust and distribution, not model quality. A few months of history, with festival and weather swings, gives foundation models little to work with.

| Rank | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Customers did not have digital sales history, or would not enter it, so the model had no input | H | H | Under half of pilot shops can supply 3 months of data | Integrate with existing billing apps and UPI records, or capture sales at the till | Founder | If under 50 percent of pilots supply usable data, stop or change the data source |
| 2 | With a few months of history the forecasts did not beat a naive baseline, so users saw no value | H | H | Backtest versus naive and seasonal-naive shows no gain | Backtest on real shop data before building the app | Founder | If gain over naive is under 10 percent, stop the forecast pitch |
| 3 | Forecast accuracy was not what shopkeepers needed (they wanted reorder advice, credit and cash flow help), so they did not pay | M | H | Interviews ask about stock and credit more than forecasts | Run 20 interviews, test a reorder-list output | Founder | If under 3 in 20 would pay, stop |
| 4 | Acquisition cost for tiny customers and low prices made unit economics negative | H | H | CAC above 6 months of revenue | Sell through distributors or accounting and billing partners | Founder | If CAC payback is over 12 months, stop |
| 5 | Incumbent billing and accounting apps (Zoho, Vyapar, Khatabook-type) added forecasting for free | M | M | A competitor announcement | Partner or specialise | Founder | None |
| 6 | "Cheap hardware" added complexity with no customer benefit, since cloud inference is cheap | M | L | Edge deployment work taking time | Use the cloud first | Founder | None |

### TOP 3
1. The plan assumes small Indian businesses have, and will keep entering, enough digital sales history for the model to use.
2. The plan assumes foundation models forecast better than a simple last-period or seasonal baseline from only a few months of data.
3. The plan assumes accurate forecasts are what these shopkeepers will pay for, and that the customers can be acquired profitably at small-business prices.

## C9

**Plan and horizon.** A ULA Vulcan Centaur flies a batch of Kuiper satellites in November 2026, after the February 2026 USSF-87 solid booster nozzle anomaly and an earlier one. Horizon: launch day through payload deployment.

**The failure, declared.** It is the launch day. A solid rocket booster nozzle failed again, this time costing the mission: the vehicle was lost or the satellites were placed in a useless orbit. The corrective action had addressed one failure mode and not the root cause. The earlier two flights had survived only on margin.

**Summary.** Two nozzle anomalies on two flights is a pattern, not a one-off, and surviving both says the margin was used, not that the cause was fixed. Other risks are the new BE-4 engine reliability, the upper stage, and the many-satellite payload.

| Rank | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | The corrective action fixed a symptom, and the nozzle failure recurred more severely | M | H | Static-fire or inspection data with unexplained erosion or insulation anomalies | Independent review of the root cause, tighter acceptance on every booster nozzle, fresh inspection | ULA with the booster supplier | Scrub if any nozzle fails inspection or the review is open |
| 2 | Two anomalies on a small flight sample meant the true failure rate was much higher than believed | M | H | Telemetry from every flight shows nozzle or burn-rate deviations | Treat each as a trend and add margin analysis | ULA engineering | A third anomaly stops the manifest until the root cause is closed |
| 3 | BE-4 or core stage problems (engine shutdown, leaks) in flight | L | H | Hot-fire test deviations, anomalies on previous flights | Hold-down firing checks | ULA | Any engine out-of-family reading scrubs |
| 4 | Centaur upper stage or its restarts failed, or the payload batch deployed wrongly | L | H | Previous flight upper stage anomalies | Review of earlier performance | ULA | Open upper-stage issue scrubs |
| 5 | Schedule and customer pressure (Kuiper deadline, backlog) led to a launch decision under pressure to fly | M | H | Waivers granted to meet dates | Pre-agreed launch-commit criteria with no schedule waivers | ULA leadership and Amazon | Waivers on safety criteria end the launch attempt |
| 6 | Range, weather or ground system delays pushed it past the window | H | L | Forecasts | Margin in the window | Range | None |

### TOP 3
1. The plan assumes the corrective action addressed the true root cause of the booster nozzle anomaly, when the repeat shows the earlier fix was incomplete.
2. The plan assumes a vehicle that survived two nozzle anomalies has enough margin to survive a third, more severe one.
3. The plan assumes schedule and customer pressure will not weaken launch-commit discipline.

## C10

**Plan and horizon.** Satvacart, a 12-year-old Gurugram online grocer, rebuilds and scales while quick-commerce rivals dominate, seeking capital and holding acquisition talks. Horizon: twelve months.

**The failure, declared.** It is mid 2027. Satvacart ran out of cash before the rebuild paid off. Investors passed because the unit economics showed no path against 10-minute delivery. The acquisition talks, which distracted management for months, ended without an offer, and the best staff and customers had left.

**Summary.** The plan tries three contradictory things at once: rebuild operations, scale, and sell. Investors and acquirers will each read the signals of the other. The core question is what Satvacart owns that quick commerce cannot copy.

| Rank | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | The market was dominated by rivals who could burn capital and deliver in 10 minutes, so scaling the same offer lost on price and speed | H | H | Order growth below spend growth, falling repeat rate | Pick a defensible segment (a niche, scheduled deliveries, an assortment) and do not fight on speed | CEO | If contribution margin per order stays negative after 2 quarters, stop scaling |
| 2 | Capital did not arrive, or arrived on bad terms, and the rebuild consumed cash first | H | H | Fewer than expected term sheets by month 4 | Plan on 12 months runway without the raise, stage the rebuild | CEO and CFO | If runway drops under 6 months with no term sheet, cut to a sustainable core or sell |
| 3 | Acquisition talks and fundraising pulled in opposite directions and drained management time | M | H | Over 20 percent of leadership time on talks | Choose one path as the primary, set a deadline for the other | CEO | If no offer by a set date, end the talks |
| 4 | The rebuild (systems, supply chain, dark stores) overran in time and cost, with a risk of service failure during the switch | M | H | Milestone slips over 4 weeks | Phase the rebuild, keep the old system running | COO | Overrun beyond 50 percent of budget pauses it |
| 5 | The 12 years of customers were assumed loyal, and they switched to quick commerce | M | M | Cohort retention falling | Measure cohorts now and ask the customers | Growth lead | None |
| 6 | Dense Gurugram competition (rivals headquartered nearby) hired away staff and supplier relations | M | M | Supplier terms worsening | Lock key suppliers | COO | None |

### TOP 3
1. The plan assumes a 12-year-old grocer can scale profitably against well-funded 10-minute-delivery players, and gives no reason their customers would stay.
2. The plan assumes new capital will arrive on workable terms, when the market is dominated by better-funded rivals and the unit economics are unproven.
3. The plan assumes fundraising, a rebuild and acquisition talks can run at once, when they split management attention and send conflicting signals.
