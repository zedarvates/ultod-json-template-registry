# Cheval brun · 0.1.7

La croupe est plus arrondie et le poitrail descend davantage entre les épaules. Les arches de selle et de bât sont abaissées. Les courroies épousent les grands sacs et se ferment sur leurs flancs. Les rênes suivent le mors à une extrémité et le pommeau à l’autre pendant le pas.

Les trois planches se lisent de gauche à droite, de profil, de face puis de trois quarts. La première ligne montre la pose de repos du squelette et la seconde le pas à 0,91 s. Cliquer sur une planche pour l’agrandir.

| Variante | Recette exportée | Équipement visible | Flags |
| --- | --- | --- | --- |
| Cheval nu | [Recette](recipe.json) | Aucun | 0 |
| Monture | [Recette](riding.json) | Selle de monte, bride et rênes | 6 |
| Cheval de bât | [Recette](pack.json) | Bât et deux grands sacs latéraux | 10 |

![Cheval nu](bare.png)

![Monture](riding.png)

![Cheval de bât](pack.png)

## Portée des essais

Les captures proviennent de la visionneuse locale au niveau proche. Pour chacune des trois variantes, 25 instants répartis sur les 7,6 s de marche ont été mesurés à chacun des trois niveaux de détail, soit 225 observations sur sol plat. Le contrôle compare les sommets des semelles en appui à leurs ancrages attendus et les groupes d’équipement visibles aux recettes téléchargées.

Les positions de bits proviennent de l’énumération Zig du serveur. Le test unitaire local couvre l’activation, le remplacement et le retrait. La réplication MMO, le comportement sous charge et les appuis sur terrain irrégulier restent hors de cet essai.

La reconstruction du modèle demande les sources locales de la v0.1.6 et le script de finition du build 17. Les recettes exportées référencent la géométrie par son SHA-256.

[Mesures](validation.json) · [Empreintes](provenance.json) · [Version précédente](../v0.1.6/README.md) · [Galerie](../../GALERIE.md)
