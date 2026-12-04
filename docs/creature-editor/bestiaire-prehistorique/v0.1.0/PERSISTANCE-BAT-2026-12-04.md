# Mammouth laineux · persistance du bât sur le GameServer

**Essai du 4 décembre 2026, lot 0.1.0. Le GameServer a refusé le mammouth avant le chargement des sacoches. La persistance après reconnexion reste indéterminée.**

| Étape | Observation |
|---|---|
| Régions actuelles | Les deux fichiers du jour, marais de Verre et donjons de Trammel, étaient identiques octet pour octet aux fichiers sources. Le GameServer du 4 décembre a démarré avec ces régions. Le profil JSON du mammouth était présent avec l’empreinte du lot publié. |
| Deux joueurs | Deux sessions TLS authentifiées se sont vues dans Trammel. En contrôle, le cavalier et le joueur 2 ont reçu la montée puis la descente de horse_basic. |
| Invocation du mammouth | À la demande du même cavalier pour mammouth-laineux, le serveur a journalisé MountNotFound. Aucune des deux sessions n’a reçu l’annonce d’invocation attendue pendant les 12 secondes d’observation. Le banc a quitté avec le code 1. |
| Charge et reconnexion | Aucune des deux sacoches n’a pu être chargée. La déconnexion avec cargaison, la relecture des objets et la capture graphique depuis le joueur 2 n’ont donc pas été exécutées. |
| Contrôle indépendant du stockage | Dans une base PostgreSQL isolée, la migration 112 du candidat de stockage accepte le cheval et le lama. Elle rejette mammouth-laineux avec SQLSTATE 23514, contrainte owned_pack_animals_species_check. La transaction de contrôle a été annulée. |
| Ancien binaire de montures | Avec les mêmes régions actuelles, le binaire du 1er décembre s’arrête au démarrage avec UnknownRegionTargetKind (code 1). |

Les captures du premier lot restent celles de l’enclos ENet. Pour reprendre l’essai sur le GameServer, le même candidat devra reconnaître le profil de monte et fournir une identité de stockage persistante au mammouth.

[Empreintes des régions, binaires et profil, commandes et résultats réseau](persistance-bat-2026-12-04.json)
