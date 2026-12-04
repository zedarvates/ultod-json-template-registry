# Qilin des terrasses de jade

Recette de revue 0.1.1 pour Ultimate Odycer.

Monture terrestre aux sabots fendus, aux épaules couvertes d’écailles et au tapis brodé.

## Céladon

[GLB animé](celadon.glb) · [Génome Xéno](celadon.genome.json) · [Catalogue des pièces](celadon.registration.json)

[Import Godot et déplacement des os sur chaque clip](import-godot-celadon.json)

![Xéno · Céladon](xeno-celadon.png)

![Godot · Céladon](godot-celadon.png)

![Joueur 2 · Céladon · trot](celadon-marche.png)

![Joueur 2 · Céladon · contact avec la clôture](celadon-barriere.png)

![Joueur 2 · Céladon · virage](celadon-virage.png)

## Ambre

[GLB animé](ambre.glb) · [Génome Xéno](ambre.genome.json) · [Catalogue des pièces](ambre.registration.json)

[Import Godot et déplacement des os sur chaque clip](import-godot-ambre.json)

![Xéno · Ambre](xeno-ambre.png)

![Godot · Ambre](godot-ambre.png)

![Joueur 2 · Ambre · trot](ambre-marche.png)

![Joueur 2 · Ambre · contact avec la clôture](ambre-barriere.png)

![Joueur 2 · Ambre · virage](ambre-virage.png)

## Reproduction

À partir de la révision Xéno dont le fichier source a l’empreinte inscrite dans [recipe.json](recipe.json), exécuter `python build_qilin.py CHEMIN_CREATURE_EDITOR` puis `python xeno_parts.py`. Les scripts utilisent NumPy, SciPy et trimesh. Dans la recette, chaque champ `hue_degrees` décale la teinte HSV de la pièce correspondante.

Le génome et son fragment de catalogue servent à éditer les pièces en pose de repos. Le GLB de revue conserve le rig et les clips.

Deux robes, équipements éditables et trois animations exportées dans chaque GLB. Les vues Xéno et Godot utilisent les mêmes empreintes SHA-256. Le cavalier animé, la couleur de la robe et les cinq couleurs du harnachement ont été contrôlés par le client observateur au trot, contre la traverse et dans le virage. Les deux robes ont également été montées dans une adaptation locale de l’enclos de test, avec hôte ENet et client observateur distinct. Le registre de test utilise le profil de monte horse_basic. Import du génome vérifié avec toutes ses pièces dans le catalogue de revue Xéno.

[Mesures de dégagement sur les poses échantillonnées](clearance.json)

## Fermeture ENet du parcours à deux joueurs

Les deux clients ont remis leur rapport avant de se déconnecter successivement. Les journaux du serveur, du cavalier et de l’observateur ont été contrôlés sans erreur ni avertissement.

[Journal du serveur](server.log) · [Journal du cavalier](rider.log) · [Journal du joueur 2](observer.log) · [Vérification et empreintes](enet-verification.json)
