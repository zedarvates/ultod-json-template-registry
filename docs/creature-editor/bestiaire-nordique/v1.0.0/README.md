# Bestiaire des longues nuits · Ultimate Odycer

**Essai sur moraine.** [Appuis en virage, en dévers et à l’arrêt](../manoeuvres-moraine-v1/README.md).


**Correction des appuis.** [Comparaison avant et après pour les quatre sabots de Tourbe et Givre](../appuis-moraine-v2/README.md).


**Nouvel essai à deux joueurs.** [Glissement des quatre sabots sur moraine et fermeture ENet corrigée](../appuis-moraine-v1/README.md).


À l’entrée de l’hiver, les passeurs du fjord de Skeld tirent leurs barques au sec. Le courrier gagne alors les cols à dos de bélier. Au dernier cairn, une fois la vallée plongée dans l’ombre, le corbeau prend le relais.

| Espèce | Milieu et signe de piste | Selle | Bât | Traîneau |
|---|---|:---:|:---:|:---:|
| Bélier géant des fjords | Sur les corniches, deux entailles de sabot encadrent une touffe de laine accrochée au schiste. Il baisse le front pour sentir sous la neige la marche suivante. | Oui | Oui | Non |
| Corbeau des neiges | Il niche sous les surplombs à l’abri des embruns. Les passeurs reconnaissent sa queue en coin quand il vire au-dessus d’une balise. Éclaireur et porteur de billets. | Non | Non | Non |
| Morse des chenaux bleus | À la lisière de la banquise, ses défenses bleutées rayent la lèvre des trous d’air. On entend leur raclement depuis l’autre rive du chenal. | Non | Non | Non |
| Chien des feux pâles | Chien d’attelage de la banquise, aux oreilles bordées de poils clairs. Le meneur de tête se couche en travers de la piste quand la glace résonne creux. | Non | Léger | En meute |
| Élan porte-lichen | Sous les sapins, son passage dessine deux sillons dans les lichens suspendus. Les charbonniers le chargent de paniers étroits pour franchir les jeunes futaies. | Oui | Oui | Non |
| Bœuf des neiges sourdes | Sur la moraine, ses longs crins traînent au sol et effacent la moitié de ses propres traces. Il hale les traîneaux de tourbe entre deux villages. | Non | Oui | Oui |
| Martre à veilleuse | Dans la forêt de conifères, une tache ambrée sous son menton attire les papillons de nuit. Elle couvre ses petits de sa queue pour leur cacher la lumière. | Non | Non | Non |
| Raie du ciel noir | Pendant la nuit polaire, elle descend au ras des crêtes pour happer les cristaux en suspension. Son ombre barre un instant les étoiles, même par ciel clair. | Non | Non | Non |

Les aptitudes du tableau décrivent la conception du bestiaire. Le premier lot porte sur la selle du bélier et le courrier du corbeau.

# Essais du lot nordique · Skeld

## Les quatre variantes

Import des génomes dans Xéno avec le fragment de catalogue de chaque variante. Chaque pièce a chargé son maillage GLB. Les équipements ont été retirés puis remis. Les captures Xéno montrent l’assemblage en pose de revue et les matériaux du modèle. Dans Godot 4.8 beta 3, chaque clip a été échantillonné à neuf instants, puis photographié dans le moteur. Les empreintes du modèle vu dans les deux outils concordent.

| Variante | Pièces Xéno | Maillages Godot | Clips |
|---|---:|---:|---:|
| Bélier géant des fjords · Givre | 11 | 28 | 6 |
| Bélier géant des fjords · Tourbe | 11 | 28 | 6 |
| Corbeau des neiges · Argent | 10 | 61 | 2 |
| Corbeau des neiges · Suie | 10 | 61 | 2 |

Le bélier dispose de la marche, d’une pose tête basse, des deux virages, d’une marche pour pente de 12° et d’un arrêt progressif. Les deux clips du corbeau enchaînent le déploiement des rémiges, le battement et le repli. La planche de silhouettes reprend la géométrie du modèle de profil au perchoir et de dessus en vol.

## Dégagements mesurés

- **Cornes et genoux.** Garde conservatrice de **83,5 cm** pour le gabarit assis de FieldArt avec la selle livrée. Les mesures couvrent 65 poses entre 0 et 32° de flexion et incluent une marge pour le déplacement entre deux poses.
- **Cornes et rênes.** Après abaissement des rênes sous la joue, la même méthode donne une garde conservatrice de **2,3 cm**. Les rênes se déforment entre le mors et les mains.
- **Étui et aile.** Avec les rémiges longues du modèle final, les enveloppes verticales restent séparées d’au moins **11,6 cm** au repos. La bague et l’étui sont deux pièces distinctes.

## Parcours en selle dans Ultimate Odycer

La scène Col de Skeld du projet de test ultody-2 reprend l’enclos de monte et son avatar. Deux clients Godot graphiques et un hôte ENet local ont parcouru la scène. L’hôte a confié la montée et la descente au registre Zig de test et déplacé la collision montée avec CharacterBody3D. Le parcours a été conduit automatiquement. Les costumes et les mesures de gabarit se rapportent à cet avatar.

| Variante | Déplacement du cavalier vu par J2 | États reçus sur J2 | Contacts avec la traverse | Selle de laine / boucles de fer sur J2 |
|---|---:|---:|---:|---|
| Givre | 8.81 m | 105 | 40 | `#9ab8c1` / `#cdb19a` |
| Tourbe | 8.78 m | 105 | 40 | `#bd9a8b` / `#9fc0c4` |

Pour chaque robe, le joueur 2 a vu la montée, le franchissement du passage de **1,54 m** avec une enveloppe de **1,20 m** de large, la pente de **12°**, l’arrêt contre la traverse et la descente. Le serveur a mesuré un gain d’altitude de **1,03 m**. La laine de selle, les boucles, les sangles et les rênes ont conservé les couleurs attendues sur le second client. Les collisions utilisent l’enveloppe simplifiée du cavalier et du bélier. Le relevé des quatre sabots sur terrain irrégulier figure dans le nouvel essai.

Un essai distinct a fait passer les deux robes par les vrais LoginServer et GameServer de la version de test. Pour chaque robe, les deux sessions TLS ont reçu les annonces de montée et de descente. Le premier démarrage avec les régions courantes avait échoué sur un type inconnu du binaire. L’essai réussi utilise la projection régionale qualifiée pour ce binaire du 1er décembre.

[Mesures du serveur de l’enclos](jeu/serveur.json) · [Mesures du joueur 2](jeu/observer.json) · [Résultat des deux sessions TLS](Essai-serveur-TLS.json)

![Descente du cavalier observée par le joueur 2](jeu/descente-2.png)

Le dernier message du journal serveur est une erreur ENet à la fermeture de session (« Unable to send packet on channel 0, max channels: 0 »). Les deux descentes figurent dans le rapport du joueur 2 et les fichiers de résultats serveur et clients ont été écrits. Le nouvel essai documente la correction et son contrôle.

![Corbeau, ailes repliees et en vol](Silhouettes-corbeau.png)
