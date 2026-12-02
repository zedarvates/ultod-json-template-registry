"""Generate the documentary creature gallery without changing registry templates."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'docs/creature-editor'


def generate():
    data = json.loads((DOC / 'gallery-index.json').read_text(encoding='utf8'))
    rows = data['entries']
    blocks = [
        '# Galerie des créatures originales',
        f"Recettes de l’éditeur, captures réelles et états de revue — mise à jour du {data['updated']}.",
        'Les images montrent des prototypes locaux et les variantes précisées dans chaque fiche. '
        'Les JSON conservent les paramètres et les références de dépendances ; les générateurs, '
        'pièces et modèles disponibles sont précisés dans chaque fiche. Aucun modèle présenté ici '
        'n’est déclaré prêt pour le jeu ni photoréaliste final.',
        '[Index des recettes](README.md) · [Index lisible par les outils](gallery-index.json) · [Skins et teintes](../appearance-recipes/v1/README.md)',
    ]
    for row in rows:
        if 'registry_template' in row:
            template_path = ROOT / row['registry_template']
            spec = json.loads(template_path.read_text(encoding='utf8'))['spec']
            fiche = template_path.with_name('README.md').relative_to(ROOT).as_posix()
            for path in (fiche, spec['preview_file'], spec['source_recipe_file']):
                if not (ROOT / path).is_file():
                    raise ValueError(f'Missing registry dependency: {path}')
            blocks.extend([
                f"## {row['name']}",
                f"![{row['name']} — {row['preview_kind']}](../../{spec['preview_file']})",
                f"[Fiche {row['version'][1:]}](../../{fiche}) · [Recette JSON](../../{spec['source_recipe_file']})",
                row['summary'], row['scope'],
            ])
            continue
        base = f"{row['id']}/{row['version']}"
        preview = row.get('preview_kind')
        required = ['README.md', 'recipe.json'] + (['preview.png'] if preview else [])
        for file in required:
            if not (DOC / base / file).is_file():
                raise ValueError(f'Missing gallery dependency: {base}/{file}')
        blocks.extend([
            f"## {row['name']}",
            *([f"![{row['name']} — {preview}]({base}/preview.png)"] if preview else []),
            f"[Fiche {row['version'][1:]}]({base}/README.md) · [Recette JSON]({base}/recipe.json)"
            + (" · " + row["revalidation_link"] if row.get("revalidation_link") else ""),
            row['summary'], row['scope'],
        ])
        for game_view in row.get('game_captures', []):
            capture = game_view['file']
            if not (DOC / capture).is_file():
                raise ValueError(f'Missing game capture: {capture}')
            blocks.append(f"![{row['name']} — {game_view['caption']}]({capture})")
        if row.get('game_capture'):
            capture = row['game_capture']
            if not (DOC / capture).is_file():
                raise ValueError(f'Missing game capture: {capture}')
            blocks.append(f"![{row['name']} — {row.get('game_caption', 'Capture en jeu')}]({capture})")
    blocks.append('La version statique du [scorpion 0.1.0](scorpion-original/v0.1.0/README.md) '
                  'et le [génome d’araignée déjà catalogué](../../templates/xeno-editor/giant-spider-eight-legs/v0.2.0/README.md) '
                  'restent conservés. L’inventaire et la recréation des autres familles se poursuivent.')
    supplement = (DOC / 'revues-complementaires.md').read_text(encoding='utf8').rstrip()
    return '\n\n'.join(blocks) + '\n\n' + supplement + '\n'


if __name__ == '__main__':
    target = DOC / 'GALERIE.md'
    target.write_bytes(generate().encode('utf8'))
    print(target.relative_to(ROOT).as_posix())
