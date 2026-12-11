# 07 — App và tích hợp

**Kết luận:**
- Theme mới chỉ nối app qua **app block** và **app embed**. Không dán script tay vào `theme.liquid`.
- Giữ: Okendo (review + loyalty), Klaviyo, 1 app subscription (cần chọn giữa Seal và Shopify Subscriptions), Shopify Inbox, GTranslate (nếu còn cần tiếng Pháp), app Combined Listings.
- Pixel quảng cáo (Triple Whale, LinkedIn, Bing, Clarity, ClickCease) chuyển sang **Customer Events** (Web Pixels) hoặc app embed chính thức.
- Bỏ khỏi theme: Stamped, Sendlane, Redo, Affirm/PayBright, Free Gift, speed-optimizer `__app-*`, Tapita/SchemaApp nếu chọn tự làm JSON-LD.

Nguồn: quét `old-code/` ngày 2026-12-11. Bằng chứng chi tiết (file:dòng) ở phụ lục cuối file. Tôi không kiểm tra danh sách app đã cài trong Admin. App chỉ inject qua `content_for_header` thì không thấy được trong code.

## 1. Bảng đề xuất

| App | Đang dùng ở | Đề xuất | Cách nối trong theme mới | Câu hỏi mở |
|---|---|---|---|---|
| **Okendo** Reviews + Loyalty/Referrals | Block reviews (39 template), star rating (38), loyalty/referral (trang reward). Embed bật. Thẻ SP đọc `okendo.summaryData`. | **Giữ** | App block "Reviews widget" trong PDP, "Star rating" trong thẻ SP/PDP, embed theme-settings. JSON-LD rating đọc metafield Okendo. | — |
| **Stamped** | Chỉ còn trong JSON-LD (`snippets/strucdata.liquid` đọc `stamped.reviews_*`) | **Bỏ** | — | Xoá metafield `stamped.*` sau khi JSON-LD chuyển sang Okendo |
| **Klaviyo** | Embed onsite bật. Section `newsletter` tự nạp thêm `klaviyo.js`. Snippet `include-klaviyo-script` (không ai gọi). Popup ở home `.context.ca`. | **Giữ** | Chỉ dùng embed. Form nhúng bằng block "Klaviyo form" hoặc div `klaviyo-form-{id}` trong section newsletter. Back-in-stock dùng block của Klaviyo. | Back-in-stock đang dùng Klaviyo hay chưa? |
| **Seal Subscriptions** | Embed bật. Block ở `product.json`, `product.essential-line.json` | **Chọn 1** trong 2 app subscription | App block trong PDP | Q5: Seal hay Shopify Subscriptions? Selling plan thực tế thuộc app nào? |
| **Shopify Subscriptions** | Block ở 14 product template. Embed **tắt**. Có code tự viết `subscription-components.js/.css` (99 KB). | như trên | App block. Bỏ JS tự viết nếu block của app đủ dùng. | như trên |
| **Bulk Subscription (Jasmine)** | Block bảng giá sỉ ở 5 template subscription | **Xem lại** | — | Trùng với bảng giá sỉ tự viết (`qty-table.js`, `product-form-qbreaks`) và `pricing.bulk_discount`. Q4: app/cơ chế nào thực sự áp giá sỉ ở checkout? |
| **adrelate (beta)** | Block recommendations (11), ad-func-card (9). Embed bật. Section `adrelate-recommendations`. | **Xem lại** | Nếu giữ: app block trong PDP | Ai cung cấp app này, đang trả phí không, có hiệu quả không? |
| **tc-72-hours-ca** (app riêng, block "gullfoss") | 22 block ở collection và PDP | **Xem lại** | — | App riêng cho store: ai viết, còn chạy không? Có liên quan tới Trio không? |
| **Trio Commerce** | 2 block ở `product.emergency-supplies` | **Xem lại** | — | Như trên |
| **Shopify Inbox** | Embed chat | **Giữ** | Embed | — |
| **GTranslate** | Embed flags bật, thêm `language-picker.js` tự nạp widget (2 đường) | **Giữ nếu cần tiếng Pháp**, chỉ dùng embed | Embed. Hoặc chuyển sang Shopify Translate & Adapt + Markets (ngôn ngữ thật, SEO tốt hơn). | Q8: tiếng Pháp có cần cho SEO không? |
| **Combined Listings** (Shopify) | chưa dùng | **Thêm** | Không cần block. Theme hỗ trợ option có `product_url`. | Xác nhận gói Plus (A1) |
| **Search & Discovery** (Shopify) | Đang dùng cho filter | **Giữ** | Theme đọc `collection.filters` / `search.filters` | — |
| Triple Whale | Pixel inline trong `theme.liquid` (dùng `eval`), cả `password` và `gift_card` layout | **Giữ, đổi cách nối** | App embed của Triple Whale hoặc Customer Events | — |
| LinkedIn Insight, Bing UET, Microsoft Clarity, ClickCease | Script inline trong `theme.liquid` | **Giữ, đổi cách nối** | Customer Events (custom pixel) hoặc app chính thức của từng bên | Còn chạy quảng cáo LinkedIn/Bing không? ClickCease còn cần không? |
| Google (GTM-5T6DH76) | Đã tắt trong theme ngày 2026-12-10 | **Không nối trong theme** | Google & YouTube app hoặc Customer Events | GA4 hiện chạy qua đâu? |
| Meta pixel | Không thấy trong theme | — | Facebook & Instagram app (Customer Events) | Chưa rõ |
| ipinfo.io (popup chuyển store Mỹ) | `theme.js` dòng 10363, token viết cứng | **Bỏ** | Shopify Markets + app Geolocation, hoặc section tự viết dùng `localization` | Q3: có store Mỹ riêng không, hay chỉ là Market? |
| Tapita SEO, SchemaApp, `strucdata` tự viết | 3 nguồn JSON-LD chồng nhau | **Chọn 1** | Đề xuất tự làm JSON-LD trong theme ([06](06-features-spec.md) §10) và tắt 2 nguồn kia | Tapita/SchemaApp có đang trả phí không? |
| Stamped, Sendlane, Redo, Affirm/PayBright, Free Gift | Code đã tắt hoặc comment | **Bỏ hẳn** | — | Gỡ app trong Admin nếu còn cài |
| Speed optimizer (`snippets/__app-*`, `assets/__app-*`) | Đã tắt nhưng vẫn bọc toàn trang trong `{% capture %}` | **Bỏ** | — | Gỡ app trong Admin nếu còn cài |

## 2. Quy tắc nối app trong theme mới

1. Chỉ dùng app block/app embed. Section nào cần chỗ cho app block thì khai báo `{"type": "@app"}` trong schema.
2. Pixel và tracking dùng Customer Events. `theme.liquid` không chứa script tracking.
3. Không sửa giao diện app bằng CSS `!important` rải rác. CSS cho app gom vào `assets/x-apps.css`.
4. Mỗi app có ghi chú trong bảng §1: ai quản lý, có tính phí không, ngày rà lại.
5. Gỡ app phải kèm việc dọn metafield và CSS của app đó.

## 3. Checkout

`layout/checkout.liquid` (330 dòng, logic quà tặng bằng jQuery với variant ID viết cứng, Clarity) là cách cũ đã bị Shopify khai tử. **Không chuyển sang theme mới.** Logic quà tặng nếu còn cần thì làm bằng Shopify Functions/discount hoặc app. Tuỳ biến checkout dùng Checkout Extensibility (Plus). Việc này ngoài phạm vi theme, nhưng cần kiểm tra trước khi lên (Q9).

## Phụ lục: bằng chứng

| App | Bằng chứng trong `old-code/` |
|---|---|
| Okendo | `shopify://apps/okendo/blocks/*` trong `templates/*.json`; `snippets/okendo-reviews-*.liquid`; `sections/emergency-kits-collection.liquid:131` |
| Stamped | `snippets/strucdata.liquid:15-22,146-153`; `snippets/product-reviews.liquid:19`; `layout/theme.liquid:574-591` (đã comment) |
| Klaviyo | embed trong `config/settings_data.json`; `sections/newsletter.liquid:2,41-43`; `snippets/include-klaviyo-script.liquid:6`; `sections/klaviyo-popup.liquid` |
| Seal / Shopify Subscriptions | `templates/product.json`, `product.essential-line.json`, 14 template có block `subscriptions/blocks/app-block`; `assets/subscription-components.js` |
| Bulk Subscription (Jasmine) | block `bulk-subscription-jasmine/blocks/bulk_pricing_table` trong 5 template |
| adrelate / tc-72-hours-ca / Trio | `adrelate-beta/blocks/*`, `tc-72-hours-ca/blocks/gullfoss-col`, `trio-commerce/blocks/*`; `sections/gullfoss-section-rendering.liquid` |
| GTranslate | embed `g-translate-shop-translator`; `snippets/language-picker.liquid:3-14`; `assets/language-picker.js:96` |
| Triple Whale | `layout/theme.liquid:102-121`; `layout/password.liquid:4-12`; `layout/gift_card.liquid:4-12` |
| LinkedIn / Bing / Clarity / ClickCease | `layout/theme.liquid:80-99`, `:388-391`, `:394-401`, `:445-484` |
| GTM | `layout/theme.liquid:64-75` (comment "disabled by request on 2026-12-10") |
| ipinfo | `assets/theme.js:10363`; `sections/geo-location.liquid` |
| Tapita / SchemaApp | `layout/theme.liquid:16`, `:347-371`; `snippets/tapita-seo-schema.liquid` |
| Speed optimizer | `layout/theme.liquid:12` và `:668`; `snippets/__app-*.liquid` (10 file) |
| Redo / Sendlane / Affirm | `layout/theme.liquid:20-45`, `:329-343`, `:597-660`; `snippets/product-template.liquid:389-393`; `assets/custom.js:284-289` |
