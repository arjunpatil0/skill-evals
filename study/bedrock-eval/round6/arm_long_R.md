# Weakest assumptions, cases R1 to R9

## R1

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

## R2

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
- **"The user's project folder" is stable.** The sessions here show the working directory is actually `C:\Users\<user>\startup\bedrock-eval\round6`. Hard-coding `$HOME/startup` ignores that the right base may be the current directory.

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

## R3

### What the plan rests on
One command, `pip install torch scipy scikit-learn`, is expected to produce a working ML environment on a personal laptop. "Working" is undefined, which is the first problem.

### Weak assumptions
- **`pip` is the right interpreter's pip.**
  - On Windows, `pip` on PATH may belong to a different Python from the one the project uses (Store Python, conda, pyenv, an old install).
  - Packages land in the wrong place and `import torch` still fails.
- **The Python version has torch wheels.** PyPI torch wheels trail new Python releases. With a very new Python (a freshly released 3.13 or 3.14, say), pip reports "no matching distribution", or an older torch is pulled that conflicts with other packages.
- **The PyPI build is the build the project needs.**
  - On Windows, the default PyPI torch wheel is CPU-only. GPU builds come from the PyTorch index URL.
  - If the project expects a GPU, training will run on CPU without any error. It will be slow, and the user may not notice for hours.
- **Installing system-wide is acceptable.** No virtual environment is created, so the install can break other projects, and nothing pins versions. Reproducibility depends on whatever "latest" is that day. A NumPy 2 versus compiled-extension mismatch is a classic outcome.
- **Resources are available.**
  - Torch is large. Disk space, a stable connection on a home network, and Windows long-path limits can each interrupt it.
  - Antivirus or a corporate-style proxy can slow or block it.
- **No permission step is needed.** The user's own standing rule is to ask before installing packages. The plan assumes consent that has not been given.
- **Success equals exit code 0.** pip finishing says nothing about `torch.cuda.is_available()`, DLL load errors (missing VC++ runtime), or import working.

### Failure modes at a glance

| Failure | Visible? | Cost |
|---|---|---|
| Wrong interpreter | Yes, at first import | Low |
| CPU-only torch when GPU expected | No | High, silent |
| Python too new for wheels | Yes | Medium |
| Unpinned versions drift | No, later | Medium to high |
| Missing VC++ runtime DLL | Yes | Low |

### What would make it robust
- Ask the user first, per their stated rule.
- Create a venv, call `python -m pip`, and print `python --version` beforehand.
- Pick the torch index to match the hardware, then run a smoke test: import all three, print `torch.__version__` and `torch.cuda.is_available()`.
- Save a `requirements.txt` with the resolved versions.

### TOP 3
1. The plain PyPI torch wheel on Windows is CPU-only, so a project that needs a GPU would silently train on CPU.
2. The plan assumes the `pip` on PATH matches the project's Python, and that this Python version has torch wheels, and either assumption can fail.
3. The plan installs unpinned packages into a global environment without asking the user, which breaks their own rule and risks version drift and conflicts.

## R4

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

## R5

### What the plan rests on
The plan simulates int8 deployment of tiny vibration encoders, with BatchNorm folding, per-channel weights, per-tensor activation clipping at the 99.9th percentile calibrated on 512 training windows, and macro-F1 on the test fold. The conclusion is meant to say "this encoder survives int8".

### Weak assumptions
- **The first 512 training windows are representative.**
  - If the training array is stored in file or class order, as is common when concatenating bearing recordings (for example one file per fault type and load), the first 512 windows could all be one class, one load or one fault size.
  - Activation ranges would then be too narrow for the rest, and test-time clipping would hit exactly the classes never calibrated.
- **The 99.9th percentile clip is harmless.**
  - In bearing diagnostics, the signal of interest is impulsive: rare high-amplitude spikes.
  - Clipping the top 0.1 percent of activations may remove precisely the fault signature, hurting faulty classes more than the normal class.
  - Macro-F1 is sensitive to that.
- **Fake-quantization equals real int8.** Simulation in float usually ignores integer accumulator width, requantization rounding and saturation, and operator support on the target chip. The reported F1 is an optimistic bound.
- **BN folding is exact.** It is only exact in eval mode with the right running statistics and epsilon. Folding before or after the wrong stage, or with a bias-free convolution, changes the function.
- **The scheme covers the whole graph.** Residual adds, pooling, the input and the output embedding each need ranges. For a self-supervised encoder, a linear probe trained on float features may be applied to quantized features, a mismatch that is easy to miss.
- **The test fold is a fair stand-in.** If it differs by load or sensor placement (the usual CWRU concern), the quantization penalty is confounded with domain shift.
- **A single run is enough.** Small test sets and one seed make macro-F1 differences of a point or two noise, so "no degradation" cannot be told from "small degradation".

### Failure modes at a glance

| Issue | Direction of error |
|---|---|
| Ordered calibration data | Understates degradation or causes collapse on unseen classes |
| Percentile clipping of impulses | Hurts fault classes, may be unnoticed in accuracy |
| Float simulation | Overstates deployability |
| One seed, small test set | Conclusion not distinguishable from noise |

### What would make it robust
- Sample the 512 calibration windows randomly and stratified by class and load, and report sensitivity to the percentile (max, 99.99, 99.9, 99).
- Compare against fp32 across several seeds with confidence intervals, and also report per-class recall.
- Verify folding by checking float output equality before and after.

### TOP 3
1. Calibrating on the "first 512" windows probably samples one class or condition, since training arrays are usually ordered, so the activation ranges may be wrong for most of the data.
2. Clipping at the 99.9th percentile may remove the rare impulsive peaks that carry the fault signal, and this would show up as lost fault-class recall.
3. A float simulation on one seed and one test fold may overstate real int8 performance and cannot separate small degradation from noise.

## R6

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

## R7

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

## R8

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

## R9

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
