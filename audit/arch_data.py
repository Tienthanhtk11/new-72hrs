#!/usr/bin/env python3
"""Data tables for architecture.md (read-only: crawled raw/ + theme code in ../old-code).

Writes audit/arch/*.md table fragments and audit/breadcrumb-proposal.csv.
"""
import csv, glob, json, os, re
from collections import Counter, defaultdict

import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import build  # noqa: E402

HERE = build.HERE
THEME = os.path.join(os.path.dirname(HERE), 'old-code')
OUT = os.path.join(HERE, 'arch')
os.makedirs(OUT, exist_ok=True)

# ---------- load
p1 = {p['id']: p for p in build.load('p1')}
for p in build.load('p2'):
    p1[p['id']]['mf'] = {f"{m['namespace']}.{m['key']}": m for m in p['metafields']['nodes']}
for p in build.load('tpl'):
    p1[p['id']]['templateSuffix'] = p['templateSuffix'] or ''
prods = list(p1.values())
for p in prods:
    p['in_stock'] = any(v['availableForSale'] for v in p['variants']['nodes']) and not any(t.lower().startswith('ships in') for t in p['tags'])
act = [p for p in prods if p['status'] == 'ACTIVE']
colls = {c['handle']: c for c in build.load('coll')}
defs = {}
for f in glob.glob(os.path.join(HERE, 'raw', 'defs', '*.json')):
    for owner, blk in json.load(open(f))['data'].items():
        if owner in ('p1', 'p2'):
            for d in blk['nodes']: defs[f"{d['namespace']}.{d['key']}"] = d
menus = {m['handle']: m for m in json.load(open(os.path.join(HERE, 'raw', 'menus', 'menus.json')))['data']['menus']['nodes']}

theme_text = {}
for f in glob.glob(os.path.join(THEME, '**', '*.*'), recursive=True):
    if f.endswith(('.liquid', '.json', '.js')):
        theme_text[os.path.relpath(f, THEME)] = open(f, errors='ignore').read()
storefront_filters = set()
for f in glob.glob(os.path.join(HERE, 'raw', 'storefront', '*.html')):
    storefront_filters |= set(re.findall(r'name="filter\.p\.m\.([\w-]+\.[\w-]+)"', open(f, errors='ignore').read()))


def theme_refs(k):
    ns, key = k.split('.', 1)
    pat = re.compile(r'metafields\s*(?:\.\s*' + re.escape(ns) + r'|\[\s*[\'"]' + re.escape(ns) + r'[\'"]\s*\])\s*(?:\.\s*' + re.escape(key) + r'\b|\[\s*[\'"]' + re.escape(key) + r'[\'"]\s*\])')
    return [f for f, t in theme_text.items() if pat.search(t) or f'{ns}.{key}' in t and f.endswith('.json')]


# ---------- 1) metafields: rules (first match wins) -> (action, target, note)
RULES = [
    (r'^(okendo|stamped)\.', 'GIỮ (app)', '—', 'Do app review quản lý; theme đang dùng. Chọn 1 app review, gỡ app còn lại rồi xoá namespace của nó'),
    (r'^(yotpo|yotpo_reviews|spr)\.', 'XOÁ', '—', 'App review cũ (Yotpo / Shopify Product Reviews đã ngừng)'),
    (r'^reviews\.', 'GIỮ', 'reviews.rating / reviews.rating_count', 'Metafield chuẩn Shopify, app review ghi vào'),
    (r'^(schemaapp|msft_bingads|mc-facebook|google|mm-google-shopping)\.', 'GIỮ (app)', '—', 'App feed/SEO quản lý. Kiểm tra app còn cài; nếu đã gỡ thì xoá'),
    (r'^shopify--discovery', 'GIỮ', 'như cũ', 'Search & Discovery: related/complementary products, search boost'),
    (r'^shopify\.', 'GIỮ', 'như cũ (category metafield)', 'Dùng làm filter chuẩn theo Shopify Category'),
    (r'^global\.(title_tag|description_tag)$', 'GIỮ', 'SEO title / SEO description', 'Đây chính là ô SEO trong admin'),
    (r'^ultraseo\.', 'XOÁ', 'SEO title/description', 'App SEO cũ. Chép giá trị vào ô SEO nếu ô SEO đang trống, rồi xoá'),
    (r'^custom\.product_meta_description$', 'GỘP', 'SEO description', 'Trùng chức năng với SEO description'),
    (r'^my_fields\.key_features$', 'ĐỔI', 'custom.key_features · list.single_line_text_field', 'Đang lưu HTML <ul>/<li> lẫn text thường → tách thành list, mỗi dòng 1 feature'),
    (r'^my_fields\.(brief_title|overview_text)$', 'ĐỔI', 'custom.short_feature_title · single_line / custom.short_feature · multi_line', 'Short feature'),
    (r'^(people_tag\.people|kits\.people|my_fields\.people_tag|my_fields\.people|people\.people)$', 'GỘP', 'custom.people_capacity · number_integer (filter)', '5 field cùng nghĩa "số người"'),
    (r'^(colour_tag\.colour|peers\.colours?|peersz\.color|my_fields\.colour_variants)$', 'GỘP', 'shopify.color-pattern (filter) + option Color', 'Màu: dùng category metafield chuẩn + option variant'),
    (r'^(kits\.type|kits\.type_1|my_fields\.type_of_kit|custom\.type_of_kit)$', 'GỘP', 'custom.kit_type · single_line + choices (filter)', '4 field cùng nghĩa "loại kit"'),
    (r'^custom\.(csa_type|province|first_aid_kit_type)$', 'GIỮ', 'thêm validation choices', 'Filter first aid'),
    (r'^custom\.size$', 'ĐỔI', 'custom.workplace_size · single_line + choices (filter)', 'Đang trộn "2-10 workers" với Small/Medium/Large'),
    (r'^custom\.thickness$', 'ĐỔI', 'custom.thickness_mil · number_decimal (filter)', 'Giá trị "5.0 Mil" → 5.0'),
    (r'^pricing\.bulk_discount$', 'GIỮ', 'pricing.bulk_discount · json (đã có schema)', 'Nguồn duy nhất cho bulk pricing; bỏ phụ thuộc tag bulkdisc/gridisc'),
    (r'^bundled_discount\.five_off$', 'GIỮ', 'như cũ', 'Berkey bundle 5%'),
    (r'^custom\.(default_breadcrumb_collection|custom_breadcrumb_collection)$', 'GỘP', 'custom.primary_collection · collection_reference', 'Breadcrumb'),
    (r'^(product|Product|prodcut|products)\.(prod-description|prod-descriptioin|description|specifications?|prod-specifications|what-included|reviews)$', 'GỘP', 'custom.specifications · rich_text / custom.whats_included · rich_text', 'Namespace viết sai/hoa-thường lẫn lộn; theme đọc nhiều tên khác nhau'),
    (r'^my_fields\.(spec_table)$', 'ĐỔI', 'custom.spec_table · json (có schema)', 'Bảng thông số; nhiều SP copy sai từ SP khác'),
    (r'^my_fields\.(specs_text|further_details|description_tabs)$', 'XEM XÉT', 'custom.* hoặc bỏ', 'Nội dung tab mô tả; quyết định khi làm template mới'),
    (r'^my_fields\.(overview_image|overview_image_mobile|included_image.*|specs_image.*|features_image.*|features_imgtxt_.*|hero_img_mobile|overview_video.*|print_spec|food_specs|product_feature)$', 'GỘP', 'custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video)', '~30 key ảnh/text đánh số 1..8 → 1 danh sách block'),
    (r'^custom\.(choose_button|multiple_choice_button|deluxe_multi_choices|multiple_size)$', 'GỘP', 'custom.product_group · metaobject_reference (nhóm SP anh em) hoặc Combined Listings', 'Nút chọn sang SP khác (2/4/6 người, màu)'),
    (r'^peers\.size$', 'GỘP', 'custom.product_group', 'Danh sách SP anh em theo size'),
    (r'^custom\.(product_faq|download_content_list|shelf_life_years|best_before|production_date|additional_discount_text|buy_it_with)$', 'GIỮ', 'như cũ (thêm validation)', ''),
    (r'^seo\.(hreflang-url_suffix)$', 'GIỮ', 'như cũ', 'Hreflang .ca/.com'),
    (r'^seo\.(lang|language)$', 'XOÁ', 'seo.hreflang-url_suffix', 'Trùng'),
]


def decide(k, refs):
    for rx, a, t, n in RULES:
        if re.search(rx, k): return a, t, n
    if refs: return 'XEM XÉT', '?', 'Theme có dùng nhưng chưa rõ mục đích'
    return 'XOÁ', '—', 'Không có definition/không thấy theme dùng' if k not in defs else 'Có definition nhưng theme không dùng'


cnt_all, cnt_act = Counter(), Counter()
types = {}
for p in prods:
    for k, m in p['mf'].items():
        cnt_all[k] += 1; types[k] = m['type']
        if p['status'] == 'ACTIVE': cnt_act[k] += 1
for k, d in defs.items(): types.setdefault(k, d['type']['name'])
rows = []
for k in sorted(set(cnt_all) | set(defs), key=lambda k: (-cnt_all[k], k)):
    refs = theme_refs(k)
    a, t, n = decide(k, refs)
    used = []
    if refs: used.append(f'theme ({len(refs)} file)')
    if k in storefront_filters: used.append('filter')
    rows.append((k, 'có' if k in defs else '**không**', types.get(k, ''), cnt_all[k], cnt_act[k], ', '.join(used) or '—', a, t, n))
act_counter = Counter(r[6] for r in rows)
with open(os.path.join(OUT, 'metafields.md'), 'w') as f:
    f.write(f"Tổng {len(rows)} key (có dữ liệu hoặc có definition). Đề xuất: " + ', '.join(f'{k} {v}' for k, v in act_counter.most_common()) + '.\n\n')
    f.write('| namespace.key | definition | type | SP có giá trị | trong đó active | đang dùng bởi | đề xuất | đích | ghi chú |\n|---|---|---|---|---|---|---|---|---|\n')
    for r in rows: f.write('| ' + ' | '.join(str(x).replace('|', '/') for x in r) + ' |\n')

# ---------- 2) logic tags
TAGS = [
    ('bulkdisc / gridisc', lambda t: t in ('bulkdisc', 'gridisc'), 'bỏ — hiện bảng khi có pricing.bulk_discount'),
    ('adisc* (adisc716…)', lambda t: t.startswith('adisc'), 'custom.additional_discount · metaobject_reference (mã/điều kiện giảm thêm)'),
    ('buy_more / bmsm', lambda t: t in ('buy_more', 'bmsm'), 'bỏ — suy ra từ pricing.bulk_discount'),
    ('bulk_qty_hide', lambda t: t == 'bulk_qty_hide', 'custom.hide_bulk_qty · boolean'),
    ('hideproduct', lambda t: t == 'hideproduct', 'custom.hide_in_listing · boolean (hoặc đưa SP ra khỏi collection)'),
    ('gift_products_hide', lambda t: t == 'gift_products_hide', 'custom.is_gift · boolean'),
    ('_label_* (nhãn thẻ SP)', lambda t: '_label_' in t, 'custom.badge · single_line + choices'),
    ('Best_Seller', lambda t: t.lower() == 'best_seller', 'custom.badge = "Best Seller"'),
    ('Approved_by*', lambda t: t.lower().startswith('approved_by'), 'custom.certifications · list.single_line + choices'),
    ('Ships in … (thời gian giao)', lambda t: t.lower().startswith('ships in'), 'custom.lead_time_days · number_integer (hoặc metaobject lead_time)'),
    ('available-in-us', lambda t: t == 'available-in-us', 'custom.available_in_us · boolean (collection đã có custom.available-in-us)'),
    ('bc-* (breadcrumb)', lambda t: t.startswith('bc-'), 'custom.primary_collection · collection_reference'),
    ('blemishedberkey / berkeypage', lambda t: t in ('blemishedberkey', 'berkeypage'), 'template riêng / custom.condition'),
    ('GallonBucket / MylarBag / totebag', lambda t: t in ('GallonBucket', 'MylarBag', 'totebag'), 'shopify Category + custom.kit_type (logic hiển thị theo category)'),
    ('productLink / choose-options / product-recommendation', lambda t: t in ('productLink', 'choose-options', 'product-recommendation'), 'custom.product_group / shopify--discovery'),
]
with open(os.path.join(OUT, 'tags.md'), 'w') as f:
    f.write('| Tag (logic trong theme) | SP có tag | trong đó active | giá trị khác nhau | metafield thay thế |\n|---|---|---|---|---|\n')
    for name, fn, target in TAGS:
        hit = [p for p in prods if any(fn(t) for t in p['tags'])]
        vals = Counter(t for p in hit for t in p['tags'] if fn(t))
        f.write(f"| {name} | {len(hit)} | {sum(p['status'] == 'ACTIVE' for p in hit)} | {len(vals)}: {', '.join(v for v, _ in vals.most_common(6))}{'…' if len(vals) > 6 else ''} | {target} |\n")
    alltags = Counter(t for p in prods for t in p['tags'])
    f.write(f"\nTổng {len(alltags)} tag khác nhau trên {len(prods)} SP; {sum(1 for t, c in alltags.items() if c == 1)} tag chỉ dùng 1 lần.\n")

# ---------- 3) filters (from storefront HTML)
with open(os.path.join(OUT, 'filters.md'), 'w') as f:
    f.write('| Collection | Filter đang hiện (param) |\n|---|---|\n')
    for fn in sorted(glob.glob(os.path.join(HERE, 'raw', 'storefront', '*.html'))):
        s = open(fn, errors='ignore').read()
        params = sorted(set(re.findall(r'name="(filter\.[\w.-]+)"', s)))
        f.write(f"| {os.path.basename(fn)[:-5]} | {', '.join(params)} |\n")

# ---------- 4) breadcrumb proposal
GENERIC = re.compile(r'^(all|frontpage|sale|.*sale.*|.*black-friday.*|.*boxing.*|.*canada-day.*|.*cyber.*|.*christmas.*|.*holiday.*|.*klaviyo.*|top-sellers.*|best-?sellers?.*|new-?arrivals?.*|.*clearance.*|.*promo.*|.*deal.*|.*gift.*|ready-to-ship.*|.*earthquake.*|.*bundle.*|.*-\d{4}$|.*featured.*|.*home-?page.*|.*recommend.*|.*google.*|.*facebook.*|.*feed.*|.*test.*|by-brand|.*-us$|available-.*)', re.I)
tree = {}  # collection handle -> parent handle, from new-menu (3 levels)
def walk(items, parent):
    for it in items:
        m = re.search(r'/collections/([^/?#]+)', it['url'] or '')
        h = m.group(1) if m else None
        if h and parent and h != parent: tree.setdefault(h, parent)
        walk(it.get('items') or [], h or parent)
walk(menus['new-menu']['items'], None)
depth = lambda h, d=0: d if h not in tree or d > 5 else depth(tree[h], d + 1)
bc_map = {}
for m in re.finditer(r'(bc-[\w-]+):([\w-]+)', open(os.path.join(THEME, 'snippets', 'breadcrumbs.liquid')).read()):
    bc_map[m.group(1).lower()] = m.group(2)
res = Counter(); out = []
for p in sorted(prods, key=lambda p: (p['status'] != 'ACTIVE', p['handle'])):
    hs = [c['handle'] for c in p['collections']['nodes']]
    cand = [h for h in hs if not GENERIC.match(h)]
    tagged = [bc_map[t.lower()] for t in p['tags'] if t.lower() in bc_map and bc_map[t.lower()] in hs]
    in_menu = [h for h in cand if h in tree or h in {v for v in tree.values()}]
    if tagged: pick, how = tagged[0], 'tag bc-* hiện tại'
    elif len(in_menu) == 1: pick, how = in_menu[0], 'auto: 1 collection nằm trong menu'
    elif in_menu:
        best = sorted(in_menu, key=lambda h: (-depth(h), colls.get(h, {}).get('productsCount', {}).get('count', 9999)))
        pick, how = best[0], ('auto: collection sâu nhất trong menu' if depth(best[0]) > depth(best[1]) else 'CẦN CHỌN: nhiều collection cùng cấp')
    elif len(cand) == 1: pick, how = cand[0], 'auto: chỉ 1 collection (ngoài menu)'
    elif cand: pick, how = sorted(cand, key=lambda h: colls.get(h, {}).get('productsCount', {}).get('count', 9999))[0], 'CẦN CHỌN: nhiều collection, không có trong menu'
    else: pick, how = '', 'CẦN CHỌN: không có collection phù hợp'
    res[(p['status'] == 'ACTIVE', how.split(':')[0])] += 1
    chain = [pick] if pick else []
    while chain and chain[-1] in tree and len(chain) < 6: chain.append(tree[chain[-1]])
    out.append([p['handle'], p['title'], p['status'], pick, how, ' > '.join(reversed(chain)), ', '.join(hs)])
with open(os.path.join(HERE, 'breadcrumb-proposal.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['handle', 'title', 'status', 'primary_collection (đề xuất)', 'cách chọn', 'breadcrumb (theo new-menu)', 'tất cả collections']); w.writerows(out)
with open(os.path.join(OUT, 'breadcrumb.md'), 'w') as f:
    f.write('| Cách chọn | SP active | SP khác |\n|---|---|---|\n')
    for how in ('tag bc-* hiện tại', 'auto', 'CẦN CHỌN'):
        f.write(f"| {how} | {res[(True, how)]} | {res[(False, how)]} |\n")
    f.write(f"\nCây cha-con lấy từ menu `new-menu` (3 cấp): {len(tree)} collection có cha. Bảng map tag bc-* trong theme: {len(bc_map)} cặp.\n")

# ---------- 5) options
STD = [(r'^(colou?rs?|\d\.\s*choose colou?r|choose colou?r)$', 'Color'), (r'^(size|choose size|small)$', 'Size'),
       (r'^(pack|pack of|choose pack|package|pack size)$', 'Pack Size'), (r'(people|person)', 'Number of People'),
       (r'^lifespan:?$', 'Filter Lifespan'), (r'^filtration rate:?$', 'Filtration Rate'), (r'^title:?$', '(bỏ)')]
opt = defaultdict(lambda: {'n': 0, 'act': 0, 'vals': Counter()})
for p in prods:
    for o in p['options']:
        if o['name'] == 'Title': continue
        d = opt[o['name']]; d['n'] += 1; d['act'] += p['status'] == 'ACTIVE'; d['vals'].update(o['values'])
with open(os.path.join(OUT, 'options.md'), 'w') as f:
    f.write('| Tên hiện tại | SP | active | tên chuẩn | ví dụ giá trị hiện tại |\n|---|---|---|---|---|\n')
    for name, d in sorted(opt.items(), key=lambda kv: -kv[1]['n']):
        std = next((s for rx, s in STD if re.search(rx, name.strip(), re.I)), name.strip().rstrip(':'))
        f.write(f"| {name} | {d['n']} | {d['act']} | **{std}** | {', '.join(v for v, _ in d['vals'].most_common(8)).replace('|', '/')} |\n")
    sizes = Counter(v for n, d in opt.items() if re.search(r'size', n, re.I) for v in d['vals'].elements())
    f.write(f"\nGiá trị Size đang trộn kiểu: {', '.join(list(sizes)[:20])}\n")

# ---------- 6) templates
files = {os.path.basename(f)[len('product.'):].rsplit('.', 1)[0] for f in glob.glob(os.path.join(THEME, 'templates', 'product*.json')) + glob.glob(os.path.join(THEME, 'templates', 'product*.liquid'))}
files = {x.replace('.context.ca', '') for x in files}
use = defaultdict(lambda: [0, 0])
for p in prods:
    s = p['templateSuffix'] or '(mặc định)'; use[s][0] += 1; use[s][1] += p['status'] == 'ACTIVE'
GROUP = [(r'first-aid|first-supplies|adrelate-first-aid|bzk|alcohol', 'product.first-aid'),
         (r'mylar|packaging|gloves|kn95|ppe|subscription|wool|fire-blanket', 'product.supplies (có block subscription/bulk)'),
         (r'food|mountain|mre|emergency-food|real-meal', 'product.food'),
         (r'deluxe|essential|emergency-kits|emergency-supplies', 'product.kit'),
         (r'berkey', 'product.water'), (r'gift-card', 'product.gift-card'), (r'^\(mặc định\)$|^Default product$', 'product (mặc định)')]
with open(os.path.join(OUT, 'templates.md'), 'w') as f:
    f.write(f"File template product trong theme: {len(files)} (không tính bản .context.ca). Template SP đang dùng: {len(use)}.\n\n")
    f.write('| template_suffix | SP | active | file tồn tại | gộp vào |\n|---|---|---|---|---|\n')
    for s, (n, a) in sorted(use.items(), key=lambda kv: -kv[1][0]):
        tgt = next((g for rx, g in GROUP if re.search(rx, s)), 'product (mặc định)')
        f.write(f"| {s} | {n} | {a} | {'có' if s in files or s == '(mặc định)' else '**không**'} | {tgt} |\n")
    unused = sorted(x for x in files if x and x not in use)
    f.write(f"\nTemplate có file nhưng không SP nào dùng ({len(unused)}): {', '.join(unused)}\n")
print('ok', len(rows), 'metafield rows')
