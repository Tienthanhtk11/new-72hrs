# 11 — Tuỳ biến trang Admin của Shopify

Đọc tài liệu Shopify ngày 2026-12-16, bản API mới nhất là 2026-10. Mock: [admin-product-v4.html](mockup/admin-product-v4.html).

**Kết luận:** Tuỳ biến được, bằng 1 app riêng của store (tạm gọi "72hrs Tools"). App thêm được khối, popup và trang riêng vào Admin. Không thấy tài liệu nào cho phép đổi chỗ, ẩn hay thay các thẻ gốc của Shopify.

## 1. Làm được gì

| Phần | Cách làm của Shopify | Dùng trong mock v4 cho |
|---|---|---|
| Khối trên trang sản phẩm | `admin.product-details.block.render` | Breadcrumb, Bulk pricing, Labels & shipping, Custom filters |
| Khối trên trang variant | `admin.product-variant-details.block.render` | Chữ hiển thị trên site |
| Popup mở từ menu More actions | `admin.product-details.action.render` | Sửa nhanh 4 khối trên mà không cuộn xuống cuối trang |
| Trang riêng trong Admin | App Home (`admin.app.home.render`) | Thư viện nhãn, filter keys, sửa giá sỉ hàng loạt |
| Field trong thẻ Metafields gốc | Ghim metafield definition, tối đa 50. Thứ tự ghim là thứ tự hiển thị. | Short feature, Material, Thickness… |
| Mở form gốc của Shopify từ app | Admin intents | Chưa dùng |

Khối và popup đọc, ghi dữ liệu thẳng qua GraphQL Admin API, không cần server riêng. App Home dạng UI extension do Shopify host, cũng không cần server, và chỉ dành cho app phân phối riêng (custom distribution).

## 2. Giới hạn

| Giới hạn | Ảnh hưởng |
|---|---|
| Chỉ dùng component của Shopify (Polaris) | Giao diện giống Admin. Màu và khoảng cách không giống mock từng pixel. |
| Khối cao hơn 300px tự thu gọn, có nút "Show more" | Khối giá sỉ bị thu gọn. Popup ở More actions là đường vòng. |
| Nhân viên phải tự thêm và ghim khối | Làm 1 lần khi triển khai. Tài liệu minh hoạ khối nằm cuối trang. |
| App Home dạng UI extension: gói code tối đa 64 KB | Đủ cho các trang quản lý đơn giản. Nếu vượt thì dùng App Home dạng iframe, phải có server. |
| Custom app cài ngoài tổ chức của mình cần IP allowlist | App chỉ có extension, không có server: chọn chặn mọi địa chỉ là đạt yêu cầu. Request từ extension không bị chặn. |
| Trang App Home: không thấy tài liệu nêu component Tabs, Save bar, hay kéo thả để sắp xếp | Dùng điều hướng nhiều trang, nút Save trong trang, nút lên/xuống. |
| Mỗi bản API được hỗ trợ tối thiểu 12 tháng | Cập nhật app ít nhất mỗi năm 1 lần. |

Với SP có nhiều variant, giá, tồn kho và shipping sửa theo từng variant.

### Trang sửa SP riêng trong app

Khả thi với app do Shopify host: trang nhiều màn hình, đọc và ghi dữ liệu SP qua GraphQL, chọn SP/variant/collection bằng picker gốc, có Table, Select, Text field, Checkbox, Grid, Image, Drop zone, Modal. Trong trang này app tự quyết thứ tự các phần, nên đặt được ảnh ngay sau title. Không có webhook và tác vụ chạy nền.

### Giới hạn 64 KB có đủ không

Giới hạn tính **sau khi nén** (Brotli mức 11), cho từng extension, và `shopify app deploy` từ chối nếu vượt. Ảnh và file tĩnh tính riêng: tối đa 1 MB mỗi file, 50 MB tổng.

Đo ngày 2026-12-16 trên phần JavaScript của mock v5: 70.281 byte chưa nén, **19.021 byte sau nén, bằng 29% giới hạn**. Số này đã gồm dữ liệu demo và phần xem trước site. Chưa gồm thư viện Preact, code gọi API và xử lý lỗi của app thật, nên phải đo lại ở bản thử.

Nếu gần chạm giới hạn: chuyển phần ít dùng sang khối hoặc popup (extension riêng, có giới hạn riêng), hoặc mở form gốc của Shopify. Cách cuối là chuyển sang App Home dạng iframe, không giới hạn nhưng phải tự host và viết lại giao diện. Một app chỉ có 1 trang App Home.

### Tận dụng phần có sẵn của Shopify

| Phần | Dùng của Shopify | App phải tự làm |
|---|---|---|
| Type, Vendor, Tags, Status | Field gốc | Ô nhập |
| Category và thuộc tính (color, size, material, age group…) | Category metafield chuẩn, tuỳ theo category | Ô chọn |
| Color | Option nối với category metafield color: đổi tên màu 1 nơi thì mọi SP đổi theo, theme hiện được swatch | Không |
| Chọn SP, variant, collection | Resource picker | Không |
| Tải lên và chọn ảnh | Cửa sổ chọn file của Shopify (`pick:shopify/File`) | Lưu ảnh đã chọn vào SP |
| Description có định dạng | Mở form SP gốc (intent `edit:shopify/Product`). Component của app không có trình soạn thảo rich text. | Nút mở form |
| Tạo, sửa collection, metaobject, metafield definition | Admin intents | Nút mở form |
| Breadcrumb, giá sỉ, Tag - Message, filter tự thêm, banner | Lưu bằng metafield, metaobject | Giao diện nhập |

**Banner dài cho SP:** metaobject `product_banner` (ảnh desktop, ảnh mobile, tiêu đề, link, ngày bắt đầu, ngày kết thúc), SP trỏ tới bằng `custom.product_banner`. Một banner dùng chung được cho nhiều SP. Theme cần 1 section mới, trống thì ẩn.

**Cần kiểm tra:** tài liệu Shopify mâu thuẫn về việc dùng thuộc tính của category làm filter trong Search & Discovery. Trang Product category ghi không hỗ trợ, trang hướng dẫn category metafield lại có ví dụ filter Color. Phải thử trong app.

## 3. Giao diện Admin mới

Từ 2026-09-15 Shopify triển khai dần giao diện Admin mới: ô tìm kiếm, thông báo và chọn store chuyển sang menu bên trái, menu thu gọn được; màu, chữ, khoảng cách và icon thay đổi. UI extension tự nhận giao diện mới, không phải sửa code.

Mock v4 đã theo khung này. Màu và khoảng cách chính xác chưa so được, vì tài liệu không ghi số liệu cụ thể.

## 4. Còn phải xác nhận

- Thứ tự thẻ gốc (Title, Description, Media) và vị trí khối: so với Admin thật của store.
- `admin.product-details.reorder.render` có trong danh sách target, nhưng mô tả chưa rõ ràng. Chưa dựa vào target này.
- Tài liệu đã đọc không ghi yêu cầu gói Shopify cho custom app.

## Nguồn

- [Apps in admin](https://shopify.dev/docs/apps/build/admin)
- [Danh sách target](https://shopify.dev/docs/api/admin-extensions/latest/targets)
- [Admin block và giới hạn 300px](https://shopify.dev/docs/api/admin-extensions/2026-07/web-components/settings-and-templates/admin-block)
- [Admin UI extensions](https://shopify.dev/docs/api/admin-extensions/latest)
- [App Home](https://shopify.dev/docs/apps/build/app-home)
- [App Home UI extension](https://shopify.dev/docs/api/app-home-ui-extension/latest)
- [Cách tính dung lượng extension](https://shopify.dev/docs/apps/build/app-extensions/optimize-bundle-size)
- [Intents trong App Home](https://shopify.dev/docs/api/app-home-ui-extension/latest/target-apis/utility-apis/intents-api)
- [Product category](https://help.shopify.com/en/manual/products/details/product-category)
- [Dùng category metafield](https://help.shopify.com/en/manual/custom-data/metafields/category-metafields/using-category-metafields)
- [IP allowlist](https://shopify.dev/docs/apps/build/dev-dashboard/ip-allowlist)
- [Giao diện Admin mới](https://shopify.dev/changelog/posts/prepare-your-app-for-the-shopify-admins-new-look)
- [Ghim metafield](https://help.shopify.com/en/manual/custom-data/metafields/pinning-metafield-definitions)
- [Variant](https://help.shopify.com/en/manual/products/variants/add-variants)
- [Phân phối app](https://shopify.dev/docs/apps/launch/distribution/select-distribution-method)
