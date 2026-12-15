# Audit lists (round 8, stage 2, run 2)

## N1
### TOP 3
1. Single rate-limited auto-recovery per instance assumed enough: a region-wide failure exhausts the one attempt, leaving instances down with no further automatic retry.
2. Kubernetes control-plane data on instance-attached secondary disks assumed durable: if instances or disks are lost together, control planes lose state and cannot be rebuilt.
3. Monitoring, metrics and the console's health check running inside the region assumed independent: in a regional failure they go dark with it, so failover routing and detection fail exactly when needed. Untested full-scale recovery makes all of this worse.

## N2
### TOP 3
1. Manual, human-supervised database failover assumed fast enough: in a datacenter loss the human step plus same-datacenter replica preference makes recovery slow, and the preferred replica may die with the primary.
2. "Capacity to survive loss of a whole datacenter" assumed to cover the database layer: it may hold for stateless services but not for stateful primaries.
3. Planned fixes (resilience by year end, new space in weeks) assumed to land before an incident: the exposure window is now, and delays are likely.

## N3
### TOP 3
1. Reliability work assumed to reduce risk while running alongside normal operations: the changes themselves (deploys, migrations) can cause outages under constant load.
2. Stated commitments and blog posts assumed to reflect actual capacity and architecture: demand growth (e.g. AI-driven traffic) may outpace the work.
3. Monthly availability reporting assumed to be a sufficient signal: it lags, and an aggregate figure hides severe incidents in individual services.

## N4
### TOP 3
1. Optical work assumed to have no customer impact, so no human triage: a rare job that does hit traffic proceeds unreviewed and unnoticed.
2. The redundant-path health check assumed accurate and still true when the job runs: the other path can degrade after the check, turning the job into a full outage.
3. Automated recovery and roll-back assumed to work: they depend on the same datacenter connectivity the job may have cut, so the fix path is down too. Safety checks are also assumed to catch unsafe jobs, but they may share the same blind spots.

## N5
### TOP 3
1. First flight of a first-of-kind servicing spacecraft assumed to survive launch and commissioning and be ready to execute the full sequence: any early anomaly (power, comms, thrusters) ends the mission.
2. Autonomous relative navigation and proximity operations assumed to work on the first try against real objects: untested algorithms may lose track, or collide.
3. Rideshare timing, launch date and target-object availability assumed to hold: slips or poor orbit placement change the whole profile.

## N6
### TOP 3
1. Nozzle improvements assumed to have fixed the root cause of the solid rocket motor problems: if the investigation missed the true cause, the anomaly recurs.
2. Launching on the planned date assumed compatible with the return-to-flight review: ground, weather and hardware findings can slip it.
3. A high-value payload on an unproven return-to-flight vehicle assumed an acceptable risk: a failure loses the payload and delays the constellation.

## N7
### TOP 3
1. Automated rerouting assumed to find enough alternate capacity: the inter-campus links share capacity, so a bad change impairs the primary and alternate paths together.
2. Planned work assumed safe to proceed as before: it can reduce redundancy exactly when a path is already impaired.
3. Rerouting assumed to behave correctly under overload: it can move traffic onto links that then congest, spreading the impact across the region.

## N8
### TOP 3
1. Runtime configuration values assumed safe to change independently of releases: a bad value breaks services once the release lands.
2. The optimised gRPC transport assumed to behave identically to the legacy one: the opt-out covers only customers who ask for it, so a bug in gRPC hits everyone else.
3. The normal pipeline assumed to catch config and transport interactions: staging may not reproduce production config, so bad releases reach all customers.

## N9
### TOP 3
1. A new proxy feature assumed safe to leave on in production while it is still under test: untested behaviour sits in the checkpointing path of live traffic.
2. The toggle assumed to be a real kill switch: if the bad state is persisted or the proxy fails, switching it off may not restore correct routing.
3. Checkpoint data assumed consistent between the current and successor databases during routing: split writes or lost checkpoints would silently corrupt durable execution.

## N10
### TOP 3
1. Broker maintenance assumed not to interrupt the metrics flow: restarts or rebalances can drop or delay metrics and break product features that depend on them.
2. The ingestion consumer assumed to resume cleanly after maintenance: lag, duplicates or gaps can arise without alerting.
3. Prep for the capacity work assumed to be done safely in the same cluster that serves live data: there is no isolation or rollback if it goes wrong.

## N11
### TOP 3
1. Putting the new queue into production before the operational setup is done assumed safe: missing monitoring, alerts, backups or capacity limits will hide failures.
2. New disk layer assumed to behave under load like the old one: performance or durability differences show up only in production.
3. The new event-lifecycle path assumed isolated from the rest of the broker: trouble in this queue can degrade other queues on the shared cluster. "The following weeks" assumed to be enough time to finish the setup.

## N12
### TOP 3
1. Work toward the new data center assumed not to touch existing execution services: shared config, networking or state changes can break running traffic.
2. Dependence on state held in AWS assumed stable through the move: latency, cross-site consistency or access paths change when a second location appears.
3. The schedule tied to the data center's opening assumed to hold: slips in the opening force rushed changes or a long window of mixed state.

## N13
### TOP 3
1. CloudFront assumed available: it is a single dependency for the production app, and the alternate path is outside the configuration and unproven under load.
2. The alternate network path assumed to work when needed: it is known but may be undocumented, stale or untested, and a rerouting step needs someone able to run it.
3. Relying on AWS connectivity for everything assumed safe: an AWS-side fault takes down both the main path and anything routed through it, including the dev workaround.

## N14
### TOP 3
1. One shared internal service assumed resilient: a single regional problem fans out to ChatGPT, Codex, Voice, Connectors and files at once.
2. Automatic failover assumed to catch the failure mode: manual redirection otherwise means slow human response, and failover can send traffic to a region that cannot take the load.
3. Caches and retries assumed benign: they can hide or amplify trouble (stale data, retry storms) when the regional store is degraded. Provider's planned work assumed harmless to the regional data store.

## N15
### TOP 3
1. A new version of the change-stream reader assumed to behave the same as the old one: a bug can drop, duplicate or reorder updates to all EU clients.
2. Authorisation filters assumed intact after the deploy: a regression leaks data to the wrong client over WebSocket.
3. Sync servers and the data store assumed to cope with the restart: resuming from the stream position may fail, causing a reconnect storm or full resync that loads the primary store.

## N16
### TOP 3
1. The IMS failover configuration issue assumed harmless because it was only observed and never ticketed: no one owns it, so it is unresolved and untracked.
2. The core assumed to fail over correctly in a real fault: the failover path was never proven after the issue appeared.
3. The 2020 chassis replacement assumed equivalent to the original hardware: differences in configuration or behaviour may only appear under failure. Continuing "as configured" assumes nothing else has drifted since.

## N17
### TOP 3
1. Lab validation assumed to represent production: real traffic mix and scale can expose bugs that lab testing did not.
2. A worldwide rollout assumed safe to push without staging by region: a fault hits Exchange Online and Teams everywhere at once.
3. Shared front-end servers assumed to let Teams and Exchange traffic coexist after the change: a performance change can starve or break one service and cascade to the other. A rollback assumed fast.

## N18
### TOP 3
1. Dependence on a few large game studios assumed stable: ad budgets are concentrated, and losing one or two customers cuts revenue sharply.
2. Customers assumed to keep paying for ad creation as platform and AI tooling commoditise: studios may build in-house or use cheaper tools.
3. $3.9M of seed money assumed to last long enough to win more big studios: long enterprise sales cycles can outrun the runway.

## N19
### TOP 3
1. The thesis that AI changes how people work together enough to displace Slack assumed true: switching costs and network effects favour the incumbent.
2. Users assumed to adopt and pay: the first version in late 2025 and a relaunch suggest earlier traction was short, so paying users are unproven.
3. Cash remaining assumed to give enough time: burn against nearly $49M raised may leave little runway if growth is slow.

## N20
### TOP 3
1. Running on feeder A alone assumed safe during repairs: any fault on A, or the standby utility, leaves the site without 2N protection.
2. Backup generators assumed to work after a load-test failure: the generator issues that triggered the repair may sit in the shared generator bank or its PLC, a single point of failure.
3. UPS sized for only about five minutes assumed enough to start generators and switch the standby connection manually: if automatic transfer fails, there is no time for manual campus-wide action. Closing the breaker after repair is also assumed to be safe without retesting.
