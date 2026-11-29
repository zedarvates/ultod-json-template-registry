"""The committed lifecycle sidecar must stay in sync with the catalog.

Regenerates lifecycle/sidecar-v1.json in memory from templates/catalog.json
and lifecycle/release-notes-v1.json, then compares byte-for-byte with the
committed artifact. Any catalog change must be followed by
`python scripts/generate_lifecycle_sidecar.py`.
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

from generate_lifecycle_sidecar import build_sidecar, STAGES  # noqa: E402

SIDECAR_FILE = REPO / "lifecycle" / "sidecar-v1.json"


class LifecycleSidecarTest(unittest.TestCase):
    def test_sidecar_is_fresh(self) -> None:
        self.assertTrue(
            SIDECAR_FILE.is_file(), "lifecycle/sidecar-v1.json is missing"
        )
        committed = SIDECAR_FILE.read_text(encoding="utf-8")
        expected = json.dumps(build_sidecar(REPO), ensure_ascii=False, indent=2) + "\n"
        self.assertEqual(
            committed,
            expected,
            "lifecycle/sidecar-v1.json is stale; regenerate it with "
            "python scripts/generate_lifecycle_sidecar.py",
        )

    def test_sidecar_shape(self) -> None:
        sidecar = json.loads(SIDECAR_FILE.read_text(encoding="utf-8"))
        self.assertTrue(sidecar["read_only"])
        self.assertEqual(tuple(sidecar["stages"]), STAGES)
        self.assertIn("catalog_sha256", sidecar["source_of_truth"])
        self.assertGreater(len(sidecar["records"]), 0)
        record = sidecar["records"][0]
        for key in (
            "ref",
            "kind",
            "stage",
            "status_source",
            "successor",
            "supersedes",
            "consumer_proof",
            "unproven",
            "release_notes",
        ):
            self.assertIn(key, record)
        self.assertIn(record["stage"], STAGES)
        self.assertIn(record["status_source"], (
            "catalog-status", "supersession", "curated-override",
        ))

    def test_stage_derivation_rules(self) -> None:
        sidecar = json.loads(SIDECAR_FILE.read_text(encoding="utf-8"))
        for record in sidecar["records"]:
            if record["status_source"] == "supersession":
                self.assertEqual(record["stage"], "deprecated")
                self.assertTrue(record["successor"])
            elif record["status_source"] == "catalog-status":
                self.assertFalse(record["successor"])
            self.assertEqual(record["unproven"], not record["consumer_proof"])


if __name__ == "__main__":
    unittest.main()
