## N1

### List V
1. Monitoring and the global console health check run inside the region, so a regional failure may blind the team and mislead global routing at the same moment.
2. Automatic instance recovery is a single, rate-limited attempt, and Kubernetes control-plane data sits on instance-attached secondary disks, so a mass failure would leave many control planes unrecovered.
3. Full-scale recovery has never been drilled, so the assumption that the region can be brought back from a large outage before the programme finishes is untested.

### List W
1. Recovery will work at full scale although no drill has ever shown it.
2. Detection and routing (monitoring, health check) will still function while the region is impaired.
3. A single rate-limited auto-recovery attempt per instance suffices, and control-plane data on instance disks survives the same failure that kills the instances.

### List X
The plan assumes that recovery at full scale will work, although no full-scale drill has ever been run and the programme is not finished.
It assumes that monitoring and the global-routing health check can be trusted during a regional fault, when both run inside the region they are supposed to watch.
It assumes that one rate-limited recovery attempt per instance and control-plane data on instance-attached disks will survive a correlated failure, when both are likely to fail together.

### List Y
1. The recovery plan has never been exercised at full scale, so every other mitigation is unproven.
2. Monitoring and the health check sit inside the region, so a regional fault hides itself and misroutes traffic.
3. Control-plane data lives on disks attached to the instances that fail, so recovery can mean data loss.

### List Z
1. The region can recover itself at scale, though no full-scale recovery has ever been run (untested recovery usually fails on a circular dependency).
2. Monitoring and the global-routing health check can be trusted while living inside the region they judge.
3. One rate-limited automatic recovery attempt per instance (with control-plane data on instance-attached disks) survives a correlated, many-instance failure.

## N2

### List V
The plan assumes that having capacity to lose a datacenter means the service can recover from it, when the database layer fails over manually and slowly.
It assumes that a human supervisor will be available and effective during a failover, with a procedure that prefers a replica in the same datacenter that may be the one that failed.
It assumes that the resilience improvements and the new datacenter space will arrive on time, so the plan carries on as is with no fallback if they slip.

### List W
1. The database failover is manual and prefers a replica in the same datacenter, so a datacenter loss hits the one layer that cannot recover quickly.
2. The claimed datacenter-loss survival has never been shown end to end for the database layer.
3. The mitigation dates (year-end, new space in weeks) are optimistic and the plan has no interim fallback if they slip.

### List X
1. The claim that the infrastructure survives the loss of a whole datacenter assumes database failover works, but failover is manual and prefers a same-datacenter replica, which fails when that datacenter is the one lost.
2. A human must supervise failover, so recovery speed depends on staff being available and on the procedure working under pressure.
3. The plan assumes no major incident happens before the resilience work and new datacenter space land in the coming weeks and months.

### List Y
1. A whole-datacenter loss is covered, though the primary-DB procedure targets a replica in the same datacenter that would be gone.
2. A human will be available and fast enough to supervise failover, with the limit on speed accepted as tolerable.
3. Planned resilience work and new datacenter space land before the failure that needs them.

### List Z
1. The standard failover prefers a replica in the same datacenter, which is the one lost in the scenario the redundancy claim covers.
2. A human supervisor can decide and execute database failover quickly enough, under incident conditions, to meet the recovery time customers need.
3. New datacenter space and the resilience work arrive before a serious failure does.

## N3

### List V
1. The reliability work is carried out on the live platform, so its own changes can cause the outages it aims to prevent.
2. Demand growth is outpacing capacity and reliability improvements.
3. Public commitments plus a monthly report leave no room for an honest miss without losing trust.

### List W
1. The ongoing reliability work will itself not cause incidents on a platform with no quiet hours.
2. Concentrating on reliability addresses the actual dominant failure causes, which the plan never names.
3. Public commitments and a monthly report will produce measurable improvement, rather than just document the current level.

### List X
1. It assumes reliability work can proceed alongside normal operation without itself causing incidents, though changes to a live platform are a main source of outages.
2. It assumes the reliability commitments and the work behind them are specific and resourced enough to move availability, when nothing here names a measurable target or mechanism.
3. It assumes a monthly availability report reflects real user experience and will prompt fixes, though a report only describes the past and can hide short or partial outages.

### List Y
The plan assumes that publicly stated commitments and blog posts mean reliability is actually improving, when no target, mechanism or measured result is given.
It assumes that making reliability changes on a platform used around the clock will not itself cause incidents.
It assumes that keeping normal operation and a monthly availability report is enough, when averages can hide severe short outages and normal operation may be what produced the failures.

### List Z
1. Concentrating on reliability while running normal operations reduces outages, with no measurable target or owner behind it.
2. Reliability work itself can be done live on a 24/7 platform without causing incidents.
3. A monthly availability report is a sufficient signal to catch regressions.

## N4

### List V
1. The generated instructions are correct, so passing safety checks means the job is safe (the checks cannot verify intent).
2. The redundant path stays healthy for the duration of the job, not only when it was checked.
3. Rollback and recovery will work when the job has impaired the very datacenter connectivity they run over.

### List W
1. Automated recovery and rollback depend on the same connectivity the job may break.
2. The redundant-path health confirmation can pass while the path is not actually safe.
3. Removing human triage assumes optical work is benign, so a bad job runs unchecked and at scale.

### List X
1. Automated recovery and roll-back will work after a bad job, though they depend on the same datacenter connectivity the job can cut.
2. Optical work needs no human triage because it generally has no customer impact.
3. A pre-job health check and safety checks establish that the redundant path stays healthy for the whole job.

### List Y
The plan assumes that these jobs never cut customer traffic, and removes human triage on the strength of a generalisation.
It assumes that the safety checks and redundant-path health check prove a job is safe, when they may miss shared faults or novel failures.
It assumes that automated recovery and roll-back will work, although they depend on the same datacenter connectivity the job may have broken.

### List Z
1. The "no customer impact" assumption fails when the redundant path is degraded, shares the same fault, or is taken down by the same job.
2. The pre-job safety checks assume the redundant path stays healthy for the whole job, but they only check at one moment and may miss changes mid-job.
3. Automated recovery and roll-back depend on the same datacenter connectivity, so a job that cuts connectivity also removes the means to undo it, with no human triage to catch it.

## N5

### List V
1. First-flight commissioning faults can end the mission before any demonstration happens.
2. Relative navigation against real, uncooperative objects may not perform as modelled.
3. The planned sequence assumes each step succeeds, with no tested fallback to a reduced-objective mission.

### List W
1. The first-ever spacecraft survives launch and commissions fully, so the sequence can start at all.
2. Relative-navigation sensing and algorithms work on real targets in the real lighting and dynamics, not just in simulation.
3. The targets are where the team expects, and cooperative enough to approach without the sequence needing to be changed.

### List X
The plan assumes that a first-ever spacecraft will launch on time and commission without a fault that ends or shortens the mission.
It assumes that relative-navigation algorithms tested on the ground will work against real objects in orbit.
It assumes that the planned sequence can simply run step by step, with no stated plan for partial success or a slip in early steps.

### List Y
1. A first-of-its-kind spacecraft will commission cleanly on its first flight, so the nominal sequence can start on schedule.
2. Relative-navigation algorithms proven on the ground will work against real, uncooperative objects in orbit.
3. The rideshare ride (schedule, orbit, separation) will give the conditions the plan needs.

### List Z
1. It assumes the launch happens on 1 October and the spacecraft deploys, powers up and communicates correctly, though it is the company's first servicing vehicle with no flight heritage.
2. It assumes the relative-navigation algorithms work against real, uncooperative objects as they did in simulation and ground tests.
3. It assumes the planned sequence can run unchanged, whereas rideshare orbit, target availability, debris and anomalies are likely to force re-planning, and docking is only a secondary goal.

## N6

### List V
1. The investigation may not have found every cause of the motor problems.
2. Pressure to resume flying pushes the launch past unresolved items.
3. The modified nozzle has limited flight and test history.

### List W
The plan assumes that the nozzle improvements fix the actual cause of the earlier solid rocket motor problems, which may not be fully understood.
It assumes that ground testing and the investigation make the flight safe, when behaviour in flight may differ and the issue may be intermittent.
It assumes that the planned date and trajectory will hold, and that carrying a customer's satellites is an acceptable way to prove the fix.

### List X
1. The nozzle improvements fix the actual root cause of the earlier anomalies, rather than a symptom.
2. Past anomalies were limited to the nozzle, with no other flight-affecting issue in the motors.
3. The launch date is worth keeping; the schedule will not push the team past a doubt on the pad.

### List Y
1. The nozzle improvements address the true root cause of the earlier solid-motor problems.
2. A modified motor behaves in flight as test data predicted, on the first flight after the stand-down.
3. The launch will go on the planned date and place the payload on the planned trajectory without any anomaly.

### List Z
1. It assumes the nozzle improvements fix the root cause of the earlier solid rocket motor problems, though a limited number of flights and tests cannot prove that.
2. It assumes the launch holds the planned date, but a return to flight after a stand-down is prone to slips from weather, hardware, range or further findings.
3. It assumes nothing else in a vehicle with a short flight history fails, and that the payload reaches the planned trajectory, with valuable satellites riding on it.

## N7

### List V
1. Alternate capacity is enough for the traffic while planned work is under way and an unplanned fault happens as well.
2. Automated rerouting acts correctly in a situation it has never seen, not only in a clean single failure.
3. Planned work does not itself impair a path in a way that automation will misread or mishandle.

### List W
1. Planned work lowers capacity at the time rerouting needs it most.
2. Alternate paths may lack headroom or be impaired too.
3. Automated rerouting can cause oscillation or congestion when several links are affected.

### List X
1. Alternate capacity with real headroom exists at the moment planned work removes some of it.
2. Automated rerouting behaves correctly under partial or flapping impairment, not just clean link loss.
3. The next round of planned work is as safe as earlier rounds, with no separate pre-check.

### List Y
1. The inter-campus links carry shared capacity, so rerouting assumes alternate capacity is free, and planned work removing capacity may leave too little during busy periods.
2. Automated rerouting is assumed to work as designed when a path is impaired, but it may be slow, wrong or overloaded, especially if work and a fault coincide.
3. The next round of work is assumed to be like earlier rounds, without checking that the work itself, such as a config change, cannot impair several paths at once.

### List Z
The plan assumes that automated rerouting will find enough spare capacity on shared links when planned work removes a path.
It assumes that planned work is safe because it is planned, with no check that it overlaps with load peaks or other faults.
It assumes that the inter-campus links fail independently, when they may share physical or control-plane dependencies.

## N8

### List V
1. Runtime configuration values can change safely without going through the same gates as a code release.
2. The legacy HTTP opt-out path stays correct while releases continue, though it is exercised by few customers.
3. The normal pipeline catches a bad release before it reaches all production.

### List W
1. It assumes runtime configuration values are consistent across services and releases, so a bad or mismatched value could change transport behaviour fleet-wide.
2. It assumes the optimised gRPC path is safe for every customer, while the legacy HTTP fallback is per-customer and may be rarely used and poorly tested when needed.
3. It assumes the normal release pipeline catches faults before production, though problems tied to configuration and transport may appear only at scale.

### List X
The plan assumes that runtime configuration values will always be present and correct when services read them, including during releases.
It assumes that the gRPC and legacy HTTP paths behave the same, so the opt-out path is as well tested as the default.
It assumes that the normal release pipeline will catch problems from mixed versions during rollout, with nothing in the plan that tests that case.

### List Y
1. Runtime configuration values are released broadly without staged validation.
2. The only fallback from the new transport is a per-customer opt-out, too slow for a global incident.
3. The normal release pipeline lacks automatic rollback on health regressions.

### List Z
1. The release pipeline tests the combinations of config value and transport that production actually has.
2. Runtime configuration values are always valid, present and consistent across services at deploy time.
3. The legacy HTTP opt-out path works equivalently to gRPC, though it is used less.

## N9

### List V
1. Leaving an under-test proxy feature on in the production checkpoint path is safe because the toggle can switch it off.
2. Checkpoint reads and writes stay consistent while traffic is routed between the current database and the successor.
3. Testing in production without defined metrics or abort thresholds will catch a defect before customers lose state.

### List W
1. A feature under test sits in the live checkpoint path with customer data.
2. Rollback is not clean if the successor database has taken writes the old one has not.
3. No exit criteria or date exists for the toggle.

### List X
1. Turning the toggle off restores a good state, though the feature may already have written or routed data wrongly.
2. Production testing of a feature in the checkpoint path is low-risk, with problems detectable before they spread.
3. The proxy feature behaves equally for both the current and successor databases under real load.

### List Y
The plan assumes that a feature still being tested can safely stay on in production for a core function such as checkpointing.
It assumes that the toggle can be turned off cleanly, even after the feature has changed routing or written data.
It assumes that routing between the old and new databases stays consistent, with no stated check that would detect divergence before customers do.

### List Z
1. It assumes the feature in the proxy layer behaves correctly under real production traffic, though it is switched on only for testing.
2. It assumes a fault in the proxy affects only testing, when checkpointing routes through it and a failure could lose or corrupt checkpoints for all customers.
3. It assumes the toggle can be turned off quickly and safely, and that the proxy can still route correctly to the current database when the feature misbehaves.

## N10

### List V
1. It assumes maintenance on the broker cluster can be done without interrupting publishing, so metrics stay continuous, though the broker is a single path for the product's data.
2. It assumes the cluster has enough headroom during maintenance and capacity work, which may reduce capacity at the time it is needed.
3. It assumes ingestion into the analytics store keeps up and customers will not see gaps, lag or duplicates, with no backup path or catch-up plan stated.

### List W
1. The broker cluster tolerates maintenance without losing or delaying metrics beyond what the product can absorb.
2. The ingest side catches up cleanly after any backlog, with no gaps or double counting.
3. The product degrades gracefully if metrics stall, as nothing customer-facing depends on their freshness.

### List X
The plan assumes that broker maintenance will not interrupt or lose execution metrics, with no stated test of client behaviour during restarts.
It assumes that the product and analytics store tolerate delayed, missing or duplicated metrics without anyone noticing.
It assumes that maintenance and then capacity work will finish on schedule, with enough headroom in the cluster while brokers are out.

### List Y
1. A rolling maintenance of the broker cluster will not interrupt or lose metric messages, though nothing in the plan shows buffering or replication checks.
2. Downstream ingestion into the analytics store tolerates lag and replay without double counting or gaps.
3. Customers will see no difference during the work, with no degraded-mode behaviour designed for a stalled pipeline.

### List Z
1. Maintenance on the broker can cause lag or data loss in the metrics stream.
2. Producers may drop data or block when the broker is unavailable.
3. Retention may be too short to recover missed metrics.

## N11

### List V
The plan assumes that the unfinished operational setup is not needed for safe operation, when it likely includes monitoring, alerting and recovery.
It assumes that the new disk layer will behave in production as in testing, and that any problem stays inside one queue on a shared broker.
It assumes that the remaining setup will really be finished in the following weeks, with no rollback plan for the events already in the queue.

### List W
1. The unfinished operational setup (alerts, backup, capacity limits, runbooks) is not needed in the first weeks.
2. A fault in the new queue or disk layer stays confined to that queue and does not affect the rest of the broker.
3. The two new things, disk layer and publishing path, are individually sound, so a problem will be diagnosable.

### List X
1. Production traffic goes onto a queue whose operational setup is incomplete.
2. There is no tested failover or restore for the new disk layer.
3. The follow-up setup is deferred by weeks, with nothing forcing it to land.

### List Y
1. It is safe to put the new queue in production before the operational setup (alerting, backup, runbooks) is completed.
2. The new disk layer performs at production load and fails gracefully, with no soak or failure-injection evidence.
3. The incomplete setup will actually be finished in the following weeks, after the queue is already carrying live events.

### List Z
1. It assumes the unfinished operational setup, such as monitoring, alerting, backups or capacity limits, is not needed in the first weeks, though that is when new storage fails.
2. It assumes the new disk layer performs and stays reliable under production load, with no soak time.
3. It assumes a problem with the new queue stays contained, though it is part of ongoing infrastructure work and may share the broker with other queues, and there is no stated fallback.

## N12

### List V
1. Execution services can run from the new data center against state held in AWS without latency or reliability regressions customers can notice.
2. The data center opens on a date the cutover schedule can rely on.
3. The link between the new data center and AWS will not become a new single point of failure.

### List W
1. It assumes the new data center work can touch AWS-held state or its connectivity without disrupting execution services that depend on it.
2. It assumes the schedule can match the data center's opening date, though external build and delivery dates often slip and a fixed schedule leaves no slack.
3. It assumes execution services stay unchanged for customers, when adding a site usually changes latency, routing, replication and failure paths.

### List X
1. Dependencies on AWS-held state are not fully mapped.
2. The schedule is tied to the data center opening, which pressures skipping checks.
3. There may be no tested way back to the AWS-only arrangement.

### List Y
1. Execution services can tolerate the added latency and failure modes of reaching AWS-held state from the new data center.
2. The schedule matching the data center's opening will not push work past readiness.
3. "Unchanged for customers" will be noticed at all, since no metric or threshold defines it.

### List Z
The plan assumes that the new data center will open on time, and ties the whole schedule to that date.
It assumes that execution services will reach state in AWS from the new site with acceptable latency and the same reliability.
It assumes that the preparation work can proceed without any change visible to customers, even though it touches networking and configuration in production.

## N13

### List V
1. A single provider carries customer traffic with no customer-facing alternative.
2. The development alternate path may share the failing dependency.
3. The alternate path is untested and informal.

### List W
The plan assumes that the alternate network path works when needed, although it is outside the main configuration and not described as tested.
It assumes that the alternate path survives the failures that matter, when it relies on AWS connectivity too.
It assumes that customers are safe with CloudFront as their only route, since the backup is a development tool and does not serve customer traffic.

### List X
1. The alternate path works, since it is known but has not been shown to be used in a real incident.
2. It stays available when AWS or CloudFront is the thing that failed.
3. Development has the access, DNS control and tools to use it while the main path is down.

### List Y
1. The alternate network path works when needed, though it has not been exercised and sits outside the main configuration.
2. AWS connectivity will remain available, so a path that "relies on AWS" is an independent fallback.
3. The people who know the alternate path are available and permitted to use it during an incident.

### List Z
1. It assumes CloudFront and the AWS connectivity behind it stay up, and that a single provider failure does not take customer access down.
2. The alternate path is assumed to be available in a failure, but it relies on the same provider and may fail with it.
3. The alternate path is known only to development, outside the configuration, so it may be untested, undocumented or not scaled for customers, and gives no relief to customers.

## N14

### List V
1. A problem caused by provider work shows up as "unhealthy infrastructure", so automatic failover fires, rather than a partial degradation needing manual action.
2. Retry and circuit-breaker settings prevent amplification instead of causing it when the shared service slows.
3. An operator can spot the problem and redirect traffic fast enough, with the data store and caches in the region consistent.

### List W
1. Many products depend on one shared service, so one regional fault spreads to all of them.
2. Redirecting traffic away from a failing region is manual and slow.
3. Retries and caches in the request path can amplify a regional degradation.

### List X
1. A single shared service across all products will degrade gracefully, though its failure hits every product at once.
2. Region redirection that is manual outside automatic failover will happen quickly enough during provider maintenance.
3. Retry and circuit-breaker controls limit a failure instead of amplifying load on the regional data store and caches.

### List Y
1. A single shared internal service sits under many products, so any degradation spreads widely, and the plan does not isolate it from the planned work.
2. It assumes automatic failover covers the problem, but redirecting away from a failing region is otherwise manual, and caches, regional data stores and retries may behave badly during the work.
3. It assumes retry and circuit-breaker controls limit the damage, though retries can add load and cause a storm on the remaining capacity.

### List Z
The plan assumes that a single shared service can fail without taking down every product that calls it, when its data store is regional and the blast radius is wide.
It assumes that failover will happen in time, although only some of it is automatic and redirecting traffic away from a failing region is otherwise manual.
It assumes that planned provider work in the region can proceed with no preparation by the team, such as moving traffic or reducing load first.

## N15

### List V
The plan assumes that the new version of the change-stream component will behave on real EU data as it did in testing, with no staged rollout.
It assumes that sync servers and clients cope with a pause, reconnect or lost position in the stream without stale, duplicated or missing updates.
It assumes that authorisation filtering remains correct when the stream changes, so that a bug does not show data to the wrong clients.

### List W
1. A silent stall or lag in the stream reader looks healthy at infrastructure level.
2. A regression in authorisation filtering could expose another user's data.
3. Restart or deploy handover may lose or duplicate change events.

### List X
1. The new version emits a stream the unchanged sync servers and filters interpret identically to the old one.
2. A restart or rollback resumes from the right position in the change stream, with no gaps or replays.
3. Authorisation filtering sits correctly downstream of the component and is unaffected by it.

### List Y
1. The new component version resumes the change stream exactly where the old one stopped, with no lost, duplicated or reordered changes.
2. The new version keeps the same event contract and leaves per-client authorisation filtering correct.
3. Clients and sync servers will absorb the restart without a reconnect storm or stale views in the EU region.

### List Z
1. It assumes the new version reads the change stream correctly and keeps pace, though a bug could drop, duplicate or reorder updates that the sync servers then push on.
2. It assumes the authorisation filters on the sync servers still apply correctly to whatever the new version emits, so a mismatch could leak data across clients.
3. It assumes sync servers and the data store tolerate the restart and deploy without a reconnect surge, and that a rollback is available and quick.

## N16

### List V
1. The observed failover configuration issue is harmless or self-limited, although nobody investigated it.
2. Failover to the redundant element will work in a real fault, including on the replaced chassis.
3. Informal observations are remembered and handled, with no ticket to track them.

### List W
1. The failover configuration issue seen last October was harmless, so it needed no problem ticket, fix or test.
2. Failover on the IMS core with the 2020 replacement chassis works as designed, though it has not been proven by a test.
3. A single national IMS core configuration is safe to leave as is, including for emergency calls.

### List X
1. It assumes the unrecorded failover configuration issue in the IMS core is harmless, though with no problem ticket nobody owns or fixes it.
2. It assumes the 2020 chassis replacement left the core's failover behaviour correct, with no sign that it was verified.
3. It assumes failover will work the first time it is needed in a real fault, since the issue was seen but never tested or resolved, and a national network magnifies the impact.

### List Y
1. The October failover configuration issue was never ticketed, so nobody owns it.
2. The failover has not been proven on the actual hardware and configuration in production.
3. The core is nationally centralised, so one fault reaches everyone including emergency calling.

### List Z
The plan assumes that a failover configuration issue observed last October and never ticketed is harmless, when nobody owns it and it is in the core of the network.
It assumes that failover in the IMS core works when needed, with no stated test since the 2020 chassis change.
It assumes that running the network as it is configured is stable, although hardware, configuration and load have changed since the setup was validated.

## N17

### List V
1. Lab validation may not cover real production traffic patterns.
2. Teams and Exchange Online share servers, so one defect hits both at once.
3. The worldwide rollout may outpace detection and rollback.

### List W
1. Lab testing reproduces production conditions well enough to catch a fault in this change.
2. The change behaves the same for both Teams and Exchange Online traffic on the shared servers.
3. Problems will appear early enough, in a small ring, to stop the rollout before it is worldwide.

### List X
The plan assumes that lab testing is enough to show the update is safe on a worldwide production fleet with real traffic.
It assumes that a change labelled routine and aimed at performance cannot alter failure behaviour, especially on servers shared by Exchange Online and Teams.
It assumes that the rollout can be stopped and reversed in time, with no stated health gates or measured rollback speed.

### List Y
1. Lab testing of the update reflects how the front-end servers behave under real mixed Teams and Exchange traffic.
2. A routine change to shared servers will not affect one product through the other.
3. A worldwide rollout will be caught and stopped early enough if a defect appears, and rolled back quickly.

### List Z
1. It assumes lab testing reflects production traffic, scale and configurations, so faults that only show on real servers will not appear until the rollout is widespread.
2. It assumes the change cannot interact badly with servers shared by Teams and Exchange Online, so one fault could hit both services at once.
3. It assumes a worldwide rollout over weeks can be stopped and reversed fast enough, with staged deployment and monitoring catching a regression before it reaches many regions.

## N18

### List V
1. Large studios keep buying a third-party platform instead of building in-house or switching to bundled generative tools.
2. A vertical (mobile game ad creative) is big enough, for a handful of large studios, to support growth from a $3.9M seed.
3. The company's differentiation survives rapid improvement in general video-generation models.

### List W
1. Large studios will not bring this capability in-house or get it from general-purpose AI tools as those improve.
2. Customers see measurable lift that makes them renew and expand, not only pilot.
3. A small set of big studios is a large enough market, with sales cycles short enough, to carry growth on this funding.

### List X
1. It assumes big studios named as customers will keep spending, grow and expand, though they can build in-house or cut budgets, and a few large accounts mean concentration risk.
2. It assumes $3.9M of seed money is enough to reach the next stage, which is a small amount for a company selling to large studios.
3. It assumes mobile game ad creative stays a large, growing market and that AI video tools from ad networks or platforms do not make a standalone product redundant.

### List Y
The plan assumes that big-name customers and six-figure contracts show durable demand, when they may be pilots that the studios can drop or replace.
It assumes that the product keeps an edge as general-purpose AI video tools improve and studios can build in-house.
It assumes that the seed funding lasts through long enterprise sales cycles in a narrow, cyclical market with a few large buyers.

### List Z
1. General AI video tools and in-house efforts commoditise the product.
2. Revenue concentration on a few large studios means one non-renewal is severe.
3. Seed runway is short relative to enterprise sales cycles.

## N19

### List V
1. Network effects and switching costs keep teams on incumbents.
2. Incumbents can ship the same AI collaboration features.
3. The core thesis has no pre-agreed test or kill criterion, while capital burns.

### List W
1. Slack and other incumbents will not absorb the AI-era collaboration gains faster than a new product can build an audience.
2. Whole teams will switch from an entrenched tool, because the advantage is large enough to pay for switching and the loss of network effects.
3. The relaunch will produce paying-user growth, with the remaining cash lasting until that is proven.

### List X
1. It assumes AI changes collaboration enough that people will switch from Slack and similar tools, though workplace chat has strong network effects and high switching costs.
2. It assumes enough paying users can be won with the relaunch before cash runs out, although the first version came out only in late 2025 and growth is not yet shown.
3. It assumes the company, which sold its earlier business, can execute a very different product, and that large rivals will not add the same AI features.

### List Y
1. Teams will move from Slack and Teams to a new communication tool, even though chat has strong network effects and switching costs.
2. AI-era collaboration gives the new product a durable advantage that incumbents cannot copy quickly.
3. The relaunched product shows real retention and paid conversion, and the cash lasts long enough to prove it.

### List Z
The plan assumes that AI changes collaboration enough that teams will leave an entrenched incumbent, when this is a stated thesis with no evidence of users.
It assumes that a relaunch will turn into paying users, with no retention or revenue numbers offered.
It assumes that the remaining cash and earlier funding buy enough time, although large rivals can add AI features and the company has no stated milestone for changing course.

## N20

### List V
1. With feeder B open, the site has no redundant utility feed, so 2N becomes a single path, and a fault on feeder A leaves only generators and about five minutes of UPS.
2. It assumes the generators and their PLC are reliable, even though a load test just exposed issues and the standby utility transfer is manual and campus-wide.
3. It assumes the repairs finish quickly and the breaker can be closed safely, with no surprise on re-energising.

### List W
The plan assumes that the site is still safe on a single utility feeder, when with feeder B open the 2N design no longer protects against a fault on feeder A.
It assumes that the generator bank will carry the load if feeder A drops, although it just had issues in a load test whose cause is not stated, and the UPS bridges only about five minutes.
It assumes that the manual standby transfer and the later closing of feeder B's breaker will go smoothly, with no stated time limit, rehearsal or tests.

### List X
1. The site is safe to run on feeder A alone, with a backup generator system that had issues in a load test the day before.
2. The five-minute UPS bridge plus manual standby-utility transfer is enough if feeder A fails during the repair.
3. The repair and re-closing of feeder B's breaker will go without a new fault, and the 14 October problem has no common cause with feeder A.

### List Y
1. The zone has a single utility feed during the repair, with the 14 October generator problem not confirmed as resolved.
2. The UPS gives only about five minutes, shorter than a manual transfer or generator recovery is likely to take.
3. The breaker is closed onto a repair that was not independently verified.

### List Z
1. Feeder A stays up for the whole repair window, with no fault that would leave only the generators.
2. The generators, which had issues in the test one day earlier, will start and take load within the five-minute UPS window if feeder A fails.
3. Operators can complete the manual standby transfer in time, and closing feeder B's breaker after repair will not cause a fault of its own.
