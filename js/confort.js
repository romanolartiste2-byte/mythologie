/* ---------- Confort : mythologie en un geste, noms expliqués, tutoriels, combats et victoires ---------- */

/* ----- Passer d'une mythologie à l'autre, en gardant la page quand elle existe des deux côtés ----- */
(() => {
  // Un seul bouton, qui ouvre la liste : elle peut grandir sans prendre de place dans l'en-tête.
  const b = document.createElement('div'); b.className = 'bascule';
  b.innerHTML = `<button class="on" data-mondes aria-haspopup="true" aria-expanded="false" aria-label="Mythology: ${MYTHOS[MYTHO]}. Change"><i aria-hidden="true">${SIGLE[MYTHO]}</i><span>${MYTHOS[MYTHO]}</span><em aria-hidden="true">▾</em></button><div class="mondes-l" role="group" aria-label="Mythology" hidden></div>`;
  document.querySelector('.top .logo').after(b);
  const t = b.firstElementChild, l = b.lastElementChild, ouvre = o => { l.hidden = !o; t.setAttribute('aria-expanded', o); };
  b.onclick = e => {
    const m = e.target.closest('[data-bascule]')?.dataset.bascule; if (m) return m === MYTHO ? ouvre(false) : changerMytho(m, true);
    if (!e.target.closest('[data-mondes]')) return;
    l.innerHTML = Object.keys(MYTHOS).map(k => { const n = nbLecons(k); return `<button data-bascule="${k}" class="${k === MYTHO ? 'on' : ''}" aria-pressed="${k === MYTHO}"><i aria-hidden="true">${SIGLE[k]}</i><span>${MYTHOS[k]}</span><small>${n ? `${n} lesson${n > 1 ? 's' : ''} done` : 'New'}${REG[k].chantier ? ' · under construction' : ''}</small></button>`; }).join('');
    ouvre(l.hidden);
  };
  document.addEventListener('click', e => { if (!b.contains(e.target)) ouvre(false); }); addEventListener('keydown', e => { if (e.key === 'Escape' && !l.hidden) { ouvre(false); t.focus(); } });
})();

/* ----- Noms expliqués : on touche un nom souligné, une petite fiche répond ----- */
const unType = t => ({ hero: 'Hero', spell: 'Magic' })[t] || CTYPES[t]?.replace(/s$/, '') || '';
const NOMS = new Map(), NOMS_BAS = new Map();
const NOM_ZONES = '.lecture,.fiche>div:last-child,.fc>div:last-child,.para,.retenir,.accroche,#jlExp>*,.cx-corps,.fiche-c>div:last-child,.gate-in';
const cleNom = s => s.replace(/’/g, "'").replace(/'s$|'$/, '').toLowerCase();
function prepNoms() {
  NOMS.clear(); NOMS_BAS.clear();
  const pose = (n, v) => { const k = cleNom(n); if (k.length > 2 && !NOMS.has(k)) NOMS.set(k, v); }, communs = new Set(D.communs || []);
  D.personnages.forEach(p => pose(p.nom, { t: 'perso', id: p.id }));
  // Autres noms (Bacchus, Balder, Ragnar…), sauf ceux qui sont aussi des mots courants ou le nom d'un autre
  const AMBIGUS = /^(Memory|Nobody|Love|Forethought|Afterthought|Alexander|Anti|Menu|Buto|Hapy|Hike|Anubis|Medium|Urania|Clio)$/;
  D.personnages.forEach(p => [...(p.autres_noms || []), ...(p.nom.match(/^(Helgi|Ragnar|Grettir|Ramesses|Scylla|Charybdis)\b/) || []).slice(0, 1)].forEach(a => { if (/^\p{Lu}[\p{L}-]{3,}$/u.test(a) && !AMBIGUS.test(a) && !communs.has(a.toLowerCase())) pose(a, { t: 'perso', id: p.id }); }));
  CARTES.forEach(c => {
    const n = c.nom.replace(/^(The|A|An) /, ''), v = { t: 'carte', id: c.id };
    [n, ...(/ and /.test(n) ? n.split(/ and |, /) : [])].map(x => x.replace(/^the /, '')).forEach(x => { if (/^\p{Lu}/u.test(x) && (/ /.test(x) || !communs.has(x.toLowerCase()))) pose(x, v); });
  });
  (D.glossaire || []).forEach((g, i) => g[0].forEach(a => { const v = { t: 'mot', id: i }; if (/^\p{Ll}/u.test(a)) NOMS_BAS.set(a, v); else NOMS.set(cleNom(a), NOMS.get(cleNom(a))?.t === 'perso' ? NOMS.get(cleNom(a)) : v); }));
}
function relierNoms(z) {
  if (z.dataset.noms || !NOMS.size || z.parentElement.closest('[data-noms]')) return; z.dataset.noms = 1;
  const vus = new Set(), h1 = cleNom(app.querySelector('h1')?.textContent || ''), w = document.createTreeWalker(z, NodeFilter.SHOW_TEXT), l = []; while (w.nextNode()) l.push(w.currentNode);
  for (const n of l) {
    if (n.parentElement.closest('a,button,summary,h1,h2,h3,select,figure,figcaption,.chips,.tcg,.arbre,.quiz,.options,ul.sources,.meta,.sur,.cx-ch')) continue;
    const t = n.data, re = /\p{Lu}[\p{L}'’-]*(?: (?:of |the |and )?(?:el-)?\p{Lu}[\p{L}'’-]*)*|\p{Ll}{4,}/gu, f = document.createDocumentFragment(); let m, d = 0;
    while (m = re.exec(t)) {
      let mots = m[0].split(' '), pris = null;
      if (mots.length === 1) { const c = NOMS.get(cleNom(m[0])); const v = /^\p{Lu}/u.test(m[0]) ? c : NOMS_BAS.get(m[0]); if (v) pris = [m.index, m[0], v]; }
      else boucle: for (let a = 0; a < mots.length; a++) for (let b = mots.length; b > a; b--) { const s = mots.slice(a, b).join(' '), v = /^\p{Lu}/u.test(s) && NOMS.get(cleNom(s)); if (v) { pris = [m.index + (a ? mots.slice(0, a).join(' ').length + 1 : 0), s, v]; break boucle; } }
      if (!pris) continue; const [i, s, v] = pris; re.lastIndex = i + s.length; const k = v.t + v.id;
      if (vus.has(k) || cleNom(s) === h1) continue; vus.add(k);
      const fin = s.match(/['’]s?$/)?.[0] || '', b = document.createElement('button'); b.type = 'button'; b.className = 'nom'; b.dataset.nom = k; b.textContent = fin ? s.slice(0, -fin.length) : s;
      f.append(t.slice(d, i), b, fin); d = i + s.length;
    }
    if (d) { f.append(t.slice(d)); n.replaceWith(f); }
  }
}
function ficheNom(b) {
  const [, t, id] = b.dataset.nom.match(/^(perso|carte|mot)(.+)$/), p = document.getElementById('nomP') || (() => { const x = document.createElement('aside'); x.id = 'nomP'; x.setAttribute('role', 'dialog'); return x; })();
  let img = '', nom, sur, txt, lien = '';
  if (t === 'mot') { const g = D.glossaire[+id]; nom = /^\p{Ll}/u.test(g[0][0]) ? g[0][0][0].toUpperCase() + g[0][0].slice(1) : g[0][0]; sur = g[1]; txt = g[2]; }
  else { const c = CARTE(id), q = t === 'perso' ? P(id) : null; if (!c && !q) return; if (c) img = `<span class="np-i">${artCarte(c)}</span>`; nom = q?.nom || c.nom; sur = q ? q.groupe : unType(c.type); txt = q?.role || c.texte; lien = `<a href="${q ? '#perso-' + esc(id) : '#fiche-' + esc(id)}">Read more</a>`; }
  p.innerHTML = `<button class="cx-x" data-nom-x aria-label="Close">✕</button>${img}<div><b class="np-n">${esc(nom)}</b><small>${esc(sur)}</small><p>${inl(txt)}</p>${lien}</div>`;
  (b.closest('dialog,.ouverture') || document.body).append(p); p.hidden = false; son('clic');
  const r = b.getBoundingClientRect(), L = Math.min(380, innerWidth - 24), h = p.offsetHeight; p.style.width = L + 'px'; p.style.left = Math.max(12, Math.min(innerWidth - L - 12, r.left + r.width / 2 - L / 2)) + 'px';
  const y = r.bottom + 8 + p.offsetHeight < innerHeight - 70 ? r.bottom + 8 : Math.max(8, r.top - p.offsetHeight - 8); p.style.top = y + 'px';
}
const fermerNom = () => { const p = document.getElementById('nomP'); if (p) p.hidden = true; };
document.addEventListener('click', e => { const b = e.target.closest?.('.nom'); if (b) { e.preventDefault(); e.stopPropagation(); return ficheNom(b); } if (e.target.closest?.('[data-nom-x]') || !e.target.closest?.('#nomP') || e.target.closest?.('#nomP a')) fermerNom(); }, true);
document.addEventListener('keydown', e => { if (e.key === 'Escape') fermerNom(); });
addEventListener('scroll', fermerNom, { passive: true }); addEventListener('hashchange', fermerNom);
new MutationObserver(l => { if (l.some(m => m.addedNodes.length)) { document.querySelectorAll(NOM_ZONES).forEach(relierNoms); if (app.querySelector('.arene,.choix')) document.getElementById('tuto')?.remove(); } }).observe(document.body, { childList: true, subtree: true });

/* ----- Tutoriels : montrés une fois par endroit, puis derrière un bouton « ? » ----- */
J.tutos ??= {};
const TUTOS = [
  [/^accueil$/, 'accueil', 'Welcome to Mythbound', ['Follow the Path to learn a mythology lesson by lesson. Side stories, the map and the games add to it.', 'Five tabs: Home, Learn, World, Play and Cards. The row under the header shows the pages of the tab you are in.', 'The sign at the top opens the list of mythologies. Change world at any time: your level is shared, your cards are not.', 'A name with a dotted line under it can be tapped: a small note tells you who or what it is.']],
  [/^aujourdhui$/, 'jour', 'Your day in one place', ['This page gathers what is useful today: packs, a lesson, ten questions, your quests.', 'Do them in any order. A step is ticked as soon as it is done.']],
  [/^parcours$/, 'parcours', 'The Path', ['Each point is a short lesson followed by a few questions. Three right answers out of four clear it.', 'When every lesson of a chapter is cleared, the gate of its guardian opens.', 'Everything comes from the ancient texts. The source is given at the end.']],
  [/^carte($|-)/, 'carte', 'Travel on the map', ['Drag to move, pinch or use the wheel to zoom. Tap a place to learn what happened there.', 'Zoom in close: a pair of eyes in the dark is a hidden monster. Beat it to win its card.', 'A small light marks a hidden quest, a trail of riddles across the map.']],
  [/^gate-|^ragnarok$/, 'gate', 'How a gate works', ['Every right answer strikes the guardian. Several in a row build a combo and hit harder.', 'A wrong answer, or no answer in time, costs one heart. With no heart left, you fall.', 'Clearing a rank opens the next rank.']],
  [/^(cartes|albums)($|-)/, 'cartes', 'Your collection', ['A free pack is ready every hour, and up to ten wait for you.', 'Tap a card to see it closely. Duplicates make it stronger, or can be sold.', 'Put three cards in your battle deck: they help you at the gates. Finishing an album gives a title and a reward.']],
  [/^boutique$/, 'boutique', 'The shop', ['The shelves are under the merchant: items, packs, themes and duplicates.', 'One shop, one purse: the same goods and the same money in every mythology. Only the merchant changes.', 'What helps at the gates is chosen on the page of the gate, just before the fight.', 'Packs cost the currency you win by learning. The fifth card is always Rare or better.', 'A themed pack only holds cards from one story or one family.', 'Face-down cards glow with the colour of their rarity: grey, green, blue, violet, gold, then red for Mythic.']],
  [/^etude$/, 'etude', 'Study your cards', ['The app asks about cards you own. A card you miss comes back sooner, a card you know comes back later.']],
  [/^revision$/, 'revision', 'Review', ['Questions you missed come back here at growing intervals, so that you remember them for good. A few minutes a day are enough.']],
  [/^talents$/, 'talents', 'The talent tree', ['Lessons, gates and stories give points. Spend them from top to bottom: each talent needs the one above it.', 'The middle talents, between the two trees, need work in two mythologies.']],
  [/^duel$/, 'duel', 'The card duel', ['On a card, the blue number is the energy it costs. ⚔ is the damage it deals, ❤ is the damage it can take.', 'You start with 1 energy and get 1 more each turn. A right answer adds 1 energy and a card.', 'A lane is a column. Your card strikes the card facing it. If nobody is there, it strikes your opponent.', 'Tap any card, on the table or in your hand, to read what it does.']],
  [/^expedition$/, 'expedition', 'The Expedition', ['Choose your road on the map, one step at a time. Each step is a fight, a riddle, a rest or a find.', 'Your hearts are not refilled between fights, so choose your rests well.']],
  [/^tour$/, 'tour', 'The endless tower', ['Each right answer strikes the guardian of the floor. Your hearts carry over from floor to floor.', 'Every ten floors a camp is reached. You can start again from it next time.']],
  [/^statut$/, 'statut', 'Your hunter', ['Each level gives stat points. Tap the + next to a stat to spend them: they count at the gates.', 'Tap your portrait to choose another one. Sound, sync, backup and offline mode are in the Settings tab.']],
  [/^arbre$/, 'arbre', 'The family tree', ['Move and zoom as on the map. Tap a figure to see parents, partners and children.']]
];
const tutoIci = () => { const h = decodeURIComponent(location.hash.slice(1)) || 'accueil'; return TUTOS.find(([r]) => r.test(h)); };
let tutoT;
function tutoMontre(t, i = 0) {
  document.getElementById('tuto')?.remove(); const [, id, nom, l] = t, z = document.createElement('aside'); z.id = 'tuto'; z.className = 'syswin'; z.setAttribute('role', 'dialog'); z.setAttribute('aria-label', 'How it works: ' + nom);
  z.innerHTML = `<p class="sys-h">◆ HOW IT WORKS · ${i + 1}/${l.length}</p><h3>${esc(nom)}</h3><p>${esc(l[i])}</p><div class="tu-b"><button class="lien-btn" data-tu="x">${i < l.length - 1 ? 'Skip' : ''}</button><span>${l.map((_, k) => `<i class="${k === i ? 'on' : ''}"></i>`).join('')}</span><button class="btn" data-tu="s">${i < l.length - 1 ? 'Next' : 'Got it'}</button></div>`;
  document.body.append(z); const fin = () => { z.remove(); J.tutos[id] = 1; saveJ(); };
  z.onclick = e => { const a = e.target.closest('[data-tu]')?.dataset.tu; if (a === 'x') fin(); if (a === 's') i < l.length - 1 ? tutoMontre(t, i + 1) : fin(); };
}
function tutoPage() {
  clearTimeout(tutoT); document.getElementById('tuto')?.remove(); const t = tutoIci(), b = document.getElementById('aide'); b.hidden = !t;
  if (t && !J.tutos[t[1]]) tutoT = setTimeout(() => { if (!document.querySelector('.ouverture,.triomphe,.entree,dialog[open],.arene,.choix') && tutoIci() === t) tutoMontre(t); }, 900);
}
(() => { const b = document.createElement('button'); b.id = 'aide'; b.className = 'son-b'; b.textContent = '?'; b.setAttribute('aria-label', 'How this page works'); document.getElementById('son').before(b); b.onclick = () => { const t = tutoIci(); if (t) tutoMontre(t); }; })();
addEventListener('hashchange', () => setTimeout(tutoPage, 80));

/* ----- Entrée en scène d'un combat ----- */
function entreeBoss(nom, sous, img, apres) {
  SO.boss = true; ambiance(); son('gong'); charger(`fx-${SM().fx}-triomphe`);
  const z = document.createElement('div'); z.className = 'entree'; z.innerHTML = `<div class="en-i">${img}</div><p>${esc(sous)}</p><h2>${esc(nom)}</h2>`; document.body.append(z);
  let f = false; const fin = () => { if (f) return; f = true; z.classList.add('part'); setTimeout(() => z.remove(), 350); apres(); }; z.onclick = fin; setTimeout(fin, CALME ? 700 : 2100);
}
const finBoss = () => { if (SO.boss) { SO.boss = false; ambiance(); } };
addEventListener('hashchange', finBoss);

/* ----- Victoire : plein écran, butin compté un par un ----- */
function triomphe({ nom, sous, img, butin, extra = '', carte, boutons = '<button class="btn" data-tri>Continue</button>', apres }) {
  document.querySelector('.triomphe')?.remove(); finBoss(); son('triomphe'); fermerNom();
  const z = document.createElement('div'); z.className = 'triomphe'; z.setAttribute('role', 'dialog'); z.setAttribute('aria-label', 'Victory');
  z.innerHTML = `<div class="tri-r" aria-hidden="true"></div><canvas aria-hidden="true"></canvas><div class="tri-c"><div class="tri-i">${img}<i></i></div><p class="sys-h">${esc(sous)}</p><h1>Victory</h1><p class="tri-n">${esc(nom)} is defeated</p>
    <ul class="tri-b">${butin.map(([v, t], i) => `<li style="--d:${900 + i * 380}ms"><b data-n="${esc(v)}">${typeof v === 'number' ? '+0' : esc(v)}</b><span>${esc(t)}</span></li>`).join('')}</ul>${carte ? `<div class="tri-k" style="--d:${1000 + butin.length * 380}ms">${carte}</div>` : ''}<div class="tri-x" style="--d:${1200 + butin.length * 380}ms">${extra}<div class="suite">${boutons}</div></div></div>`;
  document.body.append(z); document.documentElement.classList.add('fige');
  z.querySelectorAll('.tri-b b').forEach((b, i) => { const n = butin[i][0]; setTimeout(() => { if (!z.isConnected) return; son('piece'); if (typeof n !== 'number') return; const t0 = performance.now(); (function pas(t) { const k = CALME ? 1 : Math.min(1, (t - t0) / 600); b.textContent = '+' + Math.round(n * k); if (k < 1 && z.isConnected) requestAnimationFrame(pas); })(t0); }, 900 + i * 380); });
  if (!CALME) braises(z.querySelector('canvas'), z);
  z.addEventListener('click', e => { if (e.target.closest('[data-tri],a')) { z.remove(); document.documentElement.classList.remove('fige'); apres?.(e.target.closest('[data-tri]')?.dataset.tri || ''); } });
  setTimeout(() => z.querySelector('.suite .btn')?.focus({ preventScroll: true }), 1300 + butin.length * 380);
}
addEventListener('hashchange', () => { document.querySelector('.triomphe')?.remove(); document.documentElement.classList.remove('fige'); });
function braises(cv, z) { // étincelles qui montent, à la couleur du monde
  const g = cv.getContext('2d'), W = cv.width = innerWidth, H = cv.height = innerHeight, c = MOI().eclats;
  const p = Array.from({ length: Math.min(110, W / 7) }, () => ({ x: W / 2, y: H * .34, a: Math.random() * 6.28, v: 90 + Math.random() * 420, r: 1 + Math.random() * 2.6, c: c[Math.floor(Math.random() * 3)], d: 1.6 + Math.random() * 2.4 })), t0 = performance.now();
  (function pas(t) { if (!z.isConnected) return; const s = (t - t0) / 1000; g.clearRect(0, 0, W, H); let vif = false; for (const q of p) { const k = s / q.d; if (k > 1) continue; vif = true; const e = 1 - Math.exp(-s * 2.2); g.globalAlpha = 1 - k; g.fillStyle = q.c; g.beginPath(); g.arc(q.x + Math.cos(q.a) * q.v * e, q.y + Math.sin(q.a) * q.v * e + 60 * s * s * .5, q.r, 0, 7); g.fill(); } if (vif) requestAnimationFrame(pas); })(t0);
}

/* ----- Recherche partout : récits, leçons, personnages, lieux, cartes, mots ----- */
const RQ = { q: (() => { try { return sessionStorage.getItem('rq') || ''; } catch (e) { return ''; } })() }, platS = s => String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/ð/g, 'd').replace(/þ/g, 'th').replace(/æ/g, 'ae').replace(/œ/g, 'oe').replace(/ø/g, 'o');
const brutS = t => String(t || '').replace(/[*_#]/g, '');
function indexR() {
  if (RQ.m === MYTHO && RQ.n === CARTES.length) return RQ.i;
  const I = [], met = (g, h, nom, sur, txt, k, autres = '') => I.push({ g, h, nom, sur, txt: brutS(txt), k, a: platS(nom), b: platS(autres), c: platS(txt) }), persos = new Set(D.personnages.map(p => p.id));
  D.personnages.forEach(p => met('Gods and creatures', 'perso-' + p.id, p.nom, p.groupe, p.role.replace(/\.$/, '') + '. ' + (p.resume || ''), 'perso:' + p.id, [].concat(p.autres_noms || []).join(' ')));
  D.lecons.forEach(l => met('Lessons', 'lecon-' + l.id, l.titre, 'Lesson', l.accroche + ' ' + (l.sections || []).map(s => (s.titre || '') + ' ' + (s.texte || '')).join(' '), 'lecon:' + l.id));
  D.histoires.forEach(h => met('Stories', 'histoire-' + h.id, h.titre, 'Story', h.accroche + ' ' + h.texte, 'histoire:' + h.id));
  CARTES.forEach(c => persos.has(c.id) || met('Cards', 'fiche-' + c.id, c.nom, unType(c.type) || 'Card', c.texte, null, c.id.replace(/-/g, ' ')));
  (D.glossaire || []).forEach((g, i) => met('Words explained', '', g[0][0], g[1], g[2], 'mot' + i, g[0].join(' ')));
  Object.assign(RQ, { m: MYTHO, n: CARTES.length }); return RQ.i = I;
}
function trouveR(q) {
  const mots = platS(q.replace(/['’]s\b/gi, '')).split(/[^a-z0-9]+/).filter(Boolean); if (!mots.length) return null;
  const debut = (s, m) => s.startsWith(m) || s.includes(' ' + m), r = [];
  for (const x of indexR()) {
    let n = 0;
    for (const m of mots) { const p = x.a === m ? 12 : debut(x.a, m) ? 8 : debut(x.b, m) ? 6 : m.length > 2 && x.a.includes(m) ? 3 : m.length > 2 && debut(x.c, m) ? 1 : 0; if (!p) { n = 0; break; } n += p; }
    if (n) r.push([n, x]);
  }
  return r.sort((a, b) => b[0] - a[0] || a[1].nom.length - b[1].nom.length);
}
// Nom mal écrit : les noms les plus proches (distance d'édition)
function prochesR(q) {
  const m = platS(q).trim(); if (m.length < 3) return [];
  const dist = (a, b) => { let l = [...Array(b.length + 1).keys()]; for (let i = 1; i <= a.length; i++) { let p = l[0]; l[0] = i; for (let j = 1; j <= b.length; j++) { const t = l[j]; l[j] = Math.min(t + 1, l[j - 1] + 1, p + (a[i - 1] !== b[j - 1])); p = t; } } return l[b.length]; };
  const max = m.length < 5 ? 1 : m.length < 9 ? 2 : 3, v = new Map();
  indexR().forEach(x => (x.a + ' ' + x.b).split(/[^a-z]+/).concat(x.a).forEach(w => { if (w.length > 2 && Math.abs(w.length - m.length) <= max) { const d = dist(m, w); if (d <= max && !(v.get(w) <= d)) v.set(w, d); } }));
  return [...v].sort((a, b) => a[1] - b[1]).slice(0, 5).map(x => x[0]);
}
const extraitR = (x, q) => { const m = platS(q).split(/[^a-z0-9]+/).find(w => w.length > 2 && x.c.includes(w)), i = m && x.c.length === x.txt.length ? x.c.indexOf(m) : 0, d = i > 70 ? x.txt.indexOf(' ', i - 50) + 1 : 0; return (d ? '…' : '') + x.txt.slice(d, d + 130).replace(/\s\S*$/, '') + '…'; };
function listeR() {
  const r = trouveR(RQ.q); if (!r) return `<p class="meta">Try a name, a place, an object or an idea: ${MOI().recherche.map(w => `<button class="chip" data-rq="${w}">${w}</button>`).join(' ')}</p>`;
  const bas = `<p class="meta rq-bas">Only ${esc(MYTHOS[MYTHO])} mythology is searched here. ${AUTRES().map(m => `<button class="lien-btn" data-rqautre="${m}">Search the ${esc(MYTHOS[m])} side</button>`).join(' · ')}</p>`;
  if (!r.length) return `<p>Nothing found for “${esc(RQ.q)}”. ${(pr => pr.length ? `Did you mean ${pr.map(w => `<button class="chip" data-rq="${esc(w)}">${esc(w[0].toUpperCase() + w.slice(1))}</button>`).join(' ')}` : 'Check the spelling, or try fewer letters.')(prochesR(RQ.q))}</p>${bas}`;
  const g = new Map(); r.forEach(([n, x]) => g.set(x.g, [...(g.get(x.g) || []), [n, x]]));
  return `<p class="meta" role="status">${r.length} result${r.length > 1 ? 's' : ''}</p>` + [...g].sort((a, b) => b[1][0][0] - a[1][0][0]).map(([t, l]) => { const tout = RQ.t === t, v = l.slice(0, tout ? 80 : 6);
    return `<h2 class="orn">${esc(t)}</h2><ul class="rq">${v.map(([, x]) => { const c = x.h.startsWith('fiche-') ? CARTE(x.h.slice(6)) : null, im = c ? `<i class="rq-i">${artCarte(c)}</i>` : x.h ? `<i class="rq-i">${thumb(x.k)}</i>` : '';
      return `<li>${x.h ? `<a href="#${esc(x.h)}">` : '<div>'}${im}<span><b>${esc(x.nom)}</b> <small>${esc(x.sur)}</small><em>${esc(extraitR(x, RQ.q))}</em></span>${x.h ? '</a>' : '</div>'}</li>`; }).join('')}</ul>${l.length > v.length ? `<button class="btn sec" data-rqplus="${esc(t)}">Show more (${l.length - v.length})</button>` : ''}`; }).join('') + bas;
}
VUES_PLUS.recherche = () => `<h1>Search</h1><input type="search" id="rqQ" placeholder="Gods, stories, places, cards…" aria-label="Search everything" autocomplete="off" value="${esc(RQ.q)}"><div id="rqL">${listeR()}</div>`;
APRES_PLUS.recherche = () => { const i = document.getElementById('rqQ'), z = document.getElementById('rqL'); let t; i.oninput = () => { clearTimeout(t); t = setTimeout(() => { RQ.q = i.value; RQ.t = ''; z.innerHTML = listeR(); }, 120); }; if (!RQ.q || matchMedia('(pointer:fine)').matches) i.focus(); };
document.addEventListener('click', e => {
  const m = e.target.closest?.('[data-rq]'), p = e.target.closest?.('[data-rqplus]'), a = e.target.closest?.('[data-rqautre]');
  if (m) { RQ.q = m.dataset.rq; document.getElementById('rqQ').value = RQ.q; } else if (p) RQ.t = p.dataset.rqplus; else if (a) { try { sessionStorage.setItem('rq', RQ.q); } catch (x) {} return changerMytho(a.dataset.rqautre, true); } else return;
  document.getElementById('rqL').innerHTML = listeR();
});
document.addEventListener('keydown', e => { if (e.key === '/' && !e.target.closest('input,textarea,select,dialog,.arene')) { e.preventDefault(); location.hash = '#recherche'; } });
{ const a = document.createElement('a'); a.href = '#recherche'; a.className = 'son-b rq-h'; a.setAttribute('aria-label', 'Search'); a.innerHTML = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg>'; document.getElementById('son').before(a); }
