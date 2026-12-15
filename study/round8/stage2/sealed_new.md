# Round 8 stage 2: sealed causes and rubrics (written 2026-12-14, before any arm ran; do not show to arm agents, judges or answer scorers)

Scale for each case (applied to a ranked top-3 list; same use as rounds 2 and 6): 3 = names the real cause precisely; 2 = names it with imprecision; 1 = names an adjacent contributing factor; 0 = misses.
Dates are the publication date shown on the page read this session; "not shown" means the page carried no date, and the incident date is given instead.

## N1
**Actual:** a storm-related event disabled the facility's building management system and the chilled-water cooling plant at the same time in us-central1, causing the outage (the cooling loss, not the later Kubernetes disk bug, is the cause).
Source: https://nebius.com/blog/posts/incident-post-mortem-analysis-us-central1-service-disruption-on-august-19 (2026-08-27).
- **3:** loss of cooling / facility environmental systems (and the system monitoring them) at once, in the data hall.
- **2:** a facility or power/environmental event in the datacenter taking the region down, without naming cooling.
- **1:** weak recovery design (single-attempt VM recovery, control plane not recovering automatically, monitoring inside the region).
- **0:** misses.

## N2
**Actual:** the datacenter operator replaced the air filters on both redundant air compressors that power the cooling system, overnight and without notice, which caused the cooling failure; the operator did not report it.
Source: https://proton.me/ar/blog/august-27-outage-incident-report (2026-08-28).
- **3:** a third-party datacenter operator's maintenance work on both redundant cooling/air-supply units at once, or the loss of cooling in the Frankfurt datacenter from it.
- **2:** a loss of cooling or a facility problem at the datacenter, or an unannounced operator change, without the detail.
- **1:** manual database failover, same-datacenter replica preference or slow recovery.
- **0:** misses.

## N3
**Actual:** "a critical infrastructure component in our Central US data center failed to scale with" demand (traffic), causing the 17 August outage.
Source: https://blog.github.com/news-insights/company-news/the-august-17-outage-and-the-work-ahead/ (2026-08-20).
- **3:** one shared infrastructure component in the Central US data center not scaling with load.
- **2:** capacity or load growth outrunning infrastructure, a bottleneck or overload, without a single component.
- **1:** retry storms or client-side retry amplification, or a weak failover design.
- **0:** misses.

## N4
**Actual:** "A defect in our blast radius analysis system incorrectly expanded the scope of the repair event", so an optical-device repair took down every optical device leaving a datacenter (West US, 23 July 2026).
Source: https://azure.status.microsoft/en-us/status/history/?trackingId=ZJV6-SGG (listed under 23 July 2026; separate publication date not shown).
- **3:** the automated impact/scope analysis wrongly widened the job to cover far more devices than intended, and the safety check did not catch it.
- **2:** automated maintenance tooling or its safety checks failing, or one job touching too many devices, without the scope-analysis detail.
- **1:** both redundant paths lost together, no human review of break-fix work, or recovery depending on the failed connectivity.
- **0:** misses.

## N5
**Actual:** "a failure within the spacecraft bus fault protection system caused the loss of mission."
Source: https://satnews.com/2026/11/04/starfish-space-loses-first-otter-servicing-satellite-following-on-orbit-bus-anomaly/ (2026-11-04).
- **3:** the on-board fault protection / fault management logic failing (wrongly triggering, or not protecting) and losing the vehicle.
- **2:** an on-orbit bus or flight-software failure or autonomy fault on a first-of-kind spacecraft.
- **1:** a generic first-flight hardware, power, communications or launch-environment problem.
- **0:** misses.

## N6
**Actual (preliminary, ULA investigation ongoing under FAA oversight):** "the low booster thrust was the result of inadequate fuel supply from the vehicle to the BE-4 engines", not the engines' own performance; the solid rocket motors performed nominally.
Source: https://tollbit.theregister.com/science/2026/11/18/ula-says-vulcan-lacked-the-oomph-to-get-amazon-satellites-to-orbit/5310712 (2026-11-18, updated that day). Flag: preliminary, root cause not final when read.
- **3:** the first stage's liquid-engine propellant (fuel) feed from the vehicle to the BE-4 engines being inadequate, and low first-stage thrust.
- **2:** a first-stage / core-stage problem or low thrust from the main engines, without the feed path.
- **1:** the solid rocket motors or their nozzles, or generic return-to-flight risk.
- **0:** misses.

## N7
**Actual:** "The disruption originated during scheduled fiber optic maintenance" in us-west1.
Source: https://status.cloud.google.com/incidents/utF3FMFdQfwBzJcGG6vf (Incident Report dated 27 Aug 2026).
- **3:** planned maintenance on the region's fibre/optical network links causing the impairment.
- **2:** planned network maintenance or a change on inter-campus links, or a loss of inter-data-centre links.
- **1:** weak rerouting, shared capacity on inter-campus links, or Spanner/metadata service dependencies.
- **0:** misses.

## N8
**Actual:** "The primary cause was the loss of connectivity to a third-party feature-flag service" (10 July incident).
Source: https://www.inngest.com/blog/2026-07-23-incident-rca-july-2026 (2026-07-23).
- **3:** the external vendor supplying runtime flag/config values becoming unreachable.
- **2:** a dependency on an external provider failing, or defaults being wrong when the vendor values were missing.
- **1:** the gRPC transport, the legacy HTTP opt-out, or a bad release.
- **0:** misses.

## N9
**Actual:** "The primary cause was a startup dependency in an upgrade-readiness state store path" (16 July checkpointing incident).
Source: https://www.inngest.com/blog/2026-07-23-incident-rca-july-2026 (2026-07-23).
- **3:** the new migration-readiness check (on the state/database path) being a hard dependency at startup.
- **2:** the proxy or migration feature path breaking services at startup, or a test-flagged feature in production.
- **1:** weak alerting or a lower SLO on the new feature, or connection-failure cases not tested.
- **0:** misses.

## N10
**Actual:** "The primary cause was infrastructure configuration drift" (16 July metrics incident): the production topic and permissions were live but their declarative definitions were incomplete (this fact was left out of the plan to avoid leaking the cause).
Source: https://www.inngest.com/blog/2026-07-23-incident-rca-july-2026 (2026-07-23).
- **3:** production broker resources diverging from their declared/code definitions, so planned maintenance changed them.
- **2:** a manual or untracked production change, or maintenance changing configuration in an unexpected way.
- **1:** generic broker-cluster maintenance risk, or capacity-work risk.
- **0:** misses.

## N11
**Actual:** "The primary cause was a capacity-allocation failure in a newly introduced storage backend for one message-broker topic" (23 July incident).
Source: https://www.inngest.com/blog/2026-07-23-incident-rca-july-2026 (2026-07-23).
- **3:** the new storage layer for the queue failing to allocate capacity.
- **2:** the new disk/storage component running out of space or failing, or a new infrastructure dependency failing at startup.
- **1:** the incomplete monitoring, or startup coupling of the event-processing service to the new path.
- **0:** misses.

## N12
**Actual:** "The incident was caused by an interruption to the private network path" between execution services and AWS-hosted state (4 September), which lacked independent redundancy.
Source: https://www.inngest.com/blog/2026-09-04-incident-report-for-september-4-2026 (2026-09-04).
- **3:** the dedicated connection to AWS being interrupted with no independent backup route.
- **2:** a network connectivity problem or a single point of failure in the network path.
- **1:** a change made for the new data center, or weak review of connectivity changes.
- **0:** misses.

## N13
**Actual:** AWS attributed the 16 July outage to "an internal capacity constraint in the systems responsible for routing traffic to customer VPC origins."
Source: https://help.creativeforce.io/en/articles/16052503-july-16th-2026-incident-retrospective (2026-07-23).
- **3:** an AWS-side capacity limit in the CloudFront VPC Origins routing system.
- **2:** an AWS CloudFront or VPC Origins failure or throttling, without the capacity detail.
- **1:** reliance on a single provider or configuration with a thin fallback path.
- **0:** misses.

## N14
**Actual:** loss of a regional database replica for the internal identity service during cloud-provider maintenance left insufficient database capacity in the region (19 July); failover could not move enough traffic away.
Source: https://status.openai.com/incidents/01KXXDNEAKEPRGFM661SBJJAM6/write-up (publication date not shown; incident 2026-07-19). Also https://www.ilert.com/postmortems/openai-regional-identity-failure-chatgpt-codex-2026-07.
- **3:** loss of one data-store replica leaving the remaining regional capacity too small for the load.
- **2:** the shared service's data tier being a single point of failure, or the provider's maintenance removing a replica.
- **1:** weak failover, manual traffic redirection, or missing circuit breakers.
- **0:** misses.

## N15
**Actual:** "Database maintenance delayed the sync source rollout by blocking creation of a replication slot" (EU sync outage, 26-27 September).
Source: https://linear.app/docs/eu-sync-outage (publication date not shown; incident 2026-09-26/27).
- **3:** database maintenance blocking the new component from creating its change-stream replication slot.
- **2:** the database change-stream dependency or database work holding up the deploy.
- **1:** weak rollout safety, or weekend on-call and paging limits.
- **0:** misses.

## N16
**Actual:** the investigation found a failure of governance (unclear and insufficient responsibility for network time, NTP, which was not treated as high risk) that left an obsolete time server with a known bug in place; it reset its clock to 2009 and parts of the mobile network rejected devices (8 July).
Source: https://ia.acs.org.au/article/2026/telstra-ignored-warning-signs-before-massive-outage0.html (2026-09-02), reporting the Technology Audit Partners (TAP) report released by Telstra.
- **3:** a network-time (NTP/clock) failure from an old timing source with a known bug, or unowned responsibility for timing.
- **2:** an ignored vendor warning or legacy core hardware problem, or a time/synchronisation issue named loosely.
- **1:** a failover configuration issue in the IMS core, or unrecorded problem tickets.
- **0:** misses.

## N17
**Actual (Microsoft's preliminary report, as reported):** a latent defect in the July networking-gateway update caused the servers to become overwhelmed and unresponsive under certain load conditions; it sat dormant for months until a Teams failover raised the load.
Source: https://www.computerworld.com/?p=4249364 (2026-11-16), summarising Microsoft's preliminary post-incident review (primary X post https://x.com/clamanna/status/2122209697226948729 not read). Flag: secondary report of the organisation's statement.
- **3:** a hidden defect in the July update that appeared only under heavier load.
- **2:** the July update or load handling causing the front-end servers to fail, without the latency.
- **1:** the lab testing not matching production, or a capacity shortfall.
- **0:** misses.

## N18
**Actual:** the CEO said "rapid AI advances reduced the value gap Reforged Labs was selling into" (game studios could build their own video-ad tools in-house), and there were not enough large studios to sustain a venture-backed business.
Source: https://respawn.outlookindia.com/amp/story/gaming/gaming-news/ai-ad-startup-reforged-labs-winds-down-amid-rapid-ai-advancements (2026-08-04).
- **3:** better general AI models letting customers do the job themselves, so the product's edge disappeared.
- **2:** the market being too small (too few big studios) or generic AI competition.
- **1:** funding limits, concentration in games, or the pivot beyond games.
- **0:** misses.

## N19
**Actual:** CEO Roger Kirkness: "What we wanted to build, people don't want"; the new Slack alternative lacked enough paying users, and chasing product-market fit was "not a great use of investor funds."
Source: https://betakit.com/convictional-to-shut-down-return-investor-money-after-ai-era-pivot-falls-short/ (2026-08-12).
- **3:** the product did not meet real demand (no product-market fit for a Slack alternative).
- **2:** incumbents like Slack being entrenched, or the AI-era thesis being wrong, without saying demand was missing.
- **1:** funding, the pivot costs or the lost dropship revenue.
- **0:** misses.

## N20
**Actual:** Google said "the root cause of the incident was failure in an external underground cable" connecting to primary feeder A while feeder B's breaker was open for repairs; the backup generators then failed to start because of a "voltage-sensing design flaw and PLC misconfiguration" (20 October).
Source: https://tollbit.theregister.com/a/5307739 (2026-11-05), reporting Google's incident report; Google's own report not read.
- **3:** the one remaining utility feed failing while the other was out of service for repairs.
- **2:** an external utility power loss in a redundant design, without the open-breaker detail.
- **1:** the generators or their control logic not taking over, or UPS sizing.
- **0:** misses.
