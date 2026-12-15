# 04 — Filter và search

**Kết luận:**
- Trang collection và trang search dùng **chung 1 component filter** (`snippets/x-facets.liquid`). Component đọc `collection.filters` hoặc `search.filters` do Search & Discovery cấu hình.
- Filter đọc metafield có validation ([02](02-data-model.md) §3) và category metafield chuẩn. Không đọc tag, product type hay handle.
- Mỗi collection chỉ hiện filter của nhóm mình (`custom.filter_group`). Danh sách filter cho từng nhóm chỉnh trong theme editor.
- Search dùng Shopify search + predictive search, cấu hình synonym/boost trong Search & Discovery. Hiện không có app search bên ngoài, và chưa cần.

## 1. Hiện trạng (theme cũ)

| Mục | Hiện trạng | Vấn đề |
|---|---|---|
| Filter | Native `collection.filters` (`snippets/collection-grid-filters.liquid:211-340`), AJAX của Expanse | Có thêm 5 lớp "filter" tự chế chồng lên (bên dưới) |
| Lớp tự chế | (1) list 8 brand viết cứng (`collection-grid-filters.liquid:95-129`); (2) sidebar Wise/Mountain House viết cứng (`collection-wise-category-filter.liquid`); (3) filter mylar chạy bằng JS với map 19 SP viết cứng (`assets/collection-mylar-theme.js:14-66`); (4) app Gullfoss; (5) app adrelate | Không thống nhất, không chia sẻ URL được, không SEO |
| Ngoại lệ theo handle | Ẩn "show more" cho food/water/ppe…; đổi nhãn Brand trên `alcohol-prep-pads`; paginate 250 cho emergency-supplies | Hành vi khác nhau giữa các trang |
| Filter đang bật | 12 filter, trong đó product type (39 giá trị), 2 filter màu song song, `custom.size` trộn 2 kiểu | Xem §3.3 |
| Sort | Native, đổi sort thì **reload trang** (`theme.js:7977-7989`) | Không đồng nhất với AJAX filter |
| Phân trang | Infinite scroll Ajaxinate, 40 SP/trang, nút "Loading More" | Không có link trang 2, 3… cho SEO và cho người dùng bàn phím |
| Search | Predictive search của Expanse: `fields: title, product_type, variants.title, vendor`, 4 kết quả, chỉ SP. Trang search dùng lại lưới collection. | Không tìm được theo SKU, tag. Không gợi ý collection/page. |

## 2. Component dùng chung

| Thành phần | File (theme mới) | Dùng ở |
|---|---|---|
| Thanh filter + chip đang chọn + xoá tất cả | `snippets/x-facets.liquid` | `main-collection`, `main-search` |
| Sort | trong `x-facets` (đổi sort cũng bằng AJAX, không reload) | như trên |
| Lưới SP | `snippets/x-product-grid.liquid` | collection, search, section "featured collection" |
| Thẻ SP | `snippets/x-product-card.liquid` ([05](05-theme-architecture.md) §5) | mọi nơi hiện SP |
| Phân trang | phân trang có link (`?page=2`) + nút "Load more" tăng dần (progressive enhancement) | collection, search |

Hành vi bắt buộc:
- URL phản ánh filter (`?filter.p.m.custom.people_capacity=2&sort_by=price-ascending`). Copy link gửi cho người khác thì thấy đúng kết quả.
- Filter chạy được khi không có JS (form GET). Có JS thì cập nhật bằng Section Rendering API.
- Mobile: filter mở trong drawer, có nút "Xem N kết quả".
- Số lượng mỗi giá trị lấy từ `filter.values[].count`. Giá trị có count 0 thì ẩn, trừ khi đang được chọn.
- Không có điều kiện theo handle trong code.

## 3. Search & Discovery: cấu hình filter

### 3.1 Danh sách filter tạo trong app

Search & Discovery cấu hình filter chung cho cả store. Filter tự ẩn ở collection không có SP nào có giá trị. Shopify giới hạn số filter mỗi store (Shopify ghi 25 khi tài liệu này được viết; cần kiểm tra lại). Bộ dưới đây có 20.

| # | Nhãn | Nguồn | Kiểu |
|---|---|---|---|
| 1 | Availability | availability | toggle |
| 2 | Price | price | range |
| 3 | Brand | vendor | checkbox |
| 4 | Category | product category (taxonomy) | checkbox |
| 5 | Color | `shopify.color-pattern` | swatch |
| 6 | Size | variant option Size | button |
| 7 | Pack Size | variant option Pack Size | checkbox |
| 8 | Number of People | `custom.people_capacity` | checkbox, gộp giá trị (1, 2, 3, 4, 5–10, 11–50, 50+) |
| 9 | Days of Supply | `custom.supply_days` | checkbox |
| 10 | Kit Line | `custom.kit_line` | checkbox |
| 11 | Kit Type | `custom.kit_container` | checkbox |
| 12 | Use | `custom.kit_use` | checkbox |
| 13 | Shelf Life | `custom.shelf_life_years` | checkbox, gộp (1–5, 5–10, 10+, 25+) |
| 14 | Servings | `custom.servings` | checkbox, gộp |
| 15 | Dietary | `shopify.dietary-preferences` | checkbox |
| 16 | CSA Type | `custom.csa_type` | checkbox |
| 17 | Province | `custom.province` | checkbox |
| 18 | Workplace Size | `custom.workplace_size` | checkbox |
| 19 | Thickness | `custom.thickness_mil` | checkbox (2, 3, 4, 5, 6, 8 mil) |
| 20 | Capacity | `custom.capacity` | checkbox |

Dự phòng nếu còn chỗ: Bag Style (`custom.bag_style`), Certifications (`custom.certifications`), Condition (`custom.condition`), Ships to US (`custom.available_in_us`), Material (`shopify.material`), Age Group (`shopify.age-group`).

### 3.2 Filter nào hiện ở nhóm nào

Section `main-collection` có 1 setting dạng text cho mỗi nhóm `filter_group`, chứa danh sách param filter được hiện (ví dụ nhóm kits: `filter.p.m.custom.people_capacity, filter.p.m.custom.supply_days, …`). Collection không có `filter_group` thì hiện mọi filter có giá trị. Trang search hiện mọi filter có giá trị.

Filter tự thêm (`filter.p.m.filter.*`, §3.5) luôn hiện, không cần khai trong setting này. Nếu không có luật này, filter mới sẽ bị ẩn ở mọi collection có `filter_group`.

### 3.3 Bộ filter theo nhóm

| Nhóm (`filter_group`) | Filter (nhãn) | Nguồn | Kiểu hiển thị |
|---|---|---|---|
| **kits** | Số người | `custom.people_capacity` | checkbox (1, 2, 3, 4, 5–10, 10+ gộp bằng S&D value grouping) |
| | Số ngày | `custom.supply_days` | checkbox |
| | Dòng kit | `custom.kit_line` | checkbox |
| | Kiểu đựng | `custom.kit_container` | checkbox |
| | Mục đích | `custom.kit_use` | checkbox |
| | Màu | `shopify.color-pattern` | swatch |
| | Giá / Còn hàng | price / availability | khoảng giá / toggle |
| **food_water** | Loại | Category (Freeze-dried, MRE, Ration, Water…) | checkbox |
| | Hạn dùng | `custom.shelf_life_years` | khoảng |
| | Khẩu phần | `custom.servings` | khoảng |
| | Chế độ ăn | `shopify.dietary-preferences` | checkbox |
| | Thương hiệu / Giá / Còn hàng | vendor / price / availability | |
| **first_aid** | CSA type | `custom.csa_type` | checkbox |
| | Tỉnh | `custom.province` | checkbox |
| | Quy mô nơi làm việc | `custom.workplace_size` | checkbox |
| | Mục đích | `shopify.first-aid-kit-usage` | checkbox |
| | Loại | Category | checkbox |
| | Thương hiệu / Giá | vendor / price | |
| **ppe** | Loại | Category | checkbox |
| | Size | variant option Size | nút |
| | Màu | `shopify.color-pattern` | swatch |
| | Độ dày | `custom.thickness_mil` | khoảng |
| | Pack Size | variant option Pack Size | checkbox |
| | Thương hiệu / Giá | vendor / price | |
| **packaging** | Dung tích | `custom.capacity` (+ option Capacity) | checkbox |
| | Kiểu túi | `custom.bag_style` | checkbox |
| | Độ dày | `custom.thickness_mil` | khoảng |
| | Pack Size | variant option Pack Size | checkbox |
| | Giá | price | |
| **outdoor** / **supplies** | Loại | Category | checkbox |
| | Màu | `shopify.color-pattern` | swatch |
| | Thương hiệu / Giá / Còn hàng | vendor / price / availability | |


### 3.4 Filter bỏ hoặc thay

| Filter hiện tại | Xử lý |
|---|---|
| `filter.p.product_type` (39 giá trị lộn xộn) | Bỏ. Thay bằng Category. |
| `filter.p.m.colour_tag.colour` + `filter.v.option.colour` (2 filter màu song song) | Gộp thành 1 filter `shopify.color-pattern`. Option Color link vào cùng metaobject. |
| `filter.p.m.people_tag.people` | → `custom.people_capacity` (kiểu số) |
| `filter.p.m.custom.size` (trộn Small/Medium với "2-10 workers") | → `custom.workplace_size` |
| `filter.p.m.custom.thickness` ("5.0 Mil" dạng text) | → `custom.thickness_mil` (kiểu số) |
| `filter.v.option.size` (trộn "Pack of 10 at $3.25") | Giữ sau khi chuẩn hoá option (mục 5) |
| `filter.v.option.pack` | → option Pack Size |
| Trang water chỉ có Vendor | Thêm Loại, Hạn dùng, Dung tích |

### 3.5 Filter tự thêm (key / value)

Yêu cầu của chủ store 2026-12-16: người dùng tự thêm filter dạng key/value cho từng SP, ngoài các thuộc tính mặc định.

**Cách lưu:** mỗi key là 1 product metafield, namespace `filter`, kiểu `list.single_line_text_field`. Ví dụ key "Cuff length", value "Short, Extended" thành `filter.cuff_length = ["Short", "Extended"]`. Không gom mọi cặp vào 1 field JSON, vì Shopify không filter được theo JSON.

**Đường đi tới thanh lọc trên site:**

| Bước | Ai làm | Khi nào |
|---|---|---|
| 1. Nhập key/value ở trang sửa SP | Team | mỗi SP |
| 2. Tạo metafield definition nếu key chưa có | App admin, tự động | key mới |
| 3. Thêm filter với nguồn là metafield đó trong Search & Discovery | Team, bấm tay | **1 lần cho mỗi key mới** |
| 4. Hiện filter, value và số lượng SP | Theme đọc `collection.filters`, không sửa code | tự động |

Với key đã có, value mới tự lên thanh lọc, không cần làm bước 3. Tài liệu Shopify chỉ mô tả cách thêm filter bằng tay trong app, không nhắc tới API để tự động bước 3.

**Giới hạn của Shopify** ([tài liệu](https://help.shopify.com/en/manual/online-store/search-and-discovery/filters)):

| Giới hạn | Ảnh hưởng |
|---|---|
| Tối đa 25 filter cho cả store | Bộ ở §3.1 dùng 20, còn 5 chỗ. Material và Powder free của găng tay (đề xuất) dùng thêm 2, còn khoảng 3 key tự thêm. Cần thêm thì bỏ bớt filter ít dùng. |
| Mỗi filter hiện tối đa 100 value | Value phải chọn từ danh sách có sẵn khi có thể, tránh "Short" và "short" thành 2 value. |
| Collection trên 5.000 SP không hiện filter | Cần chia nhỏ collection nếu vượt. |

**Kiểm tra khi nhập:** key không trùng filter mặc định (Brand, Material…) hay key khác của SP, so sánh không phân biệt hoa thường. Ô key gợi ý các key đã có. Key mới hiện nhắc nhở làm bước 3.

**Logic lọc** của Shopify: giữa các filter là AND, giữa các value trong 1 filter là OR.

---


## 4. Sort

| Tuỳ chọn | Mặc định ở |
|---|---|
| Featured (thứ tự collection) | collection `category` thủ công |
| Best selling | collection `category` smart, `promotion` |
| Price low → high / high → low | — |
| Newest | — |
| Alphabetical | — |
| Relevance | trang search (mặc định) |

Thứ tự mặc định đặt trong Admin cho từng collection. Hiện 249 collection để MANUAL: rà lại khi chuyển sang smart.

## 5. Search

### 5.1 Predictive search (ô tìm kiếm ở header)

| Mục | Cấu hình |
|---|---|
| Loại kết quả | product, collection, page, article, query (gợi ý từ khoá) |
| `resources[options][fields]` | `title, product_type, variants.title, vendor, variants.sku, tag` |
| Số kết quả | 6 SP, 3 collection, 2 page |
| SP hết hàng | hiện sau cùng (`unavailable_products=last`) |
| Thẻ kết quả SP | ảnh, title, giá (hoặc "Request a quote" nếu `custom.request_pricing`) |
| Từ khoá phổ biến khi ô trống | 1 block trong section header, team nhập danh sách |

### 5.2 Trang search

- Dùng `x-facets` + `x-product-grid` như collection (§2).
- Có tab hoặc khối riêng cho kết quả page/article.
- Không có kết quả: hiện collection gợi ý (setting) và ô tìm lại.

### 5.3 Search & Discovery: phần search

| Tính năng | Đề xuất ban đầu |
|---|---|
| Synonyms | `72hrs, 72 hours, 72hours` · `kit, survival kit, emergency kit` · `first aid, first-aid, firstaid` · `mylar, mylar bag, foil bag` · `n95, respirator` · `gloves, glove` · `mre, meal ready to eat` |
| Product boosts | Từ khoá chính (emergency kit, first aid kit, mylar bag, nitrile gloves) đẩy SP bán chạy lên đầu |
| Searchable fields | Bật cho `custom.key_features`, `custom.short_feature` nếu app cho phép chọn metafield (cần kiểm tra trong app) |
| Ẩn khỏi search | SP `custom.hide_in_listing = true` (theme lọc), SP `Service`, gift card. Collection loại `feed` không vào search và sitemap (dùng `seo.hidden`). |
| Complementary products | Thay cho `custom.buy_it_with`, dùng cho khối "Frequently bought together" ([06](06-features-spec.md) §2) |

## 6. Recently viewed và hub thương hiệu

| Tính năng | Đề xuất |
|---|---|
| Recently viewed | Giữ section của Expanse (localStorage). Bỏ danh sách ẩn theo handle (`gloves`, `food`, `first-aid-kits`, `ppe` viết cứng ở `sections/recently-viewed.liquid` và `product-recommendations.liquid`). Ẩn/hiện bằng setting của section ở từng template. |
| Hub thương hiệu | Collection loại `brand`, template `collection.brand`. Danh sách hãng ở trang "Brands" lấy từ `custom.subcollections` của collection `by-brand` (không viết cứng 8 handle). Filter Brand (vendor) vẫn có ở mọi trang. |
| Sidebar Wise/Mountain House | Bỏ. Dùng `custom.subcollections` của collection hãng để hiện collection con. |

## 7. Việc phải làm ở dữ liệu trước khi filter chạy được

| Việc | Bước ở [08](08-migration-plan.md) |
|---|---|
| Điền Category cho 541 SP active đang trống hoặc "Uncategorized" | M6 |
| Điền `people_capacity`, `supply_days`, `kit_line`… | M6 |
| Chuẩn hoá option Size/Color/Pack Size | M7 |
| Link option Color với `shopify.color-pattern`, chọn base color cho 12 tên màu marketing | M7 |
| Tạo filter mới trong Search & Discovery, giữ filter cũ song song tới khi cắt chuyển | M9 |
