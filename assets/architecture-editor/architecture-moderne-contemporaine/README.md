# Architecture moderne et contemporaine

Ces exemples sont des bases éditables pour l’atelier **Bâtiment depuis une référence**. Dans cet atelier, utiliser « Ouvrir un projet JSON » ; chaque image provient du rendu de la recette correspondante.

| Gratte-ciel — 33 étages | Immeuble contemporain — 5 étages |
| --- | --- |
| [![Gratte-ciel](gratte-ciel-1/apercu.png)](gratte-ciel-1/apercu.png)<br>[Recette v1.0.1](gratte-ciel-1/v1.0.1/recette.json) | [![Immeuble contemporain](immeuble-contemporain-1/apercu.png)](immeuble-contemporain-1/apercu.png)<br>[Recette v1.0.1](immeuble-contemporain-1/v1.0.1/recette.json) |

Chaque recette v1.0.1 porte son propre identifiant. Pour migrer un projet historique, utiliser le chemin du fichier d’origine. Les deux originaux portaient l’identifiant `tour_reference_01`.

| Recette historique | Identifiant depuis v1.0.1 |
| --- | --- |
| [Gratte-ciel](gratte-ciel-1/recette.json) | `gratte_ciel_1` |
| [Immeuble contemporain](immeuble-contemporain-1/recette.json) | `immeuble_contemporain_1` |

Vérification locale dans l’atelier « Bâtiment depuis une référence » : les deux recettes v1.0.1 ont été ouvertes successivement puis réexportées. Les JSON réexportés conservent leurs identifiants distincts et leurs 33 et 5 étages respectifs.

Format `uo.reference-building/v1`, distinct de HouseBlueprint. Ces fichiers restent hors du catalogue du registre : aucun adaptateur HouseBlueprint, chargement serveur, rendu Godot ou VR n’est établi par ces images. Leurs copies historiques restent accessibles à l’ancien emplacement.

[Architecture classique](../../../templates/architecture-editor/GALERIE.md) · [Pièces de base](../parts/base-modulaire-v1/README.md) · [Guide de réutilisation](../../../docs/editor-reuse.md) · [Accueil](../../../README.md)
