# Business Rules Catalogue

FR-01-12 controls below are proposed CRM requirements (Defined / Not Executed). BR-04/05 also constrain the implemented offline feature contract; this does not prove live timestamp availability.

| ID | Rule | Type | Owner |
|---|---|---|---|
| BR-01 | Customer without current required consent is ineligible; recheck consent immediately before dialing and deny contact if eligibility is stale/unknown | Hard stop | Compliance |
| BR-02 | Customer on do-not-call/suppression list is excluded at queue creation and immediately before dialing | Hard stop | Compliance |
| BR-03 | Frequency cap is applied across campaigns, not only within one queue | Hard stop | Sales/Compliance |
| BR-04 | Pre-call scoring may use only data available at `as_of_timestamp` | Data control | Data |
| BR-05 | All five terminal-contact predictors `duration`, `campaign`, `contact`, `day`, `month` are excluded from offline scoring; `y` and derived labels are separate targets. Historical reporting dimensions do not imply feature eligibility | Data control | Data/Compliance |
| BR-06 | Score cannot override BR-01 to BR-03 | Priority | Product |
| BR-07 | Every score carries model/rule versions and scored_at plus immutable input snapshot reference/order and feature/preprocessing/code/dependency versions for replay | Audit | Data/IT |
| BR-08 | Every override requires authorized actor and reason | Audit | Sales |
| BR-09 | Callback requires next-action date/time and maximum retry policy | Operations | Sales |
| BR-10 | Opt-out immediately blocks outbound contact across active queues; persist an idempotent suppression event keyed to the original opt-out intent and retry delivery. Duplicate/reordered events cannot restore eligibility or duplicate effects | Privacy | Compliance/IT |
| BR-11 | Complaint is escalated through approved workflow and removed from active queue pending review | Customer protection | Compliance |
| BR-12 | Tie-breaking uses a documented stable customer/campaign key; reservations are atomic across active queues so one customer cannot be assigned concurrently to two agents | Operations | Product |
| BR-13 | Model may prioritize but cannot automatically reject a customer or determine product terms | Governance | Risk |
| BR-14 | Pilot treatment/control assignment is immutable after assignment | Experiment | Analytics |
| BR-15 | KPI refresh includes data freshness and denominator definition | Reporting | Analytics |
| BR-16 | Breached guardrail triggers alert and may trigger rollback according to approved runbook | Monitoring | Product/Risk |
