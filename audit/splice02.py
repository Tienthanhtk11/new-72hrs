"""Re-splice generated definition tables + required matrix into docs/02-data-model.md."""
import json, re, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
doc = open('docs/02-data-model.md').read()
d = json.load(open('docs/config/metafield-definitions.json'))
FAM = ['kit', 'refill', 'food', 'water', 'filtration', 'fa_kit', 'fa_supply', 'ppe', 'gloves', 'packaging', 'gear', 'service']
mat = '| Field | ' + ' | '.join(FAM) + ' |\n|---|' + '---|' * len(FAM) + '\n'
for m in d['metafields']:
    r = m['required_for']
    if m['owner'] == 'PRODUCT' and r:
        mat += f"| `{m['namespace']}.{m['key']}` | " + ' | '.join('✓' if ('all_active' in r and f != 'service') or f in r else '' for f in FAM) + ' |\n'
for lab in ['Category (Shopify)', 'SKU mọi variant', '≥ 1 ảnh có alt']:
    mat += f'| {lab} | ' + ' | '.join('✓' if (f != 'service' or lab.startswith('Category')) else '' for f in FAM) + ' |\n'
tables = open('docs/config/_defs_tables.md').read()
doc = re.sub(r"(`all_active` nghĩa là mọi SP active trừ dòng `service`\.\n).*?(\nGhi chú:)", lambda m: m.group(1) + tables + m.group(2), doc, flags=re.S)
doc = re.sub(r"(## 4\. Field bắt buộc theo dòng SP\n\n.*?\n\n)\| Field \|.*?(\n---)", lambda m: m.group(1) + mat + m.group(2), doc, flags=re.S)
from collections import Counter
c = Counter(m['owner'] for m in d['metafields'])
doc = re.sub(r'gồm \d+ product metafield, \d+ variant metafield và \d+ metaobject\. Bộ này đi kèm \d+ collection metafield\.',
             f"gồm {c['PRODUCT']} product metafield, {c['PRODUCTVARIANT']} variant metafield và {len(d['metaobjects'])} metaobject. Bộ này đi kèm {c['COLLECTION']} collection metafield.", doc)
open('docs/02-data-model.md', 'w').write(doc)
print(c)
