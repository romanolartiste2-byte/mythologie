/* ---------- L'étal du marchand ----------
   Une seule boutique, une seule bourse, les mêmes articles : seuls le marchand et le décor changent.
   Articles gardés dans J.objets {id: nombre} ; J.boost = fin du bonus d'XP. */
J.objets ??= {}; J.boost ??= 0;
const MARCHANDS = parMytho('marchand');
const MARCHAND = () => MARCHANDS[MYTHO];
const ARTICLES = [
  { id: 'pomme', nom: 'Apple of Youth', prix: 80, max: 9, effet: '+1 heart in your next gate.', porte: { coeur: 1 }, recit: 'Idunn keeps the apples that hold off old age for the Norse gods. In Greece, the Hesperides guard golden ones at the edge of the world.' },
  { id: 'source', nom: 'Draught of Memory', prix: 60, max: 9, effet: '+2 Insight in your next gate.', porte: { astuce: 2 }, recit: 'Odin gave an eye to drink at Mimir’s well. Gold leaves buried with some Greeks tell the dead to ask for water from the lake of Memory.' },
  { id: 'bouclier', nom: 'Borrowed Shield', prix: 90, max: 9, effet: 'Stops the first blow in your next gate.', porte: { bouclier: 1 }, recit: 'The shield Svalinn stands before the sun: without it, mountain and sea would burn. The aegis, shaken by Zeus or Athena, throws whole armies into panic.' },
  { id: 'marteau', nom: 'Smith’s Edge', prix: 100, max: 9, effet: '+30% damage in your next gate.', porte: { dmg: .3 }, recit: 'Eitri forged Mjolnir while a fly bit his brother at the bellows. Hephaestus made Achilles a new shield and armour in a single night.' },
  { id: 'hydromel', nom: 'Cup of the Poets', prix: 150, max: 5, effet: '+50% XP for 30 minutes, everywhere.', boire: true, recit: 'Whoever drinks Odin’s mead becomes a poet or a scholar. Greek poets drank at Hippocrene, the spring that Pegasus opened with his hoof.' },
  { id: 'fil', nom: 'Thread of Fate', prix: 200, max: 2, effet: 'Saves your streak if you miss one day. Used by itself.', recit: 'The Norns decide the lives of men beside the well of Urd. The Greek Fates spin a thread for each of them at birth.' }
];
/* Les bruits de la route : un indice sur un monstre caché pas encore trouvé, ou un mot sur le dernier trouvé */
const RUMEUR = parMytho('rumeur');
function rumeur() {
  const l = trM().filter(m => !S.traque[m.id] && m.r), n = trM().length - l.length; if (!l.length) return { t: `You have found all ${n} of the hidden monsters. I have no rumour left to give you.` };
  ET.rum = ((ET.rum ?? jourN() - 1) + 1) % l.length; const m = l[ET.rum], p = D.cartes?.planches.find(x => x.id === m.p); return { t: RUMEUR[MYTHO](m.r), p };
}
const nomArt = a => MOI().nomsArticles?.[a.id] || a.nom; // chaque mythologie nomme les mêmes objets à sa façon
const nomArtId = id => nomArt(ARTICLES.find(a => a.id === id));
const objet = id => J.objets[id] || 0;
const ET = { dit: 0, mot: '', sac: new Set() };
/* Ce qu'il dit suit la partie : dernier boss vaincu, série, bourse, puis ses histoires et les autres boss */
function paroles() {
  const m = MARCHAND(), bat = (D.jeu?.boss || []).map(b => b.id).filter(id => (J.gates[MYTHO + ':' + id] ?? -1) >= 0 && m.boss[id]), der = bat.includes(J.dernierBoss?.[MYTHO]) ? J.dernierBoss[MYTHO] : bat[bat.length - 1];
  return [der && m.boss[der], J.streak >= 3 && m.serie(J.streak), J.bourse >= 1500 ? m.riche : J.bourse < 60 && m.pauvre, ...m.dit, ...bat.filter(id => id !== der).map(id => m.boss[id])].filter(Boolean);
}

/* Trois cartes au choix chaque jour, contre la monnaie des leçons */
const PRIX_CARTE = { common: 60, uncommon: 120, rare: 300, epic: 1000, legendary: 3500, mythic: 11000 };
function cartesDuJour() {
  let s = jourN() * 7919 + MOI().graine; const rnd = () => (s = (s * 9301 + 49297) % 233280) / 233280;
  const de = l => { const p = CARTES.filter(c => l.includes(c.rarete)); return p[Math.floor(rnd() * p.length)]; };
  return [de(['common', 'uncommon']), de(['rare']), de(['epic', 'epic', 'legendary'])].filter(Boolean);
}
const imgArt = id => `<img src="img/shop/o-${id}-${MYTHO}.webp" width="384" height="240" alt="" loading="lazy" decoding="async">`;
const resteBoost = () => Math.max(0, Math.ceil((J.boost - Date.now()) / 6e4));

const BQ = { o: 'objets' }; // rayon ouvert, gardé tant que l'appli reste ouverte
const RAYONS = [['objets', 'Items'], ['paquets', 'Packs'], ['themes', 'Themes'], ['doubles', 'Duplicates']];
function etalHTML() {
  const m = MARCHAND(), dits = paroles();
  return `<section class="echoppe e-${MYTHO}"><button class="ec-scene" data-parle aria-label="Talk to ${esc(m.nom)}">${vif(m.perso, m.img.replace('.webp', '-f.webp'), '', 1280, 548, `${esc(m.nom)} behind the counter of the shop`)}</button>
    <p class="ec-dit" aria-live="polite"><b>${esc(m.nom)}</b>${esc(ET.mot || dits[ET.dit % dits.length])}</p></section><h1 class="cache-lecteur">${esc(m.nom)}’s shop</h1>
  <div class="ec-tete">${trM().length ? '<button class="btn sec" data-rumeur>Ask for a rumour</button>' : '<span></span>'}<p class="ec-bourse"><b>${jMon()} ${J.bourse}</b><b>${jEcl()} ${eclats()}</b></p></div>`;
}
const rayonsHTML = () => `<div class="pf-ong ec-ong" role="group" aria-label="Shelves">${RAYONS.filter(x => x[0] !== 'themes' || THEMES().length).map(([k, n]) => `<button data-rayon="${k}" class="${BQ.o === k ? 'on' : ''}" aria-pressed="${BQ.o === k}">${n}</button>`).join('')}</div>`;
function objetsHTML() {
  const m = MARCHAND(), jour = cartesDuJour();
  return `${resteBoost() ? `<p class="ec-actif">${esc(nomArtId('hydromel'))}: +50% XP for ${resteBoost()} more min.</p>` : ''}
  <div class="arts">${ARTICLES.map(a => { const n = objet(a.id), plein = n >= a.max; return `<article class="art"><div class="art-img">${imgArt(a.id)}${n ? `<span class="art-n" aria-label="You have ${n}">×${n}</span>` : ''}</div><div class="art-t"><h3>${esc(nomArt(a))}</h3><p class="art-e">${esc(a.effet)}</p><details class="art-r"><summary>In the myths</summary>${esc([a.recit, ...Object.values(REG).map(x => x.articles?.[a.id])].filter(Boolean).join(' '))}</details></div>
    <div class="art-b"><button class="btn" data-achat="${a.id}" aria-label="Buy ${esc(nomArt(a))}, ${a.prix}" ${plein || J.bourse < a.prix ? 'disabled' : ''}>${plein ? 'Full' : `${jMon()} ${a.prix}`}</button>${a.boire && n ? `<button class="btn sec" data-boire ${resteBoost() ? 'disabled' : ''}>Drink</button>` : ''}</div></article>`; }).join('')}</div>
  <h2 class="orn">Cards of the day</h2>
  <div class="jour-c">${jour.map(c => { const a = !!S.tcg.c[c.id]; return `<div>${carteHTML(c, { force: true, fixe: true })}<button class="btn" data-carte-jour="${esc(c.id)}" ${a || J.bourse < PRIX_CARTE[c.rarete] ? 'disabled' : ''}>${a ? 'Owned' : `${jMon()} ${PRIX_CARTE[c.rarete]}`}</button></div>`; }).join('')}</div>
  <details class="ec-vrai"><summary>Who is ${esc(m.nom)} in the myths?</summary><p>${esc(m.vrai)} <a href="#perso-${m.perso}">Read the profile</a></p><p>${esc(m.role)}. The purse is the same in every mythology: ${Object.keys(REG).filter(m => m !== MYTHO).map(m => REG[m].bourse).join(', ')}.</p><p class="meta">${esc(m.credit)}</p></details>`;
}
app.addEventListener('click', e => { const b = e.target.closest('[data-rayon]'); if (!b || b.dataset.rayon === BQ.o) return; BQ.o = b.dataset.rayon; son('clic'); document.querySelectorAll('[data-rayon]').forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b); }); document.getElementById('rayon').innerHTML = rayonHTML(); });
function vendu(id) { const m = MARCHAND(); ET.mot = m.achat[id] || m.vendu[Math.floor(Math.random() * m.vendu.length)]; save(); saveJ(); majHud(); son('piece'); const y = scrollY; route(); scrollTo(0, y); toast(`“${esc(ET.mot)}”`);
  const s = app.querySelector('.echoppe'); if (s && !CALME) { s.classList.add('vendu'); s.insertAdjacentHTML('beforeend', `<div class="pluie" aria-hidden="true">${Array.from({ length: 9 }, (_, i) => `<i style="--x:${28 + i * 5.5}%;--d:${i * 45}ms;--h:${-60 - (i * 37) % 50}px">${jMon()}</i>`).join('')}</div>`); setTimeout(() => { s.classList.remove('vendu'); s.querySelector('.pluie')?.remove(); }, 1300); } }

/* Le sac, à la porte : on choisit ce qu'on emporte, c'est consommé au début du combat */
const DE_PORTE = () => ARTICLES.filter(a => a.porte && objet(a.id));
const sacHTML = () => { const l = DE_PORTE(); return `<div class="sac"><p><b>Your bag.</b> ${l.length ? 'Tap what you want to use in this fight.' : `Empty. <a href="#boutique">${esc(MARCHAND().nom)}’s shop</a> sells help for the gates.`}</p>${l.map(a => `<button class="chip ${ET.sac.has(a.id) ? 'on' : ''}" data-sac="${a.id}" aria-pressed="${ET.sac.has(a.id)}">${imgArt(a.id)}${esc(nomArt(a))} ×${objet(a.id)} <small>${esc(a.effet.replace(/ in your next gate/, ''))}</small></button>`).join('')}</div>`; };
function consommer() {
  const o = { coeur: 0, astuce: 0, bouclier: 0, dmg: 0 };
  DE_PORTE().filter(a => ET.sac.has(a.id)).forEach(a => { J.objets[a.id]--; Object.entries(a.porte).forEach(([k, v]) => { o[k] += v; }); });
  if (ET.sac.size) { ET.sac.clear(); saveJ(); } return o;
}
app.addEventListener('click', e => {
  const p = e.target.closest('[data-parle]'); if (p) { ET.mot = ''; ET.dit++; const m = MARCHAND(), l = paroles(), d = app.querySelector('.ec-dit'); d.innerHTML = `<b>${esc(m.nom)}</b>${esc(l[ET.dit % l.length])}`; d.classList.remove('neuve'); void d.offsetWidth; d.classList.add('neuve'); return; }
  if (e.target.closest('[data-rumeur]')) { const r = rumeur(), d = app.querySelector('.ec-dit'); d.innerHTML = `<b>${esc(MARCHAND().nom)}</b>${esc(r.t)}${r.p ? ` <a href="#carte-${esc(r.p.id)}">Look on the map: ${esc(r.p.nom)}</a>` : ''}`; d.classList.remove('neuve'); void d.offsetWidth; d.classList.add('neuve'); return; }
  const a = e.target.closest('[data-achat]'); if (a && !a.disabled) { const x = ARTICLES.find(y => y.id === a.dataset.achat); if (J.bourse < x.prix || objet(x.id) >= x.max) return; J.bourse -= x.prix; J.objets[x.id] = objet(x.id) + 1; return vendu(x.id); }
  if (e.target.closest('[data-boire]')) { if (!objet('hydromel') || resteBoost()) return; J.objets.hydromel--; J.boost = Date.now() + 18e5; saveJ(); notif(nomArtId('hydromel'), '+50% XP for the next 30 minutes.'); const y = scrollY; route(); return scrollTo(0, y); }
  const c = e.target.closest('[data-carte-jour]'); if (c && !c.disabled) { const k = CARTE(c.dataset.carteJour), prix = PRIX_CARTE[k.rarete]; if (S.tcg.c[k.id] || J.bourse < prix) return; J.bourse -= prix; S.tcg.c[k.id] = { n: 0, star: 1, holo: false }; vendu(); verifSucces(); return; }
  const s = e.target.closest('[data-sac]'); if (s) { const id = s.dataset.sac; ET.sac.has(id) ? ET.sac.delete(id) : ET.sac.add(id); s.classList.toggle('on'); s.setAttribute('aria-pressed', ET.sac.has(id)); }
});
