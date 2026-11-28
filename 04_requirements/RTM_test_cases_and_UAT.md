# RTM Test Cases & UAT Checklist

## Test cases

| ID | Requirement | Test data/scenario | Expected result |
|---|---|---|---|
| TC-01 | FR-01 | File has missing column, duplicate ID and invalid target | Ingestion rejects/quarantines rows and shows error reason |
| TC-02 | FR-02 / BR-01–03 | Customer has opt-out; customer exceeds weekly cap | Both are absent from queue; rule ID is logged |
| TC-03 | FR-03 / BR-04–05 | Feature event timestamp is after scored_at; input contains duration | Validation fails; pre-call scoring job does not consume duration |
| TC-04 | FR-04 | Valid snapshot is scored | Score, band, reason codes, model version and scored_at are populated |
| TC-05 | FR-05 | Same score for two customers; one breaches frequency cap | Breaching customer is excluded; tie order is deterministic |
| TC-06 | FR-06 / NFR-03 | Agent opens queue item | Only permitted fields display; unauthorized endpoint access is denied |
| TC-07 | FR-07 | Agent selects callback, opt-out or complaint | Required fields validate; next action/suppression/escalation event is created |
| TC-08 | FR-08 | Agent attempts override; supervisor performs authorized override | Unauthorized attempt denied; authorized action stores before/after and reason |
| TC-09 | FR-09 / NFR-05 | Auditor searches customer ref + scored_at | Reconstructable snapshot, version, rules, actor and timestamps returned |
| TC-10 | FR-10 | Treatment/control pilot record | Assignment remains immutable; dashboard shows both denominators |
| TC-11 | FR-11 | Simulate critical guardrail breach | New scoring stops, BAU queue activates, rollback event is logged |
| TC-12 | FR-12 | Re-run same input with same model/rule versions | Same score/rank is produced or difference is explained by versioned input |
| TC-13 | NFR-07 | Evaluate approved fairness slices | Report includes volume, metric, threshold and review status |
| TC-14 | NFR-08 | Stale schema or drift exceeds threshold | Alert identifies metric, owner and runbook action |

## UAT sign-off checklist

- [ ] Business owner confirms conversion definition and campaign grain.
- [ ] Compliance confirms consent, suppression, retention and allowed fields.
- [ ] Data owner confirms feature availability before scoring timestamp.
- [ ] Telesales manager confirms frequency cap and callback workflow.
- [ ] Agent completes queue and outcome-entry scenarios.
- [ ] Product owner verifies rollback to BAU.
- [ ] Analytics registers treatment/control assignment and stopping rules.
- [ ] All Must requirements have evidence attached to the RTM.

## Portfolio report UAT

| Test | Req | Procedure | Expected |
|---|---|---|---|
| TC-16 | FR-13 | Compare SQL and FactCampaign totals. Filter prior outcome success. Clear filters and inspect month order. | 45,211 records and 5,289 positives overall. Success shows 978/1,511. The 11.70% baseline stays fixed. |
| TC-17 | FR-14 | Select Logistic Regression and 30%. Toggle historical filters. Select two Top-K points. | 4,069 selected and 1.80× lift. Historical filters leave benchmark unchanged. Multi-selection blanks single-point cards. |

Before pilot UAT, extend TC-03 to a late/missing feature timestamp and TC-06 to concurrent reservation and a suppression change between reservation and dialing. Record owner, environment, evidence and disposition independently for Desktop and CRM.
