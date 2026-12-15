# 72hours.ca — Bộ tài liệu thiết kế website mới

**Kết luận:** Bộ tài liệu này chuẩn bị cho việc code lại storefront 72hours.ca trên một bản Expanse sạch (cùng theme đang dùng). Design làm sau. Dữ liệu vẫn nằm trong Shopify.

Ba thay đổi lớn:
1. Mọi sản phẩm dùng **một bộ custom field có validation**.
2. **Filter, search và breadcrumb đọc từ metafield**, không đọc tag hay handle.
3. **Biến thể theo chuẩn chung**, SP anh em gom bằng **Combined Listings**.

Ngày: 2026-12-11. Nguồn: bản crawl 1840 SP / 2435 variant / 396 collection, code theme cũ trong `old-code/`, audit trong `audit/`. Chưa có gì thay đổi trên store.

## 1. Thứ tự đọc

| # | File | Nội dung | Ai cần đọc |
|---|---|---|---|
| 1 | [01-scope-and-principles.md](01-scope-and-principles.md) | Mục tiêu, ngoài phạm vi, nguyên tắc, giữ/bỏ, giả định | Tất cả |
| 2 | [02-data-model.md](02-data-model.md) | Schema thống nhất: 38 product + 3 variant + 12 collection metafield, 6 metaobject, field bắt buộc theo dòng SP, chuẩn option, Combined Listings, quy trình tạo SP | Dev, người nhập liệu |
| 3 | [03-catalog-and-navigation.md](03-catalog-and-navigation.md) | Cây danh mục, menu, smart collection, breadcrumb (Liquid mẫu), URL/redirect | Dev, SEO |
| 4 | [04-filter-and-search.md](04-filter-and-search.md) | Component filter dùng chung, 20 filter Search & Discovery, sort, predictive search, synonym | Dev, marketing |
| 5 | [05-theme-architecture.md](05-theme-architecture.md) | Expanse sạch, quy ước file, 7 product + 4 collection template, block/section cần làm, bảng code cũ làm lại/bỏ, ngân sách hiệu năng | Dev |
| 6 | [06-features-spec.md](06-features-spec.md) | Đặc tả và tiêu chí nghiệm thu: PDP, giá sỉ, nhãn/lead time, Combined Listings, giỏ, Markets, B2B, SEO, analytics | Dev, QA, chủ store |
| 7 | [07-apps-and-integrations.md](07-apps-and-integrations.md) | App: giữ/thay/bỏ, cách nối | Chủ store, dev |
| 8 | [08-migration-plan.md](08-migration-plan.md) | 14 bước chuyển dữ liệu, script, QA, rollback, ngày publish | Dev, chủ store |
| 9 | [09-dev-workflow.md](09-dev-workflow.md) | Repo, nhánh, Shopify CLI, CI, PR checklist | Dev |
| 10 | [10-backlog.md](10-backlog.md) | Epic → việc, cỡ, phụ thuộc, đường găng | Dev, chủ store |
| 11 | [11-admin-app.md](11-admin-app.md) | Tuỳ biến trang Admin của Shopify: làm được gì, giới hạn, nguồn tài liệu |

File dữ liệu đi kèm:

| File | Nội dung | Sinh bởi |
|---|---|---|
| [config/metafield-definitions.json](config/metafield-definitions.json) | Định nghĩa field máy đọc được, dùng cho script tạo definition | `audit/defs_spec.py` |
| [option-value-mapping.csv](option-value-mapping.csv) | Option cũ → mới cho 2435/2435 variant | `audit/option_mapping.py` |
| [product-families.csv](product-families.csv) | 94 nhóm SP anh em (393 SP) | `audit/option_mapping.py` |
| [collections-plan.csv](collections-plan.csv) | 396 collection: loại, cha, filter group đề xuất | `audit/collections_plan.py` |
| [breadcrumb-pairs.csv](breadcrumb-pairs.csv) | Cặp breadcrumb cha/con đề xuất cho 1840 SP | `audit/breadcrumb_pairs.py` (đọc `audit/breadcrumb-proposal.csv`) |
| [mockup/admin-product-v2.html](mockup/admin-product-v2.html) | Mock trang SP trong Admin, bản 2 (bản 1: [admin-product-mock.html](mockup/admin-product-mock.html), còn dùng breadcrumb cũ) | — |
| `audit/architecture.md` | Bảng giữ/đổi/xoá cho toàn bộ metafield cũ | `audit/arch_data.py` |
| [product-structure.md](product-structure.md) | Bản đặc tả trước (2026-12-11). **Đã gộp vào 02/03/04/05/08**, giữ lại để tham chiếu. | — |

Sửa field: sửa `audit/defs_spec.py`, chạy lại nó và `audit/splice02.py` để cập nhật JSON và bảng trong 02.

## 2. Quyết định đã chốt

| Ngày | Quyết định | Nguồn |
|---|---|---|
| 2026-12-11 | Lấy dữ liệu qua Admin API chỉ đọc (app Dev Dashboard) | Thẻ quyết định trong thread |
| 2026-12-11 | Phạm vi audit: SP có nhãn "Currently In Stock" | Thẻ quyết định |
| 2026-12-11 | SP anh em (kit 1/2/3/4 người…) dùng **Combined Listings** | Thẻ quyết định |
| 2026-12-11 | Theme mới dựng trên Expanse sạch. Design làm sau. Dữ liệu vẫn ở Shopify. Custom field thống nhất cho mọi SP. Filter/search đồng nhất. | Yêu cầu của chủ store |
| 2026-12-11 | Breadcrumb không dùng tag. (Cách lấy dữ liệu ban đầu, `primary_collection` + chuỗi cha, đã được thay ngày 2026-12-15.) | Yêu cầu của chủ store |
| 2026-12-15 | Breadcrumb SP **cố định 2 cấp**: `Home / Cha / Con / Tên SP`, từ `custom.breadcrumb_parent` và `custom.breadcrumb_child`. Thay cho `custom.primary_collection` và chuỗi `custom.parent_collection`. | Chủ store, do assistant của project chuyển lại |
| 2026-12-15 | Giá sỉ: bậc và số lượng tính theo **từng variant**, không cộng dồn. % tiết kiệm = floor((giá gốc − giá bậc) / giá gốc × 100), giá gốc là compare-at nếu đang sale. Khoảng số lượng và "Best price" tự sinh. | Chủ store, do assistant của project chuyển lại |
| 2026-12-16 | Bảng giá sỉ bỏ cột %, thay bằng Regular Price (gạch ngang) và Your Price. Phần tính % ở dòng trên không còn áp dụng. Tên cột là đề xuất, chưa chốt. | Chủ store, sau họp với quản lý |
| 2026-12-16 | Trang sửa SP: ảnh ngay sau title, bỏ "Data check", thêm danh sách collection, option và variant theo giao diện Shopify, sửa được chữ hiển thị của option. | Chủ store, sau họp với quản lý |
| 2026-12-16 | Breadcrumb SP tối đa 2 cấp collection, cấp 2 không bắt buộc. Thay dòng "cố định 2 cấp" ngày 2026-12-15. | Chủ store |
| 2026-12-16 | Filter tự thêm dạng key/value, lưu thành metafield `filter.<key>` ([04](04-filter-and-search.md) §3.5). Cách lưu là đề xuất. | Chủ store (yêu cầu) |
| 2026-12-16 | Tồn kho, giao hàng và nhãn trên danh sách SP gộp thành Tag - Message (`custom.product_tags`). Thay `custom.lead_time_days` và `custom.badge`. | Chủ store (yêu cầu) |
| 2026-12-16 | Trang sửa SP trong Admin: giữ trang gốc của Shopify, thêm khối app "72hrs Tools" (Breadcrumb, Bulk pricing, Labels & shipping, Custom filters, và khối chữ hiển thị ở trang variant). Xem mock v4. Thứ tự Title, Description, Media theo trang gốc, thay yêu cầu "ảnh ngay sau title". Khối cao hơn 300px tự thu gọn ([giới hạn của Shopify](https://shopify.dev/docs/api/admin-extensions/2026-07/web-components/settings-and-templates/admin-block)). | Chủ store |
| đề xuất, chờ duyệt | Mọi đề xuất khác trong bộ tài liệu này | — |

## 3. Giả định

| # | Giả định | Ảnh hưởng nếu sai |
|---|---|---|
| A1 | Store dùng Shopify Plus (để có Combined Listings) | Đổi sang metaobject `product_group` |
| A2 | Theme mới vẫn là Expanse | Viết lại [05](05-theme-architecture.md) |
| A3 | `72hours.com` là store riêng cho Mỹ (theme cũ có hreflang trỏ sang và popup chuyển store) | [06](06-features-spec.md) §7 |
| A4 | Tiếng Anh chính, có tiếng Pháp qua GTranslate | [04](04-filter-and-search.md), locale |

## 4. Câu hỏi mở (cần chủ store trả lời)

| # | Câu hỏi | Chặn việc |
|---|---|---|
| Q1 | Dùng Expanse bản nào? Kết quả tìm kiếm cho thấy 9.0.0 (2026-02), chưa kiểm chứng trên Theme Store. License hiện tại có nâng cấp miễn phí không? | E0.2 |
| Q2 | Xác nhận store là Shopify Plus và cài được app Combined Listings | E3.3 |
| Q3 | Mỹ: chỉ dùng store riêng `72hours.com`, hay có thêm Market US trong store `.ca`? (theme có 2 template `.context.usa`) | E8.3 |
| Q4 | Giá sỉ được áp ở checkout bằng gì: app nào, Function nào, hay chỉ hiển thị? Ai ghi `pricing.bulk_discount`? | E3.1, E5.3 (đường găng) |
| Q5 | Subscription giữ Seal hay Shopify Subscriptions? (cả hai đang có block trên `product.json`, thêm Bulk Subscription của Jasmine) | E3.1, E5.9 (đường găng) |
| Q6 | Túi mylar "Bundle / Case": gộp thành 1 SP nhiều Pack Size, hay giữ SP riêng và gom bằng Combined Listing? | E3.4 |
| Q7 | Cây danh mục: `food`/`camping` vừa cấp 1 vừa cấp 2; `packaging-1` và `provincial-first-aid-kits` có 0 SP; vị trí của "Brand"; có giữ Bird Feed/Fertilizer không | E2.4 |
| Q8 | Tiếng Pháp có cần cho SEO không? Nếu có, nên chuyển từ GTranslate sang Shopify Translate & Adapt | E8.1 |
| Q9 | Logic quà tặng (trong `checkout.liquid` cũ và JS giỏ) còn cần không? Checkout đã chuyển sang Checkout Extensibility chưa? | E6.6 |
| Q10 | Kho có dùng line property "Ships in" và cart attribute "Shipping lead time" không? | E5.2 |
| Q11 | Có cần sự kiện analytics riêng (chọn bậc giá sỉ, gửi báo giá, đổi SP trong combined listing) không? | E8.2 |
| Q12 | Duyệt danh sách giá trị `custom.kit_line` / `kit_container` / `kit_use` | E2.5 |
| Q13 | Base color cho 12 tên màu marketing (Carbon, Wildberry…) | E2.6 |
| Q14 | Các app adrelate, `tc-72-hours-ca` (gullfoss), Trio Commerce: ai cung cấp, còn trả phí không, giữ hay bỏ? | E8.1 |

## 5. Việc chưa kiểm chứng

- Danh sách app đã cài trong Admin. Tôi chỉ thấy app có dấu vết trong code theme.
- App gán template nào cho collection nào (lưu trong Admin, không có trong theme).
- Giới hạn của Combined Listings và việc các app (review, subscription, giá sỉ) có tương thích không.
- Điểm Lighthouse của theme cũ (chưa đo).
- Version Expanse mới nhất và nội dung các release notes.
- Search & Discovery có cho chọn metafield làm searchable field không, và giới hạn số filter hiện tại.

## 6. Thuật ngữ

| Thuật ngữ | Nghĩa |
|---|---|
| PDP / PLP | Trang sản phẩm / trang danh sách (collection) |
| Metafield definition | Khai báo field: kiểu, validation, nơi hiện trong Admin. Field chưa có definition thì Admin không có ô nhập. |
| Metaobject | Đối tượng có nhiều field (FAQ, thông số, thành phần), tham chiếu được từ metafield |
| Category (taxonomy) | Danh mục chuẩn của Shopify (Standard Product Taxonomy). Nó mở ra các category metafield `shopify.*`. |
| Dòng SP | Product type sau khi chuẩn hoá (17 giá trị), quyết định template và field bắt buộc |
| Combined Listings | Tính năng Shopify Plus: gom nhiều SP thành 1 nhóm, hiện như option trên trang SP |
| Search & Discovery | App của Shopify để cấu hình filter, synonym, boost, gợi ý SP |
| Section / block / app block | Thành phần theme chỉnh được trong theme editor. App block do app cung cấp. |
| `x-*` | Tiền tố cho file tự viết trong theme mới |
| Dry-run | Chạy script chỉ để xem kết quả, không ghi lên store |
