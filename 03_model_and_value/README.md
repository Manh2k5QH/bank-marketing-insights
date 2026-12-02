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

The offline model uses these profile and prior-campaign proxies; pre-call availability has not been established:

`age`, `job`, `marital`, `education`, `default`, `balance`, `housing`, `loan`, `pdays`, `previous`, and `poutcome`.

The offline contract excludes `duration`, `campaign`, `contact`, `day`, and `month`. Confirm timestamped availability of every candidate before CRM use.

## Evaluation

- Original source-order 70/30 split: first 31,647 records train, final 13,564 hold out. No dates are reconstructed.
- ROC-AUC and PR-AUC (average precision).
- Precision, capture, and lift at top 10%, 20%, 30%, and 50%.
- Accuracy is not a primary decision metric because the target is imbalanced.

The Logistic Regression model is the explainable baseline. Gradient Boosting is a challenger and must not be promoted without feature governance, calibration review, explainability review, and pilot validation.

## Reproducibility and supplementary stress check

Both Python runners share the predictor, split, ranking, and top-k contracts in `run_models.py`. The input must match the supplied CSV SHA-256 `d1513ec63b385506f7cfce9f2c5caa9fe99e7ba4e8c3fa264b3aaf0f849ed32d`. Changed bytes, including reordering or line-ending conversion, are rejected. Preserve the original file. SQL views do not preserve source order and must not be substituted as ordered model input.

Training preprocessing is fitted only on the training partition. Score ties retain ascending original holdout position. Top-k selects `holdout_count * integer_percent // 100` records; a zero-record selection reports zero precision/capture/lift. Primary evaluation requires both classes in train and holdout. Exported metadata records source checksum, split sizes, tie policy, Python and numerical package versions.

Run the fixed Logistic Regression stress check separately, without rewriting either primary comparison file:

```bash
python 03_model_and_value/run_models.py --input data/bank-full.csv --output 03_model_and_value/artifacts --stress-check-only
```

This exports `validation_by_window.csv`: expanding training ranges 0–40%, 0–55%, 0–70%, 0–85%, validated on the immediately following 15% of source records. Boundaries use integer floor; offsets are zero-based and end-exclusive. Each window refits preprocessing and the unchanged baseline. There are no new dates or customer IDs, hyperparameter search, or production claims. These correlated windows stress source-order sensitivity and target-rate drift; they are not independent replications or a replacement for the primary 70/30 benchmark.

Run regression checks from the repository root:

```bash
python scripts/verify_analysis.py
python scripts/verify_analysis.py --models --sql
```

The first command uses only the standard library and the real source CSV. The second additionally fits both primary models, checks stored metrics and both runner contracts, and executes the SQL against the same CSV. It requires the dependencies in `requirements.txt` and writes no primary artifacts.
