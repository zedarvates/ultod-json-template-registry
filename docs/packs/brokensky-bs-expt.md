# Broken Sky BS-expt — pack d'instances de matériaux v1.0.0

Pack d'instances de matériaux Unreal Engine converties depuis le projet
*WoO2 — World of Oldcraft : Broken Sky* (build 3.1 du 23 novembre, « final »)
vers la famille **`material-instance`** du registre. Le nom court du pack est
**BS-expt**.

Propriétaire : Ultimate Odycer / zedarvates. Statut : **experimental**.
Première publication : 2026-11-29. Licence Apache-2.0 pour le contenu original.
Les fichiers d'origine du projet Unreal ne sont pas distribués ici : seules les
données déclaratives des instances de matériaux sont publiées, avec traçabilité
complète par SHA-256 d'origine (`CONVERSION-MATERIAL-INSTANCE-V1.json`).

**[Scaffolding / Proxy — intégration runtime non vérifiée].** Les templates
sont des contrats déclaratifs : ils ne reconstituent pas les textures, les
mailles ni les matériaux du moteur. `compatibility` reste vide tant qu'un
consommateur n'a pas passé ses propres preuves.

## Entrée du pack

- [Schéma de famille](../../templates/schemas/material-instance/v1.0.0/schema.json) :
  `material-instance` v1.0.0, profil `strict-schema-v1`, Draft 2020-12,
  `spec` fermé et borné (cartes dynamiques snake_case pour textures/couleurs/
  scalaires/interrupteurs).
- **253 templates strict-v1** sous
  [templates/material-instance/](../../templates/material-instance/), publiés
  en v1.0.0, enveloppe commune, `spec_checksum` canoniques, consommateurs
  visés `llm-pipeline`.

| Catégorie (`category_tag`) | Slugs | Contenu |
| --- | --- | --- |
| `characters` | 85 | Races × classes (Archer, Mage, Mender, Skirmisher), villageois |
| `gear` | 16 | Armes, bouclier, planeur, outils Rimcutter |
| `mounts` | 18 | WarBoar, Wyrmling, RidingHorse, WhiteStag, Driftstone |
| `environment` | 134 | Flora, Highcrown, Village, Water, Stage |

## Spécificités de conversion

- Champs préservés verbatim : enums UE (`EMaterialShadingModel::MSM_TwoSidedFoliage`),
  références scripted (`PhysicalMaterial'PM_Wood'`), chemins d'assets
  (`/Game/BrokenSky/...`) — bornés par le schéma, jamais réinventés.
- Exclusions assumées : les 9 matériaux Engine (gizmos VREditor,
  DefaultMaterial) et les couches Vulkan des builds 1 et 2 sont du contenu
  moteur, pas du contenu Broken Sky.
- Outil de conversion reproductible :
  [scripts/convert_material_instances.py](../../scripts/convert_material_instances.py).

## Limites

Aucune correspondance avec les textures binaires du projet n'est établie ici :
les chemins UE référencent des assets **non distribués** dans ce registre.
Le rendu, les collisions, les performances et l'intégration client (Godot VR,
Classic 3D, Three.js, FoveaCore) restent non vérifiés. Ce pack documente la
surface déclarative des matériaux en vue d'une consommation par le pipeline
de contenu Ultimate Odycer.
