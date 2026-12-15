"""Single source for the new metafield/metaobject definitions.
Writes ../docs/config/metafield-definitions.json and ../docs/config/_defs_tables.md (pasted into 02-data-model.md)."""
import json, os

OUT = os.path.join(os.path.dirname(__file__), '..', 'docs', 'config')
os.makedirs(OUT, exist_ok=True)

# family codes = product type groups (see 02 §2.2)
FAM = ['kit', 'refill', 'food', 'water', 'filtration', 'fa_kit', 'fa_supply', 'ppe', 'gloves', 'packaging', 'gear', 'service']

# owner, ns.key, name, type, validations, required_for (families or 'all_active'), use, filter, storefront, replaces
D = [
 # ---- product: content
 ('PRODUCT', 'custom.short_feature_title', 'Short feature – tiêu đề', 'single_line_text_field', {'max': 80}, [], 'T, card', False, 'my_fields.brief_title, custom.brief_title_2'),
 ('PRODUCT', 'custom.short_feature', 'Short feature', 'multi_line_text_field', {'max': 300}, ['all_active'], 'T, card', False, 'my_fields.overview_text, navigation.description'),
 ('PRODUCT', 'custom.key_features', 'Key features', 'list.single_line_text_field', {'max': 120, 'list.max': 10}, ['all_active'], 'T', False, 'my_fields.key_features, my_fields.product_feature'),
 ('PRODUCT', 'custom.specifications', 'Thông số', 'list.metaobject_reference', {'metaobject_definition': 'spec_item'}, [], 'T', False, 'Product.specifications, product.specifications, products.specifications, product.prod-specifications, product.specification, my_fields.spec_table, my_fields.specs_text, my_fields.food_specs, my_fields.print_spec, my_fields.further_details'),
 ('PRODUCT', 'custom.whats_included', 'Thành phần trong bộ', 'list.metaobject_reference', {'metaobject_definition': 'included_item'}, ['kit', 'refill', 'fa_kit'], 'T', False, 'product.what-included, kits.list (nội dung)'),
 ('PRODUCT', 'custom.faq', 'FAQ', 'list.metaobject_reference', {'metaobject_definition': 'faq_item'}, [], 'T', False, 'custom.product_faq'),
 ('PRODUCT', 'custom.downloads', 'Tài liệu tải về', 'list.file_reference', {'file_type_options': ['GenericFile']}, [], 'T', False, 'custom.download_content_list'),
 ('PRODUCT', 'custom.media_blocks', 'Khối ảnh/text', 'list.metaobject_reference', {'metaobject_definition': 'product_block'}, [], 'T', False, 'my_fields.features_image*, features_imgtxt_*, overview_image*, included_image*, specs_image*, hero_img_mobile, multiphotos.list'),
 ('PRODUCT', 'custom.overview_video', 'Video', 'metaobject_reference', {'metaobject_definition': 'video'}, [], 'T', False, 'my_fields.overview_video, my_fields.overview_video_thumbnail, video.videoid'),
 # ---- product: filter specs
 ('PRODUCT', 'custom.people_capacity', 'Số người', 'number_integer', {'min': 1, 'max': 1000}, ['kit', 'refill'], 'F, T', True, 'people_tag.people, kits.people, my_fields.people, my_fields.people_tag, people.people'),
 ('PRODUCT', 'custom.supply_days', 'Số ngày', 'number_integer', {'min': 1, 'max': 30}, ['kit', 'refill'], 'F', True, 'text trong title/mô tả'),
 ('PRODUCT', 'custom.kit_line', 'Dòng kit', 'single_line_text_field', {'choices': ['Essential', 'Deluxe', 'Tactical', 'Real Meal', 'Basic']}, ['kit'], 'F, T, BG', True, 'kits.type, kits.type_1, my_fields.type_of_kit, custom.type_of_kit'),
 ('PRODUCT', 'custom.kit_container', 'Kiểu đựng', 'single_line_text_field', {'choices': ['Backpack', 'Toilet Bucket', 'Duffle Bag', 'Cabinet', 'Bin', 'Pouch']}, ['kit'], 'F', True, 'text title, tag GallonBucket/totebag'),
 ('PRODUCT', 'custom.kit_use', 'Mục đích', 'list.single_line_text_field', {'choices': ['Home', 'Car', 'School', 'Workplace', 'Office', 'Pet', 'Travel']}, ['kit'], 'F', True, 'product type School Emergency Kits / Cabinet Group'),
 ('PRODUCT', 'custom.shelf_life_years', 'Hạn dùng (năm)', 'number_integer', {'min': 1, 'max': 30}, ['food', 'water'], 'F', True, 'custom.shelf_life_years, tag Shelf life N years, text mô tả'),
 ('PRODUCT', 'custom.servings', 'Số khẩu phần', 'number_integer', {'min': 1}, ['food'], 'F', True, 'text title'),
 ('PRODUCT', 'custom.production_date', 'Ngày sản xuất', 'date', {}, [], 'T, BG', False, 'giữ key; tag made_in:YYYY-MM'),
 ('PRODUCT', 'custom.best_before', 'Hạn dùng (ghi đè)', 'date', {}, [], 'T', False, 'giữ key'),
 ('PRODUCT', 'custom.calories_total', 'Tổng calo', 'number_integer', {'min': 0}, [], 'T', False, 'text mô tả'),
 ('PRODUCT', 'custom.csa_type', 'CSA type', 'single_line_text_field', {'choices': ['Type 1 Personal', 'Type 2 Basic', 'Type 3 Intermediate', 'Refill']}, [], 'F', True, 'custom.csa_type'),
 ('PRODUCT', 'custom.province', 'Tỉnh / quy định', 'list.single_line_text_field', {'choices': ['AB', 'BC', 'MB', 'NB', 'NL', 'NS', 'NT', 'NU', 'ON', 'PE', 'QC', 'SK', 'YT', 'Federal']}, [], 'F', True, 'custom.province'),
 ('PRODUCT', 'custom.workplace_size', 'Quy mô nơi làm việc', 'single_line_text_field', {'choices': ['1 worker', '2-5', '2-15', '6-25', '16-50', '26-50', '51-100', '100+']}, [], 'F', True, 'custom.size'),
 ('PRODUCT', 'custom.thickness_mil', 'Độ dày (mil)', 'number_decimal', {'min': 1, 'max': 20}, ['packaging', 'gloves'], 'F', True, 'custom.thickness'),
 ('PRODUCT', 'custom.capacity', 'Dung tích', 'single_line_text_field', {'choices': ['1 oz', '2 oz', '4 oz', '8 oz', '12 oz', '1 Quart', '1/2 Gallon', '1 Gallon', '2 Gallon', '5 Gallon']}, ['packaging'], 'F', True, 'text title, peers.size'),
 ('PRODUCT', 'custom.bag_style', 'Kiểu túi', 'single_line_text_field', {'choices': ['Open End', 'Ziplock', 'Stand-up', 'One Side Clear', 'Double Sided Clear']}, [], 'F', True, 'product type "… Mylar Bag"'),
 ('PRODUCT', 'custom.certifications', 'Chứng nhận', 'list.single_line_text_field', {'choices': ['CSA Z1220-17', 'WorkSafeBC', 'US Coast Guard', 'ASTM F1989', 'FDA', 'Health Canada']}, [], 'F, BG', True, 'tag Approved_by*'),
 # ---- product: navigation
 ('PRODUCT', 'custom.breadcrumb_parent', 'Breadcrumb cấp 1 (cha)', 'collection_reference', {}, ['all_active'], 'B', False, 'tag bc-*, custom.default_breadcrumb_collection, custom.custom_breadcrumb_collection'),
 ('PRODUCT', 'custom.breadcrumb_child', 'Breadcrumb cấp 2 (không bắt buộc)', 'collection_reference', {}, [], 'B', False, 'như custom.breadcrumb_parent'),
 # ---- product: pricing / flags / badges
 ('PRODUCT', 'pricing.bulk_discount', 'Bảng giá sỉ', 'json', {'schema': 'xem 02 §3.1'}, [], 'L, T', False, 'giữ key; tag bulkdisc, gridisc, buy_more, bmsm bỏ'),
 ('PRODUCT', 'custom.option_display_text', 'Chữ hiển thị của option trên site', 'json', {'schema': 'xem 02 §5'}, [], 'T', False, 'chữ nút trong metaobject choose_button, multiple_choice_button'),
 ('PRODUCT', 'custom.hide_bulk_qty', 'Ẩn cột số lượng bảng sỉ', 'boolean', {}, [], 'T', False, 'tag bulk_qty_hide'),
 ('PRODUCT', 'custom.additional_discount_text', 'Dòng khuyến mãi thêm', 'rich_text_field', {}, [], 'T', False, 'giữ key; tag adisc* (chỉ là class CSS trên thẻ SP) bỏ'),
 ('PRODUCT', 'custom.hide_in_listing', 'Ẩn khỏi danh sách', 'boolean', {}, [], 'L', False, 'tag hideproduct'),
 ('PRODUCT', 'custom.is_gift', 'Là quà tặng', 'boolean', {}, [], 'L', False, 'tag gift_products_hide'),
 ('PRODUCT', 'custom.product_tags', 'Tag - Message', 'list.metaobject_reference', {'metaobject_definition': 'product_tag'}, [], 'T, BG', False, 'theme.label, tag Best_Seller, _label_*, tag Ships in 2 weeks / Ships in 3-4 weeks'),
 ('PRODUCT', 'custom.available_in_us', 'Bán sang Mỹ', 'boolean', {}, [], 'L, F', True, 'tag available-in-us'),
 ('PRODUCT', 'custom.condition', 'Tình trạng', 'single_line_text_field', {'choices': ['New', 'Open Box', 'Factory Blemished', 'Slightly Dented']}, [], 'BG, F', True, 'tag blemishedberkey, "open box" trong title'),
 ('PRODUCT', 'custom.request_pricing', 'Liên hệ báo giá', 'boolean', {}, [], 'L', False, 'SP giá $0.00 đang bán được'),
 # ---- variant
 ('PRODUCTVARIANT', 'custom.pack_quantity', 'Số đơn vị trong variant', 'number_integer', {'min': 1}, [], 'T (đơn giá)', False, 'text option Pack'),
 ('PRODUCTVARIANT', 'custom.filter_lifespan_gal', 'Tuổi thọ lõi lọc (gal)', 'number_integer', {'min': 1}, [], 'T', False, 'option Lifespan:'),
 ('PRODUCTVARIANT', 'custom.filtration_rate_gph', 'Tốc độ lọc (gal/h)', 'number_decimal', {'min': 0}, [], 'T', False, 'option Filtration Rate:'),
 # ---- collection
 ('COLLECTION', 'custom.parent_collection', 'Collection cha', 'collection_reference', {}, [], 'B (chỉ trang collection)', False, 'Navigation.parent, cây menu new-menu'),
 ('COLLECTION', 'custom.breadcrumb_label', 'Tên ngắn trên breadcrumb', 'single_line_text_field', {'max': 30}, [], 'B', False, '—'),
 ('COLLECTION', 'custom.collection_type', 'Loại collection', 'single_line_text_field', {'choices': ['category', 'promotion', 'brand', 'feed']}, [], 'B, sitemap, template', False, '—'),
 ('COLLECTION', 'custom.filter_group', 'Nhóm filter', 'single_line_text_field', {'choices': ['kits', 'food_water', 'first_aid', 'ppe', 'packaging', 'outdoor', 'supplies', 'none']}, [], 'F', False, 'filters.list, handle viết cứng trong collection-grid-filters.liquid'),
 ('COLLECTION', 'custom.show_subcollections', 'Hiện collection con', 'boolean', {}, [], 'T', False, 'displaysubcategories.yesorno, displaycategories.yesorno'),
 ('COLLECTION', 'custom.subcollections', 'Collection con (thẻ danh mục)', 'list.collection_reference', {'list.max': 24}, [], 'T (thẻ/pill danh mục)', False, '11 loại block thẻ danh mục + ~71 handle viết cứng ×4 file, menu tra theo tên'),
 ('COLLECTION', 'custom.icon', 'Icon danh mục', 'file_reference', {'file_type_options': ['Image']}, [], 'T', False, 'collection.icon'),
 ('COLLECTION', 'custom.banner', 'Banner', 'file_reference', {'file_type_options': ['Image']}, [], 'T', False, 'my_fields.banner, headerimage.url, coverimage.url'),
 ('COLLECTION', 'custom.banner_mobile', 'Banner mobile', 'file_reference', {'file_type_options': ['Image']}, [], 'T', False, 'my_fields.banner_mobile'),
 ('COLLECTION', 'custom.intro', 'Đoạn giới thiệu ngắn', 'rich_text_field', {}, [], 'T', False, 'description.short'),
 ('COLLECTION', 'custom.faq', 'FAQ', 'list.metaobject_reference', {'metaobject_definition': 'faq_item'}, [], 'T', False, 'section faq trong template collection'),
 ('COLLECTION', 'custom.request_pricing', 'Báo giá', 'metaobject_reference', {'metaobject_definition': 'request_pricing (giữ)'}, [], 'T', False, 'giữ'),
]

MO = {
 'spec_item': [('label', 'single_line_text_field', True), ('value', 'single_line_text_field', True), ('unit', 'single_line_text_field', False)],
 'included_item': [('qty', 'number_integer', True), ('name', 'single_line_text_field', True), ('product', 'product_reference', False)],
 'product_tag': [('tag', 'single_line_text_field', True), ('message', 'single_line_text_field', False), ('show_on', 'single_line_text_field (choices: page, list, both)', True)],
 'faq_item': [('question', 'single_line_text_field', True), ('answer', 'rich_text_field', True)],
 'product_block': [('heading', 'single_line_text_field', False), ('text', 'rich_text_field', False), ('image', 'file_reference', False), ('image_mobile', 'file_reference', False), ('layout', 'single_line_text_field (choices: image-left, image-right, full)', True)],
 'video': [('url', 'url', True), ('thumbnail', 'file_reference', False), ('title', 'single_line_text_field', False)],
}

json.dump({'metafields': [dict(owner=o, namespace=k.split('.')[0], key=k.split('.', 1)[1], name=n, type=t, validations=v,
                               required_for=r, used_for=u, filterable=f, replaces=rep) for o, k, n, t, v, r, u, f, rep in D],
           'metaobjects': {k: [dict(key=a, type=b, required=c) for a, b, c in fs] for k, fs in MO.items()}},
          open(os.path.join(OUT, 'metafield-definitions.json'), 'w'), ensure_ascii=False, indent=1)

def val(v):
    if 'choices' in v: return 'choices: ' + ', '.join(v['choices'])
    return ', '.join(f'{a} {b}' for a, b in v.items())

with open(os.path.join(OUT, '_defs_tables.md'), 'w') as f:
    for owner, title in [('PRODUCT', 'Product'), ('PRODUCTVARIANT', 'Variant'), ('COLLECTION', 'Collection')]:
        f.write(f'\n#### {title}\n\n| namespace.key | Tên trong Admin | Type | Validation | Bắt buộc với | Dùng cho | Filter | Thay cho (key/tag cũ) |\n|---|---|---|---|---|---|---|---|\n')
        for o, k, n, t, v, r, u, fl, rep in D:
            if o == owner:
                f.write(f"| `{k}` | {n} | {t} | {val(v)} | {', '.join(r) or '—'} | {u} | {'✓' if fl else ''} | {rep} |\n")
    f.write('\n#### Metaobject\n\n| Metaobject | Field (key · type · bắt buộc) |\n|---|---|\n')
    for k, fs in MO.items():
        f.write(f"| `{k}` | " + '; '.join(f"`{a}` · {b}{' · ✓' if c else ''}" for a, b, c in fs) + ' |\n')
print(len(D), 'metafields', len(MO), 'metaobjects')
assert len({(o, k) for o, k, *_ in D}) == len(D), 'duplicate definition'
