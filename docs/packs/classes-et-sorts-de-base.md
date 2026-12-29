# Six classes et dix-huit compétences de départ

Choisissez une ligne. Ouvrez la classe et ses trois compétences puis téléchargez les quatre fichiers JSON bruts en conservant leurs chemins. Chaque compétence figure dans la liste ordonnée `dependencies` de la classe. Les emplacements 1 à 3 suivent cet ordre.

| Classe | PV | 1 · sans mana | 2 | 3 |
|---|---:|---|---|---|
| [Guerrier](../../templates/classes/starter-warrior/v1.0.0/template.json) | 145 | [Coup de taille](../../templates/spells/starter-sabre/v1.0.0/template.json) | [Fendoir](../../templates/spells/starter-cleave/v1.0.0/template.json) | [Cercle d’acier](../../templates/spells/starter-steel-ring/v1.0.0/template.json) |
| [Rôdeur](../../templates/classes/starter-ranger/v1.0.0/template.json) | 100 | [Flèche vive](../../templates/spells/starter-snap-shot/v1.0.0/template.json) | [Tir de précision](../../templates/spells/starter-long-shot/v1.0.0/template.json) | [Volée en éventail](../../templates/spells/starter-fan-shot/v1.0.0/template.json) |
| [Mage](../../templates/classes/starter-mage/v1.0.0/template.json) | 85 | [Étincelle](../../templates/spells/starter-spark/v1.0.0/template.json) | [Boule de feu](../../templates/spells/starter-fireball/v1.0.0/template.json) | [Nova de givre](../../templates/spells/starter-nova/v1.0.0/template.json) |
| [Prêtre](../../templates/classes/starter-priest/v1.0.0/template.json) | 105 | [Rayon d’aube](../../templates/spells/starter-ray/v1.0.0/template.json) | [Prière de renouveau](../../templates/spells/starter-renew/v1.0.0/template.json) | [Halo solaire](../../templates/spells/starter-halo/v1.0.0/template.json) |
| [Voleur](../../templates/classes/starter-rogue/v1.0.0/template.json) | 95 | [Coup de dague](../../templates/spells/starter-jab/v1.0.0/template.json) | [Pointe fulgurante](../../templates/spells/starter-lunge/v1.0.0/template.json) | [Tempête de lames](../../templates/spells/starter-knife-storm/v1.0.0/template.json) |
| [Paladin](../../templates/classes/starter-paladin/v1.0.0/template.json) | 155 | [Marteau de garde](../../templates/spells/starter-hammer/v1.0.0/template.json) | [Jugement](../../templates/spells/starter-judgement/v1.0.0/template.json) | [Second souffle](../../templates/spells/starter-resolve/v1.0.0/template.json) |

## Premier essai avec le Mage

1. Chargez la fiche `classes:starter-mage@1.0.0` et résolvez ses trois références dans le [catalogue](../../templates/catalog.json).
2. Testez Étincelle à 12 m devant le personnage. Le coût en mana est nul et le délai de réutilisation vaut 1,8 s.
3. Comparez Boule de feu à 20 m et Nova de givre à 4 m. La première vise un secteur étroit devant le mage. La seconde couvre 360° dans un rayon de 6 m. Les noms élémentaires décrivent le thème, sans effet supplémentaire implicite.
4. Vérifiez le refus d’un second lancement pendant le délai de réutilisation et contrôlez les ressources après reconnexion.

## Format et limites

Ces profils expérimentaux utilisent les schémas [classes](../../templates/schemas/classes/v1.2.0/schema.json) et [spells](../../templates/schemas/spells/v1.2.0/schema.json) v1.2.0. La durée, le moment de l’impact et le délai de réutilisation sont en secondes. La portée est en mètres et les angles sont en degrés. `heal_mult` exprime une fraction des PV maximum du lanceur. `damage_mult` multiplie les dégâts de référence. Les deux soins sont personnels.

Pour un royaume utilisant le [profil Warion](warion-classes-et-sorts.md), renommez les copies de classe en `<spec.id>.json` dans `templates/warion_classes/` et les sorts en `<slug>.json` dans `templates/warion_spells/`. Une classe de ce pack possède un identifiant distinct, par exemple `starter_mage`. Utilisez les mêmes versions côté client. Les entrées génériques existantes restent intactes.

Adaptez les champs `anim`, `sfx` et `icon` à votre client. Ils sont volontairement vides. Aucun média, objet initial ou exécutable fourni. Les valeurs sont des points de départ à tester. Le champ `compatibility` reste vide tant qu’une intégration en jeu n’a pas été vérifiée.

Pour partager une variante, attribuez-lui de nouveaux identifiants, ajustez les références, recalculez les empreintes et validez le catalogue conformément au [guide du registre](../../AGENTS.md).
