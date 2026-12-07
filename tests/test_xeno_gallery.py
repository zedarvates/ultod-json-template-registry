import hashlib
import json
import re
import unittest

from scripts.generate_creature_gallery import DOC, ROOT, catalog_creatures, editions, generate


class XenoGalleryTest(unittest.TestCase):
    def test_gallery_matches_current_catalog_and_template_cards(self):
        rows = catalog_creatures()
        current, previous = editions(rows)
        self.assertEqual(len(current), len({row['slug'] for row in rows}))
        self.assertEqual(len(current) + len(previous), len(rows))
        self.assertEqual((DOC / 'GALERIE.md').read_text(encoding='utf-8'), generate())
        for row in current:
            with self.subTest(template=row['file']):
                self.assertIsNone(row['import_error'])
                path = ROOT / row['file']
                spec = json.loads(path.read_bytes())['spec']
                self.assertEqual(row['image'], spec['preview_file'])
                image = ROOT / row['image']
                data = image.read_bytes()
                self.assertEqual(hashlib.sha256(data).hexdigest(), spec['preview_sha256'])
                self.assertEqual(data[:8], b'\x89PNG\r\n\x1a\n')
                self.assertEqual([int.from_bytes(data[i:i+4], 'big') for i in (16,20)], [830,930])
                card = path.with_name('README.md').read_text(encoding='utf-8')
                previews = re.findall(r'!\[[^\]]*\]\(([^)]+)\)', card)
                self.assertEqual(len(previews), 1)
                self.assertEqual((path.parent / previews[0]).resolve(), image.resolve())

