# Requirements Traceability Matrix (RTM)

| Req ID | Stakeholder need/evidence | User story | Test case | Status |
|---|---|---|---|---|
| FR-01 | Campaign execution needs valid target list | US-01 | TC-01 schema/count/duplicate validation | Defined |
| FR-02 | Customer protection; BR-01–03 | US-02 | TC-02 consent/suppression/frequency exclusion | Defined |
| FR-03 | Leakage risk from terminal-contact context | US-03 | TC-03 timestamp and predictor contract | Defined |
| FR-04 | Supervisor needs explainable ranking | US-04 | TC-04 score/version/reason code completeness | Defined |
| FR-05 | Limited agent capacity; campaign efficiency | US-05 | TC-05 rule precedence and deterministic queue | Defined |
| FR-06 | Agent needs actionable queue | US-06 | TC-06 RBAC and permitted fields | Defined |
| FR-07 | Accurate outcome and opt-out reporting | US-07 | TC-07 mandatory outcome and suppression event | Defined |
| FR-08 | Manager needs operational control | US-08 | TC-08 authorized/unauthorized override | Defined |
| FR-09 | Compliance needs evidence | US-11 | TC-09 reconstruct decision from audit ID | Defined |
| FR-10 | Decision needs causal pilot and safeguards | US-09/10 | TC-10 treatment/control KPI and alert | Defined |
| FR-11 | Safe continuity after issue | US-12 | TC-11 rollback to BAU and audit event | Defined |
| FR-12 | Reproducibility and governance | US-04/11 | TC-12 versioned model/rule replay | Defined |
| NFR-03 | Data protection | US-06/11 | TC-06 RBAC, masking, unauthorized access | Defined |
| NFR-05 | Auditability | US-11 | TC-09 required audit fields present | Defined |
| NFR-07 | Fair treatment monitoring | US-10 | TC-13 approved group slices and thresholds | Defined |
| NFR-08 | Early warning on data and model health | US-10 | TC-14 stale schema and drift alert | Defined |

NFR-01 (availability), NFR-02 (performance), NFR-04 (privacy) and NFR-06 (explainability) have no dedicated test case yet. Their targets need IT and Compliance input first.

## Recommendation traceability
| Recommendation | Supporting evidence | Requirements |
|---|---|---|
| MVP score + reason codes | Pre-call baseline; top-30% benchmark | FR-03, FR-04, NFR-06 |
| Start with controlled top-30% pilot | Offline lift 1.80x; causality still unproven | FR-10 |
| Hard-stop suppression/frequency | Customer protection and operational risk | FR-02, BR-01–03 |
| Monitor and rollback | Model/data/complaint risk | FR-10, FR-11, NFR-08 |

No RTM row is considered production-ready until the named owner, test evidence, and approval date are populated.

## Portfolio analytics traceability

| Req ID | User story | Test | Evidence | Status |
|---|---|---|---|---|
| FR-13 | US-13 | TC-16 | fact_campaign.csv and DuckDB reconciliation | Data verified, Desktop UAT pending |
| FR-14 | US-14 | TC-17 | model_comparison.csv and Top-K chart | Benchmark verified, Desktop UAT pending |
