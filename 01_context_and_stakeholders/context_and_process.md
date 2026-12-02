# Context, Stakeholder Map, RACI, and Process

## Business context
The UCI source records term-deposit marketing outcomes. This case study examines historical subscription patterns and offline ranking under limited selection capacity. It does not establish how a particular bank operates, what its staffing costs are, or whether its customers experienced complaints.

**Delivery boundary:** the implemented portfolio uses only real UCI `bank-full.csv` for historical analysis, offline ranking and Power BI reporting (FR-13/14). The roles below are candidate stakeholders for discovery, not identified interview participants. The CRM target design is proposed; no deployed controls or approval are claimed.

## Stakeholder map
| Stakeholder | Needs/decisions | Influence | Engagement |
|---|---|---:|---|
| Sales Director | Subscriptions, capacity and productivity | High | Approve KPI, pilot gate |
| Telesales Manager | Queue allocation, team capacity | High | UAT, frequency policy |
| Telesales Agent | Clear queue, prioritization reasons, fast workflow | Medium | Interview, usability test |
| Marketing/Campaign | Targeting, content, calling schedule | Medium | Define campaign |
| CRM Product Owner/IT | Score, audit, and SLA integration | High | Solution design, release |
| Data/Analytics | Features, model, monitoring | Medium | Build/validate |
| Risk/Compliance | Consent, fairness, complaints, retention | High | Gate and periodic checks |
| Customer | Appropriate contact and opt-out rights | High impact | Consent/complaint feedback |

## RACI
| Deliverable | Sales Director | Sales Mgr | CRM/IT | Data | Compliance | Agent |
|---|---|---|---|---|---|---|
| KPI & success criteria | A | R | C | C | C | C |
| Data dictionary/feature eligibility | I | C | C | R | A | I |
| Scoring model | I | C | C | R | A | I |
| Queue policy | A | R | C | C | C | C |
| CRM implementation | I | C | A/R | C | C | I |
| UAT & pilot | A | R | R | C | C | C |
| Monitoring/rollback | A | R | R | R | C | I |

Each deliverable has one Accountable role. Compliance consultation does not replace the separate Compliance approval gate. Role assignments remain proposed.

## Elicitation questions
1. When is conversion defined, and does it require post-call confirmation?
2. How many calls does one agent handle per day, and what is the callback SLA?
3. What are the average cost per attempt and expected value per conversion?
4. Which system stores opt-out/complaint records, and how long does synchronization take?
5. What are the current daily, weekly, and campaign call limits?
6. Are failed attempts distinguished from unanswered calls?
7. What principle currently governs queue allocation?
8. Does the supervisor need the score and reason code, or only the priority group?
9. Is score override needed? Who is authorized, and what reason must be recorded?
10. Which fields may be used under the personal-data policy?
11. Should the model refresh daily, weekly, or by campaign?
12. What are the drift alert and rollback thresholds?
13. Do prior campaign outcomes have timestamps, and how long do they remain valid?
14. Are there customer groups requiring a minimum service rate?
15. Which channel receives consent, and where is consent evidence stored?

## Current-state evidence and discovery gap

The current state that can be inspected is the research delivery: the original CSV, independent SQL/Python analysis, exported evidence, and the Power BI report. Its [workflow diagram](../04_requirements/process_diagrams/research.svg) follows the actual implementation.

The dataset does not reveal a bank’s queue allocation, consent synchronization, callback policy, current staffing or approval process. No operational AS-IS diagram is asserted. Validate those questions through named stakeholders, process walkthroughs and system evidence before proposing a change against a baseline.

Potential improvement areas are discovery questions, not diagnosed bank defects. Record the source, owner, date and corroborating evidence for any pain point before including it in a business case.

## Proposed target process
1. CRM retrieves the eligible customer list and checks consent, suppression, and frequency caps.
2. The data service creates a feature snapshot using only data available before scoring.
3. The scoring service returns the score, priority band, reason codes, model version, and `scored_at`.
4. The queue engine applies rules and capacity limits, then atomically reserves a customer to one agent across active queues; concurrent requests cannot claim the same customer.
5. Immediately before dialing, recheck current consent, suppression and cross-campaign caps; deny contact on stale/unknown eligibility. Record outcome and next action. Opt-out blocks outbound contact immediately and emits an idempotent, retriable suppression update; duplicate/reordered events cannot undo suppression.
6. The supervisor monitors KPIs, fairness, drift, and overrides; Compliance reviews the audit log.
7. The A/B test and review gate determine whether to scale, adjust, or roll back.

## Out of scope for the proposed CRM MVP
Automated rate/product decisions; credit origination; automated voice-bot calling; replacement of consent management; customer-lifetime-value optimization.
