# Bank Marketing Insights

## 1. Business Question

**How can a bank prioritize term-deposit marketing contacts when calling capacity is limited, without compromising customer eligibility or campaign effectiveness?**

This BA/DA portfolio helps campaign managers, analytics teams and CRM stakeholders identify promising historical segments, evaluate contact-ranking models and design a controlled operational pilot using Portuguese bank telemarketing data. The supplied file contains contact day and month but no year field, so exact calendar dates cannot be reconstructed.

**Tools:** SQL (DuckDB) · Python (scikit-learn) · Power BI

[Power BI report](05_power_bi/Bank_Marketing_Insights.pbix) · [PDF dashboard](05_power_bi/Bank_Marketing_Insights.pdf) · [Executive brief](06_summary/executive_one_pager.md)

## 2. Data Sources

The [UCI Bank Marketing dataset](https://archive.ics.uci.edu/dataset/222/bank+marketing) is a public dataset of direct marketing campaigns conducted by a Portuguese banking institution, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

| Source | Records | Fields | Observation unit |
|---|---:|---:|---|
| [bank-full.csv](data/bank-full.csv) | 45,211 | 17 | Historical marketing record |

The original CSV is retained unchanged. Fields describe client profiles, contact context, previous campaign history and term-deposit subscription outcome. Each record is a source observation, not a verified unique customer.

| Historical records | Positive outcomes | Overall subscription rate |
|---:|---:|---:|
| 45,211 | 5,289 | 11.70% |

## 3. Data Preparation & Analysis

- **Data quality and segmentation:** DuckDB and Python independently read the original CSV to check data quality, calculate KPIs and analyze campaign outcomes by customer profile, previous outcome and contact frequency. The observed `unknown` category is preserved rather than treated as a known value.
- **Prevent contact-information leakage:** exclude `duration`, `campaign`, `contact`, `day` and `month` from predictors because their last-contact values may not be available before dialing. Keep the outcome and derived labels separate from the 11 predictors.
- **Evaluate on ordered, unseen records:** train on the first 31,647 rows and evaluate on the final 13,564 rows in the original file order. Compare Logistic Regression with Gradient Boosting and check stability across four expanding training windows. This is a source-order split, not a verified chronological split.
- **Measure value under capacity constraints:** use precision (positive share among selected records), capture (share of all holdout positives selected) and lift (precision divided by the same holdout's positive rate), rather than accuracy alone.
- **Build decision support:** import Python-generated fact and benchmark CSVs into Power BI, keeping fixed model benchmarks separate from interactive historical filters.

[SQL analysis](02_data_analysis/sql/) · [KPI definitions](02_data_analysis/data_analysis_and_kpi.md) · [Model methodology](03_model_and_value/model_and_value.md)

## 4. Key Findings

**1. Previous campaign success identifies a promising segment.** Records with a successful previous campaign had a **64.73%** subscription rate (1,511 records), versus **9.16%** for records with an unknown previous outcome (36,959 records). This suggests prior campaign history is useful for prioritization, subject to verified pre-call availability.

**2. Higher observed contact frequency is associated with lower conversion.** Records with one contact had a **14.60%** subscription rate, compared with **5.81%** for six or more contacts. This supports investigating contact-frequency policies, but does not prove that additional calls cause lower conversion.

**3. Ranking concentrates positive outcomes within limited capacity.** Logistic Regression selected 4,069 records (top 30% of the ordered holdout), achieving **45.66% precision**, capturing **53.87%** of observed positives and producing **1.80× lift** against the same holdout's 25.43% baseline. Gradient Boosting achieved 40.01% precision at the same capacity.

| Logistic Regression capacity | Selected records | Precision | Capture | Lift |
|---|---:|---:|---:|---:|
| Top 10% | 1,356 | 64.75% | 25.46% | 2.55× |
| Top 20% | 2,712 | 53.02% | 41.69% | 2.09× |
| Top 30% | 4,069 | 45.66% | 53.87% | 1.80× |

The four-window sensitivity check produced top-30% lift ranging from **1.26× to 1.78×**, with cohort positive rates ranging from 6.16% to 39.34%. Offline ranking performance is therefore not a guaranteed production result.

[Descriptive evidence](02_data_analysis/artifacts/metrics.json) · [Model comparison](03_model_and_value/artifacts/model_comparison.csv) · [Window validation](03_model_and_value/artifacts/validation_by_window.csv)

## Dashboard

![Campaign overview](images/dashboard-overview.png)

*Campaign overview: source records, subscriptions, conversion by previous campaign outcome, outcome mix and pooled month-of-year patterns.*

<details>
<summary>View the other two report pages</summary>

### Contact prioritization

![Contact prioritization](images/dashboard-prioritization.png)

*Prioritization: selected records, precision and lift for the selected benchmark, with lift and positive-outcome capture by selection capacity.*

### Data quality

![Data quality](images/dashboard-data-quality.png)

*Data quality: unknown contact-channel and education shares, record counts by education, contact-channel mix and pooled month-of-year quality patterns.*

</details>

[Download PBIX](05_power_bi/Bank_Marketing_Insights.pbix) · [PDF export](05_power_bi/Bank_Marketing_Insights.pdf) · [Report guide](05_power_bi/README.md)

## 5. Recommendations

| Action | Target | Condition |
|---|---|---|
| Assess prior-success records for prioritization | Campaign management | Verify feature timestamps, eligibility and consent before contact. |
| Review contact-frequency policies | CRM and operations | Obtain event-level call history, cross-campaign exposure and opt-out records before changing limits. |
| Evaluate Logistic Regression in a controlled pilot | Analytics and campaign teams | Confirm data readiness, randomly assign eligible customers to treatment and business-as-usual control, and balance calling capacity. |

Choose operational capacity using actual staffing and a pre-registered experiment design; top 30% is an offline benchmark, not an optimized deployment threshold. Track intention-to-treat conversion, calls per conversion, complaints, opt-outs and fairness guardrails. Do not launch until eligibility, sample size, attribution and stopping rules are approved.

[Proposed pilot design](03_model_and_value/model_and_value.md) · [Business rules](04_requirements/business_rules.md)

## 6. Known Limitations

- **Historical observations, not unique customers:** no verified customer identifier or full event timestamps are available. Repeat contacts and exact calendar cohorts cannot be reconstructed reliably.
- **Selection and cohort differences:** the full-source positive rate is 11.70%, versus 25.43% in the primary holdout. Results vary across source-order windows and require operational revalidation.
- **Association, not causation:** historical conversion patterns and offline lift cannot establish incremental campaign impact.
- **Incomplete operational and financial data:** consent, live eligibility, costs, deposit amounts and randomized outcomes are unavailable. ROI, profit and financial returns cannot be estimated from the source alone.
- **Deployment is proposed:** no live CRM integration or randomized pilot has been executed. Stakeholder approval and full operational UAT remain outstanding.

## Project Deliverables

| Area | Deliverables |
|---|---|
| Business analysis | [Context and stakeholders](01_context_and_stakeholders/context_and_process.md) · [BRD](04_requirements/BRD.md) · [User stories](04_requirements/user_stories.md) · [RTM](04_requirements/RTM.md) |
| Data analytics | [SQL and QA](02_data_analysis/sql/README.md) · [KPI analysis](02_data_analysis/data_analysis_and_kpi.md) |
| Predictive analytics | [Model comparison and pilot design](03_model_and_value/model_and_value.md) · [Python runbook](03_model_and_value/README.md) |
| Visualization | [Power BI report](05_power_bi/Bank_Marketing_Insights.pbix) · [Editable PBIP](05_power_bi/Bank_Marketing_Insights.pbip) |
| Process and acceptance | [Process diagrams](04_requirements/process_diagrams/README.md) · [17-case test registry](04_requirements/RTM_test_cases_and_UAT.md) |
| Decision support | [Executive brief](06_summary/executive_one_pager.md) · [Risks and decisions](06_summary/risk_and_decisions.md) |

## Diagrams

All editable diagrams and SVG previews are stored in [04_requirements/process_diagrams](04_requirements/process_diagrams/README.md). Open a `.drawio` file in diagrams.net and select the named page.

| Diagram page | Editable source | SVG preview |
|---|---|---|
| Implemented research workflow | [Process diagrams](04_requirements/process_diagrams/bank_telemarketing_process.drawio) | [research.svg](04_requirements/process_diagrams/research.svg) |
| Proposed pre-dial controls | [Process diagrams](04_requirements/process_diagrams/bank_telemarketing_process.drawio) | [contact.svg](04_requirements/process_diagrams/contact.svg) |
| Implemented semantic model | [Analysis diagrams](04_requirements/process_diagrams/analysis_delivery.drawio) | [semantic.svg](04_requirements/process_diagrams/semantic.svg) |
| Ordered validation design | [Analysis diagrams](04_requirements/process_diagrams/analysis_delivery.drawio) | [validation.svg](04_requirements/process_diagrams/validation.svg) |
| Proposed controlled pilot | [Analysis diagrams](04_requirements/process_diagrams/analysis_delivery.drawio) | [pilot.svg](04_requirements/process_diagrams/pilot.svg) |

<details>
<summary>View the research workflow</summary>

![Implemented research workflow](04_requirements/process_diagrams/research.svg)

</details>

## Validation

The repository's [2 December 2026 validation record](06_summary/validation_results.md) reports successful SQL and Python regression checks, model refits matching stored results, and traceability checks covering 22 functional/nonfunctional requirements and a 17-case test registry. Representative native Power BI refresh, filter and export checks are recorded in the [dashboard handoff](06_summary/dashboard_handoff.md). Full stakeholder UAT and live CRM tests were not completed.

## How to View and Run

Open the [PBIX report](05_power_bi/Bank_Marketing_Insights.pbix) in Power BI Desktop or view the [PDF export](05_power_bi/Bank_Marketing_Insights.pdf). For refresh, set the `PortfolioRoot` parameter to the local repository folder as described in the [report guide](05_power_bi/README.md).

<details>
<summary>Reproduce the analytical results</summary>

From the repository root:

```shell
python -m pip install -r requirements.txt
python scripts/build_portfolio.py --input data/bank-full.csv --output 02_data_analysis/artifacts
python 03_model_and_value/run_models.py --input data/bank-full.csv --output 03_model_and_value/artifacts
python scripts/verify_analysis.py --models --sql
python scripts/verify_portfolio.py
```

Run DuckDB separately using the [SQL runbook](02_data_analysis/sql/README.md). Preserve the original input bytes and row order, and record runtime and dependency versions.

</details>
