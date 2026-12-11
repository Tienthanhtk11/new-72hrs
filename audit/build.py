#!/usr/bin/env python3
"""Build audit outputs from raw connector pages (read-only data, no API calls).

raw/p1/*.json  products: core fields, variants, collections, media, metafield keys
raw/p2/*.json  products: descriptionHtml + metafield values
raw/defs/*.json metafield definitions, raw/coll/*.json collections

Outputs (in audit/):
  products.csv            one row per product (all 1840), in_stock_label column, one column per metafield
  variants.csv            one row per variant
  products-in-stock.md    products where in_stock_label = true, same section order for each
  collections.csv, metafield-definitions.csv
  summary.md              counts, option names, metafield fill rates
"""
import csv, glob, json, os, re, sys
from collections import Counter, defaultdict
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, 'raw')
# review/ads app blobs: kept in raw/, left out of CSV/MD (huge HTML snippets, not product info)
SKIP_NS = {'okendo', 'stamped', 'yotpo', 'yotpo_reviews', 'spr', 'schemaapp', 'msft_bingads'}
MAIN_KEYS = [  # shown first, in this order, in MD
    ('my_fields.key_features', 'Key features'),
    ('my_fields.brief_title', 'Short feature: Overview title (my_fields.brief_title)'),
    ('my_fields.overview_text', 'Short feature: Overview text (my_fields.overview_text)'),
    ('pricing.bulk_discount', 'Bulk pricing (pricing.bulk_discount)'),
]


def load(sub):
    out = []
    for f in sorted(glob.glob(os.path.join(R, sub, '*.json'))):
        d = json.load(open(f))['data']
        out += next(iter(d.values()))['nodes']
    return out


class H2M(HTMLParser):
    """Small HTML -> Markdown: headings, lists, paragraphs, breaks, links' text."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.o, self.skip = [], 0
    def handle_starttag(self, t, a):
        if t in ('script', 'style'): self.skip += 1
        elif t in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'): self.o.append('\n\n' + '#' * min(int(t[1]) + 2, 6) + ' ')
        elif t == 'li': self.o.append('\n- ')
        elif t in ('p', 'div', 'ul', 'ol', 'table', 'tr'): self.o.append('\n\n' if t in ('p', 'ul', 'ol', 'table') else '\n')
        elif t == 'br': self.o.append('\n')
        elif t in ('td', 'th'): self.o.append(' | ')
        elif t in ('strong', 'b'): self.o.append('**')
    def handle_endtag(self, t):
        if t in ('script', 'style'): self.skip -= 1
        elif t in ('strong', 'b'): self.o.append('**')
        elif t in ('p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6'): self.o.append('\n')
    def handle_data(self, d):
        if not self.skip: self.o.append(re.sub(r'\s+', ' ', d))
    def text(self):
        s = ''.join(self.o).replace('** **', ' ').replace('****', '')
        s = re.sub(r'[ \t]+\n', '\n', s)
        return re.sub(r'\n{3,}', '\n\n', s).strip()


def html2md(h):
    if not h: return ''
    p = H2M(); p.feed(h); return p.text()


def rich2text(v):
    try: node = json.loads(v)
    except Exception: return v
    out = []
    def walk(n, depth=0):
        t = n.get('type')
        if t == 'text': out.append(n.get('value', '')); return
        if t == 'heading': out.append('\n**')
        if t == 'list-item': out.append('\n- ')
        for c in n.get('children', []): walk(c, depth + 1)
        if t == 'heading': out.append('**\n')
        if t == 'paragraph': out.append('\n')
    walk(node)
    return re.sub(r'\n{3,}', '\n\n', ''.join(out)).strip()


def mf_text(m):
    """Metafield value as plain text for CSV/MD."""
    v, t = m['value'], m['type']
    if t == 'rich_text_field': return rich2text(v)
    if 'text' in t and re.search(r'<(li|p|br|ul|div|strong|h\d)\b', v, re.I): return html2md(v)
    if t.startswith('list.') and v.startswith('['):
        try: return ' ; '.join(str(x) for x in json.loads(v))
        except Exception: return v
    return v


def bulk_table(v):
    try: rows = json.loads(v)
    except Exception: return f'_(JSON lỗi, không parse được)_ `{v[:200]}`'
    if not isinstance(rows, list) or not rows: return f'`{v[:300]}`'
    keys = list(dict.fromkeys(k for r in rows if isinstance(r, dict) for k in r))
    lines = ['| ' + ' | '.join(keys) + ' |', '|' + '---|' * len(keys)]
    for r in rows:
        lines.append('| ' + ' | '.join(str(r.get(k, '')) if isinstance(r, dict) else str(r) for k in keys) + ' |')
    return '\n'.join(lines)


def cell(s):
    return str(s).replace('\r', '').replace('|', '\\|').replace('\n', '<br>')


def main():
    p1 = {p['id']: p for p in load('p1')}
    p2 = {p['id']: p for p in load('p2')}
    assert len(p1) == len(p2) == len(set(p1) | set(p2)), 'p1/p2 product sets differ'
    prods = []
    for pid, p in p1.items():
        q = p2[pid]
        p['descriptionHtml'] = q['descriptionHtml']
        p['mf'] = {f"{m['namespace']}.{m['key']}": m for m in q['metafields']['nodes']}
        avail = any(v['availableForSale'] for v in p['variants']['nodes'])
        ships = [t for t in p['tags'] if t.strip().lower().startswith('ships in')]
        p['available'] = avail
        p['ships_tag'] = '; '.join(ships)
        # same rule as theme snippets/product-grid-item.liquid + shipping-delay.liquid
        p['in_stock_label'] = avail and not ships
        prods.append(p)
    prods.sort(key=lambda p: (not p['in_stock_label'], p['status'] != 'ACTIVE', p['title'].lower()))

    mf_keys = sorted({k for p in prods for k in p['mf'] if k.split('.')[0] not in SKIP_NS})

    # ---------- products.csv
    base = ['id', 'legacyResourceId', 'handle', 'title', 'status', 'in_stock_label', 'available', 'ships_tag',
            'vendor', 'productType', 'category', 'tags', 'totalInventory', 'variants_count', 'options',
            'price_min', 'price_max', 'collections', 'images_count', 'images_missing_alt', 'seo_title',
            'seo_description', 'description_text', 'onlineStoreUrl', 'createdAt', 'updatedAt']
    with open(os.path.join(HERE, 'products.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(base + mf_keys)
        for p in prods:
            vs = p['variants']['nodes']; prices = [float(v['price']) for v in vs] or [0]
            imgs = [m for m in p['media']['nodes'] if m['mediaContentType'] == 'IMAGE']
            w.writerow([p['id'], p['legacyResourceId'], p['handle'], p['title'], p['status'], p['in_stock_label'],
                        p['available'], p['ships_tag'], p['vendor'], p['productType'],
                        (p['category'] or {}).get('fullName', ''), ', '.join(p['tags']), p['totalInventory'],
                        p['variantsCount']['count'],
                        ' | '.join(f"{o['name']}: {', '.join(o['values'])}" for o in p['options']),
                        min(prices), max(prices), ', '.join(c['handle'] for c in p['collections']['nodes']),
                        len(imgs), sum(1 for m in imgs if not m['alt']), p['seo']['title'] or '',
                        p['seo']['description'] or '', html2md(p['descriptionHtml']), p['onlineStoreUrl'] or '',
                        p['createdAt'], p['updatedAt']]
                       + [mf_text(p['mf'][k]) if k in p['mf'] else '' for k in mf_keys])

    # ---------- variants.csv
    with open(os.path.join(HERE, 'variants.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['product_id', 'handle', 'product_title', 'status', 'in_stock_label', 'variant_id', 'variant_title',
                    'sku', 'price', 'compareAtPrice', 'availableForSale', 'inventoryQuantity', 'inventoryPolicy',
                    'option1_name', 'option1_value', 'option2_name', 'option2_value', 'option3_name', 'option3_value'])
        for p in prods:
            for v in p['variants']['nodes']:
                so = v['selectedOptions'] + [{'name': '', 'value': ''}] * 3
                w.writerow([p['id'], p['handle'], p['title'], p['status'], p['in_stock_label'], v['id'], v['title'],
                            v['sku'] or '', v['price'], v['compareAtPrice'] or '', v['availableForSale'],
                            v['inventoryQuantity'], v['inventoryPolicy']]
                           + [x for o in so[:3] for x in (o['name'], o['value'])])

    # ---------- collections.csv / metafield-definitions.csv
    colls = load('coll')
    cmf = sorted({f"{m['namespace']}.{m['key']}" for c in colls for m in c['metafields']['nodes']})
    with open(os.path.join(HERE, 'collections.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['id', 'handle', 'title', 'products_count', 'templateSuffix', 'sortOrder', 'seo_title',
                    'seo_description', 'description_text', 'updatedAt'] + cmf)
        for c in colls:
            m = {f"{x['namespace']}.{x['key']}": x for x in c['metafields']['nodes']}
            w.writerow([c['id'], c['handle'], c['title'], c['productsCount']['count'], c['templateSuffix'] or '',
                        c['sortOrder'], c['seo']['title'] or '', c['seo']['description'] or '',
                        html2md(c['descriptionHtml']), c['updatedAt']] + [mf_text(m[k]) if k in m else '' for k in cmf])
    defs = []
    for f in sorted(glob.glob(os.path.join(R, 'defs', '*.json'))):
        for owner, blk in json.load(open(f))['data'].items():
            o = {'p1': 'PRODUCT', 'p2': 'PRODUCT', 'variant': 'PRODUCTVARIANT', 'collection': 'COLLECTION'}[owner]
            defs += [dict(d, owner=o) for d in blk['nodes']]
    def_keys = {f"{d['namespace']}.{d['key']}" for d in defs if d['owner'] == 'PRODUCT'}
    with open(os.path.join(HERE, 'metafield-definitions.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['owner', 'namespace.key', 'name', 'type', 'metafieldsCount', 'pinnedPosition', 'storefront', 'description'])
        for d in defs:
            w.writerow([d['owner'], f"{d['namespace']}.{d['key']}", d['name'], d['type']['name'], d['metafieldsCount'],
                        d.get('pinnedPosition') or '', (d.get('access') or {}).get('storefront', ''), d['description']])

    # ---------- products-in-stock.md
    ins = [p for p in prods if p['in_stock_label']]
    E = '_(trống)_'
    md = [f'# Sản phẩm "Currently In Stock" — 72hours.ca\n',
          'Quy tắc (giống theme `snippets/product-grid-item.liquid`): sản phẩm có ít nhất 1 variant availableForSale '
          'VÀ không có tag bắt đầu bằng "Ships in". Store không có tag "in stock".\n',
          f'Tổng: **{len(ins)}** sản phẩm. Theo status: ' +
          ', '.join(f'{k} {v}' for k, v in Counter(p['status'] for p in ins).most_common()) + '.\n',
          'Metafield của app review/quảng cáo (' + ', '.join(sorted(SKIP_NS)) + ') không đưa vào đây; dữ liệu gốc ở `audit/raw/`.\n',
          'Giá trị file/metaobject reference đang để dạng GID, chưa resolve.\n']
    for p in ins:
        vs = p['variants']['nodes']
        md.append(f"\n---\n\n## {p['title']}\n")
        md.append('| Field | Value |\n|---|---|')
        for k, v in [('Handle', p['handle']), ('Status', p['status']), ('Vendor', p['vendor'] or E),
                     ('Product type', p['productType'] or E), ('Category', (p['category'] or {}).get('fullName') or E),
                     ('Tổng tồn kho', p['totalInventory']), ('URL', p['onlineStoreUrl'] or E),
                     ('Tags', ', '.join(p['tags']) or E),
                     ('Collections', ', '.join(c['handle'] for c in p['collections']['nodes']) or E)]:
            md.append(f'| {k} | {cell(v)} |')
        md.append('\n### Mô tả\n')
        md.append(html2md(p['descriptionHtml']) or E)
        for k, label in MAIN_KEYS:
            md.append(f'\n### {label}\n')
            m = p['mf'].get(k)
            if not m: md.append(E)
            elif k == 'pricing.bulk_discount': md.append(bulk_table(m['value']))
            else: md.append(mf_text(m))
        md.append('\n### Variants\n')
        md.append('| Variant | SKU | Giá | Giá so sánh | Còn bán | Tồn | Options |\n|---|---|---|---|---|---|---|')
        for v in vs:
            md.append(f"| {cell(v['title'])} | {cell(v['sku'] or E)} | {v['price']} | {v['compareAtPrice'] or ''} | "
                      f"{'có' if v['availableForSale'] else 'không'} | {v['inventoryQuantity']} | "
                      f"{cell('; '.join(o['name'] + ': ' + o['value'] for o in v['selectedOptions']))} |")
        md.append('\n### Options\n')
        md.append('\n'.join(f"- **{o['name']}**: {', '.join(o['values'])}" for o in p['options']) or E)
        md.append('\n### SEO\n')
        md.append(f"- Title: {p['seo']['title'] or E}\n- Description: {p['seo']['description'] or E}")
        rest = [k for k in sorted(p['mf']) if k not in dict(MAIN_KEYS) and k.split('.')[0] not in SKIP_NS]
        md.append('\n### Metafield khác\n')
        if rest:
            md.append('| namespace.key | type | value |\n|---|---|---|')
            for k in rest:
                m = p['mf'][k]; val = mf_text(m)
                md.append(f"| {k}{'' if k in def_keys else ' ⚠️ không có definition'} | {m['type']} | {cell(val[:1500])}{'…' if len(val) > 1500 else ''} |")
        else: md.append(E)
        imgs = [m for m in p['media']['nodes'] if m['mediaContentType'] == 'IMAGE']
        md.append(f"\n### Ảnh ({len(imgs)}{'+' if len(p['media']['nodes']) == 20 else ''})\n")
        md.append('\n'.join(f"- {(m.get('image') or {}).get('url', '')} — alt: {m['alt'] or E}" for m in imgs) or E)
    open(os.path.join(HERE, 'products-in-stock.md'), 'w').write('\n'.join(md) + '\n')

    # ---------- summary.md
    def fill(group, keys):
        n = len(group) or 1
        return [(k, sum(1 for p in group if k in p['mf'] and p['mf'][k]['value'].strip()), n) for k in keys]
    opt = Counter(o['name'] for p in prods for o in p['options'] if o['name'] != 'Title')
    opt_in = Counter(o['name'] for p in ins for o in p['options'] if o['name'] != 'Title')
    norm = defaultdict(list)
    for name in opt: norm[re.sub(r'[^a-z]', '', name.lower().replace('colour', 'color'))].append(name)
    s = ['# Tóm tắt crawl sản phẩm 72hours.ca\n',
         f'- Tổng sản phẩm: {len(prods)} — ' + ', '.join(f'{k} {v}' for k, v in Counter(p["status"] for p in prods).most_common()),
         f'- "Currently In Stock" (available và không có tag "Ships in…"): {len(ins)} — ' +
         ', '.join(f'{k} {v}' for k, v in Counter(p["status"] for p in ins).most_common()),
         f'- Có tag "Ships in…": {sum(1 for p in prods if p["ships_tag"])}; không còn variant nào bán được: {sum(1 for p in prods if not p["available"])}',
         f'- Variant: {sum(len(p["variants"]["nodes"]) for p in prods)} (in-stock: {sum(len(p["variants"]["nodes"]) for p in ins)})',
         f'- Sản phẩm chỉ có 1 variant mặc định ("Default Title"): {sum(1 for p in prods if [o["name"] for o in p["options"]] == ["Title"])}',
         f'- Collections: {len(colls)}; metafield definitions: product {sum(d["owner"]=="PRODUCT" for d in defs)}, variant {sum(d["owner"]=="PRODUCTVARIANT" for d in defs)}, collection {sum(d["owner"]=="COLLECTION" for d in defs)}',
         f'- Metafield key khác nhau trên sản phẩm: {len({k for p in prods for k in p["mf"]})}; trong đó không có definition: {len({k for p in prods for k in p["mf"]} - def_keys)}',
         '\n## Tên option (toàn store / in-stock)\n', '| Option | Toàn store | In-stock |', '|---|---|---|']
    s += [f'| {k} | {v} | {opt_in.get(k, 0)} |' for k, v in opt.most_common(40)]
    s += ['\n## Tên option trùng nghĩa nhưng viết khác\n']
    s += [f'- {" / ".join(f"`{n}` ({opt[n]})" for n in sorted(v, key=lambda n: -opt[n]))}' for v in norm.values() if len(v) > 1] or ['_(không có)_']
    s += ['\n## Tỷ lệ có dữ liệu của metafield (in-stock / active / toàn store)\n',
          '| namespace.key | có definition | In-stock | Active | Toàn store |', '|---|---|---|---|---|']
    act = [p for p in prods if p['status'] == 'ACTIVE']
    allk = Counter(k for p in prods for k in p['mf'] if k.split('.')[0] not in SKIP_NS)
    for k, _ in allk.most_common():
        a, b, c = fill(ins, [k])[0], fill(act, [k])[0], fill(prods, [k])[0]
        s.append(f'| {k} | {"có" if k in def_keys else "KHÔNG"} | {a[1]}/{a[2]} ({100*a[1]//a[2]}%) | {b[1]}/{b[2]} ({100*b[1]//b[2]}%) | {c[1]}/{c[2]} |')
    s += ['\n## Trường cơ bản bị trống (in-stock)\n']
    for label, fn in [('Mô tả trống', lambda p: not html2md(p['descriptionHtml'])),
                      ('SEO title trống', lambda p: not p['seo']['title']),
                      ('SEO description trống', lambda p: not p['seo']['description']),
                      ('Chưa có Category (taxonomy)', lambda p: not p['category']),
                      ('Product type trống', lambda p: not p['productType']),
                      ('Có ảnh thiếu alt', lambda p: any(not m['alt'] for m in p['media']['nodes'] if m['mediaContentType'] == 'IMAGE')),
                      ('Variant thiếu SKU', lambda p: any(not v['sku'] for v in p['variants']['nodes']))]:
        s.append(f'- {label}: {sum(1 for p in ins if fn(p))}/{len(ins)}')
    open(os.path.join(HERE, 'summary.md'), 'w').write('\n'.join(s) + '\n')
    print('products', len(prods), 'in_stock', len(ins), 'mf_cols', len(mf_keys), 'collections', len(colls), 'defs', len(defs))


if __name__ == '__main__':
    main()
