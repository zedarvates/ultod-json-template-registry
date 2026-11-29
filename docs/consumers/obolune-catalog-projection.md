# Projection catalogue Obolune — `projections/obolune/catalog-v1.json`

Obolune consomme une **projection en lecture seule générée** du catalogue du
registre. Le registre GitHub reste la source de vérité unique ; la projection
ne duplique aucune autorité et n'invente aucune compatibilité.

## Format

Un objet unique, déterministe (entrées triées par `ref`, aucun horodatage) :

| Champ | Origine |
| --- | --- |
| `ref` | `<family>:<slug>@<version>` pour les entrées strictes, `<name>@<version>` pour les entrées legacy sans identité de famille |
| `kind`, `family`, `slug`, `version` | champs exacts du catalogue |
| `maturity` | champ `status` du catalogue (`experimental` aujourd'hui) |
| `validation_profile` | profil déclaré (`strict-v1`, `strict-schema-v1`, `legacy-unvalidated`) |
| `intended_consumers` | consommateurs déclarés dans le catalogue ou le template |
| `compatibility` | copie exacte des preuves publiées ; **vide = non prouvé, pas compatible** |
| `dependencies` | références exactes lues dans les documents `template.json` strict-v1 |
| `provenance` | champ `provenance`/`source_file` du catalogue quand il existe |
| `docs_url` | lien permanent GitHub vers le fichier d'origine |
| `source` | `{file, sha256}` — référence source immuable vérifiée par la CI |

L'en-tête `source_of_truth` enregistre le `catalog_sha256` utilisé pour la
génération, ce qui permet d'auditer la fraîcheur de la projection.

## Régénération

```bash
python scripts/generate_obolune_projection.py
```

À exécuter après **chaque** changement de `templates/catalog.json` ou d'un
`template.json` strict-v1. Le test `tests/test_obolune_projection.py` fait
échouer la CI si la projection commitée n'est plus synchronisée avec le
catalogue.

## Limites

- La présence dans la projection ne prouve aucune intégration en jeu.
- `legacy-unvalidated` y figure tel quel : un consommateur strict doit le
  rejeter sauf adhésion explicite.
- La licence est celle du dépôt ; la projection n'ajoute aucun droit.
