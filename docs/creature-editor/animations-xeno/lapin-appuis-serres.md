# Lapin de garenne · verrouillage des appuis en virage

Le contrôleur Godot conserve un point d’appui au sol pour chaque patte et corrige la pose par cinématique inverse. La patte retrouve progressivement la pose du clip pendant les 200 ms qui suivent la fin de l’appui. Le contrôleur conserve la hauteur de la semelle et les longueurs des segments mesurés.

À **5 cm/s** sur sol plat, tous les rayons testés respectent le seuil de **10 mm** dans les deux sens. Le tableau donne le plus grand déplacement horizontal mesuré pendant un appui.

| Rayon | Sans verrouillage à droite | Avec verrouillage à droite | Sans verrouillage à gauche | Avec verrouillage à gauche |
| --- | ---: | ---: | ---: | ---: |
| 0,35 m | 97,83 mm | 0,18 mm | 93,98 mm | 0,12 mm |
| 0,6 m | 57,94 mm | 0,15 mm | 54,77 mm | 0,13 mm |
| 1,0 m | 35,62 mm | 0,19 mm | 33,55 mm | 0,19 mm |

La comparaison utilise les mêmes fenêtres d’appui pour les poses avec et sans correction. Les fenêtres sont déterminées à partir des 12 sommets bas de chaque patte dans le clip source, dans une bande de 10 mm au-dessus du sol. Le banc couvre des virages de 90° en avançant et une ligne droite. Le contrôleur de la scène de test applique la correction au GLB `RabbitWalkInPlace`.

[Mesures par patte](godot-verrouillage-lapin.json) · [Mesures des virages avec le clip seul](lapin-en-virage.md)
