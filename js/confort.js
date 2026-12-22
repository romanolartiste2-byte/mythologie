/* ---------- Confort : mythologie en un geste, noms expliqués, tutoriels, combats et victoires ---------- */

/* ----- Passer d'une mythologie à l'autre, en gardant la page quand elle existe des deux côtés ----- */
(() => {
  const b = document.createElement('div'); b.className = 'bascule'; b.setAttribute('role', 'group'); b.setAttribute('aria-label', 'Mythology');
  b.innerHTML = Object.entries(MYTHOS).map(([k, n]) => `<button data-bascule="${k}" class="${k === MYTHO ? 'on' : ''}" aria-pressed="${k === MYTHO}" title="${n} mythology"><i aria-hidden="true">${SIGLE[k]}</i><span>${n}</span></button>`).join('');
  document.querySelector('.top .logo').after(b);
  b.onclick = e => { const m = e.target.closest('[data-bascule]')?.dataset.bascule; if (m && m !== MYTHO) changerMytho(m, true); };
})();

/* ----- Noms expliqués : on touche un nom souligné, une petite fiche répond ----- */
const NOMS = new Map(), NOMS_BAS = new Map();
const NOM_ZONES = '.lecture,.fiche>div:last-child,.fc>div:last-child,.para,.retenir,.accroche,#jlExp>*,.cx-corps,.fiche-c>div:last-child,.gate-in';
const cleNom = s => s.replace(/’/g, "'").replace(/'s$|'$/, '').toLowerCase();
function prepNoms() {
  NOMS.clear(); NOMS_BAS.clear();
  const pose = (n, v) => { const k = cleNom(n); if (k.length > 2 && !NOMS.has(k)) NOMS.set(k, v); }, communs = new Set(D.communs || []);
  D.personnages.forEach(p => { const v = { t: 'perso', id: p.id }; pose(p.nom, v); });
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
    if (n.parentElement.closest('a,button,h1,h2,h3,select,figure,figcaption,.chips,.tcg,.arbre,.quiz,.options,ul.sources,.meta,.sur,.cx-ch')) continue;
    const t = n.data, re = /\p{Lu}[\p{L}'’-]*(?: (?:of |the |and )?\p{Lu}[\p{L}'’-]*)*|\p{Ll}{4,}/gu, f = document.createDocumentFragment(); let m, d = 0;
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
  else { const c = CARTE(id), q = t === 'perso' ? P(id) : null; if (!c && !q) return; if (c) img = `<span class="np-i">${artCarte(c)}</span>`; nom = q?.nom || c.nom; sur = q ? q.groupe : CTYPES[c.type]?.replace(/s$/, '') || ''; txt = q?.role || c.texte; lien = `<a href="${q ? '#perso-' + esc(id) : '#fiche-' + esc(id)}">Read more</a>`; }
  p.innerHTML = `<button class="cx-x" data-nom-x aria-label="Close">✕</button>${img}<div><b class="np-n">${esc(nom)}</b><small>${esc(sur)}</small><p>${esc(txt)}</p>${lien}</div>`;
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
  [/^accueil$/, 'accueil', 'Welcome to Mythbound', ['Follow the Path to learn a mythology lesson by lesson. Side stories, the map and the games add to it.', 'The two signs at the top, ᛗ and Ω, switch between Norse and Greek at any time. Your level is shared, your cards are not.', 'A name with a dotted line under it can be tapped: a small note tells you who or what it is.']],
  [/^aujourdhui$/, 'jour', 'Your day in one place', ['This page gathers what is useful today: packs, a lesson, ten questions, your quests.', 'Do them in any order. A step is ticked as soon as it is done.']],
  [/^parcours$/, 'parcours', 'The Path', ['Each point is a short lesson followed by a few questions. Three right answers out of four clear it.', 'When every lesson of a chapter is cleared, the gate of its guardian opens.', 'Everything comes from the ancient texts. The source is given at the end.']],
  [/^carte($|-)/, 'carte', 'Travel on the map', ['Drag to move, pinch or use the wheel to zoom. Tap a place to learn what happened there.', 'Zoom in close: a pair of eyes in the dark is a hidden monster. Beat it to win its card.', 'A small light marks a hidden quest, a trail of riddles across the map.']],
  [/^gate-|^ragnarok$/, 'gate', 'How a gate works', ['Every right answer strikes the guardian. Several in a row build a combo and hit harder.', 'A wrong answer, or no answer in time, costs one heart. With no heart left, you fall.', 'Clearing a rank for the first time gives a card pack and opens the next rank.']],
  [/^(cartes|albums)($|-)/, 'cartes', 'Your collection', ['A free pack is ready every hour, and up to ten wait for you.', 'Tap a card to see it closely. Duplicates make it stronger, or can be sold.', 'Put three cards in your battle deck: they help you at the gates. Finishing an album gives a title and a reward.']],
  [/^boutique$/, 'boutique', 'The shop', ['Packs cost the currency you win by learning. The fifth card is always Rare or better.', 'A themed pack only holds cards from one story or one family.', 'Face-down cards glow with the colour of their rarity: grey, green, blue, violet, gold, then red for Mythic.']],
  [/^etude$/, 'etude', 'Study your cards', ['The app asks about cards you own. A card you miss comes back sooner, a card you know comes back later.']],
  [/^revision$/, 'revision', 'Review', ['Questions you missed come back here at growing intervals, so that you remember them for good. A few minutes a day are enough.']],
  [/^talents$/, 'talents', 'The talent tree', ['Lessons, gates and stories give points. Spend them from top to bottom: each talent needs the one above it.', 'The middle talents, between the two trees, need work in both mythologies.']],
  [/^duel$/, 'duel', 'The card duel', ['You play with the cards you own. Better and evolved cards are stronger.', 'Answer the question at the start of your turn: a right answer gives you more to play with.']],
  [/^expedition$/, 'expedition', 'The Expedition', ['Choose your road on the map, one step at a time. Each step is a fight, a riddle, a rest or a find.', 'Your hearts are not refilled between fights, so choose your rests well.']],
  [/^tour$/, 'tour', 'The endless tower', ['Each right answer strikes the guardian of the floor. Your hearts carry over from floor to floor.', 'Every ten floors a camp is reached. You can start again from it next time.']],
  [/^statut$/, 'statut', 'Your hunter', ['Each level gives stat points. Tap the + next to a stat to spend them: they count at the gates.', 'You can change the sound, save your progress and choose what is shown from this page.']],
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
  SO.boss = true; ambiance(); son('gong'); charger(`fx-${G_() ? 'g' : 'n'}-triomphe`);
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
  const g = cv.getContext('2d'), W = cv.width = innerWidth, H = cv.height = innerHeight, c = G_() ? ['#ffd98a', '#e08a4a', '#fff3cf'] : ['#8ff0cf', '#ffd98a', '#d8fff2'];
  const p = Array.from({ length: Math.min(110, W / 7) }, () => ({ x: W / 2, y: H * .34, a: Math.random() * 6.28, v: 90 + Math.random() * 420, r: 1 + Math.random() * 2.6, c: c[Math.floor(Math.random() * 3)], d: 1.6 + Math.random() * 2.4 })), t0 = performance.now();
  (function pas(t) { if (!z.isConnected) return; const s = (t - t0) / 1000; g.clearRect(0, 0, W, H); let vif = false; for (const q of p) { const k = s / q.d; if (k > 1) continue; vif = true; const e = 1 - Math.exp(-s * 2.2); g.globalAlpha = 1 - k; g.fillStyle = q.c; g.beginPath(); g.arc(q.x + Math.cos(q.a) * q.v * e, q.y + Math.sin(q.a) * q.v * e + 60 * s * s * .5, q.r, 0, 7); g.fill(); } if (vif) requestAnimationFrame(pas); })(t0);
}
