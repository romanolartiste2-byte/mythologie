/* Pixel art vivant : versions animées (img/anim), et effets dessinés à la vitesse de l'écran par-dessus les scènes.
   L'image fixe reste le secours quand l'animation manque (hors ligne) ou quand le système demande moins de mouvement. */
const AV_FIXE = new Set(['hod', 'oedipus', 'tiresias']); // aveugles : rien à faire cligner
const vif = (src, secours, c, l, h, plus = '') => `<img class="${c}" src="${CALME ? secours : src}" ${CALME ? '' : `onerror="this.onerror=null;this.src='${secours}'"`} width="${l}" height="${h}" alt="" ${plus}>`;
const avatarVif = (id, c = '') => AV_FIXE.has(id) ? avatar(id, c) : vif(`img/anim/av-${esc(id)}.webp`, `img/avatars/${esc(id)}.webp`, `av-px ${c}`, 168, 168, 'decoding="async"');

/* Les petits portraits s'animent quand on passe dessus : un seul à la fois, pour ménager le téléphone. */
if (!CALME) {
  let sur = null;
  const pause = () => { if (sur?.im.isConnected) sur.im.src = sur.src; sur = null; };
  document.addEventListener('pointerover', e => {
    const im = e.target.closest('a,button')?.querySelector('img.av-px'); if (im === sur?.im) return; pause();
    const m = im && /img\/avatars\/([\w-]+)\.webp$/.exec(im.getAttribute('src')); if (!m || AV_FIXE.has(m[1])) return;
    sur = { im, src: im.getAttribute('src') }; const t = new Image(); t.onload = () => { if (sur?.im === im) im.src = t.src; }; t.src = `img/anim/av-${m[1]}.webp`;
  });
}

/* Ambiances : couleurs, nombre, vitesse (largeurs de scène par seconde), balancement */
const FX_AIR = {
  feu: { c: ['#ffd76a', '#ff9a3c', '#e2502a'], n: 22, vx: .01, vy: -.09, b: .012 },
  neige: { c: ['#ffffff', '#cfe6f5', '#9cc3dd'], n: 26, vx: -.03, vy: .06, b: .014 },
  mer: { c: ['#d8fbff', '#8fe0e6', '#4fa9bd'], n: 18, vx: .015, vy: -.05, b: .016 },
  brume: { c: ['#c9f5c0', '#8fd39a', '#5a9a77'], n: 18, vx: .025, vy: -.025, b: .02 },
  or: { c: ['#fff3c0', '#f0c75a', '#c9922e'], n: 16, vx: .008, vy: -.03, b: .012 },
};
const FX_DE = {
  feu: 'surt chimera typhon cerberus garm fafnir talos nidhogg kronos erinyes gigantes',
  neige: 'ymir thrym thjazi fenrir skoll-hati utgarda-loki icelands-guardians',
  mer: 'jormungand scylla-charybdis lyngbakr hafgufa trojan-sea-monster',
  brume: 'hydra medusa python glam mara thanatos lejre-beast thora-serpent grafvitnir-snakes ladon sphinx',
};
const airDe = id => Object.keys(FX_DE).find(k => FX_DE[k].split(' ').includes(id.replace('-reborn', ''))) || 'or';

const FXS = new Set(); let fxT = 0, fxOn = false;
function fxPose(el) {
  if (el.querySelector(':scope>.px-fx')) return;
  const im = el.querySelector('img'), id = /\/(?:m-)?([\w-]+?)(?:-[fh])?\.webp/.exec(im?.getAttribute('src') || '')?.[1]; if (!id) return;
  const cv = document.createElement('canvas'); cv.className = 'px-fx'; cv.setAttribute('aria-hidden', 'true'); el.append(cv);
  const air = FX_AIR[id === 'njord' ? 'mer' : id === 'hermes' ? 'or' : airDe(id)], doux = el.matches('.ec-scene') ? .5 : 1;
  const f = { el, cv, g: cv.getContext('2d'), air, W: 0, H: 0, e: [], p: Array.from({ length: Math.round(air.n * doux) }, () => ({ x: Math.random(), y: Math.random(), v: .6 + Math.random() * .9, f: Math.random() * 6.3, t: Math.random() < .25 ? 2 : 1, c: air.c[Math.floor(Math.random() * 3)] })) };
  FXS.add(f); el.fx = f; if (!fxOn) { fxOn = true; fxT = performance.now(); requestAnimationFrame(fxPas); }
}
/* Éclats : des pixels qui partent du point touché, retombent et rebondissent en bas de la scène */
function fxEclats(el, n, couleurs) {
  const f = el.fx; if (!f) return;
  for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, v = .15 + Math.random() * .55; f.e.push({ x: .5 + Math.cos(a) * .04, y: .24 + Math.sin(a) * .04, vx: Math.cos(a) * v, vy: Math.sin(a) * v - .2, d: .7 + Math.random() * .7, t: 0, s: 1 + Math.floor(Math.random() * 3), c: couleurs[i % couleurs.length] }); }
}
function fxPas(t) {
  const dt = Math.min(.05, (t - fxT) / 1000); fxT = t;
  for (const f of FXS) {
    if (!f.el.isConnected) { FXS.delete(f); continue; }
    const r = f.el.getBoundingClientRect(); if (document.hidden || r.bottom < 0 || r.top > innerHeight || !r.width) continue;
    const k = Math.min(2, devicePixelRatio || 1), W = Math.round(f.el.clientWidth * k), H = Math.round(f.el.clientHeight * k);
    if (W !== f.W || H !== f.H) { f.cv.width = f.W = W; f.cv.height = f.H = H; }
    const g = f.g, u = Math.max(2, W / 260), h = H / W; g.clearRect(0, 0, W, H);
    for (const q of f.p) {
      q.f += dt * 1.7; q.x += (f.air.vx * q.v + Math.cos(q.f) * f.air.b) * dt * 3; q.y += f.air.vy * q.v * dt / h; q.x = (q.x + 1) % 1; q.y = (q.y + 1) % 1;
      g.globalAlpha = Math.max(0, .75 * Math.sin(q.y * Math.PI) * (.65 + .35 * Math.sin(q.f * 2.3))); g.fillStyle = q.c; g.fillRect(q.x * W, q.y * H, u * q.t, u * q.t);
    }
    f.e = f.e.filter(q => (q.t += dt) < q.d);
    for (const q of f.e) { q.vy += 1.5 * dt; q.x += q.vx * dt; q.y += q.vy * dt; if (q.y > h - .01 && q.vy > 0) { q.y = h - .01; q.vy *= -.45; q.vx *= .7; } g.globalAlpha = Math.min(1, (1 - q.t / q.d) * 2.5); g.fillStyle = q.c; g.fillRect(q.x * W, q.y * W, u * q.s, u * q.s); }
    g.globalAlpha = 1;
  }
  if (FXS.size) requestAnimationFrame(fxPas); else fxOn = false;
}
if (!CALME) {
  const cible = '.boss-img.scene,.ec-scene';
  new MutationObserver(l => { for (const m of l) {
    if (m.type === 'childList') { for (const n of m.addedNodes) if (n.nodeType === 1) { if (n.matches(cible)) fxPose(n); n.querySelectorAll(cible).forEach(fxPose); } continue; }
    const el = m.target, avait = c => (m.oldValue || '').split(' ').includes(c), a = c => el.classList.contains(c) && !avait(c); if (!el.fx) continue;
    if (a('touche')) fxEclats(el, 34, ['#ffffff', '#ffe9b0', '#ff8a5c', '#d6433a']);
    if (a('attaque')) fxEclats(el, 16, ['#ff5a4f', '#7a1f2a', '#ffb08a']);
  } }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'], attributeOldValue: true });
  /* La scène suit doucement la souris */
  document.addEventListener('pointermove', e => { if (e.pointerType !== 'mouse') return; const el = e.target.closest?.('.boss-img.scene'); if (!el) return; const r = el.getBoundingClientRect(); el.style.setProperty('--px', ((.5 - (e.clientX - r.left) / r.width) * 1.6).toFixed(2) + '%'); el.style.setProperty('--py', ((.5 - (e.clientY - r.top) / r.height) * 1.6).toFixed(2) + '%'); }, { passive: true });
}
