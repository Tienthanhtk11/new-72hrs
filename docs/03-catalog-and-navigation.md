# 03 — Danh mục, menu, breadcrumb, URL

**Kết luận:**
- Cây danh mục giữ theo menu `new-menu`: 7 nhóm cấp 1 và Sale.
- Menu chỉ để hiển thị, logic không đọc menu. `custom.parent_collection` của collection chỉ dùng cho breadcrumb của trang collection.
- Breadcrumb SP **tối đa 2 cấp collection**: `Home / Cấp 1 / Cấp 2 / Tên SP`. Chọn trực tiếp trên SP bằng `custom.breadcrumb_parent` và `custom.breadcrumb_child`. Không chọn cấp 2 thì hiện `Home / Cấp 1 / Tên SP` (chốt 2026-12-16).
- Collection loại `category` dùng điều kiện smart theo Category/metafield, không theo tag.
- Giữ nguyên handle collection và product hiện có. Handle nào đổi thì phải có redirect 301.

File đi kèm:
- [`collections-plan.csv`](collections-plan.csv): 396 collection, mỗi dòng có loại, cha và filter group đề xuất. Sinh bằng `audit/collections_plan.py`.
- [`breadcrumb-pairs.csv`](breadcrumb-pairs.csv): cặp cha/con đề xuất cho 1840 SP. Sinh bằng `audit/breadcrumb_pairs.py` từ `audit/breadcrumb-proposal.csv`.

## 1. Hiện trạng

| Mục | Số liệu |
|---|---|
| Collection | 396. Trong đó 249 sắp xếp thủ công (MANUAL), 233 dùng template mặc định. Theme có 72 file template collection: 48 template gốc, 22 bản ghi đè cho market `ca`, 2 view ajax. |
| Menu | 50 menu. Header đang dùng `new-menu-gloves`. Breadcrumb và collection con lại đọc cứng `main-menu` (`snippets/breadcrumbs.liquid:60`, `snippets/subcollections.liquid:10`). Code còn tra menu theo tên ('Sale', 'Outdoor', 'First Aid Supplies'…). `new-menu` có 8 mục cấp 1 (3 cấp), `all-collections` có 191 mục. |
| Breadcrumb | Trang SP: tag `bc-*` theo bảng map 11 cặp viết cứng (`breadcrumbs.liquid:252`), nếu không có thì collection trong URL, rồi tới collection **cuối cùng** của SP. Trang collection: đoán cha từ `main-menu`. Có thêm section `custom_breadcrumb` (gõ tay, chữ "Rewards program" viết cứng). |
| Collection cha | Chỉ 1 collection có metafield `Navigation.parent`. "Hub" (trang có thẻ danh mục con) được nhận diện bằng chuỗi if/elsif khoảng 71 handle, chép ở 4 file và đã lệch nhau. |

Phân loại tự động ([`collections-plan.csv`](collections-plan.csv), cột `collection_type`):

| Loại đề xuất | Số collection | Ghi chú |
|---|---|---|
| category (nằm trong `new-menu`) | 129 | Được làm breadcrumb và có filter group |
| category? (ngoài menu, có SP) | 183 | **Cần người duyệt**: gắn vào cây, đổi thành promotion, hoặc xoá |
| promotion (sale, mùa vụ, theo tên) | 34 | Không làm breadcrumb |
| brand | 11 | Hub thương hiệu |
| feed (klaviyo, google…) | 3 | Ẩn khỏi sitemap/search |
| 0 SP | 36 | Đề xuất xoá sau khi kiểm tra không có link trỏ tới |

## 2. Cây danh mục đích

| Cấp 1 (handle) | `filter_group` | Cấp 2 (handle, số SP lúc crawl) |
|---|---|---|
| Emergency Kits & Supplies (`emergency-kits-supplies`) | kits | Emergency Kits (`survival-kits`, 84) · Emergency Supplies (`emergency-supplies`, 69) · Automobile Emergency Kit (`car-emergency-kit`, 32) · Shelter Supplies (`shelter-supplies`, 19) |
| Food & Water (`food`) | food_water | Food (`food`, 86) · Water (`water`, 19) · Brand (`by-brand`, 166) |
| First Aid (`first-aid`) | first_aid | First Aid Kits (`first-aid-kits`, 217) · Provincial First Aid Kits (`provincial-first-aid-kits`, 0) · CSA First Aid Kits (`csa-first-aid-kit`, 48) · First Aid Supplies (`first-aid-supplies`, 231) · First Aid Equipment (`first-aid-equipment`, 20) |
| PPE (`ppe`) | ppe | Gloves · Surgical Mask · N95 Mask · Gas Mask · Face Mask · Face Shield · Disinfectant · Hand Sanitizer · Eye Care · Thermometer · Oximeter (11 collection) |
| Packaging (`packaging-1`, 0 SP) | packaging | Mylar Foil Bags and O2 Absorbers (`mylar-bag-pouches`, 42) · Food Grade Bucket (`food-grade-bucket`, 18) · Gamma Seal Lids / Ready Seal Lids (`gamma-seal-lids`, 34) |
| Safety (`safety-1`, 5 SP) | supplies | Pepper Spray · Safety and Security Gear · Ear Plugs |
| Outdoor (`camping`) | outdoor | Camping · Hiking & Trekking · Bird Feed · Fertilizer |
| Sale (`sale`) | none | All Sales · Open Box and Slightly Defective |

Vấn đề cần chủ store chọn (Q7 trong [README](README.md)):
- `food` vừa là cấp 1 vừa là cấp 2. `camping` cũng vậy.
- `packaging-1` có 0 SP, `provincial-first-aid-kits` có 0 SP: cần smart rule để gom SP từ collection con, hoặc chỉ làm trang hub.
- "Brand" (`by-brand`) đang nằm dưới Food & Water nhưng có cả hãng ngoài ngành food. Đề xuất đưa lên menu riêng hoặc footer.
- Bird Feed, Fertilizer ở Outdoor: giữ hay ngừng bán?

## 3. Menu

| Menu | Dùng ở | Nguồn |
|---|---|---|
| Menu chính (chọn trong setting của section header: hiện là `new-menu-gloves`, đề xuất đổi sang bản sạch dựng từ `new-menu`) | Header desktop + mobile, mega menu | Admin → Navigation |
| `footer` | Footer | Admin |
| `customer-service` | Footer / trang help | Admin |

Quy tắc:
- Menu chỉ để hiển thị. Theme không suy ra breadcrumb từ menu.
- Mega menu: hình và SP nổi bật lấy từ setting của block trong section header, không viết cứng handle. Code cũ có `disable_first_aid_featured_link` truyền cứng (`sections/header.liquid:171`), badge "BEST PRICE" theo tên link `buy-in-bulk`, cột riêng cho `nitrile-gloves`/`vinyl-gloves`. Ảnh tile được tìm bằng cách lặp qua toàn bộ `collections`, rất chậm.
- Thẻ/pill danh mục con trên trang collection: đọc `custom.subcollections` (list collection) của collection, không đọc menu theo tên, không viết cứng handle.
- 47 menu còn lại: rà xem cái nào còn được section nào dùng. Menu không ai dùng thì xoá sau khi theme mới lên.

## 4. Collection

### 4.1 Template

| Template | Dùng cho | Khác biệt |
|---|---|---|
| `collection` | mọi collection `category` | Header (banner, intro từ metafield), collection con (nếu `custom.show_subcollections`), lưới SP + filter dùng chung, FAQ từ `custom.faq` |
| `collection.landing` | trang hub cấp 1 (Emergency Kits, First Aid…) | Thêm section nội dung tự do (lợi ích, so sánh kit, testimonials), lưới SP có thể tắt |
| `collection.promotion` | sale, mùa vụ | Banner khuyến mãi, đếm ngược (tuỳ chọn) |
| `collection.brand` | hub thương hiệu | Logo hãng, mô tả |

Thay cho 48 template gốc và 22 bản ghi đè `ca` (bảng gộp ở [05](05-theme-architecture.md) §4).

### 4.2 Điều kiện smart collection

Collection loại `category` dùng điều kiện theo dữ liệu, không theo tag:
- `Product category is …` (Shopify taxonomy) cho nhóm lớn.
- `Metafield custom.kit_line = Deluxe`, `custom.csa_type = Type 2 Basic`, `custom.province contains BC`… cho nhóm con.
- Không dùng `Tag equals …` và `Product type equals …`.

Collection `promotion` (sale, black-friday…) và `feed` (klaviyo, google…) có thể là manual. Hai loại này không được chọn làm breadcrumb cha hoặc con.

---

Collection loại `category` hiện chủ yếu là thủ công (249/396 MANUAL). Chuyển sang smart chỉ làm sau khi Category và metafield đã được điền ([08](08-migration-plan.md) bước 3). Trước đó giữ collection thủ công.

---

## 5. Breadcrumb

### 5.1 Quy tắc

**Trang sản phẩm: tối đa 2 cấp collection** (chốt 2026-12-16). Không chọn cấp 2 thì từ cấp 1 tới thẳng SP.

`Home / breadcrumb_parent / breadcrumb_child / Tên SP`

Ví dụ: Home / Nitrile Gloves / Black Nitrile Gloves / Industrial Grade Nitrile Gloves…

| Mục | Quy tắc |
|---|---|
| Nguồn | 2 product metafield `collection_reference`: `custom.breadcrumb_parent`, `custom.breadcrumb_child` |
| Bắt buộc | Chỉ cấp 1 (`breadcrumb_parent`), với mọi SP active (trừ dòng `service`). Cấp 2 không bắt buộc. |
| Kiểm tra | Cha khác con. Cả hai là collection đang publish, không phải loại `promotion` hay `feed`. Shopify không tự kiểm được, script audit báo lỗi. |
| Nhãn | `custom.breadcrumb_label` của collection, trống thì dùng `title`. Ví dụ `nitrile-gloves` đang có title "Nitrile Gloves Canada", cần đặt nhãn "Nitrile Gloves". |
| Thiếu dữ liệu | Bỏ qua cấp bị thiếu, không đoán từ URL hay từ danh sách collection. Script audit chỉ báo SP thiếu cấp 1. |

SP không cần nằm trong collection cha/con thì breadcrumb mới hiện. Nhưng nên thêm SP vào collection con, để khách bấm vào thì thấy SP đó.

**Trang collection** (đề xuất, chưa chốt): `Home / custom.parent_collection / Tên collection`, 1 cấp cha. Collection không có cha thì chỉ `Home / Tên collection`.

**Không bao giờ dùng tag.** Không còn bảng map `bc-*` (11 cặp) và vòng lặp "collection cuối cùng của SP" trong `snippets/breadcrumbs.liquid`.

### 5.2 Liquid (bản phác)

```liquid
{%- liquid
  if template.name == 'product'
    assign c1 = product.metafields.custom.breadcrumb_parent.value
    assign c2 = product.metafields.custom.breadcrumb_child.value
    assign current = product.title
    assign current_url = product.url
  elsif template.name == 'collection'
    assign c1 = collection.metafields.custom.parent_collection.value
    assign c2 = nil
    assign current = collection.metafields.custom.breadcrumb_label | default: collection.title
    assign current_url = collection.url
  endif
  assign pos = 1
-%}

<nav class="breadcrumb" aria-label="Breadcrumb">
  <a href="{{ routes.root_url }}">Home</a>
  {%- if c1 != blank %} / <a href="{{ c1.url }}">{{ c1.metafields.custom.breadcrumb_label | default: c1.title | escape }}</a>{% endif -%}
  {%- if c2 != blank %} / <a href="{{ c2.url }}">{{ c2.metafields.custom.breadcrumb_label | default: c2.title | escape }}</a>{% endif %}
  / <span aria-current="page">{{ current | escape }}</span>
</nav>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "Home", "item": {{ shop.url | json }} }
    {%- if c1 != blank -%}{%- assign pos = pos | plus: 1 -%},
    { "@type": "ListItem", "position": {{ pos }}, "name": {{ c1.metafields.custom.breadcrumb_label | default: c1.title | json }}, "item": {{ shop.url | append: c1.url | json }} }
    {%- endif -%}
    {%- if c2 != blank -%}{%- assign pos = pos | plus: 1 -%},
    { "@type": "ListItem", "position": {{ pos }}, "name": {{ c2.metafields.custom.breadcrumb_label | default: c2.title | json }}, "item": {{ shop.url | append: c2.url | json }} }
    {%- endif -%}
    {%- assign pos = pos | plus: 1 -%},
    { "@type": "ListItem", "position": {{ pos }}, "name": {{ current | json }}, "item": {{ shop.url | append: current_url | json }} }
  ]
}
</script>
```

### 5.3 Team cấu hình trong Admin

- **Sản phẩm:** mở SP → Metafields → chọn "Breadcrumb cấp 1 (cha)" và "Breadcrumb cấp 2 (con)" từ danh sách collection. Không gõ tay, không cần tag.
- **Collection:** "Tên ngắn trên breadcrumb" nếu title quá dài, "Collection cha" cho breadcrumb của trang collection.
- **Đổi cấu trúc danh mục:** phải cập nhật lại cặp cha/con trên từng SP liên quan. SP không tự đổi theo collection như thiết kế trước. Dùng bulk editor của Admin hoặc import CSV qua script.

### 5.4 Dữ liệu đề xuất sẵn ([`breadcrumb-pairs.csv`](breadcrumb-pairs.csv))

Cách ghép: lấy 2 cấp cuối của chuỗi đề xuất cũ làm cha/con. Riêng găng tay dùng luật theo title: nitrile có màu → `nitrile-gloves` / `{màu}-nitrile-gloves`; nitrile không rõ màu → `gloves` / `nitrile-gloves`; vinyl → `gloves` / `vinyl-gloves`.

| Cột "cách chọn" | ACTIVE | DRAFT | ARCHIVED | UNLISTED |
|---|---|---|---|---|
| Theo tag `bc-*` hiện tại | 68 | 5 | 0 | 0 |
| auto (từ chuỗi đề xuất cũ) | 292 | 448 | 226 | 0 |
| DUYỆT (luật găng tay) | 30 | 25 | 25 | 0 |
| **CẦN CHỌN** (nhiều collection cùng cấp, hoặc thiếu cha/con) | **309** | 310 | 98 | 4 |

Dòng `auto` cũng nên được xem lướt trước khi ghi lên store. Bản crawl không có menu `new-menu-gloves` (menu header đang chạy), nên luật găng tay dựa trên ảnh menu ngày 2026-12-15 và các collection có thật.

---

## 6. URL và redirect

| Quy tắc | Chi tiết |
|---|---|
| Handle SP | Giữ nguyên. Chỉ đổi khi handle sai nghĩa (audit có 22 lỗi handle lệch title, ví dụ `72hrs-dog-leash` cho SP "Dog Toy Ball"). Đổi thì tích "Create URL redirect" trong Admin. |
| Handle collection | Giữ nguyên, kể cả `packaging-1`, `safety-1`. Đổi tên hiển thị thay vì đổi handle. |
| SP gộp (mylar Bundle/Case → 1 SP nhiều variant) | Redirect 301 từ handle cũ về SP mới, thêm `?variant=` nếu cần. |
| Collection xoá | Redirect 301 về collection cha. |
| Canonical | PDP luôn dùng `/products/{handle}`, không có `/collections/x/` trong canonical. Collection trang 2+ để canonical về chính trang đó (mặc định của Shopify). Bỏ section `collection-canonical` của theme cũ nếu nó làm khác (xem [05](05-theme-architecture.md) §6). |
| Danh sách redirect | Sinh bằng script khi migrate ([08](08-migration-plan.md)), import bằng file CSV của Admin. |
