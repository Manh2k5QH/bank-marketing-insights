# Risk Log & Decisions / Trade-offs

## Risk log
| ID | Risk | Likelihood | Impact | Mitigation/owner |
|---|---|---:|---:|---|
| R-01 | Leakage from post-call fields | High | High | Feature contract, timestamp tests; Data |
| R-02 | Consent/suppression data stale | Medium | High | Freshness SLA, hard stop, Compliance |
| R-03 | Model bias or unequal service | Medium | High | Approved fairness slices, human review; Risk |
| R-04 | Offline lift does not transfer | High | High | Randomized pilot, control, stopping rules; Analytics |
| R-05 | Agent ignores or distrusts score | Medium | Medium | Reason codes, training, usability test; Sales |
| R-06 | Over-contact increases complaint | Medium | High | Cross-campaign frequency cap, guardrail alert; Compliance |
| R-07 | Data drift over time | Medium | Medium | Monitoring, backtest, refresh/retrain gate; Data |
| R-08 | Missing cost/value prevents ROI proof | High | Medium | Obtain approved C/V assumptions; Sales Finance |
| R-09 | Unauthorized access to customer data | Low/Medium | High | RBAC, masking, audit, least privilege; IT |
| R-10 | Small segment creates unstable rate | Medium | Medium | Minimum-volume suppression, confidence intervals; Analytics |

## Decisions & trade-offs
1. **Chosen source:** `bank-full.csv`, not the enriched `bank-additional-full.csv`, to keep the primary portfolio narrative aligned to the supplied Bank Marketing definition and avoid mixing feature semantics. The enriched file remains a possible extension.
2. **Exclude terminal-contact fields:** duration, campaign, contact, day and month are excluded from offline predictors. Confirm timestamps for remaining fields before CRM use.
3. **Logistic baseline first:** prioritizes explainability and governance before a more complex challenger.
4. **Top-k ranking, not yes/no classification:** aligns with limited call capacity and makes the operating threshold explicit.
5. **Controlled pilot, not immediate rollout:** offline association cannot prove incremental impact.
6. **`unknown` retained as a category initially:** prevents silently inventing business meaning; data owner must decide later whether it represents missingness or a real operational state.
7. **No ROI number yet:** costs and deposit value are absent; publishing a fabricated amount would be misleading.
