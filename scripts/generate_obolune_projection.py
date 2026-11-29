#!/usr/bin/env python3
"""Generate the read-only Obolune catalog projection.

Reads templates/catalog.json (the single source of truth) and the strict-v1
template documents it references, then emits a deterministic, machine-readable
projection at projections/obolune/catalog-v1.json.

The projection is read-only derived data: it duplicates no authority and
invents no compatibility. Regenerate it after every catalog change with:

    python scripts/generate_obolune_projection.py
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CATALOG = REPO / "templates" / "catalog.json"
OUTPUT = REPO / "projections" / "obolune" / "catalog-v1.json"
REPO_URL = "https://github.com/zedarvates/ultod-json-template-registry"
PROJECTION_VERSION = "1.0.0"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_ref(entry: dict) -> str:
    if entry.get("id") and entry.get("version"):
        return f"{entry['id']}@{entry['version']}"
    return f"{entry.get('name', '')}@{entry.get('version', '')}"


def load_dependencies(root: Path, entry: dict) -> list[str]:
    """Dependencies live in strict-v1 template documents, not in the catalog."""
    if entry.get("validation_profile") != "strict-v1":
        return []
    file = entry.get("file")
    if not isinstance(file, str):
        return []
    path = root / file
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    dependencies = document.get("dependencies")
    return list(dependencies) if isinstance(dependencies, list) else []


def build_projection(root: Path) -> dict:
    catalog_bytes = (root / "templates" / "catalog.json").read_bytes()
    catalog = json.loads(catalog_bytes.decode("utf-8"))
    entries_out = []
    for entry in catalog.get("entries", []):
        ref = entry_ref(entry)
        file = entry.get("file", "")
        record = {
            "ref": ref,
            "kind": entry.get("kind"),
            "family": entry.get("family"),
            "slug": entry.get("slug"),
            "version": entry.get("version"),
            "maturity": entry.get("status"),
            "validation_profile": entry.get("validation_profile"),
            "intended_consumers": list(entry.get("intended_consumers") or []),
            "compatibility": list(entry.get("compatibility") or []),
            "dependencies": load_dependencies(root, entry),
            "provenance": entry.get("provenance") or entry.get("source_file"),
            "docs_url": f"{REPO_URL}/blob/main/{file}" if file else None,
            "source": {"file": file, "sha256": entry.get("sha256")},
        }
        entries_out.append(record)
    entries_out.sort(key=lambda item: item["ref"])
    return {
        "projection": "obolune-catalog",
        "projection_version": PROJECTION_VERSION,
        "read_only": True,
        "source_of_truth": {
            "registry": REPO_URL,
            "catalog_file": "templates/catalog.json",
            "catalog_sha256": hashlib.sha256(catalog_bytes).hexdigest(),
            "registry_version": catalog.get("registry_version"),
        },
        "license": "See the repository LICENSE file; the projection inherits it and adds no rights.",
        "notice": (
            "Generated read-only projection. It duplicates no authority and "
            "invents no compatibility: empty compatibility means unproven, "
            "not compatible. The GitHub registry remains the source of truth."
        ),
        "entries": entries_out,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=REPO)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    projection = build_projection(args.root)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(projection, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"wrote {args.output} with {len(projection['entries'])} entries "
        f"(catalog sha256 {projection['source_of_truth']['catalog_sha256'][:16]}...)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
