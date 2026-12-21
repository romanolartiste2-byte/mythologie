/* Outils et jeux ajoutés : sauvegarde, révision, statistiques, survie, chronologie, arbre, glossaire. Duel dans duel.js. */
J.temps ??= 0; J.jours ??= {}; J.sauv ??= null;
S.qs ??= {}; S.survie ??= { best: 0, jour: 0, or: 0 }; S.chrono ??= {}; S.chronoJ ??= { jour: 0, n: 0 };
const PL = () => D.plus || {};
const part100 = (a, b) => b ? Math.round(a / b * 100) : 0;

/* ---------- Suivi des réponses (révision et statistiques) ---------- */
let QIDS = null;
const qid = q => { if (!QIDS) { QIDS = new Map(); D.lecons.forEach(l => (l.quiz || []).forEach((x, k) => QIDS.set(x.q, `q:${l.id}:${k}`))); } return QIDS.get(q?.q); };
function noteId(id, ok) {
  const n = jourN(), j = J.jours[n] ??= [0, 0]; j[0]++; if (ok) j[1]++;
  Object.keys(J.jours).forEach(k => { if (k < n - 60) delete J.jours[k]; }); saveJ();
  if (!id) return;
  const s = S.qs[id] ??= [0, 0]; s[ok ? 0 : 1]++;
  const c = S.cartes[id] ??= { b: 0, due: 0 };
  // Une erreur ramène la question tout de suite. Une bonne réponse ne la repousse que si elle était à revoir.
  if (!ok) { c.b = 0; c.due = Date.now(); }
  else if (c.due <= Date.now()) { c.b = Math.min(c.b + 1, INTERVALLES.length - 1); c.due = Date.now() + INTERVALLES[c.b] * 864e5; }
  save();
}
const noteRep = (q, ok) => noteId(qid(q), ok);
setInterval(() => { if (document.visibilityState === 'visible') { J.temps += 30; saveJ(); } }, 3e4);

/* Questions disponibles : celles des leçons finies, ou toutes si tu débutes */
function poolQ() {
  let p = D.lecons.filter(l => S.lecons[l.id]?.fini).flatMap(l => l.quiz || []);
  if (p.length < 12) p = D.lecons.slice(0, 5).flatMap(l => l.quiz || []);
  return p;
}
const choixHTML = (ch, ord) => `<div class="choix">${ord.map(j => `<button data-k="${j}">${esc(ch[j])}</button>`).join('')}</div>`;

/* ---------- Révision intelligente ---------- */
function autres(liste, bon, n = 3) { return shuffle([...new Set(liste)].filter(x => x && x !== bon)).slice(0, n); }
function cartesRev() {
  const c = [];
  D.lecons.forEach(l => (l.quiz || []).forEach((q, k) => { const id = `q:${l.id}:${k}`; if (S.lecons[l.id]?.fini || S.qs[id]) c.push({ id, q: q.q, choix: q.choix, bonne: q.bonne, expl: q.explication, lien: 'lecon-' + l.id }); }));
  const vus = new Set(D.lecons.filter(l => S.lecons[l.id]?.fini).flatMap(l => l.personnages || []));
  D.personnages.filter(p => vus.has(p.id) || S.cartes['p:' + p.id]).forEach(p => {
    const pr = D.personnages.filter(x => x.id !== p.id && x.groupe === p.groupe).map(x => x.role), r = autres(pr, p.role);
    if (r.length < 3) r.push(...autres(D.personnages.map(x => x.role), p.role).filter(x => !r.includes(x)).slice(0, 3 - r.length));
    c.push({ id: 'p:' + p.id, q: `Who is ${p.nom}?`, choix: [p.role, ...r], bonne: 0, lien: 'perso-' + p.id });
  });
  if (vus.size) (PL().glossaire || []).forEach(g => c.push({ id: 'g:' + g.mot, q: `What does “${g.mot}” mean?`, choix: [g.sens, ...autres(PL().glossaire.map(x => x.sens), g.sens)], bonne: 0, lien: 'glossaire' }));
  return c;
}
function fileRev() {
  const now = Date.now(), t = cartesRev(), st = c => S.cartes[c.id];
  const ratees = shuffle(t.filter(c => st(c) && st(c).b === 0 && st(c).due <= now));
  const dues = t.filter(c => st(c) && st(c).b > 0 && st(c).due <= now).sort((a, b) => st(a).due - st(b).due);
  const neuves = shuffle(t.filter(c => !st(c)));
  return { ratees, dues, neuves, prochaine: Math.min(...t.filter(c => st(c)?.due > now).map(c => st(c).due)) };
}
function vRevision() {
  const f = fileRev();
  return `<a class="retour" href="#jeux">← Games</a><h1>Review</h1><p>Your mistakes come back first. What you know comes back later and later: 1, 3, 7, 16, 35, then 90 days.</p>
    <p class="chiffres"><span><b>${f.ratees.length}</b> to fix</span><span><b>${f.dues.length}</b> due today</span><span><b>${f.neuves.length}</b> new</span></p><div id="rev"></div>`;
}
function revTour() {
  const el = document.getElementById('rev'); if (!el) return;
  const f = fileRev(), file = [...f.ratees, ...f.dues, ...f.neuves].slice(0, 15);
  if (!file.length) { const h = (f.prochaine - Date.now()) / 36e5; el.innerHTML = `<div class="encadre"><p>${isFinite(h) ? `Nothing to review right now. Next question in about ${h < 24 ? Math.ceil(h) + ' h' : Math.ceil(h / 24) + ' days'}.` : 'Finish your first lesson to start reviewing.'}</p><a class="btn" href="#parcours">Learn something new</a></div>`; return; }
  let i = 0, bons = 0, rejoue = new Set();
  const montre = () => {
    if (i >= file.length) { el.innerHTML = `<div class="encadre"><h2>Set finished</h2><p class="score">${bons}/${file.length}</p><button class="btn" id="encore">Another set</button></div>`; el.querySelector('#encore').onclick = () => route(); return; }
    const c = file[i], ord = shuffle(c.choix.map((_, j) => j)); let fait = false;
    el.innerHTML = `<p class="meta">Question ${i + 1} of ${file.length}${S.cartes[c.id]?.b === 0 ? ' · you missed this one before' : ''}</p><p class="q">${inl(c.q)}</p>${choixHTML(c.choix, ord)}<div id="revX"></div>`;
    el.onclick = e => {
      if (e.target.id === 'revS') { i++; return montre(); }
      const b = e.target.closest('.choix button'); if (!b || fait) return; fait = true;
      const ok = +b.dataset.k === c.bonne;
      el.querySelectorAll('.choix button').forEach(x => { x.disabled = true; if (+x.dataset.k === c.bonne) x.classList.add('bon'); }); if (!ok) b.classList.add('faux');
      const deja = rejoue.has(c.id); if (!deja) { noteId(c.id, ok); if (ok) { J.total.bonnes++; evt('bonnes'); } S.revues++; save(); gainXP(ok ? 4 : 2, 1); evt('revue'); verifRunes(); }
      if (ok && !deja) bons++; else if (!ok && !deja) { rejoue.add(c.id); file.push({ ...c }); } // reposée en fin de série
      const st = S.cartes[c.id], j = INTERVALLES[st.b];
      el.querySelector('#revX').innerHTML = `<p class="expl">${ok ? `Correct.${deja ? '' : ` Back in ${j || 1} day${j > 1 ? 's' : ''}.`}` : 'Not quite. It comes back at the end of this set.'} ${inl(c.expl || '')} <a href="#${esc(c.lien)}">See more</a></p><button class="btn" id="revS">Continue</button>`;
    };
  };
  montre();
}

/* ---------- Sauvegarde : fichier et lien ---------- */
const CLES = () => ['mytho-choix', 'mytho-joueur-v1', ...Object.keys(MYTHOS).map(m => `mytho-${m}-v1`)];
function paquetSave() { save(); saveJ(); const d = {}; CLES().forEach(k => { const v = localStorage.getItem(k); if (v !== null) d[k] = k === 'mytho-choix' ? v : JSON.parse(v); }); return { app: 'mimir', v: 1, date: Date.now(), d }; }
async function flux(octets, T_) { return new Uint8Array(await new Response(new Blob([octets]).stream().pipeThrough(T_)).arrayBuffer()); }
async function versLien() {
  const o = await flux(new TextEncoder().encode(JSON.stringify(paquetSave())), new CompressionStream('gzip'));
  let s = ''; for (let i = 0; i < o.length; i += 8192) s += String.fromCharCode(...o.subarray(i, i + 8192));
  return location.origin + location.pathname + '#save=' + btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}
async function depuisLien(t) {
  const m = String(t).match(/save=([\w-]+)/); if (!m) throw 0;
  const o = Uint8Array.from(atob(m[1].replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
  return JSON.parse(new TextDecoder().decode(await flux(o, new DecompressionStream('gzip'))));
}
// Une sauvegarde vient de l'extérieur : on refuse tout texte qui pourrait contenir du code.
const propre = x => typeof x === 'string' ? !/[<>]/.test(x) : x && typeof x === 'object' ? Object.entries(x).every(([k, v]) => !/[<>"]/.test(k) && propre(v)) : true;
function resume(d) { const j = d['mytho-joueur-v1'] || {}, n = m => Object.values(d[`mytho-${m}-v1`]?.lecons || {}).filter(l => l.fini).length; return `${Number(j.xp) || 0} XP, ${Object.keys(MYTHOS).map(m => `${n(m)} ${MYTHOS[m]} lessons`).join(', ')}`; }
function importer(p) {
  if (p?.app !== 'mimir' || typeof p.d?.['mytho-joueur-v1'] !== 'object' || !propre(p.d)) { toast('This is not a valid save.'); return false; }
  const ici = paquetSave();
  if (!confirm(`Replace the progress on this device?\n\nHere: ${resume(ici.d)}\nIn the save (${new Date(Number(p.date) || 0).toLocaleString('en-GB')}): ${resume(p.d)}\n\nThe current progress is kept aside, so you can undo.`)) return false;
  localStorage.setItem('mytho-secours', JSON.stringify(ici)); ecrireSave(p.d); return true;
}
function ecrireSave(d) { CLES().forEach(k => { if (d[k] === undefined) localStorage.removeItem(k); else localStorage.setItem(k, typeof d[k] === 'string' ? d[k] : JSON.stringify(d[k])); }); location.hash = '#statut'; location.reload(); }
function lienEntrant() { if (!location.hash.startsWith('#save=')) return false; const h = location.hash; history.replaceState(null, '', '#statut'); depuisLien(h).then(p => { if (!importer(p)) route(); }).catch(() => toast('This link is damaged or incomplete.')); return true; }
function panneauSave() {
  const j = J.sauv ? Math.floor((Date.now() - J.sauv) / 864e5) : null, sec = localStorage.getItem('mytho-secours');
  return `<h2 id="sauv">Save and transfer</h2><p class="${j === null || j > 7 ? 'alerte' : 'meta'}">${j === null ? 'You have no backup yet. If the browser data is cleared, your progress is lost.' : j === 0 ? 'Last backup: today.' : `Last backup: ${j} day${j > 1 ? 's' : ''} ago.`}</p>
    <p class="hl-btns"><button class="btn" data-sv="lien">Send to another device</button><button class="btn sec" data-sv="fichier">Download a backup</button><button class="btn sec" data-sv="ouvrir">Restore from a file</button><button class="btn sec" data-sv="coller">Paste a link</button>${sec ? '<button class="btn sec" data-sv="annuler">Undo the last import</button>' : ''}</p>
    <input type="file" id="svF" accept=".json,application/json" hidden><p class="meta">“Send” makes a private link that contains your whole progress. Open it on the other device and confirm. Nothing goes through a server, but anyone who has the link can see your progress.</p>`;
}
const fait = () => { J.sauv = Date.now(); saveJ(); route(); };
app.addEventListener('change', async e => { if (e.target.id !== 'svF' || !e.target.files[0]) return; try { importer(JSON.parse(await e.target.files[0].text())); } catch (x) { toast('This file cannot be read.'); } e.target.value = ''; });
app.addEventListener('click', async e => {
  const a = e.target.closest('[data-sv]')?.dataset.sv; if (!a) return;
  if (a === 'ouvrir') return document.getElementById('svF').click();
  if (a === 'annuler') { const p = JSON.parse(localStorage.getItem('mytho-secours')); if (confirm(`Go back to the previous progress?\n\n${resume(p.d)}`)) { localStorage.removeItem('mytho-secours'); ecrireSave(p.d); } return; }
  if (a === 'coller') { const t = prompt('Paste the transfer link:'); if (t) depuisLien(t).then(importer).catch(() => toast('This link is damaged or incomplete.')); return; }
  if (a === 'fichier') { const u = URL.createObjectURL(new Blob([JSON.stringify(paquetSave())], { type: 'application/json' })), l = document.createElement('a'); l.href = u; l.download = `mimir-save-${new Date().toISOString().slice(0, 10)}.json`; l.click(); setTimeout(() => URL.revokeObjectURL(u), 5e3); toast('Backup downloaded.'); return fait(); }
  try {
    const u = await versLien();
    if (navigator.share && matchMedia('(pointer:coarse)').matches) await navigator.share({ title: "Mimir's Well: my progress", url: u });
    else { await navigator.clipboard.writeText(u); toast('Link copied. Paste it in the browser of your other device.'); }
    fait();
  } catch (x) { if (x?.name !== 'AbortError') toast('The link could not be shared here. Use “Download a backup” instead.'); }
});

/* ---------- Statistiques ---------- */
const duree = s => s < 3600 ? `${Math.floor(s / 60)} min` : `${Math.floor(s / 3600)} h ${Math.floor(s % 3600 / 60)} min`;
function vStats() {
  const chap = Object.entries(CHAPITRES).map(([n, nom]) => {
    const ids = D.lecons.filter(l => String(l.chapitre) === n).flatMap(l => (l.quiz || []).map((_, k) => `q:${l.id}:${k}`)); let b = 0, f = 0, m = 0;
    ids.forEach(i => { const s = S.qs[i]; if (s) { b += s[0]; f += s[1]; } if ((S.cartes[i]?.b || 0) >= 3) m++; }); return { nom, total: ids.length, b, f, m };
  });
  const faibles = Object.entries(S.qs).filter(([, s]) => s[1]).map(([id, s]) => { const [t, l, k] = id.split(':'); return { q: t === 'q' ? L(l)?.quiz?.[k]?.q : t === 'p' ? `Who is ${P(l)?.nom}?` : `What does “${l}” mean?`, s, lien: t === 'q' ? 'lecon-' + l : t === 'p' ? 'perso-' + l : 'glossaire' }; }).filter(x => x.q && x.s[1] >= x.s[0]).sort((a, b) => b.s[1] - a.s[1]).slice(0, 8);
  const n = jourN(), jours = Array.from({ length: 14 }, (_, i) => J.jours[n - 13 + i] || [0, 0]), max = Math.max(1, ...jours.map(j => j[0])), tb = Object.values(S.qs).reduce((a, s) => a + s[0], 0), tf = Object.values(S.qs).reduce((a, s) => a + s[1], 0);
  const m = chap.filter(c => c.b + c.f >= 5).sort((a, b) => part100(a.b, a.b + a.f) - part100(b.b, b.b + b.f));
  return `<a class="retour" href="#statut">← Status</a><h1>Statistics</h1><p class="chiffres"><span><b>${tb + tf ? part100(tb, tb + tf) + '%' : '–'}</b> right answers</span><span><b>${tb + tf}</b> answers</span><span><b>${duree(J.temps)}</b> played</span><span><b>${J.streak}</b> day streak</span></p>
    ${m.length > 1 ? `<p>Strongest: <b>${esc(m.at(-1).nom)}</b>. To work on: <b>${esc(m[0].nom)}</b>.</p>` : ''}
    <h2>Mastery by chapter</h2><p class="meta">A question is mastered when you got it right on 3 reviews in a row, spread over several days.</p>
    ${chap.map(c => `<div class="st-ch"><span>${esc(c.nom)}</span><b>${c.m}/${c.total}</b><div class="barre sysbar"><i style="width:${part100(c.m, c.total)}%"></i></div><small>${c.b + c.f ? `${part100(c.b, c.b + c.f)}% right over ${c.b + c.f} answer${c.b + c.f > 1 ? 's' : ''}` : 'Not started'}</small></div>`).join('')}
    <h2>Last 14 days</h2><div class="st-j" role="img" aria-label="Answers per day over the last 14 days, busiest day ${max}">${jours.map((j, i) => `<span title="${j[0]} answers, ${j[1]} right"><small>${j[0] || ''}</small><i style="height:${j[0] / max * 80}px"></i><small>${i === 13 ? 'Today' : new Date(Date.now() - (13 - i) * 864e5).getDate()}</small></span>`).join('')}</div>
    <h2>Weak points</h2>${faibles.length ? `<ul class="qlist">${faibles.map(x => `<li><span><a href="#${esc(x.lien)}">${inl(x.q)}</a></span><b>${x.s[1]} missed · ${x.s[0]} right</b></li>`).join('')}</ul><p><a class="btn" href="#revision">Review now</a></p>` : '<p>No weak point yet. Your mistakes will show up here.</p>'}
    <p class="meta">Counted since this feature was added, for the mythology you are in. Time and days cover both.</p>`;
}

/* ---------- Mode survie ---------- */
function vSurvie() { return `<a class="retour" href="#jeux">← Games</a><h1>Survival</h1><div id="surv"><section class="syswin"><p class="sys-h">◆ SYSTEM · SURVIVAL</p><p>Three hearts, endless questions, and less and less time: from 15 seconds down to 5.</p><p>Best run: <b>${S.survie.best}</b></p><p class="meta">1 coin per right answer, up to 40 coins a day. +2 XP each.</p><button class="btn" id="survGo">Start</button></section></div>`; }
function survie() {
  const el = document.getElementById('surv'); if (!el) return;
  let n = 0, vies = 3, file = [], timer; const debut = S.survie.best;
  const tour = () => {
    if (!el.isConnected) return; if (!file.length) file = shuffle(poolQ().concat(n >= 20 || S.prestige ? shuffle(questionsMaitre()).slice(0, 20) : []));
    const q = file.pop(), ord = shuffle(q.choix.map((_, j) => j)), t = Math.max(5, 15 - n * .25); let clos = false;
    el.innerHTML = `<div class="surv-t"><span class="coeurs">${'❤'.repeat(vies)}<s>${'❤'.repeat(3 - vies)}</s></span><b>${n}</b></div><span class="chrono"><i style="animation:vide ${t}s linear forwards"></i></span><p class="q">${inl(q.q)}</p>${choixHTML(q.choix, ord)}<div id="survM"></div>`;
    const rep = (k, b) => {
      if (clos || !el.isConnected) return; clos = true; clearTimeout(timer); const ok = k === q.bonne; noteRep(q, ok); el.querySelector('.chrono i').style.animationPlayState = 'paused';
      el.querySelectorAll('.choix button').forEach(x => { x.disabled = true; if (+x.dataset.k === q.bonne) x.classList.add('bon'); });
      if (ok) { n++; J.total.bonnes++; evt('bonnes'); son('hit'); } else { vies--; b?.classList.add('faux'); son('faux'); el.querySelector('#survM').innerHTML = `<p class="expl">${k === null ? 'Too slow. ' : ''}${inl(q.explication || '')}</p>`; }
      setTimeout(() => vies ? tour() : fin(), ok ? 500 : 2200);
    };
    el.onclick = e => { const b = e.target.closest('.choix button'); if (b) rep(+b.dataset.k, b); };
    timer = setTimeout(() => rep(null), t * 1000);
  };
  const fin = () => {
    if (S.survie.jour !== jourN()) { S.survie.jour = jourN(); S.survie.or = 0; }
    const or = Math.min(n, 40 - S.survie.or); S.survie.or += or; S.survie.best = Math.max(S.survie.best, n); save();
    if (or) gagnerMonnaie(or, true); if (n) gainXP(n * 2); verifSucces();
    el.innerHTML = `<section class="syswin"><p class="sys-h">◆ SYSTEM · RUN OVER</p><p class="score">${n}</p><p>${n > debut ? 'New record!' : `Your record is ${debut}.`} +${or} ${MON().ico}</p><button class="btn" id="survGo">Try again</button></section>`; el.onclick = null;
  };
  tour();
}
app.addEventListener('click', e => { if (e.target.id === 'survGo') survie(); });

/* ---------- Chronologie ---------- */
function vChrono() {
  return `<a class="retour" href="#jeux">← Games</a><h1>In order</h1><p>Tap the events of a myth in the order they happen. Each mistake costs 5 seconds.</p><div id="chrono-z"><p><button class="btn" data-suite="-1">Random myth</button></p>
    <div class="grille">${(PL().suites || []).map((s, i) => `<button class="carte xp-node" data-suite="${i}"><div><h3>${esc(s.titre)}</h3><p>${s.etapes.length} events · ${S.chrono[s.titre] ? `best ${S.chrono[s.titre].toFixed(1)} s` : 'not played yet'}</p></div></button>`).join('')}</div></div>`;
}
function chronoJeu(i) {
  const el = document.getElementById('chrono-z'), s = PL().suites[i < 0 ? Math.floor(Math.random() * PL().suites.length) : i]; if (!el || !s) return;
  let k = 0, err = 0; const t0 = Date.now(), ord = shuffle(s.etapes.map((_, j) => j)), sec = () => (Date.now() - t0) / 1000 + err * 5;
  el.innerHTML = `<h2>${esc(s.titre)}</h2><p class="chiffres"><span><b id="chT">0</b> s</span><span><b id="chE">0</b> mistakes</span></p><ol class="ch-ok" id="chO"></ol><div class="choix" id="chL">${ord.map(j => `<button data-e="${j}">${esc(s.etapes[j])}</button>`).join('')}</div><div id="chF"></div>`; window.scrollTo(0, 0);
  const h = setInterval(() => { const x = document.getElementById('chT'); if (!x || k >= s.etapes.length) return clearInterval(h); x.textContent = Math.floor(sec()); }, 250);
  el.querySelector('#chL').onclick = e => {
    const b = e.target.closest('[data-e]'); if (!b) return;
    if (+b.dataset.e !== k) { err++; son('faux'); el.querySelector('#chE').textContent = err; b.classList.remove('non'); void b.offsetWidth; b.classList.add('non'); return; }
    k++; son('hit'); el.querySelector('#chO').insertAdjacentHTML('beforeend', `<li>${b.innerHTML}</li>`); b.remove(); if (k < s.etapes.length) return;
    const t = sec(), av = S.chrono[s.titre], rec = !av || t < av; if (rec) S.chrono[s.titre] = t;
    if (S.chronoJ.jour !== jourN()) S.chronoJ = { jour: jourN(), n: 0 }; const paye = S.chronoJ.n++ < 5 && err <= 2; save(); gainXP(err ? 8 : 15); const or = paye ? gagnerMonnaie(err ? 5 : 10, true) : 0; verifSucces();
    el.querySelector('#chT').textContent = t.toFixed(1);
    el.querySelector('#chF').innerHTML = `<p class="score">${err ? 'Done' : 'Perfect'}: ${t.toFixed(1)} s${rec ? ' · new record' : ''}${or ? ` · +${or} ${MON().ico}` : ''}</p><p class="hl-btns"><button class="btn" data-suite="-1">Another myth</button><a class="btn sec" href="#${esc(s.lien)}">Read this myth</a><button class="btn sec" id="chTous">All myths</button></p>`;
  };
}
app.addEventListener('click', e => { const s = e.target.closest('[data-suite]'); if (s) chronoJeu(+s.dataset.suite); if (e.target.id === 'chTous') route(); });

/* ---------- Glossaire ---------- */
function vGlossaire() {
  return `<a class="retour" href="#jeux">← Games</a><h1>Glossary</h1><p>${MYTHO === 'grecque' ? 'The pronunciations are the usual English ones, not those of ancient Greek.' : 'The pronunciations are close to Old Norse, written the English way. The part in capitals is stressed.'}</p><input type="search" id="gloQ" placeholder="Search a word or a meaning" aria-label="Search the glossary"><div id="gloL">${listeGlo('')}</div>`;
}
function listeGlo(t) {
  const plat = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(), g = (PL().glossaire || []).filter(x => plat(x.mot + ' ' + x.original + ' ' + x.sens).includes(plat(t))).sort((a, b) => a.mot.localeCompare(b.mot));
  return g.length ? `<dl class="glo">${g.map(x => `<div><dt>${esc(x.mot)}${x.original !== x.mot ? ` <span>${esc(x.original)}</span>` : ''} <em>${esc(x.pron)}</em></dt><dd>${esc(x.sens)} <a href="#${esc(x.lien)}">See more</a></dd></div>`).join('')}</dl>` : '<p>No word matches your search.</p>';
}
app.addEventListener('input', e => { if (e.target.id === 'gloQ') document.getElementById('gloL').innerHTML = listeGlo(e.target.value); });

/* ---------- Arbre généalogique ---------- */
const AR = { racine: null, ferme: new Set(), sel: null };
function foret() { // chaque personnage apparaît une fois, sous son père, ou sa mère si le père n'est pas dans l'appli
  const par = {}, enf = {};
  D.personnages.forEach(p => { const f = famille(p).parents.map(x => x.id), q = [p.pere, p.mere, ...f].find(x => x && f.includes(x)); if (q) { par[p.id] = q; (enf[q] ??= []).push(p.id); } });
  const taille = id => 1 + (enf[id] || []).reduce((a, x) => a + taille(x), 0);
  return { par, enf, racines: D.personnages.filter(p => !par[p.id] && enf[p.id]).map(p => ({ id: p.id, n: taille(p.id) })).sort((a, b) => b.n - a.n) };
}
function vArbre() {
  const F = foret(); if (!F.racines.some(r => r.id === AR.racine)) { AR.racine = F.racines[0]?.id; AR.sel = null; }
  const LX = 176, LY = 58, W = 146, H_ = 46, pos = {}; let y = 0, dmax = 0;
  const place = (id, d) => { dmax = Math.max(dmax, d); const e = AR.ferme.has(id) ? [] : F.enf[id] || []; if (!e.length) pos[id] = [d, y++]; else { e.forEach(x => place(x, d + 1)); pos[id] = [d, (pos[e[0]][1] + pos[e.at(-1)][1]) / 2]; } };
  place(AR.racine, 0);
  const lignee = new Set(); for (let x = AR.sel; x; x = F.par[x]) lignee.add(x);
  const X = d => d * LX + 4, Y = r => r * LY + 4, haut = y * LY + 8, large = (dmax + 1) * LX;
  const traits = Object.keys(pos).filter(i => pos[F.par[i]]).map(i => { const [a, b] = pos[F.par[i]], [c, d] = pos[i], x1 = X(a) + W, y1 = Y(b) + H_ / 2, x2 = X(c), y2 = Y(d) + H_ / 2, m = (x1 + x2) / 2; return `<path class="${lignee.has(i) ? 'on' : ''}" d="M${x1} ${y1}H${m}V${y2}H${x2}"/>`; }).join('');
  const noeuds = Object.entries(pos).map(([i, [d, r]]) => { const p = P(i), n = (F.enf[i] || []).length; return `<div class="ar-n ${lignee.has(i) ? 'on' : ''} ${AR.sel === i ? 'sel' : ''}" style="left:${X(d)}px;top:${Y(r)}px"><button data-ar="${esc(i)}"><span class="xp-mini">${thumb('perso:' + i)}</span><b>${esc(p.nom)}</b></button>${n ? `<button class="ar-p" data-arp="${esc(i)}" aria-expanded="${!AR.ferme.has(i)}" aria-label="${AR.ferme.has(i) ? 'Show' : 'Hide'} the children of ${esc(p.nom)}">${AR.ferme.has(i) ? n : '−'}</button>` : ''}</div>`; }).join('');
  return `<a class="retour" href="#personnages">← Gods and creatures</a><h1>Family tree</h1><p>Tap a name to see the whole family. Tap the small round button to fold a branch.</p>
    <div class="chips">${F.racines.map(r => `<button class="chip simple ${r.id === AR.racine ? 'on' : ''}" data-arr="${esc(r.id)}">${esc(P(r.id).nom)} · ${r.n}</button>`).join('')}</div>
    <div id="arF">${ficheAr()}</div><div class="ar-z" id="arZ" tabindex="0" aria-label="Family tree, scroll to explore"><div style="width:${large}px;height:${haut}px"><svg width="${large}" height="${haut}" aria-hidden="true">${traits}</svg>${noeuds}</div></div>
    <p class="meta">Each figure appears once, under the father when the app has him, otherwise under the mother. Ancient sources often disagree: this tree follows the versions used in the lessons.</p>`;
}
function ficheAr() {
  const p = P(AR.sel); if (!p) return ''; const f = famille(p), l = (t, xs) => xs.length ? `<p><span class="meta">${t}:</span> ${xs.map(x => `<button class="lien-btn" data-ar="${esc(x.id)}">${esc(x.nom)}</button>`).join(', ')}</p>` : '';
  return `<div class="encadre"><h3>${esc(p.nom)}</h3><p>${esc(p.role)}</p>${l('Parents', f.parents)}${l('Partners', f.conjoints)}${l('Children', f.enfants)}<a href="#perso-${esc(p.id)}">Open the profile</a></div>`;
}
function redessineAr(centre) {
  const z = document.getElementById('arZ'), s = z && [z.scrollLeft, z.scrollTop]; app.innerHTML = vArbre(); const n = document.getElementById('arZ'); if (s) [n.scrollLeft, n.scrollTop] = s;
  const c = centre && n.querySelector('.sel'); if (c) n.scrollTo({ left: c.offsetLeft - n.clientWidth / 2 + 73, top: c.offsetTop - n.clientHeight / 2 });
}
app.addEventListener('click', e => {
  const r = e.target.closest('[data-arr]'), q = e.target.closest('[data-arp]'), a = e.target.closest('[data-ar]');
  if (r) { AR.racine = r.dataset.arr; AR.sel = null; return redessineAr(); }
  if (q) { const i = q.dataset.arp; AR.ferme.has(i) ? AR.ferme.delete(i) : AR.ferme.add(i); return redessineAr(); }
  if (!a) return; const F = foret(); let x = a.dataset.ar; AR.sel = x; while (F.par[x]) { x = F.par[x]; AR.ferme.delete(x); }
  const dedans = F.enf[x]; if (dedans) AR.racine = x; redessineAr(!!dedans);
});

const VUES_PLUS = { stats: vStats, survie: vSurvie, chronologie: vChrono, glossaire: vGlossaire, arbre: vArbre };
const APRES_PLUS = {};
const JEUX_PLUS = [['duel', 'Card duel', 'A turn-based card battle against the computer, with your own cards.'], ['survie', 'Survival', 'Three hearts, endless questions, less and less time.'], ['chronologie', 'In order', 'Put the events of a myth back in order, against the clock.'], ['glossaire', 'Glossary', 'Old words, what they mean and how to say them.'], ['arbre', 'Family tree', 'Who is whose child? Explore the great families.']];
