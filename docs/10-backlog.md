# 10 — Backlog

**Kết luận:** 9 epic, làm theo thứ tự. Dữ liệu (E1–E3) chạy song song với dựng theme (E4–E7), vì theme mới đọc field mới còn theme cũ vẫn đọc field cũ. Cỡ việc: S ≤ 1 ngày, M 2–4 ngày, L 1–2 tuần (ước lượng thô cho 1 dev, chưa tính thời gian chờ quyết định).

Mã câu hỏi (Q…) xem [README](README.md) §4.

## E0 — Chuẩn bị

| ID | Việc | Cỡ | Phụ thuộc |
|---|---|---|---|
| E0.1 | Trả lời Q1–Q5 (version Expanse, Plus, US store/market, cơ chế giá sỉ, app subscription) | — | chủ store |
| E0.2 | Thêm Expanse mới nhất vào store, pull về `theme/`, commit mốc vanilla | S | Q1 |
| E0.3 | Repo: `.github/workflows` (Theme Check), `.theme-check.yml`, `theme/CUSTOMIZATIONS.md`, `UPSTREAM.md` | S | E0.2 |
| E0.4 | Đo Lighthouse theme cũ (home, 1 PLP, 1 PDP) làm mốc | S | — |
| E0.5 | Tạo theme `new-staging`, nối GitHub integration với `main` | S | E0.2 |

## E1 — Definitions (dữ liệu, thêm mới)

| ID | Việc | Cỡ | Phụ thuộc |
|---|---|---|---|
| E1.1 | `scripts/defs/create_definitions.py` đọc `docs/config/metafield-definitions.json`, có dry-run | M | — |
| E1.2 | Bật category metafield chuẩn cần cho filter | S | — |
| E1.3 | Chạy E1.1 trên store (M1) | S | E1.1 |

## E2 — Chuyển dữ liệu

| ID | Việc | Cỡ | Phụ thuộc |
|---|---|---|---|
| E2.1 | `copy_fields.py`: key cũ → mới (M2) | M | E1.3 |
| E2.2 | `tags_to_fields.py` (M3) | M | E1.3 |
| E2.3 | Team chọn cặp `breadcrumb_parent` / `breadcrumb_child` cho 309 SP active và duyệt 30 SP găng tay (`docs/breadcrumb-pairs.csv`), rồi `set_breadcrumb.py` (M4) | M (team) + S | E1.3 |
| E2.4 | Team duyệt `collections-plan.csv` (183 dòng "category?", 36 collection rỗng), rồi `collections.py` (M5) | M (team) + S | E1.3 |
| E2.5 | `classify.py` đề xuất Category + product type + field filter, team duyệt, `apply_classification.py` (M6) | L | E1.3, Q12 |
| E2.6 | Team chọn base color cho 12 tên màu marketing (Q13) | S (team) | — |

## E3 — Variant và Combined Listings

| ID | Việc | Cỡ | Phụ thuộc |
|---|---|---|---|
| E3.1 | `options.py` theo `option-value-mapping.csv`, thử trên 10 SP bản sao | M | E2.5, Q4, Q5 |
| E3.2 | Chạy trên SP thật (M7) | S | E3.1 |
| E3.3 | Kiểm chứng Combined Listings (V1–V3 trong [02](02-data-model.md) §6.3) trên 1 nhóm kit | S | A1 |
| E3.4 | Xác định trục cho 36 nhóm "CẦN XÁC ĐỊNH" trong `product-families.csv`, quyết định gộp mylar (Q6) | M (team) | — |
| E3.5 | Dựng 94 combined listing (M8) | M | E3.3, E3.4 |

## E4 — Nền theme

| ID | Việc | Cỡ | Phụ thuộc |
|---|---|---|---|
| E4.1 | `x-base.css`, locale `x.*`, cấu trúc block (theme blocks hay `case`, tuỳ bản Expanse) | S | E0.2 |
| E4.2 | Header/footer group, menu chính, mega menu bằng setting | M | E4.1 |
| E4.3 | `x-product-card` (badge, giá sỉ "From", lead time, rating, swatch combined listing) | M | E4.1 |
| E4.4 | `x-breadcrumbs` + JSON-LD | S | E4.1 |
| E4.5 | `x-json-ld` (Product/Offer/Okendo rating, Organization, WebSite, FAQPage) | M | E4.1 |

## E5 — PDP

| ID | Việc | Cỡ | Phụ thuộc |
|---|---|---|---|
| E5.1 | Block: `x-short-feature`, `x-key-features`, `x-promo-text`, `x-trust-icons`, `x-badges` | M | E4.1 |
| E5.2 | `x-lead-time` + line property "Ships in" | M | E4.1, Q10 |
| E5.3 | `x-bulk-pricing` + `x-unit-price` (đồng bộ số lượng, giá theo variant) | L | E4.1, Q4 |
| E5.4 | `x-request-pricing` block + `x-request-pricing-form` | M | E4.1 |
| E5.5 | `x-product-details` (tabs: overview, features, included, specs, FAQ, downloads, reviews) | L | E4.1 |
| E5.6 | `x-media-blocks`, `x-video`, `x-kit-compare` | M | E4.1 |
| E5.7 | `x-complementary` (FBT, add-on Berkey) | M | E4.3 |
| E5.8 | Combined listing trong variant picker | M | E3.3 |
| E5.9 | 7 template product + gắn app block (Okendo, subscription) | M | E5.1–E5.8, Q5 |

## E6 — Collection, search, cart

| ID | Việc | Cỡ | Phụ thuộc |
|---|---|---|---|
| E6.1 | `x-facets` (filter + sort AJAX, URL, không JS vẫn chạy, drawer mobile) | L | E4.3 |
| E6.2 | `main-collection` + `x-collection-hero` + `x-subcollections` + `x-collection-faq` | M | E6.1 |
| E6.3 | 4 template collection | S | E6.2 |
| E6.4 | Predictive search (fields, collection/page) + trang search dùng `x-facets` | M | E6.1 |
| E6.5 | Cấu hình Search & Discovery: 20 filter, synonym, boost (M9) | S | E2.5, E3.2 |
| E6.6 | Cart drawer: free shipping theo market, lead time, upsell complementary | M | E4.3 |

## E7 — Trang nội dung

| ID | Việc | Cỡ | Phụ thuộc |
|---|---|---|---|
| E7.1 | Rà 31 template page: giữ / gộp vào `page`, `page.landing`, `page.contact` / bỏ | S | — |
| E7.2 | Section nội dung còn thiếu so với Expanse (comparison table, icon-text…) | M | E4.1 |
| E7.3 | Dựng lại landing đang chạy (emergency kit, rewards, request pricing, about) bằng section chung | M | E7.2 |

## E8 — Tích hợp

| ID | Việc | Cỡ | Phụ thuộc |
|---|---|---|---|
| E8.1 | App embed: Okendo, Klaviyo, Inbox, GTranslate (nếu giữ), subscription | S | Q5, Q8 |
| E8.2 | Customer Events: GA4, Meta, Triple Whale, LinkedIn, Bing, Clarity, ClickCease | M | Q11 |
| E8.3 | Markets / hreflang / gợi ý store US | S | Q3 |

## E9 — QA và ra mắt

| ID | Việc | Cỡ | Phụ thuộc |
|---|---|---|---|
| E9.1 | `scripts/audit/run.py` (field bắt buộc, option, tag logic) | M | E2 |
| E9.2 | QA theo [08](08-migration-plan.md) §5 | L | E5, E6, E7, E8 |
| E9.3 | CSV redirect (M11) | S | E3.5 |
| E9.4 | Publish (M12) + theo dõi (M13) | S | E9.2, E9.3 |
| E9.5 | Dọn dữ liệu cũ (M14), có export CSV trước | M | E9.4 + 2–4 tuần |

## Đường găng

E0.1 (Q4, Q5) → E3.1 → E3.2 → E6.5 → E9.2 → E9.4.

Q4 (cơ chế áp giá sỉ) và Q5 (app subscription) chặn cả phần option lẫn PDP. Cần trả lời sớm nhất.
