#!/usr/bin/env python3
"""Convert WoO2 Broken Sky UE material-instance JSON exports into
Ultimate Odycer strict-v1 templates (family: material-instance).

Source: Build 3.1 "Converted/BrokenSky/Content/BrokenSky/**/*.json" (MI_* files).
Output: ultod-templates/templates/material-instance/<slug>/v1.0.0/template.json
        + catalog fragment + source mapping.

Follows TEMPLATE-SPEC.md 1.0.0 (strict-v1): common envelope, snake_case spec,
canonical spec checksum, kebab-case slugs, closed family schema.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

SOURCE_ROOT = Path(
    r"E:\WoO2 World of Oldcraft - Broken Sky\WoO2 World of Oldcraft - Broken Sky"
    r"\Build 3.1 - 23 Nov (final)\Converted\BrokenSky\Content\BrokenSky"
)
OUTPUT_ROOT = Path(r"E:\WoO2 World of Oldcraft - Broken Sky\ultod-templates")
FAMILY = "material-instance"
VERSION = "1.0.0"
CONTRACT = "1.0.0"
CONSUMERS = ["llm-pipeline"]
SCHEMA_REL = "../../../schemas/material-instance/v1.0.0/schema.json"

KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SNAKE = re.compile(r"^[a-z0-9]+(?:_[a-z0-9]+)*$")

CATEGORIES = {"Characters": "characters", "Gear": "gear", "Mounts": "mounts", "Environment": "environment"}


def snake_case(name: str) -> str:
    s = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)
    s = s.replace("-", "_").lower()
    s = re.sub(r"_+", "_", s).strip("_")
    return s


def kebab_case(name: str) -> str:
    s = re.sub(r"(.)([A-Z][a-z]+)", r"\1-\2", name)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", s)
    s = s.replace("_", "-").lower()
    s = re.sub(r"-+", "-", s).strip("-")
    return s


def remap(obj: dict, context: str) -> dict:
    out = {}
    for key, value in obj.items():
        new_key = snake_case(key)
        if new_key in out:
            raise ValueError(f"snake_case key collision in {context}: {key!r} -> {new_key!r}")
        out[new_key] = value
    return out


def canonical_json_bytes(value) -> bytes:
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")


def spec_checksum(spec) -> str:
    return f"sha256:{hashlib.sha256(canonical_json_bytes(spec)).hexdigest()}"


def convert_color(c: dict) -> dict:
    return {
        "r": c["R"],
        "g": c["G"],
        "b": c["B"],
        "a": c["A"],
        **({"hex": c["Hex"]} if "Hex" in c else {}),
    }


def build_spec(doc: dict, display_name: str, category: str, subcategory: str, unreal_asset: str) -> dict:
    params = doc["Parameters"]
    props = params["Properties"]
    bpo = remap(props.get("BasePropertyOverrides", {}), "BasePropertyOverrides")
    bpo_out = {}
    bpo_out["opacity_mask_clip_value"] = bpo["opacity_mask_clip_value"]
    bpo_out["usage_flags"] = bpo["usage_flags"]
    if "max_world_position_offset_displacement" in bpo:
        bpo_out["max_world_position_offset_displacement"] = bpo["max_world_position_offset_displacement"]
    if "two_sided" in bpo:
        bpo_out["two_sided"] = bpo["two_sided"]
    if "shading_model" in bpo:
        bpo_out["shading_model"] = bpo["shading_model"]
    if "blend_mode" in bpo:
        bpo_out["blend_mode"] = bpo["blend_mode"]
    if "b_override_usage_flags" in bpo:
        bpo_out["override_usage_flags"] = bpo["b_override_usage_flags"]

    properties: dict = {"base_property_overrides": bpo_out}
    properties["included_in_base_game"] = props["bIncludedInBaseGame"]
    if "PhysMaterial" in props:
        pm = props["PhysMaterial"]
        properties["phys_material"] = {
            "object_name": pm["ObjectName"],
            "object_path": pm["ObjectPath"],
        }
        properties["override_phys_material"] = bool(props.get("bOverridePhysMaterial", False))

    spec = {
        "display_name": display_name,
        "category_tag": category,
        "subcategory_tag": subcategory,
        "unreal_asset": unreal_asset,
        "blend_mode": params["BlendMode"],
        "shading_model": params["ShadingModel"],
        "textures": remap(doc.get("Textures", {}), "Textures"),
        "colors": {k: convert_color(v) for k, v in remap(params.get("Colors", {}), "Colors").items()},
        "scalars": remap(params.get("Scalars", {}), "Scalars"),
        "switches": remap(params.get("Switches", {}), "Switches"),
        "properties": properties,
        "has_top_diffuse": params["HasTopDiffuse"],
        "has_top_normals": params["HasTopNormals"],
        "has_top_specular_masks": params["HasTopSpecularMasks"],
        "has_top_emissive": params["HasTopEmissive"],
        "is_translucent": params["IsTranslucent"],
        "is_null": params["IsNull"],
    }
    # drop empty maps for cleanliness (missing optional values SHOULD be omitted)
    for key in ("textures", "colors", "scalars", "switches"):
        if not spec[key]:
            del spec[key]
    return spec


def main() -> int:
    files = sorted(SOURCE_ROOT.rglob("MI_*.json"))
    if not files:
        print(f"no source files under {SOURCE_ROOT}", file=sys.stderr)
        return 1

    family_dir = OUTPUT_ROOT / "templates" / FAMILY
    if family_dir.exists():
        shutil.rmtree(family_dir)
    family_dir.mkdir(parents=True)

    fragment = []
    sources = []
    slugs = {}

    for src in files:
        rel = src.relative_to(SOURCE_ROOT)
        parts = rel.parts  # e.g. ("Characters", "HumanF", "MI_HumanF.json")
        category_dir = parts[0]
        if category_dir not in CATEGORIES:
            print(f"skip (unknown category): {rel}", file=sys.stderr)
            continue
        category = CATEGORIES[category_dir]
        stem = src.stem  # MI_HumanF
        name = stem[len("MI_"):]
        sub_dir = parts[1:-1]  # ("HumanF",)
        subcategory = "-".join(kebab_case(p) for p in sub_dir)
        slug = f"{category}-{kebab_case(name)}"
        if not KEBAB.fullmatch(slug) or len(slug) > 64:
            print(f"invalid slug: {slug!r} ({rel})", file=sys.stderr)
            return 1
        if slug in slugs:
            print(f"duplicate slug: {slug!r} ({rel} vs {slugs[slug]})", file=sys.stderr)
            return 1
        slugs[slug] = str(rel)

        game_rel = "/".join(parts[:-1])
        unreal_asset = f"/Game/BrokenSky/{game_rel}/{stem}.{stem}"
        display_name = name

        doc = json.loads(src.read_text(encoding="utf-8"))
        spec = build_spec(doc, display_name, category, subcategory, unreal_asset)
        checksum = spec_checksum(spec)

        envelope = {
            "$schema": SCHEMA_REL,
            "contract_version": CONTRACT,
            "id": f"{FAMILY}:{slug}",
            "slug": slug,
            "family": FAMILY,
            "version": VERSION,
            "authority": "declarative",
            "intended_consumers": CONSUMERS,
            "compatibility": [],
            "dependencies": [],
            "spec_checksum": checksum,
            "spec": spec,
        }

        out_path = family_dir / slug / f"v{VERSION}" / "template.json"
        out_path.parent.mkdir(parents=True)
        content = (json.dumps(envelope, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        out_path.write_bytes(content)

        fragment.append(
            {
                "id": f"{FAMILY}:{slug}",
                "slug": slug,
                "family": FAMILY,
                "name": slug,
                "kind": f"{FAMILY}-template",
                "version": VERSION,
                "contract_version": CONTRACT,
                "validation_profile": "strict-v1",
                "status": "experimental",
                "schema_file": f"templates/schemas/{FAMILY}/v{VERSION}/schema.json",
                "file": f"templates/{FAMILY}/{slug}/v{VERSION}/template.json",
                "sha256": hashlib.sha256(content).hexdigest(),
                "spec_checksum": checksum,
                "intended_consumers": CONSUMERS,
                "compatibility": [],
                "source_file": f"brokensky/{'/'.join(parts[:-1])}/{src.name}",
            }
        )
        sources.append(
            {
                "slug": slug,
                "source_file": f"brokensky/{'/'.join(parts[:-1])}/{src.name}",
                "source_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
            }
        )

    fragment.sort(key=lambda e: e["id"])
    sources.sort(key=lambda e: e["slug"])

    frag_path = OUTPUT_ROOT / "catalog-fragment-material-instance.json"
    frag_path.write_text(
        json.dumps(
            {
                "comment": "Append these entries to templates/catalog.json (catalog.entries) when merging this family into the registry.",
                "entries": fragment,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    (OUTPUT_ROOT / "CONVERSION-SOURCES.json").write_text(
        json.dumps(
            {
                "source_build": "Build 3.1 - 23 Nov (final)",
                "source_root": str(SOURCE_ROOT),
                "family": FAMILY,
                "version": VERSION,
                "sources": sources,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    print(f"converted {len(fragment)} material instances -> {family_dir}")
    by_cat = {}
    for e in fragment:
        by_cat.setdefault(e["slug"].split("-")[0], 0)
        by_cat[e["slug"].split("-")[0]] += 1
    print("by category:", by_cat)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
