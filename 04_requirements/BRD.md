# Business Requirements Document (BRD)

## 1. Objective
Enable eligible customers to be ranked before a call so the telesales team can use its capacity more effectively, with proposed explainability, traceability and customer-protection controls. Compliance is an approval dependency, not a demonstrated portfolio outcome.

## 2. Scope
**Implemented portfolio:** real UCI `bank-full.csv` only; historical SQL/data analysis, offline model comparison and Power BI reporting (FR-13/14). These artifacts do not implement CRM integration or prove live consent, ROI or causal impact.

**Proposed CRM MVP (FR-01-12 and NFR-01-08; Defined / Not Executed):** pre-call data snapshot, scoring/ranking, priority queue, reason codes, suppression/frequency rules, agent outcome capture, supervisor dashboard, monitoring, audit log, and pilot/A-B test.

**Out of scope:** credit decisions, pricing, automated voice calls, replacement of consent management, and customer lifetime value. Synthetic data and financial Excel/Sheets modules are excluded. This campaign portfolio does not evidence P&L, budgets, forecasts or cashflow experience for the SETA FP&A finance intern JD; those require separate work with real financial data.

## 3. Assumptions and constraints
- Production requires stable customer/campaign identifiers and feature-event timestamps; these are prerequisites to validate and are not supplied by UCI.
- CRM can receive batch scores or call a scoring API.
- Risk/Compliance approves data fields, frequency, and retention period.
- The current dataset is research evidence only; production requires separate data profiling and legal review.
- BR-05 excludes `duration`, `campaign`, `contact`, `day`, `month` from offline predictors. `y` and derived labels are targets only, never predictors; historical reporting may retain these dimensions.

## 4. Functional requirements
| ID | Requirement | Priority |
|---|---|---|
| FR-01 | Receive the eligible customer list and campaign context according to schedule | Must |
| FR-02 | Check consent, do-not-call/suppression status, and frequency caps before scoring/queue creation and immediately before dialing; deny contact on stale/unknown eligibility | Must |
| FR-03 | Create a feature snapshot with `as_of_timestamp`; enforce BR-05 and keep target labels separate from predictors | Must |
| FR-04 | Return score, priority band, reason codes, model version, and `scored_at` | Must |
| FR-05 | Create the queue by score after applying hard-stop rules | Must |
| FR-06 | Allow agents to view priority, reason codes, permitted minimum information, and next action; atomically reserve each customer to one agent across active queues | Must |
| FR-07 | Allow agents to record outcome, opt-out, complaint, callback, and override reason; immediately block outbound contact on opt-out and retry idempotent suppression updates | Must |
| FR-08 | Allow supervisors to monitor KPIs, queue aging, capacity, and authorized priority overrides with reason/audit | Should |
| FR-09 | Allow Compliance to review audit logs, rule decisions, and model history | Must |
| FR-10 | Allow Analytics to monitor A/B treatment/control, lift, drift, and fairness slices | Must |
| FR-11 | Provide a mechanism to disable the model and return to the BAU queue | Must |
| FR-12 | Version rules and models; replay scores/ranks using immutable input snapshot and input order, feature/preprocessing/code/dependency versions and a deterministic tie-break | Must |

## 5. Proposed CRM non-functional requirements

All NFRs are Defined / Not Executed. The canonical TC-01-15 registry covers them; SLA, retention and threshold approvals remain open acceptance dependencies.
| ID | Requirement | Target/acceptance |
|---|---|---|
| NFR-01 | Availability | Queue is ready before the campaign cut-off; SLA to be confirmed by IT |
| NFR-02 | Performance | 95% of the scoring batch completes within the approved SLA |
| NFR-03 | Security | RBAC, encryption, secrets management, and least privilege |
| NFR-04 | Privacy | Display only necessary fields; apply policy-based retention and masking |
| NFR-05 | Auditability | Store immutable input snapshot reference/order, model/rule/feature/preprocessing/code/environment versions, score/rank, rule outcome, actor and timestamp |
| NFR-06 | Explainability | Reason codes are stable, understandable, and do not disclose prohibited information |
| NFR-07 | Fairness | Report metric differences across Risk-approved groups |
| NFR-08 | Observability | Alert on abnormal schema, freshness, drift, or target-rate conditions |

## 6. Proposed pilot success criteria (not achieved portfolio results)
1. The pilot has treatment/control groups and pre-registered KPIs.
2. Treatment conversion improves versus control or meets the approved non-inferiority threshold.
3. Calls per conversion improve without breaching complaint/opt-out guardrails.
4. 100% of pilot records can be traced to a score, version, and rule outcome.
5. No hard-stop violations occur during UAT or the pilot.
6. Agents and supervisors complete UAT with the task-success rate approved by the Product Owner.

## 7. Proposed CRM acceptance gates
Data readiness → Compliance approval → Model validation → UAT → Controlled pilot → Post-pilot review → Scale/iterate/rollback.

## Portfolio reporting scope

- **FR-13:** Historical fact and segment reporting must expose the record denominator, source grain, and fixed whole-source baseline.
- **FR-14:** Report ranking metrics using model × top_k as grain and isolate the holdout from historical slicers.

Acceptance is tracked under [US-13/14](user_stories.md) and [TC-16/17](RTM_test_cases_and_UAT.md). CRM readiness is a separate gate.
