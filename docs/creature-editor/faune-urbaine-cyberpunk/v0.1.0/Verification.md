# Capacités observées et limites des essais

[Ruelle sombre · teintes, croisement et accès aux sacoches depuis J2](ruelle-j2/README.md)

[Essai à Moonglow avec deux clients Godot complets · 12 captures J2](ville-j2/README.md)

Quatre variantes vérifiées dans Xéno et dans une extension isolée de l’enclos Godot d’Ultimate Odycer. Les 18 captures du joueur 2 couvrent le parcours automatique avec deux clients ENet.

| Capacité | Observation | Reste à tester |
|---|---|---|
| Import et éclairage | Quatre imports de génomes avec leurs pièces GLB dans Xéno. Huit captures, quatre projets de pièces sauvegardés. Dans Godot, les quatre variantes sont visibles de jour et dans la ruelle sombre. | Lisibilité sur les appareils des joueurs et à distance de jeu. |
| Monte | Le mannequin du joueur 1 est attaché à l’assise mobile. Le joueur 2 voit le cavalier et la variante reçue du serveur de l’enclos. | Position des mains sur les poignées, des pieds dans les étriers et des genoux sur les bourrelets avec les avatars du jeu. |
| Marche, course, freinage | Les deux skins du félin ont joué les trois clips chez le joueur 2. À la course, les clés du modèle donnent 29,79° d’excursion lombaire et 16,09° au pivot de selle. Les angles mesurés sont des rotations locales. | Transitions pilotées en continu par la vitesse, raccord de phase et glissement des coussinets sur des chaussées irrégulières. |
| Amortisseurs | Déplacement axial des quatre tiges, 48 mm à la marche et à la course, 24 mm au freinage. Le joueur 2 échantillonne la tige dans le modèle qu’il anime. | Réponse physique au poids du cavalier et au chargement dissymétrique des sacoches. |
| Virages serrés | Parcours avec un virage de 90° et un demi-tour par skin. Rayon effectif mesuré de 0,19 à 0,22 m sur les portions où le cap change. Mesure sur la trajectoire du centre de collision. | Virages à grande vitesse, enveloppe orientée, croisement avec un autre cavalier. |
| Collision | L’hôte a relevé 130 contacts du solveur contre le muret. Le centre de la monture est resté du côté d’approche lors des deux séquences de freinage. Le test emploie la boîte de collision montée de l’enclos. | Collision de la silhouette, de la tête et des sacoches avec les angles saillants et les obstacles mobiles. |
| Sacoches et verrous | Le joueur 2 a lu sur chaque skin deux couvercles à 74,48° en ouverture puis à 0° en fermeture et deux pênes à 77 puis 137 mm dans le repère local des coffres. | Autorisations d’inventaire, poids du contenu, persistance après reconnexion et refus d’ouverture pendant le verrouillage. |
| Peinture et signaux | Cinq matériaux indépendants par variante. Le contrôle a comparé chaque couleur reçue par J2 à l’albédo lu dans son modèle, avec une tolérance d’un niveau sRGB. Les signaux disposent aussi d’une émission dans les GLB. | Changement de hue à chaud, réplication après entrée tardive et daltonisme. |
| Gecko au mur | Passage animé d’un angle sol-mur de 90°. Sur 321 poses de chaque GLB, au moins dix lamelles sont restées posées, tolérance de 0,05 mm. J2 a mesuré 15 lamelles en appui pendant le transfert puis 20 à l’arrivée sur le mur, pour les deux skins. | Adhérence dynamique sur supports arbitraires, plafonds, angles sortants et surfaces mobiles. |
| Sonde et câble | Boîtier et sonde sont reliés sur le dos. Sur les 321 poses, l’écart minimal estimé entre le câble et les segments de patte est de 33,75 mm, rayons déduits. | Débranchement, interaction de diagnostic et contact physique du câble avec le décor. |

### Portée du réseau

L’hôte et les deux clients Godot ont tourné en boucle locale. L’extension hérite de la scène de l’enclos et réutilise ses fonctions de collision, son chargement GLB avec contrôle d’empreinte et son mannequin assis. Le client observateur reçoit le modèle, la hue, la phase d’animation et l’état des sacoches. Les étapes sont commandées automatiquement par le client cavalier.

Un essai distinct a chargé les deux templates JSON dans le GameServer candidat. Deux sessions TLS en Trammel ont reçu les annonces de monte et de descente pour chaque skin. Le premier démarrage avec les régions actuelles a échoué sur UnknownRegionTargetKind. Le test réussi utilise la région de référence compatible avec ce binaire du 1er décembre. La session graphique de l’enclos et les sessions TLS correspondent à deux essais distincts.

Le parcours continu depuis l’écran de connexion de deux clients complets, avec ces équipements dans le monde persistant, reste à effectuer. Les quatre autres espèces du bestiaire restent des propositions de conception.
