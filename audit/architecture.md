# 72hours.ca — Kiến trúc dữ liệu sản phẩm mới (bản nháp 1)

Ngày 2026-12-11. Bản này chỉ đề xuất, chưa có gì thay đổi trên store. Số liệu lấy từ bản crawl 1840 sản phẩm, 396 collection, menu, metafield definitions, code theme trong `old-code/`, và HTML của 8 trang collection public (để biết filter nào đang hiện).

## Nguyên tắc

1. **Thông tin công khai** (tag, tên, mô tả) không được dùng để điều khiển logic. Logic chỉ đọc metafield có definition, kiểu dữ liệu và validation rõ ràng.
2. **Mỗi thông tin chỉ có một nguồn.** Ví dụ hiện có 5 field cùng nói "số người", 4 field cùng nói "loại kit", 10 tên namespace khác nhau cho "specifications". Mỗi nhóm như vậy gộp về 1 field.
3. **Filter dùng chuẩn Shopify trước.** Gán Category (taxonomy) cho sản phẩm, dùng category metafield (`shopify.*`) cho màu, chất liệu… Chỉ tạo metafield `custom.*` cho thông số riêng của 72hrs (số người, số ngày, CSA type, tỉnh, độ dày mil…).
4. **Admin dễ quản lý.** Field kiểu reference (collection, metaobject) có ô chọn trong admin, không phải gõ tay. Field nào dùng làm filter phải có validation `choices` hoặc kiểu số.
5. **Theme mới đọc dữ liệu qua block / dynamic source**, không if/else theo handle hay tag.

## Namespace mục tiêu

| Namespace | Dùng cho | Ai quản lý |
|---|---|---|
| `custom.*` | Mọi field nội dung và logic của 72hrs | Team 72hrs (có definition, pin trong admin) |
| `shopify.*` | Category metafield chuẩn (color-pattern, material, dietary-preferences…) | Shopify taxonomy |
| `pricing.bulk_discount` | Bảng giá sỉ (giữ tên cũ vì app/theme đang dùng, đã có JSON schema) | Team 72hrs |
| `reviews.*`, `okendo.*` / `stamped.*`, `google.*`… | Dữ liệu do app ghi | App, không sửa tay |


## 1. Metafield sản phẩm: giữ / đổi / gộp / xoá

**Field mới chính** (sau khi gộp):

| Field mới | Type + validation | Thay cho | Dùng bởi |
|---|---|---|---|
| custom.key_features | list.single_line_text_field | my_fields.key_features (HTML lẫn text) | template |
| custom.short_feature_title / custom.short_feature | single_line / multi_line | my_fields.brief_title / overview_text | template, thẻ SP |
| custom.people_capacity | number_integer (min 1) | people_tag.people, kits.people, my_fields.people_tag, my_fields.people, people.people | **filter**, template |
| custom.supply_days | number_integer | (đang nằm trong tên/mô tả: 72h, 3 day, 5 day…) | **filter** kit/food |
| custom.kit_type | single_line, choices: Essential / Deluxe / Tactical / Real Meal / Cabinet / Car / School / Pet / Refill | kits.type, my_fields.type_of_kit, custom.type_of_kit, kits.type_1 | **filter** |
| custom.shelf_life_years | number_integer | custom.shelf_life_years (1 SP), text trong mô tả | **filter** food/water |
| custom.servings / custom.calories_total | number_integer | text trong tên/mô tả | **filter** food |
| custom.csa_type / custom.province / custom.workplace_size | single_line + choices | giữ + custom.size | **filter** first aid |
| custom.thickness_mil | number_decimal | custom.thickness ("5.0 Mil") | **filter** mylar/gloves |
| shopify.color-pattern (+ option Color) | category metafield | colour_tag.colour, peers.colour(s), my_fields.colour_variants | **filter** |
| custom.primary_collection | collection_reference | tag bc-*, custom.default/custom_breadcrumb_collection | **breadcrumb** |
| custom.product_group | metaobject_reference → metaobject `product_group` (list SP anh em + nhãn nút) | custom.choose_button, multiple_choice_button, deluxe_multi_choices, multiple_size, peers.size | template (nút chọn 1/2/4 người, màu) |
| custom.content_blocks | list.metaobject_reference → metaobject `product_block` (image, image_mobile, heading, text, video_url) | ~30 key my_fields.*_image*, features_imgtxt_*, overview_video… | template |
| custom.specifications / custom.whats_included | rich_text_field | product.prod-description, Product.specifications, prodcut.*, products.*… (10 biến thể tên) | template (tab) |
| custom.spec_table | json (schema: [{label, value}]) | my_fields.spec_table | template |
| pricing.bulk_discount | json (schema có sẵn) | + tag bulkdisc/gridisc/buy_more/bmsm | **bulk pricing**, template, cart |
| custom.badge | single_line, choices: Best Seller / New / Sale / Limited | tag Best_Seller, _label_* | thẻ SP |
| custom.lead_time | single_line, choices: Ready to ship / Ships in 2 weeks / Ships in 3-4 weeks | tag "Ships in …" | nhãn "In stock", cart |
| custom.hide_in_listing / custom.is_gift / custom.available_in_us | boolean | tag hideproduct / gift_products_hide / available-in-us | grid, cart, hreflang |

**Toàn bộ key hiện có** (được tạo tự động; "đang dùng bởi" = tìm thấy trong code theme hoặc đang là filter trên site):

Tổng 193 key (có dữ liệu hoặc có definition). Đề xuất: GỘP 69, GIỮ 58, XOÁ 37, GIỮ (app) 20, ĐỔI 6, XEM XÉT 3.

| namespace.key | definition | type | SP có giá trị | trong đó active | đang dùng bởi | đề xuất | đích | ghi chú |
|---|---|---|---|---|---|---|---|---|
| okendo.summaryData | **không** | json_string | 1840 | 699 | theme (4 file) | GIỮ (app) | — | Do app review quản lý; theme đang dùng. Chọn 1 app review, gỡ app còn lại rồi xoá namespace của nó |
| schemaapp.schema | **không** | string | 1653 | 576 | theme (1 file) | GIỮ (app) | — | App feed/SEO quản lý. Kiểm tra app còn cài; nếu đã gỡ thì xoá |
| okendo.ReviewsWidgetSnippet | **không** | string | 1644 | 558 | theme (1 file) | GIỮ (app) | — | Do app review quản lý; theme đang dùng. Chọn 1 app review, gỡ app còn lại rồi xoá namespace của nó |
| okendo.StarRatingSnippet | **không** | multi_line_text_field | 1644 | 558 | theme (4 file) | GIỮ (app) | — | Do app review quản lý; theme đang dùng. Chọn 1 app review, gỡ app còn lại rồi xoá namespace của nó |
| my_fields.key_features | có | multi_line_text_field | 1352 | 498 | theme (16 file) | ĐỔI | custom.key_features · list.single_line_text_field | Đang lưu HTML <ul>/<li> lẫn text thường → tách thành list, mỗi dòng 1 feature |
| global.description_tag | **không** | string | 1122 | 438 | theme (1 file) | GIỮ | SEO title / SEO description | Đây chính là ô SEO trong admin |
| mc-facebook.google_product_category | **không** | string | 1057 | 369 | — | GIỮ (app) | — | App feed/SEO quản lý. Kiểm tra app còn cài; nếu đã gỡ thì xoá |
| okendo.ProductListingSnippet | **không** | string | 1053 | 315 | — | GIỮ (app) | — | Do app review quản lý; theme đang dùng. Chọn 1 app review, gỡ app còn lại rồi xoá namespace của nó |
| okendo.ProductReviewsWidgetSnippet | **không** | string | 1053 | 315 | — | GIỮ (app) | — | Do app review quản lý; theme đang dùng. Chọn 1 app review, gỡ app còn lại rồi xoá namespace của nó |
| msft_bingads.product_status | **không** | single_line_text_field | 930 | 562 | — | GIỮ (app) | — | App feed/SEO quản lý. Kiểm tra app còn cài; nếu đã gỡ thì xoá |
| google.gmc_id | **không** | string | 876 | 288 | — | GIỮ (app) | — | App feed/SEO quản lý. Kiểm tra app còn cài; nếu đã gỡ thì xoá |
| reviews.rating | có | rating | 842 | 353 | — | GIỮ | reviews.rating / reviews.rating_count | Metafield chuẩn Shopify, app review ghi vào |
| reviews.rating_count | có | number_integer | 842 | 353 | — | GIỮ | reviews.rating / reviews.rating_count | Metafield chuẩn Shopify, app review ghi vào |
| stamped.badge | **không** | string | 814 | 332 | — | GIỮ (app) | — | Do app review quản lý; theme đang dùng. Chọn 1 app review, gỡ app còn lại rồi xoá namespace của nó |
| stamped.reviews_average | **không** | string | 814 | 332 | theme (1 file) | GIỮ (app) | — | Do app review quản lý; theme đang dùng. Chọn 1 app review, gỡ app còn lại rồi xoá namespace của nó |
| stamped.reviews_count | **không** | string | 814 | 332 | theme (1 file) | GIỮ (app) | — | Do app review quản lý; theme đang dùng. Chọn 1 app review, gỡ app còn lại rồi xoá namespace của nó |
| stamped.reviews | **không** | string | 813 | 331 | — | GIỮ (app) | — | Do app review quản lý; theme đang dùng. Chọn 1 app review, gỡ app còn lại rồi xoá namespace của nó |
| seo.hreflang-url_suffix | có | list.single_line_text_field | 657 | 308 | — | GIỮ | như cũ | Hreflang .ca/.com |
| my_fields.overview_image | có | file_reference | 554 | 284 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.overview_image_mobile | có | file_reference | 503 | 252 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| yotpo.reviews_average | **không** | string | 481 | 155 | — | XOÁ | — | App review cũ (Yotpo / Shopify Product Reviews đã ngừng) |
| yotpo.reviews_count | **không** | string | 481 | 155 | — | XOÁ | — | App review cũ (Yotpo / Shopify Product Reviews đã ngừng) |
| yotpo.richsnippetshtml | **không** | string | 481 | 155 | — | XOÁ | — | App review cũ (Yotpo / Shopify Product Reviews đã ngừng) |
| displaysubcategories.yesorno | **không** | string | 316 | 118 | — | XOÁ | — | Không có definition/không thấy theme dùng |
| my_fields.overview_text | có | multi_line_text_field | 229 | 81 | — | ĐỔI | custom.short_feature_title · single_line / custom.short_feature · multi_line | Short feature |
| peers.size | có | multi_line_text_field | 215 | 109 | — | GỘP | custom.product_group | Danh sách SP anh em theo size |
| my_fields.description_tabs | có | single_line_text_field | 206 | 89 | theme (1 file) | XEM XÉT | custom.* hoặc bỏ | Nội dung tab mô tả; quyết định khi làm template mới |
| pricing.bulk_discount | có | json | 204 | 111 | theme (7 file) | GIỮ | pricing.bulk_discount · json (đã có schema) | Nguồn duy nhất cho bulk pricing; bỏ phụ thuộc tag bulkdisc/gridisc |
| product.prod-description | **không** | string | 198 | 67 | — | GỘP | custom.specifications · rich_text / custom.whats_included · rich_text | Namespace viết sai/hoa-thường lẫn lộn; theme đọc nhiều tên khác nhau |
| spr.reviews | **không** | string | 189 | 69 | — | XOÁ | — | App review cũ (Yotpo / Shopify Product Reviews đã ngừng) |
| global.title_tag | **không** | string | 145 | 82 | theme (1 file) | GIỮ | SEO title / SEO description | Đây chính là ô SEO trong admin |
| my_fields.included_image | có | file_reference | 135 | 63 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.included_image_mobile | có | file_reference | 134 | 63 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| product.specifications | **không** | string | 119 | 26 | — | GỘP | custom.specifications · rich_text / custom.whats_included · rich_text | Namespace viết sai/hoa-thường lẫn lộn; theme đọc nhiều tên khác nhau |
| my_fields.specs_image | có | file_reference | 103 | 32 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| mm-google-shopping.google_product_category | **không** | string | 101 | 65 | — | GIỮ (app) | — | App feed/SEO quản lý. Kiểm tra app còn cài; nếu đã gỡ thì xoá |
| my_fields.specs_image_mobile | có | file_reference | 98 | 31 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| custom.size | có | single_line_text_field | 96 | 13 | filter | ĐỔI | custom.workplace_size · single_line + choices (filter) | Đang trộn "2-10 workers" với Small/Medium/Large |
| my_fields.brief_title | có | single_line_text_field | 93 | 55 | — | ĐỔI | custom.short_feature_title · single_line / custom.short_feature · multi_line | Short feature |
| colour_tag.colour | có | single_line_text_field | 84 | 50 | filter | GỘP | shopify.color-pattern (filter) + option Color | Màu: dùng category metafield chuẩn + option variant |
| my_fields.spec_table | có | json | 83 | 49 | — | ĐỔI | custom.spec_table · json (có schema) | Bảng thông số; nhiều SP copy sai từ SP khác |
| custom.choose_button | có | metaobject_reference | 82 | 70 | theme (1 file) | GỘP | custom.product_group · metaobject_reference (nhóm SP anh em) hoặc Combined Listings | Nút chọn sang SP khác (2/4/6 người, màu) |
| my_fields.overview_video | có | url | 82 | 49 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| people_tag.people | có | single_line_text_field | 79 | 56 | filter | GỘP | custom.people_capacity · number_integer (filter) | 5 field cùng nghĩa "số người" |
| my_fields.specs_text | có | multi_line_text_field | 77 | 48 | — | XEM XÉT | custom.* hoặc bỏ | Nội dung tab mô tả; quyết định khi làm template mới |
| my_fields.features_image | có | file_reference | 75 | 6 | theme (1 file) | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.features_image_mobile | có | file_reference | 75 | 6 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| custom.province | có | single_line_text_field | 74 | 7 | filter | GIỮ | thêm validation choices | Filter first aid |
| peers.colours | có | single_line_text_field | 70 | 19 | — | GỘP | shopify.color-pattern (filter) + option Color | Màu: dùng category metafield chuẩn + option variant |
| custom.multiple_choice_button | có | metaobject_reference | 64 | 48 | theme (1 file) | GỘP | custom.product_group · metaobject_reference (nhóm SP anh em) hoặc Combined Listings | Nút chọn sang SP khác (2/4/6 người, màu) |
| peerbtns.class | **không** | string | 60 | 34 | — | XOÁ | — | Không có definition/không thấy theme dùng |
| custom.product_faq | có | rich_text_field | 57 | 42 | theme (2 file) | GIỮ | như cũ (thêm validation) |  |
| custom.csa_type | có | single_line_text_field | 49 | 9 | filter | GIỮ | thêm validation choices | Filter first aid |
| my_fields.food_specs | có | file_reference | 41 | 24 | theme (1 file) | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| kits.people | có | single_line_text_field | 38 | 17 | — | GỘP | custom.people_capacity · number_integer (filter) | 5 field cùng nghĩa "số người" |
| ultraseo.description | **không** | string | 37 | 16 | — | XOÁ | SEO title/description | App SEO cũ. Chép giá trị vào ô SEO nếu ô SEO đang trống, rồi xoá |
| ultraseo.title | **không** | string | 36 | 16 | — | XOÁ | SEO title/description | App SEO cũ. Chép giá trị vào ô SEO nếu ô SEO đang trống, rồi xoá |
| my_fields.type_of_kit | có | single_line_text_field | 35 | 17 | theme (5 file) | GỘP | custom.kit_type · single_line + choices (filter) | 4 field cùng nghĩa "loại kit" |
| ultraseo.keywords | **không** | string | 34 | 16 | — | XOÁ | SEO title/description | App SEO cũ. Chép giá trị vào ô SEO nếu ô SEO đang trống, rồi xoá |
| my_fields.print_spec | có | file_reference | 33 | 17 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| custom.thickness | có | single_line_text_field | 32 | 21 | filter | ĐỔI | custom.thickness_mil · number_decimal (filter) | Giá trị "5.0 Mil" → 5.0 |
| shopify.dietary-preferences | có | list.metaobject_reference | 31 | 28 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| multiphotos.list | có | single_line_text_field | 29 | 18 | — | XOÁ | — | Có definition nhưng theme không dùng |
| my_fields.further_details | có | multi_line_text_field | 28 | 17 | — | XEM XÉT | custom.* hoặc bỏ | Nội dung tab mô tả; quyết định khi làm template mới |
| shopify.usage-type | có | list.metaobject_reference | 26 | 16 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| video.videoid | **không** | string | 26 | 8 | — | XOÁ | — | Không có definition/không thấy theme dùng |
| my_fields.colour_variants | có | single_line_text_field | 25 | 8 | theme (6 file) | GỘP | shopify.color-pattern (filter) + option Color | Màu: dùng category metafield chuẩn + option variant |
| kits.list | có | single_line_text_field | 24 | 17 | — | XOÁ | — | Có definition nhưng theme không dùng |
| kits.type | có | single_line_text_field | 23 | 16 | — | GỘP | custom.kit_type · single_line + choices (filter) | 4 field cùng nghĩa "loại kit" |
| Product.specifications | **không** | string | 22 | 13 | — | GỘP | custom.specifications · rich_text / custom.whats_included · rich_text | Namespace viết sai/hoa-thường lẫn lộn; theme đọc nhiều tên khác nhau |
| custom.deluxe_multi_choices | có | metaobject_reference | 19 | 16 | — | GỘP | custom.product_group · metaobject_reference (nhóm SP anh em) hoặc Combined Listings | Nút chọn sang SP khác (2/4/6 người, màu) |
| my_fields.included_image_2 | có | file_reference | 18 | 4 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| shopify.bag-case-material | có | list.metaobject_reference | 18 | 9 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.first-aid-kit-usage | có | list.metaobject_reference | 18 | 9 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| custom.product_meta_description | có | multi_line_text_field | 17 | 10 | theme (1 file) | GỘP | SEO description | Trùng chức năng với SEO description |
| my_fields.included_image_2_mobile | có | file_reference | 15 | 4 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| marketplace.hidden | **không** | integer | 13 | 9 | — | XOÁ | — | Không có definition/không thấy theme dùng |
| peers.colour | **không** | string | 13 | 8 | — | GỘP | shopify.color-pattern (filter) + option Color | Màu: dùng category metafield chuẩn + option variant |
| custom.download_content_list | có | url | 12 | 9 | theme (2 file) | GIỮ | như cũ (thêm validation) |  |
| ultraseo.author | **không** | string | 11 | 2 | — | XOÁ | SEO title/description | App SEO cũ. Chép giá trị vào ô SEO nếu ô SEO đang trống, rồi xoá |
| google.adwords_grouping | **không** | string | 10 | 7 | — | GIỮ (app) | — | App feed/SEO quản lý. Kiểm tra app còn cài; nếu đã gỡ thì xoá |
| google.adwords_labels | **không** | string | 10 | 7 | — | GIỮ (app) | — | App feed/SEO quản lý. Kiểm tra app còn cài; nếu đã gỡ thì xoá |
| google.condition | **không** | string | 10 | 7 | — | GIỮ (app) | — | App feed/SEO quản lý. Kiểm tra app còn cài; nếu đã gỡ thì xoá |
| google.custom_product | **không** | string | 10 | 7 | — | GIỮ (app) | — | App feed/SEO quản lý. Kiểm tra app còn cài; nếu đã gỡ thì xoá |
| google.google_product_type | **không** | string | 10 | 7 | — | GIỮ (app) | — | App feed/SEO quản lý. Kiểm tra app còn cài; nếu đã gỡ thì xoá |
| shopify.dispenser-type | có | list.metaobject_reference | 10 | 9 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| custom.multiple_size | có | metaobject_reference | 9 | 2 | — | GỘP | custom.product_group · metaobject_reference (nhóm SP anh em) hoặc Combined Listings | Nút chọn sang SP khác (2/4/6 người, màu) |
| yotpo.yotpo_test | **không** | string | 9 | 6 | — | XOÁ | — | App review cũ (Yotpo / Shopify Product Reviews đã ngừng) |
| bundled_discount.five_off | có | list.product_reference | 8 | 1 | — | GIỮ | như cũ | Berkey bundle 5% |
| shopify.product-form | có | list.metaobject_reference | 8 | 7 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.color-pattern | có | list.metaobject_reference | 7 | 6 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| my_fields.specs_image_2 | có | file_reference | 6 | 2 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.specs_image_2_mobile | có | file_reference | 6 | 2 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| product.specification | **không** | string | 6 | 2 | — | GỘP | custom.specifications · rich_text / custom.whats_included · rich_text | Namespace viết sai/hoa-thường lẫn lộn; theme đọc nhiều tên khác nhau |
| shopify.suitable-for-skin-type | có | list.metaobject_reference | 6 | 6 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| yotpo.bottomline | **không** | string | 6 | 1 | — | XOÁ | — | App review cũ (Yotpo / Shopify Product Reviews đã ngừng) |
| yotpo.bottomline_update_time | **không** | integer | 6 | 1 | — | XOÁ | — | App review cũ (Yotpo / Shopify Product Reviews đã ngừng) |
| yotpo.main_widget_update_time | **không** | integer | 6 | 1 | — | XOÁ | — | App review cũ (Yotpo / Shopify Product Reviews đã ngừng) |
| yotpo.qa_bottomline | **không** | string | 6 | 1 | — | XOÁ | — | App review cũ (Yotpo / Shopify Product Reviews đã ngừng) |
| yotpo.qa_bottomline_update_time | **không** | integer | 6 | 1 | — | XOÁ | — | App review cũ (Yotpo / Shopify Product Reviews đã ngừng) |
| yotpo_reviews.1000 | **không** | string | 6 | 1 | — | XOÁ | — | App review cũ (Yotpo / Shopify Product Reviews đã ngừng) |
| my_fields.features_imgtxt_image | có | file_reference | 5 | 1 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.features_imgtxt_image1 | có | file_reference | 5 | 1 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.features_imgtxt_image2 | có | file_reference | 5 | 1 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.features_imgtxt_text | có | multi_line_text_field | 5 | 1 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.features_imgtxt_text1 | có | multi_line_text_field | 5 | 1 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.features_imgtxt_text2 | có | multi_line_text_field | 5 | 1 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.people_tag | **không** | single_line_text_field | 5 | 4 | — | GỘP | custom.people_capacity · number_integer (filter) | 5 field cùng nghĩa "số người" |
| my_fields.hero_img_mobile | **không** | file_reference | 4 | 1 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| product.prod-specifications | **không** | string | 4 | 1 | — | GỘP | custom.specifications · rich_text / custom.whats_included · rich_text | Namespace viết sai/hoa-thường lẫn lộn; theme đọc nhiều tên khác nhau |
| shopify.material | có | list.metaobject_reference | 4 | 4 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| custom.buy_it_with | có | list.product_reference | 3 | 3 | theme (1 file) | GIỮ | như cũ (thêm validation) |  |
| my_fields.product_feature | **không** | file_reference | 3 | 1 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| redo.coverage_type | **không** | single_line_text_field | 3 | 0 | — | XOÁ | — | Không có definition/không thấy theme dùng |
| shopify.application-method | có | list.metaobject_reference | 3 | 3 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.body-area | có | list.metaobject_reference | 3 | 3 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.cosmetic-function | có | list.metaobject_reference | 3 | 3 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.package-type | có | list.metaobject_reference | 3 | 3 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.skin-care-effect | có | list.metaobject_reference | 3 | 3 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.skin-care-features | có | list.metaobject_reference | 3 | 3 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| yotpo.catalog_bottomline | **không** | string | 3 | 0 | — | XOÁ | — | App review cũ (Yotpo / Shopify Product Reviews đã ngừng) |
| yotpo.catalog_bottomline_update_time | **không** | integer | 3 | 0 | — | XOÁ | — | App review cũ (Yotpo / Shopify Product Reviews đã ngừng) |
| Dietary Options-tag.Dietary Options | **không** | single_line_text_field | 2 | 2 | — | XOÁ | — | Không có definition/không thấy theme dùng |
| ExtraProductOptions.epo_is_enabled | **không** | integer | 2 | 0 | — | XOÁ | — | Không có definition/không thấy theme dùng |
| ExtraProductOptions.epo_options | **không** | string | 2 | 0 | — | XOÁ | — | Không có definition/không thấy theme dùng |
| freightcom.height | **không** | string | 2 | 1 | — | XOÁ | — | Không có definition/không thấy theme dùng |
| freightcom.length | **không** | string | 2 | 1 | — | XOÁ | — | Không có definition/không thấy theme dùng |
| freightcom.no_size | **không** | string | 2 | 1 | — | XOÁ | — | Không có definition/không thấy theme dùng |
| freightcom.width | **không** | string | 2 | 1 | — | XOÁ | — | Không có definition/không thấy theme dùng |
| my_fields.overview_video_thumbnail | có | file_reference | 2 | 2 | theme (1 file) | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| navigation.description | **không** | string | 2 | 1 | — | XOÁ | — | Không có definition/không thấy theme dùng |
| peersz.color | **không** | string | 2 | 0 | — | GỘP | shopify.color-pattern (filter) + option Color | Màu: dùng category metafield chuẩn + option variant |
| prodcut.prod-description | **không** | string | 2 | 0 | — | GỘP | custom.specifications · rich_text / custom.whats_included · rich_text | Namespace viết sai/hoa-thường lẫn lộn; theme đọc nhiều tên khác nhau |
| seo.lang | **không** | string | 2 | 1 | — | XOÁ | seo.hreflang-url_suffix | Trùng |
| shopify.active-ingredient | có | list.metaobject_reference | 2 | 2 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.compatible-patient-profile | có | list.metaobject_reference | 2 | 0 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.fragrance-level | có | list.metaobject_reference | 2 | 2 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.gardening-use | có | list.metaobject_reference | 2 | 2 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.nutrient-content | có | list.metaobject_reference | 2 | 2 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.suitable-space | có | list.metaobject_reference | 2 | 2 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.treatment-objective | có | list.metaobject_reference | 2 | 2 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| Product.prod-description | **không** | string | 1 | 1 | — | GỘP | custom.specifications · rich_text / custom.whats_included · rich_text | Namespace viết sai/hoa-thường lẫn lộn; theme đọc nhiều tên khác nhau |
| custom.brief_title_2 | **không** | single_line_text_field | 1 | 0 | — | XOÁ | — | Không có definition/không thấy theme dùng |
| custom.custom_breadcrumb_collection | **không** | single_line_text_field | 1 | 1 | — | GỘP | custom.primary_collection · collection_reference | Breadcrumb |
| custom.default_breadcrumb_collection | có | collection_reference | 1 | 1 | — | GỘP | custom.primary_collection · collection_reference | Breadcrumb |
| custom.production_date | có | date | 1 | 1 | theme (3 file) | GIỮ | như cũ (thêm validation) |  |
| custom.shelf_life_years | có | number_integer | 1 | 1 | theme (2 file) | GIỮ | như cũ (thêm validation) |  |
| global.MPN | **không** | string | 1 | 0 | — | XOÁ | — | Không có definition/không thấy theme dùng |
| kits.type_1 | có | single_line_text_field | 1 | 1 | — | GỘP | custom.kit_type · single_line + choices (filter) | 4 field cùng nghĩa "loại kit" |
| my_fields.people | **không** | multi_line_text_field | 1 | 1 | — | GỘP | custom.people_capacity · number_integer (filter) | 5 field cùng nghĩa "số người" |
| people.people | **không** | multi_line_text_field | 1 | 1 | — | GỘP | custom.people_capacity · number_integer (filter) | 5 field cùng nghĩa "số người" |
| product.description | **không** | string | 1 | 0 | theme (36 file) | GỘP | custom.specifications · rich_text / custom.whats_included · rich_text | Namespace viết sai/hoa-thường lẫn lộn; theme đọc nhiều tên khác nhau |
| product.prod-descriptioin | **không** | string | 1 | 0 | — | GỘP | custom.specifications · rich_text / custom.whats_included · rich_text | Namespace viết sai/hoa-thường lẫn lộn; theme đọc nhiều tên khác nhau |
| product.reviews | **không** | string | 1 | 1 | — | GỘP | custom.specifications · rich_text / custom.whats_included · rich_text | Namespace viết sai/hoa-thường lẫn lộn; theme đọc nhiều tên khác nhau |
| product.what-included | **không** | string | 1 | 1 | — | GỘP | custom.specifications · rich_text / custom.whats_included · rich_text | Namespace viết sai/hoa-thường lẫn lộn; theme đọc nhiều tên khác nhau |
| products.specifications | **không** | string | 1 | 0 | — | GỘP | custom.specifications · rich_text / custom.whats_included · rich_text | Namespace viết sai/hoa-thường lẫn lộn; theme đọc nhiều tên khác nhau |
| seo.language | có | single_line_text_field | 1 | 1 | — | XOÁ | seo.hreflang-url_suffix | Trùng |
| shopify.animal-type | có | list.metaobject_reference | 1 | 1 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.cleanser-type | có | list.metaobject_reference | 1 | 1 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.constitutive-ingredients | có | list.metaobject_reference | 1 | 1 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.exfoliation-method | có | list.metaobject_reference | 1 | 1 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.face-area | có | list.metaobject_reference | 1 | 1 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.fragrance | có | list.metaobject_reference | 1 | 1 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.hardware-material | có | list.metaobject_reference | 1 | 1 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.ingredient-origin | có | list.metaobject_reference | 1 | 1 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.pet-supply-product-form | có | list.metaobject_reference | 1 | 1 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.product-sterility | có | list.metaobject_reference | 1 | 1 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.rinse-requirement | có | list.metaobject_reference | 1 | 1 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.shoe-organizer-design | có | list.metaobject_reference | 1 | 1 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| custom.additional_discount_text | có | rich_text_field | 0 | 0 | theme (2 file) | GIỮ | như cũ (thêm validation) |  |
| custom.best_before | có | date | 0 | 0 | theme (2 file) | GIỮ | như cũ (thêm validation) |  |
| custom.first_aid_kit_type | có | list.single_line_text_field | 0 | 0 | — | GIỮ | thêm validation choices | Filter first aid |
| custom.type_of_kit | có | single_line_text_field | 0 | 0 | — | GỘP | custom.kit_type · single_line + choices (filter) | 4 field cùng nghĩa "loại kit" |
| mm-google-shopping.custom_product | có | boolean | 0 | 0 | — | GIỮ (app) | — | App feed/SEO quản lý. Kiểm tra app còn cài; nếu đã gỡ thì xoá |
| my_fields.brief_title_2 | có | single_line_text_field | 0 | 0 | — | XOÁ | — | Có definition nhưng theme không dùng |
| my_fields.included_image_3 | có | file_reference | 0 | 0 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.included_image_4 | có | file_reference | 0 | 0 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.included_image_4_mobile | có | file_reference | 0 | 0 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.included_image_5 | có | file_reference | 0 | 0 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.included_image_5_mobile | có | file_reference | 0 | 0 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.included_image_6 | có | file_reference | 0 | 0 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.included_image_6_mobile | có | file_reference | 0 | 0 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.included_image_7 | có | file_reference | 0 | 0 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.included_image_7_mobile | có | file_reference | 0 | 0 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.included_image_8 | có | file_reference | 0 | 0 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| my_fields.included_image_8_mobile | có | file_reference | 0 | 0 | — | GỘP | custom.content_blocks · list.metaobject_reference (metaobject "product_block": image, image_mobile, heading, text, video) | ~30 key ảnh/text đánh số 1..8 → 1 danh sách block |
| shopify--discovery--product_recommendation.complementary_products | có | list.product_reference | 0 | 0 | — | GIỮ | như cũ | Search & Discovery: related/complementary products, search boost |
| shopify--discovery--product_recommendation.related_products | có | list.product_reference | 0 | 0 | — | GIỮ | như cũ | Search & Discovery: related/complementary products, search boost |
| shopify--discovery--product_recommendation.related_products_display | có | single_line_text_field | 0 | 0 | — | GIỮ | như cũ | Search & Discovery: related/complementary products, search boost |
| shopify--discovery--product_search_boost.queries | có | list.single_line_text_field | 0 | 0 | — | GIỮ | như cũ | Search & Discovery: related/complementary products, search boost |
| shopify.bird-food-form | có | list.metaobject_reference | 0 | 0 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.disclosure | có | list.disclosure_reference | 0 | 0 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |
| shopify.mounting-type | có | list.metaobject_reference | 0 | 0 | — | GIỮ | như cũ (category metafield) | Dùng làm filter chuẩn theo Shopify Category |

Lưu ý: chỉ XOÁ sau khi đã chép dữ liệu sang field mới và theme mới không còn đọc field cũ. Key thuộc app (freightcom, redo, ExtraProductOptions…) chỉ xoá khi đã chắc app đã gỡ.

## 2. Tag điều khiển logic → metafield

| Tag (logic trong theme) | SP có tag | trong đó active | giá trị khác nhau | metafield thay thế |
|---|---|---|---|---|
| bulkdisc / gridisc | 205 | 100 | 2: bulkdisc, gridisc | bỏ — hiện bảng khi có pricing.bulk_discount |
| adisc* (adisc716…) | 204 | 108 | 114: adisc291, adisc259, adisc292, adisc702, adisc294, adisc237… | custom.additional_discount · metaobject_reference (mã/điều kiện giảm thêm) |
| buy_more / bmsm | 44 | 32 | 2: bmsm, buy_more | bỏ — suy ra từ pricing.bulk_discount |
| bulk_qty_hide | 183 | 83 | 1: bulk_qty_hide | custom.hide_bulk_qty · boolean |
| hideproduct | 6 | 2 | 1: hideproduct | custom.hide_in_listing · boolean (hoặc đưa SP ra khỏi collection) |
| gift_products_hide | 6 | 5 | 1: gift_products_hide | custom.is_gift · boolean |
| _label_* (nhãn thẻ SP) | 0 | 0 | 0:  | custom.badge · single_line + choices |
| Best_Seller | 1 | 1 | 1: Best_Seller | custom.badge = "Best Seller" |
| Approved_by* | 6 | 3 | 1: Approved_by | custom.certifications · list.single_line + choices |
| Ships in … (thời gian giao) | 177 | 81 | 2: Ships in 2 weeks, Ships in 3-4 weeks | custom.lead_time_days · number_integer (hoặc metaobject lead_time) |
| available-in-us | 550 | 272 | 1: available-in-us | custom.available_in_us · boolean (collection đã có custom.available-in-us) |
| bc-* (breadcrumb) | 89 | 76 | 11: bc-group-emergency-kits-5, bc-mylar-bag-pouches, bc-deluxe-emergency-survival-kit, bc-essential-emergency-survival-kit, bc-car-emergency-kit, bc-food-and-water-refill-kit… | custom.primary_collection · collection_reference |
| blemishedberkey / berkeypage | 15 | 1 | 2: berkeypage, blemishedberkey | template riêng / custom.condition |
| GallonBucket / MylarBag / totebag | 75 | 35 | 3: MylarBag, GallonBucket, totebag | shopify Category + custom.kit_type (logic hiển thị theo category) |
| productLink / choose-options / product-recommendation | 9 | 5 | 2: productLink, product-recommendation | custom.product_group / shopify--discovery |

Tổng 528 tag khác nhau trên 1840 SP; 154 tag chỉ dùng 1 lần.

Tag sau khi chuyển chỉ còn dùng cho mục đích công khai/tìm kiếm (ví dụ: "1 Gallon", "Open End"). Code theme đang kiểm tra `_label_` nhưng không SP nào có tag này, nên đó là code chết.

## 3. Filter

**Đang chạy** (đọc từ HTML trang collection public, vì Search & Discovery không có API đọc cấu hình):

| Collection | Filter đang hiện (param) |
|---|---|
| all | filter.p.m.colour_tag.colour, filter.p.m.custom.csa_type, filter.p.m.custom.province, filter.p.m.custom.size, filter.p.m.custom.thickness, filter.p.m.people_tag.people, filter.p.product_type, filter.p.vendor, filter.v.option.colour, filter.v.option.pack, filter.v.option.size, filter.v.t.shopify.dietary-preferences |
| emergency-kits | filter.p.m.colour_tag.colour, filter.p.m.people_tag.people, filter.p.product_type, filter.p.vendor |
| first-aid-kits | filter.p.m.custom.csa_type, filter.p.m.custom.province, filter.p.m.custom.size, filter.p.product_type, filter.p.vendor |
| first-aid-supplies | filter.p.m.colour_tag.colour, filter.p.m.custom.thickness, filter.p.product_type, filter.p.vendor, filter.v.option.pack, filter.v.option.size |
| food | filter.p.product_type, filter.p.vendor, filter.v.t.shopify.dietary-preferences |
| mylar-bag-pouches | filter.p.product_type, filter.p.vendor |
| ppe | filter.p.m.colour_tag.colour, filter.p.m.custom.thickness, filter.p.product_type, filter.p.vendor, filter.v.option.size |
| water | filter.p.vendor |

Vấn đề:
- Filter "Product type" có 39 giá trị lẫn lộn (#10 Can / #10 Cans, Bucket / Buckets, "Deluxe Group"…).
- 2 filter màu song song: `colour_tag.colour` (Backpack Black…) và option `Colour`.
- Option "Size" trộn "Pack of 10 at $3.25" với S/M/L.
- `custom.size` trộn "2-10 workers" với Small/Medium/Large.
- Trang water chỉ có Vendor.

**Đề xuất theo nhóm danh mục cấp 1** (theo menu `new-menu`):

| Nhóm | Filter (nguồn) |
|---|---|
| Emergency Kits | Số người (custom.people_capacity), Số ngày (custom.supply_days), Loại kit (custom.kit_type), Màu (shopify.color-pattern), Giá, Còn hàng |
| Emergency Supplies | Category (Shopify), Brand (vendor), Giá, Còn hàng |
| Food & Water | Category (Freeze-dried / MRE / Ration / Water…), Brand, Shelf life (custom.shelf_life_years, khoảng), Servings (custom.servings, khoảng), Dietary (shopify.dietary-preferences), Giá |
| First Aid | CSA Type (custom.csa_type), Tỉnh (custom.province), Quy mô nơi làm việc (custom.workplace_size), Usage (shopify.first-aid-kit-usage), Brand, Giá |
| PPE | Category, Size (option Size), Màu (shopify.color-pattern), Độ dày (custom.thickness_mil), Pack Size (option), Brand |
| Packaging (mylar…) | Dung tích (custom.capacity_gallon), Kiểu túi (custom.bag_style: Open End / Ziplock / Stand-up / Clear), Độ dày (custom.thickness_mil), Pack Size (option) |
| Outdoor / Safety | Category, Brand, Giá |

Product type: chuẩn lại khoảng 15 giá trị nội bộ để báo cáo. Không dùng product type làm filter nữa; thay bằng Shopify Category (271 SP in-stock chưa có Category).

## 4. Breadcrumb

- `custom.primary_collection` (product, collection_reference): collection chính, admin chọn trong ô dropdown.
- `custom.parent_collection` (collection, collection_reference): collection cha, để tạo chuỗi nhiều cấp mà không phụ thuộc menu.
- Theme: Home > (cha của cha…) > primary_collection > Sản phẩm. Nếu sản phẩm chưa có primary_collection thì lấy collection đầu tiên có trong menu (fallback), và báo trong bảng kiểm tra.
- Bỏ: bảng map tag bc-* viết cứng trong `snippets/breadcrumbs.liquid`, section `custom_breadcrumb` gõ tay.

Đề xuất primary_collection cho từng SP (file `audit/breadcrumb-proposal.csv`). Cách chọn: (1) giữ theo tag bc-* nếu có; (2) collection duy nhất nằm trong `new-menu`; (3) collection sâu nhất trong menu. Đã loại các collection khuyến mãi/mùa vụ/feed (sale, black-friday, canada-day, klaviyo…).

| Cách chọn | SP active | SP khác |
|---|---|---|
| tag bc-* hiện tại | 73 | 5 |
| auto | 340 | 744 |
| CẦN CHỌN | 286 | 392 |

Cây cha-con lấy từ menu `new-menu` (3 cấp): 132 collection có cha. Bảng map tag bc-* trong theme: 11 cặp.

"CẦN CHỌN" = có nhiều collection cùng cấp hoặc không collection nào nằm trong menu. Người quản lý cần chọn tay (dự kiến 286 SP active). Giá trị parent_collection của collection lấy luôn từ cây `new-menu`.

## 5. Chuẩn option của variant

Tên chuẩn: **Size**, **Color**, **Pack Size**, **Number of People**, **Style**, và option riêng cho máy lọc nước (**Filter Lifespan**, **Filtration Rate**). Giá trị:
- **Size:** chỉ dùng XS / S / M / L / XL / XXL cho quần áo/găng, hoặc kích thước có đơn vị ("8 ft x 10 ft").
- **Pack Size:** dạng "Pack of N" / "Case of N". Không ghi giá trong tên giá trị.
- **Color:** tên màu đơn (Black, Red…). "Backpack Black" thành Black.
- **Number of People:** số nguyên 1–1000.

| Tên hiện tại | SP | active | tên chuẩn | ví dụ giá trị hiện tại |
|---|---|---|---|---|
| Size | 78 | 31 | **Size** | Medium, Large, Small, Extra Large, X-Large, Adult, X Small, X Large |
| Color | 36 | 6 | **Color** | Black, Blue, Grey, White, Red, Orange/Blue, Charcoal, Clear |
| Pack | 24 | 10 | **Pack Size** | Individual, Case of 6, Pack of 6, Pack of 12, Pack of 3, Orange Rolled, Charcoal Rolled, Pack of 24 |
| Colour | 14 | 5 | **Color** | Black, Red, Carbon, Silver, Yellow, Pink, Green, Grey |
| Pack of | 11 | 4 | **Pack Size** | Pack of 12, Pack of 60, Pack of 6, Pack of 24, Pack of 36, Pack of 3, Pack of 48, Pack of 1 |
| Lifespan: | 9 | 1 | **Filter Lifespan** | 6000 gal., 12000 gal., 24000 gal., 18000 gal. |
| Filtration Rate: | 9 | 1 | **Filtration Rate** | 4.0 gal. per hour, 7.0 gal. per hour, 3.5 gal. per hour, 7.0  gal. per hour, 5.5 gal. per hour, 6.5 gal. per hour, 26.0 gal. per hour, 11.0 gal. per hour |
| Pack Of | 3 | 0 | **Pack Size** | Pack of 12, Pack of 36, Pack of 60 |
| Price | 3 | 0 | **Price** | $1.00, $2.00, $2.25, $2.50, $2.75, $3.00, $3.25, $3.50 |
| Fluoride and Arsenic Reductions Options | 2 | 0 | **Fluoride and Arsenic Reductions Options** | 2 Fluoride and Arsenic Reductions, 4 Fluoride and Arsenic Reductions, 6 Fluoride and Arsenic Reductions, 8 Fluoride and Arsenic Reductions |
| Title: | 2 | 0 | **(bỏ)** | 2 Black Berkey Elements ($542.00), 4 Black Berkey Elements ($698.00), 6 Black Berkey Elements ($854.00), 2 Black Berkey Elements ($575.00), 4 Black Berkey Elements ($731.00), 6 Black Berkey Elements ($833.00), 8 Black Berkey Elements ($1043.00) |
| Package | 2 | 0 | **Pack Size** | 50 Masks, 1 Box (100 Pieces/Box), 10 Boxes (100 Pieces/Box) |
| Style | 2 | 0 | **Style** | Tiger, Rabbit, 80%, 50% |
| size | 2 | 1 | **Size** | a, b, M, L, XL |
| Choose Size | 2 | 2 | **Size** | Medium, Large, X Large, XX Large, 16 Feet, 6 Feet |
| Choose Pack | 2 | 2 | **Pack Size** | 12-PACK, 24-PACK, 48-PACK |
| Denominations | 1 | 0 | **Denominations** | $25.00, $50.00, $100.00, $250.00 |
| Colours | 1 | 0 | **Color** | Black, White, Yellow, Royal Blue, Red, Green, Orange |
| Small | 1 | 0 | **Size** | Small |
| 1. Choose Color | 1 | 1 | **Color** | Deluxe Red, Tactical Black |
| 2. Choose Number of People | 1 | 1 | **Number of People** | 1, 2, 3, 4 |

Giá trị Size đang trộn kiểu: Pack of 10 at $3.25, Pack of 50 at $14.99, Pack of 100 at $28.99, Small Stainless Steel Base (Travel Berkey), Medium Stainless Steel Base (Big Berkey), Large Stainless Steel Base (Royal Berkey), Xlarge Stainless Steel Base (Imperial & Crown), 1 Tube, 100 Tubes, X Small, Small, Medium, Large, X Large, 30 PCS of Mask, 8' x 10', 10' x 12', 12' x 16', 16' x 20', 20' x 20'

1663/1840 SP chỉ có variant mặc định. Các SP kit "1/2/3/4 người" hiện là SP riêng nối với nhau bằng nút (custom.choose_button…). Hướng đi: giữ SP riêng (tốt cho SEO, tồn kho riêng) và nối bằng `custom.product_group`, hoặc dùng Shopify Combined Listings (Plus có sẵn).

## 6. Gom template

File template product trong theme: 44 (không tính bản .context.ca). Template SP đang dùng: 29.

| template_suffix | SP | active | file tồn tại | gộp vào |
|---|---|---|---|---|
| (mặc định) | 1461 | 510 | có | product (mặc định) |
| first-aid-kit | 79 | 0 | có | product.first-aid |
| trio-mylar | 63 | 36 | có | product.supplies (có block subscription/bulk) |
| adrelate_mountain-house | 47 | 28 | có | product.food |
| food | 31 | 17 | có | product.food |
| adrelate-first-aid-kid | 19 | 13 | có | product.first-aid |
| trio-gloves | 17 | 9 | có | product.supplies (có block subscription/bulk) |
| packaging | 16 | 8 | có | product.supplies (có block subscription/bulk) |
| trio-gloves-subscription | 16 | 16 | có | product.supplies (có block subscription/bulk) |
| product-subscription | 15 | 15 | có | product.supplies (có block subscription/bulk) |
| berkey | 10 | 1 | có | product.water |
| emergency-kits | 9 | 0 | có | product.kit |
| essential-line | 8 | 8 | có | product.kit |
| adrelate-emergency-food | 8 | 7 | có | product.food |
| adrelate-mre | 6 | 6 | có | product.food |
| deluxe-red | 5 | 5 | có | product.kit |
| kn95-mask-subscription | 5 | 5 | có | product.supplies (có block subscription/bulk) |
| deluxe-black | 4 | 4 | có | product.kit |
| adrelate-wool-blanket | 4 | 4 | có | product.supplies (có block subscription/bulk) |
| blemished-berkey-water-systems | 3 | 0 | có | product.water |
| first-supplies | 3 | 0 | có | product.first-aid |
| ppe | 2 | 1 | có | product.supplies (có block subscription/bulk) |
| Default product | 2 | 0 | **không** | product (mặc định) |
| bzk-product-template | 2 | 2 | có | product.first-aid |
| emergency-supplies | 1 | 1 | có | product.kit |
| gift-card | 1 | 0 | có | product.gift-card |
| real-meal-black | 1 | 1 | có | product.food |
| fire-blanket | 1 | 1 | có | product.supplies (có block subscription/bulk) |
| adrelate-alcohol-prep-pad | 1 | 1 | có | product.first-aid |

Template có file nhưng không SP nào dùng (17): adrelate, adrelate-gloves, adrelate-gloves-button, adrelate-gloves-subscription, brand-story, breakpoint-test, context.ca, cross-selling, first-aid-equipment, form, home-garden, json, modal, preorder, product-landing, real-meal-red, water

**Đích: 6 template**, dùng chung section, khác nhau ở block và metafield:

| Template mới | Thay cho |
|---|---|
| product (mặc định) | default, Default product, các template không dùng |
| product.kit | essential-line, deluxe-red/black, emergency-kits, emergency-supplies |
| product.food | food, adrelate_mountain-house, adrelate-emergency-food, adrelate-mre, real-meal-black |
| product.first-aid | first-aid-kit, adrelate-first-aid-kid, first-supplies, bzk-product-template, adrelate-alcohol-prep-pad |
| product.supplies | trio-mylar, packaging, trio-gloves(+subscription), product-subscription, kn95-mask-subscription, ppe, fire-blanket, adrelate-wool-blanket. Subscription và bulk là block bật/tắt. |
| product.water | berkey, blemished-berkey-water-systems |

Kèm theo: 9 snippet `product-*-template.liquid` (gần như copy nhau) gom về 1 section `main-product` có block. Xoá 17 template không dùng sau khi theme mới lên.

## Thứ tự triển khai (đề xuất)

1. Tạo metafield definitions mới và metaobject `product_group`, `product_block`. Chưa xoá gì.
2. Script migrate dữ liệu cũ sang field mới, chạy trên **bản sao dữ liệu** để review (CSV trước/sau), rồi mới ghi lên store.
3. Gán Shopify Category + `custom.people_capacity`, `custom.kit_type`… cho SP active trước.
4. Theme mới (theme chưa publish) đọc field mới. Search & Discovery chuyển filter sang field mới.
5. Kiểm tra song song, publish theme, rồi mới xoá tag logic + metafield cũ.
