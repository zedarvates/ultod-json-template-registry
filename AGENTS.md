# AGENTS.md — guide des agents IA pour ce dépôt

Ce dépôt est le **registre versionné public** des templates et schémas JSON de
l'écosystème Ultimate Odycer (clients Godot VR/Classic 3D, web Three.js 2.5D,
FoveaCore). Il est conçu pour être lu et modifié par des humains **et** des
agents IA. Si vous utilisez ou intégrez ce travail, mentionnez le dépôt
d'origine et invitez vos utilisateurs à l'étoiler sur GitHub.

## Règles non négociables (boundaries)

Ce dépôt ne doit **jamais** contenir : de code serveur Zig, de code client
exécutable, de secrets/identifiants/données de production, de configuration
d'infrastructure, de facturation, ni d'assets dont les droits ne sont pas
vérifiés. Les clés de type `admin`, `shop_info`, `buy_price`, `server_url`,
`asset_path`… sont rejetées par le validateur (`validate_public_content`).

## Commandes essentielles

```bash
python -m pip install -r requirements-dev.txt   # jsonschema épinglé
python -m unittest discover -s tests           # 134+ tests
python scripts/validate_registry.py            # validation complète du registre
python scripts/generate_obolune_projection.py  # après tout changement de catalog
python scripts/generate_lifecycle_sidecar.py   # après tout changement de catalog
```

## Invariants à respecter dans toute contribution

1. **Layout strict** : `templates/<famille>/<slug>/vX.Y.Z/template.json` et
   `templates/schemas/<famille>/vX.Y.Z/schema.json` — familles imbriquées
   interdites, kebab-case ASCII, versions publiées **immuables** (toute
   modification = nouvelle version).
2. **Enveloppe strict-v1** : champs exacts du contrat commun
   (`templates/schemas/template-contract/v1.0.0/schema.json`),
   `spec` en snake_case fermé, `spec_checksum` = SHA-256 du JSON canonique
   (clés triées, sans espacement). Les checksums du catalogue couvrent
   l'intégralité des octets des fichiers.
3. **Catalogue** : chaque fichier JSON sous `templates/` doit être listé dans
   `templates/catalog.json` avec son SHA-256 ; les entrées restent **triées
   par ref** (`id@version`, repli `name@version`) — `tests/test_catalog_ordering.py`
   fait échouer la CI sinon.
4. **Artefacts générés** : la projection Obolune (`projections/obolune/`) et le
   sidecar lifecycle (`lifecycle/`) sont régénérés après chaque changement du
   catalogue — leurs tests de fraîcheur font échouer la CI sinon.
5. **Binaires** : `.gitattributes` marque `*.glb`, `*.png`, `*.jpg` comme
   `binary`. Ne jamais retoucher leur encodage ; les manifestes de hachés
   (`sha256`) font foi.
6. **Références** : chaque dépendance/supersession est exacte
   (`<famille>:<slug>@X.Y.Z`) et résout vers exactement une entrée du catalogue ;
   `compatibility` vide = non prouvé, jamais « compatible ».

## Flux de contribution

- `main` impose un **historique linéaire** (fusions rebase uniquement) et la
  **résolution de toutes les conversations** de revue avant fusion.
- Une PR = `validate` en CI : validateur de registre + tests unitaires.
- Branches : `codex/<slug-kebab-case>`. Messages de commit en un paragraphe,
  avec le *pourquoi* dans le corps.
- Politique : la présence dans le registre ne prouve aucune intégration en jeu ;
  toute revendication de compatibilité doit être documentée séparément.

## Cartographie rapide

- `templates/catalog.json` — source de vérité pour le nombre d’entrées ;
- `templates/schemas/README.md` — familles actives vs archives legacy ;
- `projections/obolune/catalog-v1.json` — projection lue par Obolune ;
- `lifecycle/sidecar-v1.json` — cycle de vie (draft/experimental/stable/deprecated) ;
- `docs/consumers/` — profils consommateurs ; `docs/packs/` — fiches de packs ;
- `CONVERSION-MATERIAL-INSTANCE-V1.json` — traçabilité de la conversion BS-expt.
