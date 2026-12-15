"""Write ../docs/breadcrumb-pairs.csv: 2-level breadcrumb (parent / child) per product, from breadcrumb-proposal.csv."""
import collections, csv, os, re
csv.field_size_limit(10**9)
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TITLE = {c['handle']: c['title'] for c in csv.DictReader(open('collections.csv'))}
def pair(title, chain):
    """(parent, child, from_title_rule)"""
    t = title.lower()
    if 'glove' in t:
        color = re.search(r'\b(black|blue|orange|pink)\b', t)
        if 'nitrile' in t and color: return 'nitrile-gloves', f'{color[1]}-nitrile-gloves', True
        if 'nitrile' in t: return 'gloves', 'nitrile-gloves', True
        if 'vinyl' in t: return 'gloves', 'vinyl-gloves', True
    return (chain[-2] if len(chain) > 1 else ''), (chain[-1] if chain else ''), False
assert pair('Black Nitrile Gloves 6 mil', ['ppe', 'gloves', 'industrial-gloves']) == ('nitrile-gloves', 'black-nitrile-gloves', True)
assert pair('Kit', ['a', 'b', 'c']) == ('b', 'c', False) and pair('Kit', ['a']) == ('', 'a', False) and pair('Kit', []) == ('', '', False)
rows, n = [], collections.Counter()
for r in csv.DictReader(open('breadcrumb-proposal.csv')):
    chain = [h for h in r['breadcrumb (theo new-menu)'].split(' > ') if h]
    par, ch, rule = pair(r['title'], chain)
    if rule: how = 'DUYỆT: luật găng tay theo title'
    elif not par or not ch: how = 'CẦN CHỌN: thiếu ' + ('cha và con' if not ch else 'cha')
    else: how = r['cách chọn']
    assert all(h in TITLE for h in (par, ch) if h), (par, ch)
    assert not par or par != ch
    n[(how.split(':')[0] if how[:2] != 'ta' else 'tag bc-*', r['status'])] += 1
    rows.append([r['handle'], r['title'], r['status'], par, ch, ' / '.join(['Home'] + [TITLE[h] for h in (par, ch) if h] + [r['title']]), how])
with open('../docs/breadcrumb-pairs.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['handle', 'title', 'status', 'breadcrumb_parent (đề xuất)', 'breadcrumb_child (đề xuất)', 'breadcrumb hiển thị', 'cách chọn'])
    w.writerows(rows)
for k, v in sorted(n.items()): print(*k, v)
