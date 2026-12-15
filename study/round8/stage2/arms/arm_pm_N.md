# Premortem register, 20 cases (arm: think-premortem)

Format per case: frame and horizon, failure declared (past tense), summary, ranked register (L = likelihood, I = impact), then TOP 3. Owners are roles, since no names are given.

## N1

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

## N2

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

## N3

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

## N4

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

## N5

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

## N6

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

## N7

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

## N8

**Frame.** Keep the gRPC transport default with HTTP opt-out and keep releasing through the normal pipeline. Horizon: three months (October 2026).

**The failure, declared.** It is October 2026. A release changed or misconfigured a runtime configuration value, and the optimised gRPC transport path behaved badly (connection limits, timeouts or errors) in production. The legacy HTTP fallback was a per-customer opt-out, so it did not help during an incident across everyone. The normal pipeline pushed the bad change broadly.

**Summary.** Runtime configuration and the transport choice are a shared dependency across services, and the fallback is slow, per customer, and manual.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Config value changes released with code and reach all services at once | M | H | Config diff touching transport values | Staged rollout and config validation | Release manager | Config error rate spike rolls back automatically |
| 2 | gRPC path has failure modes the HTTP path lacks, untested at load | M | H | Error rate on gRPC higher than HTTP | Load tests, canary | Platform eng | Canary regression blocks release |
| 3 | Fallback is per customer, not global, so it is slow in an incident | H | M | Time to switch in a drill | Add global switch | SRE | A drill over target means add one |
| 4 | Services disagree on config values or defaults after rollout | M | M | Mixed version metrics | Version skew checks | Platform eng | n/a |
| 5 | Pipeline lacks automated rollback on customer-facing errors | M | H | Releases without health gating | Gate on SLOs | Release manager | n/a |

### TOP 3
1. Runtime configuration values are released broadly without staged validation.
2. The only fallback from the new transport is a per-customer opt-out, too slow for a global incident.
3. The normal release pipeline lacks automatic rollback on health regressions.

## N9

**Frame.** Keep the new proxy feature toggled on in production during testing, ahead of the migration. Horizon: two months (September 2026).

**The failure, declared.** It is September 2026. The proxy feature, still under test, misrouted or dropped checkpoint traffic between the old and new databases. Checkpoints were lost or inconsistent, causing failed or stuck function runs for customers. The toggle was left on because "testing continues", and turning it off was not a clean rollback because writes had already diverged.

**Summary.** Test code runs in the production path for a critical function. The plan has no exit criterion for the toggle and no clear reversibility.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Untested feature on the production checkpoint path | M | H | Error or latency rise on checkpointing | Limit the toggle to a small slice or shadow mode | Platform lead | Any data inconsistency turns it off |
| 2 | Writes to the successor diverge from the current DB, making rollback unsafe | M | H | Reconciliation mismatch counts | Dual-write with verification | DB owner | Mismatch above zero blocks cutover |
| 3 | No defined exit criteria for "testing"; toggle becomes permanent | H | M | Toggle on past planned date | Date and review | Eng manager | Past date means off or promote |
| 4 | Proxy becomes a single point of failure | M | H | Proxy saturation | Redundancy and capacity test | SRE | n/a |
| 5 | Toggle state differs across instances | L | M | Config drift alert | Central flag | Platform | n/a |

### TOP 3
1. A feature under test sits in the live checkpoint path with customer data.
2. Rollback is not clean if the successor database has taken writes the old one has not.
3. No exit criteria or date exists for the toggle.

## N10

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

## N11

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

## N12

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

## N13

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

## N14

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

## N15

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

## N16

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

## N17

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

## N18

**Frame.** Keep building, win more large studios, and grow. Horizon: twelve months (June 2027).

**The failure, declared.** It is June 2027. Reforged Labs did not grow beyond its first customers. Large studios gave pilots but not expanding contracts, concentration on a few big names meant one loss hurt, and the product was displaced by tools from ad networks or by in-house AI video generation. The $3.9M seed ran short before reaching a Series A.

**Summary.** Revenue depends on a handful of big mobile gaming studios in a cyclical, platform-dependent market. Seed capital is small for an enterprise sales motion.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Customer concentration and churn in a few large studios | M | H | Usage drop at a top customer | Diversify, multi-year terms | CEO | Loss of one top customer triggers a cost cut |
| 2 | Generative video from model labs and ad networks commoditises the product | H | H | Customers prototyping with general tools | Differentiate on data and testing loop | CTO | Win-rate vs in-house falls below target means pivot |
| 3 | Runway too short for long enterprise sales cycles | M | H | Months of runway under target at milestone | Raise earlier, control burn | CEO | Under 9 months runway without growth means cut |
| 4 | Mobile gaming ad spend or platform privacy changes shrink | M | M | Spend trend | Expand to other verticals | CEO | n/a |
| 5 | Six-figure contracts not renewed due to unproven ROI | M | H | ROI data per customer | Measure | Customer success | n/a |

### TOP 3
1. General AI video tools and in-house efforts commoditise the product.
2. Revenue concentration on a few large studios means one non-renewal is severe.
3. Seed runway is short relative to enterprise sales cycles.

## N19

**Frame.** Keep building the new product and grow paying users. Horizon: twelve months (July 2027).

**The failure, declared.** It is July 2027. The Slack alternative did not reach enough paying users. Teams stayed on Slack, Teams and others, switching costs were too high, and "AI changes how we work together" turned out to mean Slack added the same features. Roughly $49M was spent while paying users stayed small, and a relaunch was not enough to reset perception.

**Summary.** Collaboration products have strong network effects and incumbents with distribution. The thesis is a belief, and the plan lacks a stated test of it.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Switching costs and network effects keep teams on incumbents | H | H | Trial-to-paid and team-wide adoption rates low | Target small teams, coexist with Slack | CEO | Adoption under a set bar after two quarters means change strategy |
| 2 | Incumbents ship the AI features that were the differentiator | H | H | Competitor feature launches | Focus on workflow they can't copy | Product lead | n/a |
| 3 | The thesis that AI changes teamwork is wrong or too early | M | H | Users not using the AI-native features | Test with specific use cases | Product | Feature usage below bar means rethink |
| 4 | Burn outpaces growth | M | H | Runway under 18 months | Hiring discipline | CFO | Runway under a limit forces cuts |
| 5 | Relaunch fatigue and weak distribution | M | M | Low organic signups | Distribution experiments | Growth | n/a |

### TOP 3
1. Network effects and switching costs keep teams on incumbents.
2. Incumbents can ship the same AI collaboration features.
3. The core thesis has no pre-agreed test or kill criterion, while capital burns.

## N20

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
