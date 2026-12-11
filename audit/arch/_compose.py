#!/usr/bin/env python3
"""Compose audit/architecture.md from arch/*.md fragments (run arch_data.py first)."""
import os
D = os.path.dirname(os.path.abspath(__file__))
r = lambda n: open(os.path.join(D, n)).read()

doc = r('_intro.md') + """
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

""" + r('metafields.md') + """
Lưu ý: chỉ XOÁ sau khi đã chép dữ liệu sang field mới và theme mới không còn đọc field cũ. Key thuộc app (freightcom, redo, ExtraProductOptions…) chỉ xoá khi đã chắc app đã gỡ.

## 2. Tag điều khiển logic → metafield

""" + r('tags.md') + """
Tag sau khi chuyển chỉ còn dùng cho mục đích công khai/tìm kiếm (ví dụ: "1 Gallon", "Open End"). Code theme đang kiểm tra `_label_` nhưng không SP nào có tag này, nên đó là code chết.

## 3. Filter

**Đang chạy** (đọc từ HTML trang collection public, vì Search & Discovery không có API đọc cấu hình):

""" + r('filters.md') + """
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

""" + r('breadcrumb.md') + """
"CẦN CHỌN" = có nhiều collection cùng cấp hoặc không collection nào nằm trong menu. Người quản lý cần chọn tay (dự kiến 286 SP active). Giá trị parent_collection của collection lấy luôn từ cây `new-menu`.

## 5. Chuẩn option của variant

Tên chuẩn: **Size**, **Color**, **Pack Size**, **Number of People**, **Style**, và option riêng cho máy lọc nước (**Filter Lifespan**, **Filtration Rate**). Giá trị:
- **Size:** chỉ dùng XS / S / M / L / XL / XXL cho quần áo/găng, hoặc kích thước có đơn vị ("8 ft x 10 ft").
- **Pack Size:** dạng "Pack of N" / "Case of N". Không ghi giá trong tên giá trị.
- **Color:** tên màu đơn (Black, Red…). "Backpack Black" thành Black.
- **Number of People:** số nguyên 1–1000.

""" + r('options.md') + """
1663/1840 SP chỉ có variant mặc định. Các SP kit "1/2/3/4 người" hiện là SP riêng nối với nhau bằng nút (custom.choose_button…). Hướng đi: giữ SP riêng (tốt cho SEO, tồn kho riêng) và nối bằng `custom.product_group`, hoặc dùng Shopify Combined Listings (Plus có sẵn).

## 6. Gom template

""" + r('templates.md') + """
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
"""
open(os.path.join(os.path.dirname(D), 'architecture.md'), 'w').write(doc)
print('ok', len(doc))
