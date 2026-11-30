# Cheval brun · 0.1.9

Les deux jarrets ont été reconstruits entre la jambe et le canon pour adoucir le pli visible au pas. Les yeux suivent le relief de la tête, avec une pupille horizontale et deux bords de paupière. La tête isolée reprend cette géométrie.

Chaque comparaison montre la version 0.1.8 en haut et la version 0.1.9 en bas, au même cadrage.

![Jarrets pendant le pas](hock.png)

![Œil au repos](eye.png)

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

La reconstruction du modèle demande le modèle local de la v0.1.8, la topologie de référence du build 17 et le script de finition du build 19. Les recettes exportées référencent la géométrie par son SHA-256.

[Mesures](validation.json) · [Empreintes](provenance.json) · [Version précédente](../v0.1.8/README.md) · [Galerie](../../GALERIE.md)
