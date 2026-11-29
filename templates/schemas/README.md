# Schémas de familles

Les schémas vivent sous `templates/schemas/<famille>/v<MAJOR>.<MINOR>.<PATCH>/schema.json`
(voir `TEMPLATE-SPEC.md`). Chaque schéma `strict-schema-v1` est un JSON Schema
Draft 2020-12 avec un `$id` stable `https://ultimateodycer.com/schemas/<famille>/<version>`,
composé avec le contrat commun
[`template-contract/v1.0.0`](template-contract/v1.0.0/schema.json) et refermé par
`additionalProperties: false`. Chaque fichier `schema.json` du dépôt est
catalogué dans `templates/catalog.json` et couvert par la CI
(`validate_registry.py` vérifie `$id`, la résolution locale des `$ref` et le SHA-256).

## Familles archivées (legacy, non référencées)

Les familles suivantes sont des **instantanés historiques** `legacy-unvalidated`.
Elles sont cataloguées et immuables, mais **aucun template strict ne les
référence** : elles sont conservées comme archives de traçabilité, pas comme
contrats actifs. Un consommateur strict doit les rejeter sauf adhésion explicite.
La présence de ces archives ne certifie aucune compatibilité.

| Famille archivée | Versions (profil) | Successeur actif |
| --- | --- | --- |
| `bulk-order` | 0.1.0 (legacy-unvalidated) | `bulk-orders` |
| `class` | 0.1.0, 0.2.0 (legacy-unvalidated) | `classes` |
| `example-quest` | 0.1.0 (legacy-unvalidated) | — (aucune) |
| `haptic` | 0.1.0 (legacy-unvalidated) | `haptics` |
| `item` | 0.1.0 (legacy-unvalidated) | `items` |
| `lineage` | 0.1.0 (legacy-unvalidated) | `lineages` |
| `planet` | 0.1.0 (legacy-unvalidated) | `planets` |
| `quest` | 0.1.0 (legacy-unvalidated) | `quests` |
| `race` | 0.1.0 (legacy-unvalidated) | `races` |
| `racial-trait` | 0.1.0 (legacy-unvalidated) | `racial-traits` |
| `rift` | 0.1.0 (legacy-unvalidated) | `rifts` |
| `skill` | 0.1.0 (legacy-unvalidated) | `skills` |
| `skill-system` | 0.1.0 (legacy-unvalidated) | — (aucune) |
| `solar-system` | 0.1.0 (legacy-unvalidated) | `solar-systems` |
| `spell` | 0.1.0 (legacy-unvalidated) | `spells` |

Ces familles « singulières » précèdent la consolidation vers les noms pluriels
actuels ; `example-quest` et `skill-system` n'ont pas de successeur direct et
restent des archives documentaires. Elles ne doivent pas être modifiées ni
promues : toute nouvelle publication doit utiliser la famille active
correspondante et le profil `strict-schema-v1`.
