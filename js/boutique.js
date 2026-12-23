/* ---------- L'étal du marchand ----------
   Une seule boutique, une seule bourse, les mêmes articles : seuls le marchand et le décor changent.
   Articles gardés dans J.objets {id: nombre} ; J.boost = fin du bonus d'XP. */
J.objets ??= {}; J.boost ??= 0;
const MARCHANDS = {
  nordique: {
    nom: 'Njord', role: 'God of the sea, wind and wealth', img: 'img/shop/njord.webp', perso: 'njord',
    dit: ['Sailors call on me for the wind, fishermen for the catch. You may call on me for the price.', 'Skadi chose me by my feet, hoping they were Baldr’s. Look at the goods properly before you choose.', 'Nine nights in her mountains, with wolves howling. I came back to the swans.', 'The gull on the chest? It woke my wife every morning. It stayed. She did not.', 'I came to the gods as a hostage, to seal a peace. Since then I prefer fair exchanges.'],
    vendu: ['Fair wind to you.', 'Sold. May it bring you home.', 'A good exchange, for both of us.'],
    vrai: 'In the myths Njord keeps no shop. He lives at Noatun, by the sea, rules the wind, calms sea and fire, and is so rich that he can give land and goods to those who call on him (Gylfaginning 23). The nine nights, the wolves and the gulls come from the same chapter; Skadi’s choice by the feet is told in Skaldskaparmal. The counter is an invention of this app.',
    credit: 'Pixel art drawn for this app. An original design: the ship, the steering oar and the gull stand for his home, and the rune on the oar is the one named after water.'
  },
  grecque: {
    nom: 'Hermes', role: 'God of merchants, travellers and thieves', img: 'img/shop/hermes.webp', perso: 'hermes',
    dit: ['On the day I was born I stole fifty cows. Everything on this counter is paid for, I assure you.', 'Apollo came for his cattle and left with a lyre, delighted. That is what I call a good sale.', 'Messages, travellers, the dead: I take them all where they are going. Parcels as well.', 'Merchants pray to me, and so do thieves. I keep two queues.', 'I gave Odysseus a herb against Circe, free of charge. You are not Odysseus.'],
    vendu: ['A pleasure. Swift use to you.', 'Sold, and honestly weighed this time.', 'Good choice. I would have stolen the same.'],
    vrai: 'The Greeks did pray to Hermes as the god of trade and of the marketplace, under the name Agoraios. The cattle of Apollo and the lyre come from the Homeric Hymn to Hermes. The counter is an invention of this app.',
    credit: 'Pixel art drawn for this app. An original design: the traveller’s hat, the wings and the staff with two snakes come from ancient images of the god.'
  }
};
const MARCHAND = () => MARCHANDS[MYTHO];
const ARTICLES = [
  { id: 'pomme', nom: 'Apple of Youth', prix: 80, max: 9, effet: '+1 heart in your next gate.', porte: { coeur: 1 }, recit: 'Idunn keeps the apples that hold off old age for the Norse gods. In Greece, the Hesperides guard golden ones at the edge of the world.' },
  { id: 'source', nom: 'Draught of Memory', prix: 60, max: 9, effet: '+2 Insight in your next gate.', porte: { astuce: 2 }, recit: 'Odin gave an eye to drink at Mimir’s well. Gold leaves buried with some Greeks tell the dead to ask for water from the lake of Memory.' },
  { id: 'bouclier', nom: 'Borrowed Shield', prix: 90, max: 9, effet: 'Stops the first blow in your next gate.', porte: { bouclier: 1 }, recit: 'The shield Svalinn stands before the sun: without it, mountain and sea would burn. The aegis, shaken by Zeus or Athena, throws whole armies into panic.' },
  { id: 'marteau', nom: 'Smith’s Edge', prix: 100, max: 9, effet: '+30% damage in your next gate.', porte: { dmg: .3 }, recit: 'Eitri forged Mjolnir while a fly bit his brother at the bellows. Hephaestus made Achilles a new shield and armour in a single night.' },
  { id: 'hydromel', nom: 'Cup of the Poets', prix: 150, max: 5, effet: '+50% XP for 30 minutes, everywhere.', boire: true, recit: 'Whoever drinks Odin’s mead becomes a poet or a scholar. Greek poets drank at Hippocrene, the spring that Pegasus opened with his hoof.' },
  { id: 'fil', nom: 'Thread of Fate', prix: 200, max: 2, effet: 'Saves your streak if you miss one day. Used by itself.', recit: 'The Norns decide the lives of men beside the well of Urd. The Greek Fates spin a thread for each of them at birth.' }
];
const objet = id => J.objets[id] || 0;
const ET = { dit: Math.floor(Math.random() * 5), mot: '', sac: new Set() };

/* Trois cartes au choix chaque jour, contre la monnaie des leçons */
const PRIX_CARTE = { common: 60, uncommon: 120, rare: 300, epic: 1000, legendary: 3500, mythic: 11000 };
function cartesDuJour() {
  let s = jourN() * 7919 + (MYTHO === 'grecque' ? 104729 : 13); const rnd = () => (s = (s * 9301 + 49297) % 233280) / 233280;
  const de = l => { const p = CARTES.filter(c => l.includes(c.rarete)); return p[Math.floor(rnd() * p.length)]; };
  return [de(['common', 'uncommon']), de(['rare']), de(['epic', 'epic', 'legendary'])].filter(Boolean);
}
const imgArt = id => `<img src="img/shop/o-${id}-${MYTHO}.webp" width="384" height="240" alt="" loading="lazy" decoding="async">`;
const resteBoost = () => Math.max(0, Math.ceil((J.boost - Date.now()) / 6e4));

function etalHTML() {
  const m = MARCHAND(), jour = cartesDuJour();
  return `<section class="echoppe e-${MYTHO}"><button class="ec-scene" data-parle aria-label="Talk to ${esc(m.nom)}"><img src="${matchMedia('(prefers-reduced-motion:reduce)').matches ? m.img.replace('.webp', '-f.webp') : m.img}" width="1280" height="548" alt="${esc(m.nom)} behind the counter of the shop"></button>
    <p class="ec-dit" aria-live="polite"><b>${esc(m.nom)}</b>${esc(ET.mot || m.dit[ET.dit % m.dit.length])}</p></section>
  <div class="ec-tete"><div><p class="sur">${esc(m.role)}</p><h1>${esc(m.nom)}’s shop</h1></div>
    <p class="ec-bourse"><b>${jMon()} ${J.bourse}</b> ${MON().nom} <span>·</span> <b>${jEcl()} ${eclats()}</b> ${ECL().nom}</p></div>
  <p class="meta">One purse for both mythologies: ${MYTHO === 'nordique' ? 'Hermes sells the same goods under the name of drachmas' : 'Njord sells the same goods against hacksilver'}.</p>
  <h2 class="orn">On the counter</h2>${resteBoost() ? `<p class="ec-actif">Cup of the Poets: +50% XP for ${resteBoost()} more min.</p>` : ''}
  <div class="arts">${ARTICLES.map(a => { const n = objet(a.id), plein = n >= a.max; return `<article class="art"><div class="art-img">${imgArt(a.id)}${n ? `<span class="art-n">You have ${n}</span>` : ''}</div><div class="art-t"><h3>${esc(a.nom)}</h3><p class="art-e">${esc(a.effet)}</p><p class="art-r">${esc(a.recit)}</p>
    <div class="pq-btns"><button class="btn" data-achat="${a.id}" ${plein || J.bourse < a.prix ? 'disabled' : ''}>${plein ? 'Bag full' : `Buy · ${jMon()} ${a.prix}`}</button>${a.boire && n ? `<button class="btn sec" data-boire ${resteBoost() ? 'disabled' : ''}>Drink one</button>` : ''}</div></div></article>`; }).join('')}</div>
  <h2 class="orn">Cards of the day</h2><p>Three cards you can buy directly. ${esc(m.nom)} changes them every morning.</p>
  <div class="jour-c">${jour.map(c => { const a = !!S.tcg.c[c.id]; return `<div>${carteHTML(c, { force: true, fixe: true })}<button class="btn" data-carte-jour="${esc(c.id)}" ${a || J.bourse < PRIX_CARTE[c.rarete] ? 'disabled' : ''}>${a ? 'Owned' : `Buy · ${jMon()} ${PRIX_CARTE[c.rarete]}`}</button></div>`; }).join('')}</div>
  <details class="ec-vrai"><summary>Who is ${esc(m.nom)} in the myths?</summary><p>${esc(m.vrai)} <a href="#perso-${m.perso}">Read the profile</a></p><p class="meta">${esc(m.credit)}</p></details>`;
}
function vendu() { const m = MARCHAND(); ET.mot = m.vendu[Math.floor(Math.random() * m.vendu.length)]; save(); saveJ(); majHud(); son('piece'); const y = scrollY; route(); scrollTo(0, y); toast(`“${esc(ET.mot)}”`); }

/* Le sac, à la porte : on choisit ce qu'on emporte, c'est consommé au début du combat */
const DE_PORTE = () => ARTICLES.filter(a => a.porte && objet(a.id));
const sacHTML = () => { const l = DE_PORTE(); return `<div class="sac"><p><b>Your bag.</b> ${l.length ? 'Tap what you want to use in this fight.' : `Empty. <a href="#boutique">${esc(MARCHAND().nom)}’s shop</a> sells help for the gates.`}</p>${l.map(a => `<button class="chip ${ET.sac.has(a.id) ? 'on' : ''}" data-sac="${a.id}" aria-pressed="${ET.sac.has(a.id)}">${imgArt(a.id)}${esc(a.nom)} ×${objet(a.id)} <small>${esc(a.effet.replace(/ in your next gate/, ''))}</small></button>`).join('')}</div>`; };
function consommer() {
  const o = { coeur: 0, astuce: 0, bouclier: 0, dmg: 0 };
  DE_PORTE().filter(a => ET.sac.has(a.id)).forEach(a => { J.objets[a.id]--; Object.entries(a.porte).forEach(([k, v]) => { o[k] += v; }); });
  if (ET.sac.size) { ET.sac.clear(); saveJ(); } return o;
}
app.addEventListener('click', e => {
  const p = e.target.closest('[data-parle]'); if (p) { ET.mot = ''; ET.dit++; const m = MARCHAND(), d = app.querySelector('.ec-dit'); d.innerHTML = `<b>${esc(m.nom)}</b>${esc(m.dit[ET.dit % m.dit.length])}`; d.classList.remove('neuve'); void d.offsetWidth; d.classList.add('neuve'); return; }
  const a = e.target.closest('[data-achat]'); if (a && !a.disabled) { const x = ARTICLES.find(y => y.id === a.dataset.achat); if (J.bourse < x.prix || objet(x.id) >= x.max) return; J.bourse -= x.prix; J.objets[x.id] = objet(x.id) + 1; return vendu(); }
  if (e.target.closest('[data-boire]')) { if (!objet('hydromel') || resteBoost()) return; J.objets.hydromel--; J.boost = Date.now() + 18e5; saveJ(); notif('Cup of the Poets', '+50% XP for the next 30 minutes.'); const y = scrollY; route(); return scrollTo(0, y); }
  const c = e.target.closest('[data-carte-jour]'); if (c && !c.disabled) { const k = CARTE(c.dataset.carteJour), prix = PRIX_CARTE[k.rarete]; if (S.tcg.c[k.id] || J.bourse < prix) return; J.bourse -= prix; S.tcg.c[k.id] = { n: 0, star: 1, holo: false }; vendu(); verifSucces(); return; }
  const s = e.target.closest('[data-sac]'); if (s) { const id = s.dataset.sac; ET.sac.has(id) ? ET.sac.delete(id) : ET.sac.add(id); s.classList.toggle('on'); s.setAttribute('aria-pressed', ET.sac.has(id)); }
});
