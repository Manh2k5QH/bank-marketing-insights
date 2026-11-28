# Bank Telemarketing Optimization

## 1. Business question

**With limited calling capacity, which records should the telesales team prioritize to improve term-deposit subscriptions?**

This BA/DA case study helps a Sales Director decide whether to pilot a prioritized call queue, and gives Compliance requirements for contact eligibility and stopping criteria.

**Tools:** SQL (DuckDB) · Python · Power BI

[Download Power BI report](https://github.com/Manh2k5QH/bank-marketing-insights/raw/refs/heads/main/05_power_bi/Bank_Marketing_Insights.pbix) · [Executive one-pager](06_summary/executive_one_pager.md) · [SQL](02_data_analysis/sql/)

## 2. Data sources

The [UCI Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing) dataset, file [`bank-full.csv`](data/bank-full.csv), contains **45,211 records, 16 input variables and the target `y`**. One row is one source record, not necessarily one unique customer.

UCI publishes the dataset under **CC BY 4.0** and describes the file as ordered by date. It records the month and day of the last contact but no year, so exact dates cannot be determined from the extract.

## 3. Preparation and analytical choices

- **Keep `unknown` as a recorded category.** It is not silently imputed.
- **Report rates with their sample sizes.** Descriptive analysis uses all 45,211 records.
- **Evaluate in source order.** Logistic Regression and Gradient Boosting train on the first 70% of rows and are tested on the last 30%.
- **Exclude last-contact fields from the models.** `duration`, `campaign`, `contact`, `day` and `month` are not predictors. The remaining fields still need a point-in-time snapshot contract before CRM use.

[KPI definitions](02_data_analysis/data_analysis_and_kpi.md) · [Model and pilot design](03_model_and_value/model_and_value.md) · [SQL](02_data_analysis/sql/)

## 4. Key findings

1. **Overall subscription rate is 11.70%** (5,289 of 45,211 records). This is the baseline for the descriptive charts.
2. **Prior campaign success is a strong signal.** Records with a previous `success` outcome subscribed at **64.73%** (978/1,511), versus **9.16%** (3,386/36,959) for `unknown`.
3. **More recorded contacts coincide with lower rates.** One contact: **14.60%** of 17,544 records; six or more: **5.81%** of 4,355. The gap may reflect which records were selected for repeat calls.
4. **Ranking concentrates subscribers.** On the holdout, Logistic Regression's top 30% (**4,069 of 13,564** records) reached **45.66% precision**, **53.87% capture** and **1.80× lift** over the **25.43%** holdout rate.

## Dashboard

![Campaign overview](images/dashboard-overview.png)

*Source records, subscriptions, conversion rate, previous campaign outcomes and the month-of-year pattern (pooled across years).*

<details>
<summary>View the other two report pages</summary>

### Prioritization

![Prioritization](images/dashboard-prioritization.png)

*Offline ranking benchmark on 13,564 holdout records. Cards default to Logistic Regression at the top 30%.*

### Data quality

![Data quality](images/dashboard-data-quality.png)

*Unknown contact channel and education, source composition and their month-of-year pattern.*

</details>

Python charts: [conversion by segment](02_data_analysis/artifacts/conversion_by_segment.png) · [campaign outcomes](02_data_analysis/artifacts/campaign_outcomes.png) · [lift and capture](02_data_analysis/artifacts/topk_lift_capture.png)

## 5. Recommendation

**Run a randomized pilot comparing the ranked queue with business-as-usual**, with equal calling capacity in both arms and the capacity band chosen from actual staffing.

Compliance should approve consent, suppression, contact caps and stopping criteria before launch. Decide on expansion from the difference in subscription rate between assigned groups, together with the guardrail results.

### Process: current and proposed

![AS-IS process](images/diagram-as-is.png)

*Assumed current process, to be validated with Telesales.*

![TO-BE process](images/diagram-to-be.png)

*Proposed process with eligibility gate, retry path and rollback.*

## 6. Known limitations

- **Missing operational data:** no customer ID, call event history, eligibility status, control group, costs or deposit value.
- **No ROI or causal claim:** offline metrics measure ranking on a historical holdout, not business impact.
- **No time series:** unique customers, connection rate and a full timeline cannot be derived.
- **Simulated stakeholders:** roles, process, requirements and approvals are portfolio assumptions. Business and CRM UAT have not been run.
- **Power BI refresh is not portable yet:** queries use absolute local paths, and the three dimension CSVs they read (`DimMonth`, `DimOutcome`, `DimAttempt`) are not in this repository.

## Project deliverables

- [Context and stakeholders](01_context_and_stakeholders/context_and_process.md), [executive one-pager](06_summary/executive_one_pager.md) and [risks and decisions](06_summary/risk_and_decisions.md).
- [Business requirements](04_requirements/BRD.md), [user stories](04_requirements/user_stories.md), [business rules](04_requirements/business_rules.md) and [backlog](04_requirements/backlog/jira_trello_backlog.csv).
- [Traceability matrix](04_requirements/RTM.md) and [test cases / UAT](04_requirements/RTM_test_cases_and_UAT.md).
- [AS-IS / TO-BE diagrams](04_requirements/process_diagrams/bank_telemarketing_process.drawio), [delivery and pilot diagrams](04_requirements/process_diagrams/analysis_delivery.drawio) and [CRM queue wireframe](04_requirements/wireframes/crm_priority_queue.svg).
- [SQL](02_data_analysis/sql/), [analysis outputs](02_data_analysis/artifacts/), [model outputs](03_model_and_value/artifacts/) and the [Power BI project](05_power_bi/).

## Validation

Reference totals are **45,211 records, 5,289 subscriptions and 11.70%**. [SQL quality checks](02_data_analysis/sql/01_bank_marketing_views.sql) cover row count, subscription count, null age and source value domains. [Test cases](04_requirements/RTM_test_cases_and_UAT.md) define the report acceptance checks.

## How to view and run

Download the [.pbix file](https://github.com/Manh2k5QH/bank-marketing-insights/raw/refs/heads/main/05_power_bi/Bank_Marketing_Insights.pbix) and open it in **Power BI Desktop**. Imported data is embedded, so no refresh is needed to view it. In Desktop, use **Ctrl+click** on the page navigation icons.

<details>
<summary>Reproduce the analysis and SQL checks</summary>

Run from the repository root with **Python 3.12 or later**:

```shell
python -m pip install -r requirements.txt
python scripts/build_portfolio.py --input data/bank-full.csv --output 02_data_analysis/artifacts
python 03_model_and_value/run_models.py --input data/bank-full.csv --output 03_model_and_value/artifacts
```

For SQL, start DuckDB with `duckdb bank_marketing.duckdb`, then run:

```sql
CREATE OR REPLACE TABLE bank_campaign AS
SELECT * FROM read_csv('data/bank-full.csv', delim=';', header=true, all_varchar=true);

.read 02_data_analysis/sql/01_bank_marketing_views.sql
.read 02_data_analysis/sql/02_business_questions.sql
.read 02_data_analysis/sql/03_model_input_contract.sql
SELECT * FROM qa_campaign_checks;
```

</details>
