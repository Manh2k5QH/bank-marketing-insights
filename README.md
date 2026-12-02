# Bank Marketing Insights

A business analysis and analytics portfolio using the real [UCI Bank Marketing dataset](https://archive.ics.uci.edu/dataset/222/bank+marketing). The question: which historical records would a ranking model prioritize when calling capacity is limited, and what evidence would be needed before testing that approach operationally?

The delivered evidence covers SQL analysis, Python modeling, Power BI source artifacts and a traceable BA dossier. CRM integration and a live pilot remain proposed.

## Evidence at a glance

| Population / metric | Verified analytical result |
|---|---:|
| Whole source | 45,211 records; 5,289 positive outcomes (11.70%) |
| Logistic Regression ordered holdout | Final 13,564 source records; positive rate 25.43% |
| Top 30% of that holdout | 4,069 selected records |
| Precision / capture | 45.66% / 53.87% |
| Lift against the same holdout baseline | 1.80x |

A record is a source observation, not a verified unique customer. The 11.70% whole-source rate is the descriptive baseline; the 25.43% holdout rate is the ranking baseline. Offline lift does not establish incremental campaign impact.

Source attribution: [UCI Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing), distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original supplied CSV is retained unchanged; analysis outputs and presentation are derived work.

## Method and data flow

The source is `data/bank-full.csv`. SQL and Python are **independent CSV consumers**: DuckDB reads the raw CSV for staging, QA and KPI views; Python reads the same CSV directly for analysis, model fitting and exported report inputs. Python does not consume the SQL views. Power BI imports the Python-generated fact and model-comparison CSVs; the benchmark table remains separate from historical filters.

Training uses the first 70% of source rows; evaluation uses the final 30% in original order. This is an ordered holdout, not a reconstructed calendar split. Python verifies the source checksum. Reproduction depends on identical input bytes/order, split, preprocessing, code and package versions; score ties retain original holdout position.

The predictor contract excludes `duration`, `campaign`, `contact`, `day` and `month`. The target `y` and derived labels stay separate from predictors. Profile and prior-campaign fields are offline proxies; production use still requires timestamped feature provenance. `unknown` remains an observed category.

## Review the work

- [Executive decision brief](06_summary/executive_one_pager.md) and [application fit for SETA FP&A](06_summary/application_fit.md).
- [SQL and QA runbook](02_data_analysis/sql/README.md), [KPI definitions](02_data_analysis/data_analysis_and_kpi.md), [model method and pilot design](03_model_and_value/model_and_value.md) and [model runbook](03_model_and_value/README.md).
- [Power BI report (.pbix)](05_power_bi/Bank_Marketing_Insights.pbix), [editable project (.pbip)](05_power_bi/Bank_Marketing_Insights.pbip) and [report guide](05_power_bi/README.md).
- [Context and stakeholders](01_context_and_stakeholders/context_and_process.md), [BRD](04_requirements/BRD.md), [business rules](04_requirements/business_rules.md), [stories](04_requirements/user_stories.md), [RTM](04_requirements/RTM.md) and [17-case test registry](04_requirements/RTM_test_cases_and_UAT.md).
- [Editable BA diagrams and previews](04_requirements/process_diagrams/README.md): implemented research flow, semantic model, ordered validation, proposed pre-dial controls and pilot design.
- [Review status](06_summary/portfolio_review.md) and [risks and decisions](06_summary/risk_and_decisions.md).

## Report and workflow previews

![Campaign overview](images/dashboard-overview.png)

[Prioritization](images/dashboard-prioritization.png) · [Data quality](images/dashboard-data-quality.png) · [Power BI refresh and navigation](05_power_bi/README.md)

![Implemented research workflow](04_requirements/process_diagrams/research.svg)

The report uses a single **PortfolioRoot** source parameter, self-contained dimensions and native icon navigation. The source has been cleaned of 21 duplicate visual layers. Read the [handoff](06_summary/dashboard_handoff.md) for executed checks and remaining stakeholder UAT.

The fixed four-window stress check finds top-30% lift from **1.26x to 1.78x** and positive rates from **6.16% to 39.34%**. This variation limits any claim that the primary holdout will generalize. [Window results and interpretation](03_model_and_value/model_and_value.md).

## Decision and limits

Request approval for a **data-readiness review and pre-registered pilot design**. Confirm production identifiers, consent/suppression, feature timestamps, cross-campaign caps and outcome attribution; then register assignment, equal capacity, denominators, sample size, uncertainty, guardrails and stopping rules before any pilot execution. Production readiness is not established.

The source lacks verified customer IDs, live eligibility, event-level call logs, randomized control, costs and deposit value. It cannot support unique-customer counts, reconstructed full dates, causal uplift or financial returns. CRM tests remain Defined / Not Executed; portfolio analytical reconciliation does not constitute Desktop or business sign-off. No synthetic data, financial assumptions or finance workbook is included.

## Reproduce the Python outputs

From the repository root, with Python and the dependencies in `requirements.txt`:

```shell
python -m pip install -r requirements.txt
python scripts/build_portfolio.py --input data/bank-full.csv --output 02_data_analysis/artifacts
python 03_model_and_value/run_models.py --input data/bank-full.csv --output 03_model_and_value/artifacts
```

Run DuckDB separately using the [SQL runbook](02_data_analysis/sql/README.md). Preserve the original source order and record runtime/package versions with each run. Run `python scripts/verify_analysis.py --models --sql` for source, numerical and SQL regression checks. Native Power BI interaction checks are recorded separately.
