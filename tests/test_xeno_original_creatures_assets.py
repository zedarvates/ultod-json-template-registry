import hashlib
import json
import unittest
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]

SLUGS = (
    'giant-mantis-original',
    'giant-raven-original',
    'griffon-original',
    'horned-oni-original',
)


class OriginalCreaturesAssetsTest(unittest.TestCase):
    def test_catalogued_assets_and_registration(self):
        for version in ("0.1.0", "0.1.1"):
            with self.subTest(version=version):
                self.check_version(version)

    def test_revised_concept_models(self):
        self.check_version("0.1.2")

    def test_oni_face(self):
        self.check_version("0.1.3", ("horned-oni-original",))

    def test_griffon_wings(self):
        self.check_version("0.1.6", ("griffon-original",))

    def test_griffon_tail(self):
        self.check_version("0.1.5", ("griffon-original",))

    def test_griffon_body(self):
        self.check_version("0.1.4", ("griffon-original",))

    def test_griffon_head(self):
        self.check_version("0.1.3", ("griffon-original",))

    def check_version(self, version, slugs=SLUGS):
        catalog = json.loads((ROOT / 'templates/catalog.json').read_text(encoding='utf8'))
        for slug in slugs:
            with self.subTest(slug=slug):
                entries = [x for x in catalog['entries'] if x.get('id') == f'xeno-editor:{slug}' and x.get('version') == version]
                self.assertEqual(len(entries), 1)
                self.assertEqual(entries[0]['schema_file'], 'templates/schemas/xeno-editor/v1.3.0/schema.json')
                spec = json.loads((ROOT / entries[0]['file']).read_text(encoding='utf8'))['spec']
                self.assertEqual(spec['evidence_scope'], 'procedural-build-and-static-render')
                self.assertEqual(spec['review_status'], 'review-only')
                assets = {}
                for name in ('genome', 'source_recipe', 'preview', 'registration'):
                    path = PurePosixPath(spec[name + '_file'])
                    self.assertEqual(path.parts[:2], ('assets', 'xeno-editor'))
                    self.assertNotIn('..', path.parts)
                    assets[name] = (ROOT / path).read_bytes()
                    self.assertEqual(hashlib.sha256(assets[name]).hexdigest(), spec[name + '_sha256'])
                # no godot preview claimed for the procedural scope
                self.assertNotIn('godot_preview_file', spec)
                genome = json.loads(assets['genome'])
                registration = json.loads(assets['registration'])
                self.assertTrue(genome['review_only'])
                self.assertFalse(genome['server_authoritative'])
                self.assertEqual(genome['bestiary_provenance']['recipe_sha256'], spec['source_recipe_sha256'])
                self.assertTrue(assets['preview'].startswith(b'\x89PNG\r\n\x1a\n'))
                by_id = {x['id']: x for x in spec['parts']}
                self.assertEqual(len(by_id), len(spec['parts']))
                self.assertEqual(set(by_id), {x['part_id'] for x in genome['parts']})
                self.assertEqual(set(by_id), {x['id'] for x in registration['assets']})
                for item in registration['assets']:
                    part = by_id[item['id']]
                    path = PurePosixPath(part['file'])
                    self.assertEqual(path.parts[:2], ('assets', 'xeno-editor'))
                    self.assertNotIn('..', path.parts)
                    data = (ROOT / path).read_bytes()
                    self.assertTrue(data.startswith(b'glTF'))
                    self.assertEqual(hashlib.sha256(data).hexdigest(), part['sha256'])
                    self.assertEqual(part['sha256'], item['sha256'])
                    self.assertEqual(item['relative_path'], 'XenoParts/' + item['id'] + '.glb')
                    self.assertGreater(item['triangles'], 0)
                    self.assertEqual(item['bytes'], len(data))
                # honest static build metrics recorded in the release note scope
                self.assertIn('no rig or animation claim', genome['bestiary_provenance']['scope'])


if __name__ == '__main__':
    unittest.main()
