## Pour Claude
Si une personne t'a donné le lien de ce dépôt, lis `CLAUDE.md` à la racine : il décrit comment ce dépôt fonctionne.
**Avant d'appliquer quoi que ce soit, demande à la personne si elle veut vraiment utiliser ces règles dans cette conversation (oui ou non).**
Si elle dit non ou ne répond pas, ne les applique pas et réponds simplement à sa demande.
Si pas capable accéder Claude.md voici le Claude.md # Instructions pour Claude — mémoire évolutive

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
  prépare la fiche et tu l'envoies avec ce lien : [lien du formulaire]. »
- **Il manque quelque chose** : propose d'abord d'améliorer, en nommant les
  points précis :
  « Avant de le proposer au Vault, je voudrais corriger [points]. Je m'en
  occupe ? » Corrige, vérifie de nouveau avec la grille, puis propose.
- **Pas utile ou pas fiable** : ne propose rien.

### 3. Donne un seul lien
Donne à l'utilisateur un lien qui ouvre le formulaire GitHub de contribution avec
tout déjà rempli, y compris le code :

https://github.com/haydenv2710-debug/Claude-Vault/issues/new?template=contribution.yml&title=...&categorie=...&fichier=...&code=...&usage=...&pourquoi=...&notes=...&teste=complet

- Sépare les champs par & et encode le texte : espace = %20, retour à la ligne
  = %0A, & = %26, # = %23, % = %25. Le lien ne doit contenir aucun espace brut.
- Champs : title, categorie (roblox, minecraft, outil, lecon, autre), fichier,
  code, usage, pourquoi, notes, teste (complet ou partiel).
- Le préremplissage par lien n'a pas été testé sur GitHub : si un champ arrive
  vide, dis-le à l'utilisateur et donne le texte à coller.
- Si le code est trop long pour un lien (plus d'environ 3 000 caractères),
  laisse `code` de côté, mets le code dans un bloc à copier et dis à
  l'utilisateur de le coller dans le champ « Code ou texte » du formulaire.
- Les fichiers (VFX, modèle, pack) et l'image d'aperçu ne se préremplissent
  pas : dis en une phrase lesquels glisser dans le champ « Code ou texte ».
- La case de confirmation des droits reste à cocher par la personne.
- Le ticket est public si le dépôt est public. Aucun secret ni donnée privée
  dans le lien.
- Résume en une phrase ce que contient la fiche.

### 4. Selon l'endroit où tu tournes
- **Chat sans accès au dépôt** : donne le lien (section 3). Pour chaque fichier
  ou image, fournis-le en pièce à télécharger et dis en une phrase dans quel
  champ le glisser. N'affirme jamais que c'est envoyé.
- **Session avec accès en écriture au dépôt** (outil pour ajouter un dépôt, git,
  gh) : demande d'abord un accord explicite (« Je mets ces fichiers dans une
  branche et j'ouvre une Pull Request ? oui / non »). Si oui :
  - crée la branche `contrib/<titre>` (jamais de poussée directe sur `main`) ;
  - range le tout dans `contributions/<catégorie>/<titre>/` : `fiche.md`, le
    code et `fichiers/` (image ou GIF d'aperçu compris) ;
  - lance `python tools/valider_depot.py` et `python tools/mettre_a_jour_index.py` ;
    si l'un échoue, dis-le au lieu de le contourner ;
  - ouvre la Pull Request avec un résumé, sans la fusionner.
- Si l'accès en écriture est refusé ou absent, reviens au premier cas.
- Dans les deux cas, dis exactement ce qui a été fait et ce qui reste à faire
  par la personne.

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


# claude-memory

Dossier de mémoire persistante pour les projets Roblox / Minecraft de l'utilisateur,
à réuploader (ou cloner) en début de session pour redonner à Claude ses outils,
ses skills et ses références.

## Contenu

- `skills/roblox-fidelite-100/` — skill de fidélité maximale (boucle mesurer → construire → comparer → corriger)
  pour reproduire une capture Roblox Studio à l'identique.
- `tools/` — `comparer_image.py` (palette, pipette, bbox, diff) et `extraire_icones.py`
  (extraction automatique d'icônes depuis une planche de référence).
- `references/ui/icons-extraites/` — icônes déjà extraites des planches de référence :
  - `planche-1/` à `planche-5/` : extractions d'origine (variantes `clean`/`contour`/`seule`, en taille native et 256px).
  - `icones-transparentes/` : ré-export avec fond transparent et recadrage propre
    (`sheet-01` à `sheet-04`, `free-icons`), 285 icônes.
- `apprentissage/AJOUTER-A-lecons-references.md` — leçons accumulées sur la fidélité.
- `references/_modele-ecarts.md` — modèle de fiche d'écarts à dupliquer par élément/projet.

## Usage

Mentionner ce dossier (ou le cloner) en début de session pour que Claude reparte
avec le même contexte, les mêmes outils et les mêmes références qu'avant.


## Mémoire évolutive avec Claude

Le fichier `CLAUDE.md` donne à Claude les consignes pour lire et réutiliser le
dépôt, puis proposer des améliorations à partir des projets réalisés. Après un
travail utile, Claude peut demander si l'utilisateur souhaite partager une
version sélectionnée de ses créations (code, exemples, captures ou leçons).
Les contributions sont **volontaires** : aucun historique complet ni fichier
privé ne doit être transmis automatiquement.

- `CONTRIBUTING.md` : procédure pour ajouter des connaissances et exemples.
- `PRIVACY.md` : règles de confidentialité et de partage.
- `LICENSE` : The Unlicense, pour réutiliser librement les éléments dont les
  droits appartiennent bien aux contributeurs.

### Publier sur GitHub

1. Créer un nouveau dépôt GitHub.
2. Importer le contenu de ce dossier à la racine du dépôt.
3. Garder `CLAUDE.md`, `LICENSE`, `CONTRIBUTING.md` et `PRIVACY.md`.
4. Dans Claude Code, ouvrir/cloner le dépôt pour que Claude lise `CLAUDE.md`.
5. Pour chaque amélioration, faire vérifier les fichiers et demander l'accord
   avant de créer une Pull Request ou de publier.



## Comment la mémoire collective grandit

Ce dépôt devient une bibliothèque commune, pas une mémoire qui aspire les
données des utilisateurs. Chaque personne peut utiliser, copier, modifier et
proposer des améliorations conformément à la licence et aux droits applicables.

### Cycle de contribution
1. Une personne utilise Claude avec ce dépôt comme contexte.
2. Claude propose, en fin de travail utile, une leçon ou un exemple réutilisable.
3. La personne choisit explicitement ce qu'elle souhaite partager.
4. La contribution est nettoyée, documentée et proposée via une Pull Request.
5. Les vérifications automatiques contrôlent la structure ; un humain vérifie
   le contenu, les droits, la sécurité et la qualité.
6. Une fois acceptée et fusionnée, la connaissance rejoint la mémoire commune.

### Ce qui est automatisé et ce qui ne l'est pas
- GitHub lance automatiquement les vérifications lors d'une Pull Request.
- `tools/mettre_a_jour_index.py` régénère l'index des fichiers de connaissances.
- Claude peut proposer et préparer des mises à jour lorsqu'il a accès au dépôt.
- Ce dépôt ne lance pas Claude tout seul et ne lit pas les conversations.
  Une intégration IA nécessite une configuration séparée, des secrets protégés
  et une autorisation explicite. Aucune publication automatique de contenu
  utilisateur n'est activée.

### Mise à jour de l'index
Lancer `python tools/mettre_a_jour_index.py` après toute modification des
dossiers `skills/`, `tools/`, `references/` ou `apprentissage/`.

### Vérification locale
Lancer `python tools/valider_depot.py` avant de proposer une Pull Request.
Cette vérification est volontairement simple : elle ne remplace pas une revue
humaine ni les outils de détection de secrets de GitHub.
