## N1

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

## N2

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

## N3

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

## N4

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

## N5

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

## N6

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

## N7

**Decision:** Carry out the next round of planned work in us-west1 with automated rerouting as the safety net. **Intended outcome:** Work completes without customer impact. **Horizon:** 2 months. **Reversibility:** Mostly two-way, but a network capacity loss is hard to undo quickly.

**The failure, declared.** It is October 2026. The planned work has failed badly. During it, an inter-campus link was taken down while shared capacity was already limited. Automated rerouting moved traffic to alternate capacity that was not enough, congesting the remaining links and degrading the whole region. The work could not be rolled back quickly.

**Summary.** The biggest risks: the "alternate capacity" assumption is wrong when shared links are already loaded or another fault coincides; automated reroute can itself cause congestion; and planned work was not gated on a current capacity-headroom check. Actions: require headroom verification immediately before each step, stagger work so one link at a time is touched, and prepare a rapid rollback.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Alternate capacity insufficient under load | M | H | Link utilisation above X% pre-step | Headroom gate; schedule at low load | Network lead | Headroom below threshold: do not start |
| 2 | Concurrent unplanned fault during the window | L | H | Any alarm in region | Pause rule on alarms | Change manager | Any Sev alarm: stop and restore |
| 3 | Automated reroute oscillation or congestion | M | M | Reroute events count | Simulate; rate limit | Network SRE | Reroute storm: revert |
| 4 | Rollback slower than assumed | M | H | Rollback rehearsal time | Rehearse | Work lead | Rollback not rehearsed: no work |
| 5 | Planning assumed capacity numbers outdated | M | M | Stale capacity model | Refresh | Capacity planner | n/a |

**Watch list.** Maintenance windows overlapping with peak.

### TOP 3
1. That alternate capacity is truly sufficient when a shared path is removed.
2. That automated rerouting will behave safely (no congestion or flapping) during planned work.
3. That planned work can be rolled back quickly if impact appears.

## N8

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

## N9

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

## N10

**Decision:** Finish broker maintenance, then proceed to capacity work, while keeping the metrics pipeline unchanged for customers. **Intended outcome:** Metrics keep flowing. **Horizon:** 2 months. **Reversibility:** Maintenance steps partially reversible.

**The failure, declared.** It is September 2026. The maintenance failed badly. Work on the broker cluster caused partition or leader instability, metrics publication backed up or was dropped, and the analytics store showed gaps. Product features that depend on metrics showed wrong or missing data for customers for hours, and lost data could not be recovered.

**Summary.** Risks: assuming the maintenance is transparent to producers and consumers; metrics being treated as low-importance so no buffering or alarms exist; and capacity work compounding the maintenance risk. Actions: confirm producers buffer or retry, alert on ingestion lag and gaps, do maintenance one node at a time off-peak.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Broker maintenance disrupted publishing, data dropped | M | H | Producer error and lag | Buffering/retries; node-by-node | Data infra lead | Lag above X: pause maintenance |
| 2 | Ingestion into analytics store failed silently | M | M | Gap detection in metric counts | Completeness checks | Analytics eng | Gap found: halt |
| 3 | Product depended on metrics more than assumed | M | H | Feature dependency map gaps | Map dependencies; fallbacks | PM | n/a |
| 4 | Capacity work started before maintenance verified | L | M | Skipped verification | Gate | EM | Not verified: do not proceed |
| 5 | Rollback not possible | L | M | n/a | Snapshot | Infra | n/a |

**Watch list.** Retention loss; replay cost.

### TOP 3
1. That the broker maintenance will be invisible to the metrics flow (producers/consumers tolerate it).
2. That metrics are not so critical that a gap or backlog goes unnoticed by customers.
3. That a data loss or gap can be detected and repaired afterwards.

## N11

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

## N12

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

## N13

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

## N14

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

## N15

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

## N16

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

## N17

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

## N18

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

## N19

**Decision:** Keep building the AI-era Slack alternative and grow paying users. **Intended outcome:** A viable collaboration product. **Horizon:** 18 months. **Reversibility:** Two-way for strategy; cash is spent.

**The failure, declared.** It is January 2028. The product has failed badly. Paying users stayed tiny. Teams did not leave Slack or Teams because of switching costs and network effects, and the AI features arrived inside incumbents. After years of spend, burn exceeded revenue, the relaunch did not shift retention, and the company wound down or sold at a low price despite having raised nearly $49M.

**Summary.** Risks: network effects and switching costs of incumbents; AI collaboration features becoming a bolt-on of Slack and others; and a long, expensive build with a thin pay signal. Actions: define paying-user and retention targets for the relaunch, choose a wedge where incumbents are weak, and set a spend ceiling tied to those targets.

| # | Cause | L | I | Tripwire | Mitigation | Owner | Kill criterion |
|---|---|---|---|---|---|---|---|
| 1 | Teams would not switch from incumbents | H | H | Trial to paid conversion; team-wide adoption | Narrow wedge; import/bridge | CEO | Conversion under X% after 2 quarters: change strategy |
| 2 | Incumbents shipped the same AI features | H | H | Incumbent announcements | Differentiate on workflow, not features | CPO | n/a |
| 3 | Thesis that AI changes collaboration was not demonstrated by usage | M | H | Usage of AI features | Measure | PM | AI usage low: rethink thesis |
| 4 | Burn without revenue milestones | M | H | Months of runway; spend vs paid users | Spend gates | CFO | Runway below 12 months with weak growth: scale down |
| 5 | Relaunch hype without retention | M | M | Cohort retention | Retention focus | Growth | n/a |

**Watch list.** Team morale; investor patience.

### TOP 3
1. That customers will move a team's communication off Slack/Teams despite switching costs and network effects.
2. That AI-era collaboration is a differentiated thesis that incumbents will not copy.
3. That the remaining cash lasts long enough to reach paying-user traction.

## N20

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
