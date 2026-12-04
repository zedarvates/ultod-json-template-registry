# Dragon-serpent des eaux d’encre

Recette de revue 0.1.0 pour Ultimate Odycer.

Dragon de rivière aux longues moustaches, à collier articulé et à nage ondulante.

## Encre

[GLB animé](encre.glb) · [Génome Xéno](encre.genome.json) · [Catalogue des pièces](encre.registration.json)

[Import Godot et déplacement des os sur chaque clip](import-godot-encre.json)

![Xéno · Encre](xeno-encre.png)

![Godot · Encre](godot-encre.png)

## Porcelaine

[GLB animé](porcelaine.glb) · [Génome Xéno](porcelaine.genome.json) · [Catalogue des pièces](porcelaine.registration.json)

[Import Godot et déplacement des os sur chaque clip](import-godot-porcelaine.json)

![Xéno · Porcelaine](xeno-porcelaine.png)

![Godot · Porcelaine](godot-porcelaine.png)

## Reproduction

À partir de la révision Xéno dont le fichier source a l’empreinte inscrite dans [recipe.json](recipe.json), exécuter `python build_dragon.py CHEMIN_CREATURE_EDITOR` puis `python xeno_parts.py`. Les scripts utilisent NumPy, SciPy et trimesh. Dans la recette, chaque champ `hue_degrees` décale la teinte HSV de la pièce correspondante.

Le génome et son fragment de catalogue servent à éditer les pièces en pose de repos. Le GLB de revue conserve le rig et les clips.

Deux robes, équipements éditables et trois animations exportées dans chaque GLB. Les vues Xéno et Godot utilisent les mêmes empreintes SHA-256. Import du génome vérifié avec toutes ses pièces dans le catalogue de revue Xéno.

[Mesures de dégagement sur les poses échantillonnées](clearance.json)

## Rivière de test à deux joueurs

Les deux robes ont nagé dans la rivière de test d’Ultimate Odycer devant deux clients ENet. Les deux clients ont suivi la même trajectoire sur 150 poses. Pour chaque robe, le joueur 2 a observé la nage, deux virages de 90° et le pendentif au repli du cou.

Les mesures portent sur 25 poses par clip. Les matrices des os et la transformation du pendentif proviennent du client observateur. Les mesures et les empreintes des dix images figurent dans le [rapport](riviere/verification.json).

![Joueur 2 · Encre · nage](riviere/encre-nage.png)

![Joueur 2 · Encre · virage gauche](riviere/encre-meandre_gauche.png)

![Joueur 2 · Encre · pendentif au repli gauche](riviere/encre-meandre_gauche-pendentif.png)

![Joueur 2 · Encre · virage droit](riviere/encre-meandre_droit.png)

![Joueur 2 · Encre · pendentif au repli droit](riviere/encre-meandre_droit-pendentif.png)

![Joueur 2 · Porcelaine · nage](riviere/porcelaine-nage.png)

![Joueur 2 · Porcelaine · virage gauche](riviere/porcelaine-meandre_gauche.png)

![Joueur 2 · Porcelaine · pendentif au repli gauche](riviere/porcelaine-meandre_gauche-pendentif.png)

![Joueur 2 · Porcelaine · virage droit](riviere/porcelaine-meandre_droit.png)

![Joueur 2 · Porcelaine · pendentif au repli droit](riviere/porcelaine-meandre_droit-pendentif.png)


### Contrôle de fermeture du 4 décembre 2026

Après correction du chargement de Xogot Modeler dans le jeu, le serveur et les deux clients ont terminé le parcours sans erreur ni avertissement dans leurs journaux et consoles. Xogot Modeler est réservé à la session d’édition avec le tag Godot `editor_hint`. Terrain3D reste chargé dans le jeu.

[Console du serveur](riviere/server.console) · [Console du joueur 1](riviere/rider.console) · [Console du joueur 2](riviere/observer.console) · [Empreintes et mesures](riviere/verification.json)
