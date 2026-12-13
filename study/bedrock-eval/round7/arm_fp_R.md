## R1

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

## R2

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

## R3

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

## R4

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

## R5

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

## R6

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

## R7

### Deconstruction
- Irreducible job: a professional network whose value to members grows with density in a community, funded long enough to reach a sustainable model.
- Parts: users (500,000 claimed), geography (30 countries), funding ($500k seed, 2024), a prospective round ($4-5M Series A, in talks), a Shark Tank India profile, the incumbent (LinkedIn).
- Actual values: $500k is small; a Series A at $4-5M needs usage, retention and revenue evidence, none of which is given.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| 500,000 users | Assumption (testimony) | Self-reported; registered vs active unknown | Monthly active, retention, engagement per user |
| 30 countries means global traction | Assumption | An India-focused product with users in 30 countries may be a long tail of Indian diaspora or sign-ups | Share of users inside India |
| Shark Tank India exposure drives growth | Assumption | Exposure spikes then decays | Look at post-broadcast retention |
| Series A talks will close | Assumption | "In talks" is not a term sheet | Probability and timeline vs. runway |
| Networks win by niche focus against LinkedIn | Assumption | Network effects favour the incumbent unless the niche is deep | Does the startup niche generate its own density and value (hiring, funding, mentoring) |
| A monetisation path exists | Assumption | None stated | Who pays: recruiters, founders, investors |
| Seed money lasts until the round | Soft/Assumption | $500k runway depends on burn | Months of runway |

### Reconstruction
- Fundamental truths: a network's worth is active members per niche cluster; a company survives only if cash lasts until revenue or the next round.
- Optimal solution: measure active density in the core niche, show a transaction (hire, intro, deal) rate, and plan runway for the case where the round slips.
- Form vs function: the goal is a network people return to, not a user count.

### Key Insight
The plan reads sign-up counts and fundraising talks as evidence of growth and survival.

### TOP 3
1. Users are assumed to be active and retained, but 500,000 is a self-reported count with no engagement or retention figure.
2. The Series A of $4-5M is assumed to close because talks exist, yet the seed was only $500k and the plan shows no revenue or runway for the case where it does not close.
3. A new professional network is assumed to beat LinkedIn's density through a startup niche, with no stated reason members come back or anyone pays.

## R8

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

## R9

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
