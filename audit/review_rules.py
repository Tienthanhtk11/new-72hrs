#!/usr/bin/env python3
"""Layer (a) of the product audit: rule checks on crawled data (no API calls).

Reads raw/ via build.py helpers. Writes:
  review/rules-issues.csv   one row per issue (all in-stock products, status column)
  review/batches/batch-NN.md  compact per-product text for the semantic review (ACTIVE in-stock only)
Run: python3 -I review_rules.py
"""
import csv, hashlib, json, os, re, sys
from collections import defaultdict
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402  (same folder; loads raw pages and html->md)

HERE = build.HERE
OUT = os.path.join(HERE, 'review')

# dimension -> regex capturing the number; values compared after normalising
NUM = r'(\d+(?:\.\d+)?)'
DIMS = {
    'people': [NUM + r'\s*-?\s*(?:person|people|persons)\b', r'\bfor\s+' + NUM + r'\s+(?:person|people|adults?)\b'],
    'days': [NUM + r'\s*-?\s*days?\b'],
    'hours': [NUM + r'\s*-?\s*(?:hours?|hrs?)\b(?!\s*\.ca)'],
    'years': [NUM + r'\s*-?\s*(?:years?|yrs?)\b'],
    'servings': [NUM + r'\s*-?\s*servings?\b'],
    'calories': [NUM.replace(r'\d+', r'\d[\d,]*') + r'\s*-?\s*(?:calories?|kcal|cal)\b'],
    'mil': [NUM + r'\s*-?\s*mil\b'],
    'ml': [NUM + r'\s*-?\s*ml\b'],
    'litre': [NUM + r'\s*-?\s*(?:l|litres?|liters?)\b'],
    'gallon': [NUM + r'\s*-?\s*(?:gallons?|gal)\b'],
    'pack': [r'pack\s+of\s+' + NUM, NUM + r'\s*-?\s*(?:pack|pk|pcs|pieces|count|ct)\b', r'bundle\s+of\s+' + NUM, r'box\s+of\s+' + NUM, r'case\s+of\s+' + NUM],
    'cc': [NUM + r'\s*-?\s*cc\b'],
}
WORDNUM = {'one': '1', 'two': '2', 'three': '3', 'four': '4', 'five': '5', 'six': '6', 'seven': '7', 'eight': '8',
           'nine': '9', 'ten': '10', 'twelve': '12', 'twenty': '20'}


def norm_text(s):
    s = (s or '').lower().replace('‑', '-').replace('–', '-')
    return re.sub(r'\b(' + '|'.join(WORDNUM) + r')\b', lambda m: WORDNUM[m.group(1)], s)


def values(text, dim):
    t = norm_text(text)
    out = set()
    for rx in DIMS[dim]:
        for m in re.finditer(rx, t):
            v = m.group(1).replace(',', '')
            out.add(str(float(v)).rstrip('0').rstrip('.'))
    return out


class TagCheck(HTMLParser):
    VOID = {'br', 'img', 'hr', 'input', 'meta', 'link', 'source', 'col', 'wbr', 'area', 'embed', 'param', 'track'}
    CHECK = {'p', 'div', 'ul', 'ol', 'li', 'table', 'tr', 'td', 'th', 'strong', 'b', 'em', 'span', 'a', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6'}
    def __init__(self):
        super().__init__(); self.c = defaultdict(int)
    def handle_starttag(self, t, a):
        if t in self.CHECK: self.c[t] += 1
    def handle_endtag(self, t):
        if t in self.CHECK: self.c[t] -= 1


def html_problems(h):
    if not h: return []
    p = TagCheck(); p.feed(h)
    bad = [f'<{t}> {"thiếu đóng" if n > 0 else "đóng thừa"} {abs(n)}' for t, n in p.c.items() if n and t not in ('li', 'p', 'td', 'th', 'tr')]
    return bad


def main():
    os.makedirs(os.path.join(OUT, 'batches'), exist_ok=True)
    p1 = {p['id']: p for p in build.load('p1')}
    p2 = {p['id']: p for p in build.load('p2')}
    prods, handle_status = [], {}
    for pid, p in p1.items():
        q = p2[pid]
        p['descriptionHtml'] = q['descriptionHtml']
        p['mf'] = {f"{m['namespace']}.{m['key']}": m for m in q['metafields']['nodes']}
        handle_status[p['handle']] = p['status']
        avail = any(v['availableForSale'] for v in p['variants']['nodes'])
        ships = any(t.strip().lower().startswith('ships in') for t in p['tags'])
        if avail and not ships:
            prods.append(p)
    issues = []

    def add(p, field, sev, kind, issue, evidence='', fix=''):
        issues.append({'status': p['status'], 'handle': p['handle'], 'title': p['title'], 'field': field,
                       'severity': sev, 'type': kind, 'issue': issue, 'evidence': evidence[:400], 'suggested_fix': fix})

    mft = lambda p, k: build.mf_text(p['mf'][k]) if k in p['mf'] and p['mf'][k]['value'].strip() else ''

    # duplicate descriptions across products
    by_hash = defaultdict(list)
    for p in prods:
        d = re.sub(r'\W+', ' ', build.html2md(p['descriptionHtml']).lower()).strip()
        if len(d) > 80: by_hash[hashlib.md5(d.encode()).hexdigest()].append(p)

    for p in prods:
        desc = build.html2md(p['descriptionHtml'])
        fields = {
            'description': desc,
            'key_features': mft(p, 'my_fields.key_features'),
            'brief_title': mft(p, 'my_fields.brief_title'),
            'overview_text': mft(p, 'my_fields.overview_text'),
            'seo_title': p['seo']['title'] or '',
            'seo_description': p['seo']['description'] or '',
            'global.description_tag': mft(p, 'global.description_tag'),
            'variant_options': ' ; '.join(v['title'] for v in p['variants']['nodes'] if v['title'] != 'Default Title'),
        }
        title = p['title']
        multi_variant = len(p['variants']['nodes']) > 1

        # 1) numeric/spec mismatch: title value vs other fields
        for dim in DIMS:
            tv = values(title, dim)
            if not tv: continue
            for fname, text in fields.items():
                if not text or fname == 'variant_options': continue
                fv = values(text, dim)
                if fv and not (fv & tv):
                    sev = 'high' if dim in ('people', 'days', 'pack', 'years', 'servings', 'calories') and fname in ('description', 'key_features', 'brief_title', 'seo_title') else 'medium'
                    if multi_variant: sev = 'low'
                    if dim in ('servings', 'calories', 'pack', 'hours', 'days') and max(map(float, fv)) < max(map(float, tv)):
                        sev = 'low'  # likely per-pouch / per-bar / per-day numbers, not a contradiction  # variants legitimately differ (e.g. 2/4/6 person options)
                    add(p, fname, sev, f'spec_mismatch:{dim}',
                        f'Tên ghi {dim}={"/".join(sorted(tv))} nhưng {fname} ghi {"/".join(sorted(fv))}',
                        evidence=_snip(text, dim), fix=f'Kiểm tra và thống nhất {dim} giữa tên và {fname}')
        # key_features vs description numeric conflicts (no title value needed)
        kf, dsc = fields['key_features'], fields['description']
        if kf and dsc:
            for dim in ('people', 'days', 'years', 'servings', 'calories', 'pack'):
                a, b = values(kf, dim), values(dsc, dim)
                if a and b and not (a & b) and not values(title, dim):
                    add(p, 'key_features', 'medium', f'spec_mismatch:{dim}',
                        f'key_features ghi {dim}={"/".join(sorted(a))}, mô tả ghi {"/".join(sorted(b))}',
                        evidence=_snip(kf, dim), fix='Thống nhất số liệu giữa key features và mô tả')

        # 2) shelf-life metafield vs text
        sl = mft(p, 'custom.shelf_life_years')
        if sl:
            y = values(desc + ' ' + kf, 'years')
            if y and sl.strip() not in y:
                add(p, 'custom.shelf_life_years', 'high', 'spec_mismatch:shelf_life', f'shelf_life_years={sl} nhưng text ghi {"/".join(sorted(y))} năm')

        # 3) missing key fields
        if not desc: add(p, 'description', 'high', 'missing', 'Mô tả trống', fix='Viết mô tả')
        elif len(desc) < 150: add(p, 'description', 'medium', 'thin_content', f'Mô tả quá ngắn ({len(desc)} ký tự)', evidence=desc[:200])
        if not kf: add(p, 'my_fields.key_features', 'medium', 'missing', 'Thiếu key features')
        if not p['seo']['description'] and not fields['global.description_tag']: add(p, 'seo.description', 'low', 'missing', 'Thiếu SEO description')
        if not p['productType']: add(p, 'productType', 'low', 'missing', 'Thiếu product type')
        if not p['category']: add(p, 'category', 'low', 'missing', 'Chưa gán Shopify Category (taxonomy) — cần cho filter chuẩn')
        imgs = [m for m in p['media']['nodes'] if m['mediaContentType'] == 'IMAGE']
        if not imgs: add(p, 'images', 'high', 'missing', 'Không có ảnh')
        noalt = sum(1 for m in imgs if not m['alt'])
        if noalt: add(p, 'images.alt', 'low', 'missing', f'{noalt}/{len(imgs)} ảnh thiếu alt')
        zero = [v['title'] for v in p['variants']['nodes'] if float(v['price']) == 0 and v['availableForSale']]
        gift = 'gift_products_hide' in p['tags'] or 'free gift' in title.lower()
        if zero and not gift:
            add(p, 'variants.price', 'medium', 'price', f'{len(zero)} variant giá $0.00 đang bán được (có thể là SP "request pricing"/báo giá — nếu vậy nên quản lý bằng metafield, không để giá 0 cho mua được)',
                evidence=', '.join(zero[:5]), fix='Đặt giá, hoặc chuyển sang luồng báo giá và chặn add-to-cart')
        for dim in DIMS:  # handle (URL) says a different spec than title: usually product was re-purposed
            hv, tv = values(re.sub(r'(\d)-(\d)', r'\1.\2', p['handle']).replace('-', ' '), dim), values(title, dim)
            if hv and tv and not (hv & tv):
                add(p, 'handle', 'medium', 'handle_mismatch', f'URL/handle ghi {dim}={"/".join(sorted(hv))}, tên ghi {"/".join(sorted(tv))} — có thể SP bị dùng lại cho sản phẩm khác',
                    evidence=p['handle'], fix='Kiểm tra; nếu đổi handle thì tạo URL redirect')
        noskus = [v['title'] for v in p['variants']['nodes'] if not v['sku']]
        if noskus: add(p, 'variants.sku', 'medium', 'missing', f'{len(noskus)} variant thiếu SKU', evidence=', '.join(noskus[:5]))
        if kf and re.search(r'<(li|ul|p)\b', p['mf']['my_fields.key_features']['value'], re.I):
            add(p, 'my_fields.key_features', 'low', 'format', 'key_features lưu HTML thay vì text thuần (format không đồng nhất giữa sản phẩm)')

        # 4) options naming
        for o in p['options']:
            n = o['name']
            if n != 'Title' and (n != n.strip() or n.endswith(':') or re.match(r'^\d+\.', n) or n.lower().startswith('choose') or n != n[:1].upper() + n[1:]
                                 or n in ('Colour', 'Colours', 'Pack of', 'Pack Of', 'Package')):
                add(p, 'options', 'low', 'option_naming', f'Tên option không chuẩn: "{n}"', evidence=', '.join(o['values'][:6]),
                    fix='Chuẩn hoá: Size / Color / Pack Size / Number of People')

        # 5) links: US site / other products / http
        h = p['descriptionHtml'] or ''
        dead = []
        for m in re.finditer(r'href=["\']([^"\']+)', h):
            u = m.group(1)
            if re.search(r'72hours\.com\b', u): add(p, 'description', 'medium', 'link', 'Link sang site 72hours.com (US) trong mô tả', evidence=u)
            elif u.startswith('http://'): add(p, 'description', 'low', 'link', 'Link http (không https)', evidence=u)
            mm = re.search(r'/products/([^/?#"\']+)', u)
            if mm and mm.group(1) != p['handle']:
                st = handle_status.get(mm.group(1))
                if st is None: dead.append(mm.group(1) + ' (không tồn tại)')
                elif st != 'ACTIVE': dead.append(f'{mm.group(1)} ({st})')
        if dead:
            add(p, 'description', 'medium', 'link', f'{len(dead)} link tới sản phẩm không tồn tại / không active (khách bấm sẽ ra 404)',
                evidence=', '.join(sorted(set(dead))[:8]), fix='Sửa hoặc bỏ link')
        for b in html_problems(h): add(p, 'description', 'low', 'html', f'HTML lỗi: {b}')
        if re.search(r'<(script|iframe|style)\b', h, re.I): add(p, 'description', 'low', 'html', 'Mô tả chứa script/iframe/style')
        if re.search(r'\bstyle=["\'][^"\']*(font-family|font-size|color)', h, re.I):
            add(p, 'description', 'low', 'format', 'Mô tả có inline style (font/màu) — copy từ Word/web khác')

        # 6) bulk pricing
        bd = p['mf'].get('pricing.bulk_discount')
        tagged = any(t in ('bulkdisc', 'gridisc') for t in p['tags'])
        if bd:
            try:
                rows = json.loads(bd['value'])
                prices = [float(v['price']) for v in p['variants']['nodes']]
                qty = [r.get('qtyBreakpoint') for r in rows]
                pr = [r.get('priceAfterDiscount', r.get('bulkPrice')) for r in rows]
                if qty != sorted(qty): add(p, 'pricing.bulk_discount', 'high', 'bulk_pricing', 'Bậc số lượng không tăng dần', evidence=bd['value'])
                if any(a is not None and b is not None and b > a for a, b in zip(pr, pr[1:])):
                    add(p, 'pricing.bulk_discount', 'high', 'bulk_pricing', 'Giá bậc sau cao hơn bậc trước', evidence=bd['value'])
                if pr and pr[0] is not None and prices and qty and qty[0] == 1 and abs(pr[0] - min(prices)) > 0.01 and abs(pr[0] - max(prices)) > 0.01:
                    add(p, 'pricing.bulk_discount', 'high', 'bulk_pricing', f'Giá bậc 1 ({pr[0]}) khác giá variant ({min(prices)}–{max(prices)})', evidence=bd['value'], fix='Cập nhật bulk_discount theo giá hiện tại')
                if pr and prices and any(x is not None and x > max(prices) + 0.01 for x in pr):
                    add(p, 'pricing.bulk_discount', 'high', 'bulk_pricing', 'Giá bulk cao hơn giá bán lẻ', evidence=bd['value'])
            except Exception as e:
                add(p, 'pricing.bulk_discount', 'high', 'bulk_pricing', f'JSON không đọc được: {e}', evidence=bd['value'])
            if not tagged: add(p, 'tags', 'medium', 'bulk_pricing', 'Có bulk_discount nhưng không có tag bulkdisc/gridisc → theme không hiện bảng giá sỉ')
        elif tagged:
            add(p, 'pricing.bulk_discount', 'medium', 'bulk_pricing', 'Có tag bulkdisc/gridisc nhưng không có metafield bulk_discount')

        # 7) title hygiene
        if title != title.strip() or '  ' in title: add(p, 'title', 'low', 'format', 'Tên có khoảng trắng thừa', evidence=repr(title))
        if re.search(r'\b(copy|test|duplicate|old)\b', title, re.I): add(p, 'title', 'medium', 'format', 'Tên có chữ copy/test/old', evidence=title)

    for grp in by_hash.values():
        if len({p['title'] for p in grp}) > 1:
            for p in grp:
                others = [q['handle'] for q in grp if q is not p]
                add(p, 'description', 'medium', 'duplicate_description', f'Mô tả giống hệt {len(others)} sản phẩm khác', evidence=', '.join(others[:5]), fix='Viết mô tả riêng hoặc kiểm tra copy-paste')

    with open(os.path.join(OUT, 'rules-issues.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(issues[0].keys()) + ['source'])
        w.writeheader()
        for i in issues: w.writerow(dict(i, source='rule'))

    # batches for semantic review: ACTIVE in-stock, ~25 products each
    act = sorted([p for p in prods if p['status'] == 'ACTIVE'], key=lambda p: p['handle'])
    B = 25
    for n in range(0, len(act), B):
        lines = []
        for p in act[n:n + B]:
            vs = p['variants']['nodes']
            desc = build.html2md(p['descriptionHtml'])
            lines += [f"=== PRODUCT handle: {p['handle']}", f"TITLE: {p['title']}",
                      f"TYPE: {p['productType']} | VENDOR: {p['vendor']} | CATEGORY: {(p['category'] or {}).get('fullName', '')}",
                      'OPTIONS: ' + ' | '.join(f"{o['name']}: {', '.join(o['values'])}" for o in p['options']),
                      'VARIANTS: ' + ' ; '.join(f"{v['title']} ${v['price']}" for v in vs[:30]),
                      f"SEO_TITLE: {p['seo']['title'] or ''}", f"SEO_DESCRIPTION: {p['seo']['description'] or mft(p, 'global.description_tag')}",
                      f"BRIEF_TITLE: {mft(p, 'my_fields.brief_title')}", f"OVERVIEW_TEXT: {mft(p, 'my_fields.overview_text')[:1500]}",
                      f"KEY_FEATURES:\n{mft(p, 'my_fields.key_features')[:2500]}",
                      f"TYPE_OF_KIT: {mft(p, 'my_fields.type_of_kit')} | PEOPLE_TAG: {mft(p, 'people_tag.people')} | KITS_PEOPLE: {mft(p, 'kits.people')} | COLOUR: {mft(p, 'colour_tag.colour')} | SIZE: {mft(p, 'custom.size')}",
                      f"SPEC_TABLE: {mft(p, 'my_fields.spec_table')[:1500]}",
                      f"DESCRIPTION:\n{desc[:6000]}{' …[cắt]' if len(desc) > 6000 else ''}", '']
        open(os.path.join(OUT, 'batches', f'batch-{n // B + 1:02d}.md'), 'w').write('\n'.join(lines))
    print('in-stock', len(prods), 'active', len(act), 'rule issues', len(issues), 'batches', (len(act) + B - 1) // B)


def _snip(text, dim):
    t = norm_text(text)
    for rx in DIMS[dim]:
        m = re.search(rx, t)
        if m:
            s = max(0, m.start() - 60)
            return '…' + text[s:m.end() + 60].replace('\n', ' ') + '…'
    return text[:150]


if __name__ == '__main__':
    main()
