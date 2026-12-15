# 01 — Phạm vi và nguyên tắc

**Kết luận:** Code lại storefront 72hours.ca trên một bản Expanse sạch (cùng theme đang dùng). Dữ liệu vẫn nằm trong Shopify. Mọi sản phẩm dùng chung một bộ custom field. Filter, search và breadcrumb đọc từ metafield có definition, không đọc tag hay handle. Code tùy biến cũ không bê sang: tính năng nào cần giữ thì làm lại một lần, dạng section/block có setting.

## 1. Mục tiêu

| # | Mục tiêu | Đo bằng |
|---|---|---|
| G1 | Một bộ field cho mọi sản phẩm, team tự quản lý trong Admin | 0 logic đọc tag; 100% field logic có definition và validation |
| G2 | Filter và search giống nhau ở mọi trang collection và trang search | 1 component filter dùng chung; 0 handle viết cứng trong theme |
| G3 | Breadcrumb cấu hình được trong Admin | breadcrumb SP tối đa 2 cấp collection, lấy từ `custom.breadcrumb_parent` và `custom.breadcrumb_child` |
| G4 | Biến thể thống nhất | 2435/2435 variant theo chuẩn option (xem [02-data-model.md](02-data-model.md) §5) |
| G5 | SP anh em (kit 1/2/3/4 người, màu, pack) gom bằng Shopify Combined Listings | 0 metafield/metaobject "choose button" tự chế |
| G6 | Ít template, dễ bảo trì | 6 product template (đang dùng 29), 4 collection template (đang có 48 template gốc + 22 bản ghi đè `ca`) |
| G7 | Nhanh hơn, ít lỗi | Theme Check 0 error; Lighthouse mobile ≥ 70 trên PDP/PLP (ngưỡng tạm, xem [05](05-theme-architecture.md) §8) |

## 2. Ngoài phạm vi

- **Thiết kế giao diện.** Design sẽ cập nhật sau. Tài liệu này chỉ định cấu trúc, dữ liệu và hành vi.
- **Đổi nền tảng hoặc headless.** Vẫn là theme Liquid Online Store 2.0.
- **Viết lại nội dung SP.** Chỉ chuyển dữ liệu sang field mới. Việc sửa lỗi nội dung có danh sách riêng: Google Sheet "Danh sách lỗi sản phẩm".
- **Thay app.** Chỉ đề xuất ([07](07-apps-and-integrations.md)). Quyết định thuộc về chủ store.
- **Blog, trang landing mùa vụ** (Black Friday, Christmas, Halloween…). Dựng lại bằng section chung khi cần, không làm template riêng.

## 3. Nguyên tắc

1. **Dữ liệu trước, giao diện sau.** Section chỉ hiển thị dữ liệu, không suy luận từ tên, mô tả hay tag.
2. **Không logic trong tag.** Tag chỉ dùng cho search và marketing.
3. **Một nguồn cho mỗi thông tin.** Mỗi khái niệm (số người, dòng kit, collection chính…) chỉ có đúng một field.
4. **Chuẩn Shopify trước, custom sau.** Ưu tiên: Category (Standard Product Taxonomy), category metafield `shopify.*`, Combined Listings, Search & Discovery, Markets. Chỉ tạo `custom.*` cho thông tin riêng của 72hrs.
5. **Theme gốc giữ nguyên tối đa.** Thêm section/snippet mới với tiền tố `x-`, không sửa file gốc của Expanse. Nhờ vậy nâng cấp version theme dễ hơn (xem [05](05-theme-architecture.md) §2).
6. **Cấu hình nằm trong theme editor hoặc metafield**, không nằm trong code. Không còn `if collection.handle == '…'`.
7. **Không xoá dữ liệu cũ trước khi theme mới chạy ổn** ([08](08-migration-plan.md)).
8. **Mọi thứ ghi lên store đều qua script có bản xem trước (dry-run) và log.**

## 4. Giữ / làm lại / bỏ so với theme cũ

Chi tiết từng file nằm ở [05-theme-architecture.md](05-theme-architecture.md) §6.

| Nhóm | Giữ / làm lại | Bỏ |
|---|---|---|
| Nền theme | Expanse sạch (bản mới nhất, xem câu hỏi Q1 trong [README](README.md)) | Bản Expanse 4.0.1 đã sửa trực tiếp |
| PDP | 1 section `main-product` của Expanse + block mới: bảng giá sỉ, nhãn tồn kho/lead time, key features, specs, what's included, FAQ, downloads, request pricing | 9 section `main-*-product` và các snippet `product-*-template` gần như copy nhau |
| SP anh em | Combined Listings | `custom.choose_button`, `multiple_choice_button`, `deluxe_multi_choices`, `multiple_size`, `peers.*`, `kits.list`, section `product-kit-family-picker` |
| Collection | 1 section collection + filter dùng chung, banner/collection con lấy từ metafield | 48 template collection + 22 bản ghi đè `ca`; chuỗi ~71 handle "hub" chép ở 4 file; `collection-grid-filters.liquid`; filter mylar bằng JS với map 19 SP viết cứng |
| Breadcrumb | snippet mới đọc metafield | bảng map tag `bc-*`, section `custom_breadcrumb` |
| Landing / mùa vụ | dựng bằng section chung (rich text, image-text, collection grid, FAQ) | `black-friday-2026`, `christmas-*`, `halloween-bundle`, `earthquake-landing`, `medivex-bzk-landing`… dạng section riêng |
| App | app block / app embed chính thức | script nhúng tay trùng với app embed (xem [07](07-apps-and-integrations.md)) |

## 5. Giả định

| # | Giả định | Nguồn | Nếu sai thì |
|---|---|---|---|
| A1 | Store dùng Shopify Plus | Câu trả lời trên thẻ quyết định ngày 2026-12-11 ("Combined Listings") | Thay Combined Listings bằng metaobject `product_group` ([02](02-data-model.md) §6) |
| A2 | Theme mới vẫn là Expanse của Archetype | yêu cầu "cùng theme đang sử dụng" | — |
| A3 | Thị trường: Canada (chính) và Mỹ | template `.context.ca`, tag `available-in-us`, các SP UNLISTED "valid in US" | Bỏ phần Markets ở [06](06-features-spec.md) |
| A4 | Ngôn ngữ storefront: tiếng Anh, có tiếng Pháp | Theme có 7 file locale storefront, nhưng chỉ thấy EN và FR được dùng. App embed GTranslate đang bật. | Bỏ locale FR và app dịch |
