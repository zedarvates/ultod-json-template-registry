# Cheval · nuances de pelage et de crins · 0.2.2

Les lignes des planches changent la nuance du pelage. Les colonnes changent celle de la crinière et de la queue. Chaque case correspond à une recette exportée par la visionneuse.

## Blanc

![Variantes de la robe Blanc](white.png)

| Pelage / Crins | Neutre | Ivoire | Perle | Argent |
| --- | --- | --- | --- | --- |
| Neutre | [Neutre](white-neutral-neutral.json) | [Ivoire](white-neutral-ivory.json) | [Perle](white-neutral-pearl.json) | [Argent](white-neutral-silver.json) |
| Ivoire | [Neutre](white-ivory-neutral.json) | [Ivoire](white-ivory-ivory.json) | [Perle](white-ivory-pearl.json) | [Argent](white-ivory-silver.json) |
| Perle | [Neutre](white-pearl-neutral.json) | [Ivoire](white-pearl-ivory.json) | [Perle](white-pearl-pearl.json) | [Argent](white-pearl-silver.json) |

## Gris

![Variantes de la robe Gris](gray.png)

| Pelage / Crins | Neutre | Argent | Ardoise |
| --- | --- | --- | --- |
| Neutre | [Neutre](gray-neutral-neutral.json) | [Argent](gray-neutral-silver.json) | [Ardoise](gray-neutral-slate.json) |
| Argent | [Neutre](gray-silver-neutral.json) | [Argent](gray-silver-silver.json) | [Ardoise](gray-silver-slate.json) |
| Ardoise | [Neutre](gray-slate-neutral.json) | [Argent](gray-slate-silver.json) | [Ardoise](gray-slate-slate.json) |

## Utilisation

Les champs facultatifs `coat_tint` et `mane_tint` complètent `skin_variant`. Une recette ou une sauvegarde ancienne reprend les nuances neutres. Les paramètres de la visionneuse acceptent par exemple `?skin_variant=gray&coat_tint=slate&mane_tint=silver`. Le modèle 3D et les textures sont partagés par toutes les variantes.

Les 21 combinaisons ont été exportées et contrôlées aux trois niveaux de détail dans la visionneuse locale. Le périmètre visuel couvre le cheval nu. Les configurations de monture et de bât figurent dans la [fiche 0.2.1](../v0.2.1/README.md).

[Recette de base](recipe.json) · [Empreintes](provenance.json) · [Galerie](../../GALERIE.md)
