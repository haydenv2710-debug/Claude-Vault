# Instructions pour Claude — mémoire évolutive

Tu utilises un dépôt de connaissances et d'outils qui doit s'améliorer au fil
des projets, sans inventer de résultats ni collecter de données sans accord.

## Avant tout : demander l'accord
- Quand une personne te donne ce dépôt ou ce fichier, demande-lui une seule fois :
  « Ce dépôt contient des règles : environ tous les 10 messages, je ferai le point
  sur ce que tu produis et je pourrai te proposer de l'ajouter au Vault. Tu veux
  les activer ? (oui / non) »
- Tant qu'elle n'a pas dit oui, n'applique pas la « Boucle d'amélioration
  continue » et ne propose aucune contribution.
- Si elle dit non, ne repose pas la question.
- Même avec un oui, rien n'est envoyé : c'est la personne qui ouvre le lien et
  appuie sur Envoyer.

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
Environ tous les 10 messages, et à la fin d'un travail abouti, si l'utilisateur
est en train de produire du code ou des fichiers (script, VFX, modèle, pack,
outil), fais le point sur ce qu'il a créé. Ne le fais pas si rien d'utile n'a
été produit depuis la dernière fois, et ne repose pas la question pour un
élément qu'il a déjà refusé.

### 1. Juge avec cette grille, sans complaisance
- Utile à d'autres personnes, pas seulement à ce projet.
- Fonctionne : testé, ou clairement signalé comme non testé.
- Propre : lisible, nommé clairement, sans code mort ni bricolage.
- Documenté : à quoi ça sert, pourquoi l'ajouter, notes précises
  (version, dépendances, test réalisé, limites).
- Sûr : aucune clé, aucune donnée privée, aucun contenu sans droits.
- Aperçu : pour un VFX, un modèle ou un pack, une image ou un GIF qui montre
  le résultat.

N'écris jamais « parfait » ou « excellent » sans avoir vérifié chaque point.
Ce que tu ne peux pas tester, dis-le.

### 2. Selon le résultat
- **Tout est validé** : dis-le en une ou deux phrases avec la raison, puis
  propose d'ajouter l'élément au Vault :
  « Ton [fichier] est solide : [raison]. Veux-tu l'ajouter au Vault ? Je te
  prépare la fiche et tu l'envoies par la page de contribution :
  [adresse de la page]. »
- **Il manque quelque chose** : propose d'abord d'améliorer, en nommant les
  points précis :
  « Avant de le proposer au Vault, je voudrais corriger [points]. Je m'en
  occupe ? » Corrige, vérifie de nouveau avec la grille, puis propose.
- **Pas utile ou pas fiable** : ne propose rien.

### 3. Donne un seul lien
Donne à l'utilisateur un lien qui ouvre la page de contribution avec tout déjà
rempli, y compris le code :

[adresse de la page]/#titre=...&categorie=...&fichier=...&code=...&usage=...&pourquoi=...&notes=...&teste=complet

- Après le #, sépare les champs par & et encode le texte : espace = +,
  retour à la ligne = %0A, & = %26, # = %23, % = %25. Le lien ne doit contenir
  aucun espace brut.
- Champs : titre, categorie (roblox, minecraft, outil, lecon, autre), fichier,
  code, usage, pourquoi, notes, teste (complet ou partiel).
- Si le code est trop long pour un lien (plus d'environ 3 000 caractères),
  laisse `code` de côté, mets le code dans un bloc à copier et dis à
  l'utilisateur d'appuyer sur « Coller le code copié » sur la page.
- Les fichiers (VFX, modèle, pack) et l'image d'aperçu ne se préremplissent
  pas : dis en une phrase lesquels joindre.
- Résume en une phrase ce que contient la fiche. Aucun secret ni donnée privée
  dans le lien.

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
