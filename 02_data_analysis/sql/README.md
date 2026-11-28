# SQL Layer

## Purpose
SQL is used as the repeatable transformation and KPI layer between the raw CSV and Python/Power BI consumption. The SQL is intentionally written as views so that a recruiter can inspect the logic without opening a notebook.

## Run with DuckDB

From the repository root:

```bash
duckdb bank_marketing.duckdb
```

Then execute:

```sql
CREATE OR REPLACE TABLE bank_campaign AS
SELECT * FROM read_csv('data/bank-full.csv', delim=';', header=true, all_varchar=true);

.read 02_data_analysis/sql/01_bank_marketing_views.sql
.read 02_data_analysis/sql/02_business_questions.sql
.read 02_data_analysis/sql/03_model_input_contract.sql
SELECT * FROM qa_campaign_checks;
```

Load source strings first to preserve yes/no and allow domain checks. The staging view casts numeric fields.

## SQL outputs

- `stg_bank_campaign` — typed staging layer.
- `mart_campaign_analysis` — descriptive analysis layer; post-call `duration_seconds` is not exposed in this view.
- `mart_campaign_kpis` — overall KPIs.
- `mart_segment_kpis` — reusable segment KPI table.
- `qa_campaign_checks` — row count, target count, null age and observed source-domain checks.

## Traceability

| SQL output | Business/BA use |
|---|---|
| `mart_campaign_kpis` | KPI definition sheet and Executive Outcome page |
| `mart_segment_kpis` | EDA, segmentation and recommendation evidence |
| `mart_campaign_analysis` | Descriptive facts and segment derivation |
| `qa_campaign_checks` | Data-readiness gate and RTM evidence |

The research dataset does not contain customer IDs, consent, suppression, or complaint tables. Production eligibility logic therefore remains a requirement and QA template, not a claim that these controls were executed on the supplied CSV.

Run `03_model_input_contract.sql` to create the predictor-only view. Labels are kept separately in staging. The Python pipeline splits in original source order. SQL row order is unspecified.
