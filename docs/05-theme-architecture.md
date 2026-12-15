# 05 — Kiến trúc theme

**Kết luận:**
- Nền là Expanse bản mới nhất, cài sạch.
- Code thêm vào nằm trong file tiền tố `x-`, file gốc của Expanse sửa ít nhất có thể.
- Template: 6 product + `gift-card`, 4 collection, 3 page.
- PDP dùng 1 section `main-product` của Expanse, thêm khoảng 12 block mới đọc metafield. Thay cho 8 snippet copy nhau, khoảng 8.100 dòng.
- Collection và search dùng chung `x-facets`, `x-product-grid`, `x-product-card`.
- Không jQuery, không script tracking trong theme, không handle viết cứng.

## 1. Theme gốc

| Mục | Hiện tại | Đích |
|---|---|---|
| Theme | Expanse 4.0.1 (Archetype), sửa trực tiếp nhiều (đánh dấu "kriz"; `theme.js` unminified 338 KB đã sửa) | Expanse mới nhất cài từ Theme Store |
| Version mới nhất | — | Kết quả tìm kiếm cho thấy 9.0.0 (2026-02-03), các mốc 8.0.0 (2025-10), 7.0.0 (2025-06, ghi "listings theme directory"), 6.x (2024–2025). **Chưa kiểm chứng trên Theme Store** (Q1). |
| License | — | Store đã có license Expanse. Cần xác nhận nâng cấp miễn phí (Q1). |

Việc đầu tiên khi có bản sạch: đọc release notes 5.0 → bản mới nhất. Ghi lại vào `theme/UPSTREAM.md` những thay đổi ảnh hưởng tài liệu này: cấu trúc section product, hỗ trợ combined listing, hệ filter, section group header/footer.

## 2. Quy ước thư mục và đặt tên

| Loại | Quy ước | Ví dụ |
|---|---|---|
| Section mới | `sections/x-<tên>.liquid` | `x-bulk-pricing.liquid` |
| Block mới trong `main-product` | Nếu bản Expanse mới có theme blocks (`blocks/`): `blocks/x-<tên>.liquid`. Nếu không: thêm `case` trong `main-product` và snippet `x-pdp-<tên>.liquid`. | `blocks/x-key-features.liquid` |
| Snippet mới | `snippets/x-<tên>.liquid` | `x-product-card.liquid` |
| JS | `assets/x-<tên>.js`, web component `<x-tên>`, nạp `defer` hoặc `type="module"`, chỉ khi section có mặt | `x-bulk-pricing.js` |
| CSS | `assets/x-<tên>.css`, nạp theo section. CSS chung ở `assets/x-base.css` (dưới 30 KB) | — |
| Text | `locales/en.default.json` khoá `x.*`, bản dịch `fr.json` | `x.pdp.lead_time` |
| Sửa file gốc | Chỉ khi bắt buộc. Comment `72h:` tại chỗ sửa, ghi vào `theme/CUSTOMIZATIONS.md` | — |

## 3. Layout và section group

| File | Nội dung |
|---|---|
| `layout/theme.liquid` | Bản của Expanse. Thêm: `x-base.css`, snippet `x-breadcrumbs` (nếu không đặt trong section), snippet `x-json-ld`. Không có script tracking. Không bọc `{% capture %}`. |
| `sections/header-group.json` | announcement/promo bar, header (menu chính chọn trong setting), không còn `geo-location` dùng ipinfo |
| `sections/footer-group.json` | newsletter (Klaviyo), footer |
| `layout/password.liquid`, `gift_card.liquid` | Bản gốc, không pixel inline |
| Không dùng | `layout/checkout.liquid` (đã khai tử), `layout/black-friday-2026.liquid`, `layout/emergency-kit-collection.liquid` |

## 4. Template đích

### 4.1 Product (7)

| Template | Product type ([02](02-data-model.md) §2.2) | Block / section riêng (ngoài bộ chung §5.1) | Thay cho template cũ |
|---|---|---|---|
| `product` | gear, service | — | default, adrelate, adrelate-gloves(-button), cross-selling, brand-story, product-landing, preorder, first-aid-equipment, home-garden, water, ppe, fire-blanket, essential-line, breakpoint-test, form, modal (ajax) |
| `product.kit` | Emergency Kit, Kit Refill | `x-whats-included`, `x-kit-compare` (section, thay `product-kit-family-picker`), video, `x-media-blocks` | emergency-kits, deluxe-red, deluxe-black, real-meal-black, real-meal-red, emergency-supplies |
| `product.food` | Food, Water | `x-shelf-life` (production date / best before), `x-specs` (nutrition) | food, adrelate-emergency-food, adrelate-mre, adrelate_mountain-house |
| `product.first-aid` | First Aid Kit, First Aid Supply | `x-whats-included`, `x-downloads` (PDF quy định) | first-aid-kit, adrelate-first-aid-kid, adrelate-alcohol-prep-pad, first-supplies, bzk-product-template |
| `product.supplies` | PPE, Gloves, Food Storage Packaging | `x-bulk-pricing` hiện rõ, block subscription (@app), `x-unit-price` | trio-mylar, trio-gloves, trio-gloves-subscription, adrelate-gloves-subscription, product-subscription, kn95-mask-subscription, packaging, adrelate-wool-blanket |
| `product.water` | Water Filtration | `x-variant-specs` (lifespan, filtration rate từ variant metafield), add-on (complementary) | berkey, blemished-berkey-water-systems |
| `product.gift-card` | Gift Card | — | gift-card |

Tổng: 7 template, thay cho 29 template đang dùng + 17 không dùng + 23 bản ghi đè `.context.ca`.

Bản ghi đè theo market (`*.context.ca.json`): **không dùng nữa**, trừ khi có nội dung khác thật sự giữa CA và US. Hiện các bản ghi đè chủ yếu tắt block subscription và đổi thứ tự tab. Khác biệt theo market thì làm bằng setting/metafield hoặc Markets.

### 4.2 Collection (4)

| Template | Dùng cho | Thay cho |
|---|---|---|
| `collection` | collection `category` | default, no-promos, no-sidebar, collection-category, booster-cable, survival-kit-customize(-without-banner), first-aid-kits(-hub, -sub), provin-first-aid-kits-sub, first-aid-supplies, first-aid-equipment, camping, hiking-trekking, gloves(×4), food, water, ppe, car-emergency-kit, emergency-supplies, mylar-collection-theme |
| `collection.landing` | hub cấp 1, trang nội dung + lưới | emergency-kits, emergency-kit-abtest, emergency-kits-supplies, first-aid, food-group, packaging, provincial-first-aid-kits, safety, survival-kits, freeze-dried-food, mountain-house, wise-food-storage, fire-blankets, collection-landing, emergency-revision |
| `collection.promotion` | sale, mùa vụ | sales, black-friday-deals, black-friday-2025, custom-christmas, first-aid-kit-clearance, ready-to-ship |
| `collection.brand` | hãng | by-brand |

Bỏ: `collection.adrelate-ajax`, `collection.paginax.liquid` (code chết). `collection.vendor-ajax.liquid` chỉ giữ nếu section "more from vendor" còn dùng.

Khác biệt giữa các collection (thẻ danh mục con, banner, FAQ, nội dung SEO) đi qua collection metafield ([02](02-data-model.md) §3: `custom.subcollections`, `custom.banner`, `custom.intro`, `custom.faq`, `custom.show_subcollections`). Không làm template mới cho từng collection.

### 4.3 Page, khác

| Template | Dùng cho |
|---|---|
| `page` | trang nội dung thường |
| `page.landing` | landing (kit, earthquake, Black Friday…) dựng bằng section chung |
| `page.contact` | liên hệ, request pricing (form) |
| `index`, `search`, `cart`, `404`, `blog`, `article`, `list-collections`, `password`, customer | bản Expanse |

31 template page hiện có: rà từng trang. Trang còn dùng thì chuyển sang 3 template trên, trang không dùng thì bỏ.

## 5. Section, block, snippet cần làm

### 5.1 Block PDP (trong `main-product`)

| Block | Mục đích | Setting | Dữ liệu |
|---|---|---|---|
| (gốc) title, price, variant picker, quantity, buy buttons, description, share | Expanse | — | product |
| `x-short-feature` | Đoạn tóm tắt dưới title | — | `custom.short_feature_title`, `custom.short_feature` |
| `x-badges` | Nhãn: badge, condition, chứng nhận, shelf life | hiện loại nào | `custom.badge`, `custom.condition`, `custom.certifications`, `custom.shelf_life_years`, `custom.production_date` |
| `x-lead-time` | "In stock – ships in 1–2 days" / "Ships in N days" / hết hàng | ngưỡng tồn kho, text mặc định (theme setting) | `custom.lead_time_days`, variant inventory, theme setting thông báo giao hàng |
| `x-bulk-pricing` | Bảng giá sỉ, đồng bộ với ô số lượng, cột "You save" theo %, nhãn "Best price" ở bậc cuối | ẩn cột qty | `pricing.bulk_discount`, `custom.hide_bulk_qty`, variant price |
| `x-unit-price` | Đơn giá theo đơn vị | — | variant `custom.pack_quantity` hoặc unit price chuẩn của Shopify |
| `x-key-features` | Danh sách key features | số dòng tối đa | `custom.key_features` |
| `x-promo-text` | Dòng khuyến mãi | — | `custom.additional_discount_text` |
| `x-request-pricing` | Thay nút mua bằng "Request a quote" | link form | `custom.request_pricing` |
| `x-trust-icons` | 3 icon: bảo hành, free ship, đổi trả | text, link, icon (setting, có dịch) | setting (thay block `icon_text` đang viết cứng chữ EN/FR) |
| `x-loyalty-points` | "Earn N points" | hệ số điểm | variant price (cũ dùng `product.price`); hoặc bỏ nếu Okendo có block riêng |
| `@app` | Okendo star rating, subscription widget | — | app |

### 5.2 Section dưới buy box

| Section | Mục đích | Dữ liệu |
|---|---|---|
| `x-product-details` | Tabs/accordion: Overview, Features, What's included, Specs, FAQ, Reviews. Tab nào không có dữ liệu thì tự ẩn. **Thay cho** `product-sections-template` (1456 dòng) + 32 block lưu trong từng template + dấu `!!!!!tabs!!!!!` trong description. | description, `custom.key_features`, `custom.whats_included`, `custom.specifications`, `custom.faq`, `custom.downloads`, Okendo |
| `x-media-blocks` | Khối ảnh/text marketing | `custom.media_blocks` |
| `x-kit-compare` | So sánh các dòng kit (Essential/Deluxe/Real Meal). Hàng so sánh là block, không viết cứng. | section blocks + product reference |
| `x-complementary` | Frequently bought together / add-on (Berkey) | Recommendations API `intent=complementary` |
| (gốc) product-recommendations, recently-viewed | Expanse | API, localStorage |
| `x-video` | Video sản phẩm | `custom.overview_video` |

### 5.3 Collection, search, chung

| Thành phần | Mục đích | Dữ liệu |
|---|---|---|
| `main-collection` (gốc, sửa nhẹ) | Header collection, lưới, filter | collection |
| `x-collection-hero` | Banner + intro | `custom.banner`, `custom.banner_mobile`, `custom.intro` |
| `x-subcollections` | Thẻ hoặc pill danh mục con (1 section cho mọi hub; thay 11 loại block thẻ và 4 section pill) | `custom.subcollections`, `custom.icon` |
| `x-collection-faq` | FAQ cuối trang + FAQPage JSON-LD | `custom.faq` |
| `snippets/x-facets.liquid` | Filter + sort dùng chung ([04](04-filter-and-search.md) §2) | `collection.filters` / `search.filters` |
| `snippets/x-product-grid.liquid` | Lưới SP | — |
| `snippets/x-product-card.liquid` | Thẻ SP: ảnh, title, giá/khoảng giá sỉ, badge, rating, swatch (combined listing), lead time | `custom.badge`, `custom.lead_time_days`, `pricing.bulk_discount`, `custom.hide_in_listing`, Okendo |
| `snippets/x-breadcrumbs.liquid` | Breadcrumb + JSON-LD ([03](03-catalog-and-navigation.md) §5) | `custom.breadcrumb_parent`, `custom.breadcrumb_child` (SP); `custom.parent_collection` (trang collection) |
| `snippets/x-json-ld.liquid` | Product, Offer, AggregateRating (Okendo), Organization, WebSite | product, Okendo |
| `x-request-pricing-form` | Form báo giá B2B (gộp `request-pricing` + `new-request-pricing`) | `form 'contact'` |
| `x-content-*` | Section nội dung chung cho landing: rich text, image-text, video-text, icon-text, logo list, testimonials, comparison table, FAQ. Ưu tiên section gốc của Expanse, chỉ làm mới khi thiếu. | setting |

## 6. Code tùy biến cũ: làm lại hay bỏ

| Tính năng | File cũ (`old-code/`) | Quyết định | Làm lại bằng |
|---|---|---|---|
| Bảng giá sỉ | `snippets/qty-table.liquid`, `product-form-qbreaks.liquid`, `assets/qty-table.js` (40 KB), `snippets/qbreaks.liquid` (rỗng) | Làm lại | block `x-bulk-pricing` |
| Khoảng giá từ bậc sỉ | `snippets/product-template.liquid` L296-387 (viết cứng product id `15420053291104`) | Làm lại | `x-product-card` + block price |
| Line property `_bulk_original_price` | `product-form-qbreaks.liquid`, `snippets/cart-item.liquid:156-224` | **Chờ Q4**: cơ chế áp giá sỉ ở checkout | giữ nếu app/Function đang đọc nó |
| Nhãn "Ships in" / lead time / thông báo giao hàng | `snippets/shipping-delay.liquid` (376 dòng, 7 kiểu), tag `Ships in …`, setting `shipping_notice_*`, SKU `72RP-013` viết cứng | Làm lại | `x-lead-time` + `custom.lead_time_days` + theme setting |
| Badge shelf life / production date | `snippets/shelf-life-badge.liquid`, `production-date.liquid`; chỉ có ở 3/8 template | Làm lại | `x-badges` / `x-shelf-life` |
| Badge thẻ SP | `snippets/product-grid-item.liquid:9-114` (tag `_label_*`, `Best_Seller`, `Approved_by` + ảnh CDN viết cứng, promo Mountain House viết cứng theo title) | Làm lại | `x-product-card` + `custom.badge`, `custom.certifications` |
| Choose button / peers / colour peers / kit form | `snippets/choose-button.liquid` (lỗi ghi đè biến `product`), `product-form-kits-*.liquid` (5 file), namespace `peers`, `my_fields.colour_variants` | **Bỏ** | Combined Listings |
| Kit family picker | `sections/product-kit-family-picker.liquid` (1805 dòng) | Làm lại gọn | `x-kit-compare` |
| Berkey add-on | `snippets/product-berkey-template.liquid` L835-1030 (handle + vị trí variant viết cứng) | Làm lại | `x-complementary` |
| Blemished Berkey form | `snippets/product-form-blemished-berkey.liquid` (tag `blemishedberkey`) | Bỏ | `custom.condition` + form chuẩn |
| Tabs / description tabs | `sections/product-sections-template.liquid`, `snippets/page-block-*`, `assets/custom.js` `initCustomProdScr` | Làm lại | `x-product-details` |
| FAQ PDP | `sections/product-meta-faq.liquid`, `snippets/product-faq-metadata.liquid` (JS bọc h4) | Làm lại | `custom.faq` (metaobject) + FAQPage JSON-LD |
| Subscription | `snippets/subscription-purchase-controls.liquid`, `assets/subscription-components.js/.css` (99 KB), danh sách suffix viết cứng ở 3 nơi | **Chờ Q5** | App block của app được chọn |
| Request pricing | `sections/request-pricing.liquid`, `new-request-pricing.liquid`, thẻ chèn hàng N trong `collection-grid.liquid` | Làm lại | `x-request-pricing-form` + block `x-request-pricing` + thẻ trong lưới (giữ collection metafield `custom.request_pricing`) |
| Floating ATC | `sections/floating-add-to-cart.liquid` (chỉ xét `bulkdisc`) | Làm lại hoặc dùng sticky ATC của Expanse nếu bản mới có | — |
| Trust icons | `snippets/product-pdp-mobile-header.liquid` (chữ EN/FR viết cứng, link đổi trả trỏ nhầm sang privacy policy) | Làm lại | `x-trust-icons` |
| Free shipping | "$99.99" viết cứng ở 3 file Liquid; `theme.js:2238` viết cứng 9999 cents | Làm lại | theme setting theo market, 1 nguồn |
| Quà tặng | `theme.js:10736` (`setInterval` 2 giây xoá dòng quà khi dưới 10000 cents), tag `gift_products_hide`, `layout/checkout.liquid` | Bỏ khỏi theme | App hoặc discount/Function (Q9) |
| Hub detection | chuỗi ~71 handle ×4 file (`main-collection.liquid:15-55`, `collection-grid-filters.liquid:24-65`, `collection-grid.liquid:29-63`, `collection-category-buttons.liquid:9-47`) | Bỏ | `custom.collection_type` + `custom.subcollections` |
| Danh sách mobile viết cứng | `collection-grid.liquid:290-922` | Bỏ | `x-subcollections` |
| Filter mylar bằng JS | `sections/mylar-collection-theme.liquid`, `assets/collection-mylar-theme.js` | Bỏ | filter native + `custom.capacity`, `custom.bag_style`, `custom.thickness_mil` |
| Breadcrumb | `snippets/breadcrumbs.liquid` (314 dòng, map `bc-*`, `linklists.main-menu`), `sections/custom_breadcrumb.liquid` | Làm lại | `x-breadcrumbs` |
| JSON-LD | `snippets/product-template-variables.liquid` + `strucdata.liquid` (2 Product/PDP), Tapita, SchemaApp, JSON-LD viết cứng cho `nitrile-gloves` (`collection-header.liquid:191-280`) | Làm lại, 1 nguồn | `x-json-ld` |
| Geo popup | `sections/geo-location.liquid`, `theme.js:10363` (token ipinfo) | Bỏ | Markets / app geolocation (Q3) |
| hreflang CA/US | `snippets/hreflang-tags.liquid` (tag `available-in-us`, domain viết cứng) | Làm lại | `custom.available_in_us` + setting domain US (Q3) |
| Ngôn ngữ | `snippets/language-picker.liquid`, `assets/language-picker.js` | Bỏ phần tự viết | app embed (Q8) |
| Landing mùa vụ | `black-friday-2026`, `christmas-*`, `halloween-bundle`, `earthquake-landing`, `medivex-bzk-landing` + CSS/JS riêng | Bỏ | `page.landing` + section chung |
| Speed app, Sendlane, Redo, Affirm, Stamped | xem [07](07-apps-and-integrations.md) | Bỏ | — |
| Section lỗi | `sections/our-kits.liquid` render snippet không tồn tại (đang dùng ở `page.emergency-kit-rmk`) | Bỏ | — |

## 7. Quy ước CSS/JS

- Không jQuery. Theme cũ đã bỏ jQuery khỏi layout nhưng `custom.js`, fancybox, slick vẫn gọi `$`.
- Một thư viện slider duy nhất: dùng slider có sẵn trong Expanse. Không thêm Swiper qua CDN (theme cũ nạp 2 bản Swiper).
- CSS theo section, không `!important`. Theme cũ nạp 784 KB CSS ở mọi trang, trong đó `custom-2.css` 400 KB và `themetim.css` 160 KB.
- Không có cặp file `x.css` và `x.css.liquid` cùng tồn tại (theme cũ có 4 cặp).
- Ảnh: `image_url` + `image_tag` có `widths`, `sizes`, width/height. Ảnh LCP có `fetchpriority="high"`, không lazy.
- JS theo component, nạp khi section có mặt. Gọi dữ liệu bằng Section Rendering API, không `all_products[]` trong vòng lặp.

## 8. Ngân sách hiệu năng và a11y

| Chỉ số | Ngưỡng (mobile, Lighthouse) | Ghi chú |
|---|---|---|
| Performance | ≥ 70 trên home, PLP, PDP | Ngưỡng tạm. Đo theme cũ trước để có mốc (chưa đo). |
| LCP | ≤ 2.5 s | |
| CLS | ≤ 0.1 | |
| CSS của theme (không tính app) | ≤ 150 KB trên mỗi trang | cũ: khoảng 784 KB |
| JS của theme (không tính app) | ≤ 200 KB trên mỗi trang | cũ: khoảng 656 KB |
| Accessibility | ≥ 90 | label cho form, focus nhìn thấy, contrast AA, alt ảnh |

## 9. Theme Check

- Cấu hình `theme/.theme-check.yml`: bật mặc định, `--fail-level error` trong CI.
- Theme cũ: 1415 lỗi (414 error), nhiều nhất là `img_url` cũ (299), ảnh thiếu width/height (225), snippet mồ côi (158), thiếu bản dịch (138). Theme mới đặt mục tiêu 0 error, warning chỉ cho phép ở file gốc của Expanse.
- Thêm kiểm tra riêng trong CI ([09](09-dev-workflow.md) §6): không có `handle ==`, `tags contains`, `gid://`, `all_products[` trong file `x-*`.
