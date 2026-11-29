# Famille `material-instance`

Templates strict-v1 décrivant des **instances de matériaux Unreal Engine** exportées depuis le projet *WoO2 — World of Oldcraft : Broken Sky* (build 3.1, 23 nov., « final »).

## Contenu

| Catégorie (`category_tag`) | Slugs | Contenu |
| --- | --- | --- |
| `characters` | 85 | Matériaux de personnages (races Human/DarkElf/LightElf/Orc/Draconid × classes Archer/Mage/Mender/Skirmisher, villageois) |
| `gear` | 16 | Équipement (arcs, lames, bâtons, boucliers, planeur, outils Rimcutter) |
| `mounts` | 18 | Montures (WarBoar, Wyrmling, RidingHorse, WhiteStag, Driftstone) |
| `environment` | 134 | Environnement (Flora, Highcrown, Village, Water, Stage) |

Chaque template est publié en `v1.0.0`, profil `strict-v1`, et référence le schéma
[`templates/schemas/material-instance/v1.0.0/schema.json`](../../schemas/material-instance/v1.0.0/schema.json).

## Champs de `spec`

| Champ | Type | Description |
| --- | --- | --- |
| `display_name` | string | Nom d'origine de l'instance (sans préfixe `MI_`) |
| `category_tag` | kebab | `characters` / `gear` / `mounts` / `environment` |
| `subcategory_tag` | kebab | Sous-dossier d'origine (ex. `human-f`, `war-boar`, `flora`) |
| `unreal_asset` | string | Chemin d'asset UE (`/Game/BrokenSky/...`) |
| `blend_mode`, `shading_model` | integer | Paramètres de surface d'origine |
| `textures` | map snake_case → chemin UE | Slots de textures (diffuse, normal, ORM…) |
| `colors` | map → `{r,g,b,a,hex}` | Paramètres de couleur HDR |
| `scalars` | map → number | Paramètres scalaires |
| `switches` | map → boolean | Interrupteurs de matériau |
| `properties` | object | Surcharges de base (`base_property_overrides`), `phys_material`, flags d'inclusion |
| `has_top_*`, `is_translucent`, `is_null` | boolean | Drapeaux d'export d'origine |

## Provenance

Correspondance exacte slug → fichier source (avec SHA-256 d'origine) : voir
[`CONVERSION-MATERIAL-INSTANCE-V1.json`](../../CONVERSION-MATERIAL-INSTANCE-V1.json) à la racine du dossier de livraison.
Le script de conversion reproductible est [`scripts/convert_material_instances.py`](../../scripts/convert_material_instances.py).

## Statut

Publication `strict-v1` expérimentale. `compatibility` est vide : la présence de ces
templates dans le registre ne certifie aucune intégration en jeu. Toute revendication
de compatibilité doit être documentée et validée séparément (voir `TEMPLATE-SPEC.md`).
