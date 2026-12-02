# Requirements Traceability Matrix (RTM)

Test IDs and scenarios are defined once in the [canonical 17-case registry](RTM_test_cases_and_UAT.md). CRM rows are proposed requirements: Defined / Not Executed. Offline evidence does not close CRM acceptance.

| Req ID | Stakeholder need / rules | User story | Test cases | Status |
|---|---|---|---|---|
| FR-01 | Valid campaign population | US-01 | TC-01 | Defined / Not Executed |
| FR-02 | Current eligibility before contact; BR-01/02/03/06 | US-02/06 | TC-02, TC-06 | Defined / Not Executed |
| FR-03 | Leakage-safe predictor contract; BR-04/05 | US-03 | TC-03 | Defined / Not Executed |
| FR-04 | Explainable ranking; BR-07 | US-04 | TC-04 | Defined / Not Executed |
| FR-05 | Capacity and deterministic queue; BR-03/06/12 | US-05 | TC-05 | Defined / Not Executed |
| FR-06 | Actionable queue and atomic reservation | US-06 | TC-06 | Defined / Not Executed |
| FR-07 | Outcome, opt-out and override capture; BR-08/09/10/11 | US-07/08 | TC-07, TC-08 | Defined / Not Executed |
| FR-08 | Supervisor KPIs, queue aging, capacity and overrides | US-08/09 | TC-08, TC-10 | Defined / Not Executed |
| FR-09 | Reconstruct decisions | US-11 | TC-09 | Defined / Not Executed |
| FR-10 | Controlled pilot and safeguards; BR-14/15/16 | US-09/10 | TC-10, TC-13, TC-14 | Defined / Not Executed |
| FR-11 | Safe BAU continuity | US-12 | TC-11 | Defined / Not Executed |
| FR-12 | Reproducible scoring and ordering | US-04/11 | TC-12 | Defined / Not Executed |
| NFR-01 | Campaign cut-off readiness; approved SLA pending | US-01 | TC-01 | Defined / Not Executed |
| NFR-02 | Batch timing; approved SLA/workload pending | US-01/04 | TC-01 | Defined / Not Executed |
| NFR-03 | Security and least privilege | US-06/11 | TC-06, TC-15 | Defined / Not Executed |
| NFR-04 | Privacy, masking and retention policy | US-06/07/11 | TC-15 | Defined / Not Executed |
| NFR-05 | Required audit fields and replay evidence | US-11 | TC-09, TC-12 | Defined / Not Executed |
| NFR-06 | Understandable permitted reasons | US-04 | TC-04 | Defined / Not Executed |
| NFR-07 | Approved fairness groups and thresholds | US-10 | TC-13 | Defined / Not Executed |
| NFR-08 | Schema/freshness/drift/target-rate alerts | US-10/12 | TC-14 | Defined / Not Executed |
| FR-13 | Historical source grain, denominator and fixed baseline | US-13 | TC-16 | Analytically verified; representative Desktop checks completed; full UAT remains partial |
| FR-14 | Model x top_k grain and holdout isolation | US-14 | TC-17 | Analytically verified; representative Desktop checks completed; full UAT remains partial |

## Recommendation traceability

| Recommendation | Supporting evidence / limitation | Requirements |
|---|---|---|
| Pre-call scoring plus reason codes | Offline allowlist supports candidate features; reason codes remain proposed | FR-03/04, NFR-06 |
| Controlled top-30% pilot | Offline lift 1.80x; incremental causal impact unproven | FR-10 |
| Hard-stop checks and immediate suppression | Customer-protection design only; no deployed CRM evidence | FR-02/06/07, BR-01/02/03/10/12 |
| Monitor and roll back | Proposed guardrails and BAU continuity | FR-10/11, NFR-08 |

Source evidence: real `data/bank-full.csv`, `02_data_analysis/artifacts/fact_campaign.csv` and `03_model_and_value/artifacts/model_comparison.csv`; native card defaults are specified in `05_power_bi/sage_measures.dax`. The 11.70% historical baseline and 25.43% holdout baseline describe different populations and are not interchangeable.

A row becomes accepted only when named owner, environment, dated execution evidence and approval are recorded. Partial analytics or DAX evidence is not Desktop UAT sign-off or production readiness.
