# Mammouth laineux et smilodon · v0.1.0

[Réplication des robes et des teintes du mammouth](APPARENCES-MAMMOUTH.md)

[Intégration du mammouth au registre et essai des deux sacoches](INTEGRATION-BAT-2026-12-04.md)

[Essai de persistance du bât avec les régions du 4 décembre](PERSISTANCE-BAT-2026-12-04.md)

[Bestiaire et places de monte](BESTIAIRE.md) · [Résultats détaillés](ESSAIS.md) · [Télécharger les quatre génomes, les recettes, les pièces et les clips](Bestiaire-Xeno-v0.1.0.zip)

Le mammouth porte un tapis de laine et une selle à armature de bois derrière les épaules. Les deux sacoches se détachent séparément. Le smilodon porte un collier de cuir à plaques d’os. Les robes proposées sont Acajou, Givre, Ocre et Schiste. Chaque équipement possède deux palettes (rotation de teinte de 0° ou 75°).

| Robe | Recette | Vue |
|---|---|---|
| Mammouth Acajou | [Recette](recettes/mammouth-acajou.json) · [Génome](genomes/mammouth-acajou.json) | ![mammouth-acajou](images/mammouth-acajou.png) |
| Mammouth Givre | [Recette](recettes/mammouth-givre.json) · [Génome](genomes/mammouth-givre.json) | ![mammouth-givre](images/mammouth-givre.png) |
| Smilodon Ocre | [Recette](recettes/smilodon-ocre.json) · [Génome](genomes/smilodon-ocre.json) | ![smilodon-ocre](images/smilodon-ocre.png) |
| Smilodon Schiste | [Recette](recettes/smilodon-schiste.json) · [Génome](genomes/smilodon-schiste.json) | ![smilodon-schiste](images/smilodon-schiste.png) |

## Portée des essais

Les quatre clips (repos, marche, course et virage) ont été échantillonnés sur 25 poses par clip et export. La hiérarchie et la position des points d’attache des défenses et des sacoches ont été contrôlées dans les GLB. [Mesures](controle-glb.json).

Captures disponibles : 8 dans Xéno, 12 dans Godot et 24 depuis le joueur 2. Les aperçus JPG sont des projections de contrôle des maillages. Les captures des logiciels sont au format PNG.

Le parcours automatisé a utilisé deux clients Godot distincts et le serveur ENet de l’enclos de test. [Observations du joueur 2](joueur2.json).

Godot 4.8 bêta 3 a chargé les huit GLB animés avec leurs matériaux et joué les quatre clips de chacun en mode sans interface. [Mesures d’import](import-godot.json).

La monte et la descente ont aussi été contrôlées sur le banc GameServer à deux connexions TLS. [Résultat](deux-sessions.json).


## Les quatre robes dans Godot

![Les quatre robes dans Godot](robes-godot.jpg)

## Captures par essai

- [godot-mammouth-acajou-anime-hue75.glb](captures/godot-mammouth-acajou-anime-hue75.glb.png)
- [godot-mammouth-acajou-anime.glb](captures/godot-mammouth-acajou-anime.glb.png)
- [godot-mammouth-acajou-xeno.glb](captures/godot-mammouth-acajou-xeno.glb.png)
- [godot-mammouth-givre-anime-hue75.glb](captures/godot-mammouth-givre-anime-hue75.glb.png)
- [godot-mammouth-givre-anime.glb](captures/godot-mammouth-givre-anime.glb.png)
- [godot-mammouth-givre-xeno.glb](captures/godot-mammouth-givre-xeno.glb.png)
- [godot-smilodon-ocre-anime-hue75.glb](captures/godot-smilodon-ocre-anime-hue75.glb.png)
- [godot-smilodon-ocre-anime.glb](captures/godot-smilodon-ocre-anime.glb.png)
- [godot-smilodon-ocre-xeno.glb](captures/godot-smilodon-ocre-xeno.glb.png)
- [godot-smilodon-schiste-anime-hue75.glb](captures/godot-smilodon-schiste-anime-hue75.glb.png)
- [godot-smilodon-schiste-anime.glb](captures/godot-smilodon-schiste-anime.glb.png)
- [godot-smilodon-schiste-xeno.glb](captures/godot-smilodon-schiste-xeno.glb.png)
- [j2-0-bat-vide](captures/j2-0-bat-vide.png)
- [j2-0-collision-charge](captures/j2-0-collision-charge.png)
- [j2-0-course](captures/j2-0-course.png)
- [j2-0-descente](captures/j2-0-descente.png)
- [j2-0-marche](captures/j2-0-marche.png)
- [j2-0-virage](captures/j2-0-virage.png)
- [j2-1-bat-vide](captures/j2-1-bat-vide.png)
- [j2-1-collision-charge](captures/j2-1-collision-charge.png)
- [j2-1-course](captures/j2-1-course.png)
- [j2-1-descente](captures/j2-1-descente.png)
- [j2-1-marche](captures/j2-1-marche.png)
- [j2-1-virage](captures/j2-1-virage.png)
- [j2-2-bat-vide](captures/j2-2-bat-vide.png)
- [j2-2-collision-charge](captures/j2-2-collision-charge.png)
- [j2-2-course](captures/j2-2-course.png)
- [j2-2-descente](captures/j2-2-descente.png)
- [j2-2-marche](captures/j2-2-marche.png)
- [j2-2-virage](captures/j2-2-virage.png)
- [j2-3-bat-vide](captures/j2-3-bat-vide.png)
- [j2-3-collision-charge](captures/j2-3-collision-charge.png)
- [j2-3-course](captures/j2-3-course.png)
- [j2-3-descente](captures/j2-3-descente.png)
- [j2-3-marche](captures/j2-3-marche.png)
- [j2-3-virage](captures/j2-3-virage.png)
- [xeno-mammouth-acajou-h0](captures/xeno-mammouth-acajou-h0.png)
- [xeno-mammouth-acajou-h75](captures/xeno-mammouth-acajou-h75.png)
- [xeno-mammouth-givre-h0](captures/xeno-mammouth-givre-h0.png)
- [xeno-mammouth-givre-h75](captures/xeno-mammouth-givre-h75.png)
- [xeno-smilodon-ocre-h0](captures/xeno-smilodon-ocre-h0.png)
- [xeno-smilodon-ocre-h75](captures/xeno-smilodon-ocre-h75.png)
- [xeno-smilodon-schiste-h0](captures/xeno-smilodon-schiste-h0.png)
- [xeno-smilodon-schiste-h75](captures/xeno-smilodon-schiste-h75.png)
