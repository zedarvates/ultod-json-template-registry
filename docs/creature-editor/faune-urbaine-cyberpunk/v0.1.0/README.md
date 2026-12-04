# Faune urbaine d’Ultimate Odycer

[Ruelle sombre · teintes, croisement et accès aux sacoches depuis J2](ruelle-j2/README.md)

[Essai à Moonglow avec deux clients Godot complets · 12 captures J2](ville-j2/README.md)

Six espèces se partagent la ville. Le félin et le gecko font l’objet de recettes 3D. Les quatre autres entrées décrivent des comportements proposés.

| Milieu | Espèce | Mécanique visible au déplacement | Monte |
|---|---|---|---|
| Ruelles | **Félin coursier des venelles** | À la réception, les deux appuis de selle suivent le thorax et le bassin. Les tiges des amortisseurs rentrent dans leurs fourreaux. Au freinage, le dos fléchit sous le siège et les sacoches suivent le train arrière. | **Oui.** Le cavalier enfourche le siège central, serre les bourrelets avec les genoux et prend appui dans les étriers. Une poignée basse soutient les mains au freinage. |
| Tunnels techniques et façades | **Gecko des gaines** | Ses doigts s’ouvrent en éventail avant l’appui. Au coude sol-mur, une patte cherche le mur pendant que d’autres doigts restent posés. Le boîtier dorsal transporte la sonde de diagnostic. Son câble court revient vers une attache dorsale, à l’intérieur de la largeur des épaules. | Non. Le dos bas passe sous les conduites. |
| Canaux | **Loutre des écluses** | Deux palettes articulées prolongent les pieds arrière. Elles s’ouvrent pendant la poussée et se replient au retour. Pour accoster, la loutre déploie une seule palette et pivote sur place. | Non. Elle remonte seule les conduits de trop-plein. |
| Toits | **Corneille des gouttières** | Une bague au tarse déroule un troisième point d’appui sous la patte. Le crochet se ferme autour du rebord à l’atterrissage et se rétracte quand l’oiseau reprend son élan. | Non. |
| Canaux et rampes de halage | **Varan de halage** | La queue porte deux volets indépendants. Celui de l’intérieur du virage s’ouvre pour freiner ce côté. Les deux se plaquent contre la queue lorsque le ventre touche la rampe. | **Oui.** Le batelier s’assoit bas derrière les épaules, pieds dans deux cale-pieds ouverts, une main sur une poignée transversale. |
| Tunnels de service | **Tatou d’aiguillage** | Les plaques des épaules coulissent l’une sous l’autre quand il rentre les antérieurs. Deux roulettes ventrales prennent alors le poids pour franchir les joints de rail. Les pattes ressortent au-delà du joint. | Non. La fermeture de la carapace occupe tout le dos. |

# Capacités observées et limites des essais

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

## Félin coursier des venelles · Céramique

[Recette](xeno/felin-ceramique/recipe.json) · [Génome](xeno/felin-ceramique/genome.json) · [Enregistrement Xéno](xeno/felin-ceramique/registration.json) · [GLB animé](modeles/felin-ceramique.glb)

![Félin coursier des venelles · Céramique dans Xéno, xeno-jour](xeno/felin-ceramique/xeno-jour.png)

![Félin coursier des venelles · Céramique dans Xéno, xeno-nuit](xeno/felin-ceramique/xeno-nuit.png)


## Félin coursier des venelles · Graphite

[Recette](xeno/felin-graphite/recipe.json) · [Génome](xeno/felin-graphite/genome.json) · [Enregistrement Xéno](xeno/felin-graphite/registration.json) · [GLB animé](modeles/felin-graphite.glb)

![Félin coursier des venelles · Graphite dans Xéno, xeno-jour](xeno/felin-graphite/xeno-jour.png)

![Félin coursier des venelles · Graphite dans Xéno, xeno-nuit](xeno/felin-graphite/xeno-nuit.png)


## Gecko des gaines · Néon

[Recette](xeno/gecko-neon/recipe.json) · [Génome](xeno/gecko-neon/genome.json) · [Enregistrement Xéno](xeno/gecko-neon/registration.json) · [GLB animé](modeles/gecko-neon.glb)

![Gecko des gaines · Néon dans Xéno, xeno-jour](xeno/gecko-neon/xeno-jour.png)

![Gecko des gaines · Néon dans Xéno, xeno-nuit](xeno/gecko-neon/xeno-nuit.png)


## Gecko des gaines · Patine

[Recette](xeno/gecko-patine/recipe.json) · [Génome](xeno/gecko-patine/genome.json) · [Enregistrement Xéno](xeno/gecko-patine/registration.json) · [GLB animé](modeles/gecko-patine.glb)

![Gecko des gaines · Patine dans Xéno, xeno-jour](xeno/gecko-patine/xeno-jour.png)

![Gecko des gaines · Patine dans Xéno, xeno-nuit](xeno/gecko-patine/xeno-nuit.png)

![Étude Godot, felin-ceramique-jour](godot/felin-ceramique-jour.png)

![Étude Godot, felin-ceramique-nuit](godot/felin-ceramique-nuit.png)

![Étude Godot, felin-graphite-jour](godot/felin-graphite-jour.png)

![Étude Godot, felin-graphite-nuit](godot/felin-graphite-nuit.png)

![Étude Godot, gecko-neon-jour](godot/gecko-neon-jour.png)

![Étude Godot, gecko-neon-nuit](godot/gecko-neon-nuit.png)

![Étude Godot, gecko-patine-jour](godot/gecko-patine-jour.png)

![Étude Godot, gecko-patine-nuit](godot/gecko-patine-nuit.png)

![Vue Godot du joueur 2, 00-felin-ceramique](jeu/00-felin-ceramique.png)

![Vue Godot du joueur 2, 01-felin-ceramique](jeu/01-felin-ceramique.png)

![Vue Godot du joueur 2, 02-felin-ceramique](jeu/02-felin-ceramique.png)

![Vue Godot du joueur 2, 03-felin-ceramique](jeu/03-felin-ceramique.png)

![Vue Godot du joueur 2, 04-felin-ceramique](jeu/04-felin-ceramique.png)

![Vue Godot du joueur 2, 05-felin-ceramique](jeu/05-felin-ceramique.png)

![Vue Godot du joueur 2, 06-felin-ceramique](jeu/06-felin-ceramique.png)

![Vue Godot du joueur 2, 07-felin-graphite](jeu/07-felin-graphite.png)

![Vue Godot du joueur 2, 08-felin-graphite](jeu/08-felin-graphite.png)

![Vue Godot du joueur 2, 09-felin-graphite](jeu/09-felin-graphite.png)

![Vue Godot du joueur 2, 10-felin-graphite](jeu/10-felin-graphite.png)

![Vue Godot du joueur 2, 11-felin-graphite](jeu/11-felin-graphite.png)

![Vue Godot du joueur 2, 12-felin-graphite](jeu/12-felin-graphite.png)

![Vue Godot du joueur 2, 13-felin-graphite](jeu/13-felin-graphite.png)

![Vue Godot du joueur 2, 14-gecko-neon](jeu/14-gecko-neon.png)

![Vue Godot du joueur 2, 15-gecko-neon](jeu/15-gecko-neon.png)

![Vue Godot du joueur 2, 16-gecko-patine](jeu/16-gecko-patine.png)

![Vue Godot du joueur 2, 17-gecko-patine](jeu/17-gecko-patine.png)

