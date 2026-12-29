# Registre de modèles JSON et de ressources 3D d’Ultimate Odycer

Ultimate Odycer est un écosystème de serveurs de jeu modulaires. Ce dépôt rassemble les modèles JSON qui décrivent du contenu, les schémas qui en définissent le format et des ressources 3D pour les éditeurs d’architecture et de créatures.

![Registre Ultimate Odycer](assets/banner-json-registry.jpg)

## Par où commencer ?

| Je veux… | Où aller | Quel fichier utiliser ? |
| --- | --- | --- |
| Trouver un modèle JSON pour un outil | [Catalogue des entrées versionnées](https://zedarvates.github.io/ultod-json-template-registry/) | Ouvrir la référence et choisir la version. Le [catalogue JSON](templates/catalog.json) fournit le chemin et l’empreinte du fichier. |
| Prototyper une classe | [Six classes et dix-huit compétences de départ](docs/packs/classes-et-sorts-de-base.md) | Choisir une fiche et ses trois compétences JSON, puis tester le profil dans son client. |
| Modifier une maison classique | [Galerie des bâtiments sur grille](templates/architecture-editor/GALERIE.md) | Choisir **Plan JSON**, télécharger le fichier brut `blueprint.json` et l’importer dans l’éditeur sur grille. |
| Modifier une tour ou un immeuble moderne | [Atelier d’architecture moderne](assets/architecture-editor/architecture-moderne-contemporaine/README.md) | Télécharger `recette.json`, puis choisir **Ouvrir un projet JSON** dans « Bâtiment depuis une référence ». Ces exemples se consultent directement dans l’atelier, hors catalogue. |
| Examiner une porte, un mur ou une dalle en 3D | [Pièces de l’éditeur](assets/architecture-editor/parts/editor-selection-v1/README.md) · [Volumes simples cotés](assets/architecture-editor/parts/base-modulaire-v1/README.md) | Choisir le GLB de la pièce ou ouvrir [l’assemblage dalle–porte](assets/architecture-editor/parts/editor-selection-v1/raccord-v1/README.md). Chaque kit précise son origine, les contrôles réalisés et les conditions de réutilisation connues. |
| Adapter une créature dans Xéno | [Galerie des créatures](docs/creature-editor/GALERIE.md) | Ouvrir la fiche de la variante pour trouver sa recette, ses dépendances et, lorsqu’il est disponible, son export GLB. |
| Parcourir les 62 profils de plantes du registre | [Bibliothèque PlantLab](docs/packs/plantlab-library.md) | Choisir le profil éditable, ses fichiers compagnons et le GLB de la plante. |
| Prototyper une clairière | [Recettes et modèles PlantLab](docs/packs/plantlab-clearing.md) | Ouvrir les trois profils dans PlantLab ou importer les deux pins GLB dans une scène. |

## Créer son MMORPG avec Codex

Choisissez un prompt en anglais, puis copiez son contenu dans une nouvelle conversation Codex. Vous pouvez répondre en français.

- [Version express](docs/prompts/codex-mmorpg-express-v5.txt) pour essayer une idée et définir les 15 premières minutes.
- [Version complète](docs/prompts/codex-mmorpg-v5.txt) pour préparer les scènes, adapter les modèles JSON et tester le jeu en solo et à plusieurs.
- [Last Rain · western de science-fiction · édition complète 1.1](docs/prompts/codex-last-rain-v1.txt) pour construire un premier parcours entre une gare partagée et un train privé.

[Prévisualiser, copier ou télécharger les trois prompts sur le site Ultimate Odycer](https://ultimateodycer.com/fr/templates/#codex-mmorpg) · [English page](https://ultimateodycer.com/templates/#codex-mmorpg)

### Exemple jouable à construire · Last Rain

Un train traverse le désert avec la dernière réserve d’eau de la ville. Tirez sur une vanne pour dégager la voie et sauver un équipier. Combien d’eau restera-t-il à l’arrivée ?

[Ouvrir Last Rain sur le site](https://ultimateodycer.com/fr/templates/#last-rain), copier le prompt anglais dans Codex, puis ajouter par exemple cette réponse en français.

> J’ai déjà un personnage et un panorama à 360° de la gare. Garde-les intacts. Dans Godot, commence par un combat de 90 secondes en volumes simples. Fais-moi essayer les deux variantes, avec et sans pompe de récupération. Attends mon avis avant de produire les ressources.

Last Rain s’utilise seul. Il reprend les neuf étapes du prompt complet, du premier entretien à la livraison jouable. Il détaille sept séquences de jeu, trois origines, trois classes et quatre quêtes, dont la dernière donne une raison de revenir. Il inclut la reprise dans un autre chat, les sept contrôles WebAdmin et les cinq campagnes de tests. Il demande de tester la gare publique avec trois comptes, puis de vérifier qu’un duo et un joueur seul restent dans deux trains distincts. Son exemple JSON sert à préparer la séparation tête, corps et vêtements et à réutiliser les murs et les portes dans la clinique. Gardez cette fiche de conception hors des données du serveur.

### Vous avez déjà commencé votre jeu ?

Utilisez le même prompt avec votre dossier de projet ouvert dans Codex, ou joignez ce que vous avez déjà, même une carte, une capture ou quelques fichiers JSON. Ajoutez par exemple cette consigne au prompt avant de l’envoyer.

> Reprends mon projet Godot. Mon port, les déplacements et l’inventaire fonctionnent déjà. Je veux que deux joueurs puissent réparer le ferry ensemble. Garde mon contrôleur et mes sauvegardes. Commence par un état des lieux en lecture seule et attends mon accord avant de modifier les fichiers.

Codex doit d’abord identifier ce qui existe et ce qui reste à vérifier. Pour ce ferry, le test consiste à vérifier que le matériau est débité une seule fois, que les deux joueurs voient la réparation et qu’elle persiste après reconnexion. Pour obtenir uniquement un diagnostic, ajoutez **« Audit uniquement, sans modification »**.

### Tester avant de produire les ressources

Demandez d’abord une **greybox**, une petite scène jouable faite de volumes simples. Le premier écran sert à tester les commandes et les conséquences d’un choix. Le second permet de comparer le récit, les quêtes et les pistes visuelles à vos images de référence.

> Fais-moi essayer les deux destinations du ferry. Je veux d’abord tester une réparation simple, puis une version qui demande du timing. Propose quatre auteurs pour l’univers, les personnages, les quêtes et la cohérence. Garde la production des modèles en attente de mon accord.

Vous pouvez aussi choisir un seul auteur ou ajouter deux rôles pour les cinématiques et la progression. Selon les outils disponibles, StoryCore peut conserver le scénario et le découpage des scènes. Les validations du gameplay, du récit et de la direction artistique restent séparées. La production de la première ressource demande un accord précis.

### Reprendre dans un nouveau chat

Les trois prompts tiennent un carnet de projet local une fois le travail autorisé. Les décisions confirmées y restent distinctes des hypothèses et des pistes abandonnées. Le carnet indique aussi les fichiers touchés, les tests effectués, les blocages et la prochaine étape.

1. Dans le chat actuel, dites **« Sauvegarde la progression »**. Vérifiez le chemin et l’identifiant du point de reprise indiqués par Codex.
2. Ouvrez le même dossier de jeu dans un nouveau chat. Si vous changez de machine, transférez aussi le projet et le carnet par un moyen privé.
3. Envoyez ce message en adaptant le chemin si nécessaire.

> Lis `.uo-project/RESUME.md`, puis compare-le au projet actuel. Résume mes choix confirmés, les progrès vérifiés et les écarts. Reprends la prochaine étape convenue sans refaire l’entretien, puis actualise le carnet. Demande-moi uniquement les décisions qui manquent.

Si le dernier point est illisible, Codex cherche la version précédente dans `.uo-project/PREVIOUS.md`. En lecture seule, conservez la fiche fournie dans le chat et joignez-la à la conversation suivante. Le [modèle vierge](docs/prompts/RESUME.md) peut aussi servir à reprendre un projet ancien. Gardez les fiches remplies privées et sauvegardez séparément les sources, les ressources et les données du jeu.

### Vous partez de zéro ?

**Exemple de réponse aux trois premières questions**

> Je me réveille sur un port flottant après une tempête. Je veux réparer des bateaux et faire du commerce sans combat. J’aimerais qu’un autre joueur m’aide à remettre un ferry à l’eau.

**Quand Codex propose les deux ouvertures, précisez votre choix.**

> Je choisis une cinématique de 12 secondes. On suit une voile déchirée jusqu’à mon établi, puis je prends les commandes. À la remise à l’eau du ferry, propose une courte scène que chacun peut passer. Cherche les modèles JSON compatibles pour la réparation et la récompense. Montre-moi les adaptations avant de construire.

Codex doit proposer un parcours jouable et distinguer les modèles trouvés, ceux à adapter et les éventuels brouillons. Le plan de scène appartient à votre projet. La présence d’un modèle dans le [catalogue](templates/catalog.json) ne garantit pas sa prise en charge par votre serveur.

## Exemple à essayer

Ouvrir la [fiche du léopard Or](templates/xeno-editor/leopard-or/v0.1.0/README.md). **Recette** donne les paramètres de l’éditeur. **Catalogue des pièces** décrit les composants. **Export GLB** ouvre le modèle assemblé. La capture Godot montre le résultat du réimport en pose statique.

## Que garantit une version publiée ?

Le profil de validation indique les contrôles appliqués aux données. Le champ `compatibility` consigne les vérifications faites par un consommateur précis. Pour savoir si une créature a été animée ou si un bâtiment a été chargé dans un client, consulter les essais de la version concernée. [Guide de réutilisation](docs/editor-reuse.md) · [Contrat des templates](TEMPLATE-SPEC.md) · [Règles de versionnement](VERSIONING.md)

## Historique du registre

<details>
<summary>Couverture des archives, migrations et publications</summary>

The registry now accounts for all 4,047 legacy JSON sources exactly once. Migration reports classify 2,706 sources as strict-v1 replacements, 1,271 as legacy-only authoritative runtime data, 9 as legacy-only narrative material, and 61 historical manual-review cases. `MANUAL-REVIEW-RESOLUTIONS-V1.json` closes all 61 manual cases without guessing identities or inventing strict compatibility.

Strict-v1 publication is not runtime compatibility evidence. Compatibility records stay empty until a specific consumer adapter passes its own typed parsing, link-closure, and isolated load proofs; the first such records are now published (see the 2026-11-29 update below). Hash-only and ordinal placeholder identities are never promoted to strict-v1.

The current Zig candidate-link audit is intentionally non-authoritative: 219 exact source paths, 5 unique basenames, 1 unique ID, 3 ambiguous spell names, and 2,085 missing mappings. The three ambiguous names (`chain-lightning`, `fireball`, and `frost-nova`) occur under multiple server class directories and are not guessed. See `ZIG-LINK-CANDIDATES-V1.json`; it explicitly sets `compatibility_claimed` to `false`.

### Raw-catalog consumer update (2026-10-10)

The optional legacy class schema `0.2.0` accepts string/object/null
specialization items without rewriting published snapshots. See
[the .NET 8 consumer profile](docs/consumers/godot-net8-catalog-loading.md)
for scoped fixture evidence and its limits. This does not change strict-v1
contracts or certify the public legacy collection as runtime-compatible.

### The Duke — Action Hero class pack (2026-10-11)

[The Duke pack](docs/packs/the-duke.md) adds a declarative class egg,
15 active abilities (including three trash-talk provocations), four passives,
and three specialization chains of 12 talents. The 57 new templates have exact
catalog references and empty compatibility records. This is an experimental
content pack; in-game unlocking, balance, effects and assets remain unverified.
Optional spells/classes schemas 1.1.0 retain all published 1.0.0 contracts.

### Registry update — BS-expt pack, Obolune surfaces and first compatibility proofs (2026-11-29)

- **Pack material-instance BS-expt** : [253 instances de matériaux](templates/material-instance/README.md) converties depuis l'export Unreal Engine du projet WoO2 *World of Oldcraft: Broken Sky*, avec schéma de famille `strict-schema-v1` et traçabilité complète ([fiche de pack](docs/packs/brokensky-bs-expt.md)) — chaque instance étant publiée en v1.0.0 puis republiée en v1.0.1 avec sa preuve.
- **Surfaces Obolune (issues #18 et #19)** : projection catalogue générée en lecture seule ([`projections/obolune/`](docs/consumers/obolune-catalog-projection.md)) et sidecar de cycle de vie généré ([`lifecycle/`](docs/consumers/lifecycle-sidecar.md)) — draft/experimental/stable/deprecated, supersession, preuves consommateur et notes de version opt-in. Des tests de fraîcheur CI garantissent leur synchronisation.
- **Premières preuves de compatibilité réelles** : le consommateur typé [`python-strict-loader`](docs/consumers/python-strict-loader-v1.md) a vérifié 253/253 templates material-instance (enveloppe, schéma, checksum, fermeture des liens) ; chaque template est republié en v1.0.1 avec l'enregistrement `compatibility` rempli, la v1.0.0 immuable restant `superseded_by`. Validation de données uniquement : aucun rendu ni gameplay n'est revendiqué.
- **Galerie web** : [catalogue consultable en ligne](https://zedarvates.github.io/ultod-json-template-registry/), générée à chaque push et déployée par GitHub Actions.
- **Durcissement** : entrées du catalogue triées par référence (verrouillé par test), gardes binaires `*.glb`/`*.png`/`*.jpg`, actions CI épinglées par SHA, Dependabot hebdomadaire, et guides [`AGENTS.md`](AGENTS.md) / [`llms.txt`](llms.txt) pour les agents IA.

</details>

### Validation profiles

- `legacy-unvalidated` preserves published `v0.1.0` snapshots and applies JSON, public-policy, catalog, and checksum checks only.
- `strict-v1` requires the common envelope, an exact family schema, canonical references, declarative authority, and full link validation.
- `strict-schema-v1` requires a valid Draft 2020-12 schema, a stable `$id`, local reference closure, and catalog integrity.

Legacy presence is not compatibility evidence. Strict consumers must reject legacy entries unless they explicitly opt in.

## Purpose

This repository provides a public, traceable home for shared and specialized JSON templates, especially for:

- the Godot VR MMORPG client;
- the Godot Classic 3D MMORPG client;
- the Three.js 2.5D web client;
- the FoveaCore FPS-RPG Online client;
- content and configuration tools that consume these templates.

## Boundaries

This repository must not contain:

- Zig server source code;
- executable client code;
- secrets, credentials, or production data;
- infrastructure, billing, or commercial configuration;
- exports or assets whose rights have not been verified.

A template present in this registry does not prove end-to-end integration. Any compatibility claim must be documented and validated separately.

## Organization

<details>
<summary><b>Repository structure</b></summary>

```text
templates/
  catalog.json
  schemas/
    <schema-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        schema.json
        README.md
  haptics/
    <model-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  avatars/
    <preset-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  biomes/
    <biome-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  achievements/
    <collection-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  events/
    <event-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  guilds/
    <configuration-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  locations/
    <location-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  houses/
    <blueprint-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  names/
    <culture-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  styles/
    <style-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  rifts/
    <rift-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  party/
    <configuration-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  mentorship/
    <path-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  marriage/
    <union-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  social-events/
    <event-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  dungeons/
    <dungeon-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  paragons/
    <configuration-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  bosses/
    <boss-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  masterpieces/
    <creation-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  recipes/
    <recipe-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  creatures/
    <creature-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  generated-content/
    manifest/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
    quests/
      <quest-name>/
        v<MAJOR>.<MINOR>.<PATCH>/
          template.json
          README.md
  prologues/
    <prologue-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  quests/
    <quest-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
  professions/
  gods/
  energy/
  ai/
  rts/
  blueprints/
  divine-system/
  abilities/
    <ability-name>/
      v<MAJOR>.<MINOR>.<PATCH>/
        template.json
        README.md
```

</details>

### Dossiers racine

| Dossier | Statut |
| --- | --- |
| `templates/` | Catalogue, familles de templates et schémas — source de vérité, validée par la CI |
| `assets/` | Assets d’éditeur (GLB, PNG, manifestes) référencés par les recettes publiées |
| `docs/` | Documentation, galeries et preuves de revue |
| `projections/` | Projections générées en lecture seule (Obolune) — fraîcheur vérifiée par la CI |
| `lifecycle/` | Sidecar de cycle de vie généré et entrée curatoriale — fraîcheur vérifiée par la CI |
| `scripts/` | Outils de génération, migration et validation |
| `tests/` | Tests unitaires exécutés par la CI |
| `atelier/` | Ancien emplacement de l’architecture moderne : redirection conservée vers `assets/architecture-editor/`, non catalogué |

The initial selection details and exclusions are documented in [SOURCE_AUDIT.md](SOURCE_AUDIT.md).

Exhaustive coverage and audit status by family are tracked in [AUDIT-COVERAGE.md](AUDIT-COVERAGE.md) and [AUDIT-COVERAGE.json](AUDIT-COVERAGE.json).

## Links

Projet de [zedarvates](https://github.com/zedarvates). Vous pouvez soutenir le registre en lui donnant une [étoile sur GitHub](https://github.com/zedarvates/ultod-json-template-registry/stargazers).

- [Ultimate Odycer website](https://ultimateodycer.com)
- [Discord](https://discord.gg/Mdcdjb6bU)
- [YouTube](https://www.youtube.com/@ProUltimateServeur)
- [Catalog gallery (GitHub Pages)](https://zedarvates.github.io/ultod-json-template-registry/)
- [AI agent guide (AGENTS.md)](AGENTS.md) · [LLM index (llms.txt)](llms.txt)
- [Template specification](TEMPLATE-SPEC.md)
- [Versioning policy](VERSIONING.md)

## Versioning

The registry follows semantic versioning per template. Detailed rules are available in [VERSIONING.md](VERSIONING.md).

The conventions for creating a compatible template are defined in [TEMPLATE-SPEC.md](TEMPLATE-SPEC.md).

## License

The original schemas, templates, and documents in this registry are distributed under the Apache-2.0 license. This license does not cover the proprietary Zig server, hosted services, production data, third-party assets, or commercial Ultimate Odycer components.

## Éditeur d’architecture — Old School 90s MMORPG Like

[**Voir la galerie des architectures en images**](templates/architecture-editor/GALERIE.md).

[Parcourir les recettes versionnées et leurs captures](templates/architecture-editor/README.md).
Les fichiers HouseBlueprint sont téléchargeables séparément pour l’import
dans l’éditeur.

Maison 0160 v1.7.0 : [captures complémentaires dans Trammel privé](templates/architecture-editor/uo-0160/v1.7.0/README.md), avec parallax de proximité et contrôle de l’éclairage intérieur.
