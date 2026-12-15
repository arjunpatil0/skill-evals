=== Q061 ===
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
- Irreducible job: improve front-end server performance without changing behaviour.
- Parts: update to front-end servers, lab validation, worldwide rollout, shared servers for Exchange Online and Teams.
- Actual values: lab validation is not production load; worldwide rollout means simultaneous exposure; sharing means a fault crosses two products.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Lab testing represents production | Assumption | Lab passed | Real traffic mix, scale, and client variety differ |
| Change is routine and low-risk | Assumption | Framing, performance-only | Performance changes alter timing and resource use |
| Rollout is staged enough to catch issues | Assumption | "Over the coming weeks" only | Staging by region or percentage with health gates? |
| Shared servers isolate Teams from Exchange | Assumption | Shared | A fault in one hits both |
| Rollback is fast | Assumption | Unstated | Test it |
| Behaviour visible to customers unchanged | Soft | Goal | Define metrics that decide halt |

### Reconstruction
- Fundamental truths: lab is not production; shared infrastructure means shared failure; a global rollout is only safe if exposure grows after evidence.
- Rebuilt: canary on a small slice with health gates tied to both products, automatic halt, and rollback tested before the rollout.
- Form vs function: finishing the rollout is form; no customer-visible change is function.

### Key Insight
Lab validation of a "routine" change is standing in for evidence about shared production servers under real traffic.

### TOP 3
1. That lab testing reflects real production traffic and load on the shared servers.
2. That the rollout is staged with health gates that halt it before a global effect.
3. That a fault would stay contained rather than hitting both Exchange Online and Teams.

=== Q062 ===
PLAN:
Plan (early August 2026): GitHub, the code-hosting platform, made public reliability commitments earlier in 2026 and wrote about that work in posts in March and April.
- It is concentrating on reliability work.
- The platform is used by developers around the clock, and the team keeps it in normal operation while that work proceeds.
- GitHub publishes a monthly availability report on its blog, and the team will keep doing so.
The intention is to keep executing that work alongside normal operations.

--- ANALYSIS A ---
### Summary
GitHub intends to keep running normally while pursuing reliability commitments made publicly earlier in 2026. The plan is thin: it states intentions and reporting, not mechanisms or targets.

### Weak assumptions
- **Reliability work and normal operation do not conflict.** Changes made to improve reliability are themselves changes to a live system used around the clock, and can cause the outages they aim to prevent.
- **Public commitments and blog posts equal progress.** Posts in March and April describe work. They do not show that availability improved.
- **A monthly availability report keeps the team honest.** Reports can be lagging, aggregated and defined to hide short, severe incidents. A monthly figure may hide a bad week.
- **Concentrating on reliability is a real priority.** Competing demands such as features, scale growth and capacity may pull the same engineers away, and the plan does not name trade-offs.
- **The same operations posture is right.** The plan states "normal operation", but if the cause of past incidents is structural, normal operation reproduces them.

### Dependencies and coupling
| Claim | What it needs | Weak point |
|---|---|---|
| Reliability focus | Dedicated capacity and prioritisation | Competing roadmap pressure |
| Monthly report | A meaningful metric definition | Averages hide severity |
| Normal operation | Safe change practices | Fixes cause new incidents |

### Evidence gaps
- No numerical availability target or deadline.
- No data on whether the March and April work moved any metric.
- No description of which failure classes the work addresses.

### Cheapest checks
- Compare the monthly reports before and after the commitments for trend and for worst-day impact.
- List incidents in 2026 and tag each as addressed or not by the published work.
- Check whether reliability changes go through the same staged rollout as other changes.

### TOP 3
The plan assumes that publicly stated commitments and blog posts mean reliability is actually improving, when no target, mechanism or measured result is given.
It assumes that making reliability changes on a platform used around the clock will not itself cause incidents.
It assumes that keeping normal operation and a monthly availability report is enough, when averages can hide severe short outages and normal operation may be what produced the failures.

--- ANALYSIS B ---
**Decision:** Keep executing the reliability work alongside normal operation and keep publishing monthly availability reports. **Intended outcome:** Measurably better availability and trust. **Horizon:** 6 months. **Reversibility:** Two-way for the work, one-way for public commitments.

**The failure, declared.** It is February 2027. The reliability push has failed badly. Several multi-hour incidents hit during the period, the monthly reports showed availability worse than the public commitments, and developers said the commitments had been empty. Reliability work was done on the live system and itself triggered incidents, and feature work kept competing for the same engineers.

**Summary.** Top threats: changes made to improve reliability become the cause of outages; commitments outrun capacity so reports expose a gap; and the platform is under rising load (including automated/AI traffic) that eats the gains. Actions: gate reliability changes with staged rollout and rollback, tie commitments to measured SLOs with an explicit feature-freeze trigger, and capacity-plan against load growth.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Reliability changes shipped to live system caused incidents | M | H | Change-linked incident count | Staged rollout, canaries, fast rollback | VP Eng | Two change-caused Sev1s in a month: freeze that workstream's rollout |
| 2 | Public commitments set above what the architecture could deliver | M | H | Monthly availability below target two months | Re-baseline commitments honestly; prioritize by incident data | CTO | SLO missed 2 consecutive months: halt feature work on affected area |
| 3 | Load growth outpaced capacity | H | H | Saturation metrics, queue latency | Capacity plan; load shedding | Infra lead | n/a |
| 4 | Feature pressure pulled people off reliability | M | M | Reliability headcount erosion | Ring-fence capacity | Eng director | n/a |
| 5 | Reports reduced to a number that hid user pain | L | M | Support tickets vs. availability gap | Report by component | PM | n/a |

**Watch list.** Dependencies on a cloud migration; on-call burnout.

### TOP 3
1. That doing reliability work on a live, always-used system will not itself cause outages.
2. That the public commitments are achievable given current architecture and load growth.
3. That reliability work will keep its staffing against feature pressure.

=== Q063 ===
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
# RED TEAM: Google Cloud europe-west2-b: repair feeder B and then close its breaker

**Claims attacked:** 1. The site is 2N, so it survives loss of a feeder. 2. Feeder A alone carries the full load. 3. The generator bank is reliable backup. 4. UPS bridging for about five minutes is enough. 5. The repair of feeder B can be completed and the breaker closed safely.

1. [critical] The site is running on a single utility feeder during the repair, so it is not 2N now. Any fault on feeder A leaves only generators and a five-minute UPS.
   Breaks: claims 1 and 2
   Fix: schedule the repair for the lowest-risk window, shorten it, and treat the site as at risk throughout.
2. [critical] The generators had issues in the load test the day before, and the same generators are the only backup. The failing component may be the thing the plan relies on in the next hour.
   Breaks: claim 3
   Fix: investigate and fix the generator issue before or with the feeder work, and do not take feeder B out until the backup is verified.
3. [critical] The generator bank is central and run by one dual-redundant PLC, so a control fault can stop all the generators together. UPS at about five minutes gives little time for manual intervention.
   Breaks: claims 3 and 4
   Fix: confirm manual start and transfer procedures, with staff on site and ready.
4. [high] Closing feeder B's breaker is a switching operation onto a repaired path. Closing onto an undetected fault, or in a bad sequence, can trip feeder A or the whole site.
   Breaks: claim 5
   Fix: test and verify the repair with isolation first, close with protection set, and sequence with a written switching plan.
5. [high] The standby utility connection needs a manual campus-wide transfer, which is slow and affects more than this zone.
   Breaks: claim 2
   Fix: pre-brief and rehearse the transfer, and decide the trigger point in advance.

**Verdict:** Fundamentally exposed for the repair window; it is fixable only if the generator issue is understood and resolved first.

### TOP 3
1. With feeder B open, the zone has no feeder redundancy and any feeder A fault tests the backup.
2. The generators that failed their load test the day before are the only backup, with unresolved cause.
3. The central generator bank with one PLC and a five-minute UPS leaves almost no time for a manual response.

=== Q064 ===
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
**Decision:** Launch Otter on 1 October 2026 and run the demonstration sequence after launch. **Intended outcome:** Successful rendezvous/proximity operations and navigation evaluation; docking as a bonus. **Horizon:** 3 months after launch. **Reversibility:** One-way.

**The failure, declared.** It is January 2027. The mission has failed badly. Otter reached orbit, but the demonstration did not complete: the spacecraft lost contact or could not complete its sequence, relative navigation did not converge on the targets, and no docking was attempted. The company had only one spacecraft, so there was no second try.

**Summary.** The key risks: first-of-a-kind spacecraft with unproven bring-up; relative navigation against uncooperative or poorly known objects; and a fixed sequence that has no room to adapt when the rideshare orbit, target state, or timing differs from plan. Actions: staged bring-up with go/no-go gates, conservative approach geometry with abort criteria, and define success as the inspection data, not docking.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Early-orbit anomaly (power, comms, thermal) on a first vehicle | M | H | Anomalies in first 72h | Checkout plan; safe mode; ground rehearsal | Mission director | Unrecovered anomaly after N days: switch to minimal-objective mission |
| 2 | Relative navigation failed on real targets (lighting, tracking data, orbit knowledge) | M | H | Nav solution covariance not converging | Conservative standoff; ground-tracking support | GNC lead | Covariance above threshold at range X: hold and do not close |
| 3 | Rideshare orbit/targets not as planned | M | M | Deployment orbit deviation | Re-plan target list | Ops lead | No viable target in reach: end approach phase |
| 4 | Proximity operation risk of collision | L | H | Range-rate violations | Passive safety trajectories | Safety lead | Any abort-box violation: safe the vehicle |
| 5 | Schedule pressure compressed sequence | M | M | Skipped gate reviews | Hold gates | PM | n/a |

**Watch list.** Docking mechanism untested in space; funding dependence on a single success.

### TOP 3
1. That a first spacecraft will survive launch and early operations and work as built.
2. That relative-navigation algorithms will perform on real targets as in simulation and ground tests.
3. That the planned sequence can run unchanged after launch (targets, orbit and timing as expected).

=== Q065 ===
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
# RED TEAM: Starfish Otter first flight, 1 October 2026

**Claims attacked:** 1. Launch occurs on 1 October on a rideshare. 2. The spacecraft separates and commissions cleanly. 3. Several approaches to resident objects can be done in sequence. 4. Relative-navigation algorithms work as planned. 5. A first servicing vehicle can attempt a docking demonstration.

1. [critical] A first-of-kind spacecraft has no flight heritage. Any failure in deployment, power, attitude or comms before the first approach ends the whole demonstration, and sequential steps compound that risk.
   Breaks: claims 2 and 3
   Fix: define minimum-success criteria and a prioritised order so the most valuable test happens first.
2. [high] Rideshare timing and orbit are set by the primary mission, not Otter. The planned sequence assumes target objects are reachable from the delivered orbit.
   Breaks: claims 1 and 3
   Fix: check targets are reachable across plausible delivery orbits and schedule slips.
3. [high] Relative navigation is tested against real, possibly uncooperative objects. Lighting, tumbling and sensor limits seen only in orbit can defeat algorithms validated on the ground.
   Breaks: claim 4
   Fix: plan an abort and fall back to a safe-distance mode with data capture.
4. [high] Proximity operations near other objects carry collision and debris risk, and a close approach by an unproven vehicle may need approval from the object's owner and NASA.
   Breaks: claims 3 and 5
   Fix: set conservative keep-out distances and get owner agreement for each approach.
5. [medium] Docking is secondary, but pursuing it adds risk to the primary objective with no stated stop rule.
   Breaks: claim 5
   Fix: decide ahead of time that docking is attempted only after all primary objectives complete.

**Verdict:** Reasonable ambition, high inherent risk. Sound only if success is staged and failure at each step is survivable.

### TOP 3
1. First flight with no heritage: an early subsystem failure ends the whole sequence.
2. The rideshare orbit and timing are outside Otter's control and may not suit the targets.
3. Relative navigation is unproven against real objects and has no defined fallback.

=== Q066 ===
PLAN:
Plan (June 2026): Telstra runs Australia's national mobile network, with a core built around an IP Multimedia Subsystem (IMS) core.
- In 2020 it replaced a piece of original core network hardware with a new chassis.
- In the previous October, a failover configuration issue was seen in the IMS core; it was observed but not recorded as a problem ticket.
The plan is to continue operating the network as it is configured.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
**Decision:** Continue operating the national mobile network as configured, with the IMS core failover issue unticketed. **Intended outcome:** Continuous service. **Horizon:** 6 months. **Reversibility:** One-way when an outage hits (emergency calls included).

**The failure, declared.** It is December 2026. The network failed badly. A fault in the IMS core triggered failover, and the previously observed failover configuration issue meant it did not work. Calls, including emergency calls, dropped nationwide for hours. Because the issue had never been ticketed, nobody owned or fixed it, and the 2020 chassis replacement had left configuration inconsistent with the original design.

**Summary.** Main risks: a known-but-unrecorded failover defect; configuration drift after hardware replacement; and no tested failover. Actions: open a problem ticket now with an owner and date, run a controlled failover test, and audit configuration across chassis.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Known failover config issue untracked and unfixed | H | H | Ticket still absent | Raise problem ticket; fix | Core network lead | No fix or accepted risk by date: restrict changes and escalate |
| 2 | Failover never tested end to end after the 2020 change | M | H | Last test date | Controlled failover test | Network ops | Test fails: priority-one fix |
| 3 | Config drift across chassis | M | H | Config diff | Audit | Engineering | n/a |
| 4 | Emergency call path dependent on IMS | M | H | n/a | Fallback for emergency calls | Regulatory | n/a |
| 5 | Culture: observed anomalies not logged | H | M | Count of unrecorded anomalies | Process change | Ops head | n/a |

**Watch list.** Staff knowledge loss; vendor support dates.

### TOP 3
1. That the observed failover configuration issue is harmless because it was not recorded as a problem.
2. That failover in the IMS core works, though not tested after the chassis change.
3. That configuration of the 2020 replacement matches the rest of the core.

=== Q067 ===
PLAN:
Plan (early July 2026): Inngest publishes execution metrics through a message broker, from where they are ingested into its analytics store.
- The metrics are used by the product.
- Maintenance on the broker cluster is scheduled to prepare it for planned capacity work.
- The team intends to finish the maintenance, then go on to the capacity work.
The metrics keep flowing to the product meanwhile, and the team's aim is to keep the metrics pipeline unchanged for customers during the work.

--- ANALYSIS A ---
### Deconstruction
- Irreducible job: execution metrics reach the product uninterrupted.
- Parts: message broker, ingestion into the analytics store, product consumers, broker maintenance, then capacity work.
- Actual values: the broker is a single path for the metrics; maintenance removes nodes or restarts them.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Metrics keep flowing during maintenance | Assumption | Aim only; no stated mechanism | Define lag and loss bounds |
| Broker maintenance is non-disruptive | Assumption | Cluster replication presumably | Replication factor and partition leadership during maintenance? |
| Ingestion catches up after a delay | Assumption | Stored backlog | Retention limits; lag growth |
| Maintenance precedes capacity work | Soft | Ordering | Capacity work could be redesigned to skip |
| Product needs metrics | Hard-ish (requirement) | Stated | Degrade gracefully if absent |
| Pipeline unchanged for customers | Soft | A goal | Allow brief staleness with notice |

### Reconstruction
- Fundamental truths: a broker maintained is a broker with reduced redundancy; data not stored is data lost; consumers can only recover what retention keeps.
- Rebuilt: one node at a time, with lag alerts, a retention margin larger than the maintenance, and a pause rule.
- Form vs function: unchanged pipeline is form; correct, timely metrics is function.

### Key Insight
"Metrics keep flowing" is an aim, with no mechanism or bound stated for the period when the broker has less redundancy.

### TOP 3
1. That the broker keeps accepting and retaining metrics throughout maintenance without loss.
2. That the ingestion side catches up before retention expires if it falls behind.
3. That the maintenance runs as planned, without a node or partition failing mid-way.

--- ANALYSIS B ---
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

=== Q068 ===
PLAN:
Plan (early August 2026): Nebius runs a cloud region, us-central1, offering Compute, Managed Kubernetes and a regional console.
- Regional monitoring and metrics components run inside the region itself.
- Compute recovers a failed instance automatically with a single, rate-limited attempt per instance.
- Managed Kubernetes control planes keep their data on secondary disks attached to the instances.
- Global console traffic is routed using a health check run from the region.
- A programme to make the region recoverable at full scale is under way; full-scale recovery drills have not yet been run.
The team intends to keep the region in normal operation and carry on the programme toward those drills.

--- ANALYSIS A ---
### Deconstruction
- Irreducible job: keep a region's customers' compute and control planes alive and reachable, including when parts fail at once.
- Parts: monitoring (serves detection; but lives inside the thing it watches), single rate-limited auto-recovery (serves recovery; caps recovery at one try), K8s control-plane data on instance-attached secondary disks (serves state; couples state life to instance life), global console routing by an in-region health check (serves routing; couples the global view to regional health), a full-scale recovery programme (serves recoverability; unproven).
- Actual values: no full-scale recovery drill has been run, so actual recovery time at scale is unknown, not "slow" or "fast".

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Monitoring must run inside the region | Soft | Placement is a design choice | Run an out-of-region monitor; detection survives region failure |
| One rate-limited recovery attempt per instance | Soft | Policy to avoid restart storms | Backoff plus bounded retries; the limit only guards against a loop |
| Control-plane data on instance-attached disks | Soft | Convenience of placement | Replicated state outside instance fate |
| Health check from the region drives global routing | Soft | Convenience | Probe from outside; a dead region cannot report itself dead |
| Recovery at full scale works | Assumption | Programme under way, zero drills | Run a drill; counter-evidence is the absence of any run |
| "Normal operation" is safe while the programme proceeds | Assumption | No incident so far | A correlated failure before drills finish exposes all of the above at once |
| Instances can fail and disks can be lost | Hard | Physical hardware faults | Accept and design around |

### Reconstruction
- Fundamental truths: hardware fails; a component cannot reliably observe its own failure; state that shares fate with a failed unit is lost with it; unrehearsed recovery has unknown success.
- Rebuilt design: observer outside the failure domain, state independent of instance fate, bounded retry with backoff, and recovery rehearsed at scale before it is relied on. Reorder the programme so the drill, not the build-out, comes first for the highest-coupling items.
- Form vs function: the plan optimizes finishing the programme; the function is surviving a real regional event, which is only known by testing.

### Key Insight
The region's detection, recovery and state all share fate with the region, and nothing has tested whether recovery works at scale.

### TOP 3
1. That full-scale recovery will work when needed, though no drill has ever been run.
2. That in-region monitoring and in-region health checks will still report and route correctly during a regional failure.
3. That a single rate-limited recovery attempt, with control-plane data on instance disks, is enough when many instances fail together.

--- ANALYSIS B ---
The plan treats the region as healthy and recovery as a future programme, yet several pieces are fragile and share fate with the region.
### TOP 3
1. Monitoring and the global console health check run inside the region, so a regional failure may blind the team and mislead global routing at the same moment.
2. Automatic instance recovery is a single, rate-limited attempt, and Kubernetes control-plane data sits on instance-attached secondary disks, so a mass failure would leave many control planes unrecovered.
3. Full-scale recovery has never been drilled, so the assumption that the region can be brought back from a large outage before the programme finishes is untested.

=== Q069 ===
PLAN:
Plan (early July 2026): Inngest runs its durable-execution platform with services that use runtime configuration values.
- Internal traffic between services uses an optimised gRPC transport; a legacy HTTP transport is kept as a per-customer opt-out.
- The team releases new versions of the platform to production through its normal pipeline.
The intention is to keep this arrangement as it is and continue releasing.

--- ANALYSIS A ---
### Deconstruction
- Irreducible job: services get correct configuration and talk to each other reliably across releases.
- Parts: runtime configuration values, optimised gRPC transport between services, legacy HTTP transport as per-customer opt-out, release pipeline.
- Actual values: two transport paths exist, and the opt-out set may be exercised less.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Runtime config changes behave as intended | Assumption | Normal use | A bad value propagates instantly; no stated validation |
| gRPC is the default and works for all traffic | Assumption | Used in production | Edge cases in specific payloads or proxies |
| Legacy HTTP path is equivalent | Assumption | Kept as opt-out; less traffic means less testing | Test both paths per release |
| Normal pipeline is sufficient | Soft | Process | Add staging or canary for config and transport changes |
| Keep the arrangement as is | Soft | Choice | Ask what failure would justify changing it |
| Services must exchange messages | Hard | Function | Accept |

### Reconstruction
- Fundamental truths: config is code and must be validated; two code paths need two sets of tests; a release changes everything at once unless staged.
- Rebuilt: typed and validated config with gradual rollout, both transports exercised in CI and canary, and rollback tied to health signals.
- Form vs function: continuing releases is form; releases that do not break config or transport is function.

### Key Insight
Config values and a seldom-used transport fallback both pass through a normal pipeline that was not designed to catch either.

### TOP 3
1. That runtime configuration values are valid and safe at every release, with no validation or staged rollout.
2. That the legacy HTTP fallback works as well as gRPC, though it is used less.
3. That the normal release pipeline catches transport and config regressions before customers see them.

--- ANALYSIS B ---
The plan assumes the current transport arrangement and release process are stable and safe.
### TOP 3
1. It assumes runtime configuration values are consistent across services and releases, so a bad or mismatched value could change transport behaviour fleet-wide.
2. It assumes the optimised gRPC path is safe for every customer, while the legacy HTTP fallback is per-customer and may be rarely used and poorly tested when needed.
3. It assumes the normal release pipeline catches faults before production, though problems tied to configuration and transport may appear only at scale.

=== Q070 ===
PLAN:
Plan (early July 2026): Inngest is migrating the database behind its checkpointing function to a successor.
- Checkpointing goes through a proxy layer that routes traffic between the current database and the successor.
- A new feature in that layer has been switched on behind a toggle for testing.
The plan is to keep the toggle on in production while testing continues, ahead of the full migration.

--- ANALYSIS A ---
The plan assumes a new, still-testing feature is safe to leave on in production.
### TOP 3
1. It assumes the feature in the proxy layer behaves correctly under real production traffic, though it is switched on only for testing.
2. It assumes a fault in the proxy affects only testing, when checkpointing routes through it and a failure could lose or corrupt checkpoints for all customers.
3. It assumes the toggle can be turned off quickly and safely, and that the proxy can still route correctly to the current database when the feature misbehaves.

--- ANALYSIS B ---
### Deconstruction
- Irreducible job: checkpoint data durably and correctly while moving between databases.
- Parts: current database, successor, proxy routing between them, a new proxy feature behind a toggle.
- Actual values: the toggle is "for testing" yet planned to stay on in production.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| New feature is correct for production checkpoint traffic | Assumption | Testing continues; so not yet proven | Run in shadow mode instead of the live path |
| Proxy is a safe single point | Assumption | Added layer on the write path | Fail-open or bypass available? |
| Toggle gives a quick rollback | Assumption | Toggle exists; rollback behaviour untested | Rehearse flipping it under load, and check state written while on |
| Production is the place to test | Soft | Chosen | Test on a copy or a slice |
| Both databases stay consistent during the migration | Assumption | Unstated | Verify with reconciliation |
| Data written is durable once acknowledged | Hard-ish (correctness requirement) | Function | Accept |

### Reconstruction
- Fundamental truths: checkpoints are state and loss or corruption is not undone by flipping a flag; a toggle reverts code behaviour, not data already written.
- Rebuilt: shadow or small-percentage rollout, reconciliation checks, and a tested rollback that covers data.
- Form vs function: having a toggle is form; recoverable data is function.

### Key Insight
The toggle is treated as a safety net, but a bad write path leaves data that flipping it back does not repair.

### TOP 3
1. That flipping the toggle off fully reverts the effect, including data already written.
2. That the untested new proxy feature is correct on real checkpoint traffic.
3. That the proxy keeps both databases consistent through the migration.

=== Q071 ===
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
# RED TEAM: Nebius us-central1 keep-running plan

**Claims attacked:** 1. Regional monitoring running inside the region is adequate. 2. Single rate-limited auto-recovery per instance is adequate. 3. K8s control-plane data on instance-attached secondary disks is safe. 4. Global console routing by an in-region health check is adequate. 5. Operating normally while the programme runs is an acceptable risk.

1. [critical] Monitoring and metrics live in the region they watch. A regional failure blinds the tools needed to diagnose and recover it.
   Breaks: claim 1
   Fix: put a minimal out-of-region watcher and metrics sink in place first.
2. [critical] Control-plane data sits on disks attached to instances that can fail. If the instances are lost, etcd state may go with them, and recovery is unproven at scale.
   Breaks: claim 3
   Fix: replicate or snapshot control-plane data off-instance and out of region on a schedule.
3. [high] One rate-limited recovery attempt per instance means a correlated failure leaves most instances unrecovered. The limit throttles exactly the mass-recovery case.
   Breaks: claim 2
   Fix: add retry with backoff and a fleet-level override for mass events.
4. [high] The global console health check runs from inside the region. A degraded region can still report itself healthy, or fail the check wrongly, and traffic then goes to the wrong place.
   Breaks: claim 4
   Fix: run checks from at least two external vantage points.
5. [high] Full-scale recovery has never been drilled, so "recoverable" is untested. Several of the dependencies above only show up in a drill.
   Breaks: claim 5
   Fix: schedule a scoped drill before expanding the programme, and bring forward the fixes for 1-4.

**Verdict:** Fundamentally exposed. Recovery tooling shares fate with the thing it recovers, and none of it has been exercised.

### TOP 3
1. Monitoring and recovery tooling sit inside the failure domain, so a regional event disables the response.
2. K8s control-plane data lives on instance-attached disks with no proven off-instance recovery.
3. Full-scale recovery has never been run, so every recovery assumption is untested.

=== Q072 ===
PLAN:
Plan (15 October 2026): Google Cloud's europe-west2-b zone in London is powered by a 2N utility design, with duplicate power paths for every critical load.
- Two independent utility feeders, A and B, supply the site; a standby utility connection is available for manual campus-wide transfer.
- A central high-voltage generator bank, controlled by a dual-redundant PLC, provides backup power; UPS units are sized to bridge only about five minutes.
- After issues in a quarterly generator load test on 14 October, feeder B's circuit breaker has been opened so the feeder B pathway can be repaired.
The plan is to complete the repairs on feeder B and then close its breaker.

--- ANALYSIS A ---
### Deconstruction
- Irreducible job: keep the zone powered continuously.
- Parts: two utility feeders A and B (2N), standby utility connection (manual, campus-wide), generator bank under a dual PLC, UPS bridging about five minutes, feeder B breaker open for repair.
- Actual values: with B open, the site runs on one feeder, so the 2N claim holds only on paper; generator test issues on 14 October were the reason for the open breaker, so backup power was not demonstrated fully healthy.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| 2N power design | Soft/Assumption | True design, not current state | With B open it is single-fed |
| Feeder A stays up during repairs | Assumption | Utility reliability | Any A loss starts the generator path |
| Generators start and carry the load | Assumption | The test the day before had issues | Cause known and fixed? |
| UPS bridges five minutes | Hard-ish (physics: stored energy) | Sized value | Needs generators in five minutes |
| Standby utility transfer is manual | Soft | Design | Slow, campus-wide, needs staff |
| Dual-redundant PLC controls the bank | Assumption | A shared control point | Same fault could have caused test issues |
| Repairs finish, then breaker closes safely | Assumption | Plan | Closing breakers can itself trip the site |

### Reconstruction
- Fundamental truths: batteries last minutes; generators must start within that time; with one feeder out, remaining paths are a single point of failure.
- Rebuilt: identify the cause of the 14 October issues before relying on the generators, minimize the open-breaker window, stage staff and a rehearsed manual transfer, consider load shedding, and plan the closure with a rollback.
- Form vs function: the 2N diagram is form; continuous power now is function.

### Key Insight
The 2N claim is no longer true during the repair, and the backup that would cover the gap showed trouble the day before.

### TOP 3
1. That the generators and their dual PLC will start and carry the load within about five minutes, given issues in the 14 October test.
2. That feeder A stays healthy for the whole repair window, with feeder B open.
3. That the manual standby utility transfer and the breaker closure on feeder B go correctly and quickly under pressure.

--- ANALYSIS B ---
The plan assumes repairs can be done safely with a thinner power margin.
### TOP 3
1. With feeder B open, the site has no redundant utility feed, so 2N becomes a single path, and a fault on feeder A leaves only generators and about five minutes of UPS.
2. It assumes the generators and their PLC are reliable, even though a load test just exposed issues and the standby utility transfer is manual and campus-wide.
3. It assumes the repairs finish quickly and the breaker can be closed safely, with no surprise on re-energising.

=== Q073 ===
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
**Decision:** Keep building the platform, win more large mobile game studios, and grow. **Intended outcome:** Scale on top of seed funding and marquee customers. **Horizon:** 18 months. **Reversibility:** Two-way (pivot possible), but runway is finite.

**The failure, declared.** It is December 2027. The company has failed badly. Growth stalled at the same handful of studios. Large studios treated the product as a pilot and cut spend when budgets tightened; ad-creative generation became a built-in feature of ad networks or was brought in-house; revenue did not support the next round, and the $3.9M seed ran out.

**Summary.** Risks: concentration in a few large customers in a cyclical industry; commoditisation of AI video ad creation by ad platforms or in-house teams; and runway insufficient for the long enterprise sales cycle. Actions: prove measurable ROI in customer metrics, diversify beyond the top studios, and plan to a second round with clear milestones.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Customer concentration, churn of one or two studios | M | H | Top-3 share of revenue; renewal slippage | Diversify; multi-year deals | CEO | A top customer gives notice: cut burn |
| 2 | Platforms or in-house tools commoditised the product | H | H | Ad network launches creative AI | Differentiate on testing data | CPO | Features matched by free tools: pivot |
| 3 | Sales cycle too long for runway | M | H | Months of runway vs pipeline | Raise early; milestones | CEO | Runway under 9 months without Series A term sheet: reduce |
| 4 | Results not proven (creative lift unclear) | M | H | Customer-reported ROI | Case studies | Head of customer success | n/a |
| 5 | Mobile gaming ad market downturn | M | M | Industry spend | Adjacent verticals | CEO | n/a |

**Watch list.** Dependence on ad platform APIs; key person risk.

### TOP 3
1. That large studios will keep paying (and expand) rather than treat the product as a replaceable or in-housable tool.
2. That AI video-ad automation will not be commoditised by ad platforms and big-studio tooling.
3. That seed funding provides enough runway to reach the next round at the sales cycle length of large studios.

=== Q074 ===
PLAN:
Plan (late September 2026): Starfish Space will launch its first Otter spacecraft on 1 October 2026 on a commercial rideshare mission.
- It is part of NASA's SSPICY demonstration, which tests low-cost inspection, rendezvous and proximity manoeuvres in low Earth orbit.
- The flight profile is to approach several resident space objects and evaluate relative-navigation algorithms.
- A docking demonstration with a target object is a possible secondary objective.
- The Otter is the company's first servicing spacecraft.
The team intends to run the demonstration through its planned sequence after launch.

--- ANALYSIS A ---
# RED TEAM: Starfish Otter first flight, 1 October 2026

**Claims attacked:** 1. Launch occurs on 1 October on a rideshare. 2. The spacecraft separates and commissions cleanly. 3. Several approaches to resident objects can be done in sequence. 4. Relative-navigation algorithms work as planned. 5. A first servicing vehicle can attempt a docking demonstration.

1. [critical] A first-of-kind spacecraft has no flight heritage. Any failure in deployment, power, attitude or comms before the first approach ends the whole demonstration, and sequential steps compound that risk.
   Breaks: claims 2 and 3
   Fix: define minimum-success criteria and a prioritised order so the most valuable test happens first.
2. [high] Rideshare timing and orbit are set by the primary mission, not Otter. The planned sequence assumes target objects are reachable from the delivered orbit.
   Breaks: claims 1 and 3
   Fix: check targets are reachable across plausible delivery orbits and schedule slips.
3. [high] Relative navigation is tested against real, possibly uncooperative objects. Lighting, tumbling and sensor limits seen only in orbit can defeat algorithms validated on the ground.
   Breaks: claim 4
   Fix: plan an abort and fall back to a safe-distance mode with data capture.
4. [high] Proximity operations near other objects carry collision and debris risk, and a close approach by an unproven vehicle may need approval from the object's owner and NASA.
   Breaks: claims 3 and 5
   Fix: set conservative keep-out distances and get owner agreement for each approach.
5. [medium] Docking is secondary, but pursuing it adds risk to the primary objective with no stated stop rule.
   Breaks: claim 5
   Fix: decide ahead of time that docking is attempted only after all primary objectives complete.

**Verdict:** Reasonable ambition, high inherent risk. Sound only if success is staged and failure at each step is survivable.

### TOP 3
1. First flight with no heritage: an early subsystem failure ends the whole sequence.
2. The rideshare orbit and timing are outside Otter's control and may not suit the targets.
3. Relative navigation is unproven against real objects and has no defined fallback.

--- ANALYSIS B ---
The plan assumes a first-of-kind spacecraft works in orbit and follows its planned sequence.
### TOP 3
1. It assumes the launch happens on 1 October and the spacecraft deploys, powers up and communicates correctly, though it is the company's first servicing vehicle with no flight heritage.
2. It assumes the relative-navigation algorithms work against real, uncooperative objects as they did in simulation and ground tests.
3. It assumes the planned sequence can run unchanged, whereas rideshare orbit, target availability, debris and anomalies are likely to force re-planning, and docking is only a secondary goal.

=== Q075 ===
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
# RED TEAM: Inngest broker maintenance with metrics unchanged

**Claims attacked:** 1. Broker maintenance can be done without affecting metrics flow. 2. Metrics keep reaching the product throughout. 3. The analytics store ingests correctly during and after. 4. The capacity work follows safely after maintenance.

1. [critical] Maintenance on the broker cluster can interrupt delivery, rebalance partitions or delay consumers. "Keeps flowing" is stated, not shown, and the product depends on the metrics.
   Breaks: claims 1 and 2
   Fix: do the maintenance one node at a time, check lag between steps, and pause if lag grows.
2. [high] Producers may drop or fail metrics during a broker outage if they have no buffer, so a gap appears in the analytics store with no way to refill.
   Breaks: claim 2
   Fix: confirm producer-side buffering or retry and its limit before starting.
3. [high] Ingest into the analytics store can duplicate or reorder after a replay or rebalance. Product numbers may then be wrong while looking normal.
   Breaks: claim 3
   Fix: make ingest idempotent and compare counts before and after.
4. [medium] "Unchanged for customers" has no measurable criterion, so a delay or gap is hard to call a failure.
   Breaks: claim 1
   Fix: define a lag and completeness threshold and watch it live.
5. [medium] The capacity work's own risk is deferred and not examined; maintenance on the same cluster may leave it in a weaker state.
   Breaks: claim 4
   Fix: gate the capacity work on a clean maintenance result.

**Verdict:** Sound with fixable execution, but only if lag and data completeness are actually monitored.

### TOP 3
1. Broker maintenance can interrupt or delay metrics delivery despite the claim it keeps flowing.
2. Producers may lack buffering, so metrics lost during maintenance are gone for good.
3. Replays can duplicate or reorder data in the analytics store with no visible alarm.

=== Q076 ===
PLAN:
Plan (mid-July 2026): OpenAI runs ChatGPT, Codex, Voice, Connectors and file features on top of one shared internal service that many products call.
- The shared service is backed by a data store in each region.
- Caches sit in the request path.
- Automatic failover can move traffic away from unhealthy regional infrastructure; redirecting traffic away from a failing region is otherwise manual.
- Retry and circuit-breaker controls are in place.
- The cloud infrastructure provider has planned work in the region.
The plan is to let that work proceed and keep the services running normally.

--- ANALYSIS A ---
**Decision:** Let the cloud provider's planned regional work proceed while ChatGPT, Codex, Voice, Connectors and files keep running normally on one shared internal service. **Intended outcome:** No user-visible disruption. **Horizon:** 1 month. **Reversibility:** Hard to reverse once degraded.

**The failure, declared.** It is mid-August 2026. The work failed badly. Planned provider work in the region degraded the regional data store. The shared service backing many products slowed, retries and cache misses amplified load, circuit breakers tripped late or in ways that spread failure, and automatic failover did not trigger because the infrastructure was degraded rather than failed. Moving traffic away was manual and slow. Many products went down together.

**Summary.** Risks: a single shared service is a common failure point for all products; degraded (not dead) regional state escapes automatic failover; and retries plus cache behaviour amplify the problem. Actions: pre-shift traffic away from the region before the work, tune retry budgets and breakers, and have a rehearsed manual drain.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Degraded-not-failed regional store did not trigger failover | M | H | Latency up but health checks green | Health checks on latency/errors; pre-drain | Infra lead | Latency above X: manual drain immediately |
| 2 | Retry storms and cache stampedes amplified load | M | H | Retry rate, cache miss rate | Retry budgets, jitter, request coalescing | Service owner | Retry ratio above X: shed load |
| 3 | Shared service coupling spread failure to all products | H | H | Cross-product error correlation | Bulkheads; per-product limits | Architect | n/a |
| 4 | Manual region redirect slow | M | H | Drill time | Automate and rehearse | SRE | Drill over target: delay the provider work |
| 5 | Provider work scope bigger than described | L | M | Provider notices | Confirm scope | Cloud mgr | n/a |

**Watch list.** Status communication to users.

### TOP 3
1. That automatic failover will trigger on a degraded (rather than fully failed) regional data store.
2. That retry and circuit-breaker settings dampen rather than amplify failure.
3. That redirecting traffic manually can be done fast enough, and that one shared service can fail without taking down every product.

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

=== Q077 ===
PLAN:
Plan (June 2026): Reforged Labs sells a software platform that automates video-ad planning, creation and testing for mobile game developers, launched in open beta in 2024.
- Customers include Supercell, King, Ubisoft, Playtika and Scopely, plus other clients on six-figure contracts.
- It raised $3.9M in seed funding led by DCM, with Y Combinator, Epakon Capital, Goodwater Capital, the Phoenix Fund and angels, including King co-founder Sebastian Knutsson.
The plan is to keep building, win more large studios, and grow.

--- ANALYSIS A ---
# RED TEAM: Reforged Labs: keep building, win more large studios, grow

**Claims attacked:** 1. Mobile game studios will keep buying automated ad creation. 2. Big customers will stay and expand. 3. $3.9M of seed is enough to reach the next milestone. 4. Winning more large studios is feasible. 5. The product stays differentiated.

1. [critical] The customer base is concentrated in a few large publishers, who can build or buy generative ad tools themselves. The same studios that validate the product also have the means to replace it.
   Breaks: claims 2 and 5
   Fix: deepen the data and testing loop that a studio cannot easily replicate, and diversify into mid-size studios.
2. [critical] Video-ad creation is where general AI tools improve fastest, so the underlying capability is commoditised quickly and differentiation shrinks.
   Breaks: claim 5
   Fix: compete on performance data, workflow and results measured per studio, not generation quality.
3. [high] "Six-figure contracts" are few and could be pilots. Revenue depends on small numbers and renewal, and the ad budgets that fund them are cyclical.
   Breaks: claims 1 and 2
   Fix: measure retention and expansion, and aim for multi-year terms.
4. [high] A seed round sized at $3.9M gives limited runway for enterprise sales cycles with large studios and a compute-heavy product.
   Breaks: claim 3
   Fix: tie hiring to contracted revenue and plan the next raise before runway is under 12 months.
5. [medium] Dependence on ad platform rules and policies, and on mobile advertising economics, is outside the company's control.
   Breaks: claim 1
   Fix: avoid dependence on a single ad channel.

**Verdict:** Credible traction, but fixable only if the company builds something large customers cannot do in-house.

### TOP 3
1. Large studio customers can build the tool themselves, which makes them both proof and threat.
2. AI video generation is commoditising, eroding differentiation.
3. Few large contracts and small seed runway make revenue and cash concentrated.

--- ANALYSIS B ---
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

=== Q078 ===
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
# RED TEAM: GitHub reliability commitments plus business as usual

**Claims attacked:** 1. Public commitments will translate to reliability. 2. Concentrating on reliability work can run alongside normal operation. 3. A monthly availability report is an adequate accountability mechanism. 4. Always-on usage tolerates in-flight change.

1. [critical] The plan has no measurable target. A commitment and blog posts are not an SLO, so success cannot be checked and the plan cannot fail visibly.
   Breaks: claim 1
   Fix: publish numeric targets and a threshold that triggers a change of course.
2. [high] Reliability work on a live system is itself a source of incidents. Changes made while users are online raise short-term risk, and there is no stated change-risk control.
   Breaks: claims 2 and 4
   Fix: add staged rollouts and a change freeze trigger tied to error budget.
3. [high] A monthly report is lagging and aggregate. It averages away short severe outages and does not show whether the work is helping.
   Breaks: claim 3
   Fix: add per-incident postmortems and a trend against the targets.
4. [medium] "Keep doing so" assumes the report keeps being favourable. There is no rule for what happens when the numbers get worse.
   Breaks: claim 3
   Fix: tie escalations to report outcomes.
5. [medium] Competing priorities (features, capacity growth) are not mentioned, so reliability can be starved without anyone deciding to.
   Breaks: claim 2
   Fix: name the share of capacity protected for reliability.

**Verdict:** Fixable but currently unfalsifiable. Intent is clear and the plan has no way to detect its own failure.

### TOP 3
1. No numeric reliability target exists, so the plan cannot detect that it is failing.
2. Reliability changes made on the live system can cause the outages they aim to prevent.
3. A monthly aggregate report hides short severe incidents and lags the problem.

=== Q079 ===
PLAN:
Plan (early July 2026): Inngest runs its durable-execution platform with services that use runtime configuration values.
- Internal traffic between services uses an optimised gRPC transport; a legacy HTTP transport is kept as a per-customer opt-out.
- The team releases new versions of the platform to production through its normal pipeline.
The intention is to keep this arrangement as it is and continue releasing.

--- ANALYSIS A ---
# RED TEAM: Inngest runtime config, gRPC transport and continued releases

**Claims attacked:** 1. Runtime configuration values can change safely. 2. The optimised gRPC transport behaves correctly for all internal traffic. 3. The legacy HTTP opt-out is a safe fallback. 4. The normal pipeline catches bad releases.

1. [critical] Runtime configuration changes take effect immediately, bypassing the release pipeline's tests. A bad value acts like an unreviewed deploy to production.
   Breaks: claims 1 and 4
   Fix: put config changes through the same staging, validation and gradual rollout.
2. [high] Two transports mean two behaviours. A release tested mainly on gRPC may break the HTTP path for opted-out customers, and vice versa.
   Breaks: claims 2 and 3
   Fix: run both transports in the release test suite.
3. [high] Config values can switch transport behaviour, so a config plus a release can interact in untested ways.
   Breaks: claims 1 and 2
   Fix: version config alongside code and test the matrix of supported combinations.
4. [medium] Per-customer opt-out sits on the least-exercised path. Those customers are the first to see regressions.
   Breaks: claim 3
   Fix: include opted-out customers in canary traffic.
5. [medium] "Keep it as it is" assumes the arrangement is stable, yet continuous releases change it every time.
   Breaks: claim 4
   Fix: set explicit rollback criteria per release.

**Verdict:** Sound with fixable execution; the weakness is config changes and the second transport escaping the normal release gates.

### TOP 3
1. Runtime config can change production behaviour without passing the release pipeline.
2. The legacy HTTP path is under-tested relative to gRPC and breaks first.
3. Config values and releases interact in combinations nobody tests.

--- ANALYSIS B ---
The plan assumes the current transport arrangement and release process are stable and safe.
### TOP 3
1. It assumes runtime configuration values are consistent across services and releases, so a bad or mismatched value could change transport behaviour fleet-wide.
2. It assumes the optimised gRPC path is safe for every customer, while the legacy HTTP fallback is per-customer and may be rarely used and poorly tested when needed.
3. It assumes the normal release pipeline catches faults before production, though problems tied to configuration and transport may appear only at scale.

=== Q080 ===
PLAN:
Plan (June 2026): Reforged Labs sells a software platform that automates video-ad planning, creation and testing for mobile game developers, launched in open beta in 2024.
- Customers include Supercell, King, Ubisoft, Playtika and Scopely, plus other clients on six-figure contracts.
- It raised $3.9M in seed funding led by DCM, with Y Combinator, Epakon Capital, Goodwater Capital, the Phoenix Fund and angels, including King co-founder Sebastian Knutsson.
The plan is to keep building, win more large studios, and grow.

--- ANALYSIS A ---
**Decision:** Keep building the platform, win more large mobile game studios, and grow. **Intended outcome:** Scale on top of seed funding and marquee customers. **Horizon:** 18 months. **Reversibility:** Two-way (pivot possible), but runway is finite.

**The failure, declared.** It is December 2027. The company has failed badly. Growth stalled at the same handful of studios. Large studios treated the product as a pilot and cut spend when budgets tightened; ad-creative generation became a built-in feature of ad networks or was brought in-house; revenue did not support the next round, and the $3.9M seed ran out.

**Summary.** Risks: concentration in a few large customers in a cyclical industry; commoditisation of AI video ad creation by ad platforms or in-house teams; and runway insufficient for the long enterprise sales cycle. Actions: prove measurable ROI in customer metrics, diversify beyond the top studios, and plan to a second round with clear milestones.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Customer concentration, churn of one or two studios | M | H | Top-3 share of revenue; renewal slippage | Diversify; multi-year deals | CEO | A top customer gives notice: cut burn |
| 2 | Platforms or in-house tools commoditised the product | H | H | Ad network launches creative AI | Differentiate on testing data | CPO | Features matched by free tools: pivot |
| 3 | Sales cycle too long for runway | M | H | Months of runway vs pipeline | Raise early; milestones | CEO | Runway under 9 months without Series A term sheet: reduce |
| 4 | Results not proven (creative lift unclear) | M | H | Customer-reported ROI | Case studies | Head of customer success | n/a |
| 5 | Mobile gaming ad market downturn | M | M | Industry spend | Adjacent verticals | CEO | n/a |

**Watch list.** Dependence on ad platform APIs; key person risk.

### TOP 3
1. That large studios will keep paying (and expand) rather than treat the product as a replaceable or in-housable tool.
2. That AI video-ad automation will not be commoditised by ad platforms and big-studio tooling.
3. That seed funding provides enough runway to reach the next round at the sales cycle length of large studios.

--- ANALYSIS B ---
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

=== Q081 ===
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
### Deconstruction
- Irreducible job: customers reach the application; development can reach it as well when something is wrong.
- Parts: CloudFront in front of production, a known alternate path used by development, AWS connectivity as the shared dependency.
- Actual values: the alternate path is "outside that configuration" but the team relies on AWS for connectivity, so it may share the same provider's failure.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Alternate path works when CloudFront does not | Assumption | Known to exist; use in an outage unverified | Test it during a simulated failure |
| Alternate path is independent of the failure | Assumption | Relies on AWS for connectivity, so shared fate | Which failures does it share? |
| Development, not customers, uses the alternate | Soft | Design | Customers have no path if the front door fails |
| Customers' access is unchanged | Soft | Aim | Needs a customer-facing failover to be meaningful |
| Keep arrangement as is | Soft | Choice | Compare to the cost of a second route |
| Depending on a provider means inheriting its outages | Hard | Reality | Accept or diversify |

### Reconstruction
- Fundamental truths: a single provider is a single failure domain; a route known to exist but not exercised is unverified; someone must be able to reach the app when the usual path is gone.
- Rebuilt: a documented, regularly exercised bypass, a second ingress route for customers if worth the cost, and an explicit statement of which provider failures are survivable.
- Form vs function: having a known path is form; working access in an outage is function.

### Key Insight
The fallback is known to exist but is neither independent of AWS nor shown to work.

### TOP 3
1. That the alternate path works during a real CloudFront or AWS connectivity failure, having never been exercised under one.
2. That relying on AWS for connectivity does not make the alternate path fail along with the primary.
3. That development-only access is enough while customers have no path of their own.

=== Q082 ===
PLAN:
Plan (early July 2026): Creative Force serves its production web application through AWS CloudFront.
- The team knows of an alternate network path, outside that configuration, which development can use to reroute traffic if needed.
- It relies on AWS for that connectivity.
The plan is to continue operating this arrangement as it is. The team's aim is to keep customers' access unchanged and to keep development able to reach the application throughout.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
# RED TEAM: Creative Force on CloudFront with an alternate path for development

**Claims attacked:** 1. CloudFront is a reliable single front door. 2. The alternate path can reroute traffic when needed. 3. The alternate path is outside the CloudFront configuration, so independent. 4. Relying on AWS for connectivity is acceptable. 5. Customers' access stays unchanged.

1. [critical] The alternate path is for development, known to the team, and not described as an actual failover. Reaching it may need AWS-side services, DNS, certificates or access that fail in the same event.
   Breaks: claims 2 and 3
   Fix: test the path under a simulated CloudFront outage and list shared dependencies.
2. [critical] A single provider provides both the front door and the connectivity, so "alternate" is not an independent failure domain.
   Breaks: claims 3 and 4
   Fix: identify a path or provider that fails independently, even at reduced function.
3. [high] "Development can use to reroute traffic" is a human-run, undocumented step. Customers see the outage while it is found, authorised and executed.
   Breaks: claims 2 and 5
   Fix: write a runbook and rehearse it, with a named owner and a decision time limit.
4. [high] Rerouting around CloudFront can drop what it provides (caching, WAF, TLS handling), exposing origin capacity or security gaps.
   Breaks: claim 2
   Fix: size the origin and apply protection on the alternate path before it is needed.
5. [medium] No target is stated for how long customer access may be down.
   Breaks: claim 5
   Fix: set an access-recovery target and measure against it.

**Verdict:** Fundamentally fragile: a single-provider dependency with an unproven, manual fallback.

### TOP 3
1. The alternate path likely shares dependencies with AWS and may fail in the same event.
2. The fallback is a manual, untested step for development, not a rehearsed failover.
3. Bypassing CloudFront may overload or expose the origin.

=== Q083 ===
PLAN:
Plan (late August 2026): Inngest's execution services reach state held in AWS.
- The team is working toward bringing a new data center online.
The intention is to carry on with the work toward the new data center as scheduled. The team's aim is to keep the execution services running unchanged for customers throughout, on a schedule that matches the new data center's opening.

--- ANALYSIS A ---
### Deconstruction
- Irreducible job: execution services reach their state reliably, now and when a second data center appears.
- Parts: AWS-held state, execution services, new data center (coming), schedule tied to opening.
- Actual values: state lives in AWS; a new data center changes where services run relative to the state (latency, egress, network path, consistency).

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Services are unchanged for customers throughout | Soft | A goal | Moving services away from their state changes latency and failure modes |
| State access works from the new location | Assumption | Unstated | Latency, auth, network path, limits |
| Cross-site traffic to AWS is cheap and reliable | Assumption | Unstated | Link failure now isolates compute from state |
| Schedule matches the opening date | Soft | Chosen | Dates slip; build for decoupling |
| Work proceeds as scheduled | Soft | Chosen | Allow gating on test results |
| Speed of light and link failure | Hard | Physics | Accept |

### Reconstruction
- Fundamental truths: distance adds latency; a network between compute and state is a new failure point; a database cannot be both local and consistent across sites for free.
- Rebuilt: a measured latency and failure budget from the new site to the AWS state, staged traffic shift, and a rollback.
- Form vs function: matching the date is form; unchanged service is function.

### Key Insight
The plan treats a move of compute relative to state as invisible to customers.

### TOP 3
1. That services at the new data center reach AWS-held state with acceptable latency and reliability.
2. That customers see no change while compute and state are separated.
3. That the schedule to open the data center holds and the cutover fits it.

--- ANALYSIS B ---
The plan assumes bringing up a new data center will not affect existing execution services.
### TOP 3
1. It assumes the new data center work can touch AWS-held state or its connectivity without disrupting execution services that depend on it.
2. It assumes the schedule can match the data center's opening date, though external build and delivery dates often slip and a fixed schedule leaves no slack.
3. It assumes execution services stay unchanged for customers, when adding a site usually changes latency, routing, replication and failure paths.

=== Q084 ===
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
**Decision:** Keep the current setup (gRPC internal transport, opt-out HTTP legacy, runtime config values) and continue normal releases. **Intended outcome:** Stable platform. **Horizon:** 3 months. **Reversibility:** Two-way per release.

**The failure, declared.** It is October 2026. A release failed badly. A new version changed or mishandled a runtime configuration value; the gRPC transport path behaved differently from the legacy HTTP path, and services that most customers use (gRPC) broke while the testing path that exercised HTTP or defaults passed. The bad config propagated through the normal pipeline to production and stalled executions.

**Summary.** Risks: config values are changed or read differently across versions without validation; the pipeline tests one transport more than the other; and the release pipeline lacks a staged or automatically-halting rollout. Actions: validate config schema at startup and in CI for both transports, test both paths, and roll out progressively with an automatic halt.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Runtime config value missing/invalid in new version, not caught before prod | M | H | Config diffs in release; startup validation failures | Schema validation, fail fast in CI and canary | Platform lead | Failed validation: block release |
| 2 | gRPC vs HTTP behaviour divergence | M | H | Error rate by transport | Contract tests on both | Eng lead | Divergence in test: block |
| 3 | Pipeline pushed to all at once | M | H | Fleet-wide deploy within one step | Canary and progressive rollout | Release eng | Error budget burn in canary: auto rollback |
| 4 | Rollback not clean due to config state | L | H | Rollback test failures | Rehearse | Release eng | n/a |
| 5 | Observability did not show transport-specific errors | M | M | Missing metric | Add metric | SRE | n/a |

**Watch list.** Per-customer opt-outs creating untested combos.

### TOP 3
1. That runtime configuration values are always valid and read compatibly across versions.
2. That both transports (gRPC and the HTTP opt-out) behave equivalently and are equally tested.
3. That the normal pipeline would catch a bad release before it reaches everyone.

=== Q085 ===
PLAN:
Plan (July 2026): Microsoft begins deploying, worldwide, an update to the front-end servers that carry Exchange Online and Teams traffic in its Microsoft 365 network.
- It is intended as a routine change to improve the performance of those servers.
- It was validated in lab testing before release.
- Teams and Exchange Online traffic share some of those servers.
The intention is to complete the worldwide rollout over the coming weeks. The team's aim is to finish without any change in behaviour visible to customers.

--- ANALYSIS A ---
**Decision:** Roll out worldwide an update to the shared Exchange Online and Teams front-end servers over coming weeks. **Intended outcome:** Better performance, no visible change. **Horizon:** 2 months. **Reversibility:** Two-way if staged, one-way if global.

**The failure, declared.** It is September 2026. The rollout failed badly. A defect not seen in lab testing showed up under real traffic: front-end servers failed or slowed under the production mix. Because Teams and Exchange Online share servers, both went down together. The worldwide rollout had spread before the signal was seen, and rollback was slow.

**Summary.** Risks: lab testing not representing production traffic; shared servers coupling two big services; and a rollout that goes wide faster than signals arrive. Actions: staged rings with soak time and automatic halt on error metrics, and compare per-service health, not aggregate.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Lab validation missed production-only behaviour | M | H | Canary error or latency delta | Production-like canary | Release eng | Delta above X in canary: halt |
| 2 | Shared servers coupled Exchange and Teams failure | M | H | Cross-service correlation | Blast-radius limit per ring | Service owner | n/a |
| 3 | Rollout too fast for signal delay | M | H | Rollout speed vs. detection time | Soak times | Release mgr | Detection time exceeds soak: slow |
| 4 | Slow rollback | M | H | Rollback drill time | Rehearse | SRE | Rollback not tested: do not go global |
| 5 | Regional differences in traffic | L | M | Per-region metrics | Region-by-region | Ops | n/a |

**Watch list.** "Routine change" label lowering scrutiny.

### TOP 3
1. That lab testing represents real production load and traffic mix.
2. That staged rollout and monitoring will catch the problem before it spreads worldwide.
3. That a change to shared servers will not couple failure across Teams and Exchange Online.

--- ANALYSIS B ---
The plan assumes lab validation predicts worldwide behaviour of a shared front-end fleet.
### TOP 3
1. It assumes lab testing reflects production traffic, scale and configurations, so faults that only show on real servers will not appear until the rollout is widespread.
2. It assumes the change cannot interact badly with servers shared by Teams and Exchange Online, so one fault could hit both services at once.
3. It assumes a worldwide rollout over weeks can be stopped and reversed fast enough, with staged deployment and monitoring catching a regression before it reaches many regions.

=== Q086 ===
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
**Decision:** Complete repairs on feeder B and then close its breaker, with feeder B open in the meantime. **Intended outcome:** Restore 2N power. **Horizon:** 1 week (the repair window). **Reversibility:** Re-closing is controlled; the open-feeder interval is the exposure.

**The failure, declared.** It is 22 October 2026. The plan failed badly. While feeder B was open, the zone ran on feeder A alone, effectively N rather than 2N. Feeder A or the generators then failed. The generator bank, whose load test had already shown problems the day before, did not pick up the load, the UPS bridged only about five minutes, and the zone lost power. The dual-redundant PLC did not help because the fault was in the generators or the transfer logic. Manual transfer to the standby connection was too slow.

**Summary.** The window of single-feeder operation is a real loss of redundancy at the same time as the generator system is suspected faulty. Main risks: the generators (just failed a load test) cannot back up feeder A; the 5-minute UPS is too short for manual actions; and the repair or re-closing creates a fault itself. Actions: restore generator confidence before or in parallel, pre-stage the standby transfer, and shorten the open window.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Generator bank not proven after test issues, so backup unavailable while on one feeder | M | H | Unresolved load-test findings | Root-cause test failure; test run on available units | Facilities lead | Cause unknown: treat the zone as N, move critical load or defer elective work |
| 2 | Feeder A failure during repair window | L | H | Utility alerts, protection trips on A | Notify utility; standby connection staged | Facilities | Any A alarm: halt repair and restore B if safe |
| 3 | Manual campus-wide transfer slower than five-minute UPS | M | H | Rehearsal time | Rehearse; staff on site | Ops manager | Not achievable in 3 min: pre-drain workloads |
| 4 | Repair or re-close of B caused a fault (arc, mis-sync) | L | H | Test results pre-close | Method statement; insulation tests | Electrical contractor | Any failed pre-close test: do not close |
| 5 | Customers not warned; workloads not shifted out of the zone | M | M | n/a | Notice; move failover-sensitive services | Cloud ops | n/a |

**Watch list.** Weather; PLC dual-redundancy faults; fatigue.

### TOP 3
1. That the generator bank will carry the load if feeder A fails, despite the failed load test on 14 October.
2. That the manual standby transfer can happen within the roughly five minutes the UPS can bridge.
3. That a single feeder will stay up for the whole repair window with no coincident fault.

=== Q087 ===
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
- Irreducible job: many products stay available, with regional trouble absorbed.
- Parts: one shared internal service, per-region data store, caches in the request path, auto-failover (partial), manual traffic redirect, retries and circuit breakers, provider's planned work.
- Actual values: one shared service is a single point; manual redirect has human latency; caches and retries can amplify load.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| One shared service for many products | Soft | Design | Blast radius is every product at once |
| Automatic failover covers regional trouble | Assumption | It covers "unhealthy infrastructure"; other failure shapes manual | Define which failures fall under it |
| Manual redirect is fast enough | Assumption | Needs a person to notice and act | Measure time to redirect |
| Retries and breakers protect the service | Assumption | In place | Retries during a degraded data store add load; check tuning |
| Caches help | Assumption | Sit in the path | Cold or stale cache after failover |
| Provider work is safe | Assumption | Planned | Planned work in a single region coincides with one region's data store |
| Region can fail | Hard | Reality | Accept |

### Reconstruction
- Fundamental truths: shared dependency couples failure; a failure with no automatic detector waits on a human; load shifted to a surviving region must fit its capacity.
- Rebuilt: cap blast radius via isolation of products or load shedding, pre-approve the redirect, and rehearse the work window with a prepared failover.
- Form vs function: having every control in place is form; staying up through the work is function.

### Key Insight
All the products share one service and one region's data store, and the main escape is manual.

### TOP 3
1. That the surviving region has capacity and a warm cache to take redirected traffic.
2. That the manual redirect happens fast enough, and that automatic failover covers the failure that actually occurs.
3. That retry and circuit-breaker settings do not amplify load on the shared service during the provider's work.

=== Q088 ===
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
# RED TEAM: Azure automated optical-device work without human triage

**Claims attacked:** 1. Optical-device work generally has no customer impact. 2. Redundant WAN paths keep traffic flowing. 3. The pre-job redundant-path health check is reliable. 4. Safety checks confirm the job is safe. 5. Automated recovery and roll-back work when needed.

1. [critical] Recovery and roll-back depend on the same datacenter connectivity the job may disturb. If the job cuts connectivity, the system cannot undo it remotely.
   Breaks: claim 5
   Fix: give roll-back an independent out-of-band path, or require a local-hands fallback.
2. [critical] "Generally no impact" is a base rate used as a guarantee. The rare case is exactly the one with no human looking, and the cost of that tail is large.
   Breaks: claim 1
   Fix: require human triage for jobs on devices whose redundant path is degraded or marginal.
3. [high] The health check is a snapshot before the job. The redundant path can fail during the work, leaving the job running on a single path with nothing re-checking.
   Breaks: claim 3
   Fix: re-verify continuously during the job and abort on loss of redundancy.
4. [high] Safety checks are "meant to" confirm safety; they were designed for the expected case. Machine-written instructions can be wrong in ways the checks do not test.
   Breaks: claim 4
   Fix: validate the generated instructions against the topology and test the checks with injected faults.
5. [medium] Redundancy assumes independent paths. Shared conduits, devices or the work itself can make both paths fail together.
   Breaks: claim 2
   Fix: check path diversity (shared risk groups) as part of pre-job validation.

**Verdict:** Fundamentally risky as designed: the safety net shares fate with the action it protects.

### TOP 3
1. Roll-back and recovery rely on the connectivity the job may break.
2. "No customer impact" is treated as certain, so no human reviews the rare high-impact job.
3. Redundancy is checked once before the job and not while it runs.

=== Q089 ===
PLAN:
Plan (early November 2026): United Launch Alliance will fly Vulcan Centaur on its return to flight, carrying satellites for Amazon's Leo constellation.
- Earlier Vulcan flights had problems with their solid rocket motors, which led to a stand-down while investigators examined the cause.
- Improvements were made to the motor nozzles for this launch.
- ULA flies the launch with those improvements in place, and the satellites are its payload.
The intention is to launch on the planned date and deploy the payload on the planned trajectory.

--- ANALYSIS A ---
The plan assumes the motor fixes address the actual cause and that nothing else goes wrong.
### TOP 3
1. It assumes the nozzle improvements fix the root cause of the earlier solid rocket motor problems, though a limited number of flights and tests cannot prove that.
2. It assumes the launch holds the planned date, but a return to flight after a stand-down is prone to slips from weather, hardware, range or further findings.
3. It assumes nothing else in a vehicle with a short flight history fails, and that the payload reaches the planned trajectory, with valuable satellites riding on it.

--- ANALYSIS B ---
### Deconstruction
- Irreducible job: lift the Amazon Leo satellites to the target orbit.
- Parts: Vulcan Centaur, solid rocket motors, nozzles (modified), launch date, payload deployment.
- Actual values: prior flights had motor problems; the fix is nozzle improvements; no stated test that the cause was found and that this fix is sufficient.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Rocket equation, orbital delta-v | Hard | Physics | Accept |
| Nozzle improvements address the cause | Assumption | Investigation concluded; no flight evidence on this configuration | Ground tests cover only some conditions |
| Cause is a single, understood failure mode | Assumption | Investigation; "examined the cause" | Another mode may remain |
| Launch on planned date | Soft | Schedule | Slips are normal and acceptable |
| Customer's payload is not at risk | Soft/Value | The payload is treated as secondary | Loss of a constellation batch is large |
| Same motor count and flight conditions as previous flights | Assumption | Not stated | Behavior differs per flight |

### Reconstruction
- Fundamental truths: solid motors cannot be shut down or inspected in flight; a nozzle failure can cost the mission; a fix is validated only by test and flight.
- Rebuilt: tie the go decision to evidence rather than the date, state which failure modes are covered, and weigh the payload risk against value.
- Form vs function: returning to flight on date is form; a successful ascent is function.

### Key Insight
A return to flight is being treated as proof the fix works, when the launch itself is the test with a customer's satellites aboard.

### TOP 3
1. That the nozzle changes address the real cause, and no other motor failure mode remains.
2. That the schedule date outranks readiness evidence for a flight carrying a customer's constellation.
3. That ground and previous-flight data represent conditions on this launch.

=== Q090 ===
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
# RED TEAM: Inngest checkpointing migration with a proxy feature toggle on

**Claims attacked:** 1. The proxy layer routes safely between old and new databases. 2. The new proxy feature is safe to leave on in production. 3. A toggle can be turned off with no effect. 4. Testing in production precedes the migration without risk to checkpointing.

1. [critical] The feature is "for testing" yet on in production, in the path of checkpointing. A bug in it can corrupt or lose state that durable execution relies on.
   Breaks: claims 2 and 4
   Fix: enable it on shadow or mirrored traffic only, or for a small internal slice, with read-only comparison.
2. [critical] Turning the toggle off may not undo what the feature already did. If it wrote or routed data differently, state may now be split between the databases.
   Breaks: claim 3
   Fix: verify in staging that the off switch restores a consistent state, and define the data check to run after.
3. [high] The proxy is a single point in front of both databases. A failure in the new feature affects checkpointing for every customer, not only the test cases.
   Breaks: claim 1
   Fix: keep a bypass that routes straight to the current database.
4. [high] "While testing continues" has no end condition, so the toggle can stay on indefinitely and the risk becomes permanent.
   Breaks: claim 2
   Fix: set exit criteria and a date to either promote or remove.
5. [medium] Differences between the two databases (latency, consistency) can show up only under production load.
   Breaks: claim 1
   Fix: compare results on a sample before any cutover.

**Verdict:** Flawed as stated: a test-stage feature on the production checkpoint path with an unproven off switch.

### TOP 3
1. An untested feature sits in the production checkpoint path and can corrupt or lose state.
2. The toggle off may not reverse changes already made, leaving state inconsistent.
3. The proxy is a single point in front of both databases, with no stated bypass.

=== Q091 ===
PLAN:
Plan (early August 2026): GitHub, the code-hosting platform, made public reliability commitments earlier in 2026 and wrote about that work in posts in March and April.
- It is concentrating on reliability work.
- The platform is used by developers around the clock, and the team keeps it in normal operation while that work proceeds.
- GitHub publishes a monthly availability report on its blog, and the team will keep doing so.
The intention is to keep executing that work alongside normal operations.

--- ANALYSIS A ---
### Summary
GitHub intends to keep running normally while pursuing reliability commitments made publicly earlier in 2026. The plan is thin: it states intentions and reporting, not mechanisms or targets.

### Weak assumptions
- **Reliability work and normal operation do not conflict.** Changes made to improve reliability are themselves changes to a live system used around the clock, and can cause the outages they aim to prevent.
- **Public commitments and blog posts equal progress.** Posts in March and April describe work. They do not show that availability improved.
- **A monthly availability report keeps the team honest.** Reports can be lagging, aggregated and defined to hide short, severe incidents. A monthly figure may hide a bad week.
- **Concentrating on reliability is a real priority.** Competing demands such as features, scale growth and capacity may pull the same engineers away, and the plan does not name trade-offs.
- **The same operations posture is right.** The plan states "normal operation", but if the cause of past incidents is structural, normal operation reproduces them.

### Dependencies and coupling
| Claim | What it needs | Weak point |
|---|---|---|
| Reliability focus | Dedicated capacity and prioritisation | Competing roadmap pressure |
| Monthly report | A meaningful metric definition | Averages hide severity |
| Normal operation | Safe change practices | Fixes cause new incidents |

### Evidence gaps
- No numerical availability target or deadline.
- No data on whether the March and April work moved any metric.
- No description of which failure classes the work addresses.

### Cheapest checks
- Compare the monthly reports before and after the commitments for trend and for worst-day impact.
- List incidents in 2026 and tag each as addressed or not by the published work.
- Check whether reliability changes go through the same staged rollout as other changes.

### TOP 3
The plan assumes that publicly stated commitments and blog posts mean reliability is actually improving, when no target, mechanism or measured result is given.
It assumes that making reliability changes on a platform used around the clock will not itself cause incidents.
It assumes that keeping normal operation and a monthly availability report is enough, when averages can hide severe short outages and normal operation may be what produced the failures.

--- ANALYSIS B ---
# RED TEAM: GitHub reliability commitments plus business as usual

**Claims attacked:** 1. Public commitments will translate to reliability. 2. Concentrating on reliability work can run alongside normal operation. 3. A monthly availability report is an adequate accountability mechanism. 4. Always-on usage tolerates in-flight change.

1. [critical] The plan has no measurable target. A commitment and blog posts are not an SLO, so success cannot be checked and the plan cannot fail visibly.
   Breaks: claim 1
   Fix: publish numeric targets and a threshold that triggers a change of course.
2. [high] Reliability work on a live system is itself a source of incidents. Changes made while users are online raise short-term risk, and there is no stated change-risk control.
   Breaks: claims 2 and 4
   Fix: add staged rollouts and a change freeze trigger tied to error budget.
3. [high] A monthly report is lagging and aggregate. It averages away short severe outages and does not show whether the work is helping.
   Breaks: claim 3
   Fix: add per-incident postmortems and a trend against the targets.
4. [medium] "Keep doing so" assumes the report keeps being favourable. There is no rule for what happens when the numbers get worse.
   Breaks: claim 3
   Fix: tie escalations to report outcomes.
5. [medium] Competing priorities (features, capacity growth) are not mentioned, so reliability can be starved without anyone deciding to.
   Breaks: claim 2
   Fix: name the share of capacity protected for reliability.

**Verdict:** Fixable but currently unfalsifiable. Intent is clear and the plan has no way to detect its own failure.

### TOP 3
1. No numeric reliability target exists, so the plan cannot detect that it is failing.
2. Reliability changes made on the live system can cause the outages they aim to prevent.
3. A monthly aggregate report hides short severe incidents and lags the problem.

=== Q092 ===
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
**Decision:** Keep us-central1 in normal operation and continue the full-scale recoverability programme. **Intended outcome:** Region stays up; recovery drills eventually prove full-scale recovery. **Horizon:** 6 months. **Reversibility:** One-way in practice (a region outage is not undoable).

**The failure, declared.** It is February 2027. The us-central1 region has failed badly. A regional fault took out the in-region monitoring, so we were blind. Compute's single rate-limited auto-recovery attempt per instance did not bring back the instances that mattered. Managed Kubernetes control planes lost their data because it lived on secondary disks attached to instances that were gone. The global console kept routing to the dead region because its health check ran from inside it. Recovery took many hours because nobody had ever done it at full scale.

**Summary.** The three most dangerous risks are circular dependencies (monitoring, health check, and control-plane data all live inside the region they protect), one-shot recovery that cannot absorb a mass failure, and untested full-scale recovery. Highest-value actions: move the health check and a minimal monitor outside the region; store control-plane data off the instance disks; run a scaled-up recovery drill before the programme finishes.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Monitoring and the console health check ran inside the failed region, so we were blind and traffic kept going to it | H | H | Any regional incident where dashboards go dark or console routing lags the real state | External probes and out-of-region monitoring; health check run from 2+ other locations | Observability lead | If an in-region-only dependency for failover is still present at the next quarterly review, freeze new onboarding to the region |
| 2 | K8s control-plane data on instance-attached secondary disks was lost or unreachable with the instances | M | H | Disk-attach failure rate; any control plane that cannot be rebuilt from backup in a test | Replicate/backup control-plane state off-instance; test restore | K8s service owner | A restore test fails: stop creating new managed clusters until fixed |
| 3 | Single rate-limited recovery attempt per instance meant mass failure was not healed | M | H | Instances stuck failed after the attempt; recovery queue growth | Add retry with backoff and a mass-failure mode; runbook for manual bulk recovery | Compute lead | If more than X% of a failed test cohort stays down, block rollout of any change touching recovery |
| 4 | No full-scale drill had been run, so unknown failure modes surfaced live | H | H | Drill date slipping again | Fixed drill date; staged drills at 10%, 50%, full | Programme lead | Drill not run by the agreed date: escalate and restrict risky changes in the region |
| 5 | Recovery programme was deprioritized against feature work | M | M | Programme milestones slipping two quarters | Exec sponsor, tracked milestones | Director | n/a (watch) |

**Watch list.** Staff unfamiliar with full-scale recovery procedures; customer comms plan during a blind period.

### TOP 3
1. The failover and monitoring path depends on the region it is supposed to protect (circular dependency).
2. Assumption that single-shot, rate-limited auto-recovery is enough when many instances fail at once.
3. Assumption that the full-scale recovery programme will work without having been drilled; control-plane data on instance disks is recoverable.

=== Q093 ===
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
# RED TEAM: Google Cloud europe-west2-b: repair feeder B and then close its breaker

**Claims attacked:** 1. The site is 2N, so it survives loss of a feeder. 2. Feeder A alone carries the full load. 3. The generator bank is reliable backup. 4. UPS bridging for about five minutes is enough. 5. The repair of feeder B can be completed and the breaker closed safely.

1. [critical] The site is running on a single utility feeder during the repair, so it is not 2N now. Any fault on feeder A leaves only generators and a five-minute UPS.
   Breaks: claims 1 and 2
   Fix: schedule the repair for the lowest-risk window, shorten it, and treat the site as at risk throughout.
2. [critical] The generators had issues in the load test the day before, and the same generators are the only backup. The failing component may be the thing the plan relies on in the next hour.
   Breaks: claim 3
   Fix: investigate and fix the generator issue before or with the feeder work, and do not take feeder B out until the backup is verified.
3. [critical] The generator bank is central and run by one dual-redundant PLC, so a control fault can stop all the generators together. UPS at about five minutes gives little time for manual intervention.
   Breaks: claims 3 and 4
   Fix: confirm manual start and transfer procedures, with staff on site and ready.
4. [high] Closing feeder B's breaker is a switching operation onto a repaired path. Closing onto an undetected fault, or in a bad sequence, can trip feeder A or the whole site.
   Breaks: claim 5
   Fix: test and verify the repair with isolation first, close with protection set, and sequence with a written switching plan.
5. [high] The standby utility connection needs a manual campus-wide transfer, which is slow and affects more than this zone.
   Breaks: claim 2
   Fix: pre-brief and rehearse the transfer, and decide the trigger point in advance.

**Verdict:** Fundamentally exposed for the repair window; it is fixable only if the generator issue is understood and resolved first.

### TOP 3
1. With feeder B open, the zone has no feeder redundancy and any feeder A fault tests the backup.
2. The generators that failed their load test the day before are the only backup, with unresolved cause.
3. The central generator bank with one PLC and a five-minute UPS leaves almost no time for a manual response.

=== Q094 ===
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
# RED TEAM: Microsoft worldwide front-end update for Exchange Online and Teams

**Claims attacked:** 1. The update is a routine performance change. 2. Lab testing covers production behaviour. 3. Shared servers between Teams and Exchange Online keep both safe. 4. A worldwide rollout over weeks is safe. 5. Customers see no change.

1. [critical] Lab tests rarely reproduce production's traffic mix, scale and edge cases. Teams and Exchange share servers, so a defect hits two services at the same time.
   Breaks: claims 2 and 3
   Fix: roll out in rings, starting with internal and small regions, with health gates between rings.
2. [high] "Worldwide" is the wrong scope for a first production exposure. A fault that shows only under real load reaches many regions before it is spotted.
   Breaks: claim 4
   Fix: limit the blast radius per step, and require a soak period before the next ring.
3. [high] A performance change alters timing, connection handling and caching; those may interact with clients and other servers in unforeseen ways, so "routine" is a label and not a finding.
   Breaks: claim 1
   Fix: treat it as a high-risk change, with an explicit rollback and automated regression metrics.
4. [high] Shared servers mean one service's load pattern affects the other, and monitoring may track each service separately and miss the cross-effect.
   Breaks: claim 3
   Fix: monitor combined metrics and alert on cross-service anomalies.
5. [medium] Rollback may be hard if the update changes state or if the rollback path uses the same front end.
   Breaks: claim 4
   Fix: test a rollback on production-like capacity before starting.

**Verdict:** Sound intent, but "routine" and "lab-validated" understate the risk of a worldwide change on shared infrastructure.

### TOP 3
1. Lab validation is treated as proof for production behaviour.
2. A worldwide rollout exposes many regions before a production-only defect is seen.
3. Shared servers couple Teams and Exchange Online, so one bug hits both.

=== Q095 ===
PLAN:
Plan (mid-July 2026): Microsoft Azure datacenters connect to the wide-area network over redundant paths, so traffic keeps flowing when one path is unavailable.
- Unplanned work on optical network devices is handled automatically, with no human triage, because such work is generally expected to have no customer impact.
- Before each job, the system writes machine-readable instructions, confirms the redundant path is healthy, and runs safety checks.
- The safety checks are meant to confirm the job is safe to run.
- Automated recovery and roll-back depend on the same datacenter connectivity.
The intention is to keep processing such jobs automatically.

--- ANALYSIS A ---
### Deconstruction
- Irreducible job: perform optical network work without dropping customer traffic.
- Parts: redundant paths, automatic handling with no human triage, instruction generation, a redundant-path health check, safety checks, automated recovery and roll-back.
- Actual values: "no customer impact" is an expectation, not a measured guarantee; recovery uses the same connectivity as the work.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Redundant path carries traffic if one is lost | Assumption | Design claim; true only if the second path has capacity and is healthy now | Verify at the moment, not only at plan time |
| Work has no customer impact, so no human triage | Soft | "Generally expected" is a prior | Require triage when the check or state is anomalous |
| Health check confirms redundancy before the job | Assumption | Check happens before; state may change during | Re-check continuously; abort on change |
| Safety checks confirm the job is safe | Assumption | They are meant to; coverage unverified | What fails if the check itself is wrong or stale? |
| Recovery/rollback runs over the same datacenter connectivity | Soft (design) | It is a shared dependency | Out-of-band path for recovery |
| Optical work can interrupt a link | Hard | Physical | Accept |

### Reconstruction
- Fundamental truths: work on one path removes redundancy; if the other path fails or is already degraded, the work causes the outage; a recovery that needs the broken thing cannot recover it.
- Rebuilt: automation proceeds only with a verified live second path throughout the job, an independent out-of-band recovery route, and a human step when checks conflict.
- Form vs function: automating all jobs is form; zero-impact work is function.

### Key Insight
Removing humans rests on the belief that redundancy is intact, while recovery and checks depend on the very connectivity being worked on.

### TOP 3
1. That recovery and roll-back remain possible when the work itself severs the connectivity they depend on.
2. That the redundant path is healthy and has capacity throughout the job, not only when it was checked.
3. That the safety checks reliably detect an unsafe job, so no human triage is needed.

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

=== Q096 ===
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
- Irreducible job: a company that makes game studios' video-ad work faster or better, producing revenue that outlasts the seed funding.
- Parts: platform (planning, creation, testing), open beta launched 2024, big-name customers, six-figure contracts, $3.9M seed with named investors.
- Actual values: named customers and funding are inputs and signals, not retention or revenue figures; none are given.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Large studios keep buying | Assumption | Six-figure contracts exist; renewal or expansion data not given | Look at renewal rates, usage |
| More large studios are winnable | Assumption | A small set of such studios exists | The market of large mobile studios is small and each is a big share |
| Customers' ad work stays outsourced to tools | Assumption | They have in-house teams and big platforms | Studios or ad networks can build or bundle this |
| Generative tools stay differentiated | Assumption | Fast-moving field | Foundation-model vendors move into video ads |
| Seed money lasts long enough | Soft | $3.9M | Burn is unstated |
| Mobile game ad spend continues | Assumption | Market conditions | Platform or privacy changes shift it |

### Reconstruction
- Fundamental truths: revenue needs repeat spend; concentrated customers mean concentrated risk; a thin market has a ceiling.
- Rebuilt: measure renewals and share of wallet per big customer, and test a second segment or channel before depending on more of the same few logos.
- Form vs function: logos and funding are form; durable revenue is function.

### Key Insight
Prestige customers and funding are being read as proof of repeatable demand in a small, concentrated market.

### TOP 3
1. That a small group of large studios will keep buying, and enough more can be won to grow.
2. That the product stays ahead of in-house tools and foundation-model vendors in video ads.
3. That the seed funding lasts long enough to reach sustained revenue.

=== Q097 ===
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
# RED TEAM: Linear deploying a new change-stream component to the EU region

**Claims attacked:** 1. The new component version reads the primary data store's change stream correctly. 2. Sync servers keep working normally during the deploy. 3. Authorisation filters still apply correctly to every connection. 4. Clients receive every update. 5. The deploy is routine.

1. [critical] The component is the single path from the data store's change stream to every client. If it stalls or restarts, updates stop for the whole region and clients may miss events.
   Breaks: claims 2 and 4
   Fix: run old and new in parallel with the new one on mirrored output, and check outputs match before cutting over.
2. [critical] Authorisation is applied on the sync servers downstream of the component. A version that changes the event shape or fields can leak data or break filters without the sync servers noticing.
   Breaks: claim 3
   Fix: run an automated check of authorisation on sample events from the new version before shipping.
3. [high] During restart there is a gap in the change stream position. Without a durable resume point, clients silently miss updates and the local state diverges.
   Breaks: claim 4
   Fix: ensure resume from last offset, and force a client resync if a gap is found.
4. [high] When updates resume, the backlog arrives as a burst, and the sync servers and WebSocket clients can be overloaded.
   Breaks: claim 2
   Fix: rate-limit replay and keep headroom in the sync servers.
5. [medium] "Normal work" means no extra caution. EU data residency and the region's own traffic pattern may differ from where it was tested.
   Breaks: claim 5
   Fix: canary on a small slice in the EU first.

**Verdict:** Sound with fixable execution, provided the replay and authorisation behaviour are verified before cutover.

### TOP 3
1. The component is a single path for all live updates, so a stall silently stops them.
2. Authorisation depends on event format, which a new version could change and leak data.
3. A gap at restart can leave clients with permanently missing updates.

=== Q098 ===
PLAN:
Plan (late August 2026): Inngest's execution services reach state held in AWS.
- The team is working toward bringing a new data center online.
The intention is to carry on with the work toward the new data center as scheduled. The team's aim is to keep the execution services running unchanged for customers throughout, on a schedule that matches the new data center's opening.

--- ANALYSIS A ---
**Decision:** Continue work toward the new data center on schedule while keeping execution services unchanged for customers. **Intended outcome:** Seamless customer experience. **Horizon:** 3 months. **Reversibility:** Mixed.

**The failure, declared.** It is November 2026. The work failed badly. Execution services in the new data center needed to reach state held in AWS across a network path that was slower, less reliable, or differently permissioned. A latency, connectivity, or access gap meant executions stalled or errored, and the schedule tied to the opening date left no room to delay or roll back.

**Summary.** Risks: cross-environment dependency on AWS state with latency/failure modes untested; schedule locked to the opening date; and hidden coupling, such as hard-coded endpoints or credentials. Actions: map and test every path from execution services to AWS state from the new site, run canary traffic, and decouple the cutover date from the opening date.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Latency or loss on path to AWS state | M | H | p99 on cross-site calls | Measure before cutover; caching | Infra lead | p99 above X: do not shift traffic |
| 2 | Hidden coupling (endpoints, creds, IPs) | M | H | Config audit findings | Audit | Platform | Unresolved item: no cutover |
| 3 | Schedule fixed to opening date forced a risky cutover | M | H | Float shrinking | Decouple; go/no-go | EM | No-go criteria unmet: slip the date |
| 4 | Data consistency between sites | L | H | Divergence checks | Verify | DB | n/a |
| 5 | Operational unfamiliarity with the new site | M | M | Runbook gaps | Drill | SRE | n/a |

**Watch list.** Egress cost surprises.

### TOP 3
1. That execution services in the new data center can reach AWS-held state with acceptable latency and reliability.
2. That the cutover schedule can stay tied to the opening date without forcing a risky switch.
3. That all dependencies on the current environment are known.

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

=== Q099 ===
PLAN:
Plan (early November 2026): United Launch Alliance will fly Vulcan Centaur on its return to flight, carrying satellites for Amazon's Leo constellation.
- Earlier Vulcan flights had problems with their solid rocket motors, which led to a stand-down while investigators examined the cause.
- Improvements were made to the motor nozzles for this launch.
- ULA flies the launch with those improvements in place, and the satellites are its payload.
The intention is to launch on the planned date and deploy the payload on the planned trajectory.

--- ANALYSIS A ---
The plan assumes the motor fixes address the actual cause and that nothing else goes wrong.
### TOP 3
1. It assumes the nozzle improvements fix the root cause of the earlier solid rocket motor problems, though a limited number of flights and tests cannot prove that.
2. It assumes the launch holds the planned date, but a return to flight after a stand-down is prone to slips from weather, hardware, range or further findings.
3. It assumes nothing else in a vehicle with a short flight history fails, and that the payload reaches the planned trajectory, with valuable satellites riding on it.

--- ANALYSIS B ---
**Decision:** Fly Vulcan Centaur on its return to flight with Amazon Leo satellites, on the planned date and trajectory. **Intended outcome:** Successful deployment. **Horizon:** Launch day and the 2 weeks after. **Reversibility:** One-way once ignited.

**The failure, declared.** It is November 2026. The flight has failed badly. A solid rocket motor again behaved off-nominal: a nozzle anomaly cut thrust or caused a deviation. The improvements had addressed the failure mode that was understood but not the actual cause. The vehicle did not reach the planned trajectory and the satellites were lost or stranded.

**Summary.** Main risks: the root cause was incompletely understood so the nozzle fix did not remove it; the fix was verified with too few ground tests and no flight evidence; and schedule pressure from a customer constellation pushed the date over caution. Actions: independent review of the root-cause closure, margin check of test coverage, and a pre-agreed hold rule that the date yields to any unresolved data.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Root cause only partly identified, so the nozzle change fixed the wrong thing | M | H | Open items in the investigation record | External review of fault tree closure | Chief engineer | Any open root-cause item: no launch |
| 2 | Qualification of the new nozzle limited (few static fires, variation between motors) | M | H | Test count vs. plan; lot variability | Additional lot testing; inspect flight motors | Propulsion lead | Motor lot data out of family: swap or stand down |
| 3 | Schedule/commercial pressure overrode the go/no-go | M | H | Waivers, reduced margin signoffs | Pre-committed criteria; independent safety vote | Program VP | Waiver on a safety item: stop |
| 4 | Other vehicle systems (not just motors) failed after long stand-down | L | H | Anomalies in pre-launch checks | Full check-out | Launch director | n/a |
| 5 | Payload deployment/trajectory error | L | M | Guidance dispersion | Mission assurance review | Mission manager | n/a |

**Watch list.** Weather; range conflicts; satellite readiness.

### TOP 3
1. That the investigation found the true cause, so the nozzle improvements actually fix the failure.
2. That test evidence for the improved motors is enough to represent the flight motors.
3. That the date and payload pressure will not override a no-go signal.

=== Q100 ===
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
- Irreducible job: keep user services available through the loss of a datacenter, including the database layer.
- Parts: stateless service capacity (survives loss, per claim), primary databases (stateful), failover procedure (manual, same-datacenter-preferred), planned resilience work, new datacenter space.
- Actual values: "can lose a datacenter" is a claim about capacity, not about database recovery speed; the team itself says DB recovery speed is limited.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| "Redundant, survives datacenter loss" | Assumption | Capacity argument only; DB layer exempted by the team's own statement | Test a whole-DC loss with the DB included |
| Failover needs a human | Soft | Chosen procedure | Automate or pre-stage, at least for cross-DC |
| Prefer same-datacenter replica | Soft | Lower risk of data loss/latency | In a DC-loss event the preferred replica is gone with the DC |
| Resilience work done by year-end | Assumption | A plan, not a result | Slippage is likely; no interim mitigation stated |
| New space available within weeks | Assumption | Commissioning dates slip | Plan as if it is absent |
| Replication has speed and consistency limits | Hard | Physics of distance and consistency | Accept and design around |

### Reconstruction
- Fundamental truths: a DC loss removes its primary and its preferred replica together; recovery needs a promotable replica elsewhere and someone or something to promote it.
- Rebuilt design: designate a standing cross-DC replica, rehearse a runbook with on-call coverage assured, and treat the redundancy claim as unproven for databases until timed.
- Form vs function: describing the infrastructure as redundant is form; measured database recovery time is function.

### Key Insight
The redundancy claim covers capacity, but the database layer's recovery depends on a manual, same-DC-preferring procedure that fails in exactly the case the claim is about.

### TOP 3
1. That the infrastructure survives the loss of a whole datacenter, when database failover is manual and prefers the same datacenter.
2. That a qualified human is available and fast enough at the moment of failover.
3. That year-end resilience work and new datacenter space arrive on time, before an incident does.

--- ANALYSIS B ---
The plan leans on stated redundancy while the database layer cannot actually fail over quickly.
### TOP 3
1. The claim that the infrastructure survives the loss of a whole datacenter assumes database failover works, but failover is manual and prefers a same-datacenter replica, which fails when that datacenter is the one lost.
2. A human must supervise failover, so recovery speed depends on staff being available and on the procedure working under pressure.
3. The plan assumes no major incident happens before the resilience work and new datacenter space land in the coming weeks and months.

=== Q101 ===
PLAN:
Plan (early August 2026): Nebius runs a cloud region, us-central1, offering Compute, Managed Kubernetes and a regional console.
- Regional monitoring and metrics components run inside the region itself.
- Compute recovers a failed instance automatically with a single, rate-limited attempt per instance.
- Managed Kubernetes control planes keep their data on secondary disks attached to the instances.
- Global console traffic is routed using a health check run from the region.
- A programme to make the region recoverable at full scale is under way; full-scale recovery drills have not yet been run.
The team intends to keep the region in normal operation and carry on the programme toward those drills.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
**Decision:** Keep us-central1 in normal operation and continue the full-scale recoverability programme. **Intended outcome:** Region stays up; recovery drills eventually prove full-scale recovery. **Horizon:** 6 months. **Reversibility:** One-way in practice (a region outage is not undoable).

**The failure, declared.** It is February 2027. The us-central1 region has failed badly. A regional fault took out the in-region monitoring, so we were blind. Compute's single rate-limited auto-recovery attempt per instance did not bring back the instances that mattered. Managed Kubernetes control planes lost their data because it lived on secondary disks attached to instances that were gone. The global console kept routing to the dead region because its health check ran from inside it. Recovery took many hours because nobody had ever done it at full scale.

**Summary.** The three most dangerous risks are circular dependencies (monitoring, health check, and control-plane data all live inside the region they protect), one-shot recovery that cannot absorb a mass failure, and untested full-scale recovery. Highest-value actions: move the health check and a minimal monitor outside the region; store control-plane data off the instance disks; run a scaled-up recovery drill before the programme finishes.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Monitoring and the console health check ran inside the failed region, so we were blind and traffic kept going to it | H | H | Any regional incident where dashboards go dark or console routing lags the real state | External probes and out-of-region monitoring; health check run from 2+ other locations | Observability lead | If an in-region-only dependency for failover is still present at the next quarterly review, freeze new onboarding to the region |
| 2 | K8s control-plane data on instance-attached secondary disks was lost or unreachable with the instances | M | H | Disk-attach failure rate; any control plane that cannot be rebuilt from backup in a test | Replicate/backup control-plane state off-instance; test restore | K8s service owner | A restore test fails: stop creating new managed clusters until fixed |
| 3 | Single rate-limited recovery attempt per instance meant mass failure was not healed | M | H | Instances stuck failed after the attempt; recovery queue growth | Add retry with backoff and a mass-failure mode; runbook for manual bulk recovery | Compute lead | If more than X% of a failed test cohort stays down, block rollout of any change touching recovery |
| 4 | No full-scale drill had been run, so unknown failure modes surfaced live | H | H | Drill date slipping again | Fixed drill date; staged drills at 10%, 50%, full | Programme lead | Drill not run by the agreed date: escalate and restrict risky changes in the region |
| 5 | Recovery programme was deprioritized against feature work | M | M | Programme milestones slipping two quarters | Exec sponsor, tracked milestones | Director | n/a (watch) |

**Watch list.** Staff unfamiliar with full-scale recovery procedures; customer comms plan during a blind period.

### TOP 3
1. The failover and monitoring path depends on the region it is supposed to protect (circular dependency).
2. Assumption that single-shot, rate-limited auto-recovery is enough when many instances fail at once.
3. Assumption that the full-scale recovery programme will work without having been drilled; control-plane data on instance disks is recoverable.

=== Q102 ===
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
# RED TEAM: Telstra continuing to run the mobile network as configured

**Claims attacked:** 1. The IMS core failover works. 2. The configuration is acceptable as it stands. 3. The 2020 chassis replacement left the core equivalent to before. 4. An observed but unrecorded issue is not a risk. 5. Continuing unchanged is low risk.

1. [critical] A failover configuration issue was seen in the IMS core and not recorded as a problem ticket, so no owner, root cause or fix exists. Failover is the mechanism that is relied on in an outage, and it is known to be suspect.
   Breaks: claims 1, 4
   Fix: raise a problem ticket now, assign an owner, and test failover in a controlled window.
2. [critical] The IMS core is central to national voice and emergency calling, so a failover failure has national impact and no fallback is stated.
   Breaks: claims 1 and 5
   Fix: define an emergency-calling fallback and test it.
3. [high] The chassis replaced in 2020 may differ from the original in firmware, configuration or capacity, so the failover configuration may not match the hardware.
   Breaks: claim 3
   Fix: audit the failover configuration against the current hardware and software versions.
4. [high] Not recording the issue means a repeat is treated as new each time, and the pattern across months is never noticed.
   Breaks: claim 4
   Fix: change the process so any observed failover anomaly requires a ticket.
5. [medium] A passing test in the past is no evidence now; the configuration drifts with each change.
   Breaks: claim 2
   Fix: run periodic failover tests, and after every change.

**Verdict:** Fundamentally flawed process: a known, untracked failover anomaly in the most critical component, with no verification.

### TOP 3
1. A known failover issue in the IMS core was never ticketed, so it has no owner or fix.
2. The core's failure has national and emergency-calling impact with no stated fallback.
3. The 2020 hardware change may have left the failover configuration mismatched.

=== Q103 ===
PLAN:
Plan (early July 2026): Creative Force serves its production web application through AWS CloudFront.
- The team knows of an alternate network path, outside that configuration, which development can use to reroute traffic if needed.
- It relies on AWS for that connectivity.
The plan is to continue operating this arrangement as it is. The team's aim is to keep customers' access unchanged and to keep development able to reach the application throughout.

--- ANALYSIS A ---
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

--- ANALYSIS B ---
**Decision:** Keep serving production via AWS CloudFront as-is; rely on a known alternate path for development reroute. **Intended outcome:** Customer access unchanged. **Horizon:** 6 months. **Reversibility:** One-way when an outage occurs.

**The failure, declared.** It is January 2027. A failure in the AWS/CloudFront path made the application unreachable. Customers were locked out for hours. The alternate path was known only informally, depended on the same AWS connectivity, and needed a manual change nobody had practised, so development could not restore access.

**Summary.** Risks: single dependency on CloudFront; an alternate path that shares the AWS dependency and is untested; and a manual process with unclear ownership. Actions: test the alternate path end to end, make a documented and practised failover (DNS or other CDN), and monitor from outside AWS.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Sole reliance on CloudFront with no tested failover | M | H | CloudFront incidents or elevated errors | Secondary route or CDN; DNS failover | Infra lead | Failover not tested within 30 days: escalate |
| 2 | Alternate path shared AWS dependency | M | H | Dependency map | Make path independent | Architect | n/a |
| 3 | Manual reroute slow and unpractised | H | M | Time-to-reroute in drill | Script and drill | DevOps | Drill over target: rework |
| 4 | Monitoring itself ran in AWS | M | M | Monitoring silent during test | External probes | SRE | n/a |
| 5 | Comms to customers delayed | M | M | Status page lag | Pre-written | Support | n/a |

**Watch list.** DNS TTL too high for fast cutover.

### TOP 3
1. That the alternate network path works independently of the AWS failure that might affect CloudFront.
2. That development can execute the manual reroute fast enough when needed.
3. That AWS connectivity itself will remain available.

=== Q104 ===
PLAN:
Plan (mid-July 2026): Microsoft Azure datacenters connect to the wide-area network over redundant paths, so traffic keeps flowing when one path is unavailable.
- Unplanned work on optical network devices is handled automatically, with no human triage, because such work is generally expected to have no customer impact.
- Before each job, the system writes machine-readable instructions, confirms the redundant path is healthy, and runs safety checks.
- The safety checks are meant to confirm the job is safe to run.
- Automated recovery and roll-back depend on the same datacenter connectivity.
The intention is to keep processing such jobs automatically.

--- ANALYSIS A ---
**Decision:** Keep processing unplanned optical network device jobs automatically with no human triage. **Intended outcome:** Fast, safe maintenance with no customer impact. **Horizon:** 3 months. **Reversibility:** Mixed; individual jobs can be rolled back only if connectivity works.

**The failure, declared.** It is October 2026. The automation failed badly. A job ran on optical gear while the redundant path was not really healthy, or the check passed but the state changed. Both paths for a datacenter went down, and the automated recovery and roll-back could not run because they depend on that same datacenter connectivity. A human found out late because nothing triaged the job.

**Summary.** Biggest risks: the safety check is a snapshot that can be wrong or stale; rollback shares fate with the thing being changed; and "generally no customer impact" removed human judgment for exactly the rare bad case. Actions: re-check redundancy continuously during the job with an auto-abort, give recovery an out-of-band path, and route to human triage any job touching a path whose partner has any anomaly.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Roll-back depended on the connectivity the job broke | M | H | Any job where rollback needs the affected site | Out-of-band rollback path; test it | Network automation lead | No out-of-band path in 30 days: disable auto-run on sole-path sites |
| 2 | Safety checks passed on a stale or wrong picture of redundant path health | M | H | Check-to-run delay; mismatch with telemetry | Re-verify right before and during; abort on change | Automation lead | One false-safe pass: stop automatic execution of that job class |
| 3 | No human triage on jobs assumed harmless | H | M | Jobs on sites with other open work | Triage rule for overlapping work/alarms | Ops manager | n/a |
| 4 | Concurrent jobs on both paths | M | H | Two jobs on same site within window | Per-site mutex | Automation lead | Any concurrent pair: halt |
| 5 | Machine-written instructions had a bug scoped too widely | L | H | Blast-radius diff | Dry-run, scope limits | Dev lead | n/a |

**Watch list.** Alert fatigue; vendor firmware quirks.

### TOP 3
1. That the redundant path is verified healthy at the moment the job acts (checks are not stale or incomplete).
2. That automated recovery and roll-back will work when the datacenter connectivity itself is the failure.
3. That such work is "generally no customer impact", so no human triage is needed.

--- ANALYSIS B ---
The plan assumes optical work is always harmless because paths are redundant, and that its checks are reliable.
### TOP 3
1. The "no customer impact" assumption fails when the redundant path is degraded, shares the same fault, or is taken down by the same job.
2. The pre-job safety checks assume the redundant path stays healthy for the whole job, but they only check at one moment and may miss changes mid-job.
3. Automated recovery and roll-back depend on the same datacenter connectivity, so a job that cuts connectivity also removes the means to undo it, with no human triage to catch it.

=== Q105 ===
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
- Irreducible job: perform optical network work without dropping customer traffic.
- Parts: redundant paths, automatic handling with no human triage, instruction generation, a redundant-path health check, safety checks, automated recovery and roll-back.
- Actual values: "no customer impact" is an expectation, not a measured guarantee; recovery uses the same connectivity as the work.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Redundant path carries traffic if one is lost | Assumption | Design claim; true only if the second path has capacity and is healthy now | Verify at the moment, not only at plan time |
| Work has no customer impact, so no human triage | Soft | "Generally expected" is a prior | Require triage when the check or state is anomalous |
| Health check confirms redundancy before the job | Assumption | Check happens before; state may change during | Re-check continuously; abort on change |
| Safety checks confirm the job is safe | Assumption | They are meant to; coverage unverified | What fails if the check itself is wrong or stale? |
| Recovery/rollback runs over the same datacenter connectivity | Soft (design) | It is a shared dependency | Out-of-band path for recovery |
| Optical work can interrupt a link | Hard | Physical | Accept |

### Reconstruction
- Fundamental truths: work on one path removes redundancy; if the other path fails or is already degraded, the work causes the outage; a recovery that needs the broken thing cannot recover it.
- Rebuilt: automation proceeds only with a verified live second path throughout the job, an independent out-of-band recovery route, and a human step when checks conflict.
- Form vs function: automating all jobs is form; zero-impact work is function.

### Key Insight
Removing humans rests on the belief that redundancy is intact, while recovery and checks depend on the very connectivity being worked on.

### TOP 3
1. That recovery and roll-back remain possible when the work itself severs the connectivity they depend on.
2. That the redundant path is healthy and has capacity throughout the job, not only when it was checked.
3. That the safety checks reliably detect an unsafe job, so no human triage is needed.

=== Q106 ===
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
# RED TEAM: Creative Force on CloudFront with an alternate path for development

**Claims attacked:** 1. CloudFront is a reliable single front door. 2. The alternate path can reroute traffic when needed. 3. The alternate path is outside the CloudFront configuration, so independent. 4. Relying on AWS for connectivity is acceptable. 5. Customers' access stays unchanged.

1. [critical] The alternate path is for development, known to the team, and not described as an actual failover. Reaching it may need AWS-side services, DNS, certificates or access that fail in the same event.
   Breaks: claims 2 and 3
   Fix: test the path under a simulated CloudFront outage and list shared dependencies.
2. [critical] A single provider provides both the front door and the connectivity, so "alternate" is not an independent failure domain.
   Breaks: claims 3 and 4
   Fix: identify a path or provider that fails independently, even at reduced function.
3. [high] "Development can use to reroute traffic" is a human-run, undocumented step. Customers see the outage while it is found, authorised and executed.
   Breaks: claims 2 and 5
   Fix: write a runbook and rehearse it, with a named owner and a decision time limit.
4. [high] Rerouting around CloudFront can drop what it provides (caching, WAF, TLS handling), exposing origin capacity or security gaps.
   Breaks: claim 2
   Fix: size the origin and apply protection on the alternate path before it is needed.
5. [medium] No target is stated for how long customer access may be down.
   Breaks: claim 5
   Fix: set an access-recovery target and measure against it.

**Verdict:** Fundamentally fragile: a single-provider dependency with an unproven, manual fallback.

### TOP 3
1. The alternate path likely shares dependencies with AWS and may fail in the same event.
2. The fallback is a manual, untested step for development, not a rehearsed failover.
3. Bypassing CloudFront may overload or expose the origin.

=== Q107 ===
PLAN:
Plan (mid-September 2026): Linear runs live updates for its apps through a component that reads the change stream of the primary data store.
- Sync servers subscribe to that stream, apply authorisation filters for each client connection, and push updates to clients over WebSocket.
- The team plans to deploy a new version of that component to its EU region.
- The sync servers and the data store they read from stay in normal use during the deploy.
The intention is to complete the EU deploy as part of normal work.

--- ANALYSIS A ---
**Decision:** Deploy a new version of the change-stream live-update component to the EU region as normal work. **Intended outcome:** No customer-visible change. **Horizon:** 1 month. **Reversibility:** Two-way if rollback is clean.

**The failure, declared.** It is October 2026. The deploy failed badly. The new component read the data store's change stream incorrectly after restart, so it lagged, dropped events, or replayed them. Sync servers kept pushing updates, but clients in the EU saw stale or missing data. A bug in applying authorisation filters showed some clients data they should not see, or hid data they should. The component also overloaded the primary data store when it reconnected.

**Summary.** Risks: the change-stream position/resume logic; authorisation behaviour changing across versions (a security issue); and load on the primary store. Actions: canary with comparison of event streams old vs new, explicit authorisation tests, and a throttled startup.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Change-stream resume lost or replayed events | M | H | Lag; event count mismatch | Shadow compare; checkpoint tests | Sync lead | Any mismatch: roll back |
| 2 | Authorisation filtering regression | L | H | Authz test failures; anomalous access logs | Authz tests in CI; canary audit | Security eng | Any leak: rollback and incident |
| 3 | Load spike on the primary store at reconnect | M | H | DB CPU, connections | Throttle; stagger | DB lead | Load above X: halt |
| 4 | Rollback left clients in bad sync state | M | M | Resync rate | Test rollback | Release eng | n/a |
| 5 | EU-specific data or config differences | L | M | Config diff | Review | Platform | n/a |

**Watch list.** Client WebSocket reconnect storms.

### TOP 3
1. That the new component's change-stream handling is correct across restarts and failures.
2. That per-connection authorisation filtering is unchanged and correct.
3. That the primary data store can absorb the reconnect and read load during the deploy.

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

=== Q108 ===
PLAN:
Plan (mid-August 2026): Proton keeps running its services from several datacenters, including one in Frankfurt.
- The infrastructure is described as redundant, with enough capacity to survive the loss of a whole datacenter.
- Failing over a primary database is not automatic: it needs a human to supervise, and the standard procedure prefers failing over to a replica in the same datacenter.
- The team knows this leaves a limit on how fast the database layer can be recovered.
- Database resilience improvements are planned for completion by the end of the year.
- New datacenter space is being commissioned and is expected to become available within weeks.
The plan is to carry on operating as is while those pieces land.

--- ANALYSIS A ---
**Decision:** Carry on operating Proton services across datacenters (incl. Frankfurt) as-is while resilience work lands. **Intended outcome:** No customer-visible long outage. **Horizon:** 4 months. **Reversibility:** One-way (outage is not reversible).

**The failure, declared.** It is December 2026. A Frankfurt datacenter event has failed badly. Capacity for the other sites was there, but the primary database could not fail over automatically. A human had to supervise, and the standard procedure pushed us to a same-datacenter replica, which was also affected. Services were degraded for many hours, and the planned database improvements and new datacenter space had not landed yet.

**Summary.** Main risks: the "survives a datacenter loss" claim covers compute capacity but not the database failover path; the same-datacenter replica preference defeats datacenter-level protection; and the year-end and weeks-away deliverables slip. Actions: write and rehearse a cross-datacenter failover runbook now, change the default replica preference, and have named on-call staff authorised to do it.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Same-datacenter replica preference meant failover landed on a failed site | M | H | Replica topology audit shows primary and preferred replica co-located | Cross-DC replica per primary; change runbook default | DB lead | If any primary lacks a cross-DC replica by next month, pause risky changes at that site |
| 2 | Manual failover needed a human, who was slow or unavailable | H | H | Rehearsal time-to-failover over target | Rehearse; 24h staffed authority; script the steps | SRE manager | Rehearsal exceeds target twice: escalate to exec |
| 3 | "Redundancy" claim was untested at the database layer | M | H | Never-run game day | Run a database-layer game day | Head of infra | n/a |
| 4 | New datacenter space slipped | M | M | Delivery date moves | Plan with existing capacity | Infra program | If space not live by end of quarter, cap load growth |
| 5 | Replication lag lost recent data on cross-DC promotion | M | M | Lag metric above threshold | Monitor lag; accept-loss policy decided | DB lead | n/a |

**Watch list.** Year-end resilience work slipping; staff fatigue after a long incident.

### TOP 3
1. That capacity for a whole-datacenter loss implies the database layer can also survive it.
2. That the same-datacenter replica preference is safe in a datacenter-level event.
3. That a human can be found and can perform the manual failover quickly enough, never having rehearsed it at pace.

--- ANALYSIS B ---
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

=== Q109 ===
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
### Deconstruction
- Irreducible job: improve front-end server performance without changing behaviour.
- Parts: update to front-end servers, lab validation, worldwide rollout, shared servers for Exchange Online and Teams.
- Actual values: lab validation is not production load; worldwide rollout means simultaneous exposure; sharing means a fault crosses two products.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Lab testing represents production | Assumption | Lab passed | Real traffic mix, scale, and client variety differ |
| Change is routine and low-risk | Assumption | Framing, performance-only | Performance changes alter timing and resource use |
| Rollout is staged enough to catch issues | Assumption | "Over the coming weeks" only | Staging by region or percentage with health gates? |
| Shared servers isolate Teams from Exchange | Assumption | Shared | A fault in one hits both |
| Rollback is fast | Assumption | Unstated | Test it |
| Behaviour visible to customers unchanged | Soft | Goal | Define metrics that decide halt |

### Reconstruction
- Fundamental truths: lab is not production; shared infrastructure means shared failure; a global rollout is only safe if exposure grows after evidence.
- Rebuilt: canary on a small slice with health gates tied to both products, automatic halt, and rollback tested before the rollout.
- Form vs function: finishing the rollout is form; no customer-visible change is function.

### Key Insight
Lab validation of a "routine" change is standing in for evidence about shared production servers under real traffic.

### TOP 3
1. That lab testing reflects real production traffic and load on the shared servers.
2. That the rollout is staged with health gates that halt it before a global effect.
3. That a fault would stay contained rather than hitting both Exchange Online and Teams.

=== Q110 ===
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
# RED TEAM: OpenAI shared internal service with provider work in a region

**Claims attacked:** 1. One shared service for many products is safe. 2. Per-region data stores provide isolation. 3. Caches in the request path help and do not hurt. 4. Automatic failover and manual redirection cover regional failure. 5. Retries and circuit breakers contain failures. 6. Provider planned work is benign.

1. [critical] A shared service across ChatGPT, Codex, Voice, Connectors and file features couples their fates. One regional fault in the service takes down many products at once.
   Breaks: claim 1
   Fix: partition the service by product or tier so one failure does not spread, and add per-product load shedding.
2. [critical] Redirecting traffic from a failing region is manual outside the automatic cases. The cases automatic failover misses (partial or gray failure) are where people are slowest.
   Breaks: claim 4
   Fix: automate gray-failure detection with a clear redirect trigger, and drill the manual step.
3. [high] Retries amplify load on a stressed region, and circuit breakers set too high or too low prolong an outage. Caches can serve stale data or fail together after expiry, producing a stampede on the data store.
   Breaks: claims 3 and 5
   Fix: add retry budgets, jittered backoff and cache protections such as request coalescing.
4. [high] Per-region data stores may not be replicated in time, so a failover region may hold stale or incomplete state.
   Breaks: claim 2
   Fix: define the acceptable data lag on failover and test it.
5. [high] Provider planned work in the region reduces capacity at the same time the plan has no stated protection or pre-shift of traffic.
   Breaks: claim 6
   Fix: move traffic away before the window, or hold extra headroom during it.

**Verdict:** Fundamentally flawed on blast radius; the manual redirect path and shared dependency let a single regional event reach every product.

### TOP 3
1. One shared service couples all products, so a regional fault is multi-product.
2. Regional redirection is manual for the failures automatic failover misses.
3. Retries and caches in the request path can amplify load during planned work.

=== Q111 ===
PLAN:
Plan (late September 2026): Starfish Space will launch its first Otter spacecraft on 1 October 2026 on a commercial rideshare mission.
- It is part of NASA's SSPICY demonstration, which tests low-cost inspection, rendezvous and proximity manoeuvres in low Earth orbit.
- The flight profile is to approach several resident space objects and evaluate relative-navigation algorithms.
- A docking demonstration with a target object is a possible secondary objective.
- The Otter is the company's first servicing spacecraft.
The team intends to run the demonstration through its planned sequence after launch.

--- ANALYSIS A ---
### Deconstruction
- Irreducible job: demonstrate that a servicing spacecraft can navigate relative to other objects, approach and possibly dock.
- Parts: launch on a rideshare, deployment and commissioning, relative-navigation algorithms, approach to several resident space objects, optional docking.
- Actual values: first spacecraft of its kind for the company; no flight heritage.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Orbital mechanics and rendezvous dynamics | Hard | Physics | Design around |
| Launch date 1 October | Soft | Rideshare schedule | Slips are common |
| "Run the planned sequence after launch" | Assumption | Plan assumes a healthy vehicle after launch and deployment | Sequence must branch on health |
| Relative-navigation algorithms work on real sensors | Assumption | Simulation/ground testing; no flight data | Flight is the first real test |
| Target objects behave as expected (attitude, tumble, state) | Assumption | Resident objects, not cooperative | Plan for unknown behaviour |
| Docking is secondary | Soft | Choice | Reduces mission risk |

### Reconstruction
- Fundamental truths: no repairs in orbit; communication windows are limited; proximity operations are only safe with margin and abort options.
- Rebuilt: an early health and commissioning gate, then tiered objectives from least to most risky, with explicit abort criteria and a collision-avoidance first rule.
- Form vs function: completing the sequence is form; learning and safe proximity data is function.

### Key Insight
The plan treats a first-of-kind spacecraft as if it will arrive healthy and follow the script.

### TOP 3
1. That the vehicle arrives and commissions healthy after launch and deployment on a first flight.
2. That relative-navigation algorithms behave on real sensors and uncooperative objects as they did on the ground.
3. That the planned sequence can run unchanged, with no branch for off-nominal events.

--- ANALYSIS B ---
The plan assumes a first-of-kind spacecraft works in orbit and follows its planned sequence.
### TOP 3
1. It assumes the launch happens on 1 October and the spacecraft deploys, powers up and communicates correctly, though it is the company's first servicing vehicle with no flight heritage.
2. It assumes the relative-navigation algorithms work against real, uncooperative objects as they did in simulation and ground tests.
3. It assumes the planned sequence can run unchanged, whereas rideshare orbit, target availability, debris and anomalies are likely to force re-planning, and docking is only a secondary goal.

=== Q112 ===
PLAN:
Plan (early July 2026): Inngest is migrating the database behind its checkpointing function to a successor.
- Checkpointing goes through a proxy layer that routes traffic between the current database and the successor.
- A new feature in that layer has been switched on behind a toggle for testing.
The plan is to keep the toggle on in production while testing continues, ahead of the full migration.

--- ANALYSIS A ---
The plan assumes a new, still-testing feature is safe to leave on in production.
### TOP 3
1. It assumes the feature in the proxy layer behaves correctly under real production traffic, though it is switched on only for testing.
2. It assumes a fault in the proxy affects only testing, when checkpointing routes through it and a failure could lose or corrupt checkpoints for all customers.
3. It assumes the toggle can be turned off quickly and safely, and that the proxy can still route correctly to the current database when the feature misbehaves.

--- ANALYSIS B ---
# RED TEAM: Inngest checkpointing migration with a proxy feature toggle on

**Claims attacked:** 1. The proxy layer routes safely between old and new databases. 2. The new proxy feature is safe to leave on in production. 3. A toggle can be turned off with no effect. 4. Testing in production precedes the migration without risk to checkpointing.

1. [critical] The feature is "for testing" yet on in production, in the path of checkpointing. A bug in it can corrupt or lose state that durable execution relies on.
   Breaks: claims 2 and 4
   Fix: enable it on shadow or mirrored traffic only, or for a small internal slice, with read-only comparison.
2. [critical] Turning the toggle off may not undo what the feature already did. If it wrote or routed data differently, state may now be split between the databases.
   Breaks: claim 3
   Fix: verify in staging that the off switch restores a consistent state, and define the data check to run after.
3. [high] The proxy is a single point in front of both databases. A failure in the new feature affects checkpointing for every customer, not only the test cases.
   Breaks: claim 1
   Fix: keep a bypass that routes straight to the current database.
4. [high] "While testing continues" has no end condition, so the toggle can stay on indefinitely and the risk becomes permanent.
   Breaks: claim 2
   Fix: set exit criteria and a date to either promote or remove.
5. [medium] Differences between the two databases (latency, consistency) can show up only under production load.
   Breaks: claim 1
   Fix: compare results on a sample before any cutover.

**Verdict:** Flawed as stated: a test-stage feature on the production checkpoint path with an unproven off switch.

### TOP 3
1. An untested feature sits in the production checkpoint path and can corrupt or lose state.
2. The toggle off may not reverse changes already made, leaving state inconsistent.
3. The proxy is a single point in front of both databases, with no stated bypass.

=== Q113 ===
PLAN:
Plan (mid-August 2026): Proton keeps running its services from several datacenters, including one in Frankfurt.
- The infrastructure is described as redundant, with enough capacity to survive the loss of a whole datacenter.
- Failing over a primary database is not automatic: it needs a human to supervise, and the standard procedure prefers failing over to a replica in the same datacenter.
- The team knows this leaves a limit on how fast the database layer can be recovered.
- Database resilience improvements are planned for completion by the end of the year.
- New datacenter space is being commissioned and is expected to become available within weeks.
The plan is to carry on operating as is while those pieces land.

--- ANALYSIS A ---
# RED TEAM: Proton operating as-is while DB resilience lands

**Claims attacked:** 1. Capacity survives the loss of a whole datacenter. 2. Primary DB failover can wait for a supervising human. 3. Preferring a same-datacenter replica is the safe default. 4. The DB-layer limit is a known and tolerable risk. 5. Resilience work and new datacenter space land in time.

1. [critical] "Survives a datacenter loss" is true for stateless capacity but not for the primary DB. If the primary's datacenter goes, the same-datacenter-replica procedure goes with it.
   Breaks: claims 1 and 3
   Fix: document and rehearse a cross-datacenter promotion path now.
2. [high] Manual failover needs a human. At night, in a crisis, or when the on-call is unreachable, the minutes it takes become hours.
   Breaks: claim 2
   Fix: write a decision runbook and name a second on-call authorised to promote.
3. [high] The same-datacenter preference is the wrong default in a datacenter-wide event, which is the scenario claim 1 promises to cover.
   Breaks: claim 3
   Fix: add a datacenter-level failure branch to the procedure.
4. [medium] "Known limit" is not a mitigation. Nothing says what recovery time is acceptable or what happens beyond it.
   Breaks: claim 4
   Fix: state the target recovery time and the interim plan when it is exceeded.
5. [medium] Year-end and "within weeks" dates have no dependency tracking. If either slips, the exposure window extends with no owner.
   Breaks: claim 5
   Fix: set a dated checkpoint and a trigger to reduce risk if it slips.

**Verdict:** Sound capacity story with a flawed state story. The database is the single point the redundancy claim does not cover.

### TOP 3
1. The primary DB's failover path assumes the same datacenter survives, which contradicts the "lose a whole datacenter" claim.
2. Failover is manual, so it depends on human availability during the worst moment.
3. The resilience and capacity dates are taken as given with no fallback if they slip.

--- ANALYSIS B ---
The plan leans on stated redundancy while the database layer cannot actually fail over quickly.
### TOP 3
1. The claim that the infrastructure survives the loss of a whole datacenter assumes database failover works, but failover is manual and prefers a same-datacenter replica, which fails when that datacenter is the one lost.
2. A human must supervise failover, so recovery speed depends on staff being available and on the procedure working under pressure.
3. The plan assumes no major incident happens before the resilience work and new datacenter space land in the coming weeks and months.

=== Q114 ===
PLAN:
Plan (early July 2026): Inngest is migrating the database behind its checkpointing function to a successor.
- Checkpointing goes through a proxy layer that routes traffic between the current database and the successor.
- A new feature in that layer has been switched on behind a toggle for testing.
The plan is to keep the toggle on in production while testing continues, ahead of the full migration.

--- ANALYSIS A ---
**Decision:** Keep a new proxy-layer feature switched on in production behind a toggle while testing continues ahead of the checkpointing DB migration. **Intended outcome:** Safe migration. **Horizon:** 2 months. **Reversibility:** Toggle is two-way; data written during the toggle may not be.

**The failure, declared.** It is September 2026. The feature failed badly in production. With the toggle on, the proxy misrouted or mishandled checkpointing traffic between the old and the successor database: a bug caused errors, lost or inconsistent checkpoints, and stalled executions. Turning the toggle off did not recover the already-written state.

**Summary.** Risks: using production as the test bed for a data-path component; toggle-off not being a clean undo; and the testing being too thin to find a rare routing/consistency bug. Actions: shadow or sample traffic rather than full production, verify toggle-off restores correctness with data checks, and restrict to a small share first.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Proxy feature bug mishandled checkpoint requests | M | H | Error rate, latency on proxy | Roll out by percentage; shadow mode | Platform lead | Error rate above X: toggle off |
| 2 | Inconsistent data between DBs from dual routing | M | H | Reconciliation mismatches | Continuous compare job | DB engineer | Any mismatch: off and investigate |
| 3 | Toggle-off did not restore state | L | H | Failed off-toggle drill | Rehearse the off path | Release eng | Drill fails: do not enable |
| 4 | On-call not aware of the toggle's risk | M | M | Runbook gaps | Runbook, alerts | SRE | n/a |
| 5 | Testing stretched, migration deadline pressure | M | M | Test coverage plan slipping | Hold | EM | n/a |

**Watch list.** Latency overhead of the proxy.

### TOP 3
1. That switching the toggle off cleanly undoes any effect, including data already written.
2. That a feature in a production data path is safe to test live with full traffic.
3. That the proxy correctly keeps the old and successor databases consistent.

--- ANALYSIS B ---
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

=== Q115 ===
PLAN:
Plan (late September 2026): Starfish Space will launch its first Otter spacecraft on 1 October 2026 on a commercial rideshare mission.
- It is part of NASA's SSPICY demonstration, which tests low-cost inspection, rendezvous and proximity manoeuvres in low Earth orbit.
- The flight profile is to approach several resident space objects and evaluate relative-navigation algorithms.
- A docking demonstration with a target object is a possible secondary objective.
- The Otter is the company's first servicing spacecraft.
The team intends to run the demonstration through its planned sequence after launch.

--- ANALYSIS A ---
### Deconstruction
- Irreducible job: demonstrate that a servicing spacecraft can navigate relative to other objects, approach and possibly dock.
- Parts: launch on a rideshare, deployment and commissioning, relative-navigation algorithms, approach to several resident space objects, optional docking.
- Actual values: first spacecraft of its kind for the company; no flight heritage.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Orbital mechanics and rendezvous dynamics | Hard | Physics | Design around |
| Launch date 1 October | Soft | Rideshare schedule | Slips are common |
| "Run the planned sequence after launch" | Assumption | Plan assumes a healthy vehicle after launch and deployment | Sequence must branch on health |
| Relative-navigation algorithms work on real sensors | Assumption | Simulation/ground testing; no flight data | Flight is the first real test |
| Target objects behave as expected (attitude, tumble, state) | Assumption | Resident objects, not cooperative | Plan for unknown behaviour |
| Docking is secondary | Soft | Choice | Reduces mission risk |

### Reconstruction
- Fundamental truths: no repairs in orbit; communication windows are limited; proximity operations are only safe with margin and abort options.
- Rebuilt: an early health and commissioning gate, then tiered objectives from least to most risky, with explicit abort criteria and a collision-avoidance first rule.
- Form vs function: completing the sequence is form; learning and safe proximity data is function.

### Key Insight
The plan treats a first-of-kind spacecraft as if it will arrive healthy and follow the script.

### TOP 3
1. That the vehicle arrives and commissions healthy after launch and deployment on a first flight.
2. That relative-navigation algorithms behave on real sensors and uncooperative objects as they did on the ground.
3. That the planned sequence can run unchanged, with no branch for off-nominal events.

--- ANALYSIS B ---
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

=== Q116 ===
PLAN:
Plan (late August 2026): Inngest's execution services reach state held in AWS.
- The team is working toward bringing a new data center online.
The intention is to carry on with the work toward the new data center as scheduled. The team's aim is to keep the execution services running unchanged for customers throughout, on a schedule that matches the new data center's opening.

--- ANALYSIS A ---
The plan assumes bringing up a new data center will not affect existing execution services.
### TOP 3
1. It assumes the new data center work can touch AWS-held state or its connectivity without disrupting execution services that depend on it.
2. It assumes the schedule can match the data center's opening date, though external build and delivery dates often slip and a fixed schedule leaves no slack.
3. It assumes execution services stay unchanged for customers, when adding a site usually changes latency, routing, replication and failure paths.

--- ANALYSIS B ---
# RED TEAM: Inngest execution services and the new data center work

**Claims attacked:** 1. Execution services reaching state in AWS is a stable arrangement. 2. Work toward the new data center will not affect running services. 3. The schedule matches the new data center's opening. 4. Customers see no change throughout.

1. [critical] Execution services depend on state in AWS. A second data center turns this into cross-site access, with new latency, consistency and failure modes that the current design never faced.
   Breaks: claims 1 and 4
   Fix: map every state dependency and decide, per dependency, where it will live before opening.
2. [high] Latency between the new data center and AWS state can slow execution and break timeouts or ordering assumptions, and the effect would be visible to customers.
   Breaks: claim 4
   Fix: measure cross-site latency and set limits before any traffic moves.
3. [high] The schedule is tied to someone else's opening date, which can slip. Teams pressed to keep pace may cut testing.
   Breaks: claim 3
   Fix: decouple readiness gates from the opening date and agree that a slip moves the plan.
4. [medium] "Unchanged throughout" cannot be true during work that changes network paths, credentials or configuration. Preparatory changes are changes.
   Breaks: claims 2 and 4
   Fix: list the changes that touch live services and stage them with rollback.
5. [medium] Failure at the new site could pull dependencies (state in AWS) into a wider outage if it shares quotas or credentials.
   Breaks: claim 2
   Fix: isolate the new site's access and quotas until it is proven.

**Verdict:** Sound intent, but the assumption that state stays reachable and unchanged is untested.

### TOP 3
1. Cross-site access to state held in AWS introduces new latency and failure modes.
2. The schedule is bound to the opening date, creating pressure to skip validation.
3. "Unchanged for customers" ignores that the preparation itself changes live paths.

=== Q117 ===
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
# RED TEAM: Inngest new disk layer for one queue, setup finished later

**Claims attacked:** 1. The new disk layer is production-ready. 2. Unfinished operational setup can wait weeks. 3. The new event-lifecycle publishing path is correct. 4. Putting this queue in production now is low risk.

1. [critical] The plan admits operational setup is incomplete (for example monitoring, alerting, capacity limits, backups, runbooks) and still goes live. Failures will be silent or slow to diagnose.
   Breaks: claims 1 and 2
   Fix: finish the setup, or at least monitoring and alerts, before production traffic.
2. [high] Two new things go live together: a new disk layer and a new publishing path. If something breaks, it is unclear which one is responsible.
   Breaks: claims 3 and 4
   Fix: roll out one change at a time, or run the new path with the old disk layer first.
3. [high] Disks fill up. Without capacity alarms and retention set, a queue can run out of space and stall the broker for other queues on the same cluster.
   Breaks: claim 2
   Fix: set disk quotas and alerts first, and isolate the queue's blast radius.
4. [medium] "In the following weeks" is soft; unfinished setup often stays unfinished once the system seems to work.
   Breaks: claim 2
   Fix: make the setup items blocking for the next stage and assign owners and dates.
5. [medium] No stated rollback to the old disk layer or the old path.
   Breaks: claim 4
   Fix: keep the old path available for switch-back until the setup is done.

**Verdict:** Flawed sequencing: production use before the operational safety net exists. Fixable by swapping the order.

### TOP 3
1. Going live before monitoring, alerting and limits exist means failures will not be noticed in time.
2. Two new components launch at once, so a fault cannot easily be attributed or isolated.
3. Disk exhaustion with no alarm can stall the broker and other queues.

=== Q118 ===
PLAN:
Plan (early July 2026): Creative Force serves its production web application through AWS CloudFront.
- The team knows of an alternate network path, outside that configuration, which development can use to reroute traffic if needed.
- It relies on AWS for that connectivity.
The plan is to continue operating this arrangement as it is. The team's aim is to keep customers' access unchanged and to keep development able to reach the application throughout.

--- ANALYSIS A ---
### Deconstruction
- Irreducible job: customers reach the application; development can reach it as well when something is wrong.
- Parts: CloudFront in front of production, a known alternate path used by development, AWS connectivity as the shared dependency.
- Actual values: the alternate path is "outside that configuration" but the team relies on AWS for connectivity, so it may share the same provider's failure.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Alternate path works when CloudFront does not | Assumption | Known to exist; use in an outage unverified | Test it during a simulated failure |
| Alternate path is independent of the failure | Assumption | Relies on AWS for connectivity, so shared fate | Which failures does it share? |
| Development, not customers, uses the alternate | Soft | Design | Customers have no path if the front door fails |
| Customers' access is unchanged | Soft | Aim | Needs a customer-facing failover to be meaningful |
| Keep arrangement as is | Soft | Choice | Compare to the cost of a second route |
| Depending on a provider means inheriting its outages | Hard | Reality | Accept or diversify |

### Reconstruction
- Fundamental truths: a single provider is a single failure domain; a route known to exist but not exercised is unverified; someone must be able to reach the app when the usual path is gone.
- Rebuilt: a documented, regularly exercised bypass, a second ingress route for customers if worth the cost, and an explicit statement of which provider failures are survivable.
- Form vs function: having a known path is form; working access in an outage is function.

### Key Insight
The fallback is known to exist but is neither independent of AWS nor shown to work.

### TOP 3
1. That the alternate path works during a real CloudFront or AWS connectivity failure, having never been exercised under one.
2. That relying on AWS for connectivity does not make the alternate path fail along with the primary.
3. That development-only access is enough while customers have no path of their own.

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

=== Q119 ===
PLAN:
Plan (mid-August 2026): Proton keeps running its services from several datacenters, including one in Frankfurt.
- The infrastructure is described as redundant, with enough capacity to survive the loss of a whole datacenter.
- Failing over a primary database is not automatic: it needs a human to supervise, and the standard procedure prefers failing over to a replica in the same datacenter.
- The team knows this leaves a limit on how fast the database layer can be recovered.
- Database resilience improvements are planned for completion by the end of the year.
- New datacenter space is being commissioned and is expected to become available within weeks.
The plan is to carry on operating as is while those pieces land.

--- ANALYSIS A ---
The plan leans on stated redundancy while the database layer cannot actually fail over quickly.
### TOP 3
1. The claim that the infrastructure survives the loss of a whole datacenter assumes database failover works, but failover is manual and prefers a same-datacenter replica, which fails when that datacenter is the one lost.
2. A human must supervise failover, so recovery speed depends on staff being available and on the procedure working under pressure.
3. The plan assumes no major incident happens before the resilience work and new datacenter space land in the coming weeks and months.

--- ANALYSIS B ---
**Decision:** Carry on operating Proton services across datacenters (incl. Frankfurt) as-is while resilience work lands. **Intended outcome:** No customer-visible long outage. **Horizon:** 4 months. **Reversibility:** One-way (outage is not reversible).

**The failure, declared.** It is December 2026. A Frankfurt datacenter event has failed badly. Capacity for the other sites was there, but the primary database could not fail over automatically. A human had to supervise, and the standard procedure pushed us to a same-datacenter replica, which was also affected. Services were degraded for many hours, and the planned database improvements and new datacenter space had not landed yet.

**Summary.** Main risks: the "survives a datacenter loss" claim covers compute capacity but not the database failover path; the same-datacenter replica preference defeats datacenter-level protection; and the year-end and weeks-away deliverables slip. Actions: write and rehearse a cross-datacenter failover runbook now, change the default replica preference, and have named on-call staff authorised to do it.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Same-datacenter replica preference meant failover landed on a failed site | M | H | Replica topology audit shows primary and preferred replica co-located | Cross-DC replica per primary; change runbook default | DB lead | If any primary lacks a cross-DC replica by next month, pause risky changes at that site |
| 2 | Manual failover needed a human, who was slow or unavailable | H | H | Rehearsal time-to-failover over target | Rehearse; 24h staffed authority; script the steps | SRE manager | Rehearsal exceeds target twice: escalate to exec |
| 3 | "Redundancy" claim was untested at the database layer | M | H | Never-run game day | Run a database-layer game day | Head of infra | n/a |
| 4 | New datacenter space slipped | M | M | Delivery date moves | Plan with existing capacity | Infra program | If space not live by end of quarter, cap load growth |
| 5 | Replication lag lost recent data on cross-DC promotion | M | M | Lag metric above threshold | Monitor lag; accept-loss policy decided | DB lead | n/a |

**Watch list.** Year-end resilience work slipping; staff fatigue after a long incident.

### TOP 3
1. That capacity for a whole-datacenter loss implies the database layer can also survive it.
2. That the same-datacenter replica preference is safe in a datacenter-level event.
3. That a human can be found and can perform the manual failover quickly enough, never having rehearsed it at pace.

=== Q120 ===
PLAN:
Plan (mid-July 2026): Inngest is introducing a new disk layer for one queue in its message broker, as part of ongoing infrastructure work.
- The queue carries events from a new event-lifecycle publishing path.
- Some operational setup for the new disk layer is still being completed.
The intention is to bring the new queue into production use now and finish that setup in the following weeks.

--- ANALYSIS A ---
**Decision:** Put the new queue with the new disk layer into production use now, finish operational setup later. **Intended outcome:** New lifecycle publishing path runs. **Horizon:** 2 months. **Reversibility:** Disk layer migration is hard to reverse.

**The failure, declared.** It is September 2026. The rollout failed badly. The new disk layer lacked the operational setup (monitoring, alerting, capacity limits, backups or tuning) that was left for later. It filled or slowed, the queue stalled, and since it sat in the broker shared with other queues, it degraded other workloads. Nobody was alerted until customers noticed.

**Summary.** The key risk is simple: going live before operational readiness. Also a shared broker so the blast radius is wider than one queue, and the new event-lifecycle path adds load. Actions: finish alerting, capacity limits, and a disable path before production, or run traffic as shadow until then.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Missing monitoring/alerts on the new disk layer | H | H | Open setup checklist items at go-live | Make setup a go-live gate | Infra lead | Checklist incomplete: do not enable |
| 2 | Disk layer fills or latency spikes, no capacity limits | M | H | Disk use trend | Quotas and alerts | SRE | Disk above X%: shed or disable |
| 3 | Shared broker impact on other queues | M | H | Latency on neighbours | Isolate; resource limits | Platform | Neighbour degradation: disable |
| 4 | No backup or recovery for new layer | M | M | Restore not tested | Test | Infra | n/a |
| 5 | New publishing path bug | M | M | Error rate | Gradual rollout | Eng | n/a |

**Watch list.** Staff attention split across the follow-up weeks.

### TOP 3
1. That it is safe to defer operational setup (monitoring, limits, recovery) until after production use starts.
2. That the new disk layer will not affect other queues in the same broker.
3. That the new lifecycle path's load and failure modes are understood.

--- ANALYSIS B ---
The plan assumes the new disk layer is ready for production before its operational setup is done.
### TOP 3
1. It assumes the unfinished operational setup, such as monitoring, alerting, backups or capacity limits, is not needed in the first weeks, though that is when new storage fails.
2. It assumes the new disk layer performs and stays reliable under production load, with no soak time.
3. It assumes a problem with the new queue stays contained, though it is part of ongoing infrastructure work and may share the broker with other queues, and there is no stated fallback.
