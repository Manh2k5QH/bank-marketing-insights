# Risk Log & Decisions / Trade-offs

**Evidence boundary:** implemented artifacts analyze only real UCI `bank-full.csv`. CRM/pilot controls are proposed (Defined / Not Executed); analytical reconciliation is separate from Desktop UAT, which remains pending/partial. No business, Compliance or regulatory sign-off is implied.

## Risk log
| ID | Risk | Likelihood | Impact | Mitigation/owner |
|---|---|---:|---:|---|
| R-01 | Leakage from post-call fields | High | High | Exclude duration/campaign/contact/day/month; separate y/derived targets; verify feature timestamps before CRM use (TC-03); Data |
| R-02 | Consent/suppression data stale | Medium | High | Freshness policy and consent/suppression/cap recheck immediately before dial; deny stale/unknown eligibility (TC-02/06); Compliance |
| R-03 | Model bias or unequal service | Medium | High | Approved fairness slices, human review; Risk |
| R-04 | Offline lift does not transfer | High | High | Randomized pilot, control, stopping rules; Analytics |
| R-05 | Agent ignores or distrusts score | Medium | Medium | Reason codes, training, usability test; Sales |
| R-06 | Over-contact increases complaint | Medium | High | Cross-campaign frequency cap, guardrail alert; Compliance |
| R-07 | Data drift over time | Medium | Medium | Monitoring, backtest, refresh/retrain gate; Data |
| R-08 | Missing cost/value prevents ROI proof | High | Medium | Obtain actual cost and contribution evidence validated by Finance |
| R-09 | Unauthorized access to customer data | Low/Medium | High | RBAC, masking, audit, least privilege; IT |
| R-10 | Small segment creates unstable rate | Medium | Medium | Minimum-volume suppression, confidence intervals; Analytics |
| R-11 | Concurrent queue claims cause duplicate calls | Medium | High | Atomic reservation across active queues; concurrency and release-policy tests (TC-06); CRM/IT |
| R-12 | Retried/reordered opt-out events restore eligibility or duplicate effects | Medium | High | Immediate durable block and idempotent suppression retries; no retry restores eligibility (TC-07); CRM/IT |
| R-13 | Score/rank replay changes with input order or environment | Medium | High | Immutable snapshot/order plus feature/preprocessing/model/rule/code/dependency versions and seeds; declare numerical tolerance and exact tie-break (TC-12); Data |
| R-14 | Analytical checks mistaken for Desktop or CRM acceptance | Medium | High | Separate analytical evidence from pending/partial Desktop UAT; CRM TC-01-15 remain Defined / Not Executed; Product |
| R-15 | Portfolio overstated as FP&A or compliance experience | Medium | Medium | State SETA JD gap: no P&L, budgets, forecasts, cashflow or Excel/Sheets finance evidence; no invented data or sign-off; Portfolio owner |

## Decisions & trade-offs
1. **Chosen source:** `bank-full.csv`, not the enriched `bank-additional-full.csv`, to keep the primary portfolio narrative aligned to the supplied Bank Marketing definition and avoid mixing feature semantics. The enriched file remains a possible extension.
2. **Exclude terminal-contact fields:** duration, campaign, contact, day and month are excluded from offline predictors. Confirm timestamps for remaining fields before CRM use.
3. **Logistic baseline first:** prioritizes explainability and governance before a more complex challenger.
4. **Top-k ranking, not yes/no classification:** aligns with limited call capacity and makes the operating threshold explicit.
5. **Controlled pilot, not immediate rollout:** offline association cannot prove incremental impact.
6. **`unknown` retained as a category initially:** prevents silently inventing business meaning; data owner must decide later whether it represents missingness or a real operational state.
7. **No ROI number yet:** costs and deposit value are absent; publishing a fabricated amount would be misleading.

8. **Target/predictor separation:** `y` and derived labels are used for supervised fitting/evaluation only; no target enters scoring features. Terminal-contact fields can remain historical dimensions without becoming eligible predictors.
9. **Reproducibility includes order and environment:** same input data alone is insufficient. Capture snapshot/hash, row order, split boundary, feature/preprocessing/model/rule/code/dependency versions and seeds. UCI source-row identity is not production customer identity; source ordering is not a timestamped CRM contract.
10. **One accountable role per RACI deliverable:** Compliance remains consulted on queue/pilot/rollback deliverables and retains a separate approval gate. All stakeholder assignments are proposals.
11. **One 17-case registry:** TC-13 fairness, TC-14 observability, TC-15 security/privacy; all NFR-01-08 map to cases. Missing approved SLA, retention and threshold values remain open dependencies, not passes.
12. **Native card contract:** unfiltered/All model or Top-K defaults to Logistic Regression / 30% for native default cards; explicit multi-model or multi-Top-K selection returns blank. Raw Benchmark measures require one row. Desktop interaction checks remain pending/partial.
13. **No finance scope expansion:** the SETA FP&A finance intern JD calls for P&L, budgeting, forecasting, cashflow and Excel/Sheets with real finance data. This marketing portfolio offers analysis/requirements evidence only; it does not meet those finance-specific evidence needs. No synthetic finance data or financial Excel module is added.
