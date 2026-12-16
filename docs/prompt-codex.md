# Prompt bàn giao cho Codex

Mở Codex trong thư mục `/Users/Krizpham/Work/72HRS/new-72hours-ca`, nhánh `new-72hours-ca`, rồi dán toàn bộ phần dưới.

---

Bạn tiếp nhận dự án 72hours.ca. Lần này chỉ đọc và báo cáo, chưa sửa file nào. Trả lời bằng tiếng Việt, ngắn gọn.

## Dự án

72hours.ca là store Shopify bán đồ khẩn cấp, găng tay, sơ cứu. Mục tiêu: quy hoạch lại website, thống nhất dữ liệu sản phẩm, viết lại theme trên một bản Expanse sạch. Dữ liệu vẫn nằm trong Shopify. Hiện mới có tài liệu thiết kế và mock. Chưa có theme mới, chưa có app thật, chưa thay đổi gì trên store.

## Cấu trúc thư mục

- `docs/`: tài liệu thiết kế. `README.md` là mục lục, nhật ký quyết định, giả định và câu hỏi mở.
- `docs/mockup/`: các bản demo HTML của trang quản lý sản phẩm. v5 là hướng hiện tại, v2 và v4 giữ để so sánh.
- `docs/config/`: định nghĩa metafield cho máy đọc.
- `audit/`: dữ liệu và script phân tích store cũ.
- `old-code/`: theme cũ, chỉ để tham khảo.

## Thứ tự đọc

1. `docs/README.md`
2. `docs/01-scope-and-principles.md`
3. `docs/02-data-model.md`: metafield, metaobject, option, variant
4. `docs/04-filter-and-search.md` và `docs/06-features-spec.md`
5. `docs/11-admin-app.md`: app trong Admin làm được gì, giới hạn, nguồn
6. `docs/mockup/admin-product-v5-en.html`
7. Các file `docs/` còn lại khi cần. Không cần đọc hết `old-code/`.

Không có file memory riêng. Kiến thức của dự án nằm trong `docs/` và trong prompt này.

## Quyết định của chủ store

- Breadcrumb: tối đa 2 cấp collection. Cấp 1 bắt buộc, cấp 2 có thể trống. Không lấy từ tag.
- Giá sỉ: bậc theo số lượng của từng variant. Cột Regular Price (gạch ngang) và Your Price, không có cột %. Tên 2 cột chưa chốt.
- Nhãn: dạng Tag - Message, message có thể trống. Gồm cả nhãn hiện ở trang danh sách sản phẩm.
- Filter: có bộ mặc định, nhân viên thêm được key/value. Đề xuất lưu ở `filter.<key>`. Mỗi key mới phải bật tay một lần trong Search & Discovery.
- Ảnh đặt ngay sau tiêu đề. Option và variant theo kiểu Shopify. Sửa được chữ hiển thị của option mà link không đổi.
- Sản phẩm anh em dùng Combined Listings.
- Không muốn tốn phí duy trì app. Hướng hiện tại: một trang app do Shopify host (App Home UI extension), dùng lại form có sẵn của Shopify, có thêm banner dài cho sản phẩm.

Tài liệu chưa theo kịp 2 điểm:
- Nhật ký trong `docs/README.md` vẫn ghi hướng v4 (trang gốc và khối app). Chủ store đã yêu cầu dựng v5 sau đó, nên v5 là hướng mới hơn.
- Metaobject `product_banner` và field `custom.product_banner` mới có trong mock và `docs/11-admin-app.md`, chưa có trong `docs/02-data-model.md` và `audit/defs_spec.py`.

## Demo v5

**Mục tiêu:** cho chủ store và quản lý xem, bấm thử trang sửa sản phẩm trước khi làm app thật. Trang phải dễ nhìn, gom thông tin theo nhóm, gập phần ít sửa.

**Kỹ thuật:** một file HTML khoảng 1.020 dòng, gồm CSS và JavaScript thuần, không thư viện, không cần build. Mở thẳng bằng trình duyệt. Dữ liệu mẫu nằm trong bộ nhớ, tải lại trang là mất. Không kết nối Shopify. Giao diện chỉ có tiếng Anh.

**Màn hình:**
- 72hrs Tools: Products, Label library, Banners, Filter keys, Bulk edit prices
- Sửa sản phẩm, cột chính:
  1. Main information: title, media, short feature, description
  2. Price and variants: options và variants, bulk pricing, combined listing (nếu có), labels & shipping
  3. How shoppers find it: category, thuộc tính, custom filters
  4. Banner and extra content: banner, product details, SEO
- Sửa sản phẩm, cột phải: status, breadcrumb, organization, visibility, theme template
- Sửa từng variant
- Xem trước trang sản phẩm và trang collection

**Các phần trong code, theo thứ tự trong file:**
- Dữ liệu: `TREE` (breadcrumb), `FILTER_ATTRS`, `DEMO` (3 sản phẩm), `LIB` (nhãn), `BANNERS`, `FKEYS` (filter key)
- Trạng thái: `P` là sản phẩm đang sửa, `SAVED` là bản đã lưu. `dirty()` so sánh hai bản để hiện thanh Save.
- Variant và giá sỉ: `buildVariants()`, `renameValue()`, `tierErrors()`
- Các thẻ: `mediaCard()`, `attrCard()`, `bannerCard()`, `bulkBlock()`, `labelBlock()`, `filterBlock()`, `bcBlock()`…
- Form Shopify mô phỏng: `native()` và các hàm `editProductNative()`, `pickFiles()`, `editBanner()`, `newCollection()`, `newProduct()`
- Vẽ màn hình: `renderGroups()`, `renderSide()`, `renderVariant()`, `renderHome()`, `renderPreview()`
- Sự kiện: các listener `click`, `change`, `keydown`, `input` ở cuối file

Nút có dấu ↗ mở form mô phỏng form có sẵn của Shopify. App thật sẽ gọi form thật (admin intents, file picker).

**Giới hạn của app thật:**
- Bundle tối đa 64 KB sau nén Brotli. JavaScript của một bản v5 trước đó đo được 19 KB, chưa gồm Preact và code gọi API.
- Dùng Preact và component Polaris của Shopify, nên mock này là bản tham chiếu giao diện, không phải code để chép sang.
- Danh sách component không có trình soạn thảo rich text và không có kéo thả để sắp xếp.
- Chưa rõ thuộc tính của category có dùng làm filter trong Search & Discovery được không. Tài liệu Shopify viết mâu thuẫn, phải thử.

## Quy tắc

- Không thay đổi gì trên store Shopify. Không sửa `old-code/`.
- Không mở, không in, không commit `.env`. Repo này public.
- Không push, không deploy, không cài app khi chủ store chưa đồng ý.
- Muốn sửa metafield: sửa `audit/defs_spec.py`, chạy nó rồi chạy `audit/splice02.py`. Không sửa tay bảng sinh tự động trong `docs/02-data-model.md`.
- Phân biệt quyết định của chủ store với đề xuất. Điều chưa kiểm chứng thì ghi rõ.

## Việc cần làm bây giờ

Đọc theo thứ tự trên rồi báo cáo:
1. Tóm tắt dự án và mục tiêu của v5, tối đa 10 dòng.
2. Chỗ tài liệu và mock v5 không khớp nhau, kèm file và dòng.
3. Tính năng trong tài liệu còn thiếu ở v5.
4. Rủi ro khi chuyển v5 thành app thật.
5. Đề xuất 3 việc tiếp theo, theo thứ tự.

Sau đó dừng lại và chờ tôi chọn việc.
