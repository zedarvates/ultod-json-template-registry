# python-strict-loader — profil consommateur v1.0.0

Ce profil décrit un consommateur strict du registre, publié avec le pack
material-instance. Il ne modifie pas l'enveloppe strict-v1 et ne publie aucun
code serveur ou client privé : l'adaptateur vit dans
[`scripts/verify_strict_consumer.py`](../../scripts/verify_strict_consumer.py).

## Ce que le consommateur vérifie

Pour chaque template `strict-v1` du périmètre :

1. décodage JSON strict (clés dupliquées et nombres non finis rejetés) ;
2. enveloppe commune exacte (`contract_version` 1.0.0, autorité déclarative) ;
3. identité de l'enveloppe face au chemin publié (famille, slug, version) ;
4. validation **typée** du `spec` contre le schéma de famille exact
   (Draft 2020-12, résolution locale des références, aucun accès réseau) ;
5. checksum canonique du `spec` recalculé et comparé ;
6. fermeture de liens : chaque dépendance résout vers exactement une entrée
   du catalogue ;
7. la référence `$schema` correspond au `schema_file` catalogué.

## Preuve publiée — material-instance BS-expt

Le 2026-11-29, l'adaptateur a vérifié **253/253** templates
`material-instance` v1.0.0 du pack BS-expt sans échec. Le rapport machine
est publié :
[`python-strict-loader-material-instance-report.json`](python-strict-loader-material-instance-report.json).

Chaque template a été republié en **v1.0.1** avec un enregistrement
`compatibility` identique, `spec` inchangé (même `spec_checksum`) :

```json
{
  "consumer": "python-strict-loader",
  "version": "1.0.0",
  "verified_at": "2026-11-29T10:35:36Z",
  "evidence": "docs/consumers/python-strict-loader-v1.md"
}
```

La v1.0.0 reste immuable et est marquée `superseded_by` dans le catalogue ;
le sidecar lifecycle la classe `deprecated`. Les vérifications ont porté sur
les specs v1.0.0, identiques octet pour octet aux specs v1.0.1 republiées.

## Reproduire

```bash
python scripts/verify_strict_consumer.py --families material-instance
python scripts/verify_strict_consumer.py --families cosmetic
```

Code de sortie 0 si et seulement si tout le périmètre passe toutes les
vérifications.

## Limites

- **Validation de données uniquement** : aucun chargement runtime, rendu,
  collision, animation ou intégration en jeu n'est revendiqué.
- Les schémas résolvent localement ; le consommateur n'effectue aucun accès
  réseau et ne distribue aucun secret.
- La preuve couvre le périmètre déclaré (famille `material-instance`, 253
  templates) à l'instant de la vérification ; elle ne s'étend ni aux autres
  familles, ni aux versions futures non re-vérifiées.
