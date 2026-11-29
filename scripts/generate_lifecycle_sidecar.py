#!/usr/bin/env python3
"""Generate the additive lifecycle sidecar (OBOLUNE-02).

Reads templates/catalog.json plus the curated lifecycle/release-notes-v1.json
input and emits a deterministic sidecar at lifecycle/sidecar-v1.json. The
sidecar is generated data: published template versions stay immutable and
the strict-v1 envelope is never modified. Regenerate with:

    python scripts/generate_lifecycle_sidecar.py
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CATALOG = REPO / "templates" / "catalog.json"
NOTES = REPO / "lifecycle" / "release-notes-v1.json"
OUTPUT = REPO / "lifecycle" / "sidecar-v1.json"
LIFECYCLE_MODEL = "1.0.0"
STAGES = ("draft", "experimental", "stable", "deprecated")


def entry_ref(entry: dict) -> str:
    if entry.get("id") and entry.get("version"):
        return f"{entry['id']}@{entry['version']}"
    return f"{entry.get('name', '')}@{entry.get('version', '')}"


def load_curated(path: Path) -> dict:
    if not path.is_file():
        return {"release_notes_version": "1.0.0", "stage_overrides": {}, "notes": {}}
    curated = json.loads(path.read_text(encoding="utf-8"))
    stage_overrides = curated.get("stage_overrides") or {}
    for ref, stage in stage_overrides.items():
        if stage not in STAGES:
            raise SystemExit(f"invalid stage override for {ref!r}: {stage!r}")
    return curated


def derive_stage(entry: dict, overrides: dict) -> tuple[str, str]:
    ref = entry_ref(entry)
    if ref in overrides:
        return overrides[ref], "curated-override"
    if entry.get("superseded_by"):
        return "deprecated", "supersession"
    return entry.get("status", "experimental"), "catalog-status"


def build_sidecar(root: Path) -> dict:
    catalog_bytes = (root / "templates" / "catalog.json").read_bytes()
    catalog = json.loads(catalog_bytes.decode("utf-8"))
    curated = load_curated(root / "lifecycle" / "release-notes-v1.json")
    overrides = curated.get("stage_overrides") or {}
    notes = curated.get("notes") or {}

    records = []
    for entry in catalog.get("entries", []):
        ref = entry_ref(entry)
        stage, status_source = derive_stage(entry, overrides)
        compatibility = list(entry.get("compatibility") or [])
        record = {
            "ref": ref,
            "kind": entry.get("kind"),
            "stage": stage,
            "status_source": status_source,
            "successor": entry.get("superseded_by"),
            "supersedes": list(entry.get("supersedes") or []),
            "consumer_proof": compatibility,
            "unproven": not compatibility,
            "release_notes": notes.get(ref),
        }
        records.append(record)
    records.sort(key=lambda item: item["ref"])

    return {
        "lifecycle_model": LIFECYCLE_MODEL,
        "read_only": True,
        "stages": list(STAGES),
        "source_of_truth": {
            "catalog_file": "templates/catalog.json",
            "catalog_sha256": hashlib.sha256(catalog_bytes).hexdigest(),
            "curated_input": "lifecycle/release-notes-v1.json",
        },
        "derivation": {
            "stage": (
                "curated override wins; then an entry with superseded_by is "
                "deprecated; otherwise the catalog status applies. stable and "
                "draft are only ever set by the curated input."
            ),
            "consumer_proof": (
                "copied verbatim from the catalog compatibility array; empty "
                "means unproven, never compatible."
            ),
        },
        "notice": (
            "Generated additive sidecar. Published template versions are "
            "immutable; the strict-v1 envelope is never modified. The GitHub "
            "registry remains the source of truth."
        ),
        "records": records,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=REPO)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    sidecar = build_sidecar(args.root)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(sidecar, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    deprecated = sum(1 for r in sidecar["records"] if r["stage"] == "deprecated")
    curated = sum(1 for r in sidecar["records"] if r["status_source"] == "curated-override")
    print(
        f"wrote {args.output} with {len(sidecar['records'])} records "
        f"({deprecated} deprecated, {curated} curated stages)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
