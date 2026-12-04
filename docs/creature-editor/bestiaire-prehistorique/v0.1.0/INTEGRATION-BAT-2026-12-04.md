# Mammouth laineux · persistance des deux sacoches

Le 4 décembre 2026, sur Trammel, deux comptes ont rejoint un GameServer de test relié à PostgreSQL. Le serveur a démarré avec les fichiers de régions courants. Le palefrenier de test a permis au cavalier d’adopter le mammouth. L’identifiant persistant de l’animal était **1**.

| Sacoche et objet | Instance | Avant déconnexion | Après reconnexion |
| --- | ---: | ---: | ---: |
| Gauche · potion de santé | 559901103 | 5 | 5 |
| Droite · épée de base | 2281917057 | 1 | 1 |

Le cavalier a chargé chaque objet par le protocole d’inventaire. Pendant sa déconnexion, PostgreSQL conservait les deux lignes, avec le bon côté et la bonne quantité. Après sa reconnexion, le cavalier a rappelé le même animal, ouvert chaque sacoche puis récupéré ses objets. Le contenu final des deux sacoches était vide et l’inventaire du cavalier identique à son inventaire initial.

## Vue du joueur 2

Le second compte est resté connecté. Il a reçu la présence du mammouth, sa disparition puis son retour. Les deux clients ont reçu la même annonce de monte après le rappel et la même annonce de descente. Le rendu de test dans Godot utilise les événements du joueur 2 pour la présence, la position et la mise en selle. La robe Acajou, le tapis et les sacoches proviennent du GLB original, avec la teinte 0 choisie localement. Cet essai ne mesure pas la réplication des teintes ou du contenu privé vers le joueur 2.

- [Avant la déconnexion](joueur2-avant.png)
- [Pendant la déconnexion](joueur2-absence.png)
- [Après la reconnexion et la remise en selle](joueur2-apres.png)

## Portée

Le serveur de test utilise le registre JSON et la migration 113 du candidat de stockage. La base PostgreSQL isolée avait fsync et synchronous_commit activés. Les joueurs sont restés sur Trammel ; les deux fichiers de région sont identifiés par leurs empreintes dans les mesures. Le parcours couvre la déconnexion du cavalier et le rappel de l’animal dans le même processus serveur.

[Mesures, trames du joueur 2 et empreintes](mesures.json)
