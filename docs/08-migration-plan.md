# 08 — Kế hoạch chuyển đổi

**Kết luận:** Chuyển theo 4 giai đoạn:
1. **Thêm**: tạo definition mới, chưa xoá gì.
2. **Chép**: script chép dữ liệu cũ sang field mới, có dry-run và CSV trước/sau.
3. **Cắt chuyển**: publish theme mới.
4. **Dọn**: xoá tag logic, metafield cũ và template thừa, 2–4 tuần sau khi theme mới chạy ổn.

Theme cũ vẫn đọc dữ liệu cũ nên vẫn chạy bình thường trong suốt giai đoạn 1–3. Rollback = publish lại theme cũ.

## 1. Thứ tự

| # | Bước | Ghi lên store | Phụ thuộc | Rollback |
|---|---|---|---|---|
| M1 | Tạo metafield definitions + metaobject definitions từ `docs/config/metafield-definitions.json` | thêm definition | — | xoá definition mới (chưa có dữ liệu) |
| M2 | Chép nội dung: `my_fields.*`, `Product.*`, `product.*`… → `custom.*` (bảng "Thay cho" ở [02](02-data-model.md) §3). Field cũ giữ nguyên. | ghi field mới | M1 | xoá giá trị field mới |
| M3 | Tag logic → metafield: `bc-*` → `custom.breadcrumb_parent` + `custom.breadcrumb_child`; `bulk_qty_hide` → `custom.hide_bulk_qty`; `Ships in …`, `Best_Seller`, `_label_*` → `custom.product_tags`; `available-in-us` → `custom.available_in_us`; `hideproduct`, `gift_products_hide`, `Approved_by*`, `blemishedberkey`, `adisc*`. Tag giữ nguyên. | ghi field mới | M1 | như M2 |
| M4 | Điền `custom.breadcrumb_parent` và `custom.breadcrumb_child` theo `docs/breadcrumb-pairs.csv`. Trước đó team chọn cho 309 SP active "CẦN CHỌN" và duyệt 30 SP "DUYỆT" (găng tay). | ghi | M1 + team duyệt | như M2 |
| M5 | Điền `custom.parent_collection`, `collection_type`, `filter_group` theo `docs/collections-plan.csv` (team duyệt 183 dòng "category?") | ghi | M1 | như M2 |
| M6 | Gán Category + Product type chuẩn + metafield filter (people_capacity, supply_days, kit_line…). Script đề xuất từ title/mô tả, team duyệt trong Sheet. Làm SP active trước. | ghi | M1 | lưu giá trị cũ trong CSV để ghi lại |
| M7 | Chuẩn hoá option theo `docs/option-value-mapping.csv`. **Thử trên bản sao SP trước** (§3). | ghi variant | M6, Q4 đã trả lời | CSV option cũ để ghi lại; không đổi variant ID nếu chỉ đổi tên |
| M8 | Dựng Combined Listings cho 94 nhóm (`docs/product-families.csv`), bắt đầu từ 8 nhóm kit theo số người | tạo SP cha | M7, A1 | xoá SP cha (SP con không đổi) |
| M9 | Search & Discovery: thêm filter mới song song filter cũ ([04](04-filter-and-search.md)) | cấu hình app | M6 | gỡ filter mới |
| M10 | Theme mới hoàn thiện trên `new-staging`, QA §5 | không | M2–M9 | — |
| M11 | Redirect: import CSV redirect (handle đổi, SP gộp, collection xoá) | thêm redirect | M10 | xoá redirect |
| M12 | **Publish theme mới** (giờ thấp điểm) | publish | M10, M11 | publish lại theme cũ |
| M13 | Theo dõi 2–4 tuần: lỗi JS, 404, conversion, filter | — | M12 | — |
| M14 | Dọn: gỡ filter cũ, xoá tag logic, xoá metafield cũ (danh sách ở `audit/architecture.md` §1), xoá 47 menu thừa, 36 collection rỗng, template không dùng | **xoá** | M13 + chủ store duyệt | không rollback được: **export CSV toàn bộ trước khi xoá** |

## 2. Script cần viết (`scripts/`)

Script nào cũng có `--dry-run` (mặc định), ghi CSV trước/sau và log ID đã ghi. Script nào cũng chạy lại được nhiều lần mà kết quả không đổi (idempotent).

| Script | Việc | Đầu vào | API |
|---|---|---|---|
| `defs/create_definitions.py` | M1 | `docs/config/metafield-definitions.json` | `metafieldDefinitionCreate`, `metaobjectDefinitionCreate`, `standardMetafieldDefinitionEnable` |
| `migrate/copy_fields.py` | M2 | bảng map key cũ → mới (sinh từ `audit/defs_spec.py` cột replaces + `audit/architecture.md`) | `productUpdate` / `metafieldsSet` (25 field mỗi call) |
| `migrate/tags_to_fields.py` | M3 | quy tắc ở M3 | `metafieldsSet` |
| `migrate/set_breadcrumb.py` | M4 | `docs/breadcrumb-pairs.csv` đã duyệt | `metafieldsSet` |
| `migrate/collections.py` | M5 | `collections-plan.csv` đã duyệt | `metafieldsSet` |
| `migrate/classify.py` | M6: đề xuất (không ghi) | products.csv | — |
| `migrate/apply_classification.py` | M6: ghi | CSV đã duyệt | `productUpdate` (category, productType), `metafieldsSet` |
| `migrate/options.py` | M7 | `option-value-mapping.csv` | `productOptionUpdate`, `productVariantsBulkUpdate` |
| `migrate/redirects.py` | M11: sinh CSV redirect | diff handle | import CSV trong Admin |
| `audit/run.py` | QA lặp lại, dựa trên `audit/review_rules.py` + bảng field bắt buộc ở [02](02-data-model.md) §4 | crawl mới | read-only |

Bulk: với hơn 1000 SP, ưu tiên `bulkOperationRunMutation` (JSONL) thay vì gọi lần lượt từng SP.

## 3. Thử trên bản sao (bắt buộc với M7, M8)

1. Duplicate 10 SP đại diện: 1 kit có option, 1 SP Berkey, 1 SP gloves nhiều size, 1 SP có subscription, 1 SP có giá sỉ, 1 SP Pack/Case, 1 SP 1 variant có option thừa, 1 SP thuộc nhóm kit 1/2/3/4 người.
2. Để bản sao ở trạng thái draft, không đưa lên kênh bán.
3. Chạy script trên bản sao rồi kiểm tra:
   - Giỏ hàng, giá sỉ, subscription, review hiển thị đúng.
   - Feed Google/Meta không lỗi.
   - Báo cáo tồn kho không đổi.
4. Ổn thì chạy trên SP thật. Xoá bản sao (team duyệt danh sách trước khi xoá).

## 4. Rủi ro

| Rủi ro | Giảm thiểu |
|---|---|
| Đổi option làm mất liên kết với subscription / giá sỉ / feed | Chỉ đổi tên option và tên giá trị, giữ variant ID. Thử trên bản sao. Q4, Q5 phải trả lời trước M7. |
| Gộp SP mylar làm mất review, mất SEO | Q6. Nếu gộp: chuyển review (Okendo có công cụ), redirect 301. |
| Combined Listings không hợp với app nào đó | V3 ở [02](02-data-model.md) §6.3. Thử 1 nhóm trước. |
| Theme editor và code ghi đè nhau | Quy trình pull JSON ở [09](09-dev-workflow.md) §4 |
| Xoá dữ liệu cũ quá sớm | M14 chỉ làm sau M13 và có export CSV |

## 5. QA trước khi publish

| Nhóm | Kiểm tra |
|---|---|
| Dữ liệu | `scripts/audit/run.py`: 0 SP active thiếu field bắt buộc; 0 option ngoài chuẩn; 0 giá trị option chứa `$`; 0 tag logic được theme đọc |
| PDP | Mỗi template (6) thử 2 SP: giá, variant, combined listing, giá sỉ, subscription, review, breadcrumb, JSON-LD hợp lệ (Rich Results Test) |
| PLP | 8 collection cấp 1 + 5 cấp 2: filter đúng nhóm, đếm số lượng đúng, sort, phân trang, URL filter chia sẻ được |
| Search | Predictive search và trang search: SP, collection, page; filter giống PLP |
| Cart | Thêm/sửa/xoá, ghi chú, free shipping bar, checkout chạy (thanh toán thật bằng đơn test, rồi huỷ) |
| Markets | CA và US: giá, tiền tệ, SP `available_in_us` |
| SEO | Canonical, meta, sitemap, robots, redirect: 200 URL nhiều traffic nhất (lấy từ Analytics) không 404 |
| Tracking | Customer Events bắn đúng: page_viewed, product_viewed, product_added_to_cart, checkout_started |
| Hiệu năng | Lighthouse mobile đạt ngưỡng ([05](05-theme-architecture.md) §8) |
| A11y | Điều hướng bằng bàn phím, contrast, alt ảnh |

## 6. Ngày publish

- [ ] Export CSV toàn bộ SP, collection, redirect, metafield trước khi publish
- [ ] Đã duplicate theme live để lưu (rollback)
- [ ] Đã import redirect
- [ ] Đã tắt filter cũ trên Search & Discovery nếu theme mới không dùng tới (hoặc để song song)
- [ ] Publish, xoá cache CDN (tự động), thử 20 URL chính
- [ ] Theo dõi đơn hàng và lỗi JS 24 giờ đầu
- [ ] Rollback nếu conversion giảm mạnh hoặc lỗi checkout: publish lại theme cũ (dữ liệu cũ vẫn còn)
