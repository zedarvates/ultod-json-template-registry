# Marche sur place du lapin · appuis et clôture

Dans une scène Godot 4.8, un corps physique pilote le déplacement du GLB `RabbitWalkInPlace`. Le parcours avance à 0,05 m/s. La phase du clip suit la distance réellement parcourue.

- **Appuis en marche.** Le lapin parcourt 36 cm sur un cycle de 7,2 s. Le glissement maximal des quatre pattes en appui est de **4.2 mm**. Le contrôle utilise 12 sommets bas par patte et une bande de 10 mm au-dessus du sol.
- **Clôture.** Le corps est arrêté à **0.8 mm** du bord de la clôture. L’arrêt est suivi de **97** sondes de collision positives. La phase du clip reste fixe à l’arrêt.
- **Animation seule.** Avec la racine fixe et le clip de marche joué en continu, le glissement atteint **74.1 mm**. Le contrôleur suspend donc la marche lorsque le lapin reste immobile.

Le parcours couvre une ligne droite et une clôture sur un sol plat, dans la scène d’essai locale. Les mesures d’appui concernent les sommets échantillonnés.

[Rapport JSON](godot-scene-lapin.json) · [GLB vérifié](lapin-de-garenne-sur-place.glb)
