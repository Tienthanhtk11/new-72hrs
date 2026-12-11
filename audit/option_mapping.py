"""Map every current (product, option name, option value) to the new option standard.
Writes ../docs/option-value-mapping.csv and ../docs/product-families.csv, prints coverage."""
import csv, collections, re, os

csv.field_size_limit(10**9)
OUT = '../docs'
os.makedirs(OUT, exist_ok=True)
V = list(csv.DictReader(open('variants.csv')))
P = {p['handle']: p for p in csv.DictReader(open('products.csv'))}
by = collections.defaultdict(list)
for v in V:
    by[v['handle']].append(v)

APP = {'free-unlimited-return-package-protection-valid-in-us', 'free-unlimited-return-valid-in-us', 'package-protection-valid-in-us'}
DELETE = {'test-product', 'copy-of-4-oz-stand-up-pouch'}
LETTER = {'x small': 'XS', 'x-small': 'XS', 'small': 'S', 'medium': 'M', 'large': 'L', 'x large': 'XL', 'x-large': 'XL',
          'extra large': 'XL', 'xx large': 'XXL', 'l': 'L', 'm': 'M', 'xl': 'XL'}
AGE = {'adult': 'Adult', 'youth': 'Youth', 'child': 'Child', 'kids': 'Child'}
BASE = {'Grey': 'Gray', 'Charcoal': 'Gray', 'Carbon': 'Gray', 'Clear': 'Clear', 'Royal Blue': 'Blue', 'Dark Teal': 'Blue',
        'Aegean Sea': 'Blue', 'Mountain Blue': 'Blue', 'Light Pink': 'Pink', 'Dark Pink': 'Pink', 'Rose Gold': 'Rose gold',
        'Dark Mountain Gray': 'Gray', 'Olive': 'Green', 'Camo': 'Camouflage', 'Tan': 'Beige', 'Cream': 'Beige', 'Ruby': 'Red',
        'Orange/Blue': 'Multicolor', 'Lime': 'Green', 'Sky': 'Blue', 'Orchid': 'Purple', 'Wildberry': 'Purple'}
SIMPLE = {'Black', 'White', 'Red', 'Blue', 'Green', 'Yellow', 'Orange', 'Pink', 'Purple', 'Brown', 'Beige', 'Gold', 'Silver', 'Gray'}


def ft(s):
    s = re.sub(r'([\d.])m\b', r'\1 m', s)
    return s.replace("'", ' ft').replace('"', ' in').replace(' x ', ' x ').replace('  ', ' ').strip()


def color(val):
    v = val.replace(' Backing', '').strip()
    base = v if v in SIMPLE else BASE.get(v, 'CẦN CHỌN')
    return 'Color', v, base


def mp(h, name, val, nvar):
    """-> (new_name, new_value, base_color, rule)."""
    n, vl = name.strip().rstrip(':').lower(), val.strip()
    if h in APP:
        return 'Price', vl, '', 'SP của app bảo hiểm/đổi trả (UNLISTED): giữ nguyên, app quản lý'
    if h in DELETE:
        return '(xoá SP)', '', '', 'SP test / bản copy archived: xoá'
    if n == 'title' and vl == 'Default Title':
        return '(không option)', 'Default Title', '', 'SP 1 variant'
    if nvar == 1:
        return '(không option)', 'Default Title', '', 'SP 1 variant: bỏ option, đưa thông tin vào title/metafield'
    m = re.match(r'pack of (\d+)\s*/\s*(small|medium)$', vl, re.I)
    if m:
        return 'Pack Size + Size', f'Pack of {m.group(1)} / {LETTER[m.group(2).lower()]}', '', 'Tách 2 option: Pack Size + Size'
    m = re.search(r'pack of (\d+)', vl, re.I) or re.search(r'^(\d+)-pack$', vl, re.I)
    if m and n in ('title', 'size', 'pack', 'pack of', 'choose pack'):
        return 'Pack Size', f'Pack of {m.group(1)}', '', 'Pack Size chuẩn; giá bỏ khỏi tên giá trị'
    if n in ('lifespan', 'filtration rate'):
        return '(bỏ → variant metafield)', vl.replace('  ', ' '), '', 'Thông số kèm theo số lõi lọc: lưu ở variant metafield custom.filter_lifespan_gal / custom.filtration_rate_gph'
    if 'black berkey elements' in vl.lower():
        k = re.search(r'(\d+) Black', vl).group(1)
        return 'Filter Elements', f'{k} Black Berkey Elements', '', 'Bỏ giá ($…) khỏi tên giá trị'
    if 'fluoride' in n:
        return 'Pack Size', f"Pack of {re.match(r'(\d+)', vl).group(1)}", '', ''
    if 'lights' in vl.lower():
        return 'Style', {'Without Lights': 'Without Lights'}.get(vl.split(' (')[0], vl.split(' (')[0].replace('With ', '').replace(' Lights', '')), '', 'Bỏ giá khỏi tên giá trị'
    if 'shower filter' in vl.lower():
        return 'Style', 'Filter Only' if 'Only' in vl else 'With Massage Head', '', 'Bỏ giá khỏi tên giá trị'
    if 'for ' in vl.lower() and 'berkey' in vl.lower():
        return 'Size', vl.split(' - ')[0].replace('"', ' in') + ' (' + re.search(r'For (.+?) system', vl).group(1) + ')', '', 'Bỏ giá khỏi tên giá trị'
    if 'stainless steel base' in vl.lower():
        return 'Size', vl.split()[0].replace('Xlarge', 'XL') + ' (' + vl.split('(')[1], '', ''
    if n in ('color', 'colour', 'colours', '1. choose color'):
        if vl in ('Deluxe Red', 'Tactical Black'):
            return 'Style', vl, '', 'Dòng kit (Deluxe/Tactical) + màu: dùng Style; nên tách SP và gộp bằng Combined Listing'
        return color(vl)
    if n == '2. choose number of people':
        return 'Number of People', vl, '', ''
    if vl in ('Hi-Viz Blue', 'Hi-Viz Orange', 'Tactical Black'):
        return 'Color', vl, {'Hi-Viz Blue': 'Blue', 'Hi-Viz Orange': 'Orange', 'Tactical Black': 'Black'}[vl], 'Đang để nhầm ở Size'
    if vl.lower() in AGE:
        return 'Age Group', AGE[vl.lower()], '', 'Đang để nhầm ở Size'
    if n in ('size', 'choose size', 'small') and vl.lower() in LETTER:
        return 'Size', LETTER[vl.lower()], '', 'Size chữ chuẩn XS–XXL'
    m = re.match(r'(\d+)\s*(tubes?|pcs of masks?|masks)$', vl, re.I)
    if m:
        return 'Pack Size', f'Pack of {m.group(1)}', '', 'Đang để nhầm ở Size'
    m = re.match(r'(\d+)oz$', vl)
    if m:
        return 'Capacity', f'{m.group(1)} oz', '', 'Dung tích túi'
    if re.match(r"[\d.]+\s*(m|'|\")\s*x", vl) or re.match(r'\d+ Feet$', vl):
        return 'Size', ft(vl.replace(' Feet', "'")), '', 'Kích thước có đơn vị (ft/in/m)'
    if n == 'pack':
        if vl in ('Individual', '1 Bottle'):
            return 'Pack Size', 'Single', '', ''
        if vl.startswith('Case of'):
            return 'Pack Size', vl, '', ''
        if vl in ('Vacuum Sealed', 'Non-Vacuum Sealed'):
            return 'Style', vl, '', ''
        m = re.match(r'(Orange|Charcoal) (Folded|Rolled)', vl)
        if m:
            return 'Color + Style', f'{m.group(1)} / {m.group(2)}', m.group(1).replace('Charcoal', 'Gray'), 'Tách 2 option: Color + Style'
    if n == 'package':
        if vl.startswith('1 Box'):
            return 'Pack Size', 'Box of 100', '', ''
        if vl.startswith('10 Boxes'):
            return 'Pack Size', 'Case of 10 x 100', '', ''
    if n == 'style':
        if vl.endswith('%'):
            return 'Material', f'{vl} Wool', '', ''
        return 'Style', vl, '', ''
    if n == 'denominations':
        return 'Denominations', vl, '', 'Gift card: giữ'
    return 'CHƯA MAP', vl, '', ''


rows, covered, unmapped = {}, 0, []
for h, vs in by.items():
    for v in vs:
        ok = True
        for i in '123':
            name, val = v[f'option{i}_name'], v[f'option{i}_value']
            if not name:
                continue
            r = mp(h, name, val, len(vs))
            if r[0] == 'CHƯA MAP':
                ok = False
                unmapped.append((h, name, val))
            key = (h, i, name, val)
            if key not in rows:
                rows[key] = [h, P[h]['status'], P[h]['title'], i, name, val, 0, *r]
            rows[key][6] += 1
        covered += ok
with open(f'{OUT}/option-value-mapping.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['handle', 'status', 'product_title', 'option_position', 'old_name', 'old_value', 'variant_count',
                'new_name', 'new_value', 'base_color (shopify.color-pattern)', 'rule'])
    w.writerows(sorted(rows.values(), key=lambda r: (r[1] != 'ACTIVE', r[7] == '(không option)', r[0], r[3])))
print('variants', len(V), 'covered', covered, 'unmapped', sorted(set(unmapped)))
print('rows', len(rows), collections.Counter(r[7] for r in rows.values()))
print('base CẦN CHỌN', sorted({r[8] for r in rows.values() if r[9] == 'CẦN CHỌN'}))

# families: union of products linked by any grouping metafield
parent = {}


def find(x):
    parent.setdefault(x, x)
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def union(a, b):
    parent[find(a)] = find(b)


src = collections.defaultdict(set)
for c in ['custom.choose_button', 'custom.multiple_choice_button', 'custom.deluxe_multi_choices', 'custom.multiple_size']:
    g = collections.defaultdict(list)
    for p in P.values():
        if p[c]:
            g[p[c]].append(p['handle'])
    for hs in g.values():
        for x in hs:
            union(x, hs[0]); src[x].add(c)
for c in ['peers.size', 'peers.colour', 'peers.colours', 'peersz.color', 'kits.list']:
    for p in P.values():
        hs = re.findall(r'~([a-z0-9-]+)', p[c]) if c != 'kits.list' else [x for x in p[c].split(',') if x in P]
        for x in hs + ([p['handle']] if hs else []):
            if x in P:
                union(x, p['handle']); src[x].add(c)
fam = collections.defaultdict(list)
for h in src:
    fam[find(h)].append(h)
fam = [sorted(m) for m in fam.values() if len(m) > 1]


def axis(ms):
    t = ' '.join(ms)
    ax = []
    if re.search(r'\d-person', t): ax.append('Number of People')
    if re.search(r'black|blue|green|red|orange|yellow|white|pink|grey|gray', t): ax.append('Color')
    if re.search(r'gallon|quart|-oz-|\d-m-x', t): ax.append('Capacity/Size')
    if re.search(r'bundle|case-of|pack-of|pcs|bulk', t): ax.append('Pack Size')
    return ' + '.join(ax) or 'CẦN XÁC ĐỊNH'


with open(f'{OUT}/product-families.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['family_id', 'members', 'active_members', 'proposed_axis', 'linked_by (old fields)', 'handles'])
    for i, ms in enumerate(sorted(fam, key=len, reverse=True), 1):
        w.writerow([f'F{i:03d}', len(ms), sum(P[m]['status'] == 'ACTIVE' for m in ms), axis(ms),
                    ', '.join(sorted(set().union(*(src[m] for m in ms)))), '\n'.join(ms)])
print('families', len(fam), 'products', sum(map(len, fam)), collections.Counter(axis(m) for m in fam).most_common())
