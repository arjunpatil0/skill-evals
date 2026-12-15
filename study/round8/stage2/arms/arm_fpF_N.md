## N1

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

## N2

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

## N3

### Deconstruction
- Irreducible job: a platform developers can rely on at all hours; reliability is measured outcome, not announced effort.
- Parts: public commitments, blog posts, reliability work, normal operation, monthly availability report.
- Actual values: no figures are given for availability, targets, or incident rate; commitments and posts are statements of intent.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Used around the clock, so no maintenance window | Soft | Usage pattern is empirical, but change windows are a choice | Risky changes can be staged, canaried, flagged |
| Reliability work proceeds in parallel with normal operation | Soft | Chosen | Changes made to improve reliability are themselves a source of incidents |
| Public commitments are being met | Assumption | Posts and reports describe work, not results | Compare the monthly numbers to the commitments |
| Monthly report is a sufficient signal | Assumption | Chosen cadence | Monthly lags incidents; the number may hide impact per customer |
| Concentrating on reliability does not starve other work | Assumption | Not stated | Check capacity trade-offs |
| 24/7 usage | Hard-ish (empirical fact) | Observed usage | Accept |

### Reconstruction
- Fundamental truths: availability = successful requests over time; change is the main cause of outages; users feel outages, not posts.
- Rebuilt plan: set explicit numerical targets, tie work to the top incident causes, report against the targets, and gate risky changes.
- Form vs function: reporting and blogging are form; fewer and shorter outages are function.

### Key Insight
The plan is defined by effort and publishing, with no stated target or measure that would show it failing.

### TOP 3
1. That reliability effort, as opposed to measured availability, is on track to meet the public commitments.
2. That reliability changes made during normal operation do not themselves cause outages.
3. That a monthly availability report will reveal problems soon enough to act on.

## N4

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

## N5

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

## N6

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

## N7

### Deconstruction
- Irreducible job: keep region traffic flowing between data centers while work is done.
- Parts: multiple data centers, inter-campus links with shared capacity, automated rerouting, planned work.
- Actual values: capacity is shared; rerouting depends on alternate capacity existing and not being consumed by the same event.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Links carry shared capacity | Soft (design) | Stated | Reservation or isolation of critical flows |
| Automated rerouting moves traffic to alternates when a path is impaired | Assumption | Designed to; behaviour under planned work plus a fault not shown | Test with work in progress |
| Alternate capacity is sufficient | Assumption | Unstated | Planned work removes capacity; rerouted traffic may congest the remaining links |
| Planned work is safe because it is planned | Assumption | Routine | Routine work is the most common cause of outages |
| Work can go ahead on the same schedule | Soft | Chosen | Defer, or reduce scope |
| Physical links can fail or be cut | Hard | Reality | Accept |

### Reconstruction
- Fundamental truths: capacity removed for work is not available for failover; shared links make a single event affect several flows; a reroute is only as good as the remaining headroom.
- Rebuilt: compute headroom with the work's capacity loss removed, make a stop condition and a rollback, and check the reroute against the combined case.
- Form vs function: automation existing is form; traffic surviving work plus a fault is function.

### Key Insight
The plan counts the alternate capacity that the planned work itself takes away.

### TOP 3
1. That alternate capacity remains sufficient while planned work has reduced the available paths.
2. That automated rerouting acts correctly and fast enough under shared-capacity congestion.
3. That planned work needs no extra safeguards because it is routine.

## N8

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

## N9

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

## N10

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

## N11

### Deconstruction
- Irreducible job: carry lifecycle events to consumers durably.
- Parts: new disk layer, one queue, event-lifecycle publishing path, operational setup (unfinished).
- Actual values: the operational setup (likely monitoring, alerting, runbooks, capacity or backup) is incomplete at the time of production use.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Setup can be finished after go-live | Soft | Chosen order | Cannot detect or respond to failure meanwhile; swap the order |
| New disk layer is reliable in production | Assumption | New; no stated production history | Run in parallel first |
| Failure is visible without finished setup | Assumption | Unstated | Check what monitoring covers |
| New path's events are not critical | Assumption | Unknown consumers | Who depends on them? |
| Production use is needed now | Soft | Chosen timing | What is the cost of waiting weeks? |
| Disk can fill, fail, or slow | Hard | Physical | Accept |

### Reconstruction
- Fundamental truths: unmonitored new storage fails silently, and an unfinished runbook is a longer outage; the incomplete part is what you need in the failure case.
- Rebuilt: finish the minimum operational set (monitoring, capacity alarms, rollback) before taking real traffic, or route only copy traffic until then.
- Form vs function: shipping on schedule is form; a queue whose failure is noticed and handled is function.

### Key Insight
The unfinished operational setup is the part that matters on the day the new disk layer misbehaves.

### TOP 3
1. That the new disk layer will not fail or fill before the setup is finished.
2. That a failure would be noticed and handled without the unfinished operational setup.
3. That nothing important depends on the new event-lifecycle queue yet.

## N12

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

## N13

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

## N14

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

## N15

### Deconstruction
- Irreducible job: clients see changes promptly, filtered to what each is authorised to see.
- Parts: component reading the primary store's change stream, sync servers subscribing, per-connection authorisation filters, WebSocket delivery, new component version, EU region deploy.
- Actual values: the component is a single stream reader; sync servers depend on it; the deploy changes the reader while everything else is "normal".

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| New version reads the stream correctly | Assumption | Normal release | Resume position, ordering, schema changes |
| Deploy does not lose or duplicate changes | Assumption | Unstated | Handover of stream position |
| Authorisation filters still apply after the change | Assumption | Filters are in sync servers, but data shape may change | A bad format change can leak or hide data |
| Sync servers tolerate a gap or restart of the reader | Assumption | Normal use | Clients reconnect and resync load |
| EU region is the same as others | Soft | Data-residency rules may differ | Check regional behaviour |
| Deploy is routine | Soft | Framing | Routine changes cause many incidents |

### Reconstruction
- Fundamental truths: a stream reader has a position; restart loses or repeats unless handled; auth is a data-access boundary that must not weaken during change.
- Rebuilt: stage the deploy with a canary, verify position handover, add a check that filtered output equals the old output, and keep a rollback.
- Form vs function: finishing the deploy is form; correct, authorised, gap-free updates is function.

### Key Insight
A "routine" deploy changes the single component that feeds every sync server and sits next to the authorisation path.

### TOP 3
1. That the new version resumes the change stream without losing, duplicating or reordering updates.
2. That authorisation filtering produces the same results after the new component's output.
3. That sync servers and clients ride through the component restart without a resync storm.

## N16

### Deconstruction
- Irreducible job: national mobile service, including calls through IMS, which must fail over cleanly.
- Parts: IMS core, replaced hardware chassis (2020), a failover configuration issue seen last October, observed but not ticketed.
- Actual values: one known anomaly in failover logic with no tracked owner or fix; no stated failover test.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| Failover works | Assumption | Counter-evidence: an observed failover configuration issue | Test failover; reproduce the issue |
| The October issue was minor | Assumption | Not recorded as a problem ticket; so unanalysed | Treat as unresolved until explained |
| Config is correct and consistent after the 2020 chassis swap | Assumption | Hardware replaced; configs may differ from the original | Audit config against the design |
| Continue as configured | Soft | Choice | Ticket and fix |
| Untracked observations get followed up | Assumption | No ticket exists | Process gap |
| National scale means large blast radius | Hard-ish | Fact | Accept, design for it |

### Reconstruction
- Fundamental truths: untested failover is unknown; an issue not recorded cannot be owned or prioritised; core faults affect everyone at once.
- Rebuilt: open a ticket for the observation, reproduce it in a lab or maintenance window, and test failover with an owner.
- Form vs function: stable operation so far is form; proven failover is function.

### Key Insight
A failover problem was seen and left outside the system that would have made someone own it.

### TOP 3
1. That the failover configuration issue seen last October is harmless or already resolved, with no ticket or analysis.
2. That IMS core failover will work when a real fault occurs.
3. That configuration after the 2020 chassis replacement matches what failover expects.

## N17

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

## N18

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

## N19

### Deconstruction
- Irreducible job: a product people choose to pay for to work together, versus an entrenched incumbent.
- Parts: Slack-alternative thesis (AI changes collaboration), two years of work, late-2025 first version, relaunch, nearly $49M raised, cash remaining, paying users as the growth measure.
- Actual values: no figures for paying users, retention, or burn.

### Constraint Classification
| Constraint | Type | Evidence | Challenge |
|---|---|---|---|
| AI changes how people work together enough to displace Slack | Assumption | A thesis; incumbents add AI too | Do users switch for it? |
| Teams will migrate from existing chat | Assumption | Switching costs, network effects | Evidence of conversion from trials |
| Incumbent will not match the AI features | Assumption | They have distribution | Check feature parity timelines |
| Two years and $49M have produced a product-market fit signal | Assumption | A relaunch just happened; no usage numbers | Retention, not signups |
| Cash lasts until fit | Soft | Still holds cash | Burn rate and runway |
| Prior exit of Modern Dropship is evidence for this | Assumption | Different market | Not transferable |

### Reconstruction
- Fundamental truths: chat's value depends on who else is there; switching has a cost that the benefit must beat; paying users, not capital raised, are the evidence.
- Rebuilt: pick a narrow group where the benefit beats switching cost (for example AI-native teams), measure retention and paid conversion, and set a runway-based decision point.
- Form vs function: a relaunch and the amount raised are form; paying, retained users is function.

### Key Insight
The thesis that AI changes collaboration is being used as the reason users will leave an incumbent, without evidence that they do.

### TOP 3
1. That enough teams will leave or supplement their existing chat tool for a new one because of AI.
2. That incumbents will not close the AI feature gap with their distribution advantage.
3. That the remaining cash lasts long enough to produce retained paying users.

## N20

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
