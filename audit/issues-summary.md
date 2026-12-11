# Rà soát lỗi sản phẩm 72hours.ca

- Lớp (a) rule: 4479 vấn đề trên 1040 SP "Currently In Stock" (mọi status).
- Lớp (b) đọc ngữ nghĩa: 205 vấn đề trên 405 SP ACTIVE in-stock.
- Riêng ACTIVE (đang hiện trên site): 1807 vấn đề — low 1284, medium 466, high 57
- Số SP ACTIVE có ít nhất 1 lỗi high: 50/405

## Theo loại (ACTIVE)

| Loại | High | Medium | Low | Tổng |
|---|---|---|---|---|
| missing | 15 | 135 | 745 | 895 |
| semantic:contradiction | 14 | 59 | 7 | 80 |
| semantic:seo | 11 | 15 | 1 | 27 |
| bulk_pricing | 8 | 13 | 0 | 21 |
| semantic:wrong_product | 7 | 2 | 3 | 12 |
| spec_mismatch:people | 2 | 0 | 0 | 2 |
| format | 0 | 1 | 386 | 387 |
| duplicate_description | 0 | 88 | 0 | 88 |
| link | 0 | 75 | 2 | 77 |
| html | 0 | 0 | 68 | 68 |
| semantic:outdated_or_wrong_info | 0 | 10 | 20 | 30 |
| semantic:language | 0 | 0 | 25 | 25 |
| semantic:variant_mismatch | 0 | 22 | 0 | 22 |
| price | 0 | 21 | 0 | 21 |
| option_naming | 0 | 0 | 12 | 12 |
| semantic:unsupported_feature | 0 | 6 | 3 | 9 |
| handle_mismatch | 0 | 8 | 0 | 8 |
| spec_mismatch:pack | 0 | 0 | 8 | 8 |
| spec_mismatch:calories | 0 | 2 | 4 | 6 |
| thin_content | 0 | 6 | 0 | 6 |
| spec_mismatch:servings | 0 | 2 | 0 | 2 |
| spec_mismatch:gallon | 0 | 1 | 0 | 1 |

## Theo loại (DRAFT/ARCHIVED in-stock, chỉ rule)

| Loại | Tổng |
|---|---|
| missing | 1682 |
| format | 589 |
| link | 258 |
| duplicate_description | 87 |
| html | 78 |
| price | 40 |
| bulk_pricing | 35 |
| spec_mismatch:servings | 23 |
| option_naming | 17 |
| spec_mismatch:pack | 15 |
| handle_mismatch | 14 |
| thin_content | 13 |
| spec_mismatch:calories | 12 |
| spec_mismatch:people | 7 |
| spec_mismatch:cc | 3 |
| spec_mismatch:litre | 1 |
| spec_mismatch:gallon | 1 |
| spec_mismatch:hours | 1 |
| spec_mismatch:mil | 1 |

## Top 20 sản phẩm ACTIVE nhiều lỗi nhất (điểm: high=10, medium=3, low=1)

| # | Sản phẩm | Điểm | High | Medium | Low | Lỗi high/medium chính |
|---|---|---|---|---|---|---|
| 1 | [2 Person 72HRS Deluxe Backpack - Emergency Survival Kit](https://72hours.ca/products/2-person-72hrs-deluxe-backpack-emergency-survival-kit) | 33 | 2 | 3 | 4 | SEO title ghi 'Toilet' và '1 Person' cho kit 2 người, không phải sản phẩm này<br>Tên ghi people=2 nhưng seo_title ghi 1<br>Mô tả giống hệt 1 sản phẩm khác |
| 2 | [test-product](https://72hours.ca/products/test-product) | 32 | 1 | 6 | 4 | Giá bậc 1 (10.99) khác giá variant (15.0–15.0)<br>Có bulk_discount nhưng không có tag bulkdisc/gridisc → theme không hiện bảng giá sỉ<br>Tên có chữ copy/test/old |
| 3 | [Upgrade](https://72hours.ca/products/upgrade) | 32 | 2 | 3 | 3 | Mô tả trống<br>Không có ảnh<br>Thiếu key features |
| 4 | [2 oz Stand Up Pouch (One Side Clear) - 5.0 Mil (6.50" x 3.94" x 1.02") - Case of 1000](https://72hours.ca/products/2-oz-stand-up-pouch-one-side-clear-5-0-mil-6-50-x-3-94-x-1-02-bundle-of-50-copy) | 31 | 2 | 2 | 5 | Giá bậc 1 (319.99) khác giá variant (279.99–279.99)<br>Giá bulk cao hơn giá bán lẻ<br>Mô tả giống hệt 2 sản phẩm khác |
| 5 | [72HRS Deluxe Backpack - Emergency Survival Kit](https://72hours.ca/products/72hrs-deluxe-backpack-emergency-survival-kit) | 31 | 1 | 5 | 6 | SEO title ghi 'Toilet' và '1 Person' trong khi sản phẩm là Backpack kit có biến thể 1-4 người<br>Mô tả giống hệt 1 sản phẩm khác<br>7 link tới sản phẩm không tồn tại / không active (khách bấm sẽ ra 404) |
| 6 | [Emergency Transport Vehicle - ETV Equipment](https://72hours.ca/products/emergency-transport-vehicle-etv-equipment) | 26 | 1 | 4 | 4 | Không có ảnh<br>2 link tới sản phẩm không tồn tại / không active (khách bấm sẽ ra 404)<br>Thiếu key features |
| 7 | [Flat Fold N95 Mask Pack of 20](https://72hours.ca/products/flat-fold-n95-mask-pack-of-20) | 26 | 2 | 1 | 3 | Mô tả trống<br>Không có ảnh<br>Thiếu key features |
| 8 | [Shipping Cost](https://72hours.ca/products/additional-shipping-cost-1) | 25 | 2 | 1 | 2 | Mô tả trống<br>Không có ảnh<br>Thiếu key features |
| 9 | [3M Aura 1870+ N95 Particulate Respirator Mask - Single Mask Individually Wrapped](https://72hours.ca/products/3m-1870-n95-particulate-respirator-mask-pack-of-20) | 24 | 2 | 0 | 4 | Giá bậc 1 (3.99) khác giá variant (2.99–2.99)<br>Giá bulk cao hơn giá bán lẻ |
| 10 | [72HRS Dog Toy Ball](https://72hours.ca/products/72hrs-dog-leash) | 24 | 2 | 0 | 4 | Giá bậc 1 (2.99) khác giá variant (2.95–2.95)<br>Giá bulk cao hơn giá bán lẻ |
| 11 | [Newfoundland & Labrador First Aid Room  - Ready First Aid™ (With Stretcher and Treatment Chair)](https://72hours.ca/products/newfoundland-labrador-first-aid-room-ready-first-aid) | 22 | 1 | 3 | 3 | SEO nói về BC Basic WorkSafeBC kit, không phải Newfoundland & Labrador First Aid Room.<br>8 link tới sản phẩm không tồn tại / không active (khách bấm sẽ ra 404)<br>Thiếu key features |
| 12 | [Newfoundland & Labrador First Aid Room  - Ready First Aid™ (Without Stretcher and Treatment Chair)](https://72hours.ca/products/newfoundland-labrador-first-aid-room-ready-first-aid-without-stretcher-and-treatment-chair) | 22 | 1 | 3 | 3 | SEO nói về BC Basic WorkSafeBC kit, không phải Newfoundland & Labrador First Aid Room.<br>7 link tới sản phẩm không tồn tại / không active (khách bấm sẽ ra 404)<br>Thiếu key features |
| 13 | [Saline 0.9% 500ml - (Case of 16)](https://72hours.ca/products/saline-0-9-500ml-case-of-16) | 22 | 1 | 3 | 3 | Title là case 16 chai nhưng mô tả ghi single 500 ml bottle; giá $0.00<br>Thiếu key features<br>1 variant thiếu SKU |
| 14 | [72HRS Cabinet Emergency Kit - 40 Person](https://72hours.ca/products/40-person-emergency-cabinet-kit) | 21 | 1 | 3 | 2 | Tên ghi people=40 nhưng seo_title ghi 30<br>8 link tới sản phẩm không tồn tại / không active (khách bấm sẽ ra 404)<br>Đoạn giới thiệu nói 3 ngày thực phẩm/nước nhưng danh sách thành phần ghi 5 ngày thực phẩm và 6 ngày nước |
| 15 | [Gauze Pad (4" x 4"), 12-PLY, 1/PK - Dukal](https://72hours.ca/products/gauze-pad-4-x-4-12-ply-1-pk-dukal) | 21 | 1 | 3 | 2 | Không có ảnh<br>Thiếu key features<br>1 variant giá $0.00 đang bán được (có thể là SP "request pricing"/báo giá — nếu vậy nên quản lý bằng metafield, không để giá 0 cho mua được) |
| 16 | [Newfoundland & Labrador #1 First Aid Kit  - Ready First Aid™](https://72hours.ca/products/newfoundland-labrador-1-first-aid-kit-ready-first-aid) | 21 | 1 | 3 | 2 | SEO nói về BC Basic WorkSafeBC kit trong khi sản phẩm là Newfoundland & Labrador #1 First Aid Kit.<br>5 link tới sản phẩm không tồn tại / không active (khách bấm sẽ ra 404)<br>Thiếu key features |
| 17 | [Newfoundland & Labrador #2 First Aid Kit  - Ready First Aid™](https://72hours.ca/products/newfoundland-labrador-2-first-aid-kit-ready-first-aid) | 21 | 1 | 3 | 2 | SEO nói về BC Basic WorkSafeBC kit trong khi sản phẩm là Newfoundland & Labrador #2 First Aid Kit.<br>5 link tới sản phẩm không tồn tại / không active (khách bấm sẽ ra 404)<br>Thiếu key features |
| 18 | [2 Person 72HRS Essential Backpack - Emergency Survival Kit (Black)](https://72hours.ca/products/2-person-72hrs-essential-backpack-emergency-survival-kit-black) | 20 | 1 | 2 | 4 | Spec metafield copy từ kit 1 người: 1 người, 6.8lb, trong khi title là 2 Person<br>4 link tới sản phẩm không tồn tại / không active (khách bấm sẽ ra 404)<br>Sanitation chỉ 1 Tissue Pack trong khi kit 2 người (bản Red có 2) |
| 19 | [Black Nitrile Gloves, All Purpose Gloves, Case of 10 packs x 100 gloves, 4.0 Mil- 72HRS](https://72hours.ca/products/black-nitrile-gloves-all-purpose-gloves-box-of-200-pieces-4-0-mil-72hrs) | 19 | 1 | 2 | 3 | SEO nói 200 găng nhưng title là Case of 10 packs x 100 = 1000 găng<br>Mô tả giống hệt 11 sản phẩm khác<br>URL/handle ghi pack=200, tên ghi 10 — có thể SP bị dùng lại cho sản phẩm khác |
| 20 | [72HRS Cabinet Emergency Kit - 100 Person](https://72hours.ca/products/100-person-emergency-cabinet-kit) | 18 | 1 | 2 | 2 | Mô tả nói 3 day supply nhưng danh sách ghi 5 Day food / 6 Day water; first aid Level 1 vs Level 2<br>9 link tới sản phẩm không tồn tại / không active (khách bấm sẽ ra 404)<br>SEO nói 3 day supply, mâu thuẫn 5 Day/6 Day trong danh sách |

## Tất cả lỗi HIGH trên sản phẩm ACTIVE

| Sản phẩm | Field | Vấn đề | Bằng chứng |
|---|---|---|---|
| 100-person-emergency-cabinet-kit | description | Mô tả nói 3 day supply nhưng danh sách ghi 5 Day food / 6 Day water; first aid Level 1 vs Level 2 | a 3 day supply of U.S. Coast Guard Approved SOS Food and Water Rations, ... Level 1 First Aid Kit  vs  5 Day Supply of Food ... [1] Level 2 First Aid Kit |
| 1000-person-emergency-cabinet-kit | description | Mô tả nói 3 day supply và Level 1 First Aid Kit, danh sách ghi 5 Day food / 6 Day water và [4] Level 2 First Aid Kit | a 3 day supply ... Level 1 First Aid Kit  vs  5 Day Supply of Food ... [4] Level 2 First Aid Kit |
| 2-oz-stand-up-pouch-one-side-clear-5-0-mil-6-50-x-3-94-x-1-02-bundle-of-50-copy | pricing.bulk_discount | Giá bậc 1 (319.99) khác giá variant (279.99–279.99) | [{"qtyBreakpoint":1,"priceAfterDiscount":319.99},{"qtyBreakpoint":5,"priceAfterDiscount":309.99},{"qtyBreakpoint":20,"priceAfterDiscount":299.99}] |
| 2-oz-stand-up-pouch-one-side-clear-5-0-mil-6-50-x-3-94-x-1-02-bundle-of-50-copy | pricing.bulk_discount | Giá bulk cao hơn giá bán lẻ | [{"qtyBreakpoint":1,"priceAfterDiscount":319.99},{"qtyBreakpoint":5,"priceAfterDiscount":309.99},{"qtyBreakpoint":20,"priceAfterDiscount":299.99}] |
| 2-person-72hrs-deluxe-backpack-emergency-survival-kit | seo_title | SEO title ghi 'Toilet' và '1 Person' cho kit 2 người, không phải sản phẩm này | 72HRS Deluxe Toilet Emergency Survival Kit - 1 Person |
| 2-person-72hrs-deluxe-backpack-emergency-survival-kit | seo_title | Tên ghi people=2 nhưng seo_title ghi 1 | …72HRS Deluxe Toilet Emergency Survival Kit - 1 Person… |
| 2-person-72hrs-essential-backpack-emergency-survival-kit-black | description | Spec metafield copy từ kit 1 người: 1 người, 6.8lb, trong khi title là 2 Person | SPEC: "No. of people accommodated":"1", Weight 6.8lb (3.1kg)  vs  TITLE 2 Person; Total weight: 14.5LBS (6.6 kg) |
| 20-person-emeregency-cabinet-kit | description | Mô tả nói 3 day supply, danh sách ghi 5 Day food / 6 Day water (lặp ở cabinet 100/250/1000) | a 3 day supply of U.S. Coast Guard Approved SOS Food and Water Rations  vs  5 Day Supply of Food ... 6 Day Supply of Water |
| 250-person-emergency-cabinet-kit | description | Mô tả nói 3 day supply và Level 1 First Aid Kit, danh sách ghi 5 Day/6 Day và [2] Level 2 First Aid Kit | 3 day supply ... Level 1 First Aid Kit  vs  5 Day Supply of Food ... [2] Level 2 First Aid Kit |
| 3-person-72hrs-essential-backpack-emergency-survival-kit-black | description | Spec metafield copy từ kit 1 người: 1 ba lô, 1 người, 6.8lb, trong khi kit 3 người có 2 ba lô | SPEC: "No. of Backpacks":"1", "No. of people accommodated":"1", Weight 6.8lb  vs  No. of Backpacks: 2; Total weight: 21.5LBS |
| 3m-1870-n95-particulate-respirator-mask-pack-of-20 | pricing.bulk_discount | Giá bậc 1 (3.99) khác giá variant (2.99–2.99) | [{"qtyBreakpoint":1,"priceAfterDiscount":3.99},{"qtyBreakpoint":25,"priceAfterDiscount":3.75},{"qtyBreakpoint":50,"priceAfterDiscount":3.6},{"qtyBreakpoint":100,"priceAfterDiscount":3.5},{"qtyBreakpoi |
| 3m-1870-n95-particulate-respirator-mask-pack-of-20 | pricing.bulk_discount | Giá bulk cao hơn giá bán lẻ | [{"qtyBreakpoint":1,"priceAfterDiscount":3.99},{"qtyBreakpoint":25,"priceAfterDiscount":3.75},{"qtyBreakpoint":50,"priceAfterDiscount":3.6},{"qtyBreakpoint":100,"priceAfterDiscount":3.5},{"qtyBreakpoi |
| 4-person-72hrs-essential-backpack-emergency-survival-kit-black | description | Spec table ghi kit cho 1 người, 1 ba lô, 23 món, 6.8lb trong khi tiêu đề và mô tả là kit 4 người, 2 ba lô | "No. of Backpacks":"1","No. of people accommodated":"1","Total number of items included":"23" vs No. of Backpacks: 2 |
| 40-person-emergency-cabinet-kit | seo_title | Tên ghi people=40 nhưng seo_title ghi 30 | …72HRS Cabinet School & Workplace Emergency Kit - 30 Person… |
| 72hrs-14-in-1-multitool-with-safety-locking-professional-stainless-steel-multitool-pliers-pocket-knife-bottle-opener-screwdriver-with-nylon-sheath-perfect-for-outing-camping-hunting-hiking | description | Mô tả trống |  |
| 72hrs-200-servings-2000-calories-per-day-emergency-food-supply-survival-food-kit | seo_description | SEO description nói bộ 30 ngày/1 tháng nhưng mô tả và số liệu (200 servings, 28000 kcal, 2000 kcal/ngày) là 2 tuần cho 1 người | 30-Day Emergency Food Supply ... 2,000 calories per day for 1 month vs 2 Weeks Supply for 1 Person |
| 72hrs-deluxe-backpack-emergency-survival-kit | seo_title | SEO title ghi 'Toilet' và '1 Person' trong khi sản phẩm là Backpack kit có biến thể 1-4 người | 72HRS Deluxe Toilet Emergency Survival Kit - 1 Person |
| 72hrs-dog-leash | pricing.bulk_discount | Giá bậc 1 (2.99) khác giá variant (2.95–2.95) | [{"qtyBreakpoint":1,"priceAfterDiscount":2.99},{"qtyBreakpoint":7,"priceAfterDiscount":2.5},{"qtyBreakpoint":25,"priceAfterDiscount":2.25},{"qtyBreakpoint":49,"priceAfterDiscount":2.05},{"qtyBreakpoin |
| 72hrs-dog-leash | pricing.bulk_discount | Giá bulk cao hơn giá bán lẻ | [{"qtyBreakpoint":1,"priceAfterDiscount":2.99},{"qtyBreakpoint":7,"priceAfterDiscount":2.5},{"qtyBreakpoint":25,"priceAfterDiscount":2.25},{"qtyBreakpoint":49,"priceAfterDiscount":2.05},{"qtyBreakpoin |
| 72hrs-freeze-dried-fruit-vegetable-mix-bucket-64-servings-8-varieties-up-to-15-year-shelf-life | seo_description | SEO description nói về Fruit Mix 2-Pack 240 servings, 6 loại trái cây; sản phẩm thực tế là 64 servings, 4 trái cây + 4 rau | Get 240 servings of freeze-dried fruit with the 72HRS Fruit Mix 2-Pack. Six fruit varieties |
| 90-person-essential-kit | description | Mô tả ghi 1200 Calorie rations nhưng danh sách ghi 2400 Calorie | 45 Datrex 1200 Calorie Emergency Food Rations / [45] 2400 Calorie Emergency Food Ration |
| additional-shipping-cost-1 | description | Mô tả trống |  |
| additional-shipping-cost-1 | images | Không có ảnh |  |
| auto-emergency-warning-triangle | key_features | Key features chứa dòng copy từ túi Mylar, không liên quan tam giác cảnh báo | Chemical stability / High tensile strength / Provided long term storage and protection of food |
| balaclava-with-replaceable-air-filter-black-72hrs | pricing.bulk_discount | Giá bậc 1 (24.99) khác giá variant (39.99–39.99) | [{"qtyBreakpoint":1,"priceAfterDiscount":24.99,"bulkPrice":49.99},{"qtyBreakpoint":2,"priceAfterDiscount":24.49,"bulkPrice":48.99},{"qtyBreakpoint":5,"priceAfterDiscount":23.99,"bulkPrice":47.99},{"qt |
| black-nitrile-gloves-all-purpose-gloves-box-of-200-pieces-4-0-mil-72hrs | seo_description | SEO nói 200 găng nhưng title là Case of 10 packs x 100 = 1000 găng | 200 black nitrile gloves (4 mil) / Case of 10 packs x 100 gloves |
| burn-gel-3-5g | description | Features copy từ băng/gạc cầm máu, không phải Burn Gel | Control Bleeding / Non Adherent Pad / Very Absorbant / Ties included for securing pressure dressing |
| classroom-emergency-survival-kit | key_features | Key feature ghi 'Federal Type A First Aid Kit' nhưng mô tả liệt kê CSA Z1220-17 Type 1 Personal First Aid Kit | Includes a Federal Type A First Aid Kit / [1] CSA (Z1220-17) Type 1 Personal First Aid Kit with EVA Case |
| emergency-transport-vehicle-etv-equipment | images | Không có ảnh |  |
| firestarter-flint-and-striker | seo_description | SEO description nói sản phẩm 3-in-1 có compass và whistle, nhưng sản phẩm chỉ là flint rod và striker | The 3-IN-1 Flint Fire Starter, Compass & Whistle is a must have for all your camping |
| flat-fold-n95-mask-pack-of-20 | description | Mô tả trống |  |
| flat-fold-n95-mask-pack-of-20 | images | Không có ảnh |  |
| gauze-pad-4-x-4-12-ply-1-pk-dukal | images | Không có ảnh |  |
| gauze-sponge-3-x-3-12-ply-100-pk-dukal | images | Không có ảnh |  |
| gauze-sponge-4-x-4-12-ply-100-pk-dukal | images | Không có ảnh |  |
| gauze-sponge-4-x-4-12-ply-2-pk-dukal | images | Không có ảnh |  |
| medivex-kn95-5-layer-face-masks-black-20-pack | seo_description | SEO description nói mỗi hộp 50 mask, trong khi sản phẩm là 20 pack. | Each box contains 50 disposable masks |
| medivex-kn95-5-layer-face-masks-white-20-pack | seo_description | SEO description nói mỗi hộp 50 mask, trong khi sản phẩm là 20 pack. | Each box contains 50 disposable masks |
| mepitac-soft-silicone-tape-2cm-x-3m-copy | seo_description | Sản phẩm là Lily of the Desert Aloe Vera Gel nhưng SEO description nói về Mepitac silicone tape (handle cũng là mepitac); giá $0.00. | TITLE: Lily of the Desert, Aloe Vera Gel, Inner Fillet, 32lf oz / SEO: Mepitac Soft Silicone Scar Tape 2cm x 3m |
| newfoundland-labrador-1-first-aid-kit-ready-first-aid | seo_title | SEO nói về BC Basic WorkSafeBC kit trong khi sản phẩm là Newfoundland & Labrador #1 First Aid Kit. | SEO_TITLE: BC Basic WorkSafeBC First Aid Kit |
| newfoundland-labrador-2-first-aid-kit-ready-first-aid | seo_title | SEO nói về BC Basic WorkSafeBC kit trong khi sản phẩm là Newfoundland & Labrador #2 First Aid Kit. | SEO_TITLE: BC Basic WorkSafeBC First Aid Kit |
| newfoundland-labrador-first-aid-room-ready-first-aid | seo_title | SEO nói về BC Basic WorkSafeBC kit, không phải Newfoundland & Labrador First Aid Room. | SEO_TITLE: BC Basic WorkSafeBC First Aid Kit |
| newfoundland-labrador-first-aid-room-ready-first-aid-without-stretcher-and-treatment-chair | seo_title | SEO nói về BC Basic WorkSafeBC kit, không phải Newfoundland & Labrador First Aid Room. | SEO_TITLE: BC Basic WorkSafeBC First Aid Kit |
| nitrile-glove-3-5g-blue-size-m | title | Tiêu đề bán Box of 100 nhưng mô tả/included chỉ 1 đôi (2 chiếc); tiêu đề cũng không nêu size. | Title: Box Of 100 Pieces / Features: 2 Pieces (1 Pair) / [1 Pair] Nitrile Glove, Blue, Size M |
| nitrile-glove-3-5g-blue-size-s | title | Tiêu đề bán Box of 100 nhưng mô tả/included chỉ 1 đôi (2 chiếc); tiêu đề cũng không nêu size. | Title: Box Of 100 Pieces / Features: 2 Pieces (1 Pair) / [1 Pair] Nitrile Glove, Blue, Size S |
| ollie-aerobox-clear-plastic-drop-front-stackable-shoe-box-organizer-large-clear-copy | description | Mô tả trống |  |
| ollie-aerobox-clear-plastic-drop-front-stackable-shoe-box-organizer-xx-large-black-1 | description | Mô tả trống |  |
| s-o-s-emergency-drinking-water-125ml-military-water | seo_description | SEO nói hạn dùng 5 năm nhưng description ghi 4 năm; còn ghi 'Manufactured March 2018' (lỗi thời) | SEO: Military Water 5-year Shelf Life / DESC: 4-year Shelf Life ... Manufactured March 2018 |
| s-o-s-emergency-drinking-water-by-the-case-64-packs-military-water | seo_description | SEO nói 5 năm nhưng description ghi 4 năm; ngày sản xuất March 2018 lỗi thời | SEO: ...(64 Packs) - Military Water with 5-year Shelf Life / DESC: 4 year Shelf Life ... Manufactured March 2018 |
| safety-vest-with-reflective-strip-xxl-blue | seo_description | SEO nói áo vest màu Yellow trong khi title/sản phẩm là Blue | The Yellow Safety Vest with Reflective Strip increases visibility |
| saline-0-9-500ml-case-of-16 | description | Title là case 16 chai nhưng mô tả ghi single 500 ml bottle; giá $0.00 | TITLE: Saline 0.9% 500ml - (Case of 16) / Single 500 ml bottle of solution |
| techincal-safety-bc-level-1-worksafebc-first-aid-kit-ready-first-aid-3-cotton-blanket-and-duffle-bag | description | Mô tả trống |  |
| test-product | pricing.bulk_discount | Giá bậc 1 (10.99) khác giá variant (15.0–15.0) | [{"qtyBreakpoint":1,"priceAfterDiscount":10.99},{"qtyBreakpoint":11,"priceAfterDiscount":10.79},{"qtyBreakpoint":21,"priceAfterDiscount":10.59},{"qtyBreakpoint":51,"priceAfterDiscount":10.39}] |
| tow-rope-tows-up-to-2600-lbs | key_features | Tải trọng kéo mâu thuẫn: key feature 1700 lbs, title/description 2600 lbs | Can tow up to 1700lbs / TITLE: Tow Rope- Tows Up to 2600 Lbs / Can tow up to 1180kg (2600lbs) |
| upgrade | description | Mô tả trống |  |
| upgrade | images | Không có ảnh |  |
| zippo-65826-butane-lighter-insert-single-torch-chrome | seo_description | SEO, key features và description nói về Flint Fire Starter/compass/whistle, không phải Zippo butane lighter insert trong title | TITLE: Zippo 65826 Butane Lighter Insert / SEO: The 3-IN-1 Flint Fire Starter, Compass & Whistle ... / Flint Rod & Striker Bar |
