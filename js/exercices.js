/* Exercices : questions des récits, tirage dans les leçons, remise en ordre, « qui a dit ça ? », lieu à montrer sur la carte. */
S.hq ??= {}; S.hql ??= {}; S.exo ??= { jour: 0, n: 0, dit: 0, lieu: 0 };
const nQ = l => l.nq ?? (l.quiz || []).length;                    // questions posées par leçon (la réserve est plus grande)
const toutesQ = () => [...D.lecons, ...D.histoires].flatMap(x => x.quiz || []);
const PAROLES = () => D.exos?.p || [];
const citeP = t => (/^[a-z]/.test(t) ? '… ' : '') + t.replace(/[;,:]$/, '') + (/[.!?]$/.test(t) ? '' : ' …');   // phrase prise au milieu d'une autre
const LIEUX = () => (D.cartes?.planches || []).flatMap(p => p.lieux.filter(l => l.k !== 'livre' && !l.flou).map(l => ({ p, l })));

function prepExos() {
  const x = D.exos || {};
  D.lecons.forEach(l => { l.nq = (l.quiz || []).length; const e = x.l?.[l.id]; if (!e) return; l.quiz = [...(l.quiz || []), ...e.q]; l.etapes = e.etapes; });
  D.histoires.forEach(h => { h.quiz = x.h?.[h.id]; });
}
// Les ratées d'abord, puis celles que tu as le moins vues.
function tirage(l) {
  const r = k => { const id = `q:${l.id}:${k}`, s = S.qs[id]; return !s ? 0 : S.cartes[id]?.b === 0 ? -1 : s[0] + s[1]; };
  return (l.quiz || []).map((q, k) => ({ q, r: r(k) })).sort((a, b) => a.r - b.r).slice(0, nQ(l)).map(x => x.q);
}
// Deux exercices au plus par leçon, différents d'une fois à l'autre quand c'est possible.
function exosLecon(l) {
  const c = [], lieux = LIEUX().filter(x => x.l.l?.includes(l.id)), dits = PAROLES().filter(d => d.lien === 'lecon-' + l.id);
  if (l.etapes?.length) c.push({ t: 'exo', k: 'ordre', v: l.etapes });
  if (dits.length) c.push({ t: 'exo', k: 'dit', v: shuffle(dits)[0] });
  if (lieux.length) c.push({ t: 'exo', k: 'lieu', v: shuffle(lieux)[0] });
  return shuffle(c).slice(0, 2);
}

/* ---------- Les trois exercices : chacun appelle fin(juste, explication) une seule fois ---------- */
const EXO = {
  ordre(el, etapes, fin) {
    let k = 0, err = 0;
    el.innerHTML = `<p class="q">Tap the events in the order they happen.</p><ol class="ch-ok"></ol><div class="choix">${shuffle(etapes.map((_, j) => j)).map(j => `<button data-e="${j}">${esc(etapes[j])}</button>`).join('')}</div>`;
    el.onclick = e => {
      const b = e.target.closest('[data-e]'); if (!b) return;
      if (+b.dataset.e !== k) { err++; son('faux'); b.classList.remove('non'); void b.offsetWidth; b.classList.add('non'); return; }
      k++; son('hit'); el.querySelector('.ch-ok').insertAdjacentHTML('beforeend', `<li>${b.innerHTML}</li>`); b.remove();
      if (k === etapes.length) { el.onclick = null; fin(err === 0, err ? `${err} mistake${err > 1 ? 's' : ''} on the way.` : 'The whole story in the right order.'); }
    };
  },
  dit(el, d, fin) {
    const qui = n => D.exos.qui?.[n] || D.personnages.find(p => p.nom === n)?.role; // chaque nom proposé est présenté
    el.innerHTML = `<p class="q">Who says this?</p><blockquote class="dit">“${esc(citeP(d.t))}”</blockquote><div class="choix">${shuffle([d.qui, ...d.a]).map(n => `<button data-n="${esc(n)}">${esc(n)}${qui(n) ? `<small>${esc(qui(n))}</small>` : ''}</button>`).join('')}</div>`;
    el.onclick = e => {
      const b = e.target.closest('[data-n]'); if (!b) return; el.onclick = null; const ok = b.dataset.n === d.qui;
      el.querySelectorAll('.choix button').forEach(x => { x.disabled = true; if (x.dataset.n === d.qui) x.classList.add('bon'); }); if (!ok) b.classList.add('faux');
      noteId('d:' + d.id, ok); fin(ok, `${esc(d.ctx)} <small class="meta">${esc(d.src)}</small>`);
    };
  },
  lieu(el, { p, l }, fin) {
    // Quatre autres lieux de la même carte, assez éloignés pour être touchés au doigt.
    const ecart = (a, b) => Math.hypot((a.xy[0] - b.xy[0]) / p.W * Math.min(1, p.W / p.H), (a.xy[1] - b.xy[1]) / p.H * Math.min(1, p.H / p.W)), pris = [l];
    for (const min of [.17, .13]) for (const x of shuffle([...p.lieux])) if (pris.length < 5 && !pris.includes(x) && x.k !== 'livre' && !x.flou && pris.every(y => ecart(x, y) > min)) pris.push(x);
    el.innerHTML = `<p class="q">Where is ${esc(l.nom.replace(/^The /, 'the '))}?</p><p class="meta">${esc(p.nom)}. Tap the right mark.</p><div class="ex-carte" style="--r:${p.W / p.H};background-image:url('${esc(p.f.replace('.jpg', '-800.jpg'))}')">${shuffle(pris).map((x, i) => `<button data-l="${esc(x.id)}" style="left:${x.xy[0] / p.W * 100}%;top:${x.xy[1] / p.H * 100}%" aria-label="Mark ${i + 1}"><i>${i + 1}</i></button>`).join('')}</div>`;
    el.onclick = e => {
      const b = e.target.closest('[data-l]'); if (!b) return; el.onclick = null; const ok = b.dataset.l === l.id;
      el.querySelectorAll('[data-l]').forEach(x => { const y = lieuDe(p, x.dataset.l); x.disabled = true; x.insertAdjacentHTML('beforeend', `<b>${esc(y.nom)}</b>`); if (y === l) x.classList.add('bon'); });
      const C = el.querySelector('.ex-carte').getBoundingClientRect(); // un nom ne dépasse jamais de la carte
      el.querySelectorAll('.ex-carte b').forEach(n => { const r = n.getBoundingClientRect(), d = Math.max(0, C.left + 3 - r.left) - Math.max(0, r.right - C.right + 3); if (d) n.style.marginLeft = d + 'px'; }); if (!ok) b.classList.add('faux');
      noteId('m:' + p.id + ':' + l.id, ok); fin(ok, `${esc(l.t)} <a href="#carte-${p.id}-${l.id}">See it on the map</a>`);
    };
  }
};
const TITRE_EXO = { ordre: 'In order', dit: 'Who said it?', lieu: 'On the map' };
function gainExo(ok) { if (ok) { J.total.bonnes++; evt('bonnes'); } gainXP(ok ? 5 : 1, 1); }

/* ---------- Pages de jeu : séries de huit ---------- */
const JEU_EXO = {
  'qui-a-dit': ['dit', 'Who said it?', 'Real lines from the ancient texts, in old public-domain translations. Find the speaker.', () => PAROLES().map(v => [v, 'd:' + v.id])],
  'ou-est-ce': ['lieu', 'On the map', 'A name, five marks: touch the right one. Mistakes come back first.', () => LIEUX().map(v => [v, 'm:' + v.p.id + ':' + v.l.id])]
};
function vExo(h) { const [k, t, d] = JEU_EXO[h]; return `<a class="retour" href="#jeux">← Games</a><h1>${t}</h1><p>${d}</p><p class="meta">Best set: ${S.exo[k] || 0}/8</p><div id="exZ" class="ex-z"></div>`; }
function tourExo(h) {
  const el = document.getElementById('exZ'), [k, , , liste] = JEU_EXO[h]; if (!el) return;
  const r = id => { const s = S.qs[id]; return !s ? 0 : S.cartes[id]?.b === 0 ? -1 : s[0] + s[1]; };
  const file = shuffle(liste()).sort((a, b) => r(a[1]) - r(b[1])).slice(0, 8).map(x => x[0]); let i = 0, bons = 0;
  if (!file.length) { el.innerHTML = '<p>Nothing here yet.</p>'; return; }
  const montre = () => {
    if (i >= file.length) {
      if (S.exo.jour !== jourN()) Object.assign(S.exo, { jour: jourN(), n: 0 });
      const or = S.exo.n++ < 5 ? gagnerMonnaie(bons, true) : 0; S.exo[k] = Math.max(S.exo[k] || 0, bons); save(); verifSucces();
      el.innerHTML = `<div class="encadre"><h2>Set finished</h2><p class="score">${bons}/${file.length}</p>${or ? `<p>+${or} ${jMon()}</p>` : ''}<button class="btn" id="exE">Another set</button></div>`; el.querySelector('#exE').onclick = () => tourExo(h); return;
    }
    el.innerHTML = `<p class="meta">${i + 1} of ${file.length}</p><div class="ex-c"></div><div class="ex-r"></div>`;
    EXO[k](el.querySelector('.ex-c'), file[i], (ok, expl) => { if (ok) bons++; gainExo(ok); const z = el.querySelector('.ex-r'); z.innerHTML = `<p class="expl">${ok ? 'Correct. ' : 'Not quite. '}${expl}</p><button class="btn">Continue</button>`; const b = z.querySelector('button'); b.onclick = () => { i++; montre(); }; b.focus({ preventScroll: true }); b.scrollIntoView({ block: 'nearest' }); });
  };
  montre();
}
Object.keys(JEU_EXO).forEach(h => { VUES_PLUS[h] = () => vExo(h); APRES_PLUS[h] = () => tourExo(h); });
JEUX_PLUS.splice(3, 0, ...Object.entries(JEU_EXO).map(([h, [, t, d]]) => [h, t, d]));

/* ---------- Questions à la fin d'un récit ---------- */
function quizRecit(id) {
  const h = H(id), g = recitLong(id), el = document.getElementById('quizH'), no = g ? S.hql : S.hq, qs = g?.q || h?.quiz; if (!qs?.length || !el) return;
  quiz(el, qs, { titre: g ? 'Hard questions' : 'What do you remember?', seuil: 2, fin: (b, ok) => {
    const neuf = ok && !(no[id] >= 2); no[id] = Math.max(no[id] || 0, b); J.total.bonnes += b; save(); saveJ(); for (let n = 0; n < b; n++) evt('bonnes');
    if (neuf) { gainXP(g ? 30 : 15); gagnerMonnaie(g ? 10 : 4, true); }
    el.querySelector('.resultat').insertAdjacentHTML('beforeend', `<p class="meta">${neuf ? `First success: +${g ? 30 : 15} XP. ` : ''}These questions will come back in your <a href="#revision">review</a>.</p>`);
  } });
}
