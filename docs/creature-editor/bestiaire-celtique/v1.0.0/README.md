# Les gués et les sources

[Bestiaire des huit créatures](Bestiaire.md)

| Créature et robe | Recette et génome | Export articulé | Captures |
|---|---|---|---|
| Grand cerf · Écorce | [Recette](cerf/ecorce/recipe.json) · [Génome](cerf/ecorce/genome.json) · [Catalogue](cerf/ecorce/registration.json) | Archive locale | [Xéno](cerf/ecorce/xeno.png) · [Godot](cerf/ecorce/godot.png) |
| Grand cerf · Aube | [Recette](cerf/aube/recipe.json) · [Génome](cerf/aube/genome.json) · [Catalogue](cerf/aube/registration.json) | Archive locale | [Xéno](cerf/aube/xeno.png) · [Godot](cerf/aube/godot.png) |
| Loutre · Rivière | [Recette](loutre/riviere/recipe.json) · [Génome](loutre/riviere/genome.json) · [Catalogue](loutre/riviere/registration.json) | Archive locale | [Xéno](loutre/riviere/xeno.png) · [Godot](loutre/riviere/godot.png) |
| Loutre · Cuivre | [Recette](loutre/cuivre/recipe.json) · [Génome](loutre/cuivre/genome.json) · [Catalogue](loutre/cuivre/registration.json) | Archive locale | [Xéno](loutre/cuivre/xeno.png) · [Godot](loutre/cuivre/godot.png) |

## Cerf des gués

La ramure s’ouvre vers le haut et vers l’avant. La selle se place derrière le garrot. Écorce porte une robe brune et un tapis vert, Aube une robe plus claire et un tapis bleu. Chaque tapis a sa trame contrastée. La selle et sa sangle forment une pièce, le poitrail à deux brins une autre. Le nœud du cavalier et ces trois pièces accompagnent le thorax. La ramure accompagne la tête.

Le balayage de −65° à +65° par pas de 1° laisse **30,5 cm** de marge horizontale minimale entre les bois et un cylindre de rayon 25 cm représentant le buste en légère flexion avant. La mesure porte sur cette enveloppe et cette amplitude.

## Loutre des sources

Rivière a le dos brun sombre et les joues sable. Cuivre a le dos roux et les joues miel. La fourrure humide porte deux lignes de reflets cuivrés qui apparaissent pendant la mise à l’eau. La nage associe l’ondulation de la queue et du tronc, les poussées des postérieurs et le repli des antérieurs. Les quatre clips comportent 49 poses chacun. Les poses terminales concordent avec les poses initiales du clip suivant.

Le cordon et le bronze constituent une pièce éditable à deux teintes. Elle suit le repère du cou pendant le cycle de nage. Le contrôle de surface trouve **4,85 mm** de jeu minimal échantillonné autour du cou ellipsoïdal. Le déplacement de l’amulette après édition demande un nouveau contrôle.

## Essai à deux joueurs

Le banc local reprend la scène de monte Godot d’Ultimate Odycer. Un serveur ENet et deux clients distincts jouent une séquence automatisée. J1 monte le cerf Écorce, passe entre deux troncs, franchit le gué, rencontre la boîte de collision de J2, tourne de 180° et descend après le retour. Le banc a été exécuté deux fois avec un sens de rotation inversé. Chaque série comprend cinq images du client J2.

![Entre les chênes](multi/j2-arbres.png)

![Dans le gué](multi/j2-gué.png)

![Après le contact avec J2](multi/j2-collision.png)

![Demi-tour achevé](multi/j2-demi-tour.png)

![Après la descente](multi/j2-à-pied.png)

[Mesures du serveur de test](multi/serveur.json) · [Captures confirmées par le client observateur](multi/observer.json)

Le registre Zig du banc autorise la monte avec le profil générique horse_basic. Les collisions portent sur les volumes physiques du banc. Le gué est un passage peu profond matérialisé par de l’eau et des pierres sur un sol plat. La caméra déportée de J2 suit le cerf. Ce parcours couvre deux sessions locales automatisées, la robe Écorce et les deux sens de demi-tour. La réplication sur le serveur de production, la latence Internet, les contacts individuels des andouillers, les courants et la nage en jeu restent à qualifier.

## Édition et provenance

Les génomes et fragments registration.json sont destinés à l’éditeur de créatures Xéno. Les GLB articulés et les pièces de catalogue figurent dans la livraison locale. La galerie conserve les recettes et les captures. Xéno a chargé les génomes, affiché leurs pièces et ouvert les quatre GLB en revue de volume. Godot a chargé les mêmes octets. Les pièces peuvent être déplacées séparément. Chaque recette identifie ses matériaux et couleurs sRGB. Les scripts hues.py de l’archive locale appliquent les couleurs choisies à une copie du GLB.

Le corps du cerf dérive du build 08 du cervidé original Ultimate Odycer. La ramure, le harnachement, les palettes, la loutre et son amulette ont été créés pour ce lot.

[Demi-tour dans l’autre sens, vu par J2](multi/droite/j2-demi-tour.png) · [Mesures du second parcours](multi/droite/serveur.json)

Dans le second parcours, la requête physique de déplacement latéral du volume monté rencontre le chêne Est. Le déplacement longitudinal franchit le passage entre les troncs.

**Transition de la loutre dans Godot**, de gauche à droite, marche, entrée dans l’eau à mi-parcours, nage.

![Loutre Cuivre en transition](loutre/cuivre/transition-godot.png)

[Même séquence, robe Rivière](loutre/riviere/transition-godot.png)
