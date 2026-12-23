/* ---------- Bilan de la semaine : ce qui est appris, ce qui se mélange encore, puis cinq minutes ciblées ---------- */
/* Une photo de la progression est prise au début de chaque semaine ; le bilan est la différence avec la précédente. */
const photo = () => ({ n: semN(), l: Object.keys(S.lecons).filter(k => S.lecons[k]?.fini), h: Object.keys(S.histoires), c: Object.keys(S.tcg.c).length });
function bilanSemaine() {
  if (!S.photo) { S.photo = photo(); save(); return S.bilan; }
  if (S.photo.n === semN()) return S.bilan;
  const a = S.photo, b = photo(), moins = (x, y) => { const v = new Set(y); return x.filter(k => !v.has(k)); };
  S.bilan = { n: b.n, de: a.n, l: moins(b.l, a.l), h: moins(b.h, a.h), c: Math.max(0, b.c - a.c), fait: null }; S.photo = b; save(); return S.bilan;
}
const joursSem = n => Array.from({ length: 7 }, (_, i) => J.jours[n * 7 - 3 + i] || [0, 0]);
/* Les questions les plus fragiles : ratées la dernière fois, puis ratées plus souvent que réussies, puis celles qui sont dues */
function fragiles() {
  const f = c => { const m = S.cartes[c.id], q = S.qs[c.id] || [0, 0]; return !m ? 0 : (m.b === 0 ? 100 : 0) + (q[1] >= q[0] && q[1] ? 40 + Math.min(20, q[1] * 4) : 0) + (m.b > 0 && m.due <= Date.now() ? 10 : 0) - m.b; };
  return shuffle(cartesRev()).map(c => [f(c), c]).filter(x => x[0] > 0).sort((a, b) => b[0] - a[0]).slice(0, 15).map(x => x[1]);
}
function vSemaine() {
  const b = bilanSemaine(), n = b ? b.n - 1 : semN(), j = joursSem(n), tot = j.reduce((a, x) => a + x[0], 0), ok = j.reduce((a, x) => a + x[1], 0), max = Math.max(1, ...j.map(x => x[0])), actifs = j.filter(x => x[0]).length, av = joursSem(n - 1), avT = av.reduce((a, x) => a + x[0], 0), avP = avT ? part100(av.reduce((a, x) => a + x[1], 0), avT) : null;
  const date = k => new Date(Date.now() - (jourN() - k) * 864e5).toLocaleDateString('en-GB', { day: 'numeric', month: 'long' }), p = tot ? part100(ok, tot) : 0, dif = avP == null || !tot ? 0 : p - avP;
  const liste = (ids, get, h, t) => ids.length ? `<h3>${t}</h3><ul class="sem-l">${ids.map(get).filter(Boolean).map(x => `<li><a href="#${h}-${esc(x.id)}">${esc(x.titre)}</a></li>`).join('')}</ul>` : '';
  const l = b ? b.l : [], hi = b ? b.h : [], pr = paires().filter(x => !paireSue(x.k)).sort((x, y) => S.conf[y.k] - S.conf[x.k]).slice(0, 4), fr = fragiles();
  return `<a class="retour" href="#accueil">← Home</a><h1>Your week</h1><p class="intro">${date(n * 7 - 3)} to ${date(n * 7 + 3)}${b ? '' : ' · your first weekly review comes next Monday, this is the week so far'}</p>
  <p class="chiffres"><span><b>${tot}</b> answers</span><span><b>${tot ? p + '%' : '–'}</b> right${dif ? ` <small class="${dif > 0 ? 'mieux' : ''}">${dif > 0 ? '▲' : '▼'} ${Math.abs(dif)}</small>` : ''}</span><span><b>${actifs}/7</b> days</span><span><b>${J.streak}</b> day streak</span></p>
  <div class="st-j sem-j" role="img" aria-label="Answers per day, busiest day ${max}">${j.map((x, i) => `<span><small>${x[0] || ''}</small><i style="height:${x[0] / max * 70}px"></i><small>${'MTWTFSS'[i]}</small></span>`).join('')}</div>
  <div class="ac-2"><section class="ac-b"><h2>Learned</h2>${l.length || hi.length || b?.c ? liste(l, L, 'lecon', `${l.length} lesson${l.length > 1 ? 's' : ''}`) + liste(hi, H, 'histoire', `${hi.length} stor${hi.length > 1 ? 'ies' : 'y'}`) + (b.c ? `<p class="meta">${b.c} new card${b.c > 1 ? 's' : ''} in your collection.</p>` : '') : `<p class="meta">${b ? 'No new lesson or story that week. One short lesson is enough to start again.' : 'The list of what you learned appears on Monday.'}</p>`}</section>
  <section class="ac-b"><h2>Still mixed up</h2>${pr.length ? `<ul class="sem-p">${pr.map(x => `<li><a href="#perso-${esc(x.p[0].id)}">${esc(x.p[0].nom)}</a><span>and</span><a href="#perso-${esc(x.p[1].id)}">${esc(x.p[1].nom)}</a><small>${esc(x.p[0].role)} · ${esc(x.p[1].role)}</small></li>`).join('')}</ul>` : '<p class="meta">You are not confusing any two figures at the moment.</p>'}</section></div>
  <section class="syswin" id="semR"><p class="sys-h">◆ FIVE MINUTES ON YOUR WEAK POINTS</p>${fr.length ? `<p>${fr.length} question${fr.length > 1 ? 's' : ''}, the ones you miss most.${b && !b.fait ? ` Finish the set for ${jMon()} <b>60</b>.` : ''}</p><button class="btn" data-sem>Start</button><div id="rev"></div>` : '<p>Nothing is weak right now. Your mistakes will show up here.</p><a class="btn sec" href="#parcours">Learn something new</a>'}</section>`;
}
VUES_PLUS.semaine = vSemaine;
app.addEventListener('click', e => {
  if (!e.target.closest('[data-sem]')) return; e.target.closest('[data-sem]').remove(); const f = fragiles(), but = S.revues + f.length; revTour(f);
  const el = document.getElementById('rev'), o = new MutationObserver(() => { if (!el.querySelector('#encore')) return; o.disconnect(); const b = S.bilan; if (b && !b.fait && S.revues >= but) { b.fait = jourN(); save(); gagnerMonnaie(60); } }); o.observe(el, { childList: true });
});
/* Sur l'accueil : à partir du lundi, jusqu'à ce que la petite révision soit faite */
function bandeauSem() {
  const b = bilanSemaine(); if (!b || b.n !== semN() || b.fait) return ''; const t = joursSem(b.n - 1).reduce((a, x) => a + x[0], 0); if (!t && !b.l.length && !b.h.length) return '';
  return `<a class="jour-b sem-b" href="#semaine"><span><b>Your week in review</b><small>${b.l.length} lesson${b.l.length === 1 ? '' : 's'}, ${b.h.length} stor${b.h.length === 1 ? 'y' : 'ies'}, ${t} answers. Then five minutes on your weak points.</small></span><span aria-hidden="true">›</span></a>`;
}
