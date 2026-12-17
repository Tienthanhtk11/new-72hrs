# How the Shopify product page really works on 72hours.ca

Read on 17 December 2026 from the live Admin (Codex CLI, signed-in Chrome, read-only) and checked against the Admin GraphQL API (read-only). Nothing was saved or changed in the store. Stock numbers are a snapshot of that day.

Mock built from these facts: [admin-product-v6-en.html](mockup/admin-product-v6-en.html).

## 1. Each option combination is its own variant

Shopify stores one variant per combination of option values. Selecting a size opens that size's own price, stock, SKU, barcode, image, shipping and metafields. Editing one size does not change the others.

Clearest example: 72HRS Fire Blanket (`7298233040992`), option "Choose Size".

| Field | Medium | Large | X Large | XX Large |
|---|---|---|---|---|
| Variant ID | 41587791429728 | 41587791462496 | 41587791495264 | 41587791528032 |
| Price | $13.25 | $21.99 | $35.99 | $53.99 |
| Available | -75 | 194 | 0 | 4,990 |
| Committed | 0 | 1 | 0 | 0 |
| SKU | EMS-033 | EMS-034 | EMS-035 | EMS-036 |
| Barcode | 670830117928 | 670830117935 | 670830119335 | 670830119342 |
| Sell when out of stock | Off | Off | Off | On |
| Image | own | own | own | own |

Black Nitrile Gloves 4 mil (`7539496976480`), option "Size": all four sizes sell for $7.39 (compare-at $9.29), but they are still four records.

| Size | SKU | Available | Committed |
|---|---|---|---|
| Small | FAS-195 | -97 | 0 |
| Medium | FAS-196 | -204 | 8 |
| Large | FAS-197 | -274 | 9 |
| Extra Large | FAS-198 | -173 | 12 |

72HRS Deluxe Backpack (`7297776746592`) has two options, color and number of people, so it has eight records. The 2 Person kit (`115086876`) has no options: one record, shown directly on the product page.

## 2. Product page order

**Main column:** Media, Product title, Description, Variants, Purchase options, Product metafields, Search engine listing, Blocks.

**Without options:** the Variants card shows "Add options like size and color", then Price, Inventory and Shipping inline. A Variant metafields card follows Product metafields.

**Right column:** Status and publishing, Category / Type / Vendor / Theme template, Collections, Tags, Sales past 90 days.

## 3. Variants card

- Options sit on top as pills with their values. Selecting a pill edits that option.
- **Details view:** variant list on the left, the selected variant's record on the right, inside the same card. Only `variantId` in the address changes. No separate variant page was seen.
- **Table view:** Variant (SKU under the name), Price, Available, Channels, Catalogs.
- With two options, the list is grouped by the first one. "Group by" can change this to the other option or to None. In the details view, a group header shows its variant count. In the table view, the Price column shows "Mixed" when prices in a group differ.
- Price and available quantity can be edited directly in the table, one variant at a time.
- Each variant has its own checkbox, as do the groups and the whole list.

The variant record, in order:

1. Image, name, channels, catalogs
2. **Price:** Price, Compare-at, Cost per item, Unit price, Charge tax, Tax code
3. **Inventory in 8063 North Fraser Way:** Track quantity, Available, Committed, SKU, Barcodes, Sell when out of stock
4. **Shipping:** Physical product, Product weight, Packed dimensions, Package, Origin, HS Code
5. **Purchase options**
6. **Blocks**
7. **Variant metafields:** Google: Age Group, Google: Condition, Google: Gender, Google: MPN. All empty on the variants checked.

## 4. Product metafields shown on the page

The same 24 fields, in the same order, on all four products: Shelf life (years), Best before (optional), Production date (Made in), Bulk Discount, Overview Video, Multiple Size, Choose Button, Multiple Choice Button, Emergency Kit Multiple Choices, Okendo Reviews Average Rating, Colour, Overview title, Overview text, Overview image, Overview image mobile, People, features imgtxt image1, features imgtxt text2, features imgtxt text1, features imgtxt text, features imgtxt image, features image mobile, features image, Disclosures.

None of the options read on these products is linked to a metafield.

On the gloves, Choose Button points to an entry titled "Choose Size" that links two separate products: "100 Pieces" (this one) and "Case of 10" (`7539489767520`). Pack size is therefore not an option of this product today.

## 5. Bulk pricing is per product today

- `pricing.bulk_discount` is a product metafield. In our crawl, all 204 products that use it store it on the product, and none of the values names a variant.
- The Bulk pricing block (Trio app) also works per product: an on/off switch, tiers, and "Edit tiers in Trio".
- When variant prices differ, the block says the tiers use percentages only, with the same % for each variant.
- A variant-level field, `app--351608602625--bulk-pricing.bulk_pricing_table`, is defined but was empty on the gloves.

**Decision, 17 December 2026:** bulk prices stay per product, as in the store today. All sizes share one tier table. This replaces the part of the 15 December 2026 decision that set tiers per variant. Quantity is still counted separately for each size, as decided on 15 December 2026 and confirmed on 17 December 2026: 6 boxes of Small and 5 of Medium do not reach the 11+ tier.

**Likely data error to check.** The Fire Blanket holds one list of fixed bulk prices starting at $53.99, the XX Large price, while the other sizes sell for $13.25 to $35.99. Its Trio block is off. Which of the two the storefront uses was not checked.

## 6. What v6 adds to the real page

Five rows at the end of Product metafields, each marked "New": Breadcrumb level 1, Breadcrumb level 2, Tag - Message, Product banner, Custom filter. They do not exist in the store yet. The gloves' breadcrumb comes from our proposal list, the kit's from its current `bc-` tag. The rest is empty.

## 7. Not verified

- The small edit popups in v6 (for example after selecting "+ Compare-at" or an option pill) are our stand-in. Their real look was not captured.
- Buttons that lead to another Shopify screen only show a message.
- The subscription discounts in the gloves' Bulk pricing block (−14.88% and −16.24%) come from the stored data. The block was only captured on "Buy once (one-time)".
- Selecting variants in v6 only ticks them. Shopify's bulk actions for a selection were not captured.
- The order of the 2 Person kit's and backpack's collections is partly inferred.
- Left out: the Sidekick bar, the sales figures, media reordering and deleting, some description toolbar buttons, "View file" on file fields, and the Bulk pricing header actions.
