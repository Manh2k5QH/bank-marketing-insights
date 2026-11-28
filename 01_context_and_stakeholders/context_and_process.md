# Context, Stakeholder Map, RACI, and Process

## Business context
A retail bank runs a calling campaign to sell term deposits. Telesales capacity is limited; mass calling creates cost, reduces productivity, and may increase complaints. The objective is to support call prioritization, not replace agent judgment or turn the score into a credit decision.

## Stakeholder map
| Stakeholder | Needs/decisions | Influence | Engagement |
|---|---|---:|---|
| Sales Director | ROI, contract count, productivity | High | Approve KPI, pilot gate |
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
| Queue policy | A | R | C | C | A | C |
| CRM implementation | I | C | A/R | C | C | I |
| UAT & pilot | A | R | R | C | A | C |
| Monitoring/rollback | A | R | R | R | A | I |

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

## AS-IS process
1. Marketing creates a list based on campaign criteria.
2. The list is loaded into the CRM/queue; priority may be based on manual rules.
3. The agent calls the customer. If the customer is not reached, the record stays in the queue for retry (assumption to confirm).
4. When reached, outcomes, call count, and notes are updated.
5. The supervisor monitors call volume and conversion after the campaign ends.
6. Opt-out/complaint feedback may need to be synchronized with the suppression list.

**Pain points to confirm:** inconsistent prioritization; missing reason codes; no cross-campaign frequency control; volume-oriented KPIs; limited traceability for data and overrides.

## TO-BE process
1. CRM retrieves the eligible customer list and checks consent, suppression, and frequency caps.
2. The data service creates a feature snapshot using only data available before scoring.
3. The scoring service returns the score, priority band, reason codes, model version, and `scored_at`.
4. The queue engine applies business rules and allocates work based on agent capacity.
5. The agent calls and records the outcome, opt-out, complaint, and required next action.
6. The supervisor monitors KPIs, fairness, drift, and overrides; Compliance reviews the audit log.
7. The A/B test and review gate determine whether to scale, adjust, or roll back.

## Out of scope for the MVP
Automated rate/product decisions; credit origination; automated voice-bot calling; replacement of consent management; customer-lifetime-value optimization.
