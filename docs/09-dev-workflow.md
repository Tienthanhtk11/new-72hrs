# 09 — Quy trình phát triển

**Kết luận:**
- Một repo git chứa theme mới ở thư mục `theme/`, theme cũ để tham chiếu ở `old-code/` (chỉ đọc), script migrate ở `scripts/`, tài liệu ở `docs/`.
- Theme phát triển bằng Shopify CLI trên theme nháp (unpublished).
- Theme Check và Lighthouse chạy trong CI ở mỗi PR.
- Nhánh `main` nối với theme staging qua GitHub integration của Shopify.
- Không ai sửa code trực tiếp trên theme live.

## 1. Cấu trúc repo

```
new-72hours-ca/
├── old-code/          # theme live Expanse 4.0.1 (đã có, chỉ đọc)
├── theme/             # theme mới: Expanse sạch + code x-*
├── scripts/           # script migrate dữ liệu (Admin GraphQL), có dry-run
│   ├── defs/          # tạo metafield/metaobject definitions từ docs/config/metafield-definitions.json
│   ├── migrate/       # chuyển key cũ → mới, tag → metafield, option
│   └── audit/         # chạy lại kiểm tra (dựa trên audit/*.py)
├── audit/             # dữ liệu crawl + script audit hiện có
├── docs/              # bộ tài liệu này
└── .github/workflows/ # CI
```

Trạng thái hiện tại (2026-12-11): repo đã có `old-code/`, `audit/`, `docs/`. Chưa có `theme/`, `scripts/`, CI.

## 2. Môi trường và theme

| Theme trên store | Vai trò | Nguồn code |
|---|---|---|
| Live (Expanse 4.0.1 hiện tại) | Đang bán | Không đụng tới. Cần đổi gì gấp thì sửa trong Admin và ghi lại. |
| `new-staging` (unpublished) | Bản tích hợp, team và chủ store xem trước | Nhánh `main`, đồng bộ qua GitHub integration |
| `dev-<tên>` (unpublished, mỗi dev 1 theme) | Phát triển | `shopify theme dev` |

Store dev: nếu có store Plus sandbox thì chạy migrate dữ liệu thử ở đó trước. Nếu không có, chạy trên **bản sao SP** ở store thật ([08](08-migration-plan.md)).

## 3. Lấy Expanse sạch

1. Admin → Online Store → Themes → Theme library → thêm Expanse **bản mới nhất** từ Theme Store. Store đã mua Expanse thì không tốn thêm phí (cần xác nhận license, Q1).
2. Kéo về repo:
   ```bash
   shopify theme pull --store 72hours.myshopify.com --theme <ID theme Expanse mới> --path theme
   ```
3. Commit nguyên trạng làm mốc: `chore(theme): Expanse <version> vanilla`. Mọi thay đổi sau đó là diff trên mốc này, nhờ vậy nâng cấp version sau dễ hơn.

## 4. Lệnh hằng ngày

```bash
shopify theme dev --store 72hours.myshopify.com --path theme
```
```bash
shopify theme check --path theme
```
```bash
shopify theme push --store 72hours.myshopify.com --path theme --unpublished --theme dev-<tên>
```
```bash
shopify theme pull --store 72hours.myshopify.com --path theme --theme new-staging --only templates/*.json --only config/settings_data.json
```

Lệnh cuối dùng để lấy về những thay đổi chủ store làm trong theme editor (template JSON, settings) trước khi merge, tránh ghi đè lên nhau.

## 5. Nhánh và PR

| Quy tắc | Chi tiết |
|---|---|
| Nhánh | `main` (staging) · `feat/<epic>-<mô tả>` · `fix/<mô tả>` · `data/<mô tả>` cho script migrate |
| Commit | Conventional Commits: `feat(pdp): bulk pricing block` |
| PR | 1 PR = 1 việc trong backlog ([10](10-backlog.md)). Có ảnh chụp trước/sau với thay đổi giao diện. |
| Merge | Squash. CI phải xanh. |
| Theme editor | Template JSON và `settings_data.json` coi như dữ liệu: pull về trước khi sửa code liên quan. |

Checklist PR:
- [ ] `shopify theme check` không có error mới
- [ ] Không có handle, ID, tag viết cứng (grep `handle ==`, `tags contains`, `gid://`)
- [ ] Field metafield dùng đúng tên trong [02](02-data-model.md) / `metafield-definitions.json`
- [ ] Section mới có `presets`, có setting tiếng Anh, có `@app` block nếu cần
- [ ] Text hiển thị qua `locales/en.default.json`, không viết cứng
- [ ] Ảnh dùng `image_url` + `image_tag` có width/height, có `loading="lazy"` trừ ảnh LCP
- [ ] JS không phụ thuộc jQuery
- [ ] Đã thử trên mobile và với bàn phím (a11y cơ bản)

## 6. CI (GitHub Actions)

| Job | Công cụ | Chặn merge khi |
|---|---|---|
| Theme Check | `shopify theme check --path theme --fail-level error` | có error |
| Lighthouse | Shopify Lighthouse CI action trên theme dev tạm (cần app token có quyền theme) | điểm mobile dưới ngưỡng ở [05](05-theme-architecture.md) §8 trên home, 1 PLP, 1 PDP |
| Lint dữ liệu | `python scripts/audit/check_defs.py` (so `metafield-definitions.json` với code: mọi `metafields.custom.*` trong theme phải có trong file) | có field lạ |

Secret cần tạo trong GitHub: token Theme Access hoặc app token chỉ có quyền `write_themes`. Script migrate dùng token khác, chỉ chạy trên máy dev, không đưa vào CI.

## 7. Quy ước code

Chi tiết ở [05](05-theme-architecture.md) §2 và §7. Tóm tắt:
- File mới có tiền tố `x-` (`sections/x-bulk-pricing.liquid`). Không sửa file gốc Expanse nếu chưa thật cần. Sửa thì ghi lại ở `theme/CUSTOMIZATIONS.md`.
- Mọi thay đổi trên file gốc phải có comment `{%- comment -%} 72h: lý do {%- endcomment -%}`.
- JS dạng web component (`customElements.define('x-…')`), không có bundler nếu chưa cần.
