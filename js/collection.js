/* Collection : page de chaque carte, étude (apprendre pour gagner des étoiles), vitrine, et toutes les mythologies réunies. */
const AU = { pret: false, M: {} }; // les autres mythologies, chargées seulement quand il le faut
const ctxM = m => m === MYTHO ? { D, C: CARTES, S, sets: PG().sets || [] } : AU.M[m] || { D: {}, C: [], S: { tcg: { c: {}, equipe: [] } }, sets: [] };
const toutesC = () => [...CARTES, ...AUTRES().flatMap(m => ctxM(m).C)];
const carteDe = cle => { const [m, id] = String(cle).split(':'); return ctxM(m).C.find(c => c.id === id); };
async function chargerAutre() {
  if (AU.pret) return; await Promise.all(AUTRES().map(chargerUne)); lireAutre(); AU.pret = AUTRES().every(m => ctxM(m).C.length);
}
async function chargerUne(m) {
  if (ctxM(m).C.length) return; const b = `data/${m}/`, r = REG[m].racine || b;
  const [personnages, histoires, lecons, medias, prog, coll] = await Promise.all([getJSON(b + 'personnages.json', []), getJSON(b + 'histoires.json', []), getJSON(b + 'lecons.json', []), getJSON(r + 'medias.json', { images: {}, liens: {} }), getJSON(b + 'progression.json', {}), getJSON(b + 'collection.json', {})]);
  Object.entries(prog.media || {}).forEach(([k, x]) => { medias.images[k] = x; medias.liens[k] = k; });
  Object.entries(TEINTES).forEach(([t, l]) => l.split(' ').forEach(id => { if (medias.images[id]) medias.images[id].t = t; }));
  const X = AU.M[m] = { D: { personnages, histoires, lecons, medias }, S: {}, sets: [...(prog.sets || []), ...(coll.sets || [])] };
  X.C = fabriquerCartes(prog, coll, id => byId(personnages, id), m).map(c => ({ ...c, pic: medias.images[c.img || medias.liens[c.image]] || null, emb: coll.icones?.[c.icone] || '' }));
}
const lireAutre = () => Object.entries(AU.M).forEach(([m, x]) => { x.S = Sde(m); x.S.tcg ??= { c: {}, equipe: [] }; x.S.tcg.c ??= {}; x.S.tcg.equipe ??= []; });
const attente = () => `<p class="meta" id="auAtt">Fetching the other mythologies…</p>`;
const apresAutre = () => { if (AU.pret) return; const h = location.hash; chargerAutre().then(() => { if (location.hash !== h) return; if (AU.pret) route(); else { const e = document.getElementById('auAtt'); if (e) e.textContent = 'The other mythologies could not be loaded. Connect to the internet once, then try again.'; } }); };

/* ---------- 1. La page d'une carte ---------- */
const flipHTML = c => `<div class="flip-z"><div class="flip"><div class="recto">${carteHTML(c, { fixe: true })}</div><div class="dosv">${versoCarte(c)}</div></div><button type="button" class="btn sec" id="flipB">⟲ Flip the card</button></div>`;
const pansImg = c => { const k = c.m + ':' + c.id, a = PERSO_IMG[k]; return `<div class="mon-img"><p class="meta">Back of the card: your modern version</p>${J.pop !== false && PERSONNES.has(c.type) ? `<a class="btn sec" href="${esc(lienDesign(c.nom, '', c.m))}" target="_blank" rel="noopener">Find a design ↗</a>` : ''}<label class="btn sec">${a ? 'Change picture' : 'Use my picture'}<input type="file" accept="image/*" data-img-carte="${esc(k)}"></label>${a ? `<button class="btn sec" data-img-retire="${esc(k)}">Remove</button>` : ''}<p class="meta">The painting stays on the front. Your picture stays on this device.</p></div>`; };
const motsNom = c => { const n = c.nom.replace(/^(The|An?) /, '').replace(/ \(.*/, ''); return n.length > 3 ? [n] : []; };
const cite = (t, c) => motsNom(c).some(n => new RegExp(`(^|[^\\p{L}])${n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}(?![\\p{L}])`, 'u').test(t));
function vFicheC(cle) {
  const [m, id] = cle.includes(':') ? cle.split(':') : [MYTHO, cle];
  if (!MYTHOS[m]) return v404();
  if (m !== MYTHO) { if (!AU.pret) return `<h1>Card</h1>${attente()}`; lireAutre(); }
  const X = ctxM(m), c = X.C.find(x => x.id === id); if (!c) return v404();
  const st = X.S.tcg.c[id], ici = m === MYTHO, retour = `<a class="retour" href="#${ici ? (MOI().chantier ? 'carte' : 'cartes') : 'toutes'}">← ${ici ? (MOI().chantier ? 'Map' : 'My collection') : 'Every mythology'}</a>`;
  if (!st) return `${retour}<h1>Card #${c.n}</h1><div class="fc"><div class="flip-z">${carteHTML(c, { fixe: true })}</div><div><p><strong>You do not own this card yet.</strong></p><p>It is ${/^[aeiou]/i.test(RNOM[c.rarete]) ? 'an' : 'a'} ${RNOM[c.rarete]} card of the ${MYTHOS[m]} collection. ${ici && MOI().chantier ? 'It hides somewhere on the map: beat it to win its card.' : 'Open packs to find it'}${ici && !MOI().chantier ? `, or get it for ${ECHANGE[c.rarete]} ${jEcl()} ${ECL().nom}` : ''}${ici && MOI().chantier ? '' : '.'}</p>${ici && MOI().chantier ? '<a class="btn" href="#carte">Open the map</a>' : ici ? `<button class="btn" data-manque="${esc(id)}">Exchange counter</button><dialog id="carteD"></dialog>` : ''}</div></div>`;
  const p = c.perso && byId(X.D.personnages, c.perso), lien = (h, t) => ici ? `<a class="chip simple" href="#${esc(h)}">${esc(t)}</a>` : `<button class="chip simple" data-vers="${esc(m)}" data-h="${esc(h)}">${esc(t)}</button>`;
  const hs = X.D.histoires.filter(h => (h.cartes || []).includes(id) || (p ? (h.personnages || []).includes(p.id) : cite(h.texte + ' ' + h.titre, c))).slice(0, 8);
  const ls = X.D.lecons.filter(l => p?.lecon === l.id || (!p && (l.sections || []).some(s => cite((s.titre || '') + ' ' + (s.texte || ''), c)))).slice(0, 5);
  const alb = X.sets.filter(s => s.cartes.includes(id));
  const pr = [...new Set([...X.C.filter(x => x !== c && (cite(c.texte || '', x) || cite(x.texte || '', c))), ...alb.flatMap(s => s.cartes.map(i => X.C.find(y => y.id === i)).filter(x => x && x !== c))])].slice(0, 6);
  const eues = X.C.filter(x => X.S.tcg.c[x.id]), k = eues.indexOf(c), av = eues[(k - 1 + eues.length) % eues.length], ap = eues[(k + 1) % eues.length];
  let fam = ''; if (p) { const L = X.D.personnages, noms = l => [...new Set(l)].map(i => byId(L, i)).filter(Boolean), li = (t, l) => l.length ? `<p><b>${t}:</b> ${l.map(x => lien('perso-' + x.id, x.nom)).join(' ')}</p>` : '';
    fam = li('Parents', noms([p.pere, p.mere, ...L.filter(x => (x.enfants || []).includes(p.id)).map(x => x.id)])) + li('Partners', noms([...(p.conjoints || []), ...L.filter(x => (x.conjoints || []).includes(p.id)).map(x => x.id)])) + li('Children', noms([...(p.enfants || []), ...L.filter(x => x.pere === p.id || x.mere === p.id).map(x => x.id)])); }
  const n3 = Math.min(3, st.n + (st.s || 0)), vit = slotVit(m + ':' + id);
  return `${retour}<div class="fc"><div>${flipHTML(c)}${eues.length > 1 ? `<div class="fc-nav"><a class="btn sec" href="#fiche-${esc(m + ':' + av.id)}" aria-label="Previous card">←</a><span class="meta">${k + 1} / ${eues.length}</span><a class="btn sec" href="#fiche-${esc(m + ':' + ap.id)}" aria-label="Next card">→</a></div>` : ''}</div>
  <div><p class="sur">${MYTHOS[m]} · ${GTYPE[c.type] || c.groupe} · ${RNOM[c.rarete]} · #${c.n} · ${'★'.repeat(st.star)}${'☆'.repeat(5 - st.star)}${st.holo ? ' · Holo' : ''}</p><h1>${esc(c.nom)}</h1>
    <p class="fc-t">${esc(c.texte || '')}</p>${legendeCarte(c)}${p ? `<h2>The real story</h2>${ici ? resumeP(p) : fmt(p.resume)}` : ''}
    <p class="sources">Source: ${esc(p?.sources?.length ? p.sources.join(' ; ') : c.source || 'see the lessons')}</p>
    ${fam ? `<h2>Family</h2><div class="fc-fam">${fam}</div>` : ''}
    ${hs.length || ls.length ? `<h2>Where to meet ${PERSONNES.has(c.type) ? 'them' : 'it'}</h2><div class="chips">${ls.map(l => lien('lecon-' + l.id, 'Lesson: ' + l.titre)).join('')}${hs.map(h => lien('histoire-' + h.id, h.titre)).join('')}</div>` : ''}
    ${p ? fiction(p) : ''}${pansImg(c)}
    <h2>In your deck</h2><p class="meta">In battle: ${bonusTxt(c)}. Duplicates: ${st.n}. ${st.star < 5 ? `Next star: ${n3}/3 (duplicates and study points).` : 'This card has all its stars.'}</p>
    <div class="suite">${ici ? `${st.star < 5 ? `<button class="btn" data-evol="${esc(id)}" ${n3 < 3 ? 'disabled' : ''}>Evolve · ${n3}/3</button>` : ''}${peutEtudier(c) ? `<button class="btn sec" data-etude="${esc(id)}">Study this card</button>` : ''}<button class="btn sec" data-equipe="${esc(id)}">${S.tcg.equipe.includes(id) ? 'Remove from deck' : 'Add to deck'}</button>` : `<button class="btn" data-vers="${esc(m)}" data-h="fiche-${esc(id)}">Open in ${MYTHOS[m]}</button>`}<button class="btn sec" data-vitrine="${esc(m + ':' + id)}">${vit ? 'Remove from showcase' : 'Put in my showcase'}</button></div><div id="etC"></div></div></div>
  ${alb.length ? `<h2>Albums</h2><div class="chips">${alb.map(s => `<span class="chip simple">${esc(s.nom)} <small>${s.cartes.filter(i => X.S.tcg.c[i]).length}/${s.cartes.length}</small></span>`).join('')}</div>` : ''}
  ${pr.length ? `<h2>Linked cards</h2><div class="tcg-grille">${pr.map(x => carteHTML(x, { nav: true })).join('')}</div>` : ''}`;
}

/* ---------- 2. La vitrine : 9 cadres, communs à toutes les mythologies ---------- */
const VIT = () => J.vitrine ??= {};
const slotVit = cle => Object.keys(VIT()).find(k => VIT()[k] && VIT()[k].replace('*', '') === cle);
function vVitrine() {
  const v = VIT(), autre = Object.values(v).some(x => x && !x.startsWith(MYTHO + ':')); if (autre && AU.pret) lireAutre();
  const n = Object.values(v).filter(Boolean).length;
  return `<a class="retour" href="#collections">← Cards and collections</a><h1>My showcase</h1><p>Your nine favourite cards, from every mythology. Turn each one to show the painting or your modern version.</p>${autre && !AU.pret ? attente() : ''}
  <div class="vit">${[1, 2, 3, 4, 5, 6, 7, 8, 9].map(i => { const x = v[i]; if (!x) return `<a class="vit-c vit-v" href="#toutes"><b>+</b><span>Choose a card</span></a>`; const cle = x.replace('*', ''), c = carteDe(cle); if (!c) return `<div class="vit-c vit-v"><span>${esc(cle.split(':')[1])}</span></div>`;
    return `<div class="vit-c"><div class="flip-z"><div class="flip ${x.endsWith('*') ? 'dos' : ''}"><div class="recto" ${x.endsWith('*') ? 'inert' : ''}>${carteHTML(c, { nav: true })}</div><div class="dosv" ${x.endsWith('*') ? '' : 'inert'}>${versoCarte(c)}</div></div></div><div class="vit-b"><button class="btn sec" data-vtour="${i}" aria-label="Turn ${esc(c.nom)}">⟲</button><button class="btn sec" data-vit-x="${i}" aria-label="Remove ${esc(c.nom)}">✕</button></div></div>`; }).join('')}</div><p class="meta">${n}/9 frames used.</p>`;
}

/* ---------- 3. Étudier : une bonne réponse vaut un double ---------- */
const auj = () => new Date().toLocaleDateString('sv'), ETMAX = 10;
const etJour = () => { const e = S.etude ??= { jour: '', n: 0, ok: 0 }; if (e.jour !== auj()) { e.jour = auj(); e.n = 0; e.ok = 0; } return e; };
// Chaque carte étudiée suit le même calendrier que la révision (S.cartes['c:<id>']) : ratée = demain, sue = 1, 3, 7, 16, 35 puis 90 jours.
const memo = c => S.cartes['c:' + c.id];
const peutEtudier = c => { const st = S.tcg.c[c.id], m = memo(c); return !!st && st.et !== auj() && etJour().n < ETMAX && (m ? m.due <= Date.now() : st.star < 5); };
const etudiee = (c, ok) => { const st = S.tcg.c[c.id]; if (!st) return; st.et = auj(); if (ok && st.star < 5) st.s = (st.s || 0) + 1; save(); };
const masque = (t, c) => { const p = c.perso && P(c.perso); [...motsNom(c), c.nom, ...(p?.autres_noms || [])].sort((a, b) => b.length - a.length).forEach(n => { if (n.length > 2) t = t.split(n).join('…'); }); return t; };
function questionC(c) {
  const p = c.perso && P(c.perso), pairs = CARTES.filter(x => x.id !== c.id && x.type === c.type && x.texte && !cite(c.texte, x)), f = [];
  const trois = l => shuffle(l).slice(0, 3), mk = (q, bon, faux) => ({ c, q, bon, choix: shuffle([bon, ...faux]) });
  if (pairs.length >= 3) {
    f.push(() => mk(`Which card is this? “${masque(c.texte, c)}”`, c.nom, trois(pairs).map(x => x.nom)));
    f.push(() => mk(`What do the old texts say about **${c.nom}**?`, masque(c.texte, c), trois(pairs.filter(x => !cite(x.texte, c))).map(x => masque(x.texte, x))));
  }
  const pere = p?.pere && P(p.pere); if (pere) { const nn = [p.mere, ...(p.conjoints || []), ...(p.enfants || [])], l = D.personnages.filter(x => x.id !== p.id && x.id !== pere.id && !nn.includes(x.id) && !(x.enfants || []).includes(p.id) && x.groupe === pere.groupe); if (l.length >= 3) f.push(() => mk(`Who is the father of **${p.nom}**?`, pere.nom, trois(l).map(x => x.nom))); }
  const ok = f.map(x => x()).filter(q => new Set(q.choix).size === 4); return ok.length ? ok[Math.floor(Math.random() * ok.length)] : null;
}
const rangE = c => { const m = memo(c); return !m ? 2 : m.b ? 1 : 0; }; // d'abord les ratées, puis celles à revoir, puis les nouvelles
const filetude = () => shuffle(CARTES.filter(peutEtudier)).sort((a, b) => rangE(a) - rangE(b) || S.tcg.c[a.id].star - S.tcg.c[b.id].star).slice(0, ETMAX - etJour().n);
function poserQ(el, liste, fin) {
  const c = liste.shift(), q = c && questionC(c); if (!c) return fin(); if (!q) return poserQ(el, liste, fin);
  el.innerHTML = `<section class="syswin et"><p class="sys-h">◆ SYSTEM · STUDY ${etJour().n + 1}/${ETMAX}</p><p class="q">${inl(q.q)}</p><div class="choix">${q.choix.map((x, i) => `<button data-i="${i}">${esc(x)}</button>`).join('')}</div><div class="et-r" role="status"></div></section>`;
  el.querySelector('.choix').onclick = e => {
    const b = e.target.closest('button'); if (!b || b.disabled) return;
    const juste = q.choix[+b.dataset.i] === q.bon, st = S.tcg.c[c.id], j = etJour(), av = rangE(c), pt = st.star < 5; j.n++; if (juste) j.ok++; noteId('c:' + c.id, juste); etudiee(c, juste); evt('etude'); if (juste) { J.total.bonnes++; evt('bonnes'); } const dans = INTERVALLES[memo(c).b]; son(juste ? 'hit' : 'faux');
    el.querySelectorAll('.choix button').forEach(x => { x.disabled = true; if (q.choix[+x.dataset.i] === q.bon) x.classList.add('bon'); }); if (!juste) b.classList.add('faux');
    if (juste) gainXP(5);
    const pret = st.star < 5 && st.n + (st.s || 0) >= 3;
    el.querySelector('.et-r').innerHTML = `<div class="et-c">${carteHTML(c, { nav: true })}<div><p><b>${juste ? `${av === 0 ? 'You got it back!' : 'Right!'}${pt ? ' +1 study point.' : ''} Next time in ${dans || 1} day${dans > 1 ? 's' : ''}.` : 'Not this time. This card comes back tomorrow, first in line.'}</b></p><p>${esc(c.texte)}</p>${c.source ? `<p class="meta">Source: ${esc(c.source)}</p>` : ''}${st.star < 5 ? `<p class="meta">Next star: ${Math.min(3, st.n + (st.s || 0))}/3</p>` : ''}<div class="suite">${pret ? `<button class="btn" data-et-evol="${esc(c.id)}">Evolve now ★</button>` : ''}<button class="btn sec" data-suivant>${liste.length ? 'Next card' : 'Finish'}</button></div></div></div>`;
    el.querySelector('[data-suivant]').onclick = () => poserQ(el, liste, fin);
    const ev = el.querySelector('[data-et-evol]'); if (ev) ev.onclick = () => { evoluer(c.id); ev.disabled = true; ev.textContent = 'Evolved ' + '★'.repeat(st.star); };
    el.querySelector('[data-suivant]').focus({ preventScroll: true });
  };
}
function vEtude() {
  const e = etJour(), l = filetude(), rt = l.filter(c => rangE(c) === 0).length, pretes = CARTES.filter(c => { const s = S.tcg.c[c.id]; return s && s.star < 5 && s.n + (s.s || 0) >= 3; });
  return `<a class="retour" href="#collections">← Cards and collections</a><h1>Study your cards</h1><p>Ten questions a day about the cards you own. A right answer counts like a duplicate: three of them, and the card gains a star. What you know makes you stronger, not only luck.</p><p class="meta">Missed cards come back the next day. The better you know a card, the longer it stays away: 1, 3, 7, 16, 35, then 90 days. They also come back in <a href="#revision">Review</a>.</p>
  <div class="col-stats"><div><b>${e.n}/${ETMAX}</b><span>studied today</span></div><div><b>${e.ok}</b><span>right answers</span></div>${rt ? `<div><b>${rt}</b><span>to fix</span></div>` : ''}<div><b>${pretes.length}</b><span>ready to evolve</span></div></div>
  <div id="etZ">${l.length ? '<button class="btn" id="etGo">Start studying</button>' : `<p class="meta">${e.n >= ETMAX ? 'That is all for today. Come back tomorrow!' : 'No card to study yet: open a pack first.'}</p>`}</div>
  ${pretes.length ? `<h2>Ready to evolve</h2><div class="tcg-grille">${pretes.slice(0, 24).map(c => carteHTML(c, { nav: true })).join('')}</div>` : ''}`;
}
const apresEtude = () => { const b = document.getElementById('etGo'); if (b) b.onclick = () => poserQ(document.getElementById('etZ'), filetude(), route); };

/* ---------- 4. Toutes les mythologies ensemble ---------- */
const TT = { m: '', type: '', q: '', r: '', tri: 'n', txt: '', max: 120 };
function listeTT() {
  const O = Object.fromEntries(Object.keys(MYTHOS).map((m, i) => [m, i])), a = c => !!ctxM(c.m).S.tcg.c[c.id], t = TT.txt.toLowerCase();
  const l = toutesC().filter(c => (!TT.m || c.m === TT.m) && (!TT.type || c.type === TT.type) && (!TT.r || c.rarete === TT.r) && (!TT.q || (TT.q === 'own') === a(c)) && (!t || (a(c) && c.nom.toLowerCase().includes(t))));
  return l.sort(TT.tri === 'r' ? (x, y) => RARETES.indexOf(y.rarete) - RARETES.indexOf(x.rarete) || x.nom.localeCompare(y.nom) : TT.tri === 'a' ? (x, y) => x.nom.localeCompare(y.nom) : (x, y) => O[x.m] - O[y.m] || x.n - y.n);
}
const grilleTT = () => { const l = listeTT(); return `<p class="meta">${l.length} card${l.length === 1 ? '' : 's'}</p><div class="tcg-grille">${l.slice(0, TT.max).map(c => carteHTML(c, { nav: true, marque: true })).join('')}</div>${l.length > TT.max ? `<p class="suite"><button class="btn sec" data-tt="max" data-v="${TT.max + 240}">Show more (${l.length - TT.max} left)</button></p>` : ''}`; };
function vToutes() {
  const tete = `<a class="retour" href="#collections">← Cards and collections</a><h1>Every mythology</h1>`; if (!AU.pret) return tete + attente(); lireAutre();
  const T2 = toutesC(), a = c => !!ctxM(c.m).S.tcg.c[c.id], nb = l => `${l.filter(a).length}/${l.length}`, ordM = Object.keys(MYTHOS).sort((x, y) => (y === MYTHO) - (x === MYTHO)), parM = l => ordM.map(m => `<td>${nb(l.filter(c => c.m === m))}</td>`).join(''), ch = (k, v, n, cls = '') => `<button class="chip simple ${cls} ${TT[k] === v ? 'on' : ''}" data-tt="${k}" data-v="${v}">${n}</button>`;
  return `${tete}<div class="tt-t"><table><thead><tr><th></th><th>Total</th>${ordM.map(m => `<th>${MYTHOS[m]}</th>`).join('')}</tr></thead><tbody>${Object.entries(CTYPES).map(([k, n]) => { const l = T2.filter(c => c.type === k); return `<tr><th>${n}</th><td><b>${nb(l)}</b></td>${parM(l)}</tr>`; }).join('')}<tr><th>All cards</th><td><b>${nb(T2)}</b></td>${parM(T2)}</tr></tbody></table></div>
  <div class="filtres">${ch('m', '', 'All')}${Object.entries(MYTHOS).map(([m, n]) => ch('m', m, SIGLE[m] + ' ' + n)).join('')}</div>
  <div class="filtres">${ch('type', '', 'Every kind')}${Object.entries(CTYPES).map(([k, n]) => ch('type', k, n)).join('')}</div>
  <div class="filtres">${ch('r', '', 'All')}${RARETES.map(r => ch('r', r, RNOM[r], 'r-' + r)).join('')}</div>
  <div class="filtres">${ch('q', '', 'Owned and missing')}${ch('q', 'own', 'Owned')}${ch('q', 'miss', 'Missing')}<span class="tt-s"></span>${ch('tri', 'n', 'By number')}${ch('tri', 'a', 'A to Z')}${ch('tri', 'r', 'Rarest first')}</div>
  <input type="search" id="ttQ" placeholder="Search a card you own" aria-label="Search a card you own" value="${esc(TT.txt)}"><div id="ttG">${grilleTT()}</div>`;
}
const apresToutes = () => { apresAutre(); const i = document.getElementById('ttQ'); if (i) i.oninput = () => { TT.txt = i.value.trim(); TT.max = 120; document.getElementById('ttG').innerHTML = grilleTT(); }; };

/* ---------- 5. Aujourd'hui ---------- */
function etapesJour() {
  const f = faitJour(), fini = D.lecons.find(l => !S.lecons[l.id]?.fini), nl = D.histoires.filter(h => !S.histoires[h.id]), hi = nl.length ? nl[jourN() % nl.length] : null;
  const e = etJour(), le = filetude().length, rv = fileRev(), nr = rv.ratees.length + rv.dues.length, pq = nbGratuits() + (S.tcg.bonusPack || 0);
  return [
    { ok: !!f.lecon || !fini, t: 'Learn', d: f.lecon ? 'A lesson done today' : fini ? fini.titre : 'Every lesson is done', h: fini ? 'lecon-' + fini.id : 'parcours', b: 'Start the lesson' },
    { ok: !!f.histoire || !hi, t: 'Read', d: f.histoire ? 'A story read today' : hi ? hi.titre : 'Every story is read', h: hi ? 'histoire-' + hi.id : 'histoires', b: 'Read the story' },
    { ok: !pq, t: 'Open your packs', d: pq ? `${pq} free pack${pq > 1 ? 's' : ''} ready` : `Next one in ${dansH(RECH - (Date.now() - rechDe()) % RECH)}`, h: 'cartes', b: 'Open' },
    { ok: e.n >= ETMAX || (!le && (e.n > 0 || nbC() > 0)), t: 'Study your cards', d: nbC() ? `${e.n}/${ETMAX} questions, ${e.ok} right` : 'Open a pack to get your first cards', h: 'etude', b: 'Study' },
    { ok: !nr, t: 'Review', d: nr ? `${nr} question${nr > 1 ? 's' : ''} to see again` : 'Nothing to review right now', h: 'revision', b: 'Review' }];
}
const nbC = () => Object.keys(S.tcg.c).length;
function vAujourdhui() {
  const l = etapesJour(), n = l.filter(x => x.ok).length, suite = l.find(x => !x.ok), q = quetes();
  return `<h1>Today</h1><p>${suite ? `${n} of ${l.length} done in the ${MYTHOS[MYTHO]} world. Next: ${esc(suite.t.toLowerCase())}.` : `All done in the ${MYTHOS[MYTHO]} world. See you tomorrow!`}</p>
  <div class="barre"><i style="width:${n / l.length * 100}%"></i></div>
  <ol class="jourl">${l.map(x => `<li class="${x.ok ? 'ok' : x === suite ? 'suite1' : ''}"><span class="jo" aria-label="${x.ok ? 'Done' : 'To do'}">${x.ok ? '✓' : ''}</span><div><b>${x.t}</b><small>${esc(x.d)}</small></div>${x.ok ? '' : `<a class="btn ${x === suite ? '' : 'sec'}" href="#${esc(x.h)}">${x.b}</a>`}</li>`).join('')}</ol>
  ${panneauQuetes()}<p class="suite">${AUTRES().map(m => `<button class="btn sec" data-vers="${m}" data-h="aujourdhui">See today in the ${MYTHOS[m]} world</button>`).join(' ')}</p>`;
}

/* ---------- Clics et routes ---------- */
app.addEventListener('click', e => {
  const q = s => e.target.closest(s); let b;
  if (b = q('[data-fiche]')) { location.hash = 'fiche-' + b.dataset.fiche; return; }
  if (b = q('[data-tt]')) { const k = b.dataset.tt, y = scrollY; TT[k] = k === 'max' ? +b.dataset.v : b.dataset.v; if (k !== 'max') TT.max = 120; if (k === 'max') document.getElementById('ttG').innerHTML = grilleTT(); else route(); scrollTo(0, y); return; }
  if (b = q('[data-vers]')) { try { localStorage.setItem('mytho-choix', b.dataset.vers); } catch (x) {} location.hash = b.dataset.h; location.reload(); return; }
  if (b = q('[data-vitrine]')) { const v = VIT(), cle = b.dataset.vitrine, s = slotVit(cle); if (s) v[s] = ''; else { const l = [1, 2, 3, 4, 5, 6, 7, 8, 9].find(i => !v[i]); if (!l) return toast('Your showcase is full: remove a card first.'); v[l] = cle; } saveJ(); toast(s ? 'Removed from your showcase.' : 'Added to your showcase.'); b.textContent = s ? 'Put in my showcase' : 'Remove from showcase'; return; }
  if (b = q('[data-vtour]')) { const v = VIT(), i = b.dataset.vtour, d = !v[i].endsWith('*'); v[i] = v[i].replace('*', '') + (d ? '*' : ''); saveJ(); const f = b.closest('.vit-c').querySelector('.flip'); f.classList.toggle('dos', d); f.querySelector('.recto').inert = d; f.querySelector('.dosv').inert = !d; return; }
  if (b = q('[data-vit-x]')) { VIT()[b.dataset.vitX] = ''; saveJ(); route(); return; }
  if (b = q('[data-etude]')) { const c = CARTE(b.dataset.etude), z = document.getElementById('etC'); if (c && z && peutEtudier(c)) { b.remove(); poserQ(z, [c], route); z.scrollIntoView({ behavior: 'smooth', block: 'center' }); } }
});
VUES_PLUS.toutes = vToutes; APRES_PLUS.toutes = apresToutes; VUES_PLUS.vitrine = vVitrine; APRES_PLUS.vitrine = apresAutre; VUES_PLUS.aujourdhui = vAujourdhui; VUES_PLUS.etude = vEtude; APRES_PLUS.etude = apresEtude;
