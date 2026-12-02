# Validation record

Executed locally on **2 December 2026**. This record separates reproducible analytical checks, structural inspection and representative native UI observations.

## Analytical regression — passed

Command: python scripts/verify_analysis.py --models --sql

- Original source SHA-256: d1513ec63b385506f7cfce9f2c5caa9fe99e7ba4e8c3fa264b3aaf0f849ed32d.
- 45,211 records; 5,289 positive outcomes; source order and 31,647 / 13,564 split checked.
- Eleven predictors exclude all five terminal-contact fields and target labels.
- Stable tied-score order and integer-floor top-k boundaries checked.
- Logistic Regression and Gradient Boosting refits match stored primary metrics with absolute tolerance 1e-12.
- Both Python runners agree with the stored baseline.
- Four fixed expanding-window boundaries, observed cohort rates, selection counts and rerun metrics checked.
- DuckDB QA, KPI totals, feature names/order and business queries executed successfully.

Local refit environment: Python 3.13.15, numpy 2.5.5, scikit-learn 1.9.1, scipy 1.18.1, DuckDB 2.0.1. The supplementary CSV retains its original runtime provenance (Python 3.14.7 / numpy 2.5.4); regression compares numerical results and boundaries rather than requiring identical provenance strings. Primary artifacts were not overwritten to obtain a passing result.

## Portfolio structure — passed

Command: python scripts/verify_portfolio.py

- Local Markdown links resolve; JSON and SVG/draw.io XML parse.
- All 22 FR/NFR requirements are represented in the RTM and its referenced test IDs exist in the 17-case registry.
- Three report pages, nine valid native navigation destinations, unique visual layers and bundled custom resources checked.
- Three model relationship definitions present.

These checks establish structural consistency, not the business adequacy or execution of every acceptance scenario. The CRM wireframe uses an explicit unavailable-data state rather than fabricated customers, scores or capacity. The unused cost-scenario scaffold was removed. Five diagrams were visually inspected, including the pre-dial decision branches and disconnected benchmark model.

## Native Power BI — representative checks

The [handoff](dashboard_handoff.md) records refresh, all-source totals, prior-success filtering/reset, capacity 10%/20%/reset, quality KPIs and three-page export. The saved PBIX was produced by Desktop; the PDF and README images come from native export.

Full multi-selection, every icon action in edit/reading modes, accessibility task testing and stakeholder sign-off are not recorded. No live CRM, consent integration, operational SLA, security assessment, randomized pilot or financial outcome was executed. TC-01–15 remain Defined / Not Executed; TC-16/17 remain partial.
