# Campaign Insights

Open [Bank_Marketing_Insights.pbix](Bank_Marketing_Insights.pbix) in Power BI Desktop. The report follows the supplied sage and charcoal reference, with original icons and three KPIs per page.

## Pages and controls

| Page | Purpose |
|---|---|
| Campaign overview | Historical subscriptions, prior outcomes and pooled month-of-year patterns |
| Prioritization | Offline ranking precision, lift and capture at fixed selection capacity |
| Data quality | Unknown channel/education and source composition |

The left rail uses native page-navigation action buttons. Use **Ctrl+click in Desktop edit mode** and one click in reading mode. Tooltips name the destinations. Dropdowns filter each page. Historical filters do not alter the disconnected model benchmark.

With both ranking slicers at **All**, cards default to **Logistic Regression / top 30%**. A single model or share overrides its default. Ambiguous multi-selection returns blank cards; curves can still compare selected series.

## Refresh on another computer

1. Keep the repository folder structure intact.
2. Open **Transform data → Edit parameters**.
3. Set **PortfolioRoot** to your repository folder, without a trailing slash.
4. Apply changes and refresh.

Power Query reads the exported fact and benchmark CSVs relative to this parameter. Dimensions require no external files. The saved PBIX contains imported data for viewing before changing the refresh path.

## Semantic model

Five import tables and three active single-direction 1:* relationships:

| Dimension | Fact key |
|---|---|
| DimMonth[MonthCode] | FactCampaign[month] |
| DimOutcome[Outcome] | FactCampaign[poutcome] |
| DimAttempt[Band] | FactCampaign[campaign_bin] |

ModelBenchmark is disconnected, one row per model × selection share. row_id is a snapshot index, not a customer ID. Month/day lack year; month charts pool the source and are not dated trends.

All 27 implemented measures are exported verbatim in [sage_measures.dax](sage_measures.dax). Numeric measures drive charts; English-formatted display measures drive cards. Friendly calculated columns label outcomes and models.

[Editable PBIP](Bank_Marketing_Insights.pbip) · [implementation guide](../06_summary/power_bi_implementation.md) · [design rules](report_design.md) · [handoff](../06_summary/dashboard_handoff.md).

## Evidence and limits

45,211 records; 5,289 subscriptions (11.70%). LR at top 30% selects 4,069 holdout records with precision 45.66%, capture 53.87% and lift 1.80x against that holdout’s 25.43% rate. These metrics establish offline ranking enrichment, not incremental conversions or savings. Consent, costs, customer IDs and randomized controls are absent.
