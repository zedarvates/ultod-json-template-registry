# Skeld · Appuis des deux robes sur moraine

Un cavalier et un observateur ont rejoint le même serveur ENet local avec deux clients graphiques du projet de test ultody-2. Le serveur enchaîne une approche, un demi-tour de quatre secondes, une traversée de quatre secondes sur un dévers nominal de 10°, puis trois secondes à l’arrêt. Chaque robe a parcouru le circuit avant et après correction. Les commandes de déplacement, le relief triangulé et les modèles sont identiques entre les séries.

Le joueur 2 relève à 20 Hz le centre de la sole animée et la normale du terrain. Un intervalle mesurable comprend au moins deux états consécutifs dans la bande de ±2 cm, espacés de 76 ms au plus. Les distances ci-dessous cumulent le déplacement tangent pendant chaque intervalle, en centimètres. Les intervalles sont découpés aux limites des manœuvres, y compris au passage à l’arrêt. Un tiret indique qu’aucun intervalle ne permet un calcul. Un seul intervalle donne une médiane égale au maximum. Les arrondis sont au millième de centimètre.

Le correctif incline le corps selon le terrain, garde de la flexion dans les jambes et tient compte du déplacement propre à chaque pied dans le virage. À l’arrêt, le sabot termine sa descente selon la normale du terrain.

Avant correction, les deux pieds droits restaient hors de la bande pendant tout le dévers et tout l’arrêt. À la dernière mesure de l’arrêt, le sabot arrière droit se trouvait à 12,22 cm du sol pour Tourbe et 12,10 cm pour Givre. Après correction, les quatre pieds restent en bande pendant les 60 états de l’arrêt pour chaque robe. En virage, les maxima des deux pieds arrière augmentent avec huit intervalles observés par pied, contre un seul auparavant.

## Virage

| Robe | Sabot | Médiane avant → après (cm) | Maximum avant → après (cm) | Intervalles avant → après | États en bande après / reçus |
|---|---|---:|---:|---:|---:|
| Tourbe | Avant gauche | 0,258 → 0,004 | 0,359 → 0,364 | 2 → 8 | 49/80 |
| Tourbe | Avant droit | 0,276 → 0,003 | 0,641 → 0,360 | 4 → 7 | 46/80 |
| Tourbe | Arrière gauche | 0,003 → 0,003 | 0,003 → 0,326 | 1 → 8 | 46/80 |
| Tourbe | Arrière droit | 0,079 → 0,002 | 0,079 → 0,196 | 1 → 8 | 49/80 |
| Givre | Avant gauche | 0,257 → 0,004 | 0,358 → 0,364 | 2 → 8 | 49/80 |
| Givre | Avant droit | 0,276 → 0,003 | 0,641 → 0,360 | 4 → 7 | 46/80 |
| Givre | Arrière gauche | 0,003 → 0,003 | 0,003 → 0,326 | 1 → 8 | 46/80 |
| Givre | Arrière droit | 0,079 → 0,003 | 0,079 → 0,196 | 1 → 8 | 49/80 |

[Tourbe depuis J2](belier-fjords-tourbe-virage.png) · [Givre depuis J2](belier-fjords-givre-virage.png)

## Dévers

| Robe | Sabot | Médiane avant → après (cm) | Maximum avant → après (cm) | Intervalles avant → après | États en bande après / reçus |
|---|---|---:|---:|---:|---:|
| Tourbe | Avant gauche | 0,019 → 0,002 | 0,373 → 0,354 | 8 → 8 | 46/80 |
| Tourbe | Avant droit | — → 0,003 | — → 0,289 | 0 → 9 | 51/80 |
| Tourbe | Arrière gauche | 0,020 → 0,003 | 0,771 → 0,191 | 9 → 9 | 49/80 |
| Tourbe | Arrière droit | — → 0,002 | — → 0,169 | 0 → 8 | 46/80 |
| Givre | Avant gauche | 0,018 → 0,003 | 0,371 → 0,354 | 8 → 8 | 46/80 |
| Givre | Avant droit | — → 0,003 | — → 0,290 | 0 → 9 | 51/80 |
| Givre | Arrière gauche | 0,015 → 0,003 | 0,753 → 0,191 | 9 → 9 | 49/80 |
| Givre | Arrière droit | — → 0,003 | — → 0,169 | 0 → 8 | 46/80 |

[Tourbe depuis J2](belier-fjords-tourbe-devers.png) · [Givre depuis J2](belier-fjords-givre-devers.png)

## Arrêt

| Robe | Sabot | Médiane avant → après (cm) | Maximum avant → après (cm) | Intervalles avant → après | États en bande après / reçus |
|---|---|---:|---:|---:|---:|
| Tourbe | Avant gauche | 0,068 → 0,015 | 0,068 → 0,015 | 1 → 1 | 60/60 |
| Tourbe | Avant droit | — → 0,011 | — → 0,011 | 0 → 1 | 60/60 |
| Tourbe | Arrière gauche | 0,041 → 0,020 | 0,041 → 0,020 | 1 → 1 | 60/60 |
| Tourbe | Arrière droit | — → 0,014 | — → 0,014 | 0 → 1 | 60/60 |
| Givre | Avant gauche | 0,080 → 0,016 | 0,080 → 0,016 | 1 → 1 | 60/60 |
| Givre | Avant droit | — → 0,010 | — → 0,010 | 0 → 1 | 60/60 |
| Givre | Arrière gauche | 0,079 → 0,020 | 0,086 → 0,020 | 7 → 1 | 60/60 |
| Givre | Arrière droit | — → 0,019 | — → 0,019 | 0 → 1 | 60/60 |

[Tourbe depuis J2](belier-fjords-tourbe-arret.png) · [Givre depuis J2](belier-fjords-givre-arret.png)

## Pièces de mesure

[Statistiques, empreintes et rapports de session](resultats.json). Relevés chronologiques compressés par essai et par robe : [avant · givre](avant-belier-fjords-givre.json.gz) · [avant · tourbe](avant-belier-fjords-tourbe.json.gz) · [apres · givre](apres-belier-fjords-givre.json.gz) · [apres · tourbe](apres-belier-fjords-tourbe.json.gz).
