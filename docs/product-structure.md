> **Lưu ý (2026-12-11, bản 2):** Nội dung file này đã được gộp và cập nhật vào bộ tài liệu mới: [02-data-model.md](02-data-model.md) (field, option, Combined Listings), [03](03-catalog-and-navigation.md) (breadcrumb), [04](04-filter-and-search.md) (filter), [05](05-theme-architecture.md) (template), [08](08-migration-plan.md) (chuyển đổi). Khi hai nơi khác nhau thì theo bộ mới. Ví dụ: `custom.product_group`, `custom.additional_discount` và `custom.primary_collection` không còn dùng.

# 72hours.ca — Cấu trúc sản phẩm mới

Bản 1 · 2026-12-11 · Đây là đặc tả đề xuất, chưa có gì thay đổi trên store.

Nguồn số liệu: bản crawl ngày 2026-12-11 gồm 1840 sản phẩm, 2435 variant, 396 collection, metafield definitions, menu `new-menu`, code theme cũ (`old-code/`).

File đi kèm:

| File | Nội dung |
|---|---|
| `docs/option-value-mapping.csv` | Đối chiếu từng option name/value hiện tại → tên/giá trị mới, theo từng sản phẩm. Phủ 2435/2435 variant. |
| `docs/product-families.csv` | 94 nhóm sản phẩm anh em (393 SP) đang được nối với nhau bằng nút/metafield, kèm trục biến thể đề xuất. |
| `audit/breadcrumb-proposal.csv` | Đề xuất `primary_collection` cho từng sản phẩm. |
| `audit/architecture.md` | Bảng giữ/đổi/gộp/xoá cho toàn bộ metafield cũ (chi tiết từng key). |

---

## 1. Nguyên tắc

1. **Không dùng tag cho logic.** Tag chỉ còn dùng để tìm kiếm và marketing. Filter, breadcrumb, badge, ẩn/hiện, giá sỉ, thời gian giao đều đọc từ metafield.
2. **Mỗi field logic là một metafield có definition**: có kiểu dữ liệu, có validation (`choices`, min/max, regex) và được pin trong Admin. Field không có definition thì theme không đọc.
3. **Mỗi thông tin chỉ có một nguồn.** Ví dụ "số người" hiện nằm ở 5 field. Bản mới chỉ còn `custom.people_capacity`.
4. **Mọi sản phẩm phải có Shopify Category** (Standard Product Taxonomy). Category là nguồn của category metafield `shopify.*`: color-pattern, material, age-group, dietary-preferences, first-aid-kit-usage… Các field này dùng làm filter chuẩn và để link option màu.
5. **Theme đọc dữ liệu**, không đọc handle. Không còn `if collection.handle == '…'` hay `if product.tags contains '…'` trong theme.
6. **Option variant chỉ để khách chọn.** Option không chứa giá. Thông số đi kèm variant (lifespan, filtration rate) lưu ở variant metafield.
7. **Không xoá gì trước khi theme mới chạy ổn.** Dữ liệu cũ giữ song song cho tới khi cắt chuyển xong.

---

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

### 2.2 Product type: danh sách cho phép (chỉ để báo cáo, không làm filter)

Hiện có 65 giá trị lẫn lộn (#10 Can / #10 Cans, "Deluxe Group"…), 405 SP active đang để trống. Bản mới gồm 17 giá trị:

`Emergency Kit` · `Kit Refill` · `Food` · `Water` · `Water Filtration` · `First Aid Kit` · `First Aid Supply` · `PPE` · `Gloves` · `Food Storage Packaging` · `Tools & Gear` · `Lighting & Power` · `Shelter & Warmth` · `Hygiene & Sanitation` · `Pet` · `Gift Card` · `Service`

`Service` dùng cho phí ship, gói bảo hiểm đổi trả do app tạo.

### 2.3 Các field khác

| Field | Quy tắc |
|---|---|
| Vendor | Tên hãng chuẩn, không ký hiệu ™/®: `72HRS`, `Ready First Aid`, `Mountain House`, `ReadyWise`, `Datrex`, `S.O.S`… Gộp `72hours.ca` vào `72HRS`. |
| Category | Bắt buộc. Hiện 541 SP active đang là "Uncategorized" hoặc trống. Category quyết định filter chuẩn nào xuất hiện. |
| Handle | Khớp title. Không có `-copy`, `-1`. Đổi handle thì phải tạo URL redirect. |
| SEO title | ≤ 60 ký tự. Mặc định = title. Không copy từ SP khác (audit có 27 lỗi SEO sai sản phẩm). |
| SEO description | 120–160 ký tự. Số liệu phải khớp title và spec (số người, số ngày, pack). |
| Images | ≥ 1 ảnh, alt bắt buộc. Ảnh variant gán vào variant. |
| Description | Rich text. Không chứa bảng spec hoặc danh sách thành phần (2 phần này có field riêng ở mục 3). |

---

## 3. Product metafield definitions

Cột **Dùng cho**: F = filter, B = breadcrumb, T = template, BG = badge/nhãn, L = logic (giá, ẩn/hiện).

### 3.1 Nội dung

| namespace.key | Tên trong Admin | Type | Validation | Bắt buộc | Dùng cho | Thay cho (key cũ) |
|---|---|---|---|---|---|---|
| custom.short_feature_title | Short feature – tiêu đề | single_line_text_field | max 80 | — | T, thẻ SP | my_fields.brief_title, custom.brief_title_2 |
| custom.short_feature | Short feature | multi_line_text_field | max 300 | ✓ (SP active) | T, thẻ SP | my_fields.overview_text, navigation.description |
| custom.key_features | Key features | list.single_line_text_field | mỗi dòng max 120, tối đa 10 | ✓ | T | my_fields.key_features (đang lẫn HTML/markdown), my_fields.product_feature |
| custom.specifications | Thông số | list.metaobject_reference → `spec_item` | — | — | T | Product.specifications, product.specifications, products.specifications, product.prod-specifications, my_fields.spec_table, my_fields.specs_text, my_fields.food_specs… (10 namespace) |
| custom.whats_included | Thành phần trong bộ | list.metaobject_reference → `included_item` | — | ✓ (kit) | T | product.what-included, kits.list (phần nội dung), danh sách trong description |
| custom.faq | FAQ | list.metaobject_reference → `faq_item` | — | — | T | custom.product_faq |
| custom.downloads | Tài liệu tải về | list.file_reference | pdf | — | T | custom.download_content_list |
| custom.media_blocks | Khối ảnh/text | list.metaobject_reference → `product_block` | — | — | T | my_fields.features_image*, features_imgtxt_*, overview_image*, included_image*, specs_image*, hero_img_mobile (16 key) |
| custom.overview_video | Video | metaobject_reference → `video` | — | — | T | my_fields.overview_video, overview_video_thumbnail, video.videoid |

Metaobject đi kèm:
- `spec_item`: `label` (single_line), `value` (single_line), `unit` (single_line, tuỳ chọn).
- `included_item`: `qty` (integer), `name` (single_line), `product` (product_reference, tuỳ chọn, để link sang SP lẻ).
- `faq_item`: `question`, `answer` (rich text).
- `product_block`: `image`, `image_mobile`, `heading`, `text`, `layout` (choices: image-left, image-right, full).

### 3.2 Thông số dùng làm filter

| namespace.key | Tên | Type | Validation / choices | Bắt buộc khi | Dùng cho | Thay cho |
|---|---|---|---|---|---|---|
| custom.people_capacity | Số người | number_integer | 1–1000 | Category = emergency kit | F, T | people_tag.people, kits.people, my_fields.people, my_fields.people_tag, people.people |
| custom.supply_days | Số ngày | number_integer | 1–30 | kit, food bucket | F | text trong title/mô tả |
| custom.kit_line | Dòng kit | single_line_text_field | choices: Essential, Deluxe, Tactical, Real Meal, Basic | kit | F, T, BG | kits.type, kits.type_1, my_fields.type_of_kit, custom.type_of_kit |
| custom.kit_container | Kiểu đựng | single_line_text_field | choices: Backpack, Toilet Bucket, Duffle Bag, Cabinet, Bin, Pouch | kit | F | text trong title, tag GallonBucket/totebag |
| custom.kit_use | Mục đích | list.single_line_text_field | choices: Home, Car, School, Workplace, Office, Pet, Travel | kit | F | product type "School Emergency Kits", "Cabinet Group" |
| custom.shelf_life_years | Hạn dùng (năm) | number_integer | 1–30 | food, water | F | custom.shelf_life_years (1 SP), text mô tả |
| custom.servings | Số khẩu phần | number_integer | ≥ 1 | food | F | text title |
| custom.calories_total | Tổng calo | number_integer | ≥ 0 | food | T | text mô tả |
| custom.csa_type | CSA type | single_line_text_field | choices: Type 1 Personal, Type 2 Basic, Type 3 Intermediate, Refill | first aid kit (CSA) | F | custom.csa_type (giữ, thêm choices) |
| custom.province | Tỉnh / quy định | list.single_line_text_field | choices: 13 tỉnh/lãnh thổ + Federal | first aid kit theo luật tỉnh | F | custom.province |
| custom.workplace_size | Quy mô nơi làm việc | single_line_text_field | choices: 1 worker, 2–5, 2–15, 6–25, 16–50, 26–50, 51–100, 100+ | first aid kit | F | custom.size (đang trộn Small/Medium với "2-10 workers") |
| custom.thickness_mil | Độ dày (mil) | number_decimal | 1.0–20.0 | mylar, gloves | F | custom.thickness ("5.0 Mil") |
| custom.capacity | Dung tích | single_line_text_field | choices: 1 oz, 2 oz, 4 oz, 8 oz, 12 oz, 1 Quart, 1/2 Gallon, 1 Gallon, 2 Gallon, 5 Gallon | mylar, bucket | F | text title, peers.size |
| custom.bag_style | Kiểu túi | single_line_text_field | choices: Open End, Ziplock, Stand-up, One Side Clear, Double Sided Clear | mylar | F | product type "Ziplock 5.0 Mil Mylar Bag…" |
| custom.certifications | Chứng nhận | list.single_line_text_field | choices: CSA Z1220-17, WorkSafeBC, US Coast Guard, ASTM F1989, FDA, Health Canada | — | F, BG | tag Approved_by* |
| shopify.color-pattern | Màu (chuẩn) | list.metaobject_reference | Shopify taxonomy | SP có màu | F, option Color | colour_tag.colour, peers.colour(s), my_fields.colour_variants |
| shopify.material, shopify.age-group, shopify.dietary-preferences, shopify.first-aid-kit-usage… | theo Category | category metafield | Shopify | theo Category | F | — |

### 3.3 Điều hướng và breadcrumb

| namespace.key | Tên | Type | Validation | Bắt buộc | Dùng cho | Thay cho |
|---|---|---|---|---|---|---|
| custom.primary_collection | Collection chính (breadcrumb) | collection_reference | — | ✓ (SP active) | B, canonical | tag `bc-*` (89 SP), custom.default_breadcrumb_collection, custom.custom_breadcrumb_collection |
| custom.product_group | Nhóm SP anh em | metaobject_reference → `product_group` | — | khi có SP anh em và không dùng Combined Listings | T | custom.choose_button, custom.multiple_choice_button, custom.deluxe_multi_choices, custom.multiple_size, peers.*, peersz.color, peerbtns.class, kits.list |
| custom.related_products | Mua kèm | list.product_reference | max 6 | — | T | custom.buy_it_with, tag product-recommendation |

### 3.4 Giá sỉ, cờ logic, badge (thay tag)

| namespace.key | Tên | Type | Validation | Dùng cho | Thay cho tag/key |
|---|---|---|---|---|---|
| pricing.bulk_discount | Bảng giá sỉ | json | JSON schema (bên dưới) | L, T | giữ key, thêm validation. Tag `bulkdisc`, `gridisc`, `buy_more`, `bmsm` bỏ: có dữ liệu thì hiện bảng |
| custom.hide_bulk_qty | Ẩn cột số lượng trong bảng sỉ | boolean | — | T | tag `bulk_qty_hide` (183 SP) |
| custom.additional_discount | Giảm thêm | metaobject_reference → `discount_rule` | — | L | tag `adisc*` (114 giá trị khác nhau) |
| custom.hide_in_listing | Ẩn khỏi danh sách | boolean | — | L | tag `hideproduct` |
| custom.is_gift | Là quà tặng | boolean | — | L | tag `gift_products_hide` |
| custom.lead_time_days | Thời gian giao (ngày) | number_integer | 0–60 | T, filter "Còn hàng ngay" | tag `Ships in 2 weeks`, `Ships in 3-4 weeks` |
| custom.available_in_us | Bán sang Mỹ | boolean | — | L, F | tag `available-in-us` (550 SP) |
| custom.badge | Nhãn trên thẻ SP | single_line_text_field | choices: Best Seller, New, Sale, Bundle Deal, Made in Canada | BG | tag `Best_Seller`, `_label_*` |
| custom.condition | Tình trạng | single_line_text_field | choices: New, Open Box, Factory Blemished, Slightly Dented | BG, F | tag `blemishedberkey`, text "open box" trong title |
| custom.request_pricing | Liên hệ báo giá | boolean | — | L (ẩn nút mua) | SP giá $0.00 đang bán được |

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
      "variantId": { "type": "integer" }
    }
  }
}
```

Quy tắc kiểm tra (Shopify không tự kiểm được, chạy trong script kiểm tra ở mục 10):
- Bậc đầu có `qtyBreakpoint = 1` và giá bằng giá variant. Audit có 21 lỗi chỗ này.
- Các bậc sau có giá giảm dần.
- SP nhiều variant mà giá sỉ khác nhau theo variant: thêm `variantId` vào từng bậc.

### 3.5 Variant metafield

| namespace.key | Type | Dùng cho | Thay cho |
|---|---|---|---|
| custom.pack_quantity | number_integer | Số đơn vị trong variant, dùng tính đơn giá ("$0.12 / glove") | text trong option Pack |
| custom.filter_lifespan_gal | number_integer | T (Berkey) | option `Lifespan:` |
| custom.filtration_rate_gph | number_decimal | T (Berkey) | option `Filtration Rate:` |

### 3.6 Key do app quản lý: giữ, không sửa tay

`reviews.*`, `stamped.*`, `google.*`, `mm-google-shopping.*`, `mc-facebook.*`, `freightcom.*`, `redo.*`, `ExtraProductOptions.*`, `ultraseo.*`.

Danh sách xoá sau khi cắt chuyển (khoảng 90 key) xem `audit/architecture.md` mục 1.

---

## 4. Collection

### 4.1 Collection metafield

| namespace.key | Tên | Type | Validation | Dùng cho | Thay cho |
|---|---|---|---|---|---|
| custom.parent_collection | Collection cha | collection_reference | — | breadcrumb, menu con | Navigation.parent (1 collection), cây menu `new-menu` |
| custom.breadcrumb_label | Tên ngắn trên breadcrumb | single_line_text_field | max 30 | breadcrumb | — |
| custom.show_in_breadcrumb | Hiện trên breadcrumb | boolean (mặc định true) | — | breadcrumb | — |
| custom.filter_group | Nhóm filter | single_line_text_field | choices: kits, food_water, first_aid, ppe, packaging, outdoor, supplies, none | filter (mục 7) | filters.list (1 collection), danh sách handle viết cứng trong `collection-grid-filters.liquid` |
| custom.collection_type | Loại collection | single_line_text_field | choices: category, promotion, brand, feed | B (chỉ `category` được làm breadcrumb), sitemap | — |
| custom.show_subcollections | Hiện collection con | boolean | — | T | displaysubcategories.yesorno, displaycategories.yesorno |
| custom.banner / custom.banner_mobile | Banner | file_reference | image | T | my_fields.banner(_mobile), headerimage.url, coverimage.url |
| custom.request_pricing | Báo giá | metaobject_reference | — | T | giữ |

### 4.2 Điều kiện smart collection

Collection loại `category` dùng điều kiện theo dữ liệu, không theo tag:
- `Product category is …` (Shopify taxonomy) cho nhóm lớn.
- `Metafield custom.kit_line = Deluxe`, `custom.csa_type = Type 2 Basic`, `custom.province contains BC`… cho nhóm con.
- Không dùng `Tag equals …` và `Product type equals …`.

Collection `promotion` (sale, black-friday…) và `feed` (klaviyo, google…) có thể là manual. Hai loại này không được chọn làm `primary_collection`.

---

## 5. Variant và option: chuẩn mới (phủ toàn bộ 2435 variant)

### 5.1 Option name được phép

| Option | Giá trị cho phép | Link với (Shopify linked option) | Ghi chú |
|---|---|---|---|
| **Size** | Chữ: `XS, S, M, L, XL, XXL`. Kích thước: `8 ft x 10 ft`, `4 in x 4 in`, `1.2 m x 1.2 m`. Theo máy: `Small (Travel Berkey)` | shopify.size (quần áo, găng) | Không dùng Small/Medium/X-Large dài dòng. Không để màu hay pack ở đây. |
| **Color** | Tên hiển thị tự do (`Hi-Viz Orange`, `Carbon`), mỗi giá trị gán 1 base color | **shopify.color-pattern** (metaobject: label + base color) | Base color dùng cho filter màu. |
| **Pack Size** | `Single`, `Pack of N`, `Box of N`, `Case of N`, `Case of N x M` | — | Không ghi giá (`Pack of 10 at $3.25` sai). Số đơn vị ghi vào variant metafield `custom.pack_quantity`. |
| **Number of People** | số nguyên `1`–`1000` | — | Chỉ dùng khi SP gộp kit nhiều cỡ người trong 1 SP (hiện có 1 SP). Mặc định tách SP, xem mục 6. |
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
4. **Option phải là thứ khách chọn.** Thông số đi theo lựa chọn (lifespan, filtration rate) lưu ở variant metafield (mục 3.5).
5. **SP chỉ 1 variant thì không có option**, tức variant `Default Title` (hiện 1654/1840 SP). Thông tin như màu, cỡ, pack nằm ở title và metafield/category metafield, không tạo option 1 giá trị. Hiện có 29 SP đang có option nhưng chỉ có 1 variant, cần bỏ option.
6. **Variant nào cũng có SKU** (hiện 378 variant đang thiếu SKU). SKU duy nhất toàn store.
7. **Ảnh variant** gán cho từng variant màu.

### 5.2 Đối chiếu tên option hiện tại → tên mới

Chi tiết từng giá trị, từng SP nằm ở `docs/option-value-mapping.csv` (2471 dòng; cột `new_name`, `new_value`, `base_color`, `rule`).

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
| 1. Choose Color | 8 | Style | `Deluxe Red`, `Tactical Black` (dòng kit + màu). Nên tách SP, xem mục 6 |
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

## 6. Nhóm sản phẩm anh em (product family)

Hiện có 94 nhóm (393 SP) đang nối với nhau bằng 9 cách khác nhau: metaobject `choose_button`, `multiple_choice_button`, `deluxe_multi_choices`, `multiple_size`, chuỗi `peers.size`, `peers.colour(s)`, `peersz.color`, `kits.list`. Theme phải đoán theo handle và tên. Danh sách ở `docs/product-families.csv`.

| Trục khác nhau (ước lượng từ handle) | Số nhóm |
|---|---|
| Pack Size (bundle / case) | 17 |
| Color | 17 |
| Color + Pack Size | 8 |
| Number of People (kit 1/2/3/4 người) | 8 |
| Capacity/Size (+ màu/pack) | 8 |
| Cần người xác định | 36 |

### Hướng xử lý

**Cách 1 (khuyên dùng): Shopify Combined Listings.**
- Mỗi kit 1/2/3/4 người, mỗi màu vẫn là SP riêng, có SKU, tồn kho, URL và SEO riêng.
- Một SP cha gom các SP con lại, các SP con hiện như option (Number of People, Color) trên một trang.
- Filter và search hiểu đúng cấu trúc này, theme không cần code riêng.
- Điều kiện: store phải dùng **Shopify Plus** và cài app Combined Listings của Shopify. Cần xác nhận gói store.

**Cách 2 (nếu không có Plus): metafield `custom.product_group`** trỏ tới metaobject `product_group`:

| Field của `product_group` | Type |
|---|---|
| `name` | single_line_text_field |
| `axis_1_name` | single_line_text_field, choices = tên option ở mục 5.1 |
| `axis_2_name` | như trên, tuỳ chọn |
| `members` | list.metaobject_reference → `product_group_member` |

`product_group_member` gồm `product` (product_reference), `axis_1_value`, `axis_2_value`, `swatch` (file, tuỳ chọn).

Mọi SP trong nhóm trỏ về cùng một `product_group`. Theme vẽ nút chọn từ dữ liệu này, thay cho 9 cách nối hiện tại.

**Khi nào gộp thành 1 SP có variant thay vì nhóm SP:** khi các SP chỉ khác nhau về pack/size/màu, dùng chung mô tả và ảnh, và không cần URL SEO riêng. Ví dụ nhóm túi mylar "Bundle of 50 / Case of 500" nên thành 1 SP với Pack Size. Kit khác số người, khác thành phần thì giữ SP riêng.

---

## 7. Filter (Search & Discovery)

### 7.1 Cách hoạt động mới

- Filter cấu hình trong app **Search & Discovery** và dùng chung cả store. Filter tự ẩn ở collection không có SP nào có giá trị.
- Theme lặp `collection.filters` để hiển thị. Theme không còn danh sách handle.
- `snippets/collection-grid-filters.liquid` hiện có 14 khối `if collection.handle == …` với khoảng 100 handle viết cứng. File này bị bỏ.
- Muốn giới hạn filter theo nhóm thì dùng `collection.metafields.custom.filter_group`. Section collection có setting (chỉnh trong theme editor) liệt kê filter nào hiện cho từng nhóm.

### 7.2 Filter theo nhóm danh mục

| Nhóm (`filter_group`) | Filter (nhãn) | Nguồn | Kiểu hiển thị |
|---|---|---|---|
| **kits** | Số người | `custom.people_capacity` | checkbox (1, 2, 3, 4, 5–10, 10+ gộp bằng S&D value grouping) |
| | Số ngày | `custom.supply_days` | checkbox |
| | Dòng kit | `custom.kit_line` | checkbox |
| | Kiểu đựng | `custom.kit_container` | checkbox |
| | Mục đích | `custom.kit_use` | checkbox |
| | Màu | `shopify.color-pattern` | swatch |
| | Giá / Còn hàng | price / availability | khoảng giá / toggle |
| **food_water** | Loại | Category (Freeze-dried, MRE, Ration, Water…) | checkbox |
| | Hạn dùng | `custom.shelf_life_years` | khoảng |
| | Khẩu phần | `custom.servings` | khoảng |
| | Chế độ ăn | `shopify.dietary-preferences` | checkbox |
| | Thương hiệu / Giá / Còn hàng | vendor / price / availability | |
| **first_aid** | CSA type | `custom.csa_type` | checkbox |
| | Tỉnh | `custom.province` | checkbox |
| | Quy mô nơi làm việc | `custom.workplace_size` | checkbox |
| | Mục đích | `shopify.first-aid-kit-usage` | checkbox |
| | Loại | Category | checkbox |
| | Thương hiệu / Giá | vendor / price | |
| **ppe** | Loại | Category | checkbox |
| | Size | variant option Size | nút |
| | Màu | `shopify.color-pattern` | swatch |
| | Độ dày | `custom.thickness_mil` | khoảng |
| | Pack Size | variant option Pack Size | checkbox |
| | Thương hiệu / Giá | vendor / price | |
| **packaging** | Dung tích | `custom.capacity` (+ option Capacity) | checkbox |
| | Kiểu túi | `custom.bag_style` | checkbox |
| | Độ dày | `custom.thickness_mil` | khoảng |
| | Pack Size | variant option Pack Size | checkbox |
| | Giá | price | |
| **outdoor** / **supplies** | Loại | Category | checkbox |
| | Màu | `shopify.color-pattern` | swatch |
| | Thương hiệu / Giá / Còn hàng | vendor / price / availability | |

### 7.3 Filter bỏ hoặc thay

| Filter hiện tại | Xử lý |
|---|---|
| `filter.p.product_type` (39 giá trị lộn xộn) | Bỏ. Thay bằng Category. |
| `filter.p.m.colour_tag.colour` + `filter.v.option.colour` (2 filter màu song song) | Gộp thành 1 filter `shopify.color-pattern`. Option Color link vào cùng metaobject. |
| `filter.p.m.people_tag.people` | → `custom.people_capacity` (kiểu số) |
| `filter.p.m.custom.size` (trộn Small/Medium với "2-10 workers") | → `custom.workplace_size` |
| `filter.p.m.custom.thickness` ("5.0 Mil" dạng text) | → `custom.thickness_mil` (kiểu số) |
| `filter.v.option.size` (trộn "Pack of 10 at $3.25") | Giữ sau khi chuẩn hoá option (mục 5) |
| `filter.v.option.pack` | → option Pack Size |
| Trang water chỉ có Vendor | Thêm Loại, Hạn dùng, Dung tích |

---

## 8. Breadcrumb

### 8.1 Thứ tự xác định

**Trang sản phẩm:**
1. `product.metafields.custom.primary_collection`.
2. Nếu trống: collection trong URL (`/collections/x/products/y`), với điều kiện collection đó là loại `category`.
3. Nếu vẫn trống: `Home > Tên SP`. Script kiểm tra báo SP này thiếu primary_collection.

**Từ collection đã chọn, đi ngược lên cha:** lần theo `custom.parent_collection` tối đa 5 cấp. Bỏ qua collection có `show_in_breadcrumb = false`. Nhãn hiển thị = `breadcrumb_label`, nếu trống thì dùng `title`.

**Trang collection:** chuỗi cha của chính collection đó.

**Không bao giờ dùng tag.** Không còn bảng map `bc-*` (11 cặp) và vòng lặp "collection cuối cùng của SP" trong `snippets/breadcrumbs.liquid`.

### 8.2 Liquid (bản phác)

```liquid
{%- liquid
  if template.name == 'product'
    assign leaf = product.metafields.custom.primary_collection.value
    if leaf == blank and collection and collection.metafields.custom.collection_type == 'category'
      assign leaf = collection
    endif
  elsif template.name == 'collection'
    assign leaf = collection
  endif

  # đi ngược lên cha, tối đa 5 cấp; ghép handle từ gốc xuống
  assign trail = ''
  assign node = leaf
  for i in (1..5)
    if node == blank
      break
    endif
    if node.metafields.custom.show_in_breadcrumb != false
      assign trail = node.handle | append: ',' | append: trail
    endif
    assign node = node.metafields.custom.parent_collection.value
  endfor
  assign handles = trail | split: ','
-%}

<nav class="breadcrumb" aria-label="Breadcrumb">
  <a href="{{ routes.root_url }}">Home</a>
  {%- for h in handles -%}
    {%- assign c = collections[h] -%}
    {%- if template.name == 'collection' and forloop.last -%}
      <span aria-current="page">{{ c.metafields.custom.breadcrumb_label | default: c.title }}</span>
    {%- else -%}
      <a href="{{ c.url }}">{{ c.metafields.custom.breadcrumb_label | default: c.title }}</a>
    {%- endif -%}
  {%- endfor -%}
  {%- if template.name == 'product' -%}<span aria-current="page">{{ product.title }}</span>{%- endif -%}
</nav>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "Home", "item": {{ shop.url | json }} }
    {%- for h in handles -%}
      {%- assign c = collections[h] -%},
      { "@type": "ListItem", "position": {{ forloop.index | plus: 1 }},
        "name": {{ c.metafields.custom.breadcrumb_label | default: c.title | json }},
        "item": {{ shop.url | append: c.url | json }} }
    {%- endfor -%}
    {%- if template.name == 'product' -%},
      { "@type": "ListItem", "position": {{ handles.size | plus: 2 }},
        "name": {{ product.title | json }}, "item": {{ shop.url | append: product.url | json }} }
    {%- endif -%}
  ]
}
</script>
```

### 8.3 Team cấu hình trong Admin

- **Sản phẩm:** mở SP → Metafields → "Collection chính (breadcrumb)" → chọn collection từ danh sách. Không cần gõ tay, không cần tag.
- **Collection:** mở collection → Metafields → "Collection cha", "Tên ngắn trên breadcrumb", "Hiện trên breadcrumb".
- **Đổi cấu trúc danh mục:** chỉ cần đổi "Collection cha" của collection đó. Mọi SP bên dưới tự cập nhật.
- **Sửa hàng loạt:** dùng bulk editor của Admin (cột metafield) hoặc import CSV qua script.

### 8.4 Hiện trạng và dữ liệu đề xuất sẵn (`audit/breadcrumb-proposal.csv`)

| Cách chọn primary_collection | ACTIVE | DRAFT | ARCHIVED | UNLISTED |
|---|---|---|---|---|
| Theo tag `bc-*` hiện tại | 73 | 5 | 0 | 0 |
| Tự động (1 collection trong menu, hoặc collection sâu nhất) | 340 | 504 | 240 | 0 |
| **Cần chọn tay** (nhiều collection cùng cấp hoặc không có trong menu) | **286** | 279 | 109 | 4 |

`custom.parent_collection` cho 132 collection lấy trực tiếp từ cây `new-menu` (3 cấp).

---

## 9. Template sản phẩm

Hiện có 29 template đang dùng và 17 template không SP nào dùng. Bản mới còn **6 template**, dùng chung section `main-product`. Các template khác nhau ở block nào được bật và metafield nào được đọc.

| Template | Thay cho | Block / dữ liệu riêng |
|---|---|---|
| `product` (mặc định) | default, Default product, các template không dùng | short_feature, key_features, specifications, faq, related_products |
| `product.kit` | essential-line, deluxe-red, deluxe-black, emergency-kits, emergency-supplies | + whats_included, people_capacity, supply_days, kit_line, product_group / combined listing, bulk pricing |
| `product.food` | food, adrelate_mountain-house, adrelate-emergency-food, adrelate-mre, real-meal-black | + servings, calories_total, shelf_life_years, dietary (category metafield), specifications (nutrition) |
| `product.first-aid` | first-aid-kit, adrelate-first-aid-kid, first-supplies, bzk-product-template, adrelate-alcohol-prep-pad | + csa_type, province, workplace_size, whats_included, downloads (PDF quy định) |
| `product.supplies` | trio-mylar, packaging, trio-gloves, trio-gloves-subscription, product-subscription, kn95-mask-subscription, ppe, fire-blanket, adrelate-wool-blanket | + bảng giá sỉ, block subscription (bật/tắt), pack_quantity (đơn giá), thickness_mil, capacity |
| `product.water` | berkey, blemished-berkey-water-systems | + option Filter Elements, filter_lifespan_gal, filtration_rate_gph, condition |

Template giữ riêng: `product.gift-card`.

---

## 10. Quy trình tạo SP mới trong Admin và checklist kiểm tra

**Tạo SP:**
1. Chọn **Category** trước. Admin sẽ hiện đúng category metafield (màu, chất liệu…).
2. Đặt **Title** theo mẫu ở mục 2.1. Chọn **Product type** và **Vendor** trong danh sách cho phép.
3. Chọn **Template** theo dòng SP (mục 9).
4. Tạo **option** theo mục 5.1. Option Color chọn từ danh sách màu chuẩn (linked). Không ghi giá vào option. SP 1 variant thì không tạo option.
5. Điền **SKU**, giá, tồn kho cho từng variant. Gán ảnh cho variant màu.
6. Điền metafield bắt buộc theo dòng SP (mục 3.2): kit thì people_capacity, supply_days, kit_line; food thì servings, shelf_life_years…
7. Chọn **Collection chính (breadcrumb)**.
8. Nếu có SP anh em: thêm vào combined listing (hoặc `product_group`).
9. Nếu bán sỉ: điền `pricing.bulk_discount`, bậc 1 bằng giá variant.
10. Kiểm tra SEO title/description khớp số liệu, ảnh có alt.

**Checklist tự động** (chạy lại script audit mỗi tuần hoặc trước khi publish). SP bị đánh lỗi khi:
- Thiếu Category, Product type, primary_collection, SKU, ảnh hoặc alt.
- Option name ngoài danh sách mục 5.1, hoặc option value chứa `$`.
- Số người/số ngày/pack trong title khác metafield hoặc SEO.
- Bậc 1 giá sỉ khác giá variant, hoặc giá sỉ không giảm dần.
- Giá $0.00 mà `custom.request_pricing` không bật.
- Mô tả hoặc SEO giống hệt SP khác.
- Còn tag logic cũ (`bc-*`, `bulkdisc`, `adisc*`, `Ships in…`).

---

## 11. Kế hoạch chuyển đổi

Đây là đề xuất thứ tự. Bước nào ghi lên store cũng chỉ chạy sau khi đã review CSV trước/sau.

| # | Việc | Ghi lên store? |
|---|---|---|
| 1 | Tạo metafield definitions và metaobject definitions mới (mục 3, 4, 6). Chưa xoá gì. | thêm mới |
| 2 | Script chuyển dữ liệu cũ → field mới, xuất CSV trước/sau để team review | không |
| 3 | Gán Category, product type chuẩn, primary_collection (286 SP active cần chọn tay), people_capacity, kit_line… cho SP active trước | ghi |
| 4 | Chuẩn hoá option theo `option-value-mapping.csv`. Làm trên **bản sao (duplicate) SP** trước, kiểm tra giỏ hàng/đơn/app giá sỉ, rồi mới làm trên SP thật. | ghi |
| 5 | Dựng combined listings / product_group cho 94 nhóm (bắt đầu từ 8 nhóm kit theo số người) | ghi |
| 6 | Theme mới (chưa publish): 6 template, breadcrumb mới, filter đọc `collection.filters` | không (theme nháp) |
| 7 | Search & Discovery: thêm filter mới, giữ filter cũ song song | ghi |
| 8 | Kiểm tra song song trên theme preview, rồi publish theme | publish |
| 9 | Sau 2–4 tuần ổn định: gỡ filter cũ, xoá tag logic, xoá metafield cũ, xoá 17 template không dùng | xoá |

### Việc cần quyết định

| # | Câu hỏi | Đề xuất |
|---|---|---|
| 1 | Store có gói Shopify Plus không (để dùng Combined Listings)? | Nếu có: Combined Listings. Nếu không: `custom.product_group`. |
| 2 | Danh sách giá trị kit | `kit_line`: Essential / Deluxe / Tactical / Real Meal / Basic. `kit_container`: Backpack / Toilet Bucket / Duffle Bag / Cabinet / Bin / Pouch. `kit_use`: Home / Car / School / Workplace / Office / Pet / Travel. |
| 3 | App review: Okendo hay Stamped? Collection đang có `stamped.*`, theme có dấu vết cả hai. | Giữ 1 app, xoá metafield của app kia sau khi chuyển. |
| 4 | App nào đang áp giá sỉ ở checkout (đọc `pricing.bulk_discount`)? | Xác nhận trước bước 4, vì đổi variant/option có thể làm sai giá sỉ. |
| 5 | Nhóm túi mylar "Bundle / Case": gộp thành 1 SP nhiều Pack Size, hay giữ SP riêng? | Gộp (cùng mô tả, cùng ảnh), redirect URL cũ. |
| 6 | Base color cho 12 tên màu marketing | Team chọn trong `option-value-mapping.csv`. |
