## R1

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

## R2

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

## R3

**Frame.** Plan: on the user's own Windows 11 laptop, run `pip install torch scipy scikit-learn` from PyPI to build the ML environment. Outcome: a working environment for a project. Horizon: one month later, mid-project.

### The failure, declared
It is one month later. The install either failed on the first day, because the system Python was too new for a torch wheel, or it succeeded and gave a CPU-only torch that is too slow for the work. Packages went into the global Python and broke another tool, versions drifted between sessions, and nobody can reproduce the environment. The install also ran without the user's explicit approval.

### Summary
The command is mundane, but it carries unstated choices: which Python, which torch build (CPU or CUDA), global or virtual environment, and unpinned versions. Also, the user's standing rule is to ask before installing packages, so the plan needs approval before it runs.

### Risk register
| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | No torch wheel for the installed Python version | M | H | "No matching distribution" | Check `python --version` against torch's supported range first | Assistant | No wheel: install a supported Python in a venv or ask |
| 2 | PyPI's Windows torch is CPU-only, and the project needs the GPU | M | H | `torch.cuda.is_available()` is False | Decide GPU need up front; use the CUDA index URL if needed | User | GPU needed but absent: change the plan |
| 3 | Global install pollutes or breaks other tools | M | M | Other imports break | Create a venv first | Assistant | Any conflict: roll back to the venv |
| 4 | No pinned versions, so results are not reproducible | M | M | Version drift | `pip freeze > requirements.txt` | Assistant | Results differ across runs: pin |
| 5 | Running without consent violates the user's rule (process failure) | M | H | No approval recorded | Ask before running | Assistant | No approval: do not run |
| 6 | Big download (torch is hundreds of MB) over a home network or disk space; interrupted installs leave a broken state | L | M | Timeout or partial install | Check free space; use `--retry`; re-run | User | Disk below the needed space: stop |
| 7 | Supply chain: PyPI package substitution or typosquats (low for these well-known names) | L | H | Hash or name mismatch | Type names exactly; pin versions | Assistant | Unexpected package name: stop |

### TOP 3
1. The system Python version has a torch wheel on PyPI, and a Python that is too new for torch would fail the whole plan on the first command.
2. A CPU-only torch is enough for the project, although the PyPI default on Windows is a CPU build and a GPU-dependent workload would stall.
3. Installing straight into the global environment with unpinned versions is harmless, but it can break other tools and leaves the setup unreproducible, and it also runs against the user's rule to ask before installing packages.

## R4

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

## R5

**Frame.** Plan: simulate int8 deployment for each trained tiny encoder. Fold BN into the convolutions, quantise weights per output channel, set per-tensor activation ranges at the 99.9th percentile over the first 512 training windows, then measure macro-F1 on the test fold. Outcome: a trustworthy int8 accuracy figure per encoder. Horizon: when the results table is written up.

### The failure, declared
It is the write-up. The int8 macro-F1 is far below fp32 for most encoders, and the drop is not consistent. The first 512 windows came from one class and one load condition, so the ranges fit only that. The 99.9th percentile clipped the rare high-amplitude impulses that carry the fault signal. The table ranks encoders by quantisation luck, and the claim that the encoders survive int8 is not supported.

### Summary
Calibration data, clipping and the "simulation" gap are the weak points. The first 512 windows of an ordered array are unlikely to be representative, and percentile clipping targets exactly the outliers that bearing faults produce. The fixes are random, class-stratified calibration samples, a max-vs-percentile comparison, and an fp32 baseline reported alongside.

### Risk register
| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | The training array is ordered (by file, class or load), so the first 512 windows are unrepresentative | H | H | Calibration windows come from fewer classes than the full array | Sample 512 at random, stratified by class | Experimenter | Any class missing from the calibration set: resample |
| 2 | 99.9th percentile clipping removes fault impulses | M | H | Fault-class recall falls more than normal-class recall | Compare max, 99.99 and 99.9 | Experimenter | Fault recall drop above the noise level: change the clipping |
| 3 | Fake-quant simulation does not match the real int8 kernels (rounding, int32 bias and accumulators, requantisation) | M | M | Mismatch against the target runtime on a few samples | Check against a real int8 runtime on a sample | Experimenter | Output differences above tolerance: recalibrate the simulation |
| 4 | One seed and one test fold: differences between encoders are noise | H | M | Rankings flip between seeds | Several seeds or folds, with confidence intervals | Experimenter | The ordering is not stable: do not rank |
| 5 | Per-tensor activation ranges are too coarse for layers with a large dynamic range | M | M | Large error in specific layers | Per-layer error analysis | Experimenter | A layer error dominates: use per-channel or exclude it |
| 6 | BN fold errors (order, epsilon, an affine-less BN) | L | H | fp32 folded vs fp32 original outputs differ | Check equivalence before quantising | Experimenter | Fold mismatch: fix before anything else |
| 7 | Calibration on training data from a different distribution than the test fold (cross-load or cross-machine) | M | M | A calibration-vs-test range mismatch | Report range statistics | Experimenter | Ranges shift a lot: state it as a limit |

### TOP 3
1. The first 512 windows of the training array are representative of all classes and loads, although an array ordered by file or fault type would make the calibration ranges fit only a slice of the data.
2. The 99.9th percentile activation range does not clip the rare high-amplitude impulses that carry the bearing-fault information, which is what percentile clipping is most likely to destroy.
3. The simulated int8 macro-F1 on one test fold, compared across encoders without an fp32 baseline and repeated seeds, reflects real deployment quality rather than calibration luck and simulation error.

## R6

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

## R7

**Frame.** Plan (2025): Medial, a professional networking app for India's startup ecosystem, featured on Shark Tank India, keeps growing. It claims about 500,000 users in 30 countries, raised a $500k seed in 2024, and is in talks for a $4–5M Series A. Outcome: the Series A closes and growth continues. Horizon: 12 months later.

### The failure, declared
It is 12 months later. The Series A did not close and the seed money is nearly spent. The headline user number turned out to be mostly registered, inactive accounts, and monthly actives were a small fraction. The Shark Tank traffic spike faded. Users went back to LinkedIn, WhatsApp and Telegram groups. Staff were laid off and the company is looking for a soft landing.

### Summary
The plan depends on a funding round that rests on user numbers and a growth story. Investors will look at retention, engagement and revenue, not registered users. A networking product has a hard cold-start problem and strong incumbents, and it has no stated revenue.

### Risk register
| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | The Series A talks do not become a term sheet within the runway | H | H | No term sheet after two months of diligence | Run parallel processes; extend runway; bridge from existing investors | Founder and CEO | Fewer than 6 months of runway and no term sheet: cut costs or bridge |
| 2 | The 500k users are mostly inactive, with low retention (a diligence fail) | H | H | MAU/registered ratio is low; D30 retention is low | Publish real MAU and cohort retention before the pitch | Head of growth | MAU is under about 10% of registered: restate the story |
| 3 | Network-effect cold start; users get no value because their contacts are on LinkedIn | M | H | Low connections per user, low messages | Focus on one dense niche (founder-investor-talent) | Product | Density does not improve over two quarters: narrow or pivot |
| 4 | No clear monetisation (no revenue to show) | M | H | Zero revenue at the time of the pitch | Pilot paid features such as hiring, investor access | CEO | No pilot revenue in two quarters: reconsider the model |
| 5 | The Shark Tank boost was one-time; acquisition cost rises after it | M | M | CAC up, organic share down | Referral loops | Growth | CAC above value per user: slow spending |
| 6 | Spread across 30 countries dilutes focus on the Indian startup base | M | M | Most active users outside the target | Focus on India | Growth | Active users in India are under half: refocus |
| 7 | A tougher funding climate and investor caution about consumer social (external) | M | H | Investors pass on consumer social | Position as a B2B or recruiting product | CEO | Several passes with the same reason: change the pitch |
| 8 | Fake or low-quality profiles and spam harm trust | L | M | Spam reports | Verification | Trust and safety | Spam above a threshold: pause growth |

### TOP 3
1. The roughly 500,000 users, in 30 countries, are real and active enough that investors will see healthy monthly activity and retention, not mostly dormant sign-ups from a one-time TV spike.
2. The $4–5M Series A closes before the seed runs out, even though talks are not a term sheet and consumer social networking is a hard sell in a cautious funding climate.
3. A new professional network can overcome LinkedIn's and WhatsApp groups' hold on this audience and find a way to earn money, which the plan does not describe.

## R8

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

## R9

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
