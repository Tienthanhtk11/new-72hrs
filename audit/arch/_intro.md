# 72hours.ca — Kiến trúc dữ liệu sản phẩm mới (bản nháp 1)

Ngày 2026-12-11. Bản này chỉ đề xuất, chưa có gì thay đổi trên store. Số liệu lấy từ bản crawl 1840 sản phẩm, 396 collection, menu, metafield definitions, code theme trong `old-code/`, và HTML của 8 trang collection public (để biết filter nào đang hiện).

## Nguyên tắc

1. **Thông tin công khai** (tag, tên, mô tả) không được dùng để điều khiển logic. Logic chỉ đọc metafield có definition, kiểu dữ liệu và validation rõ ràng.
2. **Mỗi thông tin chỉ có một nguồn.** Ví dụ hiện có 5 field cùng nói "số người", 4 field cùng nói "loại kit", 10 tên namespace khác nhau cho "specifications". Mỗi nhóm như vậy gộp về 1 field.
3. **Filter dùng chuẩn Shopify trước.** Gán Category (taxonomy) cho sản phẩm, dùng category metafield (`shopify.*`) cho màu, chất liệu… Chỉ tạo metafield `custom.*` cho thông số riêng của 72hrs (số người, số ngày, CSA type, tỉnh, độ dày mil…).
4. **Admin dễ quản lý.** Field kiểu reference (collection, metaobject) có ô chọn trong admin, không phải gõ tay. Field nào dùng làm filter phải có validation `choices` hoặc kiểu số.
5. **Theme mới đọc dữ liệu qua block / dynamic source**, không if/else theo handle hay tag.

## Namespace mục tiêu

| Namespace | Dùng cho | Ai quản lý |
|---|---|---|
| `custom.*` | Mọi field nội dung và logic của 72hrs | Team 72hrs (có definition, pin trong admin) |
| `shopify.*` | Category metafield chuẩn (color-pattern, material, dietary-preferences…) | Shopify taxonomy |
| `pricing.bulk_discount` | Bảng giá sỉ (giữ tên cũ vì app/theme đang dùng, đã có JSON schema) | Team 72hrs |
| `reviews.*`, `okendo.*` / `stamped.*`, `google.*`… | Dữ liệu do app ghi | App, không sửa tay |

