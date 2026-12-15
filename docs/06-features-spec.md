# 06 — Đặc tả tính năng

**Kết luận:** Mỗi tính năng dưới đây có: dữ liệu nguồn, hành vi và tiêu chí nghiệm thu (AC). Một tính năng chỉ coi là xong khi đạt mọi AC trên `new-staging`, cả desktop lẫn mobile. Tên field theo [02](02-data-model.md). Tên block/section theo [05](05-theme-architecture.md).

## 1. PDP (trang sản phẩm)

**Thứ tự buy box (mặc định, chỉnh được trong theme editor):** title → star rating (@app) → `x-badges` → price + `x-unit-price` → `x-short-feature` → variant picker (gồm combined listing) → `x-lead-time` → `x-bulk-pricing` → quantity + buy buttons (hoặc `x-request-pricing`) → subscription (@app) → `x-promo-text` → `x-key-features` → `x-trust-icons`.

| # | AC |
|---|---|
| P1 | Mọi SP active hiển thị đúng title, giá, ảnh, variant mà không có lỗi Liquid hay JS console. Thử 2 SP cho mỗi template (7 template). |
| P2 | Block không có dữ liệu thì không render gì: không tiêu đề rỗng, không khoảng trắng thừa. |
| P3 | Đổi variant thì cập nhật: giá, đơn giá, ảnh, SKU, tồn kho/lead time, bảng sỉ (nếu có giá theo variant), URL `?variant=`. |
| P4 | SP 1 variant không hiện bộ chọn option. |
| P5 | Không có logic đọc tag hay handle. Grep `tags contains` và `handle ==` trong `x-*` = 0. |
| P6 | Tab chi tiết (`x-product-details`) chỉ hiện tab có dữ liệu. Mở/đóng được bằng bàn phím. |
| P7 | Có đúng 1 khối Product JSON-LD (§10). |
| P8 | Breadcrumb SP là `Home / Cấp 1 / Cấp 2 / Tên SP`, không chọn cấp 2 thì `Home / Cấp 1 / Tên SP` ([03](03-catalog-and-navigation.md) §5). Không phụ thuộc đường khách đi vào. |

## 2. Bán kèm và gợi ý

| Tính năng | Nguồn | AC |
|---|---|---|
| Frequently bought together | complementary products (Search & Discovery), Recommendations API `intent=complementary` | Hiện tối đa 4 SP, tick chọn rồi thêm vào giỏ một lần. Không có SP nào thì section ẩn. |
| Add-on Berkey | như trên | Không còn handle hay vị trí variant viết cứng |
| Related | Recommendations API `intent=related` | Bật/tắt theo template bằng setting, không theo handle collection |
| Recently viewed | Expanse | như trên |

## 3. Combined Listings (SP anh em)

| # | AC |
|---|---|
| C1 | Trên SP con (ví dụ kit 2 người), bộ chọn "Number of People" hiện đủ 1/2/3/4. Giá trị hiện tại được đánh dấu. |
| C2 | Chọn giá trị khác thì tới SP con tương ứng. URL đổi thành handle của SP con. Nội dung (giá, ảnh, mô tả, review) là của SP con. |
| C3 | Thẻ SP ở trang collection hiển thị theo cấu hình Combined Listings (SP cha hoặc từng SP con). Không có SP trùng lặp ngoài ý muốn. |
| C4 | Giá trị không bán (SP con hết hàng/draft) hiện mờ hoặc ẩn theo setting. |
| C5 | Không còn đọc `custom.choose_button`, `custom.multiple_choice_button`, `custom.deluxe_multi_choices`, `custom.multiple_size`, `peers.*`, `kits.*`, `my_fields.colour_variants`. |

## 4. Bảng giá sỉ

**Nguồn:** `pricing.bulk_discount` (`qtyBreakpoint`, `priceAfterDiscount`, `bulkPrice`, `variantId`), variant `price` và `compare_at_price`, `custom.hide_bulk_qty`. Cách tính ở [02](02-data-model.md) §3.1.

| # | AC |
|---|---|
| B1 | Tiêu đề "Buy More, Save More". Các cột: Quantity (ẩn được), Regular Price (gạch ngang), Your Price. Dòng ứng với số lượng đang chọn có nền xám. Giá ở bậc cuối màu đỏ. |
| B2 | Đổi số lượng thì bậc đánh dấu đổi theo. Bấm 1 bậc thì ô số lượng nhảy tới mức tối thiểu của bậc đó. |
| B3 | Regular Price lấy từ `bulkPrice`, Your Price lấy từ `priceAfterDiscount`. Không bậc nào có `bulkPrice` thì ẩn cột Regular Price. Không có cột %. Giá tiền lấy qua filter `money`, không ghép cứng ký tự `$`. |
| B4 | Thẻ SP ở collection hiện "From $X" (giá bậc thấp nhất) khi có bảng sỉ. |
| B5 | Giá thực tính ở giỏ/checkout khớp với bảng. **Phụ thuộc Q4**: phải biết app hay Function nào áp giá. Nếu là line property `_bulk_original_price` thì giữ nguyên tên property. |
| B6 | Bảng sai quy tắc (bậc 1 khác giá variant, giá không giảm dần) thì vẫn hiện nhưng script audit báo lỗi ([02](02-data-model.md) §3.1). |
| B7 | Đổi variant thì bảng đổi theo bậc của variant đó. Số lượng đếm riêng từng variant, ở PDP, giỏ và checkout đều vậy. |
| B8 | Khoảng số lượng ("1 - 5", "6 - 15", "51 +") tự sinh từ dữ liệu. |

## 5. Nhãn, tồn kho, lead time

| Tính năng | Nguồn | AC |
|---|---|---|
| Tag trên thẻ SP | `custom.product_tags` (`show_on` = list hoặc both), `custom.condition`, `custom.certifications`, giảm giá (compare_at), hết hàng | Chỉ hiện Tag, không hiện Message. Tối đa 2 nhãn trên thẻ, thứ tự: Sold out > Sale % > `custom.product_tags` > condition. |
| Shelf life / production date | `custom.shelf_life_years`, `custom.production_date`, `custom.best_before` | "N-Year Shelf Life · Made in <Tháng YYYY>". Có `best_before` thì ưu tiên. Có ở mọi template food/kit, không chỉ 3/8 như cũ. |
| Tag - Message trên PDP | `custom.product_tags` (`show_on` = page hoặc both), tồn kho variant | Hiện "Tag - Message", ví dụ "In stock - Shipping in 14 days". Message trống thì chỉ hiện Tag. Variant hết hàng: hiện "Out of stock", ẩn tag "In stock". |
| Line property lead time | Message của tag "In stock" | Khi thêm vào giỏ, ghi property "Ships in" để kho nhìn thấy, giống theme cũ. Message trống thì không ghi. Cart attribute "Shipping lead time" giữ nếu kho còn dùng (Q10). |
| Ẩn khỏi danh sách | `custom.hide_in_listing` | SP không hiện trong collection, search, gợi ý. Vào thẳng URL vẫn xem được. |

## 6. Giỏ hàng

| # | AC |
|---|---|
| K1 | Kiểu giỏ: drawer (giống cũ), có trang `/cart` dự phòng. |
| K2 | Free shipping bar đọc **1 nguồn** (theme setting theo market). Không còn số viết cứng trong JS. |
| K3 | Line item hiện: biến thể, selling plan (subscription), lead time, tiết kiệm từ giá sỉ (nếu có). |
| K4 | Upsell trong giỏ: complementary của SP vừa thêm, hoặc collection chọn trong setting. Rỗng thì ẩn. |
| K5 | Nút thanh toán nhanh (`content_for_additional_checkout_buttons`) có mặt. |
| K6 | Không có `setInterval` sửa giỏ ngầm. Quà tặng (nếu còn) do app/discount xử lý (Q9). |

## 7. Markets CA / US

| # | AC |
|---|---|
| M1 | Store `.ca` bán bằng CAD. Nếu có Market US trong cùng store thì giá USD theo Markets (Q3). |
| M2 | `72hours.com` là store riêng (hreflang cũ trỏ tới): hreflang `en-us` chỉ xuất hiện trên SP có `custom.available_in_us = true` và trên home. Domain US là theme setting, không viết cứng. |
| M3 | Gợi ý chuyển store cho khách ở Mỹ: dùng app geolocation của Shopify hoặc `localization`. Không gọi ipinfo bằng token công khai. |
| M4 | Free shipping, text giao hàng: setting riêng cho từng market. |

## 8. B2B / Request pricing

| # | AC |
|---|---|
| R1 | SP có `custom.request_pricing = true`: ẩn giá và nút mua, hiện nút "Request a quote" mở form (prefill tên SP, SKU). |
| R2 | Form `x-request-pricing-form`: tên, công ty, điện thoại, email, danh mục (chọn nhiều), số lượng, ghi chú. Gửi qua `form 'contact'`, có chống spam (reCAPTCHA của Shopify). |
| R3 | Collection có `custom.request_pricing` (metaobject cũ): chèn thẻ báo giá vào lưới ở hàng cấu hình được (thay `custom.request_pricing_row_number`). |
| R4 | Nếu dùng B2B của Shopify Plus (company, catalog, giá riêng) thì để giai đoạn sau, không nằm trong theme rebuild này. |

## 9. Subscription

| # | AC |
|---|---|
| S1 | Chỉ 1 app subscription (Q5). Widget là app block trong PDP. |
| S2 | SP có selling plan thì hiện widget. Không phụ thuộc template suffix. |
| S3 | Bỏ `subscription-components.js/.css` nếu app block đủ dùng. |

## 10. SEO

| Mục | AC |
|---|---|
| Title / meta | `<title>` = SEO title nếu có, nếu không thì title SP + " – 72HRS". Meta description = SEO description, nếu không thì `custom.short_feature`. |
| Canonical | PDP luôn `/products/{handle}`. Collection dùng mặc định của Shopify. |
| JSON-LD Product | 1 khối: name, sku, gtin (barcode), brand (vendor), image, description, offers (mỗi variant: price, priceCurrency, availability, url), aggregateRating + review count từ **Okendo**. Không còn Stamped. |
| JSON-LD khác | BreadcrumbList ([03](03-catalog-and-navigation.md) §5), FAQPage (SP/collection có `custom.faq`), Organization + WebSite (home). Tắt Tapita/SchemaApp hoặc chỉ giữ 1 nguồn ([07](07-apps-and-integrations.md)). |
| hreflang | §7 M2 |
| Ảnh | alt bắt buộc, lấy alt của media, không có thì dùng title SP |
| Sitemap | collection `feed` và SP `Service` có `seo.hidden = 1` |
| Kiểm tra | Rich Results Test pass cho 1 SP mỗi template, 1 collection có FAQ |

## 11. Analytics

| Sự kiện | Nguồn | AC |
|---|---|---|
| page_viewed, product_viewed, collection_viewed, search_submitted, product_added_to_cart, cart_viewed, checkout_started, checkout_completed | Shopify Customer Events (chuẩn) | Kiểm tra bằng Pixel Helper / chế độ test của Customer Events |
| Pixel: GA4, Meta, Triple Whale, LinkedIn, Bing, Clarity, ClickCease | App hoặc custom pixel trong Customer Events | Không có script nào trong `theme.liquid`. Mỗi pixel bắn đúng 1 lần. |
| Sự kiện riêng: bulk_tier_selected, request_quote_submitted, combined_listing_switched | `Shopify.analytics.publish` từ JS của theme | Có trong custom pixel nếu team cần (Q11) |

## 12. Hiệu năng, a11y, đa ngôn ngữ

Xem [05](05-theme-architecture.md) §8. Ngoài ra:
- Mọi text hiển thị nằm trong locale. Có bản `fr` nếu giữ tiếng Pháp (Q8).
- Các thành phần tương tác (tabs, drawer, filter, combined listing) dùng được bằng bàn phím, có `aria-*` đúng.
