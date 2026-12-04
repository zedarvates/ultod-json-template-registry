# Classes et compétences de Warion RE

Le profil Warion RE contient neuf classes et vingt-cinq compétences. Les modèles sont dans `templates/classes/warion-*/v1.0.0/` et `templates/spells/warion-*/v1.0.0/`. Les deux familles utilisent leur schéma v1.2.0.

Dans le projet Godot de l’exercice, copier chaque document de classe dans `res://data/warion/classes/` et chaque compétence dans `res://data/warion/spells/`, avec un nom de fichier distinct. Le client relit les dossiers au démarrage. Le champ `spec.id` de la classe est l’identifiant conservé en sauvegarde. Les références versionnées de `dependencies` déterminent les compétences des touches 1 à 3, dans cet ordre.

Pour créer une variante du Clerc, copier sa fiche sous un nouveau nom, attribuer un nouvel `id`, un nouveau `slug` et un nouveau `spec.id`, puis ajuster `base_hp`, `run_speed`, `attack_mod` et les objets de départ. Pour lui donner un nouveau soin, dupliquer la Bénédiction de soins, choisir ses identifiants, ajuster `heal_mult` (fraction des PV maximum), `mana_cost` et `cooldown` (secondes), puis placer sa référence exacte dans la fiche de classe. Les durées sont en secondes, la portée en mètres et les angles en degrés. Les clés d’animation, de son et d’icône désignent des ressources locales du client.

Avant publication, calculer `spec_checksum`, inscrire les fichiers au catalogue et régénérer les projections selon le guide du dépôt. Chaque version publiée est immuable. Le choix de classe en ligne et la résolution du combat par le serveur Zig ont leurs propres contrats.

L’Herboriste est fourni avec 93 PV de base et un sort, Infusion. La fiche du sort fixe le soin à 42 % des PV maximum, le coût à 24 points de mana et le délai de réutilisation à 12 secondes.
