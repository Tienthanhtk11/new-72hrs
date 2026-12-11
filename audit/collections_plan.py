"""Write ../docs/collections-plan.csv: proposed type / parent / filter_group / template for every collection."""
import json, re, csv, collections
csv.field_size_limit(10**9)
M = {m['handle']: m for m in json.load(open('raw/menus/menus.json'))['data']['menus']['nodes']}
C = list(csv.DictReader(open('collections.csv')))
GENERIC = re.compile(r'^(all|frontpage|sale|.*sale.*|.*black-friday.*|.*boxing.*|.*canada-day.*|.*cyber.*|.*christmas.*|.*holiday.*|.*klaviyo.*|top-sellers.*|best-?sellers?.*|new-?arrivals?.*|.*clearance.*|.*promo.*|.*deal.*|.*gift.*|ready-to-ship.*|.*earthquake.*|.*bundle.*|.*-\d{4}$|.*featured.*|.*home-?page.*|.*recommend.*|.*google.*|.*facebook.*|.*feed.*|.*test.*|.*-us$|available-.*)', re.I)
FEED = re.compile(r'klaviyo|google|facebook|feed|test', re.I)
GROUP = {'emergency-kits-supplies': 'kits', 'ppe': 'ppe', 'food': 'food_water', 'first-aid': 'first_aid',
         'packaging-1': 'packaging', 'safety-1': 'supplies', 'camping': 'outdoor', 'sale': 'none'}
tree, root_of = {}, {}
def walk(items, parent, root):
    for it in items:
        m = re.search(r'/collections/([^/?#]+)', it['url'] or ''); h = m.group(1) if m else None
        r = root or h
        if h:
            root_of.setdefault(h, r)
            if parent and h != parent: tree.setdefault(h, parent)
        walk(it.get('items') or [], h or parent, r)
walk(M['new-menu']['items'], None, None)
brand_children = {re.search(r'/collections/([^/?#]+)', i['url'] or '').group(1) for i in M.get('by-brand', {}).get('items', []) if '/collections/' in (i['url'] or '')}
def ctype(h, n):
    if h == 'by-brand' or h in brand_children or h in {'mountain-house', 'wise-food-storage', 'berkey-water-system'}: return 'brand'
    if h in root_of: return 'category'
    if FEED.search(h): return 'feed'
    if GENERIC.match(h): return 'promotion'
    return 'category?' if n else 'xoá? (0 SP)'
rows = []
for c in C:
    h, n = c['handle'], int(c['products_count'] or 0)
    t = ctype(h, n)
    fg = GROUP.get(root_of.get(h), '') if t == 'category' else ('none' if t in ('promotion', 'feed') else '')
    rows.append([h, c['title'], n, c['templateSuffix'] or '(mặc định)', 'có' if h in root_of else '', t, tree.get(h, ''), fg, c['sortOrder']])
rows.sort(key=lambda r: (r[5], r[6], r[0]))
with open('../docs/collections-plan.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['handle', 'title', 'products_count', 'template_hiện_tại', 'trong_new-menu', 'collection_type (đề xuất)', 'parent_collection (đề xuất)', 'filter_group (đề xuất)', 'sort_order'])
    w.writerows(rows)
print(len(rows), collections.Counter(r[5] for r in rows))
