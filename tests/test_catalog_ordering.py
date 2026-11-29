"""The catalog must keep a deterministic, delta-friendly entry order.

Entries are sorted by exact reference (id@version, falling back to
name@version for legacy entries without identity). Appending entries out of
order breaks git delta compression: every catalog change would rewrite the
whole 5 MB file. This test fails when the committed order drifts.
"""
from __future__ import annotations

import json
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CATALOG = REPO / "templates" / "catalog.json"


def catalog_key(entry: dict) -> str:
    ref = entry.get("id") or entry.get("name") or ""
    return f"{ref}@{entry.get('version', '')}"


class CatalogOrderingTest(unittest.TestCase):
    def test_entries_are_sorted(self) -> None:
        catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
        entries = catalog["entries"]
        keys = [catalog_key(entry) for entry in entries]
        self.assertEqual(keys, sorted(keys), "catalog entries must stay sorted by ref")

    def test_no_duplicate_files(self) -> None:
        catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
        files = [entry.get("file") for entry in catalog["entries"]]
        self.assertEqual(len(files), len(set(files)), "catalog must list each file once")


if __name__ == "__main__":
    unittest.main()
