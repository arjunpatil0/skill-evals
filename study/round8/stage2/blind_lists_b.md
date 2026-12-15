## N1

### List V
1. That full-scale recovery will work when needed, though no drill has ever been run.
2. That in-region monitoring and in-region health checks will still report and route correctly during a regional failure.
3. That a single rate-limited recovery attempt, with control-plane data on instance disks, is enough when many instances fail together.

### List W
1. Monitoring and recovery tooling sit inside the failure domain, so a regional event disables the response.
2. K8s control-plane data lives on instance-attached disks with no proven off-instance recovery.
3. Full-scale recovery has never been run, so every recovery assumption is untested.

### List X
1. The failover and monitoring path depends on the region it is supposed to protect (circular dependency).
2. Assumption that single-shot, rate-limited auto-recovery is enough when many instances fail at once.
3. Assumption that the full-scale recovery programme will work without having been drilled; control-plane data on instance disks is recoverable.

### List Y
1. Monitoring and the global console health check run inside the region, so a regional failure may blind the team and mislead global routing at the same moment.
2. Automatic instance recovery is a single, rate-limited attempt, and Kubernetes control-plane data sits on instance-attached secondary disks, so a mass failure would leave many control planes unrecovered.
3. Full-scale recovery has never been drilled, so the assumption that the region can be brought back from a large outage before the programme finishes is untested.

## N2

### List V
1. The primary DB's failover path assumes the same datacenter survives, which contradicts the "lose a whole datacenter" claim.
2. Failover is manual, so it depends on human availability during the worst moment.
3. The resilience and capacity dates are taken as given with no fallback if they slip.

### List W
1. The claim that the infrastructure survives the loss of a whole datacenter assumes database failover works, but failover is manual and prefers a same-datacenter replica, which fails when that datacenter is the one lost.
2. A human must supervise failover, so recovery speed depends on staff being available and on the procedure working under pressure.
3. The plan assumes no major incident happens before the resilience work and new datacenter space land in the coming weeks and months.

### List X
1. That the infrastructure survives the loss of a whole datacenter, when database failover is manual and prefers the same datacenter.
2. That a qualified human is available and fast enough at the moment of failover.
3. That year-end resilience work and new datacenter space arrive on time, before an incident does.

### List Y
1. That capacity for a whole-datacenter loss implies the database layer can also survive it.
2. That the same-datacenter replica preference is safe in a datacenter-level event.
3. That a human can be found and can perform the manual failover quickly enough, never having rehearsed it at pace.

## N3

### List V
1. It assumes reliability work can proceed alongside normal operation without itself causing incidents, though changes to a live platform are a main source of outages.
2. It assumes the reliability commitments and the work behind them are specific and resourced enough to move availability, when nothing here names a measurable target or mechanism.
3. It assumes a monthly availability report reflects real user experience and will prompt fixes, though a report only describes the past and can hide short or partial outages.

### List W
1. That doing reliability work on a live, always-used system will not itself cause outages.
2. That the public commitments are achievable given current architecture and load growth.
3. That reliability work will keep its staffing against feature pressure.

### List X
1. No numeric reliability target exists, so the plan cannot detect that it is failing.
2. Reliability changes made on the live system can cause the outages they aim to prevent.
3. A monthly aggregate report hides short severe incidents and lags the problem.

### List Y
1. That reliability effort, as opposed to measured availability, is on track to meet the public commitments.
2. That reliability changes made during normal operation do not themselves cause outages.
3. That a monthly availability report will reveal problems soon enough to act on.

## N4

### List V
1. That the redundant path is verified healthy at the moment the job acts (checks are not stale or incomplete).
2. That automated recovery and roll-back will work when the datacenter connectivity itself is the failure.
3. That such work is "generally no customer impact", so no human triage is needed.

### List W
1. The "no customer impact" assumption fails when the redundant path is degraded, shares the same fault, or is taken down by the same job.
2. The pre-job safety checks assume the redundant path stays healthy for the whole job, but they only check at one moment and may miss changes mid-job.
3. Automated recovery and roll-back depend on the same datacenter connectivity, so a job that cuts connectivity also removes the means to undo it, with no human triage to catch it.

### List X
1. Roll-back and recovery rely on the connectivity the job may break.
2. "No customer impact" is treated as certain, so no human reviews the rare high-impact job.
3. Redundancy is checked once before the job and not while it runs.

### List Y
1. That recovery and roll-back remain possible when the work itself severs the connectivity they depend on.
2. That the redundant path is healthy and has capacity throughout the job, not only when it was checked.
3. That the safety checks reliably detect an unsafe job, so no human triage is needed.

## N5

### List V
1. That a first spacecraft will survive launch and early operations and work as built.
2. That relative-navigation algorithms will perform on real targets as in simulation and ground tests.
3. That the planned sequence can run unchanged after launch (targets, orbit and timing as expected).

### List W
1. First flight with no heritage: an early subsystem failure ends the whole sequence.
2. The rideshare orbit and timing are outside Otter's control and may not suit the targets.
3. Relative navigation is unproven against real objects and has no defined fallback.

### List X
1. That the vehicle arrives and commissions healthy after launch and deployment on a first flight.
2. That relative-navigation algorithms behave on real sensors and uncooperative objects as they did on the ground.
3. That the planned sequence can run unchanged, with no branch for off-nominal events.

### List Y
1. It assumes the launch happens on 1 October and the spacecraft deploys, powers up and communicates correctly, though it is the company's first servicing vehicle with no flight heritage.
2. It assumes the relative-navigation algorithms work against real, uncooperative objects as they did in simulation and ground tests.
3. It assumes the planned sequence can run unchanged, whereas rideshare orbit, target availability, debris and anomalies are likely to force re-planning, and docking is only a secondary goal.

## N6

### List V
1. The nozzle change may address a symptom, not the true root cause of the motor problems.
2. The fix has no flight proof, yet it carries a customer's full satellite batch.
3. Motor-to-motor variation means a limited test set may not cover the flight units.

### List W
1. That the investigation found the true cause, so the nozzle improvements actually fix the failure.
2. That test evidence for the improved motors is enough to represent the flight motors.
3. That the date and payload pressure will not override a no-go signal.

### List X
1. That the nozzle changes address the real cause, and no other motor failure mode remains.
2. That the schedule date outranks readiness evidence for a flight carrying a customer's constellation.
3. That ground and previous-flight data represent conditions on this launch.

### List Y
1. It assumes the nozzle improvements fix the root cause of the earlier solid rocket motor problems, though a limited number of flights and tests cannot prove that.
2. It assumes the launch holds the planned date, but a return to flight after a stand-down is prone to slips from weather, hardware, range or further findings.
3. It assumes nothing else in a vehicle with a short flight history fails, and that the payload reaches the planned trajectory, with valuable satellites riding on it.

## N7

### List V
1. The inter-campus links carry shared capacity, so rerouting assumes alternate capacity is free, and planned work removing capacity may leave too little during busy periods.
2. Automated rerouting is assumed to work as designed when a path is impaired, but it may be slow, wrong or overloaded, especially if work and a fault coincide.
3. The next round of work is assumed to be like earlier rounds, without checking that the work itself, such as a config change, cannot impair several paths at once.

### List W
1. That alternate capacity is truly sufficient when a shared path is removed.
2. That automated rerouting will behave safely (no congestion or flapping) during planned work.
3. That planned work can be rolled back quickly if impact appears.

### List X
1. That alternate capacity remains sufficient while planned work has reduced the available paths.
2. That automated rerouting acts correctly and fast enough under shared-capacity congestion.
3. That planned work needs no extra safeguards because it is routine.

### List Y
1. Planned work may remove the same alternate capacity that rerouting needs during a fault.
2. Shared capacity means rerouted traffic can congest healthy links.
3. The combination of planned work plus a fault has not been shown to behave well.

## N8

### List V
1. It assumes runtime configuration values are consistent across services and releases, so a bad or mismatched value could change transport behaviour fleet-wide.
2. It assumes the optimised gRPC path is safe for every customer, while the legacy HTTP fallback is per-customer and may be rarely used and poorly tested when needed.
3. It assumes the normal release pipeline catches faults before production, though problems tied to configuration and transport may appear only at scale.

### List W
1. That runtime configuration values are valid and safe at every release, with no validation or staged rollout.
2. That the legacy HTTP fallback works as well as gRPC, though it is used less.
3. That the normal release pipeline catches transport and config regressions before customers see them.

### List X
1. That runtime configuration values are always valid and read compatibly across versions.
2. That both transports (gRPC and the HTTP opt-out) behave equivalently and are equally tested.
3. That the normal pipeline would catch a bad release before it reaches everyone.

### List Y
1. Runtime config can change production behaviour without passing the release pipeline.
2. The legacy HTTP path is under-tested relative to gRPC and breaks first.
3. Config values and releases interact in combinations nobody tests.

## N9

### List V
1. An untested feature sits in the production checkpoint path and can corrupt or lose state.
2. The toggle off may not reverse changes already made, leaving state inconsistent.
3. The proxy is a single point in front of both databases, with no stated bypass.

### List W
1. That flipping the toggle off fully reverts the effect, including data already written.
2. That the untested new proxy feature is correct on real checkpoint traffic.
3. That the proxy keeps both databases consistent through the migration.

### List X
1. That switching the toggle off cleanly undoes any effect, including data already written.
2. That a feature in a production data path is safe to test live with full traffic.
3. That the proxy correctly keeps the old and successor databases consistent.

### List Y
1. It assumes the feature in the proxy layer behaves correctly under real production traffic, though it is switched on only for testing.
2. It assumes a fault in the proxy affects only testing, when checkpointing routes through it and a failure could lose or corrupt checkpoints for all customers.
3. It assumes the toggle can be turned off quickly and safely, and that the proxy can still route correctly to the current database when the feature misbehaves.

## N10

### List V
1. Broker maintenance can interrupt or delay metrics delivery despite the claim it keeps flowing.
2. Producers may lack buffering, so metrics lost during maintenance are gone for good.
3. Replays can duplicate or reorder data in the analytics store with no visible alarm.

### List W
1. It assumes maintenance on the broker cluster can be done without interrupting publishing, so metrics stay continuous, though the broker is a single path for the product's data.
2. It assumes the cluster has enough headroom during maintenance and capacity work, which may reduce capacity at the time it is needed.
3. It assumes ingestion into the analytics store keeps up and customers will not see gaps, lag or duplicates, with no backup path or catch-up plan stated.

### List X
1. That the broker keeps accepting and retaining metrics throughout maintenance without loss.
2. That the ingestion side catches up before retention expires if it falls behind.
3. That the maintenance runs as planned, without a node or partition failing mid-way.

### List Y
1. That the broker maintenance will be invisible to the metrics flow (producers/consumers tolerate it).
2. That metrics are not so critical that a gap or backlog goes unnoticed by customers.
3. That a data loss or gap can be detected and repaired afterwards.

## N11

### List V
1. That it is safe to defer operational setup (monitoring, limits, recovery) until after production use starts.
2. That the new disk layer will not affect other queues in the same broker.
3. That the new lifecycle path's load and failure modes are understood.

### List W
1. Going live before monitoring, alerting and limits exist means failures will not be noticed in time.
2. Two new components launch at once, so a fault cannot easily be attributed or isolated.
3. Disk exhaustion with no alarm can stall the broker and other queues.

### List X
1. That the new disk layer will not fail or fill before the setup is finished.
2. That a failure would be noticed and handled without the unfinished operational setup.
3. That nothing important depends on the new event-lifecycle queue yet.

### List Y
1. It assumes the unfinished operational setup, such as monitoring, alerting, backups or capacity limits, is not needed in the first weeks, though that is when new storage fails.
2. It assumes the new disk layer performs and stays reliable under production load, with no soak time.
3. It assumes a problem with the new queue stays contained, though it is part of ongoing infrastructure work and may share the broker with other queues, and there is no stated fallback.

## N12

### List V
1. That services at the new data center reach AWS-held state with acceptable latency and reliability.
2. That customers see no change while compute and state are separated.
3. That the schedule to open the data center holds and the cutover fits it.

### List W
1. That execution services in the new data center can reach AWS-held state with acceptable latency and reliability.
2. That the cutover schedule can stay tied to the opening date without forcing a risky switch.
3. That all dependencies on the current environment are known.

### List X
1. It assumes the new data center work can touch AWS-held state or its connectivity without disrupting execution services that depend on it.
2. It assumes the schedule can match the data center's opening date, though external build and delivery dates often slip and a fixed schedule leaves no slack.
3. It assumes execution services stay unchanged for customers, when adding a site usually changes latency, routing, replication and failure paths.

### List Y
1. Cross-site access to state held in AWS introduces new latency and failure modes.
2. The schedule is bound to the opening date, creating pressure to skip validation.
3. "Unchanged for customers" ignores that the preparation itself changes live paths.

## N13

### List V
1. The alternate path likely shares dependencies with AWS and may fail in the same event.
2. The fallback is a manual, untested step for development, not a rehearsed failover.
3. Bypassing CloudFront may overload or expose the origin.

### List W
1. It assumes CloudFront and the AWS connectivity behind it stay up, and that a single provider failure does not take customer access down.
2. The alternate path is assumed to be available in a failure, but it relies on the same provider and may fail with it.
3. The alternate path is known only to development, outside the configuration, so it may be untested, undocumented or not scaled for customers, and gives no relief to customers.

### List X
1. That the alternate path works during a real CloudFront or AWS connectivity failure, having never been exercised under one.
2. That relying on AWS for connectivity does not make the alternate path fail along with the primary.
3. That development-only access is enough while customers have no path of their own.

### List Y
1. That the alternate network path works independently of the AWS failure that might affect CloudFront.
2. That development can execute the manual reroute fast enough when needed.
3. That AWS connectivity itself will remain available.

## N14

### List V
1. That automatic failover will trigger on a degraded (rather than fully failed) regional data store.
2. That retry and circuit-breaker settings dampen rather than amplify failure.
3. That redirecting traffic manually can be done fast enough, and that one shared service can fail without taking down every product.

### List W
1. A single shared internal service sits under many products, so any degradation spreads widely, and the plan does not isolate it from the planned work.
2. It assumes automatic failover covers the problem, but redirecting away from a failing region is otherwise manual, and caches, regional data stores and retries may behave badly during the work.
3. It assumes retry and circuit-breaker controls limit the damage, though retries can add load and cause a storm on the remaining capacity.

### List X
1. One shared service couples all products, so a regional fault is multi-product.
2. Regional redirection is manual for the failures automatic failover misses.
3. Retries and caches in the request path can amplify load during planned work.

### List Y
1. That the surviving region has capacity and a warm cache to take redirected traffic.
2. That the manual redirect happens fast enough, and that automatic failover covers the failure that actually occurs.
3. That retry and circuit-breaker settings do not amplify load on the shared service during the provider's work.

## N15

### List V
1. That the new component's change-stream handling is correct across restarts and failures.
2. That per-connection authorisation filtering is unchanged and correct.
3. That the primary data store can absorb the reconnect and read load during the deploy.

### List W
1. That the new version resumes the change stream without losing, duplicating or reordering updates.
2. That authorisation filtering produces the same results after the new component's output.
3. That sync servers and clients ride through the component restart without a resync storm.

### List X
1. The component is a single path for all live updates, so a stall silently stops them.
2. Authorisation depends on event format, which a new version could change and leak data.
3. A gap at restart can leave clients with permanently missing updates.

### List Y
1. It assumes the new version reads the change stream correctly and keeps pace, though a bug could drop, duplicate or reorder updates that the sync servers then push on.
2. It assumes the authorisation filters on the sync servers still apply correctly to whatever the new version emits, so a mismatch could leak data across clients.
3. It assumes sync servers and the data store tolerate the restart and deploy without a reconnect surge, and that a rollback is available and quick.

## N16

### List V
1. That the observed failover configuration issue is harmless because it was not recorded as a problem.
2. That failover in the IMS core works, though not tested after the chassis change.
3. That configuration of the 2020 replacement matches the rest of the core.

### List W
1. A known failover issue in the IMS core was never ticketed, so it has no owner or fix.
2. The core's failure has national and emergency-calling impact with no stated fallback.
3. The 2020 hardware change may have left the failover configuration mismatched.

### List X
1. It assumes the unrecorded failover configuration issue in the IMS core is harmless, though with no problem ticket nobody owns or fixes it.
2. It assumes the 2020 chassis replacement left the core's failover behaviour correct, with no sign that it was verified.
3. It assumes failover will work the first time it is needed in a real fault, since the issue was seen but never tested or resolved, and a national network magnifies the impact.

### List Y
1. That the failover configuration issue seen last October is harmless or already resolved, with no ticket or analysis.
2. That IMS core failover will work when a real fault occurs.
3. That configuration after the 2020 chassis replacement matches what failover expects.

## N17

### List V
1. Lab validation is treated as proof for production behaviour.
2. A worldwide rollout exposes many regions before a production-only defect is seen.
3. Shared servers couple Teams and Exchange Online, so one bug hits both.

### List W
1. It assumes lab testing reflects production traffic, scale and configurations, so faults that only show on real servers will not appear until the rollout is widespread.
2. It assumes the change cannot interact badly with servers shared by Teams and Exchange Online, so one fault could hit both services at once.
3. It assumes a worldwide rollout over weeks can be stopped and reversed fast enough, with staged deployment and monitoring catching a regression before it reaches many regions.

### List X
1. That lab testing represents real production load and traffic mix.
2. That staged rollout and monitoring will catch the problem before it spreads worldwide.
3. That a change to shared servers will not couple failure across Teams and Exchange Online.

### List Y
1. That lab testing reflects real production traffic and load on the shared servers.
2. That the rollout is staged with health gates that halt it before a global effect.
3. That a fault would stay contained rather than hitting both Exchange Online and Teams.

## N18

### List V
1. Large studio customers can build the tool themselves, which makes them both proof and threat.
2. AI video generation is commoditising, eroding differentiation.
3. Few large contracts and small seed runway make revenue and cash concentrated.

### List W
1. It assumes big studios named as customers will keep spending, grow and expand, though they can build in-house or cut budgets, and a few large accounts mean concentration risk.
2. It assumes $3.9M of seed money is enough to reach the next stage, which is a small amount for a company selling to large studios.
3. It assumes mobile game ad creative stays a large, growing market and that AI video tools from ad networks or platforms do not make a standalone product redundant.

### List X
1. That large studios will keep paying (and expand) rather than treat the product as a replaceable or in-housable tool.
2. That AI video-ad automation will not be commoditised by ad platforms and big-studio tooling.
3. That seed funding provides enough runway to reach the next round at the sales cycle length of large studios.

### List Y
1. That a small group of large studios will keep buying, and enough more can be won to grow.
2. That the product stays ahead of in-house tools and foundation-model vendors in video ads.
3. That the seed funding lasts long enough to reach sustained revenue.

## N19

### List V
1. That customers will move a team's communication off Slack/Teams despite switching costs and network effects.
2. That AI-era collaboration is a differentiated thesis that incumbents will not copy.
3. That the remaining cash lasts long enough to reach paying-user traction.

### List W
1. That enough teams will leave or supplement their existing chat tool for a new one because of AI.
2. That incumbents will not close the AI feature gap with their distribution advantage.
3. That the remaining cash lasts long enough to produce retained paying users.

### List X
1. It assumes AI changes collaboration enough that people will switch from Slack and similar tools, though workplace chat has strong network effects and high switching costs.
2. It assumes enough paying users can be won with the relaunch before cash runs out, although the first version came out only in late 2025 and growth is not yet shown.
3. It assumes the company, which sold its earlier business, can execute a very different product, and that large rivals will not add the same AI features.

### List Y
1. Switching costs and network effects around Slack make adoption by whole teams very hard.
2. Incumbents can add AI to their own products and close the "AI-era" gap.
3. A relaunch after two years suggests product-market fit is not yet found, and the plan has no measurable milestone.

## N20

### List V
1. With feeder B open, the zone has no feeder redundancy and any feeder A fault tests the backup.
2. The generators that failed their load test the day before are the only backup, with unresolved cause.
3. The central generator bank with one PLC and a five-minute UPS leaves almost no time for a manual response.

### List W
1. That the generator bank will carry the load if feeder A fails, despite the failed load test on 14 October.
2. That the manual standby transfer can happen within the roughly five minutes the UPS can bridge.
3. That a single feeder will stay up for the whole repair window with no coincident fault.

### List X
1. With feeder B open, the site has no redundant utility feed, so 2N becomes a single path, and a fault on feeder A leaves only generators and about five minutes of UPS.
2. It assumes the generators and their PLC are reliable, even though a load test just exposed issues and the standby utility transfer is manual and campus-wide.
3. It assumes the repairs finish quickly and the breaker can be closed safely, with no surprise on re-energising.

### List Y
1. That the generators and their dual PLC will start and carry the load within about five minutes, given issues in the 14 October test.
2. That feeder A stays healthy for the whole repair window, with feeder B open.
3. That the manual standby utility transfer and the breaker closure on feeder B go correctly and quickly under pressure.
