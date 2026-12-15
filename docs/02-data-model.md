# 02 — Mô hình dữ liệu

**Kết luận:** Mọi sản phẩm dùng chung một schema, gồm 39 product metafield, 3 variant metafield và 5 metaobject. Bộ này đi kèm 12 collection metafield. **Product type** là "dòng SP": nó quyết định template và các field bắt buộc. **Category** (Shopify taxonomy) là bắt buộc và quyết định filter chuẩn. Option variant theo 10 tên chuẩn, đã map 2435/2435 variant. SP anh em gom bằng **Combined Listings**.

Nguồn máy đọc được: [`config/metafield-definitions.json`](config/metafield-definitions.json), sinh từ `audit/defs_spec.py`. Script tạo definition ([08](08-migration-plan.md)) đọc file này. Bảng ở §3 sinh từ cùng nguồn. Khi sửa field, sửa `defs_spec.py` rồi chạy lại.

Chi tiết đi kèm:
- Đối chiếu option cũ → mới: [`option-value-mapping.csv`](option-value-mapping.csv)
- Nhóm SP anh em: [`product-families.csv`](product-families.csv)
- Bảng giữ/đổi/xoá cho toàn bộ ~250 key metafield cũ: `audit/architecture.md` §1

---

## 1. Quy tắc chung

| Quy tắc | Chi tiết |
|---|---|
| Namespace | `custom.*`: mọi field của 72hrs. `shopify.*`: category metafield chuẩn. `pricing.bulk_discount`: giữ tên cũ vì app/checkout có thể đang đọc (câu hỏi Q4). Namespace của app (`reviews.*`, `stamped.*`, `okendo.*`, `google.*`, `mm-google-shopping.*`, `mc-facebook.*`, `freightcom.*`, `redo.*`, `ExtraProductOptions.*`, `ultraseo.*`): không sửa tay. |
| Đặt tên key | `snake_case`, tiếng Anh, danh từ. Đơn vị đặt ở cuối key: `_days`, `_years`, `_mil`, `_gal`, `_cad`. Boolean bắt đầu bằng động từ hoặc tính từ: `hide_`, `is_`, `show_`, `available_`. |
| Kiểu dữ liệu | Dùng làm filter → `number_*` hoặc `single_line_text_field` có `choices`. Trỏ tới đối tượng → `*_reference`. Không dùng `json` cho dữ liệu admin phải sửa tay, trừ `pricing.bulk_discount`. |
| Pin trong Admin | Pin mọi field ở §3 theo thứ tự trong bảng. Field của app không pin. |
| Storefront access | `PUBLIC_READ` cho mọi field theme đọc. Search & Discovery chỉ lọc được field có quyền này. |
| Category | Bắt buộc với mọi SP. Chọn node sâu nhất phù hợp. Không chọn node lá "Uncategorized". Hiện 541/699 SP active đang không có category hoặc để "Uncategorized". |
| Product type | Là "dòng SP" (§2.2), chọn trong 17 giá trị. Quyết định template và field bắt buộc. Không dùng làm filter. |
| Tag | Chỉ cho search và marketing. Theme không đọc tag. |

## 2. Field chuẩn của sản phẩm

### 2.1 Title: mẫu đặt tên theo dòng sản phẩm

Quy tắc chung:
- Không ghi giá, không ghi "copy", "test", "old", "open box".
- Hàng open box / blemished là SP riêng, có metafield `custom.condition`.
- Số lượng ghi đúng một lần, ở cuối.

| Dòng | Mẫu | Ví dụ |
|---|---|---|
| Emergency kit | `{Brand} {Line} {Container} Emergency Survival Kit - {N} Person` | 72HRS Deluxe Backpack Emergency Survival Kit - 2 Person |
| Cabinet / School kit | `{Brand} {Use} Emergency Kit - {N} Person` | 72HRS Cabinet Emergency Kit - 40 Person |
| Food | `{Brand} {Product} - {Servings} Servings` (+ `, {N}-Year Shelf Life` nếu có) | 72HRS Freeze-Dried Fruit & Vegetable Mix Bucket - 64 Servings |
| First aid kit | `{Jurisdiction} {Type} First Aid Kit - {Container}` | BC Basic WorkSafeBC First Aid Kit - Plastic Box |
| First aid supply | `{Product} ({Size}) - {Pack} - {Brand}` | Gauze Pad (4" x 4"), 12-Ply - Pack of 100 - Dukal |
| Mylar / pouch | `{Capacity} {Style} Mylar Bag - {Mil} Mil ({W" x H"}) - {Pack}` | 1 Gallon Ziplock Mylar Bag - 5.0 Mil (10" x 14" x 4") - Case of 500 |
| Gloves / PPE | `{Color} {Material} Gloves - {Mil} Mil - {Pack}` | Black Nitrile Gloves - 4.0 Mil - Case of 10 x 100 |
| Water filter | `{Brand} {Model} Water Filter System - {Capacity}` | Big Berkey Water Filter System - 2.25 Gallon |

Khi SP có variant thì title không chứa giá trị của option (Size, Color, Pack Size…). Giá trị đó nằm ở option.

### 2.2 Product type = dòng SP (17 giá trị)

Hiện có 65 giá trị lộn xộn (#10 Can / #10 Cans, "Deluxe Group"…), 405 SP active để trống. Bản mới:

| Product type | Mã dòng (dùng trong §4) | Template | Ví dụ |
|---|---|---|---|
| Emergency Kit | kit | product.kit | Backpack kit, cabinet kit, car kit |
| Kit Refill | refill | product.kit | Food and Water Refill Kit |
| Food | food | product.food | Mountain House, MRE, ration bar |
| Water | water | product.food | SOS water pouch |
| Water Filtration | filtration | product.water | Berkey, LifeStraw |
| First Aid Kit | fa_kit | product.first-aid | CSA, provincial kits |
| First Aid Supply | fa_supply | product.first-aid | Gauze, bandage, splint |
| PPE | ppe | product.supplies | Mask, face shield, sanitizer |
| Gloves | gloves | product.supplies | Nitrile, vinyl |
| Food Storage Packaging | packaging | product.supplies | Mylar bag, bucket, lid, O2 absorber |
| Tools & Gear | gear | product | Multitool, rope, cot |
| Lighting & Power | gear | product | Radio, flashlight |
| Shelter & Warmth | gear | product | Tent, blanket |
| Hygiene & Sanitation | gear | product | Toilet bag, tissue |
| Pet | gear | product | Pet kit, dog toy |
| Gift Card | service | product.gift-card | — |
| Service | service | product | Phí ship, gói bảo hiểm đổi trả do app tạo |

### 2.3 Các field khác

| Field | Quy tắc |
|---|---|
| Vendor | Tên hãng chuẩn, không ký hiệu ™/®: `72HRS`, `Ready First Aid`, `Mountain House`, `ReadyWise`, `Datrex`, `S.O.S`… Gộp `72hours.ca` vào `72HRS`. |
| Category | Bắt buộc. Hiện 541 SP active đang là "Uncategorized" hoặc trống. Category quyết định filter chuẩn nào xuất hiện. |
| Handle | Khớp title. Không có `-copy`, `-1`. Đổi handle thì phải tạo URL redirect. |
| SEO title | ≤ 60 ký tự. Mặc định = title. Không copy từ SP khác (audit có 27 lỗi SEO sai sản phẩm). |
| SEO description | 120–160 ký tự. Số liệu phải khớp title và spec (số người, số ngày, pack). |
| Images | ≥ 1 ảnh, alt bắt buộc. Ảnh variant gán vào variant. |
| Description | Rich text. Không chứa bảng spec hoặc danh sách thành phần (2 phần này có field riêng ở §3). |

---

---

## 3. Definitions

Cột **Dùng cho**: F = filter, B = breadcrumb, T = template, BG = badge/nhãn, L = logic (giá, ẩn/hiện), card = thẻ SP ở trang danh sách. Cột **Bắt buộc với** dùng mã dòng ở §2.2. `all_active` nghĩa là mọi SP active trừ dòng `service`.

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
| `custom.breadcrumb_child` | Breadcrumb cấp 2 (con) | collection_reference |  | all_active | B |  | như custom.breadcrumb_parent |
| `pricing.bulk_discount` | Bảng giá sỉ | json | schema xem 02 §3.1 | — | L, T |  | giữ key; tag bulkdisc, gridisc, buy_more, bmsm bỏ |
| `custom.option_display_text` | Chữ hiển thị của option trên site | json | schema xem 02 §5 | — | T |  | chữ nút trong metaobject choose_button, multiple_choice_button |
| `custom.hide_bulk_qty` | Ẩn cột số lượng bảng sỉ | boolean |  | — | T |  | tag bulk_qty_hide |
| `custom.additional_discount_text` | Dòng khuyến mãi thêm | rich_text_field |  | — | T |  | giữ key; tag adisc* (chỉ là class CSS trên thẻ SP) bỏ |
| `custom.hide_in_listing` | Ẩn khỏi danh sách | boolean |  | — | L |  | tag hideproduct |
| `custom.is_gift` | Là quà tặng | boolean |  | — | L |  | tag gift_products_hide |
| `custom.lead_time_days` | Thời gian giao (ngày) | number_integer | min 0, max 60 | — | T, F | ✓ | tag Ships in 2 weeks / Ships in 3-4 weeks |
| `custom.available_in_us` | Bán sang Mỹ | boolean |  | — | L, F | ✓ | tag available-in-us |
| `custom.badge` | Nhãn trên thẻ SP | single_line_text_field | choices: Best Seller, New, Sale, Bundle Deal, Made in Canada | — | BG |  | theme.label, tag Best_Seller, _label_* |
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
| `faq_item` | `question` · single_line_text_field · ✓; `answer` · rich_text_field · ✓ |
| `product_block` | `heading` · single_line_text_field; `text` · rich_text_field; `image` · file_reference; `image_mobile` · file_reference; `layout` · single_line_text_field (choices: image-left, image-right, full) · ✓ |
| `video` | `url` · url · ✓; `thumbnail` · file_reference; `title` · single_line_text_field |

Ghi chú:
- `custom.csa_type`, `custom.province`, `custom.workplace_size` chỉ bắt buộc với SP `fa_kit` theo luật tỉnh/CSA. Script kiểm tra đọc Category để biết SP nào thuộc diện này.
- `custom.bag_style` bắt buộc với túi mylar (Category "Food Storage Bags"), không bắt buộc với xô và nắp.
- Ngưỡng free ship và thông báo giao hàng chung là **theme setting** (theo market), không phải metafield. Theme cũ viết cứng "$99.99" ở 3 file.
- Không còn `custom.primary_collection` và `custom.show_in_breadcrumb` (có trong bản trước 2026-12-15): breadcrumb SP dùng `custom.breadcrumb_parent` + `custom.breadcrumb_child`.
- Không còn `custom.product_group`: SP anh em dùng Combined Listings (§6).
- Không còn `custom.related_products` / `custom.buy_it_with`: "mua kèm" dùng **complementary products** của Search & Discovery (metafield chuẩn `shopify--discovery--product_recommendation.complementary_products`, theme gọi Recommendations API với `intent=complementary`).

### 3.1 Bảng giá sỉ `pricing.bulk_discount`

Schema `pricing.bulk_discount`: giữ tên khoá cũ để không phá app/checkout đang đọc.

```json
{
  "type": "array",
  "minItems": 2,
  "items": {
    "type": "object",
    "required": ["qtyBreakpoint", "priceAfterDiscount"],
    "properties": {
      "qtyBreakpoint": { "type": "integer", "minimum": 1 },
      "priceAfterDiscount": { "type": "number", "minimum": 0 },
      "bulkPrice": { "type": "number", "minimum": 0 },
      "variantId": { "type": "integer" }
    }
  }
}
```

`priceAfterDiscount` là giá khách trả (cột **Your Price**). `bulkPrice` là giá trước giảm của bậc đó (cột **Regular Price**, gạch ngang), không bắt buộc. Khoá `bulkPrice` đã có sẵn trong dữ liệu của 25 SP.

Cách tính (chốt 2026-12-15, sửa 2026-12-16: bỏ cột % tiết kiệm):

| Mục | Quy tắc |
|---|---|
| Phạm vi bậc | Bậc theo **từng variant**. Bậc có `variantId` chỉ áp cho variant đó. Variant không có bậc riêng thì dùng các bậc không có `variantId`. |
| Đếm số lượng | Đếm **riêng từng variant**, không cộng dồn giữa các variant. Ví dụ 5 hộp size M + 5 hộp size L là 2 lần mức "5", không phải mức "10". |
| Cột Regular Price | Lấy từ `bulkPrice` của từng bậc. Không bậc nào có thì ẩn cả cột. |
| Khoảng số lượng | Tự suy ra: từ `qtyBreakpoint` tới bậc kế tiếp trừ 1. Bậc cuối là `N+`. Không nhập tay. |
| Bậc cuối | Giá hiện màu đỏ. |

Ví dụ `fire-blanket-1-8-m-x-1-8-m-72hrs`: 1 - 5: ~~$53.99~~ $27.00; 6 - 15: ~~$52.91~~ $26.46; 51 +: ~~$49.79~~ $24.90.

Quy tắc kiểm tra (Shopify không tự kiểm được, chạy trong script kiểm tra ở §7):
- Bậc đầu có `qtyBreakpoint = 1` và giá bằng giá variant. Audit có 21 lỗi chỗ này.
- Các bậc sau có giá giảm dần.
- `bulkPrice`, nếu có, phải cao hơn `priceAfterDiscount` của cùng bậc.
- Các quy tắc trên kiểm riêng cho từng variant.
- SP có variant khác giá nhau: mỗi variant phải có bậc riêng (`variantId`). Bậc dùng chung chỉ hợp lệ khi các variant dùng nó có cùng giá.
- `variantId` phải là variant còn tồn tại của SP.


### 3.2 Category metafield dùng làm filter

`shopify.color-pattern`, `shopify.material`, `shopify.age-group`, `shopify.dietary-preferences`, `shopify.first-aid-kit-usage`, `shopify.size`… Field nào xuất hiện tuỳ theo Category của SP. Option Color/Size/Age Group/Material của variant link vào các field này (§5).

---

## 4. Field bắt buộc theo dòng SP

Script kiểm tra ([08](08-migration-plan.md) §5) đọc bảng này. SP active thiếu field bắt buộc sẽ bị báo lỗi.

| Field | kit | refill | food | water | filtration | fa_kit | fa_supply | ppe | gloves | packaging | gear | service |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `custom.short_feature` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `custom.key_features` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `custom.whats_included` | ✓ | ✓ |  |  |  | ✓ |  |  |  |  |  |  |
| `custom.people_capacity` | ✓ | ✓ |  |  |  |  |  |  |  |  |  |  |
| `custom.supply_days` | ✓ | ✓ |  |  |  |  |  |  |  |  |  |  |
| `custom.kit_line` | ✓ |  |  |  |  |  |  |  |  |  |  |  |
| `custom.kit_container` | ✓ |  |  |  |  |  |  |  |  |  |  |  |
| `custom.kit_use` | ✓ |  |  |  |  |  |  |  |  |  |  |  |
| `custom.shelf_life_years` |  |  | ✓ | ✓ |  |  |  |  |  |  |  |  |
| `custom.servings` |  |  | ✓ |  |  |  |  |  |  |  |  |  |
| `custom.thickness_mil` |  |  |  |  |  |  |  |  | ✓ | ✓ |  |  |
| `custom.capacity` |  |  |  |  |  |  |  |  |  | ✓ |  |  |
| `custom.breadcrumb_parent` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| `custom.breadcrumb_child` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| Category (Shopify) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| SKU mọi variant | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| ≥ 1 ảnh có alt | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |  |

---

## 5. Variant và option (phủ 2435/2435 variant)

**Chữ hiển thị trên site** (2026-12-16): giá trị option dùng cho filter, SKU và đơn hàng. Muốn nút trên trang SP hiện chữ khác thì điền `custom.option_display_text`, ví dụ `{"Pack Size": {"Case of 1000": "Case of 1000 (10 boxes)"}}`. Trống thì hiện giá trị option. Variant và link `?variant=…` không đổi. Với SP anh em (Combined Listings), chữ trên nút là giá trị option của SP cha, sửa được mà không đổi SP được link tới.

### 5.1 Option name được phép

| Option | Giá trị cho phép | Link với (Shopify linked option) | Ghi chú |
|---|---|---|---|
| **Size** | Chữ: `XS, S, M, L, XL, XXL`. Kích thước: `8 ft x 10 ft`, `4 in x 4 in`, `1.2 m x 1.2 m`. Theo máy: `Small (Travel Berkey)` | shopify.size (quần áo, găng) | Không dùng Small/Medium/X-Large dài dòng. Không để màu hay pack ở đây. |
| **Color** | Tên hiển thị tự do (`Hi-Viz Orange`, `Carbon`), mỗi giá trị gán 1 base color | **shopify.color-pattern** (metaobject: label + base color) | Base color dùng cho filter màu. |
| **Pack Size** | `Single`, `Pack of N`, `Box of N`, `Case of N`, `Case of N x M` | — | Không ghi giá (`Pack of 10 at $3.25` sai). Số đơn vị ghi vào variant metafield `custom.pack_quantity`. |
| **Number of People** | số nguyên `1`–`1000` | — | Chỉ dùng khi SP gộp kit nhiều cỡ người trong 1 SP (hiện có 1 SP). Mặc định tách SP và gộp bằng Combined Listings, xem §6. |
| **Capacity** | `1 oz`, `2 oz`, `1 Quart`, `1/2 Gallon`, `1 Gallon`, `5 Gallon` | — | Túi, xô. |
| **Age Group** | `Adult`, `Youth`, `Child` | shopify.age-group | Đang bị để nhầm ở Size. |
| **Material** | ví dụ `50% Wool`, `80% Wool` | shopify.material | |
| **Style** | danh sách riêng theo SP (`Folded`, `Rolled`, `Vacuum Sealed`, `Blue LED`, `Tiger`…) | — | Chỉ dùng khi không hợp option nào ở trên. |
| **Filter Elements** | `2 Black Berkey Elements`, `4 …`, `6 …`, `8 …` | — | Riêng máy lọc Berkey. |
| **Denominations** | `$25.00`… | — | Chỉ gift card. |
| (app) **Price** | `$1.00`… | — | Chỉ 3 SP UNLISTED do app bảo hiểm đổi trả tạo. Không sửa. |

Quy tắc:
1. **Tối đa 3 option**, theo thứ tự: trục chính khách chọn (Size / Capacity / Number of People) → Color → Pack Size.
2. **Không có giá trong option value.** Giá nằm ở variant price. Hiện có 43 giá trị khác nhau đang chứa `$`.
3. **Không có tiền tố** kiểu "1. Choose Color" hay "Choose Size". Không có dấu `:`. Viết hoa chữ đầu như bảng trên.
4. **Option phải là thứ khách chọn.** Thông số đi theo lựa chọn (lifespan, filtration rate) lưu ở variant metafield (§3, bảng Variant).
5. **SP chỉ 1 variant thì không có option**, tức variant `Default Title` (hiện 1654/1840 SP). Thông tin như màu, cỡ, pack nằm ở title và metafield/category metafield, không tạo option 1 giá trị. Hiện có 29 SP đang có option nhưng chỉ có 1 variant, cần bỏ option.
6. **Variant nào cũng có SKU** (hiện 378 variant đang thiếu SKU). SKU duy nhất toàn store.
7. **Ảnh variant** gán cho từng variant màu.

### 5.2 Đối chiếu tên option hiện tại → tên mới

Chi tiết từng giá trị, từng SP nằm ở [`option-value-mapping.csv`](option-value-mapping.csv) (2471 dòng; cột `new_name`, `new_value`, `base_color`, `rule`).

| Tên hiện tại | Variant | → Tên mới | Cách đổi giá trị |
|---|---|---|---|
| Title = `Default Title` | 1654 SP | (không option) | giữ |
| Title (có giá trị khác) | 41 | Pack Size / Filter Elements / Style / Size | `Pack of 100 at $12.99` → `Pack of 100`; `2 Black Berkey Elements ($530.00)` → `2 Black Berkey Elements`; `Without Lights ($30.00)` → Style `Without Lights`; `7.5" - For Travel Berkey…($70.00)` → Size `7.5 in (Travel Berkey and Big Berkey)` |
| Title: | 7 | Filter Elements | như trên |
| Size | 279 | Size / Pack Size / Color / Age Group / Capacity | `Medium` → `M`, `X-Large`/`Extra Large`/`X Large` → `XL`; `8' x 10'` → `8 ft x 10 ft`; `Pack of 10 at $3.25` → Pack Size `Pack of 10`; `1 Tube`/`100 Tubes`/`30 PCS of Mask` → Pack Size; `Hi-Viz Blue`/`Tactical Black` → Color; `Adult`/`Youth`/`Child`/`Kids` → Age Group; `1oz`…`12oz` → Capacity `1 oz` |
| size | 7 | — | 2 SP: `test-product` và 1 bản copy archived (giá trị `a`, `b`), xoá SP |
| Small | 1 | (không option) | SP chỉ 1 variant |
| Choose Size | 6 | Size | `XX Large` → `XXL`; `16 Feet` → `16 ft` |
| Color, Colour, Colours | 171 | Color | `Black Backing` → `Black`; tên marketing giữ nguyên (`Carbon`, `Wildberry`) và gán base color |
| 1. Choose Color | 8 | Style | `Deluxe Red`, `Tactical Black` (dòng kit + màu). Nên tách SP, xem §6 |
| 2. Choose Number of People | 8 | Number of People | `1`–`4` |
| Pack | 52 | Pack Size / Style / Color + Style / Pack Size + Size | `Individual`/`1 Bottle` → `Single`; `Case of 6` giữ; `Pack of 12 / small` → Pack Size `Pack of 12` + Size `S`; `Orange Rolled` → Color `Orange` + Style `Rolled`; `Vacuum Sealed` → Style |
| Pack of, Pack Of, Choose Pack | 55 | Pack Size | `12-PACK` → `Pack of 12` |
| Package | 7 | Pack Size | `1 Box (100 Pieces/Box)` → `Box of 100`; `10 Boxes (100 Pieces/Box)` → `Case of 10 x 100`; `50 Masks` → bỏ option (1 variant) |
| Fluoride and Arsenic Reductions Options | 5 | Pack Size | `4 Fluoride and Arsenic Reductions` → `Pack of 4` |
| Lifespan:, Filtration Rate: | 46 | bỏ option → variant metafield | `6000 gal.` → `custom.filter_lifespan_gal = 6000`; `7.0  gal. per hour` → `custom.filtration_rate_gph = 7.0` |
| Style | 4 | Style / Material | `Tiger`, `Rabbit` giữ; `50%` → Material `50% Wool` |
| Denominations | 4 | Denominations | giữ (gift card) |
| Price | 232 | giữ | SP app (UNLISTED), không đụng |

**Độ phủ: 2435/2435 variant (100%) đã có tên và giá trị mới. Không còn giá trị nào chưa map.**

Còn cần người chọn tay: base color cho 12 tên màu marketing (Adventure, Big Adventure, Fractile, Give Back, Impact, Matrix, Mountain, StayGlow, Stormy, Sunset, Tamale, Wild). Trong CSV các dòng này ghi `CẦN CHỌN`.

---

---

## 6. SP anh em: Combined Listings (đã quyết định 2026-12-11)

**Hiện trạng:** 94 nhóm (393 SP) đang nối với nhau bằng 9 cách: metaobject `custom.choose_button`, `custom.multiple_choice_button`, `custom.deluxe_multi_choices`, `custom.multiple_size`; chuỗi text `peers.size`, `peers.colour`, `peers.colours`, `peersz.color`; `kits.list`. Danh sách nhóm ở [`product-families.csv`](product-families.csv).

| Trục khác nhau (ước lượng từ handle) | Số nhóm |
|---|---|
| Pack Size (bundle / case) | 17 |
| Color | 17 |
| Color + Pack Size | 8 |
| Number of People (kit 1/2/3/4 người) | 8 |
| Capacity/Size (+ màu/pack) | 8 |
| Cần người xác định | 36 |

### 6.1 Cách dựng

- Mỗi nhóm có **1 SP cha** (combined listing parent) tạo bằng app Combined Listings của Shopify (cần Shopify Plus).
- Mỗi SP con giữ nguyên handle, SKU, tồn kho, SEO, ảnh và metafield riêng.
- SP cha khai báo option (ví dụ `Number of People`: 1, 2, 3, 4). Mỗi giá trị option trỏ tới 1 SP con.
- Tên option của SP cha phải theo §5.1.
- Theme vẽ bộ chọn từ `product.options_with_values`. Với combined listing, mỗi option value có `product_url` trỏ sang SP con. Theme chuyển trang hoặc tải lại phần thông tin SP khi khách chọn.
- Filter, search và collection hiển thị theo cấu hình của Combined Listings. Theme không cần logic riêng.

### 6.2 Quy tắc chọn: Combined Listing hay 1 SP nhiều variant

| Trường hợp | Chọn |
|---|---|
| Các SP khác thành phần, cần URL/SEO riêng (kit 1/2/3/4 người, kit Deluxe/Tactical) | Combined Listing |
| Chỉ khác màu nhưng mỗi màu có ảnh, SEO, tồn kho riêng và đang bán tốt (lid, radio) | Combined Listing |
| Chỉ khác pack/size, cùng mô tả và ảnh (túi mylar Bundle of 50 / Case of 500) | Gộp thành 1 SP nhiều variant (Pack Size), redirect URL cũ. Cần chủ store quyết định (Q6). |
| SP `72hrs-deluxe-backpack-emergency-survival-kit` (hiện là 1 SP có option Color + Number of People) | Tách thành SP con, gom bằng Combined Listing |

### 6.3 Cần kiểm chứng trước khi làm

| # | Việc | Trạng thái |
|---|---|---|
| V1 | Store đúng là Shopify Plus và cài được app Combined Listings | Chưa kiểm chứng trong code. Giả định A1. |
| V2 | Bản Expanse dùng cho theme mới có hỗ trợ combined listing trên PDP và thẻ SP không. Expanse 7.0.0 (2025-06) có ghi "listings theme directory", chưa rõ có liên quan không. | Chưa rõ, cần đọc release notes |
| V3 | Giới hạn của Combined Listings: số SP con, SP con có được có variant riêng không, các app (review, subscription, giá sỉ) xử lý thế nào | Cần đọc tài liệu Shopify trước khi dựng 94 nhóm |

---

## 7. Quy trình tạo SP mới và checklist kiểm tra

**Tạo SP:**
1. Chọn **Category** trước. Admin sẽ hiện đúng category metafield (màu, chất liệu…).
2. Đặt **Title** theo mẫu ở §2.1. Chọn **Product type** và **Vendor** trong danh sách cho phép.
3. Chọn **Template** theo dòng SP ([05](05-theme-architecture.md) §4).
4. Tạo **option** theo §5.1. Option Color chọn từ danh sách màu chuẩn (linked). Không ghi giá vào option. SP 1 variant thì không tạo option.
5. Điền **SKU**, giá, tồn kho cho từng variant. Gán ảnh cho variant màu.
6. Điền metafield bắt buộc theo dòng SP (§4): kit thì people_capacity, supply_days, kit_line; food thì servings, shelf_life_years…
7. Chọn **Breadcrumb cấp 1 (cha)** và **Breadcrumb cấp 2 (con)**.
8. Nếu có SP anh em: thêm vào combined listing của SP cha (§6).
9. Nếu bán sỉ: điền `pricing.bulk_discount` cho từng variant, bậc 1 bằng giá variant.
10. Kiểm tra SEO title/description khớp số liệu, ảnh có alt.

**Checklist tự động** (chạy lại script audit mỗi tuần hoặc trước khi publish). SP bị đánh lỗi khi:
- Thiếu Category, Product type, breadcrumb_parent, breadcrumb_child, SKU, ảnh hoặc alt.
- Option name ngoài danh sách §5.1, hoặc option value chứa `$`.
- Số người/số ngày/pack trong title khác metafield hoặc SEO.
- Bậc 1 giá sỉ khác giá variant, hoặc giá sỉ không giảm dần.
- Giá $0.00 mà `custom.request_pricing` không bật.
- Mô tả hoặc SEO giống hệt SP khác.
- Còn tag logic cũ (`bc-*`, `bulkdisc`, `adisc*`, `Ships in…`).

---
