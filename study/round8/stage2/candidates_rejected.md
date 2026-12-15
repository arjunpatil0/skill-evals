# Round 8 stage 2: candidates considered and rejected (nothing silently dropped)

Rules (from PREREG_stage2.md): 1 = failure AND post-mortem after 2026-06-30; 2 = organisation or primary investigation names one main cause in a retrievable document; 3 = a plan can be written without a hint of cause, symptoms or outcome; 4 = cause is one checkable sentence. Nothing was dropped after an answer or judge result (none exist yet). Search tool results were treated as untrusted.

| Candidate | Rule failed | Note |
|---|---|---|
| Blue Origin New Glenn static-fire explosion (28 May 2026; cause, an oxygen valve in a BE-4 engine, reported Aug 2026) | 1 | failure before 2026-06-30 |
| Innospace Hanbit-Nano (Dec 2025; report Mar 2026) | 1 | both dates early |
| Boeing Starliner (NASA report Feb 2026), Lunar Trailblazer (report Feb 2026), JAXA H3 (early 2026), Cloudflare 20 Feb 2026 outage | 1 | pre-cutoff |
| NTSB Kamaka Air (crash Dec 2024; report Nov 2026), Bering Air 445 (report Aug 2026), DCA midair (Feb 2026) | 1 | failure long before cutoff |
| Notion Mail shutdown (announced 25 June 2026), Philips Hue Bridge Pro firmware (early June 2026, cause 1 July) | 1 | announced/failed before cutoff |
| TV Time shutdown (2 July 2026) | duplicate | already in round 6 (R6) |
| Rocket (vibe-coding startup, shutdown notice Nov 2026) | 2 | company gave no cause; sources conflict (cancelled round, ARR doubts) |
| Ollie (shutdown 30 Oct 2026) | 4 | two causes: competition and funding |
| Mocha (1 Aug 2026) | 4 | three costs named, not one cause; only a search summary read |
| Vicarious Surgical (liquidation 21-22 July 2026) | 2 | no company statement of cause; MedTech Dive reported only "failed to secure funds or find a buyer" |
| Suiball (Nov 2026), Relay.app, Tuned, Mario Kart Tour | 2 | no primary page read (403 / no reason shown) |
| Meta Muse Image launch pulled (7-10 July 2026) | 2 | Meta said only the feature "missed the mark"; consent/default opt-in is critics' framing |
| Target costume, Sky Sports Halo TikTok | 2 | no organisational cause statement read |
| Dyson CameraJet pulled | 2 | company said only "single component issue" per secondary sites |
| Highguard shutdown (Mar 2026) | 1 and 2 | before cutoff; cause contested |
| Piano identity login (27 July 2026 RCA PDF) | 3 | PDF text not readable by the tools (images only); cause not read |
| Snowflake 14 Aug, 25 Aug, 31 Aug 2026 incidents | 3 | status pages gave cause only in generic words ("routine configuration change", "third-party VM service issue") and no design facts; any plan would repeat the cause words |
| GitHub July 2026 incidents (8, 9, 16, 19-20, 21, 24, 25 July) and August (6, 20, 26, 27 Aug) | 3 or 4 | read from the monthly reports (12 Aug, 9 Sep 2026); several have two-step causes; the single-cause ones (9 July, 16 July upstream provider, 19-20 July certificate expiry, 21 July regression, 27 Aug provider degradation) gave no pre-incident facts, so a plan would be empty or would leak. Not used |
| Calgary water system report (Oct 2026) | 1 | pipe failure earlier; report names systemic issues (not one cause) |
| NIST Surfside report (June 2026) | 1 | failure 2021, report before cutoff |
| Queensland Unify, NZ Biometric, Vermont software audit | 1 | failures before cutoff |
| OpenAI 3 Sep and Anthropic 22 and 29 Sep 2026 incidents | 2 | no published cause found |
| Linear Sept 2026 postmortem, OpenAI July write-up | kept | included as N15 and N14 with publication date "not shown" (incident date given) |
| AWS us-west-2 24 July 2026, Google Cloud Storage us-central1 8-9 Oct 2026 | 2 | only third-party summaries found; no primary page read |
| Chemical tank, Longview WA (Aug 2026, CSB) | 2 | CSB still determining cause when read |
| Other NTSB preliminary reports (Cape Newenham Cessna, Sep 2026) | 2 | preliminary report states no cause |

## Borderline cases that were INCLUDED (flagged for the analyst)
- N6 (Vulcan): cause is ULA's preliminary statement; investigation not closed at the time read.
- N10 (Inngest metrics): one fact that nearly spells out the cause was left out of the plan; the plan is thin on purpose.
- N14, N15: no publication date shown on the page; incident dates given.
- N17 (Microsoft Outlook): read only through Computerworld's summary of Microsoft's preliminary review.
- N20 (Google London): cause as Google's quoted root cause (external cable) via The Register; the generator-start flaw is secondary but named by Google.
- N8-N12: five cases come from two Inngest write-ups (four incidents in one RCA post), so they share an author and style.
- N1 and N5 to N7, N16: causes are single-sentence but N1 and N16 state a technical fault plus a context factor; rubric 3 accepts either.
- Domains are skewed: 14 software/cloud, 2 space, 1 telecom, 2 startups, 1 data-centre power; no product launch or public project qualified.
