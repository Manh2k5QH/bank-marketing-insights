# Power BI implementation and measure guide

## Sources and grain

The implemented [TMDL model](../05_power_bi/Bank_Marketing_Insights.SemanticModel/definition/model.tmdl) uses Power Query parameter **PortfolioRoot** for the repository root. FactCampaign imports 02_data_analysis/artifacts/fact_campaign.csv; ModelBenchmark imports 03_model_and_value/artifacts/model_comparison.csv. Parse the exports with UTF-8, comma delimiter and en-US numeric conversion. The original UCI source is semicolon-delimited.

FactCampaign has one UCI record per row. row_id is a snapshot index, not a persistent customer key. ModelBenchmark has one model × top_k row and must not be joined to the fact.

## Relationships and sorting

| One side | Many side | Active | Filter |
|---|---|---|---|
| DimMonth[MonthCode] | FactCampaign[month] | Yes | Single |
| DimOutcome[Outcome] | FactCampaign[poutcome] | Yes | Single |
| DimAttempt[Band] | FactCampaign[campaign_bin] | Yes | Single |

DimMonth is a self-contained 12-row Power Query table sorted by MonthNo. DimAttempt has five ordered bands: 1, 2, 3, 4–5, 6+. DimOutcome derives distinct prior outcomes from FactCampaign. **poutcome is the previous campaign outcome; y is the current record’s subscription result.** ModelBenchmark remains disconnected.

No fabricated date table is included: day/month lack a year. Pooled month-of-year charts are descriptive associations, not dated trends or year-over-year comparisons.

## Implemented measures

The canonical copy of all **27 measures** is [sage_measures.dax](../05_power_bi/sage_measures.dax). Change model and exported DAX together.

| Group | Behavior |
|---|---|
| Historical counts | Records counts rows; Subscriptions sums conversion_flag |
| Rates | Subscription Rate divides subscriptions by records; Portfolio Rate intentionally removes report filters |
| Source quality | Unknown channel/education measures preserve the selected cohort |
| Recorded effort | Recorded Attempts sums campaign; Attempts per Subscription is descriptive, not audited call cost |
| Benchmark chart points | Precision, Capture, Lift and Selected return values for a single benchmark row |
| KPI selection | Card measures default to LR/30% when unfiltered; ambiguous multi-selections are blank |
| Display | FORMAT with en-US is used only for KPI display; charts retain numeric measures |

Outside selection equals 1 minus Captured outcomes: it describes the share of holdout positives outside the selected set, not all records. DIVIDE retains BLANK for empty denominators. Friendly calculated columns Outcome status and Model label change labels only.

## Report behavior

See [report instructions](../05_power_bi/README.md). Three pages use three large KPIs, a main analysis panel and a bottom chart. Native icon buttons have explicit page destinations. Desktop editing requires Ctrl+click; reading mode uses one click. Historical filters do not change model results. Never sum precision, capture, lift or selected counts across benchmark rows.

## Reconciliation targets

| Check | Expected |
|---|---|
| Records / subscriptions | 45,211 / 5,289; 11.69848% |
| Prior success | 1,511 records / 978 subscriptions |
| Unknown channel | 13,020; 28.80% |
| Unknown education | 1,857; 4.11% |
| LR at 30% | 4,069 selected; precision 45.66%; capture 53.87%; lift 1.80x |

Machine reconciliation is separate from stakeholder sign-off. The [UAT registry](../04_requirements/RTM_test_cases_and_UAT.md) keeps unexecuted operational tests clearly labelled.

## Future CRM extension — not implemented

Real customer/assignment IDs, approved consent/eligibility, timestamps, immutable experiment arms, complete outcomes and attempt-level cost records are prerequisites. Only then define assignment/attempt facts, full dates and an approved outcome window. Intention-to-treat must include assigned customers not called. Finance must validate actual costs and contribution values before adding ROI. This PBIX contains no such facts or financial return measures.
