# Équilibrage du jeu

Ce fichier donne les chiffres de la progression et la raison de chaque choix. Le code est dans `js/progression.js`, et les gains de base sont dans `js/app.js`.

## Expérience (XP)

| Action | XP |
|---|---|
| Bonne réponse dans une leçon | 5 |
| Leçon réussie (1re fois / rejouée / ratée) | 60 / 20 / 10 |
| Histoire lue pour la 1re fois | 30 |
| Gate gagnée au rang t (E = 0 … S = 5) : 1re fois / rang déjà gagné ou défi du jour déjà fait | 80 × (t + 1) / 20 × (t + 1) |
| Gate perdue | 15 |
| Quête du jour / les 4 quêtes faites | 40 / +100 |
| Mission de la semaine | 150 |
| Succès | 50 |
| Échos (une manche de 4 paires) | 40, moins 5 par erreur |
| Doublé du jour (les deux mythologies le même jour) | 60 |
| Défi du jour gagné (NG+) | +150 |

Les bonus d'XP s'additionnent :
- arbre : jusqu'à +25 % ;
- nœud-pont : +10 % ;
- cartes et albums ;
- +25 % par étoile de New Game+.

Le niveau 100 demande environ 85 000 XP, soit 6 à 9 mois de jeu régulier. Le niveau maximum est 500 (environ 1 045 000 XP). Chaque niveau coûte alors entre 2 000 et 2 800 XP.

**Grade du joueur :** Z au niveau 1, puis une lettre à la fois jusqu'à A (niveau 240), S (280), SS (380), SSS (500). La lettre S de l'alphabet est sautée. Les seuils sont dans `SEUILS` (`js/app.js`), les rangs de chaque mythologie dans `data/rangs.json`.

**Points de statistique :** 3 par niveau jusqu'au niveau 100, puis 1, pour que les combats restent un vrai défi.

## Monnaie (Hacksilver côté nordique, Drachmes côté grec)

Chaque mythologie a sa propre monnaie, pour que les deux thèmes ne se mélangent pas.

| Source | Pièces |
|---|---|
| Gate gagnée au rang t / perdue | 25 × (t + 1) / 5 |
| Quête du jour / les 4 quêtes faites | 15 / +50 |
| Leçon réussie (1re fois / rejouée) | 15 / 4 |
| Histoire lue pour la 1re fois | 8 |
| Échos | 20 |
| Calendrier de connexion (jours 1 à 7) | 30, 40, 50, 60, 80, 100, puis 200 et un paquet |
| Mission de la semaine | 150 à 300 |
| Succès | 50 |
| Défi du jour (NG+) | 250 et un paquet |
| Doublon recyclé (C/R/É/L/M) | 3 / 8 / 20 / 60 / 150 |

Pour une journée normale, l'estimation est d'environ 370 pièces : deux gates de rang C, les quêtes, deux leçons et la connexion. Avec les paquets gratuits, cela fait 5 à 7 paquets par jour.

## Cartes

- **Paquets gratuits :** 1 par heure, 10 en réserve au plus, dans chaque mythologie.
- **Prix :**
  - paquet standard : 120 ;
  - paquet thématique : 180 (plus cher, mais il cible une famille de cartes).
- **Contenu d'un paquet :** 5 cartes. La 5e est toujours Rare ou mieux.
- **Chances par carte :**
  - Commune 59,5 % ;
  - Rare 28 % ;
  - Épique 9 % ;
  - Légendaire 2,5 % ;
  - Mythique 0,5 %.
  
  La chance des cartes (arbre et New Game+) augmente les trois raretés hautes.
- **Garanties :**
  - une Épique ou mieux en 10 paquets au plus ;
  - une Légendaire en 40 ;
  - une Mythique en 120.
  
  Une carte garantie est toujours une carte que tu n'as pas encore, quand c'est possible. Chaque New Game+ raccourcit ces seuils de 10 %, sans descendre sous la moitié.
- **Bonus d'une carte en combat :** il dépend de sa rareté, puis gagne +20 % par étoile et +25 % si elle est holo. Le deck compte 3 cartes au plus.
- **Évolution :** 3 doublons font gagner une étoile, jusqu'à 5. Le bouton de recyclage garde les doublons encore utiles pour les évolutions.
- **Cartes holo :** uniquement en New Game+, avec 3 % de chance par étoile et 15 % au maximum.

Temps médian pour compléter la collection à 4 paquets par jour. Ces chiffres viennent d'une simulation de 150 parties par cas.

| | NG+0 | NG+1 | NG+3 |
|---|---|---|---|
| Nordique (59 cartes) | 109 jours | 75 jours | 37 jours |
| Grec (72 cartes) | 141 jours | 105 jours | 48 jours |

C'est volontairement long : la collection se construit sur plusieurs mois. Le New Game+ la rend nettement plus rapide.

## Talents

- **Points d'une mythologie :**
  - 1 par leçon réussie ;
  - 1 par nouveau rang de gate battu ;
  - 1 pour 3 histoires lues.
  
  Cela fait environ 64 points par mythologie quand tout est fini.
- **Points libres :** 1 tous les 5 niveaux, utilisables dans n'importe quel arbre. Cela fait 20 points au niveau 100.
- **Coût d'un arbre complet :** 53 points. Les rangs coûtent 1, 2, 3, 4 et 5 points, et le sommet 8. On remplit donc l'arbre en finissant presque toute la mythologie.
- **Nœuds-ponts :** 3 nœuds, qui coûtent 3, 4 et 5 points. Il faut avoir dépensé 10, 20 ou 30 points dans **chacun** des deux arbres.
- **Où les talents s'appliquent :** les talents d'un arbre ne marchent que dans sa mythologie. Les nœuds-ponts marchent dans les deux. On est donc récompensé quand on se concentre sur une seule mythologie, et un peu quand on joue aux deux.

## Combats

- **Points de vie du boss :**
  - 100 × (1 + 0,7 × rang) ;
  - × 1,5 pour le boss secret ;
  - × (1 + 0,5 × étoiles de NG+).
- **Temps par question :** 12 s de base, moins 1 s par rang, et jamais moins de 6 s.
- **Pouvoirs des boss éveillés (NG+) :**
  - regen : soin de 15 % après deux erreurs de suite ;
  - rage : −3 s sous la moitié des PV ;
  - armure : les 3 premiers coups font moitié moins de dégâts ;
  - illusion : les réponses se mélangent une fois ;
  - malédiction : 1 question sur 4 a la moitié du temps.
- **Questions de maître (NG+) :** 40 % de questions en plus, tirées des parents et des indices des personnages.

## Fins et New Game+

- **Porte secrète :** elle s'ouvre quand le boss final est battu au rang A. La gagner débloque la vraie fin, un titre ultime et le New Game+ de cette mythologie.
- **Ce que le New Game+ remet à zéro :** les gates et l'arbre de cette mythologie. Les points de l'arbre reviennent en rebattant les gates.
- **Ce que tu gardes :** le niveau, les leçons, les cartes, les reliques et les succès.
- **Ce que ça débloque :**
  - les reliques (2 par boss, uniquement en NG+) ;
  - les cartes holo ;
  - le défi du jour ;
  - les questions de maître.
- **Grade EX** (au-delà de SSS) : niveau 500 et au moins une vraie fin.

## Expédition (mini-jeu de cartes)

- **Principe :** 3 cartes de ta collection, 1 à 3 actes de 8 étapes (combat, élite, repos, trésor, rencontre, puis le boss). Une bonne réponse fait frapper la carte active (combo jusqu'à ×2), une erreur fait frapper l'ennemi. Tu peux changer de carte active à tout moment.
- **Stats d'une carte :** PV et attaque selon la rareté (commune 22/4 … mythique 52/10), +20 % par étoile, +15 % si holo. Chaque carte a un talent selon son type : Might (+30 % dégâts), Fury (25 % de double coup), Endurance (−30 % de dégâts reçus), Resilience (+3 PV par bonne réponse), Cunning (esquive le premier coup de chaque combat), Fortune (+25 % de pièces), Wisdom (+5 PV à toute l'équipe après chaque victoire).
- **Ennemis :** seulement les vrais adversaires du mythe (Fenrir, Thrym, Fafnir… ; Hydre, Méduse, Sphinx…). Leurs PV suivent pour moitié la force de ton équipe : de bonnes cartes aident, mais ce sont tes réponses qui décident.
- **Simulation de l'acte 1 (4 000 parties par cas, sans compter les talents, les objets ni les niveaux de carte) :**

| Équipe | 60 % de bonnes réponses | 75 % | 90 % |
|---|---|---|---|
| Communes 1★ | 1 % | 29 % | 96 % |
| Rares 1★ | 7 % | 58 % | 100 % |
| Épiques 2★ | 34 % | 92 % | 100 % |
| Légendaires 3★ | 78 % | 100 % | 100 % |

  Une expédition dure entre 25 et 40 questions (environ 4 à 6 minutes).
- **Récompenses :** combat 8, élite 20, boss 50 pièces, ×1,25 par étoile de prestige, +25 % par carte Fortune. Défaite : la moitié. Plein tarif pour 2 expéditions par jour, puis 25 %. La première victoire du jour donne aussi un paquet gratuit. Au total, environ 2 paquets de plus par jour si tu joues tous les jours, sans rendre la boutique inutile.
- **Actes :** après chaque boss, tu rentres avec tout, ou tu continues contre des ennemis plus forts en risquant la moitié des pièces.
- **Objets :** 1 au choix parmi 3 après une élite, un boss ou un trésor. 8 effets, valables pour la partie seulement.
- **Niveaux de carte :** chaque combat gagné donne 1, 3 ou 8 points aux cartes debout. +3 % de PV et d'attaque par niveau, 10 niveaux au plus, en Expédition seulement.

## Duel de cartes

- **Principe :** 20 points de vie, 3 lignes, un deck de 8 à 10 cartes. Une bonne réponse en début de tour donne 1 énergie et 1 carte de plus.
- **Cartes (coût / attaque / vie) :** commune 1/2/2, rare 2/3/3, épique 3/4/5, légendaire 4/6/6, mythique 5/7/8.
- **Simulation (`node outils/simule.js`, 3 000 duels par cas, 75 % de bonnes réponses, le joueur joue comme l'ordinateur) :** un deck de débutant bat le Novice presque toujours et le Veteran rarement (environ 2 %). Un deck moyen bat le Veteran environ 77 % du temps et le Champion environ 25 %. Un deck riche bat le Champion environ 71 % du temps.
- **Récompenses :** 20, 35 ou 60 pièces selon le niveau, pour 3 victoires par jour, puis 25 %.

## Survie et chronologie

- **Survie :** 1 pièce par bonne réponse, 40 par jour au plus.
- **Chronologie :** 10 pièces sans faute, 5 avec une ou deux fautes, 5 fois par jour au plus.

## Atlas, sagas et galerie

- **Découvrir un lieu :** 5 XP, 20 XP pour un monde. Une seule fois par lieu.
- **Carte complète :** 100 XP, 1 paquet et 40 pièces.
- **Voyage suivi jusqu'au bout :** 25 XP et 10 pièces la première fois.
- **Saga :** 6 XP par bon choix, puis 80 XP et 40 pièces la première fois, 15 XP et 8 pièces ensuite. Sans faute : 1 paquet.
- **« Who is it? » :** 3 points si tu trouves au plus près, 2 après un recul, 1 après deux. Gain : 10 XP + les points.

## Tour infinie

- **Points de vie d'un étage n :** 24 + 4n + n²/30 + n³/1500, × 1,8 tous les 10 étages (boss).
- **Temps par question :** celui du joueur + 2 s, moins 1 s tous les 25 étages, jamais moins de 6 s.
- **Camps :** tous les 10 étages. On peut repartir du dernier camp. Un cadeau au choix tous les 5 étages.
- **Gains :** 2 + n/10 pièces par étage, 30 + n/2 et 1 paquet pour un boss, un titre tous les 50 étages. Un étage déjà battu rapporte 25 %, sans paquet.

## Grandes quêtes

- 24 objectifs à paliers, environ 150 paliers par mythologie.
- **Gain du palier i (à partir de 1) :** 20 × i pièces, 40 × i XP, et 1 paquet un palier sur deux. Le dernier palier donne un titre.
- Un palier plus grand que le contenu du jeu est ramené au maximum possible.

## Comptoir des doubles

- **Monnaie :** Amber (nordique) et Obols (grec), une réserve par mythologie. Elle vient seulement des doubles vendus.
- **Vente d'un double / prix d'une carte précise :** commune 1 / 15, peu commune 2 / 30, rare 5 / 75, épique 20 / 250, légendaire 80 / 800, mythique 300 / 2 500.
- **Paquets :** genre au choix 60, dernière carte épique ou mieux 200, cinq cartes nouvelles 250.
- **Repère :** 80 paquets ouverts puis tous les doubles vendus donnent environ 700 à 1 000.
