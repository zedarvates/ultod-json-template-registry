#!/usr/bin/env python3
"""Typed strict-v1 consumer adapter: python-strict-loader.

A real consumer profile for the registry: it loads strict-v1 template
documents the way a consumer would, and verifies, per template:

1. strict JSON decoding (duplicate keys and non-finite numbers rejected);
2. exact common envelope (contract_version 1.0.0, declarative authority);
3. envelope identity versus the published path (family, slug, version);
4. typed validation of `spec` against the exact family schema (local
   reference closure, no network);
5. the canonical spec checksum;
6. link closure of every dependency against the catalog;
7. the `$schema` reference matches the catalog `schema_file`.

Usage:

    python scripts/verify_strict_consumer.py --families material-instance
    python scripts/verify_strict_consumer.py --json --families cosmetic

Exit code is 0 only when every template in scope passes every check. The
machine-readable report (`--json`) is the evidence input for compatibility
records: it never claims runtime, rendering or gameplay integration.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.template_contract import (  # noqa: E402
    canonical_json_bytes,
    compute_spec_checksum,
    decode_json_bytes,
    load_schema_store,
    validate_envelope_identity,
    validate_with_schema,
)
from scripts.registry_catalog import build_catalog_index, exact_ref  # noqa: E402

from jsonschema import Draft202012Validator  # noqa: E402

CONSUMER_NAME = "python-strict-loader"


def verify_template(root: Path, entry: dict, catalog_index) -> list[str]:
    errors: list[str] = []
    file = entry.get("file")
    path = root / file
    document = decode_json_bytes(path.read_bytes())

    if document.get("contract_version") != "1.0.0":
        errors.append("contract_version must be 1.0.0")
    if document.get("authority") != "declarative":
        errors.append("authority must be declarative")

    errors.extend(validate_envelope_identity(file, document))

    schema_file = entry.get("schema_file")
    errors.extend(validate_with_schema(root, schema_file, document))

    computed = compute_spec_checksum(document.get("spec"))
    if document.get("spec_checksum") != computed:
        errors.append("spec checksum mismatch")

    for dependency in document.get("dependencies", []):
        if dependency not in catalog_index.by_ref:
            errors.append(f"missing dependency {dependency}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--families", nargs="+", required=True)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()

    root = args.root
    catalog = decode_json_bytes((root / "templates/catalog.json").read_bytes())
    index, index_errors = build_catalog_index(catalog)
    if index_errors:
        print(json.dumps({"consumer": CONSUMER_NAME, "catalog_errors": index_errors}))
        return 2

    strict_entries = [
        entry
        for entry in catalog.get("entries", [])
        if entry.get("validation_profile") == "strict-v1"
        and entry.get("family") in args.families
    ]
    strict_entries.sort(key=lambda entry: entry.get("file", ""))
    if args.limit:
        strict_entries = strict_entries[: args.limit]

    failures = {}
    verified_refs = []
    for entry in strict_entries:
        ref = exact_ref(entry)
        errors = verify_template(root, entry, index)
        if errors:
            failures[ref] = errors
        else:
            verified_refs.append(ref)

    report = {
        "consumer": CONSUMER_NAME,
        "consumer_version": "1.0.0",
        "profile": "typed data validation only: envelope, schema, checksum, link closure",
        "families": args.families,
        "checked": len(strict_entries),
        "verified": len(verified_refs),
        "failed": len(failures),
        "verified_refs": verified_refs,
        "failures": failures,
        "limitations": [
            "no runtime, rendering, collision or gameplay integration is claimed",
            "schemas resolve locally; no network access is performed",
        ],
    }
    if args.as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(
            f"{CONSUMER_NAME}: checked {report['checked']}, verified "
            f"{report['verified']}, failed {report['failed']} "
            f"(families: {', '.join(args.families)})"
        )
        for ref, errors in list(failures.items())[:10]:
            print(f"  FAIL {ref}: {'; '.join(errors)}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
