#!/usr/bin/env python3
"""Put our theme/ files into a pulled copy of clean Expanse and hook them in.

Usage: shopify theme pull --theme <id> --path <dir>
       python3 scripts/install-theme.py <dir>
On clean Expanse it installs everything. On a theme that already has our code it updates only our own
sections, snippets, assets, texts and code hooks, and leaves templates, header and theme settings alone:
they hold theme editor changes.
Always pull right before you run it, and push only the files that changed.
Tested on Expanse 10.0.1. It stops when a place to edit is not found, for example after a theme update.
"""
import json, re, shutil, sys
from pathlib import Path

src, dst = Path(__file__).resolve().parent.parent / 'theme', Path(sys.argv[1])
update = (dst / 'snippets/x-block.liquid').exists()

BLOCKS = {'x_rating': 'Rating', 'x_tags': 'Labels', 'x_short_feature': 'Short feature', 'x_siblings': 'Sibling products',
          'x_bulk_pricing': 'Bulk pricing', 'x_promo_text': 'Promo text', 'x_key_features': 'Key features'}
HIDE = "if item.tags contains 'hideproduct' or item.tags contains 'gift_products_hide'\n  continue\nendif\n"


def edit(name, *pairs):
    path = dst / name
    text = path.read_text()
    for old, new in pairs:
        if text.count(old) != 1:
            sys.exit(f'{name}: expected one match for {old!r}, found {text.count(old)}')
        text = text.replace(old, new)
    path.write_text(text)


if not update:
    schema = ''.join(json.dumps({'type': t, 'name': n, 'limit': 1}) + ',\n    ' for t, n in BLOCKS.items())
    crumbs = ("render 'element.breadcrumbs'", "render 'x-breadcrumbs'")
    edit('sections/main-product.liquid',
         ("        when 'title'\n", "        when " + ', '.join(f"'{t}'" for t in BLOCKS) + "\n          render 'x-block', block: block, product: product\n        when 'title'\n"),
         ('"blocks": [\n    {\n      "type": "@app"\n    },\n    ', '"blocks": [\n    {\n      "type": "@app"\n    },\n    ' + schema))
    edit('snippets/section.main-product.liquid', crumbs, ('{{ product | structured_data }}', "{% render 'x-product-ld', product: product %}"))
    text = (dst / 'snippets/section.collection-header.liquid').read_text()
    if text.count(crumbs[0]) != 2:
        sys.exit('section.collection-header: breadcrumbs not found twice')
    (dst / 'snippets/section.collection-header.liquid').write_text(text.replace(*crumbs))
    edit('sections/collection-header.liquid', ("render 'section.collection-header'", "render 'section.collection-header', show_collection_description: false"))
    edit('snippets/section.main-collection.liquid',
         ('for item in collection.products\n', 'for item in collection.products\n' + HIDE),
         ("linklists['main-menu']", "linklists['new-menu-gloves']"))
    edit('snippets/section.main-search.liquid', ("if item.object_type == 'product'\n", "if item.object_type == 'product'\n" + HIDE))
    edit('snippets/list.product-card.liquid',
         ("{% render 'element.text', text: product.title, variant: 'body-md', style: title_style %}\n",
          "{% render 'element.text', text: product.title, variant: 'body-md', style: title_style %}\n              {% render 'x-tags', product: product, place: 'list' %}\n"))
    edit('sections/header-group.json', ('"main_menu_link_list": "main-menu"', '"main_menu_link_list": "new-menu-gloves"'))

# Old-theme features hooked into Expanse. Safe to repeat: a place that already has the line is skipped.
def before(name, anchor, line):
    path = dst / name
    if line not in path.read_text():
        edit(name, (anchor, line + anchor))


ship = lambda kind: "{%- render 'shipping-delay', type: '" + kind + "' -%}\n"
before('snippets/block.product-buy-buttons.liquid', '      <input\n        type="hidden"\n        name="id"\n',
       "      {%- render 'shipping-delay', type: 'form', product: product -%}\n      {%- render 'production-date', product: product -%}\n\n")
before('snippets/section.cart-ajax.liquid', '  {% for item in cart.items %}\n', '  ' + ship('cart'))
before('snippets/section.main-cart.liquid', '              {% for item in cart.items %}\n', '              ' + ship('cart'))
before('snippets/section.main-cart.liquid', '            <div class="cart__item-row cart__checkout-wrapper">\n', '            ' + ship('foot'))
before('snippets/header.cart-drawer.liquid', '      <div class="cart__item-row cart__checkout-wrapper payment-buttons">\n', '      ' + ship('foot'))
before('snippets/cart.line-item.liquid', '    {%- unless item.product.has_only_default_variant -%}\n', "    {%- render 'shipping-delay', type: 'line', item: item -%}\n")
before('snippets/list.filter-grid.liquid', "            {%- render 'list.filter-grid.filters'", "            {%- render 'x-brand-links' -%}\n")
before('layout/theme.liquid', '  </head>\n', "    {%- render 'shipping-delay-styles' -%}\n")
before('layout/theme.liquid', '  </body>\n', "    {%- render 'shipping-delay-script' -%}\n")

schema_path = dst / 'config/settings_schema.json'
schema = json.loads(schema_path.read_text())
if not any(group['name'] == 'Shipping notice' for group in schema):
    schema.append(json.loads((src / 'shipping-notice-settings.json').read_text()))
    schema_path.write_text(json.dumps(schema, indent=2, ensure_ascii=False) + '\n')

locale = dst / 'locales/en.default.json'
head, body = re.match(r'(\s*/\*.*?\*/\s*)?(.*)', locale.read_text(), re.S).groups()
strings = json.loads(body)
strings.update(json.loads((src / 'locales/en.default.json').read_text()))
locale.write_text((head or '') + json.dumps(strings, indent=2, ensure_ascii=False) + '\n')

for folder in ('assets', 'sections', 'snippets') + (() if update else ('templates',)):
    for f in (src / folder).iterdir():
        shutil.copy(f, dst / folder / f.name)
print('Updated our files; templates and header untouched.' if update else 'Installed.')
