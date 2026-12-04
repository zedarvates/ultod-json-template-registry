# Mammouth laineux · persistance du bât sur le GameServer

Le 4 décembre 2026, deux comptes ont rejoint Trammel sur le GameServer de test par TLS. PostgreSQL a appliqué la migration 113 avec les écritures synchrones et fsync activés. Les deux fichiers de région du banc ont été comparés octet par octet aux fichiers actuels du serveur. Le palefrenier a permis au cavalier d’adopter le mammouth n° 1.

| Sacoche | Objet | Instance | Avant déconnexion | Après reconnexion |
| --- | --- | ---: | ---: | ---: |
| Gauche | Potion de santé | 2607580022 | 5 | 5 |
| Droite | Épée de base | 1425559028 | 1 | 1 |

**Persistance réussie.** Le cavalier a chargé les sacoches par le protocole du jeu. Pendant sa déconnexion, PostgreSQL conservait les deux instances du côté attendu. Après une nouvelle authentification et le rappel du même mammouth, le serveur a rendu le contenu exact des deux sacoches.

**Vue du joueur 2.** Le second compte est resté connecté. Il a reçu la position du mammouth et l’annonce du cavalier en selle. À la déconnexion, le mammouth a disparu de sa liste de proximité. Après le rappel, il a reçu une nouvelle entité de la même espèce (129 avant, 142 après). Les captures viennent du rendu de test Godot piloté par les trames de ce compte, avec le GLB Acajou teinte 0.

**Défaut observé.** Après reconnexion, le serveur a répondu en interne `AlreadyMounted` à la nouvelle demande de monte. Le joueur 2 n’a pas reçu l’annonce attendue dans le délai du banc. La remise en selle visible et le déchargement final restent à vérifier sur la correction. La couleur et les accessoires appartiennent au GLB du banc ; ce parcours ne mesure pas leur réplication indépendante.

- [Vue du joueur 2 avant la déconnexion](joueur2-avant.png)
- [Vue du joueur 2 pendant la déconnexion](joueur2-absence.png)
- [Quantités, identifiants, trames du joueur 2 et empreintes des régions](mesures.json)
