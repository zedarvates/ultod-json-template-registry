# Lapin de garenne · virages en marchant

La scène Godot utilise le clip `RabbitWalkInPlace`. Le corps suit un arc de 90° à **5 cm/s** et s’oriente dans la direction du déplacement. La distance parcourue pilote la phase du clip.

Sur la ligne droite de référence, le glissement maximal en appui est de **4,2 mm**. En virage, **6 m** est le plus petit rayon testé sous 10 mm dans les deux sens.

| Rayon | Virage à droite | Virage à gauche |
| --- | ---: | ---: |
| 0,35 m | 97,8 mm | 94,0 mm |
| 0,6 m | 57,9 mm | 54,8 mm |
| 1 m | 35,6 mm | 33,5 mm |
| 1,5 m | 24,5 mm | 23,0 mm |
| 2 m | 19,0 mm | 17,8 mm |
| 4 m | 10,9 mm | 10,1 mm |
| 6 m | 8,3 mm | 7,8 mm |

La mesure retient le plus grand déplacement horizontal du centre des 12 sommets bas de chaque patte pendant un appui. Un appui couvre au moins six poses dans une bande de 10 mm au-dessus du sol. Le seuil de comparaison de 10 mm indique quels trajets restent proches de l’appui observé en ligne droite. Le test porte sur des virages en avançant sur sol plat avec le clip actuel.

[Mesures par patte](godot-virages-lapin.json) · [Essai en ligne droite et à la clôture](lapin-en-scene.md)
