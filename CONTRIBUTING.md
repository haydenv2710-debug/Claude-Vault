# Contribuer et faire évoluer la mémoire

Merci d'aider à améliorer cette bibliothèque. Le but est qu'elle progresse avec
les retours réels, les exemples reproductibles et les corrections utiles.

## Ce que Claude doit faire lorsqu'il utilise ce dépôt

1. Lire `README.md`, puis les instructions pertinentes dans `skills/`.
2. Appliquer les méthodes et outils du dépôt au travail demandé.
3. Repérer les améliorations réellement utiles : nouvelle méthode, correction,
   exemple vérifié, script, test ou référence.
4. **Proposer** à l'utilisateur un résumé clair des changements qui pourraient
   être ajoutés au dépôt.
5. Demander à l'utilisateur de partager volontairement les éléments qu'il
   souhaite contribuer (fichiers créés avec Claude, scripts, captures,
   explications, résultats de tests ou leçons apprises).
6. Préparer une contribution propre, anonymisée si nécessaire, dans les bons
   fichiers, puis laisser l'utilisateur vérifier et publier.

L'utilisateur n'a pas à partager toute sa conversation, tous ses fichiers,
son historique, ni des données privées. Ne jamais transmettre ou publier des
données sans son accord explicite.

## Types de contributions utiles

- Exemples Roblox/Luau qui fonctionnent réellement.
- Captures de référence et résultats de comparaison dont l'utilisateur a le droit.
- Corrections de bugs avec étapes pour reproduire.
- Nouvelles méthodes de mesure, d'organisation ou de construction.
- Améliorations des scripts et outils, accompagnées d'explications.
- Leçons générales réutilisables, sans données personnelles.

## Format conseillé pour une leçon

Ajouter une entrée datée dans `apprentissage/AJOUTER-A-lecons-references.md` :

`AAAA-MM-JJ | Sujet | Problème observé | Méthode vérifiée | Résultat / limites`

Une leçon doit distinguer les faits testés des hypothèses. Ne pas présenter une
méthode comme vérifiée si elle n'a pas été testée.

## Avant de contribuer

- Vérifier que le contenu ne contient aucun mot de passe, jeton, clé API,
  identifiant privé, donnée personnelle ou information confidentielle.
- Vérifier que l'auteur a le droit de partager les fichiers, images, modèles,
  polices et autres ressources.
- Retirer les éléments tiers protégés ou obtenir l'autorisation nécessaire.
- Ne pas ajouter de données de conversation brutes sans consentement.
- Décrire les changements et les tests effectués.

## Publication

Les contributions peuvent être proposées par Pull Request ou ajoutées localement
puis publiées par le propriétaire du dépôt. La licence publique du projet
n'oblige personne à contribuer ni à partager des données.


## Proposer sur GitHub
1. Ouvrir une issue « Proposer une connaissance » ou créer une branche.
2. Ajouter uniquement les éléments sélectionnés et autorisés.
3. Lancer `python tools/valider_depot.py` et `python tools/mettre_a_jour_index.py`.
4. Ouvrir une Pull Request avec le modèle fourni.
5. Attendre les contrôles automatiques et la revue humaine avant fusion.

Les contrôles GitHub sont des aides, pas une garantie de sécurité, d'exactitude
ou de conformité des droits. Une contribution n'est intégrée à la mémoire
commune qu'après acceptation.
