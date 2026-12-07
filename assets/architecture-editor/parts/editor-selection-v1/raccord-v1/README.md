# Assemblage en pierre avec porte en bois

![Assemblage des deux dalles, du mur et de la porte sur son seuil](apercu.png)

[Scène glTF à ouvrir dans une visionneuse 3D](assemblage.gltf) · [Plan JSON à importer dans l’éditeur sur grille](blueprint.json)

La scène glTF montre le raccord corrigé avec les pièces historiques. Elle référence les tampons de géométrie et les textures de `sol_dalle_pierre.glb`, `mur_pierre.glb` et `porte_bois.glb` dans le dossier parent. Pour l’ouvrir localement, conserver cette arborescence. Les trois pièces du dormant et le seuil sont inclus dans la scène. Les [conditions de réutilisation des pièces](../README.md) s’appliquent.

Le plan JSON utilise les identifiants de l’éditeur. Son rendu dépend des modèles et des règles de placement installés. Il contient deux dalles, un mur, une porte et un élément de toiture requis par le parcours de prévisualisation. La vue glTF isole le raccord au rez-de-chaussée.

## Mesures dans l’éditeur

Les hauteurs sont mesurées depuis la base de l’étage, sur les maillages après placement. Le haut du battant est à 2,20 m dans les quatre essais.

| Dalle et placement | Point haut de la dalle | Bas du battant |
| --- | ---: | ---: |
| GLB historique, placement initial | 15,0 cm | 0 cm |
| GLB historique, placement corrigé en essai local | 5,47 cm | 5,87 cm |
| Dalle métrique de l’éditeur, placement initial | 8,0 cm | 0 cm |
| Dalle métrique de l’éditeur, placement corrigé en essai local | 8,0 cm | 8,0 cm |

Le GLB historique a son épaisseur sur Z. Dans la scène corrigée, une rotation de −90° autour de X remet sa grande face à plat avant le redimensionnement à la grille de 1 m. Un seuil horizontal de 90 × 32 cm dépasse de 4 mm le point haut de cette pierre irrégulière. Le battant rejoint ce seuil. Sur la dalle métrique plane, il rejoint directement le sol fini.

La correction de placement a été essayée dans une instance locale de l’éditeur avec les modèles du raccord. Les contrôles couvrent une porte au nord, une porte à l’ouest desservie par la cellule voisine, un étage supérieur et un autre sol. Dans la scène glTF, cinq mesures réparties sous le battant retrouvent le haut du seuil. Ces mesures portent sur la géométrie statique. Les collisions et le passage d’un personnage restent à vérifier.
