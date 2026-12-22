/* ---------- Musiques, ambiances et effets (fichiers de son/, créés pour cette appli) ---------- */
J.vol ??= { mus: .55, amb: .5, fx: .8 };
const SO = { b: new Map(), piste: {}, durees: null, geste: false, lieu: null };
const G_ = () => MYTHO === 'grecque';
function ctxAudio() {
  if (AC && SO.bus) return AC;
  AC ??= new (window.AudioContext || window.webkitAudioContext)();
  const lim = AC.createDynamicsCompressor(); lim.threshold.value = -8; lim.ratio.value = 8; lim.connect(AC.destination);
  SO.bus = {}; for (const k of ['mus', 'amb', 'fx']) { const g = AC.createGain(); g.gain.value = k === 'fx' ? J.vol.fx : 0; g.connect(lim); SO.bus[k] = g; }
  return AC;
}
// Un son est téléchargé et décodé une seule fois. En cas d'échec, il pourra être redemandé.
function charger(n) {
  if (!SO.b.has(n)) SO.b.set(n, fetch(`son/${n}.mp3`).then(r => { if (!r.ok) throw 0; return r.arrayBuffer(); }).then(a => ctxAudio().decodeAudioData(a)).catch(() => { SO.b.delete(n); return null; }));
  return SO.b.get(n);
}
const FX = { hit: 1, crit: 1, faux: 1, clic: 1, victoire: 1, niveau: 1, succes: 1, defaite: 1, decouvre: 1, gong: 1, bete: 1, triomphe: 1 };
async function son(type, r = 0) {
  if (!J.son) return;
  const n = FX[type] ? `fx-${G_() ? 'g' : 'n'}-${type}` : type === 'carte' ? (r >= 3 ? 'fx-paquet' : 'fx-carte') : 'fx-' + type;
  try {
    const t = performance.now(), c = ctxAudio(), b = await charger(n);
    if (!b) return sonSynth(type, r);
    if (performance.now() - t > 900) return; // arrivé trop tard pour coller à l'action
    const s = c.createBufferSource(); s.buffer = b; s.playbackRate.value = ['clic', 'hit', 'page', 'carte', 'piece', 'faux'].includes(type) ? .94 + Math.random() * .12 : 1;
    s.connect(SO.bus.fx); s.start();
  } catch (e) {}
}
// Musique et ambiance : une boucle sans coupure, avec fondu quand le morceau change.
async function piste(canal, n) {
  const p = SO.piste[canal]; if (p?.n === n) return;
  const neuf = SO.piste[canal] = { n };
  const c = ctxAudio();
  if (p?.g) { p.g.gain.cancelScheduledValues(c.currentTime); p.g.gain.setTargetAtTime(0, c.currentTime, .7); p.s.stop(c.currentTime + 4); if (canal === 'mus') SO.b.delete(p.n); }
  if (!n) return;
  SO.durees ||= fetch('son/sons.json').then(r => r.json()).catch(() => { SO.durees = null; return {}; });
  const [b, d] = await Promise.all([charger(n), SO.durees]);
  if (SO.piste[canal] !== neuf) return;
  if (!b) { SO.piste[canal] = null; return; }
  const s = c.createBufferSource(), g = c.createGain(), long = d[n];
  s.buffer = b; if (long) { s.loop = true; s.loopStart = .3; s.loopEnd = .3 + long; }
  g.gain.value = 0; g.gain.setTargetAtTime(1, c.currentTime + .1, /-boss$/.test(n) ? .25 : canal === 'mus' ? 1.4 : .9);
  s.connect(g); g.connect(SO.bus[canal]); s.start(); neuf.s = s; neuf.g = g;
}
function volumes() {
  if (!SO.bus) return;
  const film = !!app.querySelector('iframe'), t = AC.currentTime; // une vidéo coupe la musique
  SO.bus.mus.gain.setTargetAtTime(J.son && !film ? J.vol.mus * .8 : 0, t, .3);
  SO.bus.amb.gain.setTargetAtTime(J.son && !film ? J.vol.amb : 0, t, .3);
  SO.bus.fx.gain.setTargetAtTime(J.son ? J.vol.fx : 0, t, .05);
}
const MUS_VUE = [[/^(gate|duel|survie|defi|ragnarok)/, 'combat-doux'], [/^(carte($|-)|expedition|epopee|histoire)/, 'voyage-doux'], [/^(revision|arbre|perso|galerie|tableaux|qui-suis-je|echos|frise|chronologie)/, 'fond']];
const AMB_VUE = [[/^gate/, ['vent', 'orage']], [/^(expedition|defi)/, ['foret', 'cigales']], [/^(histoire|epopee)/, ['feu', 'mer']], [/^(revision|arbre)/, ['grotte', 'grotte']], [/^(accueil|parcours|lecon|article|jeux|statut)/, ['feu', 'cigales']], [/^(perso|personnages|groupe)/, ['foret', 'cigales']]];
// Appelé à chaque changement de page ; la carte peut imposer l'ambiance du lieu choisi.
function ambiance(lieu) {
  if (lieu !== undefined) SO.lieu = lieu;
  if (!SO.geste) return;
  if (!J.son) { piste('mus', null); piste('amb', null); return volumes(); }
  const h = decodeURIComponent(location.hash.slice(1)) || 'accueil', g = G_() ? 1 : 0;
  const m = SO.boss ? 'boss' : MUS_VUE.find(([r]) => r.test(h))?.[1] || (g ? 'foyer-doux' : 'foyer'), a = SO.boss ? 'orage' : SO.lieu || AMB_VUE.find(([r]) => r.test(h))?.[1][g];
  piste('mus', J.vol.mus > 0 ? (g ? 'grec-' : 'nord-') + (m === 'fond' ? (g ? 'enfers' : 'racines') : m) : null);
  piste('amb', J.vol.amb > 0 && a ? 'amb-' + a : null);
  volumes();
}
// Les navigateurs interdisent le son avant un premier geste.
['pointerup', 'keydown'].forEach(t => addEventListener(t, () => { if (AC?.state === 'suspended' && !document.hidden) AC.resume(); if (SO.geste) return; SO.geste = true; if (J.son) { ctxAudio().resume(); ['hit', 'faux', 'clic'].forEach(x => charger(`fx-${G_() ? 'g' : 'n'}-${x}`)); charger('fx-carte'); charger('fx-page'); } ambiance(); }, { capture: true }));
document.addEventListener('visibilitychange', () => { if (AC) document.hidden ? AC.suspend() : AC.resume(); });
addEventListener('hashchange', () => setTimeout(() => ambiance(), 60));
new MutationObserver(() => volumes()).observe(app, { childList: true, subtree: true });
const reglagesSon = () => `<div class="reg-son"><button class="chip simple ${J.son ? 'on' : ''}" data-son>${J.son ? 'Sound on' : 'Sound off'}</button>${[['mus', 'Music'], ['amb', 'Ambience'], ['fx', 'Effects']].map(([k, n]) => `<label><span>${n}</span><input type="range" min="0" max="1" step=".05" value="${J.vol[k]}" data-vol="${k}"${J.son ? '' : ' disabled'}></label>`).join('')}</div>`;
(() => {
  const b = document.getElementById('son'); if (!b) return;
  const p = document.createElement('div'); p.className = 'son-pop'; p.hidden = true; b.after(p);
  const maj = () => { b.textContent = J.son ? '🔊' : '🔇'; b.setAttribute('aria-label', 'Sound settings'); b.setAttribute('aria-expanded', String(!p.hidden)); document.querySelectorAll('.reg-son').forEach(x => { if (!x.contains(document.activeElement) || document.activeElement.matches('[data-son]')) x.outerHTML = reglagesSon(); }); };
  maj(); b.onclick = () => { p.innerHTML = reglagesSon(); p.hidden = !p.hidden; b.setAttribute('aria-expanded', String(!p.hidden)); };
  document.addEventListener('click', e => { if (e.target.closest('[data-son]')) { J.son = !J.son; saveJ(); maj(); ambiance(); son('clic'); return; } if (!p.hidden && !e.target.closest('.son-pop,#son')) { p.hidden = true; b.setAttribute('aria-expanded', 'false'); } });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && !p.hidden) { p.hidden = true; b.setAttribute('aria-expanded', 'false'); b.focus(); } });
  document.addEventListener('input', e => { const k = e.target.dataset?.vol; if (!k) return; const z = J.vol[k] > 0; J.vol[k] = +e.target.value; saveJ(); if (z !== J.vol[k] > 0) ambiance(); else volumes(); });
  document.addEventListener('change', e => { if (e.target.dataset?.vol === 'fx') son('clic'); });
})();
