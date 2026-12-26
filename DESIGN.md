# Charte visuelle : quatre identités, toutes sombres

- **Règle** : chaque mythologie se reconnaît en un coup d'œil (couleurs, police des titres, frise, boutons, bords, fond). Aucun thème clair : l'appli se lit aussi le soir.
- **Ambiance** : nuit scandinave, sombre et chaude. Les tableaux anciens sont les héros de l'écran.
- **Nordique** : glace et aurore, bleu froid `#86c5e2`, neige, entrelacs, titres Almendra, coins peu arrondis.
- **Grecque** : marbre sombre veiné `#26272b`, terre cuite `#f0935a`, frise à méandres, titres Cinzel, coins droits.
- **Égyptienne** : ciel lapis étoilé `#081040`, panneaux noirs, titres dorés Federo, frise turquoise et or, coins très arrondis.
- **Japonaise** : nuit d'encre `#17101c`, rouge des sanctuaires, soleil, pétales, titres au pinceau Yuji Syuku, coins fins.
- **Où c'est réglé** : le bloc « Quatre identités » à la fin de `css/style.css`. Texte courant : Source Sans 3. Vert = réussi, rouge = erreur.
- **Images à fond blanc** : listées par `outils/fonds-blancs.py` dans `data/blancs.json`, assombries à l'affichage. À relancer quand des images sont ajoutées.
- **Formes** : rayons propres à chaque mythologie, cibles tactiles de 44 px minimum.
- **Composants clés** : bannière d'image plein cadre avec titre par-dessus (leçons, histoires), cartes à image plein cadre avec dégradé, lettrine dorée au début des histoires, icônes en trait fin (style lucide), pas d'emoji.
- **Téléphone** : barre d'onglets fixe en bas, images en version 800 px, zoom plein écran sur toute image.
- **Gravures noir et blanc** : teintées par un filtre doux (encre bleu-nuit, rouille, parchemin) pour s'accorder aux tableaux en couleur ; l'image agrandie reste l'originale.
