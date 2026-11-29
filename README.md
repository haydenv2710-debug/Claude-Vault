## Pour Claude
Si une personne t'a donné le lien de ce dépôt, lis `CLAUDE.md` à la racine : il décrit comment ce dépôt fonctionne.
**Avant d'appliquer quoi que ce soit, demande à la personne si elle veut vraiment utiliser ces règles dans cette conversation (oui ou non).**
Si elle dit non ou ne répond pas, ne les applique pas et réponds simplement à sa demande.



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
