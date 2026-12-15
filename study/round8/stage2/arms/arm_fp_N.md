## N1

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

## N2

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

## N3

### Deconstruction
- **Irreducible job**: developers can push, pull, review and deploy whenever they want; downtime is rare and short.
- **Parts**: public commitments; March/April posts; reliability work concentrated; normal operation continuing; monthly availability report.
- **Observation**: the plan is "keep executing" and "keep reporting". It names effort and publication, no target, no failure mode.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Used around the clock | Hard (fact) | Global user base | No quiet window for risky changes |
| Reliability improves with effort spent | Assumption | No metric or target named | What number moves, by when? |
| Work on reliability coexists with normal operation | Assumption | The work itself changes live systems | Reliability work is a source of change risk |
| Monthly report shows reliability | Soft | Reporting is a choice | A report measures the past, it prevents nothing |
| Commitments were made publicly | Soft | A choice, now a reputational cost | Commitment sets the bar |

### Reconstruction
Fundamental truth: availability is changed only by reducing failure frequency, blast radius or recovery time. State which of the three the work moves and how it will be observed.

### Key Insight
Effort and reporting are standing in for an outcome that is never defined.

### TOP 3
1. The ongoing reliability work will itself not cause incidents on a platform with no quiet hours.
2. Concentrating on reliability addresses the actual dominant failure causes, which the plan never names.
3. Public commitments and a monthly report will produce measurable improvement, rather than just document the current level.

## N4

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

## N5

### Deconstruction
- **Irreducible job**: demonstrate that a commercial spacecraft can find, approach and operate near other objects in orbit, autonomously and cheaply.
- **Parts**: launch 1 Oct as rideshare; NASA SSPICY; approach several objects; evaluate relative navigation; optional docking; first servicing spacecraft.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Orbital mechanics, delta-v, relative motion | Hard | Physics | Fixes timing and fuel for each approach |
| Rideshare orbit and date | Soft/external | Set by launch provider | Orbit of insertion decides what can be reached |
| Spacecraft works after launch environment | Assumption | First of its kind, no flight heritage | Never flown |
| Sensors detect and track targets | Assumption | Relative navigation is what is being tested | The test and the need are the same thing |
| Targets behave as expected | Assumption | Resident objects, uncooperative | Tumbling or unknown state |
| Planned sequence in order | Soft | A schedule | Nothing says what happens on a failed step |

### Reconstruction
Success equals data on relative navigation, so sequence the first steps to maximise learning per risk. Early failures should still return data; the plan has one path and no fall-back criteria.

### Key Insight
"Run through its planned sequence" assumes the first-ever vehicle behaves as designed; the plan has no response to deviation.

### TOP 3
1. The first-ever spacecraft survives launch and commissions fully, so the sequence can start at all.
2. Relative-navigation sensing and algorithms work on real targets in the real lighting and dynamics, not just in simulation.
3. The targets are where the team expects, and cooperative enough to approach without the sequence needing to be changed.

## N6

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

## N7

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

## N8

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

## N9

### Deconstruction
- **Irreducible job**: checkpointing remains correct and available during a database change; no data loss.
- **Parts**: current DB; successor DB; proxy routing between them; a new proxy feature behind a toggle, under test.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Checkpoint data must not be lost or corrupted | Hard (requirement) | Function purpose | Any bug in routing affects state |
| Feature is under test | Fact | Stated | "Testing" in production means customers are the test |
| Toggle makes it safe | Assumption | Can be switched off | Switching off does not undo what it did |
| Test in production before migration | Soft | Choice | Test environment could carry load |
| Proxy sits on the path of every checkpoint | Fact | Stated | One layer shared by both databases |

### Reconstruction
Write-path changes need staged exposure: shadow-read or mirror first, small share of traffic next, verified outputs before any real route. A toggle is a brake, not a guarantee.

### Key Insight
A toggle is reversible for the switch, not for the data the feature touched while on.

### TOP 3
1. Turning the toggle off restores a good state, though the feature may already have written or routed data wrongly.
2. Production testing of a feature in the checkpoint path is low-risk, with problems detectable before they spread.
3. The proxy feature behaves equally for both the current and successor databases under real load.

## N10

### Deconstruction
- **Irreducible job**: the product's metrics are available and correct while the broker is changed.
- **Parts**: execution metrics via broker; ingest to analytics store; broker maintenance then capacity work; product dependent on the metrics.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Broker maintenance can disturb delivery | Fact (generally) | Cluster maintenance | Rolling work reduces redundancy |
| Metrics keep flowing during it | Assumption | Plan statement | No stated mechanism |
| Customers see no change | Assumption | Aim | Delays, gaps and duplicates are changes |
| Maintenance precedes capacity work | Soft | Ordering | Two risky steps in sequence |
| Finish maintenance, then proceed | Soft | Momentum | Gate on verification between steps |

### Reconstruction
Define what "unchanged" means: lag, loss, duplicate rate. Measure before; hold during; gate the next step on it.

### Key Insight
"Keep flowing" is a hope until it is a measured threshold.

### TOP 3
1. The broker cluster tolerates maintenance without losing or delaying metrics beyond what the product can absorb.
2. The ingest side catches up cleanly after any backlog, with no gaps or double counting.
3. The product degrades gracefully if metrics stall, as nothing customer-facing depends on their freshness.

## N11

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

## N12

### Deconstruction
- **Irreducible job**: execution services keep reaching their state, and customers see no change, while a new data center is added.
- **Parts**: execution services reach state in AWS; new data center being brought online; schedule tied to opening.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| State lives in AWS | Fact | Stated | Distance and latency from new DC to state |
| Light-speed latency between sites | Hard | Physics | Cross-site state access changes timing |
| New site does not alter service behaviour | Assumption | Aim | Cross-site calls may add latency, failures |
| Schedule is set by the opening | Soft | Dependency | Slip means pressure to proceed regardless |
| Services running "unchanged" | Assumption | Aim | Needs a definition and a measurement |

### Reconstruction
Fixed: state is in AWS, services will be elsewhere. Decide which services stay near state, which can tolerate round trip, and measure it before moving any.

### Key Insight
Adding a site changes the distance between compute and state, and the plan treats that as no change.

### TOP 3
1. Execution services can tolerate the added latency and failure modes of reaching AWS-held state from the new data center.
2. The schedule matching the data center's opening will not push work past readiness.
3. "Unchanged for customers" will be noticed at all, since no metric or threshold defines it.

## N13

### Deconstruction
- **Irreducible job**: customers reach the application, and development can still reach it if the main path fails.
- **Parts**: production web app via CloudFront; known alternate path outside the CloudFront config; reliance on AWS for connectivity.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Alternate path exists | Fact | Known | "Known" is not "tested" |
| Alternate path is independent | Assumption | Relies on AWS for connectivity | Same provider, shared failure domain |
| Development can reach it in an outage | Assumption | Aim | Needs credentials, DNS, tooling that may sit behind the same fault |
| Continue as is | Soft | Inertia | |
| CloudFront config is changeable by the team | Soft | Their configuration | A bad config change is a likely cause of loss |

### Reconstruction
Independent means different provider or different failure domain, and exercised. Otherwise the path is a second door in the same wall.

### Key Insight
The fallback shares its failure with the primary because both rest on AWS.

### TOP 3
1. The alternate path works, since it is known but has not been shown to be used in a real incident.
2. It stays available when AWS or CloudFront is the thing that failed.
3. Development has the access, DNS control and tools to use it while the main path is down.

## N14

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

## N15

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

## N16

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

## N17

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

## N18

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

## N19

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

## N20

### Deconstruction
- **Irreducible job**: the zone keeps power through any single utility fault, and through the repair window.
- **Parts**: 2N utility design; feeders A and B; standby manual campus-wide connection; central generator bank with dual-redundant PLC; UPS ~5 minutes; feeder B breaker open for repair after the 14 Oct generator test issues.

| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| UPS bridges only ~5 minutes | Hard (sizing) | Stated | Generators must carry the load within 5 min |
| With B open, A is a single point | Fact | Breaker open | 2N is not 2N during repair |
| Generator test had issues | Fact | 14 Oct | The backup for the one remaining feeder is the one that showed problems |
| Generator bank controlled by one PLC pair | Fact | Dual-redundant | A common control for all generators: single control domain |
| Standby is manual and campus-wide | Soft | Stated | Slow, human-dependent, shared with other zones |
| Repair will finish, then close breaker | Soft | Plan | Close under load is its own risk |

### Reconstruction
During the repair, the true design is 1N with a backup that failed its test. Either fix the generator issue first, restore B, or pre-position the manual standby with a rehearsed procedure and a time limit that fits the five-minute UPS.

### Key Insight
The plan restores the redundant feeder but leaves the generator problem, the real second layer, unaddressed.

### TOP 3
1. Feeder A stays up for the whole repair window, with no fault that would leave only the generators.
2. The generators, which had issues in the test one day earlier, will start and take load within the five-minute UPS window if feeder A fails.
3. Operators can complete the manual standby transfer in time, and closing feeder B's breaker after repair will not cause a fault of its own.
