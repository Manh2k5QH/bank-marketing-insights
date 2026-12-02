# Portfolio Review and Evidence Status

The portfolio supports review of real-data analytics and a proposed CRM/pilot design. The next approval concerns data readiness and pre-registered pilot design; production readiness and pilot execution are separate gates.

| Area | Evidence and current status |
|---|---|
| Source and grain | Existing real UCI bank-full.csv only. 45,211 records; 5,289 positive outcomes. A row is not a verified unique customer. Source/fact reconciliation verified analytically. |
| Independent processing | DuckDB reads the raw CSV for QA/KPIs. Python independently reads the raw CSV for analysis/modeling and exports Power BI inputs. Python does not consume SQL outputs; SQL row position must not be used to align labels. |
| Predictor contract | duration, campaign, contact, day and month excluded from offline predictors; y and derived labels separate. Production feature-event timestamps remain unverified. |
| Ordered evaluation | First 70% of source rows train; final 13,564 records form the holdout, with a 25.43% positive rate. No complete calendar is reconstructed. |
| LR top 30% | 4,069 selected records; 45.66% precision; 53.87% capture; 1.80x lift against the same 25.43% holdout baseline. Existing CSV figures reconciled; causal impact unproven. |
| BA consistency | One Accountable role per RACI deliverable; 14 stories; 22 FR/NFR requirements linked to the canonical 17-case registry. TC-13 fairness, TC-14 observability, TC-15 security/privacy. |
| Power BI source changes | Current work includes PortfolioRoot, removal of 21 duplicate visual layers and friendlier labels. A native refresh and representative interactions were exercised; see the handoff for the exact scope. |
| Native Power BI acceptance | Native refresh, three-page inspection, prior-success cohort/reset and capacity 10%/20%/reset checked. Full multi-selection, every icon action and stakeholder acceptance remain open. |
| Diagrams | Five revised English diagrams with editable draw.io source and inspected SVG previews. Implemented evidence is separate from proposed CRM/pilot controls. |
| CRM and business approval | TC-01-15 Defined / Not Executed. Consent rechecks, atomic reservation, idempotent suppression, RBAC, SLA, monitoring and rollback remain proposed. Stakeholder/Compliance approval not recorded. |

## Reproducibility and acceptance boundary

Python checks the original source checksum and preserves input order. Replay needs the same source bytes/order, split, preprocessing, code, model/rules, dependency versions and deterministic tie handling. Analytical checks and source inspection are distinct from native UI execution. Portfolio TC-16/17 have analytical evidence; representative Desktop checks are recorded, while full interaction acceptance remains open. See [validation results](validation_results.md).

Before pilot execution, validate production identities, timestamped features and eligibility; agree outcome attribution and operational safeguards; pre-register randomization, balanced capacity, intention-to-treat metrics, sample size, uncertainty and stopping rules. Offline lift alone cannot close those gates. Costs, deposit values, financial returns and FP&A evidence are absent.

## Review links

[Power BI guide](../05_power_bi/README.md) · [PBIX](../05_power_bi/Bank_Marketing_Insights.pbix) · [PBIP](../05_power_bi/Bank_Marketing_Insights.pbip) · [SQL runbook](../02_data_analysis/sql/README.md) · [Model runbook](../03_model_and_value/README.md)

[Research / proposed controls source](../04_requirements/process_diagrams/bank_telemarketing_process.drawio) · [Analysis / model / pilot source](../04_requirements/process_diagrams/analysis_delivery.drawio) · [RTM](../04_requirements/RTM.md) · [Test registry](../04_requirements/RTM_test_cases_and_UAT.md) · [Application fit](application_fit.md)
