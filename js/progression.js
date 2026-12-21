/* Le Puits de Mímir : progression avancée.
   Arbres de talents, nœuds-ponts, monnaie et cartes, reliques (NG+), succès, records,
   fins cachées, Prestige (NG+), défi du jour, Échos, sons et montée de niveau.
   Données : data/<mythologie>/progression.json et data/echos.json. Équilibrage : docs/EQUILIBRAGE.md */

/* ---------- Sauvegardes ---------- */
S.monnaie ??= 0; S.talents ??= []; S.talPool ??= 0; S.prestige ??= 0; S.reliques ??= []; S.fin ??= false;
S.records ??= {}; S.tcg ??= { c: {}, pity: { e: 0, l: 0, m: 0 }, ouverts: 0, gratuit: null, equipe: [] }; S.defi ??= null;
J.ponts ??= []; J.pontsPaye ??= {}; J.pontsPool ??= 0; J.succes ??= []; J.login ??= { jour: null, n: 0 }; J.double ??= null;
J.son ??= true; J.fins ??= {}; J.semaine ??= null; J.stat2 ??= { flawless: 0, packs: 0, echosParfait: 0, holo: 0 };
const AUTRE = () => Object.keys(MYTHOS).find(m => m !== MYTHO);
const Sde = m => { if (m === MYTHO) return S; try { return JSON.parse(localStorage.getItem('mytho-' + m + '-v1')) || {}; } catch (e) { return {}; } };
const PG = () => D.prog || {};
const MON = () => ({ nordique: { nom: 'Hacksilver', ico: 'ᚠ' }, grecque: { nom: 'Drachmas', ico: '₯' } }[MYTHO]);
const fmtMon = n => `<span class="mon">${MON().ico} ${n}</span>`;

/* ---------- Arbres de talents ---------- */
const NOEUDS = {
  r1a: { e: { xp: .05 }, c: 1, req: [], col: 0, row: 0 }, r1b: { e: { dmg: .05 }, c: 1, req: [], col: 1, row: 0 }, r1c: { e: { temps: 1 }, c: 1, req: [], col: 2, row: 0 },
  r2a: { e: { xp: .05 }, c: 2, req: ['r1a'], col: 0, row: 1 }, r2b: { e: { crit: .03 }, c: 2, req: ['r1b'], col: 1, row: 1 }, r2c: { e: { coeur: 1 }, c: 2, req: ['r1c'], col: 2, row: 1 },
  r3a: { e: { monnaie: .10 }, c: 3, req: ['r2a'], col: 0, row: 2 }, r3b: { e: { dmg: .10 }, c: 3, req: ['r2b'], col: 1, row: 2 }, r3c: { e: { astuce: 1 }, c: 3, req: ['r2c'], col: 2, row: 2 },
  r4a: { e: { chance: .10 }, c: 4, req: ['r3a'], col: 0, row: 3 }, r4b: { e: { bouclier: 1 }, c: 4, req: ['r3b'], col: 1, row: 3 }, r4c: { e: { temps: 2 }, c: 4, req: ['r3c'], col: 2, row: 3 },
  r5a: { e: { xp: .10 }, c: 5, req: ['r4a'], col: 0, row: 4 }, r5b: { e: { soin: 1 }, c: 5, req: ['r4b'], col: 1, row: 4 }, r5c: { e: { coeur: 1 }, c: 5, req: ['r4c'], col: 2, row: 4 },
  cap: { e: { dmg: .15, xp: .05 }, c: 8, req: ['r5a', 'r5b', 'r5c'], un: true, col: 1, row: 5 }
};
const PONTS = {
  p1: { nom: 'Two Pantheons', desc: '+10% XP in both mythologies.', e: { xp: .10 }, c: 3, seuil: 10 },
  p2: { nom: 'Comparative Scholar', desc: 'Echoes rewards doubled, +5% currency in both mythologies.', e: { monnaie: .05, echos: 1 }, c: 4, seuil: 20 },
  p3: { nom: 'Wanderer Between Worlds', desc: 'Two-worlds daily bonus doubled, +1 heart in both mythologies.', e: { coeur: 1, double: 1 }, c: 5, seuil: 30 }
};
const coutArbre = t => (t || []).reduce((a, id) => a + (NOEUDS[id]?.c || 0), 0);
function gagnes(m) { // points gagnés dans une mythologie
  const s = Sde(m), l = Object.values(s.lecons || {}).filter(x => x.fini).length;
  const g = Object.entries(J.gates).filter(([k]) => k.startsWith(m + ':')).reduce((a, [, v]) => a + v + 1, 0);
  return l + g + Math.floor(Object.keys(s.histoires || {}).length / 3);
}
const ptsNiveau = () => Math.floor(niveau().L / 5);
const poolLibre = () => ptsNiveau() - Object.keys(MYTHOS).reduce((a, m) => a + (Sde(m).talPool || 0), 0) - J.pontsPool;
const propres = m => { const s = Sde(m); return Math.max(0, gagnes(m) - (coutArbre(s.talents) - (s.talPool || 0)) - (J.pontsPaye[m] || 0)); };
const dispo = () => propres(MYTHO) + Math.max(0, poolLibre());
function payer(c) { const p = Math.min(c, propres(MYTHO)), r = c - p; if (r > Math.max(0, poolLibre())) return null; return [p, r]; }
function acheterNoeud(id) {
  const n = NOEUDS[id]; if (!n || S.talents.includes(id)) return;
  if (!(n.un ? n.req.some(r => S.talents.includes(r)) : n.req.every(r => S.talents.includes(r)))) return;
  const p = payer(n.c); if (!p) return;
  S.talents.push(id); S.talPool += p[1]; save(); son('niveau'); notif('Talent learned', esc(PG().arbre?.noeuds?.[id]?.nom || id)); verifSucces(); route();
}
function acheterPont(id) {
  const n = PONTS[id]; if (!n || J.ponts.includes(id)) return;
  if (Object.keys(MYTHOS).some(m => coutArbre(Sde(m).talents) < n.seuil)) return;
  const p = payer(n.c); if (!p) return;
  J.ponts.push(id); J.pontsPaye[MYTHO] = (J.pontsPaye[MYTHO] || 0) + p[0]; J.pontsPool += p[1]; saveJ(); son('niveau'); notif('Crossroads talent learned', esc(n.nom)); verifSucces(); route();
}

/* ---------- Tous les bonus actifs dans la mythologie en cours ---------- */
const RARETES = ['common', 'rare', 'epic', 'legendary', 'mythic'];
const RNOM = { common: 'Common', rare: 'Rare', epic: 'Epic', legendary: 'Legendary', mythic: 'Mythic' };
const VAL_CARTE = { dmg: [.02, .03, .05, .08, .12], crit: [.01, .015, .02, .03, .05], temps: [0, 0, 1, 1, 2], xp: [.02, .03, .05, .08, .12], monnaie: [.03, .05, .08, .12, .18], coeur: [0, 0, 0, 1, 1], astuce: [0, 0, 1, 1, 1] };
function bonus() {
  const b = { xp: 0, dmg: 0, temps: 0, coeur: 0, crit: 0, astuce: 0, monnaie: 0, chance: 0, bouclier: 0, soin: 0, echos: 0, double: 0 };
  const add = e => Object.entries(e || {}).forEach(([k, v]) => { if (k in b) b[k] += v; });
  S.talents.forEach(id => add(NOEUDS[id]?.e));
  J.ponts.forEach(id => add(PONTS[id]?.e));
  S.reliques.forEach(id => add(byId(PG().reliques || [], id)?.effet));
  S.tcg.equipe.forEach(id => { const c = CARTE(id), st = S.tcg.c[id]; if (c && st) { const v = VAL_CARTE[c.bonus]?.[RARETES.indexOf(c.rarete)] || 0; add({ [c.bonus]: c.bonus === 'temps' || c.bonus === 'coeur' || c.bonus === 'astuce' ? v : v * (1 + .2 * (st.star - 1)) * (st.holo ? 1.25 : 1) }); } });
  (PG().sets || []).forEach(s => { if (setFini(s)) add({ [s.bonus.type]: s.bonus.val }); });
  b.xp += .25 * S.prestige; b.monnaie += .25 * S.prestige; b.chance += .15 * S.prestige;
  return b;
}
function gagnerMonnaie(n, quiet) {
  n = Math.round(n * (1 + bonus().monnaie)); if (n <= 0) return 0;
  S.monnaie += n; save(); majHud();
  if (!quiet) { const f = document.createElement('div'); f.className = 'xpflot mon'; f.textContent = `+${n} ${MON().ico}`; document.body.append(f); setTimeout(() => f.remove(), 1300); }
  return n;
}

/* ---------- Doublé du jour et semaine ---------- */
function marqueJour() {
  const j = jourN(); if (J.double?.jour !== j) J.double = { jour: j, m: {}, paye: false };
  if (J.double.m[MYTHO]) return; J.double.m[MYTHO] = true; saveJ();
  if (!J.double.paye && Object.keys(MYTHOS).every(m => J.double.m[m])) {
    J.double.paye = true; const k = 1 + bonus().double; saveJ();
    notif('Two worlds in one day', `You trained in both mythologies today · +${60 * k} XP`); gainXP(60 * k); gagnerMonnaie(40 * k, true); evt('deux');
  }
}
const semN = () => Math.floor((jourN() + 3) / 7);
const SEMAINE = [{ id: 'gates', n: 10, txt: 'Clear {n} gates', r: 200 }, { id: 'packs', n: 10, txt: 'Open {n} card packs', r: 150 }, { id: 'lecons', n: 7, txt: 'Clear {n} lessons (new or replayed)', r: 150 }, { id: 'jours', n: 5, txt: 'Clear all daily quests on {n} days', r: 300 }];
function semaine() { if (J.semaine?.n !== semN()) { J.semaine = { n: semN(), c: {}, fait: [] }; saveJ(); } return J.semaine; }
function evtSem(id, k = 1) {
  const w = semaine(), q = SEMAINE.find(x => x.id === id); if (!q || w.fait.includes(id)) return;
  w.c[id] = (w.c[id] || 0) + k;
  if (w.c[id] >= q.n) { w.fait.push(id); notif('Weekly mission complete', `${esc(q.txt.replace('{n}', q.n))} · +${q.r} ${MON().ico} · +150 XP`); gagnerMonnaie(q.r, true); gainXP(150); }
  saveJ();
}

/* ---------- Calendrier de connexion (7 jours) ---------- */
const LOGIN = [30, 40, 50, 60, 80, 100, 200];
function connexion() {
  const j = jourN(); if (J.login.jour === j) return false;
  const ecart = J.login.jour == null ? 99 : j - J.login.jour;
  J.login.n = ecart <= 2 ? (J.login.n % 7) + 1 : 1; J.login.jour = j; saveJ();
  const d = J.login.n, g = gagnerMonnaie(LOGIN[d - 1], true);
  notif(`Daily login · day ${d}/7`, `+${g} ${MON().nom}${d === 7 ? ' · and a free card pack' : ''}`);
  if (d === 7) { S.tcg.bonusPack = (S.tcg.bonusPack || 0) + 1; save(); }
  return true;
}
const panneauLogin = () => `<section class="syswin login"><p class="sys-h">◆ SYSTEM · LOGIN CALENDAR</p><ol class="cal">${LOGIN.map((v, i) => `<li class="${i < J.login.n ? 'ok' : ''} ${i === J.login.n - 1 ? 'auj' : ''}"><b>Day ${i + 1}</b><span>${MON().ico} ${v}${i === 6 ? ' + pack' : ''}</span></li>`).join('')}</ol><p class="sys-pied">Come back every day. Miss more than one day and the calendar starts over.</p></section>`;

/* ---------- Cartes ---------- */
const BONUS_GROUPE = { Aesir: 'dmg', Vanir: 'monnaie', Giant: 'temps', Creature: 'crit', Dwarf: 'astuce', Human: 'xp', Norn: 'temps', Other: 'xp', Olympian: 'dmg', God: 'monnaie', Titan: 'temps', Primordial: 'coeur', Monster: 'crit', Hero: 'crit', Mortal: 'xp' };
let CARTES = [];
function prepCartes() {
  const out = [];
  (PG().cartes || []).forEach(c => { const p = P(c.id); if (!p) return; out.push({ id: c.id, nom: p.nom, rarete: c.rarete, groupe: p.groupe, texte: p.role, image: 'perso:' + p.id, bonus: c.bonus || BONUS_GROUPE[p.groupe] || 'xp', perso: p.id }); });
  (PG().cartes_extra || []).forEach(c => out.push({ id: c.id, nom: c.nom, rarete: c.rarete || 'mythic', groupe: 'Cosmos', texte: c.texte, image: c.image, bonus: c.bonus || 'coeur' }));
  CARTES = out.map((c, i) => ({ ...c, n: i + 1 }));
}
const CARTE = id => CARTES.find(c => c.id === id);
const setFini = s => s.cartes.every(id => S.tcg.c[id]);
const PRIX = { std: 120, theme: 180 };
function taux() {
  const b = bonus(), p = S.prestige, r = { rare: .28, epic: .09 * (1 + b.chance), legendary: .025 * (1 + b.chance) * (1 + .25 * p), mythic: .005 * (1 + b.chance) * (1 + .5 * p) };
  r.common = Math.max(0, 1 - r.rare - r.epic - r.legendary - r.mythic); return r;
}
const pitySeuil = () => { const k = Math.max(.5, 1 - .1 * S.prestige); return { e: Math.round(10 * k), l: Math.round(40 * k), m: Math.round(120 * k) }; };
function tirer(pool, rar) { const c = pool.filter(x => x.rarete === rar); return c.length ? c : null; }
function ouvrirPaquet(pk) {
  const pool = pk.groupes?.length ? CARTES.filter(c => pk.groupes.includes(c.groupe)) : CARTES;
  const r = taux(), sp = pitySeuil(), pi = S.tcg.pity, res = [];
  pi.e++; pi.l++; pi.m++;
  let force = pi.m >= sp.m ? 'mythic' : pi.l >= sp.l ? 'legendary' : pi.e >= sp.e ? 'epic' : null;
  for (let k = 0; k < 5; k++) {
    let rar;
    if (k === 4 && force) rar = force;
    else { const x = Math.random(); let a = 0; rar = 'common'; for (const q of ['mythic', 'legendary', 'epic', 'rare', 'common']) { a += r[q]; if (x < a) { rar = q; break; } } if (k === 4 && rar === 'common') rar = 'rare'; }
    let liste = null; for (let i = RARETES.indexOf(rar); i >= 0 && !liste; i--) { liste = tirer(pool, RARETES[i]); if (liste) rar = RARETES[i]; }
    if (!liste) continue;
    if (k === 4 && force) { const manque = liste.filter(c => !S.tcg.c[c.id]); if (manque.length) liste = manque; }
    const c = liste[Math.floor(Math.random() * liste.length)], ri = RARETES.indexOf(rar);
    if (ri >= 2) pi.e = 0; if (ri >= 3) pi.l = 0; if (ri >= 4) pi.m = 0;
    const holo = S.prestige > 0 && Math.random() < Math.min(.15, .03 * S.prestige);
    const st = S.tcg.c[c.id], nouveau = !st;
    if (nouveau) S.tcg.c[c.id] = { n: 0, star: 1, holo }; else { st.n++; if (holo) st.holo = true; }
    if (holo) J.stat2.holo++;
    res.push({ c, nouveau, holo });
  }
  S.tcg.ouverts++; J.stat2.packs++; save(); saveJ(); evt('pack'); evtSem('packs');
  (PG().sets || []).forEach(s => { if (setFini(s) && !J.titres.includes(s.titre)) { J.titres.push(s.titre); saveJ(); notif('Album complete', `${esc(s.nom)} · title “${esc(s.titre)}”`); } });
  verifSucces();
  return res;
}
const RECYCLE = { common: 3, rare: 8, epic: 20, legendary: 60, mythic: 150 };
function recycler(id, tout) {
  const st = S.tcg.c[id], c = CARTE(id); if (!st || !c || st.n <= 0) return 0;
  const k = tout ? st.n : 1; st.n -= k; save(); return k * RECYCLE[c.rarete];
}
function evoluer(id) { const st = S.tcg.c[id]; if (!st || st.n < 3 || st.star >= 5) return; st.n -= 3; st.star++; save(); son('carte', 3); notif('Card evolved', `${esc(CARTE(id).nom)} is now ${'★'.repeat(st.star)}`); verifSucces(); }

function carteHTML(c, opt = {}) {
  const st = S.tcg.c[c.id], a = opt.force || st;
  if (!a) return `<div class="tcg vide r-${c.rarete}"><span class="tcg-n">#${c.n}</span><span class="tcg-q">?</span><span class="tcg-r">${RNOM[c.rarete]}</span></div>`;
  const holo = opt.holo ?? st?.holo, star = st?.star || 1;
  return `<button class="tcg r-${c.rarete} ${holo ? 'holo' : ''}" data-carte="${esc(c.id)}" aria-label="${esc(c.nom)}, ${RNOM[c.rarete]}"><span class="tcg-img">${thumb(c.image) || ph(c.n)}</span><span class="tcg-nom">${esc(c.nom)}</span><span class="tcg-pied"><span>${RNOM[c.rarete]}</span><span>${'★'.repeat(star)}</span></span>${st?.n ? `<span class="tcg-x">+${st.n}</span>` : ''}${S.tcg.equipe.includes(c.id) ? '<span class="tcg-eq">⚔</span>' : ''}</button>`;
}

function vBoutique() {
  const r = taux(), sp = pitySeuil(), pi = S.tcg.pity, gratuit = S.tcg.gratuit !== jourN();
  const pk = [{ id: 'std', nom: PG().nom_paquet || 'Standard pack', desc: 'Every card of this mythology.', groupes: [], prix: PRIX.std }, ...(PG().paquets || []).map(p => ({ ...p, prix: PRIX.theme }))];
  return `<h1>Card shop</h1><p>Packs of 5 cards. The fifth card is always Rare or better. Duplicates power up your cards or turn back into ${MON().nom}.</p>
  <div class="boutique-top"><p class="solde">${fmtMon(S.monnaie)} <small>${MON().nom}</small></p><a class="btn sec" href="#cartes">My collection</a></div>
  ${gratuit || S.tcg.bonusPack ? `<section class="syswin offert"><p class="sys-h">◆ SYSTEM · FREE PACK</p><p>${gratuit ? 'Your free pack of the day is ready.' : ''} ${S.tcg.bonusPack ? `${S.tcg.bonusPack} bonus pack${S.tcg.bonusPack > 1 ? 's' : ''} from your login calendar.` : ''}</p><button class="btn" data-ouvrir="std" data-gratuit="1">Open a free pack</button></section>` : ''}
  <div class="paquets">${pk.map(p => `<article class="paquet p-${esc(p.id)}"><div class="pq-visu"><span>${MON().ico}</span><b>${esc(p.nom)}</b><small>5 cards</small></div><div class="pq-info"><h3>${esc(p.nom)}</h3><p>${esc(p.desc)}</p>
    <div class="pq-btns">${[1, 5, 10].map(n => `<button class="btn ${n > 1 ? 'sec' : ''}" data-ouvrir="${esc(p.id)}" data-n="${n}" ${S.monnaie < p.prix * n ? 'disabled' : ''}>Open ×${n} · ${MON().ico} ${p.prix * n}</button>`).join('')}</div></div></article>`).join('')}</div>
  <section class="syswin taux"><p class="sys-h">◆ SYSTEM · DROP RATES PER CARD</p><ul>${['common', 'rare', 'epic', 'legendary', 'mythic'].map(k => `<li class="r-${k}"><span>${RNOM[k]}</span><i style="width:${Math.max(1, r[k] * 100)}%"></i><b>${(r[k] * 100).toFixed(r[k] < .01 ? 2 : 1)}%</b></li>`).join('')}</ul>
  <p class="meta">Guarantees: an Epic or better within <b>${sp.e - pi.e}</b> packs · a Legendary or better within <b>${sp.l - pi.l}</b> · a Mythic within <b>${sp.m - pi.m}</b>. A guaranteed card is always one you do not own yet, when possible.${S.prestige ? ` New Game+ ${S.prestige}: better Legendary and Mythic odds, shorter guarantees, and shiny holo cards.` : ' New Game+ improves these odds and unlocks holo cards.'}</p></section>`;
}

/* Ouverture animée */
function ouverture(id, n, gratuit) {
  const pkInfo = id === 'std' ? { id: 'std', groupes: [], prix: PRIX.std } : { ...(PG().paquets || []).find(p => p.id === id), prix: PRIX.theme };
  if (!pkInfo) return;
  if (gratuit) { if (S.tcg.gratuit !== jourN()) S.tcg.gratuit = jourN(); else if (S.tcg.bonusPack) S.tcg.bonusPack--; else return; n = 1; }
  else { if (S.monnaie < pkInfo.prix * n) return; S.monnaie -= pkInfo.prix * n; }
  save(); majHud();
  const cartes = []; for (let i = 0; i < n; i++) cartes.push(...ouvrirPaquet(pkInfo));
  const ov = document.createElement('div'); ov.className = 'ouverture'; document.body.append(ov);
  let i = 0;
  const fin = () => {
    const nouv = cartes.filter(x => x.nouveau).length;
    ov.innerHTML = `<div class="ov-bilan"><p class="sys-h">◆ SYSTEM</p><h2>${n} pack${n > 1 ? 's' : ''} · ${cartes.length} cards</h2><p>${nouv} new card${nouv > 1 ? 's' : ''}, ${cartes.length - nouv} duplicate${cartes.length - nouv > 1 ? 's' : ''}.</p>
      <div class="ov-grille">${cartes.map(x => `<div class="ov-mini">${x.nouveau ? '<span class="neuf">New</span>' : ''}${carteHTML(x.c, { force: true, holo: x.holo })}</div>`).join('')}</div>
      <div class="suite"><button class="btn" id="ovFin">Done</button><a class="btn sec" href="#cartes" id="ovCol">Collection</a></div></div>`;
    ov.querySelector('#ovFin').onclick = () => { ov.remove(); route(); };
    ov.querySelector('#ovCol').onclick = () => ov.remove();
  };
  const montre = () => {
    if (i >= cartes.length) return fin();
    const x = cartes[i], ri = RARETES.indexOf(x.c.rarete);
    ov.innerHTML = `<p class="ov-compte">${i + 1}/${cartes.length}</p><div class="ov-carte dos r-${x.c.rarete}" tabindex="0"><div class="ov-dos"><span>${MON().ico}</span><b>Mimir's Well</b></div></div>
      <p class="ov-aide">Tap the card to flip it</p><div class="suite"><button class="btn sec" id="ovEpic">Skip to next Epic+</button><button class="btn sec" id="ovTout">Reveal all</button></div>`;
    const el = ov.querySelector('.ov-carte');
    let vu = false;
    el.onclick = () => {
      if (!vu) { vu = true; el.classList.remove('dos'); el.classList.add('vu'); el.innerHTML = `${x.nouveau ? '<span class="neuf">New</span>' : ''}${carteHTML(x.c, { force: true, holo: x.holo })}<p class="ov-r">${RNOM[x.c.rarete]}${x.holo ? ' · HOLO' : ''}</p><p class="ov-t">${esc(x.c.texte || '')}</p>`; son('carte', ri); return; }
      i++; montre();
    };
    ov.querySelector('#ovTout').onclick = fin;
    ov.querySelector('#ovEpic').onclick = () => { const k = cartes.findIndex((y, j) => j > i && RARETES.indexOf(y.c.rarete) >= 2); if (k < 0) return fin(); i = k; montre(); };
  };
  montre();
}

function vCollection(filtre = '', onglet = 'cartes') {
  const poss = CARTES.filter(c => S.tcg.c[c.id]).length, doubl = Object.values(S.tcg.c).reduce((a, s) => a + s.n, 0);
  const liste = CARTES.filter(c => !filtre || c.rarete === filtre);
  const eq = S.tcg.equipe.map(CARTE).filter(Boolean);
  return `<h1>My collection</h1>
  <div class="col-stats"><div><b>${poss}/${CARTES.length}</b><span>cards</span></div><div><b>${CARTES.length ? Math.round(poss / CARTES.length * 100) : 0}%</b><span>complete</span></div><div><b>${doubl}</b><span>duplicates</span></div><div>${fmtMon(S.monnaie)}<span>${MON().nom}</span></div></div>
  <section class="syswin"><p class="sys-h">◆ SYSTEM · BATTLE DECK (${eq.length}/3)</p><p>${eq.length ? eq.map(c => `<b>${esc(c.nom)}</b> (${bonusTxt(c)})`).join(' · ') : 'Tap a card, then “Add to deck”. Up to 3 cards give their bonus in every boss fight of this mythology.'}</p></section>
  <div class="onglets"><a class="chip simple ${onglet === 'cartes' ? 'on' : ''}" href="#cartes">Cards</a><a class="chip simple ${onglet === 'albums' ? 'on' : ''}" href="#albums">Albums</a><a class="chip simple" href="#boutique">Shop</a>
  ${doubl ? '<button class="chip simple" id="recycTout">Recycle spare duplicates</button>' : ''}</div>
  ${onglet === 'albums' ? `<div class="albums">${(PG().sets || []).map(s => { const k = s.cartes.filter(id => S.tcg.c[id]).length; return `<section class="album ${setFini(s) ? 'ok' : ''}"><h3>${esc(s.nom)} <small>${k}/${s.cartes.length}</small></h3><p class="meta">Reward: title “${esc(s.titre)}” and ${bonusSet(s)} in this mythology.</p><div class="tcg-grille">${s.cartes.map(id => CARTE(id)).filter(Boolean).map(c => carteHTML(c)).join('')}</div></section>`; }).join('')}</div>`
    : `<div class="filtres">${['', ...RARETES].map(r => `<a class="chip simple ${filtre === r ? 'on' : ''} ${r ? 'r-' + r : ''}" href="#cartes${r ? '-' + r : ''}">${r ? RNOM[r] : 'All'}</a>`).join('')}</div><div class="tcg-grille">${liste.map(c => carteHTML(c)).join('')}</div>`}
  <dialog id="carteD"></dialog>`;
}
const pct = v => Math.round(v * 100) + '%';
const BTXT = { dmg: v => `+${pct(v)} damage`, crit: v => `+${pct(v)} critical chance`, temps: v => `+${v} s per question`, xp: v => `+${pct(v)} XP`, monnaie: v => `+${pct(v)} currency`, coeur: v => `+${v} heart`, astuce: v => `+${v} Insight` };
function bonusTxt(c) { const st = S.tcg.c[c.id] || { star: 1 }, v = VAL_CARTE[c.bonus]?.[RARETES.indexOf(c.rarete)] || 0; if (!v) return BTXT[c.bonus] ? 'no bonus at this rarity' : ''; const k = ['temps', 'coeur', 'astuce'].includes(c.bonus) ? v : v * (1 + .2 * (st.star - 1)) * (st.holo ? 1.25 : 1); return BTXT[c.bonus](Math.round(k * 1000) / 1000); }
const bonusSet = s => BTXT[s.bonus.type]?.(s.bonus.val) || '';
function ficheCarte(id) {
  const c = CARTE(id), st = S.tcg.c[id], d = document.getElementById('carteD'); if (!c || !st || !d) return;
  const eq = S.tcg.equipe.includes(id);
  d.innerHTML = `<form method="dialog"><button class="fermer" aria-label="Close">✕</button></form><div class="fiche-c">${carteHTML(c)}<div><p class="sur">${RNOM[c.rarete]} · #${c.n} · ${'★'.repeat(st.star)}${st.holo ? ' · Holo' : ''}</p><h2>${esc(c.nom)}</h2><p>${esc(c.texte || '')}</p>
    <p class="meta">In battle: ${bonusTxt(c)}${c.bonus === 'temps' || c.bonus === 'coeur' || c.bonus === 'astuce' ? '' : ' (+20% per star)'}. Duplicates: ${st.n}.</p>
    <div class="suite">${c.perso ? `<a class="btn sec" href="#perso-${esc(c.perso)}">Profile</a>` : ''}<button class="btn" data-equipe="${esc(id)}">${eq ? 'Remove from deck' : 'Add to deck'}</button>
    ${st.star < 5 ? `<button class="btn sec" data-evol="${esc(id)}" ${st.n < 3 ? 'disabled' : ''}>Evolve (3 duplicates)</button>` : ''}
    ${st.n ? `<button class="btn sec" data-recyc="${esc(id)}">Recycle 1 · +${Math.round(RECYCLE[c.rarete] * (1 + bonus().monnaie))} ${MON().ico}</button>` : ''}</div></div></div>`;
  d.showModal();
}

/* ---------- Reliques (New Game+ uniquement) ---------- */
function pixelSVG(px, gris) {
  if (!px?.grid) return '';
  let r = ''; px.grid.forEach((l, y) => [...l].forEach((ch, x) => { if (ch !== '.' && px.palette[ch]) r += `<rect x="${x}" y="${y}" width="1.02" height="1.02" fill="${gris ? '#2a3340' : px.palette[ch]}"/>`; }));
  return `<svg class="pix" viewBox="0 0 16 16" shape-rendering="crispEdges" aria-hidden="true">${r}</svg>`;
}
function vReliques() {
  const R = PG().reliques || [];
  return `<h1>Relic vault</h1><p>Relics only drop in <b>New Game+</b>, from awakened bosses. Each one gives a lasting bonus in this mythology. ${S.prestige ? `You are in New Game+ ${S.prestige}.` : 'Finish the true ending of this mythology to unlock New Game+.'}</p>
  <p class="meta">${S.reliques.length}/${R.length} relics found.</p>
  <div class="reliques">${R.map(r => { const ok = S.reliques.includes(r.id), b = B(r.boss) || (PG().boss_secret?.id === r.boss ? PG().boss_secret : null); const ef = Object.entries(r.effet || {})[0];
    return `<article class="relique ${ok ? 'ok' : ''}">${pixelSVG(r.pixel, !ok)}<div><h3>${ok ? esc(r.nom) : '???'}</h3>${ok ? `<p>${esc(r.desc)}</p><p class="meta">${ef ? BTXT[ef[0]]?.(ef[1]) || '' : ''} · <em>${esc(r.source || '')}</em></p>` : `<p class="meta">Drops in New Game+ from ${esc(b?.nom || '?')} at rank ${TIERS[r.tier] || 'E'} or higher.</p>`}</div></article>`; }).join('')}</div>`;
}

/* ---------- Succès ---------- */
const nbLecons = m => Object.values(Sde(m).lecons || {}).filter(x => x.fini).length;
const SUCCES = [
  ['first-steps', 'First Steps', 'Clear your first lesson.', () => Object.keys(MYTHOS).some(m => nbLecons(m) > 0)],
  ['scholar', 'Scholar', 'Clear 10 lessons in total.', () => Object.keys(MYTHOS).reduce((a, m) => a + nbLecons(m), 0) >= 10],
  ['all-north', 'Keeper of the Eddas', 'Clear every Norse lesson.', () => nbLecons('nordique') >= 19],
  ['all-greek', 'Pupil of the Muses', 'Clear every Greek lesson.', () => nbLecons('grecque') >= 19],
  ['storyteller', 'Storyteller', 'Read 20 stories in total.', () => Object.keys(MYTHOS).reduce((a, m) => a + Object.keys(Sde(m).histoires || {}).length, 0) >= 20],
  ['gate-1', 'Gate Breaker', 'Clear your first gate.', () => J.total.boss >= 1],
  ['gate-25', 'Veteran', 'Clear 25 gates.', () => J.total.boss >= 25],
  ['rank-s', 'S-Rank', 'Clear any gate at rank S.', () => Object.values(J.gates).some(v => v >= 5)],
  ['flawless', 'Untouched', 'Clear a gate without losing a heart.', () => J.stat2.flawless >= 1],
  ['flawless-10', 'Untouchable', 'Clear 10 gates without losing a heart.', () => J.stat2.flawless >= 10],
  ['finals', 'Both Ends of the World', 'Defeat the final boss of both mythologies.', () => Object.keys(MYTHOS).every(m => Object.keys(J.gates).some(k => k.startsWith(m + ':') && ['surt', 'typhon'].includes(k.split(':')[1])))],
  ['true-end', 'Beyond the Ending', 'Reach a true ending.', () => Object.values(J.fins).some(Boolean)],
  ['true-both', 'Two Fates Fulfilled', 'Reach the true ending of both mythologies.', () => Object.keys(MYTHOS).every(m => J.fins[m])],
  ['ng', 'Once More', 'Start a New Game+.', () => Object.keys(MYTHOS).some(m => (Sde(m).prestige || 0) > 0)],
  ['relic', 'Relic Hunter', 'Find your first relic.', () => Object.keys(MYTHOS).some(m => (Sde(m).reliques || []).length)],
  ['streak-7', 'Seven Days', 'Reach a 7-day streak.', () => J.best >= 7],
  ['streak-30', 'Thirty Days', 'Reach a 30-day streak.', () => J.best >= 30],
  ['lv-25', 'Rising', 'Reach level 25.', () => niveau().L >= 25],
  ['lv-50', 'Ascending', 'Reach level 50.', () => niveau().L >= 50],
  ['lv-100', 'Peak', 'Reach level 100.', () => niveau().L >= 100],
  ['pack-1', 'First Pack', 'Open a card pack.', () => J.stat2.packs >= 1],
  ['pack-50', 'Collector', 'Open 50 card packs.', () => J.stat2.packs >= 50],
  ['legend', 'Legend Found', 'Own a Legendary card.', () => CARTES.some(c => c.rarete === 'legendary' && S.tcg.c[c.id])],
  ['myth', 'Mythic Pull', 'Own a Mythic card.', () => CARTES.some(c => c.rarete === 'mythic' && S.tcg.c[c.id])],
  ['holo', 'Shiny', 'Pull a holo card.', () => J.stat2.holo >= 1],
  ['star-5', 'Fully Evolved', 'Evolve a card to 5 stars.', () => Object.values(S.tcg.c).some(s => s.star >= 5)],
  ['album', 'Album Complete', 'Complete an album.', () => (PG().sets || []).some(setFini)],
  ['capstone', 'Crown of the Tree', 'Learn the capstone talent of a tree.', () => Object.keys(MYTHOS).some(m => (Sde(m).talents || []).includes('cap'))],
  ['bridge', 'Crossroads', 'Learn a Crossroads talent.', () => J.ponts.length > 0],
  ['echoes', 'Perfect Echo', 'Match every pair in an Echoes round without a mistake.', () => J.stat2.echosParfait >= 1],
  ['speed', 'Swift', 'Clear a rank A or S gate in under 90 seconds.', () => Object.entries(S.records).some(([k, v]) => +k.split(':')[1] >= 4 && v < 90000)],
  ['challenge', 'Daily Challenger', 'Win a daily challenge.', () => !!S.defi?.gagne]
];
function verifSucces() {
  SUCCES.forEach(([id, nom, , ok]) => { try { if (!J.succes.includes(id) && ok()) { J.succes.push(id); saveJ(); son('succes'); notif('Achievement unlocked', `${esc(nom)} · +50 XP · +50 ${MON().ico}`); gainXP(50); gagnerMonnaie(50, true); } } catch (e) {} });
}
const vSucces = () => `<h1>Achievements</h1><p>${J.succes.length}/${SUCCES.length} unlocked. Each one gives 50 XP and 50 coins of the mythology you are playing.</p>
  <ul class="succes">${SUCCES.map(([id, nom, d]) => `<li class="${J.succes.includes(id) ? 'ok' : ''}"><span class="su-i">${J.succes.includes(id) ? '✦' : '◇'}</span><b>${esc(nom)}</b><small>${esc(d)}</small></li>`).join('')}</ul>`;

/* ---------- Page des talents ---------- */
function vTalents() {
  const A = PG().arbre || { noeuds: {} }, own = propres(MYTHO), pool = Math.max(0, poolLibre());
  const etat = id => { const n = NOEUDS[id]; if (S.talents.includes(id)) return 'pris'; const ok = n.un ? n.req.some(r => S.talents.includes(r)) : n.req.every(r => S.talents.includes(r)); return ok ? (dispo() >= n.c ? 'dispo' : 'cher') : 'ferme'; };
  const pos = n => [16.7 + n.col * 33.3, 9 + n.row * 16.6];
  const lignes = Object.entries(NOEUDS).flatMap(([id, n]) => n.req.map(r => { const [x1, y1] = pos(NOEUDS[r]), [x2, y2] = pos(n); return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" class="${S.talents.includes(id) ? 'on' : ''}"/>`; })).join('');
  const dep = Object.fromEntries(Object.keys(MYTHOS).map(m => [m, coutArbre(Sde(m).talents)]));
  return `<h1>${esc(A.nom || 'Talent tree')}</h1><p>${esc(A.intro || '')} These talents only work in ${MYTHOS[MYTHO]} mythology: focus on one tree to grow strong in it.</p>
  <section class="syswin"><p class="sys-h">◆ SYSTEM · TALENT POINTS</p><p><b>${own}</b> ${MYTHOS[MYTHO]} point${own > 1 ? 's' : ''} · <b>${pool}</b> free level point${pool > 1 ? 's' : ''} (usable in any tree)</p>
  <p class="meta">Earn ${MYTHOS[MYTHO]} points: 1 per lesson cleared, 1 per new gate rank cleared, 1 per 3 stories read. Earn free points: 1 every 5 levels. Spent here: ${dep[MYTHO]} / ${Object.values(NOEUDS).reduce((a, n) => a + n.c, 0)}.</p></section>
  <div class="arbre-t"><svg class="tal-liens" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">${lignes}</svg>
  ${Object.entries(NOEUDS).map(([id, n]) => { const [x, y] = pos(n), e = etat(id), t = A.noeuds?.[id] || { nom: id, desc: '' }; return `<button class="talent t-${e} ${id === 'cap' ? 'cap' : ''}" style="left:${x}%;top:${y}%" data-talent="${id}" ${e === 'dispo' ? '' : 'aria-disabled="true"'}><b>${esc(t.nom)}</b><small>${esc(t.desc)}</small><span class="cout">${e === 'pris' ? '✓' : n.c + ' pt' + (n.c > 1 ? 's' : '')}</span></button>`; }).join('')}</div>
  <h2 class="orn">The Crossroads</h2><p>Talents shared by both worlds. They need points spent in <b>both</b> trees, and work in both mythologies. (Norse tree: ${dep.nordique} spent · Greek tree: ${dep.grecque} spent.)</p>
  <div class="ponts">${Object.entries(PONTS).map(([id, n]) => { const pris = J.ponts.includes(id), ouvert = Object.values(dep).every(v => v >= n.seuil); return `<button class="pont ${pris ? 'pris' : ouvert && dispo() >= n.c ? 'dispo' : 'ferme'}" data-pont="${id}"><b>${esc(n.nom)}</b><small>${esc(n.desc)}</small><span class="cout">${pris ? '✓ Learned' : ouvert ? n.c + ' pts' : `Needs ${n.seuil} points spent in each tree`}</span></button>`; }).join('')}</div>`;
}

/* ---------- Fin cachée, Prestige ---------- */
function vFin() {
  const f = PG().fin, b = PG().boss_secret; if (!f || !b) return v404();
  if (!S.fin) return `<h1>The ending is hidden</h1><p>Defeat ${esc(FINAL()?.nom || 'the final boss')} at rank A, then face the secret gate.</p><p><a class="btn" href="#jeux">Gates</a></p>`;
  return `<article class="fin-cachee">${figure(b.image)}<p class="sur">True ending</p><h1>${esc(f.titre)}</h1>${fmt(f.texte)}<p class="meta">Sources: ${esc(f.source || '')}</p>
  <section class="syswin"><p class="sys-h">◆ SYSTEM · NEW GAME+</p><p>Title earned: <b>“${esc(f.titre_ultime)}”</b>.</p>
  <p>Start <b>New Game+ ${S.prestige + 1}</b> in ${MYTHOS[MYTHO]} mythology? Gates and this talent tree start over (points come back as you clear gates again). You keep your level, lessons, cards, relics and achievements.</p>
  <ul><li>+25% XP, +25% currency and better card luck per New Game+ star, in this mythology</li><li>Bosses awaken: +50% HP per star and a power from their myth</li><li>Relics start to drop · holo cards appear · master questions join the fights</li><li>The daily challenge opens</li></ul>
  <button class="btn" id="prestige">Start New Game+ ${S.prestige + 1}</button></section></article>`;
}
function prestige() {
  if (!S.fin || !confirm(`Start New Game+ ${S.prestige + 1}? Your gates and ${MYTHOS[MYTHO]} talent tree start over.`)) return;
  Object.keys(J.gates).filter(k => k.startsWith(MYTHO + ':')).forEach(k => delete J.gates[k]);
  S.talents = []; S.talPool = 0; S.prestige++; S.fin = false; save(); saveJ();
  son('niveau'); notif(`New Game+ ${S.prestige}`, 'The bosses have awakened. Relics can now drop.'); verifSucces(); location.hash = '#parcours';
}

/* ---------- Questions de maître (NG+) ---------- */
function questionsMaitre() {
  const ps = D.personnages, nomDe = id => P(id)?.nom, qs = [];
  ps.forEach(p => {
    [['pere', 'father'], ['mere', 'mother']].forEach(([k, mot]) => { const v = nomDe(p[k]); if (!v) return; const faux = shuffle(ps.filter(x => x.nom !== v && x.id !== p.id).map(x => x.nom)).slice(0, 3); qs.push({ q: `Master question: who is the ${mot} of **${p.nom}**?`, choix: [v, ...faux], bonne: 0, explication: `${p.nom}'s ${mot} is ${v}.` }); });
    const ind = p.indices?.[1]; if (ind) { const faux = shuffle(ps.filter(x => x.id !== p.id && x.groupe === p.groupe).map(x => x.nom)).slice(0, 3); if (faux.length === 3) qs.push({ q: `Master question: who is this? “${ind}”`, choix: [p.nom, ...faux], bonne: 0, explication: `${p.nom}: ${p.role}.` }); }
  });
  return qs;
}

/* ---------- Défi du jour (NG+) ---------- */
const MODIFS = [{ id: 'coeur1', nom: 'One heart', desc: 'You have a single heart.' }, { id: 'temps', nom: 'Half time', desc: 'Half the time to answer.' }, { id: 'brut', nom: 'Brute force', desc: 'Double HP and no Insight.' }, { id: 'eveil', nom: 'Fully awake', desc: 'The boss power triggers twice as hard.' }];
function defiDuJour() {
  const j = jourN(), bs = (D.jeu.boss || []).filter(b => !b.secret); let s = j * 7919 + MYTHO.length; const rnd = () => (s = (s * 9301 + 49297) % 233280) / 233280;
  return { b: bs[Math.floor(rnd() * bs.length)], t: Math.min(5, 1 + Math.floor(rnd() * 4) + Math.min(2, S.prestige - 1)), m: MODIFS[Math.floor(rnd() * MODIFS.length)] };
}
function vDefi() {
  if (!S.prestige) return `<h1>Daily challenge</h1><p class="verrou">🔒 The daily challenge opens in New Game+. Reach the true ending of ${MYTHOS[MYTHO]} mythology first.</p>`;
  const d = defiDuJour(), fait = S.defi?.jour === jourN();
  return `<a class="retour" href="#jeux">← Gates</a><section class="gate-in">${figure(d.b.image || 'perso:' + d.b.perso, 'hero')}<p class="sur">Daily challenge · ${new Date().toLocaleDateString('en-GB')}</p><h1>${esc(d.b.nom)} · rank ${TIERS[d.t]}</h1>
  <p class="cri">Modifier: <b>${esc(d.m.nom)}</b>. ${esc(d.m.desc)}</p><p>Reward: ${MON().ico} 250, a free card pack and 150 XP. One win per day.</p>
  ${fait && S.defi.gagne ? '<p class="meta">✓ Won today. Come back tomorrow.</p>' : `<button class="btn" id="defiGo">Fight</button>`}</section><div id="combat"></div>`;
}

/* ---------- Échos ---------- */
let EC = null;
function vEchos() { return `<a class="retour" href="#jeux">← Gates</a><h1>Echoes</h1><p>Two mythologies, told by different peoples, sometimes rhyme. Match each Norse figure to its Greek echo, then read what really differs.</p><div id="echos"></div>`; }
function echosTour() {
  const el = document.getElementById('echos'); if (!el) return;
  if (!D.echos?.length) { el.innerHTML = '<p class="meta">No echoes loaded.</p>'; return; }
  const set = shuffle(D.echos).slice(0, 4); EC = { set, g: shuffle(set.map(x => x.id)), sel: null, ok: [], err: 0 };
  const dessine = () => {
    el.innerHTML = `<div class="echos"><div class="ec-col ec-n"><p class="sur">Norse</p>${EC.set.map(x => `<button data-en="${esc(x.id)}" class="${EC.ok.includes(x.id) ? 'ok' : ''} ${EC.sel === x.id ? 'sel' : ''}" ${EC.ok.includes(x.id) ? 'disabled' : ''}>${esc(x.n.nom)}</button>`).join('')}</div>
      <div class="ec-col ec-g"><p class="sur">Greek</p>${EC.g.map(id => { const x = EC.set.find(y => y.id === id); return `<button data-eg="${esc(id)}" class="${EC.ok.includes(id) ? 'ok' : ''}" ${EC.ok.includes(id) ? 'disabled' : ''}>${esc(x.g.nom)}</button>`; }).join('')}</div></div>
      <div class="ec-reveles">${EC.ok.map(id => { const x = EC.set.find(y => y.id === id); return `<article class="ec-carte"><h3>${esc(x.n.nom)} <span>⟷</span> ${esc(x.g.nom)}</h3><p><b>Shared:</b> ${esc(x.lien)}</p><p><b>Different:</b> ${esc(x.diff)}</p><p class="meta">${esc(x.source || '')}</p></article>`; }).join('')}</div>
      ${EC.ok.length === 4 ? `<div class="suite"><button class="btn" id="ecEncore">New round</button></div>` : '<p class="meta">Tap a Norse name, then its Greek echo.</p>'}`;
  };
  dessine();
  el.onclick = e => {
    if (e.target.id === 'ecEncore') return echosTour();
    const n = e.target.closest('[data-en]'); if (n) { EC.sel = n.dataset.en; son('clic'); return dessine(); }
    const g = e.target.closest('[data-eg]'); if (!g || !EC.sel) return;
    if (g.dataset.eg === EC.sel) {
      EC.ok.push(EC.sel); EC.sel = null; son('hit');
      if (EC.ok.length === 4) { const k = 1 + bonus().echos; if (!EC.err) J.stat2.echosParfait++; saveJ(); gainXP((40 - 5 * Math.min(4, EC.err)) * k, 'echos'); gagnerMonnaie(20 * k); evt('echos'); verifSucces(); }
    } else { EC.err++; son('faux'); g.classList.add('faux'); setTimeout(() => g.classList.remove('faux'), 500); return; }
    dessine();
  };
}

/* ---------- Sons (Web Audio, rien à télécharger) ---------- */
let AC = null;
function son(type, r = 0) {
  if (!J.son) return;
  try {
    AC ??= new (window.AudioContext || window.webkitAudioContext)();
    const g = MYTHO === 'grecque', t0 = AC.currentTime;
    const note = (f, d, at = 0, vol = .12, w) => {
      const o = AC.createOscillator(), v = AC.createGain(), fl = AC.createBiquadFilter();
      o.type = w || (g ? 'triangle' : 'sawtooth'); o.frequency.value = f; fl.type = 'lowpass'; fl.frequency.value = g ? 3200 : 900;
      v.gain.setValueAtTime(0, t0 + at); v.gain.linearRampToValueAtTime(vol, t0 + at + (g ? .005 : .04)); v.gain.exponentialRampToValueAtTime(.001, t0 + at + d);
      o.connect(fl); fl.connect(v); v.connect(AC.destination); o.start(t0 + at); o.stop(t0 + at + d + .05);
    };
    const base = g ? 392 : 147;
    ({
      hit: () => note(base * 2, .18),
      crit: () => { note(base * 2, .2); note(base * 3, .3, .06); },
      faux: () => note(g ? 180 : 82, .35, 0, .14, 'square'),
      clic: () => note(base * 4, .06, 0, .05),
      victoire: () => [1, 1.25, 1.5, 2].forEach((m, i) => note(base * m, .5, i * .12)),
      niveau: () => [1, 1.5, 2, 3].forEach((m, i) => note(base * m, .7, i * .09, .1)),
      succes: () => [1.5, 2].forEach((m, i) => note(base * m, .5, i * .1)),
      carte: () => { const ms = [[1], [1, 1.25], [1, 1.25, 1.5], [1, 1.25, 1.5, 2], [1, 1.25, 1.5, 2, 2.5, 3]][r] || [1]; ms.forEach((m, i) => note(base * 2 * m, .4 + r * .1, i * .07, .08)); }
    })[type]?.();
  } catch (e) {}
}

/* ---------- Montée de niveau animée ---------- */
function animNiveau(L) {
  const glyphes = MYTHO === 'grecque' ? 'ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ' : 'ᚠᚢᚦᚨᚱᚲᚷᚹᚺᚾᛁᛃᛇᛈᛉᛊᛏᛒᛖᛗᛚᛜᛞᛟ';
  document.querySelectorAll('.lvup').forEach(x => x.remove());
  const d = document.createElement('div'); d.className = 'lvup'; d.setAttribute('role', 'status');
  d.innerHTML = `<div class="lv-anneau">${[...glyphes].map((c, i, a) => `<span style="--a:${i / a.length * 360}deg">${c}</span>`).join('')}</div><div class="lv-txt"><p class="sys-h">◆ SYSTEM</p><b>LEVEL UP</b><span>${L}</span><small>${esc(rang(L).nom)}</small></div>`;
  document.body.append(d); son('niveau'); d.onclick = () => d.remove(); setTimeout(() => d.remove(), 2800);
}

/* ---------- Pages liées : rendu ---------- */
function vCentre() { // hub des collections
  return `<h1>Collections</h1><div class="grille">${[['talents', PG().arbre?.nom || 'Talent tree', 'Spend talent points to grow stronger in this mythology.'], ['boutique', 'Card shop', 'Open packs, find Legendary and Mythic cards.'], ['cartes', 'My collection', 'Cards, albums and your battle deck.'], ['reliques', 'Relic vault', 'Treasures that drop in New Game+.'], ['succes', 'Achievements', `${J.succes.length}/${SUCCES.length} unlocked.`], ['runes', T('Recompenses') || 'Runes', 'Earned by clearing lessons.'], ['echos', 'Echoes', 'Match Norse and Greek figures.'], ['fin', 'True ending', S.fin || J.fins[MYTHO] ? 'Read it again, and start New Game+.' : 'Hidden.']].map(([h, t, d]) => `<a class="carte" href="#${h}"><div><h3>${esc(t)}</h3><p>${esc(d)}</p></div></a>`).join('')}</div>`;
}

/* Clics propres à la progression */
app.addEventListener('click', e => {
  const t = e.target.closest('[data-talent]'); if (t) return acheterNoeud(t.dataset.talent);
  const p = e.target.closest('[data-pont]'); if (p) return acheterPont(p.dataset.pont);
  const o = e.target.closest('[data-ouvrir]'); if (o && !o.disabled) return ouverture(o.dataset.ouvrir, +o.dataset.n || 1, !!o.dataset.gratuit);
  const c = e.target.closest('[data-carte]'); if (c && !c.closest('.ouverture') && !c.closest('dialog')) return ficheCarte(c.dataset.carte);
  const q = e.target.closest('[data-equipe]'); if (q) { const id = q.dataset.equipe, i = S.tcg.equipe.indexOf(id); if (i >= 0) S.tcg.equipe.splice(i, 1); else { if (S.tcg.equipe.length >= 3) S.tcg.equipe.shift(); S.tcg.equipe.push(id); } save(); document.getElementById('carteD')?.close(); return route(); }
  const v = e.target.closest('[data-evol]'); if (v && !v.disabled) { evoluer(v.dataset.evol); document.getElementById('carteD')?.close(); return route(); }
  const r = e.target.closest('[data-recyc]'); if (r) { gagnerMonnaie(recycler(r.dataset.recyc)); document.getElementById('carteD')?.close(); return route(); }
  if (e.target.id === 'recycTout') { let n = 0; Object.keys(S.tcg.c).forEach(id => { const st = S.tcg.c[id]; const garde = st.star >= 5 ? 0 : 3 * (5 - st.star); if (st.n > garde) { const k = st.n - garde; st.n = garde; n += k * RECYCLE[CARTE(id)?.rarete || 'common']; } }); save(); if (n) gagnerMonnaie(n); else toast('Nothing spare to recycle: duplicates are kept for evolutions.'); return route(); }
  if (e.target.id === 'prestige') return prestige();
  if (e.target.id === 'defiGo') { const d = defiDuJour(); return combat(d.b, d.t, d.m); }
});

/* Bouton son */
(() => { const b = document.getElementById('son'); if (!b) return; const maj = () => { b.textContent = J.son ? '🔊' : '🔇'; b.setAttribute('aria-pressed', String(J.son)); }; maj(); b.onclick = () => { J.son = !J.son; saveJ(); maj(); son('clic'); }; })();
