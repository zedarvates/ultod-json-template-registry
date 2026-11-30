# Recettes publiques avec variantes et teintes

[Choisir une recette et régler son apparence](https://zedarvates.github.io/ultod-json-template-registry/appearance/) · [Télécharger les 1 634 éditions en ZIP](appearance-recipes-v1.zip)

L’index du ZIP relie chaque fichier à sa source. Les versions historiques, les fiches du catalogue et les projets d’éditeur ont chacun leur entrée. Cherchez par exemple « griffon », « cloth-robe » ou « horse-original/v0.2.2 ».

Chaque JSON au format `uo.appearance-recipe/v1` embarque le contenu de la recette publiée (`source_recipe`), son chemin Git et le SHA-256 des octets du fichier Git. La sélection est enregistrée dans `appearance`. La recette source reste disponible à son adresse historique.

- `skin_variant` désigne la variante choisie dans `skin_variants`. Pour une palette générique, multiplier le RGB linéaire de la couleur de base du matériau dominant par `dominant_rgb_multiplier`. La variante originale multiplie chaque canal par 1.
- `hue_degrees` est un entier de −180 à +180. Après application de la palette, convertir la couleur en sRGB puis en HSV, ajouter cet angle à H modulo 360 et conserver S et V. Zéro conserve la palette. Un gris parfaitement neutre reste gris sous rotation.
- Les projets équins qui portent déjà une palette conservent leurs multiplicateurs de robe et de crinière. Leurs sélections `coat_tint` et `mane_tint` utilisent les options de la robe choisie lorsqu’elles existent.
- Le lecteur du jeu doit associer `dominant_material` à la surface colorable du modèle. Pour l’artisanat, la sélection concerne l’apparence de l’objet produit. Deux exemplaires peuvent partager le modèle et conserver chacun leur sélection. La persistance et le rendu dépendent du lecteur qui importe cette édition.

Le ZIP est un instantané. Pour reconstruire un lot depuis la révision Git extraite, exécuter `python scripts/generate_appearance_recipes.py --output dossier-export`.
