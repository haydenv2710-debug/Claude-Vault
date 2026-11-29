---
name: roblox-fidelite-100
description: Pousser la fidélité d'une copie de référence (GUI, map, asset) de ~85 % vers le maximum mesurable, avec boucle de mesure et de comparaison chiffrée. À utiliser quand l'utilisateur veut que ce soit « identique », « 100 % », « exact » ou dit que la copie n'est pas assez fidèle.
---

# Fidélité maximale (boucle mesurer → construire → comparer → corriger)

## Ce qui est atteignable
- **Mesurable = 100 % possible** : couleurs (hex), positions et tailles (en Scale), proportions, ordre des couches, rayon des coins, épaisseur des contours, taille de la tuile de studs.
- **Pas mesurable sans la source** : icônes dessinées, police exacte, rendu de l'éclairage dans Studio. Il faut les fichiers d'origine (icônes uploadées, nom de police) ; sinon on annonce l'écart.
- **Droits** : tout reste fidèle sur ses propres références ou libres de droits. Pour l'interface, les personnages ou les modèles d'un autre jeu, on reproduit le style, pas une copie identique (voir `references/README.md`).

## Boucle (utilisateur surtout sur téléphone : c'est Claude qui lance les outils)
0. **Extraire automatiquement** : `python tools/comparer_image.py extraire REF.png` mesure tous les éléments d'un coup (position et taille en Scale, couleur du haut et du bas du dégradé, contour, rayon des coins) et sort une table Luau `ELEMENTS` à coller telle quelle dans le script constructeur. Le départ est ainsi mesuré, pas dessiné à l'œil.
1. **Mesurer, jamais estimer.** Avec `tools/comparer_image.py` :
   - `palette REF.png 8` : couleurs dominantes et leur zone ;
   - `pipette REF.png X Y` : couleur exacte d'un point ;
   - `bbox REF.png #HEX` : position et taille d'un élément en **Scale**, déjà prêtes pour `UDim2.fromScale`.
   Tout ce qui est « estimé » dans une fiche doit être remplacé par une valeur mesurée.
2. **Demander des gros plans** : un zoom de chaque élément (bouton, icône, coin, texte) et une capture à 2 tailles d'écran (téléphone + PC). Une seule vue = écarts garantis.
3. **Construire** avec des constantes en haut du script (couleurs, Scale, coins, contours) pour corriger sans tout réécrire.
4. **Comparer** : l'utilisateur envoie sa capture Studio *à la même taille de fenêtre que la référence*. Claude lance `diff REF.png CAPTURE.png` et obtient :
   - un pourcentage de pixels identiques (tolérance 18), en entier **et hors zones ignorées** (`IGNORER` : icônes ou texte dont on n'a pas la source, ex. `"0.05,0.05,0.2,0.2"`) ;
   - une carte de chaleur et une superposition 50 % ;
   - les 5 zones les plus différentes (grille 8×6).
5. **Corriger par valeurs chiffrées** (« bouton Shop : x +0,012, coins 0,15 → 0,18 »), seulement dans les zones rouges. Recommencer jusqu'à ≥ 97 % sur la structure.
6. **Valider élément par élément** avec `references/_modele-ecarts.md` : chaque ligne est *identique*, *écart mesuré* ou *source manquante*.

## Objectif 99 %
- Le score se donne **toujours avec sa définition** : « 99,2 % de pixels identiques à ±18, hors 4 icônes (liste) ». Les zones ignorées sont listées et plafonnées à 10 % de l'image ; au-delà, ce n'est plus une mesure honnête.
- Cible : **≥ 99 % hors zones sans source** ; l'image entière peut rester plus basse tant qu'il manque des icônes ou la police exacte, et on le dit.
- Tant qu'on est sous 99 % : corriger la zone la plus rouge, relancer `diff`, recommencer (3 à 5 tours suffisent en général).
- Le texte et les bords lissés coûtent 1 à 2 % : même police, même taille, même contour, et une capture sans anti-crénelage différent (même résolution).

## Règles de langage
- Ne dire « 100 % identique » qu'après un `diff` à ≥ 99 % **et** une fiche d'écarts sans ligne « source manquante ». Sinon donner le score réel et la liste de ce qui bloque.
- Une infographie n'est pas une capture Studio : le diff se fait contre une capture Studio, pas contre le rendu stylisé.

## Pièges fréquents (cause des derniers 15 %)
- Contour d'`ImageLabel` : cuire le contour dans le PNG (UIStroke suit le rectangle).
- `UICorner` en Scale (0 à 0,5) : une valeur de 0,05 d'écart se voit.
- Dégradé : mesurer le haut **et** le bas du bouton, pas une seule couleur.
- Studs : une seule `ImageLabel` tuilée ; mesurer la taille de la tuile sur l'image, pas la deviner.
- Texte : épaisseur du contour ≈ 8-10 % de la taille du texte ; même police, même `TextSize` en Scale (`TextScaled` + `UITextSizeConstraint`).
- Résolution : tester en 16:9 et en téléphone (`AbsoluteSize`/`AnchorPoint` corrects).
