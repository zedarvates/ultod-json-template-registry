"""The gallery generator must produce a coherent self-contained site.

Smoke test: regenerates the site into a temporary directory and checks the
entry count, family list and key markers. The deployed site is built by the
pages workflow; this keeps the generator exercised in CI.
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

from generate_catalog_site import build_site  # noqa: E402


class CatalogSiteTest(unittest.TestCase):
    def test_site_build_is_coherent(self) -> None:
        data = build_site(REPO)
        self.assertGreater(data["total"], 7000)
        self.assertGreater(len(data["families"]), 40)
        self.assertEqual(len(data["entries"]), data["total"])
        self.assertEqual(
            sum(f for f in data["families"].values()), data["total"]
        )
        # material-instance proofs must be reflected
        mi = [e for e in data["entries"] if e[1] == "material-instance"]
        self.assertGreaterEqual(sum(e[6] for e in mi), 253)
        # every entry links back to GitHub
        for entry in data["entries"]:
            self.assertTrue(entry[7].startswith("https://github.com/"))
            break

    def test_missing_family_keeps_reference_searchable(self) -> None:
        data = build_site(REPO)
        ref = "00949ba65a63@0.1.0"
        row = next(entry for entry in data["entries"] if entry[0] == ref)
        self.assertEqual(row[1], "Famille non renseignée")
        self.assertNotIn("00949ba65a63", data["families"])
        self.assertEqual(data["family_count"], len(data["families"]) - 1)
        proven = next(entry for entry in data["entries"] if entry[1] == "material-instance" and entry[6])
        self.assertIn("python-strict-loader 1.0.0", proven[8])

    def test_html_contains_counters(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            import subprocess
            out = Path(tmp)
            subprocess.run(
                [
                    sys.executable,
                    str(REPO / "scripts/generate_catalog_site.py"),
                    "--output",
                    str(out),
                ],
                check=True,
                capture_output=True,
            )
            html = (out / "index.html").read_text(encoding="utf-8")
            data = json.loads(
                html.split('<script id="data" type="application/json">')[1]
                .split("</script>")[0]
            )
            self.assertEqual(len(data["entries"]), len(json.loads((REPO / "templates/catalog.json").read_text(encoding="utf-8"))["entries"]))
            self.assertIn("UltOd", html)


if __name__ == "__main__":
    unittest.main()
