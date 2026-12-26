/* Pixel art vivant : chaque scène est découpée en calques (img/calques : décor, personnage, yeux fermés, zones qui ondulent),
   déplacés en continu par la carte graphique, à la vitesse de l'écran. L'image fixe reste dessous : c'est elle qu'on voit
   sans WebGL ou quand le système demande moins de mouvement. */
const vif = (id, fixe, c, l, h, alt = '') => `<img class="${c}" src="${fixe}" data-gl="${id}" width="${l}" height="${h}" alt="${alt}">`;
/* Portraits : respiration et clignement en CSS (rien à calculer) */
const SANS_CLIN = new Set(['hod', 'oedipus', 'tiresias', 'chaos', 'aten']); // aveugles, et Chaos n'a pas d'yeux
const avatarVif = (id, c = '') => sansPortrait(id) ? '' : `<span class="av-px av-vif ${c}" style="--d:-${(id.length * 7 + id.charCodeAt(0)) % 40 / 10}s">${avatar(id)}${SANS_CLIN.has(id) ? '' : `<img class="clin" src="img/clins/${esc(id)}.webp" alt="" onerror="this.remove()">`}</span>`;

/* Ambiances : couleurs, nombre, vitesse (largeurs de scène par seconde), balancement */
const FX_AIR = {
  feu: { c: ['#ffd76a', '#ff9a3c', '#e2502a'], n: 22, vx: .01, vy: -.09, b: .012 },
  neige: { c: ['#ffffff', '#cfe6f5', '#9cc3dd'], n: 26, vx: -.03, vy: .06, b: .014 },
  mer: { c: ['#d8fbff', '#8fe0e6', '#4fa9bd'], n: 18, vx: .015, vy: -.05, b: .016 },
  brume: { c: ['#c9f5c0', '#8fd39a', '#5a9a77'], n: 18, vx: .025, vy: -.025, b: .02 },
  or: { c: ['#fff3c0', '#f0c75a', '#c9922e'], n: 16, vx: .008, vy: -.03, b: .012 },
};
const FX_DE = {
  feu: 'heavenly-dog sekhmet ammit surt chimera typhon cerberus garm fafnir talos nidhogg kronos erinyes gigantes',
  neige: 'ymir thrym thjazi fenrir skoll-hati utgarda-loki icelands-guardians',
  mer: 'nun maga undying-serpent jormungand scylla-charybdis lyngbakr hafgufa trojan-sea-monster umibozu jewel-dragon wani ningyo',
  brume: 'apophis shezmu hydra medusa python glam mara thanatos lejre-beast thora-serpent grafvitnir-snakes ladon sphinx nue tsuchigumo skeleton-of-soma eight-thunders',
};
const airDe = id => Object.keys(FX_DE).find(k => FX_DE[k].split(' ').includes(id.replace('-reborn', ''))) || 'or';
/* Souplesse : les serpents ondulent, les bêtes un peu, les géants de pierre presque pas */
const SOUPLE = { nue: .6, 'giant-centipede': 1.1, tsuchigumo: .7, nurikabe: .15, umibozu: 1, namazu: .8, 'skeleton-of-soma': .3, mikaboshi: .3, 'heavenly-dog': 1.2, 'jewel-dragon': 2.2, wani: 1.5, 'eight-thunders': .5, 'room-of-snakes': 1.8, ningyo: 1.2, jormungand: 2.6, python: 2.6, hydra: 2.4, ladon: 2.4, medusa: 1.2, typhon: 1.1, 'grafvitnir-snakes': 2.6, 'thora-serpent': 2.4, 'trojan-sea-monster': 2.2, 'scylla-charybdis': 1.6, fafnir: 1.4, 'nidhogg-reborn': 1.5, lyngbakr: .8, chimera: .9, cerberus: .8, erinyes: .8, 'icelands-guardians': .6, thjazi: .8, harpies: .8, talos: .15, mokkurkalfi: .2, hafgufa: .3, njord: .25, hermes: .25, thoth: .25, inari: .25, apophis: 2.6, 'undying-serpent': 2.6, maga: 1.1, nun: 1.2, 'serpent-of-the-ka': 2.4, 'winged-snakes': 1.6, 'many-faced-serpent': 2, 'gate-serpent-flame-face': 2.2, nehebkau: .8, 'long-necked-beasts': 1, 'great-cat-of-heliopolis': .6, 'gengen-wer': .4, 'tutu-of-kellis': .5, set: .5, shezmu: .4 };

const GL_V = `attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x,1.-a.y);gl_Position=vec4(a*2.-1.,0.,1.);}`;
const GL_F = `precision highp float;varying vec2 v;uniform sampler2D x;uniform vec2 T,A,O,C,K;uniform float t,m,s,e,h,z,cl;
vec4 lit(vec2 p,vec2 o){p=clamp(p,vec2(.5),T-.5);vec2 f=fract(p),b=floor(p);vec2 a=clamp(f/e,0.,.5)+clamp((f-1.)/e+.5,0.,.5);return texture2D(x,(clamp(b+a,vec2(.5),T-.5)+o)/A);}
void main(){vec2 p=T*.5+(v-.5)*T*C;float k=T.y/200.;
if(m<.5){p=(p-T*.5)/1.03+T*.5-K*k;vec4 z0=texture2D(x,(clamp(p,vec2(1.),T-1.)+T)/A);float w=z0.r,f=w*z0.g,q=w*(1.-z0.g);vec2 r=p/k;
p.x+=k*(f*(sin(r.y*.13+t*5.2)*1.3+sin(r.y*.07-t*3.1+r.x*.05)*1.2)+q*(sin(r.y*.45+t*1.5)*1.7+sin(r.y*.2-t*.9)));
p.y+=k*(f*(sin(r.x*.21+t*6.3)*1.8+sin(r.x*.11-t*4.1)*2.2+1.5)+q*sin(r.x*.05+t*1.2)*1.3);
vec4 c=lit(p,vec2(0.));c.rgb*=1.+f*.09*sin(t*7.+r.x*.03);gl_FragColor=c+vec4(vec3(h*.25)*c.a,0.);}
else if(m<1.5){float w=smoothstep(.97,.3,p.y/T.y);vec2 r=p/k;float b=sin(t*1.75);
p.x=T.x*.5+(p.x-T.x*.5)*(1.-.007*b*w);p=mix(p,vec2(T.x*.5,T.y*.6)+(p-vec2(T.x*.5,T.y*.6))/(1.+z),1.);
p+=k*vec2(w*w*(sin(t*.72)*1.6+K.x*.9)+s*w*(sin(r.y*.05-t*1.7+r.x*.018)+.5*sin(r.y*.03+r.x*.05+t*1.15)),w*b*1.9+w*K.y*.5+s*w*.7*sin(r.x*.045+t*1.4));
p.x+=k*h*w*7.*sin(t*34.);vec4 c=lit(p,vec2(T.x,0.));if(cl>.5){vec4 y=lit(p,vec2(0.,T.y));c=mix(c,vec4(y.rgb/max(y.a,.001),1.)*c.a,y.a);}
gl_FragColor=vec4(mix(c.rgb,vec3(c.a),min(1.,h*.75)),c.a);}
else{vec2 c0=O;float r=cos(t*2.1);p.y-=k*7.*sin(t*1.75);p.x=c0.x+(p.x-c0.x)/(sign(r+.0001)*max(abs(r),.16));if(abs(p.x-c0.x)>T.y*.075||abs(p.y-c0.y)>T.y*.06)discard;gl_FragColor=lit(p,vec2(0.,T.y*2.));}}`;
const GL_PV = `attribute vec4 p;attribute vec4 c;varying vec4 q;void main(){q=c;gl_Position=vec4(p.x*2.-1.,1.-p.y*2.,0.,1.);gl_PointSize=p.z;}`;
const GL_PF = `precision mediump float;varying vec4 q;void main(){gl_FragColor=vec4(q.rgb*q.a,q.a);}`;
const RVB = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255);

const MOT = new Map(); let motOn = false, motT = 0; // une scène = un moteur, réutilisé d'une question à l'autre
function moteur(id) {
  if (MOT.has(id)) { const m = MOT.get(id); MOT.delete(id); MOT.set(id, m); return m; }
  const cv = document.createElement('canvas'), g = cv.getContext('webgl', { alpha: true, antialias: false, depth: false, powerPreference: 'low-power' }); if (!g) return null;
  if (MOT.size > 3) { const [k, v] = [...MOT].find(([, v]) => !v.cv.isConnected) || [...MOT][0]; MOT.delete(k); v.cv.remove(); v.g.getExtension('WEBGL_lose_context')?.loseContext(); }
  const prog = (v, f, at) => { const p = g.createProgram(); for (const [k, s] of [[g.VERTEX_SHADER, v], [g.FRAGMENT_SHADER, f]]) { const o = g.createShader(k); g.shaderSource(o, s); g.compileShader(o); g.attachShader(p, o); } at.forEach((n, i) => g.bindAttribLocation(p, i, n)); g.linkProgram(p); return g.getProgramParameter(p, g.LINK_STATUS) ? p : null; };
  const P1 = prog(GL_V, GL_F, ['a']), P2 = prog(GL_PV, GL_PF, ['p', 'c']); if (!P1 || !P2) { console.warn('pixel art : dessin fixe', g.getError()); return null; }
  cv.className = 'px-gl'; cv.setAttribute('aria-hidden', 'true');
  const air = FX_AIR[id === 'njord' ? 'mer' : /^(hermes|thoth|inari)$/.test(id) ? 'or' : id === 'flamme' ? 'feu' : airDe(id)], n = id === 'flamme' ? 7 : /^(njord|hermes|thoth|inari)$/.test(id) ? 9 : air.n;
  const m = { id, cv, g, P1, P2, u: {}, air, W: 0, H: 0, pret: false, t: Math.random() * 20, coup: 9, att: 9, clin: 2, mx: 0, my: 0, kx: 0, ky: 0, e: [], vu: true,
    p: Array.from({ length: n }, () => ({ x: Math.random(), y: Math.random(), v: .6 + Math.random() * .9, f: Math.random() * 6.3, t: Math.random() < .25 ? 2 : 1, c: RVB(air.c[Math.floor(Math.random() * 3)]) })) };
  for (const k of ['T', 'A', 'O', 'C', 'K', 't', 'm', 's', 'e', 'h', 'z', 'cl']) m.u[k] = g.getUniformLocation(P1, k);
  m.b1 = g.createBuffer(); g.bindBuffer(g.ARRAY_BUFFER, m.b1); g.bufferData(g.ARRAY_BUFFER, new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]), g.STATIC_DRAW); m.b2 = g.createBuffer();
  g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA);
  const im = new Image(); im.onload = () => {
    g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); g.bindTexture(g.TEXTURE_2D, g.createTexture()); g.texImage2D(g.TEXTURE_2D, 0, g.RGBA, g.RGBA, g.UNSIGNED_BYTE, im);
    for (const [k, v] of [[g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE], [g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR]]) g.texParameteri(g.TEXTURE_2D, k, v);
    m.piece = /^(hermes|thoth)$/.test(id); m.A = [im.width, im.height]; m.T = [im.width / 2, im.height / (m.piece ? 3 : 2)]; m.pret = true; relancer();
  }; im.src = `img/calques/${id}.webp`;
  cv.addEventListener('webglcontextlost', () => { MOT.delete(id); cv.remove(); }); MOT.set(id, m); return m;
}
const glTailles = new ResizeObserver(l => l.forEach(x => { const m = x.target.mot; if (m) caler(m); })), glVus = new IntersectionObserver(l => l.forEach(x => { const m = x.target.mot; if (m) { m.vu = x.isIntersecting; relancer(); } }));
/* La surface se cale exactement sur l'image fixe */
function caler(m) {
  const i = m.im; if (!i?.isConnected) return; const l = i.offsetWidth, h = i.offsetHeight, k = Math.max(1, Math.min(2, devicePixelRatio || 1, 900 / l)); if (!l || !h) return;
  Object.assign(m.cv.style, { position: 'absolute', left: i.offsetLeft + 'px', top: i.offsetTop + 'px', width: l + 'px', height: h + 'px' }); m.W = m.cv.width = Math.round(l * k); m.H = m.cv.height = Math.round(h * k); if (m.pret) dessiner(m, 0);
}
function poser1(im) {
  const m = moteur(im.dataset.gl); if (!m) return; if (m.im) { glTailles.unobserve(m.im); glVus.unobserve(m.im); }
  m.im = im; im.mot = m; im.after(m.cv); const c = im.closest('.boss-img,.ec-scene,.tr-im,.en-i,.pf-feu'); if (c) c.mot = m; caler(m); glTailles.observe(im); glVus.observe(im); m.vu = true; m.coup = m.att = 9; relancer();
}
function relancer() { if (!motOn) { motOn = true; motT = performance.now(); requestAnimationFrame(glPas); } }
function glPas(t) {
  const dt = Math.min(.05, (t - motT) / 1000); motT = t; let actif = false;
  for (const m of MOT.values()) if (m.pret && m.vu && m.cv.isConnected && m.W) { actif = true; dessiner(m, dt); }
  if (actif) requestAnimationFrame(glPas); else motOn = false;
}
function dessiner(m, dt) {
  const { g, u } = m, [w, h] = m.T; m.t += dt; m.coup += dt; m.att += dt; m.clin -= dt; if (m.clin < -.13) m.clin = 2 + Math.random() * 4;
  const l = 1 - Math.exp(-dt * 6); m.kx += (m.mx + Math.sin(m.t * .31) * 1.6 - m.kx) * l; m.ky += (m.my + Math.sin(m.t * .23) * .8 - m.ky) * l;
  const r = Math.max(m.W / w, m.H / h), a = m.att, z = a > .75 ? 0 : a < .16 ? -.05 * Math.sin(a / .16 * 1.57) : a < .32 ? -.05 + .33 * (1 - Math.pow(1 - (a - .16) / .16, 3)) : .28 * Math.pow(1 - (a - .32) / .43, 2);
  g.viewport(0, 0, m.W, m.H); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT); g.useProgram(m.P1); g.bindBuffer(g.ARRAY_BUFFER, m.b1); g.enableVertexAttribArray(0); g.disableVertexAttribArray(1); g.vertexAttribPointer(0, 2, g.FLOAT, false, 0, 0);
  g.uniform2f(u.T, w, h); g.uniform2f(u.A, ...m.A); g.uniform2f(u.O, 165, 64); g.uniform2f(u.C, m.W / (w * r), m.H / (h * r)); g.uniform2f(u.K, m.kx, m.ky); g.uniform1f(u.t, m.t); g.uniform1f(u.s, SOUPLE[m.id] ?? .45); g.uniform1f(u.e, Math.min(1, 1 / r)); g.uniform1f(u.h, m.coup < .6 ? Math.exp(-m.coup * 7) : 0); g.uniform1f(u.z, z); g.uniform1f(u.cl, m.clin < 0 || m.coup < .3 ? 1 : 0);
  for (let i = 0; i < (m.id === 'flamme' ? 1 : m.piece ? 3 : 2); i++) { g.uniform1f(u.m, i); g.drawArrays(g.TRIANGLE_STRIP, 0, 4); }
  const q = [], px = Math.max(2, m.W / 260), f = h / w, pt = (x, y, s, c, o) => q.push(x, y, s, 0, ...c, o);
  for (const o of m.p) { o.f += dt * 1.7; o.x = (o.x + (m.air.vx * o.v + Math.cos(o.f) * m.air.b) * dt * 3 + 1) % 1; o.y = (o.y + m.air.vy * o.v * dt / f * (m.id === 'flamme' ? 4 : 1) + 1) % 1; pt(o.x, o.y, px * o.t * (m.id === 'flamme' ? 2 : 1), o.c, Math.max(0, .75 * Math.sin(o.y * Math.PI) * (.65 + .35 * Math.sin(o.f * 2.3)))); }
  m.e = m.e.filter(o => (o.t += dt) < o.d); for (const o of m.e) { o.vy += 1.5 * dt; o.x += o.vx * dt; o.y += o.vy * dt; if (o.y > f - .01 && o.vy > 0) { o.y = f - .01; o.vy *= -.45; o.vx *= .7; } pt(o.x, o.y / f, px * o.s, o.c, Math.min(1, (1 - o.t / o.d) * 2.5)); }
  g.useProgram(m.P2); g.bindBuffer(g.ARRAY_BUFFER, m.b2); g.bufferData(g.ARRAY_BUFFER, new Float32Array(q), g.DYNAMIC_DRAW); g.enableVertexAttribArray(1); g.vertexAttribPointer(0, 4, g.FLOAT, false, 32, 0); g.vertexAttribPointer(1, 4, g.FLOAT, false, 32, 16); g.drawArrays(g.POINTS, 0, q.length / 8);
}
/* Éclats : des pixels partent du point touché, retombent et rebondissent */
function eclats1(m, n, l) { l = l.map(RVB); for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, v = .15 + Math.random() * .55; m.e.push({ x: .5 + Math.cos(a) * .04, y: .24 + Math.sin(a) * .04, vx: Math.cos(a) * v, vy: Math.sin(a) * v - .2, d: .7 + Math.random() * .7, t: 0, s: 1 + Math.floor(Math.random() * 3), c: l[i % l.length] }); } }
if (!CALME) {
  const tous = n => { if (n.matches('img[data-gl]')) poser1(n); n.querySelectorAll('img[data-gl]').forEach(poser1); };
  new MutationObserver(l => { for (const x of l) {
    if (x.type === 'childList') { for (const n of x.addedNodes) if (n.nodeType === 1 && n.isConnected && n.tagName !== 'CANVAS') tous(n); continue; }
    const el = x.target, m = el.mot || el.querySelector?.('.tr-im')?.mot, avait = c => (x.oldValue || '').split(' ').includes(c), a = c => el.classList.contains(c) && !avait(c); if (!m) continue;
    if (a('touche') || a('coup')) { m.coup = 0; eclats1(m, 34, ['#ffffff', '#ffe9b0', '#ff8a5c', '#d6433a']); }
    if (a('attaque') || a('rate')) { m.att = 0; eclats1(m, 14, ['#ff5a4f', '#7a1f2a', '#ffb08a']); }
  } }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'], attributeOldValue: true });
  /* La scène suit doucement la souris */
  document.addEventListener('pointermove', e => { if (e.pointerType !== 'mouse') return; const m = e.target.closest?.('.boss-img,.ec-scene')?.mot; if (!m) return; const r = m.cv.getBoundingClientRect(); m.mx = ((e.clientX - r.left) / r.width - .5) * 6; m.my = ((e.clientY - r.top) / r.height - .5) * 4; }, { passive: true });
  document.addEventListener('visibilitychange', () => { if (!document.hidden) relancer(); });
}
