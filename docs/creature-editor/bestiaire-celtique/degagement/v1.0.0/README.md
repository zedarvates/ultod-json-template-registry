# Grand cerf des gués — arrêt et recul

[Profil JSON chargé par le registre de montures](grand-cerf-des-gues.json) · [Bestiaire et recettes Xéno](../../v1.0.0/README.md)

J1 maintient la marche au contact, recule, se recentre entre les chênes et gagne le gué. J2 observe le parcours dans un second client Godot. Les deux clients communiquent avec l’hôte de physique par ENet sur la même machine. Le registre de montures Zig charge le profil ci-dessus.

| Robe | Chêne | Contact | Arrêt (ticks) | Dérive (m) | Recul (m) |
|---|---|---|---:|---:|---:|
| Écorce | Est | Andouiller12 | 15 | 0.000 | 0.373 |
| Écorce | Ouest | Andouiller03 | 14 | 0.000 | 0.373 |
| Aube | Est | Andouiller12 | 13 | 0.000 | 0.373 |
| Aube | Ouest | Andouiller03 | 13 | 0.000 | 0.373 |

Chaque parcours automatique comprend un contact avec une branche intérieure et un demi-tour sur le fond irrégulier. Les mesures couvrent ces deux obstacles fixes et un réseau local sans latence injectée.

## Écorce, chêne Est

[Contact](ecorce-est/j2-ramure.png) | [Recul achevé](ecorce-est/j2-degagement.png) | [Passage](ecorce-est/j2-passage.png) | [Fond du gué](ecorce-est/j2-fond.png) | [Virage](ecorce-est/j2-virage.png) | [Demi-tour](ecorce-est/j2-demi-tour.png) | [Descente](ecorce-est/j2-descente.png)

![Écorce au dégagement du chêne Est, vue de J2](ecorce-est/j2-degagement.png)

## Écorce, chêne Ouest

[Contact](ecorce-ouest/j2-ramure.png) | [Recul achevé](ecorce-ouest/j2-degagement.png) | [Passage](ecorce-ouest/j2-passage.png) | [Fond du gué](ecorce-ouest/j2-fond.png) | [Virage](ecorce-ouest/j2-virage.png) | [Demi-tour](ecorce-ouest/j2-demi-tour.png) | [Descente](ecorce-ouest/j2-descente.png)

![Écorce au dégagement du chêne Ouest, vue de J2](ecorce-ouest/j2-degagement.png)

## Aube, chêne Est

[Contact](aube-est/j2-ramure.png) | [Recul achevé](aube-est/j2-degagement.png) | [Passage](aube-est/j2-passage.png) | [Fond du gué](aube-est/j2-fond.png) | [Virage](aube-est/j2-virage.png) | [Demi-tour](aube-est/j2-demi-tour.png) | [Descente](aube-est/j2-descente.png)

![Aube au dégagement du chêne Est, vue de J2](aube-est/j2-degagement.png)

## Aube, chêne Ouest

[Contact](aube-ouest/j2-ramure.png) | [Recul achevé](aube-ouest/j2-degagement.png) | [Passage](aube-ouest/j2-passage.png) | [Fond du gué](aube-ouest/j2-fond.png) | [Virage](aube-ouest/j2-virage.png) | [Demi-tour](aube-ouest/j2-demi-tour.png) | [Descente](aube-ouest/j2-descente.png)

![Aube au dégagement du chêne Ouest, vue de J2](aube-ouest/j2-degagement.png)
