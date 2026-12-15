## N1
Mode: RedTeam quick inline pass (no agents). Atomic claims: C1 monitoring inside the region is adequate; C2 one rate-limited auto-recovery per instance suffices; C3 k8s control-plane data on instance-attached secondary disks is safe; C4 global console routing by an in-region health check is safe; C5 "normal operation" until drills is acceptable.

Headline flaw: the region's recovery, observability and control paths all depend on the region being healthy, and recovery at scale has never been exercised. Every other weakness is an instance of it.

1. (Critical, breaks C1/C4) Self-hosted observability and a region-local health check fail together with the region. In a regional event you lose the sight you need to diagnose it, and the global console may keep routing users to a dead region or flip wrongly. Fix: put monitoring and the routing health probe outside the region (second region or third party), with a dead-man's switch.
2. (Critical, breaks C2) A single rate-limited recovery attempt per instance works for isolated failures. In a correlated failure (power, network, bad deploy) the attempt budget is burnt in one wave and nothing retries, or the rate limit serialises recovery of thousands of instances. Fix: retry with backoff, a fleet-level recovery plan, a manual bulk-recovery runbook.
3. (High, breaks C3) Control-plane etcd-type state on disks bound to the instances ties cluster identity to instance health. Losing the instance or disk loses the cluster state, and recovery depends on the very Compute recovery that is weak (objection 2). Fix: off-instance snapshots/backups of control-plane state, restore tested per cluster.
4. (High, breaks C5) No full-scale drill means "recoverable" is a hope. Untested recovery code paths usually have hidden circular dependencies (recovery needs monitoring needs the region). Fix: run progressively larger drills now (single zone, one cluster fleet), before finishing the programme.
5. (Medium) Failure coupling is not mapped: the four items share a blast radius and can compound. Fix: a dependency graph of region-internal services and a game-day for each shared dependency.

### TOP 3
1. The region can recover itself at scale, though no full-scale recovery has ever been run (untested recovery usually fails on a circular dependency).
2. Monitoring and the global-routing health check can be trusted while living inside the region they judge.
3. One rate-limited automatic recovery attempt per instance (with control-plane data on instance-attached disks) survives a correlated, many-instance failure.

## N2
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

## N3
Atomic claims: C1 public reliability commitments (2026) are being met by current work; C2 posts in March and April show progress; C3 reliability work can run alongside normal operations without hurting them; C4 a monthly availability report keeps the team honest.

Headline flaw: the plan is a statement of intent with no mechanism. Work proceeding in "normal operation" at a platform under around-the-clock load does not by itself change the failure rate, and the commitments are not tied to measurable targets.

1. (Critical, breaks C1) No stated target, deadline or owner. Without a number (for example an uptime figure or incident count) "concentrating on reliability" cannot fail visibly and cannot be audited. Fix: publish quantified targets and review against them.
2. (High, breaks C3) Reliability work changes production (migrations, capacity moves, refactors). Doing it live on a 24/7 platform is itself the dominant source of incidents. Fix: change-risk controls, canaries, a freeze or rate cap on risky changes, a rollback requirement.
3. (High, breaks C4) The monthly availability report measures the past and averages: a monthly aggregate hides short severe outages, and the definition of "available" can drift. Fix: define the metric publicly, report per-service and per-incident, and track error budgets.
4. (Medium, breaks C2) Public posts are testimony of intent, not evidence of results; March and April posts predate the plan date. Fix: check whether incident rates fell after them.
5. (Medium) Competing priorities (feature demand, AI-driven load growth) can quietly outrun reliability capacity. Fix: explicit capacity and load forecast, and a rule that reliability work is not deferred for features.

### TOP 3
1. Concentrating on reliability while running normal operations reduces outages, with no measurable target or owner behind it.
2. Reliability work itself can be done live on a 24/7 platform without causing incidents.
3. A monthly availability report is a sufficient signal to catch regressions.

## N4
Atomic claims: C1 redundant paths keep traffic flowing; C2 optical-device work needs no human triage because it is generally no-impact; C3 pre-job path-health check plus safety checks confirm safety; C4 automated recovery and roll-back are available.

Headline flaw: the safety net depends on the thing being worked on. If the job takes down connectivity, the automated recovery and roll-back, which need the same connectivity, cannot run. "Generally no impact" is treated as "never impact".

1. (Critical, breaks C4) Circular dependency: roll-back needs datacenter connectivity, which is what a bad job removes. A failure becomes unrecoverable by the system itself. Fix: out-of-band access (separate management path) for roll-back, with a manual fallback.
2. (Critical, breaks C2) Removing human triage because the base rate of harm is low takes away the exact case where the base rate is wrong. Fix: tiered gating: automate low-risk, require a human or extra checks when blast radius is a datacenter's last or only healthy path.
3. (High, breaks C3) The health check runs before the job; paths can degrade during it, and "healthy" may mean "up" rather than "has spare capacity for full load". Fix: continuous verification during the job and abort conditions, and capacity-aware checks.
4. (High, breaks C3) The safety checks are only "meant to" confirm safety. Checks are written from past failure modes; machine-generated instructions can be wrong in new ways (wrong device, wrong path), and nothing validates the instructions independently. Fix: independent validation of the instruction target against the intended device, and a blast-radius cap.
5. (Medium, breaks C1) Both redundant paths may share fate (conduit, device, control plane), so a single job can affect both. Fix: map shared-risk groups and forbid concurrent jobs on them.

### TOP 3
1. Automated recovery and roll-back will work after a bad job, though they depend on the same datacenter connectivity the job can cut.
2. Optical work needs no human triage because it generally has no customer impact.
3. A pre-job health check and safety checks establish that the redundant path stays healthy for the whole job.

## N5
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

## N6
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

## N7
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

## N8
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

## N9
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

## N10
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

## N11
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

## N12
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

## N13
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

## N14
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

## N15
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

## N16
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

## N17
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

## N18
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

## N19
Atomic claims: C1 AI changes how people work together and creates room for a new Slack alternative; C2 an incumbent-beating product can be built; C3 the relaunch, two years in, will draw paying users; C4 about $49M and remaining cash give enough time; C5 growth in paying users follows.

Headline flaw: a team-communication tool has network effects and heavy switching costs, and the incumbents (Slack, Teams, and others) are adding AI themselves; the thesis "AI changes collaboration" is true and also helps every incumbent. After two years and a relaunch, the evidence for pull is thin.

1. (Critical, breaks C2/C3) Chat is a network-effect market: a team must switch together, so adoption needs a strong wedge. "Slack for the AI era" is a category claim, not a wedge. Fix: pick a narrow user group or workflow where the old tool is clearly worse and win it first.
2. (High, breaks C1) Incumbents have distribution, data and integrations and are shipping AI features; the differentiation window may be short. Fix: identify what an incumbent structurally cannot do (for example an agent-native data model) and prove it with users.
3. (High, breaks C3) A relaunch signals that the first version (late 2025) did not land. The plan does not report what changed or evidence (activation, retention, paid conversion). Fix: publish and track those metrics, and set a kill or pivot threshold.
4. (High, breaks C4) Cash exists but burn is unstated; "nearly $49M" can disappear on a large team in two to three years. Fix: a runway statement tied to milestones.
5. (Medium, breaks C5) Success counted in paying users hides quality: free-to-paid and expansion depend on integrations, enterprise security and admin features that take years. Fix: the roadmap for enterprise requirements.

### TOP 3
1. Teams will move from Slack and Teams to a new communication tool, even though chat has strong network effects and switching costs.
2. AI-era collaboration gives the new product a durable advantage that incumbents cannot copy quickly.
3. The relaunched product shows real retention and paid conversion, and the cash lasts long enough to prove it.

## N20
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
