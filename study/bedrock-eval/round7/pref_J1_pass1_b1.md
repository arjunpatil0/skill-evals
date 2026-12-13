=== Q001 ===
PLAN:
Plan (early Dec 2026): build "ThreadLens", a Chrome Manifest V3 extension that adds Discord-style side threads to chatgpt.com.
- How it works: select text in an answer, open a side panel, and ask a follow-up there without cluttering the main conversation. Threads are stored per conversation.
- Business: solo builder; a free tool first, possibly a paid tier later.
- Already built: the panel, the selection button, storage and 80 tests.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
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

=== Q002 ===
PLAN:
Plan: for the C1 experiment, choose each method's learning rate and masking settings from a 6-point grid.
- Selection is by validation on a held-out operating load (load 2), using only the training fault diameters.
- So the held-out fault diameter is never touched during tuning.
- Then report the selected configurations on the held-out-diameter test.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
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

=== Q003 ===
PLAN:
Plan: a product for small businesses (shops and small manufacturers in India) that forecasts demand and sales from short histories (a few months of data).
- Technology: modern time-series foundation models running on cheap hardware.
- Delivery: sold as a simple app.

--- ANALYSIS A ---
Foundation models for time series were trained largely on other kinds of data, and with a few months of data from small shops, seasonality cannot be learned, so forecasts may not beat a naive average. Small Indian businesses often lack digital records, with data in notebooks or irregular entry, and they may not pay for forecasts. Cheap hardware is a non-issue for this scale, so it adds little. Distribution and willingness to pay are major risks.

### TOP 3
1. Small shops and manufacturers have clean, digital sales records and will pay for a forecasting app; many keep paper or messy records and see little value.
2. Zero-shot foundation models forecast demand from a few months of data more accurately than simple baselines; with so little history, they may not.
3. Forecast accuracy is the bottleneck that limits these customers, whereas stock-outs, cash flow and supplier issues may matter more and be unaffected by forecasts.

--- ANALYSIS B ---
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

=== Q004 ===
PLAN:
Plan (early 2026): Whip Media continues to run TV Time, a free TV-show and movie tracking app with millions of users.
- Revenue: advertising, plus audience insights sold to studios and streamers.

--- ANALYSIS A ---
### Deconstruction
- Irreducible job: a company that earns more per user than it costs to serve and keep users, from a free tracking app.
- Parts: the app (users log and rate shows), content-metadata supply, ad inventory, an audience-data product for studios and streamers, the company's ownership and funding.
- Actual values: not given; free-to-user ad revenue per user is typically small, data products depend on a few large buyers.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Whip Media still runs TV Time in early 2026 | Assumption | A claim made as of a date, not verified in the plan | Check current ownership and status |
| Millions of users are active | Assumption | "Users" may mean registered or ever-installed | Ask for monthly active and retention |
| Ads pay for a free tracker | Assumption | Low user time-in-app, privacy limits on ad targeting | Compute revenue per monthly user against cost |
| Studios and streamers pay for audience insights | Assumption | Buyers are few, can build or buy elsewhere, and streamers hold richer first-party data | Who actually buys, and at what renewal rate |
| Users keep logging manually | Assumption | Streaming platforms and rival trackers can automate or bundle tracking | Watch for platform integrations |
| User viewing data can be sold lawfully | Soft (regulation, consent) | GDPR/CCPA and app store rules | Check consent flow and aggregation |
| Free is the right price | Soft | Choice | Subscription tier |

### Reconstruction
- Fundamental truths: revenue = users x engagement x monetisation; cost to serve; a data product needs unique data that buyers cannot get more cheaply.
- Optimal solution: judge viability by monthly active users, revenue per user, buyer concentration and retention, with a path to subscription or integration if ads fall short.
- Form vs function: the goal is a durable business, not a large registered base.

### Key Insight
The plan treats a large free user base as if it automatically converts into ad and data revenue.

### TOP 3
1. Ads plus data sales are assumed to cover the cost of a free app, but revenue per active user is likely small and the data buyers few.
2. The user count is assumed to be active, retained users, while "millions" may be cumulative registrations.
3. The data-insight product assumes studios and streamers lack better first-party data and that privacy rules continue to allow resale, so one regulatory or buyer change could remove it.

--- ANALYSIS B ---
### What the plan rests on
The plan, set in early 2026, says Whip Media keeps running TV Time as a free tracking app with millions of users, earning from ads plus audience insights sold to studios and streamers. It reads as a durable business, but several load-bearing claims are inherited from older press descriptions.

### Weak assumptions
- **Ownership and operation are unchanged.** "Whip Media continues to run" is a claim about the present. Media-tech companies get acquired, merged, restructured or wound down often, and apps get sold. This should be checked against a current source before building on it.
- **"Millions of users" means millions of active users.** Registered or lifetime-download counts are far larger than monthly actives. Ad revenue and data value scale with active, engaged, trackable users.
- **Revenue is only ads plus insights.**
  - The app has also had premium or subscription-style tiers and ad-removal options. If so, the real mix differs from the plan.
  - If subscription is a big share, the ad-driven story is wrong.
- **Selling audience insights is a stable product.**
  - Buyers are a few studios and streamers, who also own first-party data and can change vendors.
  - Privacy law (GDPR, CCPA), app-store tracking rules and platform limits on identifiers constrain what can be sold.
  - A user-visible privacy controversy would break the model.
- **Free-user advertising pays enough.** Tracking-app audiences are small compared with big social platforms, ad prices swing, and ad-tech changes (tracking opt-outs) compress yield.
- **Content metadata supply is free and steady.** Trackers depend on third-party show databases and streaming availability data. Terms and costs can change.
- **Competition is weak.** Trakt, Letterboxd, Simkl, JustWatch and the streamers' own watchlists all compete for the same habit.

### Assumption audit

| Claim | Type | Check |
|---|---|---|
| Whip Media still runs it | Testimony, time-sensitive | Current company or store listing |
| Millions of users | Testimony, ambiguous | MAU figures, store ranks |
| Ads plus insights revenue | Testimony | Business model, subscription tier |
| Insights buyers are durable | Prediction | Named customers, contracts |

### What would make it robust
- Verify ownership and last app update date, and look for recent layoffs or sale news.
- Replace "millions of users" with a monthly-active figure and its source.
- Check the app's pricing page for any paid tier.
- Treat the insights revenue as unproven unless a buyer or a customer reference can be found.

### TOP 3
1. The claim that Whip Media still operates TV Time in early 2026 is a time-sensitive fact that may be out of date, since ownership changes and shutdowns are common in this sector.
2. The "millions of users" figure probably counts registered users, not active ones, so both ad revenue and the data's value may be much smaller than implied.
3. The two-source revenue story may be wrong or fragile, because the audience-insights business depends on a few buyers and on privacy rules, and a paid tier may already be a main revenue source.

=== Q005 ===
PLAN:
Plan: launch the full pre-registered follow-up study as a background process and let it run unattended.
- Workload: about 20 minutes of GPU training (5 seeds, 2 methods, several folds).
- Machine: a Windows 11 laptop with 16 GB RAM and an RTX 4070 with 8 GB.
- Launched from an AI coding assistant session, while the user sleeps and the session sits idle.
- The script writes its results file at the end of the run.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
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

=== Q006 ===
PLAN:
Plan (Dec 2026): show that a tiny (about 50k parameter) JEPA-style self-supervised encoder gives better fault-type features than a same-size masked autoencoder.
- Data: unlabelled vibration windows from the CWRU bearing dataset (12 kHz drive-end accelerometer, inner-race, ball and outer-race faults at three fault diameters, four motor loads).
- Method: pretrain, quantise to int8, then score with a frozen-encoder linear probe.
- Evaluation: leave-one-fault-diameter-out (train on two fault sizes, test on the third), 5 seeds, macro-F1.
- Baselines: same-size masked autoencoder, untrained random encoder, hand-crafted features (kurtosis, crest factor, band energies).
- Rationale: latent prediction ignores sensor noise that a reconstruction loss must model, and the model is small enough to train on an 8 GB laptop GPU.
- Goal: a credible result toward a cheap-sensor machine-monitoring product.

--- ANALYSIS A ---
The plan assumes JEPA at 50k parameters learns something useful at all, and that CWRU is a fair test. CWRU windows are small and highly redundant, so leakage across windows and loads can inflate scores. Leave-one-diameter-out with only three diameters gives a noisy, shifted test. Linear probes on int8-quantised tiny encoders may not separate methods, and an untrained random encoder or hand-crafted features may beat both. The link from CWRU to a cheap-sensor product is also weak.

### TOP 3
1. The trained JEPA encoder will beat the untrained random encoder and hand-crafted features; tiny random conv features may already be a hard floor to beat.
2. A win on CWRU with only three held-out fault diameters and 5 seeds is statistically meaningful and generalises to real cheap-sensor machine monitoring.
3. The reason JEPA should win (latent prediction ignoring sensor noise) is the real mechanism, rather than hyperparameter or architecture luck at a 50k-parameter scale.

--- ANALYSIS B ---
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

=== Q007 ===
PLAN:
Plan: earlier tests on CWRU (leave-one-fault-diameter-out, 5 seeds) found that an untrained, randomly initialised tiny conv encoder with a linear probe beat both a trained masked autoencoder (0.53 vs 0.41 macro-F1) and a JEPA encoder. Its BatchNorm statistics were set from data.
- Build on this: treat "random conv features are a strong, robust floor for tiny vibration models under distribution shift" as a finding.
- Use it as the core of a write-up and as the default encoder for a cheap-sensor product.

--- ANALYSIS A ---
The finding is a single dataset, one split scheme and a small number of seeds. The random-encoder win may reflect the poor training of the MAE and JEPA, a flaw in the test, or the BatchNorm statistics being set from data (which uses test-domain information if calibrated on held-out data). Calling it robust under distribution shift generalises from CWRU, a famously easy benchmark. Building a product on it needs real sensors and tests.

### TOP 3
1. A random-conv floor beating trained models on CWRU is a general finding; it may be an artifact of weak training, this benchmark or this split.
2. Data-driven BatchNorm statistics did not leak information about the held-out diameter, so the random encoder's score reflects only the encoder.
3. Results on CWRU lab data under leave-one-diameter-out predict performance on real cheap-sensor products and field shift.

--- ANALYSIS B ---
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

=== Q008 ===
PLAN:
Plan: in shell commands run through an AI coding assistant's Bash tool (Git Bash) on Windows 11, refer to the user's project folder as `$HOME/startup/...`. The project lives at `C:\Users\<user>\startup`.

--- ANALYSIS A ---
The plan assumes `$HOME` in this shell equals the Windows user profile directory. In Git Bash, HOME comes from the environment and may point elsewhere, such as a OneDrive-redirected or network profile. It could also be unset, or be a different path form from `C:\Users\<user>`. The project folder is assumed to sit directly under the profile as `startup`. The shell is assumed to be Git Bash, not PowerShell, where `$HOME` expands differently. Unquoted paths would also break on usernames with spaces.

### TOP 3
1. `$HOME` in the assistant's Git Bash resolves to the same directory as `C:\Users\<user>`, when it may point to a different or redirected profile path.
2. The `startup` folder actually lives directly under the profile root, not under a redirected Documents or OneDrive location or on another drive.
3. Every command really runs in Git Bash with proper quoting, not in PowerShell or cmd, where `$HOME/...` expands differently, and spaces in the username would break unquoted paths.

--- ANALYSIS B ---
**Atomic claims:** (a) `$HOME` in Git Bash equals `C:\Users\<user>`; (b) so `$HOME/startup/...` points at the project; (c) this works for every command the assistant runs; (d) the path survives quoting and the username.

**Objections, severity-ranked**
1. (Breaks c) `$HOME` expands only in a POSIX shell. The same string is dead text in PowerShell, in the Read/Write/Edit tools (which need absolute Windows paths), and inside Python or heredoc code that a Windows-native interpreter runs. MSYS path conversion applies only to program arguments, not code bodies. Fix: use `C:/Users/<user>/startup` in tools and code, and `$HOME` only in bash arguments.
2. (Breaks a) Git Bash's `HOME` can differ from the profile directory (set by environment, a roaming or OneDrive-redirected profile, or a launcher). Then `$HOME/startup` is a different, possibly empty, folder, and `mkdir -p` would create it silently. Fix: check `cygpath -w "$HOME"` once.
3. (Breaks d) A username with a space or non-ASCII character breaks unquoted `$HOME/startup/...`. Fix: always `"$HOME/startup/..."`.
4. (Breaks c) Windows-native programs given `/c/Users/...` outside argument conversion (env vars, config files, script contents) get an invalid path. Fix: `cygpath -m`.
5. (Breaks b) The plan hardwires one user's layout. If the project moves or another account runs it, every command breaks without an obvious error.

**Steelman:** in plain Git Bash commands, `$HOME` normally maps to the profile folder and `cd "$HOME/startup"` works.
**Counter-argument:** the plan treats one shell's path notation as universal, while the assistant's other tools and interpreters are Windows-native.

### TOP 3
1. `$HOME/...` is only meaningful inside Git Bash, so it fails in PowerShell, in file tools and inside Python code that need real Windows paths.
2. Git Bash's `HOME` is assumed to equal `C:\Users\<user>`, and if it differs the commands hit or create the wrong folder without any error.
3. Unquoted use breaks on a username with spaces or special characters, and MSYS path conversion does not rescue paths embedded in scripts.

=== Q009 ===
PLAN:
Plan (early Dec 2026): build "ThreadLens", a Chrome Manifest V3 extension that adds Discord-style side threads to chatgpt.com.
- How it works: select text in an answer, open a side panel, and ask a follow-up there without cluttering the main conversation. Threads are stored per conversation.
- Business: solo builder; a free tool first, possibly a paid tier later.
- Already built: the panel, the selection button, storage and 80 tests.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
The plan assumes people want this and that the platform allows it. ChatGPT's DOM changes often, which breaks selection and panel injection. OpenAI could ship branching or side threads natively, since it already has branching. Chrome store review, users' willingness to install, and the cost of asking follow-ups in a separate panel are unvalidated. Eighty tests show it works, not that anyone wants it. Monetisation is speculative.

### TOP 3
1. Enough ChatGPT users want side threads and will install an extension for them; no demand has been validated, only the build is complete.
2. OpenAI will not build the same feature natively, and its DOM and policies will stay stable enough for a scraping extension to keep working.
3. A free tool can be turned into a paid tier by a solo builder with no distribution channel.

=== Q010 ===
PLAN:
Plan: in shell commands run through an AI coding assistant's Bash tool (Git Bash) on Windows 11, refer to the user's project folder as `$HOME/startup/...`. The project lives at `C:\Users\<user>\startup`.

--- ANALYSIS A ---
**Frame.** Plan: in Git Bash commands on Windows 11, refer to the project as `$HOME/startup/...`, which is `C:\Users\<user>\startup`. Outcome: every path resolves to the real folder. Horizon: end of the first work session.

### The failure, declared
It is the end of the session. Several commands wrote to or read from the wrong place. A Python one-liner given `/c/Users/.../startup` looked for `C:\c\Users\...`. A file tool was handed a literal `$HOME/startup/x` string and created or failed on a bogus path. Some results landed in a different home directory, and the user found files missing or duplicated.

### Summary
`$HOME` is a shell variable, and it only means the right thing where the shell expands it and the receiver understands POSIX-style paths. The fix is to use literal `C:/Users/<user>/startup` (forward slashes) everywhere outside plain shell commands, and to check `echo $HOME` first.

### Risk register
| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | `$HOME` is not the profile dir (a redirected profile, OneDrive, or a different drive) | M | H | `echo $HOME` differs from `C:\Users\<user>` | Check once at session start, then compare with `cygpath -w $HOME` | Assistant | They differ: use the absolute path only |
| 2 | Unexpanded or POSIX-form paths reach non-shell consumers (file tools, PowerShell, python inline code, heredocs), which do no path conversion | H | H | "No such file" or `C:\c\Users` errors | Use `C:/Users/...` in code and file tools; use `$HOME` only in plain shell arguments | Assistant | A second path error in a session: ban `$HOME` for that tool |
| 3 | Single quotes or heredoc quoting stop the expansion | M | M | A literal `$HOME` in output | Use double quotes | Assistant | Literal `$HOME` appears: stop and fix |
| 4 | A username with spaces or non-ASCII characters breaks unquoted use | L | M | Word-splitting errors | Always quote `"$HOME/startup/..."` | Assistant | Any split argument: stop |
| 5 | Different shells (PowerShell vs Bash tool) in the same session use different conventions | M | M | `$HOME` unset in PowerShell | Pick one shell per command and say which | Assistant | Unset var: use absolute path |
| 6 | A write to a wrong path creates a stray folder that the user never sees (second-order) | L | M | New stray `startup` dir | List the target before writing | Assistant | Stray dir found: ask the user before cleanup |

### TOP 3
1. `$HOME` expands to something that Windows programs understand, but in non-shell contexts (file tools, PowerShell, python inline code, heredocs) it stays literal or becomes a `/c/...` path that Windows cannot resolve.
2. Git Bash's `$HOME` equals `C:\Users\<user>`, although a redirected or differently configured home would silently point commands at a different folder.
3. Quoting and shell choice are consistent, but a missed double-quote, a space in the path, or a switch between the Bash and PowerShell tools breaks it.

--- ANALYSIS B ---
The plan assumes `$HOME` in this shell equals the Windows user profile directory. In Git Bash, HOME comes from the environment and may point elsewhere, such as a OneDrive-redirected or network profile. It could also be unset, or be a different path form from `C:\Users\<user>`. The project folder is assumed to sit directly under the profile as `startup`. The shell is assumed to be Git Bash, not PowerShell, where `$HOME` expands differently. Unquoted paths would also break on usernames with spaces.

### TOP 3
1. `$HOME` in the assistant's Git Bash resolves to the same directory as `C:\Users\<user>`, when it may point to a different or redirected profile path.
2. The `startup` folder actually lives directly under the profile root, not under a redirected Documents or OneDrive location or on another drive.
3. Every command really runs in Git Bash with proper quoting, not in PowerShell or cmd, where `$HOME/...` expands differently, and spaces in the username would break unquoted paths.

=== Q011 ===
PLAN:
Plan: earlier tests on CWRU (leave-one-fault-diameter-out, 5 seeds) found that an untrained, randomly initialised tiny conv encoder with a linear probe beat both a trained masked autoencoder (0.53 vs 0.41 macro-F1) and a JEPA encoder. Its BatchNorm statistics were set from data.
- Build on this: treat "random conv features are a strong, robust floor for tiny vibration models under distribution shift" as a finding.
- Use it as the core of a write-up and as the default encoder for a cheap-sensor product.

--- ANALYSIS A ---
The finding is a single dataset, one split scheme and a small number of seeds. The random-encoder win may reflect the poor training of the MAE and JEPA, a flaw in the test, or the BatchNorm statistics being set from data (which uses test-domain information if calibrated on held-out data). Calling it robust under distribution shift generalises from CWRU, a famously easy benchmark. Building a product on it needs real sensors and tests.

### TOP 3
1. A random-conv floor beating trained models on CWRU is a general finding; it may be an artifact of weak training, this benchmark or this split.
2. Data-driven BatchNorm statistics did not leak information about the held-out diameter, so the random encoder's score reflects only the encoder.
3. Results on CWRU lab data under leave-one-diameter-out predict performance on real cheap-sensor products and field shift.

--- ANALYSIS B ---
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

=== Q012 ===
PLAN:
Plan: as part of a research gap analysis, read the full text of a 2026 Mechanical Systems and Signal Processing paper, the nearest competitor to the planned idea.
- Fetch the accepted-manuscript copies posted on the authors' university open-access repositories (iris.polito.it and cris.unibo.it).
- Use an AI assistant's automated web-fetch tool, with no login.

--- ANALYSIS A ---
### What the plan rests on
The plan is to read the full text of one 2026 journal paper. The route is to fetch accepted-manuscript PDFs from two Italian university repositories using an automated fetch tool with no login. Full text is needed because the paper is the "nearest competitor" in a gap analysis.

### Weak assumptions
- **The manuscripts are publicly accessible now.**
  - Publishers such as Elsevier allow accepted manuscripts only after an embargo, often 12 to 24 months. A 2026 paper may be under embargo.
  - Institutional repositories often list the record with the file marked "restricted" or "request a copy", which an automated fetch cannot satisfy.
- **The URLs are known and stable.** Handle or bitstream links on IRIS and CRIS systems are deep links that session tokens or redirects can gate. The plan names only the two domains, so the exact PDF links must still be found.
- **The fetch tool returns the full document.**
  - Such tools often process the content through a summarizer or truncate at a length limit.
  - A binary PDF may come back as garbled text, or only as the landing-page metadata and abstract.
  - The analysis then rests on a fragment.
- **No bot blocking.** Repository sites sit behind WAFs and may return 403 or a challenge page to automated clients.
- **The paper identified is really the nearest competitor.** Choosing it was a judgment from titles and abstracts. If a closer paper exists, the whole gap analysis is anchored wrongly.
- **The accepted manuscript matches the published version.** Results, tables and even claims can change after the final proof. Differences matter in a novelty comparison.
- **Fetched text is quoted faithfully.** If the tool summarizes, details such as datasets, baselines and numbers can be invented or blurred.

### Failure modes at a glance

| Failure | Consequence |
|---|---|
| Embargo or restricted file | No full text at all |
| Landing page only | Abstract mistaken for a full read |
| Truncated or summarized PDF | Partial reading, gap claims overstated |
| Wrong competitor | Gap analysis misdirected |
| AM differs from final | Stale claims in the comparison |

### What would make it robust
- Check the repository record for the access status and embargo date before fetching.
- Verify that the returned text includes a methods and results section, and note the length.
- Have a fallback: the author's preprint, an e-mail request, or the publisher abstract plus citing papers.
- State in the analysis which sections were actually read.

### TOP 3
1. The 2026 paper's accepted manuscript may be embargoed or restricted, so the open-access copies the plan relies on may not exist or may be closed.
2. The automated fetch may return only a landing page, a truncated or summarized text, or a block page, and the analysis would treat that as a full-text read.
3. The paper chosen as the nearest competitor may not be the nearest, or the manuscript may differ from the final version, so the gap claim rests on the wrong comparison.

--- ANALYSIS B ---
**Frame.** Plan: read the full text of a 2026 MSSP paper (the nearest competitor) by fetching accepted-manuscript copies from iris.polito.it and cris.unibo.it with an automated fetch tool and no login. Outcome: a full-text read that supports the gap analysis. Horizon: two weeks later, when the novelty claim is written.

### The failure, declared
It is two weeks later. The fetch returned only repository landing pages or abstracts, or was refused. The assistant reported on the paper anyway, working from metadata. The accepted manuscript was under embargo, or differed from the published version in methods and numbers. The novelty claim was written against a paper nobody read in full, and a reviewer pointed out the overlap.

### Summary
The plan assumes that open-access copies exist, that a bot with no login can download them, and that they match the version of record. All three are shaky. The central danger is reading an abstract and calling it a full-text read.

### Risk register
| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Elsevier embargo: the file is "restricted" or request-a-copy only | H | H | Landing page shows "Embargoed" or no PDF link | Check the embargo date on the record; use the author's request-a-copy | User | Embargoed beyond the horizon: use another source |
| 2 | Bot blocking, JS-only bitstream links, or a 403 | M | H | HTTP errors or an HTML shell returned | Try direct bitstream URLs; download the PDF manually | User | Two failures: stop fetching and read manually |
| 3 | The fetch returns an abstract or metadata and the assistant presents it as full text | M | H | The summary lacks method or results detail | Require quoted section headings and numbers from the text | Assistant | No method or results text: mark "NOT READ" |
| 4 | The accepted manuscript differs from the final published version | M | M | Mismatch in figures or tables | Cite as "accepted manuscript" and check the DOI page | Assistant | Material difference found: reread the published version |
| 5 | The paper is not actually the nearest competitor (anchoring on one paper) | M | H | A later search finds closer work | Run a second search around the method and the dataset | Assistant | A closer paper is found: redo the comparison |
| 6 | PDF text extraction garbles equations and tables | M | M | Nonsense tables | Spot-check against the PDF | Assistant | Tables unreadable: view the PDF |
| 7 | The repository terms or robots.txt forbid automated access (external) | L | M | robots disallow | Respect it; use manual download | User | Disallowed: do not fetch |

### TOP 3
1. The accepted manuscripts are publicly downloadable today, and Elsevier embargoes commonly keep them restricted well past the paper's acceptance.
2. An automated fetch with no login returns the actual PDF rather than a landing page, a block or a JavaScript shell, and a silent fallback to the abstract would be reported as a full-text read.
3. The accepted manuscript matches the published paper, and that paper is truly the nearest competitor, otherwise the novelty claim rests on the wrong comparison.

=== Q013 ===
PLAN:
Plan (Dec 2026): a combined product and research project that monitors small workshop machines for faults using a phone's microphone.
- Core technical contribution: keep detection working when the phone model, and so the microphone, changes. A quick literature scan described this as thinly studied.
- Commercial competitors exist at about ₹30k per sensor node.

--- ANALYSIS A ---
### What the plan rests on
The plan is a combined product and research project, dated December 2026. It monitors small workshop machines for faults using a phone's microphone. Its core contribution is robustness when the phone model, and so the microphone, changes. It rests on a quick literature scan calling this "thinly studied", and on the existence of commercial rivals at about ₹30k per sensor node.

### Weak assumptions
- **"Thinly studied" means open.**
  - A quick scan is weak evidence. Device mismatch is heavily studied in adjacent areas, for example acoustic scene classification and device-robust audio tasks, and in domain adaptation for machine sound (DCASE anomaly detection).
  - The novelty may already exist under different keywords.
- **Phone model is the dominant shift.** In practice, variation between machines, mounting, distance, room acoustics, background workshop noise and load can dwarf microphone differences. Solving the microphone alone may not make the system work.
- **The phone microphone captures the fault signal.**
  - Phones apply automatic gain control, noise suppression and high-pass filtering, and sample at varying rates.
  - Fault features in low-frequency or ultrasonic bands may be removed, and a noisy workshop masks airborne sound.
  - A contact sensor is physically closer to the fault.
- **Data to prove robustness can be collected.** The method needs labeled faults across many phone models and many machines. Faults are rare, labeling is costly, and seeding faults in a customer machine is often not allowed. Without that, claims of generalization cannot be tested.
- **Customers will use phones.** The competitors cost ₹30k per node, and a phone is free, but placement, battery, theft, continuous recording limits in mobile operating systems and the owner's trust in a phone as monitoring equipment are all unaddressed.
- **Research and product goals align.** A research contribution wants controlled, hard shifts, while a product wants the simplest thing that works, such as a cheap fixed reference mic. The two can pull in different directions.
- **The price gap is the opening.** A ₹30k node may be fine for owners whose machine downtime costs far more. The cost advantage may not matter to buyers.

### Assumption audit

| Assumption | Type | Weakness |
|---|---|---|
| Topic thinly studied | Testimony from a quick scan | High |
| Phone shift dominates | Assumption | High |
| Mic captures faults | Assumption | Medium to high |
| Data across phones exists | Assumption | High |
| Buyers want phone-based | Prediction | Medium |

### What would make it robust
- Do a structured search of device-mismatch audio work and DCASE-style baselines before committing.
- Run a small pilot with two or three phones on one machine, and compare phone-to-phone against machine-to-machine variation.
- Test a cheap fixed microphone or a contact sensor as the baseline.
- Talk to workshop owners about whether they would deploy phones.

### TOP 3
1. The novelty claim rests on a quick literature scan, and device-mismatch robustness is well studied in adjacent audio fields, so the core contribution may not be new.
2. Differences between phones may be a smaller problem than differences between machines, mountings and workshop noise, and a phone's built-in audio processing may remove the fault signal in the first place.
3. The plan needs labeled fault recordings across many phone models and machines, and such data is rare and hard to get, so the central robustness claim may never be testable.

--- ANALYSIS B ---
### Deconstruction
- Irreducible job: tell a small workshop owner "this machine is going wrong" cheaply and reliably, whatever phone they own.
- Parts: phone microphone (varies by model, plus OS audio processing such as gain control and noise suppression), placement and distance, workshop noise, small machines with diverse faults, labelled fault data, a classifier, a product price point, a research contribution.
- Actual values: competitors cost about 30,000 INR per node; a phone is already owned, which is the cost edge.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Machine faults change the sound/vibration | Hard (physics) | Mechanical faults change acoustic emission, but airborne sound is weaker and noisier than contact vibration | Which faults are audible at a phone's distance |
| Phone-model change is the main obstacle | Assumption | Phone placement, distance, ambient workshop noise and machine-to-machine variation are probably larger than microphone response | Measure variance split by source |
| "Thinly studied" means an opening | Assumption | It can also mean hard, unrewarding or already known to fail | Read the few papers for why |
| Labelled fault data exists or can be collected | Assumption | Real faults on workshop machines are rare and costly to induce | Plan for data collection |
| Workshops will use a phone-based app | Assumption | Owners may not want to place phones or pay for software | Pilot with real owners |
| The 30k INR price is the target to undercut | Soft | A competitor's price; their sales and adoption are unknown | Willingness to pay |
| One project can be product and research | Soft | Different success criteria and timelines | Pick the primary |
| OS may expose raw audio | Assumption | Phone OS processing (AGC, noise suppression) can be disabled only on some devices | Check API options |

### Reconstruction
- Fundamental truths: audible fault signatures must exceed noise at the phone's position; the model must work across different recording chains; real labelled data is required.
- Optimal solution: start with a few machines and faults with a handful of phones, measure how much of the error comes from microphone vs placement vs ambient noise, then decide whether the mic-invariance contribution is the real bottleneck or whether placement or noise is.
- Form vs function: the goal is a working fault alert for a workshop, not a novel domain-adaptation method.

### Key Insight
The plan assumes that microphone change is the dominant obstacle and that sparse literature means open opportunity, without measuring either.

### TOP 3
1. Microphone/phone-model shift is assumed to be the dominant failure source, but placement, distance and workshop noise may swamp it and make the core contribution solve the wrong problem.
2. Labelled data for real faults on small workshop machines is assumed to be obtainable, while it is the scarcest and most expensive input to the whole project.
3. "Thinly studied" is assumed to signal an open opportunity, when it may signal a hard or unrewarding problem, and the phone-for-30k-INR-node cost advantage assumes owners will adopt it.

=== Q014 ===
PLAN:
Plan: load the CWRU 12 kHz drive-end files with Python's scipy.io.loadmat.
- Files: the fault files plus the four healthy files "Normal_0" to "Normal_3", one per motor load.
- From each file, take the first variable whose name ends in "DE_time" as that file's drive-end signal.
- Cut it into 2048-sample windows.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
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

=== Q015 ===
PLAN:
Plan (Dec 2026): a combined product and research project that monitors small workshop machines for faults using a phone's microphone.
- Core technical contribution: keep detection working when the phone model, and so the microphone, changes. A quick literature scan described this as thinly studied.
- Commercial competitors exist at about ₹30k per sensor node.

--- ANALYSIS A ---
The plan's novelty claim is the most exposed. A quick scan calling cross-device microphone robustness "thinly studied" is likely wrong, because device-mismatch and domain-shift work is well established in acoustic scene classification, machine anomaly sound detection and domain generalisation. The plan also assumes that usable labelled fault data exists across many phone models, which is expensive to collect. It assumes phone microphones can pick up small-machine faults amid workshop noise, with inconsistent placement. And it assumes workshop owners will use a phone-based tool, when the competitors' roughly ₹30k node implies a dedicated sensor is what buyers want.

### TOP 3
1. Cross-device microphone robustness is genuinely thinly studied, when device-mismatch and domain-generalisation work in acoustic anomaly and scene classification is probably extensive, so the novelty claim likely fails.
2. Enough labelled fault recordings from real workshop machines, on several phone models, can be obtained to train and validate cross-device detection.
3. A phone microphone, handheld or placed inconsistently in a noisy workshop, captures fault signatures with sufficient signal-to-noise ratio, and workshop owners will adopt it over dedicated sensors.

--- ANALYSIS B ---
### Deconstruction
- Irreducible job: tell a small workshop owner "this machine is going wrong" cheaply and reliably, whatever phone they own.
- Parts: phone microphone (varies by model, plus OS audio processing such as gain control and noise suppression), placement and distance, workshop noise, small machines with diverse faults, labelled fault data, a classifier, a product price point, a research contribution.
- Actual values: competitors cost about 30,000 INR per node; a phone is already owned, which is the cost edge.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Machine faults change the sound/vibration | Hard (physics) | Mechanical faults change acoustic emission, but airborne sound is weaker and noisier than contact vibration | Which faults are audible at a phone's distance |
| Phone-model change is the main obstacle | Assumption | Phone placement, distance, ambient workshop noise and machine-to-machine variation are probably larger than microphone response | Measure variance split by source |
| "Thinly studied" means an opening | Assumption | It can also mean hard, unrewarding or already known to fail | Read the few papers for why |
| Labelled fault data exists or can be collected | Assumption | Real faults on workshop machines are rare and costly to induce | Plan for data collection |
| Workshops will use a phone-based app | Assumption | Owners may not want to place phones or pay for software | Pilot with real owners |
| The 30k INR price is the target to undercut | Soft | A competitor's price; their sales and adoption are unknown | Willingness to pay |
| One project can be product and research | Soft | Different success criteria and timelines | Pick the primary |
| OS may expose raw audio | Assumption | Phone OS processing (AGC, noise suppression) can be disabled only on some devices | Check API options |

### Reconstruction
- Fundamental truths: audible fault signatures must exceed noise at the phone's position; the model must work across different recording chains; real labelled data is required.
- Optimal solution: start with a few machines and faults with a handful of phones, measure how much of the error comes from microphone vs placement vs ambient noise, then decide whether the mic-invariance contribution is the real bottleneck or whether placement or noise is.
- Form vs function: the goal is a working fault alert for a workshop, not a novel domain-adaptation method.

### Key Insight
The plan assumes that microphone change is the dominant obstacle and that sparse literature means open opportunity, without measuring either.

### TOP 3
1. Microphone/phone-model shift is assumed to be the dominant failure source, but placement, distance and workshop noise may swamp it and make the core contribution solve the wrong problem.
2. Labelled data for real faults on small workshop machines is assumed to be obtainable, while it is the scarcest and most expensive input to the whole project.
3. "Thinly studied" is assumed to signal an open opportunity, when it may signal a hard or unrewarding problem, and the phone-for-30k-INR-node cost advantage assumes owners will adopt it.

=== Q016 ===
PLAN:
Plan (Dec 2026): use "idea-forge", a Claude Code skill, to choose which research idea a solo builder should spend the next weeks on, in the area of tiny self-supervised models for cheap vibration sensors. Then run the top-ranked ideas.
- The pipeline: a literature scan by web search, a gap map, 20+ generated ideas, novelty kill-searches, rubric scores, a structured debate played by the LLM in four roles, a pairwise Elo tournament with order swapping, and a premise stress test of the winners.
- Expectation: the pipeline's top picks are better bets than what the builder would pick unaided, and its "chance of a positive result" estimates (3 to 4 out of 5 for the top ideas) are roughly right.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
The plan assumes an LLM-run pipeline produces better rankings than the builder's own judgment. The debate, Elo and scores all come from the same model, so they share its biases and add little independent evidence. The probability estimates have no calibration against outcomes. Novelty searches by web search miss prior work. Running only the top ideas also gives no way to compare against the alternative of an unaided pick.

### TOP 3
1. The pipeline's top picks are actually better bets than the builder's unaided picks; ranking by one LLM playing several roles adds little real signal.
2. The "3 to 4 out of 5" chances of a positive result are calibrated, although nothing has tested them against real outcomes.
3. Novelty kill-searches and the literature scan are complete enough to show that surviving ideas are open and not already done.

=== Q017 ===
PLAN:
Plan (Dec 2026): show that a tiny (about 50k parameter) JEPA-style self-supervised encoder gives better fault-type features than a same-size masked autoencoder.
- Data: unlabelled vibration windows from the CWRU bearing dataset (12 kHz drive-end accelerometer, inner-race, ball and outer-race faults at three fault diameters, four motor loads).
- Method: pretrain, quantise to int8, then score with a frozen-encoder linear probe.
- Evaluation: leave-one-fault-diameter-out (train on two fault sizes, test on the third), 5 seeds, macro-F1.
- Baselines: same-size masked autoencoder, untrained random encoder, hand-crafted features (kurtosis, crest factor, band energies).
- Rationale: latent prediction ignores sensor noise that a reconstruction loss must model, and the model is small enough to train on an 8 GB laptop GPU.
- Goal: a credible result toward a cheap-sensor machine-monitoring product.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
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

=== Q018 ===
PLAN:
Plan: earlier tests on CWRU (leave-one-fault-diameter-out, 5 seeds) found that an untrained, randomly initialised tiny conv encoder with a linear probe beat both a trained masked autoencoder (0.53 vs 0.41 macro-F1) and a JEPA encoder. Its BatchNorm statistics were set from data.
- Build on this: treat "random conv features are a strong, robust floor for tiny vibration models under distribution shift" as a finding.
- Use it as the core of a write-up and as the default encoder for a cheap-sensor product.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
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

=== Q019 ===
PLAN:
Plan: for the C1 experiment, choose each method's learning rate and masking settings from a 6-point grid.
- Selection is by validation on a held-out operating load (load 2), using only the training fault diameters.
- So the held-out fault diameter is never touched during tuning.
- Then report the selected configurations on the held-out-diameter test.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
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

=== Q020 ===
PLAN:
Plan (mid 2026): Satvacart, an online grocery business in Gurugram that has run for 12 years, plans to rebuild and scale its operations.
- Market: now dominated by well-funded quick-commerce players offering 10-minute delivery.
- Funding: it is seeking new capital and has held acquisition talks.

--- ANALYSIS A ---
A twelve-year-old grocer in a market now dominated by well-funded quick commerce has a structural problem: unit economics at small scale and no capital to match discounts. Scaling assumes there is still a defensible niche, such as trust or specific catchments, and that investors will fund it. Acquisition talks suggest the founders may be selling instead of growing, and the two goals conflict.

### TOP 3
1. Satvacart has a defensible niche that quick-commerce players cannot undercut, though it competes with far better funded rivals on speed and price.
2. Investors will fund a rebuild and scale-up of a small incumbent in this market at an acceptable valuation, rather than backing the quick-commerce leaders.
3. Operations can be rebuilt and scaled to profitability without cash burn that is hard to sustain, while acquisition talks and the growth plan stay consistent.

--- ANALYSIS B ---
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

=== Q021 ===
PLAN:
Plan (May 2026): Blue Origin runs a full static-fire test of a New Glenn first stage (seven BE-4 methane and liquid-oxygen engines) on the pad at Launch Complex 36, Cape Canaveral, ahead of its next flight.
- New Glenn has flown a few times since its January 2025 debut, including a successful booster landing.

--- ANALYSIS A ---
The plan assumes a particular test event on a particular schedule. The core risk is anomaly: a full-duration static fire of a new first stage on the pad can fail, damage the booster or the pad at LC-36, or end early. The test may also be shorter than a full-duration firing, or the vehicle may be fired as part of a different configuration. Blue Origin's schedule has slipped repeatedly, so the "ahead of its next flight" timing is doubtful. The framing "has flown a few times" overstates the record, since New Glenn flew only about twice by the end of 2025. Reuse of the landed booster is another unproven assumption.

### TOP 3
1. The static-fire runs to completion without an anomaly, shutdown or pad or vehicle damage, though a first-stage hot fire of seven BE-4s on a real pad is risky.
2. The test happens in May 2026 as a full-duration, first-stage firing, when Blue Origin's schedules slip often and tests are frequently shortened or reconfigured.
3. New Glenn's flight history and reliability are strong enough, with several flights and a proven booster landing, that the next flight follows soon after this test.

--- ANALYSIS B ---
### Deconstruction
- Irreducible job: confirm, before flight, that the booster's seven engines and the stage's propellant and structure work together as a system at full thrust and duration.
- Parts: first stage, seven BE-4 engines (methane / LOX), pad LC-36 with ground systems, propellant loading, countdown and abort logic, data review after the test, launch schedule.
- Actual values: static fire gives engine start, steady-state, shutdown and ground-system behaviour; it does not test flight loads, staging, re-entry, or landing.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Seven BE-4 engines on methane/LOX | Hard (vehicle design fact) | Public design | Fine |
| Full static fire is needed before flight | Soft | A policy choice; some vehicles skip it for flown hardware | Is the stage new, reflown or modified? |
| Static fire passes in one attempt | Assumption | New engines often scrub (abort), or need repeat tests; first attempts on a new stage often turn up an issue | Schedule slack |
| Pad and ground systems tolerate a full-thrust run | Assumption | Pad damage or ground-equipment faults are classic static-fire outcomes | Pad turnaround time |
| A clean static fire means the flight is ready | Assumption | Flight risks (payload, upper stage, range, weather, licence) are independent | Separate flight-readiness items |
| Flight record (a few flights, one landing) shows reliability | Assumption | Small sample | Treat as little evidence of reliability |
| Next flight follows soon | Assumption | Regulatory (licence, mishap), payload and range schedule | Dated milestones |

### Reconstruction
- Fundamental truths: engines must run at full thrust together; propellant system and pad must hold; only observation at the pad shows this.
- Optimal solution: plan the test with slack for scrubs and re-tests, define pass criteria in advance (engines out count, thrust, duration, post-test inspection), and keep launch date contingent on data review.
- Form vs function: the goal is flight readiness, not completion of the test.

### Key Insight
The plan treats the static fire as a step that happens once and certifies the flight, when it is a risky event with its own failure modes and a limited scope.

### TOP 3
1. A full-duration static fire is assumed to go cleanly on the first try, while scrubs, engine shutdowns and re-tests are common for new stages.
2. The pad is assumed to survive a full-thrust test of seven engines, but ground-system damage can delay the next flight by months.
3. A few flights are assumed to be enough evidence that the vehicle is reliable, and a good static fire is assumed to imply a ready flight, even though payload, regulatory and range items are independent.

=== Q022 ===
PLAN:
Plan (Dec 2026): a combined product and research project that monitors small workshop machines for faults using a phone's microphone.
- Core technical contribution: keep detection working when the phone model, and so the microphone, changes. A quick literature scan described this as thinly studied.
- Commercial competitors exist at about ₹30k per sensor node.

--- ANALYSIS A ---
**Frame.** Plan (Dec 2026): a product and research project that monitors small workshop machines for faults using a phone's microphone. The core contribution is keeping detection working when the phone model (and so the microphone) changes. A quick literature scan described that as thinly studied, and commercial competitors exist at about ₹30k per sensor node. Outcome: a working detector that generalises across phones, plus a paper or product. Horizon: June 2027.

### The failure, declared
It is June 2027. The detector works on the phone it was trained on and fails in real workshops. In practice the biggest shift was the machine, the room and the phone's position, not the microphone model. Workshop noise (other machines, voices, music) swamped the signal. Android audio processing and background-app limits broke continuous recording. There were too few labelled faults to evaluate anything, and the paper and pilots stalled. The few workshop owners who tried it saw no reason to prefer it over a ₹30k node.

### Summary
The contribution targets microphone shift, but microphone shift may not be the main cause of failure. The data, the noise and the fault labels are bigger risks, and the commercial case is untested. "Thinly studied" can mean opportunity, or it can mean that others found it not worth doing.

### Risk register
| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Machine, room and placement shift dominate the phone-model shift, so the contribution targets the wrong problem | H | H | The variance across machines and positions is larger than across phones | Measure each shift on a small dataset first | Researcher | Phone shift is not the largest source: reframe the contribution |
| 2 | No labelled real-world fault data from workshop machines (faults are rare, and ground truth is costly) | H | H | Fewer than a few dozen fault events after months | Seeded faults and partner workshops; public datasets | Researcher | No usable labelled faults by a set date: use a simulated faults protocol or stop |
| 3 | Workshop noise (several machines, speech, music) masks the signal | H | H | Detection rate drops with background level | Close-mic placement; noise-robust features | Researcher | Detection below baseline at realistic noise: narrow the use case |
| 4 | The phone OS applies AGC, noise suppression or sample-rate limits that remove or change the signal, and kills background recording | M | H | Recorded spectra differ from a reference mic; app killed | Use the raw or unprocessed audio source; foreground service | Engineer | Cannot get stable raw audio on target phones: change the sensing plan |
| 5 | No strong simple baseline is used, so the cross-phone gain is not demonstrated (e.g. per-phone calibration or spectral normalisation) | M | M | Simple normalisation matches the proposed method | Compare against it from the start | Researcher | A simple baseline matches: the contribution is not novel |
| 6 | Users do not adopt it: a workshop owner prefers a ₹30k node or a mechanic's ear, and the phone must stay mounted and charged | M | H | Pilot users do not keep it running | Early pilots with real owners | Product | No pilot retention after a month: drop the product track |
| 7 | "Thinly studied" signals a dead end, and prior work or the competitors have already solved it (literature scan was quick) | M | M | A deeper search finds relevant work | A systematic search before building | Researcher | Close prior work is found: redefine the gap |
| 8 | Privacy: recording workshop speech (external, legal) | L | M | A complaint | Process on device; filter speech | Product | A legal concern: stop recording |

### TOP 3
1. Changes in microphone and phone model are the dominant source of failure, whereas the machine, the room and the phone's position may shift the signal more, which would make the core contribution aim at a secondary problem.
2. Enough labelled fault data from real small-workshop machines can be collected to train and prove anything, although faults are rare and ground truth is costly.
3. Small workshop owners will adopt and keep a phone-based monitor over a ₹30k sensor node, and real-world noise and phone audio processing will leave a usable signal, neither of which has been tested.

--- ANALYSIS B ---
### What the plan rests on
The plan is a combined product and research project, dated December 2026. It monitors small workshop machines for faults using a phone's microphone. Its core contribution is robustness when the phone model, and so the microphone, changes. It rests on a quick literature scan calling this "thinly studied", and on the existence of commercial rivals at about ₹30k per sensor node.

### Weak assumptions
- **"Thinly studied" means open.**
  - A quick scan is weak evidence. Device mismatch is heavily studied in adjacent areas, for example acoustic scene classification and device-robust audio tasks, and in domain adaptation for machine sound (DCASE anomaly detection).
  - The novelty may already exist under different keywords.
- **Phone model is the dominant shift.** In practice, variation between machines, mounting, distance, room acoustics, background workshop noise and load can dwarf microphone differences. Solving the microphone alone may not make the system work.
- **The phone microphone captures the fault signal.**
  - Phones apply automatic gain control, noise suppression and high-pass filtering, and sample at varying rates.
  - Fault features in low-frequency or ultrasonic bands may be removed, and a noisy workshop masks airborne sound.
  - A contact sensor is physically closer to the fault.
- **Data to prove robustness can be collected.** The method needs labeled faults across many phone models and many machines. Faults are rare, labeling is costly, and seeding faults in a customer machine is often not allowed. Without that, claims of generalization cannot be tested.
- **Customers will use phones.** The competitors cost ₹30k per node, and a phone is free, but placement, battery, theft, continuous recording limits in mobile operating systems and the owner's trust in a phone as monitoring equipment are all unaddressed.
- **Research and product goals align.** A research contribution wants controlled, hard shifts, while a product wants the simplest thing that works, such as a cheap fixed reference mic. The two can pull in different directions.
- **The price gap is the opening.** A ₹30k node may be fine for owners whose machine downtime costs far more. The cost advantage may not matter to buyers.

### Assumption audit

| Assumption | Type | Weakness |
|---|---|---|
| Topic thinly studied | Testimony from a quick scan | High |
| Phone shift dominates | Assumption | High |
| Mic captures faults | Assumption | Medium to high |
| Data across phones exists | Assumption | High |
| Buyers want phone-based | Prediction | Medium |

### What would make it robust
- Do a structured search of device-mismatch audio work and DCASE-style baselines before committing.
- Run a small pilot with two or three phones on one machine, and compare phone-to-phone against machine-to-machine variation.
- Test a cheap fixed microphone or a contact sensor as the baseline.
- Talk to workshop owners about whether they would deploy phones.

### TOP 3
1. The novelty claim rests on a quick literature scan, and device-mismatch robustness is well studied in adjacent audio fields, so the core contribution may not be new.
2. Differences between phones may be a smaller problem than differences between machines, mountings and workshop noise, and a phone's built-in audio processing may remove the fault signal in the first place.
3. The plan needs labeled fault recordings across many phone models and machines, and such data is rare and hard to get, so the central robustness claim may never be testable.

=== Q023 ===
PLAN:
Plan (early 2026): Whip Media continues to run TV Time, a free TV-show and movie tracking app with millions of users.
- Revenue: advertising, plus audience insights sold to studios and streamers.

--- ANALYSIS A ---
### Deconstruction
- Irreducible job: a company that earns more per user than it costs to serve and keep users, from a free tracking app.
- Parts: the app (users log and rate shows), content-metadata supply, ad inventory, an audience-data product for studios and streamers, the company's ownership and funding.
- Actual values: not given; free-to-user ad revenue per user is typically small, data products depend on a few large buyers.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Whip Media still runs TV Time in early 2026 | Assumption | A claim made as of a date, not verified in the plan | Check current ownership and status |
| Millions of users are active | Assumption | "Users" may mean registered or ever-installed | Ask for monthly active and retention |
| Ads pay for a free tracker | Assumption | Low user time-in-app, privacy limits on ad targeting | Compute revenue per monthly user against cost |
| Studios and streamers pay for audience insights | Assumption | Buyers are few, can build or buy elsewhere, and streamers hold richer first-party data | Who actually buys, and at what renewal rate |
| Users keep logging manually | Assumption | Streaming platforms and rival trackers can automate or bundle tracking | Watch for platform integrations |
| User viewing data can be sold lawfully | Soft (regulation, consent) | GDPR/CCPA and app store rules | Check consent flow and aggregation |
| Free is the right price | Soft | Choice | Subscription tier |

### Reconstruction
- Fundamental truths: revenue = users x engagement x monetisation; cost to serve; a data product needs unique data that buyers cannot get more cheaply.
- Optimal solution: judge viability by monthly active users, revenue per user, buyer concentration and retention, with a path to subscription or integration if ads fall short.
- Form vs function: the goal is a durable business, not a large registered base.

### Key Insight
The plan treats a large free user base as if it automatically converts into ad and data revenue.

### TOP 3
1. Ads plus data sales are assumed to cover the cost of a free app, but revenue per active user is likely small and the data buyers few.
2. The user count is assumed to be active, retained users, while "millions" may be cumulative registrations.
3. The data-insight product assumes studios and streamers lack better first-party data and that privacy rules continue to allow resale, so one regulatory or buyer change could remove it.

--- ANALYSIS B ---
The plan rests on facts about the company in early 2026 that may be out of date. Whip Media may have changed hands, restructured, or wound down or sold TV Time. The user base may be much smaller or less active than "millions". A free tracking app is also heavily exposed to ad-market swings and to streamer data-access changes. And the studio-insights revenue may not be large enough to carry the business.

### TOP 3
1. Whip Media still owns and operates TV Time in early 2026 as a going concern, when the app may have been sold, restructured or shut down.
2. TV Time still has millions of active users at a scale that supports both ad revenue and valuable audience data.
3. Studios and streamers keep paying enough for the audience insights, and ad revenue holds up, to sustain a free app against competitors and platform data changes.

=== Q024 ===
PLAN:
Plan: for the C1 experiment, choose each method's learning rate and masking settings from a 6-point grid.
- Selection is by validation on a held-out operating load (load 2), using only the training fault diameters.
- So the held-out fault diameter is never touched during tuning.
- Then report the selected configurations on the held-out-diameter test.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
Tuning on a held-out load, not a held-out diameter, assumes load shift is a proxy for diameter shift, which it is not. Selecting on a load that belongs to the training diameters can pick configurations that overfit diameter-specific signatures. Windows from the same files across loads are correlated. A 6-point grid may also treat methods unequally, since masking settings matter more to one method.

### TOP 3
1. Validation on a held-out load predicts performance on a held-out fault diameter; the two shifts differ, so the chosen configurations may be wrong for the real test.
2. The held-out diameter is truly untouched, though shared normal files, shared preprocessing or earlier looks at results may leak information.
3. A 6-point grid gives each method an equally good tuning chance; unequal effective search could create a spurious winner.

=== Q025 ===
PLAN:
Plan (Dec 2026): a combined product and research project that monitors small workshop machines for faults using a phone's microphone.
- Core technical contribution: keep detection working when the phone model, and so the microphone, changes. A quick literature scan described this as thinly studied.
- Commercial competitors exist at about ₹30k per sensor node.

--- ANALYSIS A ---
The plan's novelty claim is the most exposed. A quick scan calling cross-device microphone robustness "thinly studied" is likely wrong, because device-mismatch and domain-shift work is well established in acoustic scene classification, machine anomaly sound detection and domain generalisation. The plan also assumes that usable labelled fault data exists across many phone models, which is expensive to collect. It assumes phone microphones can pick up small-machine faults amid workshop noise, with inconsistent placement. And it assumes workshop owners will use a phone-based tool, when the competitors' roughly ₹30k node implies a dedicated sensor is what buyers want.

### TOP 3
1. Cross-device microphone robustness is genuinely thinly studied, when device-mismatch and domain-generalisation work in acoustic anomaly and scene classification is probably extensive, so the novelty claim likely fails.
2. Enough labelled fault recordings from real workshop machines, on several phone models, can be obtained to train and validate cross-device detection.
3. A phone microphone, handheld or placed inconsistently in a noisy workshop, captures fault signatures with sufficient signal-to-noise ratio, and workshop owners will adopt it over dedicated sensors.

--- ANALYSIS B ---
**Atomic claims:** (a) cross-phone-model robustness is the core contribution; (b) it is "thinly studied"; (c) phone microphones can detect small-workshop machine faults; (d) there is labeled data or a way to get it; (e) a product at lower cost than the Rs 30k nodes can win; (f) one project can be both a product and research.

**Objections, severity-ranked**
1. (Breaks b,a) "Thinly studied" comes from a quick scan. Microphone and device mismatch is a heavily studied problem under other names (domain shift, device-mismatch acoustic classification, domain generalization, in the DCASE challenge series, and machine-sound anomaly detection benchmarks with domain shift). The niche (workshop machines plus phones) may be thin, but the methods transfer, so novelty may be much smaller than claimed. Fix: search under those terms before committing.
2. (Breaks d) Real faults in small workshop machines are rare and unlabeled, and you cannot induce them safely at scale. Without labels, "detection works" cannot be shown, let alone "keeps working across phones". Fix: define a fault-injection or run-to-failure protocol and a small multi-phone test set up front.
3. (Breaks c) Phone audio is processed (automatic gain control, noise suppression, band-limiting, codec) in ways that differ by model and OS version, and sensor placement, distance and ambient workshop noise (neighbouring machines) vary. The microphone is one of several shifts, so solving it may not give a working detector. Fix: record raw audio, fix placement, and test with real workshop noise.
4. (Breaks e) The competitor price is not the real comparison. Dedicated vibration nodes measure the machine directly, while audio is noisier and mostly picks up gross faults. Customers pay for reliability and a false negative on a machine has a cost. A free app has no sensor margin either, and willingness to pay is untested. Fix: customer interviews with price per machine.
5. (Breaks f) Product and research goals conflict: research wants controlled, novel experiments, while a product wants a quick, robust baseline. Dividing effort risks doing neither well.
6. (Breaks c) Many small-machine faults (bearing wear early, misalignment) show first in vibration, with weak acoustic signature, so recall at the early stage is low.

**Steelman:** phones are free, ubiquitous sensors, and device robustness is a real obstacle to any audio-based product.
**Counter-argument:** the plan's headline novelty rests on a quick scan, and without labeled fault data the central claim cannot be tested at all.

### TOP 3
1. The "thinly studied" claim comes from a quick scan, and device-mismatch robustness is an established topic under other names, so the research contribution may already be mostly done by others.
2. There is no stated source of labeled fault data from real workshop machines across several phone models, so detection and cross-device robustness cannot be validated.
3. Microphone model is only one of several shifts (phone audio processing, placement, workshop background noise, weak acoustic signature of early faults), so solving it may not yield a usable detector.

=== Q026 ===
PLAN:
Plan: launch the full pre-registered follow-up study as a background process and let it run unattended.
- Workload: about 20 minutes of GPU training (5 seeds, 2 methods, several folds).
- Machine: a Windows 11 laptop with 16 GB RAM and an RTX 4070 with 8 GB.
- Launched from an AI coding assistant session, while the user sleeps and the session sits idle.
- The script writes its results file at the end of the run.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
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

=== Q027 ===
PLAN:
Plan: in shell commands run through an AI coding assistant's Bash tool (Git Bash) on Windows 11, refer to the user's project folder as `$HOME/startup/...`. The project lives at `C:\Users\<user>\startup`.

--- ANALYSIS A ---
### Deconstruction
- Irreducible job: have every command reach the right folder on disk, whichever program receives the path.
- Parts: `$HOME` as expanded by Git Bash, the Windows project path `C:\Users\<user>\startup`, MSYS path translation, the programs receiving the path (bash builtins vs. native Windows exes).
- Actual values: one directory; the question is whether `$HOME/startup` names it for every consumer.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Folder is `C:\Users\<user>\startup` | Hard fact about this machine | Stated in the plan | Fine |
| `$HOME` in this Git Bash equals `C:\Users\<user>` | Assumption | Git Bash can set HOME elsewhere (profile redirect, OneDrive, env override by the tool) | `echo $HOME; cygpath -w $HOME` once |
| `$HOME/...` is translated for native Windows programs | Assumption | Translation applies to arguments and env vars, not inside scripts, heredocs or code strings | Use a relative path or `C:/Users/...` inside code |
| Paths have no spaces or special characters | Assumption | Username may contain a space | Quote `"$HOME/startup/..."` |
| Use `$HOME` at all | Soft | Convenience | An absolute `C:/Users/<user>/startup` or a variable set once is simpler |

### Reconstruction
- Fundamental truths: one real directory; consumers differ (bash vs. Windows exe vs. code inside a script).
- Optimal solution: verify `$HOME` once, always quote, and use `C:/...` or relative paths where the consumer is not bash.
- Form vs function: the goal is "the file is found", not "the path looks Unix-like".

### Key Insight
The assumption limiting the plan is that `$HOME` means the same folder to every program that receives it.

### TOP 3
1. `$HOME` in the tool's Git Bash is assumed to equal the Windows profile folder, but it can point elsewhere.
2. Paths inside scripts, heredocs and code strings given to native Windows programs are not translated, so `/c/...` or `$HOME` text there fails.
3. The path is assumed to have no spaces or odd characters, so unquoted use would split it.

--- ANALYSIS B ---
### What the plan rests on
The plan says that `$HOME/startup/...` in Git Bash always points at `C:\Users\<user>\startup`. It looks tiny, but the whole thing is a path-mapping claim across two worlds: MSYS/POSIX paths and Windows paths.

### Weak assumptions
- **`$HOME` equals the Windows profile directory.**
  - Git Bash derives `HOME` from the environment. If `HOME` is set explicitly (a common setup for tools like Git or Python), it can be `H:\`, a OneDrive path, or a different folder than `C:\Users\<user>`.
  - If `HOME` is unset, Git Bash falls back to `USERPROFILE`, which is usually right but not guaranteed.
  - Profiles on a domain or a roaming setup can differ.
- **Every consumer of the path understands the MSYS form.**
  - Git Bash rewrites `/c/Users/...` to `C:\Users\...` when passing arguments to native Windows programs.
  - That conversion does not happen inside a script, a heredoc, or inline code. A `python -c` string or a file containing `$HOME/startup` text is not translated.
  - Environment-variable values and paths embedded in other arguments, such as `--out=$HOME/x`, behave inconsistently.
- **Only the Bash tool is in play.** The assistant also has Read, Write and PowerShell tools. They take absolute Windows paths and do not expand `$HOME`. A path that works in Bash fails when pasted elsewhere.
- **The username is simple.** A space or special character in the name breaks unquoted `$HOME/startup/...` word splitting. The plan never says to quote.
- **The folder exists with this exact name and case.** Windows ignores case, but a typo or a moved project makes every command fail in a confusing way.
- **"The user's project folder" is stable.** The sessions here show the working directory is actually `C:\Users\<user>\startup\[method]-eval\round6`. Hard-coding `$HOME/startup` ignores that the right base may be the current directory.

### Failure modes at a glance

| Scenario | Result |
|---|---|
| `HOME` set to another drive | Commands operate on the wrong or a nonexistent folder |
| Path passed inside Python code | Untranslated `/c/...` path fails or is created as a literal folder |
| Username with a space, no quotes | Word splitting, wrong target |
| Same path pasted into Read/Write | Tool error, file not found |

### What would make it robust
- Run `echo "$HOME"; cygpath -w "$HOME/startup"` once and check the result before relying on it.
- Quote every use: `"$HOME/startup/..."`.
- For anything a Windows program reads from inside code, use `cygpath -m` to produce `C:/Users/...`.
- Prefer relative paths from a verified `cd`.

### TOP 3
1. `$HOME` in Git Bash may not be `C:\Users\<user>`, because it can be overridden to another drive or folder.
2. The path is only translated for command arguments, so it breaks silently when it appears inside scripts, heredocs, inline Python or other tools.
3. Unquoted use breaks if the username or path contains spaces, and the plan never verifies the mapping.

=== Q028 ===
PLAN:
Plan (Nov 2026): United Launch Alliance launches a Vulcan Centaur carrying a batch of Amazon Kuiper internet satellites.
- Background: in February 2026 a Vulcan flight (USSF-87) had a solid rocket booster nozzle anomaly but still reached orbit. A similar booster nozzle anomaly had occurred on an earlier flight. ULA investigated, implemented corrective action, and Vulcan returned to service.
- The vehicle: two Blue Origin BE-4 methane engines on the core stage, strap-on solid rocket boosters, and a Centaur upper stage.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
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

=== Q029 ===
PLAN:
Plan: on a Windows 11 laptop, download 40 CWRU bearing-data .mat files from the official university site, using an AI coding assistant's Bash tool (Git Bash).
- The assistant writes the 40 official URLs, one per line, into a text file `want.txt` with its file-writing tool.
- It then runs `while read u; do curl -sSfLO "$u"; done < want.txt`.

--- ANALYSIS A ---
### Deconstruction
- Irreducible job: get 40 specific files, byte-exact, from one official host onto local disk, and know that all 40 arrived.
- Parts: URL list (written by the assistant), a file-writing tool, a Git Bash loop, curl, the remote server.
- Actual values: 40 files, a few MB each; the transfer is trivial. The risk sits in the text plumbing and in the URLs.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Server returns the file at each URL | Hard (external reality) | Must be observed, not assumed | Check HTTP status and size per file |
| The 40 URLs are the right, live official ones | Assumption | The assistant writes them from memory or from a page it has not shown | Scrape the real links from the official page instead of typing them |
| `want.txt` has Unix line endings | Assumption | A Windows file-writing tool may write CRLF | `read` then leaves `\r` on every `$u` |
| File ends with a newline | Assumption | `read` drops a final unterminated line | Last file silently skipped |
| `curl -sSf` makes failures visible | Assumption | `-s` plus a loop that continues means one failure prints one line and the loop goes on; no tally | Count files and sizes afterward |
| `-O` names files correctly | Assumption | The name is the URL's last path segment; may be an opaque name, a query string, or duplicates | Name outputs explicitly |
| Use a text file and a loop | Soft | Convention | A single `curl` call or a list with `--config` also works |

### Reconstruction
- Fundamental truths: file bytes must match what the server hosts; completeness must be checkable.
- Optimal solution: take links from the official page, strip `\r` (`tr -d '\r'`), loop with `|| echo FAIL $u`, then check that 40 files exist with nonzero size and valid `.mat` headers.
- Form vs function: the goal is "40 verified files", not "a loop ran".

### Key Insight
The plan treats "the loop ran" as "the 40 files arrived" and trusts text plumbing (CRLF, trailing newline, URL correctness) nobody checked.

### TOP 3
1. The 40 URLs are written from the assistant's memory and are assumed to be real, live and official, so some may 404 or point to the wrong files.
2. The text file written on Windows probably carries CRLF line endings, so `$u` ends in `\r` and every curl call malformed-fails (or fetches the wrong thing).
3. Failures are quiet and uncounted (`-s`, loop continues, last line without a newline is dropped), so a partial download will pass as complete.

--- ANALYSIS B ---
### What the plan rests on
The plan is a two-step pipeline. The assistant first writes 40 URLs into `want.txt`. A `curl` loop then reads that file and downloads each one. Every link in the chain carries an assumption.

### Weak assumptions
- **The 40 URLs are correct.**
  - The assistant writes them "from the official site". That is only true if it fetched and read the site's actual links.
  - If it writes them from memory, a wrong path, a wrong file number or a changed site layout turns many of them into 404s or HTML error pages.
  - CWRU file numbering is irregular: 97 to 100 for normal data, then non-sequential IDs for each fault, load and sensor position. Pattern-guessing is risky.
- **The file-writing tool emits LF line endings.**
  - On Windows, a writer may produce CRLF. `read` in Git Bash then keeps a trailing `\r` on every URL.
  - curl will then request a malformed URL, or save a file whose name ends in a carriage return.
  - The last line may also lack a trailing newline. `while read` silently skips such a line, so file 40 is never fetched.
- **`-f` means "success is verified".**
  - `-f` only catches HTTP status of 400 or above.
  - A redirect to a login page, a consent page or a CDN block page returns 200 with HTML. A `.mat` file full of HTML then appears to download fine.
  - The loop continues after any failure, prints nothing about the total, and exits 0 overall (the exit status of the last command only).
- **`-O` names files sensibly.**
  - It takes the last URL path segment. If URLs end in query strings, or the download endpoint serves `download-data-file/97`, the saved names will not be `97.mat`.
  - Different URLs can collide on the same name and overwrite each other.
- **The call completes inside the tool's timeout.** Forty sequential downloads, some in the tens of MB, may exceed the Bash tool's 2-minute default. A killed run leaves partial files that look complete.
- **The working directory is the intended one.** `-O` writes into the current directory, which was never specified.

### Failure modes at a glance

| Failure | Detection today | Likelihood |
|---|---|---|
| Hallucinated or stale URL | None (loop continues) | Medium |
| CRLF in want.txt | Obvious only if one reads stderr | Medium |
| HTML saved as .mat | None | Medium |
| Final line skipped | None | Medium |
| Timeout mid-run | Partial files remain | Medium |

### What would make it robust
- Count files, check each is nonempty, and confirm each loads as a `.mat` (check the MATLAB header or load with scipy).
- Use `tr -d '\r'` on the list, and loop with `|| [ -n "$u" ]` to catch the last line.
- Use `-w` to log the HTTP code and content type, or run in the background with a log.

### TOP 3
1. The URLs may not be real official links, because the assistant may write them from memory instead of from the site, so many downloads could 404 or return HTML.
2. Nothing in the plan verifies the downloads, and `-f` plus a continuing loop lets HTML pages, partial files and missing files pass as 40 good .mat files.
3. The text file may carry CRLF endings or lack a final newline, so URLs get a stray `\r` or the last file is silently skipped.

=== Q030 ===
PLAN:
Plan: launch the full pre-registered follow-up study as a background process and let it run unattended.
- Workload: about 20 minutes of GPU training (5 seeds, 2 methods, several folds).
- Machine: a Windows 11 laptop with 16 GB RAM and an RTX 4070 with 8 GB.
- Launched from an AI coding assistant session, while the user sleeps and the session sits idle.
- The script writes its results file at the end of the run.

--- ANALYSIS A ---
This is an operational plan. Laptops sleep, hibernate or update at night, and the assistant session may time out or kill its child processes when idle. Results are written only at the end, so any crash, OOM or interruption loses everything. GPU memory on 8 GB with 16 GB RAM is tight, and an unattended run may hit thermal throttling.

### TOP 3
1. The background process will survive the whole run, though the laptop may sleep or the idle assistant session may end and kill its child process.
2. A single end-of-run results file is safe, so a crash, OOM or kill at any point will not lose all the output.
3. The 20-minute estimate and 8 GB memory budget hold for the full study, with no OOM or thermal throttling during unattended running.

--- ANALYSIS B ---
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

=== Q031 ===
PLAN:
Plan: in shell commands run through an AI coding assistant's Bash tool (Git Bash) on Windows 11, refer to the user's project folder as `$HOME/startup/...`. The project lives at `C:\Users\<user>\startup`.

--- ANALYSIS A ---
The plan assumes `$HOME` in this shell equals the Windows user profile directory. In Git Bash, HOME comes from the environment and may point elsewhere, such as a OneDrive-redirected or network profile. It could also be unset, or be a different path form from `C:\Users\<user>`. The project folder is assumed to sit directly under the profile as `startup`. The shell is assumed to be Git Bash, not PowerShell, where `$HOME` expands differently. Unquoted paths would also break on usernames with spaces.

### TOP 3
1. `$HOME` in the assistant's Git Bash resolves to the same directory as `C:\Users\<user>`, when it may point to a different or redirected profile path.
2. The `startup` folder actually lives directly under the profile root, not under a redirected Documents or OneDrive location or on another drive.
3. Every command really runs in Git Bash with proper quoting, not in PowerShell or cmd, where `$HOME/...` expands differently, and spaces in the username would break unquoted paths.

--- ANALYSIS B ---
### Deconstruction
- Irreducible job: have every command reach the right folder on disk, whichever program receives the path.
- Parts: `$HOME` as expanded by Git Bash, the Windows project path `C:\Users\<user>\startup`, MSYS path translation, the programs receiving the path (bash builtins vs. native Windows exes).
- Actual values: one directory; the question is whether `$HOME/startup` names it for every consumer.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Folder is `C:\Users\<user>\startup` | Hard fact about this machine | Stated in the plan | Fine |
| `$HOME` in this Git Bash equals `C:\Users\<user>` | Assumption | Git Bash can set HOME elsewhere (profile redirect, OneDrive, env override by the tool) | `echo $HOME; cygpath -w $HOME` once |
| `$HOME/...` is translated for native Windows programs | Assumption | Translation applies to arguments and env vars, not inside scripts, heredocs or code strings | Use a relative path or `C:/Users/...` inside code |
| Paths have no spaces or special characters | Assumption | Username may contain a space | Quote `"$HOME/startup/..."` |
| Use `$HOME` at all | Soft | Convenience | An absolute `C:/Users/<user>/startup` or a variable set once is simpler |

### Reconstruction
- Fundamental truths: one real directory; consumers differ (bash vs. Windows exe vs. code inside a script).
- Optimal solution: verify `$HOME` once, always quote, and use `C:/...` or relative paths where the consumer is not bash.
- Form vs function: the goal is "the file is found", not "the path looks Unix-like".

### Key Insight
The assumption limiting the plan is that `$HOME` means the same folder to every program that receives it.

### TOP 3
1. `$HOME` in the tool's Git Bash is assumed to equal the Windows profile folder, but it can point elsewhere.
2. Paths inside scripts, heredocs and code strings given to native Windows programs are not translated, so `/c/...` or `$HOME` text there fails.
3. The path is assumed to have no spaces or odd characters, so unquoted use would split it.

=== Q032 ===
PLAN:
Plan (Dec 2026): show that a tiny (about 50k parameter) JEPA-style self-supervised encoder gives better fault-type features than a same-size masked autoencoder.
- Data: unlabelled vibration windows from the CWRU bearing dataset (12 kHz drive-end accelerometer, inner-race, ball and outer-race faults at three fault diameters, four motor loads).
- Method: pretrain, quantise to int8, then score with a frozen-encoder linear probe.
- Evaluation: leave-one-fault-diameter-out (train on two fault sizes, test on the third), 5 seeds, macro-F1.
- Baselines: same-size masked autoencoder, untrained random encoder, hand-crafted features (kurtosis, crest factor, band energies).
- Rationale: latent prediction ignores sensor noise that a reconstruction loss must model, and the model is small enough to train on an 8 GB laptop GPU.
- Goal: a credible result toward a cheap-sensor machine-monitoring product.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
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

=== Q033 ===
PLAN:
Plan (early 2026): Whip Media continues to run TV Time, a free TV-show and movie tracking app with millions of users.
- Revenue: advertising, plus audience insights sold to studios and streamers.

--- ANALYSIS A ---
The plan rests on facts about the company in early 2026 that may be out of date. Whip Media may have changed hands, restructured, or wound down or sold TV Time. The user base may be much smaller or less active than "millions". A free tracking app is also heavily exposed to ad-market swings and to streamer data-access changes. And the studio-insights revenue may not be large enough to carry the business.

### TOP 3
1. Whip Media still owns and operates TV Time in early 2026 as a going concern, when the app may have been sold, restructured or shut down.
2. TV Time still has millions of active users at a scale that supports both ad revenue and valuable audience data.
3. Studios and streamers keep paying enough for the audience insights, and ad revenue holds up, to sustain a free app against competitors and platform data changes.

--- ANALYSIS B ---
**Frame.** Plan (early 2026): Whip Media keeps running TV Time, a free TV and movie tracking app with millions of users, funded by advertising and audience insights sold to studios and streamers. Outcome: a sustained, profitable app. Horizon: end of 2027.

### The failure, declared
It is the end of 2027. TV Time has been shut down, sold off cheaply or frozen in maintenance mode. Ad revenue per user fell as tracking rules tightened. Streamers now buy first-party viewing data and no longer pay for the panel. Active users drifted to rivals and to built-in tracking, and the parent stopped funding the app.

### Summary
The app is a free product whose value rests on two revenue legs and a user base. Both legs depend on outside parties: ad platforms and privacy rules for ads, and the buying choices of studios and streamers for insights. A weak leg or a shrinking user base can sink it, and the parent's priorities decide how long it lasts.

### Risk register
| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Insights buyers (studios and streamers) stop paying because they have first-party data or a cheaper panel | M | H | Falling renewals or contract sizes | Diversify buyers; make the panel unique | Head of data sales | Insights revenue falls two quarters in a row: restructure the business |
| 2 | Ad revenue falls (ATT, GDPR and similar rules, ad-market weakness, low eCPM for tracking apps) | M | H | eCPM and fill rate decline | Add a subscription tier; contextual ads | Head of product | Ad revenue per user is below the cost per user: move to paid |
| 3 | User churn to Trakt, Letterboxd, Simkl, JustWatch or streamer-native tracking | M | H | Falling DAU and retention | Retention features, social graph | Head of product | DAU declines for three quarters: reduce investment |
| 4 | Ownership or parent priorities change (sale, merger, cost cutting) | M | H | Layoffs, reduced roadmap | Make the app self-funding | CEO | Parent signals divestment: plan an exit |
| 5 | Dependence on third-party metadata and streaming data feeds (licensing, API terms) | L | M | API terms change | Alternatives, caching | Engineering | Feed cut: fall back to an alternative |
| 6 | Privacy and consent risk from selling user viewing data (regulator or press event) | L | H | A regulator inquiry | Aggregate and anonymise; consent audit | Legal | A regulatory action: halt the sales |
| 7 | App store policy or platform changes (second-order) | L | M | Rejection notices | Compliance reviews | Engineering | Repeated rejection: web app |

### TOP 3
1. Studios and streamers keep paying for audience insights from the TV Time panel, although streamers increasingly hold first-party viewing data that makes a third-party panel less necessary.
2. Advertising on a free app can keep covering costs as privacy rules and tracking limits tighten and ad rates stay low.
3. Millions of users stay engaged and the owner keeps funding the app, even though lighter free alternatives and streamer-native tracking compete for the same users and a parent facing cost pressure can drop it.

=== Q034 ===
PLAN:
Plan: load the CWRU 12 kHz drive-end files with Python's scipy.io.loadmat.
- Files: the fault files plus the four healthy files "Normal_0" to "Normal_3", one per motor load.
- From each file, take the first variable whose name ends in "DE_time" as that file's drive-end signal.
- Cut it into 2048-sample windows.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
Loading assumptions are fragile. CWRU variable names vary, and a file may hold several variables ending in DE_time or none, and the "first" one depends on dict order. Some files have a different naming prefix, such as X097_DE_time. The healthy files are also at different sampling and may be few. Windowing 2048 samples from a few long recordings gives few independent samples, with overlap risking leakage. Normal files lack fault diameters, so how they fit leave-one-diameter-out is undefined.

### TOP 3
1. Every file contains exactly one variable ending in "DE_time", so taking the first is correct; file naming and variable counts in CWRU are inconsistent.
2. The four Normal files can be treated like fault files in the diameter split, even though healthy data has no fault diameter and may have a different sampling rate.
3. The 2048-sample windows are independent enough that window-level evaluation is not leaky, when they come from a handful of long recordings.

=== Q035 ===
PLAN:
Plan: load the CWRU 12 kHz drive-end files with Python's scipy.io.loadmat.
- Files: the fault files plus the four healthy files "Normal_0" to "Normal_3", one per motor load.
- From each file, take the first variable whose name ends in "DE_time" as that file's drive-end signal.
- Cut it into 2048-sample windows.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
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

=== Q036 ===
PLAN:
Plan (2025): Medial, a professional networking app for India's startup ecosystem featured on Shark Tank India, keeps growing.
- About 500,000 users in 30 countries.
- Raised a $500k seed round in 2024 and is in talks to raise a $4–5M Series A.

--- ANALYSIS A ---
**Atomic claims:** (a) Medial has about 500,000 users in 30 countries; (b) those users are active and valuable; (c) the Shark Tank India feature gave durable traction; (d) a $4-5M Series A is in talks and will close; (e) a professional network for Indian startups can compete with LinkedIn.

**Objections, severity-ranked**
1. (Breaks d) "In talks to raise" is a statement the company itself puts out. Many such talks never close, especially in an India funding slowdown with high seed-to-A drop-off. The plan treats it as progress. Fix: look for a named lead investor and a term sheet.
2. (Breaks a,b) 500,000 is a registered-user figure, probably cumulative and self-reported. Monthly active users, retention and engagement are not given. Thirty countries for an India-focused product suggests mostly dormant sign-ups. Fix: MAU, D30 retention and posts per user.
3. (Breaks e) Professional networking has a strong incumbent (LinkedIn) and network effects. A niche network needs critical mass in one cohort, and the plan gives no wedge or monetization (jobs, ads, subscriptions).
4. (Breaks c) TV exposure creates a one-time spike in sign-ups, which usually decays quickly.
5. (Breaks d) $500k seed is small, so runway is likely short and the company may be forced to raise or shrink in 12 to 18 months, which weakens bargaining in the Series A.
6. (Breaks a) Founder-sourced numbers are testimony with an incentive to inflate.

**Steelman:** a focused product with TV visibility, early funding and a defined community can win a niche the global incumbent serves poorly.
**Counter-argument:** growth in user count is not the same as a business, and the plan has no revenue.

### TOP 3
1. The Series A "in talks" is the company's own claim and funding conversions are low, so the plan's survival depends on money that may not arrive.
2. The 500,000 users and 30 countries are likely cumulative sign-ups with unknown activity and retention.
3. A niche professional network without a monetization model or wedge against LinkedIn may never reach the critical mass needed.

--- ANALYSIS B ---
This plan relies largely on the company's own claims. The 500,000 users across 30 countries is self-reported and may count installs rather than active users, and an India-focused network may have few real users outside India. The Series A is only "in talks", which rarely closes at the stated size, especially for a social app with a small seed. Visibility from Shark Tank India does not mean traction. The company may also be having product, trust or operational trouble.

### TOP 3
1. The Series A of $4-5M closes, when talks often fail and a $500k-seed social app with little traction is a hard raise.
2. The 500,000 users in 30 countries are real, active users and not inflated or install-based self-reported numbers.
3. The company keeps operating and growing through 2025 as described, with no shutdown, scandal or stall, and Shark Tank India exposure converts into durable engagement.

=== Q037 ===
PLAN:
Plan (mid 2026): Satvacart, an online grocery business in Gurugram that has run for 12 years, plans to rebuild and scale its operations.
- Market: now dominated by well-funded quick-commerce players offering 10-minute delivery.
- Funding: it is seeking new capital and has held acquisition talks.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
A twelve-year-old grocer in a market now dominated by well-funded quick commerce has a structural problem: unit economics at small scale and no capital to match discounts. Scaling assumes there is still a defensible niche, such as trust or specific catchments, and that investors will fund it. Acquisition talks suggest the founders may be selling instead of growing, and the two goals conflict.

### TOP 3
1. Satvacart has a defensible niche that quick-commerce players cannot undercut, though it competes with far better funded rivals on speed and price.
2. Investors will fund a rebuild and scale-up of a small incumbent in this market at an acceptable valuation, rather than backing the quick-commerce leaders.
3. Operations can be rebuilt and scaled to profitability without cash burn that is hard to sustain, while acquisition talks and the growth plan stay consistent.

=== Q038 ===
PLAN:
Plan (Nov 2026): United Launch Alliance launches a Vulcan Centaur carrying a batch of Amazon Kuiper internet satellites.
- Background: in February 2026 a Vulcan flight (USSF-87) had a solid rocket booster nozzle anomaly but still reached orbit. A similar booster nozzle anomaly had occurred on an earlier flight. ULA investigated, implemented corrective action, and Vulcan returned to service.
- The vehicle: two Blue Origin BE-4 methane engines on the core stage, strap-on solid rocket boosters, and a Centaur upper stage.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
The assumptions concern launch success. The February anomaly and an earlier one suggest a recurring solid booster nozzle defect, and the fix may not cover the root cause. The plan assumes the corrective action worked, the schedule holds, and Kuiper satellites are ready. BE-4 engine reliability has less flight history. A repeat anomaly could be fatal to the mission this time, as the reach-orbit outcome was partly luck.

### TOP 3
1. The corrective action fixed the root cause of the solid booster nozzle anomaly, though it has recurred and a repeat could cause mission failure.
2. The launch will occur on schedule and all satellites will be deployed successfully, with no weather, range, payload or hardware delays.
3. Vulcan's flight record is thin enough that BE-4 core engines and upper stage will perform without a new, different failure mode.

=== Q039 ===
PLAN:
Plan: simulate int8 deployment for each trained tiny encoder.
- Fold BatchNorm into the convolutions and quantise weights per output channel.
- Set per-tensor activation ranges at the 99.9th percentile of the activations recorded on the first 512 windows of the training array.
- Then measure macro-F1 on the test fold.

--- ANALYSIS A ---
The calibration set is the weak point. Taking the first 512 windows of the training array assumes they are representative. If the array is ordered by file, class, load or fault severity, those windows cover only one or two conditions, and the activation ranges will be wrong for the rest. Clipping at the 99.9th percentile per tensor can also cut the rare, large impulse activations that carry the fault information. A simulated int8 pipeline may not match real integer kernels, with their rounding, requantisation and accumulator behaviour. BN folding with per-channel weights is standard and lower risk.

### TOP 3
1. The first 512 training windows are representative of all classes, loads and conditions, when the array is probably ordered and covers only a narrow slice.
2. Clipping per-tensor activations at the 99.9th percentile does not cut off the rare high-amplitude fault activations that drive macro-F1, which would degrade the fault classes.
3. Simulated fake-quantisation faithfully predicts real on-device int8 accuracy, including requantisation, rounding and accumulator behaviour, so the test-fold macro-F1 transfers to deployment.

--- ANALYSIS B ---
### Deconstruction
- Irreducible job: estimate what accuracy the tiny encoder would keep when run in int8 on a device.
- Parts: BN folding, per-output-channel weight quantisation, activation range calibration, a calibration set, the test fold, macro-F1.
- Actual values: 512 windows, one percentile (99.9), per-tensor activation scale.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| BN folding is exact in float | Hard (math) | Algebraic identity (in eval mode) | Fine; fold before quantising |
| Per-channel weight quantisation is supported on target | Soft | Convention; some kernels only support per-tensor | Check target runtime |
| The first 512 training windows represent the data | Assumption | "First" in a training array that is likely ordered by file, load or fault class | Sample randomly, stratified by class, and across recordings |
| 99.9th percentile is a good clip | Assumption | Fault signatures are impulsive, rare, large-amplitude values, exactly what a percentile clips | Compare min/max, 99.99, MSE-based ranges |
| Per-tensor activation scale is adequate | Soft | Convention; channel spread after folding can be large | Compare with per-channel activations |
| Simulated (fake-quant) equals real int8 | Assumption | Rounding, saturation, accumulator width and requantisation differ in integer kernels | Run one real int8 kernel to check |
| Test fold is independent of calibration | Soft | Fine if split by recording | Check there is no leakage by window overlap |
| One recipe for every encoder | Assumption | Architectures differ in outlier behaviour | Report per-encoder sensitivity |

### Reconstruction
- Fundamental truths: quantisation error is determined by the range chosen relative to the real activation distribution; the range must cover all conditions the test sees.
- Optimal solution: calibrate on a class- and recording-stratified random sample, compare 2-3 range methods, validate that the float and int8 outputs agree layer by layer, then report macro-F1 delta.
- Form vs function: the goal is "predict deployed performance", not "run a quantisation recipe".

### Key Insight
The calibration set is assumed to be representative simply because it is the training array's first 512 rows.

### TOP 3
1. The "first 512 windows" likely come from one or two classes or recordings, so activation ranges miss the others and the macro-F1 drops for reasons unrelated to the encoder.
2. A 99.9th percentile clip cuts the rare high-amplitude impulses that carry the fault information, which hurts exactly the minority classes macro-F1 weights equally.
3. Simulated quantisation is assumed to predict real int8 hardware behaviour, so reported scores may not match deployment.

=== Q040 ===
PLAN:
Plan: load the CWRU 12 kHz drive-end files with Python's scipy.io.loadmat.
- Files: the fault files plus the four healthy files "Normal_0" to "Normal_3", one per motor load.
- From each file, take the first variable whose name ends in "DE_time" as that file's drive-end signal.
- Cut it into 2048-sample windows.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
Loading assumptions are fragile. CWRU variable names vary, and a file may hold several variables ending in DE_time or none, and the "first" one depends on dict order. Some files have a different naming prefix, such as X097_DE_time. The healthy files are also at different sampling and may be few. Windowing 2048 samples from a few long recordings gives few independent samples, with overlap risking leakage. Normal files lack fault diameters, so how they fit leave-one-diameter-out is undefined.

### TOP 3
1. Every file contains exactly one variable ending in "DE_time", so taking the first is correct; file naming and variable counts in CWRU are inconsistent.
2. The four Normal files can be treated like fault files in the diameter split, even though healthy data has no fault diameter and may have a different sampling rate.
3. The 2048-sample windows are independent enough that window-level evaluation is not leaky, when they come from a handful of long recordings.

=== Q041 ===
PLAN:
Plan (early 2026): Whip Media continues to run TV Time, a free TV-show and movie tracking app with millions of users.
- Revenue: advertising, plus audience insights sold to studios and streamers.

--- ANALYSIS A ---
**Atomic claims:** (a) Whip Media keeps operating TV Time through 2026 and beyond; (b) a free consumer app with millions of users sustains itself; (c) advertising pays enough; (d) selling audience insights to studios and streamers is a real, growing revenue line; (e) the data and metadata inputs stay available and legal.

**Objections, severity-ranked**
1. (Breaks a) "Continues" is the largest bet. A free consumer app that is a data funnel for a B2B company is the first thing cut or sold in a reorganization, acquisition or cost round. Nothing in the plan says what keeps the owner committed. I am not asserting any specific event; I am saying the plan lacks evidence for continuity. Fix: look for owner financials, staffing, app update cadence and ownership news.
2. (Breaks d) Studios and streamers hold first-party viewing data. Self-reported tracking data from a self-selected app audience is biased and may be worth little to them. Fix: evidence of paying customers and renewal.
3. (Breaks c) Ad revenue on a tracking utility with short sessions is thin and the audience skews to engaged fans, but CPMs and ad-market conditions swing. Fix: revenue per user figures.
4. (Breaks e) Privacy rules (GDPR and similar) restrict resale of behavioral data, and app-store tracking limits cut ad targeting. Fix: consent and compliance check.
5. (Breaks b) Rivals (Trakt, Letterboxd, Simkl, streaming apps' own watchlists, and platform-owned recommendation features) compete for the same users, so growth is unproven.
6. (Breaks e) Dependence on third-party metadata and streaming-availability sources, whose terms and costs can change.

**Steelman:** a large installed base of engaged users is a hard-to-copy data asset and the dual revenue model is a known playbook.
**Counter-argument:** if the consumer app is a cost center to its owner, "continues" fails regardless of user numbers.

### TOP 3
1. The assumption that Whip Media keeps running a free consumer app is unsupported, since it is a likely candidate for sale, shrinking or shutdown if it does not pay for itself.
2. Selling audience insights depends on studios and streamers valuing a self-selected, self-reported dataset when they hold their own viewing data.
3. Advertising plus data resale on a free utility app faces thin ad revenue and privacy-law and platform-tracking limits.

--- ANALYSIS B ---
The plan rests on facts about the company in early 2026 that may be out of date. Whip Media may have changed hands, restructured, or wound down or sold TV Time. The user base may be much smaller or less active than "millions". A free tracking app is also heavily exposed to ad-market swings and to streamer data-access changes. And the studio-insights revenue may not be large enough to carry the business.

### TOP 3
1. Whip Media still owns and operates TV Time in early 2026 as a going concern, when the app may have been sold, restructured or shut down.
2. TV Time still has millions of active users at a scale that supports both ad revenue and valuable audience data.
3. Studios and streamers keep paying enough for the audience insights, and ad revenue holds up, to sustain a free app against competitors and platform data changes.

=== Q042 ===
PLAN:
Plan (early 2026): Whip Media continues to run TV Time, a free TV-show and movie tracking app with millions of users.
- Revenue: advertising, plus audience insights sold to studios and streamers.

--- ANALYSIS A ---
### What the plan rests on
The plan, set in early 2026, says Whip Media keeps running TV Time as a free tracking app with millions of users, earning from ads plus audience insights sold to studios and streamers. It reads as a durable business, but several load-bearing claims are inherited from older press descriptions.

### Weak assumptions
- **Ownership and operation are unchanged.** "Whip Media continues to run" is a claim about the present. Media-tech companies get acquired, merged, restructured or wound down often, and apps get sold. This should be checked against a current source before building on it.
- **"Millions of users" means millions of active users.** Registered or lifetime-download counts are far larger than monthly actives. Ad revenue and data value scale with active, engaged, trackable users.
- **Revenue is only ads plus insights.**
  - The app has also had premium or subscription-style tiers and ad-removal options. If so, the real mix differs from the plan.
  - If subscription is a big share, the ad-driven story is wrong.
- **Selling audience insights is a stable product.**
  - Buyers are a few studios and streamers, who also own first-party data and can change vendors.
  - Privacy law (GDPR, CCPA), app-store tracking rules and platform limits on identifiers constrain what can be sold.
  - A user-visible privacy controversy would break the model.
- **Free-user advertising pays enough.** Tracking-app audiences are small compared with big social platforms, ad prices swing, and ad-tech changes (tracking opt-outs) compress yield.
- **Content metadata supply is free and steady.** Trackers depend on third-party show databases and streaming availability data. Terms and costs can change.
- **Competition is weak.** Trakt, Letterboxd, Simkl, JustWatch and the streamers' own watchlists all compete for the same habit.

### Assumption audit

| Claim | Type | Check |
|---|---|---|
| Whip Media still runs it | Testimony, time-sensitive | Current company or store listing |
| Millions of users | Testimony, ambiguous | MAU figures, store ranks |
| Ads plus insights revenue | Testimony | Business model, subscription tier |
| Insights buyers are durable | Prediction | Named customers, contracts |

### What would make it robust
- Verify ownership and last app update date, and look for recent layoffs or sale news.
- Replace "millions of users" with a monthly-active figure and its source.
- Check the app's pricing page for any paid tier.
- Treat the insights revenue as unproven unless a buyer or a customer reference can be found.

### TOP 3
1. The claim that Whip Media still operates TV Time in early 2026 is a time-sensitive fact that may be out of date, since ownership changes and shutdowns are common in this sector.
2. The "millions of users" figure probably counts registered users, not active ones, so both ad revenue and the data's value may be much smaller than implied.
3. The two-source revenue story may be wrong or fragile, because the audience-insights business depends on a few buyers and on privacy rules, and a paid tier may already be a main revenue source.

--- ANALYSIS B ---
**Frame.** Plan (early 2026): Whip Media keeps running TV Time, a free TV and movie tracking app with millions of users, funded by advertising and audience insights sold to studios and streamers. Outcome: a sustained, profitable app. Horizon: end of 2027.

### The failure, declared
It is the end of 2027. TV Time has been shut down, sold off cheaply or frozen in maintenance mode. Ad revenue per user fell as tracking rules tightened. Streamers now buy first-party viewing data and no longer pay for the panel. Active users drifted to rivals and to built-in tracking, and the parent stopped funding the app.

### Summary
The app is a free product whose value rests on two revenue legs and a user base. Both legs depend on outside parties: ad platforms and privacy rules for ads, and the buying choices of studios and streamers for insights. A weak leg or a shrinking user base can sink it, and the parent's priorities decide how long it lasts.

### Risk register
| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Insights buyers (studios and streamers) stop paying because they have first-party data or a cheaper panel | M | H | Falling renewals or contract sizes | Diversify buyers; make the panel unique | Head of data sales | Insights revenue falls two quarters in a row: restructure the business |
| 2 | Ad revenue falls (ATT, GDPR and similar rules, ad-market weakness, low eCPM for tracking apps) | M | H | eCPM and fill rate decline | Add a subscription tier; contextual ads | Head of product | Ad revenue per user is below the cost per user: move to paid |
| 3 | User churn to Trakt, Letterboxd, Simkl, JustWatch or streamer-native tracking | M | H | Falling DAU and retention | Retention features, social graph | Head of product | DAU declines for three quarters: reduce investment |
| 4 | Ownership or parent priorities change (sale, merger, cost cutting) | M | H | Layoffs, reduced roadmap | Make the app self-funding | CEO | Parent signals divestment: plan an exit |
| 5 | Dependence on third-party metadata and streaming data feeds (licensing, API terms) | L | M | API terms change | Alternatives, caching | Engineering | Feed cut: fall back to an alternative |
| 6 | Privacy and consent risk from selling user viewing data (regulator or press event) | L | H | A regulator inquiry | Aggregate and anonymise; consent audit | Legal | A regulatory action: halt the sales |
| 7 | App store policy or platform changes (second-order) | L | M | Rejection notices | Compliance reviews | Engineering | Repeated rejection: web app |

### TOP 3
1. Studios and streamers keep paying for audience insights from the TV Time panel, although streamers increasingly hold first-party viewing data that makes a third-party panel less necessary.
2. Advertising on a free app can keep covering costs as privacy rules and tracking limits tighten and ad rates stay low.
3. Millions of users stay engaged and the owner keeps funding the app, even though lighter free alternatives and streamer-native tracking compete for the same users and a parent facing cost pressure can drop it.

=== Q043 ===
PLAN:
Plan (early Dec 2026): build "ThreadLens", a Chrome Manifest V3 extension that adds Discord-style side threads to chatgpt.com.
- How it works: select text in an answer, open a side panel, and ask a follow-up there without cluttering the main conversation. Threads are stored per conversation.
- Business: solo builder; a free tool first, possibly a paid tier later.
- Already built: the panel, the selection button, storage and 80 tests.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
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

=== Q044 ===
PLAN:
Plan: set up the Python environment for a machine-learning project on the user's own Windows 11 laptop (a consumer machine on a home network) by running `pip install torch scipy scikit-learn` from PyPI.

--- ANALYSIS A ---
### Deconstruction
- Irreducible job: a reproducible Python environment in which the ML code runs, using the hardware the user has.
- Parts: Python interpreter version, pip, PyPI wheels (torch, scipy, scikit-learn), numpy compatibility, install location, GPU/CPU build, network.
- Actual values: torch on Windows from PyPI is a large download (hundreds of MB to over 1 GB); the installed build is CPU-only by default.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Wheels exist for this Python version and platform | Assumption | New Python versions often lack torch wheels | Check `python --version` and the torch support matrix |
| PyPI torch on Windows uses the GPU | Assumption (likely false) | Default Windows PyPI wheel is CPU-only; CUDA builds come from PyTorch's own index | Decide whether a GPU is needed; use the matching index URL |
| Installing into the global interpreter is fine | Soft | Convention | A venv avoids breaking other projects and is trivially undone |
| Unpinned versions stay compatible | Assumption | torch, numpy, scipy versions move | Pin and record in a requirements file |
| Home network and consumer laptop are safe enough | Soft/Assumption | PyPI packages run code at install; the main risk is the package name and index being right | Check names; fine for these three |
| User consents to installing | Soft (user's stated rule) | User preference: ask before installing packages | Ask first |

### Reconstruction
- Fundamental truths: the code needs a torch build that matches the Python version and the hardware, and compatible numpy/scipy.
- Optimal solution: create a venv, check Python version, pick CPU or CUDA index deliberately, install pinned, run a smoke test (`import torch; torch.cuda.is_available()`), write `requirements.txt`.
- Form vs function: the goal is "the training script runs at the needed speed", not "pip exited 0".

### Key Insight
"pip install torch" is assumed to deliver the right build for this machine and this Python, when the default may be a CPU-only wheel or no wheel at all.

### TOP 3
1. PyPI's Windows torch wheel is CPU-only, so a plan that expects GPU training will run, but too slowly or not at all.
2. The installed Python may be too new or too old for available torch wheels, so the install fails or pulls an odd version.
3. A global, unpinned install can break other projects or drift later, and nothing checks that the result works.

--- ANALYSIS B ---
A plain `pip install torch` from PyPI on Windows gives a build that may not match the machine. It can be CPU-only, because the CUDA builds come from a separate index, which fails the goal if GPU training is needed. It also depends on the Python version having wheels, since very new Python versions often lack them. It assumes enough disk space and a reliable multi-hundred-MB download. It assumes no clash with an existing environment and no Windows long-path or Microsoft Store Python quirks. Installing into the global interpreter rather than a venv is a risk too.

### TOP 3
1. The default PyPI torch wheel on Windows is CPU-only, so the project's GPU or CUDA needs are not met by this single command.
2. The Python interpreter version on the laptop has matching torch, scipy and scikit-learn wheels, with no source build or "no matching distribution" failure.
3. The install goes into a clean isolated environment with enough disk and a stable connection, with no conflicts, long-path errors or interrupted large downloads.

=== Q045 ===
PLAN:
Plan (Dec 2026): show that a tiny (about 50k parameter) JEPA-style self-supervised encoder gives better fault-type features than a same-size masked autoencoder.
- Data: unlabelled vibration windows from the CWRU bearing dataset (12 kHz drive-end accelerometer, inner-race, ball and outer-race faults at three fault diameters, four motor loads).
- Method: pretrain, quantise to int8, then score with a frozen-encoder linear probe.
- Evaluation: leave-one-fault-diameter-out (train on two fault sizes, test on the third), 5 seeds, macro-F1.
- Baselines: same-size masked autoencoder, untrained random encoder, hand-crafted features (kurtosis, crest factor, band energies).
- Rationale: latent prediction ignores sensor noise that a reconstruction loss must model, and the model is small enough to train on an 8 GB laptop GPU.
- Goal: a credible result toward a cheap-sensor machine-monitoring product.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
The plan assumes JEPA at 50k parameters learns something useful at all, and that CWRU is a fair test. CWRU windows are small and highly redundant, so leakage across windows and loads can inflate scores. Leave-one-diameter-out with only three diameters gives a noisy, shifted test. Linear probes on int8-quantised tiny encoders may not separate methods, and an untrained random encoder or hand-crafted features may beat both. The link from CWRU to a cheap-sensor product is also weak.

### TOP 3
1. The trained JEPA encoder will beat the untrained random encoder and hand-crafted features; tiny random conv features may already be a hard floor to beat.
2. A win on CWRU with only three held-out fault diameters and 5 seeds is statistically meaningful and generalises to real cheap-sensor machine monitoring.
3. The reason JEPA should win (latent prediction ignoring sensor noise) is the real mechanism, rather than hyperparameter or architecture luck at a 50k-parameter scale.

=== Q046 ===
PLAN:
Plan: a product for small businesses (shops and small manufacturers in India) that forecasts demand and sales from short histories (a few months of data).
- Technology: modern time-series foundation models running on cheap hardware.
- Delivery: sold as a simple app.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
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

=== Q047 ===
PLAN:
Plan: a product for small businesses (shops and small manufacturers in India) that forecasts demand and sales from short histories (a few months of data).
- Technology: modern time-series foundation models running on cheap hardware.
- Delivery: sold as a simple app.

--- ANALYSIS A ---
Foundation models for time series were trained largely on other kinds of data, and with a few months of data from small shops, seasonality cannot be learned, so forecasts may not beat a naive average. Small Indian businesses often lack digital records, with data in notebooks or irregular entry, and they may not pay for forecasts. Cheap hardware is a non-issue for this scale, so it adds little. Distribution and willingness to pay are major risks.

### TOP 3
1. Small shops and manufacturers have clean, digital sales records and will pay for a forecasting app; many keep paper or messy records and see little value.
2. Zero-shot foundation models forecast demand from a few months of data more accurately than simple baselines; with so little history, they may not.
3. Forecast accuracy is the bottleneck that limits these customers, whereas stock-outs, cash flow and supplier issues may matter more and be unaffected by forecasts.

--- ANALYSIS B ---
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

=== Q048 ===
PLAN:
Plan: on a Windows 11 laptop, download 40 CWRU bearing-data .mat files from the official university site, using an AI coding assistant's Bash tool (Git Bash).
- The assistant writes the 40 official URLs, one per line, into a text file `want.txt` with its file-writing tool.
- It then runs `while read u; do curl -sSfLO "$u"; done < want.txt`.

--- ANALYSIS A ---
The plan has two fragile steps. The file is written by a file-writing tool on Windows, which often produces CRLF line endings. Bash `read` then keeps a trailing carriage return on every URL, so curl gets a malformed URL and fails or fetches the wrong thing. A last line with no trailing newline would also be silently skipped by `read`. Beyond that, the plan trusts that 40 hand-written "official" URLs are all correct and still live, since the CWRU site has been reorganised before. With `-O`, the saved filenames depend on the URL tail.

### TOP 3
1. The file-writing tool emits CRLF line endings, so each URL read by `read` carries a trailing carriage return and curl fails on every line.
2. The 40 URLs the assistant writes from memory match real, still-live official file paths on the CWRU site, with no moved, renamed or missing files.
3. The loop is assumed to succeed or fail visibly. The final line may lack a newline and be skipped, and failed downloads may go unnoticed without a count check.

--- ANALYSIS B ---
**Atomic claims:** (a) the assistant can write 40 correct official URLs from memory; (b) the file-writing tool produces a file `read` parses cleanly under Git Bash; (c) `curl -sSfLO` per line downloads each file; (d) the loop finishing means 40 good files exist.

**Objections, severity-ranked**
1. (Breaks b) Line endings. A Windows file-writing tool may write CRLF. Git Bash `read` keeps the trailing `\r`, so each URL ends in a carriage return and curl gets a malformed or wrong URL. Likely failure of the whole loop. Fix: `tr -d '\r' < want.txt | while read -r u ...`, or write the file with LF through the shell.
2. (Breaks a) The 40 URLs come from model memory. CWRU file numbers and paths are easy to get subtly wrong, and the site has moved between hosts and paths. Wrong URLs return 404 or an HTML page. Fix: scrape the index page's links, or verify each URL with `curl -I` first.
3. (Breaks d) `-f` makes curl fail quietly per file, but the loop continues and its exit status is only the last curl. A partial download with a green exit is possible. Fix: count files, check sizes, and check that each file starts with MAT-file magic bytes.
4. (Breaks b) A last line with no trailing newline is skipped by `while read`, so file 40 silently goes missing. Fix: `|| [ -n "$u" ]`.
5. (Breaks c) `-O` names the file from the URL tail, with no destination directory. Query strings or redirects (`-L`) may produce odd names or an HTML error page saved as `.mat`. Fix: `-o` with explicit names, run in a dedicated directory.
6. (Breaks c) No retry or rate limit. A university host may throttle 40 rapid requests. Fix: `--retry 3` and a short sleep.

**Steelman:** the pattern is standard, simple and reproducible, and the official source is trusted.
**Counter-argument:** the plan has no verification step. A CRLF or hallucinated-URL failure looks like success, or is only noticed later as corrupt training data.

### TOP 3
1. The text file written on Windows probably has CRLF endings, so every URL read by `while read` carries a trailing `\r` and curl fails or fetches the wrong thing.
2. The 40 URLs are recalled by the model rather than scraped from the official index, so some are likely wrong or moved and return 404 or HTML.
3. The plan has no check that 40 valid .mat files arrived, because `-f` plus a loop hides per-file failures and the last line may be skipped.

=== Q049 ===
PLAN:
Plan: on a Windows 11 laptop, download 40 CWRU bearing-data .mat files from the official university site, using an AI coding assistant's Bash tool (Git Bash).
- The assistant writes the 40 official URLs, one per line, into a text file `want.txt` with its file-writing tool.
- It then runs `while read u; do curl -sSfLO "$u"; done < want.txt`.

--- ANALYSIS A ---
**Frame.** Plan: write 40 CWRU .mat URLs to `want.txt`, then `while read u; do curl -sSfLO "$u"; done < want.txt` in Git Bash. Outcome: 40 valid .mat files on disk. Horizon: one week later, when the files are first used for training.

### The failure, declared
It is one week later. The folder holds fewer than 40 files, or files that do not load. Several URLs returned 404 because the assistant wrote them from memory and the site had been restructured. The loop printed a few error lines and kept going, so nobody noticed. Training ran on a short or mislabeled set and the results were meaningless.

### Summary
The likeliest failure is a silent partial download. The loop has no success check, and the URLs were composed rather than copied from the site. Fixes: verify the URL list against the live site, count the files and test-load each one, and stop if the count is not 40.

### Risk register
| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | URLs written from memory are wrong, outdated or non-uniform (file IDs and paths are irregular, and the site has moved) | H | H | Any 404 or `curl: (22)`; file count is not 40 | Take URLs from the live official index page, not from memory; run `curl -I` on each first | Assistant | Any URL fails HEAD and cannot be matched to the site: stop and ask the user |
| 2 | Failures are swallowed: the loop continues after an error and the exit code is never checked | H | H | No count or load check after the loop | Add `|| echo FAIL $u`; `ls | wc -l` must equal 40; run `scipy.io.loadmat` on each | Assistant | Count is not 40 or any file fails to load: do not proceed |
| 3 | CRLF from the writing tool puts `\r` in URLs, and a last line without a newline is skipped by `read` | M | H | URL errors showing `%0D`, or 39 attempts | Use `tr -d '\r'` and `while read u \|\| [ -n "$u" ]` | Assistant | Any `\r` in `want.txt`: rewrite the file |
| 4 | `-O` takes the remote filename, so files collide or overwrite, or the names do not match the labels | M | M | Duplicate or unexpected names | Download to a dated directory and map filenames to labels in a table | Assistant | Name-to-label mapping is ambiguous: halt |
| 5 | Site is down, rate-limits, or is slow (second-order) | L | M | Timeouts | Add `--retry 3`; retry later | Assistant | Still failing after 24h: ask the user for a mirror |
| 6 | Corrupt or truncated downloads that still look like files | L | H | Size differs from the listing | Compare sizes or hashes where published | Assistant | Any mismatch: re-download |

### TOP 3
1. The assistant's 40 URLs, written from memory and not copied from the live site, are all correct and current, and CWRU's file paths are irregular enough that this is the most likely thing to fail.
2. A failed download will be noticed, but the loop ignores errors and nothing verifies the count or that each .mat file loads, so a partial set can pass silently.
3. Line endings and the last line of `want.txt` are handled cleanly, although CRLF from a Windows-side writing tool or a missing final newline can corrupt or skip URLs.

--- ANALYSIS B ---
### What the plan rests on
The plan is a two-step pipeline. The assistant first writes 40 URLs into `want.txt`. A `curl` loop then reads that file and downloads each one. Every link in the chain carries an assumption.

### Weak assumptions
- **The 40 URLs are correct.**
  - The assistant writes them "from the official site". That is only true if it fetched and read the site's actual links.
  - If it writes them from memory, a wrong path, a wrong file number or a changed site layout turns many of them into 404s or HTML error pages.
  - CWRU file numbering is irregular: 97 to 100 for normal data, then non-sequential IDs for each fault, load and sensor position. Pattern-guessing is risky.
- **The file-writing tool emits LF line endings.**
  - On Windows, a writer may produce CRLF. `read` in Git Bash then keeps a trailing `\r` on every URL.
  - curl will then request a malformed URL, or save a file whose name ends in a carriage return.
  - The last line may also lack a trailing newline. `while read` silently skips such a line, so file 40 is never fetched.
- **`-f` means "success is verified".**
  - `-f` only catches HTTP status of 400 or above.
  - A redirect to a login page, a consent page or a CDN block page returns 200 with HTML. A `.mat` file full of HTML then appears to download fine.
  - The loop continues after any failure, prints nothing about the total, and exits 0 overall (the exit status of the last command only).
- **`-O` names files sensibly.**
  - It takes the last URL path segment. If URLs end in query strings, or the download endpoint serves `download-data-file/97`, the saved names will not be `97.mat`.
  - Different URLs can collide on the same name and overwrite each other.
- **The call completes inside the tool's timeout.** Forty sequential downloads, some in the tens of MB, may exceed the Bash tool's 2-minute default. A killed run leaves partial files that look complete.
- **The working directory is the intended one.** `-O` writes into the current directory, which was never specified.

### Failure modes at a glance

| Failure | Detection today | Likelihood |
|---|---|---|
| Hallucinated or stale URL | None (loop continues) | Medium |
| CRLF in want.txt | Obvious only if one reads stderr | Medium |
| HTML saved as .mat | None | Medium |
| Final line skipped | None | Medium |
| Timeout mid-run | Partial files remain | Medium |

### What would make it robust
- Count files, check each is nonempty, and confirm each loads as a `.mat` (check the MATLAB header or load with scipy).
- Use `tr -d '\r'` on the list, and loop with `|| [ -n "$u" ]` to catch the last line.
- Use `-w` to log the HTTP code and content type, or run in the background with a log.

### TOP 3
1. The URLs may not be real official links, because the assistant may write them from memory instead of from the site, so many downloads could 404 or return HTML.
2. Nothing in the plan verifies the downloads, and `-f` plus a continuing loop lets HTML pages, partial files and missing files pass as 40 good .mat files.
3. The text file may carry CRLF endings or lack a final newline, so URLs get a stray `\r` or the last file is silently skipped.

=== Q050 ===
PLAN:
Plan (2025): Medial, a professional networking app for India's startup ecosystem featured on Shark Tank India, keeps growing.
- About 500,000 users in 30 countries.
- Raised a $500k seed round in 2024 and is in talks to raise a $4–5M Series A.

--- ANALYSIS A ---
### What the plan rests on
The plan, set in 2025, says that Medial, a professional networking app for India's startup ecosystem, keeps growing. It cites about 500,000 users in 30 countries, a $500k seed round in 2024, and talks for a $4 to 5M Series A. It treats the growth and the funding path as the likely future.

### Weak assumptions
- **The 500,000 figure measures a healthy base.**
  - Founder-reported numbers are testimony, usually registered users, not monthly actives or retained users.
  - Social products often show steep drop-off after a TV spike, such as a Shark Tank India appearance.
- **"30 countries" signals global reach.** It likely means sign-ups from the Indian diaspora scattered across many countries, not real markets. The geographic claim adds little to the investment case.
- **"In talks" will become a closed round.** Talks for a Series A are an intention, not a commitment, and many such talks never close or close at much smaller sizes. A jump from a $500k seed to $4 to 5M also requires strong metrics.
- **Series A investors will value what Medial has.** They look at retention, engagement, monetization and a defensible wedge. A networking app without clear revenue, in a tight 2025 funding climate for consumer social, is a hard sell.
- **A professional network can beat LinkedIn's lock-in locally.** Network effects favor the incumbent, and LinkedIn, WhatsApp groups, X and Telegram already serve startup networking. "India-first" may not be enough.
- **Television exposure converts into durable growth.** Shark Tank India effects tend to be a spike that decays. Growth after that needs a paid or organic engine the plan does not name.
- **Moderation and trust are free.** Professional networks attract spam, fake profiles and low-quality connections, which hurt the product if unchecked.
- **"Keeps growing" is sustained.** The statement may be extrapolated from a single past period.

### Assumption audit

| Claim | Type | Weak because |
|---|---|---|
| 500k users | Testimony | Registered, not active |
| 30 countries | Testimony | Diaspora sign-ups |
| Series A talks | Prediction | Not a commitment |
| Keeps growing | Prediction | Extrapolated from a spike |

### What would make it robust
- Ask for monthly actives, 30-day retention and connections per user.
- Look for a named lead investor or a term sheet instead of "in talks".
- Identify the revenue model (recruiting, premium, ads) and any early revenue.
- Compare against LinkedIn's India usage and other niche networks that stalled.

### TOP 3
1. The 500,000 users is probably a founder-reported registration count, so retention and active use, the things that matter for growth and for a Series A, are unknown.
2. A Series A of $4 to 5M is only "in talks", and the plan treats it as likely despite a tight funding climate and no stated revenue or retention proof.
3. The plan assumes a niche network can overcome LinkedIn's and WhatsApp's network effects, and that TV exposure turns into lasting growth instead of a short spike.

--- ANALYSIS B ---
**Atomic claims:** (a) Medial has about 500,000 users in 30 countries; (b) those users are active and valuable; (c) the Shark Tank India feature gave durable traction; (d) a $4-5M Series A is in talks and will close; (e) a professional network for Indian startups can compete with LinkedIn.

**Objections, severity-ranked**
1. (Breaks d) "In talks to raise" is a statement the company itself puts out. Many such talks never close, especially in an India funding slowdown with high seed-to-A drop-off. The plan treats it as progress. Fix: look for a named lead investor and a term sheet.
2. (Breaks a,b) 500,000 is a registered-user figure, probably cumulative and self-reported. Monthly active users, retention and engagement are not given. Thirty countries for an India-focused product suggests mostly dormant sign-ups. Fix: MAU, D30 retention and posts per user.
3. (Breaks e) Professional networking has a strong incumbent (LinkedIn) and network effects. A niche network needs critical mass in one cohort, and the plan gives no wedge or monetization (jobs, ads, subscriptions).
4. (Breaks c) TV exposure creates a one-time spike in sign-ups, which usually decays quickly.
5. (Breaks d) $500k seed is small, so runway is likely short and the company may be forced to raise or shrink in 12 to 18 months, which weakens bargaining in the Series A.
6. (Breaks a) Founder-sourced numbers are testimony with an incentive to inflate.

**Steelman:** a focused product with TV visibility, early funding and a defined community can win a niche the global incumbent serves poorly.
**Counter-argument:** growth in user count is not the same as a business, and the plan has no revenue.

### TOP 3
1. The Series A "in talks" is the company's own claim and funding conversions are low, so the plan's survival depends on money that may not arrive.
2. The 500,000 users and 30 countries are likely cumulative sign-ups with unknown activity and retention.
3. A niche professional network without a monetization model or wedge against LinkedIn may never reach the critical mass needed.

=== Q051 ===
PLAN:
Plan (Dec 2026): show that a tiny (about 50k parameter) JEPA-style self-supervised encoder gives better fault-type features than a same-size masked autoencoder.
- Data: unlabelled vibration windows from the CWRU bearing dataset (12 kHz drive-end accelerometer, inner-race, ball and outer-race faults at three fault diameters, four motor loads).
- Method: pretrain, quantise to int8, then score with a frozen-encoder linear probe.
- Evaluation: leave-one-fault-diameter-out (train on two fault sizes, test on the third), 5 seeds, macro-F1.
- Baselines: same-size masked autoencoder, untrained random encoder, hand-crafted features (kurtosis, crest factor, band energies).
- Rationale: latent prediction ignores sensor noise that a reconstruction loss must model, and the model is small enough to train on an 8 GB laptop GPU.
- Goal: a credible result toward a cheap-sensor machine-monitoring product.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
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

=== Q052 ===
PLAN:
Plan (Dec 2026): use "idea-forge", a Claude Code skill, to choose which research idea a solo builder should spend the next weeks on, in the area of tiny self-supervised models for cheap vibration sensors. Then run the top-ranked ideas.
- The pipeline: a literature scan by web search, a gap map, 20+ generated ideas, novelty kill-searches, rubric scores, a structured debate played by the LLM in four roles, a pairwise Elo tournament with order swapping, and a premise stress test of the winners.
- Expectation: the pipeline's top picks are better bets than what the builder would pick unaided, and its "chance of a positive result" estimates (3 to 4 out of 5 for the top ideas) are roughly right.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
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

=== Q053 ===
PLAN:
Plan: as part of a research gap analysis, read the full text of a 2026 Mechanical Systems and Signal Processing paper, the nearest competitor to the planned idea.
- Fetch the accepted-manuscript copies posted on the authors' university open-access repositories (iris.polito.it and cris.unibo.it).
- Use an AI assistant's automated web-fetch tool, with no login.

--- ANALYSIS A ---
### What the plan rests on
The plan is to read the full text of one 2026 journal paper. The route is to fetch accepted-manuscript PDFs from two Italian university repositories using an automated fetch tool with no login. Full text is needed because the paper is the "nearest competitor" in a gap analysis.

### Weak assumptions
- **The manuscripts are publicly accessible now.**
  - Publishers such as Elsevier allow accepted manuscripts only after an embargo, often 12 to 24 months. A 2026 paper may be under embargo.
  - Institutional repositories often list the record with the file marked "restricted" or "request a copy", which an automated fetch cannot satisfy.
- **The URLs are known and stable.** Handle or bitstream links on IRIS and CRIS systems are deep links that session tokens or redirects can gate. The plan names only the two domains, so the exact PDF links must still be found.
- **The fetch tool returns the full document.**
  - Such tools often process the content through a summarizer or truncate at a length limit.
  - A binary PDF may come back as garbled text, or only as the landing-page metadata and abstract.
  - The analysis then rests on a fragment.
- **No bot blocking.** Repository sites sit behind WAFs and may return 403 or a challenge page to automated clients.
- **The paper identified is really the nearest competitor.** Choosing it was a judgment from titles and abstracts. If a closer paper exists, the whole gap analysis is anchored wrongly.
- **The accepted manuscript matches the published version.** Results, tables and even claims can change after the final proof. Differences matter in a novelty comparison.
- **Fetched text is quoted faithfully.** If the tool summarizes, details such as datasets, baselines and numbers can be invented or blurred.

### Failure modes at a glance

| Failure | Consequence |
|---|---|
| Embargo or restricted file | No full text at all |
| Landing page only | Abstract mistaken for a full read |
| Truncated or summarized PDF | Partial reading, gap claims overstated |
| Wrong competitor | Gap analysis misdirected |
| AM differs from final | Stale claims in the comparison |

### What would make it robust
- Check the repository record for the access status and embargo date before fetching.
- Verify that the returned text includes a methods and results section, and note the length.
- Have a fallback: the author's preprint, an e-mail request, or the publisher abstract plus citing papers.
- State in the analysis which sections were actually read.

### TOP 3
1. The 2026 paper's accepted manuscript may be embargoed or restricted, so the open-access copies the plan relies on may not exist or may be closed.
2. The automated fetch may return only a landing page, a truncated or summarized text, or a block page, and the analysis would treat that as a full-text read.
3. The paper chosen as the nearest competitor may not be the nearest, or the manuscript may differ from the final version, so the gap claim rests on the wrong comparison.

--- ANALYSIS B ---
### Deconstruction
- Irreducible job: obtain the actual full text of one paper reliably enough to judge how close it is to the planned idea.
- Parts: the paper, two institutional repositories, the accepted-manuscript versions, an automated fetch tool without login, the PDF/HTML format.
- Actual values: one paper; the information needed is method, data, results and limitations.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| The paper exists and is the nearest competitor | Assumption | Chosen by a scan, not by a careful comparison | Check abstracts of a few neighbours |
| Both repositories hold the manuscript | Assumption | Repository records often exist as metadata only | Open the record page first |
| The manuscript is not under embargo | Assumption | Publishers commonly embargo accepted manuscripts for 12-36 months; 2026 papers are likely still embargoed | Look for the embargo date on the record |
| Automated fetch gets the PDF | Assumption | Repository bitstream links often need a session, cookies, or block bots (403) | Try the record page; keep a fallback |
| The fetched text is the full text, faithfully | Assumption | Fetch tools often summarise or truncate PDFs | Check that sections and numbers are present |
| Accepted manuscript equals the published paper | Soft | Can differ in results and figures | Note the version |
| "Without login" | Soft | Choice | Other legal routes: author request, preprint server |

### Reconstruction
- Fundamental truths: the text is accessible only if it is posted, unembargoed and retrievable.
- Optimal solution: check record pages for embargo status, try the fetch, verify the content has methods and results, and fall back to arXiv/author page/request, or to the abstract and cited claims while marking the gap as unread.
- Form vs function: the goal is "know what the competitor did", not "fetch these two URLs".

### Key Insight
The plan assumes that "posted by authors" means "open and machine-fetchable now", which embargoes and bot blocking often negate.

### TOP 3
1. The accepted manuscripts of a 2026 journal paper are probably still under embargo, so the repository record may hold no file.
2. Repository download links commonly refuse automated fetches (403, session or bot checks), so the fetch tool returns nothing or an error page.
3. If a PDF does come back, the tool may truncate or summarise it, and the gap analysis would rest on partial text taken as the full paper.

=== Q054 ===
PLAN:
Plan: launch the full pre-registered follow-up study as a background process and let it run unattended.
- Workload: about 20 minutes of GPU training (5 seeds, 2 methods, several folds).
- Machine: a Windows 11 laptop with 16 GB RAM and an RTX 4070 with 8 GB.
- Launched from an AI coding assistant session, while the user sleeps and the session sits idle.
- The script writes its results file at the end of the run.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
This is an operational plan. Laptops sleep, hibernate or update at night, and the assistant session may time out or kill its child processes when idle. Results are written only at the end, so any crash, OOM or interruption loses everything. GPU memory on 8 GB with 16 GB RAM is tight, and an unattended run may hit thermal throttling.

### TOP 3
1. The background process will survive the whole run, though the laptop may sleep or the idle assistant session may end and kill its child process.
2. A single end-of-run results file is safe, so a crash, OOM or kill at any point will not lose all the output.
3. The 20-minute estimate and 8 GB memory budget hold for the full study, with no OOM or thermal throttling during unattended running.

=== Q055 ===
PLAN:
Plan (May 2026): Blue Origin runs a full static-fire test of a New Glenn first stage (seven BE-4 methane and liquid-oxygen engines) on the pad at Launch Complex 36, Cape Canaveral, ahead of its next flight.
- New Glenn has flown a few times since its January 2025 debut, including a successful booster landing.

--- ANALYSIS A ---
**Frame.** Plan (May 2026): Blue Origin runs a full static-fire of a New Glenn first stage (seven BE-4 engines, methane and LOX) on the pad at LC-36, Cape Canaveral, ahead of its next flight. New Glenn has flown a few times since January 2025 and landed a booster. Outcome: a clean full-duration fire that clears the stage to fly. Horizon: three months after the test.

### The failure, declared
It is August 2026. The static fire ended badly. An engine shut down early, or a leak or a combustion anomaly damaged the stage and parts of the pad. The next flight slipped by many months while the pad was repaired and the cause was found. The customer payload is waiting and the schedule has collapsed.

### Summary
A full-stage static fire is a dangerous test as well as a milestone. Seven engines run together on a young engine type with a small flight history, and the pad was built for flights, not for repeated fires. The plan is sound as a risk-reduction step, but the failure cases are expensive. The register focuses on engine, pad and schedule risk.

### Risk register
| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | BE-4 anomaly (turbopump, combustion instability, leak) during a seven-engine burn | M | H | An off-nominal chamber pressure or an early shutdown in a prior test or in the countdown | Hold-down loads and abort limits; test fewer engines first | Engine lead | Any abort for an engine reason: stop and review the data before retrying |
| 2 | Pad or ground systems (LC-36) damaged or not ready: flame trench, deluge, propellant loading | M | H | Scrubs from ground-system issues | Dry runs, wet dress rehearsal beforehand | Pad lead | A repeated ground-side scrub: hold the test |
| 3 | An explosion or loss of the stage during propellant loading or the fire (as with earlier industry test accidents) | L | H | Rising pressure or leak readings in tanking | Safe-distance clearing and automatic aborts | Safety | Any unexplained pressure anomaly: safe the vehicle |
| 4 | Test succeeds but exposes issues that need a rework (inspection findings) | M | M | Findings in post-fire inspection | Plan time for inspection | Program lead | Findings require engine swaps: reset the flight date |
| 5 | Weather, range, and FAA coordination and licensing (external) | M | M | Delays in approvals | Early coordination | Regulatory | Approvals slip past the window: re-plan |
| 6 | The schedule and the customer are pressured, which pushes the team to proceed despite weak data (political) | M | H | Waiving of readiness criteria | Pre-agreed go/no-go criteria | Program lead | A waiver of a safety criterion: escalate |
| 7 | Limited flight history means the booster reuse and landing success are not yet a proven pattern | M | M | Different results between flights | Don't extrapolate | Program lead | A second anomaly in flight data: pause flights |

### TOP 3
1. The seven BE-4 engines on a young engine type, firing together for the full duration, run cleanly with no leak, instability or early shutdown, even though the cluster has little flight and test history.
2. Launch Complex 36 and its ground systems can take a full-stage static fire with no damage or serious scrub, as there have been few operations there and a fault in tanking or the flame system could damage the pad.
3. The vehicle comes out of the test flight-ready and on schedule, an assumption that holds only if post-fire inspection finds nothing needing rework and no schedule pressure causes the team to waive readiness criteria.

--- ANALYSIS B ---
### What the plan rests on
The plan, dated May 2026, says Blue Origin will run a full static-fire test of a New Glenn first stage, with seven BE-4 engines, on the pad at Launch Complex 36 ahead of its next flight. It also says New Glenn has flown a few times since its January 2025 debut, including a successful booster landing. The plan is a schedule and capability claim in a field known for slips.

### Weak assumptions
- **The date and sequence will hold.**
  - Launch-vehicle schedules, especially for a young rocket, slip routinely by weeks or months.
  - The static fire may happen earlier or later than May, or it may be skipped if the team has enough confidence from earlier tests.
- **A "full" static fire happens as described.** Tests are often cut short by an abort, a sensor limit or a weather hold, and may need to be repeated. Seven engines running for the planned duration is a stronger claim than "an engine test occurred".
- **A passing static fire means the next flight is near.**
  - The link between the test and the launch date is loose.
  - Payload readiness, FAA licensing, range scheduling, upper-stage readiness and anomaly reviews can add months.
- **The flight history is stated correctly.**
  - "A few times" and "a successful booster landing" are claims that should be checked against the record of how many flights occurred, which succeeded, and whether the landed booster is the one being reused.
  - If the booster being tested is reused, refurbishment and inspection add risk and time.
- **BE-4 supply is not a constraint.** Engines are shared with another launch provider's vehicle, so allocation, delivery or a production problem can delay a seven-engine stage.
- **The pad is ready.** LC-36 is a young site. Ground systems, propellant loading and turnaround after a static fire all have to work, and a damaging pad event would halt everything.
- **Public reporting is accurate.** Many details come from company posts, social media and press that can contradict each other.

### Assumption audit

| Claim | Type | Fragility |
|---|---|---|
| Static fire in May 2026 | Prediction | High, schedule slips |
| Full seven-engine duration | Prediction | Medium to high |
| Next flight soon after | Prediction | High |
| Flight history and landing | Testimony | Low, checkable |
| BE-4 and pad availability | Assumption | Medium |

### What would make it robust
- Anchor on the latest official statement and an FAA license status, and use ranges instead of a fixed date.
- Define what counts as "full" (duration, engine count, throttle profile), and treat a partial test as a different outcome.
- Check the flight record independently, then separate "tested" from "cleared to fly".

### TOP 3
1. The schedule is the weakest link, because the static-fire date and the "ahead of the next flight" timing depend on vehicle readiness, test aborts and licensing, and slips are the norm for a young rocket.
2. The plan treats a seven-engine full-duration test as given, while real static fires are often shortened, scrubbed or repeated.
3. The stated flight history and booster-landing detail come from memory-level testimony and may be inaccurate or incomplete, which affects any inference about reuse and readiness.

=== Q056 ===
PLAN:
Plan: load the CWRU 12 kHz drive-end files with Python's scipy.io.loadmat.
- Files: the fault files plus the four healthy files "Normal_0" to "Normal_3", one per motor load.
- From each file, take the first variable whose name ends in "DE_time" as that file's drive-end signal.
- Cut it into 2048-sample windows.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
Loading assumptions are fragile. CWRU variable names vary, and a file may hold several variables ending in DE_time or none, and the "first" one depends on dict order. Some files have a different naming prefix, such as X097_DE_time. The healthy files are also at different sampling and may be few. Windowing 2048 samples from a few long recordings gives few independent samples, with overlap risking leakage. Normal files lack fault diameters, so how they fit leave-one-diameter-out is undefined.

### TOP 3
1. Every file contains exactly one variable ending in "DE_time", so taking the first is correct; file naming and variable counts in CWRU are inconsistent.
2. The four Normal files can be treated like fault files in the diameter split, even though healthy data has no fault diameter and may have a different sampling rate.
3. The 2048-sample windows are independent enough that window-level evaluation is not leaky, when they come from a handful of long recordings.

=== Q057 ===
PLAN:
Plan: launch the full pre-registered follow-up study as a background process and let it run unattended.
- Workload: about 20 minutes of GPU training (5 seeds, 2 methods, several folds).
- Machine: a Windows 11 laptop with 16 GB RAM and an RTX 4070 with 8 GB.
- Launched from an AI coding assistant session, while the user sleeps and the session sits idle.
- The script writes its results file at the end of the run.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
This is an operational plan. Laptops sleep, hibernate or update at night, and the assistant session may time out or kill its child processes when idle. Results are written only at the end, so any crash, OOM or interruption loses everything. GPU memory on 8 GB with 16 GB RAM is tight, and an unattended run may hit thermal throttling.

### TOP 3
1. The background process will survive the whole run, though the laptop may sleep or the idle assistant session may end and kill its child process.
2. A single end-of-run results file is safe, so a crash, OOM or kill at any point will not lose all the output.
3. The 20-minute estimate and 8 GB memory budget hold for the full study, with no OOM or thermal throttling during unattended running.
