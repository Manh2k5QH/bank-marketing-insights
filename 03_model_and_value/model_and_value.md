# Model & Business Value Case

## Modeling policy
**Use case:** rank eligible customers before a call. **Target:** `y`. **Excluded from predictors:** `duration`, `campaign`, `contact`, `day`, `month` describe the last observed contact or its context. Eligible production features still need timestamped provenance and Compliance review.

Recommended baseline: Logistic Regression with one-hot encoding for categorical fields and scaling for numeric fields. Keep the original source-order 70/30 benchmark and use fixed expanding source-order windows to stress stability; exact dates cannot be reconstructed from these fields. Compare with a tree-based challenger only after the baseline and feature eligibility are approved.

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

## Source-order sensitivity
The benchmark uses the supplied file order, not a reconstructed calendar. The input checksum guards this dependency. Score ties retain original holdout position and every top-k count uses integer floor. The separate four-window Logistic Regression check expands training from 40% to 85% and validates on each following 15%, refitting preprocessing within training only. It performs no tuning and does not replace the primary metrics. See the runbook for `validation_by_window.csv` generation. These windows share training observations and are not independent estimates or evidence of production uplift.

## Supplementary window results

At top 30%, the fixed baseline produces the following observed results. Training expands and each validation window is the next 15% of the original file.

| Training range | Validation range | Positive rate | Precision | Capture | Lift | ROC-AUC |
|---|---|---:|---:|---:|---:|---:|
| 0–40% | 40–55% | 6.16% | 7.77% | 37.80% | 1.26x | 0.549 |
| 0–55% | 55–70% | 9.00% | 12.29% | 40.98% | 1.37x | 0.591 |
| 0–70% | 70–85% | 11.52% | 20.55% | 53.52% | 1.78x | 0.681 |
| 0–85% | 85–100% | 39.34% | 58.80% | 44.83% | 1.49x | 0.665 |

The variation is material: the first window discriminates only weakly, and the positive rate shifts sharply across the file. A single 1.80x primary result does not establish stable deployment performance. The data cannot distinguish calendar drift from changes in cohort selection. Revalidate on timestamped operational cohorts before considering a pilot. [Full observed results](artifacts/validation_by_window.csv).

## Pilot design
- Randomly assign eligible customers to **priority treatment** and **business-as-usual control** within approved campaign and time strata. Persist assignment and attribution window, balance attempt budgets, prevent cross-arm queue contamination, and report a 95% interval for the ITT rate difference.
- Choose the selection capacity from real staffing and the registered experiment design. The 30% offline reporting example is not an operational recommendation or a tuned optimum.
- Primary metric: intention-to-treat conversion rate per randomized eligible customer, counting assigned customers with zero calls.
- Secondary metrics: calls per conversion, contact rate, opt-out, complaint, approved fairness slices, and agent override rate.
- Define minimum sample size and stopping rules with Analytics before launch; do not infer causality from offline lift.
- Roll back if data eligibility, complaint, opt-out, or fairness guardrails breach approved thresholds.

## Explainability requirement
Show 2–3 reason codes based on permitted features, such as a verified prior positive outcome or an approved prior-contact recency band. Reason codes support agent trust and review; they must not expose sensitive or prohibited attributes.
