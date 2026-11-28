# Business Requirements Document (BRD)

## 1. Objective
Enable eligible customers to be ranked before a call so the telesales team can use its capacity more effectively, while ensuring that decisions are explainable, traceable, and compliant.

## 2. Scope
**In scope:** pre-call data snapshot, scoring/ranking, priority queue, reason codes, suppression/frequency rules, agent outcome capture, supervisor dashboard, monitoring, audit log, and pilot/A-B test.

**Out of scope:** credit decisions, pricing, automated voice calls, replacement of consent management, and customer lifetime value.

## 3. Assumptions and constraints
- Stable customer/campaign identifiers and timestamps are available for source data.
- CRM can receive batch scores or call a scoring API.
- Risk/Compliance approves data fields, frequency, and retention period.
- The current dataset is research evidence only; production requires separate data profiling and legal review.
- Post-call variables must not be used in the pre-call model.

## 4. Functional requirements
| ID | Requirement | Priority |
|---|---|---|
| FR-01 | Receive the eligible customer list and campaign context according to schedule | Must |
| FR-02 | Check consent, do-not-call/suppression status, and frequency caps before scoring/queue creation | Must |
| FR-03 | Create a feature snapshot with `as_of_timestamp`; exclude post-call fields | Must |
| FR-04 | Return score, priority band, reason codes, model version, and `scored_at` | Must |
| FR-05 | Create the queue by score after applying hard-stop rules | Must |
| FR-06 | Allow agents to view priority, reason codes, permitted minimum information, and next action | Must |
| FR-07 | Allow agents to record outcome, opt-out, complaint, callback, and override reason | Must |
| FR-08 | Allow supervisors to monitor KPIs, queue aging, capacity, and overrides | Should |
| FR-09 | Allow Compliance to review audit logs, rule decisions, and model history | Must |
| FR-10 | Allow Analytics to monitor A/B treatment/control, lift, drift, and fairness slices | Must |
| FR-11 | Provide a mechanism to disable the model and return to the BAU queue | Must |
| FR-12 | Version rules and models and support reproducible scoring | Must |

## 5. Non-functional requirements
| ID | Requirement | Target/acceptance |
|---|---|---|
| NFR-01 | Availability | Queue is ready before the campaign cut-off; SLA to be confirmed by IT |
| NFR-02 | Performance | 95% of the scoring batch completes within the approved SLA |
| NFR-03 | Security | RBAC, encryption, secrets management, and least privilege |
| NFR-04 | Privacy | Display only necessary fields; apply policy-based retention and masking |
| NFR-05 | Auditability | Store input snapshot reference, score, rule outcome, actor, and timestamp |
| NFR-06 | Explainability | Reason codes are stable, understandable, and do not disclose prohibited information |
| NFR-07 | Fairness | Report metric differences across Risk-approved groups |
| NFR-08 | Observability | Alert on abnormal schema, freshness, drift, or target-rate conditions |

## 6. Success criteria
1. The pilot has treatment/control groups and pre-registered KPIs.
2. Treatment conversion improves versus control or meets the approved non-inferiority threshold.
3. Calls per conversion improve without breaching complaint/opt-out guardrails.
4. 100% of pilot records can be traced to a score, version, and rule outcome.
5. No hard-stop violations occur during UAT or the pilot.
6. Agents and supervisors complete UAT with the task-success rate approved by the Product Owner.

## 7. Acceptance gates
Data readiness → Compliance approval → Model validation → UAT → Controlled pilot → Post-pilot review → Scale/iterate/rollback.

## Portfolio reporting scope

- **FR-13:** Historical fact and segment reporting must expose the record denominator, source grain, and fixed whole-source baseline.
- **FR-14:** Report ranking metrics using model × top_k as grain and isolate the holdout from historical slicers.

Acceptance is tracked under [US-13/14](user_stories.md) and [TC-16/17](RTM_test_cases_and_UAT.md). CRM readiness is a separate gate.
