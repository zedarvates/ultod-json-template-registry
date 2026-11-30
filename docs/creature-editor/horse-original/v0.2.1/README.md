# Cheval · six robes · 0.2.1

![Six robes et trois configurations](preview.png)

| Robe | Nu | Selle et bride | Bât et sacs |
| --- | --- | --- | --- |
| Bai | [Cheval nu](recipe.json) | [Monture](bay-riding.json) | [Cheval de bât](bay-pack.json) |
| Alezan | [Cheval nu](chestnut-bare.json) | [Monture](chestnut-riding.json) | [Cheval de bât](chestnut-pack.json) |
| Noir | [Cheval nu](black-bare.json) | [Monture](black-riding.json) | [Cheval de bât](black-pack.json) |
| Blanc | [Cheval nu](white-bare.json) | [Monture](white-riding.json) | [Cheval de bât](white-pack.json) |
| Gris | [Cheval nu](gray-bare.json) | [Monture](gray-riding.json) | [Cheval de bât](gray-pack.json) |
| Beige | [Cheval nu](beige-bare.json) | [Monture](beige-riding.json) | [Cheval de bât](beige-pack.json) |

## Convention de recette

Le template pilote définit six variantes dans `skin_variants`, indexées par un identifiant stable propre à l’espèce. Le nombre de variantes est configurable. `skin_variant` désigne la variante choisie. Chaque variante du cheval contient le libellé et deux triplets de multiplicateurs RVB linéaires, `coat` pour le pelage et `hair` pour les crins. Pour les robes claires, `neutral_coat` conserve la luminosité des couleurs de sommets tout en retirant la dominante brune avant la recoloration. Un facteur de 1 conserve la couleur du matériau. Les recettes anciennes sans ces champs utilisent leurs couleurs d’origine. Les dix-huit exports référencent le même GLB, le même squelette et les mêmes animations que la v0.2.0.

Les trois choix initiaux du serveur restent bai, alezan et noir. Blanc, gris et beige sont également disponibles dans la visionneuse, les scénarios et les sauvegardes.

La visionneuse accepte aussi `?skin_variant=chestnut`. Un identifiant inconnu revient à la robe par défaut. L’équipement est sélectionné séparément. Pour une autre espèce, définir les zones de matériau et la palette adaptées à son modèle.

## Vérifications locales

Les dix-huit configurations ont été contrôlées à trois niveaux de détail et sur 25 instants de marche, soit 1 350 observations sur sol plat. Les captures montrent les variantes au même cadrage. Le banc de rendu compare neuf chevaux immobiles au niveau intermédiaire, avec une puis six robes, sous Edge headless. Les deux cas utilisent six géométries, quatre textures allouées dans la visionneuse et 54 appels de dessin par image. Les matériaux actifs passent de cinq à quinze. Ces compteurs ne mesurent ni les octets de VRAM ni les performances d’un client MMO en jeu.

[Mesures](validation.json) · [Empreintes](provenance.json) · [Version précédente](../v0.2.0/README.md) · [Galerie](../../GALERIE.md)
