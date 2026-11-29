#!/usr/bin/env python3
"""Publish compatibility records for a verified strict-v1 family.

Republishes every strict-v1 template of a family as a new patch version with
a compatibility record, without touching the immutable published versions:

- reads templates/<family>/<slug>/v<from>/template.json ;
- writes templates/<family>/<slug>/v<to>/template.json with the same spec
  (identical spec_checksum) and the compatibility array filled ;
- updates templates/catalog.json: new entry with `supersedes`, old entry
  marked `superseded_by`, entries kept sorted by ref.

Usage:

    python scripts/publish_compatibility_proofs.py \
        --family material-instance --from 1.0.0 --to 1.0.1 \
        --consumer python-strict-loader --consumer-version 1.0.0 \
        --verified-at 2026-11-29T10:30:00Z \
        --evidence docs/consumers/python-strict-loader-v1.md
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.template_contract import compute_spec_checksum, decode_json_bytes  # noqa: E402


def catalog_key(entry: dict) -> str:
    ref = entry.get("id") or entry.get("name") or ""
    return f"{ref}@{entry.get('version', '')}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--family", required=True)
    parser.add_argument("--from", dest="from_version", required=True)
    parser.add_argument("--to", dest="to_version", required=True)
    parser.add_argument("--consumer", required=True)
    parser.add_argument("--consumer-version", required=True)
    parser.add_argument("--verified-at", dest="verified_at", required=True)
    parser.add_argument("--evidence", required=True)
    args = parser.parse_args()

    root = args.root
    record = {
        "consumer": args.consumer,
        "version": args.consumer_version,
        "verified_at": args.verified_at,
        "evidence": args.evidence,
    }

    catalog_path = root / "templates/catalog.json"
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    entries = catalog["entries"]

    sources = [
        entry
        for entry in entries
        if entry.get("validation_profile") == "strict-v1"
        and entry.get("family") == args.family
        and entry.get("version") == args.from_version
    ]
    if not sources:
        print(f"no strict-v1 {args.family} v{args.from_version} entries found")
        return 1

    new_entries = []
    for entry in sorted(sources, key=lambda e: e.get("file", "")):
        src_file = entry["file"]
        src_path = root / src_file
        document = decode_json_bytes(src_path.read_bytes())
        if document.get("compatibility"):
            print(f"already proven, skipped: {entry.get('id')}")
            continue
        old_ref = f"{document['id']}@{args.from_version}"
        new_ref = f"{document['id']}@{args.to_version}"

        new_document = dict(document)
        new_document["version"] = args.to_version
        new_document["compatibility"] = [record]

        out_dir = src_path.parent.parent / f"v{args.to_version}"
        out_dir.mkdir(parents=True, exist_ok=True)
        content = (json.dumps(new_document, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        (out_dir / "template.json").write_bytes(content)

        new_file = f"templates/{args.family}/{document['slug']}/v{args.to_version}/template.json"
        new_entry = {
            key: value
            for key, value in entry.items()
            if key not in ("file", "sha256", "version", "compatibility", "superseded_by")
        }
        new_entry.update(
            {
                "version": args.to_version,
                "file": new_file,
                "sha256": hashlib.sha256(content).hexdigest(),
                "compatibility": [record],
                "supersedes": [old_ref],
            }
        )
        new_entries.append(new_entry)
        entry["superseded_by"] = new_ref

    entries.extend(new_entries)
    entries.sort(key=catalog_key)
    catalog_path.write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"published {len(new_entries)} templates {args.family} "
        f"v{args.from_version} -> v{args.to_version} with {args.consumer} proof"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
