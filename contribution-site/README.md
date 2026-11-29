# Page de contribution au Vault

Un formulaire (`site/`) et une fonction serveur (`netlify/functions/contribuer.js`) qui ouvre une Pull Request sur ton dépôt. Rien n’est publié sans ta relecture.

## Mise en route
1. Sur GitHub : Settings → Developer settings → Fine-grained tokens → Generate. Dépôt : uniquement Claude-Vault. Permissions : Contents (lecture/écriture) et Pull requests (lecture/écriture).
2. Sur Netlify : crée un site à partir de ce dossier (ou du dépôt qui le contient).
3. Dans Site configuration → Environment variables, ajoute :
   - `GITHUB_TOKEN` : le token de l’étape 1
   - `GITHUB_REPO` : `haydenv2710-debug/Claude-Vault`
4. Sur GitHub : Settings → Branches → protège `main` (Pull Request obligatoire). Toi seul fusionnes.
5. Copie `CHARTE-QUALITE.md` dans le dépôt et ajoute sa section « Pour Claude » à `CLAUDE.md`.

## Ce que la fonction vérifie
Titre, catégorie, extension du fichier, taille, longueur minimale des champs « à quoi ça sert », « pourquoi » et « notes précises », test déclaré, case des droits, recherche de clés ou mots de passe, limite de 5 envois par heure et par IP (au mieux), champ piège anti-robots.

## Limite à connaître
Ces contrôles bloquent les envois vides, vagues ou dangereux, mais ils ne jugent pas la qualité du code. C’est ta relecture de la Pull Request qui décide.

## Fichiers joints (VFX, modèles, images, sons)
Le formulaire accepte jusqu’à 3 fichiers (4 Mo au total) : `.rbxm`, `.rbxmx`, `.png`, `.jpg`, `.gif`, `.webp`, `.ogg`, `.mcpack`, `.mcaddon`, `.mcstructure`, plus les fichiers texte et code. Une image ou un GIF d’aperçu est obligatoire dès qu’un fichier est joint. Le serveur vérifie que le contenu correspond au type annoncé. Au-delà de 4 Mo, la fonction Netlify refuse l’envoi : prévois un lien de téléchargement dans les notes.

**Avant de fusionner un `.rbxm` ou `.rbxmx`** : ces fichiers peuvent contenir des scripts. Ouvre-les dans Studio avec prudence et lis tous les scripts. Pareil pour les `.mcpack` et `.mcaddon`.

## Lien prérempli
La page lit les champs dans la partie après le `#` de l’adresse (jamais envoyée au serveur) : `#titre=...&categorie=...&fichier=...&code=...&usage=...&pourquoi=...&notes=...&teste=complet`, avec `+` pour les espaces. Quand le lien est complet, la personne n’a qu’à vérifier le titre, joindre ses fichiers et l’aperçu si besoin, puis appuyer sur Envoyer. Le bouton « Coller le code copié » sert quand le code est trop long pour le lien.
