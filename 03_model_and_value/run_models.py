import argparse
import csv
import json
import hashlib
import io
import platform
from importlib.metadata import version
from pathlib import Path

SOURCE_SHA256 = 'd1513ec63b385506f7cfce9f2c5caa9fe99e7ba4e8c3fa264b3aaf0f849ed32d'
EXCLUDED_FEATURES = ['duration', 'campaign', 'contact', 'day', 'month']


def read_csv(path):
    # This benchmark relies on the supplied file's order, not reconstructed dates.
    contents = Path(path).read_bytes()
    if hashlib.sha256(contents).hexdigest() != SOURCE_SHA256:
        raise ValueError('Expected the unmodified bank-full.csv in original source order (SHA-256 mismatch)')
    return list(csv.DictReader(io.StringIO(contents.decode('utf-8-sig'), newline=''), delimiter=';'))


FEATURE_COLUMNS = ['age', 'job', 'marital', 'education', 'default', 'balance', 'housing', 'loan', 'pdays', 'previous', 'poutcome']


def split_index(n):
    cut = n * 70 // 100
    if not 0 < cut < n:
        raise ValueError('The source-order split requires nonempty training and holdout sets')
    return cut


def topk_count(n, percent):
    if n <= 0 or type(percent) is not int or not 1 <= percent <= 100:
        raise ValueError('Top-k requires a nonempty cohort and an integer percentage in [1, 100]')
    return n * percent // 100


def topk_points(actual, probability, percentages):
    if len(actual) != len(probability) or not len(actual):
        raise ValueError('Labels and scores must have equal, nonzero length')
    # Stable sorting resolves tied scores by the original holdout row position.
    order = sorted(range(len(probability)), key=lambda i: -probability[i])
    positives = int(sum(actual))
    baseline = positives / len(actual)
    points = []
    for percent in percentages:
        k = topk_count(len(actual), percent)
        hits = int(sum(actual[i] for i in order[:k]))
        precision = hits / k if k else 0.0
        points.append({'top_k': percent / 100, 'selected_records': k,
                       'precision': precision, 'capture': hits / positives if positives else 0.0,
                       'lift': precision / baseline if baseline else 0.0})
    return points


def reproducibility(n):
    cut = split_index(n)
    return {'source_sha256': SOURCE_SHA256, 'training_records': cut, 'holdout_records': n - cut,
            'split': 'source-order 70/30; no reconstructed dates',
            'tie_break': 'original holdout row position ascending',
            'top_k_count': 'floor(holdout_records * integer_percent / 100)',
            'python': platform.python_version(),
            'packages': {name: version(name) for name in ['numpy', 'scikit-learn', 'scipy']}}


def prepare(rows):
    import numpy as np
    from sklearn.compose import ColumnTransformer
    from sklearn.preprocessing import OneHotEncoder, StandardScaler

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
    from sklearn.metrics import average_precision_score, roc_auc_score

    if set(y_train) != {0, 1} or set(y_test) != {0, 1}:
        raise ValueError('Training and holdout must each contain both target classes')
    model.fit(X_train, y_train)
    probability = model.predict_proba(X_test)[:, 1]
    baseline = float(y_test.mean())
    points = topk_points(y_test, probability, [10, 20, 30, 50])
    return {'model': name, 'roc_auc': float(roc_auc_score(y_test, probability)),
            'pr_auc': float(average_precision_score(y_test, probability)),
            'holdout_rate': baseline, 'points': points}


def stress_check(rows, out):
    from sklearn.pipeline import Pipeline
    from sklearn.linear_model import LogisticRegression

    results = []
    runtime = reproducibility(len(rows))
    for train_percent, validation_percent in [(40, 55), (55, 70), (70, 85), (85, 100)]:
        train_end = len(rows) * train_percent // 100
        validation_end = len(rows) * validation_percent // 100
        X, y, pre = prepare(rows[:validation_end])
        model = Pipeline([('pre', pre), ('clf', LogisticRegression(max_iter=1000, class_weight='balanced'))])
        result = evaluate('logistic_regression', model, X[:train_end], y[:train_end], X[train_end:], y[train_end:])
        for point in result['points']:
            results.append({'train_start': 0, 'train_end_exclusive': train_end,
                            'validation_start': train_end, 'validation_end_exclusive': validation_end,
                            'training_records': train_end, 'validation_records': validation_end - train_end,
                            'source_sha256': SOURCE_SHA256, 'python': runtime['python'],
                            **{name + '_version': value for name, value in runtime['packages'].items()},
                            **{key: value for key, value in result.items() if key != 'points'}, **point})
    out.mkdir(parents=True, exist_ok=True)
    with open(out / 'validation_by_window.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)


def main():
    from sklearn.linear_model import LogisticRegression
    from sklearn.ensemble import HistGradientBoostingClassifier

    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    parser.add_argument('--output', required=True)
    parser.add_argument('--stress-check-only', action='store_true',
                        help='Export four fixed expanding-window baseline checks without writing primary metrics')
    args = parser.parse_args()
    rows = read_csv(args.input)
    if args.stress_check_only:
        stress_check(rows, Path(args.output))
        return
    X, y, pre = prepare(rows)
    cut = split_index(len(rows))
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
        'excluded_features': EXCLUDED_FEATURES, **reproducibility(len(rows)), 'results': results}, indent=2), encoding='utf-8')
    with open(out / 'model_comparison.csv', 'w', newline='', encoding='utf-8') as f:
        fields = ['model', 'roc_auc', 'pr_auc', 'holdout_rate', 'top_k', 'selected_records', 'precision', 'capture', 'lift']
        writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader()
        for result in results:
            for point in result['points']:
                writer.writerow({**{k: result[k] for k in fields[:4]}, **point})


if __name__ == '__main__':
    main()
