# Skeld · Appuis sur moraine et fermeture ENet

Deux clients graphiques du projet de test ultody-2 ont parcouru le col avec Tourbe puis Givre. L’approche comporte un relief triangulé ondulé dans les deux axes. Le jeu utilise les mêmes triangles pour le rendu et la collision. Les mesures couvrent 13 m de cette approche, avant le passage étroit et la pente de 12°.

## Glissement observé depuis le joueur 2

Le repère de chaque sabot est le milieu des centres des deux soles à leur base, transformé par l’os animé. À chaque état reçu, un rayon vertical relève le point du terrain et sa normale. Un appui mesurable comprend au moins deux échantillons successifs à moins de 2 cm de la surface, de part et d’autre, sans interruption supérieure à 76 ms. Le glissement est la somme des déplacements du repère projetés sur le plan tangent local pendant cet intervalle. Les valeurs sont exprimées en centimètres par intervalle observé. La bande de proximité est une approximation du contact visuel. Une occultation entre deux états reçus ou un appui trop bref peut échapper à la mesure.

| Robe | Sabot | Intervalles mesurés | Médiane (cm) | Maximum (cm) | Échantillons en bande / total |
|---|---|---:|---:|---:|---:|
| Givre | Avant gauche | 2 | 20,8 | 31,2 | 7/118 |
| Givre | Avant droit | 4 | 62,5 | 83,3 | 26/118 |
| Givre | Arrière gauche | 4 | 57,3 | 93,8 | 27/118 |
| Givre | Arrière droit | 3 | 41,7 | 62,5 | 15/118 |
| Tourbe | Avant gauche | 4 | 52,1 | 104,2 | 27/118 |
| Tourbe | Avant droit | 2 | 20,9 | 31,3 | 7/118 |
| Tourbe | Arrière gauche | 3 | 41,7 | 73,0 | 15/118 |
| Tourbe | Arrière droit | 3 | 72,9 | 83,3 | 23/118 |

## Parcours et fermeture

- **Givre** · 241 états reçus par J2, 23.81 m parcourus par le cavalier et 40 contacts avec la traverse. Les quatre teintes contrôlées concordent avec la recette.
- **Tourbe** · 240 états reçus par J2, 23.77 m parcourus par le cavalier et 40 contacts avec la traverse. Les quatre teintes contrôlées concordent avec la recette.

Les deux robes ont franchi le passage de 1,54 m avec une enveloppe de 1,20 m. L’observateur a enregistré les deux descentes. À la fin du second parcours, l’hôte arrête les mises à jour et attend l’accusé de réception de chaque rapport. Il fait ensuite partir l’observateur, puis le cavalier. Les trois processus ont quitté avec succès. Les journaux et consoles des trois processus contiennent zéro erreur ENet sur cet essai.

[Résultats détaillés](resultats.json) · [Échantillons Tourbe](sabots-belier-fjords-tourbe.json) · [Échantillons Givre](sabots-belier-fjords-givre.json)

![Tourbe dans la pente, depuis le joueur 2](belier-fjords-tourbe-pente.png)

![Givre au contact de la traverse, depuis le joueur 2](belier-fjords-givre-arret.png)

Le plus long glissement observé atteint 104,2 cm sur l’avant gauche de Tourbe et 93,8 cm sur l’arrière gauche de Givre. La phase de marche suit le temps du serveur et les deux robes sont montées successivement. Avec deux à quatre intervalles par sabot, ces différences décrivent les passages enregistrés et ne démontrent pas un effet du skin.

Lors du premier passage instrumenté, le compteur de collision est resté à deux alors que le bélier était immobilisé contre la traverse. Le contrôle final compte un seul pas de physique par contact maintenu, en complétant les collisions de déplacement par une sonde avant de 1,5 cm. Les 40 contacts rapportés pour chaque robe sont des pas de physique contre le même obstacle.
