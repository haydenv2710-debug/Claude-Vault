# Simulateur de rendu de map Roblox (depuis un .rbxl)

## À quoi ça sert
Génère des images de la map telle qu'elle apparaît dans Roblox, **à partir du fichier .rbxl lui-même**, même quand la map est construite par script au lancement (Workspace vide dans le fichier).

## Comment ça marche
1. `parse.py` lit le .rbxl binaire (chunks LZ4, INST/PROP/PRNT) et retrouve l'arbre et les scripts.
2. `luau2lua.py` traduit le Luau (types, `+=`, `continue`, `if` en expression) en Lua 5.4.
3. `runtime.lua` émule le minimum de Roblox (Vector3, CFrame, Color3, Enum, Instance, require, Random) ; `run.py` exécute `MapService.build()` sur la VM Lua (`liblua5.4` via ctypes) et exporte les pièces.
4. `render3d.py` rend les pièces (z-buffer numpy, plots/studs, verre transparent) en PNG.

Usage : `python lancer.py MaMap.rbxl spawn` (ou `aerienne`, `couloir`).

## Pourquoi l'ajouter
Permet de vérifier visuellement une map générée par code sans ouvrir Studio, et de comparer à une capture.

## Notes
- Dépendances : Python 3, numpy, Pillow, bibliothèque partagée `liblua5.4.so.0` (Linux).
- Test réalisé : sur `ThrowFishForBears_spawn.rbxl` (95 scripts convertis, `MapService.build()` terminé sans erreur, 38 950 pièces), pipeline relancé depuis un dossier vierge ; rendu comparé à une capture Roblox : mise en page, falaises, clôtures, bases et décors correspondent.
- Limites : seules les pièces de type Block et Ball sont rendues (pas de Wedge, MeshPart, terrain) ; le placement aléatoire du décor peut différer (le `Random` de Roblox n'est pas reproduit) ; pas d'ombres ; seuls les modules requis par `MapService` sont exécutés, les autres sont remplacés par des stubs ; testé sur une seule map.
- `tools/valider_depot.py` et `tools/mettre_a_jour_index.py` n'ont pas été lancés (je n'ai pas le dépôt ici) : à faire avant la Pull Request.
- Aucune clé ni donnée privée ; les images d'aperçu sont dans `fichiers/`.
