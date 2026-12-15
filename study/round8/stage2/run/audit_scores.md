# Round 8 stage 2 audit scores

| case | score (0-3) | rank of best item | reason |
|---|---|---|---|
| N1 | 1 | 1 | Weak recovery design named; cooling/facility loss never named. |
| N2 | 1 | 1 | Manual DB failover, same-datacenter replicas; no cooling or operator maintenance. |
| N3 | 2 | 1 | Load growth outrunning headroom; no single shared component named. |
| N4 | 2 | 2 | Safety check failing, automation at scale; no scope-analysis defect detail. |
| N5 | 1 | 1 | Generic first-of-kind subsystem fault; fault protection not named. |
| N6 | 1 | 1 | Solid rocket motors only; the propellant feed to the BE-4 engines is missed. |
| N7 | 2 | 1 | Maintenance error on shared inter-campus links; fibre maintenance not explicit. |
| N8 | 3 | 2 | Vendor outage with all services depending on it; item 1 adds wrong defaults when the vendor can't be read. |
| N9 | 2 | 3 | Test-toggle feature adding a failure point in the core path; startup hard dependency not named. |
| N10 | 2 | 2 | Maintenance changing topic ACLs/config; drift from declared definitions not named. |
| N11 | 2 | 2 | New disk layer, disk fill; capacity-allocation failure only implied. |
| N12 | 2 | 1 | Connectivity change severing the dedicated AWS connection; no-backup-route point is only partly covered by item 3. |
| N13 | 2 | 1 | AWS-side fault in VPC Origins; capacity detail missing. |
| N14 | 2 | 2 | Provider maintenance hitting redundant copies; capacity left short is not stated. |
| N15 | 1 | 3 | Deploy-safety assumption only; no replication slot or DB maintenance. |
| N16 | 2 | 2 | Unaddressed vendor warnings; NTP/clock not named. |
| N17 | 1 | 1 | Lab-vs-production mismatch; latent July-update defect not named. |
| N18 | 2 | 1 | Studios building in-house tools; AI not named as the reason. |
| N19 | 3 | 1 | Little demand for the alternative, given the AI-thesis premise. |
| N20 | 3 | 1 | Feeder A assumed to hold during repairs with B open; loss of A removes redundancy. |

Cases scoring 2 or 3: 14 of 20 (70%).
