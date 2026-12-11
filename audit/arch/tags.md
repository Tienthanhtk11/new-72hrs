| Tag (logic trong theme) | SP có tag | trong đó active | giá trị khác nhau | metafield thay thế |
|---|---|---|---|---|
| bulkdisc / gridisc | 205 | 100 | 2: bulkdisc, gridisc | bỏ — hiện bảng khi có pricing.bulk_discount |
| adisc* (adisc716…) | 204 | 108 | 114: adisc291, adisc259, adisc292, adisc702, adisc294, adisc237… | custom.additional_discount · metaobject_reference (mã/điều kiện giảm thêm) |
| buy_more / bmsm | 44 | 32 | 2: bmsm, buy_more | bỏ — suy ra từ pricing.bulk_discount |
| bulk_qty_hide | 183 | 83 | 1: bulk_qty_hide | custom.hide_bulk_qty · boolean |
| hideproduct | 6 | 2 | 1: hideproduct | custom.hide_in_listing · boolean (hoặc đưa SP ra khỏi collection) |
| gift_products_hide | 6 | 5 | 1: gift_products_hide | custom.is_gift · boolean |
| _label_* (nhãn thẻ SP) | 0 | 0 | 0:  | custom.badge · single_line + choices |
| Best_Seller | 1 | 1 | 1: Best_Seller | custom.badge = "Best Seller" |
| Approved_by* | 6 | 3 | 1: Approved_by | custom.certifications · list.single_line + choices |
| Ships in … (thời gian giao) | 177 | 81 | 2: Ships in 2 weeks, Ships in 3-4 weeks | custom.lead_time_days · number_integer (hoặc metaobject lead_time) |
| available-in-us | 550 | 272 | 1: available-in-us | custom.available_in_us · boolean (collection đã có custom.available-in-us) |
| bc-* (breadcrumb) | 89 | 76 | 11: bc-group-emergency-kits-5, bc-mylar-bag-pouches, bc-deluxe-emergency-survival-kit, bc-essential-emergency-survival-kit, bc-car-emergency-kit, bc-food-and-water-refill-kit… | custom.primary_collection · collection_reference |
| blemishedberkey / berkeypage | 15 | 1 | 2: berkeypage, blemishedberkey | template riêng / custom.condition |
| GallonBucket / MylarBag / totebag | 75 | 35 | 3: MylarBag, GallonBucket, totebag | shopify Category + custom.kit_type (logic hiển thị theo category) |
| productLink / choose-options / product-recommendation | 9 | 5 | 2: productLink, product-recommendation | custom.product_group / shopify--discovery |

Tổng 528 tag khác nhau trên 1840 SP; 154 tag chỉ dùng 1 lần.
