import argparse
import csv
import json
from pathlib import Path
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import average_precision_score, roc_auc_score


def read_csv(path):
    with open(path, newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f, delimiter=';'))


FEATURE_COLUMNS = ['age', 'job', 'marital', 'education', 'default', 'balance', 'housing', 'loan', 'pdays', 'previous', 'poutcome']


def prepare(rows):
    # Use historical/profile proxies. Production availability requires a timestamped snapshot.
    features = FEATURE_COLUMNS
    categorical = ['job', 'marital', 'education', 'default', 'housing', 'loan', 'poutcome']
    numeric = [c for c in features if c not in categorical]
    X = [[r[c] for c in features] for r in rows]
    y = np.array([int(r['y'] == 'yes') for r in rows])
    cat_idx = [features.index(c) for c in categorical]
    num_idx = [features.index(c) for c in numeric]
    pre = ColumnTransformer([
        ('categorical', OneHotEncoder(handle_unknown='ignore', sparse_output=False), cat_idx),
        ('numeric', StandardScaler(), num_idx),
    ])
    return X, y, pre


def evaluate(name, model, X_train, y_train, X_test, y_test):
    model.fit(X_train, y_train)
    probability = model.predict_proba(X_test)[:, 1]
    order = np.argsort(-probability, kind='stable')
    baseline = float(y_test.mean())
    points = []
    for share in [0.1, 0.2, 0.3, 0.5]:
        k = max(1, int(len(y_test) * share))
        selected = y_test[order[:k]]
        precision = float(selected.mean())
        capture = float(selected.sum() / y_test.sum())
        points.append({'top_k': share, 'selected_records': k, 'precision': precision,
                       'capture': capture, 'lift': precision / baseline})
    return {'model': name, 'roc_auc': float(roc_auc_score(y_test, probability)),
            'pr_auc': float(average_precision_score(y_test, probability)),
            'holdout_rate': baseline, 'points': points}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    rows = read_csv(args.input)
    X, y, pre = prepare(rows)
    cut = int(len(rows) * 0.7)
    models = [
        ('logistic_regression', LogisticRegression(max_iter=1000, class_weight='balanced')),
        ('gradient_boosting', HistGradientBoostingClassifier(max_iter=150, learning_rate=0.08, max_leaf_nodes=15, random_state=42)),
    ]
    # One-hot categorical values makes Logistic Regression interpretable. For the tree challenger,
    # use the same transformed matrix to keep the comparison reproducible.
    transformed_train = pre.fit_transform(X[:cut], y[:cut])
    transformed_test = pre.transform(X[cut:])
    results = [evaluate(name, model, transformed_train, y[:cut], transformed_test, y[cut:]) for name, model in models]
    out = Path(args.output); out.mkdir(parents=True, exist_ok=True)
    (out / 'model_comparison.json').write_text(json.dumps({'features': FEATURE_COLUMNS,
        'excluded_features': ['duration', 'campaign', 'contact', 'day', 'month'], 'split': 'chronological 70/30', 'results': results}, indent=2), encoding='utf-8')
    with open(out / 'model_comparison.csv', 'w', newline='', encoding='utf-8') as f:
        fields = ['model', 'roc_auc', 'pr_auc', 'holdout_rate', 'top_k', 'selected_records', 'precision', 'capture', 'lift']
        writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader()
        for result in results:
            for point in result['points']:
                writer.writerow({**{k: result[k] for k in fields[:4]}, **point})


if __name__ == '__main__':
    main()
