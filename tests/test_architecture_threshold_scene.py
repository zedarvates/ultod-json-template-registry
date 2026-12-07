import base64
import json
import struct
import unittest
from pathlib import Path


SCENE = (Path(__file__).resolve().parents[1] / "assets" / "architecture-editor" /
         "parts" / "editor-selection-v1" / "raccord-v1" / "assemblage.gltf")


class ThresholdSceneTest(unittest.TestCase):
    def test_published_geometry_meets_the_sill(self):
        scene = json.loads(SCENE.read_bytes())
        buffers = []
        for buffer in scene["buffers"]:
            uri = buffer["uri"]
            if uri.startswith("data:"):
                data = base64.b64decode(uri.split(",", 1)[1], validate=True)
            else:
                data = (SCENE.parent / uri).read_bytes()
            self.assertEqual(len(data), buffer["byteLength"])
            buffers.append(data)

        heights = {}
        for node in scene["nodes"]:
            mesh = scene["meshes"][node["mesh"]]
            attr = mesh["primitives"][0]["attributes"]["POSITION"]
            accessor = scene["accessors"][attr]
            self.assertEqual((accessor["componentType"], accessor["type"]), (5126, "VEC3"))
            view = scene["bufferViews"][accessor["bufferView"]]
            offset = view.get("byteOffset", 0) + accessor.get("byteOffset", 0)
            stride = view.get("byteStride", 12)
            data = buffers[view["buffer"]]
            world_y = []
            for index in range(accessor["count"]):
                x, y, z = struct.unpack_from("<3f", data, offset + index * stride)
                if "matrix" in node:
                    m = node["matrix"]
                    height = m[1] * x + m[5] * y + m[9] * z + m[13]
                else:
                    height = node["translation"][1] + node["scale"][1] * y
                world_y.append(height)
            heights[node["name"]] = min(world_y), max(world_y)

        sill = heights["Seuil de pierre"][1]
        for tile in ("sol_dalle_pierre_0", "sol_dalle_pierre_1"):
            self.assertAlmostEqual(sill - heights[tile][1], 0.004, places=5)
        bottom, top = heights["porte_bois_3"]
        self.assertAlmostEqual(bottom, sill, places=5)
        self.assertAlmostEqual(top, heights["Linteau"][0], places=5)
        self.assertAlmostEqual(top, 2.2, places=5)
