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
