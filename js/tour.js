/* ---------- Tour infinie et grandes quêtes ---------- */
S.tour ??= { max: 0, run: null }; J.paliers ??= {}; S.paliers ??= {};
const TOUR = {
  nordique: { nom: 'The Endless Ash', sous: 'Climb Yggdrasil, branch after branch. Nobody has ever seen the top.', etage: 'Branch', repos: 'You rest where the four stags graze. Choose a gift.', dons: { force: ['Mead of the hall', '+20% damage'], vie: ['Apple of youth', '+1 heart'], temps: ['Calm of the well', '+2 seconds per question'], ruse: ['Raven’s whisper', '+1 Insight'] } },
  grecque: { nom: 'The Piled Mountains', sous: 'Two young giants once piled Ossa on Olympus and Pelion on Ossa to reach the sky. Your turn to climb.', etage: 'Height', repos: 'A spring runs between the rocks. Choose a gift.', dons: { force: ['Barley and wine', '+20% damage'], vie: ['Drop of ambrosia', '+1 heart'], temps: ['Cool spring water', '+2 seconds per question'], ruse: ['Owl’s feather', '+1 Insight'] } }
};
const TO = () => TOUR[MYTHO];
const estChef = n => n % 10 === 0;
const pvEtage = n => Math.round((24 + 4 * n + n * n / 30 + n ** 3 / 1500) * (estChef(n) ? 1.8 : 1));
const tempsEtage = (n, e, g) => Math.max(6, e.temps + 2 - n / 25 + 2 * (g.temps || 0));
const camp = () => Math.floor(S.tour.max / 10) * 10; // dernier camp atteint
function ennemiEtage(n) { const bo = (D.jeu.boss || []).filter(b => !b.secret).map(b => b.perso), l = estChef(n) ? bo : ENNEMIS[MYTHO]; const id = l[(estChef(n) ? n / 10 - 1 : n * 7) % l.length]; return P(id) || CARTE(id) || P(ENNEMIS[MYTHO][0]); }
const orEtage = n => estChef(n) ? 30 + Math.round(n / 2) : 2 + Math.floor(n / 10);

function vTour() {
  const m = S.tour.max, c = camp(), r = S.tour.run, haut = Math.ceil((m + 1) / 10) * 10;
  return `<a class="retour" href="#jeux">← Games</a><h1>${TO().nom}</h1><p>${TO().sous}</p><div id="tourZ"><section class="syswin"><p class="sys-h">◆ SYSTEM · ENDLESS TOWER</p>
    <p class="chiffres"><span><b>${m}</b> highest floor</span><span><b>${c}</b> last camp</span></p>
    <p>Each right answer strikes the guardian of the floor. Every 10 floors a boss waits, then a camp where you can start again next time. Your hearts carry over from floor to floor.</p>
    <p class="hl-btns">${r ? `<button class="btn" data-tour="reprendre">Continue at floor ${r.n}</button><button class="btn sec" data-tour="${c}">Start again from floor ${c + 1}</button>` : `<button class="btn" data-tour="${c}">Climb from floor ${c + 1}</button>`}</p>
    ${c >= 10 ? `<p class="meta">Or go back lower, for smaller rewards: ${Array.from({ length: Math.min(6, c / 10) }, (_, i) => c - 10 * (i + 1)).map(x => `<button class="chip simple" data-tour="${x}">Floor ${x + 1}</button>`).join(' ')}</p>` : ''}</section>
    <h2>The way up</h2><ol class="tour-v">${Array.from({ length: 10 }, (_, i) => haut - i).map(n => `<li class="${n <= m ? 'ok' : n === m + 1 ? 'ici' : ''} ${estChef(n) ? 'chef' : ''}"><b>${n}</b><span>${n <= m + 1 ? esc(ennemiEtage(n).nom) : '???'}</span><small>${jMon()} ${orEtage(n)}${estChef(n) ? ' · 1 pack' : ''}${n % 50 === 0 ? ' · title' : ''}</small></li>`).join('')}</ol></div>`;
}
let TR = null;
function tourGo(dep) {
  const z = document.getElementById('tourZ'), e = effets(); if (!z) return;
  if (dep === 'reprendre' && S.tour.run) TR = S.tour.run; else TR = S.tour.run = { n: +dep + 1, vies: e.coeurs, max: e.coeurs, ast: e.astuces, g: {} };
  save(); let file = [], timer, clos, combo = 0, hp, hpM, q; son('gong');
  const etage = () => { hpM = hp = pvEtage(TR.n); tour(); };
  const tour = () => {
    if (!z.isConnected) return; if (!file.length) file = shuffle(poolQ().concat(TR.n > 30 || S.prestige ? shuffle(questionsMaitre()).slice(0, 30) : []));
    q = file.pop(); const ord = shuffle(q.choix.map((_, j) => j)), en = ennemiEtage(TR.n), t = tempsEtage(TR.n, e, TR.g); clos = false;
    z.innerHTML = `<div class="arene"><div class="boss-hp"><span>${TO().etage} ${TR.n} · ${esc(en.nom)}</span><div class="hp"><i style="width:${hp / hpM * 100}%"></i></div><small>${hp}/${hpM}</small></div>${cadreBoss(en.id, thumb('perso:' + en.id))}
      <div class="joueur"><span class="coeurs">${'❤'.repeat(TR.vies)}<s>${'❤'.repeat(Math.max(0, TR.max - TR.vies))}</s></span>${combo > 1 ? `<span class="combo">Combo ×${combo}</span>` : ''}<span class="chrono"><i style="animation:vide ${t}s linear forwards"></i></span></div>
      <p class="q">${inl(q.q)}</p>${choixHTML(q.choix, ord)}${TR.ast ? `<button class="btn sec astuce" data-ast>Insight (${TR.ast})</button>` : ''}<div id="toM"></div></div>`;
    clearTimeout(timer); timer = setTimeout(() => rep(null), t * 1000);
  };
  const rep = (k, b) => {
    if (clos || !z.isConnected) return; clos = true; clearTimeout(timer); const ok = k === q.bonne, m = z.querySelector('#toM'); noteRep(q, ok); z.querySelector('.chrono i').style.animationPlayState = 'paused'; z.querySelector('[data-ast]')?.remove();
    z.querySelectorAll('.choix button').forEach(x => { x.disabled = true; if (+x.dataset.k === q.bonne) x.classList.add('bon'); });
    if (ok) {
      combo++; J.total.bonnes++; evt('bonnes'); evt('combo', combo); const crit = Math.random() < e.crit, d = Math.round(e.dmg * (1 + .2 * (TR.g.force || 0)) * Math.min(2.5, 1 + .25 * (combo - 1)) * (crit ? 2 : 1));
      hp = Math.max(0, hp - d); son(crit ? 'crit' : 'hit'); m.innerHTML = `<p class="coup">${crit ? 'CRITICAL! ' : ''}−${d} HP</p>`; z.querySelector('.boss-img').classList.add('touche'); z.querySelector('.hp i').style.width = hp / hpM * 100 + '%';
    } else { combo = 0; TR.vies--; if (TR.vies <= 0) S.tour.run = null; b?.classList.add('faux'); son('faux'); m.innerHTML = `<p class="aie">${k === null ? 'Too slow! ' : 'Wrong! '}−1 ❤ · ${inl(q.explication || '')}</p>`; save(); }
    setTimeout(() => { if (!z.isConnected) return; if (TR.vies <= 0) return fin(); hp <= 0 ? gagne() : tour(); }, ok ? 800 : 2500);
  };
  const gagne = () => {
    const n = TR.n, neuf = n > S.tour.max, or = Math.max(1, Math.round(orEtage(n) * (neuf ? 1 : .25))), xp = Math.round((8 + n / 2) * (estChef(n) ? 4 : 1) * (neuf ? 1 : .25)); S.tour.max = Math.max(S.tour.max, n); TR.n++; let plus = '';
    if (neuf && estChef(n)) { S.tcg.bonusPack = (S.tcg.bonusPack || 0) + 1; plus = ' · 1 card pack'; }
    if (neuf && n % 50 === 0) { const t = `${TO().nom} · ${n}`; if (!J.titres.includes(t)) J.titres.push(t); plus += ` · title “${esc(t)}”`; }
    if (estChef(n)) TR.vies = Math.min(TR.max, TR.vies + 1); save(); saveJ(); gagnerMonnaie(or, true); gainXP(xp); evtSem('gates', estChef(n) ? 1 : 0); verifSucces(); son(estChef(n) ? 'victoire' : 'piece'); majHud();
    if (n % 5) { toast(`Floor ${n} cleared · +${or} ${jMon()}`); return etage(); }
    const l = shuffle(Object.keys(TO().dons)).slice(0, 3);
    z.innerHTML = `<section class="syswin"><p class="sys-h">◆ SYSTEM · FLOOR ${n} CLEARED</p><h2>${estChef(n) ? 'Camp reached' : 'A place to rest'}</h2><p>+${or} ${jMon()} · +${xp} XP${plus}</p><p>${TO().repos}</p><div class="tour-d">${l.map(d => `<button class="carte" data-don="${d}"><div><h3>${TO().dons[d][0]}</h3><p>${TO().dons[d][1]}</p></div></button>`).join('')}</div>${estChef(n) ? '<p><button class="btn sec" data-pause>Stop here and rest</button></p>' : ''}</section>`;
  };
  const fin = () => { S.tour.run = null; save(); son('defaite'); verifSucces(); z.innerHTML = `<section class="syswin"><p class="sys-h">◆ SYSTEM · YOU FELL</p><p class="score">${TR.n}</p><p>You fell at floor ${TR.n}. Your best is floor <b>${S.tour.max}</b>, and your camp at floor <b>${camp()}</b> still stands.</p><p class="hl-btns"><button class="btn" data-tour="${camp()}">Climb again from floor ${camp() + 1}</button><a class="btn sec" href="#revision">Review my mistakes</a></p></section>`; };
  z.onclick = ev => {
    const b = ev.target.closest('.choix button'); if (b && !b.disabled) return rep(+b.dataset.k, b);
    if (ev.target.closest('[data-ast]') && TR.ast && !clos) { TR.ast--; save(); let k = 0; z.querySelectorAll('.choix button').forEach(x => { if (+x.dataset.k !== q.bonne && k < 2) { x.disabled = true; x.classList.add('efface'); k++; } }); ev.target.remove(); return; }
    const d = ev.target.closest('[data-don]')?.dataset.don; if (d) { if (d === 'vie') { TR.max++; TR.vies++; } else if (d === 'ruse') TR.ast++; else TR.g[d] = (TR.g[d] || 0) + 1; save(); son('carte', 2); return etage(); }
    if (ev.target.closest('[data-pause]')) { S.tour.run = null; save(); route(); }
  };
  etage();
}
app.addEventListener('click', e => { const b = e.target.closest('[data-tour]'); if (b) tourGo(b.dataset.tour); });
VUES_PLUS.tour = vTour; JEUX_PLUS.unshift(['tour', 'Endless tower', 'Climb floor after floor. A boss every 10 floors, and no last floor.']);

/* ---------- Grandes quêtes : des objectifs longs, à paliers ---------- */
const nbc = f => Object.values(S.tcg.c).filter(f).length;
// [id, nom, texte, paliers, valeur, titre au dernier palier] ; g = commun aux deux mythologies
const GQ = {
  g: [
    ['bonnes', 'Quick mind', 'Give {n} right answers', [50, 150, 400, 1000, 2000, 4000, 8000, 15000, 30000], () => J.total.bonnes, 'Unerring'],
    ['boss', 'Gate after gate', 'Clear {n} gates', [5, 15, 40, 80, 150, 300, 500, 1000], () => J.total.boss, 'Gate-Lord'],
    ['parfait', 'Not a scratch', 'Clear {n} gates without losing a heart', [1, 5, 15, 40, 80, 150], () => J.stat2.flawless, 'The Unhurt'],
    ['quetes', 'Faithful', 'Finish {n} daily quests', [10, 40, 100, 250, 500, 1000, 2000], () => J.total.quetes, 'Oath-Keeper'],
    ['serie', 'Unbroken', 'Reach a {n}-day streak', [3, 7, 14, 30, 60, 100, 200, 365], () => J.best, 'A Year and a Day'],
    ['temps', 'Long nights', 'Spend {n} hours learning', [1, 5, 15, 40, 80, 150, 300], () => Math.floor(J.temps / 3600), 'Night-Reader'],
    ['paquets', 'Seal breaker', 'Open {n} card packs', [5, 20, 50, 120, 250, 500, 1000, 2000], () => J.stat2.packs, 'Seal-Breaker'],
    ['niveau', 'Ever higher', 'Reach level {n}', [10, 25, 50, 75, 100, 150, 200, 300, 400, 500], () => niveau().L, 'The Tireless']
  ],
  m: [
    ['lecons', 'The student', 'Clear {n} lessons', [3, 8, 16, 24, 30, 40, 50], () => nbLecons(MYTHO), 'Lore-Master', () => D.lecons.length],
    ['histoires', 'By the fire', 'Read {n} stories', [5, 12, 20, 34, 42, 55, 70], () => Object.keys(S.histoires).length, 'Fireside Voice', () => D.histoires.length],
    ['tour', 'Endless', 'Clear floor {n} of the endless tower', [10, 20, 30, 50, 75, 100, 150, 200, 300, 500], () => S.tour.max, 'Beyond the Clouds'],
    ['cartes', 'The collector', 'Own {n} different cards', [10, 25, 50, 80, 120, 160, 200, 250, 300, 400, 550, 750, 1000], () => nbc(() => true), 'Keeper of the Great Album', () => CARTES.length],
    ['etoiles', 'Star-maker', 'Raise {n} cards to 3 stars or more', [1, 5, 15, 30, 60, 100, 150], () => nbc(c => c.star >= 3), 'Star-Maker', () => CARTES.length],
    ['cinq', 'Perfect cards', 'Raise {n} cards to 5 stars', [1, 5, 15, 40, 80, 150], () => nbc(c => c.star >= 5), 'Perfectionist', () => CARTES.length],
    ['albums', 'Every page', 'Complete {n} albums', [1, 3, 6, 10, 15, 20, 30, 45, 60], () => (PG().sets || []).filter(setFini).length, 'Album-Keeper', () => (PG().sets || []).length],
    ['lieux', 'The traveller', 'Discover {n} places on the maps', [10, 25, 40, 60, 80, 100], () => Object.keys(S.lieux).length, 'Map-Maker', () => (D.cartes?.planches || []).reduce((a, p) => a + p.lieux.length, 0)],
    ['exped', 'The expedition', 'Win {n} Expeditions', [1, 5, 15, 40, 80, 150], () => S.exped?.wins || 0, 'Expedition-Leader'],
    ['duels', 'The duelist', 'Win {n} card duels', [1, 5, 15, 40, 80, 150], () => S.duel?.v || 0, 'Master of the Table'],
    ['survie', 'Last one standing', 'Reach {n} in Survival', [10, 20, 30, 50, 75, 100, 150], () => S.survie.best, 'Last One Standing'],
    ['qsj', 'I know that face', 'Guess {n} characters in “Who am I?”', [5, 20, 50, 100, 200, 400], () => S.qsj, 'Friend of Many Names'],
    ['revues', 'Never forget', 'Answer {n} review cards', [20, 60, 150, 400, 1000, 2500], () => S.revues, 'Memory of the World'],
    ['chrono', 'What came first', 'Put {n} myths in order', [3, 6, 12, 15, 20], () => Object.keys(S.chrono).length, 'Keeper of Days', () => (PL().suites || []).length],
    ['sagas', 'Beside the heroes', 'Finish {n} sagas', [1, 2, 3, 5], () => Object.keys(S.epo).length, 'Hero’s Shadow', () => (D.epopees || []).length],
    ['prestige', 'Again', 'Start New Game+ {n} times', [1, 2, 3, 5, 10], () => S.prestige, 'The Returning One']
  ]
};
// Un palier plus grand que le contenu du jeu n'est pas montré.
const paliersDe = q => { const m = q[6]?.(); if (!m) return q[3]; const p = q[3].filter(n => n < m); return [...p, m]; };
const gqListe = () => [...GQ.g.map(q => [q, J.paliers]), ...GQ.m.map(q => [q, S.paliers])].map(([q, o]) => { const p = paliersDe(q), v = q[4]() || 0; return { q, o, p, v, pris: Math.min(o[q[0]] || 0, p.length), faits: p.filter(n => v >= n).length }; });
const gqPrets = () => gqListe().reduce((a, x) => a + Math.max(0, x.faits - x.pris), 0);
const gqGain = i => ({ or: 20 * (i + 1), xp: 40 * (i + 1), pack: i % 2 });
function gqPrendre(id) {
  let or = 0, xp = 0, pk = 0; const ti = [];
  gqListe().filter(x => !id || x.q[0] === id).forEach(x => { for (let i = x.pris; i < x.faits; i++) { const g = gqGain(i); or += g.or; xp += g.xp; pk += g.pack; x.o[x.q[0]] = i + 1; if (i === x.p.length - 1 && !J.titres.includes(x.q[5])) { J.titres.push(x.q[5]); ti.push(x.q[5]); } } });
  if (!or) return; S.tcg.bonusPack = (S.tcg.bonusPack || 0) + pk; save(); saveJ(); const g = gagnerMonnaie(or, true); son('succes'); gainXP(xp);
  notif('Rewards claimed', `+${g} ${jMon()} · +${xp} XP${pk ? ` · ${pk} card pack${pk > 1 ? 's' : ''}` : ''}${ti.length ? ` · title “${esc(ti.join('”, “'))}”` : ''}`); verifSucces(); route();
}
function vQuetesG() {
  const l = gqListe(), pr = gqPrets(), bloc = x => {
    const [id, nom, txt] = x.q, fini = x.pris >= x.p.length, i = Math.min(x.pris, x.p.length - 1), n = x.p[i], pret = x.faits > x.pris, g = gqGain(i);
    return `<li class="${fini ? 'fini' : pret ? 'pret' : ''}"><div class="gq-t"><h3>${nom}</h3><span class="gq-p" aria-label="${x.pris} of ${x.p.length} steps">${x.p.map((_, k) => `<i class="${k < x.pris ? 'ok' : k < x.faits ? 'du' : ''}"></i>`).join('')}</span></div><p>${(n === 1 ? txt.replace(/\{n\} ((?:card |different )?)(\w+)s\b/, '1 $1$2') : txt).replace('{n}', n.toLocaleString('en-GB'))}</p><div class="barre sysbar"><i style="width:${Math.min(100, x.v / n * 100)}%"></i></div>
      <div class="gq-b"><small>${fini ? 'All steps done' : `${Math.min(x.v, n).toLocaleString('en-GB')} / ${n.toLocaleString('en-GB')} · ${jMon()} ${g.or} · ${g.xp} XP${g.pack ? ' · 1 pack' : ''}`}</small>${pret ? `<button class="btn" data-gq="${id}">Claim${x.faits - x.pris > 1 ? ` ×${x.faits - x.pris}` : ''}</button>` : ''}</div></li>`; };
  const tri = a => a.sort((x, y) => (y.faits > y.pris) - (x.faits > x.pris) || (x.pris >= x.p.length) - (y.pris >= y.p.length)), tot = l.reduce((a, x) => a + x.p.length, 0), ok = l.reduce((a, x) => a + x.pris, 0);
  return `<h1>Great quests</h1><p>Long goals, step after step. <b>${ok}</b> of <b>${tot}</b> steps done.</p>${pr ? `<p><button class="btn" data-gq="">${pr > 1 ? `Claim all ${pr} rewards` : 'Claim 1 reward'}</button></p>` : ''}
    <h2 class="orn">${MYTHOS[MYTHO]} quests</h2><ul class="gq">${tri(l.filter(x => x.o === S.paliers)).map(bloc).join('')}</ul><h2 class="orn">Hunter quests</h2><p class="meta">Shared by every mythology.</p><ul class="gq">${tri(l.filter(x => x.o === J.paliers)).map(bloc).join('')}</ul>`;
}
app.addEventListener('click', e => { const b = e.target.closest('[data-gq]'); if (b) gqPrendre(b.dataset.gq); });
VUES_PLUS.quetes = vQuetesG;
const lienQuetes = () => { const n = gqPrets(); return `<a class="gq-l ${n ? 'pret' : ''}" href="#quetes"><b>Great quests</b><span>${n ? `${n} reward${n > 1 ? 's' : ''} to claim` : 'Long goals and big rewards'}</span></a>`; };
SUCCES.push(['tower-10', 'First Camp', 'Clear floor 10 of the endless tower.', () => S.tour.max >= 10], ['tower-50', 'Above the Clouds', 'Clear floor 50 of the endless tower.', () => S.tour.max >= 50], ['tower-100', 'No Ground in Sight', 'Clear floor 100 of the endless tower.', () => S.tour.max >= 100]);
