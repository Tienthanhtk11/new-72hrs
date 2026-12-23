"""Turn docs/config/metafield-definitions.json into metafieldDefinitionCreate inputs.

Reads and writes local files only. The inputs are sent to the store separately, after approval.
Usage: python3 scripts/defs/build_definitions.py <metaobject-ids.json> <out.json>
metaobject-ids.json maps metaobject type to its definition gid.
"""
import json
import pathlib
import sys

PLAN = pathlib.Path(__file__).resolve().parents[2] / "docs/config/metafield-definitions.json"
OWNERS = {"VARIANT": "PRODUCTVARIANT"}

# Already on the store with the planned type.
EXISTING = {
    ("PRODUCT", "custom.csa_type"), ("PRODUCT", "pricing.bulk_discount"),
    ("PRODUCT", "custom.additional_discount_text"), ("PRODUCT", "custom.shelf_life_years"),
    ("PRODUCT", "custom.production_date"), ("PRODUCT", "custom.best_before"),
    ("COLLECTION", "custom.request_pricing"),
}
# Decision 2026-12-20: FAQ lives on collections only.
DROPPED = {("PRODUCT", "custom.faq")}
# custom.province exists as a single value with 74 products, and a type cannot change in place.
RENAMED = {("PRODUCT", "custom.province"): "provinces"}
# Decision in mock v6: desktop and mobile banners are picked separately.
ADDED = [
    {"owner": "PRODUCT", "namespace": "custom", "key": k, "type": "metaobject_reference",
     "validations": {"metaobject_definition": "product_banner"}}
    for k in ("product_banner", "product_banner_mobile")
]


def validations(rules, metaobject_ids):
    out = []
    for name, value in rules.items():
        if name == "metaobject_definition":
            out.append({"name": "metaobject_definition_id", "value": metaobject_ids[value]})
        elif name in ("choices", "file_type_options"):
            out.append({"name": name, "value": json.dumps(value)})
        else:
            out.append({"name": name, "value": str(value)})
    return out


def build(plan, metaobject_ids):
    out = []
    for m in plan["metafields"] + ADDED:
        owner = OWNERS.get(m["owner"], m["owner"])
        ident = (owner, f"{m['namespace']}.{m['key']}")
        if ident in EXISTING or ident in DROPPED:
            continue
        key = RENAMED.get(ident, m["key"])
        out.append({
            "ownerType": owner, "namespace": m["namespace"], "key": key,
            "name": key.replace("_", " ").capitalize(), "type": m["type"],
            "validations": validations({k: v for k, v in m["validations"].items() if k != "schema"}, metaobject_ids),
            "access": {"storefront": "PUBLIC_READ"},
        })
    return out


if __name__ == "__main__":
    defs = build(json.loads(PLAN.read_text()), json.loads(pathlib.Path(sys.argv[1]).read_text()))
    idents = [(d["ownerType"], d["namespace"], d["key"]) for d in defs]
    assert len(idents) == len(set(idents)), "duplicate definition"
    pathlib.Path(sys.argv[2]).write_text(json.dumps(defs, indent=2))
    print(len(defs), "definitions")
