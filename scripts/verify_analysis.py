"""Regression checks using only the supplied observations; never write benchmark artifacts."""
import argparse
import ast
import csv
import json
import math
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '03_model_and_value'))
import run_models as models


def contracts():
    rows = models.read_csv(ROOT / 'data/bank-full.csv')
    assert len(rows) == 45211
    assert sum(r['y'] == 'yes' for r in rows) == 5289
    cut = models.split_index(len(rows))
    assert (cut, len(rows) - cut) == (31647, 13564)
    assert len(models.FEATURE_COLUMNS) == 11
    assert not set(models.FEATURE_COLUMNS) & (set(models.EXCLUDED_FEATURES) | {'y'})
    # The source has no full date or customer ID: order must be guarded explicitly.
    with tempfile.TemporaryDirectory() as directory:
        reordered = Path(directory) / 'reordered.csv'
        lines = (ROOT / 'data/bank-full.csv').read_bytes().splitlines(keepends=True)
        reordered.write_bytes(lines[0] + b''.join(reversed(lines[1:])))
        try:
            models.read_csv(reordered)
        except ValueError as error:
            assert 'SHA-256' in str(error)
        else:
            raise AssertionError('Reordered source must be rejected')
    # Observed labels serve only as tied ranking keys in this unit check, not model predictions.
    labels = [int(r['y'] == 'yes') for r in rows[cut:]]
    keys = labels
    order = sorted(range(len(keys)), key=lambda i: (-keys[i], i))
    for percent, point in zip(range(10, 101, 10), models.topk_points(labels, keys, range(10, 101, 10))):
        k = len(labels) * percent // 100
        assert point['selected_records'] == k
        assert point['capture'] == sum(labels[i] for i in order[:k]) / sum(labels)
    # Select a real observed tied-key boundary, then check source position determines the hits.
    tied_labels = labels[:100]
    tied_keys = [r['previous'] for r in rows[cut:cut + 100]]
    point = models.topk_points(tied_labels, list(map(int, tied_keys)), [30])[0]
    tied_order = sorted(range(100), key=lambda i: (-int(tied_keys[i]), i))
    assert point['precision'] == sum(tied_labels[i] for i in tied_order[:30]) / 30
    assert models.topk_count(3, 10) == 0
    assert models.topk_points(labels[:3], keys[:3], [10])[0]['precision'] == 0
    # The problematic floating-point boundary: floor(90 * 70%) must be 63, not 62.
    assert models.topk_count(90, 70) == 63
    for path in [ROOT / 'scripts/build_portfolio.py', ROOT / '03_model_and_value/run_models.py', Path(__file__)]:
        ast.parse(path.read_text(encoding='utf-8'))
    print('PASS: real-source checksum/order, 45,211 rows, 5,289 positives, split 31,647/13,564, predictor exclusions, ties, integer floor, syntax')
    return rows


def assert_metrics(actual, expected):
    for key in ['roc_auc', 'pr_auc', 'holdout_rate']:
        assert math.isclose(actual[key], expected[key], rel_tol=0, abs_tol=1e-12), (key, actual[key], expected[key])
    by_share = {p['top_k']: p for p in expected['points']}
    for point in actual['points']:
        if point['top_k'] not in by_share:
            continue
        for key in ['precision', 'capture', 'lift']:
            assert math.isclose(point[key], by_share[point['top_k']][key], rel_tol=0, abs_tol=1e-12), (point['top_k'], key)
        assert point.get('n', point.get('selected_records')) == by_share[point['top_k']].get('n', by_share[point['top_k']].get('selected_records'))


def check_models(rows):
    from sklearn.linear_model import LogisticRegression
    from sklearn.ensemble import HistGradientBoostingClassifier
    import build_portfolio

    X, y, pre = models.prepare(rows)
    cut = models.split_index(len(rows))
    train = pre.fit_transform(X[:cut], y[:cut])
    holdout = pre.transform(X[cut:])
    expected = json.loads((ROOT / '03_model_and_value/artifacts/model_comparison.json').read_text())['results']
    candidates = [LogisticRegression(max_iter=1000, class_weight='balanced'),
                  HistGradientBoostingClassifier(max_iter=150, learning_rate=0.08, max_leaf_nodes=15, random_state=42)]
    for candidate, reference in zip(candidates, expected):
        result = models.evaluate(reference['model'], candidate, train, y[:cut], holdout, y[cut:])
        assert_metrics(result, reference)
        print(f"PASS: {result['model']} matches stored primary metrics (absolute tolerance 1e-12)")
    portfolio = build_portfolio.fit_model(rows)
    assert_metrics(portfolio, expected[0])
    assert_metrics(portfolio, json.loads((ROOT / '02_data_analysis/artifacts/metrics.json').read_text())['model'])
    # Reordering observations must reorder X, never silently sort by month/day or predictors.
    assert models.prepare(list(reversed(rows)))[0] == list(reversed(X))
    print('PASS: portfolio baseline matches both stored artifacts; predictor preparation preserves source order')
    with tempfile.TemporaryDirectory() as directory:
        models.stress_check(rows, Path(directory))
        output = Path(directory) / 'validation_by_window.csv'
        with output.open(newline='', encoding='utf-8') as f:
            windows = list(csv.DictReader(f))
        assert len(windows) == 16
        for i, (start, end) in enumerate([(40, 55), (55, 70), (70, 85), (85, 100)]):
            expected_start, expected_end = len(rows) * start // 100, len(rows) * end // 100
            for point in windows[i * 4:(i + 1) * 4]:
                assert int(point['train_end_exclusive']) == int(point['validation_start']) == expected_start
                assert int(point['validation_end_exclusive']) == expected_end
                assert float(point['holdout_rate']) == sum(r['y'] == 'yes' for r in rows[expected_start:expected_end]) / (expected_end - expected_start)
                assert int(point['selected_records']) == (expected_end - expected_start) * round(float(point['top_k']) * 100) // 100
        stored = ROOT / '03_model_and_value/artifacts/validation_by_window.csv'
        if stored.exists():
            with stored.open(newline='', encoding='utf-8') as f:
                reference_windows = list(csv.DictReader(f))
            assert len(windows) == len(reference_windows)
            runtime_fields = {'python', 'numpy_version', 'scikit-learn_version', 'scipy_version'}
            metric_fields = {'roc_auc', 'pr_auc', 'holdout_rate', 'top_k', 'precision', 'capture', 'lift'}
            for actual, reference in zip(windows, reference_windows):
                assert actual.keys() == reference.keys()
                for key in actual.keys() - runtime_fields:
                    if key in metric_fields:
                        assert math.isclose(float(actual[key]), float(reference[key]), rel_tol=0, abs_tol=1e-12), (key, actual[key], reference[key])
                    else:
                        assert actual[key] == reference[key], (key, actual[key], reference[key])
        print('PASS: four expanding-window boundaries, observed validation rates, integer top-k counts; matching rerun when export exists')


def check_sql():
    import duckdb

    connection = duckdb.connect()
    connection.execute("CREATE TABLE bank_campaign AS SELECT * FROM read_csv(?, delim=';', header=true, all_varchar=true)", [str(ROOT / 'data/bank-full.csv')])
    for name in ['01_bank_marketing_views.sql', '03_model_input_contract.sql']:
        connection.execute((ROOT / '02_data_analysis/sql' / name).read_text())
    checks = connection.execute('SELECT * FROM qa_campaign_checks').fetchall()
    assert all(status == 'PASS' for _, _, status in checks), checks
    columns = [column[0] for column in connection.execute('SELECT * FROM mart_model_features LIMIT 0').description]
    assert columns == models.FEATURE_COLUMNS, columns
    assert connection.execute('SELECT COUNT(*), SUM(conversion_flag) FROM mart_campaign_analysis').fetchone() == (45211, 5289)
    connection.execute((ROOT / '02_data_analysis/sql/02_business_questions.sql').read_text())
    print('PASS: SQL QA, real-source KPI totals, predictor names/order, business queries')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--models', action='store_true')
    parser.add_argument('--sql', action='store_true')
    args = parser.parse_args()
    rows = contracts()
    if args.models:
        check_models(rows)
    if args.sql:
        check_sql()
    if not args.models or not args.sql:
        print('Not requested: ' + ', '.join(name for name, enabled in [('model refits', args.models), ('DuckDB execution', args.sql)] if not enabled))


if __name__ == '__main__':
    main()
