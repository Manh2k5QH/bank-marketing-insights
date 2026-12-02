# Power BI handoff

[Native PBIX](../05_power_bi/Bank_Marketing_Insights.pbix) · [PDF preview](../05_power_bi/Bank_Marketing_Insights.pdf) · [Editable PBIP](../05_power_bi/Bank_Marketing_Insights.pbip) · [Implemented DAX](../05_power_bi/sage_measures.dax) · [Model and relationship guide](power_bi_implementation.md).

The PBIX was saved through Power BI Desktop after a successful refresh. The editable semantic model uses native TMDL: five tables, three active single-direction relationships and 27 measures. ModelBenchmark is disconnected. Change the **PortfolioRoot** parameter when refreshing on another machine.

## Executed representative checks — 2 December 2026

| Check | Observed result |
|---|---|
| Overview, all source | 45,211 records; 5,289 subscriptions; 11.70% |
| Prior outcome = success | 1,511 records; 978 subscriptions; 64.73%; clear restores totals |
| Month ordering | Jan through Dec; the baseline remains fixed in the selected cohort view |
| Ranking, unfiltered default | LR / 30%: 4,069 selected; 45.66%; 1.80x |
| Capacity 10%, then 20% | 1,356 / 64.75% / 2.55x; 2,712 / 53.02% / 2.09x |
| Clear capacity selection | Default LR / 30% cards restored |
| Quality page | 45,211 records; unknown channel 28.80%; unknown education 4.11% |
| Visual review | Three English pages; theme imported natively; duplicate layers and footer placeholders removed; note overflow corrected |
| Export | Three-page PDF produced by Desktop; README images rendered from that PDF |

The nine native navigation actions have valid destinations and original icon resources. Desktop editing requires **Ctrl+click**; reading mode uses a normal click. Their configuration was checked; a complete action-by-action Ctrl+click/reading-mode execution is not recorded. Explicit multi-model/multi-capacity cases also remain for full UAT.

These checks are representative portfolio verification, not stakeholder acceptance. TC-16/17 remain partially executed; CRM TC-01–15 remain Defined / Not Executed. No publication to Power BI Service or live CRM implementation is claimed. See [validation record](validation_results.md) and [test registry](../04_requirements/RTM_test_cases_and_UAT.md).
