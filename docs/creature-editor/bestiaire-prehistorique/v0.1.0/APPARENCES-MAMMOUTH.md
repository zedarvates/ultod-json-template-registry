# Robes et teintes du mammouth vues par le joueur 2

Le GameServer de test conserve la robe et la teinte de l’équipement dans PostgreSQL (migration 114). Il les envoie aux personnages proches dans le même monde. Le client Godot du témoin sélectionne le GLB Xéno à partir de la trame reçue et de l’identifiant de l’entité visible.

| Robe | Teinte | Tapis dans Godot | Avant déconnexion | Après reconnexion et rappel |
| --- | ---: | --- | --- | --- |
| Acajou | 0° | #336f71 | [Capture](joueur2-acajou-0-avant.png) | [Capture](joueur2-acajou-0-après.png) |
| Acajou | 75° | #453371 | [Capture](joueur2-acajou-75-avant.png) | [Capture](joueur2-acajou-75-après.png) |
| Givre | 0° | #a64e39 | [Capture](joueur2-givre-0-avant.png) | [Capture](joueur2-givre-0-après.png) |
| Givre | 75° | #76a639 | [Capture](joueur2-givre-75-avant.png) | [Capture](joueur2-givre-75-après.png) |

Le cavalier a choisi chaque apparence avant de se déconnecter. Le témoin est resté connecté. Après le rappel du même mammouth, le serveur lui a transmis une nouvelle entité avec les valeurs sauvegardées. Le cavalier n’a effectué aucune nouvelle sélection de couleur.

Chaque capture a été contrôlée contre l’empreinte du GLB et les neuf matériaux de l’export, dont le pelage, le tissu, le cuir et le bois. Le scénario a été exécuté sur Trammel avec les fichiers de régions courants. Le rendu provient du client de test Godot piloté par la session TLS du joueur 2.

[Trames, matériaux et empreintes des captures](apparences-mesures.json)
