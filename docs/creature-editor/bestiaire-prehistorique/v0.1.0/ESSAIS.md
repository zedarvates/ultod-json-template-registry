# Essais du premier lot préhistorique

| Essai | Résultat observé |
|---|---|
| Projets Xéno | 8 projets rouverts et reconvertis avec le contrat natif. Les empreintes des pièces correspondent au catalogue de revue. Les deux génomes de chaque robe ont aussi été chargés dans l’éditeur et leurs instances ont atteint l’état de rendu réel. |
| Xéno, robes et teintes | Acajou, Givre, Ocre et Schiste à 0° et 75°. Huit captures du volume animé sous ses matériaux source. Les quatre clips ont été lancés et avancés dans l’éditeur pour chaque combinaison. |
| Godot | Les 8 fichiers animés ont été chargés avec leurs quatre clips. Les 4 assemblages statiques exportés par Xéno ont été réimportés. Les empreintes correspondent dans les douze cas. Douze captures. |
| Attaches | 25 poses par clip. Les deux défenses restent filles de la tête, les 6 tronçons de trompe sont animés et les deux sacoches pivotent par le point suspendu au bât. Le collier reste attaché à la tête du smilodon. |
| Enclos Ultimate Odycer | Deux clients Godot distincts et un serveur ENet local. Pour chaque combinaison du mammouth, le joueur 1 monte, charge le sac d’avoine puis le rouleau de laine, marche contre la barrière, rend les deux objets, tourne, court, s’arrête et descend. |
| Joueur 2 | Les 4 parcours ont atteint la descente. Le siège, la marche des membres, les deux sacoches, les quatre teintes de tapis obtenues, les 4 clips et les variations d’inventaire ont été contrôlés depuis ce client. Vingt-quatre captures, six par apparence. |
| GameServer modulaire | Le profil JSON du mammouth est chargé. Deux sessions TLS reçoivent chacune la monte et la descente du même cavalier. Le premier départ avec les régions actuelles a échoué avec UnknownRegionTargetKind. Le test réussi utilise l’instantané de régions compatible avec le binaire du 1er décembre. |

L’enclos utilise sa propre simulation d’inventaire et de collision. La barrière est l’obstacle testé. La sonde du serveur modulaire couvre les annonces réseau de monte et de descente. La persistance des sacoches après reconnexion et un trajet monté dans le monde persistant restent hors du parcours vérifié.
