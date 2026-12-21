# Cartes illustrées

Tout est calculé (numpy, scipy, numba, Pillow), sans image tierce. Travailler dans un dossier à part : les fichiers intermédiaires sont gros.

1. `relief.py` : cartes réelles (altitudes publiques, voir la page Sources de l'appli).
2. `mondes_n.py` / `mondes_g.py <île> <largeur>` : chaque île en relief. `NG=1600` pour `enfers`, 1000 pour les autres.
3. `arbre2.py 1` puis `planche_n.py` : Yggdrasil.
4. `fond_g.py ciel|terre|devant|anneaux|roche 2` puis `planche_g.py` : l'univers grec.
5. Exporter en JPEG (qualité 80) avec une version `-800.jpg`, puis lancer `outils/hors-ligne.py`.

Si un lieu bouge, mettre à jour ses coordonnées dans `data/<mythologie>/cartes.json`.
