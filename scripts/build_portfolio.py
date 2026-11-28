import argparse, csv, json
from pathlib import Path
from collections import defaultdict
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, roc_auc_score


def load_rows(path):
    with open(path, newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f, delimiter=';'))


def rate(rows):
    return sum(r['y'] == 'yes' for r in rows) / len(rows) if rows else 0.0


def segment(rows, key_fn):
    groups = defaultdict(list)
    for row in rows:
        groups[key_fn(row)].append(row)
    return [(k, len(v), rate(v)) for k, v in groups.items()]


def fit_model(rows):
    features = ['age', 'job', 'marital', 'education', 'default', 'balance', 'housing', 'loan', 'pdays', 'previous', 'poutcome']
    categorical = {'job','marital','education','default','housing','loan','poutcome'}
    cats = [i for i, c in enumerate(features) if c in categorical]
    nums = [i for i in range(len(features)) if i not in cats]
    X = [[r[c] for c in features] for r in rows]
    y = np.array([r['y'] == 'yes' for r in rows], dtype=int)
    pre = ColumnTransformer([('cat', OneHotEncoder(handle_unknown='ignore', sparse_output=False), cats), ('num', StandardScaler(), nums)])
    model = Pipeline([('pre', pre), ('clf', LogisticRegression(max_iter=1000, class_weight='balanced'))])
    cut = int(len(rows) * 0.7)
    model.fit(X[:cut], y[:cut])
    pred = model.predict_proba(X[cut:])[:, 1]
    actual = y[cut:]
    order = np.argsort(-pred, kind='stable')
    total_positive = actual.sum()
    points = []
    for percent in range(10, 101, 10):
        frac = percent / 100
        k = max(1, len(pred) * percent // 100)
        selected = actual[order[:k]]
        precision = float(selected.mean())
        capture = float(selected.sum() / total_positive) if total_positive else 0
        baseline = float(actual.mean())
        points.append({'top_k': round(float(frac), 1), 'precision': precision, 'capture': capture, 'lift': precision / baseline if baseline else 0, 'n': k})
    return {'roc_auc': float(roc_auc_score(actual, pred)), 'pr_auc': float(average_precision_score(actual, pred)), 'holdout_rate': float(actual.mean()), 'points': points}


def chart_segments(rows, out):
    defs = [('poutcome', lambda r: r['poutcome']), ('campaign', lambda r: '1' if r['campaign']=='1' else '2' if r['campaign']=='2' else '3' if r['campaign']=='3' else '4-5' if int(r['campaign'])<=5 else '6+'), ('job', lambda r: r['job'])]
    fig, axes = plt.subplots(1, 3, figsize=(16, 5), constrained_layout=True)
    for ax, (title, fn) in zip(axes, defs):
        data = sorted(segment(rows, fn), key=lambda x: x[2], reverse=True)
        labels = [x[0] for x in data]
        values = [x[2] for x in data]
        bars = ax.barh(labels, values, color='#2A6F97')
        ax.invert_yaxis(); ax.xaxis.set_major_formatter(PercentFormatter(1)); ax.set_title(title); ax.set_xlabel('Conversion rate')
        ax.set_xlim(0, max(values) * 1.5)
        ax.bar_label(bars, labels=[f'{value:.1%} (n={count:,})' for _, count, value in data], padding=4, fontsize=8)
    fig.suptitle('Bank Marketing — descriptive conversion by segment', fontsize=14, fontweight='bold')
    fig.savefig(out / 'conversion_by_segment.png', dpi=180); plt.close(fig)


def chart_lift(model, out):
    x = [p['top_k'] for p in model['points']]; lift = [p['lift'] for p in model['points']]; capture = [p['capture'] for p in model['points']]
    fig, ax = plt.subplots(figsize=(9, 5), constrained_layout=True)
    ax.plot(x, lift, marker='o', linewidth=2.5, color='#2A6F97', label='Lift (x)')
    ax.set_xlabel('Share of holdout records selected (top-k)'); ax.set_ylabel('Lift (x)'); ax.set_xticks(x); ax.set_ylim(bottom=0); ax.grid(axis='y', alpha=.2)
    ax2 = ax.twinx(); ax2.plot(x, capture, marker='s', linewidth=2, color='#D1495B', label='Capture')
    ax2.set_ylabel('Capture of conversions'); ax2.yaxis.set_major_formatter(PercentFormatter(1)); ax2.set_ylim(0, 1)
    ax.axvline(.3, color='#6B7280', linestyle='--', linewidth=1); ax.text(.305, ax.get_ylim()[1]*.92, 'pilot candidate: 30%', fontsize=9)
    lines, labels = ax.get_legend_handles_labels(); lines2, labels2 = ax2.get_legend_handles_labels(); ax.legend(lines+lines2, labels+labels2, loc='lower right')
    ax.set_title('Offline baseline: top-k lift and conversion capture')
    fig.savefig(out / 'topk_lift_capture.png', dpi=180); plt.close(fig)


def outcome_counts(rows):
    subscribed = sum(row['y'] == 'yes' for row in rows)
    return [('Subscribed', subscribed), ('Did not subscribe', len(rows) - subscribed)]


def chart_outcomes(rows, out):
    labels, values = zip(*outcome_counts(rows))
    fig, ax = plt.subplots(figsize=(8, 3), constrained_layout=True)
    bars = ax.barh(labels, values, color=['#2A6F97', '#64748B'])
    ax.invert_yaxis()
    ax.set_xlim(0, max(values) * 1.3)
    ax.bar_label(bars, labels=[f'{v:,} ({v / len(rows):.1%})' for v in values], padding=5)
    ax.set_title('Observed term deposit outcomes')
    ax.set_xlabel('Source records')
    fig.savefig(out / 'campaign_outcomes.png', dpi=180)
    plt.close(fig)


def export_powerbi_tables(rows, model, out):
    # Power BI should consume stable, typed CSV outputs rather than notebook internals.
    with open(out / 'fact_campaign.csv', 'w', newline='', encoding='utf-8') as f:
        fields = ['row_id','age','job','marital','education','default','balance','housing','loan','contact','day','month','duration','campaign','pdays','previous','poutcome','y','conversion_flag','campaign_bin','age_band','balance_band']
        writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader()
        for i, r in enumerate(rows, 1):
            age = int(r['age']); balance = int(r['balance']); campaign = int(r['campaign'])
            writer.writerow({**r, 'row_id': i, 'conversion_flag': int(r['y']=='yes'),
                'campaign_bin': '1' if campaign == 1 else '2' if campaign == 2 else '3' if campaign == 3 else '4-5' if campaign <= 5 else '6+',
                'age_band': '<30' if age < 30 else '30-39' if age < 40 else '40-49' if age < 50 else '50-59' if age < 60 else '60+',
                'balance_band': '<0' if balance < 0 else '0-999' if balance < 1000 else '1000-4999' if balance < 5000 else '5000+'})
    with open(out / 'agg_segment.csv', 'w', newline='', encoding='utf-8') as f:
        fields = ['dimension','segment','records','conversions','conversion_rate']; writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader()
        dimensions = {'poutcome': lambda r:r['poutcome'], 'campaign_bin': lambda r:'1' if int(r['campaign'])==1 else '2' if int(r['campaign'])==2 else '3' if int(r['campaign'])==3 else '4-5' if int(r['campaign'])<=5 else '6+', 'job': lambda r:r['job'], 'education': lambda r:r['education'], 'contact': lambda r:r['contact']}
        for dimension, fn in dimensions.items():
            groups = defaultdict(list)
            for r in rows: groups[fn(r)].append(r)
            for value, group in groups.items(): writer.writerow({'dimension': dimension, 'segment': value, 'records': len(group), 'conversions': sum(x['y']=='yes' for x in group), 'conversion_rate': rate(group)})
    with open(out / 'agg_topk.csv', 'w', newline='', encoding='utf-8') as f:
        fields = ['top_k','selected_records','precision','capture','lift']; writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader()
        for p in model['points']: writer.writerow({'top_k': p['top_k'], 'selected_records': p['n'], 'precision': p['precision'], 'capture': p['capture'], 'lift': p['lift']})
    with open(out / 'agg_outcome.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['outcome', 'records'])
        writer.writerows(outcome_counts(rows))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--input', required=True); ap.add_argument('--output', required=True); args = ap.parse_args()
    out = Path(args.output); out.mkdir(parents=True, exist_ok=True)
    rows = load_rows(args.input); model = fit_model(rows)
    summary = {'records': len(rows), 'positive': sum(r['y']=='yes' for r in rows), 'conversion_rate': rate(rows), 'model': model, 'segments': {'poutcome': segment(rows, lambda r:r['poutcome']), 'campaign_bin': segment(rows, lambda r:'1' if r['campaign']=='1' else '2' if r['campaign']=='2' else '3' if r['campaign']=='3' else '4-5' if int(r['campaign'])<=5 else '6+')}}
    (out / 'metrics.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    export_powerbi_tables(rows, model, out)
    chart_segments(rows, out); chart_lift(model, out); chart_outcomes(rows, out)

if __name__ == '__main__': main()
