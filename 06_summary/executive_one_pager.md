# Executive Decision Brief

**Decision requested:** approve a data-readiness review and pre-registered pilot design for term-deposit call prioritization. Pilot execution needs a separate approval after data, safeguards and measurement gates are met. This dossier does not establish production readiness.

## Evidence

The real UCI `bank-full.csv` contains **45,211 records and 5,289 positive outcomes (11.70%)**. Records cannot be equated with unique customers.

Logistic Regression trains on the first 70% of source rows and evaluates on the final **13,564 records**, whose positive rate is **25.43%**. Selecting the top 30% yields **4,069 records**, **45.66% precision**, **53.87% capture** and **1.80x lift against that same holdout baseline**. These are historical ranking results, not incremental pilot impact. The source order does not provide a complete calendar.

SQL and Python independently read the original CSV. SQL provides QA and KPI views; Python directly produces analysis/model outputs for Power BI. There is no SQL-to-Python production pipeline.

The fixed four-window stress check gives top-30% lift of 1.26x–1.78x, with cohort positive rates of 6.16%–39.34%. This instability is a reason to request data readiness and validation, rather than operational deployment.

## Options and decision owner

| Option | What it establishes | Current disposition |
|---|---|---|
| Continue descriptive reporting | Historical segment evidence | Supported by this portfolio |
| Validate operational inputs and register a pilot design | Feasibility, controls and measurement before execution | Recommended next decision |
| Deploy ranking or claim campaign savings | Operational or financial impact | Not supported by the supplied data |

Proposed decision owner: Sales Director, with Data, IT and Compliance gate owners. No actual stakeholder approval is recorded.

## Conditions before pilot execution

- Confirm production identity, timestamped feature availability, current consent/suppression and cross-campaign caps. Exclude the five terminal-contact predictors and keep target labels separate.
- Pre-register treatment/control assignment, equal calling capacity, outcome window, intention-to-treat denominator, sample size, uncertainty, guardrails and stopping rules.
- Validate atomic reservation, immediate pre-dial eligibility rechecks, idempotent opt-out suppression, audit/replay and rollback with named owners.

## Delivery status

Analytical totals and benchmark figures reconcile. CRM controls remain **Defined / Not Executed**. Power BI source work covers `PortfolioRoot`, removal of 21 duplicate visual layers and friendlier labels; native refresh and selected filtering/reset checks were exercised in Desktop. Five revised diagrams distinguish implemented evidence from proposals. Full interaction UAT and stakeholder/Compliance sign-off remain open.

Costs, deposit value, live eligibility and randomized outcomes are absent. No financial assumptions or financial returns are presented.

[Evidence and review status](portfolio_review.md) · [BRD](../04_requirements/BRD.md) · [Test registry](../04_requirements/RTM_test_cases_and_UAT.md) · [Risks](risk_and_decisions.md) · [Application fit](application_fit.md)
