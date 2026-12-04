# Qilin des terrasses de jade

Recette de revue 0.1.0 pour Ultimate Odycer.

Monture terrestre aux sabots fendus, aux épaules couvertes d’écailles et au tapis brodé.

## Céladon

[GLB animé](celadon.glb) · [Génome Xéno](celadon.genome.json) · [Catalogue des pièces](celadon.registration.json)

[Import Godot et déplacement des os sur chaque clip](import-godot-celadon.json)

![Xéno · Céladon](xeno-celadon.png)

![Godot · Céladon](godot-celadon.png)

## Ambre

[GLB animé](ambre.glb) · [Génome Xéno](ambre.genome.json) · [Catalogue des pièces](ambre.registration.json)

[Import Godot et déplacement des os sur chaque clip](import-godot-ambre.json)

![Xéno · Ambre](xeno-ambre.png)

![Godot · Ambre](godot-ambre.png)

## Reproduction

À partir de la révision Xéno dont le fichier source a l’empreinte inscrite dans [recipe.json](recipe.json), exécuter `python build_qilin.py CHEMIN_CREATURE_EDITOR` puis `python xeno_parts.py`. Les scripts utilisent NumPy, SciPy et trimesh. Dans la recette, chaque champ `hue_degrees` décale la teinte HSV de la pièce correspondante.

Le génome et son fragment de catalogue servent à éditer les pièces en pose de repos. Le GLB de revue conserve le rig et les clips.

Deux robes, équipements éditables et trois animations exportées dans chaque GLB. Les vues Xéno et Godot utilisent les mêmes empreintes SHA-256.

[Mesures de dégagement sur les poses échantillonnées](clearance.json)
