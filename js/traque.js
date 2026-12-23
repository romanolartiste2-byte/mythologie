/* ---------- Traque : monstres et quêtes cachés sur les cartes ---------- */
S.traque ??= {}; S.tqFin ??= {}; S.tq ??= null; // monstres vaincus, quêtes finies, quête en cours { id, i }
const TR_ZOOM = 2.5; // zoom à partir duquel les signes se montrent
const trM = p => (D.traque?.monstres || []).filter(m => !p || m.p === p.id), trQ = p => (D.traque?.quetes || []).filter(q => !p || q.p === p.id);
const trNb = p => trM(p).filter(m => S.traque[m.id]).length;
const trNom = m => m.nom || CARTE(m.id)?.nom || '';
// Dessin du monstre : pour Ragnar et Bodvar, c'est leur adversaire qui se cache sur la carte.
const trPx = m => { const id = { ragnar: 'thora-serpent', 'bodvar-bjarki': 'lejre-beast' }[m.id] || m.id; return SCENES.has(id) ? id : ''; };
const trArt = (m, v) => trPx(m) ? scene(trPx(m), v) : artCarte(CARTE(m.id));
const tqEtat = () => { const q = S.tq && trQ().find(x => x.id === S.tq.id); return q ? { q, e: q.e[S.tq.i] } : null; };

function traqueInit(c) {
  if (c.q) return; const z = c.vp.querySelector('.cx-marks'); c.fuite = new Set();
  c.tr = [...trM(c.p).map(o => [o, 'm']), ...trQ(c.p).map(o => [o, 'q'])].map(([o, k]) => { const b = document.createElement('button'); b.className = 'cx-tr t-' + k; b.dataset.tr = k + ':' + o.id; z.prepend(b); return { o, k, b }; });
  c.tr.forEach(trHabille); tqBandeau(c);
}
function trHabille(t) {
  const pris = t.k === 'm' ? S.traque[t.o.id] : S.tqFin[t.o.id]; t.b.classList.toggle('pris', !!pris);
  t.b.innerHTML = t.k === 'm' ? (pris ? `<span>${trArt(t.o, '-f')}</span>` : '<i></i><i></i>') : '✧';
  t.b.setAttribute('aria-label', pris ? (t.k === 'm' ? trNom(t.o) : t.o.nom) : t.k === 'm' ? 'Something is watching you' : 'Something shines here');
}
function traquePlace(c) {
  if (!c.tr) return; const loin = c.k / c.min < TR_ZOOM || !!c.v;
  for (const t of c.tr) { const off = loin || c.fuite.has(t.o.id); if (t.off !== off) { t.off = off; t.b.classList.toggle('off', off); t.b.tabIndex = off ? -1 : 0; } t.b.style.transform = `translate(${c.x + t.o.xy[0] * c.k}px,${c.y + t.o.xy[1] * c.k}px)`; }
}
function trBadge(c) { const s = c.el.querySelector('[data-cx=traque] small'); if (s) s.textContent = `${trNb(c.p)}/${trM(c.p).length}`; }

/* ----- Monstres ----- */
const trImage = m => `<div class="tr-im">${trArt(m)}${trPx(m) ? scene(trPx(m), '-h') : ''}</div>`;
function trOuvre(cle) {
  const c = CX, [k, id] = cle.split(':'), t = c.tr.find(x => x.k === k && x.o.id === id); if (!t || t.off) return; c.sel = null; c.m.forEach(x => x.b.classList.remove('sel'));
  k === 'm' ? trRencontre(t.o) : tqOuvre(t.o); voler(c, ...t.o.xy, c.k, .6);
}
function trRencontre(m) {
  son('bete'); if (S.traque[m.id]) return panneau(`${trImage(m)}<p class="meta">Hidden monster · found</p><h2>${esc(trNom(m))}</h2><p class="cx-t">${esc(m.f)}</p><p class="meta">Based on: ${esc(m.s)}</p><p><button class="btn sec" data-carte="${esc(m.id)}">See the card</button></p>`);
  CX.duelT = { m, i: 0, ok: 0 }; ambiance('orage');
  panneau(`${trImage(m)}<p class="meta">Hidden monster · <b class="neuf-l">Found!</b></p><h2>${esc(trNom(m))}</h2><p class="cx-t">${esc(m.t)}</p><p>Three questions. Get two right and it is yours. Otherwise it slips away until you come back to this map.</p><p><button class="btn" data-trx="suite">Face it</button> <button class="btn sec" data-cx="fermer">Step back</button></p>`);
}
function trQuestion() {
  const d = CX.duelT, m = d.m, q = m.q[d.i];
  panneau(`<div class="tr-duel">${trImage(m)}<div class="hp" aria-hidden="true"><i style="width:${Math.max(0, 2 - d.ok) * 50}%"></i></div></div><p class="cx-prog" aria-label="Question ${d.i + 1} of 3">${m.q.map((_, i) => `<i class="${i < d.i ? (d.s[i] ? 'ok' : 'ko') : i === d.i ? 'ici' : ''}"></i>`).join('')}</p><p class="meta">${esc(trNom(m))}</p><h2>${esc(q.q)}</h2><div class="options cx-ch">${shuffle([0, 1, 2]).map(k => `<button data-trc="${k}">${esc(q.c[k])}</button>`).join('')}</div><div class="cx-rep"></div>`);
}
function trReponse(k, b) {
  const c = CX, d = c.duelT, z = c.pan.querySelector('.cx-ch'); if (!d || z.dataset.fait) return; z.dataset.fait = 1; const ok = k === 0; (d.s ??= [])[d.i] = ok; d.i++; if (ok) { d.ok++; J.total.bonnes++; evt('bonnes'); saveJ(); }
  z.querySelectorAll('button').forEach(x => { x.disabled = true; if (x.dataset.trc === '0') x.classList.add('bon'); }); if (!ok) b.classList.add('faux'); son(ok ? 'crit' : 'faux'); const du = c.pan.querySelector('.tr-duel'); du.classList.add(ok ? 'coup' : 'rate'); du.querySelector('.hp i').style.width = Math.max(0, 2 - d.ok) * 50 + '%';
  const r = c.pan.querySelector('.cx-rep'); r.innerHTML = `<p class="expl"><b>${ok ? 'Right.' : 'Wrong.'}</b></p><p><button class="btn" data-trx="suite">${d.i < 3 ? 'Next question' : 'See what happens'}</button></p>`; r.scrollIntoView({ block: 'nearest', behavior: CALME ? 'auto' : 'smooth' });
}
function trSuite() { const d = CX.duelT; if (!d) return; if (!d.i && !d.s) { d.s = []; return entreeBoss(trNom(d.m), 'Hidden monster', trArt(d.m), () => CX?.duelT === d && trQuestion()); } d.i < 3 ? trQuestion() : trFin(d); }
function trFin({ m, ok }) {
  const c = CX, t = c.tr.find(x => x.o === m), carte = CARTE(m.id); c.duelT = null; finBoss();
  if (ok < 2) { c.fuite.add(m.id); traquePlace(c); son('faux'); return panneau(`${trImage(m)}<p class="meta">${ok}/3</p><h2>It slips away</h2><p>${esc(trNom(m))} disappears. Open this map again and it will be back in the same place.</p><p class="meta">To read before next time: ${esc(m.s)}</p><p><button class="btn" data-cx="traque">Other rumours</button></p>`); }
  S.traque[m.id] = 1; const st = S.tcg.c[m.id]; if (st) st.n++; else S.tcg.c[m.id] = { n: 0, star: 1, holo: false };
  const l = trM(c.p), tout = l.every(x => S.traque[x.id]); if (tout) S.tcg.bonusPack = (S.tcg.bonusPack || 0) + 1;
  save(); trHabille(t); trBadge(c); gainXP(30, 'Hidden monster'); const g = gagnerMonnaie(15, true);
  panneau(`${trImage(m)}<p class="meta">${ok}/3 · Hidden monster</p><h2>${esc(trNom(m))}</h2><p class="cx-t">${esc(m.f)}</p><p><b>${st ? 'One more copy of the card' : 'New card'}: ${esc(carte.nom)}</b> · +30 XP · +${g} ${jMon()}</p><p class="meta">Based on: ${esc(m.s)}</p><p><button class="btn" data-carte="${esc(m.id)}">See the card</button> <button class="btn sec" data-cx="traque">Other rumours</button></p>`);
  triomphe({ nom: trNom(m), sous: `Hidden monster · ${ok}/3`, img: trArt(m, '-h'), butin: [[30, 'XP'], [g, MON().nom || 'coins'], [st ? '×' + (st.n + 1) : 'New', st ? 'Copies of the card' : 'Card won']], carte: carteHTML(carte, { fixe: true }), extra: tout ? '<p>Every monster of this map is found: <b>1 card pack</b> is waiting for you.</p>' : `<p class="meta">${l.filter(x => S.traque[x.id]).length} of ${l.length} hidden monsters found on this map</p>` });
  if (tout) notif('Hunt complete', `${esc(c.p.nom)} · every hidden monster found · 1 card pack`); albumsFinis(); verifSucces();
}

/* ----- Quêtes ----- */
function tqOuvre(q) {
  son('page'); const e = tqEtat(), ici = e?.q === q;
  if (ici) return tqPanneau();
  panneau(`<p class="meta">Hidden quest · ${q.e.length} riddles${S.tqFin[q.id] ? ' · done ✓' : ''}</p><h2>${esc(q.nom)}</h2><p class="cx-t">${esc(q.intro)}</p><p>Each riddle points to one place on this map. Find it and tap it.</p>${e ? `<p class="meta">You are already following “${esc(e.q.nom)}”. Starting this one drops it.</p>` : ''}<p><button class="btn" data-tq="${esc(q.id)}">${S.tqFin[q.id] ? 'Follow it again' : 'Follow the trail'}</button></p><p class="meta">The trail is a game, but every stop comes from the sources: ${esc(q.s)}.</p>`);
}
function tqDebut(id) { S.tq = { id, i: 0 }; CX.rate = 0; save(); son('voile'); tqBandeau(CX); tqPanneau(); }
function tqPanneau() {
  const e = tqEtat(); if (!e) return; const p = plancheDe(e.q.p);
  panneau(`<p class="meta">Quest · riddle ${S.tq.i + 1} of ${e.q.e.length}</p><h2>${esc(e.q.nom)}</h2><p class="tq-e">${esc(e.e.d)}</p>${p === CX.p ? '<p>Tap the right place on the map. Zoom in to see the smaller ones.</p>' : `<p>This trail is on another map. <a href="#carte-${p.id}">Go to ${esc(p.nom)}</a></p>`}<p><button class="btn" data-cx="fermer">Search the map</button> <button class="btn sec" data-tq="">Give up</button></p>`);
}
function tqBandeau(c) {
  const h = c.el.querySelector('.cx-haut'), e = tqEtat(); h.querySelector('.cx-tq')?.remove(); if (!e || c.q) return;
  const b = document.createElement('button'); b.className = 'cx-tq'; b.dataset.cx = 'tq'; b.innerHTML = `<i>✧</i><span>${esc(e.e.d)}</span><small>${S.tq.i + 1}/${e.q.e.length}</small>`; h.append(b);
}
// Appelé quand un lieu est ouvert : renvoie le bandeau à mettre en tête du panneau.
function tqLieu(c, l) {
  const e = tqEtat(); if (!e || e.q.p !== c.p.id || c.v) return '';
  if (l.id !== e.e.l) {
    c.rate = (c.rate || 0) + 1; const [x, y] = lieuDe(c.p, e.e.l).xy, dx = x - l.xy[0], dy = y - l.xy[1], d = Math.hypot(dx, dy), v = Math.abs(dy) > d * .38 ? (dy < 0 ? 'higher up' : 'lower down') : '', o = Math.abs(dx) > d * .38 ? (dx < 0 ? 'to the left' : 'to the right') : '';
    return `<div class="tq-b non"><b>Not here.</b> ${c.rate < 2 ? 'Read the riddle again.' : `Look ${[v, o].filter(Boolean).join(' and ')}${d < c.p.W * .08 ? ', very close' : ''}.`}<span>${esc(e.e.d)}</span></div>`;
  }
  c.rate = 0; S.tq.i++; const s = e.q.e[S.tq.i]; if (s) { save(); son('succes'); gainXP(S.tqFin[e.q.id] ? 1 : 5, 'Riddle'); tqBandeau(c); return `<div class="tq-b"><b>Riddle ${S.tq.i} solved.</b> ${esc(e.e.t)}<span><b>Next:</b> ${esc(s.d)}</span></div>`; }
  const neuf = !S.tqFin[e.q.id]; S.tq = null; S.tqFin[e.q.id] = 1; if (neuf) S.tcg.bonusPack = (S.tcg.bonusPack || 0) + 1; save(); tqBandeau(c); c.tr.forEach(trHabille); son('victoire'); gainXP(neuf ? 60 : 10, 'Quest'); const g = gagnerMonnaie(neuf ? 30 : 5, true); verifSucces();
  return `<div class="tq-b fin"><b>${esc(e.q.nom)}: quest complete!</b> ${esc(e.e.t)}<span>${esc(e.q.fin)}</span><span><b>+${neuf ? 60 : 10} XP · +${g} ${jMon()}${neuf ? ' · 1 card pack' : ''}</b></span></div>`;
}

/* ----- Rumeurs ----- */
function trListe() {
  const c = CX, l = trM(c.p), q = trQ(c.p), e = tqEtat();
  panneau(`<h2>The Hunt</h2><p>Monsters hide on this map. Zoom in and look for a pair of eyes in the dark. A small light marks a hidden quest.</p><h3>Monsters · ${trNb(c.p)}/${l.length}</h3><ul class="tr-l">${l.map(m => S.traque[m.id] ? `<li class="ok"><button data-trv="m:${esc(m.id)}"><span>${trArt(m, '-f')}</span><b>${esc(trNom(m))}</b></button></li>` : `<li><span>?</span><p>${esc(m.r)}</p></li>`).join('')}</ul>
    <h3>Quests · ${q.filter(x => S.tqFin[x.id]).length}/${q.length}</h3><ul class="tr-l">${q.map(x => S.tqFin[x.id] || e?.q === x ? `<li class="ok"><button data-trv="q:${esc(x.id)}"><span>✧</span><b>${esc(x.nom)}${S.tqFin[x.id] ? ' ✓' : `<small>riddle ${S.tq.i + 1} of ${x.e.length}</small>`}</b></button></li>` : '<li><span>✧</span><p>Something shines somewhere on this map, away from the known places.</p></li>').join('')}</ul>`);
}
app.addEventListener('click', e => {
  const c = CX; if (!c?.el?.isConnected || !e.target.closest('.cx')) return; const at = s => e.target.closest(s); let b;
  if (b = at('[data-trc]')) return trReponse(+b.dataset.trc, b);
  if (at('[data-trx]')) return trSuite();
  if (b = at('[data-tq]')) { if (b.dataset.tq) return tqDebut(b.dataset.tq); S.tq = null; save(); tqBandeau(c); return fermerPan(); }
  if (b = at('[data-trv]')) { const t = c.tr.find(x => x.k + ':' + x.o.id === b.dataset.trv); if (!t) return; t.k === 'm' ? trRencontre(t.o) : tqOuvre(t.o); voler(c, ...t.o.xy, Math.max(c.k, c.min * (TR_ZOOM + .4))); }
});
SUCCES.push(['tracker', 'Eyes in the Dark', 'Find every hidden monster on one map.', () => (D.cartes?.planches || []).some(p => trM(p).length && trNb(p) === trM(p).length)],
  ['riddles', 'Riddle-Walker', 'Finish 3 hidden quests.', () => Object.keys(S.tqFin).length >= 3]);
GQ.m.push(['traque', 'Eyes in the dark', 'Find {n} hidden monsters', [1, 4, 8, 12], () => trNb(), 'Monster-Tracker', () => trM().length]);
