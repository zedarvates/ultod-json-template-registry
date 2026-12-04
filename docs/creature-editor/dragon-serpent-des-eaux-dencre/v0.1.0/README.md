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
