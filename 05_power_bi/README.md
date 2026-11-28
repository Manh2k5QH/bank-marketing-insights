# Campaign Insights

Open **Bank_Marketing_Insights.pbix** in Power BI Desktop. This is the sage and charcoal revision based on the supplied dashboard reference.

## Pages
- **Campaign overview** shows source records, subscriptions, conversion, prior campaign outcomes, outcome mix and pooled month-of-year patterns.
- **Prioritization** shows selected records, precision, lift and capture on the chronological holdout. KPI defaults use Logistic Regression at top 30%.
- **Data quality** shows unknown contact channel and education rates, source composition and month-of-year patterns.

## Navigation and filtering
The left rail contains original home, ranking and data-quality icons. They are native Power BI page-navigation action buttons. Power BI Desktop edit mode requires **Ctrl+click**. Published reading mode uses a normal click. Use the top dropdowns to filter each page. A month represents month-of-year across the source.

## Model
The import model has five tables and three active, one-way, one-to-many relationships from DimMonth, DimOutcome and DimAttempt to FactCampaign. ModelBenchmark is disconnected. The model includes 27 measures, including English-formatted KPI display measures. See sage_measures.dax.

## Editable source
Bank_Marketing_Insights.pbip and its Report/SemanticModel folders contain the editable project. The report definition includes the original icon resources. Refresh on another machine requires updating File.Contents paths in Power Query.

## Evidence and limits
Reference totals are 45,211 source records and 5,289 subscriptions (11.70%). Logistic Regression at top 30% selects 4,069 holdout records with 45.66% precision and 1.80x lift. The source does not include consent, costs, customer IDs or a randomized control. Offline ranking metrics do not establish incremental business impact.
