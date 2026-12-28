# Kế hoạch: đưa nội dung fix cứng của trang collection vào theme editor

Theme: NEW DESIGN (chưa publish). Giao diện, bố cục và CSS giữ nguyên tuyệt đối (yêu cầu của kriz, 24/12/2026): không sửa file CSS/JS, giữ nguyên markup và class. Chỉ đổi nơi lưu nội dung: từ code sang template, để team sửa trong Customize như theme live.

## Hiện trạng

Mọi collection dùng chung một template. Nội dung riêng nằm trong code theo handle của 149 collection:

| File | Nội dung fix cứng |
|---|---|
| `nd-cmap` | Tiêu đề (20 collection), breadcrumb, bộ lọc, mô tả dự phòng (12 collection) |
| `nd-tilerow`, `nd-gsel` | Hàng "Shop by category" và hàng chọn găng |
| `nd-faqset` | 25 bộ câu hỏi FAQ |
| `nd-land` | 4 landing: Emergency Survival Kits, Survival Food, First Aid Kits, Workplace First Aid Kit |
| `nd-cat-prep`, `nd-gloves-hub` | Trang Emergency Preparedness và trang Gloves |

## Cách làm

1. **Tách thành section.** Mỗi phần của trang là một section có ô nhập trong Customize: đầu trang, hàng danh mục, danh sách sản phẩm và bộ lọc, FAQ, banner landing, thẻ collection, guides.
2. **Tạo lại template theo tên của live.** 34 tên template mà collection đang gán (như `food`, `ppe`, `first-aid-supplies`) sẽ có file riêng trong NEW DESIGN. Collection tự nhận đúng template, không phải gán lại và không đụng live.
3. **Ô "Chỉ hiện ở collection".** Vài template dùng chung cho nhiều nhóm collection. Mỗi section có ô chọn collection được hiện; để trống là hiện ở tất cả.
4. **Dữ liệu động lấy từ Shopify.** Tên, mô tả, số sản phẩm, giá, tồn kho, rating và bộ lọc lấy từ store. Chữ nhập trong editor chỉ dùng để ghi đè.
5. **Hình ảnh.** Có ô chọn ảnh. Khi chưa chọn, trang dùng ảnh có sẵn trong theme.
6. **Không tạo metafield mới và không ghi vào store.**

Nội dung được chuyển bằng script từ code hiện tại sang template, không gõ lại bằng tay.

## Các đợt

| Đợt | Phạm vi | Trạng thái |
|---|---|---|
| 1 | Section dùng chung, thử với nhóm First Aid Supplies (12 collection) | Xong 24/12: 12/12 trang giống bản cũ |
| 2 | Các collection thường còn lại, gồm template mặc định | Xong 24/12 |
| 3 | 6 trang riêng: Survival Kits, Food, First Aid Kits, Workplace, Gloves, Emergency Preparedness | Xong 24/12 |
| 4 | Xoá code fix cứng không còn dùng | Chưa làm |
| 5 | Trang sản phẩm: chữ, khung ưu đãi, Frequently bought together, nội dung trang kit, FAQ theo loại sản phẩm | Xong 24/12, section `nd-product` và `nd-product-kit` |
| 6 | Widget của app và theme thành section riêng trên mọi template sản phẩm và collection | Xong 24/12 |
| 7 | Nội dung dưới sản phẩm (specification, description, bảng so sánh, các khối trang kit) thành section riêng | Xong 24/12 |

 `nd-cmap` và `nd-faqset` còn được trang sản phẩm dùng cho FAQ, nên giữ lại đến lúc đó.

## Kiểm tra

Trước khi sửa, lưu HTML của toàn bộ 149 collection. Sau mỗi đợt, tải lại và so: tiêu đề, breadcrumb, danh mục, bộ lọc, sản phẩm, FAQ, link và ảnh phải giống bản cũ.

Ngoài HTML, chụp ảnh toàn trang của 36 collection đại diện ở khổ máy tính (1440 px) và điện thoại (390 px), trước và sau mỗi đợt, rồi so từng ảnh.

## Widget của app (đợt 6)

- Mỗi widget là một section riêng trong template: quảng cáo Adrelate, Frequently bought together (`product-frequently-bought`), đánh giá Okendo, sản phẩm tương tự (Adrelate hoặc Trio Commerce), hàng gợi ý của theme (`nd-product-recs`). Cấu hình và trạng thái bật/tắt chép từ live.
- Frequently bought together đọc `custom.buy_it_with`, nếu trống thì dùng danh sách chọn trong section. Không có sản phẩm nào thì tự ẩn.
- Hai app cần file của theme: Trio Commerce cần section `gullfoss-section-rendering` và biến `Ajaxinate` (trong `nd.js`); Adrelate cần `adrelate-recommendations` và template `collection.adrelate-ajax`. Không xoá các file này.
- App chỉ hiện khối tương tự cho khách đến từ quảng cáo ở một số template (nhóm `adrelate-*`, `food`, `first-aid-kit`). Live cũng vậy. Các template đó giữ hàng gợi ý của theme.
- Lưới thẻ đánh giá Okendo chép lại từ `custom-2.css` của live.
- Còn vẽ bằng code của theme: bảng so sánh và khung đánh giá của trang kit (đọc dữ liệu Okendo).

## Nội dung dưới sản phẩm (đợt 7)

- `nd-product` chỉ còn ảnh, tên, giá, lựa chọn, tính năng và khung mua hàng.
- Mọi template sản phẩm: `nd-product-spec` (Product specification), `nd-product-desc` (Description). Template găng tay và mặc định: `nd-product-compare`.
- Template có sản phẩm kit (mặc định, `essential-line`, `deluxe-red`, `deluxe-black`, `real-meal-black`, `emergency-kits`): 8 section `nd-kit-*` (menu trang, khách hàng, vì sao 72 giờ, trong bộ kit có gì, giờ đầu tiên, tính năng, khung đánh giá, chọn kit). Section tự ẩn trên sản phẩm không phải kit.
- Chữ và ảnh của các khối kit giờ nằm trong từng template, không còn một bản chung (`nd-product-kit` đã xoá).
- Menu của trang kit theo thứ tự section trên trang; section tắt thì link cũng mất.
- Kit có danh sách đồ thì khối "What's inside" thay cho specification và description. Tắt khối đó thì hai phần kia hiện lại.
- Khung mua hàng chạy theo các section có class `nd-part` nằm liền sau sản phẩm (`stickSpan` trong `nd-pdp.js`).
