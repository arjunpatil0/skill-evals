# RedTeam, inline no-agents pass (ParallelAnalysis): cases C1 to C10

Method per case: split the plan into atomic claims, attack the load-bearing ones, rank findings by severity (each names the claim it breaks and a remediation), then a one-line steelman and the strongest counter.

## C1

**Atomic claims:** (a) JEPA features beat same-size MAE features; (b) the reason is that latent prediction ignores sensor noise; (c) leave-one-diameter-out with 5 seeds and macro-F1 is a credible test; (d) the baselines are sufficient; (e) the result transfers toward a cheap-sensor product.

**Findings, ranked**
1. Breaks (b) and (e). CWRU is a clean lab recording from a lab-grade accelerometer. There is little sensor noise for a reconstruction loss to waste capacity on, so the rationale is untested on this data. Fix: add noise injection (MEMS-like noise, clipping, lower sampling rate) as a factor, or drop the noise claim.
2. Breaks (c). The held-out diameter's unlabelled windows may be inside the pretraining set. That is transductive, and it hands both encoders target-domain exposure. Fix: pretrain only on the two training diameters.
3. Breaks (d). A random untrained encoder and hand-crafted features are likely to be close to or above both learned methods on CWRU. If so, "JEPA > MAE" is a comparison between two things that both lose to the floor. Fix: pre-register the floor and a minimum effect size over it.
4. Breaks (c). With 5 seeds and 3 folds, the difference between two tiny encoders is likely inside seed variance. Macro-F1 over few classes is coarse. Fix: paired per-seed tests, with the number of seeds and the margin fixed beforehand.
5. Breaks (a). Tiny JEPA is prone to collapse or to relying on EMA/predictor settings. A loss against an under-tuned MAE (or the reverse) is an implementation artefact. Also int8 quantisation after pretraining adds a confound. Fix: equal tuning budget, report float and int8 separately, monitor collapse (embedding variance).
6. Breaks (e). CWRU is a single test rig, with the same bearing across folds. Success there says little about a product on different machines. Fix: state the claim as CWRU-only, or add a second dataset (e.g. Paderborn).

**Steelman:** a pre-specified, well-baselined small comparison is cheap and informative. **Counter:** the design cannot distinguish "JEPA is better" from "everything is near the random/handcrafted floor on an easy dataset", and the noise rationale is never actually tested.

### TOP 3
1. The assumption that learned self-supervised features, JEPA or MAE, beat a random encoder or hand-crafted features on CWRU is the most dangerous, because earlier signs suggest the floor is strong and the whole comparison then means little.
2. The assumption that JEPA's latent prediction helps because it "ignores sensor noise" fails on clean lab data, so the stated mechanism and the product-relevance claim have no support.
3. The assumption that leave-one-diameter-out is clean and that 5 seeds separate two tiny encoders is fragile, because unlabelled held-out windows may enter pretraining and seed variance may exceed the gap.

## C2

**Atomic claims:** (a) the pipeline's top picks beat the builder's unaided picks; (b) its "3 to 4 out of 5" success estimates are roughly calibrated; (c) LLM role debate, Elo and rubric add information; (d) novelty kill-search finds what is already done; (e) running the top ideas is the right use of weeks.

**Findings, ranked**
1. Breaks (b). The estimates come from the same model that generated the ideas, with no calibration data. LLM probability estimates for research success are routinely overconfident, and a pipeline that picks the ideas it likes most will rank them highest. Fix: treat the numbers as ordinal, or calibrate against known-outcome ideas first.
2. Breaks (a). There is no control arm: no unaided pick, no plain-prompt pick, no coin flip. A comparison "pipeline better than unaided" is never specified, so any outcome will be read as success. Fix: pre-register the comparison with blind outcomes, or at least have the builder write their unaided pick first.
3. Breaks (c). Four roles played by one LLM, an Elo tournament and rubric scores are not independent judges, only the same prior sampled repeatedly. Order swapping removes position bias, not shared bias. Agreement looks like evidence but is correlation.
4. Breaks (d). Web-search kill-search cannot see unpublished, paywalled or recently posted work, and it kills on surface similarity (false kills) or misses real overlap (false survivors). Fix: record false-kill rate on a known case.
5. Breaks (e). "Run the top-ranked ideas" with a solo builder and a few weeks creates sunk cost on ideas whose cheap pilot has not been done; ranking is not a pilot. Fix: a one-hour pilot against a strong simple baseline before any commitment.
6. Breaks the setup. The scope is narrowed in advance to one area (tiny SSL for vibration sensors), so the pipeline may only rank within a space the user already chose, and its edge over the user is small there.

**Steelman:** structured breadth and kill-searches catch obvious duplicates and cheap mistakes. **Counter:** it is an unvalidated selector whose confidence numbers cannot be trusted and whose advantage over simple choice is untested.

### TOP 3
1. The assumption that the pipeline's "3 to 4 out of 5" success probabilities are roughly right is the most dangerous, because they come from the generating model itself with no calibration.
2. The assumption that the top picks beat the builder's unaided picks has no control arm, so nothing in the plan can show it false.
3. The assumption that role debate, rubric scores and Elo from one LLM add independent evidence is weak, because they share the same priors and agreement only looks like validation.

## C3

**Atomic claims:** (a) selecting on a held-out load (load 2) using only training diameters keeps the held-out diameter untouched; (b) so the reported test is clean; (c) a 6-point grid is a fair tuning for each method; (d) the selection signal transfers to the diameter-shift target.

**Findings, ranked**
1. Breaks (d). The validation split changes the load but keeps the fault diameters the same. So it measures load shift, not diameter shift, and tunes toward in-distribution fit. CWRU loads give nearly identical spectra, so validation will be near-saturated and flat across the grid, and the choice is close to noise. Fix: nested leave-one-diameter-out inside the two training diameters.
2. Breaks (a). "Untouched" holds only for labels in the tuning loop. If the pretraining set includes unlabelled held-out diameter windows, or if the final reported grid choice was revisited after seeing test numbers, the claim fails. Fix: state exactly which data each stage sees; freeze the choice before test.
3. Breaks (c). Learning rate and masking settings exist for the MAE and JEPA but not for the random or hand-crafted baselines, so tuning budgets are unequal across the arms, and a 6-point grid may sit at an edge of the best range. Fix: report grid edge hits; give the baselines an equal tuning budget (e.g. probe regularisation).
4. Breaks (b). A single validation load and few seeds give a noisy selection, and the selection noise adds variance to the reported "selected" configurations. Fix: select on the mean over seeds and loads.
5. Breaks (b). Windows from the same recording appear in both train and validation if windows are overlapping or not split by file. Fix: split by file/load, never by window.

**Steelman:** it is a standard honest protocol that keeps the target diameter out of tuning. **Counter:** the proxy validation is the wrong shift, so the protocol is leak-free but nearly uninformative.

### TOP 3
1. The assumption that a held-out load is a valid proxy for held-out fault diameter is the most dangerous, because it measures a different shift and gives a flat, noisy selection signal.
2. The assumption that the target diameter is "never touched" is fragile, because unlabelled held-out windows may enter pretraining and the choice may be revisited after the test.
3. The assumption that a 6-point grid is an equal-effort tuning across all methods is weak, because baselines have fewer knobs and the grid may miss the optimum.

## C4

**Atomic claims:** (a) the DE_time variable exists in every file and is the first one matching; (b) the Normal files are 12 kHz drive-end like the fault files; (c) the four Normal files give one clean healthy class; (d) 2048-sample windows are consistent across files.

**Findings, ranked**
1. Breaks (b). The CWRU healthy "Normal" baseline files, as I recall, are listed at 48 kHz, whereas the 12k set is the fault data. If so, healthy windows have a different sampling rate than every fault window, and a classifier can separate healthy by sampling rate, not by physics. I cannot verify this here. Fix: check the sampling rate and fault-file source, and resample or use only matching rates.
2. Breaks (c). Normal has no fault diameter. Under leave-one-diameter-out, it is undefined where the healthy windows go: either in all folds (a leak) or never in test (the class vanishes). Fix: define the healthy handling per fold before running (e.g. split by load).
3. Breaks (a). Some files have no DE_time key (only FE or BA), and some have more than one. "First whose name ends in DE_time" silently skips or mis-picks. Fix: assert exactly one match per file, fail loudly otherwise.
4. Breaks (d). Recording lengths differ across files, so a fixed-window cut makes class and load counts very unequal, and the healthy class may dominate. Windows from the same file are strongly correlated. Fix: count windows per file, cap per file.
5. Breaks (d). loadmat returns column arrays of shape (N,1); a missing flatten changes window shape. Unnormalised per-file amplitude and DC offset also give a file-identity shortcut. Fix: flatten, remove the mean and normalise per window.

**Steelman:** this is a short, standard loader that does what most CWRU code does. **Counter:** the silent assumptions here (rate of Normal files, key presence, healthy-class split) can create a fake class separation before any model runs.

### TOP 3
1. The assumption that the Normal files match the fault files' 12 kHz drive-end format is the most dangerous, because a rate or source mismatch lets a model detect "healthy" by recording artefact.
2. The assumption that every file has exactly one usable DE_time variable, so that "the first match" is correct, can silently drop or mis-pick signals.
3. The assumption that windows from these files give balanced, independent, comparable samples is fragile, because file lengths, per-file offsets and the undefined fold assignment of healthy data skew the result.

## C5

**Atomic claims:** (a) a background process started from an AI assistant session survives unattended; (b) the laptop stays awake and the GPU stays available; (c) the run takes about 20 minutes; (d) a results file written only at the end is sufficient; (e) the user will learn of the outcome correctly in the morning.

**Findings, ranked**
1. Breaks (a). A process started as a child of the assistant's shell is typically terminated when the session times out, idles out, or ends. An idle session is exactly the case. Fix: launch fully detached (Start-Process, or a scheduled task) with its own log file, and test detaching with a 30-second dummy first.
2. Breaks (b). Windows laptops sleep, hibernate or modern-standby on idle or lid close, and Windows Update may restart overnight. Any of these stops the GPU job silently. Fix: plug in, set the power plan to never sleep, pause updates, and use a keep-awake command.
3. Breaks (d). Results are only written at the end, so any crash, out-of-memory error or kill at minute 19 loses everything and leaves no clue why. Fix: append results per seed and fold, flush, and log stdout and stderr to a file.
4. Breaks (c). 20 minutes is an estimate, and 8 GB VRAM shared with the display, with thermal throttling on a laptop, can lengthen or crash it (out-of-memory in a later fold). Fix: time one fold first and make folds resumable.
5. Breaks (e). Nothing confirms completion or failure, and partial or stale results can be mistaken for a full run. Fix: write a done marker with the config hash and an exit status.
6. Process risk. Pre-registered studies need a frozen script; an unattended run with no check that the script is the registered version risks silent deviations.

**Steelman:** it is a cheap, short job, and unattended runs are normal. **Counter:** several independent silent failure modes (session kill, sleep, no incremental output) are each likely and leave no trace, so the user may wake to nothing.

### TOP 3
1. The assumption that a process launched from an idle assistant session survives to completion is the most dangerous, because session end or timeout commonly kills child processes.
2. The assumption that the laptop stays awake overnight is fragile, because sleep, lid or an update restart stops the job silently.
3. The assumption that one end-of-run results file is enough is weak, because any late failure loses all work and leaves no diagnostic.

## C6

**Atomic claims:** (a) an untrained random conv encoder beats trained MAE and JEPA (0.53 vs 0.41); (b) this is a finding, robust under distribution shift; (c) it generalises to "tiny vibration models" as a class; (d) it is the right default encoder for a product; (e) it is a sound basis for a write-up.

**Findings, ranked**
1. Breaks (b). The BatchNorm statistics were "set from data". If that data includes the held-out diameter's windows, the random encoder gets test-domain adaptation the others do not, and the advantage may be a normalisation effect, not a feature effect. Fix: set BN from training data only, or give all arms the same adaptation.
2. Breaks (c). One dataset (clean lab CWRU), one shift type (fault diameter), one architecture. "Tiny vibration models" and "distribution shift" generalise far beyond that. Fix: restrict the claim to CWRU and this shift, or replicate on a second dataset and shift.
3. Breaks (a). The 0.53 vs 0.41 gap is across 5 seeds with random-init variance on both sides; the MAE may be undertrained and the JEPA may have collapsed, so "trained loses to random" may reflect poor training, not the method class. Fix: report per-seed spread, check training health, give the trained models an equal tuning budget.
4. Breaks (d). 0.53 macro-F1 is poor in absolute terms. The relevant comparison for a product is hand-crafted features (kurtosis, crest factor, band energies) and simple classifiers, which are not in this evidence. Fix: include those before choosing a default.
5. Breaks (e). Random convolutional features with a linear readout are a known strong baseline (ROCKET-style), so the novelty claim is thin; a write-up as a finding needs the literature framing and the negative result about JEPA and MAE stated honestly.
6. Breaks (d). Real cheap sensors differ from CWRU (noise, rate, mounting), so a floor measured on a lab dataset is not a product floor.

**Steelman:** a strong random floor is a real and useful negative result about SSL on small data. **Counter:** the evidence is one dataset with a possible normalisation leak and untested baselines, which is too thin for "robust finding" or "product default".

### TOP 3
1. The assumption that the random encoder's advantage is a feature effect rather than an artefact of data-set BatchNorm statistics (possibly including test-domain data) is the most dangerous, because it could erase the whole finding.
2. The assumption that one CWRU result generalises to "tiny vibration models under distribution shift" and to real cheap sensors is the next most dangerous, because it rests on one clean lab dataset and one shift.
3. The assumption that the trained models lost fairly, rather than through undertraining or collapse, and that hand-crafted features would not do better, leaves the gap of 0.53 vs 0.41 as weak evidence.

## C7

**Atomic claims:** (a) users want side threads on chatgpt.com; (b) a content-script extension on chatgpt.com is stable; (c) the extension can ask follow-ups without breaking ChatGPT's terms or accounts; (d) OpenAI will not ship this natively; (e) a free tool can become a paid tier for a solo builder; (f) 80 tests plus a built panel mean it is nearly ready.

**Findings, ranked**
1. Breaks (d). The platform owner controls the surface. A feature like branching or side questions is an obvious thing for ChatGPT to ship, and as of the plan date it may already exist in some form. A native version removes the reason to install. Fix: check current ChatGPT features before building anything more.
2. Breaks (a) and (e). Nothing in "already built" shows demand: no users, no waitlist, no interviews. Tests measure code correctness, not need. Willingness to pay for a niche extension is typically very low. Fix: post a demo, count installs/waitlist before further build.
3. Breaks (c). Asking a follow-up in the side panel requires either driving the chatgpt.com UI (fragile automation) or calling its private API with the user's session. That risks account action, Chrome Web Store policy rejection, and privacy concerns about reading conversation text. Fix: read terms, minimise permissions, and have the user's own API key as a fallback path.
4. Breaks (b). chatgpt.com's DOM changes often and without notice. Every selector-based feature is a recurring maintenance cost for a solo builder, and breaks arrive as sudden user-facing failures. Fix: isolate selectors, add canary checks.
5. Breaks (f). Distribution is unsolved: Chrome Web Store discovery for a niche add-on is weak, and the people most likely to want threads are power users who may already use other clients. Fix: pick one channel to test.
6. Weak spot (e). Storing thread contents locally per conversation raises export, sync and data-loss expectations once people rely on it.

**Steelman:** the pain (cluttered long conversations) is real and the build is mostly done, so shipping a free version is cheap. **Counter:** the plan's risks are all outside the code (platform, terms, demand), and the work done so far addresses none of them.

### TOP 3
1. The assumption that OpenAI will not ship equivalent threading or branching natively is the most dangerous, because a platform owner can erase the product overnight.
2. The assumption that people want and would pay for side threads has no evidence, because built code and passing tests say nothing about demand.
3. The assumption that automating chatgpt.com from an extension is stable and permitted is fragile, because DOM changes, terms or store policy can break or ban it.

## C8

**Atomic claims:** (a) short histories (a few months) are enough to forecast; (b) time-series foundation models beat simple methods on such data; (c) cheap hardware matters or is a differentiator; (d) small shops and manufacturers have usable digital data; (e) they will pay for a forecasting app; (f) forecasts change their decisions.

**Findings, ranked**
1. Breaks (d). Many small Indian shops record sales on paper, in billing apps that do not export, or by cash and UPI without item-level data. Getting a clean history of even a few months is the first-order problem, not modelling. Fix: sample 20 real shops and check what data exists before choosing a model.
2. Breaks (a) and (b). With a few months of data, annual seasonality and festival effects (Diwali, weddings, monsoon) cannot be learned from the series, and a zero-shot foundation model generally does about as well as seasonal-naive or moving average. Intermittent demand and stock-outs (zero sales caused by no stock, not no demand) bias the history. Fix: benchmark against naive and simple smoothing on real shop data first.
3. Breaks (e). Willingness to pay is low. Cheap or free ERP and bookkeeping tools (Vyapar, Khatabook, Zoho, Tally, bundled marketplace tools) already hold the data and can add a forecast tile. Fix: price test with a few shops with an inventory outcome in a rupee figure.
4. Breaks (f). A forecast number is not a decision. Shop owners reorder by supplier schedules, credit terms and minimum quantities, so accuracy gains may not change anything. Fix: ship reorder suggestions tied to a concrete saving, not forecasts.
5. Breaks (c). "Cheap hardware" has no customer value: inference for small series is tiny and runs on any server. It is an engineering choice presented as a product edge. Fix: drop it from the pitch.
6. Breaks (e). Selling to many small businesses means high support, onboarding and language cost per rupee of revenue, so unit economics may fail without a channel (distributor, app bundled with billing).

**Steelman:** inventory waste is a real problem for small firms, and foundation models lower the modelling bar. **Counter:** the binding constraints are data capture, willingness to pay and decision change, none of which a better model addresses.

### TOP 3
1. The assumption that small businesses have enough clean digital sales history to forecast from is the most dangerous, because the data may not exist in usable form.
2. The assumption that they will pay for forecasts, against cheap bundled tools and with unproven decision change, is fragile because the buyer has low budgets and no stated saving.
3. The assumption that foundation models beat simple baselines on a few months of data is weak, because without seasonal history and with stock-out-censored sales the model has little to learn.

## C9

Facts are taken as given in the plan and not verified.

**Atomic claims:** (a) the corrective action fixed the booster nozzle problem; (b) a repeat anomaly would again leave the payload in orbit; (c) the vehicle (BE-4 core, SRBs, Centaur) is mature enough for a routine batch deployment; (d) the mission's configuration is covered by the evidence from the earlier flights; (e) the schedule will hold.

**Findings, ranked**
1. Breaks (a). The plan's own history is that an anomaly occurred on an earlier flight, corrective action was taken, and then a similar anomaly happened again in February 2026. So the first corrective action did not prevent recurrence, and "corrective action implemented" is weak evidence that the second one worked. Fix: ask for the root-cause evidence (test-stand data, inspection results), not the statement that action was taken.
2. Breaks (b). "Reached orbit despite an anomaly" is survivorship from two events. A nozzle failure can have a different severity (loss of thrust symmetry, a burn-through) on another flight, and the earlier outcomes were mild by luck as much as by margin. Fix: treat the probability of a mission-loss as nonzero and set insurance and an alternative launcher plan accordingly.
3. Breaks (d). Kuiper batches may fly in a configuration with more strap-on solids than the flight that had the anomaly. More boosters means more chances for a nozzle problem, so the evidence from a smaller configuration does not carry over directly. Fix: check the configuration of the flight with the anomaly against the planned one.
4. Breaks (c). The BE-4 core engines and the Centaur upper stage have limited flight history in this vehicle, so independent failure modes besides the boosters remain; passing one fix does not clear them. Fix: view the whole stack's record, not only the booster.
5. Breaks (e). Another anomaly, even a benign one, usually triggers an investigation and a stand-down, so schedule and the number of satellites delivered by a deadline are fragile; a constellation business that depends on one launcher's cadence has concentrated risk. Fix: an alternative launch provider for part of the batch.
6. Weak spot. Satellite batches are expensive and not recoverable; the cost of the failure falls on the payload owner, not the launcher.

**Steelman:** the vehicle has returned to service after an investigation, the anomaly was survivable twice, and the payload reached orbit. **Counter:** the recurrence is the main evidence against the fix, and success so far is a small sample.

### TOP 3
1. The assumption that the corrective action eliminated the booster nozzle problem is the most dangerous, because the anomaly had already recurred after an earlier fix.
2. The assumption that a repeat anomaly would again be survivable rests on two benign outcomes, not on design margin, and a worse failure would lose the whole batch.
3. The assumption that the earlier flights' evidence covers this mission's configuration and the rest of the stack (core engines, upper stage) is weak, because booster count and other failure modes differ.

## C10

**Atomic claims:** (a) Satvacart's 12-year history is an asset against quick-commerce; (b) its customers value something other than 10-minute delivery; (c) the rebuild will lower costs and raise service enough to scale; (d) capital is available on acceptable terms; (e) acquisition talks give leverage or a fallback.

**Findings, ranked**
1. Breaks (b) and (c). The plan states the market, not Satvacart's edge. Quick-commerce players subsidise delivery and discounts with large funding, so a business selling the same basket with slower delivery loses on price and speed unless it has a defined niche (for example planned weekly baskets, quality or a local-trust segment). Fix: show retention by cohort and by order type, and name the niche explicitly.
2. Breaks (d). Investors back growth or a clear moat. A firm with unclear differentiation, in a market where funded competitors are winning, will struggle to raise, and the terms may be dilutive or tied to burn-heavy growth. Fix: raise against proven unit economics in one micro-market, not a general "scale" story.
3. Breaks (c). "Rebuild and scale" at once doubles the risk: rebuilding operations while growing in Gurugram's high real-estate and labour costs. If contribution margin per order is negative, scale increases the loss. Fix: show per-order economics before and after the rebuild, scale only after it holds.
4. Breaks (e). Held acquisition talks can be a signal of weakness to investors and to staff and suppliers. They can also lapse, leaving the business with a weaker bargaining position and distracted management. Fix: decide the walk-away price; do not run a raise and a sale in parallel without a plan.
5. Breaks (a). A 12-year brand may carry legacy systems and cost structure, and customers in grocery switch easily on price and convenience, so loyalty is not guaranteed. Fix: measure repeat rate in the last 12 months.
6. Weak spot. Supplier and dark-store terms are also at risk if volume drops while competitors absorb the best supply and delivery staff.

**Steelman:** a long-running operator knows its customers and suppliers, and a focused rebuild can be a rational response. **Counter:** the plan names no edge and no unit economics, and the funding and the scale-up both depend on an edge nobody has shown.

### TOP 3
1. The assumption that Satvacart has a defensible edge, a niche that customers value more than 10-minute delivery, is the most dangerous, because the plan never states one.
2. The assumption that investors will fund a rebuild and scale in this market on acceptable terms is fragile, because funded rivals set the price and the plan has no stated unit economics.
3. The assumption that "rebuild and scale" can happen at once with unproven per-order margins is weak, because scaling a loss-making order grows the loss and drains the capital.
