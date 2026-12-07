#!/usr/bin/env python3
"""Generate the static catalog gallery site for GitHub Pages.

Reads the Obolune projection (projections/obolune/catalog-v1.json) and the
lifecycle sidecar (lifecycle/sidecar-v1.json) — both generated, read-only —
and emits a single self-contained index.html (no external dependency, no
network call at runtime). Usage:

    python scripts/generate_catalog_site.py [--output DIR] [--root DIR]

The site is a browsing surface only: every entry links back to the GitHub
source of truth. No compatibility claim is invented here.
"""
from __future__ import annotations

import shutil
from zipfile import ZipFile
import argparse
import json
from pathlib import Path

if __package__:
    from .generate_creature_gallery import catalog_creatures, editions
else:
    from generate_creature_gallery import catalog_creatures, editions

REPO = Path(__file__).resolve().parents[1]

NO_FAMILY = "Famille non renseignée"

HTML = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>UltOd JSON Template Registry — galerie du catalogue</title>
<style>
:root { color-scheme: dark; }
* { box-sizing: border-box; }
body { margin: 0; font: 15px/1.5 system-ui, -apple-system, "Segoe UI", sans-serif;
       background: #0d1117; color: #e6edf3; }
header { padding: 28px 20px 10px; border-bottom: 1px solid #21262d; }
h1 { margin: 0 0 4px; font-size: 22px; }
h1 span { color: #FF7A00; }
.sub { color: #8b949e; font-size: 13px; }
.stats { display: flex; gap: 18px; flex-wrap: wrap; margin: 18px 0 0; padding: 0 20px; }
.stat { background: #161b22; border: 1px solid #21262d; border-radius: 8px;
        padding: 10px 14px; min-width: 120px; }
.stat b { display: block; font-size: 20px; color: #58a6ff; }
.stat small { color: #8b949e; }
.controls { display: flex; gap: 10px; flex-wrap: wrap; padding: 16px 20px 4px; }
input, select { background: #161b22; color: #e6edf3; border: 1px solid #30363d;
                border-radius: 6px; padding: 8px 10px; font-size: 14px; }
input { flex: 1 1 260px; }
table { width: 100%; border-collapse: collapse; margin: 12px 0 0; }
th, td { text-align: left; padding: 7px 10px; border-bottom: 1px solid #21262d; }
th { color: #8b949e; font-weight: 600; font-size: 12px; text-transform: uppercase; }
tr:hover td { background: #161b22; }
a { color: #58a6ff; text-decoration: none; }
a:hover { text-decoration: underline; }
.badge { display: inline-block; padding: 1px 8px; border-radius: 10px; font-size: 12px;
         border: 1px solid #30363d; color: #c9d1d9; }
.b-experimental { color: #d29922; border-color: #d29922; }
.b-stable { color: #3fb950; border-color: #3fb950; }
.b-deprecated { color: #f85149; border-color: #f85149; }
.b-draft { color: #a371f7; border-color: #a371f7; }
.b-proven { color: #3fb950; }
main { padding: 0 20px 40px; }
footer { padding: 18px 20px; color: #8b949e; font-size: 12px; border-top: 1px solid #21262d; }
#more { margin: 16px 0; }
button { background: #21262d; color: #e6edf3; border: 1px solid #30363d; border-radius: 6px;
         padding: 8px 14px; cursor: pointer; }
</style>
</head>
<body>
<header>
  <h1>UltOd <span>JSON Template Registry</span> — galerie</h1>
  <p class="sub">Recherchez une entrée JSON par référence, famille ou version publiée.
  La dernière colonne indique quel consommateur a vérifié les données.</p>
  <a href="https://github.com/zedarvates/ultod-json-template-registry/blob/main/templates/architecture-editor/GALERIE.md">Maisons sur grille</a>
  · <a href="https://github.com/zedarvates/ultod-json-template-registry/blob/main/assets/architecture-editor/architecture-moderne-contemporaine/README.md">Bâtiments modernes hors catalogue</a> ·
  <a href="./xeno/">Galerie des créatures en images</a>
  · <a href="./appearance/">Recettes avec skins et teintes</a>
</header>
<div class="stats" id="stats"></div>
<div class="controls">
  <input id="q" type="search" placeholder="Rechercher un slug, une famille, une référence…">
  <select id="fam"><option value="">Toutes les familles</option></select>
  <select id="stage">
    <option value="">Tous les stades</option>
    <option>experimental</option><option>deprecated</option>
    <option>stable</option><option>draft</option>
  </select>
  <select id="proven">
    <option value="">Preuves : toutes</option>
    <option value="1">Avec preuve</option>
    <option value="0">Non prouvé</option>
  </select>
</div>
<main>
  <table>
    <thead><tr><th>Référence</th><th>Famille</th><th>Version</th>
    <th>Stade</th><th>Profil</th><th>Consommateur vérifié</th></tr></thead>
    <tbody id="rows"></tbody>
  </table>
  <button id="more">Afficher plus</button>
</main>
<footer>Généré par scripts/generate_catalog_site.py — déploiement GitHub Actions.
Voir AGENTS.md et TEMPLATE-SPEC.md pour les règles du registre.</footer>
<script id="data" type="application/json">__DATA__</script>
<script>
const DATA = JSON.parse(document.getElementById('data').textContent);
const families = DATA.families;
document.getElementById('stats').innerHTML = [
  ['__TOTAL__', 'entrées'], ['__FAMCOUNT__', 'familles déclarées'],
  ['__PROVEN__', 'entrées avec preuve'], ['__DEPRECATED__', 'dépréciées']
].map(([v, l]) => `<div class="stat"><b>${v}</b><small>${l}</small></div>`).join('');
const famSel = document.getElementById('fam');
Object.keys(families).sort().forEach(f => {
  const o = document.createElement('option');
  o.value = f; o.textContent = `${f} (${families[f]})`;
  famSel.appendChild(o);
});
const rowsEl = document.getElementById('rows');
const moreBtn = document.getElementById('more');
let shown = 0;
const PAGE = 200;
let filtered = [];
function esc(s) { return s.replace(/&/g,'&amp;').replace(/</g,'&lt;'); }
function apply() {
  const q = document.getElementById('q').value.trim().toLowerCase();
  const fam = famSel.value, stage = document.getElementById('stage').value;
  const proven = document.getElementById('proven').value;
  filtered = DATA.entries.filter(e => {
    if (fam && e[1] !== fam) return false;
    if (stage && e[4] !== stage) return false;
    if (proven !== '' && String(e[6]) !== proven) return false;
    if (q && !(e[0] + ' ' + e[1] + ' ' + (e[2]||'')).toLowerCase().includes(q)) return false;
    return true;
  });
  shown = 0; rowsEl.innerHTML = ''; render();
  moreBtn.style.display = filtered.length > shown ? '' : 'none';
  moreBtn.textContent = `Afficher plus (${filtered.length - Math.min(shown, filtered.length)} restantes)`;
}
function render() {
  const frag = document.createDocumentFragment();
  filtered.slice(shown, shown + PAGE).forEach(e => {
    const tr = document.createElement('tr');
    tr.innerHTML = `<td><a href="${e[7]}" target="_blank" rel="noopener">${esc(e[0])}</a></td>
      <td>${esc(e[1])}</td><td>${esc(e[3])}</td>
      <td><span class="badge b-${e[4]}">${e[4]}</span></td>
      <td>${esc(e[5])}</td>
      <td>${e[6] ? `<span class="b-proven">${esc(e[8])}</span>` : 'Aucune preuve publiée'}</td>`;
    if (e[9]) {
      const link = document.createElement('a'), image = document.createElement('img');
      link.href = e[9]; image.src = e[9]; image.loading = 'lazy'; image.width = 80;
      image.alt = e[2] + ' dans Xéno'; link.appendChild(image);
      tr.cells[0].prepend(link, document.createElement('br'));
    }
    frag.appendChild(tr);
  });
  rowsEl.appendChild(frag);
  shown += PAGE;
  moreBtn.textContent = `Afficher plus (${Math.max(filtered.length - shown, 0)} restantes)`;
  moreBtn.style.display = shown >= filtered.length ? 'none' : '';
}
['q','fam','stage','proven'].forEach(id =>
  document.getElementById(id).addEventListener('input', apply));
moreBtn.addEventListener('click', render);
apply();
</script>
</body>
</html>
"""


def build_site(root: Path) -> dict:
    projection = json.loads(
        (root / "projections/obolune/catalog-v1.json").read_text(encoding="utf-8")
    )
    sidecar = json.loads(
        (root / "lifecycle/sidecar-v1.json").read_text(encoding="utf-8")
    )
    stage_by_ref = {record["ref"]: record for record in sidecar["records"]}

    families: dict[str, int] = {}
    entries = []
    proven = 0
    deprecated = 0
    for entry in projection["entries"]:
        ref = entry["ref"]
        record = stage_by_ref.get(ref)
        stage = record["stage"] if record else entry["maturity"]
        family = entry["family"] or NO_FAMILY
        families[family] = families.get(family, 0) + 1
        has_proof = 1 if entry["compatibility"] else 0
        proven += has_proof
        if stage == "deprecated":
            deprecated += 1
        entries.append(
            [
                ref,
                family,
                entry["slug"] or "",
                entry["version"],
                stage,
                entry["validation_profile"],
                has_proof,
                entry["docs_url"] or "",
                ", ".join(f'{proof["consumer"]} {proof["version"]}' for proof in entry["compatibility"]),
            ]
        )
    return {
        "generated_from": projection["source_of_truth"],
        "total": len(entries),
        "family_count": len(families.keys() - {NO_FAMILY}),
        "families": families,
        "proven": proven,
        "deprecated": deprecated,
        "entries": entries,
    }


def publish_xeno(root: Path, output: Path, rows: list[dict]) -> None:
    from html import escape
    from urllib.parse import quote

    directory = output / 'xeno'
    directory.mkdir(exist_ok=True)
    current, _ = editions(rows)
    for row in rows:
        if not row['import_error']:
            target = directory / xeno_filename(row)
            shutil.copyfile(root / row['image'], target)
    cards = []
    for row in current:
        name = escape(row['name'])
        asset = quote(xeno_filename(row))
        source = 'https://github.com/zedarvates/ultod-json-template-registry/blob/main/'
        fiche = source + str(Path(row['file']).with_name('README.md').as_posix())
        cards.append(f'<article><a href="{asset}"><img loading="lazy" src="{asset}" '
                     f'width="830" height="930" alt="{name} dans Xéno"></a>'
                     f'<h2><a href="{fiche}">{name}</a></h2><p>v{row["version"]} · '
                     f'<a href="{source}{row["genome"]}">Génome</a></p></article>')
    html = ('<!doctype html><html lang="fr"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Galerie des templates Xéno</title><style>'
            '*{box-sizing:border-box}body{margin:0 auto;padding:24px;max-width:1440px;'
            'background:#14171c;color:#ecedef;font:16px/1.45 system-ui}h1{margin:.4em 0}'
            'main{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(210px,100%),1fr));gap:20px}'
            'article{background:#20242c;border-radius:6px;overflow:hidden}img{width:100%;height:auto;display:block}'
            'h2,p{margin:8px 12px}h2{font-size:17px}a{color:#c6dcf3}header{margin-bottom:20px}'
            '</style><header><a href="../index.html">Catalogue</a><h1>Galerie des templates Xéno</h1>'
            f'{len(current)} créatures et variantes</header><main>' + ''.join(cards) + '</main></html>')
    (directory/'index.html').write_bytes(html.encode('utf-8'))


def xeno_filename(row: dict) -> str:
    return f"{row['slug']}-v{row['version']}.png"



def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=REPO)
    parser.add_argument("--output", type=Path, default=REPO / "_site")
    args = parser.parse_args()
    data = build_site(args.root)
    xeno = catalog_creatures(args.root)
    previews = {f"xeno-editor:{r['slug']}@{r['version']}": './xeno/' + xeno_filename(r)
                for r in xeno if not r['import_error']}
    for entry in data['entries']:
        if entry[0] in previews:
            entry.append(previews[entry[0]])
    compact = {
        "families": data["families"],
        "entries": data["entries"],
    }
    html = (
        HTML.replace("__DATA__", json.dumps(compact, ensure_ascii=False, separators=(",", ":")))
        .replace("__TOTAL__", str(data["total"]))
        .replace("__FAMCOUNT__", str(data["family_count"]))
        .replace("__PROVEN__", str(data["proven"]))
        .replace("__DEPRECATED__", str(data["deprecated"]))
    )
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "index.html").write_text(html, encoding="utf-8")
    publish_xeno(args.root, args.output, xeno)
    appearance = args.output / "appearance"
    appearance.mkdir(exist_ok=True)
    edition = args.root / "docs/appearance-recipes/v1"
    archive = appearance / "appearance-recipes-v1.zip"
    shutil.copyfile(edition / archive.name, archive)
    with ZipFile(archive) as bundle:
        bundle.extractall(appearance)
    shutil.copyfile(edition / "viewer.html", appearance / "index.html")
    print(
        f"wrote {args.output / 'index.html'}: {data['total']} entries, "
        f"{data['family_count']} declared families, {data['proven']} proven, {data['deprecated']} deprecated"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
