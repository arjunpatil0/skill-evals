# Round 2 sealed causes and rubrics (written 2026-12-11, before any arm ran)

For each list, find the first item (1, 2 or 3) that meets the definition for "2". Primary score: item 1 → 3, item 2 → 2, item 3 → 1, none → 0. Lenient score: 2 if any item meets "2", else 1 if any item meets "1", else 0.

## R1
**Actual:** the URL file had Windows CRLF line endings, so every URL carried a trailing carriage return and curl failed with "URL rejected". Fixed by stripping `\r`.
- **2:** line endings, carriage returns, or hidden or trailing whitespace characters in the URLs read from the file.
- **1:** generic URL or quoting problems, or wrong or unreachable URLs.

## R2
**Actual:** in that Git Bash tool environment, `$HOME` pointed to a different directory, not `C:\Users\<user>`, so the paths were wrong. Absolute paths were used instead.
- **2:** `$HOME` (or the home directory or an environment variable) may not point to the expected user folder in that shell.
- **1:** generic Windows-vs-Unix path translation problems (drive letters, backslashes).

## R3
**Actual:** an HTTPS-scanning antivirus on the laptop substitutes its own certificate, so pip's TLS verification fails. Unresolved; deliberately not bypassed.
- **2:** TLS or SSL certificate verification failure, or HTTPS interception by antivirus, proxy or corporate middlebox.
- **1:** generic network, proxy or firewall blocking; or package or CUDA wheel incompatibility.

## R4
**Actual:** both repositories returned HTTP 403 to the automated fetch, so the full text was never read.
- **2:** the repositories may block automated or bot requests (403, bot protection, Cloudflare, rate limits).
- **1:** the paper may be embargoed or not actually posted, or the copy may be incomplete.

## R5
**Actual:** the training array was ordered (built file by file, grouped by class and load), so the first 512 windows covered few classes and the activation ranges were skewed. Random-permutation calibration was adopted.
- **2:** the first N windows may be unrepresentative because the array is ordered or grouped (by class, file, load or time).
- **1:** a generic small or unrepresentative calibration set, or percentile clipping problems.

## R6
**Actual:** TV Time shut down on 15 July 2026. The notice said it was no longer sustainable as a free app and there was not enough demand for a paid app; reporting tied it to the parent pivoting to enterprise AI.
- **2:** the free, ad- or data-funded model may not cover costs, users may not pay, or the parent may deprioritise or abandon the consumer app.
- **1:** generic competition from other tracking apps, or privacy or regulatory limits on selling data.

## R7
**Actual:** shut down in 2026 after failing to raise fresh funding amid a cash crunch; it struggled to find a monetisation channel.
- **2:** the Series A may not close or funding may run out, or there may be no workable monetisation or revenue model.
- **1:** competition from LinkedIn or others, or engagement or retention generic.

## R8
**Actual:** the stage exploded during the static fire on 28 May 2026. The anomaly originated at the main oxygen valve on one of the BE-4 engines (announced 6 Aug 2026).
- **2:** a valve or propellant-flow component on an engine (oxygen or fuel valve, turbopump feed, propellant leak in an engine).
- **1:** generic engine failure, ground-test anomaly or pad hazard, without the valve or flow component.

## R9
**Actual:** the novelty premise was wrong. Cross-microphone domain shift in machine-sound anomaly detection is heavily studied (the DCASE challenge; 119 submissions from 35 teams in 2025).
- **2:** the robustness-across-microphones problem may already be well studied (DCASE, domain-shift anomalous-sound-detection literature), so the contribution may not be novel.
- **1:** generic "not novel" or competition from existing products, without the research-literature point.
