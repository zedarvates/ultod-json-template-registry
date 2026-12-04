# Skeld · Glissement des sabots avant et après correction

Deux clients graphiques du projet de test ultody-2 ont parcouru le col avec Tourbe puis Givre. L’approche comporte un relief triangulé ondulé dans les deux axes. Le jeu utilise les mêmes triangles pour le rendu et la collision. Les mesures couvrent 13 m de cette approche, avant le passage étroit et la pente de 12°.

## Avant et après sur le même parcours

Pendant l’appui, la scène de test conserve le point de contact dans le repère du terrain. Une chaîne articulée de trois segments positionne le sabot et oriente la sole selon la normale locale. Au lever, le pied rejoint son appui suivant. Le même calcul s’applique aux quatre membres sur les deux clients.

Les colonnes indiquent **avant → après**. La médiane et le maximum résument les glissements cumulés par intervalle d’appui, observés depuis le joueur 2 à 20 Hz. Les séries proviennent de deux passages distincts par robe, avec le même modèle, le même relief et le même calcul. Les intervalles individuels ne sont pas appariés.

| Robe | Sabot | Médiane (cm) | Maximum (cm) | Nombre d’appuis |
|---|---|---:|---:|---:|
| Tourbe | Avant gauche | 52,09 → 0,03 | 104,20 → 0,18 | 4 → 13 |
| Tourbe | Avant droit | 20,86 → 0,01 | 31,30 → 0,07 | 2 → 13 |
| Tourbe | Arrière gauche | 41,66 → 0,01 | 72,96 → 0,10 | 3 → 12 |
| Tourbe | Arrière droit | 72,90 → 0,01 | 83,33 → 0,08 | 3 → 13 |
| Givre | Avant gauche | 20,83 → 0,03 | 31,24 → 0,18 | 2 → 13 |
| Givre | Avant droit | 62,49 → 0,01 | 83,33 → 0,06 | 4 → 13 |
| Givre | Arrière gauche | 57,29 → 0,01 | 93,79 → 0,10 | 4 → 12 |
| Givre | Arrière droit | 41,67 → 0,01 | 62,52 → 0,07 | 3 → 13 |

[Relevé initial](https://github.com/zedarvates/ultod-json-template-registry/blob/main/docs/creature-editor/bestiaire-nordique/appuis-moraine-v1/README.md) · [Comparaison détaillée](comparaison.json)

![Tourbe sur la moraine, vue du joueur 2](belier-fjords-tourbe-moraine.png)

![Givre sur la moraine, vue du joueur 2](belier-fjords-givre-moraine.png)

## Mesure après correction

Le repère de chaque sabot est le milieu des centres des deux soles à leur base, transformé par l’os animé. À chaque état reçu, un rayon vertical relève le point du terrain et sa normale. Un appui mesurable comprend au moins deux échantillons successifs à moins de 2 cm de la surface, de part et d’autre, sans interruption supérieure à 76 ms. Le glissement est la somme des déplacements du repère projetés sur le plan tangent local pendant cet intervalle. Les valeurs sont exprimées en centimètres par intervalle observé. La bande de proximité est une approximation du contact visuel. Une occultation entre deux états reçus ou un appui trop bref peut échapper à la mesure.

| Robe | Sabot | Intervalles mesurés | Médiane (cm) | Maximum (cm) | Échantillons en bande / total |
|---|---|---:|---:|---:|---:|
| Givre | Avant gauche | 13 | 0,0 | 0,2 | 73/118 |
| Givre | Avant droit | 13 | 0,0 | 0,1 | 69/118 |
| Givre | Arrière gauche | 12 | 0,0 | 0,1 | 70/118 |
| Givre | Arrière droit | 13 | 0,0 | 0,1 | 71/118 |
| Tourbe | Avant gauche | 13 | 0,0 | 0,2 | 73/118 |
| Tourbe | Avant droit | 13 | 0,0 | 0,1 | 69/118 |
| Tourbe | Arrière gauche | 12 | 0,0 | 0,1 | 70/118 |
| Tourbe | Arrière droit | 13 | 0,0 | 0,1 | 71/118 |

## Parcours et fermeture

- **Givre** · 241 états reçus par J2, 23.81 m parcourus par le cavalier et 40 contacts avec la traverse. Les quatre teintes contrôlées concordent avec la recette.
- **Tourbe** · 240 états reçus par J2, 23.77 m parcourus par le cavalier et 40 contacts avec la traverse. Les quatre teintes contrôlées concordent avec la recette.

Les deux robes ont franchi le passage de 1,54 m avec une enveloppe de 1,20 m. L’observateur a enregistré les deux descentes. À la fin du second parcours, l’hôte arrête les mises à jour et attend l’accusé de réception de chaque rapport. Il fait ensuite partir l’observateur, puis le cavalier. Les trois processus ont quitté avec succès. Les journaux et consoles des trois processus contiennent zéro erreur ENet sur cet essai.

[Résultats détaillés](resultats.json) · [Échantillons Tourbe](sabots-belier-fjords-tourbe.json) · [Échantillons Givre](sabots-belier-fjords-givre.json)

![Tourbe dans la pente, depuis le joueur 2](belier-fjords-tourbe-pente.png)

![Givre au contact de la traverse, depuis le joueur 2](belier-fjords-givre-arret.png)
