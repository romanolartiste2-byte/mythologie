# Ajouter une mythologie

L'appli accepte autant de mythologies que l'on veut. Rien d'autre à toucher que ceci :

1. **Contenu** : un dossier `data/<id>/` avec les mêmes fichiers que `data/grecque/` (leçons, histoires, personnages, mondes, frise, runes, choix, plus, exercices, jeu, progression, cartes, epopees, collection, traque, medias, liens, videos, longs). Un fichier absent laisse sa page vide, sans erreur.
2. **Réglages** : `js/mythos/<id>.js`, copié sur `grecque.js` (nom, signe, monnaies, sons, arbre, ennemis, objets, `nomsArticles` = noms des objets de la boutique, rencontres, tour, marchand, prononciations).
3. **Chargement** : une ligne `<script src="js/mythos/<id>.js"></script>` dans `index.html`.
4. **Couleurs** : un bloc `html[data-mytho=<id>]` dans la partie « Quatre identités » de `css/style.css` (voir `DESIGN.md`), toujours sombre.
5. **Rangs** : une entrée `<id>` dans `data/rangs.json`. **Échos** : des paires `{p:[{m,nom,perso},{m,nom,perso}]}` dans `data/echos.json`.
6. **Dessins** : `img/shop/` (marchand, `o-*-<id>`, `dos-<id>`, `p-<id>-*`, `j-*`), `img/boss/`, `img/calques/`, `img/avatars/`, `img/clins/`.
7. `python3 outils/hors-ligne.py`, puis changer la version dans `sw.js`.

Le niveau, la bourse, la série, la vitrine et les succès sont communs. Les bonus « deux mondes » demandent deux mythologies au choix, quel que soit leur nombre.

**À ne pas oublier (images)** : `tuiles` dans `jeu.json` (une image par page de menu) et `vues` dans `collection.json` (`{carte: [image, légende, "e" si sujet exact]}`). Sans elles, le menu et les cartes n’ont que des icônes.

**Mythologie en chantier** : le réglage `chantier: { total, pages }` dans `js/mythos/<id>.js` n'ouvre que les pages déjà écrites et affiche « Under construction ». Le retirer quand tout est prêt.
