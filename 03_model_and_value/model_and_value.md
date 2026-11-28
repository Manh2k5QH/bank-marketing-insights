# Model & Business Value Case

## Modeling policy
**Use case:** rank eligible customers before a call. **Target:** `y`. **Excluded from predictors:** `duration`, `campaign`, `contact`, `day`, `month` describe the last observed contact or its context. Eligible production features still need timestamped provenance and Compliance review.

Recommended baseline: Logistic Regression with one-hot encoding for categorical fields and scaling for numeric fields. Use a chronological 70/30 holdout or rolling time validation. Compare with a tree-based challenger only after the baseline and feature eligibility are approved.

## Offline result from the supplied data
A baseline trained on the first 70% and evaluated on the final 30%, using profile and prior-campaign proxies, produced:

| Metric | Result |
|---|---:|
| ROC-AUC | 0.721 |
| PR-AUC | 0.492 |
| Top 10% precision / lift | 64.75% / 2.55x |
| Top 20% precision / lift | 53.02% / 2.09x |
| Top 30% precision / lift | 45.66% / 1.80x |
| Top 30% capture | 53.87% |

The holdout's observed positive rate is 25.43%, different from the full dataset's 11.70%; this is why the result must be described as an internal benchmark, not a guaranteed production uplift.

## Pilot value framework
Let:
- `N` = eligible customers;
- `p` = baseline conversion rate;
- `k` = share sent to the priority queue;
- `r` = measured conversion rate in the priority queue;
- `C` = approved cost per attempt;
- `V` = approved value per conversion.

Then:
- expected conversions in the priority queue = `N × k × r`;
- for offline comparison, expected subscriptions under random ranking = `N × k × p`, using the same cohort and slot count. Each slot is a selected record. Actual call savings require arm-level attempt logs;
- incremental value = incremental conversions × `V` − incremental calls × `C`.

Do not publish a currency result until `C`, `V`, staffing capacity, and control-group outcomes are approved.

## Pilot design
- Randomly assign eligible customers to **priority treatment** and **business-as-usual control** within approved campaign and time strata. Persist assignment and attribution window, balance attempt budgets, prevent cross-arm queue contamination, and report a 95% interval for the ITT rate difference.
- Start with a 30% priority queue only if the team can execute it consistently; otherwise test 10%/20% capacity bands.
- Primary metric: intention-to-treat conversion rate per randomized eligible customer, counting assigned customers with zero calls.
- Secondary metrics: calls per conversion, contact rate, opt-out, complaint, approved fairness slices, and agent override rate.
- Define minimum sample size and stopping rules with Analytics before launch; do not infer causality from offline lift.
- Roll back if data eligibility, complaint, opt-out, or fairness guardrails breach approved thresholds.

## Explainability requirement
Show 2–3 reason codes based on permitted features, such as a verified prior positive outcome or an approved prior-contact recency band. Reason codes support agent trust and review; they must not expose sensitive or prohibited attributes.

`artifacts/cost_benefit_scenarios.csv` compares ranked with random selection on the same holdout and number of slots. Its currency inputs stay blank until Finance approves them.
