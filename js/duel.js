/* Duel : bataille de cartes au tour par tour contre l'ordinateur.
   Le moteur (DM) ne touche pas à la page : outils/simule.js s'en sert pour vérifier l'équilibre. */
const DM = {
  BASE: { common: [1, 2, 2], uncommon: [2, 2, 4], rare: [2, 3, 3], epic: [3, 4, 5], legendary: [4, 6, 6], mythic: [5, 7, 8] }, // coût, attaque, vie
  carte(c, star = 1) { const [cout, atk, pv] = DM.BASE[c.rarete], v = pv + Math.floor((star - 1) / 2) + (c.bonus === 'temps' ? 1 : 0); return { id: c.id, cout: cout - (c.bonus === 'monnaie' ? 1 : 0), atk: atk + (c.bonus === 'dmg' ? 1 : 0), pv: v, max: v, cap: c.bonus }; },
  melange(a, R) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; },
  creer(d0, d1, R = Math.random) { const c = d => ({ pv: 20, mana: 0, plein: 0, pioche: DM.melange(d, R), main: [], lignes: [null, null, null], deck: d }); const e = { j: [c(d0), c(d1)], tour: 0, R }; for (let k = 0; k < 3; k++) { DM.pioche(e, 0); DM.pioche(e, 1); } DM.pioche(e, 1); return e; },
  pioche(e, k) { const j = e.j[k]; if (j.main.length >= 6) return; if (!j.pioche.length) { const pris = [...j.main, ...j.lignes].filter(Boolean).map(c => c.id); j.pioche = DM.melange(j.deck.filter(c => !pris.includes(c.id)), e.R); } if (j.pioche.length) j.main.push({ ...j.pioche.pop() }); },
  debut(e, k, juste) { const j = e.j[k]; j.plein = Math.min(6, j.plein + 1); j.mana = j.plein + (juste ? 1 : 0); e.tour++; DM.pioche(e, k); if (juste) DM.pioche(e, k); // une bonne réponse : 1 énergie et 1 carte de plus
    j.lignes.forEach(c => { if (c) c.neuf = false; }); },
  jouable: (j, c) => c.cout <= j.mana && j.lignes.some(l => !l),
  frappe(e, k, l) { const c = e.j[k].lignes[l]; if (!c || c.pv <= 0) return null; const a = e.j[1 - k], f = a.lignes[l]; if (f) { f.pv -= c.atk; c.pv -= f.atk; } else a.pv -= c.atk; return { k, l, c, f }; },
  morts(e) { e.j.forEach(j => j.lignes.forEach((c, i) => { if (c && c.pv <= 0) j.lignes[i] = null; })); },
  pose(e, k, i, l) {
    const j = e.j[k], c = j.main[i]; if (!c || c.cout > j.mana || j.lignes[l]) return false;
    j.mana -= c.cout; j.main.splice(i, 1); j.lignes[l] = c; c.neuf = true;
    if (c.cap === 'coeur') j.pv = Math.min(20, j.pv + 2);
    if (c.cap === 'astuce') DM.pioche(e, k);
    if (c.cap === 'xp') j.lignes.forEach((x, n) => { if (x && Math.abs(n - l) === 1) x.atk++; });
    if (c.cap === 'crit') { const v = c.pv; DM.frappe(e, k, l); c.pv = v; DM.morts(e); }
    return true;
  },
  fin(e, k) { const v = []; for (let l = 0; l < 3; l++) { const c = e.j[k].lignes[l]; if (c && !c.neuf) v.push(DM.frappe(e, k, l)); } DM.morts(e); return v; },
  gagnant(e) { if (e.j[1].pv <= 0) return 0; if (e.j[0].pv <= 0) return 1; if (e.tour >= 40) return e.j[0].pv >= e.j[1].pv ? 0 : 1; return null; },
  ia(e, k, niveau = 1) { // joue une carte, ou renvoie null quand elle a fini
    const j = e.j[k], a = e.j[1 - k]; let best = null;
    j.main.forEach((c, i) => { if (c.cout > j.mana) return; j.lignes.forEach((x, l) => { if (x) return; const f = a.lignes[l]; let s = c.cout * 2; if (f) { if (c.atk >= f.pv) s += 3 + f.cout; if (f.atk < c.pv) s += 2; if (f.atk >= j.pv) s += 20; } else s += c.atk * (a.pv <= 10 ? 1.5 : .7); if (niveau === 0) s = e.R() * 10; if (!best || s > best.s) best = { s, i, l }; }); });
    if (!best) return null; const id = j.main[best.i]; DM.pose(e, k, best.i, best.l); return { c: id, l: best.l };
  }
};
if (typeof module !== 'undefined') module.exports = DM;
else {
S.duel ??= { v: 0, d: 0, jour: 0, n: 0, deck: null, bat: [0, 0, 0] };
}
const DCAP = { dmg: ['Might', '+1 attack'], temps: ['Endurance', '+1 health'], crit: ['Swift', 'strikes as soon as it is played, without being hit back'], coeur: ['Healer', 'gives you back 2 health'], astuce: ['Cunning', 'draws a card'], monnaie: ['Fortune', 'costs 1 energy less'], xp: ['Leader', '+1 attack to the cards next to it'] };
const NIVD = [['Novice', 20, .1], ['Veteran', 35, .4], ['Champion', 60, .7]];
let DU = null;
const mesCartes = () => Object.keys(S.tcg.c).map(CARTE).filter(Boolean);
function deckAuto() { // une courbe équilibrée : pas seulement les cartes les plus chères
  const t = mesCartes().sort((a, b) => S.tcg.c[b.id].star - S.tcg.c[a.id].star), v = { common: 2, uncommon: 2, rare: 2, epic: 2, legendary: 1, mythic: 1 }, d = [];
  Object.entries(v).forEach(([r, n]) => d.push(...t.filter(c => c.rarete === r).slice(0, n)));
  t.forEach(c => { if (d.length < 10 && !d.includes(c)) d.push(c); }); return d.slice(0, 10).map(c => c.id);
}
function deckIA(n) {
  const v = [{ common: 7, uncommon: 2, rare: 1 }, { common: 3, uncommon: 2, rare: 2, epic: 2, legendary: 1 }, { common: 1, uncommon: 2, rare: 2, epic: 3, legendary: 1, mythic: 1 }][n], d = [];
  Object.entries(v).forEach(([r, k]) => d.push(...shuffle(CARTES.filter(c => c.rarete === r)).slice(0, k)));
  shuffle(CARTES).forEach(c => { if (d.length < 10 && !d.includes(c)) d.push(c); }); return d;
}
function vDuel() {
  if (DU && !DU.fini) return '<div id="du"></div>';
  const m = mesCartes(), nbG = nbGratuits() + (S.tcg.bonusPack || 0); if (m.length < 8) return `<a class="retour" href="#jeux">← Games</a><h1>Card duel</h1><section class="syswin"><p class="sys-h">◆ SYSTEM · LOCKED</p><p>You need at least 8 different cards to build a deck. You have ${m.length}.</p>${nbG ? `<p>${nbG} free pack${nbG > 1 ? 's are' : ' is'} waiting for you, with 5 cards in each.</p>` : ''}<a class="btn" href="#${nbG ? 'cartes' : 'boutique'}">Open packs</a></section>`;
  let d = (S.duel.deck || []).filter(id => S.tcg.c[id] && CARTE(id)); if (!S.duel.deck) d = deckAuto(); S.duel.deck = d;
  const cout = d.reduce((a, id) => a + DM.BASE[CARTE(id).rarete][0], 0) / (d.length || 1);
  return `<a class="retour" href="#jeux">← Games</a><h1>Card duel</h1><p>Bring your opponent from 20 health to 0. A card attacks what stands in front of it, or the opponent directly if the lane is empty. At the start of each turn, a right answer gives you +1 energy and an extra card.</p>
    <section class="syswin"><p class="sys-h">◆ SYSTEM · DUEL</p><p>${S.duel.v} won · ${S.duel.d} lost</p><p class="hl-btns">${NIVD.map(([n, g], i) => `<button class="btn ${i ? 'sec' : ''}" data-duel="${i}" ${d.length < 8 ? 'disabled' : ''}>${n} · ${g} ${jMon()}</button>`).join('')}</p><p class="meta">Full rewards for 3 wins a day, then 25%.</p></section>
    <h2>Your deck <small class="meta">${d.length}/10 cards · average cost ${cout.toFixed(1)}</small></h2><p class="meta">8 to 10 cards. Strong cards cost more energy: keep some cheap ones to survive the first turns. <button class="lien-btn" id="deckA">Build it for me</button></p>
    <div class="du-main choix-d">${m.sort((a, b) => DM.BASE[a.rarete][0] - DM.BASE[b.rarete][0] || a.nom.localeCompare(b.nom)).map(c => carteD(DM.carte(c, S.tcg.c[c.id].star), `data-dk="${esc(c.id)}" aria-pressed="${d.includes(c.id)}"`, d.includes(c.id) ? 'choisi' : '')).join('')}</div>`;
}
function carteD(k, attr = '', cls = '') { const c = CARTE(k.id); return `<button class="du-c r-${c.rarete} ${cls}" ${attr} title="${esc(c.nom)} · ${DCAP[k.cap]?.join(': ') || ''}"><span class="du-i">${artCarte(c)}</span><span class="du-k">${k.cout}</span><b>${esc(c.nom)}</b><small>${DCAP[k.cap]?.[0] || ''}</small><span class="du-s"><i>⚔ ${k.atk}</i><i>❤ ${k.pv}</i></span></button>`; }
function duelGo(n) { DU = { e: DM.creer(S.duel.deck.map(id => DM.carte(CARTE(id), S.tcg.c[id].star)), deckIA(n).map(c => DM.carte(c, 1 + n))), n, sel: null, occ: true, log: 'Your opponent is ready.', fini: false }; route(); }
function dessineD(extra = '') {
  const el = document.getElementById('du'); if (!el) return; const { e, sel, occ } = DU, [m, a] = e.j, choisie = sel !== null && m.main[sel];
  const dit = c => { const k = DCAP[c.cap]; return `<b>${esc(CARTE(c.id).nom)}</b>${k ? ` · ${k[0]}: ${k[1]}` : ''}.`; }, vue = DU.vue && e.j[DU.vue[0]].lignes[DU.vue[1]];
  el.classList.toggle('quest', !!extra);
  const pv = (j, n) => `<div class="du-pv"><b>${n}</b><span class="hp"><i style="width:${Math.max(0, j.pv) * 5}%"></i></span><b>${Math.max(0, j.pv)}</b></div>`;
  el.innerHTML = `${pv(a, NIVD[DU.n][0])}<div class="du-l">${a.lignes.map((c, l) => `<div class="du-case">${c ? carteD(c, `data-dv="1${l}"`) : ''}</div>`).join('')}</div><p class="du-log" aria-live="polite">${DU.log}</p>
    <div class="du-l">${m.lignes.map((c, l) => c ? `<div class="du-case">${carteD(c, `data-dv="0${l}"`, c.neuf ? 'neuf' : '')}</div>` : `<button class="du-case ${choisie && !occ && choisie.cout <= m.mana ? 'libre' : ''}" data-dl="${l}" ${!choisie || occ || choisie.cout > m.mana ? 'disabled' : ''} aria-label="Lane ${l + 1}">${choisie && !occ && choisie.cout <= m.mana ? 'Play here' : ''}</button>`).join('')}</div>${pv(m, 'You')}
    ${extra || `<div class="du-barre"><span class="du-e" aria-label="${m.mana} energy">⚡ ${m.mana}</span><button class="btn" id="duFin" ${occ ? 'disabled' : ''}>Attack and end turn</button><button class="lien-btn" id="duStop">Give up</button></div>
    ${choisie ? `<p class="meta">${dit(choisie)} ${choisie.cout > m.mana ? `It costs ${choisie.cout} energy and you have ${m.mana}: keep it for later.` : m.lignes.some(x => !x) ? 'Now pick a lane.' : 'Your three lanes are full.'}</p>` : vue ? `<p class="meta">${dit(vue)}</p>` : `<p class="meta">${m.main.some(c => DM.jouable(m, c)) ? 'Pick a card, then a lane. A new card attacks from your next turn.' : 'Nothing left to play this turn.'}</p>`}
    <div class="du-main">${m.main.map((c, i) => carteD(c, `data-dm="${i}" ${occ ? 'disabled' : ''}`, (sel === i ? 'choisi' : '') + (DM.jouable(m, c) ? '' : ' cher'))).join('')}</div>`}`;
}
function questionD() {
  DU.occ = true; const q = shuffle(poolQ())[0], ord = shuffle(q.choix.map((_, j) => j)); let f = false;
  dessineD(`<div class="du-q"><p class="sur">Right answer: +1 energy and an extra card</p><p class="q">${inl(q.q)}</p>${choixHTML(q.choix, ord)}</div>`);
  const z = document.querySelector('.du-q'); if (!z) return;
  z.onclick = ev => { const b = ev.target.closest('.choix button'); if (!b || f) return; f = true; const ok = +b.dataset.k === q.bonne; noteRep(q, ok); if (ok) { J.total.bonnes++; evt('bonnes'); } son(ok ? 'hit' : 'faux');
    z.querySelectorAll('.choix button').forEach(x => { x.disabled = true; if (+x.dataset.k === q.bonne) x.classList.add('bon'); }); if (!ok) b.classList.add('faux');
    if (!ok) z.insertAdjacentHTML('beforeend', `<p class="expl">${inl(q.explication || '')}</p>`);
    const d = DU; apresRep(ok, z, 700, () => { if (d !== DU) return; DM.debut(DU.e, 0, ok); DU.occ = false; DU.sel = null; DU.log = ok ? 'Right! +1 energy and an extra card.' : 'No bonus this turn.'; dessineD(); }); };
}
function finD(g) {
  const s = S.duel, [nom, or] = NIVD[DU.n]; DU.fini = true; let gain = 0; if (s.jour !== jourN()) { s.jour = jourN(); s.n = 0; }
  if (g) { s.v++; s.bat[DU.n]++; gain = gagnerMonnaie(Math.round(or * (s.n++ < 3 ? 1 : .25)), true); son('victoire'); } else { s.d++; son('defaite'); }
  save(); gainXP(g ? 30 + 15 * DU.n : 10); verifSucces();
  const el = document.getElementById('du'); if (el) el.innerHTML = `<section class="syswin"><p class="sys-h">◆ SYSTEM · ${g ? 'VICTORY' : 'DEFEAT'}</p><h1>${g ? `${nom} defeated` : 'You lost this duel'}</h1><p>${g ? `+${gain} ${jMon()}` : 'Try cheaper cards in your deck, or answer right for extra energy and cards.'}</p><button class="btn" id="duRe">Back to the deck</button></section>`;
}
async function finTourD() {
  const d = DU, pause = ms => new Promise(r => setTimeout(r, ms)), ok = () => d === DU && !d.fini, nom = c => esc(CARTE(c.id).nom);
  const recit = v => v.filter(Boolean).map(x => x.f ? `${nom(x.c)} fights ${nom(x.f)}` : `${nom(x.c)} hits for ${x.c.atk}`).join('. ') || 'No card could attack';
  d.occ = d.tourIA = true; d.sel = d.vue = null; d.log = `${recit(DM.fin(d.e, 0))}.`; son('hit'); dessineD(); await pause(1200); if (!ok()) return; if (DM.gagnant(d.e) !== null) return finD(DM.gagnant(d.e) === 0);
  DM.debut(d.e, 1, Math.random() < NIVD[d.n][2]);
  for (let c; (c = DM.ia(d.e, 1, d.n));) { d.log = `Your opponent plays ${nom(c.c)}.`; dessineD(); await pause(900); if (!ok()) return; if (DM.gagnant(d.e) !== null) return finD(DM.gagnant(d.e) === 0); }
  d.log = `Your opponent: ${recit(DM.fin(d.e, 1))}.`; son('hit'); dessineD(); await pause(1300); if (!ok()) return; if (DM.gagnant(d.e) !== null) return finD(DM.gagnant(d.e) === 0);
  d.tourIA = false; questionD();
}
if (typeof module === 'undefined') {
  VUES_PLUS.duel = vDuel;
  APRES_PLUS.duel = () => { if (!DU || DU.fini) return; if (DU.tourIA) return dessineD(); if (!DU.pret) { DU.pret = true; questionD(); } else if (DU.occ && DU.enQ !== false) { dessineD(); if (DU.occ) questionD(); } else dessineD(); };
  app.addEventListener('click', e => {
    const t = e.target, g = t.closest('[data-duel]'), k = t.closest('[data-dk]'), m = t.closest('[data-dm]'), l = t.closest('[data-dl]'), v = t.closest('[data-dv]');
    if (g) return duelGo(+g.dataset.duel);
    if (k) { const d = S.duel.deck, i = d.indexOf(k.dataset.dk); if (i >= 0) d.splice(i, 1); else if (d.length < 10) d.push(k.dataset.dk); else return toast('Your deck is full: remove a card first.'); save(); const y = scrollY; route(); return scrollTo(0, y); }
    if (t.id === 'deckA') { S.duel.deck = deckAuto(); save(); return route(); }
    if (t.id === 'duRe') { DU = null; return route(); }
    if (!DU || DU.fini || DU.occ) return;
    if (v) { DU.sel = null; DU.vue = [...v.dataset.dv].map(Number); return dessineD(); }
    if (m) { DU.vue = null; DU.sel = DU.sel === +m.dataset.dm ? null : +m.dataset.dm; return dessineD(); }
    if (l && DU.sel !== null) { const c = DU.e.j[0].main[DU.sel]; if (DM.pose(DU.e, 0, DU.sel, +l.dataset.dl)) { DU.sel = null; DU.log = `You play ${esc(CARTE(c.id).nom)}.`; son('carte', 1); if (DM.gagnant(DU.e) === 0) return finD(true); } return dessineD(); }
    if (t.id === 'duFin') return finTourD();
    if (t.id === 'duStop' && confirm('Give up this duel?')) return finD(false);
  });
}
