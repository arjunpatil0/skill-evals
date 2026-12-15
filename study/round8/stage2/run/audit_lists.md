## N1
### TOP 3
1. Full-scale regional recovery is assumed to be workable without ever having been drilled; an untested recovery path fails exactly when a regional outage needs it.
2. Regional monitoring, Kubernetes control-plane data on instance-attached disks, and the console health check all sit inside the region, so one regional fault can take out the detection, the state and the traffic steering together.
3. A single rate-limited auto-recovery attempt per instance is assumed to be enough; under mass failure it throttles or gives up, leaving many instances down.

## N2
### TOP 3
1. Whole-datacenter loss is assumed survivable, but database failover needs a human and prefers same-datacenter replicas, so a datacenter loss strands the primaries and recovery speed is bounded by people.
2. Resilience work and new datacenter space are assumed to land before an incident; both are future items with dates that can slip.
3. "Redundant, enough capacity" is assumed to hold at the database layer; capacity was not shown for the stateful tier.

## N3
### TOP 3
1. Reliability work is assumed to outpace demand growth; headroom added may be consumed by load faster than the three priorities deliver.
2. Architectural bottlenecks are assumed identifiable and removable while in production; shared dependencies can still cascade into multi-service outages.
3. Publishing monthly availability reports is assumed to indicate reliability; the aggregate numbers can hide short, severe incidents.

## N4
### TOP 3
1. The premise that optical device work has no customer impact is assumed true; when it is wrong, automation runs at scale with no human triage to catch it.
2. The safety check is assumed to verify real path health; if it checks only that a path exists, or races with the same job, both redundant paths can be cut at once.
3. Recovery and roll-back depend on the same datacenter connectivity being worked on, so a bad job removes the means to undo it.

## N5
### TOP 3
1. A first-ever servicing spacecraft is assumed to work its full sequence (deploy, navigation, rendezvous) with no flight heritage; any early subsystem fault ends the mission.
2. Relative-navigation algorithms are assumed to work on real uncooperative targets, with sensing and lighting conditions untested in orbit.
3. Reliance on a commercial rideshare is assumed to deliver the planned orbit, date and deploy conditions; the 1 October launch can slip or place the craft badly.

## N6
### TOP 3
1. The nozzle improvements are assumed to have fixed the root cause of the solid rocket motor anomalies; if the cause was elsewhere, the failure repeats.
2. Ground testing is assumed to represent flight conditions; flight-only loads may differ from what was tested.
3. A launch on the planned date and trajectory is assumed with no further holds; a failure here would cost the Amazon Leo payload.

## N7
### TOP 3
1. Automated rerouting is assumed to handle impaired paths during planned work; a maintenance error on shared inter-campus capacity can exceed what alternate paths hold, and rerouting can cause congestion itself.
2. Spanner Paxos and the Unified Metadata Server are assumed to tolerate network partition among data centers; they are core shared dependencies, so degradation spreads to many dependent services.
3. Planned work is assumed safe by routine; being routine, it is likely to go with less scrutiny and without staged blast-radius limits.

## N8
### TOP 3
1. Falling back to built-in defaults when the vendor cannot be read is assumed to be safe; defaults may be wrong or stale for production and silently change behaviour fleet-wide.
2. A vendor outage or bad value is assumed to be rare and contained, yet all services depend on it at the same moment (a correlated failure).
3. The optimised gRPC transport is assumed to be correct for every customer, and the legacy opt-out is assumed to be enough; releases through the normal pipeline may not catch a transport or config interaction.

## N9
### TOP 3
1. The migration-check feature sits in the live checkpointing path but is held to lower alerting severity and a looser reliability target; failures there may go unnoticed while affecting production.
2. The tested scenarios (proxy restarts, connection losses) are assumed to cover production failure modes; load, latency, partial failures and data divergence are not covered.
3. A toggle that is "on for testing" is assumed to be harmless in production; it adds a failure point to the core checkpoint path, and the switch can't be easily reverted mid-migration.

## N10
### TOP 3
1. Broker maintenance is assumed not to interrupt the live metrics topic and its permissions; broker restarts or rebalances can drop or delay metrics that the product uses.
2. Planned maintenance is assumed to prepare for the capacity work with no changes to topic ACLs and configuration; any such change can break ingestion silently.
3. Metrics flow is assumed to be observable during the work; if ingestion stalls, there may be no alert before customers see stale analytics.

## N11
### TOP 3
1. The event-processing service is assumed unaffected, yet it connects to the publishing path at startup; if the new queue is unhealthy at that moment, startup can fail or hang.
2. Putting the new disk layer in production before its monitoring is finished means problems (disk fill, latency) go undetected.
3. A new queue is assumed to behave like existing ones under real load; the new disk layer has no production track record.

## N12
### TOP 3
1. Changes to network connectivity are assumed not to disturb the dedicated connection to AWS state; a routing or configuration change can sever execution services from their state.
2. Changes by the infrastructure team are assumed to be isolated and reversible; the schedule tied to the new data center's opening pressures rushed changes.
3. The new data center's connectivity is assumed independent of the existing path; shared devices or routes mean one change can affect both.

## N13
### TOP 3
1. VPC Origins is assumed to run reliably within AWS's service commitments; an AWS-side fault in it affects production, and the team can't fix it.
2. The alternate path is assumed to work, but it lies outside the main configuration and is for development only; it may be untested, not meant for customer-scale traffic or not routed the same way.
3. A single-vendor, single-mechanism dependency has no customer-facing fallback; customer access is assumed unchanged only while AWS holds.

## N14
### TOP 3
1. Many products share one internal service, so a failure or degraded state there takes down ChatGPT, Codex, Voice, Connectors and files together.
2. Regional redundancy is assumed to hold while maintenance proceeds; maintenance by the provider can hit several copies or caches at once, and manual traffic redirect is slow.
3. Retries, circuit breakers and caches are assumed to limit damage; they can instead amplify load (retry storms) or serve stale or inconsistent data.

## N15
### TOP 3
1. A new version of the change-stream reader is assumed to behave like the old one; a bug in it can stop or corrupt live updates while sync servers and the store look healthy.
2. Authorisation filtering applies per connection downstream, so a regression in the component (or its interaction with filters) could leak or withhold data.
3. A deploy during normal use is assumed safe on restart; reconnection, resume position loss and thundering-herd reconnects can cause missed updates or load spikes.

## N16
### TOP 3
1. The IMS core's failover is assumed to work, yet a failover configuration issue was seen and never ticketed; in a real fault, failover may not work.
2. Vendor warnings on equipment are assumed to be low-risk or handled; unaddressed warnings are a known path to failure.
3. The 2020 chassis replacement is assumed to be equivalent; any configuration mismatch from that change is untracked, and a single IMS core is a single point of failure for calls, including emergency calls.

## N17
### TOP 3
1. Lab validation is assumed to represent production; lab tests miss real traffic mixes, scale and interactions.
2. Exchange Online and Teams share servers, so a defect hits both services at once; the blast radius is correlated.
3. A worldwide rollout over weeks is assumed to have staged gates and fast rollback; if it lacks them, a fault hits every region before it is detected.

## N18
### TOP 3
1. Large mobile game studios are assumed to keep buying; their ad budgets and in-house tools mean concentrated customers can churn or build in-house.
2. Expansion beyond games is assumed to be possible with the same product and sales motion; it means new buyers, new needs and new competitors.
3. A small seed round ($3.9M) is assumed to be enough runway to reach the next round while building, expanding and selling to enterprise accounts.

## N19
### TOP 3
1. The thesis that AI makes collaboration tools less useful is assumed true; if teams still want chat and docs, there is little demand for the alternative.
2. A Slack alternative is assumed able to overcome the incumbent's network effects and switching costs; paying-user growth after a relaunch is unproven.
3. Funding and cash are assumed to last long enough; a first version in late 2025 and a relaunch suggest the product is still searching for fit.

## N20
### TOP 3
1. Feeder A is assumed to hold the full load indefinitely during repairs; with B open, a loss of A leaves only the standby manual transfer and generators, so redundancy is gone.
2. The generators had issues in the 14 October load test, and are assumed to be fine as backup; UPS bridges only about five minutes, so a failed generator start means a power loss in minutes.
3. Closing feeder B's breaker after repair is assumed safe and uncomplicated; the manual campus-wide transfer and the dual PLC are assumed to work correctly, and closing into an unresolved fault can trip both paths.
