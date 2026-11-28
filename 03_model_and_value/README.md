# Model Baseline Runbook

Run from the repository root:

```bash
python 03_model_and_value/run_models.py \
  --input data/bank-full.csv \
  --output 03_model_and_value/artifacts
```

Outputs:

- `model_comparison.json` — model definitions, feature contract, and metrics.
- `model_comparison.csv` — model/top-k metrics for comparison in Power BI or Excel.

## Feature contract

The model uses only fields available before a call:

`age`, `job`, `marital`, `education`, `default`, `balance`, `housing`, `loan`, `contact`, `day`, `month`, `campaign`, `pdays`, `previous`, and `poutcome`.

The offline contract excludes `duration`, `campaign`, `contact`, `day`, and `month`. Confirm timestamped availability of every candidate before CRM use.

## Evaluation

- Chronological 70/30 split.
- ROC-AUC and PR-AUC.
- Precision, capture, and lift at top 10%, 20%, 30%, and 50%.
- Accuracy is not a primary decision metric because the target is imbalanced.

The Logistic Regression model is the explainable baseline. Gradient Boosting is a challenger and must not be promoted without feature governance, calibration review, explainability review, and pilot validation.
