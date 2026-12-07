"""Generate the documentary creature gallery without changing registry templates."""
from html import escape
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'docs/creature-editor'


def catalog_creatures(root=ROOT):
    """Use one publication per catalog ref and a separate preview for each version."""
    catalog = json.loads((root / 'templates/catalog.json').read_bytes())
    archives = json.loads((root / 'docs/creature-editor/vignettes/archives.json').read_bytes())
    rows = []
    for entry in catalog['entries']:
        if entry.get('family') != 'xeno-editor':
            continue
        file = entry['file']
        spec = json.loads((root / file).read_bytes())['spec']
        ref = f"{entry['id']}@{entry['version']}"
        archive = archives.get(ref, {})
        image = archive.get('image', spec['preview_file'])
        if not (root / image).is_file():
            raise ValueError(f'Capture absente pour {ref}: {image}')
        rows.append(dict(slug=entry['slug'], version=entry['version'], name=spec['display_name'],
                         file=file, genome=spec['genome_file'], image=image,
                         import_error=archive.get('import_error')))
    rows.sort(key=lambda r: (r['slug'], tuple(map(int, r['version'].split('.')))), reverse=True)
    return rows


def editions(rows):
    latest = {}
    archived = []
    for row in rows:
        if row['slug'] in latest:
            archived.append(row)
        else:
            latest[row['slug']] = row
    return (sorted(latest.values(), key=lambda row: row['name'].casefold()),
            sorted(archived, key=lambda row: row['name'].casefold()))


def render_table(rows, prefix='../../'):
    lines = ['| Capture Xéno | Template et génome |', '| --- | --- |']
    for row in rows:
        name = escape(row['name'])
        fiche = prefix + str(Path(row['file']).with_name('README.md').as_posix())
        image = prefix + row['image']
        visual = (f"[Preuve d’origine]({image})" if row['import_error'] else
                  f'<a href="{image}"><img src="{image}" width="155" alt="{name}"></a>')
        links = f"**[{name}]({fiche})** · {row['version']}"
        if row['import_error']:
            links += f" · {row['import_error']}. [Version courante](GALERIE.md)"
        else:
            links += f" · [Génome]({prefix}{row['genome']})"
        lines.append(f'| {visual} | {links} |')
    return '\n'.join(lines)


def generate():
    current, _ = editions(catalog_creatures())
    return ('# Galerie des templates Xéno\n\n'
            f'{len(current)} créatures et variantes, chacune dans l’éditeur avec la flèche rouge **AVANT**. '
            'Cliquez sur une capture pour la voir en taille réelle.\n\n'
            '[Versions précédentes](VERSIONS.md) · [Revues, animations et captures en jeu](REVUES.md) · '
            '[Skins et teintes](../appearance-recipes/v1/README.md)\n\n' + render_table(current) + '\n')


def family_index(rows):
    lines = ['# Templates de l’éditeur Xéno', '',
             '[Galerie en images](../../docs/creature-editor/GALERIE.md) · '
             '[Versions précédentes](../../docs/creature-editor/VERSIONS.md)', '',
             'Ouvrez la fiche de la variante pour obtenir le génome à importer et ses pièces. '
             'Certaines recettes historiques utilisent aussi la bibliothèque native de Xéno.', '',
             '| Créature | Version | Fichiers |', '| --- | --- | --- |']
    for row in rows:
        directory = f"{row['slug']}/v{row['version']}"
        lines.append(f"| [{row['name']}]({directory}/README.md) | {row['version']} | "
                     f"[Template]({directory}/template.json) · [Génome](../../{row['genome']}) |")
    return '\n'.join(lines) + '\n'


if __name__ == '__main__':
    current, old = editions(catalog_creatures())
    documents = {DOC/'GALERIE.md': generate(),
                 DOC/'VERSIONS.md': '# Versions précédentes des templates Xéno\n\n'
                 '[Galerie des versions courantes](GALERIE.md)\n\n' + render_table(old) + '\n',
                 ROOT/'templates/xeno-editor/README.md': family_index(current)}
    for path, content in documents.items():
        path.write_bytes(content.encode('utf8'))

