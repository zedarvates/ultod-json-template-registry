"""Verify the starter pack's three ordered slots and effect boundaries."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class StarterClasses(unittest.TestCase):
    def test_loadouts(self):
        catalog = json.loads((ROOT / "templates/catalog.json").read_bytes())
        by_ref = {
            entry["id"] + "@" + entry["version"]: entry["file"]
            for entry in catalog["entries"] if entry.get("id")
        }
        seen = set()
        for key in ("warrior", "ranger", "mage", "priest", "rogue", "paladin"):
            ref = f"classes:starter-{key}@1.0.0"
            cls = json.loads((ROOT / by_ref[ref]).read_bytes())
            self.assertEqual(cls["spec"]["id"], "starter_" + key)
            self.assertEqual(len(cls["dependencies"]), 3)
            for slot, link in enumerate(cls["dependencies"]):
                self.assertTrue(link.startswith("spells:starter-"))
                spell = json.loads((ROOT / by_ref[link]).read_bytes())
                self.assertEqual(link, spell["id"] + "@" + spell["version"])
                spec = spell["spec"]
                self.assertNotIn(spec["id"], seen)
                seen.add(spec["id"])
                self.assertLessEqual(spec["hit_time"], spec["duration"])
                self.assertNotEqual(spec["heal_mult"] > 0, spec["damage_mult"] > 0)
                self.assertLessEqual(spec["heal_mult"], 1)
                self.assertLessEqual(spec["damage_mult"], 100)
                self.assertLessEqual(spec["range"], 100)
                if slot == 0:
                    self.assertEqual(spec["mana_cost"], 0)
                    self.assertGreater(spec["damage_mult"], 0)
        self.assertEqual(len(seen), 18)
