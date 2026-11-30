import hashlib
import json
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class PublishedAppearances(unittest.TestCase):
    def test_pack(self):
        with ZipFile(ROOT / 'docs/appearance-recipes/v1/appearance-recipes-v1.zip') as archive:
            entries = json.loads(archive.read('index.json'))['entries']
            self.assertEqual(len(entries), 1634)
            self.assertEqual(len(archive.namelist()), len(entries) + 1)
            self.assertEqual(len({row['source'] for row in entries}), len(entries))
            for row in entries:
                with self.subTest(path=row['source']):
                    recipe = json.loads(archive.read(row['file']))
                    self.assertEqual(recipe['source_path'], row['source'])
                    source = recipe['source_recipe']
                    appearance = recipe['appearance']
                    self.assertIn(appearance['skin_variant'], appearance['skin_variants'])
                    self.assertEqual(appearance['hue_degrees'], 0)
                    if 'skin_variants' in source:
                        self.assertEqual(appearance['skin_variants'], source['skin_variants'])
                    else:
                        variants = appearance['skin_variants'].values()
                        self.assertEqual(len({tuple(v['dominant_rgb_multiplier']) for v in variants}), 3)
                    self.assertEqual(len(bytes.fromhex(recipe['source_sha256'])), hashlib.sha256().digest_size)
