#!/usr/bin/env python3
"""Pack audit results into product-audit-2026-12-11.xlsx (tabs for the team)."""
import csv, json, os, re
from collections import Counter
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'product-audit-2026-12-11.xlsx')
SEV = {'high': 0, 'medium': 1, 'low': 2}
FILL = {'high': 'F8D7DA', 'medium': 'FFF3CD', 'low': 'E2E3E5'}
ILLEGAL = re.compile(r'[\x00-\x08\x0b\x0c\x0e-\x1f]')
LIMIT = 32000  # Excel cell limit is 32767 chars


def clean(v):
    if v is None: return ''
    if isinstance(v, (int, float)): return v
    if re.fullmatch(r'-?\d{1,9}(\.\d+)?', str(v)): return float(v) if '.' in str(v) else int(v)
    v = ILLEGAL.sub('', str(v))
    return v[:LIMIT] + '…' if len(v) > LIMIT else v


def sheet(wb, name, header, rows, widths=None, sev_col=None):
    ws = wb.create_sheet(name)
    ws.append(header)
    for r in rows: ws.append([clean(x) for x in r])
    for c in ws[1]:
        c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='1F3A5F')
    ws.freeze_panes = 'C2' if len(header) > 4 else 'A2'
    ws.auto_filter.ref = ws.dimensions
    for i, h in enumerate(header, 1):
        ws.column_dimensions[get_column_letter(i)].width = (widths or {}).get(h, 18)
    if sev_col is not None:
        for row in ws.iter_rows(min_row=2):
            s = row[sev_col].value
            if s in FILL: row[sev_col].fill = PatternFill('solid', fgColor=FILL[s])
    return ws


def main():
    issues = list(csv.DictReader(open(os.path.join(HERE, 'issues.csv'))))
    prods = list(csv.DictReader(open(os.path.join(HERE, 'products.csv'))))
    pid = {p['handle']: p['legacyResourceId'] for p in prods}
    issues.sort(key=lambda r: (SEV[r['severity']], r['type'], r['handle']))
    wb = Workbook(); wb.remove(wb.active)

    # Summary first
    ws = wb.create_sheet('Summary')
    for line in open(os.path.join(HERE, 'issues-summary.md')):
        line = line.rstrip('\n')
        if line.startswith('|---'): continue
        if line.startswith('|'):
            ws.append([clean(re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', c.strip()).replace('<br>', '\n')) for c in line.strip('|').split('|')])
        elif line.strip():
            ws.append([clean(line.lstrip('#- ').strip())])
            if line.startswith('#'): ws.cell(ws.max_row, 1).font = Font(bold=True, size=13)
    ws.column_dimensions['A'].width = 60; ws.column_dimensions['B'].width = 70
    for col in 'CDEFG': ws.column_dimensions[col].width = 12
    ws.column_dimensions['G'].width = 80

    ih = ['severity', 'type', 'handle', 'title', 'field', 'issue', 'evidence', 'suggested_fix', 'source', 'status', 'admin_url', 'Owner', 'Fix status', 'Note for the team']
    iw = {'title': 40, 'issue': 60, 'evidence': 50, 'suggested_fix': 40, 'handle': 35, 'type': 24, 'admin_url': 22, 'Note for the team': 30}
    row = lambda r: [r['severity'], r['type'], r['handle'], r['title'], r['field'], r['issue'], r['evidence'], r['suggested_fix'],
                     r['source'], r['status'], f"https://72hours.ca/admin/products/{pid.get(r['handle'], '')}", '', '', '']
    sheet(wb, 'Issues – Active', ih, [row(r) for r in issues if r['status'] == 'ACTIVE'], iw, sev_col=0)
    sheet(wb, 'Issues – Other', ih, [row(r) for r in issues if r['status'] != 'ACTIVE'], iw, sev_col=0)

    cols = [('handle', 'handle'), ('title', 'title'), ('status', 'status'), ('vendor', 'vendor'), ('productType', 'productType'),
            ('category', 'category'), ('tags', 'tags'), ('price_min', 'price_min'), ('price_max', 'price_max'),
            ('variants_count', 'variants_count'), ('options', 'options'), ('totalInventory', 'totalInventory'),
            ('my_fields.key_features', 'key_features'), ('my_fields.brief_title', 'brief_title (short feature)'),
            ('my_fields.overview_text', 'overview_text (short feature)'), ('pricing.bulk_discount', 'bulk_discount'),
            ('custom.shelf_life_years', 'shelf_life_years'), ('my_fields.type_of_kit', 'type_of_kit'), ('people_tag.people', 'people_tag'),
            ('kits.people', 'kits.people'), ('colour_tag.colour', 'colour_tag'), ('custom.size', 'custom.size'), ('custom.csa_type', 'csa_type'),
            ('custom.province', 'province'), ('my_fields.spec_table', 'spec_table'), ('seo_title', 'seo_title'),
            ('seo_description', 'seo_description'), ('global.description_tag', 'global.description_tag'),
            ('images_count', 'images_count'), ('images_missing_alt', 'images_missing_alt'), ('collections', 'collections'),
            ('description_text', 'description (text)'), ('onlineStoreUrl', 'storefront_url')]
    ins = [p for p in prods if p['in_stock_label'] == 'True']
    ins.sort(key=lambda p: (p['status'] != 'ACTIVE', p['title'].lower()))
    nissue = Counter(r['handle'] for r in issues)
    nhigh = Counter(r['handle'] for r in issues if r['severity'] == 'high')
    sheet(wb, 'Products', [c[1] for c in cols] + ['issues', 'high_issues', 'admin_url'],
          [[p.get(k, '') for k, _ in cols] + [nissue[p['handle']], nhigh[p['handle']], f"https://72hours.ca/admin/products/{p['legacyResourceId']}"] for p in ins],
          {'title': 40, 'key_features': 50, 'description (text)': 60, 'tags': 30, 'options': 30, 'bulk_discount': 30, 'spec_table': 30, 'seo_description': 40})

    # option names -> proposed standard
    opt, opt_in = Counter(), Counter()
    for p in prods:
        for part in filter(None, p['options'].split(' | ')):
            name = part.split(': ', 1)[0]
            if name == 'Title': continue
            opt[name] += 1
            if p['in_stock_label'] == 'True': opt_in[name] += 1

    def propose(n):
        k = re.sub(r'^\d+\.\s*|^choose\s+|:$', '', n.strip(), flags=re.I).strip().lower()
        if k in ('color', 'colour', 'colours', 'colors'): return 'Color'
        if k in ('size', 'small'): return 'Size'
        if k.startswith('pack') or k in ('package', 'denominations'): return 'Pack Size' if k != 'denominations' else 'Amount'
        if 'people' in k or 'person' in k: return 'Number of People'
        if k == 'title': return '(bỏ — dùng variant mặc định)'
        return k.title()
    sheet(wb, 'Option names', ['Option name hiện tại', 'Số SP (toàn store)', 'Số SP in-stock', 'Đề xuất tên chuẩn', 'Ghi chú'],
          [[n, c, opt_in[n], propose(n), '' if propose(n) == n else 'đổi tên'] for n, c in opt.most_common()],
          {'Option name hiện tại': 40, 'Đề xuất tên chuẩn': 30})
    wb.save(OUT)
    print(OUT, {ws.title: ws.max_row - 1 for ws in wb.worksheets})


if __name__ == '__main__':
    main()
