"""The committed Obolune catalog projection must stay in sync with the catalog.

Regenerates the projection in memory from templates/catalog.json and the
strict-v1 template documents, then compares it byte-for-byte with the
committed projections/obolune/catalog-v1.json. Any catalog change must be
followed by `python scripts/generate_obolune_projection.py`.
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

from generate_obolune_projection import build_projection  # noqa: E402

PROJECTION_FILE = REPO / "projections" / "obolune" / "catalog-v1.json"


class OboluneProjectionTest(unittest.TestCase):
    def test_projection_is_fresh(self) -> None:
        self.assertTrue(
            PROJECTION_FILE.is_file(), "projections/obolune/catalog-v1.json is missing"
        )
        committed = PROJECTION_FILE.read_text(encoding="utf-8")
        expected = json.dumps(build_projection(REPO), ensure_ascii=False, indent=2) + "\n"
        self.assertEqual(
            committed,
            expected,
            "projections/obolune/catalog-v1.json is stale; regenerate it with "
            "python scripts/generate_obolune_projection.py",
        )

    def test_projection_shape(self) -> None:
        projection = json.loads(PROJECTION_FILE.read_text(encoding="utf-8"))
        self.assertEqual(projection["projection"], "obolune-catalog")
        self.assertTrue(projection["read_only"])
        self.assertIn("catalog_sha256", projection["source_of_truth"])
        self.assertGreater(len(projection["entries"]), 0)
        record = projection["entries"][0]
        for key in (
            "ref",
            "kind",
            "family",
            "slug",
            "version",
            "maturity",
            "validation_profile",
            "intended_consumers",
            "compatibility",
            "dependencies",
            "provenance",
            "docs_url",
            "source",
        ):
            self.assertIn(key, record)
        self.assertIn("file", record["source"])
        self.assertIn("sha256", record["source"])


if __name__ == "__main__":
    unittest.main()
