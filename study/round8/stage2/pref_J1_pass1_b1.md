=== Q001 ===
PLAN:
Plan (mid-July 2026): Inngest is introducing a new disk layer for one queue in its message broker, as part of ongoing infrastructure work.
- The queue carries events from a new event-lifecycle publishing path.
- Some operational setup for the new disk layer is still being completed.
The intention is to bring the new queue into production use now and finish that setup in the following weeks.

--- ANALYSIS A ---
### Deconstruction
- **Irreducible job**: the new queue and disk layer carry events reliably without hurting the existing broker.
- **Parts**: new disk layer for one queue; events from a new lifecycle publishing path; setup still incomplete; production use now, setup later.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Production use needs full operational setup | Hard-ish (engineering) | Backups, monitoring, alerts, capacity | The missing setup is the part that tells you when it fails |
| Setup can be completed after launch | Assumption | "Following weeks" | The gap is exposure without a net |
| New queue is isolated from others | Assumption | Unstated | Shared broker, shared disk pressure |
| New path and new disk layer are both new | Fact | Stated | Two unknowns stacked; fault is hard to localise |
| Doing it now | Soft | Schedule | What forces now? |

### Reconstruction
Ship with the setup, or ship a narrow share of traffic, or ship the path and the disk layer one at a time.

### Key Insight
The incomplete part is exactly the part that handles problems.

### TOP 3
1. The unfinished operational setup (alerts, backup, capacity limits, runbooks) is not needed in the first weeks.
2. A fault in the new queue or disk layer stays confined to that queue and does not affect the rest of the broker.
3. The two new things, disk layer and publishing path, are individually sound, so a problem will be diagnosable.

--- ANALYSIS B ---
### Summary
Inngest plans to put a new disk layer under one broker queue into production now and finish operational setup in the following weeks. The key choice is doing the setup after, not before, going live.

### Weak assumptions
- **The unfinished setup is not needed for safe operation.** Items such as monitoring, alerting, backups, capacity limits and runbooks are what protect a new component. Missing them means failures go unseen or unhandled.
- **The new disk layer behaves under production load as it did in testing.** New storage layers show surprises in latency, space growth, compaction and recovery.
- **The queue is low-risk because it is one queue.** It carries events from the new event-lifecycle publishing path, and if the path feeds other things, the effect spreads.
- **Weeks will be enough, and nothing will be more urgent.** Setup deferred in the middle of ongoing work tends to slip, and the system sits in an unfinished state longer than planned.
- **Failure can be contained to that queue.** If the disk layer misbehaves on a shared broker cluster, it may affect neighbouring queues through resource contention.
- **A rollback exists.** The plan does not say what happens to events already in the new queue if the layer must be removed.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| New disk layer | Completed ops setup | Unmonitored failure |
| Lifecycle events | The new queue | Lost or delayed events |
| Shared broker | Resource isolation | Contention with other queues |

### Evidence gaps
- The setup items are not listed, so their importance cannot be judged.
- No load test results for the disk layer.
- No rollback plan for data in the queue.

### Cheapest checks
- List the incomplete setup items and mark which ones are safety-critical.
- Run the queue at expected peak in staging.
- Restrict the new queue's disk and I/O use so it cannot starve others.

### TOP 3
The plan assumes that the unfinished operational setup is not needed for safe operation, when it likely includes monitoring, alerting and recovery.
It assumes that the new disk layer will behave in production as in testing, and that any problem stays inside one queue on a shared broker.
It assumes that the remaining setup will really be finished in the following weeks, with no rollback plan for the events already in the queue.

=== Q002 ===
PLAN:
Plan (June 2026): Telstra runs Australia's national mobile network, with a core built around an IP Multimedia Subsystem (IMS) core.
- In 2020 it replaced a piece of original core network hardware with a new chassis.
- In the previous October, a failover configuration issue was seen in the IMS core; it was observed but not recorded as a problem ticket.
The plan is to continue operating the network as it is configured.

--- ANALYSIS A ---
The plan assumes the network's known weak points are not a real risk.
### TOP 3
1. It assumes the unrecorded failover configuration issue in the IMS core is harmless, though with no problem ticket nobody owns or fixes it.
2. It assumes the 2020 chassis replacement left the core's failover behaviour correct, with no sign that it was verified.
3. It assumes failover will work the first time it is needed in a real fault, since the issue was seen but never tested or resolved, and a national network magnifies the impact.

--- ANALYSIS B ---
Atomic claims: C1 a national mobile network core is built around an IMS core; C2 replaced hardware (new chassis, 2020) behaves like the original; C3 an observed failover configuration issue from the previous October is not a problem; C4 operating as configured is safe.

Headline flaw: a known failover anomaly was seen and not ticketed, so it has no owner, no fix and no tracking, in the very component whose failover is the safety design. The plan keeps it as is.

1. (Critical, breaks C3) An observed-but-unrecorded failover fault is an unknown latent defect in a single-point-of-failure-class component. When a real failover happens, the recovery probably fails the same way. Fix: raise a problem ticket now, reproduce in lab, fix, and test failover in a controlled window.
2. (High, breaks C2) The new chassis from 2020 differs from the original hardware in firmware, interfaces or timing; failover config tuned for the old design may not be right. Fix: audit config against the chassis, and test failover with it.
3. (High, breaks C4) No failover test is stated; configuration correctness is shown only by actually failing over. Fix: scheduled failover tests with traffic, measuring service impact.
4. (High, breaks C1) National concentration: one IMS core serves emergency calls and voice for the country, so a failure is national and affects emergency calling. Fix: geo-redundant core and tested emergency-call fallback.
5. (Medium) Process failure itself: unrecorded observations imply others went unrecorded. Fix: review recent unticketed anomalies and change the rule so observations are logged.

### TOP 3
1. The failover configuration issue seen last October was harmless, so it needed no problem ticket, fix or test.
2. Failover on the IMS core with the 2020 replacement chassis works as designed, though it has not been proven by a test.
3. A single national IMS core configuration is safe to leave as is, including for emergency calls.

=== Q003 ===
PLAN:
Plan (15 October 2026): Google Cloud's europe-west2-b zone in London is powered by a 2N utility design, with duplicate power paths for every critical load.
- Two independent utility feeders, A and B, supply the site; a standby utility connection is available for manual campus-wide transfer.
- A central high-voltage generator bank, controlled by a dual-redundant PLC, provides backup power; UPS units are sized to bridge only about five minutes.
- After issues in a quarterly generator load test on 14 October, feeder B's circuit breaker has been opened so the feeder B pathway can be repaired.
The plan is to complete the repairs on feeder B and then close its breaker.

--- ANALYSIS A ---
### Summary
Google Cloud's europe-west2-b has feeder B's breaker opened for repairs after generator load test issues on 14 October, and the plan is to repair it and then close the breaker. During this, the 2N design is running on one feeder with backup systems that were just shown to have problems.

### Weak assumptions
- **The site is still effectively redundant.** With feeder B open, the design is no longer 2N. A fault on feeder A leaves no second utility path.
- **The generators work.** The issues arose in a load test of the generator bank, and the plan does not say the cause is known or fixed, though the generators are the next line of defence.
- **Five minutes of UPS is enough.** The UPS bridge is short, so if the generators fail to start, take load or synchronise within that window, the load drops.
- **The central generator bank and its dual PLC are independent of the test issue.** If the PLC or the bank's control logic caused the test problem, the "dual-redundant" control may share the same fault.
- **The standby utility connection and manual campus-wide transfer can be done in time.** A manual action within five minutes needs people, access and clear steps, and a campus-wide transfer affects other zones.
- **Repairs and closing the breaker will go safely.** Closing a breaker after repair is itself a risk, and the plan has no stated tests before re-energising.

### Dependencies and coupling
| Layer | Status | Risk |
|---|---|---|
| Feeder A | Sole utility feed | Single point of failure |
| Feeder B | Open for repair | No second path |
| Generators | Test issues, cause unclear | May not carry load |
| UPS | About 5 minutes | Short window |
| Manual transfer | Human action | Slow, wide impact |

### Evidence gaps
- Root cause of the 14 October test issues is not stated.
- No stated repair time, so exposure length is unknown.
- No stated verification of the generators before relying on them.

### Cheapest checks
- Identify the load-test fault and confirm that generators can start and carry load now.
- Pre-brief and rehearse the manual transfer to the standby connection.
- Set a limit on how long the site runs without feeder B and state a trigger for moving load away.

### TOP 3
The plan assumes that the site is still safe on a single utility feeder, when with feeder B open the 2N design no longer protects against a fault on feeder A.
It assumes that the generator bank will carry the load if feeder A drops, although it just had issues in a load test whose cause is not stated, and the UPS bridges only about five minutes.
It assumes that the manual standby transfer and the later closing of feeder B's breaker will go smoothly, with no stated time limit, rehearsal or tests.

--- ANALYSIS B ---
**Frame.** Complete the feeder B repairs and then close its breaker. Horizon: one week after 15 October 2026.

**The failure, declared.** It is late October 2026. During the repair window feeder A faulted or was lost while feeder B was open, so the zone ran on one feed. Or the breaker was closed onto an unresolved fault. The generator bank and its dual-redundant PLC, whose load test had just shown issues, did not carry the load; the UPS lasted only about five minutes; and the manual campus-wide standby transfer was too slow. The zone lost power and servers went down.

**Summary.** The "2N" design is not 2N while feeder B is open. The generator bank had just shown problems, and the UPS gives only minutes, so there is no time for manual steps.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Feeder A fails while B is open (single feed) | M | H | Any feeder A alarm or utility event | Delay repairs to low-risk windows, stage standby, watch weather | Facility manager | Feeder A alert immediately stops repair and closes B if safe |
| 2 | Generator or PLC fault found in the 14 October test is unresolved | M | H | Root cause not confirmed | Root-cause before relying on it; temporary generators | Electrical lead | Without a confirmed cause treat generators as unavailable and escalate |
| 3 | Five-minute UPS too short for manual transfer or generator start | H | H | Time to complete transfer in rehearsal | Pre-stage standby, rehearse, staff on site | Facility manager | Rehearsal over four minutes means no work on B |
| 4 | Closing the breaker onto an unrepaired or unverified fault | M | H | Test results before closing | Insulation and protection tests, second sign-off | Electrical lead | Failed pre-close test cancels the close |
| 5 | Customers not warned or workloads not moved from the zone | M | M | n/a | Move critical workloads, notify | Service owner | n/a |

### TOP 3
1. The zone has a single utility feed during the repair, with the 14 October generator problem not confirmed as resolved.
2. The UPS gives only about five minutes, shorter than a manual transfer or generator recovery is likely to take.
3. The breaker is closed onto a repair that was not independently verified.

=== Q004 ===
PLAN:
Plan (late August 2026): Inngest's execution services reach state held in AWS.
- The team is working toward bringing a new data center online.
The intention is to carry on with the work toward the new data center as scheduled. The team's aim is to keep the execution services running unchanged for customers throughout, on a schedule that matches the new data center's opening.

--- ANALYSIS A ---
Atomic claims: C1 execution services reach state in AWS; C2 the new data center can be brought online alongside; C3 the work can run on schedule with unchanged service; C4 schedule can match the data center's opening.

Headline flaw: the services reach state held in AWS, and a new data center moves compute away from that state. Latency, bandwidth, and failure behaviour of cross-site state access change, and the plan states the aim ("unchanged for customers") without any design that achieves it.

1. (Critical, breaks C3) Cross-site round-trips to AWS-held state add latency for every state operation, which in a durable-execution engine multiplies across steps. Fix: measure latency per operation; place state or caching near compute; set a latency budget.
2. (High, breaks C2) Connectivity between the data center and AWS (links, firewalls, peering, DNS, credentials) is a new dependency with its own failure modes; a link fault stalls execution. Fix: redundant links, tested failover, and timeouts and retries designed for it.
3. (High, breaks C4) The schedule is bound to the opening date of a facility the team does not control. Slippage forces either a rushed cutover or idle risk. Fix: decouple the software readiness from the opening date; a gate-based cutover.
4. (Medium, breaks C3) Cutover that is not gradual risks all customers at once. Fix: move a small tenant slice first, with automatic return.
5. (Medium) Consistency and data-residency issues: running in two places against one store creates split behaviour in failures. Fix: define the authoritative location and fencing for state.

### TOP 3
1. Execution services can run from the new data center against state held in AWS without latency or reliability regressions customers can notice.
2. The data center opens on a date the cutover schedule can rely on.
3. The link between the new data center and AWS will not become a new single point of failure.

--- ANALYSIS B ---
### Summary
Inngest will keep working toward a new data center while its execution services, which reach state in AWS, run unchanged for customers on a schedule matched to the new site's opening. The assumptions are about timing and about hidden cross-site dependencies.

### Weak assumptions
- **The new data center opens on the date the schedule needs.** Facilities and network delivery often slip, and the plan ties its own schedule to that date.
- **Execution services can reach AWS state the same way from the new site.** Latency, bandwidth, network paths and security rules differ, and services built to be near that state may slow or time out.
- **Services will keep running unchanged during the work.** Preparing for a new site usually touches networking, configuration and deploys, so unchanged operation is a target, not a given.
- **State held in AWS is a stable dependency.** Any change in how state is reached, such as new endpoints or routes, risks cutting existing access.
- **Latency-sensitive workloads tolerate cross-site distance.** Durable execution involves frequent state reads and writes, and added round-trip time multiplies.
- **Cost and capacity are acceptable.** Data transfer between sites and AWS carries cost and limits the plan does not mention.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| New data center | Vendor and build timeline | Date slip |
| AWS state access | Network and routing | Latency or outage |
| Execution services | Low-latency state reads | Slowdown, timeouts |
| Schedule | New site's opening date | Rushed or idle work |

### Evidence gaps
- No measured latency between the new data center and the AWS state.
- No contingency if the opening date slips.
- No statement of which steps touch production before the move.

### Cheapest checks
- Measure round-trip time and throughput from the new site to AWS before moving anything.
- Make the schedule independent of the opening date, with checkpoints.
- Run a canary of the execution services from the new site.

### TOP 3
The plan assumes that the new data center will open on time, and ties the whole schedule to that date.
It assumes that execution services will reach state in AWS from the new site with acceptable latency and the same reliability.
It assumes that the preparation work can proceed without any change visible to customers, even though it touches networking and configuration in production.

=== Q005 ===
PLAN:
Plan (June 2026): Telstra runs Australia's national mobile network, with a core built around an IP Multimedia Subsystem (IMS) core.
- In 2020 it replaced a piece of original core network hardware with a new chassis.
- In the previous October, a failover configuration issue was seen in the IMS core; it was observed but not recorded as a problem ticket.
The plan is to continue operating the network as it is configured.

--- ANALYSIS A ---
### Deconstruction
- **Irreducible job**: Australians can make calls, including emergency calls, on the network without interruption.
- **Parts**: IMS core; 2020 replacement of original core hardware with new chassis; an October failover configuration issue seen but not ticketed.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Core is a single dependency for voice | Fact | IMS-centred | Failure is national |
| Failover must work when needed | Hard (requirement) | Purpose of redundancy | An observed failover issue is evidence it may not |
| Issue unrecorded | Soft (process) | No ticket | What is not ticketed is not tracked, scheduled or fixed |
| Chassis change in 2020 is finished | Assumption | Replacement done | Config and behaviour may differ from the hardware it replaced |
| Operating as configured is safe | Assumption | Plan | The config contains the known issue |

### Reconstruction
A known failover defect in a core component is an open risk regardless of paperwork. Reproduce, ticket, fix, then test failover on the real configuration.

### Key Insight
An observation that was never made a record was never going to be acted on.

### TOP 3
1. The observed failover configuration issue is harmless or self-limited, although nobody investigated it.
2. Failover to the redundant element will work in a real fault, including on the replaced chassis.
3. Informal observations are remembered and handled, with no ticket to track them.

--- ANALYSIS B ---
### Summary
Telstra will keep operating its national mobile network as configured, with an IMS core built on hardware partly replaced in 2020 and a failover configuration issue seen the previous October but never ticketed. The plan leaves a known anomaly open.

### Weak assumptions
- **An observed but unrecorded failover issue is harmless.** With no problem ticket, nobody owns it, tracks it, or knows whether it recurs or what triggers it.
- **Failover will work when the core needs it.** The one place a failover problem was seen is the one that matters in an outage, and the plan does not say it has been tested since.
- **The 2020 chassis replacement left configuration consistent.** Mixing old and new equipment can leave settings, firmware or routing that differ in ways that appear only under failover.
- **Operating "as configured" is stable.** Configuration drift, software updates and traffic growth since 2020 may have changed the conditions under which the setup was validated.
- **Redundancy exists in practice.** A redundant IMS core only helps if failover is correct, so the redundancy is only as good as its last test.
- **Emergency calls and national coverage are not at risk.** IMS carries voice and emergency calls, so the effect of a failure reaches the whole country.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| IMS core | Working failover | Outage on a fault |
| 2020 chassis | Matching configuration | Latent mismatch |
| Unticketed issue | Someone's memory | Lost knowledge |
| National network | One core design | Wide blast radius |

### Evidence gaps
- No record of what the October issue was or whether it recurred.
- No failover test result since the chassis change.
- No owner for the anomaly.

### Cheapest checks
- Open a problem ticket and reconstruct the October event from logs.
- Run a controlled failover in a maintenance window.
- Compare configuration between the replaced chassis and its peers.

### TOP 3
The plan assumes that a failover configuration issue observed last October and never ticketed is harmless, when nobody owns it and it is in the core of the network.
It assumes that failover in the IMS core works when needed, with no stated test since the 2020 chassis change.
It assumes that running the network as it is configured is stable, although hardware, configuration and load have changed since the setup was validated.

=== Q006 ===
PLAN:
Plan (mid-July 2026): OpenAI runs ChatGPT, Codex, Voice, Connectors and file features on top of one shared internal service that many products call.
- The shared service is backed by a data store in each region.
- Caches sit in the request path.
- Automatic failover can move traffic away from unhealthy regional infrastructure; redirecting traffic away from a failing region is otherwise manual.
- Retry and circuit-breaker controls are in place.
- The cloud infrastructure provider has planned work in the region.
The plan is to let that work proceed and keep the services running normally.

--- ANALYSIS A ---
The plan assumes planned cloud work in the region will not hurt a heavily shared dependency.
### TOP 3
1. A single shared internal service sits under many products, so any degradation spreads widely, and the plan does not isolate it from the planned work.
2. It assumes automatic failover covers the problem, but redirecting away from a failing region is otherwise manual, and caches, regional data stores and retries may behave badly during the work.
3. It assumes retry and circuit-breaker controls limit the damage, though retries can add load and cause a storm on the remaining capacity.

--- ANALYSIS B ---
### Deconstruction
- **Irreducible job**: users of every product get answers while a region or the provider's infrastructure is disturbed.
- **Parts**: one shared internal service for many products; regional data store; caches in request path; automatic failover for unhealthy infrastructure, manual otherwise; retries and circuit breakers; provider's planned work in region.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Shared service is a common dependency | Fact | Stated | One failure reaches all products |
| Failover automatic only for unhealthy infrastructure | Fact | Stated | Degraded but "healthy" gets no auto action |
| Redirect away from failing region otherwise manual | Fact | Stated | Human latency during an incident |
| Retries are protective | Assumption | Controls "in place" | Retries amplify load on a struggling service |
| Caches absorb problems | Assumption | In path | Caches can also serve stale or fail cold |
| Provider's planned work is safe | Assumption | Their schedule | Not under the team's control |

### Reconstruction
The blast radius is the sum of all products using the service. Reduce by isolating, or by making the shared service degrade rather than fail; pre-position a manual failover with a decision rule before the work starts.

### Key Insight
Many products share one point whose failure is not covered by the automatic failover.

### TOP 3
1. A problem caused by provider work shows up as "unhealthy infrastructure", so automatic failover fires, rather than a partial degradation needing manual action.
2. Retry and circuit-breaker settings prevent amplification instead of causing it when the shared service slows.
3. An operator can spot the problem and redirect traffic fast enough, with the data store and caches in the region consistent.

=== Q007 ===
PLAN:
Plan (June 2026): Reforged Labs sells a software platform that automates video-ad planning, creation and testing for mobile game developers, launched in open beta in 2024.
- Customers include Supercell, King, Ubisoft, Playtika and Scopely, plus other clients on six-figure contracts.
- It raised $3.9M in seed funding led by DCM, with Y Combinator, Epakon Capital, Goodwater Capital, the Phoenix Fund and angels, including King co-founder Sebastian Knutsson.
The plan is to keep building, win more large studios, and grow.

--- ANALYSIS A ---
### Summary
Reforged Labs sells an automated video-ad platform for mobile game developers and plans to keep building, win more large studios and grow. The strengths listed are customers and funding. The plan rests on market and platform dependence not covered by those facts.

### Weak assumptions
- **Marquee customers mean durable revenue.** Named studios may be on pilots, experiments or small budgets, and "six-figure" contracts are modest relative to such firms' ad spend and can be dropped.
- **Large studios will keep buying from a startup rather than build or switch.** Big studios have in-house creative teams and can build tools, or pick general AI video tools that improve quickly.
- **Automation of video-ad creation stays a defensible product.** General-purpose generative models may make the core capability cheap, leaving little to sell beyond workflow.
- **Ad performance depends on stable platforms.** Mobile ad channels and attribution rules change, and results from creative testing can change with them.
- **$3.9M seed money lasts long enough.** Enterprise sales cycles with large studios are long, and a small team carries high cost per account.
- **The mobile gaming market stays healthy.** The customer base is narrow, with a few large buyers, so losing one hurts, and the sector is cyclical.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| Revenue | Few large studios | Concentration risk |
| Product edge | Model quality gap | Commoditisation |
| Growth | Long sales cycles | Cash runs out first |
| Demand | Mobile ad market | Cyclical downturn |

### Evidence gaps
- No stated revenue, retention or renewal numbers.
- No evidence that customers pay for the platform rather than trial it.
- No data on switching cost or why studios would not build in-house.

### Cheapest checks
- Ask named customers what share of ad creative is made on the platform.
- Measure renewal and expansion rates.
- Test whether a general video-AI tool reproduces the platform's main outputs.

### TOP 3
The plan assumes that big-name customers and six-figure contracts show durable demand, when they may be pilots that the studios can drop or replace.
It assumes that the product keeps an edge as general-purpose AI video tools improve and studios can build in-house.
It assumes that the seed funding lasts through long enterprise sales cycles in a narrow, cyclical market with a few large buyers.

--- ANALYSIS B ---
### Deconstruction
- **Irreducible job**: produce video ads that game developers' players respond to, cheaper and faster than agencies do.
- **Parts**: platform automating planning, creation and testing; open beta 2024; big-studio customers; six-figure contracts; $3.9M seed; plan keep building, win more large studios, grow.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Customers pay six figures | Fact | Stated | Paid today; renewals unproven |
| Large studios are a small, known set | Fact | Mobile gaming | The market of such buyers is finite |
| Large studios will keep buying | Assumption | Named logos | Studios can build in-house, or use general AI tools |
| Platform advantage lasts | Assumption | Unstated | Generative video improves for everyone |
| Seed money lasts to the next milestone | Assumption | $3.9M | Runway vs sales cycle with large studios |
| Ad performance improves with the tool | Assumption | Core claim | Needs measured lift against baseline |

### Reconstruction
Function: a measurable lift in user acquisition per dollar. Customers keep paying only if lift is evidenced. Build around proof of lift per studio, and expand within existing customers.

### Key Insight
Logos and funding are taken as evidence of durable value, when value is measured by lift.

### TOP 3
1. Large studios will not bring this capability in-house or get it from general-purpose AI tools as those improve.
2. Customers see measurable lift that makes them renew and expand, not only pilot.
3. A small set of big studios is a large enough market, with sales cycles short enough, to carry growth on this funding.

=== Q008 ===
PLAN:
Plan (early July 2026): Inngest publishes execution metrics through a message broker, from where they are ingested into its analytics store.
- The metrics are used by the product.
- Maintenance on the broker cluster is scheduled to prepare it for planned capacity work.
- The team intends to finish the maintenance, then go on to the capacity work.
The metrics keep flowing to the product meanwhile, and the team's aim is to keep the metrics pipeline unchanged for customers during the work.

--- ANALYSIS A ---
Atomic claims: C1 metrics flow through the broker into the analytics store; C2 the product depends on them; C3 broker maintenance is a safe prelude to capacity work; C4 customers see no change.

Headline flaw: maintenance on a broker that sits in the middle of a product-facing pipeline, with no stated buffering or catch-up design. "Metrics keep flowing" is asserted, not designed; maintenance on a message broker typically means partition moves, restarts or leader elections, which pause or lose flow.

1. (Critical, breaks C3/C4) Restarts and rebalances cause ingestion lag, duplicates or dropped messages. Product features showing metrics show gaps or stale values. Fix: rolling maintenance one node at a time with replication verified, and check consumer lag as a gate.
2. (High, breaks C4) Producers may drop metrics rather than block when the broker is slow; metrics are often best-effort, so loss is silent. Fix: producer-side buffering and a count reconciliation between published and ingested.
3. (High, breaks C2) Analytics ingestion downstream may not be idempotent; replays after maintenance create double counts. Fix: dedupe keys or idempotent writes.
4. (Medium, breaks C3) Two sequential changes (maintenance, then capacity work) make failure attribution hard and the second starts with the cluster in a less-tested state. Fix: a stabilisation window and checks between them.
5. (Medium) Product dependence on metrics means no degraded mode: if they stall, the product breaks visibly. Fix: define a graceful display for stale data.

### TOP 3
1. A rolling maintenance of the broker cluster will not interrupt or lose metric messages, though nothing in the plan shows buffering or replication checks.
2. Downstream ingestion into the analytics store tolerates lag and replay without double counting or gaps.
3. Customers will see no difference during the work, with no degraded-mode behaviour designed for a stalled pipeline.

--- ANALYSIS B ---
The plan assumes broker maintenance and capacity work will not disturb the metrics flow.
### TOP 3
1. It assumes maintenance on the broker cluster can be done without interrupting publishing, so metrics stay continuous, though the broker is a single path for the product's data.
2. It assumes the cluster has enough headroom during maintenance and capacity work, which may reduce capacity at the time it is needed.
3. It assumes ingestion into the analytics store keeps up and customers will not see gaps, lag or duplicates, with no backup path or catch-up plan stated.

=== Q009 ===
PLAN:
Plan (early November 2026): United Launch Alliance will fly Vulcan Centaur on its return to flight, carrying satellites for Amazon's Leo constellation.
- Earlier Vulcan flights had problems with their solid rocket motors, which led to a stand-down while investigators examined the cause.
- Improvements were made to the motor nozzles for this launch.
- ULA flies the launch with those improvements in place, and the satellites are its payload.
The intention is to launch on the planned date and deploy the payload on the planned trajectory.

--- ANALYSIS A ---
### Summary
ULA intends to launch Vulcan Centaur on its return to flight on the planned date. The plan rests on the nozzle improvements actually fixing the solid rocket motor problems.

### Weak assumptions
- **The nozzle changes address the root cause.** Earlier motor problems led to a stand-down. If the cause was broader than the nozzle, improvements do not resolve it.
- **Investigators have identified the cause correctly.** The plan says the stand-down let investigators examine the cause, but does not say the cause was confirmed.
- **Ground testing predicts flight behaviour.** Motor performance in flight, under real loads and temperatures, may differ from static firings.
- **The launch date will hold.** Return-to-flight dates usually move with weather, range availability, hardware findings and final reviews.
- **A flight with a paying customer is the right test.** Flying valuable Amazon Leo satellites on a vehicle with a recent history puts a customer's assets at risk.
- **A single success restores confidence.** One good flight does not show the problem is gone if it was intermittent.

### Dependencies and coupling
| Item | Depends on | Weakness |
|---|---|---|
| Fix | Correct diagnosis | Cause may be wider |
| Date | Reviews, weather, range | Slips are likely |
| Payload | Motor performance | Customer assets exposed |

### Evidence gaps
- No stated number of prior flights or tests with the changed nozzle.
- No statement of the failure rate that triggered the stand-down or the margin since.
- No contingency if the motors misbehave in flight.

### Cheapest checks
- Ask for the root-cause report and check that the nozzle change maps to it.
- Review static-fire data with the changed design, including at flight extremes.
- Confirm whether a less valuable payload was considered.

### TOP 3
The plan assumes that the nozzle improvements fix the actual cause of the earlier solid rocket motor problems, which may not be fully understood.
It assumes that ground testing and the investigation make the flight safe, when behaviour in flight may differ and the issue may be intermittent.
It assumes that the planned date and trajectory will hold, and that carrying a customer's satellites is an acceptable way to prove the fix.

--- ANALYSIS B ---
**Frame.** Fly Vulcan on its return to flight with the nozzle fixes and deploy Amazon Leo satellites. Horizon: the day of launch plus one month.

**The failure, declared.** It is December 2026. Vulcan flew again and suffered another solid rocket motor anomaly, or a different failure, and the Amazon satellites were lost or placed in the wrong orbit. The nozzle fix addressed the identified cause, but the investigation had been incomplete, or the improvement had too little test data behind it.

**Summary.** A fix to one found cause is not proof there is no other cause. The payload is a customer's multiple satellites, so the downside is large.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Root cause only partly identified; the nozzle change does not remove it | M | H | Ground test of fixed motors shows margin shortfall | Additional qualification firings, independent review | Chief engineer | Any ground-test anomaly scrubs the launch |
| 2 | Limited flight and test data for the modified nozzle | M | H | Few motors built to the new standard | Inspect each motor, acceptance data | Quality lead | Out-of-family motor data stops use of that motor |
| 3 | Schedule and commercial pressure after a stand-down | H | H | Date held despite open items | Independent go/no-go authority | Launch director | Open safety item means no launch |
| 4 | Other subsystems unexamined (upper stage, ground systems) | L | H | Telemetry anomalies in the countdown | Full readiness review | Mission assurance | n/a |
| 5 | Payload multi-satellite deployment is a single point of loss | L | H | n/a | Insurance, staged manifest | Customer liaison | n/a |

### TOP 3
1. The investigation may not have found every cause of the motor problems.
2. Pressure to resume flying pushes the launch past unresolved items.
3. The modified nozzle has limited flight and test history.

=== Q010 ===
PLAN:
Plan (early July 2026): Inngest runs its durable-execution platform with services that use runtime configuration values.
- Internal traffic between services uses an optimised gRPC transport; a legacy HTTP transport is kept as a per-customer opt-out.
- The team releases new versions of the platform to production through its normal pipeline.
The intention is to keep this arrangement as it is and continue releasing.

--- ANALYSIS A ---
### Summary
Inngest plans to keep its current arrangement (optimised gRPC with a legacy HTTP opt-out, runtime configuration values, and normal releases) and continue shipping. The interplay of configuration and transport during releases is the likely weak area.

### Weak assumptions
- **Runtime configuration values are always present and valid at the time services read them.** If a release changes or removes a value, or a service starts before the value arrives, behaviour changes silently.
- **The two transports behave equivalently.** The gRPC and legacy HTTP paths may differ in timeouts, retries, headers and error handling, so a per-customer opt-out creates a path that gets less testing.
- **The normal pipeline catches transport and config bugs.** Tests on the default path may not cover customers on the opt-out path, nor a mismatch between services on different versions.
- **Services at mixed versions talk to each other correctly.** During a rollout, old and new instances coexist, and a change in how a configuration value or transport is used can break the pair.
- **Continuing to release is neutral.** Each release is a chance to change the config surface, and the plan has no extra checks for that.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| Config values | Delivery and defaults | Missing or wrong value |
| gRPC transport | Matching versions | Mismatch during rollout |
| HTTP opt-out | Test coverage | Untested path |
| Release pipeline | Realistic tests | Misses config cases |

### Evidence gaps
- No data on how many customers use the opt-out.
- No stated tests of mixed-version behaviour.
- No fallback if a config value is absent.

### Cheapest checks
- Add a pipeline test that runs the key flows on both transports.
- Make services fail loudly or use a safe default when a config value is missing.
- Test one rollout with mixed versions in staging.

### TOP 3
The plan assumes that runtime configuration values will always be present and correct when services read them, including during releases.
It assumes that the gRPC and legacy HTTP paths behave the same, so the opt-out path is as well tested as the default.
It assumes that the normal release pipeline will catch problems from mixed versions during rollout, with nothing in the plan that tests that case.

--- ANALYSIS B ---
Atomic claims: C1 the services read runtime configuration values safely; C2 gRPC internal transport is optimised and the legacy HTTP is a safe opt-out; C3 the normal release pipeline is adequate; C4 keeping the arrangement as it is (while releasing) is stable.

Headline flaw: two independent sources of change, config values and releases, interact, and nothing guards the pairing. A release that changes how config is read, or a config value that is invalid for the transport, goes through the "normal pipeline" which probably tests code, not config-by-customer combinations.

1. (Critical, breaks C1/C3) Runtime configuration is changed outside the release pipeline's gates, so it bypasses its tests and staging. A bad value takes effect everywhere at once. Fix: validate config against schema, roll out progressively, and keep a fast revert.
2. (High, breaks C2) Per-customer opt-out doubles the code paths; the legacy HTTP path gets less testing, so customers who opted out are the ones most exposed, and a release can regress it silently. Fix: test both transports in CI and in canary, or deprecate the opt-out.
3. (High, breaks C3) Normal pipeline releases to production without stated canary or automatic rollback. A defect rolls out fleet-wide before detection. Fix: staged rollout with automated health gates.
4. (Medium, breaks C4) Version skew during rollout: old and new services talk gRPC while config differs. Mixed versions are a classic source of incompatibility. Fix: explicit compatibility rules and a skew test.
5. (Medium) "Keep as it is" ignores dependency drift (libraries, gRPC upgrades), which changes the arrangement without anyone deciding to. Fix: pin and review.

### TOP 3
1. Runtime configuration values can change safely without going through the same gates as a code release.
2. The legacy HTTP opt-out path stays correct while releases continue, though it is exercised by few customers.
3. The normal pipeline catches a bad release before it reaches all production.

=== Q011 ===
PLAN:
Plan (mid-September 2026): Linear runs live updates for its apps through a component that reads the change stream of the primary data store.
- Sync servers subscribe to that stream, apply authorisation filters for each client connection, and push updates to clients over WebSocket.
- The team plans to deploy a new version of that component to its EU region.
- The sync servers and the data store they read from stay in normal use during the deploy.
The intention is to complete the EU deploy as part of normal work.

--- ANALYSIS A ---
Atomic claims: C1 a component reads the primary store's change stream; C2 sync servers subscribe, filter by authorisation, push over WebSocket; C3 deploying a new version to EU is a normal task; C4 sync servers and the data store stay in normal use during it.

Headline flaw: the component is the single bridge between database writes and every client's live view. Deploying it in place without a stated way to resume the stream means gaps or duplicates in updates, and with authorisation filtering downstream the failure can also be a data-exposure problem.

1. (Critical, breaks C3) Replacing the stream reader can lose or replay changes if the position (offset, resume token) is not carried over; clients then see stale or inconsistent data without error. Fix: persist and hand over the position; verify no gaps by sequence check; test the handover.
2. (High, breaks C2) A new version could change event format or ordering; the sync servers are not changed, so the contract between them may break. Fix: contract tests and a compatible-first rollout.
3. (High, breaks C2) Authorisation filtering at the sync servers relies on events carrying the right data; a change upstream can leak fields or stale-permission updates to clients. Fix: security regression tests on filtering for the new version.
4. (Medium, breaks C4) During the deploy, a restart disconnects or stalls clients; reconnect storms hit the sync servers and the store. Fix: staged deploy, connection draining, jittered reconnect.
5. (Medium, breaks C3) "Normal work" in a single region lacks a canary equivalent; EU users are the first and only test. Fix: run the new version in shadow, reading but not publishing, and compare outputs.

### TOP 3
1. The new component version resumes the change stream exactly where the old one stopped, with no lost, duplicated or reordered changes.
2. The new version keeps the same event contract and leaves per-client authorisation filtering correct.
3. Clients and sync servers will absorb the restart without a reconnect storm or stale views in the EU region.

--- ANALYSIS B ---
The plan assumes the new component deploys cleanly while its dependents keep running.
### TOP 3
1. It assumes the new version reads the change stream correctly and keeps pace, though a bug could drop, duplicate or reorder updates that the sync servers then push on.
2. It assumes the authorisation filters on the sync servers still apply correctly to whatever the new version emits, so a mismatch could leak data across clients.
3. It assumes sync servers and the data store tolerate the restart and deploy without a reconnect surge, and that a rollback is available and quick.

=== Q012 ===
PLAN:
Plan (mid-July 2026): OpenAI runs ChatGPT, Codex, Voice, Connectors and file features on top of one shared internal service that many products call.
- The shared service is backed by a data store in each region.
- Caches sit in the request path.
- Automatic failover can move traffic away from unhealthy regional infrastructure; redirecting traffic away from a failing region is otherwise manual.
- Retry and circuit-breaker controls are in place.
- The cloud infrastructure provider has planned work in the region.
The plan is to let that work proceed and keep the services running normally.

--- ANALYSIS A ---
### Summary
OpenAI runs ChatGPT, Codex, Voice, Connectors and file features on one shared internal service with a regional data store, caches, partial automatic failover and manual region redirection. Planned provider work in the region is to proceed with normal service.

### Weak assumptions
- **A shared service is not a shared failure.** One service serving many products means one fault breaks all of them at once, so the blast radius is the whole product set.
- **Automatic failover covers the cases that occur.** The plan says redirecting traffic from a failing region is otherwise manual, so partial degradation, which health checks may not call "unhealthy", falls to humans.
- **Manual redirection is fast and the other region can take the load.** A sudden shift needs spare capacity, warm caches and data in the target region, and any shortfall causes a second failure.
- **Caches help in an incident.** Caches in the request path can serve stale data, amplify stampedes on cold start, or hide a fault until they expire.
- **Retries and circuit breakers contain failures.** Retries can multiply load on a struggling store, and a mis-tuned breaker may trip too late or too early.
- **The provider's planned work is safe.** The plan lets it proceed without any step on the team's side, such as moving traffic first or reducing load.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| Shared service | Regional data store | Region fault hits all products |
| Failover | Health signals | Missed partial failure |
| Manual redirect | Humans, spare capacity | Delay or overload |
| Retries | Sane tuning | Load amplification |

### Evidence gaps
- No stated capacity of the other regions at peak.
- No test of manual redirection under load.
- No pre-emptive step during the provider's work.

### Cheapest checks
- Shift a slice of traffic away from the region before the work and observe.
- Review retry budgets and breaker thresholds for the shared service.
- Confirm cache behaviour on cold start of the target region.

### TOP 3
The plan assumes that a single shared service can fail without taking down every product that calls it, when its data store is regional and the blast radius is wide.
It assumes that failover will happen in time, although only some of it is automatic and redirecting traffic away from a failing region is otherwise manual.
It assumes that planned provider work in the region can proceed with no preparation by the team, such as moving traffic or reducing load first.

--- ANALYSIS B ---
Atomic claims: C1 many products share one internal service; C2 regional data stores back it; C3 caches in the request path are safe; C4 automatic failover covers unhealthy infrastructure, region redirect is otherwise manual; C5 retry and circuit breakers contain failures; C6 the cloud provider's planned work in the region can proceed without effect.

Headline flaw: a single shared service is a shared fate for every product, and the plan proposes to let provider maintenance proceed in a region without reducing exposure; manual region redirection and retries that amplify load make a localized event into a global one.

1. (Critical, breaks C1/C6) Blast radius: one degraded dependency takes ChatGPT, Codex, Voice, Connectors and files together. Fix: isolate by product (bulkheads) and priority tiers; shed low-priority callers first.
2. (Critical, breaks C4) Manual redirect is slow and requires a human to recognise a failing region; automatic failover covers only "unhealthy" as detected, not gray failures. Fix: define triggers that fire automatically, practise the manual runbook, and set a time target.
3. (High, breaks C5) Retries across many callers produce retry storms against a degraded store; circuit breakers tuned for one failure mode may stay open or never trip. Fix: retry budgets, jitter, and tested breaker thresholds under load.
4. (High, breaks C3) Caches in the path hide a backend problem until they expire, then drop the load on the data store at once; cache and data-store failure interact. Fix: stale-while-error behaviour and cache warm-up planning.
5. (Medium, breaks C6) Planned provider work reduces capacity or redundancy in that region, so the weak points (items 2 and 3) are what the work will test. Fix: pre-emptively shift traffic or add capacity ahead of the window, with extra on-call.

### TOP 3
1. A single shared service across all products will degrade gracefully, though its failure hits every product at once.
2. Region redirection that is manual outside automatic failover will happen quickly enough during provider maintenance.
3. Retry and circuit-breaker controls limit a failure instead of amplifying load on the regional data store and caches.

=== Q013 ===
PLAN:
Plan (late September 2026): Starfish Space will launch its first Otter spacecraft on 1 October 2026 on a commercial rideshare mission.
- It is part of NASA's SSPICY demonstration, which tests low-cost inspection, rendezvous and proximity manoeuvres in low Earth orbit.
- The flight profile is to approach several resident space objects and evaluate relative-navigation algorithms.
- A docking demonstration with a target object is a possible secondary objective.
- The Otter is the company's first servicing spacecraft.
The team intends to run the demonstration through its planned sequence after launch.

--- ANALYSIS A ---
Atomic claims: C1 launch on 1 October on a commercial rideshare; C2 the vehicle survives launch and reaches a working state; C3 relative-navigation approaches to several objects work; C4 docking is optional; C5 running "the planned sequence" after launch is right.

Headline flaw: this is a first flight of a first spacecraft doing a novel proximity-operations sequence. The plan assumes a nominal path and does not say how it adapts when the first item fails.

1. (Critical, breaks C2/C5) First-flight infant mortality: power, comms, thermal and attitude-control problems early in life are the commonest cause of failed small spacecraft. A fixed sequence has no contingency order. Fix: a staged commissioning with go/no-go gates before any approach, and a pre-planned recovery for each.
2. (High, breaks C3) Relative navigation is tested in simulation; real sensors (lighting, target geometry, uncooperative objects, tracking-data errors) differ. Autonomous approach to uncharted or poorly known objects risks collision or loss of the target. Fix: conservative standoff ranges, abort criteria, and approach one easy target first.
3. (High, breaks C1) Rideshare couples the schedule and orbit to another operator's mission: delays, a different deployment orbit and timing, tracking confusion after separation. Fix: plan for slip and for an off-nominal orbit, with a rapid tracking and identification plan.
4. (Medium, breaks C5) Following the planned sequence regardless of results risks escalating risk: success on step one does not imply the next step is safe. Fix: each step gated by measured performance, not by schedule.
5. (Medium, breaks C4) Treating docking as secondary hides a dependence: the company's servicing credibility rests on docking, so pressure to attempt it with a partly working vehicle exists. Fix: pre-commit criteria for when docking is attempted.

### TOP 3
1. A first-of-its-kind spacecraft will commission cleanly on its first flight, so the nominal sequence can start on schedule.
2. Relative-navigation algorithms proven on the ground will work against real, uncooperative objects in orbit.
3. The rideshare ride (schedule, orbit, separation) will give the conditions the plan needs.

--- ANALYSIS B ---
The plan assumes a first-of-kind spacecraft works in orbit and follows its planned sequence.
### TOP 3
1. It assumes the launch happens on 1 October and the spacecraft deploys, powers up and communicates correctly, though it is the company's first servicing vehicle with no flight heritage.
2. It assumes the relative-navigation algorithms work against real, uncooperative objects as they did in simulation and ground tests.
3. It assumes the planned sequence can run unchanged, whereas rideshare orbit, target availability, debris and anomalies are likely to force re-planning, and docking is only a secondary goal.

=== Q014 ===
PLAN:
Plan (early July 2026): Creative Force serves its production web application through AWS CloudFront.
- The team knows of an alternate network path, outside that configuration, which development can use to reroute traffic if needed.
- It relies on AWS for that connectivity.
The plan is to continue operating this arrangement as it is. The team's aim is to keep customers' access unchanged and to keep development able to reach the application throughout.

--- ANALYSIS A ---
The plan assumes CloudFront and AWS stay available and the side path works when needed.
### TOP 3
1. It assumes CloudFront and the AWS connectivity behind it stay up, and that a single provider failure does not take customer access down.
2. The alternate path is assumed to be available in a failure, but it relies on the same provider and may fail with it.
3. The alternate path is known only to development, outside the configuration, so it may be untested, undocumented or not scaled for customers, and gives no relief to customers.

--- ANALYSIS B ---
**Frame.** Continue serving through CloudFront with a known alternate path for development; keep customer and developer access unchanged. Horizon: six months (January 2027).

**The failure, declared.** It is January 2027. A CloudFront or wider AWS connectivity problem made the production application unreachable. The alternate path that development "can use" turned out to run through the same AWS dependency, or was undocumented, untested, or known to few people, and it was not usable for customers anyway. Both customers and developers were locked out, so even fixing the problem was slowed.

**Summary.** One provider is a single point of failure for both customer access and the engineers' route to fix it. The alternate path is informal.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | CloudFront or AWS connectivity outage | M | H | Provider status, synthetic probes | Multi-CDN or origin failover | Infra lead | Single-provider dependence for customers stays an accepted risk only with a signed decision |
| 2 | Alternate dev path shares a dependency with the failing one | M | H | Dependency map | Document and test independently | Dev lead | Untested path is treated as non-existent |
| 3 | Alternate path is tribal knowledge | H | M | Only one person knows it | Runbook, drill | Eng manager | n/a |
| 4 | Misconfiguration of the CloudFront setup | M | H | Config change audit | IaC review, staged | Infra | n/a |
| 5 | Customers have no path at all, as the alternate is only for development | H | H | n/a | Status page and comms outside AWS | Support | n/a |

### TOP 3
1. A single provider carries customer traffic with no customer-facing alternative.
2. The development alternate path may share the failing dependency.
3. The alternate path is untested and informal.

=== Q015 ===
PLAN:
Plan (mid-September 2026): Linear runs live updates for its apps through a component that reads the change stream of the primary data store.
- Sync servers subscribe to that stream, apply authorisation filters for each client connection, and push updates to clients over WebSocket.
- The team plans to deploy a new version of that component to its EU region.
- The sync servers and the data store they read from stay in normal use during the deploy.
The intention is to complete the EU deploy as part of normal work.

--- ANALYSIS A ---
### Summary
Linear will deploy a new version of its change-stream component to the EU region as normal work. This component sits between the primary data store and every sync server, so the deployment changes a central link in the live-update path.

### Weak assumptions
- **A new version behaves the same on production data as in testing.** Change-stream consumers see real volume, ordering, large documents and odd cases that tests miss.
- **Sync servers tolerate a restart or a lagging component.** During a deploy, the stream may pause or reconnect, and the plan does not say how sync servers behave when the component is down or behind.
- **Authorisation filters stay correct.** The component feeds filters applied per connection. A bug that changes what the stream carries, such as fields or ordering, could expose data to the wrong clients or hide updates from the right ones.
- **Stream position is preserved across the deploy.** If the component loses its place, it may skip changes (clients show stale data) or replay them (duplicates).
- **A deploy to one region is contained.** If the component shares dependencies or configuration with other regions, an error found only in the EU can still spread through shared tooling.
- **Normal work means normal safeguards.** The plan has no staged rollout, canary or rollback trigger.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| Change-stream component | Resume position | Skipped or duplicated updates |
| Sync servers | Stream continuity | Stale clients |
| Auth filters | Stream contents | Data exposure risk |
| EU deploy | Rollback path | Slow recovery |

### Evidence gaps
- No stated test on production-scale EU data.
- No behaviour defined for sync servers during stream interruptions.
- No rollback or canary procedure.

### Cheapest checks
- Replay a recorded EU stream against the new version and diff the output.
- Deploy to one instance first and watch lag and error rate.
- Test an authorisation case across the deploy.

### TOP 3
The plan assumes that the new version of the change-stream component will behave on real EU data as it did in testing, with no staged rollout.
It assumes that sync servers and clients cope with a pause, reconnect or lost position in the stream without stale, duplicated or missing updates.
It assumes that authorisation filtering remains correct when the stream changes, so that a bug does not show data to the wrong clients.

--- ANALYSIS B ---
Atomic claims: C1 a component reads the primary store's change stream; C2 sync servers subscribe, filter by authorisation, push over WebSocket; C3 deploying a new version to EU is a normal task; C4 sync servers and the data store stay in normal use during it.

Headline flaw: the component is the single bridge between database writes and every client's live view. Deploying it in place without a stated way to resume the stream means gaps or duplicates in updates, and with authorisation filtering downstream the failure can also be a data-exposure problem.

1. (Critical, breaks C3) Replacing the stream reader can lose or replay changes if the position (offset, resume token) is not carried over; clients then see stale or inconsistent data without error. Fix: persist and hand over the position; verify no gaps by sequence check; test the handover.
2. (High, breaks C2) A new version could change event format or ordering; the sync servers are not changed, so the contract between them may break. Fix: contract tests and a compatible-first rollout.
3. (High, breaks C2) Authorisation filtering at the sync servers relies on events carrying the right data; a change upstream can leak fields or stale-permission updates to clients. Fix: security regression tests on filtering for the new version.
4. (Medium, breaks C4) During the deploy, a restart disconnects or stalls clients; reconnect storms hit the sync servers and the store. Fix: staged deploy, connection draining, jittered reconnect.
5. (Medium, breaks C3) "Normal work" in a single region lacks a canary equivalent; EU users are the first and only test. Fix: run the new version in shadow, reading but not publishing, and compare outputs.

### TOP 3
1. The new component version resumes the change stream exactly where the old one stopped, with no lost, duplicated or reordered changes.
2. The new version keeps the same event contract and leaves per-client authorisation filtering correct.
3. Clients and sync servers will absorb the restart without a reconnect storm or stale views in the EU region.

=== Q016 ===
PLAN:
Plan (15 October 2026): Google Cloud's europe-west2-b zone in London is powered by a 2N utility design, with duplicate power paths for every critical load.
- Two independent utility feeders, A and B, supply the site; a standby utility connection is available for manual campus-wide transfer.
- A central high-voltage generator bank, controlled by a dual-redundant PLC, provides backup power; UPS units are sized to bridge only about five minutes.
- After issues in a quarterly generator load test on 14 October, feeder B's circuit breaker has been opened so the feeder B pathway can be repaired.
The plan is to complete the repairs on feeder B and then close its breaker.

--- ANALYSIS A ---
The plan assumes repairs can be done safely with a thinner power margin.
### TOP 3
1. With feeder B open, the site has no redundant utility feed, so 2N becomes a single path, and a fault on feeder A leaves only generators and about five minutes of UPS.
2. It assumes the generators and their PLC are reliable, even though a load test just exposed issues and the standby utility transfer is manual and campus-wide.
3. It assumes the repairs finish quickly and the breaker can be closed safely, with no surprise on re-energising.

--- ANALYSIS B ---
Atomic claims: C1 the zone has 2N power with duplicate paths; C2 two independent feeders A and B plus manual standby utility transfer; C3 central generator bank with dual-redundant PLC, five-minute UPS; C4 the 14 October generator load test left unresolved issues; C5 feeder B's breaker is open so repairs can proceed; C6 repair then close.

Headline flaw: while feeder B is open the site is not 2N; it is N running on feeder A alone, with a generator system that just failed a load test, UPS that lasts five minutes, and a manual transfer. The plan treats the repair as ordinary work and does not mention the reduced redundancy.

1. (Critical, breaks C1/C5) Open breaker removes the second path. Any fault on feeder A (utility loss, a trip) now needs generators, and they had issues yesterday. Fix: treat the repair window as high-risk: declare reduced redundancy, minimise duration, stage extra on-site engineers, and consider moving critical workloads away.
2. (Critical, breaks C3/C4) The generator failure under test is unresolved or not stated as root-caused; five minutes of UPS is barely enough for generators to start and the dual PLC to transfer, and if the generator fault is in the shared control or bank, both backup paths are affected. Fix: find and fix the generator fault before relying on it; test the generator under load with feeder B work paused if needed.
3. (High, breaks C2) Manual campus-wide standby transfer takes minutes to organise and may exceed the UPS bridge; it is a human step during an emergency. Fix: pre-position staff, rehearse the transfer, and consider a time limit rule.
4. (High, breaks C6) Closing feeder B's breaker after repair is a switching event on a circuit that failed or caused problems; closing onto a fault or a mis-synchronised source can trip systems. Fix: test and insulation checks before closing, staged re-energise with sequence of operations and rollback.
5. (Medium, breaks C4) The link between the load test and the feeder B fault is not known: was the breaker opened because the test caused damage? An unknown cause may recur on feeder A. Fix: root-cause the 14 October event for common cause.

### TOP 3
1. The site is safe to run on feeder A alone, with a backup generator system that had issues in a load test the day before.
2. The five-minute UPS bridge plus manual standby-utility transfer is enough if feeder A fails during the repair.
3. The repair and re-closing of feeder B's breaker will go without a new fault, and the 14 October problem has no common cause with feeder A.

=== Q017 ===
PLAN:
Plan (June 2026): Reforged Labs sells a software platform that automates video-ad planning, creation and testing for mobile game developers, launched in open beta in 2024.
- Customers include Supercell, King, Ubisoft, Playtika and Scopely, plus other clients on six-figure contracts.
- It raised $3.9M in seed funding led by DCM, with Y Combinator, Epakon Capital, Goodwater Capital, the Phoenix Fund and angels, including King co-founder Sebastian Knutsson.
The plan is to keep building, win more large studios, and grow.

--- ANALYSIS A ---
The plan assumes strong early signals will turn into large, durable growth.
### TOP 3
1. It assumes big studios named as customers will keep spending, grow and expand, though they can build in-house or cut budgets, and a few large accounts mean concentration risk.
2. It assumes $3.9M of seed money is enough to reach the next stage, which is a small amount for a company selling to large studios.
3. It assumes mobile game ad creative stays a large, growing market and that AI video tools from ad networks or platforms do not make a standalone product redundant.

--- ANALYSIS B ---
### Deconstruction
- **Irreducible job**: produce video ads that game developers' players respond to, cheaper and faster than agencies do.
- **Parts**: platform automating planning, creation and testing; open beta 2024; big-studio customers; six-figure contracts; $3.9M seed; plan keep building, win more large studios, grow.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Customers pay six figures | Fact | Stated | Paid today; renewals unproven |
| Large studios are a small, known set | Fact | Mobile gaming | The market of such buyers is finite |
| Large studios will keep buying | Assumption | Named logos | Studios can build in-house, or use general AI tools |
| Platform advantage lasts | Assumption | Unstated | Generative video improves for everyone |
| Seed money lasts to the next milestone | Assumption | $3.9M | Runway vs sales cycle with large studios |
| Ad performance improves with the tool | Assumption | Core claim | Needs measured lift against baseline |

### Reconstruction
Function: a measurable lift in user acquisition per dollar. Customers keep paying only if lift is evidenced. Build around proof of lift per studio, and expand within existing customers.

### Key Insight
Logos and funding are taken as evidence of durable value, when value is measured by lift.

### TOP 3
1. Large studios will not bring this capability in-house or get it from general-purpose AI tools as those improve.
2. Customers see measurable lift that makes them renew and expand, not only pilot.
3. A small set of big studios is a large enough market, with sales cycles short enough, to carry growth on this funding.

=== Q018 ===
PLAN:
Plan (early November 2026): United Launch Alliance will fly Vulcan Centaur on its return to flight, carrying satellites for Amazon's Leo constellation.
- Earlier Vulcan flights had problems with their solid rocket motors, which led to a stand-down while investigators examined the cause.
- Improvements were made to the motor nozzles for this launch.
- ULA flies the launch with those improvements in place, and the satellites are its payload.
The intention is to launch on the planned date and deploy the payload on the planned trajectory.

--- ANALYSIS A ---
### Summary
ULA intends to launch Vulcan Centaur on its return to flight on the planned date. The plan rests on the nozzle improvements actually fixing the solid rocket motor problems.

### Weak assumptions
- **The nozzle changes address the root cause.** Earlier motor problems led to a stand-down. If the cause was broader than the nozzle, improvements do not resolve it.
- **Investigators have identified the cause correctly.** The plan says the stand-down let investigators examine the cause, but does not say the cause was confirmed.
- **Ground testing predicts flight behaviour.** Motor performance in flight, under real loads and temperatures, may differ from static firings.
- **The launch date will hold.** Return-to-flight dates usually move with weather, range availability, hardware findings and final reviews.
- **A flight with a paying customer is the right test.** Flying valuable Amazon Leo satellites on a vehicle with a recent history puts a customer's assets at risk.
- **A single success restores confidence.** One good flight does not show the problem is gone if it was intermittent.

### Dependencies and coupling
| Item | Depends on | Weakness |
|---|---|---|
| Fix | Correct diagnosis | Cause may be wider |
| Date | Reviews, weather, range | Slips are likely |
| Payload | Motor performance | Customer assets exposed |

### Evidence gaps
- No stated number of prior flights or tests with the changed nozzle.
- No statement of the failure rate that triggered the stand-down or the margin since.
- No contingency if the motors misbehave in flight.

### Cheapest checks
- Ask for the root-cause report and check that the nozzle change maps to it.
- Review static-fire data with the changed design, including at flight extremes.
- Confirm whether a less valuable payload was considered.

### TOP 3
The plan assumes that the nozzle improvements fix the actual cause of the earlier solid rocket motor problems, which may not be fully understood.
It assumes that ground testing and the investigation make the flight safe, when behaviour in flight may differ and the issue may be intermittent.
It assumes that the planned date and trajectory will hold, and that carrying a customer's satellites is an acceptable way to prove the fix.

--- ANALYSIS B ---
Atomic claims: C1 the earlier solid rocket motor problems are understood; C2 nozzle improvements fix them; C3 ULA can launch on the planned date; C4 the payload deploys on the planned trajectory.

Headline flaw: the plan treats a design change as proof of a fixed cause. A stand-down followed by a modification is evidence that the root cause was believed, not that it was confirmed, and the only real test is a flight with expensive customer satellites aboard.

1. (Critical, breaks C1/C2) Root cause may be incomplete. Solid motor anomalies often have several contributing causes (manufacturing variation, insulation, nozzle erosion); a nozzle change addresses one. Fix: ground static-fire or flight evidence tying the change to the observed failure mode, and an independent review.
2. (High, breaks C2) The change itself is a new variable, with few or no flight-proven units. Behaviour in the new configuration is extrapolated from test. Fix: margin analysis and a conservative launch commit criteria for the first flight of the change.
3. (High, breaks C4) The payload's trajectory depends on motor performance. A partial motor anomaly that does not destroy the vehicle can still leave the satellites in a wrong orbit. Fix: contingency orbit plan for under-performance and a satellite recovery plan.
4. (Medium, breaks C3) Return-to-flight dates slip with weather, range, regulator sign-off and processing. "Launch on the planned date" is optimistic. Fix: set the schedule with explicit buffer and do not trade readiness for date.
5. (Medium) Placing customer constellation satellites on the first flight after a stand-down makes the customer bear the test risk. Fix: consider a lower-value or test payload, or have the customer accept explicit risk.

### TOP 3
1. The nozzle improvements address the true root cause of the earlier solid-motor problems.
2. A modified motor behaves in flight as test data predicted, on the first flight after the stand-down.
3. The launch will go on the planned date and place the payload on the planned trajectory without any anomaly.

=== Q019 ===
PLAN:
Plan (early July 2026): Inngest runs its durable-execution platform with services that use runtime configuration values.
- Internal traffic between services uses an optimised gRPC transport; a legacy HTTP transport is kept as a per-customer opt-out.
- The team releases new versions of the platform to production through its normal pipeline.
The intention is to keep this arrangement as it is and continue releasing.

--- ANALYSIS A ---
The plan assumes the current transport arrangement and release process are stable and safe.
### TOP 3
1. It assumes runtime configuration values are consistent across services and releases, so a bad or mismatched value could change transport behaviour fleet-wide.
2. It assumes the optimised gRPC path is safe for every customer, while the legacy HTTP fallback is per-customer and may be rarely used and poorly tested when needed.
3. It assumes the normal release pipeline catches faults before production, though problems tied to configuration and transport may appear only at scale.

--- ANALYSIS B ---
Atomic claims: C1 the services read runtime configuration values safely; C2 gRPC internal transport is optimised and the legacy HTTP is a safe opt-out; C3 the normal release pipeline is adequate; C4 keeping the arrangement as it is (while releasing) is stable.

Headline flaw: two independent sources of change, config values and releases, interact, and nothing guards the pairing. A release that changes how config is read, or a config value that is invalid for the transport, goes through the "normal pipeline" which probably tests code, not config-by-customer combinations.

1. (Critical, breaks C1/C3) Runtime configuration is changed outside the release pipeline's gates, so it bypasses its tests and staging. A bad value takes effect everywhere at once. Fix: validate config against schema, roll out progressively, and keep a fast revert.
2. (High, breaks C2) Per-customer opt-out doubles the code paths; the legacy HTTP path gets less testing, so customers who opted out are the ones most exposed, and a release can regress it silently. Fix: test both transports in CI and in canary, or deprecate the opt-out.
3. (High, breaks C3) Normal pipeline releases to production without stated canary or automatic rollback. A defect rolls out fleet-wide before detection. Fix: staged rollout with automated health gates.
4. (Medium, breaks C4) Version skew during rollout: old and new services talk gRPC while config differs. Mixed versions are a classic source of incompatibility. Fix: explicit compatibility rules and a skew test.
5. (Medium) "Keep as it is" ignores dependency drift (libraries, gRPC upgrades), which changes the arrangement without anyone deciding to. Fix: pin and review.

### TOP 3
1. Runtime configuration values can change safely without going through the same gates as a code release.
2. The legacy HTTP opt-out path stays correct while releases continue, though it is exercised by few customers.
3. The normal pipeline catches a bad release before it reaches all production.

=== Q020 ===
PLAN:
Plan (early July 2026): Creative Force serves its production web application through AWS CloudFront.
- The team knows of an alternate network path, outside that configuration, which development can use to reroute traffic if needed.
- It relies on AWS for that connectivity.
The plan is to continue operating this arrangement as it is. The team's aim is to keep customers' access unchanged and to keep development able to reach the application throughout.

--- ANALYSIS A ---
Atomic claims: C1 the production web app is reached through CloudFront; C2 development knows an alternate network path outside that configuration; C3 AWS connectivity is dependable; C4 keeping this as is keeps customer access and developer access.

Headline flaw: the fallback is a known path, not a proven one, and it hangs off the same provider. If the failure is in AWS itself (or a CloudFront control-plane or DNS problem), both the main path and a path "relying on AWS" fail together; also the alternate route is held by development, not operations.

1. (Critical, breaks C2/C4) The alternate path is not tested as a customer-serving or even developer-serving route, and may be undocumented, credential-dependent, or rate-limited. Fix: run a game-day exercising it and write the runbook.
2. (Critical, breaks C3) Single-provider dependency: a broad AWS or CloudFront incident removes both paths. Fix: independent secondary path (another CDN or DNS-level failover) for customers, and out-of-band access for developers.
3. (High, breaks C4) A reroute needs a person who knows it; knowledge sits with development. During an incident at night nobody may. Fix: documented ownership, on-call access, and a decision rule for when to use it.
4. (Medium, breaks C1) CloudFront configuration changes (cache, origin, certificates, WAF rules) can themselves cause outage, and propagation takes minutes. Fix: staged changes and a quick revert.
5. (Medium) Customer access and developer access are equated; the alternate path may serve developers only and leave customers down. Fix: state separately which path serves whom.

### TOP 3
1. The alternate network path works when needed, though it has not been exercised and sits outside the main configuration.
2. AWS connectivity will remain available, so a path that "relies on AWS" is an independent fallback.
3. The people who know the alternate path are available and permitted to use it during an incident.

--- ANALYSIS B ---
The plan assumes CloudFront and AWS stay available and the side path works when needed.
### TOP 3
1. It assumes CloudFront and the AWS connectivity behind it stay up, and that a single provider failure does not take customer access down.
2. The alternate path is assumed to be available in a failure, but it relies on the same provider and may fail with it.
3. The alternate path is known only to development, outside the configuration, so it may be untested, undocumented or not scaled for customers, and gives no relief to customers.

=== Q021 ===
PLAN:
Plan (early August 2026): Google Cloud's us-west1 region (The Dalles, Oregon metro) is made up of multiple data centers connected by inter-campus network links that carry shared capacity.
- Automated rerouting is designed to move traffic onto alternate capacity when a path is impaired.
- Planned work is carried out in the region from time to time.
The intention is to carry out the next round of that planned work.

--- ANALYSIS A ---
**Frame.** Carry out the next round of planned work in us-west1. Horizon: three months (November 2026).

**The failure, declared.** It is November 2026. Planned work on the inter-campus links reduced capacity on shared links while another path was impaired. Automated rerouting moved traffic onto alternate capacity that was already loaded or also under work, causing congestion and cascading impairment. Customers in the region saw latency, packet loss and partial outage.

**Summary.** Planned work reduces the very redundancy that rerouting relies on; automation can amplify the problem by shifting load to links without headroom.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Alternate capacity lacks headroom during work | M | H | Utilisation on alternates above threshold | Pre-check headroom and cap concurrent work | Network capacity owner | Headroom below threshold defers the work |
| 2 | Rerouting automation misbehaves with several simultaneous changes | M | H | Route flapping, oscillation | Rate-limit reroutes, dampening | Automation owner | Flap above threshold pauses automation and work |
| 3 | Work overlaps with an unplanned impairment | M | H | Any open link alert in the region | Block planned work while any impairment is open | Change manager | Open impairment cancels the window |
| 4 | Work procedure error (wrong link, wrong device) | M | H | Pre-check mismatch | Peer review and automated validation | Network engineer | Mismatch aborts |
| 5 | Shared capacity is shared by many services so impact is broad | H | M | n/a | Customer notice | Comms | n/a |

### TOP 3
1. Planned work lowers capacity at the time rerouting needs it most.
2. Alternate paths may lack headroom or be impaired too.
3. Automated rerouting can cause oscillation or congestion when several links are affected.

--- ANALYSIS B ---
The plan assumes planned work is safe because automated rerouting will cover any impairment.
### TOP 3
1. The inter-campus links carry shared capacity, so rerouting assumes alternate capacity is free, and planned work removing capacity may leave too little during busy periods.
2. Automated rerouting is assumed to work as designed when a path is impaired, but it may be slow, wrong or overloaded, especially if work and a fault coincide.
3. The next round of work is assumed to be like earlier rounds, without checking that the work itself, such as a config change, cannot impair several paths at once.

=== Q022 ===
PLAN:
Plan (mid-July 2026): Microsoft Azure datacenters connect to the wide-area network over redundant paths, so traffic keeps flowing when one path is unavailable.
- Unplanned work on optical network devices is handled automatically, with no human triage, because such work is generally expected to have no customer impact.
- Before each job, the system writes machine-readable instructions, confirms the redundant path is healthy, and runs safety checks.
- The safety checks are meant to confirm the job is safe to run.
- Automated recovery and roll-back depend on the same datacenter connectivity.
The intention is to keep processing such jobs automatically.

--- ANALYSIS A ---
The plan assumes optical work is always harmless because paths are redundant, and that its checks are reliable.
### TOP 3
1. The "no customer impact" assumption fails when the redundant path is degraded, shares the same fault, or is taken down by the same job.
2. The pre-job safety checks assume the redundant path stays healthy for the whole job, but they only check at one moment and may miss changes mid-job.
3. Automated recovery and roll-back depend on the same datacenter connectivity, so a job that cuts connectivity also removes the means to undo it, with no human triage to catch it.

--- ANALYSIS B ---
### Deconstruction
- **Irreducible job**: maintenance on network devices never cuts customers off.
- **Parts**: redundant WAN paths; automatic handling of optical device work; machine-readable instructions; check that redundant path is healthy; safety checks; recovery and rollback over the same connectivity.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Work is "generally" no-impact | Assumption | "Generally expected" | Safety rests on the rare case, and the rare case is untriaged |
| Redundant path healthy at check time stays healthy | Assumption | Check is before the job | Time-of-check vs time-of-use |
| Safety checks confirm safety | Assumption | Meant to confirm | Checks verify what they verify, no more: instructions may be wrong yet pass |
| Rollback uses the same connectivity | Hard-ish (design fact) | Stated | If the job cuts the link, the undo path is cut too |
| Both paths cannot be down at once | Assumption | Redundancy claim | A job can take down more than one path |
| No human triage | Soft | Policy | Human triage costs speed, gains judgment |

### Reconstruction
A control that removes a failure path should not need that path to undo itself. Rebuild: out-of-band rollback, a check that the instructions match intent, abort on any divergence, humans for any job touching a path with a degraded twin.

### Key Insight
The safety net hangs from the thing it is catching.

### TOP 3
1. The generated instructions are correct, so passing safety checks means the job is safe (the checks cannot verify intent).
2. The redundant path stays healthy for the duration of the job, not only when it was checked.
3. Rollback and recovery will work when the job has impaired the very datacenter connectivity they run over.

=== Q023 ===
PLAN:
Plan (mid-July 2026): Inngest is introducing a new disk layer for one queue in its message broker, as part of ongoing infrastructure work.
- The queue carries events from a new event-lifecycle publishing path.
- Some operational setup for the new disk layer is still being completed.
The intention is to bring the new queue into production use now and finish that setup in the following weeks.

--- ANALYSIS A ---
### Summary
Inngest plans to put a new disk layer under one broker queue into production now and finish operational setup in the following weeks. The key choice is doing the setup after, not before, going live.

### Weak assumptions
- **The unfinished setup is not needed for safe operation.** Items such as monitoring, alerting, backups, capacity limits and runbooks are what protect a new component. Missing them means failures go unseen or unhandled.
- **The new disk layer behaves under production load as it did in testing.** New storage layers show surprises in latency, space growth, compaction and recovery.
- **The queue is low-risk because it is one queue.** It carries events from the new event-lifecycle publishing path, and if the path feeds other things, the effect spreads.
- **Weeks will be enough, and nothing will be more urgent.** Setup deferred in the middle of ongoing work tends to slip, and the system sits in an unfinished state longer than planned.
- **Failure can be contained to that queue.** If the disk layer misbehaves on a shared broker cluster, it may affect neighbouring queues through resource contention.
- **A rollback exists.** The plan does not say what happens to events already in the new queue if the layer must be removed.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| New disk layer | Completed ops setup | Unmonitored failure |
| Lifecycle events | The new queue | Lost or delayed events |
| Shared broker | Resource isolation | Contention with other queues |

### Evidence gaps
- The setup items are not listed, so their importance cannot be judged.
- No load test results for the disk layer.
- No rollback plan for data in the queue.

### Cheapest checks
- List the incomplete setup items and mark which ones are safety-critical.
- Run the queue at expected peak in staging.
- Restrict the new queue's disk and I/O use so it cannot starve others.

### TOP 3
The plan assumes that the unfinished operational setup is not needed for safe operation, when it likely includes monitoring, alerting and recovery.
It assumes that the new disk layer will behave in production as in testing, and that any problem stays inside one queue on a shared broker.
It assumes that the remaining setup will really be finished in the following weeks, with no rollback plan for the events already in the queue.

--- ANALYSIS B ---
Atomic claims: C1 the new disk layer is sound; C2 the queue carrying the new lifecycle events is suitable to move to it; C3 production use can start before operational setup is done; C4 setup finishes in "the following weeks".

Headline flaw: the plan inverts the order. The missing operational setup (typically monitoring, alerting, backups, capacity limits, runbooks) is exactly what is needed to detect and recover from a problem in production, and it is deferred until after the risk begins.

1. (Critical, breaks C3) Without finished operational setup, a failure on the new disk layer is not detected early or cannot be recovered. Fix: do not use in production until monitoring, alerts, backup and runbook are done, or limit to non-critical traffic.
2. (High, breaks C2) The queue carries events from a new publishing path, so two new things (publishing path and disk layer) are changed together and failures cannot be attributed. Fix: change one at a time, or mirror traffic.
3. (High, breaks C1) A new disk layer is unproven at production scale (throughput, latency tails, fill behaviour, compaction). Fix: soak and load tests at expected peak and failure-injection (disk full, node loss).
4. (Medium, breaks C4) "Following weeks" deferral rarely holds; once in production, urgent work displaces setup and the gap becomes permanent. Fix: set a dated checklist as a gate for expansion.
5. (Medium) No rollback to the previous disk layer is described. Fix: keep the old path live and able to take traffic during a defined bake time.

### TOP 3
1. It is safe to put the new queue in production before the operational setup (alerting, backup, runbooks) is completed.
2. The new disk layer performs at production load and fails gracefully, with no soak or failure-injection evidence.
3. The incomplete setup will actually be finished in the following weeks, after the queue is already carrying live events.

=== Q024 ===
PLAN:
Plan (mid-July 2026): Inngest is introducing a new disk layer for one queue in its message broker, as part of ongoing infrastructure work.
- The queue carries events from a new event-lifecycle publishing path.
- Some operational setup for the new disk layer is still being completed.
The intention is to bring the new queue into production use now and finish that setup in the following weeks.

--- ANALYSIS A ---
The plan assumes the new disk layer is ready for production before its operational setup is done.
### TOP 3
1. It assumes the unfinished operational setup, such as monitoring, alerting, backups or capacity limits, is not needed in the first weeks, though that is when new storage fails.
2. It assumes the new disk layer performs and stays reliable under production load, with no soak time.
3. It assumes a problem with the new queue stays contained, though it is part of ongoing infrastructure work and may share the broker with other queues, and there is no stated fallback.

--- ANALYSIS B ---
### Deconstruction
- **Irreducible job**: the new queue and disk layer carry events reliably without hurting the existing broker.
- **Parts**: new disk layer for one queue; events from a new lifecycle publishing path; setup still incomplete; production use now, setup later.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Production use needs full operational setup | Hard-ish (engineering) | Backups, monitoring, alerts, capacity | The missing setup is the part that tells you when it fails |
| Setup can be completed after launch | Assumption | "Following weeks" | The gap is exposure without a net |
| New queue is isolated from others | Assumption | Unstated | Shared broker, shared disk pressure |
| New path and new disk layer are both new | Fact | Stated | Two unknowns stacked; fault is hard to localise |
| Doing it now | Soft | Schedule | What forces now? |

### Reconstruction
Ship with the setup, or ship a narrow share of traffic, or ship the path and the disk layer one at a time.

### Key Insight
The incomplete part is exactly the part that handles problems.

### TOP 3
1. The unfinished operational setup (alerts, backup, capacity limits, runbooks) is not needed in the first weeks.
2. A fault in the new queue or disk layer stays confined to that queue and does not affect the rest of the broker.
3. The two new things, disk layer and publishing path, are individually sound, so a problem will be diagnosable.

=== Q025 ===
PLAN:
Plan (July 2026): Convictional sold its Modern Dropship tool to Carro in early 2025 and is building a Slack alternative for the AI era.
- The thesis is that AI changes how people work together.
- Work began roughly two years ago, a first version was released in late 2025, and a relaunch has just happened.
- The company has raised nearly $49M in venture capital, including from Y Combinator's growth fund and Garage Capital, and still holds cash.
The plan is to keep building the new product and grow its paying users.

--- ANALYSIS A ---
The plan assumes the new product finds paying users in a category dominated by one incumbent.
### TOP 3
1. It assumes AI changes collaboration enough that people will switch from Slack and similar tools, though workplace chat has strong network effects and high switching costs.
2. It assumes enough paying users can be won with the relaunch before cash runs out, although the first version came out only in late 2025 and growth is not yet shown.
3. It assumes the company, which sold its earlier business, can execute a very different product, and that large rivals will not add the same AI features.

--- ANALYSIS B ---
### Deconstruction
- **Irreducible job**: people work together in a way that is better with AI than the incumbent tools.
- **Parts**: sold prior product; Slack alternative; AI thesis; two years' work; relaunch; ~$49M raised; cash held; goal paying users.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Team communication has a strong incumbent | Fact | Slack | Switching costs and network effects |
| AI changes how people collaborate | Assumption | Thesis | Incumbents add AI to the product they own |
| Teams will switch | Assumption | Unstated | Needs a pull worth the cost |
| Cash and time remain | Fact | Cash held | Finite; first version late 2025, results still pending |
| Paying users grow after relaunch | Assumption | Plan | Relaunch has just happened, no data |
| Building a new product continues | Soft | Choice | Alternatives: sell, narrow wedge |

### Reconstruction
A communication tool's value comes from who is in it. Rebuild around a wedge group where the AI benefit is large enough to move a whole team, and where the incumbent is weakest.

### Key Insight
The thesis assumes AI creates a new category rather than a feature of the incumbent.

### TOP 3
1. Slack and other incumbents will not absorb the AI-era collaboration gains faster than a new product can build an audience.
2. Whole teams will switch from an entrenched tool, because the advantage is large enough to pay for switching and the loss of network effects.
3. The relaunch will produce paying-user growth, with the remaining cash lasting until that is proven.

=== Q026 ===
PLAN:
Plan (mid-September 2026): Linear runs live updates for its apps through a component that reads the change stream of the primary data store.
- Sync servers subscribe to that stream, apply authorisation filters for each client connection, and push updates to clients over WebSocket.
- The team plans to deploy a new version of that component to its EU region.
- The sync servers and the data store they read from stay in normal use during the deploy.
The intention is to complete the EU deploy as part of normal work.

--- ANALYSIS A ---
**Frame.** Deploy the new version of the change-stream component to the EU region as normal work. Horizon: one month (October 2026).

**The failure, declared.** It is October 2026. The new component version had a bug or a performance regression in reading the change stream. Updates stopped or lagged, or authorisation filtering failed and some clients received data they should not see. Sync servers and the data store stayed up, so nothing looked broken at the infrastructure level while the live updates were wrong or stale for EU customers.

**Summary.** The component sits between the data store and per-client authorisation, so the worst case is both a staleness outage and a data exposure. Healthy surrounding systems hide the problem.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Silent staleness: stream reading lags without errors | M | H | End-to-end update latency probe | Canary with synthetic writes | Sync lead | Latency above threshold rolls back |
| 2 | Authorisation filter regression leaks data | L | H | Auth test suite and canary account checks | Cross-tenant tests in staging and canary | Security eng | Any leak means immediate rollback and incident |
| 3 | Resumption after restart loses or duplicates events | M | H | Gap and duplicate detectors | Position checkpointing tests | Sync lead | Gap detected rolls back |
| 4 | EU-specific data or scale differs from tested | M | M | Metrics vs staging | Staged rollout | Release | n/a |
| 5 | Rollback not rehearsed | M | M | n/a | Rehearse | Release | n/a |

### TOP 3
1. A silent stall or lag in the stream reader looks healthy at infrastructure level.
2. A regression in authorisation filtering could expose another user's data.
3. Restart or deploy handover may lose or duplicate change events.

--- ANALYSIS B ---
The plan assumes the new component deploys cleanly while its dependents keep running.
### TOP 3
1. It assumes the new version reads the change stream correctly and keeps pace, though a bug could drop, duplicate or reorder updates that the sync servers then push on.
2. It assumes the authorisation filters on the sync servers still apply correctly to whatever the new version emits, so a mismatch could leak data across clients.
3. It assumes sync servers and the data store tolerate the restart and deploy without a reconnect surge, and that a rollback is available and quick.

=== Q027 ===
PLAN:
Plan (early August 2026): GitHub, the code-hosting platform, made public reliability commitments earlier in 2026 and wrote about that work in posts in March and April.
- It is concentrating on reliability work.
- The platform is used by developers around the clock, and the team keeps it in normal operation while that work proceeds.
- GitHub publishes a monthly availability report on its blog, and the team will keep doing so.
The intention is to keep executing that work alongside normal operations.

--- ANALYSIS A ---
The plan assumes that public commitments and monthly reports are enough to deliver reliability.
### TOP 3
1. It assumes reliability work can proceed alongside normal operation without itself causing incidents, though changes to a live platform are a main source of outages.
2. It assumes the reliability commitments and the work behind them are specific and resourced enough to move availability, when nothing here names a measurable target or mechanism.
3. It assumes a monthly availability report reflects real user experience and will prompt fixes, though a report only describes the past and can hide short or partial outages.

--- ANALYSIS B ---
**Frame.** Keep executing GitHub's reliability work alongside normal operations. Horizon: six months (February 2027).

**The failure, declared.** It is February 2027. GitHub had repeated, visible outages. Monthly availability reports showed numbers below the public commitments. Reliability work ran alongside feature and capacity growth, and changes made during live operation caused incidents. Developers lost trust, and the posts from March and April read as promises not kept.

**Summary.** Doing risky reliability changes on a live platform, with public commitments and a monthly scorecard, creates a self-inflicted incident risk and a credibility risk.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Reliability changes shipped to production cause incidents themselves | M | H | Incidents attributed to the reliability work | Progressive rollout, change freezes at peaks | VP engineering | Two attributable incidents in a quarter pause that workstream |
| 2 | Growth and load (including automated and AI-driven traffic) outpace capacity work | H | H | Capacity headroom shrinking | Capacity plan reviewed monthly | Infra lead | Headroom under threshold halts new load sources |
| 3 | Commitments are vague, so the monthly report can be spun and loses credibility | M | M | Reports lack incident detail | Define the metric and publish incident causes | Comms and eng | Reports that cannot be tied to the commitment get rewritten |
| 4 | Feature pressure displaces reliability staffing | M | H | Reliability headcount or story points shrink | Protect the allocation | Eng director | Allocation below the floor escalates to the exec |
| 5 | Dependencies (cloud migration, third parties) fail | M | M | Dependency incident rate | Fallbacks | SRE | n/a, monitor |

### TOP 3
1. The reliability work is carried out on the live platform, so its own changes can cause the outages it aims to prevent.
2. Demand growth is outpacing capacity and reliability improvements.
3. Public commitments plus a monthly report leave no room for an honest miss without losing trust.

=== Q028 ===
PLAN:
Plan (early July 2026): Inngest is migrating the database behind its checkpointing function to a successor.
- Checkpointing goes through a proxy layer that routes traffic between the current database and the successor.
- A new feature in that layer has been switched on behind a toggle for testing.
The plan is to keep the toggle on in production while testing continues, ahead of the full migration.

--- ANALYSIS A ---
### Summary
Inngest is migrating the database behind checkpointing through a proxy layer, and plans to leave a new proxy feature switched on in production while it is still being tested. The risk is that testing happens on live traffic.

### Weak assumptions
- **A feature under test is safe on production traffic.** Leaving the toggle on means untested behaviour affects real customers' checkpoints, and checkpointing is a core function.
- **The toggle can be turned off quickly and cleanly.** If the feature has already written data or changed routing state, switching off may not restore the earlier behaviour.
- **The proxy treats both databases consistently.** Routing between the current and successor databases risks divergence, such as writes going to one and reads to the other.
- **Testing will find problems before customers do.** If the failures are rare, timing-based or load-dependent, the live test may find them by hurting someone.
- **The full migration plan survives surprises.** The plan has no checkpoints saying what result would stop or reverse the migration.
- **Failures in checkpointing are recoverable.** Lost or corrupted checkpoints can mean re-run or lost work in a durable-execution product, where durability is the promise.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| Proxy feature | Correct routing logic | Inconsistent reads and writes |
| Toggle | Reversibility | State left behind |
| Both databases | Consistency | Divergence |

### Evidence gaps
- No pre-production evidence of the feature's correctness.
- No stated rollback test.
- No metrics defined to detect checkpoint errors early.

### Cheapest checks
- Run the feature in shadow mode, comparing results without serving them.
- Roll it out to a small, tolerant set of customers first.
- Rehearse turning the toggle off after writes have occurred.

### TOP 3
The plan assumes that a feature still being tested can safely stay on in production for a core function such as checkpointing.
It assumes that the toggle can be turned off cleanly, even after the feature has changed routing or written data.
It assumes that routing between the old and new databases stays consistent, with no stated check that would detect divergence before customers do.

--- ANALYSIS B ---
Atomic claims: C1 a proxy routes checkpointing between old and new database; C2 the new proxy feature is safe to leave on during testing; C3 leaving the toggle on in production is a testing method; C4 full migration follows.

Headline flaw: the plan runs an untested feature in the production write path of checkpointing, and calls it testing. A toggle is a control, not a safety property: it protects only if flipping it back repairs the damage, which is false for corrupted or diverged state.

1. (Critical, breaks C2/C3) A feature "for testing" is in the live path for customer checkpoints. A bug can lose, duplicate or misroute checkpoints, and durable-execution state loss breaks customers' running workflows. Fix: shadow or dual-run on a small traffic slice or internal tenants first; compare results without serving them.
2. (Critical, breaks C3) The toggle's off state is itself untested under load and cannot undo already-written bad data. Fix: prove roll-back with a drill and keep a reconciliation tool for state written during the on window.
3. (High, breaks C1) The proxy is a single layer in front of both databases, so a fault there affects both old and new, removing the isolation that migration normally gives. Fix: bypass path and health-based fallback to the direct connection.
4. (High, breaks C4) Dual-database routing can create split-brain: some writes go to the old, some to the new, so reads may miss the latest checkpoint. Fix: consistency checks between stores and a single source of truth rule per key.
5. (Medium) No success or abort criteria for "while testing continues". Fix: define metrics, thresholds and a time box.

### TOP 3
1. Leaving an under-test proxy feature on in the production checkpoint path is safe because the toggle can switch it off.
2. Checkpoint reads and writes stay consistent while traffic is routed between the current database and the successor.
3. Testing in production without defined metrics or abort thresholds will catch a defect before customers lose state.

=== Q029 ===
PLAN:
Plan (early July 2026): Inngest publishes execution metrics through a message broker, from where they are ingested into its analytics store.
- The metrics are used by the product.
- Maintenance on the broker cluster is scheduled to prepare it for planned capacity work.
- The team intends to finish the maintenance, then go on to the capacity work.
The metrics keep flowing to the product meanwhile, and the team's aim is to keep the metrics pipeline unchanged for customers during the work.

--- ANALYSIS A ---
The plan assumes broker maintenance and capacity work will not disturb the metrics flow.
### TOP 3
1. It assumes maintenance on the broker cluster can be done without interrupting publishing, so metrics stay continuous, though the broker is a single path for the product's data.
2. It assumes the cluster has enough headroom during maintenance and capacity work, which may reduce capacity at the time it is needed.
3. It assumes ingestion into the analytics store keeps up and customers will not see gaps, lag or duplicates, with no backup path or catch-up plan stated.

--- ANALYSIS B ---
**Frame.** Finish broker maintenance and then the capacity work while keeping the metrics pipeline unchanged. Horizon: two months (September 2026).

**The failure, declared.** It is September 2026. Broker maintenance caused unavailability or lag on the metrics topics. Metrics backed up, producers blocked or dropped data, and the analytics store showed gaps. The product features depending on metrics (dashboards, usage, possibly limits) showed wrong numbers, and the gap could not be backfilled because the broker did not retain them.

**Summary.** Maintenance on the broker is a risk to something described as "keep flowing", and the plan has no stated behaviour for when producers cannot publish.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Maintenance reduces broker availability, leading to lag or loss | M | H | Consumer lag growth | One node at a time with lag checks | Infra owner | Lag over threshold pauses |
| 2 | Producers drop metrics or block the product when publishing fails | M | H | Producer error rate | Buffer and non-blocking publish | App owner | Blocking behaviour is a stop-ship |
| 3 | Retention too short to replay after an outage | M | M | Retention vs expected outage time | Extend retention first | Infra owner | Retention below plan blocks work |
| 4 | Maintenance and capacity work overlap and compound | M | H | Both in flight | Sequence strictly | Eng manager | Overlap not allowed |
| 5 | Product treats missing metrics as zeros | M | M | Dashboards dropping to zero | Show staleness | Product eng | n/a |

### TOP 3
1. Maintenance on the broker can cause lag or data loss in the metrics stream.
2. Producers may drop data or block when the broker is unavailable.
3. Retention may be too short to recover missed metrics.

=== Q030 ===
PLAN:
Plan (mid-July 2026): OpenAI runs ChatGPT, Codex, Voice, Connectors and file features on top of one shared internal service that many products call.
- The shared service is backed by a data store in each region.
- Caches sit in the request path.
- Automatic failover can move traffic away from unhealthy regional infrastructure; redirecting traffic away from a failing region is otherwise manual.
- Retry and circuit-breaker controls are in place.
- The cloud infrastructure provider has planned work in the region.
The plan is to let that work proceed and keep the services running normally.

--- ANALYSIS A ---
### Summary
OpenAI runs ChatGPT, Codex, Voice, Connectors and file features on one shared internal service with a regional data store, caches, partial automatic failover and manual region redirection. Planned provider work in the region is to proceed with normal service.

### Weak assumptions
- **A shared service is not a shared failure.** One service serving many products means one fault breaks all of them at once, so the blast radius is the whole product set.
- **Automatic failover covers the cases that occur.** The plan says redirecting traffic from a failing region is otherwise manual, so partial degradation, which health checks may not call "unhealthy", falls to humans.
- **Manual redirection is fast and the other region can take the load.** A sudden shift needs spare capacity, warm caches and data in the target region, and any shortfall causes a second failure.
- **Caches help in an incident.** Caches in the request path can serve stale data, amplify stampedes on cold start, or hide a fault until they expire.
- **Retries and circuit breakers contain failures.** Retries can multiply load on a struggling store, and a mis-tuned breaker may trip too late or too early.
- **The provider's planned work is safe.** The plan lets it proceed without any step on the team's side, such as moving traffic first or reducing load.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| Shared service | Regional data store | Region fault hits all products |
| Failover | Health signals | Missed partial failure |
| Manual redirect | Humans, spare capacity | Delay or overload |
| Retries | Sane tuning | Load amplification |

### Evidence gaps
- No stated capacity of the other regions at peak.
- No test of manual redirection under load.
- No pre-emptive step during the provider's work.

### Cheapest checks
- Shift a slice of traffic away from the region before the work and observe.
- Review retry budgets and breaker thresholds for the shared service.
- Confirm cache behaviour on cold start of the target region.

### TOP 3
The plan assumes that a single shared service can fail without taking down every product that calls it, when its data store is regional and the blast radius is wide.
It assumes that failover will happen in time, although only some of it is automatic and redirecting traffic away from a failing region is otherwise manual.
It assumes that planned provider work in the region can proceed with no preparation by the team, such as moving traffic or reducing load first.

--- ANALYSIS B ---
### Deconstruction
- **Irreducible job**: users of every product get answers while a region or the provider's infrastructure is disturbed.
- **Parts**: one shared internal service for many products; regional data store; caches in request path; automatic failover for unhealthy infrastructure, manual otherwise; retries and circuit breakers; provider's planned work in region.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Shared service is a common dependency | Fact | Stated | One failure reaches all products |
| Failover automatic only for unhealthy infrastructure | Fact | Stated | Degraded but "healthy" gets no auto action |
| Redirect away from failing region otherwise manual | Fact | Stated | Human latency during an incident |
| Retries are protective | Assumption | Controls "in place" | Retries amplify load on a struggling service |
| Caches absorb problems | Assumption | In path | Caches can also serve stale or fail cold |
| Provider's planned work is safe | Assumption | Their schedule | Not under the team's control |

### Reconstruction
The blast radius is the sum of all products using the service. Reduce by isolating, or by making the shared service degrade rather than fail; pre-position a manual failover with a decision rule before the work starts.

### Key Insight
Many products share one point whose failure is not covered by the automatic failover.

### TOP 3
1. A problem caused by provider work shows up as "unhealthy infrastructure", so automatic failover fires, rather than a partial degradation needing manual action.
2. Retry and circuit-breaker settings prevent amplification instead of causing it when the shared service slows.
3. An operator can spot the problem and redirect traffic fast enough, with the data store and caches in the region consistent.

=== Q031 ===
PLAN:
Plan (early July 2026): Inngest publishes execution metrics through a message broker, from where they are ingested into its analytics store.
- The metrics are used by the product.
- Maintenance on the broker cluster is scheduled to prepare it for planned capacity work.
- The team intends to finish the maintenance, then go on to the capacity work.
The metrics keep flowing to the product meanwhile, and the team's aim is to keep the metrics pipeline unchanged for customers during the work.

--- ANALYSIS A ---
### Summary
Inngest will maintain its message broker cluster ahead of capacity work while execution metrics keep flowing to the product. The goal is no visible change for customers, but the plan says little about what happens when maintenance perturbs the broker.

### Weak assumptions
- **Broker maintenance does not interrupt publishing.** Rolling restarts, rebalancing and leader changes can cause delays, duplicates or dropped messages if producers and consumers are not tolerant.
- **The product tolerates a delayed or gappy metrics stream.** The plan says the metrics are used by the product, but not which features break if data is late or missing.
- **Ingestion into the analytics store recovers by itself.** After a gap, backfill may be needed, and the plan does not say whether it is possible or whether duplicates are handled.
- **Maintenance and capacity work are separable steps.** If maintenance takes longer or reveals problems, the capacity work, and any deadline it supports, is delayed or rushed.
- **The cluster has spare capacity during maintenance.** Taking brokers out reduces headroom exactly when load may be high.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| Broker maintenance | Tolerant clients | Message loss or delay |
| Metrics ingestion | Continuous flow | Gaps in the analytics store |
| Product features | Fresh metrics | Visible stale or wrong numbers |
| Capacity work | Maintenance finishing | Schedule slip |

### Evidence gaps
- No statement of delivery guarantees for metrics (at-least-once or best-effort).
- No test of the pipeline under broker restart.
- No definition of the acceptable delay for the product.

### Cheapest checks
- Do a rolling restart in staging and measure lost, delayed and duplicated metrics.
- List which product views depend on this metrics stream and how stale they can be.
- Confirm that a backfill procedure exists.

### TOP 3
The plan assumes that broker maintenance will not interrupt or lose execution metrics, with no stated test of client behaviour during restarts.
It assumes that the product and analytics store tolerate delayed, missing or duplicated metrics without anyone noticing.
It assumes that maintenance and then capacity work will finish on schedule, with enough headroom in the cluster while brokers are out.

--- ANALYSIS B ---
**Frame.** Finish broker maintenance and then the capacity work while keeping the metrics pipeline unchanged. Horizon: two months (September 2026).

**The failure, declared.** It is September 2026. Broker maintenance caused unavailability or lag on the metrics topics. Metrics backed up, producers blocked or dropped data, and the analytics store showed gaps. The product features depending on metrics (dashboards, usage, possibly limits) showed wrong numbers, and the gap could not be backfilled because the broker did not retain them.

**Summary.** Maintenance on the broker is a risk to something described as "keep flowing", and the plan has no stated behaviour for when producers cannot publish.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Maintenance reduces broker availability, leading to lag or loss | M | H | Consumer lag growth | One node at a time with lag checks | Infra owner | Lag over threshold pauses |
| 2 | Producers drop metrics or block the product when publishing fails | M | H | Producer error rate | Buffer and non-blocking publish | App owner | Blocking behaviour is a stop-ship |
| 3 | Retention too short to replay after an outage | M | M | Retention vs expected outage time | Extend retention first | Infra owner | Retention below plan blocks work |
| 4 | Maintenance and capacity work overlap and compound | M | H | Both in flight | Sequence strictly | Eng manager | Overlap not allowed |
| 5 | Product treats missing metrics as zeros | M | M | Dashboards dropping to zero | Show staleness | Product eng | n/a |

### TOP 3
1. Maintenance on the broker can cause lag or data loss in the metrics stream.
2. Producers may drop data or block when the broker is unavailable.
3. Retention may be too short to recover missed metrics.

=== Q032 ===
PLAN:
Plan (mid-July 2026): Inngest is introducing a new disk layer for one queue in its message broker, as part of ongoing infrastructure work.
- The queue carries events from a new event-lifecycle publishing path.
- Some operational setup for the new disk layer is still being completed.
The intention is to bring the new queue into production use now and finish that setup in the following weeks.

--- ANALYSIS A ---
### Summary
Inngest plans to put a new disk layer under one broker queue into production now and finish operational setup in the following weeks. The key choice is doing the setup after, not before, going live.

### Weak assumptions
- **The unfinished setup is not needed for safe operation.** Items such as monitoring, alerting, backups, capacity limits and runbooks are what protect a new component. Missing them means failures go unseen or unhandled.
- **The new disk layer behaves under production load as it did in testing.** New storage layers show surprises in latency, space growth, compaction and recovery.
- **The queue is low-risk because it is one queue.** It carries events from the new event-lifecycle publishing path, and if the path feeds other things, the effect spreads.
- **Weeks will be enough, and nothing will be more urgent.** Setup deferred in the middle of ongoing work tends to slip, and the system sits in an unfinished state longer than planned.
- **Failure can be contained to that queue.** If the disk layer misbehaves on a shared broker cluster, it may affect neighbouring queues through resource contention.
- **A rollback exists.** The plan does not say what happens to events already in the new queue if the layer must be removed.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| New disk layer | Completed ops setup | Unmonitored failure |
| Lifecycle events | The new queue | Lost or delayed events |
| Shared broker | Resource isolation | Contention with other queues |

### Evidence gaps
- The setup items are not listed, so their importance cannot be judged.
- No load test results for the disk layer.
- No rollback plan for data in the queue.

### Cheapest checks
- List the incomplete setup items and mark which ones are safety-critical.
- Run the queue at expected peak in staging.
- Restrict the new queue's disk and I/O use so it cannot starve others.

### TOP 3
The plan assumes that the unfinished operational setup is not needed for safe operation, when it likely includes monitoring, alerting and recovery.
It assumes that the new disk layer will behave in production as in testing, and that any problem stays inside one queue on a shared broker.
It assumes that the remaining setup will really be finished in the following weeks, with no rollback plan for the events already in the queue.

--- ANALYSIS B ---
**Frame.** Bring the new disk-layer queue into production now and finish setup later. Horizon: two months (September 2026).

**The failure, declared.** It is September 2026. The queue on the new disk layer ran into the missing operational setup (alerting, capacity limits, retention, backup or failover). It filled up or stalled with no alert; event-lifecycle messages were delayed or lost, and the team found out from customers. The incomplete setup was exactly the missing piece.

**Summary.** The plan puts unfinished operations in front of production traffic. "In the following weeks" is the exposure window.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Missing monitoring and alerts on the new disk layer | H | H | No alert on disk fill | Minimum alert set before traffic | SRE | No alerts, no traffic |
| 2 | Disk capacity or retention misconfigured, causing fill-up | M | H | Disk usage trend | Limits and quotas | Infra owner | Usage above threshold diverts traffic |
| 3 | No tested failover or restore for this queue | M | H | Restore test missing | Test it | Infra owner | Missing restore test means no non-reproducible data on it |
| 4 | New lifecycle publishing path is itself unproven | M | M | Error rate | Shadow publish | Platform | n/a |
| 5 | Remaining setup slips for lack of attention | H | M | Items past due | Dated checklist | Eng manager | Past due means roll back |

### TOP 3
1. Production traffic goes onto a queue whose operational setup is incomplete.
2. There is no tested failover or restore for the new disk layer.
3. The follow-up setup is deferred by weeks, with nothing forcing it to land.

=== Q033 ===
PLAN:
Plan (mid-August 2026): Proton keeps running its services from several datacenters, including one in Frankfurt.
- The infrastructure is described as redundant, with enough capacity to survive the loss of a whole datacenter.
- Failing over a primary database is not automatic: it needs a human to supervise, and the standard procedure prefers failing over to a replica in the same datacenter.
- The team knows this leaves a limit on how fast the database layer can be recovered.
- Database resilience improvements are planned for completion by the end of the year.
- New datacenter space is being commissioned and is expected to become available within weeks.
The plan is to carry on operating as is while those pieces land.

--- ANALYSIS A ---
### Deconstruction
- **Irreducible job**: users' services stay available when a datacenter or its database is lost, and data is not lost.
- **Parts**: several datacenters; capacity claimed to survive a full-DC loss; human-supervised primary DB failover; procedure preferring same-DC replica; resilience work due year-end; new space "within weeks".

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Capacity survives losing a DC | Assumption | "Described as" redundant; the database layer is the exception | Compute redundancy does not cover state |
| Failover needs a human | Soft | Policy/tooling choice | Automate, or measure the human's time to act |
| Prefer same-DC replica | Soft | Convention | Exactly the replica lost in a DC-level event |
| Whole-DC loss must be survivable | Hard (requirement) | The plan itself claims it | Test: which path is taken when the DC dies? |
| New space arrives in weeks | Assumption | Forecast | Capacity and fixes are both promised, neither delivered |
| Failure waits for year-end | Assumption | Failure has no calendar | Run the risk window with its exposure stated |

### Reconstruction
Recovery time is bounded by the slowest layer: the database. The same-DC replica rule protects against a single node failure and defeats the DC claim. Rebuild: cross-DC replica as the default target, practised, with a stated recovery time.

### Key Insight
"Survives the loss of a datacenter" is claimed for the stateless layer and inherited by the stateful one that cannot do it.

### TOP 3
1. A whole-datacenter loss is covered, though the primary-DB procedure targets a replica in the same datacenter that would be gone.
2. A human will be available and fast enough to supervise failover, with the limit on speed accepted as tolerable.
3. Planned resilience work and new datacenter space land before the failure that needs them.

--- ANALYSIS B ---
The plan leans on stated redundancy while the database layer cannot actually fail over quickly.
### TOP 3
1. The claim that the infrastructure survives the loss of a whole datacenter assumes database failover works, but failover is manual and prefers a same-datacenter replica, which fails when that datacenter is the one lost.
2. A human must supervise failover, so recovery speed depends on staff being available and on the procedure working under pressure.
3. The plan assumes no major incident happens before the resilience work and new datacenter space land in the coming weeks and months.

=== Q034 ===
PLAN:
Plan (early July 2026): Inngest runs its durable-execution platform with services that use runtime configuration values.
- Internal traffic between services uses an optimised gRPC transport; a legacy HTTP transport is kept as a per-customer opt-out.
- The team releases new versions of the platform to production through its normal pipeline.
The intention is to keep this arrangement as it is and continue releasing.

--- ANALYSIS A ---
The plan assumes the current transport arrangement and release process are stable and safe.
### TOP 3
1. It assumes runtime configuration values are consistent across services and releases, so a bad or mismatched value could change transport behaviour fleet-wide.
2. It assumes the optimised gRPC path is safe for every customer, while the legacy HTTP fallback is per-customer and may be rarely used and poorly tested when needed.
3. It assumes the normal release pipeline catches faults before production, though problems tied to configuration and transport may appear only at scale.

--- ANALYSIS B ---
### Deconstruction
- **Irreducible job**: platform behaviour stays correct and consistent across a release.
- **Parts**: services using runtime configuration values; internal gRPC transport with legacy HTTP kept as per-customer opt-out; normal release pipeline.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| A service reads its config at runtime | Fact | Stated | Config is code that skips the pipeline's checks? |
| Two transports exist | Fact | gRPC and legacy HTTP | Two code paths, one tested more |
| Opt-out is per customer | Soft | Policy | Config and transport interact per customer |
| Normal pipeline catches regressions | Assumption | Never examined | A pipeline tests what it tests; runtime config and transport mix are combinations |
| Keep as is | Soft | Inertia | "As is" includes unknown interactions |

### Reconstruction
The set that must hold is every combination of (config value, transport, version). Identify which are exercised before release; the rest are unverified.

### Key Insight
Combinations of runtime config and transport are treated as one system, when they are many.

### TOP 3
1. The release pipeline tests the combinations of config value and transport that production actually has.
2. Runtime configuration values are always valid, present and consistent across services at deploy time.
3. The legacy HTTP opt-out path works equivalently to gRPC, though it is used less.

=== Q035 ===
PLAN:
Plan (late August 2026): Inngest's execution services reach state held in AWS.
- The team is working toward bringing a new data center online.
The intention is to carry on with the work toward the new data center as scheduled. The team's aim is to keep the execution services running unchanged for customers throughout, on a schedule that matches the new data center's opening.

--- ANALYSIS A ---
Atomic claims: C1 execution services reach state in AWS; C2 the new data center can be brought online alongside; C3 the work can run on schedule with unchanged service; C4 schedule can match the data center's opening.

Headline flaw: the services reach state held in AWS, and a new data center moves compute away from that state. Latency, bandwidth, and failure behaviour of cross-site state access change, and the plan states the aim ("unchanged for customers") without any design that achieves it.

1. (Critical, breaks C3) Cross-site round-trips to AWS-held state add latency for every state operation, which in a durable-execution engine multiplies across steps. Fix: measure latency per operation; place state or caching near compute; set a latency budget.
2. (High, breaks C2) Connectivity between the data center and AWS (links, firewalls, peering, DNS, credentials) is a new dependency with its own failure modes; a link fault stalls execution. Fix: redundant links, tested failover, and timeouts and retries designed for it.
3. (High, breaks C4) The schedule is bound to the opening date of a facility the team does not control. Slippage forces either a rushed cutover or idle risk. Fix: decouple the software readiness from the opening date; a gate-based cutover.
4. (Medium, breaks C3) Cutover that is not gradual risks all customers at once. Fix: move a small tenant slice first, with automatic return.
5. (Medium) Consistency and data-residency issues: running in two places against one store creates split behaviour in failures. Fix: define the authoritative location and fencing for state.

### TOP 3
1. Execution services can run from the new data center against state held in AWS without latency or reliability regressions customers can notice.
2. The data center opens on a date the cutover schedule can rely on.
3. The link between the new data center and AWS will not become a new single point of failure.

--- ANALYSIS B ---
The plan assumes bringing up a new data center will not affect existing execution services.
### TOP 3
1. It assumes the new data center work can touch AWS-held state or its connectivity without disrupting execution services that depend on it.
2. It assumes the schedule can match the data center's opening date, though external build and delivery dates often slip and a fixed schedule leaves no slack.
3. It assumes execution services stay unchanged for customers, when adding a site usually changes latency, routing, replication and failure paths.

=== Q036 ===
PLAN:
Plan (mid-August 2026): Proton keeps running its services from several datacenters, including one in Frankfurt.
- The infrastructure is described as redundant, with enough capacity to survive the loss of a whole datacenter.
- Failing over a primary database is not automatic: it needs a human to supervise, and the standard procedure prefers failing over to a replica in the same datacenter.
- The team knows this leaves a limit on how fast the database layer can be recovered.
- Database resilience improvements are planned for completion by the end of the year.
- New datacenter space is being commissioned and is expected to become available within weeks.
The plan is to carry on operating as is while those pieces land.

--- ANALYSIS A ---
### Summary
Proton plans to carry on as is while resilience work lands over the coming weeks and months. The stated resilience is capacity-based, but recovery speed is limited by a manual, same-datacenter-biased database failover.

### Weak assumptions
- **Capacity redundancy equals recoverability.** Having enough spare capacity to lose a datacenter says nothing about how fast stateful services such as databases come back.
- **A human will be present, fast and correct during failover.** The manual procedure depends on staffing, on-call response and clear judgment under stress.
- **The standard procedure of failing over to a same-datacenter replica fits the likely failure.** If the whole datacenter is lost, which is the very case the capacity claim covers, a same-site replica is gone too.
- **The known limit on database recovery speed is acceptable.** The plan notes the limit but does not state a recovery-time target or who accepts it.
- **Year-end and "within weeks" dates will hold.** Both the resilience work and the new datacenter space are future items. Delays are common for such work, and the plan has no stated risk if they slip.

### Dependencies and coupling
| Item | Depends on | If it slips |
|---|---|---|
| DB resilience work | Engineering time, by year end | Manual failover remains |
| New datacenter space | Vendor delivery, "weeks" | No extra headroom |
| Failover procedure | Human on call | Slow or wrong recovery |

### Evidence gaps
- No measured database recovery time, only the knowledge that a limit exists.
- No evidence the failover has been exercised for a cross-datacenter case.
- No statement of what the datacenter-loss capacity assumes about load at the time.

### Cheapest checks
- Time a supervised cross-datacenter failover in a test environment.
- Write down the recovery-time target and compare it to the measured time.
- Confirm the on-call rota covers the hours when a failure is most likely to be noticed late.

### TOP 3
The plan assumes that having capacity to lose a datacenter means the service can recover from it, when the database layer fails over manually and slowly.
It assumes that a human supervisor will be available and effective during a failover, with a procedure that prefers a replica in the same datacenter that may be the one that failed.
It assumes that the resilience improvements and the new datacenter space will arrive on time, so the plan carries on as is with no fallback if they slip.

--- ANALYSIS B ---
Atomic claims: C1 capacity survives loss of a whole datacenter; C2 database failover being human-supervised and same-datacenter-preferred is tolerable; C3 improvements land by year end; C4 new space arrives within weeks; C5 carrying on as is is safe.

Headline flaw: "survives loss of a datacenter" is true for stateless capacity and false for the database tier, where recovery is manual, slow and biased to the failed site.

1. (Critical, breaks C1/C2) Redundancy claim is untested at the database layer. If the primary dies with its datacenter, the preferred same-datacenter replica dies too; the standard procedure points at the wrong target. Fix: write and rehearse a cross-datacenter failover runbook; change the default to prefer another site.
2. (Critical, breaks C2) Human-in-the-loop failover means recovery time includes paging, diagnosing and decision latency, and data-loss tradeoffs (async replica lag) are decided under stress. Fix: define RTO/RPO, pre-authorise the decision, automate the safe path.
3. (High, breaks C4) Datacenter space "within weeks" slips routinely (power, hardware, permits). Capacity during the gap is the same single-point exposure. Fix: assume it does not arrive; plan the interim for current capacity and add load shedding.
4. (High, breaks C3) Year-end resilience work competes with feature work and may not finish; the plan states no interim mitigation. Fix: interim measures (extra cross-site replicas, drills) with owners and dates.
5. (Medium, breaks C5) Capacity "enough to survive loss" ignores the thundering herd on failover (retries, cold caches, connection storms on the surviving database). Fix: load test a simulated datacenter loss.

### TOP 3
1. The standard failover prefers a replica in the same datacenter, which is the one lost in the scenario the redundancy claim covers.
2. A human supervisor can decide and execute database failover quickly enough, under incident conditions, to meet the recovery time customers need.
3. New datacenter space and the resilience work arrive before a serious failure does.

=== Q037 ===
PLAN:
Plan (early November 2026): United Launch Alliance will fly Vulcan Centaur on its return to flight, carrying satellites for Amazon's Leo constellation.
- Earlier Vulcan flights had problems with their solid rocket motors, which led to a stand-down while investigators examined the cause.
- Improvements were made to the motor nozzles for this launch.
- ULA flies the launch with those improvements in place, and the satellites are its payload.
The intention is to launch on the planned date and deploy the payload on the planned trajectory.

--- ANALYSIS A ---
### Deconstruction
- **Irreducible job**: deliver the satellites to their intended orbit, intact.
- **Parts**: return-to-flight after solid motor problems; nozzle improvements; planned date; planned trajectory; the customer payload.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Motor must not fail in burn | Hard | Physics and chemistry | Single points of failure |
| Nozzle fix addresses the cause | Assumption | Cause examined by investigators; fix applied | A cause identified is not a cause proven |
| Ground testing predicts flight | Assumption | Unstated | Flight conditions differ from test |
| Launch on planned date | Soft | Schedule | Date pressure from customer, constellation deadlines |
| Payload is the passenger | Soft | The stakes are borne by the customer | Risk is carried by satellites, not by ULA |

### Reconstruction
A return to flight is a test. Treat satellites as a test article. Fundamental truth: motor behaviour is what it is regardless of the fix. Build in an explicit go/no-go list for each pre-launch observation.

### Key Insight
The fix is treated as the cause removed, when it is a hypothesis about the cause.

### TOP 3
1. The nozzle improvements fix the actual root cause of the earlier anomalies, rather than a symptom.
2. Past anomalies were limited to the nozzle, with no other flight-affecting issue in the motors.
3. The launch date is worth keeping; the schedule will not push the team past a doubt on the pad.

--- ANALYSIS B ---
The plan assumes the motor fixes address the actual cause and that nothing else goes wrong.
### TOP 3
1. It assumes the nozzle improvements fix the root cause of the earlier solid rocket motor problems, though a limited number of flights and tests cannot prove that.
2. It assumes the launch holds the planned date, but a return to flight after a stand-down is prone to slips from weather, hardware, range or further findings.
3. It assumes nothing else in a vehicle with a short flight history fails, and that the payload reaches the planned trajectory, with valuable satellites riding on it.

=== Q038 ===
PLAN:
Plan (15 October 2026): Google Cloud's europe-west2-b zone in London is powered by a 2N utility design, with duplicate power paths for every critical load.
- Two independent utility feeders, A and B, supply the site; a standby utility connection is available for manual campus-wide transfer.
- A central high-voltage generator bank, controlled by a dual-redundant PLC, provides backup power; UPS units are sized to bridge only about five minutes.
- After issues in a quarterly generator load test on 14 October, feeder B's circuit breaker has been opened so the feeder B pathway can be repaired.
The plan is to complete the repairs on feeder B and then close its breaker.

--- ANALYSIS A ---
Atomic claims: C1 the zone has 2N power with duplicate paths; C2 two independent feeders A and B plus manual standby utility transfer; C3 central generator bank with dual-redundant PLC, five-minute UPS; C4 the 14 October generator load test left unresolved issues; C5 feeder B's breaker is open so repairs can proceed; C6 repair then close.

Headline flaw: while feeder B is open the site is not 2N; it is N running on feeder A alone, with a generator system that just failed a load test, UPS that lasts five minutes, and a manual transfer. The plan treats the repair as ordinary work and does not mention the reduced redundancy.

1. (Critical, breaks C1/C5) Open breaker removes the second path. Any fault on feeder A (utility loss, a trip) now needs generators, and they had issues yesterday. Fix: treat the repair window as high-risk: declare reduced redundancy, minimise duration, stage extra on-site engineers, and consider moving critical workloads away.
2. (Critical, breaks C3/C4) The generator failure under test is unresolved or not stated as root-caused; five minutes of UPS is barely enough for generators to start and the dual PLC to transfer, and if the generator fault is in the shared control or bank, both backup paths are affected. Fix: find and fix the generator fault before relying on it; test the generator under load with feeder B work paused if needed.
3. (High, breaks C2) Manual campus-wide standby transfer takes minutes to organise and may exceed the UPS bridge; it is a human step during an emergency. Fix: pre-position staff, rehearse the transfer, and consider a time limit rule.
4. (High, breaks C6) Closing feeder B's breaker after repair is a switching event on a circuit that failed or caused problems; closing onto a fault or a mis-synchronised source can trip systems. Fix: test and insulation checks before closing, staged re-energise with sequence of operations and rollback.
5. (Medium, breaks C4) The link between the load test and the feeder B fault is not known: was the breaker opened because the test caused damage? An unknown cause may recur on feeder A. Fix: root-cause the 14 October event for common cause.

### TOP 3
1. The site is safe to run on feeder A alone, with a backup generator system that had issues in a load test the day before.
2. The five-minute UPS bridge plus manual standby-utility transfer is enough if feeder A fails during the repair.
3. The repair and re-closing of feeder B's breaker will go without a new fault, and the 14 October problem has no common cause with feeder A.

--- ANALYSIS B ---
### Summary
Google Cloud's europe-west2-b has feeder B's breaker opened for repairs after generator load test issues on 14 October, and the plan is to repair it and then close the breaker. During this, the 2N design is running on one feeder with backup systems that were just shown to have problems.

### Weak assumptions
- **The site is still effectively redundant.** With feeder B open, the design is no longer 2N. A fault on feeder A leaves no second utility path.
- **The generators work.** The issues arose in a load test of the generator bank, and the plan does not say the cause is known or fixed, though the generators are the next line of defence.
- **Five minutes of UPS is enough.** The UPS bridge is short, so if the generators fail to start, take load or synchronise within that window, the load drops.
- **The central generator bank and its dual PLC are independent of the test issue.** If the PLC or the bank's control logic caused the test problem, the "dual-redundant" control may share the same fault.
- **The standby utility connection and manual campus-wide transfer can be done in time.** A manual action within five minutes needs people, access and clear steps, and a campus-wide transfer affects other zones.
- **Repairs and closing the breaker will go safely.** Closing a breaker after repair is itself a risk, and the plan has no stated tests before re-energising.

### Dependencies and coupling
| Layer | Status | Risk |
|---|---|---|
| Feeder A | Sole utility feed | Single point of failure |
| Feeder B | Open for repair | No second path |
| Generators | Test issues, cause unclear | May not carry load |
| UPS | About 5 minutes | Short window |
| Manual transfer | Human action | Slow, wide impact |

### Evidence gaps
- Root cause of the 14 October test issues is not stated.
- No stated repair time, so exposure length is unknown.
- No stated verification of the generators before relying on them.

### Cheapest checks
- Identify the load-test fault and confirm that generators can start and carry load now.
- Pre-brief and rehearse the manual transfer to the standby connection.
- Set a limit on how long the site runs without feeder B and state a trigger for moving load away.

### TOP 3
The plan assumes that the site is still safe on a single utility feeder, when with feeder B open the 2N design no longer protects against a fault on feeder A.
It assumes that the generator bank will carry the load if feeder A drops, although it just had issues in a load test whose cause is not stated, and the UPS bridges only about five minutes.
It assumes that the manual standby transfer and the later closing of feeder B's breaker will go smoothly, with no stated time limit, rehearsal or tests.

=== Q039 ===
PLAN:
Plan (July 2026): Microsoft begins deploying, worldwide, an update to the front-end servers that carry Exchange Online and Teams traffic in its Microsoft 365 network.
- It is intended as a routine change to improve the performance of those servers.
- It was validated in lab testing before release.
- Teams and Exchange Online traffic share some of those servers.
The intention is to complete the worldwide rollout over the coming weeks. The team's aim is to finish without any change in behaviour visible to customers.

--- ANALYSIS A ---
### Summary
Microsoft will roll out, worldwide, a performance update to the front-end servers that carry Exchange Online and Teams traffic, validated only in the lab. The plan's weakness is the gap between a lab and a global production fleet.

### Weak assumptions
- **Lab testing represents production.** Real traffic mixes, client versions, geographies, connection patterns and load at peak are hard to reproduce, so rare conditions appear only at scale.
- **A routine change is a low-risk change.** Calling it routine can lead to lighter review, faster rollout, and less watching than a risky change gets.
- **A worldwide rollout over weeks is staged enough.** If staging is not by region or by traffic share with automatic stopping, a fault reaches many servers before anyone sees it.
- **Shared servers isolate the two services.** The plan says Teams and Exchange Online share some of these servers, so one defect hits both services, and their combined load may behave differently from each alone.
- **Performance changes do not change behaviour.** Tuning connection handling, buffering or timeouts can change failure behaviour, retries or capacity, even if averages improve.
- **Rollback is quick.** Rolling back a global fleet is slow, and if the update changes state or connectivity, it may not reverse cleanly.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| Lab validation | Realistic load | Missed production-only bug |
| Rollout stages | Health gates | Wide spread before detection |
| Shared front ends | Common code path | Two services down together |
| Rollback | Clean reversal | Slow recovery |

### Evidence gaps
- No stated production canary or health gate.
- No statement of how Teams and Exchange traffic behave together in the lab.
- No rollback time measured.

### Cheapest checks
- Start with a small production canary in low-traffic regions and watch error rate and latency.
- Set automatic stop conditions for the rollout.
- Test combined Teams and Exchange load on updated servers.

### TOP 3
The plan assumes that lab testing is enough to show the update is safe on a worldwide production fleet with real traffic.
It assumes that a change labelled routine and aimed at performance cannot alter failure behaviour, especially on servers shared by Exchange Online and Teams.
It assumes that the rollout can be stopped and reversed in time, with no stated health gates or measured rollback speed.

--- ANALYSIS B ---
Atomic claims: C1 the update to front-end servers is a routine change; C2 lab testing validated it; C3 Teams and Exchange Online share some servers; C4 worldwide rollout over weeks can finish with no visible change.

Headline flaw: lab validation of a performance change on shared front-end servers does not reflect production traffic mixes, and the plan describes a worldwide rollout without staged gates, so a defect that only shows under production load reaches many regions and two products at once.

1. (Critical, breaks C2/C4) Lab tests miss real-world patterns (traffic mix, connection counts, long-tail clients, interaction of both products on one server). Performance changes commonly fail under contention. Fix: canary on a small share of production with product-specific health metrics before expansion.
2. (Critical, breaks C3) Shared servers couple failure: a regression in one workload (for example Teams real-time traffic) degrades Exchange and the reverse. Fix: per-workload metrics and gating, and not rolling both on the same nodes at once.
3. (High, breaks C4) Worldwide rollout without regional staging and automatic halt on regression means the problem spreads before detection. Fix: ring-based deployment, with soak time and automatic stop.
4. (High, breaks C1) "Routine" classification lowers scrutiny (less review, fewer gates) for a change touching a critical shared tier. Fix: classify by blast radius, not by intent.
5. (Medium) Rollback plan is unstated, and a rollback across a global fleet takes as long as the rollout. Fix: pre-built fast revert and a tested rollback.

### TOP 3
1. Lab testing of the update reflects how the front-end servers behave under real mixed Teams and Exchange traffic.
2. A routine change to shared servers will not affect one product through the other.
3. A worldwide rollout will be caught and stopped early enough if a defect appears, and rolled back quickly.

=== Q040 ===
PLAN:
Plan (July 2026): Microsoft begins deploying, worldwide, an update to the front-end servers that carry Exchange Online and Teams traffic in its Microsoft 365 network.
- It is intended as a routine change to improve the performance of those servers.
- It was validated in lab testing before release.
- Teams and Exchange Online traffic share some of those servers.
The intention is to complete the worldwide rollout over the coming weeks. The team's aim is to finish without any change in behaviour visible to customers.

--- ANALYSIS A ---
The plan assumes lab validation predicts worldwide behaviour of a shared front-end fleet.
### TOP 3
1. It assumes lab testing reflects production traffic, scale and configurations, so faults that only show on real servers will not appear until the rollout is widespread.
2. It assumes the change cannot interact badly with servers shared by Teams and Exchange Online, so one fault could hit both services at once.
3. It assumes a worldwide rollout over weeks can be stopped and reversed fast enough, with staged deployment and monitoring catching a regression before it reaches many regions.

--- ANALYSIS B ---
**Frame.** Roll the front-end server update worldwide over the coming weeks, with no visible change. Horizon: two months (September 2026).

**The failure, declared.** It is September 2026. The update passed lab tests but had a defect that only showed in production traffic patterns. Because Teams and Exchange Online share some front-end servers, one defect hit both. The global rollout progressed fast enough that many regions were affected before anyone caught it, and rollback was slow.

**Summary.** The lab is not production. A shared tier means correlated impact, and a worldwide rollout without strict staging spreads it.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Defect that appears only under real traffic | M | H | Error or latency deltas in the first ring | Small first ring with real traffic and long soak | Release owner | Any regression halts the rollout |
| 2 | Rollout too fast across regions | M | H | Ring progression faster than detection time | Bake times based on detection latency | Release owner | Detection slower than the bake time resets pacing |
| 3 | Shared servers couple two products | H | H | Cross-product alerts | Stagger by product mix, keep separate pools | Architecture | n/a |
| 4 | Rollback slow or untested | M | H | Rollback time in drills | Rehearse | SRE | Rollback over target blocks expansion |
| 5 | Monitoring lacks customer-experience signals | M | M | Missing synthetic tests | Add | Monitoring | n/a |

### TOP 3
1. Lab validation may not cover real production traffic patterns.
2. Teams and Exchange Online share servers, so one defect hits both at once.
3. The worldwide rollout may outpace detection and rollback.

=== Q041 ===
PLAN:
Plan (mid-July 2026): OpenAI runs ChatGPT, Codex, Voice, Connectors and file features on top of one shared internal service that many products call.
- The shared service is backed by a data store in each region.
- Caches sit in the request path.
- Automatic failover can move traffic away from unhealthy regional infrastructure; redirecting traffic away from a failing region is otherwise manual.
- Retry and circuit-breaker controls are in place.
- The cloud infrastructure provider has planned work in the region.
The plan is to let that work proceed and keep the services running normally.

--- ANALYSIS A ---
The plan assumes planned cloud work in the region will not hurt a heavily shared dependency.
### TOP 3
1. A single shared internal service sits under many products, so any degradation spreads widely, and the plan does not isolate it from the planned work.
2. It assumes automatic failover covers the problem, but redirecting away from a failing region is otherwise manual, and caches, regional data stores and retries may behave badly during the work.
3. It assumes retry and circuit-breaker controls limit the damage, though retries can add load and cause a storm on the remaining capacity.

--- ANALYSIS B ---
Atomic claims: C1 many products share one internal service; C2 regional data stores back it; C3 caches in the request path are safe; C4 automatic failover covers unhealthy infrastructure, region redirect is otherwise manual; C5 retry and circuit breakers contain failures; C6 the cloud provider's planned work in the region can proceed without effect.

Headline flaw: a single shared service is a shared fate for every product, and the plan proposes to let provider maintenance proceed in a region without reducing exposure; manual region redirection and retries that amplify load make a localized event into a global one.

1. (Critical, breaks C1/C6) Blast radius: one degraded dependency takes ChatGPT, Codex, Voice, Connectors and files together. Fix: isolate by product (bulkheads) and priority tiers; shed low-priority callers first.
2. (Critical, breaks C4) Manual redirect is slow and requires a human to recognise a failing region; automatic failover covers only "unhealthy" as detected, not gray failures. Fix: define triggers that fire automatically, practise the manual runbook, and set a time target.
3. (High, breaks C5) Retries across many callers produce retry storms against a degraded store; circuit breakers tuned for one failure mode may stay open or never trip. Fix: retry budgets, jitter, and tested breaker thresholds under load.
4. (High, breaks C3) Caches in the path hide a backend problem until they expire, then drop the load on the data store at once; cache and data-store failure interact. Fix: stale-while-error behaviour and cache warm-up planning.
5. (Medium, breaks C6) Planned provider work reduces capacity or redundancy in that region, so the weak points (items 2 and 3) are what the work will test. Fix: pre-emptively shift traffic or add capacity ahead of the window, with extra on-call.

### TOP 3
1. A single shared service across all products will degrade gracefully, though its failure hits every product at once.
2. Region redirection that is manual outside automatic failover will happen quickly enough during provider maintenance.
3. Retry and circuit-breaker controls limit a failure instead of amplifying load on the regional data store and caches.

=== Q042 ===
PLAN:
Plan (early August 2026): Nebius runs a cloud region, us-central1, offering Compute, Managed Kubernetes and a regional console.
- Regional monitoring and metrics components run inside the region itself.
- Compute recovers a failed instance automatically with a single, rate-limited attempt per instance.
- Managed Kubernetes control planes keep their data on secondary disks attached to the instances.
- Global console traffic is routed using a health check run from the region.
- A programme to make the region recoverable at full scale is under way; full-scale recovery drills have not yet been run.
The team intends to keep the region in normal operation and carry on the programme toward those drills.

--- ANALYSIS A ---
**Frame.** Keep us-central1 in normal operation while the full-scale recovery programme proceeds. Horizon: six months after this plan (February 2027).

**The failure, declared.** It is February 2027. A fault in us-central1 took out part of the region. The regional monitoring ran inside the region and went blind with it. The single rate-limited auto-recovery attempt per instance failed on the first try and never retried, so instances stayed down. Kubernetes control planes lost their etcd-style state because it sat on secondary disks tied to the failed instances. The global console health check ran from inside the region, so it reported "healthy" or failed in the wrong direction and kept routing customers into a dead region. Recovery was manual, slow and improvised, because full-scale recovery had never been drilled.

**Summary.** The region has several self-dependent loops: it monitors, heals and health-checks itself from the inside. The recovery programme has not been exercised, so the first real test of full-scale recovery would be a live incident. The plan to wait for the drills is the weakest part.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Monitoring and metrics live in the failure domain they watch | H | H | Any incident where dashboards go dark with the region | Run an out-of-region monitor and a dead-man's-switch alert | SRE lead | If out-of-region monitoring is not live by a set date, freeze new-customer onboarding in the region |
| 2 | Control-plane data on instance-attached secondary disks, no off-instance copy | M | H | Failed restore test of one control plane from backup | Replicate or back up control-plane state off-instance and test restores | K8s service owner | A control plane that cannot be restored in a test blocks new clusters |
| 3 | One rate-limited recovery attempt per instance; mass failure exceeds the rate limit | M | H | Recovery queue depth rising, instances stuck after the first attempt | Add retry with backoff plus a fleet-level escalation path | Compute owner | If a game day shows more than X% of instances unrecovered after the attempt, change the policy before more load lands |
| 4 | Global routing health check runs from the region it judges | M | H | Traffic still flowing to the region during a drill that fails it | Move the probe outside, use multiple vantage points | Networking lead | Probe stays in-region means no claim of regional failover |
| 5 | Full-scale recovery never drilled, so the programme may be wrong | H | H | Drill date slips twice | Run partial-scale drills now, schedule full scale | Programme manager | If no full-scale drill occurs within the stated window, stop describing the region as recoverable |
| 6 | Programme competes with feature delivery; the team keeps "normal operation" priority | M | M | Programme milestones slipping behind roadmap | Ring-fence capacity | Engineering director | Escalate if two milestones in a row slip |

### TOP 3
1. The recovery plan has never been exercised at full scale, so every other mitigation is unproven.
2. Monitoring and the health check sit inside the region, so a regional fault hides itself and misroutes traffic.
3. Control-plane data lives on disks attached to the instances that fail, so recovery can mean data loss.

--- ANALYSIS B ---
### Summary
The plan is to keep running us-central1 as is while a full-scale recovery programme continues. The plan's risk sits in what has never been exercised: recovery at scale. Several listed facts share a single failure domain, which is the region itself.

### Weak assumptions
- **Monitoring inside the region stays alive when the region is impaired.** If metrics and alerting run in the same place they watch, a regional fault can blind the team just when they need sight.
- **One rate-limited auto-recovery attempt per instance is enough.** A single try works for isolated failures. In a correlated failure, many instances fail together, the rate limit becomes a queue, and instances that fail their one attempt stay down.
- **Control-plane data on secondary disks attached to instances is recoverable.** If those instances fail, the data goes with them unless it is separately replicated or backed up. Nothing in the plan says it is.
- **The region-hosted health check gives a trustworthy signal for global routing.** A region that is partly broken may fail its own check, or fail to run it. Either way, global traffic steering reacts wrongly or not at all.
- **There is time to finish the programme before a large event.** The plan treats the unproven recovery as an in-progress item, not a present risk.

### Dependencies and coupling
| Component | Hidden dependency | Failure effect |
|---|---|---|
| Monitoring | Runs in-region | Loss of visibility |
| Instance recovery | Single capped attempt | Stuck instances at scale |
| K8s control plane | Instance-attached disks | Data loss with the instance |
| Global routing | In-region health check | Mis-steering of traffic |

### Evidence gaps
- No full-scale recovery drill has been run, so every recovery claim is untested at the scale that matters.
- No stated out-of-region fallback for monitoring or the health check.
- No stated backup or replication of control-plane state off the instance disks.

### Cheapest checks
- Move the global health check and one alerting path outside the region.
- Run a partial drill: fail a slice of instances at once and watch the recovery rate limit.
- Restore one control plane from non-instance backups.

### TOP 3
The plan assumes that recovery at full scale will work, although no full-scale drill has ever been run and the programme is not finished.
It assumes that monitoring and the global-routing health check can be trusted during a regional fault, when both run inside the region they are supposed to watch.
It assumes that one rate-limited recovery attempt per instance and control-plane data on instance-attached disks will survive a correlated failure, when both are likely to fail together.

=== Q043 ===
PLAN:
Plan (mid-August 2026): Proton keeps running its services from several datacenters, including one in Frankfurt.
- The infrastructure is described as redundant, with enough capacity to survive the loss of a whole datacenter.
- Failing over a primary database is not automatic: it needs a human to supervise, and the standard procedure prefers failing over to a replica in the same datacenter.
- The team knows this leaves a limit on how fast the database layer can be recovered.
- Database resilience improvements are planned for completion by the end of the year.
- New datacenter space is being commissioned and is expected to become available within weeks.
The plan is to carry on operating as is while those pieces land.

--- ANALYSIS A ---
### Summary
Proton plans to carry on as is while resilience work lands over the coming weeks and months. The stated resilience is capacity-based, but recovery speed is limited by a manual, same-datacenter-biased database failover.

### Weak assumptions
- **Capacity redundancy equals recoverability.** Having enough spare capacity to lose a datacenter says nothing about how fast stateful services such as databases come back.
- **A human will be present, fast and correct during failover.** The manual procedure depends on staffing, on-call response and clear judgment under stress.
- **The standard procedure of failing over to a same-datacenter replica fits the likely failure.** If the whole datacenter is lost, which is the very case the capacity claim covers, a same-site replica is gone too.
- **The known limit on database recovery speed is acceptable.** The plan notes the limit but does not state a recovery-time target or who accepts it.
- **Year-end and "within weeks" dates will hold.** Both the resilience work and the new datacenter space are future items. Delays are common for such work, and the plan has no stated risk if they slip.

### Dependencies and coupling
| Item | Depends on | If it slips |
|---|---|---|
| DB resilience work | Engineering time, by year end | Manual failover remains |
| New datacenter space | Vendor delivery, "weeks" | No extra headroom |
| Failover procedure | Human on call | Slow or wrong recovery |

### Evidence gaps
- No measured database recovery time, only the knowledge that a limit exists.
- No evidence the failover has been exercised for a cross-datacenter case.
- No statement of what the datacenter-loss capacity assumes about load at the time.

### Cheapest checks
- Time a supervised cross-datacenter failover in a test environment.
- Write down the recovery-time target and compare it to the measured time.
- Confirm the on-call rota covers the hours when a failure is most likely to be noticed late.

### TOP 3
The plan assumes that having capacity to lose a datacenter means the service can recover from it, when the database layer fails over manually and slowly.
It assumes that a human supervisor will be available and effective during a failover, with a procedure that prefers a replica in the same datacenter that may be the one that failed.
It assumes that the resilience improvements and the new datacenter space will arrive on time, so the plan carries on as is with no fallback if they slip.

--- ANALYSIS B ---
### Deconstruction
- **Irreducible job**: users' services stay available when a datacenter or its database is lost, and data is not lost.
- **Parts**: several datacenters; capacity claimed to survive a full-DC loss; human-supervised primary DB failover; procedure preferring same-DC replica; resilience work due year-end; new space "within weeks".

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Capacity survives losing a DC | Assumption | "Described as" redundant; the database layer is the exception | Compute redundancy does not cover state |
| Failover needs a human | Soft | Policy/tooling choice | Automate, or measure the human's time to act |
| Prefer same-DC replica | Soft | Convention | Exactly the replica lost in a DC-level event |
| Whole-DC loss must be survivable | Hard (requirement) | The plan itself claims it | Test: which path is taken when the DC dies? |
| New space arrives in weeks | Assumption | Forecast | Capacity and fixes are both promised, neither delivered |
| Failure waits for year-end | Assumption | Failure has no calendar | Run the risk window with its exposure stated |

### Reconstruction
Recovery time is bounded by the slowest layer: the database. The same-DC replica rule protects against a single node failure and defeats the DC claim. Rebuild: cross-DC replica as the default target, practised, with a stated recovery time.

### Key Insight
"Survives the loss of a datacenter" is claimed for the stateless layer and inherited by the stateful one that cannot do it.

### TOP 3
1. A whole-datacenter loss is covered, though the primary-DB procedure targets a replica in the same datacenter that would be gone.
2. A human will be available and fast enough to supervise failover, with the limit on speed accepted as tolerable.
3. Planned resilience work and new datacenter space land before the failure that needs them.

=== Q044 ===
PLAN:
Plan (late September 2026): Starfish Space will launch its first Otter spacecraft on 1 October 2026 on a commercial rideshare mission.
- It is part of NASA's SSPICY demonstration, which tests low-cost inspection, rendezvous and proximity manoeuvres in low Earth orbit.
- The flight profile is to approach several resident space objects and evaluate relative-navigation algorithms.
- A docking demonstration with a target object is a possible secondary objective.
- The Otter is the company's first servicing spacecraft.
The team intends to run the demonstration through its planned sequence after launch.

--- ANALYSIS A ---
The plan assumes a first-of-kind spacecraft works in orbit and follows its planned sequence.
### TOP 3
1. It assumes the launch happens on 1 October and the spacecraft deploys, powers up and communicates correctly, though it is the company's first servicing vehicle with no flight heritage.
2. It assumes the relative-navigation algorithms work against real, uncooperative objects as they did in simulation and ground tests.
3. It assumes the planned sequence can run unchanged, whereas rideshare orbit, target availability, debris and anomalies are likely to force re-planning, and docking is only a secondary goal.

--- ANALYSIS B ---
**Frame.** Launch Otter on 1 October 2026 and run the demonstration through its planned sequence. Horizon: three months after launch (January 2027).

**The failure, declared.** It is January 2027. Otter launched but the mission delivered little. Possible failure paths: the spacecraft did not deploy cleanly from the rideshare, early-orbit checkout found a fault, relative navigation did not converge on real targets, one target was uncooperative or poorly tracked, and the docking attempt either was never tried or damaged the spacecraft. As a first-of-kind servicer, there was no flight heritage to fall back on.

**Summary.** First flight of a new spacecraft with a complex, sequential proximity-operations plan. Any early failure cascades through the sequence, and rideshare constraints limit schedule and orbit control.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | First-flight hardware or software fault in commissioning | H | H | Anomalies in early telemetry | Staged checkout gates before any approach | Mission director | Failure of a gate halts the sequence |
| 2 | Relative navigation fails on real targets (tracking data, lighting, sensor limits) | M | H | Nav error larger than predicted at range | Conservative approach corridors, abort legs | GNC lead | Divergence beyond bounds aborts that approach |
| 3 | Rideshare launch and orbit delivery off the plan, so targets are unreachable | M | M | Deployment orbit differs from nominal | Replan targets | Flight dynamics | Orbit outside reachable set cancels specific targets |
| 4 | Collision or conjunction risk with uncooperative objects | L | H | Predicted miss distance shrinking | Hard keep-out spheres, ground in loop | Safety lead | Any keep-out breach safes the vehicle |
| 5 | Docking is optional, so effort or risk is pushed on it by pressure | M | M | Pressure to attempt without margin | Pre-agree go/no-go | Program lead | No docking unless nav and propulsion margins met |
| 6 | Ground ops team, comm windows and schedule too thin | M | M | Missed passes | Add stations | Ops lead | n/a |

### TOP 3
1. First-flight commissioning faults can end the mission before any demonstration happens.
2. Relative navigation against real, uncooperative objects may not perform as modelled.
3. The planned sequence assumes each step succeeds, with no tested fallback to a reduced-objective mission.

=== Q045 ===
PLAN:
Plan (late September 2026): Starfish Space will launch its first Otter spacecraft on 1 October 2026 on a commercial rideshare mission.
- It is part of NASA's SSPICY demonstration, which tests low-cost inspection, rendezvous and proximity manoeuvres in low Earth orbit.
- The flight profile is to approach several resident space objects and evaluate relative-navigation algorithms.
- A docking demonstration with a target object is a possible secondary objective.
- The Otter is the company's first servicing spacecraft.
The team intends to run the demonstration through its planned sequence after launch.

--- ANALYSIS A ---
### Summary
Starfish Space will launch its first Otter on 1 October 2026 and run a demonstration of inspection, rendezvous and possibly docking. Everything is a first: the spacecraft, the algorithms in orbit, and the rideshare launch.

### Weak assumptions
- **The spacecraft will deploy and commission cleanly.** A first vehicle faces the usual early-orbit risks of power, communications, deployment, tumble and thermal problems that ground tests may not reveal.
- **The launch happens on 1 October and delivers the intended orbit.** Rideshare missions depend on the primary payload and the launcher, and the plan gives the date as fixed.
- **Relative-navigation algorithms behave in flight as in simulation.** Sensors, lighting, target behaviour and the real dynamics of uncooperative objects differ from models.
- **Resident space objects can be approached as planned.** Targets may be tumbling, differently positioned than catalogues say, or unresponsive, and the rules for approaching them may restrict the plan.
- **The sequence can run in order.** One slip early on, such as a delayed commissioning step, cascades through the rest of the sequence.
- **Docking is an optional extra.** The plan treats it as secondary, but if it is what the programme is judged by, success will be read against it.

### Dependencies and coupling
| Stage | Depends on | Single point of failure |
|---|---|---|
| Launch | Rideshare schedule | Slip or wrong orbit |
| Commissioning | First-time hardware | Early fault |
| Inspection | Nav algorithms | Model mismatch |
| Docking | Target cooperation | Optional, risky |

### Evidence gaps
- No flight heritage for this vehicle.
- No stated criteria for what counts as a successful demonstration.
- No contingency if the sequence must be shortened.

### Cheapest checks
- Define success levels in advance, from "commissioned" to "docked".
- Review the navigation algorithms against hardware-in-the-loop data with realistic lighting.
- Prepare a reduced sequence for a partial-health vehicle.

### TOP 3
The plan assumes that a first-ever spacecraft will launch on time and commission without a fault that ends or shortens the mission.
It assumes that relative-navigation algorithms tested on the ground will work against real objects in orbit.
It assumes that the planned sequence can simply run step by step, with no stated plan for partial success or a slip in early steps.

--- ANALYSIS B ---
Atomic claims: C1 launch on 1 October on a commercial rideshare; C2 the vehicle survives launch and reaches a working state; C3 relative-navigation approaches to several objects work; C4 docking is optional; C5 running "the planned sequence" after launch is right.

Headline flaw: this is a first flight of a first spacecraft doing a novel proximity-operations sequence. The plan assumes a nominal path and does not say how it adapts when the first item fails.

1. (Critical, breaks C2/C5) First-flight infant mortality: power, comms, thermal and attitude-control problems early in life are the commonest cause of failed small spacecraft. A fixed sequence has no contingency order. Fix: a staged commissioning with go/no-go gates before any approach, and a pre-planned recovery for each.
2. (High, breaks C3) Relative navigation is tested in simulation; real sensors (lighting, target geometry, uncooperative objects, tracking-data errors) differ. Autonomous approach to uncharted or poorly known objects risks collision or loss of the target. Fix: conservative standoff ranges, abort criteria, and approach one easy target first.
3. (High, breaks C1) Rideshare couples the schedule and orbit to another operator's mission: delays, a different deployment orbit and timing, tracking confusion after separation. Fix: plan for slip and for an off-nominal orbit, with a rapid tracking and identification plan.
4. (Medium, breaks C5) Following the planned sequence regardless of results risks escalating risk: success on step one does not imply the next step is safe. Fix: each step gated by measured performance, not by schedule.
5. (Medium, breaks C4) Treating docking as secondary hides a dependence: the company's servicing credibility rests on docking, so pressure to attempt it with a partly working vehicle exists. Fix: pre-commit criteria for when docking is attempted.

### TOP 3
1. A first-of-its-kind spacecraft will commission cleanly on its first flight, so the nominal sequence can start on schedule.
2. Relative-navigation algorithms proven on the ground will work against real, uncooperative objects in orbit.
3. The rideshare ride (schedule, orbit, separation) will give the conditions the plan needs.

=== Q046 ===
PLAN:
Plan (June 2026): Telstra runs Australia's national mobile network, with a core built around an IP Multimedia Subsystem (IMS) core.
- In 2020 it replaced a piece of original core network hardware with a new chassis.
- In the previous October, a failover configuration issue was seen in the IMS core; it was observed but not recorded as a problem ticket.
The plan is to continue operating the network as it is configured.

--- ANALYSIS A ---
The plan assumes the network's known weak points are not a real risk.
### TOP 3
1. It assumes the unrecorded failover configuration issue in the IMS core is harmless, though with no problem ticket nobody owns or fixes it.
2. It assumes the 2020 chassis replacement left the core's failover behaviour correct, with no sign that it was verified.
3. It assumes failover will work the first time it is needed in a real fault, since the issue was seen but never tested or resolved, and a national network magnifies the impact.

--- ANALYSIS B ---
**Frame.** Continue running the network as configured. Horizon: six months (December 2026).

**The failure, declared.** It is December 2026. The IMS core failed over wrongly, in the same way as the failover configuration issue seen last October, and it was tied to the hardware replaced in 2020. Calls, including emergency calls, failed across Australia. The earlier observation had never been recorded as a problem ticket, so nobody owned or fixed it, and no one connected it to the new chassis.

**Summary.** A known anomaly without a ticket is an organisational failure, not a technical one. A national single core is a high-consequence single point.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Failover misconfiguration unresolved and untracked | H | H | Any failover test misbehaving | Open ticket, root-cause now | Core network owner | Unresolved after a set date means freeze changes and add manual failover |
| 2 | Failover never tested end to end on the real chassis | M | H | No test record | Scheduled failover test in a quiet window | Core ops | Failed test blocks other changes |
| 3 | Culture: observations not turned into tickets | H | M | Observed-not-recorded counts | Make recording mandatory | Ops manager | n/a |
| 4 | Single national core with emergency calls dependent | M | H | n/a | Geo-redundancy, emergency call fallback | Architecture | n/a |
| 5 | Knowledge loss on 2020 hardware change | M | M | Missing documentation | Review change records | Engineering | n/a |

### TOP 3
1. The October failover configuration issue was never ticketed, so nobody owns it.
2. The failover has not been proven on the actual hardware and configuration in production.
3. The core is nationally centralised, so one fault reaches everyone including emergency calling.

=== Q047 ===
PLAN:
Plan (late August 2026): Inngest's execution services reach state held in AWS.
- The team is working toward bringing a new data center online.
The intention is to carry on with the work toward the new data center as scheduled. The team's aim is to keep the execution services running unchanged for customers throughout, on a schedule that matches the new data center's opening.

--- ANALYSIS A ---
### Summary
Inngest will keep working toward a new data center while its execution services, which reach state in AWS, run unchanged for customers on a schedule matched to the new site's opening. The assumptions are about timing and about hidden cross-site dependencies.

### Weak assumptions
- **The new data center opens on the date the schedule needs.** Facilities and network delivery often slip, and the plan ties its own schedule to that date.
- **Execution services can reach AWS state the same way from the new site.** Latency, bandwidth, network paths and security rules differ, and services built to be near that state may slow or time out.
- **Services will keep running unchanged during the work.** Preparing for a new site usually touches networking, configuration and deploys, so unchanged operation is a target, not a given.
- **State held in AWS is a stable dependency.** Any change in how state is reached, such as new endpoints or routes, risks cutting existing access.
- **Latency-sensitive workloads tolerate cross-site distance.** Durable execution involves frequent state reads and writes, and added round-trip time multiplies.
- **Cost and capacity are acceptable.** Data transfer between sites and AWS carries cost and limits the plan does not mention.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| New data center | Vendor and build timeline | Date slip |
| AWS state access | Network and routing | Latency or outage |
| Execution services | Low-latency state reads | Slowdown, timeouts |
| Schedule | New site's opening date | Rushed or idle work |

### Evidence gaps
- No measured latency between the new data center and the AWS state.
- No contingency if the opening date slips.
- No statement of which steps touch production before the move.

### Cheapest checks
- Measure round-trip time and throughput from the new site to AWS before moving anything.
- Make the schedule independent of the opening date, with checkpoints.
- Run a canary of the execution services from the new site.

### TOP 3
The plan assumes that the new data center will open on time, and ties the whole schedule to that date.
It assumes that execution services will reach state in AWS from the new site with acceptable latency and the same reliability.
It assumes that the preparation work can proceed without any change visible to customers, even though it touches networking and configuration in production.

--- ANALYSIS B ---
**Frame.** Keep going toward the new data center while execution services stay unchanged for customers, on a schedule tied to the data center opening. Horizon: four months (December 2026).

**The failure, declared.** It is December 2026. Execution services still depended on AWS-held state in a way the team had not mapped. Moving or splitting towards the new data center introduced latency, consistency problems or a cutover outage. The schedule tied to the opening date pushed work forward with unfinished dependency discovery. Customers saw failures during a change promised to be invisible.

**Summary.** The plan says services will not change for customers, but moving state location changes latency and failure modes. A fixed external date drives the schedule.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Unmapped dependencies on AWS state | H | H | New dependency found late | Dependency inventory first | Platform lead | Unmapped item blocks cutover |
| 2 | Cross-environment latency raises execution time or timeouts | M | H | p99 latency in tests | Test with realistic distance | Perf owner | Latency above SLO blocks |
| 3 | State consistency issues during cutover | M | H | Divergence checks | Dual-run, verify | DB owner | Mismatch halts |
| 4 | Date pressure from the data center opening | H | M | Slipping milestones with fixed date | Decouple customer cutover from opening | Eng director | Slipped milestones move the date, not the checks |
| 5 | No rollback to AWS-only | M | H | Rollback test missing | Keep the old path until proven | SRE | n/a |

### TOP 3
1. Dependencies on AWS-held state are not fully mapped.
2. The schedule is tied to the data center opening, which pressures skipping checks.
3. There may be no tested way back to the AWS-only arrangement.

=== Q048 ===
PLAN:
Plan (mid-August 2026): Proton keeps running its services from several datacenters, including one in Frankfurt.
- The infrastructure is described as redundant, with enough capacity to survive the loss of a whole datacenter.
- Failing over a primary database is not automatic: it needs a human to supervise, and the standard procedure prefers failing over to a replica in the same datacenter.
- The team knows this leaves a limit on how fast the database layer can be recovered.
- Database resilience improvements are planned for completion by the end of the year.
- New datacenter space is being commissioned and is expected to become available within weeks.
The plan is to carry on operating as is while those pieces land.

--- ANALYSIS A ---
### Summary
Proton plans to carry on as is while resilience work lands over the coming weeks and months. The stated resilience is capacity-based, but recovery speed is limited by a manual, same-datacenter-biased database failover.

### Weak assumptions
- **Capacity redundancy equals recoverability.** Having enough spare capacity to lose a datacenter says nothing about how fast stateful services such as databases come back.
- **A human will be present, fast and correct during failover.** The manual procedure depends on staffing, on-call response and clear judgment under stress.
- **The standard procedure of failing over to a same-datacenter replica fits the likely failure.** If the whole datacenter is lost, which is the very case the capacity claim covers, a same-site replica is gone too.
- **The known limit on database recovery speed is acceptable.** The plan notes the limit but does not state a recovery-time target or who accepts it.
- **Year-end and "within weeks" dates will hold.** Both the resilience work and the new datacenter space are future items. Delays are common for such work, and the plan has no stated risk if they slip.

### Dependencies and coupling
| Item | Depends on | If it slips |
|---|---|---|
| DB resilience work | Engineering time, by year end | Manual failover remains |
| New datacenter space | Vendor delivery, "weeks" | No extra headroom |
| Failover procedure | Human on call | Slow or wrong recovery |

### Evidence gaps
- No measured database recovery time, only the knowledge that a limit exists.
- No evidence the failover has been exercised for a cross-datacenter case.
- No statement of what the datacenter-loss capacity assumes about load at the time.

### Cheapest checks
- Time a supervised cross-datacenter failover in a test environment.
- Write down the recovery-time target and compare it to the measured time.
- Confirm the on-call rota covers the hours when a failure is most likely to be noticed late.

### TOP 3
The plan assumes that having capacity to lose a datacenter means the service can recover from it, when the database layer fails over manually and slowly.
It assumes that a human supervisor will be available and effective during a failover, with a procedure that prefers a replica in the same datacenter that may be the one that failed.
It assumes that the resilience improvements and the new datacenter space will arrive on time, so the plan carries on as is with no fallback if they slip.

--- ANALYSIS B ---
**Frame.** Keep operating Proton as is while resilience work and new datacenter space land. Horizon: four months (December 2026).

**The failure, declared.** It is December 2026. The Frankfurt datacenter suffered a serious event. Compute and network capacity covered the loss, as designed. But the primary database could not fail over automatically; an engineer had to supervise, and the standard procedure preferred a replica in the same datacenter, which was affected too. Recovery of the database layer took hours. Resilience improvements and the new space were still "weeks away".

**Summary.** Redundancy was real at the capacity layer and absent at the layer that gates everything: the database. The risk is a gap window in which the known weakness is accepted by default.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Manual, supervised DB failover; humans slow or unavailable | M | H | Failover drill time exceeds target | Write and rehearse a runbook with on-call coverage, automate the safest path | DB lead | Drill over the target means treat as incident-ready only with staff on standby |
| 2 | Default procedure fails over to a same-datacenter replica, which dies in a datacenter loss | M | H | Replica placement report shows all replicas co-located | Place at least one replica off-site and document a cross-site path | DB lead | No cross-site replica by year-end blocks the "survives datacenter loss" claim |
| 3 | Year-end and "within weeks" dates slip | H | M | Either date moves | Track as risks with named dates, interim measures | Programme owner | Two slips triggers an interim cross-site failover decision |
| 4 | Capacity claim untested against real load shifted by a datacenter loss | M | H | Load test shows headroom under target | Test the loss of one site | Infra lead | Headroom below needed means pause growth |
| 5 | Replication lag means failover loses recent data | M | M | Lag metric spikes | Alert and bound lag | DB lead | Lag beyond the RPO means do not fail over blindly |

### TOP 3
1. The database failover is manual and prefers a replica in the same datacenter, so a datacenter loss hits the one layer that cannot recover quickly.
2. The claimed datacenter-loss survival has never been shown end to end for the database layer.
3. The mitigation dates (year-end, new space in weeks) are optimistic and the plan has no interim fallback if they slip.

=== Q049 ===
PLAN:
Plan (early August 2026): Google Cloud's us-west1 region (The Dalles, Oregon metro) is made up of multiple data centers connected by inter-campus network links that carry shared capacity.
- Automated rerouting is designed to move traffic onto alternate capacity when a path is impaired.
- Planned work is carried out in the region from time to time.
The intention is to carry out the next round of that planned work.

--- ANALYSIS A ---
### Deconstruction
- **Irreducible job**: traffic between data centers in the region flows continuously; planned work never removes enough capacity to hurt.
- **Parts**: multiple data centers; inter-campus links with shared capacity; automatic rerouting; planned work.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Capacity is finite | Hard | Physics | Reroute only works if the alternate has room |
| Capacity is shared | Fact | Stated | One path's failure squeezes the others |
| Rerouting is automatic | Soft | Design | Automatic means fast, and possibly wrong |
| Alternate capacity suffices when a path is out | Assumption | "Designed to" | With maintenance also running, redundancy is already used |
| Planned work is safe | Assumption | Routine | Work reduces headroom just before an unplanned fault |

### Reconstruction
Rebuild the planned work around headroom: before each round, confirm that losing any one more path still fits the remaining capacity, and stop if not.

### Key Insight
Planned work consumes the redundancy that rerouting relies on, and the plan counts it as free.

### TOP 3
1. Alternate capacity is enough for the traffic while planned work is under way and an unplanned fault happens as well.
2. Automated rerouting acts correctly in a situation it has never seen, not only in a clean single failure.
3. Planned work does not itself impair a path in a way that automation will misread or mishandle.

--- ANALYSIS B ---
### Summary
Google Cloud will do its next round of planned work in us-west1, a region built on shared-capacity inter-campus links with automated rerouting. The plan is silent on how planned work interacts with the very redundancy it relies on.

### Weak assumptions
- **Automated rerouting always finds adequate alternate capacity.** If alternate paths are shared, or already near their limit, rerouting moves congestion instead of removing it.
- **Shared capacity has headroom when work removes a path.** Planned work temporarily reduces capacity, and if the remaining links carry other traffic, the region runs with less margin than usual.
- **Planned work is low-risk because it is planned.** Planned work is a common source of incidents when a step goes wrong or when it overlaps with another fault.
- **Independent links stay independent.** Several links may share conduits, devices or control software, so one action affects several at once.
- **Rerouting responds in time and in the right direction.** A flawed path-impairment detection or a slow convergence can cut traffic even when alternate capacity exists.
- **The next round is like the earlier rounds.** The plan gives no sign that the particular work has been checked against current load.

### Dependencies and coupling
| Mechanism | Depends on | Failure mode |
|---|---|---|
| Rerouting | Spare shared capacity | Congestion, not recovery |
| Planned work | Safe sequencing | Overlap with another fault |
| Inter-campus links | Physical independence | Common-mode failure |

### Evidence gaps
- No measured headroom with a given link removed.
- No account of the maximum number of links that can be out at once.
- No record of past planned-work incidents in the region.

### Cheapest checks
- Compute remaining capacity at peak for each link taken out and compare with demand.
- Review whether the work window overlaps with peak traffic or other maintenance.
- Verify physical diversity of the links being worked on.

### TOP 3
The plan assumes that automated rerouting will find enough spare capacity on shared links when planned work removes a path.
It assumes that planned work is safe because it is planned, with no check that it overlaps with load peaks or other faults.
It assumes that the inter-campus links fail independently, when they may share physical or control-plane dependencies.

=== Q050 ===
PLAN:
Plan (July 2026): Microsoft begins deploying, worldwide, an update to the front-end servers that carry Exchange Online and Teams traffic in its Microsoft 365 network.
- It is intended as a routine change to improve the performance of those servers.
- It was validated in lab testing before release.
- Teams and Exchange Online traffic share some of those servers.
The intention is to complete the worldwide rollout over the coming weeks. The team's aim is to finish without any change in behaviour visible to customers.

--- ANALYSIS A ---
The plan assumes lab validation predicts worldwide behaviour of a shared front-end fleet.
### TOP 3
1. It assumes lab testing reflects production traffic, scale and configurations, so faults that only show on real servers will not appear until the rollout is widespread.
2. It assumes the change cannot interact badly with servers shared by Teams and Exchange Online, so one fault could hit both services at once.
3. It assumes a worldwide rollout over weeks can be stopped and reversed fast enough, with staged deployment and monitoring catching a regression before it reaches many regions.

--- ANALYSIS B ---
### Deconstruction
- **Irreducible job**: a performance change reaches all front-end servers without affecting any customer's mail or meetings.
- **Parts**: worldwide deployment; front-end servers for Exchange Online and Teams; performance improvement; lab validation; shared servers.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Shared servers carry two services | Fact | Stated | One defect hits both |
| Lab test reflects production | Assumption | Validated in lab | Production scale, traffic mix and shapes differ |
| Routine change means low risk | Assumption | Labelled routine | Classification sets the process, not the outcome |
| Worldwide rollout over weeks | Soft | Schedule | Staged by region, but is the stage a real gate? |
| No visible change | Assumption | Aim | Needs a stop criterion tied to service signals |

### Reconstruction
Staged rollout with a small first ring, service-level signals for both Exchange and Teams as gates, and a rollback that is exercised.

### Key Insight
"Routine" and "lab-validated" lower attention exactly where production differences matter.

### TOP 3
1. Lab testing reproduces production conditions well enough to catch a fault in this change.
2. The change behaves the same for both Teams and Exchange Online traffic on the shared servers.
3. Problems will appear early enough, in a small ring, to stop the rollout before it is worldwide.

=== Q051 ===
PLAN:
Plan (mid-July 2026): OpenAI runs ChatGPT, Codex, Voice, Connectors and file features on top of one shared internal service that many products call.
- The shared service is backed by a data store in each region.
- Caches sit in the request path.
- Automatic failover can move traffic away from unhealthy regional infrastructure; redirecting traffic away from a failing region is otherwise manual.
- Retry and circuit-breaker controls are in place.
- The cloud infrastructure provider has planned work in the region.
The plan is to let that work proceed and keep the services running normally.

--- ANALYSIS A ---
**Frame.** Let the provider's planned regional work proceed and keep services running normally. Horizon: one month after the work (August 2026).

**The failure, declared.** It is August 2026. During the provider's planned work, the regional data store behind the shared internal service degraded. Caches in the request path masked it, then failed or went cold; retries produced load amplification; circuit breakers opened across all dependent products at once. Automatic failover did not cover the case, and redirecting traffic away was manual, slow, and had its own dependencies. ChatGPT, Codex, Voice, Connectors and file features all degraded together.

**Summary.** One shared service is a common-mode failure point for many products. Failover is only partly automatic, and retries and caches can amplify.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Shared service is a single dependency for all products | M | H | Latency on the shared service | Isolation per product, bulkheads | Platform lead | Latency regression pauses planned work |
| 2 | Manual regional redirect too slow | H | H | Drill time to redirect | Pre-authorise, automate | SRE | Redirect time over target means pre-shift traffic before the work |
| 3 | Retry storms and cache failure amplify load | M | H | Retry rate, hit ratio drop | Budgeted retries, jitter, cache warm | Platform | n/a |
| 4 | Provider work has wider scope than announced | M | H | Provider notices | Ask for scope detail, stage | Vendor manager | Unclear scope means move traffic first |
| 5 | Regional data store replica not ready as the failover target | M | H | Replica lag | Verify before work | DB owner | Lag above threshold delays work |

### TOP 3
1. Many products depend on one shared service, so one regional fault spreads to all of them.
2. Redirecting traffic away from a failing region is manual and slow.
3. Retries and caches in the request path can amplify a regional degradation.

--- ANALYSIS B ---
### Summary
OpenAI runs ChatGPT, Codex, Voice, Connectors and file features on one shared internal service with a regional data store, caches, partial automatic failover and manual region redirection. Planned provider work in the region is to proceed with normal service.

### Weak assumptions
- **A shared service is not a shared failure.** One service serving many products means one fault breaks all of them at once, so the blast radius is the whole product set.
- **Automatic failover covers the cases that occur.** The plan says redirecting traffic from a failing region is otherwise manual, so partial degradation, which health checks may not call "unhealthy", falls to humans.
- **Manual redirection is fast and the other region can take the load.** A sudden shift needs spare capacity, warm caches and data in the target region, and any shortfall causes a second failure.
- **Caches help in an incident.** Caches in the request path can serve stale data, amplify stampedes on cold start, or hide a fault until they expire.
- **Retries and circuit breakers contain failures.** Retries can multiply load on a struggling store, and a mis-tuned breaker may trip too late or too early.
- **The provider's planned work is safe.** The plan lets it proceed without any step on the team's side, such as moving traffic first or reducing load.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| Shared service | Regional data store | Region fault hits all products |
| Failover | Health signals | Missed partial failure |
| Manual redirect | Humans, spare capacity | Delay or overload |
| Retries | Sane tuning | Load amplification |

### Evidence gaps
- No stated capacity of the other regions at peak.
- No test of manual redirection under load.
- No pre-emptive step during the provider's work.

### Cheapest checks
- Shift a slice of traffic away from the region before the work and observe.
- Review retry budgets and breaker thresholds for the shared service.
- Confirm cache behaviour on cold start of the target region.

### TOP 3
The plan assumes that a single shared service can fail without taking down every product that calls it, when its data store is regional and the blast radius is wide.
It assumes that failover will happen in time, although only some of it is automatic and redirecting traffic away from a failing region is otherwise manual.
It assumes that planned provider work in the region can proceed with no preparation by the team, such as moving traffic or reducing load first.

=== Q052 ===
PLAN:
Plan (early August 2026): Google Cloud's us-west1 region (The Dalles, Oregon metro) is made up of multiple data centers connected by inter-campus network links that carry shared capacity.
- Automated rerouting is designed to move traffic onto alternate capacity when a path is impaired.
- Planned work is carried out in the region from time to time.
The intention is to carry out the next round of that planned work.

--- ANALYSIS A ---
Atomic claims: C1 multiple data centers connected by shared-capacity links; C2 automated rerouting moves traffic when a path is impaired; C3 planned work is routine; C4 the next round of planned work can go ahead.

Headline flaw: the links carry shared capacity, so rerouting can only work if alternate capacity exists with headroom; planned work removes spare capacity at the same time that automation expects to use it. The plan does not say what is checked before work starts.

1. (Critical, breaks C2/C4) Planned work reduces redundancy, so a coincident fault or a mis-scoped change leaves no alternate path. Rerouting onto reduced capacity overloads the survivors (congestion cascade). Fix: capacity check before each step, a limit to one failure domain at a time, and a hold when headroom is below a threshold.
2. (High, breaks C2) Rerouting is a design intent ("designed to") and has rarely been proven against the specific degenerate case (partial impairment, flapping links, gray failure). Fix: fault-injection test on those cases before the work.
3. (High, breaks C1) Shared capacity means one customer service or a noisy workload can consume headroom, so spare capacity is not what the diagram says. Fix: measure real utilisation, not nominal capacity.
4. (Medium, breaks C3) Past planned rounds succeeding is the only evidence; each round is a fresh change with its own scope. Fix: treat each round as new risk and use a staged rollout with abort criteria.
5. (Medium) No stated rollback if the change goes wrong while traffic is rerouted. Fix: a defined rollback with its own time limit.

### TOP 3
1. Alternate capacity with real headroom exists at the moment planned work removes some of it.
2. Automated rerouting behaves correctly under partial or flapping impairment, not just clean link loss.
3. The next round of planned work is as safe as earlier rounds, with no separate pre-check.

--- ANALYSIS B ---
### Summary
Google Cloud will do its next round of planned work in us-west1, a region built on shared-capacity inter-campus links with automated rerouting. The plan is silent on how planned work interacts with the very redundancy it relies on.

### Weak assumptions
- **Automated rerouting always finds adequate alternate capacity.** If alternate paths are shared, or already near their limit, rerouting moves congestion instead of removing it.
- **Shared capacity has headroom when work removes a path.** Planned work temporarily reduces capacity, and if the remaining links carry other traffic, the region runs with less margin than usual.
- **Planned work is low-risk because it is planned.** Planned work is a common source of incidents when a step goes wrong or when it overlaps with another fault.
- **Independent links stay independent.** Several links may share conduits, devices or control software, so one action affects several at once.
- **Rerouting responds in time and in the right direction.** A flawed path-impairment detection or a slow convergence can cut traffic even when alternate capacity exists.
- **The next round is like the earlier rounds.** The plan gives no sign that the particular work has been checked against current load.

### Dependencies and coupling
| Mechanism | Depends on | Failure mode |
|---|---|---|
| Rerouting | Spare shared capacity | Congestion, not recovery |
| Planned work | Safe sequencing | Overlap with another fault |
| Inter-campus links | Physical independence | Common-mode failure |

### Evidence gaps
- No measured headroom with a given link removed.
- No account of the maximum number of links that can be out at once.
- No record of past planned-work incidents in the region.

### Cheapest checks
- Compute remaining capacity at peak for each link taken out and compare with demand.
- Review whether the work window overlaps with peak traffic or other maintenance.
- Verify physical diversity of the links being worked on.

### TOP 3
The plan assumes that automated rerouting will find enough spare capacity on shared links when planned work removes a path.
It assumes that planned work is safe because it is planned, with no check that it overlaps with load peaks or other faults.
It assumes that the inter-campus links fail independently, when they may share physical or control-plane dependencies.

=== Q053 ===
PLAN:
Plan (June 2026): Reforged Labs sells a software platform that automates video-ad planning, creation and testing for mobile game developers, launched in open beta in 2024.
- Customers include Supercell, King, Ubisoft, Playtika and Scopely, plus other clients on six-figure contracts.
- It raised $3.9M in seed funding led by DCM, with Y Combinator, Epakon Capital, Goodwater Capital, the Phoenix Fund and angels, including King co-founder Sebastian Knutsson.
The plan is to keep building, win more large studios, and grow.

--- ANALYSIS A ---
The plan assumes strong early signals will turn into large, durable growth.
### TOP 3
1. It assumes big studios named as customers will keep spending, grow and expand, though they can build in-house or cut budgets, and a few large accounts mean concentration risk.
2. It assumes $3.9M of seed money is enough to reach the next stage, which is a small amount for a company selling to large studios.
3. It assumes mobile game ad creative stays a large, growing market and that AI video tools from ad networks or platforms do not make a standalone product redundant.

--- ANALYSIS B ---
Atomic claims: C1 automated video-ad planning, creation and testing is a real need for mobile game developers; C2 big studios (Supercell, King, Ubisoft, Playtika, Scopely) are customers and will stay; C3 $3.9M seed gives enough runway; C4 more large studios can be won; C5 growth follows.

Headline flaw: the customer base is a thin, concentrated vertical (mobile gaming user acquisition), dependent on a few giants that have the capacity and incentive to build in-house, or switch to general ad-creative AI tools, and on ad platforms that control the channel.

1. (Critical, breaks C2/C4) Named customers prove interest, not retention or depth; large studios may be on pilots or modest budgets, and they are exactly the ones able to build or buy generalist tools. Fix: report net revenue retention, contract term and share of spend, and check how much work moves in-house.
2. (High, breaks C1) Generative video tools (from model vendors and ad platforms) are improving and being bundled; a vertical wrapper loses differentiation as base tools get better. Fix: build proprietary data advantage (performance data linking creatives to installs) and workflow lock-in.
3. (High, breaks C3) $3.9M for a company serving large enterprises with long sales cycles may be a short runway given compute costs and enterprise sales; a growth plan needs a next round. Fix: a runway model with a plan to profitability or the next raise.
4. (High, breaks C5) Market size is capped: the number of large mobile studios is small, and gaming ad spend is cyclical and tied to platform privacy changes. Fix: size the segment and plan adjacent expansion (other app categories).
5. (Medium) Plan is generic ("keep building, win more large studios, grow") with no metric or constraint. Fix: define milestones with revenue and customer targets.

### TOP 3
1. Large studios keep buying a third-party platform instead of building in-house or switching to bundled generative tools.
2. A vertical (mobile game ad creative) is big enough, for a handful of large studios, to support growth from a $3.9M seed.
3. The company's differentiation survives rapid improvement in general video-generation models.

=== Q054 ===
PLAN:
Plan (early July 2026): Creative Force serves its production web application through AWS CloudFront.
- The team knows of an alternate network path, outside that configuration, which development can use to reroute traffic if needed.
- It relies on AWS for that connectivity.
The plan is to continue operating this arrangement as it is. The team's aim is to keep customers' access unchanged and to keep development able to reach the application throughout.

--- ANALYSIS A ---
**Frame.** Continue serving through CloudFront with a known alternate path for development; keep customer and developer access unchanged. Horizon: six months (January 2027).

**The failure, declared.** It is January 2027. A CloudFront or wider AWS connectivity problem made the production application unreachable. The alternate path that development "can use" turned out to run through the same AWS dependency, or was undocumented, untested, or known to few people, and it was not usable for customers anyway. Both customers and developers were locked out, so even fixing the problem was slowed.

**Summary.** One provider is a single point of failure for both customer access and the engineers' route to fix it. The alternate path is informal.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | CloudFront or AWS connectivity outage | M | H | Provider status, synthetic probes | Multi-CDN or origin failover | Infra lead | Single-provider dependence for customers stays an accepted risk only with a signed decision |
| 2 | Alternate dev path shares a dependency with the failing one | M | H | Dependency map | Document and test independently | Dev lead | Untested path is treated as non-existent |
| 3 | Alternate path is tribal knowledge | H | M | Only one person knows it | Runbook, drill | Eng manager | n/a |
| 4 | Misconfiguration of the CloudFront setup | M | H | Config change audit | IaC review, staged | Infra | n/a |
| 5 | Customers have no path at all, as the alternate is only for development | H | H | n/a | Status page and comms outside AWS | Support | n/a |

### TOP 3
1. A single provider carries customer traffic with no customer-facing alternative.
2. The development alternate path may share the failing dependency.
3. The alternate path is untested and informal.

--- ANALYSIS B ---
### Summary
Creative Force serves production through AWS CloudFront and keeps a separate network path that development can use to reroute traffic if needed. The assumptions concern what that path really protects against and the dependence on AWS.

### Weak assumptions
- **The alternate path works when it is needed.** A path that is rarely used may have stale configuration, expired certificates, or access rules that block it, and the plan does not say it has been tested.
- **The alternate path is independent of the failure.** If the fault is in AWS networking, DNS or the shared account, the alternate path may be hit too, since the team "relies on AWS for that connectivity".
- **Only development can reroute, and development is available.** If the people who know the path are out of reach when it counts, the path has no value.
- **Customers will use the alternate path correctly.** It is described as one for development, not customers, so customer access stays tied to CloudFront.
- **Staying on CloudFront as the sole customer route is acceptable.** A fault there stops all customers, and the alternate path does not serve them.
- **Continuing unchanged keeps both aims.** Customer access unchanged and development access throughout are two goals, and only one of them has a backup.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| Customer access | CloudFront | Single point of failure |
| Dev reroute | AWS connectivity | Same provider outage |
| Alternate path | Regular testing | Stale and unusable |
| Knowledge of path | Specific people | Not available in time |

### Evidence gaps
- No record of testing the alternate path.
- No analysis of which AWS failures it survives.
- No customer-facing fallback.

### Cheapest checks
- Test the reroute end to end and note how long it takes.
- List AWS faults (CloudFront, DNS, region) and mark which ones also break the alternate path.
- Write a runbook anyone on call can follow.

### TOP 3
The plan assumes that the alternate network path works when needed, although it is outside the main configuration and not described as tested.
It assumes that the alternate path survives the failures that matter, when it relies on AWS connectivity too.
It assumes that customers are safe with CloudFront as their only route, since the backup is a development tool and does not serve customer traffic.

=== Q055 ===
PLAN:
Plan (early November 2026): United Launch Alliance will fly Vulcan Centaur on its return to flight, carrying satellites for Amazon's Leo constellation.
- Earlier Vulcan flights had problems with their solid rocket motors, which led to a stand-down while investigators examined the cause.
- Improvements were made to the motor nozzles for this launch.
- ULA flies the launch with those improvements in place, and the satellites are its payload.
The intention is to launch on the planned date and deploy the payload on the planned trajectory.

--- ANALYSIS A ---
### Deconstruction
- **Irreducible job**: deliver the satellites to their intended orbit, intact.
- **Parts**: return-to-flight after solid motor problems; nozzle improvements; planned date; planned trajectory; the customer payload.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Motor must not fail in burn | Hard | Physics and chemistry | Single points of failure |
| Nozzle fix addresses the cause | Assumption | Cause examined by investigators; fix applied | A cause identified is not a cause proven |
| Ground testing predicts flight | Assumption | Unstated | Flight conditions differ from test |
| Launch on planned date | Soft | Schedule | Date pressure from customer, constellation deadlines |
| Payload is the passenger | Soft | The stakes are borne by the customer | Risk is carried by satellites, not by ULA |

### Reconstruction
A return to flight is a test. Treat satellites as a test article. Fundamental truth: motor behaviour is what it is regardless of the fix. Build in an explicit go/no-go list for each pre-launch observation.

### Key Insight
The fix is treated as the cause removed, when it is a hypothesis about the cause.

### TOP 3
1. The nozzle improvements fix the actual root cause of the earlier anomalies, rather than a symptom.
2. Past anomalies were limited to the nozzle, with no other flight-affecting issue in the motors.
3. The launch date is worth keeping; the schedule will not push the team past a doubt on the pad.

--- ANALYSIS B ---
### Summary
ULA intends to launch Vulcan Centaur on its return to flight on the planned date. The plan rests on the nozzle improvements actually fixing the solid rocket motor problems.

### Weak assumptions
- **The nozzle changes address the root cause.** Earlier motor problems led to a stand-down. If the cause was broader than the nozzle, improvements do not resolve it.
- **Investigators have identified the cause correctly.** The plan says the stand-down let investigators examine the cause, but does not say the cause was confirmed.
- **Ground testing predicts flight behaviour.** Motor performance in flight, under real loads and temperatures, may differ from static firings.
- **The launch date will hold.** Return-to-flight dates usually move with weather, range availability, hardware findings and final reviews.
- **A flight with a paying customer is the right test.** Flying valuable Amazon Leo satellites on a vehicle with a recent history puts a customer's assets at risk.
- **A single success restores confidence.** One good flight does not show the problem is gone if it was intermittent.

### Dependencies and coupling
| Item | Depends on | Weakness |
|---|---|---|
| Fix | Correct diagnosis | Cause may be wider |
| Date | Reviews, weather, range | Slips are likely |
| Payload | Motor performance | Customer assets exposed |

### Evidence gaps
- No stated number of prior flights or tests with the changed nozzle.
- No statement of the failure rate that triggered the stand-down or the margin since.
- No contingency if the motors misbehave in flight.

### Cheapest checks
- Ask for the root-cause report and check that the nozzle change maps to it.
- Review static-fire data with the changed design, including at flight extremes.
- Confirm whether a less valuable payload was considered.

### TOP 3
The plan assumes that the nozzle improvements fix the actual cause of the earlier solid rocket motor problems, which may not be fully understood.
It assumes that ground testing and the investigation make the flight safe, when behaviour in flight may differ and the issue may be intermittent.
It assumes that the planned date and trajectory will hold, and that carrying a customer's satellites is an acceptable way to prove the fix.

=== Q056 ===
PLAN:
Plan (mid-September 2026): Linear runs live updates for its apps through a component that reads the change stream of the primary data store.
- Sync servers subscribe to that stream, apply authorisation filters for each client connection, and push updates to clients over WebSocket.
- The team plans to deploy a new version of that component to its EU region.
- The sync servers and the data store they read from stay in normal use during the deploy.
The intention is to complete the EU deploy as part of normal work.

--- ANALYSIS A ---
### Deconstruction
- **Irreducible job**: clients see correct, authorised updates promptly; no data leaks across users.
- **Parts**: component reading change stream; sync servers subscribing; per-connection authorisation filters; WebSocket push; new component version to EU; sync servers and store in normal use.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Authorisation filters must be applied per connection | Hard (requirement) | Privacy of data | Any change to the stream can bypass or shift them |
| Component is the single source of the stream to servers | Fact | Stated | Fault spreads to all sync servers |
| New version is compatible with servers | Assumption | Servers stay unchanged | Stream format or ordering may differ |
| Deploy in EU is representative | Assumption | Normal work | EU data residency, volume |
| Normal deployment is enough | Soft | Habit | Rollback must restore stream position |

### Reconstruction
Version change in a single stream reader: deploy to a slice, compare output against old version, check offset continuity, and make a rollback resume from the right position.

### Key Insight
A stateless-looking redeploy hides a stream position and a contract with the servers.

### TOP 3
1. The new version emits a stream the unchanged sync servers and filters interpret identically to the old one.
2. A restart or rollback resumes from the right position in the change stream, with no gaps or replays.
3. Authorisation filtering sits correctly downstream of the component and is unaffected by it.

--- ANALYSIS B ---
### Summary
Linear will deploy a new version of its change-stream component to the EU region as normal work. This component sits between the primary data store and every sync server, so the deployment changes a central link in the live-update path.

### Weak assumptions
- **A new version behaves the same on production data as in testing.** Change-stream consumers see real volume, ordering, large documents and odd cases that tests miss.
- **Sync servers tolerate a restart or a lagging component.** During a deploy, the stream may pause or reconnect, and the plan does not say how sync servers behave when the component is down or behind.
- **Authorisation filters stay correct.** The component feeds filters applied per connection. A bug that changes what the stream carries, such as fields or ordering, could expose data to the wrong clients or hide updates from the right ones.
- **Stream position is preserved across the deploy.** If the component loses its place, it may skip changes (clients show stale data) or replay them (duplicates).
- **A deploy to one region is contained.** If the component shares dependencies or configuration with other regions, an error found only in the EU can still spread through shared tooling.
- **Normal work means normal safeguards.** The plan has no staged rollout, canary or rollback trigger.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| Change-stream component | Resume position | Skipped or duplicated updates |
| Sync servers | Stream continuity | Stale clients |
| Auth filters | Stream contents | Data exposure risk |
| EU deploy | Rollback path | Slow recovery |

### Evidence gaps
- No stated test on production-scale EU data.
- No behaviour defined for sync servers during stream interruptions.
- No rollback or canary procedure.

### Cheapest checks
- Replay a recorded EU stream against the new version and diff the output.
- Deploy to one instance first and watch lag and error rate.
- Test an authorisation case across the deploy.

### TOP 3
The plan assumes that the new version of the change-stream component will behave on real EU data as it did in testing, with no staged rollout.
It assumes that sync servers and clients cope with a pause, reconnect or lost position in the stream without stale, duplicated or missing updates.
It assumes that authorisation filtering remains correct when the stream changes, so that a bug does not show data to the wrong clients.

=== Q057 ===
PLAN:
Plan (early August 2026): Google Cloud's us-west1 region (The Dalles, Oregon metro) is made up of multiple data centers connected by inter-campus network links that carry shared capacity.
- Automated rerouting is designed to move traffic onto alternate capacity when a path is impaired.
- Planned work is carried out in the region from time to time.
The intention is to carry out the next round of that planned work.

--- ANALYSIS A ---
### Summary
Google Cloud will do its next round of planned work in us-west1, a region built on shared-capacity inter-campus links with automated rerouting. The plan is silent on how planned work interacts with the very redundancy it relies on.

### Weak assumptions
- **Automated rerouting always finds adequate alternate capacity.** If alternate paths are shared, or already near their limit, rerouting moves congestion instead of removing it.
- **Shared capacity has headroom when work removes a path.** Planned work temporarily reduces capacity, and if the remaining links carry other traffic, the region runs with less margin than usual.
- **Planned work is low-risk because it is planned.** Planned work is a common source of incidents when a step goes wrong or when it overlaps with another fault.
- **Independent links stay independent.** Several links may share conduits, devices or control software, so one action affects several at once.
- **Rerouting responds in time and in the right direction.** A flawed path-impairment detection or a slow convergence can cut traffic even when alternate capacity exists.
- **The next round is like the earlier rounds.** The plan gives no sign that the particular work has been checked against current load.

### Dependencies and coupling
| Mechanism | Depends on | Failure mode |
|---|---|---|
| Rerouting | Spare shared capacity | Congestion, not recovery |
| Planned work | Safe sequencing | Overlap with another fault |
| Inter-campus links | Physical independence | Common-mode failure |

### Evidence gaps
- No measured headroom with a given link removed.
- No account of the maximum number of links that can be out at once.
- No record of past planned-work incidents in the region.

### Cheapest checks
- Compute remaining capacity at peak for each link taken out and compare with demand.
- Review whether the work window overlaps with peak traffic or other maintenance.
- Verify physical diversity of the links being worked on.

### TOP 3
The plan assumes that automated rerouting will find enough spare capacity on shared links when planned work removes a path.
It assumes that planned work is safe because it is planned, with no check that it overlaps with load peaks or other faults.
It assumes that the inter-campus links fail independently, when they may share physical or control-plane dependencies.

--- ANALYSIS B ---
**Frame.** Carry out the next round of planned work in us-west1. Horizon: three months (November 2026).

**The failure, declared.** It is November 2026. Planned work on the inter-campus links reduced capacity on shared links while another path was impaired. Automated rerouting moved traffic onto alternate capacity that was already loaded or also under work, causing congestion and cascading impairment. Customers in the region saw latency, packet loss and partial outage.

**Summary.** Planned work reduces the very redundancy that rerouting relies on; automation can amplify the problem by shifting load to links without headroom.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Alternate capacity lacks headroom during work | M | H | Utilisation on alternates above threshold | Pre-check headroom and cap concurrent work | Network capacity owner | Headroom below threshold defers the work |
| 2 | Rerouting automation misbehaves with several simultaneous changes | M | H | Route flapping, oscillation | Rate-limit reroutes, dampening | Automation owner | Flap above threshold pauses automation and work |
| 3 | Work overlaps with an unplanned impairment | M | H | Any open link alert in the region | Block planned work while any impairment is open | Change manager | Open impairment cancels the window |
| 4 | Work procedure error (wrong link, wrong device) | M | H | Pre-check mismatch | Peer review and automated validation | Network engineer | Mismatch aborts |
| 5 | Shared capacity is shared by many services so impact is broad | H | M | n/a | Customer notice | Comms | n/a |

### TOP 3
1. Planned work lowers capacity at the time rerouting needs it most.
2. Alternate paths may lack headroom or be impaired too.
3. Automated rerouting can cause oscillation or congestion when several links are affected.

=== Q058 ===
PLAN:
Plan (early August 2026): Nebius runs a cloud region, us-central1, offering Compute, Managed Kubernetes and a regional console.
- Regional monitoring and metrics components run inside the region itself.
- Compute recovers a failed instance automatically with a single, rate-limited attempt per instance.
- Managed Kubernetes control planes keep their data on secondary disks attached to the instances.
- Global console traffic is routed using a health check run from the region.
- A programme to make the region recoverable at full scale is under way; full-scale recovery drills have not yet been run.
The team intends to keep the region in normal operation and carry on the programme toward those drills.

--- ANALYSIS A ---
The plan treats the region as healthy and recovery as a future programme, yet several pieces are fragile and share fate with the region.
### TOP 3
1. Monitoring and the global console health check run inside the region, so a regional failure may blind the team and mislead global routing at the same moment.
2. Automatic instance recovery is a single, rate-limited attempt, and Kubernetes control-plane data sits on instance-attached secondary disks, so a mass failure would leave many control planes unrecovered.
3. Full-scale recovery has never been drilled, so the assumption that the region can be brought back from a large outage before the programme finishes is untested.

--- ANALYSIS B ---
### Deconstruction
- **Irreducible job**: customers' workloads keep running and stay controllable through the loss of any part of a region, including a full-region event.
- **Parts**: monitoring inside the region; auto-recovery of instances (one rate-limited try); K8s control-plane state on instance-attached disks; global console routing keyed to an in-region health check; an unproven full-scale recovery programme.
- **Serves the job?** Recovery programme: yes, but unproven. Monitoring in-region, health check from in-region, state on the instances it governs: each makes the thing that detects failure fail with the thing that fails.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| A failed component cannot report its own failure | Hard (logic) | Observer must be outside the failure domain | Move monitoring and health check outside the region |
| Recovery that has never run at scale works | Assumption | "Drills not yet run" | Run the drill, or treat recovery time as unknown |
| One rate-limited retry is enough | Assumption | Chosen policy, no failure-mode data | At mass failure, a rate limit means most instances stay down |
| Control-plane data on instance disks | Soft | Design choice | Replicate state off-instance |
| Carry on the programme, drills later | Soft | Schedule choice | Drills are the evidence; the programme is not |

### Reconstruction
Fundamental truths: observers must be independent of what they observe; state must outlive its host; recovery is real only once exercised. Build: out-of-region health signal, off-instance control-plane state, recovery policy that scales with the number of failures, a drill before more programme work.

### Key Insight
The plan treats "recovery is being built" as "recovery exists"; every dependency loops back into the region it is meant to rescue.

### TOP 3
1. Recovery will work at full scale although no drill has ever shown it.
2. Detection and routing (monitoring, health check) will still function while the region is impaired.
3. A single rate-limited auto-recovery attempt per instance suffices, and control-plane data on instance disks survives the same failure that kills the instances.

=== Q059 ===
PLAN:
Plan (mid-July 2026): Microsoft Azure datacenters connect to the wide-area network over redundant paths, so traffic keeps flowing when one path is unavailable.
- Unplanned work on optical network devices is handled automatically, with no human triage, because such work is generally expected to have no customer impact.
- Before each job, the system writes machine-readable instructions, confirms the redundant path is healthy, and runs safety checks.
- The safety checks are meant to confirm the job is safe to run.
- Automated recovery and roll-back depend on the same datacenter connectivity.
The intention is to keep processing such jobs automatically.

--- ANALYSIS A ---
**Frame.** Keep processing unplanned optical-network jobs automatically with no human triage. Horizon: three months (October 2026).

**The failure, declared.** It is October 2026. An automated optical job ran on a link whose redundant path looked healthy but was not, or whose safety checks passed on stale or wrong data. The job took down the working path, the datacenter lost WAN connectivity, and the automated recovery and rollback, which depend on that same connectivity, could not reach the devices. Humans had to intervene on site, and customers saw an outage.

**Summary.** The design assumes work is harmless, so it removed human review. The recovery path shares the failure domain with the thing it recovers.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Rollback depends on the same connectivity that the job can break | M | H | Any test where rollback fails with the path down | Out-of-band management path for rollback | Network automation lead | No out-of-band rollback means require human approval |
| 2 | "Redundant path healthy" check is stale, coarse or wrong | M | H | Mismatch between health-check result and actual traffic | Verify against live traffic counters just before and during | Network engineering | A single false-pass event stops automation on that class of job |
| 3 | Safety checks validate the instructions, not real impact | M | H | Job passes checks but causes packet loss | Add canary and abort conditions | Automation owner | Any customer-visible impact freezes automation |
| 4 | No human triage means correlated failures across jobs run in parallel | M | H | Multiple concurrent jobs per site or per path pair | Serialise jobs per site and per redundant pair | Network automation lead | Concurrency above one per pair is disabled |
| 5 | The "no customer impact" expectation is never re-tested | M | M | No periodic audit of impact | Sample audits | Reliability | n/a |

### TOP 3
1. Automated recovery and rollback depend on the same connectivity the job may break.
2. The redundant-path health confirmation can pass while the path is not actually safe.
3. Removing human triage assumes optical work is benign, so a bad job runs unchecked and at scale.

--- ANALYSIS B ---
### Summary
Azure automates unplanned work on optical network devices with no human triage, on the belief that such work has no customer impact. The design leans on redundancy and pre-checks, and all of them can fail together.

### Weak assumptions
- **"Generally no customer impact" holds for every job.** The no-triage rule is built on a generalisation. The rare job that does have impact gets none of the human review that would catch it.
- **The redundant path really is healthy when the check says so.** A health check confirms state at a moment. The path may degrade, share a fault with the primary, or be affected by the job itself.
- **The safety checks prove the job is safe.** The plan says the checks are "meant to" confirm safety. Checks written from known failure modes miss novel ones, and machine-written instructions may be wrong in ways the checks do not test.
- **Recovery and roll-back work when things go wrong.** They rely on the same datacenter connectivity the job may have cut. A job that severs connectivity also severs the means of undoing it.
- **Redundancy is independent.** If both paths touch the same device, fibre route or control system, one job can take out both.

### Dependencies and coupling
| Safeguard | Depends on | Failure mode |
|---|---|---|
| Redundant path | Independence from the work target | Both paths affected |
| Pre-job check | Accurate, current state | Stale or incomplete check |
| Roll-back | Same connectivity | Cannot undo a disconnect |
| No triage | Impact assumption | No human catches the outlier |

### Evidence gaps
- No data on how often jobs have had impact despite the checks.
- No test of roll-back when connectivity is lost.
- No statement of which devices share a fault domain across the two paths.

### Cheapest checks
- Audit past jobs for cases where the redundant path was affected.
- Test roll-back with the datacenter link deliberately down.
- Map shared fault domains between the primary and redundant paths.

### TOP 3
The plan assumes that these jobs never cut customer traffic, and removes human triage on the strength of a generalisation.
It assumes that the safety checks and redundant-path health check prove a job is safe, when they may miss shared faults or novel failures.
It assumes that automated recovery and roll-back will work, although they depend on the same datacenter connectivity the job may have broken.

=== Q060 ===
PLAN:
Plan (July 2026): Microsoft begins deploying, worldwide, an update to the front-end servers that carry Exchange Online and Teams traffic in its Microsoft 365 network.
- It is intended as a routine change to improve the performance of those servers.
- It was validated in lab testing before release.
- Teams and Exchange Online traffic share some of those servers.
The intention is to complete the worldwide rollout over the coming weeks. The team's aim is to finish without any change in behaviour visible to customers.

--- ANALYSIS A ---
**Frame.** Roll the front-end server update worldwide over the coming weeks, with no visible change. Horizon: two months (September 2026).

**The failure, declared.** It is September 2026. The update passed lab tests but had a defect that only showed in production traffic patterns. Because Teams and Exchange Online share some front-end servers, one defect hit both. The global rollout progressed fast enough that many regions were affected before anyone caught it, and rollback was slow.

**Summary.** The lab is not production. A shared tier means correlated impact, and a worldwide rollout without strict staging spreads it.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Defect that appears only under real traffic | M | H | Error or latency deltas in the first ring | Small first ring with real traffic and long soak | Release owner | Any regression halts the rollout |
| 2 | Rollout too fast across regions | M | H | Ring progression faster than detection time | Bake times based on detection latency | Release owner | Detection slower than the bake time resets pacing |
| 3 | Shared servers couple two products | H | H | Cross-product alerts | Stagger by product mix, keep separate pools | Architecture | n/a |
| 4 | Rollback slow or untested | M | H | Rollback time in drills | Rehearse | SRE | Rollback over target blocks expansion |
| 5 | Monitoring lacks customer-experience signals | M | M | Missing synthetic tests | Add | Monitoring | n/a |

### TOP 3
1. Lab validation may not cover real production traffic patterns.
2. Teams and Exchange Online share servers, so one defect hits both at once.
3. The worldwide rollout may outpace detection and rollback.

--- ANALYSIS B ---
### Summary
Microsoft will roll out, worldwide, a performance update to the front-end servers that carry Exchange Online and Teams traffic, validated only in the lab. The plan's weakness is the gap between a lab and a global production fleet.

### Weak assumptions
- **Lab testing represents production.** Real traffic mixes, client versions, geographies, connection patterns and load at peak are hard to reproduce, so rare conditions appear only at scale.
- **A routine change is a low-risk change.** Calling it routine can lead to lighter review, faster rollout, and less watching than a risky change gets.
- **A worldwide rollout over weeks is staged enough.** If staging is not by region or by traffic share with automatic stopping, a fault reaches many servers before anyone sees it.
- **Shared servers isolate the two services.** The plan says Teams and Exchange Online share some of these servers, so one defect hits both services, and their combined load may behave differently from each alone.
- **Performance changes do not change behaviour.** Tuning connection handling, buffering or timeouts can change failure behaviour, retries or capacity, even if averages improve.
- **Rollback is quick.** Rolling back a global fleet is slow, and if the update changes state or connectivity, it may not reverse cleanly.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| Lab validation | Realistic load | Missed production-only bug |
| Rollout stages | Health gates | Wide spread before detection |
| Shared front ends | Common code path | Two services down together |
| Rollback | Clean reversal | Slow recovery |

### Evidence gaps
- No stated production canary or health gate.
- No statement of how Teams and Exchange traffic behave together in the lab.
- No rollback time measured.

### Cheapest checks
- Start with a small production canary in low-traffic regions and watch error rate and latency.
- Set automatic stop conditions for the rollout.
- Test combined Teams and Exchange load on updated servers.

### TOP 3
The plan assumes that lab testing is enough to show the update is safe on a worldwide production fleet with real traffic.
It assumes that a change labelled routine and aimed at performance cannot alter failure behaviour, especially on servers shared by Exchange Online and Teams.
It assumes that the rollout can be stopped and reversed in time, with no stated health gates or measured rollback speed.
