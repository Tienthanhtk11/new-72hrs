"""Build audit/issues-for-team.xlsx: one row per issue, with the product's current value of the wrong field."""
import csv, collections
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

csv.field_size_limit(10**9)
P = {p['handle']: p for p in csv.DictReader(open('products.csv'))}
V = collections.defaultdict(list)
for v in csv.DictReader(open('variants.csv')):
    V[v['handle']].append(v)
issues = list(csv.DictReader(open('issues.csv')))

# issue field -> (label, products.csv column or None)
FIELDS = {
    'description': ('Mô tả (description)', 'description_text'),
    'my_fields.key_features': ('Key features (my_fields.key_features)', 'my_fields.key_features'),
    'key_features': ('Key features (my_fields.key_features)', 'my_fields.key_features'),
    'productType': ('Product type', 'productType'),
    'category': ('Category', 'category'),
    'seo.description': ('SEO description', 'seo_description'),
    'seo_description': ('SEO description', 'seo_description'),
    'seo_title': ('SEO title', 'seo_title'),
    'global.description_tag': ('SEO description cũ (global.description_tag)', 'global.description_tag'),
    'title': ('Tên sản phẩm (title)', 'title'),
    'handle': ('URL handle', 'handle'),
    'tags': ('Tags', 'tags'),
    'options': ('Variant option', 'options'),
    'pricing.bulk_discount': ('Bulk pricing (pricing.bulk_discount)', 'pricing.bulk_discount'),
    'overview_text': ('Overview text (my_fields.overview_text)', 'my_fields.overview_text'),
    'images': ('Ảnh', None),
    'images.alt': ('Alt text ảnh', None),
    'variants.sku': ('Variant SKU', None),
    'variants.price': ('Variant giá', None),
}
MAX = 45000


def current(i, p):
    f = i['field']
    col = FIELDS.get(f, (f, f))[1]
    if col:
        return p.get(col, '')
    if f.startswith('images'):
        return f"{p.get('images_count', 0)} ảnh, {p.get('images_missing_alt', 0)} ảnh thiếu alt"
    key = 'sku' if f == 'variants.sku' else 'price'
    return '\n'.join(f"{v['variant_title']}: {key}={v[key] or '(trống)'}" for v in V[i['handle']])


SEV = {'high': 0, 'medium': 1, 'low': 2}
FILL = {'High': 'F4C7C3', 'Medium': 'FCE8B2', 'Low': 'E8EAED'}
HEAD = ['Link sản phẩm', 'Tên sản phẩm', 'Vấn đề', 'Field sai', 'Nội dung field sai', 'Mức độ', 'Trạng thái', 'Link admin']
wb = Workbook()
wb.remove(wb.active)
for name, keep in [('Active', lambda s: s == 'ACTIVE'), ('Draft-Archived', lambda s: s != 'ACTIVE')]:
    ws = wb.create_sheet(name)
    ws.append(HEAD)
    rows = sorted((i for i in issues if keep(i['status'])), key=lambda i: (SEV[i['severity']], i['title'].lower(), i['field']))
    for i in rows:
        p = P[i['handle']]
        issue = i['issue'] + (f" → Đề xuất: {i['suggested_fix']}" if i['suggested_fix'] else '')
        val = current(i, p) or '(trống)'
        if len(val) > MAX:
            val = val[:MAX] + ' …(cắt bớt)'
        sev = i['severity'].capitalize()
        ws.append([f"https://72hours.ca/products/{i['handle']}", i['title'], issue,
                   FIELDS.get(i['field'], (i['field'],))[0], val, sev, i['status'],
                   f"https://admin.shopify.com/store/72hours/products/{p['legacyResourceId']}"])
        ws.cell(ws.max_row, 6).fill = PatternFill('solid', fgColor=FILL[sev])
    assert ws.max_row == len(rows) + 1
    for c in ws[1]:
        c.font = Font(bold=True)
    ws.freeze_panes = 'C2'
    ws.auto_filter.ref = ws.dimensions
    for col, w in zip('ABCDEFGH', [45, 40, 60, 28, 80, 10, 12, 30]):
        ws.column_dimensions[col].width = w
    for row in ws.iter_rows(min_row=2, min_col=3, max_col=5):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical='top')
    print(name, len(rows))
wb.save('issues-for-team.xlsx')
