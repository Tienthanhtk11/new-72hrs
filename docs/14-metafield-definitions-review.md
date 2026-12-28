# Metafields for the new theme: old fields first

Updated 2026-12-23. This replaces the earlier list of 47 new definitions, which is withdrawn.

Rule (kriz, 2026-12-23): do not create new metafields unless there is no other way. If an old field cannot do the job, bring kriz the options and a recommendation first.

Counts are products (or collections) with data in the 2026-12-11 crawl, drafts included.

## Result

| Group | Number | New definitions needed |
|---|---|---|
| Covered by an old metafield | 18 | 0 |
| Covered by an existing tag | 7 | 0 |
| No old equivalent, not needed for launch | 18 | 0 |
| Breadcrumb (parent, child) | 2 | 0, see below |
| Product banner (desktop, mobile) | 2 | 0 if option A is chosen |

## Covered by an old metafield

| Proposed field | Old field | Has data |
|---|---|---|
| short_feature_title | `my_fields.brief_title` | 93 |
| short_feature | `my_fields.overview_text` | 229 |
| key_features | `my_fields.key_features` | 1356 |
| specifications | `my_fields.spec_table`, `product.specifications` | 83, 119 |
| whats_included | `my_fields.included_image` | 132 |
| downloads | `custom.download_content_list`, `my_fields.print_spec`, `my_fields.food_specs` | 12, 33, 41 |
| media_blocks | `my_fields.overview_image`, `my_fields.features_image` | 554, 75 |
| overview_video | `my_fields.overview_video` | 82 |
| people_capacity | `people_tag.people` | 79 |
| kit_line | `my_fields.type_of_kit` | 35 |
| provinces | `custom.province` | 74 |
| workplace_size | `custom.size` | 96 |
| thickness_mil | `custom.thickness` | 32 |
| collection banner, banner_mobile | `my_fields.banner`, `my_fields.banner_mobile` | 184, 183 |
| collection icon | `collection.icon` | 25 |
| collection show_subcollections | `displaysubcategories` | 19 |
| collection intro | `description.short`, or the collection description | 2 |

Limit: some old fields hold images of text (included, specs, features). They display, but the text cannot be searched or filtered.

## Covered by an existing tag

hide_bulk_qty (`bulk_qty_hide`), hide_in_listing (`hideproduct`), is_gift (`gift_products_hide`), product_tags (`Ships in…`, `Shelf life…`), available_in_us, certifications, condition.

## No old equivalent, not needed for launch

- Product: supply_days, kit_container, kit_use, servings, calories_total, capacity, bag_style, option_display_text, request_pricing.
- Variant: pack_quantity, filter_lifespan_gal, filtration_rate_gph.
- Collection: parent_collection, breadcrumb_label, collection_type, filter_group, subcollections, faq.

They would only add filters or labels that the current site does not have.

## Breadcrumb: no new field

- The collection level uses the old field `custom.default_breadcrumb_collection` (collection reference). Only 1 product has a value today.
- The parent level is the closest collection above it in the header menu `new-menu-gloves`. If a collection appears twice in the menu, the first place wins.
- Collection pages already work this way on the draft. Product pages show Home and the product name until the field is filled.
- Filling the field is a write to live products. It needs a dry-run list, a backup and kriz's yes first.

## Product banner: kriz decides

- A (recommended): no new field. The product page shows the old banner (`my_fields.banner`, `my_fields.banner_mobile`) of its breadcrumb collection.
- B: two new product fields. Only needed if single products must have their own banner.

## Color filter

The existing filter reads `colour_tag.colour` (84 products). No sync is planned. Ask kriz before any.

## Metaobject definitions

The 7 empty definitions created on 2026-12-23 stay (kriz's decision). The theme does not use them now.
