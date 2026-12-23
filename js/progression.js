/* Le Puits de Mímir : progression avancée.
   Arbres de talents, nœuds-ponts, monnaie et cartes, reliques (NG+), succès, records,
   fins cachées, Prestige (NG+), défi du jour, Échos, sons et montée de niveau.
   Données : data/<mythologie>/progression.json et data/echos.json. Équilibrage : docs/EQUILIBRAGE.md */

/* ---------- Sauvegardes ---------- */
S.talents ??= []; S.talPool ??= 0; S.prestige ??= 0; S.reliques ??= []; S.fin ??= false;
S.records ??= {}; S.tcg ??= { c: {}, pity: { e: 0, l: 0, m: 0 }, ouverts: 0, gratuit: null, equipe: [] }; S.defi ??= null;
J.ponts ??= []; J.pontsPaye ??= {}; J.pontsPool ??= 0; J.succes ??= []; J.login ??= { jour: null, n: 0 }; J.double ??= null;
J.son ??= true; J.fins ??= {}; J.semaine ??= null; J.stat2 ??= { flawless: 0, packs: 0, echosParfait: 0, holo: 0 };
const AUTRE = () => Object.keys(MYTHOS).find(m => m !== MYTHO);
const Sde = m => { if (m === MYTHO) return S; try { return JSON.parse(localStorage.getItem('mytho-' + m + '-v1')) || {}; } catch (e) { return {}; } };
const PG = () => D.prog || {};
// Une seule bourse pour les deux mythologies (J.bourse, J.eclat) : ce qui restait dans les anciennes bourses y est versé.
J.bourse ??= 0; J.eclat ??= 0;
Object.keys(MYTHOS).forEach(m => {
  const s = Sde(m), a = s.monnaie || 0, b = s.tcg?.eclat || 0; if (!a && !b) return;
  J.bourse += a; J.eclat += b; s.monnaie = 0; if (s.tcg) s.tcg.eclat = 0;
  try { localStorage.setItem('mytho-' + m + '-v1', JSON.stringify(s)); } catch (e) {} saveJ();
});
const MON = () => ({ nordique: { nom: 'Hacksilver', ico: 'ᚠ' }, grecque: { nom: 'Drachmas', ico: '₯' } }[MYTHO]);
const fmtMon = n => `<span class="mon">${jMon()} ${n}</span>`;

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
const RARETES = ['common', 'uncommon', 'rare', 'epic', 'legendary', 'mythic'];
const RNOM = { common: 'Common', uncommon: 'Uncommon', rare: 'Rare', epic: 'Epic', legendary: 'Legendary', mythic: 'Mythic' };
const VAL_CARTE = { dmg: [.02, .025, .03, .05, .08, .12], crit: [.01, .0125, .015, .02, .03, .05], temps: [0, 0, 0, 1, 1, 2], xp: [.02, .025, .03, .05, .08, .12], monnaie: [.03, .04, .05, .08, .12, .18], coeur: [0, 0, 0, 0, 1, 1], astuce: [0, 0, 0, 1, 1, 1] };
function bonus() {
  const b = { xp: 0, dmg: 0, temps: 0, coeur: 0, crit: 0, astuce: 0, monnaie: 0, chance: 0, bouclier: 0, soin: 0, echos: 0, double: 0 };
  const add = e => Object.entries(e || {}).forEach(([k, v]) => { if (k in b) b[k] += v; });
  S.talents.forEach(id => add(NOEUDS[id]?.e));
  J.ponts.forEach(id => add(PONTS[id]?.e));
  S.reliques.forEach(id => add(byId(PG().reliques || [], id)?.effet));
  S.tcg.equipe.forEach(id => { const c = CARTE(id), st = S.tcg.c[id]; if (c && st) { const v = VAL_CARTE[c.bonus]?.[RARETES.indexOf(c.rarete)] || 0; add({ [c.bonus]: c.bonus === 'temps' || c.bonus === 'coeur' || c.bonus === 'astuce' ? v : v * (1 + .2 * (st.star - 1)) * (st.holo ? 1.25 : 1) }); } });
  (PG().sets || []).forEach(s => { if (s.bonus && setFini(s)) add({ [s.bonus.type]: s.bonus.val }); });
  b.xp += .25 * S.prestige; b.monnaie += .25 * S.prestige; b.chance += .15 * S.prestige;
  return b;
}
function gagnerMonnaie(n, quiet) {
  n = Math.round(n * (1 + bonus().monnaie)); if (n <= 0) return 0;
  J.bourse += n; saveJ(); majHud();
  if (!quiet) { son('piece'); const f = document.createElement('div'); f.className = 'xpflot mon'; f.innerHTML = `+${n} ${jMon()}`; document.body.append(f); setTimeout(() => f.remove(), 1300); }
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
  if (w.c[id] >= q.n) { w.fait.push(id); notif('Weekly mission complete', `${esc(q.txt.replace('{n}', q.n))} · +${q.r} ${jMon()} · +150 XP`); gagnerMonnaie(q.r, true); gainXP(150); }
  saveJ();
}

/* ---------- Calendrier de connexion (7 jours) ---------- */
document.addEventListener('visibilitychange', () => { if (!document.hidden && !GEL && J.login.jour != null) connexion(); }); // appli restée ouverte la nuit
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
const panneauLogin = () => `<section class="syswin login"><p class="sys-h">◆ SYSTEM · LOGIN CALENDAR</p><ol class="cal">${LOGIN.map((v, i) => `<li class="${i < J.login.n ? 'ok' : ''} ${i === J.login.n - 1 ? 'auj' : ''}"><b>Day ${i + 1}</b><span>${jMon()} ${v}${i === 6 ? ' + pack' : ''}</span></li>`).join('')}</ol><p class="sys-pied">Come back every day. Miss more than one day and the calendar starts over.</p></section>`;

/* ---------- Cartes ---------- */
const BONUS_GROUPE = { Aesir: 'dmg', Vanir: 'monnaie', Giant: 'temps', Creature: 'crit', Dwarf: 'astuce', Human: 'xp', Norn: 'temps', Other: 'xp', Olympian: 'dmg', God: 'monnaie', Titan: 'temps', Primordial: 'coeur', Monster: 'crit', Hero: 'crit', Mortal: 'xp' };
let CARTES = [];
const PERSONNES = new Set(['god', 'people', 'giant', 'creature', 'hero']);
const CTYPES = { god: 'Gods', people: 'Peoples', giant: 'Giants', creature: 'Creatures', hero: 'Heroes', object: 'Objects', place: 'Places', spell: 'Magic', event: 'Events' };
const GTYPE = { god: 'God', people: 'People', giant: 'Giant', creature: 'Creature', hero: 'Human', object: 'Object', place: 'Place', spell: 'Spell', event: 'Event' };
const TYPE_G = { Aesir: 'god', Vanir: 'god', God: 'god', Olympian: 'god', Titan: 'god', Primordial: 'god', Norn: 'god', Giant: 'giant', Creature: 'creature', Monster: 'creature', Dwarf: 'people', Human: 'hero', Hero: 'hero', Mortal: 'hero', Cosmos: 'place' };
// Verso des cartes (le tableau reste toujours devant) : images personnelles gardées dans ce navigateur (IndexedDB), jamais publiées ni synchronisées.
const PERSO_IMG = {}, cleImg = id => id.includes(':') ? id : MYTHO + ':' + id;
const baseImg = () => new Promise((ok, ko) => { const r = indexedDB.open('mythbound-images', 1); r.onupgradeneeded = () => r.result.createObjectStore('img'); r.onsuccess = () => ok(r.result); r.onerror = () => ko(r.error); });
async function ecrireImg(cle, blob) {
  const db = await baseImg(); await new Promise((ok, ko) => { const t = db.transaction('img', 'readwrite'), o = t.objectStore('img'); blob ? o.put(blob, cle) : o.delete(cle); t.oncomplete = ok; t.onerror = t.onabort = () => ko(t.error); }); db.close();
  if (PERSO_IMG[cle]) URL.revokeObjectURL(PERSO_IMG[cle]); delete PERSO_IMG[cle]; if (blob) PERSO_IMG[cle] = URL.createObjectURL(blob);
}
async function lireImgs() {
  const db = await baseImg(); await new Promise((ok, ko) => { const c = db.transaction('img').objectStore('img').openCursor(); c.onsuccess = () => { const k = c.result; if (!k) return ok(); PERSO_IMG[k.key] = URL.createObjectURL(k.value); k.continue(); }; c.onerror = () => ko(c.error); }); db.close();
}
const imgsPretes = lireImgs().catch(() => {});
async function choisirImg(id, f) {
  try {
    const b = await createImageBitmap(f), k = Math.min(1, 1200 / Math.max(b.width, b.height)), c = document.createElement('canvas');
    c.width = Math.max(1, Math.round(b.width * k)); c.height = Math.max(1, Math.round(b.height * k)); c.getContext('2d').drawImage(b, 0, 0, c.width, c.height); b.close();
    const bl = await new Promise(r => c.toBlob(r, 'image/jpeg', .88)); if (!bl) throw 0;
    await ecrireImg(cleImg(id), bl); majImg(id); toast('Added to the back of the card.');
  } catch (e) { toast('This picture could not be used. Try a JPG or PNG file.'); }
}
function majImg(cle) { const id = cle.split(':').pop(); if (location.hash.startsWith('#fiche-')) { const y = scrollY; route(); scrollTo(0, y); return tourner(true); } document.querySelectorAll(`[data-carte="${CSS.escape(id)}"]`).forEach(x => { x.querySelector('.tcg-v')?.remove(); x.insertAdjacentHTML('beforeend', marqueVerso(id)); }); if (document.getElementById('carteD')?.open) ficheCarte(id, true); }
const marqueVerso = id => PERSO_IMG[cleImg(id)] ? '<span class="tcg-v" title="Has a modern side">⟲</span>' : '';
function versoCarte(c) {
  const moi = PERSO_IMG[c.m + ':' + c.id];
  return `<div class="tcg verso r-${c.rarete}"><span class="tcg-img">${moi ? `<img src="${moi}" alt="${esc(c.nom)}, modern look">` : `<span class="v-vide"><b>⟲</b>Add your modern version of ${esc(c.nom)}</span>`}</span><span class="tcg-nom">${esc(c.nom)}</span><span class="tcg-pied"><span>Modern look</span></span></div>`;
}
function tourner(v) { const f = document.querySelector('#carteD .flip, .fc .flip'); if (!f) return; const t = f.classList.toggle('dos', v); f.querySelector('.recto').inert = t; f.querySelector('.dosv').inert = !t; document.getElementById('flipB').textContent = t ? '⟲ See the painting' : '⟲ Flip the card'; }
document.addEventListener('click', e => { if (e.target.closest?.('#flipB') || e.target.closest?.('#carteD .flip, .fc .flip')) tourner(); });
document.addEventListener('change', e => { const i = e.target.closest?.('[data-img-carte]'); if (i?.files[0]) choisirImg(i.dataset.imgCarte, i.files[0]); });
document.addEventListener('click', e => { const b = e.target.closest?.('[data-img-retire]'); if (b) ecrireImg(cleImg(b.dataset.imgRetire), null).then(() => { majImg(b.dataset.imgRetire); toast('Picture removed from the back.'); }).catch(() => toast('The picture could not be removed.')); });
const legendeCarte = c => { const m = c.pic !== undefined ? c.pic : c.img ? D.medias.images[c.img] : media(c.image); return m ? `<p class="meta">Picture: ${c.lien && !m.titre.includes(c.lien) && (!c.exact || m.ou) ? esc(c.lien) + '. ' : ''}${esc(m.titre)}${c.lien && !c.exact ? ' (closest work found, no free picture of the subject itself)' : ''}</p>` : ''; };
function artCarte(c) {
  const m = c.pic !== undefined ? c.pic : c.img ? D.medias.images[c.img] : media(c.image);
  if (m) return `<img src="${esc(petit(m))}" alt="" loading="lazy" decoding="async"${teinte(m)}${m.pos || m.hauteur > m.largeur * 1.35 ? ` style="object-position:${esc(m.pos || '50% 6%')}"` : ''}>`;
  const b = c.emb ?? D.collection?.icones?.[c.icone]; if (!b) return ph(c.n);
  return `<span class="emb emb-${c.type}" style="--h:${c.n * 47 % 40 - 20}deg"><svg viewBox="0 0 512 512" aria-hidden="true"><g fill="url(#emb-or)">${b}</g></svg></span>`; // tracés de game-icons.net, vérifiés sans script
}
function fabriquerCartes(prog, K, P, m) {
  const out = [];
  (prog.cartes || []).forEach(c => { const p = P(c.id); if (!p) return; out.push({ id: c.id, nom: p.nom, rarete: c.rarete, groupe: p.groupe, texte: p.role, image: 'perso:' + p.id, img: c.img, bonus: c.bonus || BONUS_GROUPE[p.groupe] || 'xp', perso: p.id }); });
  (prog.cartes_extra || []).forEach(c => out.push({ id: c.id, nom: c.nom, rarete: c.rarete || 'mythic', groupe: 'Cosmos', texte: c.texte, image: c.image, bonus: c.bonus || 'coeur' }));
  // Cartes de la grande collection : un tableau quand il existe, sinon un emblème.
  const vus = new Map(out.map(c => [c.id, c]));
  Object.entries(K.persos || {}).forEach(([id, ic]) => { const c = vus.get(id); if (c) c.icone = ic; });
  (K.cartes || []).forEach(c => { const d = vus.get(c.id); if (d) { d.icone = c.icone; d.source = c.source; d.type = c.type; } else out.push({ id: c.id, nom: c.nom, rarete: c.rarete, type: c.type, groupe: GTYPE[c.type], texte: c.texte, source: c.source, img: c.image, icone: c.icone, bonus: c.bonus }); });
  // Sans tableau du sujet lui-même : l'œuvre la plus proche dans le même récit, annoncée comme telle sur la fiche.
  Object.entries(K.vues || {}).forEach(([id, v]) => { const c = vus.get(id) || out.find(x => x.id === id); if (c) { c.img = v[0]; c.lien = v[1]; c.exact = !!v[2]; } });
  return out.map((c, i) => ({ ...c, m, type: c.type || TYPE_G[c.groupe] || 'hero', n: i + 1 }));
}
const prepCartes = () => { CARTES = fabriquerCartes(PG(), D.collection || {}, P, MYTHO); };
const CARTE = id => CARTES.find(c => c.id === id);
const setFini = s => J.titres.includes(s.titre) || s.cartes.every(id => S.tcg.c[id]); // un album fini le reste, même si on lui ajoute des cartes
const jeton = (f, n) => `<img class="jeton" src="img/shop/j-${f}.webp" width="20" height="20" alt="${n}">`, jMon = () => jeton(MYTHO === 'nordique' ? 'argent' : 'drachme', MON().nom), jEcl = () => jeton(MYTHO === 'nordique' ? 'ambre' : 'obole', ECL().nom);
const visuP = id => `<img src="img/shop/p-${id.startsWith('x-') ? '' : MYTHO + '-'}${id}.webp" width="264" height="384" alt="" decoding="async">`;
const PRIX = { std: 120, theme: 180 };
function taux() {
  const b = bonus(), p = S.prestige, r = { uncommon: .30, rare: .15, epic: .05 * (1 + b.chance), legendary: .008 * (1 + b.chance) * (1 + .25 * p), mythic: .0015 * (1 + b.chance) * (1 + .5 * p) };
  r.common = Math.max(0, 1 - r.uncommon - r.rare - r.epic - r.legendary - r.mythic); return r;
}
const pitySeuil = () => { const k = Math.max(.5, 1 - .1 * S.prestige); return { e: Math.round(10 * k), l: Math.round(40 * k), m: Math.round(120 * k) }; };
function tirer(pool, rar) { const c = pool.filter(x => x.rarete === rar); return c.length ? c : null; }
// Paquets à thème : un thème réunit plusieurs albums. S.tcg.vise = thème choisi pour les paquets gratuits.
const THEMES = () => D.collection?.themes || [];
const idsTheme = t => new Set((PG().sets || []).filter(s => t.albums.includes(s.id)).flatMap(s => s.cartes));
const pkTheme = id => { const t = THEMES().find(x => 't-' + x.id === id); return t && { id, nom: t.nom, ids: idsTheme(t) }; };
const partTheme = t => { const l = [...idsTheme(t)]; return `${l.filter(i => S.tcg.c[i]).length}/${l.length}`; };
function ouvrirPaquet(pk) {
  const pool = pk.ids ? CARTES.filter(c => pk.ids.has(c.id)) : pk.type ? CARTES.filter(c => c.type === pk.type) : pk.groupes?.length ? CARTES.filter(c => pk.groupes.includes(c.groupe)) : CARTES;
  const r = taux(), sp = pitySeuil(), pi = S.tcg.pity, res = [];
  pi.e++; pi.l++; pi.m++;
  let force = pi.m >= sp.m ? 'mythic' : pi.l >= sp.l ? 'legendary' : pi.e >= sp.e ? 'epic' : null;
  for (let k = 0; k < 5; k++) {
    let rar;
    if (k === 4 && force) rar = force;
    else { const x = Math.random(); let a = 0; rar = 'common'; for (const q of ['mythic', 'legendary', 'epic', 'rare', 'uncommon', 'common']) { a += r[q]; if (x < a) { rar = q; break; } } if (k === 4 && (rar === 'common' || rar === 'uncommon')) rar = 'rare'; if (k === 4 && pk.min && RARETES.indexOf(rar) < RARETES.indexOf(pk.min)) rar = pk.min; }
    let liste = null; for (let i = RARETES.indexOf(rar); i >= 0 && !liste; i--) { liste = tirer(pool, RARETES[i]); if (liste) rar = RARETES[i]; }
    if (!liste) continue;
    if (pk.neuf && !liste.some(c => !S.tcg.c[c.id])) { const m = pool.filter(c => !S.tcg.c[c.id]); if (m.length) { rar = RARETES.find(r => m.some(c => c.rarete === r)); liste = m.filter(c => c.rarete === rar); } }
    if (pk.neuf || (k === 4 && force)) { const manque = liste.filter(c => !S.tcg.c[c.id]); if (manque.length) liste = manque; }
    const c = liste[Math.floor(Math.random() * liste.length)], ri = RARETES.indexOf(rar);
    if (ri >= 3) pi.e = 0; if (ri >= 4) pi.l = 0; if (ri >= 5) pi.m = 0;
    const holo = S.prestige > 0 && Math.random() < Math.min(.15, .03 * S.prestige);
    const st = S.tcg.c[c.id], nouveau = !st;
    if (nouveau) S.tcg.c[c.id] = { n: 0, star: 1, holo }; else { st.n++; if (holo) st.holo = true; }
    if (holo) J.stat2.holo++;
    res.push({ c, nouveau, holo });
  }
  S.tcg.ouverts++; J.stat2.packs++; save(); saveJ(); evt('pack'); evtSem('packs');
  albumsFinis(); verifSucces();
  return res;
}
function albumsFinis() { (PG().sets || []).forEach(s => { if (setFini(s) && !J.titres.includes(s.titre)) { J.titres.push(s.titre); saveJ(); if (!s.bonus) { S.tcg.bonusPack = (S.tcg.bonusPack || 0) + 1; save(); } notif('Album complete', `${esc(s.nom)} · title “${esc(s.titre)}”${s.bonus ? '' : ' · 1 free pack'}`); } }); }
// Monnaie des doubles : J.eclat. REVENTE = ce que rapporte un double, ECHANGE = prix d'une carte précise.
const ECL = () => ({ nordique: { nom: 'Amber', ico: '◈' }, grecque: { nom: 'Obols', ico: '◈' } }[MYTHO]);
const REVENTE = { common: 1, uncommon: 2, rare: 5, epic: 20, legendary: 80, mythic: 300 };
const ECHANGE = { common: 15, uncommon: 30, rare: 75, epic: 250, legendary: 800, mythic: 2500 };
const COMPTOIR = [{ id: 'x-type', nom: "Chooser's Pack", prix: 60, desc: 'Five cards of the kind you choose.' }, { id: 'x-epic', nom: 'Radiant Pack', prix: 200, desc: 'Five cards from everywhere. The last one is Epic or better.', min: 'epic' }, { id: 'x-neuf', nom: "Seeker's Pack", prix: 250, desc: 'Five cards you do not own yet, as long as some are missing.', neuf: true }];
const eclats = () => J.eclat;
function gagnerEclats(n) { if (!n) return; J.eclat += n; save(); saveJ(); son('piece'); const f = document.createElement('div'); f.className = 'xpflot mon'; f.innerHTML = `+${n} ${jEcl()}`; document.body.append(f); setTimeout(() => f.remove(), 1300); }
function enTrop(tout) { return Object.entries(S.tcg.c).reduce((l, [id, st]) => { const c = CARTE(id), k = st.n - (tout || st.star >= 5 ? 0 : 3 * (5 - st.star)); if (c && k > 0) l.push([id, k, k * REVENTE[c.rarete]]); return l; }, []); }
function vendreLot(tout) { const l = enTrop(tout); l.forEach(([id, k]) => { S.tcg.c[id].n -= k; }); gagnerEclats(l.reduce((a, x) => a + x[2], 0)); }
function echanger(id) { const c = CARTE(id); if (!c || S.tcg.c[id] || eclats() < ECHANGE[c.rarete]) return; J.eclat -= ECHANGE[c.rarete]; saveJ(); S.tcg.c[id] = { n: 0, star: 1, holo: false }; save(); son('carte', RARETES.indexOf(c.rarete)); notif('Card obtained', `${esc(c.nom)} joins your collection.`); albumsFinis(); verifSucces(); }
function recycler(id, tout) {
  const st = S.tcg.c[id], c = CARTE(id); if (!st || !c || st.n <= 0) return 0;
  const k = tout ? st.n : 1; st.n -= k; save(); return k * REVENTE[c.rarete];
}
function evoluer(id) { const st = S.tcg.c[id]; if (!st || st.n + (st.s || 0) < 3 || st.star >= 5) return; const u = Math.min(3, st.s || 0); st.s = (st.s || 0) - u; st.n -= 3 - u; st.star++; save(); son('carte', 3); notif('Card evolved', `${esc(CARTE(id).nom)} is now ${'★'.repeat(st.star)}`); verifSucces(); }

function carteHTML(c, opt = {}) {
  const T = c.m === MYTHO ? S.tcg : ctxM(c.m).S.tcg, st = T.c[c.id], a = opt.force || st, nav = opt.nav || c.m !== MYTHO, cle = opt.fixe ? '' : nav ? `data-fiche="${esc(c.m + ':' + c.id)}"` : '', sig = opt.marque ? `<span class="tcg-m">${SIGLE[c.m]}</span>` : '';
  if (!a) return `<button class="tcg vide r-${c.rarete}" ${opt.fixe ? '' : cle || `data-manque="${esc(c.id)}"`} aria-label="Missing card, ${RNOM[c.rarete]}">${sig}<span class="tcg-n">#${c.n}</span><span class="tcg-q">?</span><span class="tcg-r">${RNOM[c.rarete]}</span></button>`;
  const holo = opt.holo ?? st?.holo, star = st?.star || 1;
  return `<button class="tcg r-${c.rarete} ${holo ? 'holo' : ''}" ${opt.fixe ? '' : cle || `data-carte="${esc(c.id)}"`} aria-label="${esc(c.nom)}, ${RNOM[c.rarete]}">${sig}<span class="tcg-img">${artCarte(c)}</span><span class="tcg-nom">${esc(c.nom)}</span><span class="tcg-pied"><span>${RNOM[c.rarete]}</span><span>${'★'.repeat(star)}</span></span>${st?.n ? `<span class="tcg-x">+${st.n}</span>` : ''}${T.equipe.includes(c.id) ? '<span class="tcg-eq">⚔</span>' : ''}${marqueVerso(c.m + ':' + c.id)}</button>`;
}

// Paquet gratuit : un par heure, 10 en réserve au plus. S.tcg.rech = moment où la réserve était vide.
const RECH = 36e5, RES = 10;
const rechDe = () => Math.min(Date.now(), Math.max(S.tcg.rech || 0, Date.now() - RES * RECH));
const nbGratuits = () => Math.floor((Date.now() - rechDe()) / RECH);
const dansH = ms => { const s = Math.max(0, Math.ceil(ms / 1000)), h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), z = x => String(x).padStart(2, '0'); return h ? `${h} h ${z(m)} min` : `${m}:${z(s % 60)}`; };
function etatPaquets() {
  const n = nbGratuits(), b = S.tcg.bonusPack || 0, t = n + b;
  return `<div class="pq-visu pq-lib ${t ? 'pret' : ''}" aria-hidden="true">${visuP('std')}</div><div class="pq-t"><p class="sys-h">◆ SYSTEM · FREE PACKS</p>
    <p class="pq-n"><b>${t}</b> ${t === 1 ? 'pack' : 'packs'} ready${b ? ` <small>(${b} bonus)</small>` : ''}</p><p class="pq-j" aria-hidden="true">${Array.from({ length: RES }, (_, i) => `<i class="${i < n ? 'ok' : ''}" style="${i === n ? `--p:${((Date.now() - rechDe()) % RECH) / RECH * 100}%` : ''}"></i>`).join('')}</p>
    <p class="meta">${n >= RES ? 'Your reserve is full. Open one to start the next.' : `Next free pack in <b>${dansH(RECH - (Date.now() - rechDe()) % RECH)}</b>`}</p>
    ${THEMES().length ? `<label class="pq-vise">Look for <select data-vise><option value="">every card</option>${THEMES().map(x => `<option value="t-${esc(x.id)}" ${S.tcg.vise === 't-' + x.id ? 'selected' : ''}>${esc(x.nom)} (${partTheme(x)})</option>`).join('')}</select></label>` : ''}
    <div class="pq-btns"><button class="btn" data-ouvrir="std" data-gratuit="1" ${t ? '' : 'disabled'}>Open a pack</button>${t > 1 ? `<button class="btn sec" data-ouvrir="std" data-gratuit="1" data-n="${t}">Open all ${t}</button>` : ''}</div></div>`;
}
const panneauPaquets = () => `<section class="syswin pq-panneau" id="pqP">${etatPaquets()}</section>`;
app.addEventListener('change', e => { const v = e.target.closest?.('[data-vise]'); if (v) { S.tcg.vise = v.value; save(); } });
setInterval(() => { const p = document.getElementById('pqP'); if (!p || document.hidden) return; const n = p.querySelector('.pq-n')?.textContent, x = document.createElement('div'); x.innerHTML = etatPaquets(); if (x.querySelector('.pq-n').textContent !== n) p.innerHTML = x.innerHTML; else { p.querySelector('.meta').innerHTML = x.querySelector('.meta').innerHTML; p.querySelector('.pq-j').innerHTML = x.querySelector('.pq-j').innerHTML; } }, 1000);

function vendreHTML() { const s = enTrop().reduce((a, x) => a + x[2], 0), t = enTrop(true).reduce((a, x) => a + x[2], 0); return t ? `<div class="suite vend"><button class="btn" data-vendre="trop" ${s ? '' : 'disabled'}>Sell spare duplicates · +${s} ${jEcl()}</button><button class="btn sec" data-vendre="tout">Sell all duplicates · +${t} ${jEcl()}</button></div><p class="meta">“Spare” keeps the copies you still need to reach 5 stars. “All” keeps only one of each card.</p>` : '<p class="meta">No duplicates to sell right now.</p>'; }
function vBoutique() {
  const r = taux(), sp = pitySeuil(), pi = S.tcg.pity;
  const pk = [{ id: 'std', nom: PG().nom_paquet || 'Standard pack', desc: 'Every card of this mythology.', groupes: [], prix: PRIX.std }, ...(PG().paquets || []).map(p => ({ ...p, prix: PRIX.theme }))];
  return `${etalHTML()}<h2 class="orn" id="packs">Card packs</h2><p>Packs of 5 cards from ${MYTHOS[MYTHO]} mythology. The fifth card is always Rare or better. Duplicates power up your cards, or you can sell them for ${ECL().nom} ${jEcl()}.</p>
  <p><a class="btn sec" href="#cartes">My collection</a></p>
  ${panneauPaquets()}
  <div class="paquets">${pk.map(p => `<article class="paquet p-${esc(p.id)}"><div class="pq-visu">${visuP(p.id)}</div><div class="pq-info"><h3>${esc(p.nom)}</h3><p>${esc(p.desc)}</p>
    <div class="pq-btns">${[1, 5, 10].map(n => `<button class="btn ${n > 1 ? 'sec' : ''}" data-ouvrir="${esc(p.id)}" data-n="${n}" ${J.bourse < p.prix * n ? 'disabled' : ''}>Open ×${n} · ${jMon()} ${p.prix * n}</button>`).join('')}</div></div></article>`).join('')}</div>
  ${THEMES().length ? `<h2>Themed packs</h2><p>Five cards from one story or one family of beings. Same odds, but you choose where to look. You can also point your free packs at a theme, above.</p><div class="themes">${THEMES().map(t => `<article class="theme">${visuP('std')}<h3>${esc(t.nom)}</h3><p>${esc(t.desc)}</p><p class="meta">${partTheme(t)} cards owned</p><button class="btn" data-ouvrir="t-${esc(t.id)}" ${J.bourse < PRIX.theme ? 'disabled' : ''}>Open · ${jMon()} ${PRIX.theme}</button></article>`).join('')}</div>` : ''}
  <h2 id="comptoir">Duplicate counter</h2><p>Sell your duplicates for <b>${ECL().nom}</b> ${jEcl()}, then spend it here. To get one precise card, tap it in your <a href="#cartes">collection</a>, even when it is still a “?”.</p>
  ${vendreHTML()}
  <div class="paquets">${COMPTOIR.map(p => `<article class="paquet p-${p.id}"><div class="pq-visu">${visuP(p.id)}</div><div class="pq-info"><h3>${esc(p.nom)}</h3><p>${esc(p.desc)}</p>${p.id === 'x-type' ? `<p><select id="xType" aria-label="Kind of card">${Object.entries(CTYPES).map(([k, n]) => `<option value="${k}" ${COL.achat === k ? 'selected' : ''}>${n}</option>`).join('')}</select></p>` : ''}
    <div class="pq-btns"><button class="btn" data-ouvrir="${p.id}" ${eclats() < p.prix ? 'disabled' : ''}>Open · ${jEcl()} ${p.prix}</button></div></div></article>`).join('')}</div>
  <section class="syswin taux"><p class="sys-h">◆ SYSTEM · DROP RATES PER CARD</p><ul>${RARETES.map(k => `<li class="r-${k}"><span>${RNOM[k]}</span><i style="width:${Math.max(1, r[k] * 100)}%"></i><b>${(r[k] * 100).toFixed(r[k] < .01 ? 2 : 1)}%</b></li>`).join('')}</ul>
  <p class="meta">Guarantees: an Epic or better within <b>${sp.e - pi.e}</b> packs · a Legendary or better within <b>${sp.l - pi.l}</b> · a Mythic within <b>${sp.m - pi.m}</b>. A guaranteed card is always one you do not own yet, when possible.${S.prestige ? ` New Game+ ${S.prestige}: better Legendary and Mythic odds, shorter guarantees, and shiny holo cards.` : ' New Game+ improves these odds and unlocks holo cards.'}</p></section>`;
}

/* Ouverture animée */
function ouverture(id, n, gratuit) {
  const cp = COMPTOIR.find(p => p.id === id), th = pkTheme(gratuit ? S.tcg.vise : id), pkInfo = th ? { ...th, prix: PRIX.theme } : cp ? { ...cp, type: id === 'x-type' ? document.getElementById('xType')?.value || 'god' : '' } : id === 'std' ? { id: 'std', groupes: [], prix: PRIX.std } : { ...(PG().paquets || []).find(p => p.id === id), prix: PRIX.theme };
  if (!pkInfo) return;
  if (gratuit) { const li = nbGratuits(), b = S.tcg.bonusPack || 0; n = Math.min(n, li + b); if (n < 1) return; const u = Math.min(n, li); if (u) S.tcg.rech = rechDe() + u * RECH; S.tcg.bonusPack = b - (n - u); }
  else if (cp) { if (eclats() < cp.prix) return; n = 1; COL.achat = pkInfo.type; J.eclat -= cp.prix; }
  else { if (J.bourse < pkInfo.prix * n) return; J.bourse -= pkInfo.prix * n; }
  save(); saveJ(); majHud();
  const cartes = []; for (let i = 0; i < n; i++) cartes.push(...ouvrirPaquet(pkInfo));
  cartes.sort((a, b) => RARETES.indexOf(a.c.rarete) - RARETES.indexOf(b.c.rarete)); // des plus communes aux plus rares, tous paquets confondus
  const reste = k => `${k ? `<b>${k}</b> card${k > 1 ? 's' : ''} left to flip` : 'Last card flipped'}<i style="--p:${(cartes.length - k) / cartes.length * 100}%"></i>`;
  const ov = document.createElement('div'); ov.className = 'ouverture'; document.body.append(ov); if (CALME) son('paquet');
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
    const x = cartes[i], ri = RARETES.indexOf(x.c.rarete), final = i === cartes.length - 1 && ri >= 2 && !CALME; // la dernière, la plus rare : sa couleur reste cachée jusqu'au bout
    ov.innerHTML = `<p class="ov-compte" role="status">${reste(cartes.length - i)}</p><div class="ov-carte dos r-${final ? 'common' : x.c.rarete}" role="button" aria-label="Flip the card" tabindex="0"><i class="onde"></i><i class="onde"></i><i class="onde"></i><div class="ov-dos"><img src="img/shop/dos-${MYTHO}.webp" width="400" height="560" alt="Card back"></div></div>
      <p class="ov-aide">${final ? 'The last card is the rarest. Tap it.' : 'Tap the card to flip it'}</p><div class="suite"><button class="btn sec" id="ovEpic">Skip to next Epic+</button><button class="btn sec" id="ovTout">Reveal all</button></div>`;
    const el = ov.querySelector('.ov-carte');
    let vu = false, monte = false;
    el.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); el.onclick(); } };
    el.onclick = () => {
      if (final && !vu && !monte) { // elle tremble et monte de couleur en couleur ; un second appui la retourne tout de suite
        monte = true; let k = 0; const pas = () => { if (vu || !el.isConnected) return; if (k > ri) return el.onclick(); el.className = `ov-carte dos monte r-${RARETES[k]}`; el.style.setProperty('--tr', 1 + k * .7 + 'px'); son('carte', Math.max(0, k - 1)); k++; setTimeout(pas, 380 + k * 90); }; return pas();
      }
      el.classList.remove('monte'); if (!vu) el.className = `ov-carte dos r-${x.c.rarete}`;
      if (!vu) { vu = true; ov.querySelector('.ov-compte').innerHTML = reste(cartes.length - i - 1); el.classList.remove('dos'); el.classList.add('vu'); el.innerHTML = `${x.nouveau ? '<span class="neuf">New</span>' : ''}${carteHTML(x.c, { force: true, holo: x.holo })}<p class="ov-r">${RNOM[x.c.rarete]}${x.holo ? ' · HOLO' : ''}</p><p class="ov-t">${esc(x.c.texte || '')}</p>`; son('carte', Math.max(0, ri - 1)); return; }
      i++; montre();
    };
    ov.querySelector('#ovTout').onclick = fin;
    ov.querySelector('#ovEpic').onclick = () => { const k = cartes.findIndex((y, j) => j > i && RARETES.indexOf(y.c.rarete) >= 3); if (k < 0) return fin(); i = k; montre(); };
  };
  if (CALME) return montre();
  // le paquet se déchire ; la lumière qui s'échappe a la couleur de la meilleure carte
  const im = visuP(th ? 'std' : pkInfo.id);
  ov.innerHTML = `<p class="ov-compte">${n > 1 ? `<b>${n}</b> packs` : esc(pkInfo.nom || 'Standard pack')}</p><button class="ov-paquet r-${cartes[cartes.length - 1].c.rarete}" aria-label="Tear the pack open"><i class="ov-lum"></i><span class="ov-bas">${im}</span><span class="ov-haut">${im}</span></button><p class="ov-aide">Tap the pack to tear it open</p>`;
  const pq = ov.querySelector('.ov-paquet'); pq.focus({ preventScroll: true });
  pq.onclick = () => { if (pq.classList.contains('ouvre')) return; pq.classList.add('ouvre'); son('paquet'); setTimeout(() => { if (ov.isConnected) montre(); }, 850); };
}

const COL = { type: '', q: '', max: 60 };
function vCollection(filtre = '', onglet = 'cartes') {
  const poss = CARTES.filter(c => S.tcg.c[c.id]).length, doubl = Object.values(S.tcg.c).reduce((a, s) => a + s.n, 0);
  const a = id => !!S.tcg.c[id], liste = CARTES.filter(c => (!filtre || c.rarete === filtre) && (!COL.type || c.type === COL.type) && (!COL.q || (COL.q === 'own') === a(c.id)));
  const eq = S.tcg.equipe.map(CARTE).filter(Boolean);
  return `<h1>My collection</h1>
  ${panneauPaquets()}
  <div class="col-stats"><div><b>${poss}/${CARTES.length}</b><span>cards</span></div><div><b>${CARTES.length ? Math.round(poss / CARTES.length * 100) : 0}%</b><span>complete</span></div><div><b>${doubl}</b><span>duplicates</span></div><div>${fmtMon(J.bourse)}<span>${MON().nom}</span></div><div><b>${eclats()} ${jEcl()}</b><span>${ECL().nom}</span></div></div>
  <section class="syswin"><p class="sys-h">◆ SYSTEM · BATTLE DECK (${eq.length}/3)</p><p>${eq.length ? eq.map(c => `<b>${esc(c.nom)}</b> (${bonusTxt(c)})`).join(' · ') : 'Tap a card, then “Add to deck”. Up to 3 cards give their bonus in every boss fight of this mythology.'}</p></section>
  <div class="onglets"><a class="chip simple ${onglet === 'cartes' ? 'on' : ''}" href="#cartes">Cards</a><a class="chip simple ${onglet === 'albums' ? 'on' : ''}" href="#albums">Albums</a><a class="chip simple" href="#boutique">Shop</a><a class="chip simple" href="#etude">Study</a><a class="chip simple" href="#vitrine">Showcase</a><a class="chip simple" href="#toutes">Both mythologies</a>
  </div>${doubl ? `<details class="vend-d"><summary>Sell duplicates</summary>${vendreHTML()}</details>` : ''}
  ${onglet === 'albums' ? `<p>${(PG().sets || []).filter(setFini).length} of ${(PG().sets || []).length} albums complete. The ones closest to the end come first.</p><div class="albums">${(PG().sets || []).map(s => ({ s, k: s.cartes.filter(id => S.tcg.c[id]).length })).sort((x, y) => setFini(x.s) - setFini(y.s) || y.k / y.s.cartes.length - x.k / x.s.cartes.length).map(({ s, k }, n) => { return `<details class="album ${setFini(s) ? 'ok' : ''}" ${n < 2 ? 'open' : ''}><summary><h3>${esc(s.nom)} <small>${k}/${s.cartes.length}</small></h3><span class="barre" aria-hidden="true"><i style="width:${k / s.cartes.length * 100}%"></i></span></summary><p class="meta">Reward: title “${esc(s.titre)}” and ${bonusSet(s)}.</p><div class="tcg-grille">${s.cartes.map(id => CARTE(id)).filter(Boolean).map(c => carteHTML(c)).join('')}</div></details>`; }).join('')}</div>`
    : `<div class="filtres">${['', ...RARETES].map(r => `<a class="chip simple ${filtre === r ? 'on' : ''} ${r ? 'r-' + r : ''}" href="#cartes${r ? '-' + r : ''}">${r ? RNOM[r] : 'All'}</a>`).join('')}</div>
    <div class="filtres">${[['', 'Every kind'], ...Object.entries(CTYPES)].map(([k, n]) => { const t = CARTES.filter(c => !k || c.type === k); return t.length ? `<button class="chip simple ${COL.type === k ? 'on' : ''}" data-col="type" data-v="${k}">${n} <small>${t.filter(c => a(c.id)).length}/${t.length}</small></button>` : ''; }).join('')}</div>
    <div class="filtres">${[['', 'Owned and missing'], ['own', 'Owned'], ['miss', 'Missing']].map(([k, n]) => `<button class="chip simple ${COL.q === k ? 'on' : ''}" data-col="q" data-v="${k}">${n}</button>`).join('')}</div>
    <p class="meta">${liste.length} cards</p><div class="tcg-grille">${liste.slice(0, COL.max).map(c => carteHTML(c)).join('')}</div>${liste.length > COL.max ? `<p class="plus-c"><button class="btn sec" data-col="max" data-v="${COL.max + 120}">Show more cards <small>${liste.length - COL.max} left</small></button></p>` : ''}`}
  <dialog id="carteD"></dialog>`;
}
const pct = v => Math.round(v * 100) + '%';
const BTXT = { dmg: v => `+${pct(v)} damage`, crit: v => `+${pct(v)} critical chance`, temps: v => `+${v} s per question`, xp: v => `+${pct(v)} XP`, monnaie: v => `+${pct(v)} currency`, coeur: v => `+${v} heart`, astuce: v => `+${v} Insight` };
function bonusTxt(c) { const st = ctxM(c.m || MYTHO).S.tcg.c[c.id] || { star: 1 }, v = VAL_CARTE[c.bonus]?.[RARETES.indexOf(c.rarete)] || 0; if (!v) return BTXT[c.bonus] ? 'no bonus at this rarity' : ''; const k = ['temps', 'coeur', 'astuce'].includes(c.bonus) ? v : v * (1 + .2 * (st.star - 1)) * (st.holo ? 1.25 : 1); return BTXT[c.bonus](Math.round(k * 1000) / 1000); }
const bonusSet = s => s.bonus ? `${BTXT[s.bonus.type]?.(s.bonus.val) || ''} in this mythology` : 'one free pack';
function ficheManque(id) {
  const c = CARTE(id), d = document.getElementById('carteD'); if (!c || !d) return; const p = ECHANGE[c.rarete], al = (PG().sets || []).filter(s => s.cartes.includes(id));
  d.innerHTML = `<form method="dialog"><button class="fermer" aria-label="Close">✕</button></form><p class="sur">${RNOM[c.rarete]} · ${CTYPES[c.type]} · #${c.n} · missing</p><h2>${esc(c.nom)}</h2>${al.length ? `<p class="meta">In the album${al.length > 1 ? 's' : ''}: ${al.map(s => esc(s.nom)).join(', ')}.</p>` : ''}
    <p>Find it in a pack, or trade for it now. You have <b>${eclats()} ${jEcl()}</b> ${ECL().nom}.</p><div class="suite"><button class="btn" data-echange="${esc(id)}" ${eclats() < p ? 'disabled' : ''}>Get this card · ${jEcl()} ${p}</button><a class="btn sec" href="#boutique">Shop</a></div>`;
  d.showModal();
}
function ficheCarte(id, dos = false) {
  const c = CARTE(id), st = S.tcg.c[id], d = document.getElementById('carteD'); if (!c || !st || !d) return;
  const eq = S.tcg.equipe.includes(id);
  d.innerHTML = `<form method="dialog"><button class="fermer" aria-label="Close">✕</button></form><div class="fiche-c"><div class="flip-z"><div class="flip"><div class="recto">${carteHTML(c)}</div><div class="dosv">${versoCarte(c)}</div></div><button type="button" class="btn sec" id="flipB"></button></div><div><p class="sur">${RNOM[c.rarete]} · #${c.n} · ${'★'.repeat(st.star)}${st.holo ? ' · Holo' : ''}</p><h2>${esc(c.nom)}</h2>${P(c.id) ? pronHTML(P(c.id)) : ''}<p>${esc(c.texte || '')}</p>${c.source ? `<p class="meta">Source: ${esc(c.source)}</p>` : ''}${legendeCarte(c)}
    <p class="meta">In battle: ${bonusTxt(c)}${c.bonus === 'temps' || c.bonus === 'coeur' || c.bonus === 'astuce' ? '' : ' (+20% per star)'}. Duplicates: ${st.n}.</p>
    <div class="suite"><a class="btn sec" href="#fiche-${esc(id)}">Full page</a><button class="btn" data-equipe="${esc(id)}">${eq ? 'Remove from deck' : 'Add to deck'}</button>
    ${st.star < 5 ? `<button class="btn sec" data-evol="${esc(id)}" ${st.n + (st.s || 0) < 3 ? 'disabled' : ''}>Evolve · ${Math.min(3, st.n + (st.s || 0))}/3</button>` : ''}
    ${st.n ? `<button class="btn sec" data-recyc="${esc(id)}">Sell 1 · +${REVENTE[c.rarete]} ${jEcl()}</button>` : ''}${st.n > 1 ? `<button class="btn sec" data-recyc="${esc(id)}" data-tout="1">Sell all ${st.n} · +${st.n * REVENTE[c.rarete]} ${jEcl()}</button>` : ''}</div>
    ${pansImg(c)}</div></div>`;
  tourner(dos); if (!d.open) d.showModal();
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
  ['explorer', 'Pathfinder', 'Win an Expedition.', () => S.exped?.wins > 0],
  ['depths', 'Into the Depths', 'Clear all three acts of an Expedition.', () => S.exped?.best >= 24],
  ['duelist', 'Duelist', 'Win 5 card duels.', () => S.duel?.v >= 5],
  ['champion', 'Champion Slayer', 'Beat the Champion in a duel.', () => S.duel?.bat?.[2] > 0],
  ['survivor', 'Survivor', 'Reach 25 right answers in Survival.', () => S.survie?.best >= 25],
  ['chronicler', 'Chronicler', 'Put every myth of one mythology in order.', () => D.plus?.suites?.length && D.plus.suites.every(x => S.chrono?.[x.titre])],
  ['explorer5', 'Wayfarer', 'Win 5 Expeditions.', () => S.exped?.wins >= 5],
  ['first-steps', 'First Steps', 'Clear your first lesson.', () => Object.keys(MYTHOS).some(m => nbLecons(m) > 0)],
  ['scholar', 'Scholar', 'Clear 10 lessons in total.', () => Object.keys(MYTHOS).reduce((a, m) => a + nbLecons(m), 0) >= 10],
  ['all-north', 'Keeper of the Eddas', 'Clear every Norse lesson.', () => nbLecons('nordique') >= 24],
  ['all-greek', 'Pupil of the Muses', 'Clear every Greek lesson.', () => nbLecons('grecque') >= 24],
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
  ['lv-250', 'Beyond the Peak', 'Reach level 250.', () => niveau().L >= 250],
  ['lv-500', 'No Level Left', 'Reach level 500.', () => niveau().L >= 500],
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
  SUCCES.forEach(([id, nom, , ok]) => { try { if (!J.succes.includes(id) && ok()) { J.succes.push(id); saveJ(); son('succes'); notif('Achievement unlocked', `${esc(nom)} · +50 XP · +50 ${jMon()}`); gainXP(50); gagnerMonnaie(50, true); } } catch (e) {} });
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
  return `<a class="retour" href="#jeux">← Gates</a><section class="gate-in">${figure(d.b.image || 'perso:' + d.b.perso, 'hero')}<p class="sur">Daily challenge · ${new Date().toLocaleDateString('en-GB')}</p><h1>${esc(d.b.nom)} · rank ${TIERS[d.t]}</h1>${P(d.b.perso) ? pronHTML(P(d.b.perso)) : ''}
  <p class="cri">Modifier: <b>${esc(d.m.nom)}</b>. ${esc(d.m.desc)}</p><p>Reward: ${jMon()} 250, a free card pack and 150 XP. One win per day.</p>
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
function sonSynth(type, r = 0) { // secours quand un fichier son manque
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
  return `<h1>Cards and collections</h1>${panneauPaquets()}<div class="grille">${[['talents', PG().arbre?.nom || 'Talent tree', 'Spend talent points to grow stronger in this mythology.'], ['boutique', 'The shop', 'Card packs, help for the gates, and a merchant to talk to.'], ['cartes', 'My collection', 'Cards, albums and your battle deck.'], ['etude', 'Study', 'Answer questions to give your cards stars.'], ['vitrine', 'My showcase', 'Your nine favourite cards on display.'], ['toutes', 'Both mythologies', 'Norse and Greek cards side by side.'], ['reliques', 'Relic vault', 'Treasures that drop in New Game+.'], ['succes', 'Achievements', `${J.succes.length}/${SUCCES.length} unlocked.`], ['runes', T('Recompenses') || 'Runes', 'Earned by clearing lessons.'], ['echos', 'Echoes', 'Match Norse and Greek figures.'], ['expedition', 'Expedition', 'Take 3 cards on a quiz-powered journey.'], ['fin', 'True ending', S.fin || J.fins[MYTHO] ? 'Read it again, and start New Game+.' : 'Hidden.']].map(([h, t, d]) => `<a class="carte" href="#${h}">${tuile(h)}<div><h3>${esc(t)}</h3><p>${esc(d)}</p></div></a>`).join('')}</div>`;
}

/* Clics propres à la progression */
app.addEventListener('click', e => {
  const t = e.target.closest('[data-talent]'); if (t) return acheterNoeud(t.dataset.talent);
  const p = e.target.closest('[data-pont]'); if (p) return acheterPont(p.dataset.pont);
  const co = e.target.closest('[data-col]'); if (co) { const y = scrollY; COL.max = 60; COL[co.dataset.col] = co.dataset.col === 'max' ? +co.dataset.v : co.dataset.v; route(); scrollTo(0, y); return; }
  const o = e.target.closest('[data-ouvrir]'); if (o && !o.disabled) return ouverture(o.dataset.ouvrir, +o.dataset.n || 1, !!o.dataset.gratuit);
  const c = e.target.closest('[data-carte]'); if (c && !c.closest('.ouverture') && !c.closest('dialog')) return ficheCarte(c.dataset.carte);
  const q = e.target.closest('[data-equipe]'); if (q) { const id = q.dataset.equipe, i = S.tcg.equipe.indexOf(id); if (i >= 0) S.tcg.equipe.splice(i, 1); else { if (S.tcg.equipe.length >= 3) S.tcg.equipe.shift(); S.tcg.equipe.push(id); } save(); document.getElementById('carteD')?.close(); return route(); }
  const v = e.target.closest('[data-evol]'); if (v && !v.disabled) { evoluer(v.dataset.evol); document.getElementById('carteD')?.close(); return route(); }
  const r = e.target.closest('[data-recyc]'); if (r) { gagnerEclats(recycler(r.dataset.recyc, !!r.dataset.tout)); document.getElementById('carteD')?.close(); return route(); }
  const mq = e.target.closest('[data-manque]'); if (mq) return ficheManque(mq.dataset.manque);
  const ec = e.target.closest('[data-echange]'); if (ec && !ec.disabled) { const y = scrollY; echanger(ec.dataset.echange); document.getElementById('carteD')?.close(); route(); return scrollTo(0, y); }
  const ve = e.target.closest('[data-vendre]'); if (ve && !ve.disabled) { const tout = ve.dataset.vendre === 'tout'; if (tout && !confirm('Sell every duplicate? You will have to find new copies to evolve your cards.')) return; const y = scrollY; vendreLot(tout); route(); return scrollTo(0, y); }
  if (e.target.id === 'prestige') return prestige();
  if (e.target.id === 'defiGo') { const d = defiDuJour(); return combat(d.b, d.t, d.m); }
});

/* Bouton son */

/* ---------- Mode hors ligne ---------- */
// Les données sont gardées par le service worker ; ce panneau garde aussi les images, d'un coup.
const HL = { liste: null, en_cours: false };
const mo = o => (o / 1e6).toFixed(0) + ' MB';
async function listeHL() { return HL.liste ||= await (await fetch('data/hors-ligne.json', { cache: 'no-store' })).json(); }
function panneauHorsLigne() {
  if (!('caches' in window)) return '<p class="meta">This browser cannot keep files offline.</p>';
  setTimeout(etatHL, 0);
  return `<p class="meta">Lessons, stories, cards and gates already work without internet once the app has been opened once. Download the pictures too:</p>
    <p class="hl-btns"><button class="btn sec" data-hl="petites">Light pictures and sounds</button> <button class="btn sec" data-hl="tout">All pictures, full quality</button></p>
    <progress id="hl-barre" max="1" value="0" hidden></progress><p class="meta" id="hl-etat">Checking…</p>
    <p class="meta">Videos always need internet. Tip: “Add to Home screen” in your browser menu installs the app.</p>`;
}
async function etatHL() {
  const el = document.getElementById('hl-etat'); if (!el || HL.en_cours) return;
  try {
    const l = await listeHL(), c = await caches.open('mimir-img');
    const deja = new Set((await c.keys()).map(r => new URL(r.url).pathname.replace(/^.*?\/(img|son)\//, '$1/')));
    const n = t => l[t].filter(([p]) => deja.has(p)).length;
    const btn = (t, txt, s) => { const b = document.querySelector(`[data-hl="${t}"]`); if (b) b.textContent = `${txt} · ${mo(s)}`; };
    const reste = t => l[t].filter(([p]) => !deja.has(p)).reduce((a, [, s]) => a + s, 0);
    btn('petites', 'Light pictures and sounds', reste('petites')); btn('tout', 'All pictures, full quality', reste('petites') + reste('grandes'));
    const cr = document.getElementById('hl-court'); if (cr) cr.textContent = n('petites') >= l.petites.length ? 'Ready' : 'Pictures not saved';
    el.textContent = `Saved on this device: ${n('petites')}/${l.petites.length} light pictures, ${n('grandes')}/${l.grandes.length} full pictures.`;
  } catch (e) { el.textContent = 'Connect to the internet once to prepare offline mode.'; }
}
async function telechargerHL(mode) {
  if (HL.en_cours) return; HL.en_cours = true;
  const el = document.getElementById('hl-etat'), barre = document.getElementById('hl-barre');
  try {
    navigator.storage?.persist?.(); // demande au navigateur de ne pas effacer ces fichiers
    const l = await listeHL(), c = await caches.open('mimir-img');
    const deja = new Set((await c.keys()).map(r => new URL(r.url).pathname.replace(/^.*?\/(img|son)\//, '$1/')));
    const a_faire = (mode === 'tout' ? [...l.petites, ...l.grandes] : l.petites).filter(([p]) => !deja.has(p));
    const total = a_faire.reduce((a, [, s]) => a + s, 0) || 1; let fait = 0, err = 0, i = 0;
    if (barre) barre.hidden = false;
    const ouvrier = async () => { while (i < a_faire.length) { const [p, s] = a_faire[i++]; try { await c.add(p); } catch (e) { err++; } fait += s; if (barre) barre.value = fait / total; if (el) el.textContent = `Downloading… ${mo(fait)} / ${mo(total)}`; } };
    await Promise.all([1, 2, 3, 4].map(ouvrier));
    toast(err ? `Done, but ${err} picture${err > 1 ? 's' : ''} failed. Try again with a better connection.` : 'Pictures saved: the app now works offline.');
  } catch (e) { toast('Download stopped: check your internet connection.'); }
  HL.en_cours = false; if (barre) barre.hidden = true; etatHL();
}
app.addEventListener('click', e => { const b = e.target.closest('[data-hl]'); if (b) telechargerHL(b.dataset.hl); });

/* ---------- Expédition : mini-jeu de cartes en solo ---------- */
// 3 cartes de ta collection avancent sur un chemin de 8 étapes. Chaque bonne réponse fait frapper la carte active,
// chaque erreur la fait frapper par l'ennemi. Récompenses pleines pour 2 expéditions par jour, puis réduites.
S.exped ??= { run: null, best: 0, wins: 0, jour: 0, n: 0, packJour: 0 };
const RSTAT = { common: [22, 4], uncommon: [25, 4], rare: [28, 5], epic: [34, 6], legendary: [42, 8], mythic: [52, 10] };
const CAPA = { dmg: ['Might', '+30% damage'], crit: ['Fury', '25% chance of a double hit'], temps: ['Endurance', 'takes 30% less damage'], coeur: ['Resilience', 'heals 3 HP on each right answer'], astuce: ['Cunning', 'dodges the first hit of each fight'], monnaie: ['Fortune', '+25% coins from the expedition'], xp: ['Wisdom', 'heals the whole party 5 HP after each victory'] };
const icoNoeud = k => `<img class="px-ic" src="img/boss/n-${k}.webp" width="128" height="128" alt="">`;
const NOEUD_X = { fight: [icoNoeud('fight'), 'Fight'], elite: [icoNoeud('elite'), 'Elite'], rest: [icoNoeud('rest'), 'Rest'], treasure: [icoNoeud('treasure'), 'Treasure'], boss: [icoNoeud('boss'), 'Boss'], event: [icoNoeud('event'), 'Encounter'] };
// Seuls les vrais adversaires des dieux et des héros servent d'ennemis (pas Pégase, Audhumla ou Ratatosk).
const ENNEMIS = {
  nordique: ['ymir', 'fenrir', 'jormungand', 'surt', 'thjazi', 'thrym', 'utgarda-loki', 'nidhogg', 'garm', 'skoll-hati', 'fafnir', 'glam', 'mokkurkalfi', 'hafgufa', 'lyngbakr', 'mara'],
  grecque: ['typhon', 'python', 'hydra', 'polyphemus', 'cerberus', 'medusa', 'minotaur', 'scylla-charybdis', 'sphinx', 'chimera', 'talos', 'harpies', 'calydonian-boar', 'antaeus', 'ladon', 'laestrygonians', 'trojan-sea-monster', 'otus-ephialtes']
};
const ETAPES = 8, ACTES = 3;
// Objets trouvés pendant une partie : 8 effets communs, avec un objet propre à chaque mythologie.
const EFFETS = { atk: '+15% damage', garde: 'enemies hit 15% less hard', temps: '+5 seconds per question', or: '+20% coins', soin: 'heals the party 3 HP after each victory', vie: 'brings one fallen card back, once', combo: 'your combo starts at 2', crit: '+10% chance of a double hit' };
const OBJETS = {
  nordique: { atk: ['Megingjord', 'Thor’s belt, which doubles his strength'], garde: ['Ribbon of Gleipnir', 'the ribbon that holds Fenrir'], temps: ['Draught of Mimir', 'a sip from the well of wisdom'], or: ['Draupnir', 'the ring that drips eight new rings'], soin: ['Bones of Thor’s goats', 'eaten at night, alive again in the morning'], vie: ['Apple of Idunn', 'the fruit that keeps the gods young'], combo: ['Gjallarhorn', 'the horn heard in every world'], crit: ['Rune of Gungnir', 'a rune from the spear of Odin'] },
  grecque: { atk: ['Club of Heracles', 'the weapon of the twelve labours'], garde: ['Hide of the Nemean lion', 'no blade can cut it'], temps: ['Sandals of Hermes', 'the winged sandals of the messenger'], or: ['Golden Fleece', 'the prize of the Argonauts'], soin: ['Ambrosia', 'the food of the gods'], vie: ['Remedy of Asclepius', 'the healer who could raise the dead'], combo: ['Lyre of Orpheus', 'even the rocks listen'], crit: ['Arrow of Apollo', 'the god who strikes from afar'] }
};
// Rencontres : [titre, texte, [choix, effets, suite], …]. Effets : pv±%, or±, objet, xp, q (question), a|b (une chance sur deux).
const RENCONTRES = {
  nordique: [
    ['The hall of Vafthrudnir', 'The wisest of the giants looks down at you. “Nobody leaves my hall alive, unless they know more than I do.”', ['Answer his question', 'q'], ['Leave quietly', 'pv-5', 'You run through the snow, and lose some strength.']],
    ['The dwarves’ forge', 'Sparks fly inside the rock. A dwarf looks up: “Good work has a price.”', ['Pay 15 coins', 'or-15 objet', 'The dwarf hands you his work.'], ['Work the bellows all night', 'pv-15 objet', 'Your arms burn, but the dwarf keeps his word.']],
    ['The ferryman Harbard', 'Across the water, a ferryman refuses to take you and starts to mock you.', ['Trade insults with him', 'or+20|pv-15', ['He laughs and throws you a purse.', 'He wins, and you wade across the cold water.']], ['Walk around the fjord', 'pv-5 or+8', 'A long road, but you find a few coins on it.']],
    ['The one-eyed traveller', 'An old man in a wide hat is warming his hands at your fire.', ['Share your meal', 'pv+30', 'He tells stories until dawn. Everyone feels better.'], ['Ask him for a gift', 'objet|pv-15', ['He smiles and leaves something behind.', 'His single eye goes cold. You sleep badly.']]],
    ['Ratatosk', 'The squirrel of Yggdrasil has an insult to deliver, and too much to carry.', ['Listen to his gossip', 'xp', 'He never stops talking. You learn a lot.'], ['Carry part of the load', 'or+15', 'He pays you, and rushes up the trunk.']]
  ],
  grecque: [
    ['The cave of Chiron', 'The wise centaur has taught Achilles and Jason. He looks at you closely. “Show me what you know.”', ['Answer his question', 'q'], ['Rest in his cave', 'pv+20', 'His herbs close your wounds.']],
    ['The beggar at the door', 'A tired stranger asks for food. Strangers are under the protection of Zeus.', ['Share everything you have', 'pv-10 objet', 'The beggar was a god in disguise, and thanks you.'], ['Keep your food', 'pv+10', 'You eat well, but the stranger’s look stays with you.']],
    ['The Lotus-eaters', 'Gentle people offer you a sweet fruit. Your companions already want to stay.', ['Eat the lotus', 'pv+40 or-20', 'You feel wonderful, and forget your purse.'], ['Drag everyone back to the ship', 'or+12', 'They weep, but you leave with everything you own.']],
    ['The crossroads of Hecate', 'Three roads meet in the dark. Dogs bark far away.', ['Follow the torches', 'objet|pv-20', ['At the end of the path, an offering waits for you.', 'The torches go out, and something bites.']], ['Wait for daylight', 'pv+10', 'You sleep a little.']],
    ['The oracle of Delphi', 'The priestess breathes in the vapours. “Ask.”', ['Offer 15 coins', 'or-15 objet', 'Her answer leads you to a hidden treasure.'], ['Listen to the others’ questions', 'xp', 'You leave wiser than you came.']]
  ]
};
const ob = k => (runX()?.objets || []).filter(x => x === k).length;
const nivC = id => Math.min(10, Math.floor(Math.sqrt((S.tcg.c[id]?.xp || 0) / 5)));
const forceX = r => r.etape + 1 + 5 * ((r.acte || 1) - 1);
function combattant(id) {
  const c = CARTE(id), st = S.tcg.c[id], k = (1 + .2 * ((st?.star || 1) - 1)) * (st?.holo ? 1.15 : 1) * (1 + .03 * nivC(id)), [h, a] = RSTAT[c.rarete];
  return { id, hp: Math.round(h * k), max: Math.round(h * k), atk: Math.round(a * k), cap: c.bonus in CAPA ? c.bonus : 'xp' };
}
function carteX() { // la carte du chemin : 7 étapes à 2 choix, puis le boss
  const tire = () => { const x = Math.random(); return x < .4 ? 'fight' : x < .53 ? 'elite' : x < .69 ? 'rest' : x < .83 ? 'treasure' : 'event'; };
  const m = []; for (let i = 0; i < ETAPES - 1; i++) { let a = i === 0 ? 'fight' : tire(), b = tire(); if (i === 0) b = 'fight'; else while (b === a) b = tire(); m.push([a, b]); }
  m.push(['boss']); return m;
}
function ennemi(type, etape, atkMoy) {
  const pool = CARTES.filter(c => (ENNEMIS[MYTHO] || []).includes(c.id)), forts = pool.filter(c => ['legendary', 'mythic', 'epic'].includes(c.rarete));
  const liste = type === 'boss' ? (forts.length ? forts : pool) : type === 'elite' ? pool.filter(c => c.rarete !== 'common') : pool;
  const c = (liste.length ? liste : CARTES)[Math.floor(Math.random() * (liste.length || CARTES.length))];
  // Les PV suivent à moitié la force de l'équipe : de bonnes cartes aident, mais les réponses justes restent la clé
  // (simulation dans docs/EQUILIBRAGE.md).
  const p = 1 + .25 * S.prestige, coups = { fight: 3, elite: 4.5, boss: 7 }[type], ma = { fight: 1, elite: 1.3, boss: 1.5 }[type];
  const hp = Math.round(1.3 * coups * (.5 * atkMoy + 3) * (1 + .05 * etape) * p);
  return { id: c.id, hp, max: hp, atk: Math.round((3 + .7 * etape) * ma * p) };
}
const runX = () => S.exped.run;
const vivants = r => r.equipe.filter(f => f.hp > 0);
function vExpedition() {
  const mes = Object.keys(S.tcg.c).filter(id => CARTE(id) && !['place', 'event', 'spell', 'object'].includes(CARTE(id).type)); // seuls les êtres vivants partent en expédition
  const r = runX();
  if (r?.combat && !vivants(r).length) { r.combat = null; save(); } // appli fermée juste après la chute
  if (r?.combat) return `<div id="xp-zone"></div>`;
  if (r) return vCheminX(r);
  if (mes.length < 3) return `<h1>Expedition</h1><section class="syswin"><p class="sys-h">◆ SYSTEM · LOCKED</p><p>You need at least 3 cards of living beings (gods, heroes, giants, creatures…). Open packs in the <a href="#boutique">card shop</a>.</p></section>`;
  const deck = S.tcg.equipe.filter(id => mes.includes(id)), choix = S.exped.choix?.filter(id => mes.includes(id)) || deck;
  S.exped.choix = choix.slice(0, 3);
  const plein = S.exped.jour !== jourN() || S.exped.n < 2;
  const tri = mes.map(CARTE).sort((a, b) => RARETES.indexOf(b.rarete) - RARETES.indexOf(a.rarete) || (S.tcg.c[b.id].star - S.tcg.c[a.id].star));
  return `<h1>Expedition</h1><p>Take 3 cards on a journey of 1 to 3 acts. Answer right and your active card strikes; answer wrong and the enemy strikes back. After each boss, go home with everything, or go deeper and risk half of it.</p>
    <section class="syswin"><p class="sys-h">◆ SYSTEM · EXPEDITION</p><p>Best: ${S.exped.best > ETAPES ? `act ${Math.ceil(S.exped.best / ETAPES)}, step ${(S.exped.best - 1) % ETAPES + 1}` : `step ${S.exped.best}`} · Victories ${S.exped.wins}${S.prestige ? ` · New Game+ ${S.prestige}: stronger enemies, bigger rewards` : ''}</p>
    <p class="meta">${plein ? `Full rewards today: ${S.exped.jour === jourN() ? 2 - S.exped.n : 2} expedition(s) left. The first boss win of the day also gives a free pack.` : 'Full rewards are used up for today: you still earn 25% of the coins.'}</p></section>
    <h2>Your party <small class="meta">${S.exped.choix.length}/3</small></h2>
    <div class="xp-equipe">${S.exped.choix.map(id => { const f = combattant(id); return `<div class="xp-f">${carteHTML(CARTE(id))}<p><b>${f.hp}</b> HP · <b>${f.atk}</b> ATK<br>Level ${nivC(id)}<br><small>${CAPA[f.cap][0]}: ${CAPA[f.cap][1]}</small></p></div>`; }).join('') || '<p class="meta">Pick 3 cards below.</p>'}</div>
    <p><button class="btn" id="xpGo" ${S.exped.choix.length === 3 ? '' : 'disabled'}>Set out</button></p>
    <h2>Choose your cards</h2><div class="tcg-grille xp-choix">${tri.map(c => `<div class="xp-pick ${S.exped.choix.includes(c.id) ? 'on' : ''}" data-xpick="${esc(c.id)}">${carteHTML(c).replace('data-carte=', 'data-x=')}</div>`).join('')}</div>`;
}
function vCheminX(r) {
  if (!vivants(r).length || r.rentre) return finX(r);
  if (r.offre) return offreX(r);
  if (r.event) return eventX(r);
  if (r.etape >= ETAPES) return (r.acte || 1) >= ACTES ? finX(r) : acteX(r);
  const ligne = r.carte.map((opts, i) => `<li class="${i < r.etape ? 'passe' : i === r.etape ? 'ici' : ''}">${opts.map(t => `<span class="${r.pris[i] === t ? 'pris' : ''}">${NOEUD_X[t][0]}</span>`).join('')}</li>`).join('');
  return `<h1>Act ${r.acte || 1} · step ${r.etape + 1}/${ETAPES}</h1><ol class="xp-chemin">${ligne}</ol>${partieX(r)}${sacX(r)}
    <h2>Where next?</h2><div class="grille">${r.carte[r.etape].map(t => `<button class="carte xp-node" data-xnode="${t}"><div><h3>${NOEUD_X[t][0]} ${NOEUD_X[t][1]}</h3><p>${{ fight: 'A monster blocks the way. +8 coins.', elite: 'A dangerous foe. +20 coins and an item.', event: 'You never know who you will meet.', rest: 'Heal every card 40% of its HP.', treasure: 'Pick an item.', boss: 'The end of the act. +50 coins and an item.' }[t]}</p></div></button>`).join('')}</div>
    <p class="meta">Coins so far: ${r.gain} ${jMon()} · <button class="lien-btn" id="xpStop">Give up (keep half)</button></p>`;
}
const partieX = r => `<div class="xp-equipe petit">${r.equipe.map((f, i) => `<button class="xp-f ${f.hp <= 0 ? 'ko' : ''} ${r.actif === i ? 'actif' : ''}" data-xactif="${i}" ${f.hp <= 0 ? 'disabled' : ''}><span class="xp-mini">${artCarte(CARTE(f.id))}</span><b>${esc(CARTE(f.id).nom)}</b><span class="hp"><i style="width:${Math.max(0, f.hp) / f.max * 100}%"></i></span><small>${Math.max(0, f.hp)}/${f.max} · ${CAPA[f.cap][0]}</small></button>`).join('')}</div>`;
const sacX = r => r.objets?.length ? `<p class="xp-sac">${[...new Set(r.objets)].map(k => `<span title="${esc(OBJETS[MYTHO][k][1])}"><b>${esc(OBJETS[MYTHO][k][0])}${ob(k) > 1 ? ' ×' + ob(k) : ''}</b> ${EFFETS[k]}</span>`).join('')}</p>` : '';
const tireObjets = () => shuffle(Object.keys(EFFETS)).slice(0, 3);
function offreX(r) { return `<h1>Choose an item</h1><p>It stays with you until the end of this expedition.</p><div class="grille">${r.offre.map(k => `<button class="carte xp-node" data-xobj="${k}"><div><h3>${esc(OBJETS[MYTHO][k][0])}</h3><p>${esc(OBJETS[MYTHO][k][1])}</p><p><b>${EFFETS[k]}</b></p></div></button>`).join('')}</div>${partieX(r)}${sacX(r)}`; }
function acteX(r) { const a = r.acte || 1; return `<h1>Act ${a} cleared</h1><section class="syswin"><p class="sys-h">◆ SYSTEM · A CHOICE</p><p>You carry <b>${r.gain}</b> ${jMon()}. Go home now and keep everything, or go deeper: fallen cards come back with 40% of their HP, the others heal 50%, but the enemies are stronger. If you fall, you lose half.</p><p class="hl-btns"><button class="btn" id="xpPlus">Go to act ${a + 1}</button><button class="btn sec" id="xpHome">Go home</button></p></section>${partieX(r)}${sacX(r)}`; }
function eventX(r) {
  const ev = RENCONTRES[MYTHO][r.event.i], q = r.event.q !== undefined && toutesQ()[r.event.q];
  const bas = r.event.txt ? `<p class="xp-res">${esc(r.event.txt)}</p><button class="btn" id="xpSuite">Continue</button>` : q ? `<p class="q">${inl(q.q)}</p><div class="choix">${r.event.ord.map(j => `<button data-xq="${j}">${esc(q.choix[j])}</button>`).join('')}</div>` : `<div class="choix">${ev.slice(2).map((c, i) => `<button data-xev="${i}" ${/or-(\d+)/.test(c[1]) && r.gain < +c[1].match(/or-(\d+)/)[1] ? 'disabled' : ''}>${esc(c[0])}<small>${descX(c[1])}</small></button>`).join('')}</div>`;
  return `<h1>${esc(ev[0])}</h1><p class="accroche">${esc(ev[1])}</p>${bas}${partieX(r)}<p class="meta">Coins so far: ${r.gain} ${jMon()}</p>`;
}
const descX = c => c === 'q' ? 'Right: an item. Wrong: −20% HP.' : c.split('|').map(o => o.split(' ').map(x => x === 'objet' ? 'an item' : x === 'xp' ? '+25 XP' : x.startsWith('pv') ? `${x.slice(2)}% HP` : `${x.slice(2)} coins`).join(' and ')).join(', or ') + (c.includes('|') ? ' (even odds)' : '');
function effetX(r, c) {
  c.split(' ').forEach(x => {
    if (x === 'objet') r.offre = tireObjets(); else if (x === 'xp') gainXP(25);
    else if (x.startsWith('or')) r.gain = Math.max(0, r.gain + +x.slice(2));
    else { const k = +x.slice(2) / 100; r.equipe.forEach(f => { if (f.hp > 0) f.hp = Math.max(1, Math.min(f.max, f.hp + Math.round(f.max * k))); }); }
  });
}
function partirX() {
  if (S.exped.jour !== jourN()) { S.exped.jour = jourN(); S.exped.n = 0; }
  S.exped.n++;
  S.exped.run = { equipe: S.exped.choix.map(combattant), carte: carteX(), etape: 0, pris: [], gain: 0, actif: 0, acte: 1, objets: [], plein: S.exped.n <= 2, combat: null };
  save(); route();
}
function noeudX(t) {
  const r = runX(); r.pris[r.etape] = t;
  if (t === 'rest') { r.equipe.forEach(f => { if (f.hp > 0) f.hp = Math.min(f.max, f.hp + Math.round(f.max * .4)); }); toast('Your party rests by the fire.'); r.etape++; son('clic'); }
  else if (t === 'treasure') { r.offre = tireObjets(); r.etape++; son('carte', 2); }
  else if (t === 'event') { r.event = { i: Math.floor(Math.random() * RENCONTRES[MYTHO].length) }; r.etape++; son('clic'); }
  else { r.combat = { type: t, e: ennemi(t, forceX(r), r.equipe.reduce((a, f) => a + f.atk, 0) / 3), combo: ob('combo') ? 1 : 0, esquive: true }; }
  save(); route();
}
function combatX() {
  const r = runX(), C = r.combat, zone = document.getElementById('xp-zone'); if (!zone || !C) return;
  if (C.type === 'boss' && !C.vu) { C.vu = true; const n = CARTE(C.e.id); return entreeBoss(n.nom, 'Expedition · Guardian of the act', scene(n.id) || artCarte(n), combatX); }
  let pool = D.lecons.filter(l => S.lecons?.[l.id]?.fini).flatMap(l => l.quiz || []);
  if (pool.length < 12) pool = D.lecons.flatMap(l => l.quiz || []);
  if (S.prestige > 0) pool = pool.concat(shuffle(questionsMaitre()).slice(0, Math.round(pool.length * .3)));
  const q = shuffle(pool)[0], ord = shuffle(q.choix.map((_, j) => j)), temps = 15 + 5 * ob('temps'), e = C.e, ce = CARTE(e.id);
  if (r.equipe[r.actif]?.hp <= 0) r.actif = r.equipe.findIndex(f => f.hp > 0);
  zone.innerHTML = `<h1>${NOEUD_X[C.type][0]} ${NOEUD_X[C.type][1]} · step ${r.etape + 1}/${ETAPES}</h1>
    <div class="arene"><div class="boss-hp"><span>${esc(ce.nom)}</span><div class="hp"><i style="width:${Math.max(0, e.hp) / e.max * 100}%"></i></div><small>${Math.max(0, e.hp)}/${e.max} · ATK ${e.atk}</small></div>
    ${cadreBoss(e.id, artCarte(ce))}${partieX(r)}
    <div class="joueur">${C.combo > 1 ? `<span class="combo">Combo ×${C.combo}</span>` : ''}<span class="chrono"><i id="chr"></i></span></div>
    <p class="q">${inl(q.q)}</p><div class="choix">${ord.map(j => `<button data-k="${j}">${esc(q.choix[j])}</button>`).join('')}</div><div id="cbMsg"></div></div>`;
  const chr = document.getElementById('chr'); chr.style.transition = 'none'; chr.style.width = '100%';
  requestAnimationFrame(() => requestAnimationFrame(() => { chr.style.transition = `width ${temps}s linear`; chr.style.width = '0%'; }));
  let fait = false; const timer = setTimeout(() => repond(null), temps * 1000);
  zone.onclick = ev => {
    const a = ev.target.closest('[data-xactif]'); if (a && !fait) { r.actif = +a.dataset.xactif; zone.querySelectorAll('[data-xactif]').forEach(x => x.classList.toggle('actif', x === a)); save(); return; }
    const bt = ev.target.closest('.choix button'); if (bt && !bt.disabled) repond(+bt.dataset.k);
  };
  function repond(k) {
    if (fait || !document.body.contains(zone)) return; fait = true; clearTimeout(timer);
    zone.querySelectorAll('.choix button').forEach(x => { x.disabled = true; if (+x.dataset.k === q.bonne) x.classList.add('bon'); else if (+x.dataset.k === k) x.classList.add('faux'); });
    const f = r.equipe[r.actif], msg = document.getElementById('cbMsg'); let txt;
    noteRep(q, k === q.bonne);
    if (k === q.bonne) {
      C.combo++; J.total.bonnes++; evt('bonnes');
      const crit = Math.random() < (f.cap === 'crit' ? .25 : 0) + .1 * ob('crit');
      const dmg = Math.round(f.atk * Math.min(2, 1 + .15 * (C.combo - 1)) * (f.cap === 'dmg' ? 1.3 : 1) * (1 + .15 * ob('atk')) * (crit ? 2 : 1));
      e.hp -= dmg; if (f.cap === 'coeur') f.hp = Math.min(f.max, f.hp + 3);
      txt = `${esc(CARTE(f.id).nom)} strikes for <b>${dmg}</b>${crit ? ' · double hit!' : ''}`; son('hit');
    } else {
      C.combo = ob('combo') ? 1 : 0;
      if (f.cap === 'astuce' && C.esquive) { C.esquive = false; txt = `${esc(CARTE(f.id).nom)} dodges the blow.`; }
      else { const d = Math.round(e.atk * (f.cap === 'temps' ? .7 : 1) * Math.pow(.85, ob('garde'))); f.hp -= d; txt = `${esc(ce.nom)} hits ${esc(CARTE(f.id).nom)} for <b>${d}</b>${f.hp <= 0 ? ' · knocked out!' : ''}`; if (f.hp <= 0 && ob('vie')) { r.objets.splice(r.objets.indexOf('vie'), 1); f.hp = Math.round(f.max * .4); txt += ` ${esc(OBJETS[MYTHO].vie[0])} brings the card back!`; } }
      son('faux');
    }
    if (msg) msg.innerHTML = `<p class="${k === q.bonne ? 'ok' : 'ko'}">${txt}</p>${k === q.bonne || !q.explication ? '' : `<p class="meta">${inl(q.explication)}</p>`}`;
    save();
    setTimeout(() => {
      if (e.hp <= 0) {
        const g = { fight: 8, elite: 20, boss: 50 }[C.type]; r.gain += g; r.combat = null; r.etape++; if (C.type !== 'fight') r.offre = tireObjets();
        r.equipe.forEach(x => { if (x.hp > 0) { const st = S.tcg.c[x.id], av = nivC(x.id); if (!st) return; st.xp = (st.xp || 0) + { fight: 1, elite: 3, boss: 8 }[C.type]; if (nivC(x.id) > av) notif('Card level up', `${esc(CARTE(x.id).nom)} reaches level ${nivC(x.id)}: +3% HP and attack in expeditions`); if (ob('soin')) x.hp = Math.min(x.max, x.hp + 3 * ob('soin')); } });
        if (r.equipe.some(x => x.hp > 0 && x.cap === 'xp')) r.equipe.forEach(x => { if (x.hp > 0) x.hp = Math.min(x.max, x.hp + 5); });
        gainXP(C.type === 'boss' ? 40 : C.type === 'elite' ? 20 : 10, 'Expedition'); toast(`${esc(ce.nom)} is defeated · +${g} ${jMon()}`); if (C.type === 'boss') triomphe({ nom: ce.nom, sous: 'Expedition · Guardian of the act', img: artCarte(ce), butin: [[40, 'XP'], [g, MON().nom || 'coins']] }); else son('victoire');
      } else if (!vivants(r).length) { r.combat = null; finBoss(); son('defaite'); }
      save(); route();
    }, k === q.bonne ? 900 : 1700);
  }
}
function finX(r) {
  const acte = r.acte || 1, gagne = r.rentre || r.etape >= ETAPES, fortune = r.equipe.filter(f => f.cap === 'monnaie').length * .25;
  let g = Math.round(r.gain * (gagne ? 1 : .5) * (1 + fortune + .2 * ob('or')) * (1 + .25 * S.prestige) * (r.plein ? 1 : .25));
  let pack = false;
  if ((gagne || acte > 1) && r.plein && S.exped.packJour !== jourN()) { S.exped.packJour = jourN(); S.tcg.bonusPack = (S.tcg.bonusPack || 0) + 1; pack = true; }
  S.exped.best = Math.max(S.exped.best, (acte - 1) * ETAPES + r.etape); if (gagne) S.exped.wins++;
  S.exped.run = null; save();
  const reel = g ? gagnerMonnaie(g, true) : 0; verifSucces();
  return `<h1>Expedition ${gagne ? 'complete' : 'over'}</h1><section class="syswin"><p class="sys-h">◆ SYSTEM · ${gagne ? 'VICTORY' : 'DEFEAT'}</p>
    <p>${gagne ? (acte >= ACTES ? 'Your party cleared all three acts.' : `Your party comes home after act ${acte}.`) : `Your party fell in act ${acte}, step ${Math.min(ETAPES, r.etape + 1)}. You keep half of the coins.`}</p>
    <p class="big">+${reel} ${jMon()}${pack ? ' · +1 free pack' : ''}</p>${r.plein ? '' : '<p class="meta">Reduced rewards: you already did 2 expeditions today.</p>'}
    <p><a class="btn" href="#expedition">Again</a> ${pack ? '<a class="btn sec" href="#boutique">Open the pack</a>' : ''}</p></section>`;
}
app.addEventListener('click', e => {
  const p = e.target.closest('[data-xpick]'); if (p) { const id = p.dataset.xpick, c = S.exped.choix, i = c.indexOf(id); if (i >= 0) c.splice(i, 1); else { if (c.length >= 3) c.shift(); c.push(id); } save(); return route(); }
  if (e.target.id === 'xpGo') return partirX();
  const n = e.target.closest('[data-xnode]'); if (n) return noeudX(n.dataset.xnode);
  const a = e.target.closest('[data-xactif]'); if (a && !runX()?.combat) { runX().actif = +a.dataset.xactif; save(); return route(); }
  const o = e.target.closest('[data-xobj]'), v = e.target.closest('[data-xev]'), z = e.target.closest('[data-xq]'), R = runX();
  if (o && R?.offre) { R.objets.push(o.dataset.xobj); R.offre = null; son('carte', 2); save(); return route(); }
  if (v && R?.event && !v.disabled) {
    const c = RENCONTRES[MYTHO][R.event.i][2 + +v.dataset.xev];
    if (c[1] === 'q') { const t = toutesQ(), q = shuffle(poolQ())[0]; R.event.q = t.indexOf(q); R.event.ord = shuffle(q.choix.map((_, j) => j)); }
    else { const op = c[1].split('|'), n = op.length > 1 && Math.random() < .5 ? 1 : 0; effetX(R, op[n]); R.event.txt = Array.isArray(c[2]) ? c[2][n] : c[2]; }
    save(); return route();
  }
  if (z && R?.event?.q !== undefined) { const q = toutesQ()[R.event.q], ok = +z.dataset.xq === q.bonne; noteRep(q, ok); if (ok) { J.total.bonnes++; evt('bonnes'); } effetX(R, ok ? 'objet' : 'pv-20'); R.event.txt = ok ? 'Correct. Your knowledge earns you a gift.' : `Wrong: the answer was “${q.choix[q.bonne]}”.`; delete R.event.q; son(ok ? 'hit' : 'faux'); save(); return route(); }
  if (e.target.id === 'xpSuite' && R) { R.event = null; save(); return route(); }
  if (e.target.id === 'xpHome' && R) { R.rentre = true; save(); return route(); }
  if (e.target.id === 'xpPlus' && R) { R.acte = (R.acte || 1) + 1; R.etape = 0; R.pris = []; R.carte = carteX(); R.equipe.forEach(f => { f.hp = f.hp > 0 ? Math.min(f.max, f.hp + Math.round(f.max * .5)) : Math.round(f.max * .4); }); save(); return route(); }
  if (e.target.id === 'xpStop' && confirm('Give up this expedition? You keep half of the coins.')) { const r = runX(); r.equipe.forEach(f => f.hp = 0); save(); return route(); }
});
