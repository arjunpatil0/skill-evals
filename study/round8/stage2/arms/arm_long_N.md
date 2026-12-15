## N1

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

## N2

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

## N3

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

## N4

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

## N5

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

## N6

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

## N7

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

## N8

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

## N9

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

## N10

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

## N11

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

## N12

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

## N13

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

## N14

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

## N15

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

## N16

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

## N17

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

## N18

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

## N19

### Summary
Convictional sold its Modern Dropship tool and is building a Slack alternative for the AI era, with nearly $49M raised and cash still held. The plan is to keep building and grow paying users. It bets on a thesis that is not shown to have users.

### Weak assumptions
- **AI changes collaboration enough to unseat an entrenched tool.** The thesis is stated, not evidenced. Incumbents can add AI features, and switching costs and network effects protect them.
- **Teams will move chat tools.** Chat is chosen across a whole team, so adoption needs everyone to switch, and the benefit must beat the pain.
- **Two years of work and a relaunch mean traction.** The plan gives no figure for users, retention or revenue, only the timeline and a relaunch.
- **Having money means having time.** Nearly $49M and some cash is finite, and a long road against large rivals can drain it.
- **Paying users will arrive after the relaunch.** The plan assumes conversion to paid, when collaboration tools face free tiers and bundled competitors.
- **Past success transfers.** Selling a dropship tool to Carro shows the team can build and sell something, but not that they can win a very different category.

### Dependencies and coupling
| Item | Depends on | Failure mode |
|---|---|---|
| Thesis | AI truly changes work | Incumbents adapt |
| Adoption | Whole-team switching | Stalls at trials |
| Growth | Paid conversion | Free users only |
| Runway | Spend rate | Cash gone before fit |

### Evidence gaps
- No user, retention or revenue figures.
- No evidence of what the product does that the incumbent cannot add.
- No stated milestone that would change the plan.

### Cheapest checks
- Track weekly active teams and the share that stay after 8 weeks.
- Ask lost prospects what blocked the switch.
- Check whether the incumbent has shipped the key AI features.

### TOP 3
The plan assumes that AI changes collaboration enough that teams will leave an entrenched incumbent, when this is a stated thesis with no evidence of users.
It assumes that a relaunch will turn into paying users, with no retention or revenue numbers offered.
It assumes that the remaining cash and earlier funding buy enough time, although large rivals can add AI features and the company has no stated milestone for changing course.

## N20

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
