/* ---------- Atlas : deux grandes cartes par mythologie, lieux, voyages et épopées ---------- */
S.lieux ??= {}; S.voyages ??= {}; S.planches ??= {}; S.epo ??= {}; S.epoRun ??= null;
const KIND = { monde: ['World', '✦'], hall: ['Hall or city', '⌂'], eau: ['Water', '≈'], bete: ['Beast', '❖'], portail: ['Passage', '∩'], bataille: ['Battle', '⚔'], tombe: ['Grave', '†'], livre: ['Book', '❧'], temple: ['Sacred place', '△'], monstre: ['Peril', '☠'], pierre: ['Carved stone', '▮'] };
const AMB_KIND = { eau: 'mer', portail: 'grotte', hall: 'feu', bete: 'foret', tombe: 'grotte', bataille: 'vent', monstre: 'orage', pierre: 'vent', livre: 'feu', temple: 'feu' };
const AMB_LIEU = { muspelheim: 'lave', surt: 'lave', forges: 'lave', svartalfheim: 'lave', forge: 'lave', tartarus: 'lave', titans: 'lave', phlegethon: 'lave', etna: 'lave', niflheim: 'vent', elivagar: 'vent', hel: 'grotte', eljudnir: 'grotte', hades: 'grotte', asphodel: 'grotte', styx: 'grotte', acheron: 'grotte', cocytus: 'grotte', lethe: 'grotte', hvergelmir: 'grotte', elysium: 'foret', alfheim: 'foret', jarnvid: 'foret', vanaheim: 'mer', midgard: 'mer', noatun: 'mer', jotunheim: 'vent', thrymheim: 'vent', bilskirnir: 'orage', gates: 'vent', caucasus: 'vent', asgard: 'feu', olympus: 'cigales', delphi: 'cigales', athens: 'cigales', knossos: 'cigales', crete: 'cigales', troy: 'vent', ithaca: 'mer', yomi: 'grotte', yomi_bas: 'grotte', racines: 'grotte', boulder: 'grotte', ryugu: 'mer', onogoro: 'mer', tortue: 'mer', meduse: 'mer', tokoyo: 'mer', pont_ciel: 'vent', descente: 'vent', lune: 'vent', tanabata: 'vent', roseaux: 'cigales', kurama: 'foret', kumano: 'foret', fushimi: 'foret', ise: 'foret', nasu: 'vent', ibuki: 'vent', kyoto: 'feu' };
const CALME = matchMedia('(prefers-reduced-motion: reduce)').matches;
let CX = null;
const plancheDe = id => D.cartes.planches.find(p => p.id === id) || D.cartes.planches[0];
const lieuDe = (p, id) => p.lieux.find(l => l.id === id);
const nVus = p => p.lieux.filter(l => S.lieux[p.id + ':' + l.id]).length;
const imgLieu = l => [l.m && 'monde:' + l.m, ...(l.h || []).map(x => 'histoire:' + x), ...(l.p || []).map(x => 'perso:' + x), ...(l.l || []).map(x => 'lecon:' + x)].find(k => k && media(k));
// Lien « voir sur la carte » pour les histoires, leçons et personnages.
function surCarte(t, id) {
  const o = (D.cartes?.planches || []).flatMap(p => p.lieux.filter(l => l[t]?.includes(id)).map(l => [p, l])).slice(0, 4);
  return o.length ? `<p class="sur-carte"><span>On the map:</span> ${o.map(([p, l]) => `<a class="chip simple" href="#carte-${p.id}-${l.id}">${esc(l.nom)}</a>`).join(' ')}</p>` : '';
}

/* ----- Page ----- */
function vAtlas(h) {
  const [, pid, lid] = h.match(/^carte-([a-z]+)-?(.*)$/) || [], q = h.startsWith('epopee-') ? D.epopees.find(e => 'epopee-' + e.id === h) : null;
  const p = plancheDe(q ? q.p : pid || S.planche);
  S.planche = p.id;
  CX = { p, x: 0, y: 0, k: 1, sel: null, filtre: null, lid, q };
  return `<h1 class="cache-lecteur">${esc(q ? q.nom : p.nom)}</h1><section class="cx ${q ? 'mode-q' : ''}" data-planche="${p.id}">
    <div class="cx-fond" style="background-image:url('${p.f.replace('.jpg', '-800.jpg')}')"></div><div class="cx-vp" tabindex="0" aria-label="Map: ${esc(p.nom)}. Drag to move, scroll or pinch to zoom.">
      <div class="cx-plan" style="width:${p.W}px;height:${p.H}px;background-image:url('${p.f.replace('.jpg', '-800.jpg')}')"><img src="${p.f}" alt="" draggable="false" decoding="async" width="${p.W}" height="${p.H}"><svg viewBox="0 0 ${p.W} ${p.H}" aria-hidden="true"></svg></div>
      <canvas aria-hidden="true"></canvas><div class="cx-marks"></div>
    </div>
    <div class="cx-cadre" aria-hidden="true"></div>
    ${['viking', 'egee', 'nile', 'japan'].includes(p.id) ? `<svg class="cx-rose" viewBox="-50 -50 100 100" aria-hidden="true"><circle r="34" fill="none"/><circle r="29" fill="none"/>${[0, 45, 90, 135, 180, 225, 270, 315].map(a => `<path transform="rotate(${a})" d="M0 ${a % 90 ? -30 : -44}L${a % 90 ? 4 : 7} -7L0 0Z"/><path class="b" transform="rotate(${a})" d="M0 ${a % 90 ? -30 : -44}L${a % 90 ? -4 : -7} -7L0 0Z"/>`).join('')}<text y="-45">N</text></svg>` : ''}
    <div class="cx-haut">${q ? `<a class="btn sec" href="#epopees">← Sagas</a>` : `<div class="cx-tabs" role="group" aria-label="Choose a map">${D.cartes.planches.map(x => `<a href="#carte-${x.id}" class="${x === p ? 'on' : ''}"${x === p ? ' aria-current="page"' : ''}>${esc(x.nom)}<small>${nVus(x)}/${x.lieux.length}</small></a>`).join('')}</div>
      <div class="cx-outils">${trM(p).length ? `<button data-cx="traque" aria-label="The Hunt: hidden monsters and quests">◉<span> Hunt</span> <small>${trNb(p)}/${trM(p).length}</small></button>` : ''}<button data-cx="cherche" aria-label="Search a place">⌕<span> Search</span></button><button data-cx="voyages">⚑<span> Journeys</span></button><button data-cx="legende" aria-label="Legend and filters">☰<span> Legend</span></button></div>`}</div>
    <div class="cx-zoom"><button data-cx="plus" aria-label="Zoom in">+</button><button data-cx="moins" aria-label="Zoom out">−</button><button data-cx="tout" aria-label="Show the whole map">⤢</button></div>
    <div class="cx-mini" aria-hidden="true"><img src="${p.f.replace('.jpg', '-800.jpg')}" alt=""><i></i></div>
    <aside class="cx-pan" aria-live="polite" hidden></aside><div class="cx-voy" hidden></div>
  </section>`;
}
function apresAtlas() {
  const c = CX, p = c.p, el = c.el = app.querySelector('.cx'), vp = c.vp = el.querySelector('.cx-vp');
  c.plan = vp.querySelector('.cx-plan'); c.svg = vp.querySelector('svg'); c.cv = vp.querySelector('canvas'); c.g = c.cv.getContext('2d'); c.pan = el.querySelector('.cx-pan'); c.voy = el.querySelector('.cx-voy');
  const marks = vp.querySelector('.cx-marks');
  c.m = [...p.lieux].sort((a, b) => a.n - b.n).map(l => {
    const b = document.createElement('button'); b.className = `cx-m k-${l.k} n${l.n} ${S.lieux[p.id + ':' + l.id] ? 'vu' : ''}`; b.dataset.l = l.id; b.innerHTML = `<i>${KIND[l.k][1]}</i><b>${esc(l.nom)}</b>`; marks.append(b);
    return { l, b, w: b.lastChild.offsetWidth };
  });
  traqueInit(c);
  const img = c.plan.querySelector('img'); img.onload = () => img.classList.add('pret'); if (img.complete) img.onload();
  c.fx = effetsPlanche(p); gestesAtlas(c);
  const taille = () => { c.L = vp.clientWidth; c.Hh = vp.clientHeight; const d = Math.min(2, devicePixelRatio || 1); c.cv.width = c.L * d; c.cv.height = c.Hh * d; c.d = d; c.min = Math.min(c.L / p.W, c.Hh / p.H); c.max = Math.max(1.6, c.min * 6); vuePlace(c); };
  taille(); new ResizeObserver(() => { if (el.isConnected) taille(); }).observe(vp);
  // Vue de départ : la carte remplit l'écran, centrée ; les cartes hautes démarrent en haut.
  const cadre = Math.max(c.L / p.W, c.Hh / p.H), k = Math.min(cadre, c.min * 2.2); poser(c, p.W / 2, p.H > p.W * 1.1 ? Math.min(p.H / 2, c.Hh / k / 2) : p.H / 2, k);
  let t0 = performance.now(); c.t = 0;
  const boucle = t => { if (!el.isConnected) return; const dt = Math.min(.05, (t - t0) / 1000); t0 = t; c.t += dt; if (!document.hidden) { mouvement(c, dt); dessinFX(c, dt); } requestAnimationFrame(boucle); };
  requestAnimationFrame(boucle);
  ambiance(['viking', 'egee', 'nile', 'japan'].includes(p.id) ? 'mer' : ['cosmos', 'heavens'].includes(p.id) ? 'vent' : 'foret');
  if (c.q) debutQ(c); else if (c.lid && lieuDe(p, c.lid)) setTimeout(() => el.isConnected && ouvrirLieu(c.lid), 250);
  else if (!S.planches[p.id + ':aide']) { S.planches[p.id + ':aide'] = 1; save(); panneau(`<h2>${esc(p.nom)}</h2><p>${esc(p.sous)}.</p><p>Drag to travel, pinch or scroll to zoom. New places appear as you get closer. Each place you discover gives you XP.${trM(p).length ? ' Zoom in: monsters and quests are hidden on this map.' : ''}</p><p class="meta">${esc(p.note)}</p><p><button class="btn" data-cx="suivant">Discover a first place</button> <button class="btn sec" data-cx="voyages">Follow a journey</button></p>`); }
}

/* ----- Caméra ----- */
function borner(c) {
  const { L, Hh, p } = c, W = p.W * c.k, H = p.H * c.k, m = 60;
  c.x = W <= L ? (L - W) / 2 : Math.min(m, Math.max(L - W - m, c.x)); c.y = H <= Hh ? (Hh - H) / 2 : Math.min(m, Math.max(Hh - H - m, c.y));
}
function poser(c, mx, my, k, sx, sy) { c.k = Math.min(c.max, Math.max(c.min, k)); c.x = (sx ?? c.L / 2) - mx * c.k; c.y = (sy ?? c.Hh / 2) - my * c.k; vuePlace(c); }
function vuePlace(c) {
  borner(c);
  c.plan.style.transform = `translate(${c.x}px,${c.y}px) scale(${c.k})`;
  if (c.p.detail && !c.det && c.k * (devicePixelRatio || 1) > .85) { const [x, y, w, h] = c.p.detail.r, i = c.det = new Image(); i.className = 'detail'; i.alt = ''; i.draggable = false; i.style.cssText = `left:${x}px;top:${y}px;width:${w}px;height:${h}px`; i.onload = () => i.classList.add('pret'); i.src = c.p.detail.f; c.svg.before(i); }
  if (!c.kl || Math.abs(Math.log(c.k / c.kl)) > .04) tri(c);
  for (const m of c.m) m.b.style.transform = `translate(${c.x + m.l.xy[0] * c.k}px,${c.y + m.l.xy[1] * c.k}px)`;
  traquePlace(c);
  const mini = c.el.querySelector('.cx-mini'); if (mini && mini.offsetWidth) { const e = mini.offsetWidth / c.p.W, i = mini.lastChild; i.style.cssText = `left:${Math.max(0, -c.x / c.k * e)}px;top:${Math.max(0, -c.y / c.k * e)}px;width:${Math.min(mini.offsetWidth, c.L / c.k * e)}px;height:${Math.min(mini.offsetHeight, c.Hh / c.k * e)}px`; }
}
// Montre le plus de lieux possible sans qu'ils se chevauchent, les plus importants d'abord.
function tri(c) {
  c.kl = c.k; const pris = [], z = c.k / c.min, max = z > 2.6 ? 3 : z > 1.45 ? 2.5 : 1.5;
  const libre = (x, y, w, h) => !pris.some(r => x < r[0] + r[2] && r[0] < x + w && y < r[1] + r[3] && r[1] < y + h);
  const etapes = new Set(c.v?.e.map(e => e.l));
  const ordre = [...c.m].sort((a, b) => (b.l === c.sel) - (a.l === c.sel) || etapes.has(b.l.id) - etapes.has(a.l.id) || a.l.n - b.l.n);
  for (const m of ordre) {
    const x = m.l.xy[0] * c.k, y = m.l.xy[1] * c.k, force = m.l === c.sel || etapes.has(m.l.id), r = m.l.n === 1 ? 21 : 17;
    const vis = (force || (m.l.n <= max && !c.v)) && (!c.filtre || c.filtre === m.l.k || force) && (force || libre(x - r, y - r, 2 * r, 2 * r));
    m.b.classList.toggle('off', !vis); m.b.tabIndex = vis ? 0 : -1; if (!vis) continue;
    pris.push([x - r, y - r, 2 * r, 2 * r]);
    const w = m.w + 8, nom = m.l === c.sel || libre(x - w / 2, y + r, w, 20); m.b.classList.toggle('muet', !nom); if (nom) pris.push([x - w / 2, y + r, w, 20]);
  }
}
// Place libre à l'écran quand le panneau est ouvert.
function centreLibre(c) {
  let x = c.L / 2, y = c.Hh / 2; const v = c.vp.getBoundingClientRect();
  for (const e of [c.pan, c.voy]) { if (e.hidden) continue; const r = e.getBoundingClientRect(); if (r.width > c.L * .7) y = Math.max(90, (r.top - v.top + 60) / 2); else if (r.height > c.Hh * .5) x = (r.left - v.left) / 2; }
  return [x, y];
}
function voler(c, mx, my, k, duree = 1.1) {
  k = Math.min(c.max, Math.max(c.min, k)); const [sx, sy] = centreLibre(c);
  if (CALME) return poser(c, mx, my, k, sx, sy);
  c.vit = null; c.vol = { t: 0, d: duree, a: [(sx - c.x) / c.k, (sy - c.y) / c.k, Math.log(c.k)], b: [mx, my, Math.log(k)], s: [sx, sy] };
}
function mouvement(c, dt) {
  if (c.vol) {
    const v = c.vol; v.t = Math.min(1, v.t + dt / v.d); const u = v.t < .5 ? 4 * v.t ** 3 : 1 - (-2 * v.t + 2) ** 3 / 2;
    const loin = Math.hypot(v.b[0] - v.a[0], v.b[1] - v.a[1]) * Math.exp(Math.min(v.a[2], v.b[2])) / c.L; // recul au milieu des longs trajets
    poser(c, v.a[0] + (v.b[0] - v.a[0]) * u, v.a[1] + (v.b[1] - v.a[1]) * u, Math.exp(v.a[2] + (v.b[2] - v.a[2]) * u - Math.sin(Math.PI * u) * Math.min(.5, loin * .22)), ...v.s);
    if (v.t >= 1) { c.vol = null; tri(c); vuePlace(c); }
  } else if (c.vit) { c.x += c.vit[0] * dt; c.y += c.vit[1] * dt; const f = Math.exp(-dt * 4); c.vit = Math.hypot(...c.vit) < 12 ? null : [c.vit[0] * f, c.vit[1] * f]; vuePlace(c); }
  if (c.marche) avanceVoyageur(c, dt);
}
function zoomer(c, f, sx = c.L / 2, sy = c.Hh / 2, doux) {
  const mx = (sx - c.x) / c.k, my = (sy - c.y) / c.k; if (!doux || CALME) return poser(c, mx, my, c.k * f, sx, sy);
  const k = Math.min(c.max, Math.max(c.min, c.k * f)); c.vit = null; c.vol = { t: 0, d: .35, a: [mx, my, Math.log(c.k)], b: [mx, my, Math.log(k)], s: [sx, sy] };
}
function gestesAtlas(c) {
  const vp = c.vp, pts = new Map(); let bouge = false, pince = null, trace = [], dernier = 0;
  const pos = e => { const r = vp.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  vp.addEventListener('pointerdown', e => { if (e.button) return; if (!pts.size) bouge = false; pts.set(e.pointerId, pos(e)); c.vol = c.vit = null; trace = []; pince = null; });
  vp.addEventListener('pointermove', e => {
    const a = pts.get(e.pointerId); if (!a) return; const b = pos(e);
    if (!bouge) { if (Math.hypot(b[0] - a[0], b[1] - a[1]) < 6) return; bouge = true; for (const id of pts.keys()) try { vp.setPointerCapture(id); } catch (x) {} vp.classList.add('tire'); }
    pts.set(e.pointerId, b);
    if (pts.size === 1) { c.x += b[0] - a[0]; c.y += b[1] - a[1]; trace.push([performance.now(), ...b]); if (trace.length > 6) trace.shift(); vuePlace(c); }
    else if (pts.size === 2) { const [u, v] = [...pts.values()], d = Math.hypot(u[0] - v[0], u[1] - v[1]), m = [(u[0] + v[0]) / 2, (u[1] + v[1]) / 2]; if (pince) { const mx = (pince.m[0] - c.x) / c.k, my = (pince.m[1] - c.y) / c.k; poser(c, mx, my, c.k * d / pince.d, ...m); } pince = { d, m }; }
  });
  const fin = e => {
    if (!pts.delete(e.pointerId)) return; pince = null; if (pts.size) return; vp.classList.remove('tire');
    if (bouge && trace.length > 2) { const a = trace[0], b = trace.at(-1), t = (b[0] - a[0]) / 1000; if (performance.now() - b[0] < 60 && t > .01 && !CALME) c.vit = [(b[1] - a[1]) / t, (b[2] - a[2]) / t]; }
    if (!bouge && e.type === 'pointerup' && !e.target.closest('.cx-m,.cx-tr')) { const t = performance.now(); if (t - dernier < 320) { zoomer(c, 2, ...pos(e), true); dernier = 0; } else dernier = t; }
  };
  ['pointerup', 'pointercancel'].forEach(t => vp.addEventListener(t, fin)); addEventListener('pointerup', e => vp.isConnected && pts.has(e.pointerId) && fin(e));
  vp.addEventListener('click', e => { if (bouge) { bouge = false; e.stopPropagation(); return; } const t = e.target.closest('.cx-tr'); if (t) return trOuvre(t.dataset.tr); const b = e.target.closest('.cx-m'); if (b && !c.q) ouvrirLieu(b.dataset.l); }, true);
  vp.addEventListener('wheel', e => { e.preventDefault(); c.vol = c.vit = null; zoomer(c, Math.exp(-Math.max(-120, Math.min(120, e.deltaY * (e.deltaMode ? 30 : 1))) * (e.ctrlKey ? .01 : .0022)), ...pos(e)); }, { passive: false });
  vp.addEventListener('keydown', e => { const f = { ArrowLeft: [90, 0], ArrowRight: [-90, 0], ArrowUp: [0, 90], ArrowDown: [0, -90] }[e.key]; if (f) { e.preventDefault(); c.vol = null; c.x += f[0]; c.y += f[1]; vuePlace(c); } else if (e.key === '+' || e.key === '=') zoomer(c, 1.4, undefined, undefined, true); else if (e.key === '-') zoomer(c, 1 / 1.4, undefined, undefined, true); });
  vp.addEventListener('focusin', e => { const m = c.m.find(x => x.b === e.target); if (!m || !e.target.matches(':focus-visible')) return; vp.scrollLeft = vp.scrollTop = 0; const x = c.x + m.l.xy[0] * c.k, y = c.y + m.l.xy[1] * c.k; if (x < 40 || y < 90 || x > c.L - 40 || y > c.Hh - 60) voler(c, ...m.l.xy, c.k, .4); });
}

/* ----- Panneau ----- */
let CLAVIER = false; // dernier geste fait au clavier : le focus suit alors le panneau
addEventListener('keydown', e => { CLAVIER = true; if (e.key === 'Escape' && CX?.el?.isConnected && !document.querySelector('dialog[open]')) fermerPan(); }, true); addEventListener('pointerdown', () => { CLAVIER = false; }, true);
function panneau(html) { const p = CX.pan; p.innerHTML = `<button class="cx-x" data-cx="fermer" aria-label="Close">✕</button><div class="cx-corps">${html}</div>`; p.hidden = false; CX.el.classList.add('ouvert'); p.querySelector('.cx-corps').scrollTop = 0; if (CLAVIER) p.querySelector('.cx-x').focus({ preventScroll: true }); }
function fermerPan() { const c = CX; if (!c || c.q) return; if (c.duelT) { c.duelT = null; finBoss(); } const mk = CLAVIER && c.pan.contains(document.activeElement) && c.m.find(x => x.l === c.sel); c.pan.hidden = true; if (mk) mk.b.focus({ preventScroll: true }); c.el.classList.remove('ouvert'); c.m.forEach(m => m.b.classList.remove('sel')); c.sel = null; tri(c); vuePlace(c); }
function ouvrirLieu(id) {
  const c = CX, p = c.p, l = lieuDe(p, id); if (!l) return; const cle = p.id + ':' + id, neuf = !S.lieux[cle], m = l.m && byId(D.mondes, l.m);
  c.sel = l; const mk = c.m.find(x => x.l === l); c.m.forEach(x => x.b.classList.toggle('sel', x === mk));
  const voys = p.voyages.filter(v => v.e.some(e => e.l === id)), k = imgLieu(l), tq = tqLieu(c, l), hs = (l.h || []).filter(x => 'histoire-' + x !== l.plus).map(H).filter(Boolean);
  panneau(`${tq}${k ? figure(k) : ''}<p class="meta">${KIND[l.k][1]} ${KIND[l.k][0]}${neuf ? ' · <b class="neuf-l">Discovered!</b>' : ''}</p><h2>${esc(l.nom)}</h2><p class="cx-t">${esc(l.t)}</p>${detail(l.plus)}
    ${m ? `${avecPlus(m.description, m.plus)}${m.habitants ? `<p><strong>Inhabitants:</strong> ${esc(m.habitants)}</p>` : ''}${m.lieux?.length ? `<p><strong>Places:</strong> ${m.lieux.map(esc).join(', ')}</p>` : ''}` : ''}
    ${voys.length && !c.v ? `<div class="cx-liens"><h3>Journeys through here</h3>${voys.map(v => `<button class="cx-j" data-voy="${v.id}" style="--c:${v.c}"><i></i>${esc(v.nom)}</button>`).join('')}</div>` : ''}
    ${hs.length ? `<h3>Stories</h3>${hs.map(carteH).join('')}` : ''}
    ${l.l?.length ? `<h3>Lessons</h3><div class="chips">${l.l.map(L).filter(Boolean).map(x => `<a class="chip simple" href="#lecon-${esc(x.id)}">${esc(x.titre)}</a>`).join('')}</div>` : ''}
    ${[...new Set([...(l.p || []), ...(m?.personnages || [])])].length ? `<h3>Who you meet here</h3><div class="chips">${[...new Set([...(l.p || []), ...(m?.personnages || [])])].map(chipP).join('')}</div>` : ''}
    ${m ? fiction(m) + plusLoin('monde:' + m.id) : ''}
    ${nVus(p) + (neuf ? 1 : 0) < p.lieux.length ? `<p><button class="btn sec" data-cx="suivant">Next undiscovered place →</button></p>` : ''}`);
  tri(c); voler(c, ...l.xy, Math.max(c.k, c.min * (l.n === 1 ? 1.7 : 2.4)));
  ambiance(AMB_LIEU[id] || AMB_KIND[l.k]);
  if (!neuf) return son(l.k === 'bete' ? 'bete' : 'clic');
  S.lieux[cle] = 1; mk.b.classList.add('vu', 'eclat'); son(l.k === 'bete' ? 'bete' : 'decouvre');
  const xpM = m && !S.mondes[l.m]; if (xpM) S.mondes[l.m] = 1; save(); gainXP(xpM ? 20 : 5, 'Discovery'); if (xpM) verifRunes();
  const n = nVus(p); const s = c.el.querySelector('.cx-tabs .on small'); if (s) s.textContent = `${n}/${p.lieux.length}`;
  if (n === p.lieux.length && !S.planches[p.id]) { S.planches[p.id] = 1; S.tcg.bonusPack = (S.tcg.bonusPack || 0) + 1; save(); gainXP(100); gagnerMonnaie(40, true); notif('Map complete', `${esc(p.nom)} · every place discovered · +100 XP · 1 card pack`); }
  verifSucces();
}
function listeVoyages() {
  const p = CX.p; panneau(`<h2>Journeys</h2><p>Follow a hero step by step across the map.</p>${p.voyages.map(v => `<button class="cx-j" data-voy="${v.id}" style="--c:${v.c}"><i></i><span>${esc(v.nom)}<small>${v.e.length} stops${S.voyages[p.id + ':' + v.id] ? ' · travelled ✓' : ''}</small></span></button>`).join('')}
    ${D.epopees.length ? '<h3>Sagas</h3><p>Same roads, but you guess what the hero does.</p>' : ''}${D.epopees.map(e => `<a class="cx-j" href="#epopee-${e.id}"><i></i><span>${esc(e.nom)}<small>${esc(e.sous)}</small></span></a>`).join('')}<p class="meta">${esc(p.note)}</p>`);
}
function legende() {
  const c = CX, n = {}; c.p.lieux.forEach(l => n[l.k] = (n[l.k] || 0) + 1);
  panneau(`<h2>Legend</h2><p>Tap a kind to show only those places.</p><div class="cx-leg"><button data-filtre="" class="${c.filtre ? '' : 'on'}"><i>∗</i>Everything</button>${Object.keys(KIND).filter(k => n[k]).map(k => `<button data-filtre="${k}" class="k-${k} ${c.filtre === k ? 'on' : ''}"><i>${KIND[k][1]}</i>${KIND[k][0]}<small>${n[k]}</small></button>`).join('')}</div><p class="meta">A pulsing mark is a place you have not discovered yet. ${esc(c.p.note)}</p>`);
}
function chercheLieu() {
  panneau(`<h2>Search</h2><input id="cxQ" type="search" placeholder="Name of a place, hero or god" aria-label="Search a place" autocomplete="off"><ul class="cx-res"></ul>`);
  const i = document.getElementById('cxQ'), u = CX.pan.querySelector('.cx-res');
  const f = () => { const t = i.value.toLowerCase().trim(); u.innerHTML = D.cartes.planches.flatMap(p => p.lieux.map(l => [p, l])).filter(([, l]) => !t || (l.nom + ' ' + l.t + ' ' + (l.p || []).map(x => P(x)?.nom).join(' ')).toLowerCase().includes(t)).sort((a, b) => (b[0] === CX.p) - (a[0] === CX.p) || b[1].nom.toLowerCase().startsWith(t) - a[1].nom.toLowerCase().startsWith(t)).slice(0, 40).map(([p, l]) => `<li><${p === CX.p ? `button data-aller="${l.id}"` : `a href="#carte-${p.id}-${l.id}"`}><i>${KIND[l.k][1]}</i><span>${esc(l.nom)}${p === CX.p ? '' : `<small>${esc(p.nom)}</small>`}</span>${S.lieux[p.id + ':' + l.id] ? '<b>✓</b>' : ''}</${p === CX.p ? 'button' : 'a'}></li>`).join('') || '<li>No place found.</li>'; };
  i.oninput = f; f(); if (innerWidth > 820) i.focus();
}

/* ----- Voyages ----- */
// Courbe douce (Catmull-Rom centripète simplifiée) par toutes les étapes et leurs points de passage.
function tracer(c, v) {
  const pts = [], idx = []; v.e.forEach(e => { (e.via || []).forEach(q => pts.push(q)); if (pts.length && idx.length && pts.at(-1)[0] === e.xy[0] && pts.at(-1)[1] === e.xy[1]) { idx.push(pts.length - 1); return; } pts.push(e.xy); idx.push(pts.length - 1); });
  const ech = [], fin = []; let L0 = 0;
  for (let i = 0; i < pts.length; i++) {
    if (!i) { ech.push([0, ...pts[0]]); fin.push(0); continue; }
    const [a, b, d, e] = [pts[i - 2] || pts[i - 1], pts[i - 1], pts[i], pts[i + 1] || pts[i]], dist = Math.hypot(d[0] - b[0], d[1] - b[1]), n = Math.max(6, Math.ceil(dist / 14));
    const lim = (q, r) => Math.min(1, dist / (Math.hypot(r[0] - q[0], r[1] - q[1]) || 1)) * .5; // évite les boucles entre points proches
    const m1 = [0, 1].map(j => (d[j] - a[j]) * lim(a, d)), m2 = [0, 1].map(j => (e[j] - b[j]) * lim(b, e));
    for (let s = 1; s <= n; s++) { const t = s / n, t2 = t * t, t3 = t2 * t, q = [0, 1].map(j => (2 * t3 - 3 * t2 + 1) * b[j] + (t3 - 2 * t2 + t) * m1[j] + (3 * t2 - 2 * t3) * d[j] + (t3 - t2) * m2[j]), o = ech.at(-1); L0 += Math.hypot(q[0] - o[1], q[1] - o[2]); ech.push([L0, ...q]); }
    fin.push(L0);
  }
  c.route = { ech, arrets: idx.map(i => fin[i]), L: L0 };
  const d = 'M' + ech.map(q => q[1].toFixed(1) + ' ' + q[2].toFixed(1)).join('L');
  c.svg.innerHTML = `<path class="r0" d="${d}"/><path class="r1" d="${d}" style="stroke:${v.c}" pathLength="1000" stroke-dasharray="0 1001"/>`;
}
function surRoute(r, s) { let a = 0, b = r.ech.length - 1; while (b - a > 1) { const m = (a + b) >> 1; r.ech[m][0] <= s ? a = m : b = m; } const p = r.ech[a], q = r.ech[b], t = Math.min(1, Math.max(0, (s - p[0]) / ((q[0] - p[0]) || 1))); return [p[1] + (q[1] - p[1]) * t, p[2] + (q[2] - p[2]) * t, q[1] - p[1]]; }
function lancerVoyage(id) {
  const c = CX, v = c.p.voyages.find(x => x.id === id); if (!v) return;
  fermerPan(); c.v = v; c.i = 0; c.pos = 0; c.auto = false; c.el.classList.add('voyage'); tracer(c, v); son('voile'); tri(c); etapeV(c, 0, true);
}
function carteEtape(c) {
  const v = c.v, e = v.e[c.i], l = e.l && lieuDe(c.p, e.l), fin = c.i === v.e.length - 1, k = l && imgLieu(l);
  c.voy.innerHTML = `<div class="cx-vt"><b style="color:${v.c}">${esc(v.nom)}</b><span>${c.i + 1}/${v.e.length}</span><button data-cx="vfin" aria-label="Leave the journey">✕</button></div>
    <div class="cx-ve">${k ? thumb(k) : ''}<div>${l ? `<h3>${esc(l.nom)}</h3>` : ''}<p>${esc(e.t)}</p></div></div>
    <div class="cx-vb"><button class="btn sec" data-cx="vprec" ${c.i ? '' : 'disabled'}>Back</button><button class="btn sec" data-cx="vauto">${c.auto ? 'Pause' : 'Play'}</button><button class="btn" data-cx="${fin ? 'vfin' : 'vsuiv'}">${fin ? 'Finish' : 'Next'}</button></div>${c.i ? '' : `<p class="meta">${esc(v.note)}</p>`}`;
  c.voy.hidden = false; if (fin && !c.auto) c.tEtape = performance.now();
}
function etapeV(c, i, direct) {
  c.i = i; carteEtape(c); const e = c.v.e[i];
  if (direct || CALME) { c.pos = c.route.arrets[i]; majTrace(c); voler(c, ...e.xy, cadrageV(c, i)); arriveV(c); }
  else { c.marche = { a: c.pos, b: c.route.arrets[i], t: 0, d: Math.min(5, .9 + Math.abs(c.route.arrets[i] - c.pos) * c.min / 160) }; c.vit = null; c.vol = null; c.k0 = c.k; }
}
const cadrageV = (c, i) => { const v = c.v.e, o = v[Math.min(v.length - 1, i + 1)].xy, a = v[i].xy, d = Math.hypot(o[0] - a[0], o[1] - a[1]) || 400; return Math.max(c.min * 1.25, Math.min(c.min * 3.2, Math.min(c.L, c.Hh) * .5 / Math.max(d, 200))); };
function majTrace(c) { const p = c.svg.querySelector('.r1'); if (p) p.setAttribute('stroke-dasharray', `${(c.pos / (c.route.L || 1) * 1000).toFixed(2)} 1001`); }
function avanceVoyageur(c, dt) {
  const m = c.marche; m.t = Math.min(1, m.t + dt / m.d); const u = m.t * m.t * (3 - 2 * m.t); c.pos = m.a + (m.b - m.a) * u; majTrace(c);
  const [x, y] = surRoute(c.route, c.pos), k1 = cadrageV(c, c.i), [sx, sy] = centreLibre(c), f = 1 - Math.exp(-dt * 3.2);
  const cx = (sx - c.x) / c.k, cy = (sy - c.y) / c.k; poser(c, cx + (x - cx) * f, cy + (y - cy) * f, c.k * Math.exp(Math.log(k1 / c.k) * f * .5), sx, sy);
  if (m.t >= 1) { c.marche = null; voler(c, x, y, k1, .6); arriveV(c); }
}
function arriveV(c) {
  const e = c.v.e[c.i], l = e.l && lieuDe(c.p, e.l); if (l) ambiance(AMB_LIEU[l.id] || AMB_KIND[l.k]); if (c.i) son('carte');
  if (c.auto) { clearTimeout(c.auto); if (c.i < c.v.e.length - 1) c.auto = setTimeout(() => c.el.isConnected && c.auto && etapeV(c, c.i + 1), 2600 + e.t.length * 45); else { c.auto = false; carteEtape(c); } }
}
function finVoyage() {
  const c = CX, v = c.v, cle = c.p.id + ':' + v.id, bout = c.i === v.e.length - 1; clearTimeout(c.auto); c.auto = false; c.marche = null; c.v = null; c.route = null; c.voy.hidden = true; c.svg.innerHTML = ''; c.el.classList.remove('voyage'); tri(c); vuePlace(c);
  if (bout && !S.voyages[cle]) { S.voyages[cle] = 1; save(); gainXP(25, 'Journey'); gagnerMonnaie(10); son('succes'); toast(`Journey complete: ${esc(v.nom)} · +25 XP`); verifSucces(); }
}

/* ----- Effets animés, dessinés dans le repère de la carte ----- */
function effetsPlanche(p) {
  const r = Math.random, em = (type, x, y, w, h, n) => ({ type, x, y, w, h, q: Array.from({ length: CALME ? 0 : n }, () => ({ u: r(), v: r(), t: r(), s: .5 + r() })) });
  return ({
    yggdrasil: () => [em('etoile', 0, 0, 3000, 1300, 60), em('feuille', 500, 100, 2000, 1700, 26), em('braise', 2050, 2500, 700, 700, 46), em('braise', 330, 1950, 380, 330, 16), em('neige', 220, 2600, 760, 760, 46), em('ame', 1100, 2950, 800, 560, 14), em('corbeau', 1500, 330, 520, 170, 2), em('ecureuil', 1500, 2380, 0, 560, 1)],
    cosmos: () => [em('etoile', 0, 0, 3000, 800, 55), em('or', 1050, 330, 900, 560, 34), em('ame', 850, 3000, 1000, 700, 30), em('braise', 1000, 4100, 1000, 640, 60), em('braise', 1690, 2920, 260, 1150, 26)],
    viking: () => [em('nuage', 0, 0, 3600, 2845, 9), em('oiseau', 0, 0, 3600, 2845, 7), em('serpent', 560, 1560, 0, 0, 1), em('drakkar', 0, 0, 0, 0, 2), em('neige', 2100, 300, 650, 900, 26)],
    egee: () => [em('nuage', 0, 0, 3840, 2134, 5), em('oiseau', 0, 0, 3840, 2134, 6), em('fumee', 768, 1330, 0, 0, 14), em('dauphin', 1230, 1790, 0, 0, 3), em('triere', 0, 0, 0, 0, 2)],
    nile: () => [em('nuage', 0, 0, 3200, 4078, 6), em('oiseau', 0, 0, 3200, 4078, 9)],
    japan: () => [em('nuage', 0, 0, 3600, 3173, 6), em('oiseau', 0, 0, 3600, 3173, 7), em('petale', 0, 0, 3600, 3173, 34), em('fumee', 2618, 1712, 0, 0, 5)],
    heavens: () => [em('etoile', 0, 0, 3000, 1500, 70), em('petale', 0, 0, 3000, 2700, 26), em('or', 1250, 1130, 520, 330, 26), em('bulle', 90, 2950, 1450, 1500, 34), em('ame', 1850, 3200, 900, 420, 14), em('braise', 2290, 4240, 330, 260, 34)],
    duat: () => [em('etoile', 0, 0, 3000, 1250, 60), em('or', 2430, 1000, 520, 420, 24), em('or', 1300, 1700, 420, 480, 16), em('ame', 1100, 2350, 750, 300, 8), em('braise', 1270, 2820, 480, 300, 44), em('braise', 1930, 2540, 520, 220, 34), em('ame', 1060, 3330, 900, 500, 16), em('or', 1310, 4080, 380, 330, 30)]
  }[p.id] || (() => []))();
}
const TOURS = { drakkar: [[[1390, 1330], [1700, 1240], [1880, 1450], [1750, 1700], [1480, 1650]], [[760, 800], [1000, 1180], [1330, 1200], [1180, 880], [900, 620]]], triere: [[[1980, 1750], [2280, 1790], [2500, 1780], [2350, 1900], [2050, 1880]], [[2350, 660], [2700, 700], [3080, 640], [2900, 480], [2450, 480]]] };
function dessinFX(c, dt) {
  const { g, d, L, Hh, k, x, y, t } = c; g.setTransform(d, 0, 0, d, 0, 0); g.clearRect(0, 0, L, Hh);
  const X = a => x + a * k, Y = a => y + a * k, vu = (a, b, m = 40) => a > -m && b > -m && a < L + m && b < Hh + m, e = Math.max(.55, Math.min(1.5, k / c.min * .55));
  for (const f of c.fx) for (const [i, q] of f.q.entries()) {
    const T = t * q.s;
    if (f.type === 'etoile') { const a = X(f.x + q.u * f.w), b = Y(f.y + q.v * f.h); if (!vu(a, b)) continue; const al = Math.max(0, Math.sin(T * 1.3 + q.t * 9)) ** 3; g.fillStyle = `rgba(255,245,215,${al * .85})`; g.beginPath(); g.arc(a, b, 1.4 * e * q.s, 0, 7); g.fill(); if (al > .7) { g.strokeStyle = `rgba(255,245,215,${(al - .7) * 1.6})`; g.lineWidth = .8; const s = 6 * e * q.s; g.beginPath(); g.moveTo(a - s, b); g.lineTo(a + s, b); g.moveTo(a, b - s); g.lineTo(a, b + s); g.stroke(); } }
    else if (f.type === 'braise' || f.type === 'or') { const z = (q.t + T * (f.type === 'or' ? .05 : .13)) % 1, a = X(f.x + (q.u + Math.sin(T * 1.7 + q.v * 9) * .03) * f.w), b = Y(f.y + f.h * (1 - z) * (.4 + .6 * q.v) + f.h * .1); if (!vu(a, b)) continue; const al = Math.sin(Math.PI * z) * .9; g.fillStyle = f.type === 'or' ? `rgba(255,226,140,${al * .8})` : `rgba(255,${120 + 90 * (1 - z) | 0},50,${al})`; g.beginPath(); g.arc(a, b, (f.type === 'or' ? 1.5 : 1.9) * e * q.s, 0, 7); g.fill(); g.globalAlpha = .22; g.beginPath(); g.arc(a, b, 5 * e * q.s, 0, 7); g.fill(); g.globalAlpha = 1; }
    else if (f.type === 'petale') { const z = (q.t + T * .022) % 1, a = X(f.x + ((q.u + z * .25 + Math.sin(T * .7 + q.v * 9) * .012) % 1) * f.w), b = Y(f.y + z * f.h); if (!vu(a, b)) continue; const s = 4.6 * e * q.s; g.save(); g.translate(a, b); g.rotate(T * .9 + q.v * 6); g.scale(1, .35 + .65 * Math.abs(Math.cos(T * 1.3 + q.u * 7))); g.globalAlpha = Math.min(1, Math.sin(Math.PI * z) * 2) * .9; g.fillStyle = q.v > .5 ? '#f6b3c6' : '#fbd7e0'; g.beginPath(); g.moveTo(0, s); g.quadraticCurveTo(-s, 0, -s * .35, -s); g.lineTo(0, -s * .7); g.lineTo(s * .35, -s); g.quadraticCurveTo(s, 0, 0, s); g.fill(); g.restore(); }
    else if (f.type === 'bulle') { const z = (q.t + T * .035) % 1, a = X(f.x + q.u * f.w + Math.sin(T * 1.5 + q.v * 9) * 14), b = Y(f.y + (1 - z) * f.h); if (!vu(a, b)) continue; g.strokeStyle = `rgba(200,240,248,${Math.sin(Math.PI * z) * .75})`; g.lineWidth = 1; g.beginPath(); g.arc(a, b, (1.6 + 2.6 * q.v) * e, 0, 7); g.stroke(); }
    else if (f.type === 'neige' || f.type === 'feuille') { const z = (q.t + T * .06) % 1, a = X(f.x + (q.u + Math.sin(T + q.v * 9) * .05) * f.w), b = Y(f.y + z * f.h); if (!vu(a, b)) continue; const al = Math.sin(Math.PI * z); if (f.type === 'neige') { g.fillStyle = `rgba(240,248,255,${al * .9})`; g.beginPath(); g.arc(a, b, 1.7 * e * q.s, 0, 7); g.fill(); } else { g.save(); g.translate(a, b); g.rotate(T * 1.4 + q.v * 6); g.scale(1, Math.cos(T * 2 + q.u * 7)); g.fillStyle = `rgba(${150 + 90 * q.u | 0},${165 + 30 * q.v | 0},70,${al * .95})`; g.beginPath(); g.ellipse(0, 0, 5 * e * q.s, 2.3 * e * q.s, 0, 0, 7); g.fill(); g.restore(); } }
    else if (f.type === 'ame') { const z = (q.t + T * .035) % 1, a = X(f.x + ((q.u + z * .5) % 1) * f.w), b = Y(f.y + q.v * f.h + Math.sin(T * .8 + q.u * 9) * 26); if (!vu(a, b)) continue; const al = Math.sin(Math.PI * z) * .6, s = 9 * e * q.s, gr = g.createRadialGradient(a, b, 0, a, b, s); gr.addColorStop(0, `rgba(205,232,255,${al})`); gr.addColorStop(1, 'rgba(205,232,255,0)'); g.fillStyle = gr; g.beginPath(); g.ellipse(a, b, s * .7, s * 1.3, 0, 0, 7); g.fill(); }
    else if (f.type === 'nuage') { const a = X((q.u * (f.w + 1400) + T * 16) % (f.w + 1400) - 700), b = Y(f.y + q.v * f.h), s = (190 + 170 * q.s) * k, al = Math.min(1, 1.15 - (k / c.min - 1) * .32); if (al <= .02 || !vu(a, b, s * 2)) continue; nuage(c, i); g.globalAlpha = al * .3; g.drawImage(c.ombre[i % 3], a - s + 50 * k, b - s / 2 + 70 * k, s * 2, s); g.globalAlpha = al * .8; g.drawImage(c.nuages[i % 3], a - s, b - s / 2, s * 2, s); g.globalAlpha = 1; }
    else if (f.type === 'oiseau' || f.type === 'corbeau') { const an = T * (f.type === 'corbeau' ? .28 : .16) + q.t * 7, R = f.type === 'corbeau' ? 1 : 150 + 120 * q.s, cx = f.type === 'corbeau' ? f.x : q.u * f.w, cy = f.type === 'corbeau' ? f.y : q.v * f.h, a = X(cx + Math.cos(an + i * Math.PI) * (f.type === 'corbeau' ? f.w : R)), b = Y(cy + Math.sin(an + i * Math.PI) * (f.type === 'corbeau' ? f.h : R * .5)); if (!vu(a, b)) continue; const s = (f.type === 'corbeau' ? 11 : 6) * e, w = Math.sin(T * 7 + q.u * 9) * .6, dir = -Math.sin(an + i * Math.PI) > 0 ? 1 : -1; g.strokeStyle = g.fillStyle = f.type === 'corbeau' ? '#0a0b10' : 'rgba(255,255,255,.9)'; g.lineWidth = f.type === 'corbeau' ? 2.6 * e : 1.5 * e; g.beginPath(); g.moveTo(a - s, b - w * s); g.quadraticCurveTo(a - s * .4, b - s * .35 - w * s * .5, a, b); g.quadraticCurveTo(a + s * .4, b - s * .35 - w * s * .5, a + s, b - w * s); g.stroke(); if (f.type === 'corbeau') { g.beginPath(); g.ellipse(a + 2 * dir * e, b + 1, 5 * e, 2.4 * e, 0, 0, 7); g.fill(); } }
    else if (f.type === 'ecureuil') { const z = Math.abs((T * .035 + q.t) % 2 - 1), a = X(f.x + Math.sin(z * 21) * 60), b = Y(f.y + z * f.h); if (!vu(a, b)) continue; const s = 6 * e, m = (T * .035 + q.t) % 2 < 1 ? 1 : -1; g.save(); g.translate(a, b); g.scale(1, m); g.fillStyle = '#d9722e'; g.beginPath(); g.ellipse(0, 0, s * .45, s, 0, 0, 7); g.arc(0, -s * 1.15, s * .42, 0, 7); g.fill(); g.strokeStyle = '#f0964e'; g.lineWidth = s * .55; g.lineCap = 'round'; g.beginPath(); g.moveTo(0, s * .8); g.quadraticCurveTo(s * 1.2, s * 1.4, s * .6 + Math.sin(T * 9) * 2, s * 2.3); g.stroke(); g.restore(); }
    else if (f.type === 'soleil') { const an = Math.PI * (1 - (T * .018 + .35) % 1), a = X(f.x + Math.cos(an) * -f.w), b = Y(f.y - Math.sin(an) * f.h); if (!vu(a, b, 120)) continue; const s = 70 * e, gr = g.createRadialGradient(a, b, 0, a, b, s); gr.addColorStop(0, 'rgba(255,246,200,.95)'); gr.addColorStop(.16, 'rgba(255,214,110,.75)'); gr.addColorStop(1, 'rgba(255,180,70,0)'); g.fillStyle = gr; g.beginPath(); g.arc(a, b, s, 0, 7); g.fill(); g.strokeStyle = 'rgba(255,230,150,.55)'; g.lineWidth = 1.3; for (let j = 0; j < 12; j++) { const w = j * Math.PI / 6 + T * .2; g.beginPath(); g.moveTo(a + Math.cos(w) * 15 * e, b + Math.sin(w) * 15 * e); g.lineTo(a + Math.cos(w) * (25 + 5 * Math.sin(T * 3 + j)) * e, b + Math.sin(w) * (25 + 5 * Math.sin(T * 3 + j)) * e); g.stroke(); } }
    else if (f.type === 'fumee') { const z = (q.t + T * .08) % 1, a = X(f.x + z * z * 130 + Math.sin(T + q.u * 9) * 8 * z), b = Y(f.y - z * 190), s = (8 + 40 * z) * k * 1.2; if (!vu(a, b, 90)) continue; g.fillStyle = z < .12 ? 'rgba(255,140,60,.55)' : `rgba(70,60,56,${(1 - z) * .34})`; g.beginPath(); g.arc(a, b, s, 0, 7); g.fill(); }
    else if (f.type === 'serpent') { for (let j = 0; j < 5; j++) { const w = T * .8 - j * .62, h = Math.sin(w); if (h <= 0) continue; const a = X(f.x + j * 74 + Math.sin(T * .1) * 160), b = Y(f.y + Math.sin(T * .07) * 80), s = 36 * k * 1.25; if (!vu(a, b, 80)) continue; g.strokeStyle = '#25463f'; g.lineWidth = s * .52; g.lineCap = 'butt'; g.beginPath(); g.arc(a, b, s * h, Math.PI, 0); g.stroke(); g.strokeStyle = '#7fae8d'; g.lineWidth = s * .12; g.setLineDash([s * .16, s * .12]); g.beginPath(); g.arc(a, b, s * h + s * .14, Math.PI, 0); g.stroke(); g.setLineDash([]); g.strokeStyle = 'rgba(235,248,252,.75)'; g.lineWidth = 1.6; g.beginPath(); g.ellipse(a, b, s * (h + .55), s * .2, 0, 0, 7); g.stroke(); } }
    else if (f.type === 'dauphin') { const z = (T * .22 + q.t) % 1; if (z > .42) continue; const w = z / .42 * Math.PI, a = X(f.x + i * 90 + z * 190 + Math.floor(T * .22 + q.t) % 5 * 130), b = Y(f.y + i * 34 - Math.sin(w) * 46), s = 13 * Math.max(.7, e); if (!vu(a, b)) continue; g.save(); g.translate(a, b); g.rotate(-Math.cos(w) * .9); g.fillStyle = '#34505f'; g.beginPath(); g.moveTo(-s, 0); g.quadraticCurveTo(0, -s * .85, s * 1.1, .1 * s); g.quadraticCurveTo(0, s * .25, -s, 0); g.moveTo(-s, 0); g.lineTo(-s * 1.45, -s * .3); g.lineTo(-s * 1.4, s * .35); g.moveTo(-s * .1, -s * .4); g.lineTo(-s * .35, -s * .85); g.lineTo(s * .25, -s * .4); g.fill(); g.restore(); }
    else if (f.type === 'drakkar' || f.type === 'triere') { const R = TOURS[f.type][i], z = (t * .012 + q.t) % 1 * R.length, j = z | 0, u = z - j, P4 = [-1, 0, 1, 2].map(o => R[(j + o + R.length) % R.length]), pt = u => [0, 1].map(m => .5 * (2 * P4[1][m] + (P4[2][m] - P4[0][m]) * u + (2 * P4[0][m] - 5 * P4[1][m] + 4 * P4[2][m] - P4[3][m]) * u * u + (3 * P4[1][m] - P4[0][m] - 3 * P4[2][m] + P4[3][m]) * u ** 3)), o = pt(u), n = pt(Math.min(1, u + .02)), a = X(o[0]), b = Y(o[1]); if (vu(a, b)) bateau(g, a, b, 15 * Math.max(.75, e), n[0] >= o[0] ? 1 : -1, f.type === 'triere', t + i); }
  }
  if (c.route) { const [a, b, s] = surRoute(c.route, c.pos); if (Math.abs(s) > .5) c.sens = s > 0 ? 1 : -1; const A = X(a), B = Y(b); g.fillStyle = c.v.c; g.globalAlpha = .28 + .14 * Math.sin(t * 4); g.beginPath(); g.arc(A, B, 24, 0, 7); g.fill(); g.globalAlpha = 1; if (['odysseus', 'argonauts'].includes(c.v.id)) bateau(g, A, B - 4, 21, c.sens || 1, true, t); else { g.beginPath(); g.arc(A, B, 8, 0, 7); g.fill(); g.strokeStyle = '#fff8e2'; g.lineWidth = 2.5; g.stroke(); } }
}
function bateau(g, x, y, s, dir, grec, t) {
  g.save(); g.translate(x, y + Math.sin(t * 2) * 1.2); g.scale(dir, 1); g.rotate(Math.sin(t * 1.6) * .05);
  g.strokeStyle = 'rgba(240,250,255,.6)'; g.lineWidth = 1.3; g.beginPath(); g.moveTo(-s * 1.7, s * .42); g.quadraticCurveTo(0, s * .7, s * 1.3, s * .4); g.stroke();
  g.fillStyle = grec ? '#5a2d1c' : '#3d2817'; g.beginPath(); g.moveTo(-s, -s * .12); g.quadraticCurveTo(-s * 1.25, -s * .5, -s * 1.02, -s * .78); g.quadraticCurveTo(-s * 1.05, s * .42, 0, s * .45); g.quadraticCurveTo(s * 1.02, s * .42, s * 1.12, grec ? -s * .2 : -s * .85); g.quadraticCurveTo(s * .85, -s * .12, s * .8, -s * .02); g.closePath(); g.fill();
  if (grec) { g.fillStyle = '#fff'; g.beginPath(); g.arc(s * .82, s * .1, s * .1, 0, 7); g.fill(); g.fillStyle = '#111'; g.beginPath(); g.arc(s * .84, s * .1, s * .05, 0, 7); g.fill(); } else for (let i = 0; i < 5; i++) { g.fillStyle = i % 2 ? '#c8463a' : '#d9ae4f'; g.beginPath(); g.arc(-s * .62 + i * s * .3, s * .06, s * .13, 0, 7); g.fill(); }
  g.strokeStyle = '#2b1a0e'; g.lineWidth = s * .08; g.beginPath(); g.moveTo(0, 0); g.lineTo(0, -s * 1.5); g.stroke();
  g.fillStyle = grec ? '#efe3c6' : '#e9dfcf'; const v = Math.sin(t * 1.3) * s * .06; g.beginPath(); g.moveTo(-s * .62, -s * 1.42); g.lineTo(s * .62, -s * 1.42); g.quadraticCurveTo(s * .88 + v, -s * .8, s * .58, -s * .3); g.lineTo(-s * .58, -s * .3); g.quadraticCurveTo(-s * .36 + v, -s * .8, -s * .62, -s * 1.42); g.fill();
  if (!grec) { g.fillStyle = '#b8362c'; for (const a of [-.42, .02, .42]) { g.beginPath(); g.moveTo(s * a, -s * 1.42); g.lineTo(s * (a + .2), -s * 1.42); g.quadraticCurveTo(s * (a + .42) + v, -s * .8, s * (a + .18), -s * .3); g.lineTo(s * a, -s * .3); g.quadraticCurveTo(s * (a + .22) + v, -s * .8, s * a, -s * 1.42); g.fill(); } }
  g.restore();
}
function nuage(c) {
  if (c.nuages) return; c.nuages = []; c.ombre = [];
  for (let n = 0; n < 3; n++) for (const l of [c.nuages, c.ombre]) {
    const v = document.createElement('canvas'); v.width = 400; v.height = 200; const g = v.getContext('2d'); let a = 7 + n * 31; const r = () => (a = (a * 16807) % 2147483647) / 2147483647; for (let i = 0; i < 9; i++) r();
    for (let i = 0; i < 46; i++) { const u = r() * 2 - 1, x = 200 + u * 140, y = 112 + (r() - .62) * 74 * (1 - u * u), R = 20 + 34 * r() * (1 - u * u * .7), gr = g.createRadialGradient(x, y, 0, x, y, R), k = l === c.ombre ? '10,20,30' : r() > .3 ? '255,255,255' : '214,224,234'; gr.addColorStop(0, `rgba(${k},.5)`); gr.addColorStop(1, `rgba(${k},0)`); g.fillStyle = gr; g.fillRect(x - R, y - R, 2 * R, 2 * R); }
    l.push(v);
  }
}

/* ----- Épopées : suivre un héros, deviner ses choix ----- */
function vEpopees() {
  return `<a class="retour" href="#jeux">← Games</a><h1>Sagas</h1><p>Walk beside a hero, place after place. At each stop, guess what they do. The story never changes, but good guesses win their favour.</p><div class="grille sagas">${D.epopees.map(q => { const s = S.epo[q.id], r = S.epoRun?.id === q.id; return `<a class="carte" href="#epopee-${q.id}">${thumb(q.img)}<div><h3>${esc(q.nom)}</h3><p>${esc(q.sous)}</p><span class="badge">${r ? `In progress · ${S.epoRun.i + 1}/${q.e.length}` : s ? `Best: ${s}/${q.e.length}` : `${q.e.length} steps`}</span></div></a>`; }).join('')}</div>`;
}
function debutQ(c) {
  const q = c.q; c.v = { id: q.id, c: MOI().trace, e: q.e.map(e => ({ ...e, xy: lieuDe(c.p, e.l).xy })) }; c.pos = 0; tracer(c, c.v); tri(c);
  const r = S.epoRun?.id === q.id ? S.epoRun : null;
  panneau(`${figure(q.img)}<p class="meta">Saga · ${q.e.length} steps</p><h2>${esc(q.nom)}</h2><p>${inl(q.intro)}</p><p class="meta">Based on: ${esc(q.source)}</p><p><button class="btn" data-qx="${r ? 'reprendre' : 'debut'}">${r ? `Continue at step ${r.i + 1}` : 'Set out'}</button>${r ? ' <button class="btn sec" data-qx="debut">Start again</button>' : ''}</p>`);
}
function etapeQ(c) {
  const q = c.q, r = S.epoRun, e = q.e[r.i], o = shuffle([0, 1, 2]); c.i = r.i;
  panneau(`<p class="cx-prog" aria-label="Step ${r.i + 1} of ${q.e.length}">${q.e.map((_, i) => `<i class="${i < r.i ? (r.s[i] ? 'ok' : 'ko') : i === r.i ? 'ici' : ''}"></i>`).join('')}</p><p class="meta">${esc(lieuDe(c.p, e.l).nom)}</p><h2>${esc(e.titre)}</h2><p class="cx-t">${esc(e.t)}</p><p><b>${esc(e.q)}</b></p><div class="options cx-ch">${o.map(k => `<button data-qc="${k}">${esc(e.c[k])}</button>`).join('')}</div><div class="cx-rep"></div>`);
  const b = c.route.arrets[r.i]; if (r.i && b !== c.pos && !CALME) { c.marche = { a: c.pos, b, t: 0, d: Math.min(4, 1 + Math.abs(b - c.pos) * c.min / 180) }; son('voile'); } else { c.pos = b; majTrace(c); voler(c, ...lieuDe(c.p, e.l).xy, cadrageV(c, r.i)); if (r.i) son('page'); ambiance(AMB_LIEU[e.l] || AMB_KIND[lieuDe(c.p, e.l).k]); }
}
function choixQ(c, k, b) {
  const q = c.q, r = S.epoRun, e = q.e[r.i], z = c.pan.querySelector('.cx-ch'); if (z.dataset.fait) return; z.dataset.fait = 1; const ok = k === 0;
  z.querySelectorAll('button').forEach(x => { x.disabled = true; if (x.dataset.qc === '0') x.classList.add('bon'); }); if (!ok) b.classList.add('faux');
  r.s[r.i] = ok ? 1 : 0; r.i++; if (ok) { J.total.bonnes++; evt('bonnes'); gainXP(S.epo[q.id] === undefined ? 6 : 1); } save(); saveJ(); son(ok ? 'hit' : 'faux');
  const rep = c.pan.querySelector('.cx-rep'); rep.innerHTML = `<p class="expl"><b>${ok ? 'You know your hero.' : 'Not this time.'}</b> ${esc(e.r)}</p><p><button class="btn" data-qx="suite">${r.i < q.e.length ? 'Continue' : 'The end'}</button></p>`; rep.scrollIntoView({ block: 'nearest', behavior: CALME ? 'auto' : 'smooth' });
}
function finQ(c) {
  const q = c.q, r = S.epoRun, n = r.s.reduce((a, b) => a + b, 0), t = q.e.length, neuf = S.epo[q.id] === undefined, parfait = n === t && (S.epo[q.id] ?? 0) < t;
  S.epo[q.id] = Math.max(S.epo[q.id] || 0, n); S.epoRun = null; if (parfait) S.tcg.bonusPack = (S.tcg.bonusPack || 0) + 1; save(); gainXP(neuf ? 80 : 15, 'Saga'); gagnerMonnaie(neuf ? 40 : 8); son('victoire'); verifSucces();
  panneau(`${figure(q.img)}<p class="meta">Saga complete</p><h2>${esc(q.nom)}</h2><p>${esc(q.fin)}</p><p><b>${n}/${t}</b> choices guessed. ${n === t ? 'Perfect: the hero could not have done it without you.' : n * 2 >= t ? 'A worthy companion.' : 'The road was hard. Try again with the lessons in mind.'}${parfait ? ' <b>+1 card pack</b>' : ''}</p><p class="meta">Based on: ${esc(q.source)}</p><p><a class="btn" href="#epopees">Other sagas</a> <button class="btn sec" data-qx="debut">Play again</button></p>`);
  voler(c, c.p.W / 2, c.p.H / 2, c.min * 1.2, 1.8);
}

/* ----- Commandes ----- */
app.addEventListener('click', e => {
  const c = CX; if (!c?.el?.isConnected || !e.target.closest('.cx')) return; const at = s => e.target.closest(s);
  let b;
  if (b = at('[data-voy]')) return lancerVoyage(b.dataset.voy);
  if (b = at('[data-aller]')) return ouvrirLieu(b.dataset.aller);
  if (b = at('[data-filtre]')) { c.filtre = b.dataset.filtre || null; tri(c); vuePlace(c); return legende(); }
  if (b = at('[data-qc]')) return choixQ(c, +b.dataset.qc, b);
  if (b = at('[data-qx]')) { const x = b.dataset.qx; if (x === 'debut') { if (S.epoRun && S.epoRun.id !== c.q.id && !confirm('Another saga is in progress. Leave it and start this one?')) return; S.epoRun = { id: c.q.id, i: 0, s: [] }; c.pos = 0; save(); } if (x === 'suite' && S.epoRun.i >= c.q.e.length) return finQ(c); if (x === 'reprendre' && S.epoRun.i >= c.q.e.length) return finQ(c); return etapeQ(c); }
  if (!(b = at('[data-cx]'))) return;
  ({ plus: () => zoomer(c, 1.6, undefined, undefined, true), moins: () => zoomer(c, 1 / 1.6, undefined, undefined, true), tout: () => voler(c, c.p.W / 2, c.p.H / 2, c.min, .7), fermer: () => c.q ? location.hash = '#epopees' : fermerPan(), cherche: chercheLieu, voyages: () => { if (c.v) finVoyage(); listeVoyages(); }, legende, traque: () => { if (c.v) finVoyage(); trListe(); }, tq: tqPanneau,
    suivant: () => { const n = c.p.lieux.filter(l => !S.lieux[c.p.id + ':' + l.id]).sort((a, z) => a.n - z.n)[0]; if (n) ouvrirLieu(n.id); },
    vsuiv: () => etapeV(c, c.i + 1), vprec: () => etapeV(c, c.i - 1), vfin: () => { if (b.classList.contains('btn') && performance.now() - c.tEtape < 450) return; finVoyage(); },
    vauto: () => { if (c.auto) { clearTimeout(c.auto); c.auto = false; carteEtape(c); } else { c.auto = 1; if (c.i >= c.v.e.length - 1) { c.pos = 0; etapeV(c, 0, true); } else etapeV(c, c.i + 1); } } })[b.dataset.cx]?.();
});
VUES_PLUS.carte = () => vAtlas('carte'); APRES_PLUS.carte = apresAtlas; VUES_PLUS.epopees = vEpopees;
// Appelé une fois les données chargées : une adresse par carte, par lieu et par épopée.
function prepAtlas() {
  const v = h => { VUES_PLUS[h] = () => vAtlas(h); APRES_PLUS[h] = apresAtlas; };
  D.cartes.planches.forEach(p => { v('carte-' + p.id); p.lieux.forEach(l => v(`carte-${p.id}-${l.id}`)); }); D.epopees.forEach(q => v('epopee-' + q.id));
}
JEUX_PLUS.unshift(['epopees', 'Sagas', 'Walk beside a hero on the map and guess what they do next.']);
SUCCES.push(['cartographer', 'Cartographer', 'Discover every place on one map.', () => Object.keys(S.planches).some(k => !k.includes(':'))],
  ['navigator', 'Navigator', 'Follow 5 journeys to the end.', () => Object.keys(S.voyages).length >= 5],
  ['companion', 'Hero’s Companion', 'Finish a saga without a single wrong guess.', () => D.epopees?.some(q => S.epo[q.id] === q.e.length)]);
