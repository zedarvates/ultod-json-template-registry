# Deux montures en ruelle sombre · vue de J2

Deux clients Godot 4.8 RC1 complets se sont connectés à Moonglow avec deux personnages distincts. La ruelle est un décor d’essai placé sur Trammel dans les deux clients. Les façades et les lampes définissent le cadre nocturne. Les mouvements, les avatars distants et les sacoches utilisent le client et le serveur montures testés en ville. J1 et J2 échangent leurs skins entre les deux passages.

## Teintes à l’écran

Les couleurs du tableau sont les médianes sRGB des pixels de la capture J2, sacoches ouvertes. Un rendu technique séparé identifie les pixels de chaque matériau. Les captures publiées gardent les matériaux et l’éclairage du jeu.

| Variante | Peau | Plaques | Équipement | Peinture | Signaux |
|---|---|---|---|---|---|
| Graphite | `#1A1B20` | `#1B1C20` | `#120D0D` | `#724217` | `#5EFBFF` |
| Céramique | `#473830` | `#4F4B49` | `#20181A` | `#12333E` | `#FF9259` |

Le cyan de Graphite et l’orange de Céramique permettent de reconnaître les variantes. Sur Graphite, les plaques et la peau restent très proches en luminosité. Sur Céramique, les plaques plus claires se détachent de la peau brune. Les marques peintes occupent moins de surface et s’assombrissent sous les lampes.

## Croisements et accès de J2

Les vues des sacoches proviennent du premier passage, où les deux cavaliers se tiennent côte à côte. Les vues des collisions proviennent du second passage sur un axe dégagé. Chaque client a terminé les deux parcours avec le code de sortie 0.

### Graphite monté par J1

J2 approche avec l’autre monture. Écart minimum entre les centres sur le plan du sol inférieur à 1 mm. La monture de J2 a traversé celle de J1.

Aucun contact latéral enregistré pendant le passage.

À 1,38 m du centre de la monture de J1, J2 clique sur le couvercle ouvert, puis recommence après la fermeture par J1. Le couvercle passe de 74,5° à 0° et le verrou de 77 à 137 mm dans le repère local. Aucun panneau de contenu ni message de refus observé. Le client de test propose l’ouverture et la fermeture du couvercle au cavalier. Le clic de J2 ne donne accès à aucun objet dans les deux états.

![Graphite · Croisement](J2-graphite-croisement.png)

![Graphite · Sacoches ouvertes](J2-graphite-ouvert.png)

![Graphite · Sacoches refermées, verrou en position](J2-graphite-verrou.png)

### Céramique monté par J1

J2 approche avec l’autre monture. Écart minimum entre les centres sur le plan du sol inférieur à 1 mm. La monture de J2 a traversé celle de J1.

Aucun contact latéral enregistré pendant le passage.

À 1,35 m du centre de la monture de J1, J2 clique sur le couvercle ouvert, puis recommence après la fermeture par J1. Le couvercle passe de 74,5° à 0° et le verrou de 77 à 137 mm dans le repère local. Aucun panneau de contenu ni message de refus observé. Le client de test propose l’ouverture et la fermeture du couvercle au cavalier. Le clic de J2 ne donne accès à aucun objet dans les deux états.

![Céramique · Croisement](J2-ceramique-croisement.png)

![Céramique · Sacoches ouvertes](J2-ceramique-ouvert.png)

![Céramique · Sacoches refermées, verrou en position](J2-ceramique-verrou.png)

## Ce qui reste à tester

Le contrôle d’autorisation côté serveur et le transfert d’un objet nécessitent une interaction d’inventaire reliée aux sacoches du félin. La lisibilité observée vaut pour cette caméra et cet éclairage. Les essais à longue distance et dans une ruelle du monde livré restent ouverts.

[Relevés du client observateur](observations.json)

