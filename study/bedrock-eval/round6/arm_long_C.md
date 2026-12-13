# Round 6, Cases C1 to C10: weakest assumptions

## C1

### Framing
The plan bets that a 50k-parameter JEPA encoder gives better fault-type features than a same-size MAE on CWRU under leave-one-fault-diameter-out (LODO). It then treats that as a credible step toward a cheap-sensor product. Several links in that chain are untested.

### Weakest assumptions
- **Latent prediction ignores noise, so it wins.** This is stated as the rationale, but it is a hypothesis. At 50k parameters, JEPA is prone to representation collapse or to learning trivial, slowly varying features. EMA targets, predictor capacity and masking design all matter, and none are specified. The MAE may do better simply because its loss cannot collapse.
- **A trained encoder beats a random one.** The plan lists a random encoder as a baseline, but it assumes the trained models will beat it. At this size, random conv features plus a linear probe are often strong. If the random encoder ties or wins, the claim "JEPA gives better features" has little meaning, because the comparison is JEPA against MAE and both may sit at the floor.
- **CWRU is informative about product readiness.** CWRU is a clean lab bench with seeded faults. Hand-crafted kurtosis, crest factor and band energies often do very well on it. Success there says little about cheap sensors, which have lower bandwidth, noise and mounting variance.
- **LODO with only three folds and 5 seeds can separate methods.** Three diameters give three folds. Seed variance on a 50k model plus fold heterogeneity (the largest fault is much easier) can swamp a small gap. Macro-F1 differences of a few points will not be significant.
- **Windows are independent.** Windows are cut from a handful of long recordings. Within the training diameters this inflates the probe's training fit, and any selection done on them is optimistic.
- **Quantisation is harmless.** Pretrain, then int8, then probe. Post-training quantisation of a tiny network with BatchNorm can shift features noticeably. If it is applied to only some methods, or applied after the probe, the comparison is confounded.
- **Label semantics are stable across diameters.** Ball faults are especially hard because the signal depends on the ball's position. Loads and fault locations (the 3, 6 and 12 o'clock outer-race positions) are mixed in unless the plan says otherwise.

### Table

| Assumption | Evidence in plan | Failure mode | Cheap check |
|---|---|---|---|
| JEPA beats MAE | Rationale only | Collapse, or both at the floor | Report the random-encoder and hand-crafted gaps first |
| Trained beats random | None | Random wins | Run the random baseline before any pretraining |
| CWRU transfers to product | Goal statement | Lab result only | State it as a CWRU-only claim |
| Enough statistical power | 5 seeds | Noise exceeds the gap | Pre-register a minimum effect size |

### Why it most likely fails
The most probable failure is that the three-way comparison comes out as random encoder at or above both trained models, with JEPA and MAE indistinguishable within seed noise. The plan has no pre-stated decision rule for that outcome, so the result could easily be over-read as "JEPA slightly better". The goal ("credible result toward a product") also makes a null finding feel like failure, which encourages post-hoc reframing.

### Cheapest fixes
1. Pre-register the success criterion: JEPA must beat both MAE and the random encoder by more than seed spread.
2. Report per-fold results, not just the mean.
3. Apply quantisation identically to all arms and report fp32 as well as int8.
4. Split windows by recording so that no recording is shared across probe train and test.

### TOP 3

1. The trained encoders may not beat the random encoder at all, which would make the JEPA versus MAE comparison meaningless.
2. Three folds and 5 seeds are too little statistical power to separate methods whose gap is a few macro-F1 points.
3. A CWRU-only result is assumed to say something about cheap sensors in a product, though bench data with seeded faults differs from field data.

---

## C2

### Framing
The plan uses an LLM-driven pipeline (literature scan, gap map, 20+ ideas, kill-searches, rubric scores, four-role debate, Elo tournament, stress test) to pick which idea a solo builder should spend weeks on. It expects the picks to be better than the builder's own and its probability estimates to be roughly right.

### Weakest assumptions
- **The pipeline's rankings carry real information.** Each stage is the same model grading its own output. Rubric scores, a debate played in four roles by one LLM, and an Elo tournament with order swapping all remove noise (position bias) but not shared bias. If the model likes a style of idea, every stage will agree, which looks like convergence but is correlated error.
- **"Better than unaided" is measurable.** The plan gives no comparison condition. Without a blind arm (a plain prompt, or the builder's own shortlist), nothing can show the pipeline adds value. The surrounding evidence in this project points the other way: plain prompts matched the more elaborate arms.
- **Probability estimates of 3 to 4 out of 5 are roughly calibrated.** LLM-stated success probabilities for research ideas are typically inflated and cluster in a narrow range. They are not backed by a base rate. The right prior for "a solo builder's novel idea produces a positive result" is much lower. Ideas that survive a kill-search are also the ones whose failure modes were not searched for.
- **Novelty kill-searches find what kills ideas.** They find prior art. They do not find that an idea fails empirically. Most ideas in this area die on the test, not on prior art, so the filter removes the wrong thing.
- **Web search coverage is adequate.** Searches miss paywalled, very recent and very obscure work, and the model may read "no results" as "novel".
- **Running the top ideas is informative about the pipeline.** With one builder and a few ideas, outcomes are too few to validate the pipeline, and the builder is invested in the result.
- **Cost and time are small.** The pipeline consumes the builder's attention, and the stages produce long outputs that read as rigour.

### Table

| Assumption | Failure mode | Cheap check |
|---|---|---|
| Rankings informative | Correlated self-grading | Blind comparison against a plain prompt |
| Beats unaided picks | No control arm | Have the builder rank ideas before seeing the output |
| 3-4/5 calibrated | Optimistic, narrow range | Discount to a stated base rate |
| Kill-search is the right filter | Ideas die empirically | Run a one-hour pilot for each finalist |

### Why it most likely fails
The pipeline's top ideas will look confident and well argued, but the builder will pay weeks for them without evidence that the ranking beats a coin flip among the finalists. The probability numbers will then be treated as risk estimates when they are rhetoric.

### Cheapest fixes
1. Rank blind first, and log the builder's own top three.
2. Replace the stated probabilities with a base rate.
3. Pilot the top three for an hour each against a simple baseline before committing weeks.

### TOP 3

1. The pipeline's rankings are assumed to carry information, but every stage is the same model grading its own output, so agreement is correlated error.
2. The 3 to 4 out of 5 success estimates are assumed roughly calibrated, though LLM-stated probabilities for research ideas are inflated and have no base rate behind them.
3. Better than the builder's unaided picks is assumed with no blind control arm, and the kill-searches test for prior art, not for the empirical failure that kills most ideas.

---

## C3

### Framing
Hyperparameters (learning rate, masking settings) for each method are picked from a 6-point grid. Selection uses validation on a held-out operating load (load 2), restricted to the training fault diameters. The claim is that the held-out diameter is never touched.

### Weakest assumptions
- **Held-out load validation predicts held-out diameter performance.** The plan's real generalisation axis is fault diameter, but it tunes on load shift. The two shifts differ: load changes shaft speed and amplitude, diameter changes fault signature and energy. A configuration that is best across loads can be worst across diameters, so the selection signal may be nearly irrelevant to the test.
- **"Never touched" is true in practice.** It holds only if the pretraining set excludes held-out-diameter windows, and the plan does not say so. If the self-supervised pretraining uses all unlabelled windows (natural, since they are unlabelled), the test diameter is touched at pretraining. Likewise normalisation statistics, BatchNorm statistics and the probe's standardisation need to be computed from training diameters only. Load 2 data from the training diameters is also reused later, if the final model is refit on all loads.
- **Equal tuning effort is fair.** Each method gets 6 points, but the methods have different sensitivity. JEPA, with its EMA and predictor settings, tends to be more fragile than MAE. A 6-point grid on learning rate and masking can sit entirely outside JEPA's good region while landing inside MAE's, which biases the comparison. The random-encoder and hand-crafted baselines are not tuned at all.
- **Validation differences exceed noise.** If the validation scores of the six points are within seed variance, the argmax is a coin flip, and the "selected" configuration is chosen by noise. With few seeds, the selection may be unstable across the 5 evaluation seeds.
- **Labels are used for selection, which is fine, but the validation load has different class balance.** Macro-F1 on one load may be dominated by one class.
- **The grid contains a good setting.** Edge-of-grid winners mean the optimum was missed.

### Table

| Assumption | Failure mode | Cheap check |
|---|---|---|
| Load-2 validation predicts diameter transfer | Wrong shift axis | Compare ranking on load 2 against ranking on an inner diameter split |
| Held-out diameter untouched | Pretraining or statistics leak | Audit every fit step for test-diameter data |
| Fair 6-point grid | Grid misses the JEPA region | Report the winner's grid position, and widen if on an edge |
| Selection beats noise | Argmax on noise | Report the validation spread across seeds |

### Why it most likely fails
The most likely failure is a quiet leak or mismatch, not an obvious error: the validation signal is weakly related to the target shift, so the tuning adds little, and any pretraining on unlabelled test-diameter windows makes the "never touched" statement false. The reported gap between methods would then reflect tuning asymmetry rather than a method difference.

### Cheapest fixes
Hold the test diameter out of all unlabelled pretraining, give each method an identical budget with seeds, and state the selection rule before looking at test.

### TOP 3

1. Validation on a held-out load is assumed to predict transfer to a held-out fault diameter, but these are different shifts.
2. The held-out diameter is assumed untouched, though unlabelled pretraining, normalisation or BatchNorm statistics may include its windows.
3. Six grid points per method are assumed to be a fair, noise-resistant search, though JEPA may be fragile outside the grid and the argmax may be chosen by seed noise.

---

## C4

### Framing
The plan loads CWRU 12 kHz drive-end `.mat` files with scipy `loadmat`, takes the first variable ending in `DE_time`, and cuts 2048-sample windows. It includes the fault files and four Normal files (one per load).

### Weakest assumptions
- **"First variable ending in DE_time" is unique and correct.** `loadmat` returns a dict that also holds `__header__`, `__version__` and `__globals__`, and each file holds several arrays (DE, FE, BA, RPM). Ordering relies on dict insertion, which follows file order. If a file has no DE_time array (a few CWRU files are known to lack one of the channels) the code will either crash or, worse, take a different variable by a looser match. A silent wrong pick yields plausible-looking noise.
- **Every file carries the same sampling rate and meaning.** The plan says 12 kHz drive-end, but CWRU also has 48 kHz data and the naming of normal baseline files differs from fault files. If Normal files are at a different rate or length, healthy windows differ from faulty ones in a way unrelated to faults, and a classifier can separate them by length or rate artefacts.
- **Healthy class is balanced and independent.** Four Normal files, each about 240k samples, give many windows that are all from four recordings, while fault classes come from many shorter files. Class balance across folds and across diameters is unspecified. The Normal class has no fault diameter, so under leave-one-diameter-out it is either always in training (a free class) or in both train and test. Either distorts macro-F1.
- **Labels come from file names.** The plan does not say how file to label mapping is done. CWRU file numbers do not follow a tidy pattern, and ball, inner-race and outer-race files at three outer-race positions need hand mapping. A single mislabelled file in a lookup table is invisible downstream.
- **2048-sample windows are independent samples.** Consecutive windows from the same recording are highly correlated. If any random window-level split happens anywhere (probe validation, early stopping), the recording leaks across splits.
- **Overlap and normalisation are unspecified.** Per-file z-scoring would erase amplitude cues that distinguish diameters; none at all leaves load-dependent scale.

### Table

| Assumption | Failure mode | Cheap check |
|---|---|---|
| First DE_time key is the right array | Missing or ambiguous key | Assert exactly one match per file, print lengths |
| All files 12 kHz, same scale | Rate or length artefact | Log sample counts and per-file RMS |
| Normal class handled consistently | Leakage or imbalance | Count windows per class per fold |
| File-to-label mapping right | Silent mislabel | Print the mapping and spot-check against the CWRU table |

### Why it most likely fails
Not with a crash. The risk is a silent data error that produces a plausible number: a wrong channel for one file, or Normal windows distinguishable by recording artefacts, inflating every method equally and hiding differences between them.

### Cheapest fixes
Assert one key per file, assert window counts and sampling lengths, hard-code the label table from the CWRU index, split by recording, and plot one window per class as a sanity check.

### TOP 3

1. Taking the first variable ending in DE_time is assumed to pick the right array in every file, and a wrong or missing pick would fail silently.
2. The Normal class is assumed to fit a leave-one-diameter-out design, though it has no diameter and comes from only four long recordings with possible rate or length artefacts.
3. File-to-label mapping and window independence are assumed fine, though one mislabelled file or windows shared across splits would inflate every method.

---

## C5

### Framing
A roughly 20-minute GPU job (5 seeds, 2 methods, several folds) is launched as a background process from an AI coding assistant session on a Windows 11 laptop (16 GB RAM, RTX 4070 8 GB) while the user sleeps. The results file is written at the end.

### Weakest assumptions
- **The process survives the session.** Background processes launched by a coding-assistant tool are often children of the session shell. If the session times out, the tool ends, or the terminal closes, the child may be killed. "Session sits idle" is not the same as "process is protected".
- **The laptop stays awake.** Windows laptops sleep or hibernate on idle by default, especially on battery. Sleep suspends the process (or, with modern standby, throttles it hard). A 20-minute run can become many hours, or stop altogether. Windows Update restarts, thermal throttling and power-plan changes add risk.
- **Nothing is written until the end.** One crash at minute 19, an out-of-memory error on the 8 GB card, or a single NaN loses everything. No checkpoints, no per-fold results and no log mean there is no partial result and no diagnosis.
- **The 20-minute estimate is right.** It likely comes from a smaller pilot. Several folds multiply by seeds and methods, and the first run often includes compile and cache warm-up. Memory use may grow with data loading (16 GB RAM) and fragment GPU memory across seeds if the same process loops without freeing.
- **Nobody is watching, so any ambiguity goes unanswered.** An unattended run cannot be paused for a dependency prompt, a firewall dialog, or a Windows pop-up that blocks the console.
- **A pre-registered study can be run only once.** If it fails for an infrastructure reason and gets rerun with a tweak, the pre-registration's value drops. The study's integrity depends on the first run completing.
- **Output buffering.** Python stdout is buffered when redirected, so even a log can look empty.

### Table

| Assumption | Failure mode | Cheap check |
|---|---|---|
| Process outlives session | Child killed with the tool | Launch detached (new process group), then close and reopen the session as a test |
| Machine stays awake | Sleep or update restart | Set power plan to never sleep and plug in AC |
| Results at end only | Total loss on crash | Write per-fold results and a log as it goes |
| 20-minute estimate | Overrun or OOM | Time one fold and extrapolate |

### Why it most likely fails
The most likely result is that the user wakes to no results file, with no log explaining why, because the machine slept or the child process was killed with the session. Since the run is pre-registered, a second attempt costs credibility.

### Cheapest fixes
Run a one-fold dry run, append results per fold with flush, run detached with output redirected to a log with `-u`, disable sleep for the duration, and make the script resumable.

### TOP 3

1. The laptop is assumed to stay awake for the whole run, though Windows sleep, updates or throttling can suspend it.
2. The background process is assumed to outlive the idle assistant session, though it may be killed with the session.
3. Writing results only at the end is assumed safe, though any crash, out-of-memory error or NaN loses everything with no log.

---

## C6

### Framing
Earlier CWRU tests (LODO, 5 seeds) found an untrained random conv encoder with a linear probe beat a trained MAE (0.53 vs 0.41 macro-F1) and a JEPA encoder. BatchNorm statistics were set from data. The plan treats "random conv features are a strong, robust floor for tiny vibration models under distribution shift" as a finding, then makes it the core of a write-up and the default product encoder.

### Weakest assumptions
- **The result generalises beyond this setup.** It comes from one dataset, one shift type (fault diameter), one tiny architecture and 5 seeds. "Under distribution shift" in general is a much wider claim than "on CWRU LODO".
- **The trained baselines were properly trained.** Trained models losing to random ones is as often a sign of weak training (short schedules, untuned masking, collapse) as of a real property of random features. If the trained arms were undertrained, the finding is about the training, not about random encoders. Absent a tuned strong baseline, the claim "strong floor" confuses "weak competitors" with "strong random".
- **BatchNorm set from data is clean.** If those statistics were computed on data that included the held-out diameter, the random encoder received a transductive adaptation that the trained arms did not. Even with training data only, this is a form of fitting that the label "untrained" hides. It may be doing the real work.
- **0.53 is a "strong" floor.** Macro-F1 of 0.53 on a fault classification task is poor in absolute terms. A product built on it would misclassify about half the faults. "Beats a bad baseline" does not mean "good enough to ship".
- **Random features are robust.** Robustness was not tested. Random init varies by seed, and the spread across seeds, the sensitivity to the kernel sizes, width and BN choice are unknown. Different random seeds can give different features and sometimes very different F1.
- **A hand-crafted feature baseline is absent.** If kurtosis, crest factor and band energies reach the same level, the finding is that simple features suffice, which is a different story.
- **Product transfer.** Cheap sensors differ in rate, noise and mounting, so a CWRU-tuned random architecture may not carry over.

### Table

| Assumption | Failure mode | Cheap check |
|---|---|---|
| Finding generalises | One dataset, one shift | Replicate on a second dataset (e.g. Paderborn, MFPT) |
| Trained arms fair | Undertrained baselines | Tune MAE and JEPA properly and re-run |
| BN stats clean | Transductive leak | Recompute from training diameters only |
| 0.53 is product-grade | Too low | Compare with hand-crafted features and an absolute target |

### Why it most likely fails
The write-up will be attacked on exactly one point: that the trained baselines were not given a fair chance, so the result is "our training was weak". The product plan fails separately on absolute accuracy.

### Cheapest fixes
Phrase the claim narrowly ("on CWRU LODO, our trained arms did not beat random"), add the hand-crafted baseline, report seed spread of the random encoder, and replicate on another dataset before calling it a finding or a product default.

### TOP 3

1. The trained baselines are assumed to have been given a fair chance, though undertrained MAE and JEPA would make random features look strong by default.
2. A narrow CWRU leave-one-diameter-out result is assumed to generalise to distribution shift in general and to a product, from one dataset and 5 seeds.
3. BatchNorm statistics set from data are assumed clean, though they may include held-out data and quietly act as fitting, and 0.53 macro-F1 is too low to ship.

---

## C7

### Framing
ThreadLens is a Chrome MV3 extension that adds Discord-style side threads to chatgpt.com: select text, open a side panel, ask a follow-up, with per-conversation storage. A solo builder, free first, paid later. The panel, selection button, storage and 80 tests are already built.

### Weakest assumptions
- **Users want this and a platform will not provide it.** OpenAI ships features in this area quickly (branching conversations, projects, canvas). A native side-thread or selection-follow-up feature would remove the whole reason to exist. The builder has no moat if the host adds it.
- **The host page structure is stable.** The extension depends on chatgpt.com's DOM to locate answer text, selection ranges and conversation identity. That markup changes without notice and is heavily obfuscated and A/B tested. Each change can break selection and storage. The 80 tests exercise the builder's code, probably against fixtures, so they say little about whether it works on the live site.
- **The follow-up needs a model call, and the plan does not say how.** Options are the user's logged-in session (fragile, possibly against terms of service and likely to be blocked by anti-automation), the user's own API key (a friction cliff for ordinary users), or a paid backend (a cost the free tier must carry). Each is a serious risk, and none is addressed.
- **Demand is validated.** The plan lists only what has been built, not who asked for it. No users, no waitlist and no evidence that the problem (cluttered conversation) is painful enough to install an extension.
- **Chrome Web Store review and policy.** Extensions that read content from another company's site and send it elsewhere draw scrutiny on permissions and privacy. Reviews can delay or reject.
- **Willingness to pay later.** Power users who want this are a small group, and the "paid tier" is speculative.
- **Building before testing demand is cheap.** The sunk cost is already considerable and creates pressure to continue.

### Table

| Assumption | Failure mode | Cheap check |
|---|---|---|
| Not replicated natively | OpenAI ships it | Search release notes; watch for branching features |
| DOM stable | Breakage each release | Run a smoke test on the live site daily |
| Follow-up mechanism works | ToS, cost or friction | Decide the model-access path first |
| Real demand | No users | Show a 30-second demo to 10 heavy ChatGPT users |

### Why it most likely fails
Either the platform ships a native equivalent, or the follow-up mechanism has no sustainable, allowed path, so the finished panel has nothing behind it. Both are about the product's premise, which the 80 tests never touch.

### Cheapest fixes
Before more code, decide and prove the model-access path, check what ChatGPT already offers, and get ten real users to say they would install it. Treat the sunk build as sunk.

### TOP 3

1. The follow-up is assumed to have a sustainable, permitted way to call a model, though a logged-in session, user API keys and a paid backend each have serious problems.
2. The host platform is assumed not to ship a native equivalent, though OpenAI adds conversation features quickly.
3. The chatgpt.com DOM is assumed stable and demand assumed real, though the 80 tests exercise only the builder's own code and no users are cited.

---

## C8

### Framing
A product for small Indian businesses (shops, small manufacturers) that forecasts demand and sales from histories of a few months, using modern time-series foundation models on cheap hardware, sold as a simple app.

### Weakest assumptions
- **The data exists in usable form.** Many small shops keep paper ledgers, WhatsApp messages or inconsistent Excel files. Point-of-sale data is rare, and the effort to get clean daily SKU-level histories falls on the customer. Without easy ingestion the product has no input, regardless of model quality.
- **A few months of history can be forecast well.** A few months cannot reveal annual seasonality, and in India festivals (Diwali, Eid, weddings) and monsoon cycles dominate demand. A foundation model's zero-shot forecast on short, intermittent, noisy series often fails to beat a seasonal-naive or moving-average baseline. The gain over a simple method may be negligible.
- **Sales are demand.** Recorded sales are censored by stockouts, price changes and credit sales. A forecast of past sales reproduces past stockouts.
- **Better forecasts change decisions.** A shopkeeper who orders by habit and supplier schedules may not act on a forecast. Forecast accuracy is not the buyer's problem. Cash, credit and supplier terms are, and the product does not address them.
- **Cheap hardware matters.** Inference for these models on small series is cheap in the cloud. Edge deployment adds engineering cost for a constraint customers do not feel, and may be a technology looking for a use.
- **Willingness to pay and distribution.** Small businesses spend little on software, churn quickly, and are reached through costly field sales or channel partners. Existing tools (Khatabook, Vyapar, Zoho, Tally-linked services, marketplace seller dashboards) already hold the customer and the data and could add forecasting.
- **"Simple app" is simple.** Language, literacy, connectivity and trust all complicate delivery.

### Table

| Assumption | Failure mode | Cheap check |
|---|---|---|
| Clean history available | Ledgers, no POS | Ask 10 shops for 3 months of data and see what arrives |
| Foundation model adds accuracy | No gain over naive | Backtest against seasonal-naive and moving average |
| Forecast changes decisions | Habit-driven ordering | Interview on how the last order was decided |
| Customers will pay | Low ARPU, high churn | Ask for a small paid pilot before building |

### Why it most likely fails
The forecasting step is probably not the bottleneck, and likely not much better than a moving average at this data length. The product dies on data capture, willingness to pay and distribution.

### Cheapest fixes
Backtest on public retail data truncated to a few months against naive baselines, collect real shop data from ten owners before any build, and pick the one decision (reorder quantity for a short list of items) the forecast must improve.

### TOP 3

1. Small shops are assumed to have clean, digital sales histories, though many keep paper ledgers or messy files and data capture is the real bottleneck.
2. A few months of history is assumed enough for a foundation model to beat naive baselines, though festival seasonality cannot be seen and zero-shot gains on short noisy series are often negligible.
3. Customers are assumed to pay for forecasts and act on them, though ordering is habit and cash driven and existing business apps hold the customer.

---

## C9

### Framing
In November 2026 ULA flies a Vulcan Centaur with a batch of Amazon Kuiper satellites. The background is that in February 2026 USSF-87 had a solid rocket booster (SRB) nozzle anomaly but still reached orbit, a similar anomaly occurred earlier, and ULA investigated, fixed and returned Vulcan to service.

### Weakest assumptions
- **The corrective action actually fixed the cause.** The anomaly occurred twice (once earlier, and again in February 2026). The first fix was therefore insufficient, or the root cause was misidentified. "Investigated and implemented corrective action" was already stated once and failed once. A third occurrence is the central risk, and the next anomaly may not be survivable. In both cases the vehicle reached orbit, which shows margin, not a fix.
- **The mission can absorb a booster anomaly.** Survival depended on performance margin and the payload and orbit. A heavier Kuiper batch on a configuration with more solids (the six-booster variant) has less margin, and a nozzle failure there matters more.
- **Return to service means the schedule holds.** Vulcan's flight rate has run well below plan, with a government-mission backlog. Kuiper launches compete for the same pad, vehicles and range with national security missions, which take priority. A November date is probably not firm.
- **Dependencies are ready.** The satellites, dispenser, the supply of BE-4 engines (shared with Blue Origin's own needs), solid boosters and Centaur must all be available together. Any one slipping moves the date.
- **The upstream constraints are unchanged.** Amazon faces regulatory deadlines for deploying half its constellation, and has switched or added launch providers. A pressure to launch can shift how much risk is tolerated, and the manifest could change.
- **Weather and range.** Florida weather in November, range conflicts and scrubs are routine, so "launches in November" may mean December.
- **The description is complete.** The vehicle summary (two BE-4s, solids, Centaur) omits the configuration, and the exact SRB supplier's changes that matter.

### Table

| Assumption | Failure mode | Cheap check |
|---|---|---|
| Fix is effective | Third anomaly, with less margin | Read the investigation findings and whether the cause was reproduced on the ground |
| Schedule holds | Slips behind national-security missions | Check the manifest and the pad turnaround history |
| Payload tolerates anomaly | Mission loss on a heavy batch | Check the margin on the planned configuration |
| Hardware ready | Supply bottleneck | Check engine and booster deliveries |

### Why it most likely fails
Two failures are plausible: the launch slips past November, which is the most likely, and a recurrence of the nozzle anomaly, which is the most damaging. The plan's reassurance (returned to service) rests on a corrective action that has already failed once to prevent recurrence.

### Cheapest fixes
Treat the date as a range, check how the root cause was verified (ground testing, design change, inspection), and price in a loss scenario for the satellites.

### TOP 3

1. The corrective action is assumed to have fixed the SRB nozzle problem, though the anomaly has already recurred once after an earlier fix.
2. A November launch date is assumed to hold, though Vulcan's cadence is low, national security missions take priority, and weather and range scrubs are routine.
3. The mission is assumed able to absorb another booster anomaly, though survival so far showed margin, which a heavier Kuiper configuration may lack.

---

## C10

### Framing
Satvacart, an online grocery business in Gurugram with 12 years of operation, plans to rebuild and scale operations in a market now dominated by well-funded quick-commerce players offering 10-minute delivery. It is seeking new capital and has held acquisition talks.

### Weakest assumptions
- **Twelve years of operation is an asset in this market.** Longevity matters only if it brings loyal customers, supply relationships or a differentiated product. Quick-commerce players compete on speed, assortment and deep discounts, and customers switch freely. A brand that survived the slower era may carry no advantage against dark-store delivery.
- **Scaling is possible without matching quick-commerce economics.** The incumbents spend heavily on dark stores, discounts and logistics, funded by large capital pools. A smaller player must either fund the same cash burn or compete on a niche (quality, specific products, trust) that the plan does not name. "Rebuild and scale" lacks a stated differentiator.
- **Capital will arrive in time.** Investors are cautious on grocery and quick commerce, where margins are thin and capital intensity high. A small company seeking funds against giants, with a restructuring story, faces a long raise. If runway is short, the raise has to close before cash runs out.
- **Fundraising and acquisition talks reinforce each other.** Running both is meant to create leverage. In practice, an acquisition process can signal weakness, lower the valuation, distract management and unsettle staff, suppliers and customers. A potential acquirer may wait for distress. Leaks can hurt supplier credit.
- **"Rebuild" is cheap and fast.** Rebuilding operations (systems, sourcing, delivery) while serving existing customers takes management time that a small team lacks, and any service degradation during the rebuild drives customers to competitors.
- **The unit economics work at scale.** Nothing in the plan shows contribution margin per order, delivery cost or repeat rate. Growth with negative unit economics only enlarges the loss.
- **Delivery speed is not the point.** The plan implicitly assumes enough customers still prefer scheduled or planned grocery delivery over 10-minute delivery, with no data given.

### Table

| Assumption | Failure mode | Cheap check |
|---|---|---|
| Brand age is an advantage | No moat against speed | Measure repeat rate and share of wallet |
| Can scale against heavily funded rivals | Cash burn mismatch | Compute contribution margin per order |
| Capital arrives in time | Runway ends first | Build a cash runway model with a no-raise case |
| Dual track helps | Talks signal weakness | Set the walk-away price before talks |

### Why it most likely fails
The business is trying to scale in a segment where the winning model requires capital and density it does not have, while relying on external capital that is uncertain and on talks that may weaken its position. Without a stated niche, the likely outcome is a sale at a low price or a wind-down.

### Cheapest fixes
Name the customer segment that still prefers it, prove positive contribution margin per order in one micro-market, and model runway under no new funding.

### TOP 3

1. Scaling is assumed possible against heavily funded quick-commerce rivals with no stated niche or proven unit economics, so growth would only enlarge losses.
2. New capital is assumed to arrive before runway ends, though investors are cautious on grocery and the raise may be long.
3. Running fundraising and acquisition talks together is assumed to add leverage, though it can signal weakness, lower the price and unsettle suppliers and staff.
