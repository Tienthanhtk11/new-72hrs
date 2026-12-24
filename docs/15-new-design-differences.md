# Điểm khác giữa NEW DESIGN và live

Theo dõi các điểm khác sau khi design mới (file `nd-*`) được đưa vào theme NEW DESIGN ngày 23/12/2026. So sánh ngày 24/12/2026 trên 615 sản phẩm đang bán. Variant, giá, SKU và tình trạng hàng giống hệt live.

Trạng thái: **Chưa làm**, **Chờ quyết định**, **Đang làm**, **Xong**.

## Danh sách xử lý

| # | Điểm khác | Phạm vi | Nguyên nhân | Trạng thái |
|---|---|---|---|---|
| 1 | Mất nút chọn màu | 7 thùng 5 Gallon Bucket with Ready Seal Lid | Code mới không đọc field cũ `my_fields.colour_variants` | Xong 24/12: đọc `my_fields.colour_variants` |
| 2 | Nút màu link sang nắp thường thay vì nắp open box | 3 nắp Ready Seal Lid open box | Như số 1 | Xong 24/12: như số 1 |
| 3 | Hiện chọn số người 2 lần | 72HRS Deluxe Backpack (trang gộp) | `nd-sibmap` thêm hàng link trong khi sản phẩm đã có option này | Xong 24/12: ẩn hàng link khi sản phẩm đã có option số người |
| 4 | Mất hàng Size và Colors | Molle Pouch Red (Compact) | Trang Compact Camo và Black đang 404, code mới ẩn hàng chỉ còn 1 nút | Chờ quyết định |
| 5 | Có thêm Subscribe & Save | 19 sản phẩm găng | Code mới hiện gói subscription có sẵn trên sản phẩm, live không hiện | Chờ quyết định |
| 6 | Hàng nút ghi tên "Options" | 104 sản phẩm chỉ khác tên hàng, gồm cả hàng màu | Tên hàng ghi cứng trong `nd-sibdata` và `nd-pdp-siblings` | Xong 24/12: tên hàng theo nhãn và field `peers.*`; nhóm không phải size hay màu vẫn ghi "Options" |
| 7 | Hiện 3 option chỉ có một giá trị | Imperial Berkey | Live ẩn, code mới hiện | Chưa làm |
| 8 | Thêm nút link sản phẩm cùng nhóm | 31 sản phẩm (Safety Vest, Flagging Tape, găng, MRE...) | Danh sách nhóm ghi cứng trong `nd-sibmap` | Chờ quyết định |
| 9 | Hai hàng "Number of Pieces" trùng nhau, nút không đánh dấu trang đang xem | 4 trang găng Blue Nitrile 4.0 mil | Dữ liệu link cũ, live cũng bị | Chưa làm |
| 10 | Template riêng không còn | 163 collection và 299 sản phẩm | File template không có trong NEW DESIGN, Shopify dùng template mặc định | Đang làm: collection đã có đủ template theo tên cũ (24/12), còn so nội dung riêng của template cũ và làm product template |
| 11 | Nội dung collection nằm trong code | Tiêu đề, menu nhóm, FAQ, landing page theo handle | `nd-cmap`, `nd-land`, `nd-faqset`, `nd-cat-prep`, `nd-gloves-hub` | Xong 24/12 cho trang collection, xem `docs/16-collection-templates-plan.md` |
| 12 | Breadcrumb sản phẩm lấy từ danh sách trong code | Mọi sản phẩm | `nd-ptrail` chỉ dùng metafield khi có trong `nd-pnav` | Xong 24/12: theo `custom.default_breadcrumb_collection`, cấp cha lấy từ menu. Sản phẩm chưa có giá trị vẫn dùng cách cũ |
| 13 | Widget của app bị vẽ lại trong code | Gợi ý sản phẩm, đánh giá, app chạy chung | Live: Adrelate `product-recommendations`, Trio Commerce `gullfoss-col`, Okendo `reviews-widget`; embed Klaviyo, Inbox, Adrelate, Seal, dịch ngôn ngữ. NEW DESIGN: `nd-pdp.js` tự vẽ, chỉ bật embed Okendo | Widget: xong 24/12, mỗi widget là một section riêng (đợt 6 trong docs/16). Embed: mới bật Adrelate; Klaviyo, Inbox, Seal, dịch ngôn ngữ chờ kriz |

Chi tiết từng sản phẩm: `audit/so-sanh-live-new-design-2026-12-24.xlsx`.

## Product template đang gán (1840 sản phẩm)

Mọi file product template trong NEW DESIGN đều dùng chung section `nd-product`. Bốn template subscription (`bzk-product-template`, `kn95-mask-subscription`, `product-subscription`, `trio-gloves-subscription`) khác ở chỗ có thêm khối app subscription. Kiểu trang (kit, găng, thực phẩm, cơ bản) do `nd-ptp` tự chọn theo tag, loại sản phẩm và collection, không theo template.

| Template | Sản phẩm | Đang active | Có trong NEW DESIGN | Có trong live |
|---|---|---|---|---|
| (mặc định) | 1461 | 524 | Có | Có |
| first-aid-kit | 79 | 4 | Không | Có |
| trio-mylar | 63 | 20 | Không | Có |
| adrelate_mountain-house | 47 | 47 | Không | Có |
| food | 31 | 17 | Có | Có |
| adrelate-first-aid-kid | 19 | 19 | Không | Có |
| trio-gloves | 17 | 11 | Không | Có |
| packaging | 16 | 10 | Không | Có |
| trio-gloves-subscription | 16 | 16 | Có | Có |
| product-subscription | 15 | 15 | Có | Có |
| berkey | 10 | 1 | Không | Có |
| emergency-kits | 9 | 0 | Không | Có |
| essential-line | 8 | 8 | Không | Có |
| adrelate-emergency-food | 8 | 7 | Không | Có |
| adrelate-mre | 6 | 6 | Không | Có |
| deluxe-red | 5 | 5 | Có | Có |
| kn95-mask-subscription | 5 | 4 | Có | Có |
| deluxe-black | 4 | 4 | Có | Có |
| adrelate-wool-blanket | 4 | 4 | Không | Có |
| blemished-berkey-water-systems | 3 | 0 | Không | Có |
| first-supplies | 3 | 0 | Không | Có |
| ppe | 2 | 1 | Không | Có |
| Default product | 2 | 0 | Không | Không |
| bzk-product-template | 2 | 2 | Có | Có |
| emergency-supplies | 1 | 1 | Không | Có |
| gift-card | 1 | 0 | Có | Có |
| real-meal-black | 1 | 1 | Có | Có |
| fire-blanket | 1 | 1 | Không | Có |
| adrelate-alcohol-prep-pad | 1 | 1 | Không | Có |

Template có trong NEW DESIGN nhưng chưa gán cho mục nào: brand-story, cross-selling, first-aid, form, kit, preorder, product-landing, supplies, water.

## Collection template đang gán (397 collection)

Mọi file collection template dạng JSON trong NEW DESIGN có nội dung giống nhau và dùng chung section `nd-collection`. Kiểu trang được chọn theo handle trong `nd-cmap`.

| Template | Collection | Có sản phẩm | Có trong NEW DESIGN | Có trong live |
|---|---|---|---|---|
| (mặc định) | 234 | 198 | Có | Có |
| by-brand | 18 | 18 | Không | Có |
| gloves-nitrile | 13 | 13 | Không | Có |
| emergency-supplies | 12 | 12 | Không | Có |
| first-aid-supplies | 12 | 12 | Không | Có |
| ppe | 12 | 12 | Không | Có |
| provin-first-aid-kits-sub | 12 | 12 | Không | Có |
| first-aid-kits-sub | 12 | 12 | Không | Có |
| food | 11 | 11 | Không | Có |
| gloves-generic | 10 | 10 | Không | Có |
| water | 6 | 6 | Không | Có |
| first-aid-equipment | 5 | 5 | Không | Có |
| gloves-vinyl | 5 | 5 | Không | Có |
| Default collection | 4 | 4 | Không | Không |
| car-emergency-kit | 4 | 4 | Không | Có |
| master | 3 | 1 | Không | Không |
| hiking-trekking | 3 | 3 | Không | Có |
| emergency-kits | 2 | 2 | Không | Có |
| survival-kit-customize | 2 | 2 | Không | Có |
| survival-kits | 2 | 2 | Không | Có |
| first-aid | 1 | 1 | Không | Có |
| mylar-collection-theme | 1 | 1 | Không | Có |
| food-group | 1 | 1 | Không | Có |
| ready-to-ship | 1 | 1 | Không | Có |
| survival-kit-customize-without-banner | 1 | 1 | Không | Có |
| fire-blankets | 1 | 1 | Không | Có |
| adrelate-ajax | 1 | 1 | Không | Có |
| black-friday-2025 | 1 | 1 | Không | Có |
| black-friday-deals | 1 | 1 | Không | Có |
| safety | 1 | 1 | Không | Có |
| first-aid-kits | 1 | 1 | Không | Có |
| camping | 1 | 1 | Không | Có |
| emergency-kits-supplies | 1 | 1 | Không | Có |
| provincial-first-aid-kits | 1 | 0 | Không | Có |
| packaging | 1 | 0 | Không | Có |

Template có trong NEW DESIGN nhưng chưa gán cho mục nào: brand, collection-landing, landing, no-promos, no-sidebar, promotion, vendor-ajax.
