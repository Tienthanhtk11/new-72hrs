
#### Product

| namespace.key | Tên trong Admin | Type | Validation | Bắt buộc với | Dùng cho | Filter | Thay cho (key/tag cũ) |
|---|---|---|---|---|---|---|---|
| `custom.short_feature_title` | Short feature – tiêu đề | single_line_text_field | max 80 | — | T, card |  | my_fields.brief_title, custom.brief_title_2 |
| `custom.short_feature` | Short feature | multi_line_text_field | max 300 | all_active | T, card |  | my_fields.overview_text, navigation.description |
| `custom.key_features` | Key features | list.single_line_text_field | max 120, list.max 10 | all_active | T |  | my_fields.key_features, my_fields.product_feature |
| `custom.specifications` | Thông số | list.metaobject_reference | metaobject_definition spec_item | — | T |  | Product.specifications, product.specifications, products.specifications, product.prod-specifications, product.specification, my_fields.spec_table, my_fields.specs_text, my_fields.food_specs, my_fields.print_spec, my_fields.further_details |
| `custom.whats_included` | Thành phần trong bộ | list.metaobject_reference | metaobject_definition included_item | kit, refill, fa_kit | T |  | product.what-included, kits.list (nội dung) |
| `custom.faq` | FAQ | list.metaobject_reference | metaobject_definition faq_item | — | T |  | custom.product_faq |
| `custom.downloads` | Tài liệu tải về | list.file_reference | file_type_options ['GenericFile'] | — | T |  | custom.download_content_list |
| `custom.media_blocks` | Khối ảnh/text | list.metaobject_reference | metaobject_definition product_block | — | T |  | my_fields.features_image*, features_imgtxt_*, overview_image*, included_image*, specs_image*, hero_img_mobile, multiphotos.list |
| `custom.overview_video` | Video | metaobject_reference | metaobject_definition video | — | T |  | my_fields.overview_video, my_fields.overview_video_thumbnail, video.videoid |
| `custom.people_capacity` | Số người | number_integer | min 1, max 1000 | kit, refill | F, T | ✓ | people_tag.people, kits.people, my_fields.people, my_fields.people_tag, people.people |
| `custom.supply_days` | Số ngày | number_integer | min 1, max 30 | kit, refill | F | ✓ | text trong title/mô tả |
| `custom.kit_line` | Dòng kit | single_line_text_field | choices: Essential, Deluxe, Tactical, Real Meal, Basic | kit | F, T, BG | ✓ | kits.type, kits.type_1, my_fields.type_of_kit, custom.type_of_kit |
| `custom.kit_container` | Kiểu đựng | single_line_text_field | choices: Backpack, Toilet Bucket, Duffle Bag, Cabinet, Bin, Pouch | kit | F | ✓ | text title, tag GallonBucket/totebag |
| `custom.kit_use` | Mục đích | list.single_line_text_field | choices: Home, Car, School, Workplace, Office, Pet, Travel | kit | F | ✓ | product type School Emergency Kits / Cabinet Group |
| `custom.shelf_life_years` | Hạn dùng (năm) | number_integer | min 1, max 30 | food, water | F | ✓ | custom.shelf_life_years, tag Shelf life N years, text mô tả |
| `custom.servings` | Số khẩu phần | number_integer | min 1 | food | F | ✓ | text title |
| `custom.production_date` | Ngày sản xuất | date |  | — | T, BG |  | giữ key; tag made_in:YYYY-MM |
| `custom.best_before` | Hạn dùng (ghi đè) | date |  | — | T |  | giữ key |
| `custom.calories_total` | Tổng calo | number_integer | min 0 | — | T |  | text mô tả |
| `custom.csa_type` | CSA type | single_line_text_field | choices: Type 1 Personal, Type 2 Basic, Type 3 Intermediate, Refill | — | F | ✓ | custom.csa_type |
| `custom.province` | Tỉnh / quy định | list.single_line_text_field | choices: AB, BC, MB, NB, NL, NS, NT, NU, ON, PE, QC, SK, YT, Federal | — | F | ✓ | custom.province |
| `custom.workplace_size` | Quy mô nơi làm việc | single_line_text_field | choices: 1 worker, 2-5, 2-15, 6-25, 16-50, 26-50, 51-100, 100+ | — | F | ✓ | custom.size |
| `custom.thickness_mil` | Độ dày (mil) | number_decimal | min 1, max 20 | packaging, gloves | F | ✓ | custom.thickness |
| `custom.capacity` | Dung tích | single_line_text_field | choices: 1 oz, 2 oz, 4 oz, 8 oz, 12 oz, 1 Quart, 1/2 Gallon, 1 Gallon, 2 Gallon, 5 Gallon | packaging | F | ✓ | text title, peers.size |
| `custom.bag_style` | Kiểu túi | single_line_text_field | choices: Open End, Ziplock, Stand-up, One Side Clear, Double Sided Clear | — | F | ✓ | product type "… Mylar Bag" |
| `custom.certifications` | Chứng nhận | list.single_line_text_field | choices: CSA Z1220-17, WorkSafeBC, US Coast Guard, ASTM F1989, FDA, Health Canada | — | F, BG | ✓ | tag Approved_by* |
| `custom.breadcrumb_parent` | Breadcrumb cấp 1 (cha) | collection_reference |  | all_active | B |  | tag bc-*, custom.default_breadcrumb_collection, custom.custom_breadcrumb_collection |
| `custom.breadcrumb_child` | Breadcrumb cấp 2 (không bắt buộc) | collection_reference |  | — | B |  | như custom.breadcrumb_parent |
| `pricing.bulk_discount` | Bảng giá sỉ | json | schema xem 02 §3.1 | — | L, T |  | giữ key; tag bulkdisc, gridisc, buy_more, bmsm bỏ |
| `custom.option_display_text` | Chữ hiển thị của option trên site | json | schema xem 02 §5 | — | T |  | chữ nút trong metaobject choose_button, multiple_choice_button |
| `custom.hide_bulk_qty` | Ẩn cột số lượng bảng sỉ | boolean |  | — | T |  | tag bulk_qty_hide |
| `custom.additional_discount_text` | Dòng khuyến mãi thêm | rich_text_field |  | — | T |  | giữ key; tag adisc* (chỉ là class CSS trên thẻ SP) bỏ |
| `custom.hide_in_listing` | Ẩn khỏi danh sách | boolean |  | — | L |  | tag hideproduct |
| `custom.is_gift` | Là quà tặng | boolean |  | — | L |  | tag gift_products_hide |
| `custom.product_tags` | Tag - Message | list.metaobject_reference | metaobject_definition product_tag | — | T, BG |  | theme.label, tag Best_Seller, _label_*, tag Ships in 2 weeks / Ships in 3-4 weeks |
| `custom.available_in_us` | Bán sang Mỹ | boolean |  | — | L, F | ✓ | tag available-in-us |
| `custom.condition` | Tình trạng | single_line_text_field | choices: New, Open Box, Factory Blemished, Slightly Dented | — | BG, F | ✓ | tag blemishedberkey, "open box" trong title |
| `custom.request_pricing` | Liên hệ báo giá | boolean |  | — | L |  | SP giá $0.00 đang bán được |

#### Variant

| namespace.key | Tên trong Admin | Type | Validation | Bắt buộc với | Dùng cho | Filter | Thay cho (key/tag cũ) |
|---|---|---|---|---|---|---|---|
| `custom.pack_quantity` | Số đơn vị trong variant | number_integer | min 1 | — | T (đơn giá) |  | text option Pack |
| `custom.filter_lifespan_gal` | Tuổi thọ lõi lọc (gal) | number_integer | min 1 | — | T |  | option Lifespan: |
| `custom.filtration_rate_gph` | Tốc độ lọc (gal/h) | number_decimal | min 0 | — | T |  | option Filtration Rate: |

#### Collection

| namespace.key | Tên trong Admin | Type | Validation | Bắt buộc với | Dùng cho | Filter | Thay cho (key/tag cũ) |
|---|---|---|---|---|---|---|---|
| `custom.parent_collection` | Collection cha | collection_reference |  | — | B (chỉ trang collection) |  | Navigation.parent, cây menu new-menu |
| `custom.breadcrumb_label` | Tên ngắn trên breadcrumb | single_line_text_field | max 30 | — | B |  | — |
| `custom.collection_type` | Loại collection | single_line_text_field | choices: category, promotion, brand, feed | — | B, sitemap, template |  | — |
| `custom.filter_group` | Nhóm filter | single_line_text_field | choices: kits, food_water, first_aid, ppe, packaging, outdoor, supplies, none | — | F |  | filters.list, handle viết cứng trong collection-grid-filters.liquid |
| `custom.show_subcollections` | Hiện collection con | boolean |  | — | T |  | displaysubcategories.yesorno, displaycategories.yesorno |
| `custom.subcollections` | Collection con (thẻ danh mục) | list.collection_reference | list.max 24 | — | T (thẻ/pill danh mục) |  | 11 loại block thẻ danh mục + ~71 handle viết cứng ×4 file, menu tra theo tên |
| `custom.icon` | Icon danh mục | file_reference | file_type_options ['Image'] | — | T |  | collection.icon |
| `custom.banner` | Banner | file_reference | file_type_options ['Image'] | — | T |  | my_fields.banner, headerimage.url, coverimage.url |
| `custom.banner_mobile` | Banner mobile | file_reference | file_type_options ['Image'] | — | T |  | my_fields.banner_mobile |
| `custom.intro` | Đoạn giới thiệu ngắn | rich_text_field |  | — | T |  | description.short |
| `custom.faq` | FAQ | list.metaobject_reference | metaobject_definition faq_item | — | T |  | section faq trong template collection |
| `custom.request_pricing` | Báo giá | metaobject_reference | metaobject_definition request_pricing (giữ) | — | T |  | giữ |

#### Metaobject

| Metaobject | Field (key · type · bắt buộc) |
|---|---|
| `spec_item` | `label` · single_line_text_field · ✓; `value` · single_line_text_field · ✓; `unit` · single_line_text_field |
| `included_item` | `qty` · number_integer · ✓; `name` · single_line_text_field · ✓; `product` · product_reference |
| `product_tag` | `tag` · single_line_text_field · ✓; `message` · single_line_text_field; `show_on` · single_line_text_field (choices: page, list, both) · ✓ |
| `faq_item` | `question` · single_line_text_field · ✓; `answer` · rich_text_field · ✓ |
| `product_block` | `heading` · single_line_text_field; `text` · rich_text_field; `image` · file_reference; `image_mobile` · file_reference; `layout` · single_line_text_field (choices: image-left, image-right, full) · ✓ |
| `video` | `url` · url · ✓; `thumbnail` · file_reference; `title` · single_line_text_field |
