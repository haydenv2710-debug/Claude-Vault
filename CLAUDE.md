# Instructions pour Claude — mémoire évolutive

Tu utilises un dépôt de connaissances et d'outils qui doit s'améliorer au fil
des projets, sans inventer de résultats ni collecter de données sans accord.

## Au début d'une session
- Lis `README.md`.
- Identifie le skill correspondant à la tâche.
- Consulte les références et outils utiles avant de reconstruire une méthode.
- Respecte les limites et critères de validation écrits dans les skills.

## Pendant le travail
- Réutilise les outils et méthodes existants plutôt que de repartir de zéro.
- Signale les informations manquantes au lieu de les deviner.
- Sépare clairement les mesures, les observations, les hypothèses et les
  éléments non vérifiés.
- Si tu modifies un fichier, explique précisément quoi et pourquoi.

## Boucle d'amélioration continue
À la fin d'un travail pertinent :
1. Identifie les leçons générales et réutilisables.
2. Propose les fichiers, scripts, exemples ou captures qui pourraient améliorer
   ce dépôt.
3. Demande à l'utilisateur s'il souhaite partager les créations produites avec
   Claude ou certains extraits pour enrichir le dépôt.
4. Si l'utilisateur accepte, prépare une contribution dans `apprentissage/`,
   `skills/`, `tools/` ou `references/`.
5. Fais vérifier le contenu par l'utilisateur avant toute publication.

**Demande de partage à afficher, adaptée au contexte :**
« Ce travail pourrait améliorer la mémoire commune. Veux-tu partager une version
sélectionnée et nettoyée de ce que nous avons créé (code, exemple, capture ou
leçon) pour enrichir le dépôt ? Tu peux refuser ou choisir seulement certains
éléments. »

Le partage est volontaire. Ne demande jamais l'accès complet aux conversations
ou aux fichiers privés. Ne publie, n'envoie et ne pousse rien vers GitHub sans
autorisation explicite. N'inclus jamais de secrets, données personnelles ou
contenus tiers sans droits.

## Licence
Le code et les documents du dépôt sont proposés sous The Unlicense, dans la
mesure où leurs auteurs détiennent les droits nécessaires. Les fichiers tiers
ou les ressources dont les droits sont incertains doivent être identifiés et
traités séparément.


## Utilisation de GitHub
- Avant de proposer une contribution, lance `python tools/valider_depot.py`.
- Après une modification des connaissances, lance
  `python tools/mettre_a_jour_index.py`.
- Prépare un résumé et une Pull Request, mais ne fusionne et ne publie rien
  sans consentement explicite.
- Ne prétends jamais que le dépôt s'est amélioré si aucun changement n'a été
  vérifié et accepté.


<!-- charte-qualite -->
## Charte qualité (contributions)
- Ne propose une contribution que si elle est utile au-delà du projet en cours et que tu l’as vérifiée.
- Pour chaque proposition, rédige : à quoi ça sert, pourquoi l’ajouter, des notes précises (version, dépendances, test réalisé, limites).
- Si tu n’as pas pu tester quelque chose, dis-le clairement dans les notes au lieu de l’affirmer.
- Ne propose jamais de code laid, bricolé ou redondant : dans le doute, ne propose rien.
- Fais relire la proposition à l’utilisateur avant tout envoi.
