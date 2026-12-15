Method: RedTeam / ParallelAnalysis, inline quick pass. All attacks come from one model, so the cross-vendor signal is absent. No agents, tools or web were used.

## N1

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

## N2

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

## N3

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

## N4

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

## N5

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

## N6

# RED TEAM: Vulcan Centaur return to flight with Amazon Leo satellites

**Claims attacked:** 1. The nozzle improvements fix the cause of the earlier motor problems. 2. The investigation found the root cause. 3. Flying the improved configuration is safe for the payload. 4. The launch goes on the planned date. 5. Deployment proceeds on the planned trajectory.

1. [critical] The fix is validated only if the root cause is right. If the nozzle was a symptom of manufacturing variation in the motors, the changed nozzle will not prevent a repeat.
   Breaks: claims 1 and 2
   Fix: show the failure mechanism was reproduced on the ground and the change removes it, with margin.
2. [critical] Return to flight puts a customer's whole batch of satellites on a vehicle whose fix has no flight evidence. The loss would be large and unrecoverable.
   Breaks: claim 3
   Fix: use a lower-value or test payload, or get the customer's informed acceptance of the risk.
3. [high] Motor behaviour varies by unit. A fix tested on a few motors may not cover the spread of flight motors.
   Breaks: claim 1
   Fix: inspect and statistically qualify every motor flown.
4. [medium] "Planned date" ignores that a return to flight is a schedule target with many gates (weather, range, hardware, reviews). Slips are the norm.
   Breaks: claim 4
   Fix: plan for slip and do not force the date to meet a commitment.
5. [medium] Deployment on trajectory also depends on the upper stage and the other parts of the vehicle that had issues before.
   Breaks: claim 5
   Fix: confirm that the earlier anomalies in other subsystems are closed as well.

**Verdict:** Fundamentally dependent on an unproven fix; fixable only by showing evidence the root cause was found.

### TOP 3
1. The nozzle change may address a symptom, not the true root cause of the motor problems.
2. The fix has no flight proof, yet it carries a customer's full satellite batch.
3. Motor-to-motor variation means a limited test set may not cover the flight units.

## N7

# RED TEAM: Google Cloud us-west1 continuing planned work

**Claims attacked:** 1. Inter-campus links carry only shared, safely divisible capacity. 2. Automated rerouting moves traffic onto alternate capacity when a path is impaired. 3. Alternate capacity is sufficient at that time. 4. Planned work is safe to run again.

1. [critical] Planned work reduces capacity at the same time as the rerouting depends on it. If a path is impaired while work has taken another path out, the alternate capacity may not exist.
   Breaks: claims 2 and 3
   Fix: do planned work only when remaining paths can carry peak load with one further failure.
2. [high] Shared capacity means rerouted traffic competes with the traffic already on the alternate links. Congestion can spread to otherwise healthy paths.
   Breaks: claims 1 and 3
   Fix: model post-reroute utilisation and priority-drop low-value traffic first.
3. [high] Automated rerouting is designed for impairment, not for a work-induced change plus a fault. Its behaviour in that combination may be untested or may make it worse.
   Breaks: claim 2
   Fix: test the combination in a staged setting and keep a manual override.
4. [medium] "From time to time" means the work is routine and trusted. Routine work is where checks get relaxed.
   Breaks: claim 4
   Fix: require the same pre-checks as for non-routine changes, and stop on any unexpected alarm.
5. [medium] The plan does not state a rollback or a limit on blast radius if the work fails across campuses.
   Breaks: claim 4
   Fix: add per-step rollback and limit work to one link at a time.

**Verdict:** Sound design with fixable execution, provided planned work never consumes the headroom that rerouting needs.

### TOP 3
1. Planned work may remove the same alternate capacity that rerouting needs during a fault.
2. Shared capacity means rerouted traffic can congest healthy links.
3. The combination of planned work plus a fault has not been shown to behave well.

## N8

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

## N9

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

## N10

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

## N11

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

## N12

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

## N13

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

## N14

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

## N15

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

## N16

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

## N17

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

## N18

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

## N19

# RED TEAM: Convictional: Slack alternative for the AI era

**Claims attacked:** 1. AI changes team collaboration enough to open the market. 2. Teams will switch from entrenched Slack. 3. A relaunch can win paying users. 4. Roughly $49M and cash on hand give enough time. 5. Selling the previous product freed focus.

1. [critical] Chat tools have extreme switching costs and network effects: integrations, history, and everyone's habits. A new product must be better by a wide margin for a whole team to move at once.
   Breaks: claim 2
   Fix: pick a wedge (a team type or workflow) where a clear gain beats the cost of switching, and coexist with Slack.
2. [critical] The thesis is that AI changes collaboration, yet incumbents ship AI into their own products with distribution already in hand, so the "AI-era" gap may close from their side.
   Breaks: claims 1 and 3
   Fix: identify the specific capability that incumbents cannot copy given their architecture and data model.
3. [high] Two years of work and a relaunch imply the first version did not find fit. A relaunch is not evidence that the new one will.
   Breaks: claim 3
   Fix: set paying-user and retention milestones and a date for a decision.
4. [high] $49M with cash left is a limited runway against a market leader, and cash can create the illusion of time and defer hard decisions.
   Breaks: claim 4
   Fix: spend by stage, and tie spend to evidence of paying use.
5. [medium] "Grow paying users" has no number, so progress cannot be judged.
   Breaks: claim 3
   Fix: state target paying users and conversion.

**Verdict:** Ambitious but fundamentally unproven; switching costs are the main hazard, not the technology.

### TOP 3
1. Switching costs and network effects around Slack make adoption by whole teams very hard.
2. Incumbents can add AI to their own products and close the "AI-era" gap.
3. A relaunch after two years suggests product-market fit is not yet found, and the plan has no measurable milestone.

## N20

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
