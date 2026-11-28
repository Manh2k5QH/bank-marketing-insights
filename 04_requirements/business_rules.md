# Business Rules Catalogue

| ID | Rule | Type | Owner |
|---|---|---|---|
| BR-01 | Customer without required consent is not eligible for outbound contact | Hard stop | Compliance |
| BR-02 | Customer on do-not-call/suppression list is excluded | Hard stop | Compliance |
| BR-03 | Frequency cap is applied across campaigns, not only within one queue | Hard stop | Sales/Compliance |
| BR-04 | Pre-call scoring may use only data available at `as_of_timestamp` | Data control | Data |
| BR-05 | `duration` is prohibited in pre-call scoring | Data control | Data/Compliance |
| BR-06 | Score cannot override BR-01 to BR-03 | Priority | Product |
| BR-07 | Every score carries model version and scored_at | Audit | Data/IT |
| BR-08 | Every override requires authorized actor and reason | Audit | Sales |
| BR-09 | Callback requires next-action date/time and maximum retry policy | Operations | Sales |
| BR-10 | Opt-out captured during call triggers suppression update workflow | Privacy | Compliance/IT |
| BR-11 | Complaint is escalated through approved workflow and removed from active queue pending review | Customer protection | Compliance |
| BR-12 | Tie-breaking in queue is deterministic and documented | Operations | Product |
| BR-13 | Model may prioritize but cannot automatically reject a customer or determine product terms | Governance | Risk |
| BR-14 | Pilot treatment/control assignment is immutable after assignment | Experiment | Analytics |
| BR-15 | KPI refresh includes data freshness and denominator definition | Reporting | Analytics |
| BR-16 | Breached guardrail triggers alert and may trigger rollback according to approved runbook | Monitoring | Product/Risk |
