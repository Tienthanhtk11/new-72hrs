# 14 — Metafield definitions chờ duyệt

Ngày 2026-12-23. 47 definition dưới đây **chưa** được tạo trên store. Tạo definition chỉ thêm ô trống trong Admin, không đổi dữ liệu và không đổi trang đang chạy. Field cũ giữ nguyên.

## Sản phẩm (33)

| Field | Ý nghĩa | Kiểu | Giới hạn |
|---|---|---|---|
| `custom.short_feature_title` | Short feature – tiêu đề | single_line_text_field | max 80 |
| `custom.short_feature` | Short feature | multi_line_text_field | max 300 |
| `custom.key_features` | Key features | list.single_line_text_field | max 120; list.max 10 |
| `custom.specifications` | Thông số | list.metaobject_reference | metaobject spec_item |
| `custom.whats_included` | Thành phần trong bộ | list.metaobject_reference | metaobject included_item |
| `custom.downloads` | Tài liệu tải về | list.file_reference | file: GenericFile |
| `custom.media_blocks` | Khối ảnh/text | list.metaobject_reference | metaobject product_block |
| `custom.overview_video` | Video | metaobject_reference | metaobject video |
| `custom.people_capacity` | Số người | number_integer | min 1; max 1000 |
| `custom.supply_days` | Số ngày | number_integer | min 1; max 30 |
| `custom.kit_line` | Dòng kit | single_line_text_field | chọn: Essential, Deluxe, Tactical, Real Meal, Basic |
| `custom.kit_container` | Kiểu đựng | single_line_text_field | chọn: Backpack, Toilet Bucket, Duffle Bag, Cabinet, Bin, Pouch |
| `custom.kit_use` | Mục đích | list.single_line_text_field | chọn: Home, Car, School, Workplace, Office, Pet, Travel |
| `custom.servings` | Số khẩu phần | number_integer | min 1 |
| `custom.calories_total` | Tổng calo | number_integer | min 0 |
| `custom.provinces` | Tỉnh / quy định (danh sách) | list.single_line_text_field | chọn: AB, BC, MB, NB, NL, NS, NT, NU, ON, PE, QC, SK, YT, Federal |
| `custom.workplace_size` | Quy mô nơi làm việc | single_line_text_field | chọn: 1 worker, 2-5, 2-15, 6-25, 16-50, 26-50, 51-100, 100+ |
| `custom.thickness_mil` | Độ dày (mil) | number_decimal | min 1; max 20 |
| `custom.capacity` | Dung tích | single_line_text_field | chọn: 1 oz, 2 oz, 4 oz, 8 oz, 12 oz, 1 Quart, 1/2 Gallon, 1 Gallon, 2 Gallon, 5 Gallon |
| `custom.bag_style` | Kiểu túi | single_line_text_field | chọn: Open End, Ziplock, Stand-up, One Side Clear, Double Sided Clear |
| `custom.certifications` | Chứng nhận | list.single_line_text_field | chọn: CSA Z1220-17, WorkSafeBC, US Coast Guard, ASTM F1989, FDA, Health Canada |
| `custom.breadcrumb_parent` | Breadcrumb cấp 1 (cha) | collection_reference |  |
| `custom.breadcrumb_child` | Breadcrumb cấp 2 (không bắt buộc) | collection_reference |  |
| `custom.option_display_text` | Chữ hiển thị của option trên site | json |  |
| `custom.hide_bulk_qty` | Ẩn cột số lượng bảng sỉ | boolean |  |
| `custom.hide_in_listing` | Ẩn khỏi danh sách | boolean |  |
| `custom.is_gift` | Là quà tặng | boolean |  |
| `custom.product_tags` | Tag - Message | list.metaobject_reference | metaobject product_tag |
| `custom.available_in_us` | Bán sang Mỹ | boolean |  |
| `custom.condition` | Tình trạng | single_line_text_field | chọn: New, Open Box, Factory Blemished, Slightly Dented |
| `custom.request_pricing` | Liên hệ báo giá | boolean |  |
| `custom.product_banner` | Banner sản phẩm (desktop) | metaobject_reference | metaobject product_banner |
| `custom.product_banner_mobile` | Banner sản phẩm (mobile) | metaobject_reference | metaobject product_banner |

## Variant (3)

| Field | Ý nghĩa | Kiểu | Giới hạn |
|---|---|---|---|
| `custom.pack_quantity` | Số đơn vị trong variant | number_integer | min 1 |
| `custom.filter_lifespan_gal` | Tuổi thọ lõi lọc (gal) | number_integer | min 1 |
| `custom.filtration_rate_gph` | Tốc độ lọc (gal/h) | number_decimal | min 0 |

## Collection (11)

| Field | Ý nghĩa | Kiểu | Giới hạn |
|---|---|---|---|
| `custom.parent_collection` | Collection cha | collection_reference |  |
| `custom.breadcrumb_label` | Tên ngắn trên breadcrumb | single_line_text_field | max 30 |
| `custom.collection_type` | Loại collection | single_line_text_field | chọn: category, promotion, brand, feed |
| `custom.filter_group` | Nhóm filter | single_line_text_field | chọn: kits, food_water, first_aid, ppe, packaging, outdoor, supplies, none |
| `custom.show_subcollections` | Hiện collection con | boolean |  |
| `custom.subcollections` | Collection con (thẻ danh mục) | list.collection_reference | list.max 24 |
| `custom.icon` | Icon danh mục | file_reference | file: Image |
| `custom.banner` | Banner | file_reference | file: Image |
| `custom.banner_mobile` | Banner mobile | file_reference | file: Image |
| `custom.intro` | Đoạn giới thiệu ngắn | rich_text_field |  |
| `custom.faq` | FAQ | list.metaobject_reference | metaobject faq_item |

## Đã có trên store, dùng lại (7)

`custom.csa_type`, `custom.shelf_life_years`, `custom.production_date`, `custom.best_before`, `custom.additional_discount_text`, `pricing.bulk_discount`, và `custom.request_pricing` của collection.

## Metaobject đã tạo ngày 2026-12-23, đang trống (7)

`spec_item`, `included_item`, `product_tag`, `faq_item`, `product_block`, `video`, `product_banner`. Đề xuất: giữ cả 7, vì khớp kế hoạch và các metafield ở trên trỏ vào chúng. `product_banner` có thừa ô `image_mobile`: banner mobile đã chọn riêng bằng `custom.product_banner_mobile`, nên theme không đọc ô này.

## Khác với tài liệu cũ

- `custom.provinces` là field mới. `custom.province` đang có dữ liệu ở 74 sản phẩm, kiểu một giá trị, và không đổi kiểu tại chỗ được.
- Bỏ `custom.faq` của sản phẩm. FAQ chỉ còn ở collection.
- Thêm 2 field banner theo mock v6.
