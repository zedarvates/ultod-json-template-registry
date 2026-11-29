# Sidecar de cycle de vie — `lifecycle/sidecar-v1.json`

Métadonnées de cycle de vie **additives et générées** pour le registre
(OBOLUNE-02). Les versions publiées restent immuables et l'enveloppe
`strict-v1` n'est jamais modifiée : tout vit dans un sidecar régénéré
depuis le catalogue et une entrée curatoriale.

## Modèle de cycle de vie

`draft` → `experimental` → `stable` → `deprecated`

## Dérivation (aucune valeur inventée)

| Champ | Règle |
| --- | --- |
| `stage` | 1) remplacement curatoriel (`stage_overrides`) prioritaire ; 2) une entrée avec `superseded_by` est `deprecated` ; 3) sinon le champ `status` du catalogue s'applique. `draft` et `stable` ne proviennent **que** de l'entrée curatoriale. |
| `status_source` | `curated-override`, `supersession` ou `catalog-status` — traçabilité de la décision |
| `successor` / `supersedes` | copie exacte de `superseded_by` / `supersedes` du catalogue |
| `consumer_proof` | copie exacte du tableau `compatibility` du catalogue ; `unproven: true` quand vide — **jamais « compatible » par défaut** |
| `release_notes` | uniquement depuis l'entrée curatoriale `lifecycle/release-notes-v1.json`, clé exacte par référence |

## Entrée curatoriale

`lifecycle/release-notes-v1.json` — documenté, versionné, opt-in :

- `stage_overrides` : promotions `draft`/`stable`/`deprecated` justifiées ;
- `notes` : notes de version par référence exacte `<family>:<slug>@<version>`.

## Régénération

```bash
python scripts/generate_lifecycle_sidecar.py
```

À exécuter après chaque changement de `templates/catalog.json` ou de l'entrée
curatoriale. `tests/test_lifecycle_sidecar.py` fait échouer la CI si le sidecar
commité n'est plus synchronisé.

## Limites

- Le sidecar n'est pas une preuve d'intégration en jeu.
- Une entrée `deprecated` reste disponible et immuable ; la dépréciation est
  une information, pas une suppression.
- Le registre GitHub reste la source de vérité.
