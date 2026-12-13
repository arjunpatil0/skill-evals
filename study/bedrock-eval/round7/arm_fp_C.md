# First Principles analysis, cases C1 to C10

## C1
## First Principles Analysis: tiny JEPA vs MAE on CWRU

### Deconstruction
- **Irreducible job**: produce a frozen representation that separates fault types on a fault size the encoder never saw, cheaply enough for a sensor.
- **Parts**: 12 kHz vibration windows; 50k-param encoder; SSL objective (JEPA vs MAE); int8 quantisation; linear probe; LODO split; 5 seeds; macro-F1; 3 baselines.
- **Actual values**: CWRU has few distinct physical setups (3 sizes x 4 loads x 3 fault types, a handful of files per cell). Windows from one file are near-duplicates, so the effective sample is tens of files, not thousands of windows. 5 seeds measure training noise, not sampling noise over fault sizes.

### Constraint classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Vibration is a 1-D signal with fault-frequency structure | Hard | physics of bearings | Hand features and spectra may already capture it |
| Held-out fault size shifts the distribution | Hard (data fact) | amplitude and spectrum change with fault diameter | Only 3 folds; each fold is one size |
| "Latent prediction ignores sensor noise" | Assumption | Not tested; CWRU is a clean lab recording, little sensor noise | Remove it and the rationale for JEPA vanishes |
| JEPA better than MAE at 50k params | Assumption | The claim under test | Untrained random encoder may match both |
| 8 GB GPU limit | Soft | machine choice | Not binding for 50k params |
| int8 quantisation | Soft | product goal | May change features; confounds the comparison unless applied to all |
| "Credible result toward a product" | Assumption | CWRU is a benchmark, not a deployment | Cheap sensor, other machines, other noise are untested |
| Frozen linear probe measures "feature quality" | Assumption | One readout among many | Probe may reward linear separability of amplitude only |

### Reconstruction
- **Fundamental truths**: a result is only as strong as the number of independent physical setups; a representation must beat trivial features to matter.
- **Optimal solution**: lead with the baselines (random encoder, hand features) as the bar; report per-fold results with file-level confidence intervals; add a second dataset or injected-noise test to check the noise rationale; apply int8 to all arms.
- **Form vs function**: the function is "robust fault features on a cheap sensor", not "JEPA wins".

### Key Insight
The plan assumes the objective (JEPA vs MAE) is the thing that matters, when the data (few setups, no real noise) and the trivial baselines may decide the outcome.

### TOP 3
1. A JEPA advantage is assumed to exist at 50k parameters on clean CWRU, but a random encoder or hand-crafted features may match or beat both trained methods, so the main comparison could be a null.
2. The "ignores sensor noise" rationale is assumed, but CWRU contains little sensor noise, so the mechanism being credited is never exercised and the result will not transfer to a cheap sensor.
3. Three folds and near-duplicate windows from few files are assumed to give a credible statistical result, but the effective sample size is tiny and 5 seeds do not cover it.

## C2
## First Principles Analysis: idea-forge to pick a research idea

### Deconstruction
- **Irreducible job**: raise the expected value of the builder's next weeks of work above what unaided choice gives.
- **Parts**: web literature scan, gap map, 20+ ideas, novelty search, rubric, LLM role debate, Elo, premise test, then execution.
- **Actual values**: every stage is the same LLM (or the same web index) rereading itself. The only external information is the search and the experiment. Stages 5-7 add ranking noise but no new evidence. The "3 to 4 out of 5" probabilities are LLM-generated, not measured.

### Constraint classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Only an experiment tells whether an idea works | Hard | empirical science | Ranking cannot replace testing |
| Builder has weeks, solo | Soft/Hard | time is real | Limits how many ideas can be tried |
| Pipeline picks beat unaided picks | Assumption | No evidence given; no baseline comparison | Compare to plain prompt or builder's own choice |
| LLM probability estimates are calibrated | Assumption | LLMs are typically overconfident | Check against known outcomes |
| Debate in four roles adds information | Assumption | Same model, same priors | Roles may add rhetoric, not facts |
| Elo with order swap removes bias | Assumption | Fixes position bias only, not shared model bias | Correlated judge error remains |
| Novelty kill-search finds what is taken | Assumption | Web search misses much of the literature | False kills and false passes |
| Popular-seeming gaps are real gaps | Assumption | Unabandoned for reasons unknown | Gap may be a dead end |

### Reconstruction
- **Fundamental truths**: ideas are decided by experiments; cheap pilots against simple baselines are the real signal.
- **Optimal solution**: generate few ideas, run one-hour pilots on each, rank by pilot result, treat LLM scores only as a tie-breaker; log predicted vs actual to calibrate.
- **Form vs function**: optimize for information gained per hour, not pipeline sophistication.

### Key Insight
The assumption that more LLM-judging stages produce evidence, when only pilots and external facts do.

### TOP 3
1. The pipeline's top picks are assumed to be better than the builder's unaided picks, but nothing supports this and the stages are largely one model agreeing with itself.
2. The 3-4 out of 5 success estimates are assumed to be roughly right, but LLM-generated probabilities are uncalibrated and likely inflated.
3. The novelty kill-search is assumed to reliably remove taken or dead ideas, but web search can miss prior work and wrongly kill good ideas, so the filter can fail both ways.

## C3
## First Principles Analysis: tuning on a held-out load

### Deconstruction
- **Irreducible job**: choose hyperparameters without information about the test fault diameter.
- **Parts**: 6-point grid; validation on load 2 within training diameters; test on held-out diameter.
- **Actual values**: validation data is the same fault sizes, same machine, different load. It measures load shift, not fault-size shift. The test is a different shift.

### Constraint classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| No test-fold labels in tuning | Hard (for validity) | information leak | Plan satisfies this at label level |
| Held-out diameter "never touched" | Assumption | Leak can come through the data pipeline: normalisation stats, BatchNorm, pretraining on all unlabelled windows | Check whether pretraining sees the test diameter |
| Load-2 validation predicts diameter generalisation | Assumption | Different shift type | The best config under load shift may be worst under size shift |
| Same grid size for every method | Soft | Fair only if grids are equally good | Methods differ in sensitivity |
| 6 points is enough | Assumption | Coarse | Could leave one method poorly tuned |
| Same load appears in both train and validation files | Assumption of independence | Same recordings across loads share the same fault geometry | Near-leak between train and validation |

### Reconstruction
- **Fundamental truths**: selection must use only information available without the test condition, and must mimic the test shift.
- **Optimal solution**: nested leave-one-diameter-out inside the training pair (tune on one training size, validate on the other), same grid budget per method, include the random baseline in the same protocol, pretrain only on training-diameter data.
- **Form vs function**: aim for a validation shift matching the test shift.

### Key Insight
"Never touched" was verified at the labels, not at the shift type or the unlabelled data.

### TOP 3
1. Load-held-out validation is assumed to pick configs that generalise to a new fault diameter, but it measures a different shift and may select the wrong configuration.
2. The held-out diameter is assumed untouched, but unlabelled pretraining, normalisation or BatchNorm statistics may include its windows and leak.
3. A 6-point grid is assumed to tune both methods equally, but if one method is more sensitive the comparison is decided by tuning luck, not the method.

## C4
## First Principles Analysis: loading CWRU files

### Deconstruction
- **Irreducible job**: obtain one correct, correctly labelled drive-end time series per file, then windows.
- **Parts**: loadmat; variable selection by name ending "DE_time"; 2048-sample windows; file to label mapping.
- **Actual values**: CWRU .mat files hold variables like X097_DE_time, X097_FE_time, X097_BA_time, RPM. Normal files are 12 kHz-adjacent but sampling rates and lengths differ; 2048 samples at 12 kHz is about 0.17 s.

### Constraint classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| .mat is read via loadmat | Soft | works for v5 files | Some files may need a different reader |
| "First variable ending DE_time" is the right signal | Assumption | Dict order is not a documented guarantee; usually one DE variable per file | Assert exactly one match |
| Normal files share the same format and sample rate | Assumption | Normal files at 48 kHz exist in the dataset; naming and numbering differ (the "Normal" ones are named e.g. 97 to 100) | Verify rate and variable names |
| loadmat returns plain arrays | Assumption | Returns (N,1) arrays | Must flatten, or windows are wrong |
| Window of 2048 with what stride | Unspecified | Overlap produces correlated windows that leak across train/test splits if split is by window | Split by file, not window |
| Labels derive from filenames | Assumption | Not stated | Mislabelled files silently corrupt everything |
| Non-DE keys (metadata like __header__) | Hard filter | Must be skipped | OK if suffix match |

### Reconstruction
- **Fundamental truths**: exactly one drive-end series per file; sample rate known; splits by file.
- **Optimal solution**: explicit per-file key via assert (len==1), flatten, record rate and length, print per-class window counts, split by file or fault size before windowing.
- **Form vs function**: function is correct labelled data, not a clever key lookup.

### Key Insight
The assumption that "first matching key" is unambiguous, which silently fails if a file has zero or several matches.

### TOP 3
1. "First variable ending in DE_time" is assumed to be unique and correct, but a file with zero or multiple matches (or a different naming) silently gives the wrong signal or an error.
2. The healthy "Normal_0..3" files are assumed to have the same sampling rate and naming as the fault files, but if they do not, the normal class is distinguishable by artefact rather than by condition.
3. Window cutting is assumed harmless, but overlapping windows or window-level splits would leak correlated data into test and inflate every result.

## C5
## First Principles Analysis: unattended 20-minute GPU run

### Deconstruction
- **Irreducible job**: get complete, correct results of a pre-registered study without losing them to a crash or interruption.
- **Parts**: background process; AI-assistant session; sleeping user; Windows laptop; 8 GB GPU; results written only at end.
- **Actual values**: 20 minutes is short; sleep is hours. The risk is not time, it is the process dying silently with nothing saved.

### Constraint classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Process outlives the session | Assumption | Background children of a tool session can be killed when the session ends or times out | Detach properly or use a scheduled task |
| Laptop stays awake | Assumption | Windows sleep or lid close suspends the process; updates may reboot | Disable sleep, plug in |
| Results written only at end | Soft (design) | Anything that dies at minute 19 loses everything | Write per fold or seed |
| 8 GB VRAM suffices | Assumption | Probably, but the OOM would appear mid-run, possibly after hours | Test one fold first |
| Idle session is harmless | Assumption | Session may time out and kill the child | Check |
| Unattended means nobody notices failure | Hard consequence | No monitor | Log file, heartbeat |
| Pre-registration is fixed | Soft | If the run crashes and is rerun with changes, the registration is compromised | Rerun without edits |
| Thermal limits on a laptop | Hard physics | Throttling slows, usually does not kill | Fine |

### Reconstruction
- **Fundamental truths**: results not on disk do not exist; an unobserved process fails silently.
- **Optimal solution**: smoke test one fold; run detached with a log; save a result row after each seed/fold; resume support is optional; keep the laptop awake and plugged in; check on waking.
- **Form vs function**: the function is secure results, not "one clean run at the end".

### Key Insight
Writing results only at the end turns any interruption into total loss.

### TOP 3
1. The background process is assumed to survive the assistant session and the idle period, but it may be killed when the session ends or times out, leaving nothing.
2. The laptop is assumed to stay awake and plugged in for the whole run, but Windows sleep, an update reboot or thermal action can suspend or kill it.
3. Results are written only at the end, so any crash, OOM or kill at any point loses the entire run and leaves no trace of why.

## C6
## First Principles Analysis: random conv encoder as a "finding"

### Deconstruction
- **Irreducible job**: establish a claim reliable enough to build a write-up and product on.
- **Parts**: one dataset (CWRU), one split type, 5 seeds, 0.53 vs 0.41 macro-F1, BatchNorm statistics set from data.
- **Actual values**: a 0.12 gap on three folds from few physical setups. "Random" features here used data-set BatchNorm statistics, so the encoder is not data-free; it is a data-adapted fixed filter bank.

### Constraint classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Random conv features carry structure (conv filters act as filter banks) | Hard-ish | well-known random-feature results | Supports plausibility, not generality |
| Random beats trained on CWRU LODO | Observation | Reported 0.53 vs 0.41 | Single dataset |
| The MAE/JEPA were trained well | Assumption | If the trained models were undertrained or under-tuned the floor looks strong by contrast | 0.41 may be a weak MAE |
| "Strong, robust floor" generalises | Assumption | Tested on one dataset, one shift | Other machines, sensors, noise untested |
| BatchNorm stats from data is neutral | Assumption | It adapts to the test distribution if computed on test data | Check which data |
| Macro-F1 of 0.53 is "strong" | Assumption | Barely above half; hand features may beat it | Is a hand-feature baseline in the comparison |
| Product default should be this encoder | Soft decision | Needs requirement evidence | Floor is not a product |
| Robust under distribution shift | Assumption | One kind of shift | Untested |

### Reconstruction
- **Fundamental truths**: a result on one benchmark with few setups is a hypothesis.
- **Optimal solution**: replicate on a second dataset (e.g. Paderborn, MFPT), compare against hand features and a well-tuned trained model, check BN statistics source, repeat with several random seeds of init, then claim "floor on CWRU" only.
- **Form vs function**: the function is a reliable baseline, which is useful, but not a product basis.

### Key Insight
Generalising one benchmark result into a "finding" and a product default.

### TOP 3
1. The result is assumed to generalise beyond CWRU and the one fault-diameter shift, but a single dataset with few setups cannot support "robust under distribution shift".
2. The trained models are assumed to be a fair opponent, but an undertuned MAE or JEPA makes random features look strong, and the gap could vanish with proper training.
3. Data-set BatchNorm statistics are assumed not to leak or adapt to the test distribution, but if they were computed on test or pooled data the random encoder gets an unfair advantage.

## C7
## First Principles Analysis: ThreadLens

### Deconstruction
- **Irreducible job**: let a user explore a tangent from an answer without polluting the main conversation.
- **Parts**: Chrome MV3 extension; DOM selection; side panel; follow-up asks; per-conversation storage; free then paid.
- **Actual values**: 80 tests exist but they test the code the builder wrote, not demand. The extension depends on chatgpt.com's DOM and on how follow-ups are sent.

### Constraint classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Users have the tangent problem | Assumption | Builder's own experience; no interviews or usage data | Ask real users first |
| chatgpt.com DOM is stable enough to hook | Assumption | The site changes often; a rename breaks selection | Ongoing maintenance |
| How follow-ups reach the model | Unspecified | Using the user's session, API or scraping may violate terms of service | Check policy |
| OpenAI will not ship branching natively | Assumption | Branching/threads are an obvious feature; the platform can ship it | Platform risk |
| Chrome Web Store approval and distribution | Soft | Reviews and policy | Low trust for extensions reading ChatGPT content |
| Users will pay later | Assumption | Free extension users rarely pay | No evidence |
| Privacy: conversation content passes through the extension | Hard consequence | Sensitive text | Trust barrier |
| 80 tests means readiness | Assumption | Tests do not measure value | Build effort was spent before validation |

### Reconstruction
- **Fundamental truths**: value exists only if enough people have the pain and the platform leaves the gap.
- **Optimal solution**: before more building, put the existing build in front of ~10 heavy users, measure repeated use; check ToS and whether native threading is announced; define a paid feature that platform cannot copy.
- **Form vs function**: the function is tangent handling, which platform may solve itself.

### Key Insight
Building (80 tests) was done before the demand and platform-risk assumptions were checked.

### TOP 3
1. Users are assumed to want side threads enough to install and keep using an extension, but this rests on the builder's own pain with no demand evidence.
2. OpenAI is assumed not to ship native branching or threads, but it is an obvious feature, and shipping it would erase the product overnight.
3. Reliance on chatgpt.com's DOM and on unofficial follow-up routing is assumed stable and permitted, but page changes or terms enforcement can break or ban it.

## C8
## First Principles Analysis: demand forecasting for Indian small businesses

### Deconstruction
- **Irreducible job**: help a shopkeeper or small manufacturer decide how much to stock or make.
- **Parts**: short history (months), forecasting model, cheap hardware, app, small businesses in India.
- **Actual values**: a few months of data is under one seasonal cycle, so seasonality (festivals, weather) cannot be learned from the data. Many such businesses keep records on paper, on a phone, or in Tally or WhatsApp, not in clean tables. Forecast accuracy is bounded by demand noise, not by the model.

### Constraint classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Little history limits what any model can know | Hard | statistics | Foundation models help with priors but cannot invent festival effects |
| Foundation models beat simple baselines on short histories | Assumption | Moving averages and seasonal naive are hard to beat on intermittent small data | Benchmark first |
| Data exists in digital form | Assumption | Many shops do not record sales | Data capture is the real product |
| Owners will trust and act on a forecast | Assumption | Decisions rely on experience; a "forecast" may not change behaviour | Test the decision value |
| Willingness to pay | Assumption | Thin margins, low software spend | Pricing unknown |
| Cheap hardware is a constraint | Soft | Cloud inference is cheap per request | Why local? |
| Accuracy translates into profit | Assumption | Stock-out costs and spoilage matter more than MAPE | Measure money, not error |
| Distribution via simple app | Soft | Acquiring thousands of tiny customers is costly | Channel unclear |

### Reconstruction
- **Fundamental truths**: decisions need data and trust; short history limits prediction.
- **Optimal solution**: start from a decision (reorder quantity) rather than a forecast; make data entry effortless (billing or WhatsApp capture); use simple baselines plus the model; prove with a handful of shops that the decision improves money outcomes.
- **Form vs function**: function is better stocking decisions.

### Key Insight
The assumption that a better model is the bottleneck, when the bottleneck is data capture, trust and willingness to pay.

### TOP 3
1. Small businesses are assumed to have usable digital sales records, but many have none, so the missing data capture is the real product problem.
2. A foundation model is assumed to beat simple baselines on a few months of data, but on short, noisy series moving averages often tie, which removes the differentiation.
3. Owners are assumed to trust the forecast and pay for it, but thin margins and habit-based decisions make adoption and pricing the likelier failure.

## C9
## First Principles Analysis: Vulcan launch with Kuiper satellites (Nov 2026)

### Deconstruction
- **Irreducible job**: deliver the satellites to the intended orbit intact.
- **Parts**: two BE-4 engines, strap-on solid boosters (GEM 63XL), Centaur upper stage, payload dispensing, range and weather.
- **Actual values**: the solids are the part with a recurring anomaly (two nozzle events). The USSF-87 anomaly was survived because of margin. A launch needs several independent chains to work; a margin that absorbed one event is not unlimited.

### Constraint classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Rocket physics, delta-v | Hard | physics | Fixed |
| Solids can show nozzle anomalies | Observation | Two events | Cause may be the same design weakness |
| Corrective action fixed the cause | Assumption | Declared by ULA; the plan says "implemented" and "returned to service" | Root cause found? Verified on a flight with the fix? |
| Margin will again absorb the anomaly | Assumption | Orbit reached last time | An anomaly in a different spot or worse could cost the vehicle |
| BE-4 engines and Centaur work as before | Assumption | Mixed record; supplier, not ULA, controls BE-4 | Independent risk |
| Failure rate is low enough | Assumption | Few flights; small sample | Few data points, wide uncertainty |
| Many batch satellites on one flight | Soft | Schedule and cost choice | Concentrates loss if failure occurs |
| Schedule pressure from Kuiper deadlines | Soft | FCC milestone and commercial pressure | Pressure biases launch decisions |

### Reconstruction
- **Fundamental truths**: success needs every stage to work; a recurring anomaly in a part is evidence of an unresolved weakness until proven fixed.
- **Optimal solution**: treat the launch as a moderate-risk event with a fat tail; look at whether the corrective action was verified on the hardware for this flight, whether failures are independent, and the loss exposure of a full batch.
- **Form vs function**: delivering satellites safely, not keeping a launch cadence.

### Key Insight
Treating "returned to service" as proof the cause is fixed, when it only shows the investigation closed.

### TOP 3
1. The corrective action is assumed to remove the cause of the booster nozzle anomaly, but a repeat on a second flight suggests the root cause may be incompletely understood.
2. The margin that let USSF-87 reach orbit is assumed to cover the next anomaly, but a different or larger nozzle failure could exceed it and lose the vehicle and its batch.
3. The BE-4 engines, Centaur and the other stages are assumed independent and reliable on a small flight history, but a few flights give wide uncertainty and schedule pressure biases the go decision.

## C10
## First Principles Analysis: Satvacart rebuild and scale

### Deconstruction
- **Irreducible job**: deliver groceries to households at a price and speed they value, with unit economics that do not lose money.
- **Parts**: customers (Gurugram), inventory, last-mile delivery, procurement, capital, brand and loyalty from 12 years.
- **Actual values**: grocery margins are thin (single digits); delivery cost per order is roughly fixed, so basket size and density drive profit. Quick-commerce players are subsidised by capital, so their price is not a cost floor.

### Constraint classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Delivery cost per order has a physical floor (distance, time, labour) | Hard | physics of logistics | Density lowers it |
| 10-minute delivery requires dark stores | Soft | business model choice | Not required for all customers |
| Customers demand 10 minutes | Assumption | Many orders are planned, not urgent | Segment by need |
| 12 years of existence is an advantage | Assumption | Longevity does not guarantee loyalty or margin | Check retention and contribution margin |
| Rebuilding and scaling is the right response | Assumption | The plan does not say why or what changed | Scale before unit economics is proven |
| Investors will fund the scale-up | Assumption | Seeking capital, talks have not closed | Capital could be unavailable |
| Acquisition talks hold a fallback | Assumption | Talks do not mean a deal; they may signal weakness | Valuation unknown |
| Competing on the same terms | Soft | Choice | Compete on a different axis |

### Reconstruction
- **Fundamental truths**: contribution margin per order and density decide survival; capital buys time, not economics.
- **Optimal solution**: compute order-level contribution margin by segment; keep the profitable segments (planned, bulk, trusted-quality baskets) and do not match 10-minute delivery; scale only after margin is positive; treat acquisition as one outcome with a price floor.
- **Form vs function**: serve households' grocery needs profitably, not copy the quick-commerce form.

### Key Insight
Assuming that scaling toward the competitor's model (speed) is required, rather than choosing the segment where economics work.

### TOP 3
1. The plan assumes capital will arrive to fund the rebuild, but funding and acquisition talks are unclosed, and a rebuild started on that hope can run out of cash.
2. It assumes customers need or will pay for what a rebuilt operation offers against subsidised 10-minute delivery, but no evidence on retention or contribution margin supports that.
3. It assumes that scaling improves the economics, but with thin grocery margins, scaling before unit economics are positive multiplies losses.
