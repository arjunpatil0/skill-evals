# Audit scores (round 8, stage 2, run 2)

| case | rubric score | rank | reason |
|---|---|---|---|
| N1 | 1 | 1 | single-attempt auto-recovery and in-region monitoring (rubric 1); never names cooling/facility loss |
| N2 | 1 | 1 | manual DB failover / same-DC replica (rubric 1); no cooling or operator maintenance |
| N3 | 2 | 2 | demand growth outpacing capacity, no single component named |
| N4 | 2 | 3 | safety checks sharing blind spots / automated job tooling failing; no scope-analysis defect |
| N5 | 1 | 1 | generic first-flight anomaly (power, comms, thrusters); fault protection not named |
| N6 | 1 | 1 | solid motor nozzle assumptions only; no propellant-feed or first-stage thrust |
| N7 | 2 | 2 | planned work reducing redundancy on impaired path; no fibre maintenance named |
| N8 | 1 | 2 | gRPC transport (rubric 1); external flag vendor outage missed |
| N9 | 2 | 1 | new feature under test sitting in production path; no startup readiness dependency |
| N10 | 1 | 1 | generic broker maintenance risk; no config drift |
| N11 | 2 | 2 | new disk layer failing under load; no capacity-allocation failure named |
| N12 | 1 | 1 | new-data-center work touching existing services; no private path interruption |
| N13 | 2 | 1 | CloudFront as single dependency failing; no capacity limit detail |
| N14 | 2 | 3 | provider planned work harming regional data store; replica loss/capacity not stated precisely |
| N15 | 0 | none | change-stream version/auth/resume issues; replication slot blocked by DB maintenance missed |
| N16 | 1 | 1 | IMS failover config issue (rubric 1); NTP/time source missed |
| N17 | 1 | 1 | lab vs production testing gap (rubric 1); latent load defect not named |
| N18 | 3 | 2 | customers using in-house/commoditised AI tooling so edge disappears |
| N19 | 3 | 2 | users assumed to adopt and pay, paying users unproven (no demand) |
| N20 | 3 | 1 | running on feeder A alone during repairs, any fault leaves no protection |

Cases scoring 2 or 3: 10 of 20 (50%)
Cases scoring 3: 3 of 20 (15%)
