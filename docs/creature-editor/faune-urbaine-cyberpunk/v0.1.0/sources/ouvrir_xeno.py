"""Ouvre Xéno avec les quatre pièces de la collection, sur la boucle locale."""
import argparse
import functools
import http.server
import json
from pathlib import Path
import webbrowser

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("editeur", type=Path, help="Dossier creature-editor contenant index.html")
args = parser.parse_args()
editor = args.editeur.resolve(strict=True)
base = Path(__file__).resolve().parents[1]
catalog = json.loads((editor / "review-parts.json").read_bytes())
routes = {}
for recipe_path in sorted((base / "xeno").glob("*/recipe.json")):
    root = recipe_path.parent
    recipe = json.loads(recipe_path.read_bytes())
    reg = json.loads((root / "registration.json").read_bytes())
    for key in ["parts", "assets"]:
        catalog[key].extend(reg[key])
    catalog["design"]["parts"].update(reg["design"]["parts"])
    asset = reg["assets"][0]
    routes["/creature-editor/assets/characters/" + asset["relative_path"]] = (root / recipe["fichier_glb"]).resolve()
encoded = json.dumps(catalog,ensure_ascii=False).encode("utf-8")

class Files(http.server.SimpleHTTPRequestHandler):
    extensions_map = dict(http.server.SimpleHTTPRequestHandler.extensions_map, **{".mjs":"text/javascript",".glb":"model/gltf-binary"})

    def do_GET(self):
        if self.path.split("?")[0] == "/creature-editor/review-parts.json":
            self.send_response(200)
            self.send_header("Content-Type","application/json")
            self.send_header("Content-Length",str(len(encoded)))
            self.end_headers()
            self.wfile.write(encoded)
        else:
            super().do_GET()

    def translate_path(self, path):
        target = routes.get(path.split("?")[0])
        if target:
            return str(target)
        return super().translate_path(path.removeprefix("/creature-editor"))

with http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Files,directory=str(editor))) as server:
    url = f"http://127.0.0.1:{server.server_port}/creature-editor/index.html"
    print(url)
    print("Dans Xéno, choisissez Importer le .json puis xeno/<variante>/genome.json. Ctrl+C ferme le serveur.")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
