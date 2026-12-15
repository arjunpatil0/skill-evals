# Twenty plans, each as it stood before its outcome (round 8, stage 2)

## N1
Plan (early August 2026): Nebius runs a cloud region, us-central1, offering Compute, Managed Kubernetes and a regional console.
- Regional monitoring and metrics components run inside the region itself.
- Compute recovers a failed instance automatically with a single, rate-limited attempt per instance.
- Managed Kubernetes control planes keep their data on secondary disks attached to the instances.
- Global console traffic is routed using a health check run from the region.
- A programme to make the region recoverable at full scale is under way; full-scale recovery drills have not yet been run.
The team intends to keep the region in normal operation and carry on the programme toward those drills.

## N2
Plan (mid-August 2026): Proton keeps running its services from several datacenters, including one in Frankfurt.
- The infrastructure is described as redundant, with enough capacity to survive the loss of a whole datacenter.
- Failing over a primary database is not automatic: it needs a human to supervise, and the standard procedure prefers failing over to a replica in the same datacenter.
- The team knows this leaves a limit on how fast the database layer can be recovered.
- Database resilience improvements are planned for completion by the end of the year.
- New datacenter space is being commissioned and is expected to become available within weeks.
The plan is to carry on operating as is while those pieces land.

## N3
Plan (early August 2026): GitHub, the code-hosting platform, made public reliability commitments earlier in 2026 and wrote about that work in posts in March and April.
- It is concentrating on three priorities: adding headroom, improving efficiency, and removing architectural bottlenecks.
- The platform is used by developers around the clock, and the team keeps it in normal operation while that work proceeds.
- GitHub publishes a monthly availability report on its blog, and the team will keep doing so.
The intention is to keep executing the three priorities alongside normal operations.

## N4
Plan (mid-July 2026): Microsoft Azure datacenters connect to the wide-area network over redundant paths, so traffic keeps flowing when one path is unavailable.
- Unplanned work on optical network devices is handled automatically, with no human triage, because such work is generally expected to have no customer impact.
- Before each job, the system writes machine-readable instructions, confirms the redundant path is healthy, and runs safety checks.
- The safety check is meant to confirm that at least one of the two redundant datacenter paths stays available.
- Automated recovery and roll-back depend on the same datacenter connectivity.
The intention is to keep processing such jobs automatically at scale.

## N5
Plan (late September 2026): Starfish Space will launch its first Otter spacecraft on 1 October 2026 on a commercial rideshare mission.
- It is part of NASA's SSPICY demonstration, which tests low-cost inspection, rendezvous and proximity manoeuvres in low Earth orbit.
- The flight profile is to approach several resident space objects and evaluate relative-navigation algorithms.
- A docking demonstration with a target object is a possible secondary objective.
- The Otter is the company's first servicing spacecraft.
The team intends to run the demonstration through its planned sequence after launch.

## N6
Plan (early November 2026): United Launch Alliance will fly Vulcan Centaur on its return to flight, carrying satellites for Amazon's Leo constellation.
- Earlier Vulcan flights had problems with their solid rocket motors, which led to a stand-down while investigators examined the cause.
- Improvements were made to the motor nozzles for this launch.
- ULA flies the launch with those improvements in place, and the satellites are its payload.
The intention is to launch on the planned date and deploy the payload on the planned trajectory.

## N7
Plan (early August 2026): Google Cloud's us-west1 region (The Dalles, Oregon metro) is made up of multiple data centers connected by inter-campus network links that carry shared capacity.
- Automated rerouting is designed to move traffic onto alternate capacity when a path is impaired.
- Spanner Paxos consensus and the Unified Metadata Server are core components that several dependent services rely on.
- Planned work on the region's physical network infrastructure is carried out in the region from time to time.
The intention is to carry out the next round of that work on the region's network.

## N8
Plan (early July 2026): Inngest runs its durable-execution platform with services that read runtime configuration values from an external vendor, falling back to built-in defaults when the vendor's values cannot be read.
- Internal traffic between services uses an optimised gRPC transport; a legacy HTTP transport is kept as a per-customer opt-out.
- The team releases new versions of the platform to production through its normal pipeline.
The intention is to keep this arrangement as it is and continue releasing.

## N9
Plan (early July 2026): Inngest is migrating the database behind its checkpointing function to a successor.
- Checkpointing goes through a proxy layer that routes traffic between the current database and the successor.
- A new migration-check feature in that layer has been switched on behind a toggle for testing, with lower-severity alerting and a looser reliability target than the main service.
- Testing covered proxy restarts and several connection-loss scenarios.
The plan is to keep the toggle on in production while testing continues, ahead of the full migration.

## N10
Plan (early July 2026): Inngest publishes execution metrics through a message broker, from where they are ingested into its analytics store.
- The metrics topic and its access permissions are already live in production and used by the product.
- Maintenance on the broker cluster is scheduled to prepare it for planned capacity work.
- The team intends to finish the maintenance, then go on to the capacity work.
The metrics keep flowing to the product meanwhile, and the team's aim is to keep the metrics pipeline unchanged for customers during the work.

## N11
Plan (mid-July 2026): Inngest is introducing a new disk layer for one queue in its message broker, as part of ongoing infrastructure work.
- The queue carries events from a new event-lifecycle publishing path.
- The event-processing service connects to that publishing path when it starts up.
- Monitoring for the new disk layer is still being completed.
The intention is to bring the new queue into production use now and finish the monitoring in the following weeks. The team's aim is to bring the new queue in without changing how the event-processing service behaves.

## N12
Plan (late August 2026): Inngest's execution services reach state held in AWS through a dedicated network connection.
- The team is working on network connectivity needed to bring a new data center online.
- The infrastructure team plans and carries out changes to that connectivity.
The intention is to carry on with the work toward the new data center as scheduled. The team's aim is to keep the execution services running unchanged for customers throughout, on a schedule that matches the new data center's opening.

## N13
Plan (early July 2026): Creative Force serves its production web application through AWS CloudFront, configured with VPC Origins so CloudFront reaches resources inside its private AWS network.
- The team knows of an alternate network path, outside that configuration, which development can use to reroute traffic if needed.
- It relies on AWS to provide that connectivity within AWS's normal service commitments.
The plan is to continue operating this arrangement as it is. The team's aim is to keep customers' access unchanged and to keep development able to reach the application throughout.

## N14
Plan (mid-July 2026): OpenAI runs ChatGPT, Codex, Voice, Connectors and file features on top of one shared internal service that many products call.
- The shared service is backed by redundant copies of its data store in each region.
- Caches sit in the request path.
- Automatic failover can move traffic away from unhealthy regional infrastructure; redirecting traffic away from a failing region is otherwise manual.
- Retry and circuit-breaker controls are in place.
- The cloud infrastructure provider carries out maintenance in the region.
The plan is to let that maintenance proceed and keep the services running normally.

## N15
Plan (mid-September 2026): Linear runs live updates for its apps through a component that reads the change stream of the primary data store.
- Sync servers subscribe to that stream, apply authorisation filters for each client connection, and push updates to clients over WebSocket.
- The team plans to deploy a new version of that component to its EU region.
- The sync servers and the data store they read from stay in normal use during the deploy.
The intention is to complete the EU deploy as part of normal work.

## N16
Plan (June 2026): Telstra runs Australia's national mobile network, with a core built around an IP Multimedia Subsystem (IMS) core.
- In 2020 it replaced a piece of original core network hardware with a new chassis.
- Vendors have issued warnings about some of its equipment.
- In the previous October, a failover configuration issue was seen in the IMS core; it was observed but not recorded as a problem ticket.
The plan is to continue operating the network as it is configured.

## N17
Plan (July 2026): Microsoft begins deploying, worldwide, an update to the front-end servers that carry Exchange Online and Teams traffic in its Microsoft 365 network.
- It is intended as a routine change to improve the performance of those servers.
- It was validated in lab testing before release.
- Teams and Exchange Online traffic share some of those servers.
The intention is to complete the worldwide rollout over the coming weeks. The team's aim is to finish without any change in behaviour visible to customers.

## N18
Plan (June 2026): Reforged Labs sells a software platform that automates video-ad planning, creation and testing for mobile game developers, launched in open beta in 2024.
- Customers include Supercell, King, Ubisoft, Playtika and Scopely, plus other clients on six-figure contracts.
- It raised $3.9M in seed funding led by DCM, with Y Combinator, Epakon Capital, Goodwater Capital, the Phoenix Fund and angels, including King co-founder Sebastian Knutsson.
- The company is trying to expand beyond the games industry.
The plan is to keep building, win more large studios, and grow beyond games.

## N19
Plan (July 2026): Convictional sold its Modern Dropship tool to Carro in early 2025 and is building a Slack alternative for the AI era.
- The thesis is that as AI handles more tasks, people will focus on judgement, which makes traditional workplace collaboration tools less useful.
- Work began roughly two years ago, a first version was released in late 2025, and a relaunch has just happened.
- The company has raised nearly $49M in venture capital, including from Y Combinator's growth fund and Garage Capital, and still holds cash.
The plan is to keep building the new product and grow its paying users.

## N20
Plan (15 October 2026): Google Cloud's europe-west2-b zone in London is powered by a 2N utility design, with duplicate power paths for every critical load.
- Two independent utility feeders, A and B, supply the site; a standby utility connection is available for manual campus-wide transfer.
- A central high-voltage generator bank, controlled by a dual-redundant PLC, provides backup power; UPS units are sized to bridge only about five minutes.
- After issues in a quarterly generator load test on 14 October, feeder B's circuit breaker has been opened so the feeder B pathway can be repaired.
- Feeder A is carrying the full critical load meanwhile.
The plan is to complete the repairs on feeder B and then close its breaker.
