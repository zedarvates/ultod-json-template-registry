"""The typed consumer adapter must keep passing on the cosmetic family.

Keeps the python-strict-loader profile exercised in CI on a small, cheap
scope. The full material-instance evidence lives in
docs/consumers/python-strict-loader-material-instance-report.json.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from scripts.registry_catalog import build_catalog_index  # noqa: E402
from scripts.template_contract import decode_json_bytes  # noqa: E402
from scripts.verify_strict_consumer import CONSUMER_NAME, verify_template  # noqa: E402


class StrictConsumerTest(unittest.TestCase):
    def test_cosmetic_scope_passes(self) -> None:
        catalog = decode_json_bytes((REPO / "templates/catalog.json").read_bytes())
        index, index_errors = build_catalog_index(catalog)
        self.assertEqual(index_errors, [])
        scope = [
            entry
            for entry in catalog.get("entries", [])
            if entry.get("validation_profile") == "strict-v1"
            and entry.get("family") == "cosmetic"
        ]
        self.assertGreaterEqual(len(scope), 1)
        for entry in scope:
            errors = verify_template(REPO, entry, index)
            self.assertEqual(errors, [], f"{entry.get('id')} failed: {errors}")

    def test_consumer_name_is_stable(self) -> None:
        self.assertEqual(CONSUMER_NAME, "python-strict-loader")


if __name__ == "__main__":
    unittest.main()
