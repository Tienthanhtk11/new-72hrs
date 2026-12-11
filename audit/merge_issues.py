#!/usr/bin/env python3
"""Merge rule issues (review/rules-issues.csv) and semantic issues (review/out/*.jsonl)
into audit/issues.csv and audit/issues-summary.md."""
import csv, glob, json, os
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, 'review')
SEV = {'high': 3, 'medium': 2, 'low': 1}
COLS = ['status', 'handle', 'title', 'field', 'severity', 'type', 'issue', 'evidence', 'suggested_fix', 'source']

rules = list(csv.DictReader(open(os.path.join(R, 'rules-issues.csv'))))
meta = {r['handle']: (r['status'], r['title']) for r in csv.DictReader(open(os.path.join(HERE, 'products.csv')))}
sem, bad = [], []
for f in sorted(glob.glob(os.path.join(R, 'out', '*.jsonl'))):
    for n, line in enumerate(open(f), 1):
        if not line.strip(): continue
        try: o = json.loads(line)
        except Exception: bad.append(f'{os.path.basename(f)}:{n}'); continue
        st, title = meta.get(o.get('handle'), ('?', '?'))
        sev = o.get('severity', 'medium') if o.get('severity') in SEV else 'medium'
        sem.append({'status': st, 'handle': o.get('handle', ''), 'title': title, 'field': o.get('field', ''), 'severity': sev,
                    'type': 'semantic:' + o.get('type', ''), 'issue': o.get('issue', ''), 'evidence': o.get('evidence', ''),
                    'suggested_fix': o.get('suggested_fix', ''), 'source': 'semantic'})
allx = rules + sem
allx.sort(key=lambda r: (r['status'] != 'ACTIVE', -SEV[r['severity']], r['handle'], r['type']))
with open(os.path.join(HERE, 'issues.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=COLS, extrasaction='ignore'); w.writeheader(); w.writerows(allx)

act = [r for r in allx if r['status'] == 'ACTIVE']
score = defaultdict(int); cnt = defaultdict(Counter)
for r in act:
    score[r['handle']] += {3: 10, 2: 3, 1: 1}[SEV[r['severity']]]; cnt[r['handle']][r['severity']] += 1
s = ['# Rà soát lỗi sản phẩm 72hours.ca\n',
     f'- Lớp (a) rule: {len(rules)} vấn đề trên 1040 SP "Currently In Stock" (mọi status).',
     f'- Lớp (b) đọc ngữ nghĩa: {len(sem)} vấn đề trên 405 SP ACTIVE in-stock.' + (f' Dòng JSON lỗi bỏ qua: {", ".join(bad)}' if bad else ''),
     f'- Riêng ACTIVE (đang hiện trên site): {len(act)} vấn đề — ' + ', '.join(f'{k} {v}' for k, v in Counter(r["severity"] for r in act).most_common()),
     f'- Số SP ACTIVE có ít nhất 1 lỗi high: {len({r["handle"] for r in act if r["severity"] == "high"})}/405',
     '\n## Theo loại (ACTIVE)\n', '| Loại | High | Medium | Low | Tổng |', '|---|---|---|---|---|']
by = defaultdict(Counter)
for r in act: by[r['type']][r['severity']] += 1
for t, c in sorted(by.items(), key=lambda kv: (-kv[1]['high'], -sum(kv[1].values()))):
    s.append(f'| {t} | {c["high"]} | {c["medium"]} | {c["low"]} | {sum(c.values())} |')
s += ['\n## Theo loại (DRAFT/ARCHIVED in-stock, chỉ rule)\n', '| Loại | Tổng |', '|---|---|']
s += [f'| {t} | {n} |' for t, n in Counter(r['type'] for r in allx if r['status'] != 'ACTIVE').most_common()]
s += ['\n## Top 20 sản phẩm ACTIVE nhiều lỗi nhất (điểm: high=10, medium=3, low=1)\n',
      '| # | Sản phẩm | Điểm | High | Medium | Low | Lỗi high/medium chính |', '|---|---|---|---|---|---|---|']
for i, (h, sc) in enumerate(sorted(score.items(), key=lambda kv: -kv[1])[:20], 1):
    top = [r['issue'] for r in act if r['handle'] == h and r['severity'] != 'low'][:3]
    c = cnt[h]
    s.append(f'| {i} | [{meta[h][1]}](https://72hours.ca/products/{h}) | {sc} | {c["high"]} | {c["medium"]} | {c["low"]} | {"<br>".join(x.replace("|", "/") for x in top)} |')
s += ['\n## Tất cả lỗi HIGH trên sản phẩm ACTIVE\n', '| Sản phẩm | Field | Vấn đề | Bằng chứng |', '|---|---|---|---|']
for r in act:
    if r['severity'] == 'high':
        s.append(f'| {r["handle"]} | {r["field"]} | {r["issue"].replace("|", "/")} | {r["evidence"][:200].replace("|", "/").replace(chr(10), " ")} |')
open(os.path.join(HERE, 'issues-summary.md'), 'w').write('\n'.join(s) + '\n')
print('rules', len(rules), 'semantic', len(sem), 'bad_lines', len(bad), 'active', len(act))
