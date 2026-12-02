# Animations des modèles sources de la faune Xéno

Les 16 recettes Xéno de revue identifient les GLB animés d’origine par leur SHA-256. Godot a chargé ces fichiers et mesuré 65 poses par clip, en suivant les quatre pieds dans le repère de la racine. L’assemblage issu du génome reste une pose statique. L’essai couvre l’import et les poses d’animation. Les appuis au sol, les collisions et le déplacement en jeu demandent un test en scène.

## Lapin de garenne

Le clip `RabbitWalk` avance la racine de 36 cm vers l’avant pendant les 7,2 secondes du cycle. Le clip `RabbitWalkInPlace` retire la progression longitudinale linéaire et conserve le mouvement des pieds par rapport à la racine. La variante revient à la position de départ et convient à une scène qui pilote elle-même la translation.

[Modèle animé avec marche sur place](lapin-de-garenne-sur-place.glb) · [Mesures et empreintes](godot-motion.json)

[Essai en scène du lapin · appuis et clôture](lapin-en-scene.md)

[Essai du lapin en virage](lapin-en-virage.md)

[Verrouillage des appuis du lapin en virage serré](lapin-appuis-serres.md)

## Mesures

| Créature | Clip | Durée | Écart maximal du pied par rapport à la première pose dans le repère de la racine | Translation de la racine sur le cycle |
| --- | --- | ---: | ---: | ---: |
| Âne de bât | `AneWalk` | 1.40 s | 33.6 cm | 0.0 cm |
| Âne des prés | `AneWalk` | 1.40 s | 33.6 cm | 0.0 cm |
| Bouc des roches | `CaprinWalk` | 1.40 s | 24.0 cm | 0.0 cm |
| Brebis bise | `SheepWalkReview` | 6.40 s | 8.1 cm | 0.0 cm |
| Chèvre des haies | `CaprinWalk` | 1.40 s | 24.0 cm | 0.0 cm |
| Cochon des clos | `PorcinWalk` | 1.40 s | 18.5 cm | 0.0 cm |
| Coursier des aurores | `HorseWalk` | 7.60 s | 22.6 cm | 0.0 cm |
| Lama de bât | `LamaWalk` | 1.40 s | 33.6 cm | 0.0 cm |
| Lama des hauts prés | `LamaWalk` | 1.40 s | 33.6 cm | 0.0 cm |
| Lapin de garenne | `RabbitWalk` | 7.20 s | 7.3 cm | 36.0 cm |
| Mule de bât | `MuleWalk` | 1.40 s | 37.0 cm | 0.0 cm |
| Mule des cols | `MuleWalk` | 1.40 s | 37.0 cm | 0.0 cm |
| Ronge-braise | `HorseWalk` | 7.60 s | 22.6 cm | 0.0 cm |
| Taureau roux | `BovineWalk` | 1.40 s | 34.3 cm | 0.0 cm |
| Truie des vergers | `PorcinWalk` | 1.40 s | 18.5 cm | 0.0 cm |
| Vache pie | `BovineWalk` | 1.40 s | 34.3 cm | 0.0 cm |
| Lapin de garenne · marche sur place | `RabbitWalkInPlace` | 7.20 s | 7.3 cm | 0.0 cm |
