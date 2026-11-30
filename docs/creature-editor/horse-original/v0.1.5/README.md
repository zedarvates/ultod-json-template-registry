# Cheval brun · 0.1.5

Les sabots présentent une pince inclinée, une couronne plus étroite et des talons abaissés. Le bas du paturon rejoint la nouvelle couronne.

![Cheval brun dans la visionneuse de l’éditeur](preview.png)

![Sabots du cheval brun](feet.png)

[Recette JSON](recipe.json) · [Contrôles dans la visionneuse](validation.json) · [Provenance](provenance.json) · [Fiche précédente](../v0.1.4/README.md) · [Galerie](../../GALERIE.md)

La recette reprend les paramètres de marche de la version précédente et référence la géométrie corrigée du modèle local. La reconstruction de cette variante utilise le générateur équin, le modèle local de base et le script de finition des sabots. Les fichiers JSON de cette fiche documentent la variante. Les captures proviennent de la visionneuse équine et les mesures d’appui portent sur 25 instants par niveau de détail.

## Équipement de la monture

La visionneuse propose une selle de monte ou un bât, une bride avec rênes, deux tailles de bagages, une barde de cuir ou d’acier et des fers. L’export JSON enregistre les variantes par emplacement dans le champ `equipment`.

| Configuration | Recette | Capture |
| --- | --- | --- |
| Selle de monte, bride et rênes | [Monture](riding.json) | [Voir la monture](riding.png) |
| Bât et deux grands sacs latéraux | [Cheval de bât](pack.json) | [Voir les sacs](pack.png) |

Les configurations ont été vérifiées dans la visionneuse locale aux trois niveaux de détail. La réplication réseau et les effets de charge, de protection ou de locomotion restent à intégrer.
