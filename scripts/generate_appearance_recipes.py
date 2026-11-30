"""Publish appearance editions of versioned visual sources without altering their contracts."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import subprocess
from build_registry import _hash_variants
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
FAMILIES = {
    "items", "masterpieces", "recipe", "recipes", "cosmetic",
    "creatures", "monsters", "mount", "bosses", "npcs", "xeno-editor",
    "houses", "architecture-editor",
}
# Linear RGB multipliers preserve authored detail on the selected material.
PROFILES = {
    "metal": {"bronze": [1.16, .83, .58], "acier-bleui": [.72, .88, 1.14]},
    "fabric": {"indigo": [.54, .65, 1.25], "mousse": [.68, 1.13, .71]},
    "leather": {"acajou": [1.21, .74, .60], "ardoise": [.68, .82, .96]},
    "plumage": {"cuivre": [1.22, .89, .70], "argent": [.82, .96, 1.13]},
    "scales": {"jade": [.62, 1.18, .78], "ambre": [1.26, .91, .56]},
    "stone": {"ocre": [1.19, .93, .67], "schiste": [.74, .85, .99]},
    "organic": {"fauve": [1.19, .91, .70], "cendre": [.82, .91, 1.04]},
    "object": {"ambre": [1.18, .91, .72], "acier": [.75, .90, 1.12]},
}


def encoded(obj):
    return (json.dumps(obj, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n").encode()


def profile(family, slug, data):
    spec = data.get("spec", data)
    words = set(slug.replace("_", "-").split("-"))
    for key in ("category", "item_type", "item_kind", "subtype", "profession_tag"):
        value = spec.get(key)
        if isinstance(value, str):
            words.update(value.lower().replace("_", "-").split("-"))
    for name, tokens in (
        ("leather", "leather cuir saddle bag saddlebags"),
        ("fabric", "cloth robe silk cape tunic tailoring linen"),
        ("metal", "iron steel bronze sword dagger armor shield blade blacksmithing"),
        ("plumage", "raven griffon raptor bird owl eagle corbeau"),
        ("scales", "serpent snake dragon crocodile mantis scorpion beetle crab"),
        ("stone", "golem stone masonry"),
    ):
        if words.intersection(tokens.split()):
            return name
    if family in {"houses", "architecture-editor"}:
        return "stone"
    if family in {"creature-editor", "xeno-editor", "creatures", "mount", "monsters", "bosses", "npcs"}:
        return "organic"
    return "object"


def published_files(root):
    """Read the committed bytes so checkout line endings cannot change public hashes."""
    names = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", "HEAD", "templates", "assets", "docs/creature-editor"],
        cwd=root,
    ).decode().splitlines()
    paths = [name for name in names if name.endswith(".json") and (
        name == "templates/catalog.json"
        or (name.endswith("/template.json") and name.split("/")[1] in FAMILIES)
        or name.startswith(("docs/creature-editor/", "assets/xeno-editor/", "assets/architecture-editor/"))
    )]
    batch = subprocess.check_output(
        ["git", "cat-file", "--batch"], cwd=root,
        input="".join(f"HEAD:{name}\n" for name in paths).encode(),
    )
    files = {}
    offset = 0
    for name in paths:
        end = batch.index(b"\n", offset)
        size = int(batch[offset:end].split()[-1])
        files[Path(name)] = batch[end + 1:end + 1 + size]
        offset = end + 2 + size
    return files


def inputs(files):
    sources = {}
    for entry in json.loads(files[Path("templates/catalog.json")])["entries"]:
        rel = Path(entry["file"])
        if len(rel.parts) != 5 or rel.parts[1] not in FAMILIES or rel.name != "template.json":
            continue
        _, family, slug, _, _ = rel.parts
        raw = files[rel]
        if entry["sha256"] not in _hash_variants(raw):
            raise ValueError(f"catalog checksum mismatch for {rel}")
        sources[rel] = family, slug
        if family in {"architecture-editor", "xeno-editor"}:
            spec = json.loads(raw).get("spec", {})
            key = "recipe" if family == "architecture-editor" else "source_recipe"
            if spec.get(key + "_file"):
                asset = Path(spec[key + "_file"])
                if asset.is_absolute() or ".." in asset.parts or asset.parts[:2] != ("assets", family):
                    raise ValueError(f"unexpected recipe path in {rel}")
                if spec[key + "_sha256"] not in _hash_variants(files[asset]):
                    raise ValueError(f"recipe checksum mismatch for {asset}")
                sources[asset] = family, slug
    for rel, raw in files.items():
        if rel.parts[:2] != ("docs", "creature-editor"):
            continue
        if rel.name in {"recipe.json", "editor-project.json"} or rel.name.endswith(".recipe.json"):
            sources[rel] = "creature-editor", rel.parts[2]
        elif "horse-original" in rel.parts:
            obj = json.loads(raw)
            if isinstance(obj, dict) and obj.get("schema") == "uo.horse-project/v1":
                sources[rel] = "creature-editor", "horse-original"
    return sources


def appearance(family, slug, source):
    if source.get("skin_variants"):
        # This is already an editable horse export. Preserve its selected coat,
        # mane, tack and revision, including pre-tint palette generations.
        return {"hue_degrees": 0, "target": "dominant_material", **{k: source[k] for k in ("skin_variant", "skin_variants", "coat_tint", "mane_tint") if k in source}}
    selected = profile(family, slug, source)
    colors = {"original": [1, 1, 1], **PROFILES[selected]}
    return {
        "skin_variant": "original",
        "skin_variants": {k: {"dominant_rgb_multiplier": v} for k, v in colors.items()},
        "hue_degrees": 0,
        "target": "dominant_material",
    }


def generate(root, output):
    output.mkdir(parents=True, exist_ok=True)
    files = published_files(root)
    rows = []
    archive = output / "appearance-recipes-v1.zip"
    def add(bundle, name, obj):
        raw = encoded(obj)
        f = output / name
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(raw)
        info = ZipInfo(name)
        info.create_system = 3
        info.external_attr = 0o100644 << 16
        info.compress_type = ZIP_DEFLATED
        bundle.writestr(info, raw)

    with ZipFile(archive, "w") as bundle:
        for rel, (family, slug) in sorted(inputs(files).items(), key=lambda kv: kv[0].as_posix()):
            raw = files[rel]
            source = json.loads(raw)
            path = rel.as_posix()
            name = "recipes/" + path
            edition = {
                "schema": "uo.appearance-recipe/v1",
                "source_path": path, "source_sha256": hashlib.sha256(raw).hexdigest(),
                "source_recipe": source, "appearance": appearance(family, slug, source),
            }
            add(bundle, name, edition)
            rows.append({"family": family, "source": path, "file": name})
        add(bundle, "index.json", {"schema": "uo.appearance-index/v1", "entries": rows})
    return Counter(row["family"] for row in rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    counts = generate(args.root, args.output)
    print(dict(sorted(counts.items())), "total", sum(counts.values()))
