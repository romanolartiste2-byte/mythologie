/* Mythologie japonaise, en chantier : les réglages encore absents sont repris de l'Égypte. */
mythologie('japonaise', { ...REG.egyptienne, nom: 'Japanese', sigle: '神', glyphes: '神天島日月海山火水風', glossaire: 'Japanese vowels are clear and regular: a as in father, i as in machine, u as in rule, e as in bed, o as in more.', 
  monnaie: { nom: 'Mon', ico: '◎', jeton: 'mon' }, eclat: { nom: 'Magatama', ico: '◈', jeton: 'magatama' },
  marchand: { ...REG.egyptienne.marchand, nom: 'Inari', role: 'Kami of rice, and protector of merchants', perso: 'inari', img: 'img/shop/inari.webp',
    accueil: 'I am Inari, the kami of rice. Merchants pray to me too, so one day I will keep the shop here. My foxes are still carrying the boxes.',
    credit: 'Pixel art drawn for this app. An original design: the rice, the jewel, the key, the scroll and the white foxes are old symbols of Inari.' },
  prons: { inari: 'ee-NAH-ree|稲荷',  minakanushi: 'mee-nah-kah-NOO-shee|天之御中主神', takamimusubi: 'tah-kah-mee-moo-SOO-bee|高御産巣日神', kamimusubi: 'kah-mee-moo-SOO-bee|神産巣日神', izanagi: 'ee-zah-NAH-gee|伊邪那岐', izanami: 'ee-zah-NAH-mee|伊邪那美' }, ennemis: [], recherche: [], 
  chantier: { total: 34, portraits: ['inari'], pages: /^(accueil|parcours|revision|glossaire|personnages|statut|quetes|recherche|sources|stats|semaine|(lecon|article|perso|groupe)-.+)$/ } });
