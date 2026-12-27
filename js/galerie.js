/* ---------- Galerie des tableaux et jeu « Who is it? » ---------- */
S.tableaux ??= { best: 0, n: 0 };
const GA = { q: '', a: '', t: '' };
const LIEN_IMG = { lecon: k => L(k) && ['lecon-' + k, 'Lesson: ' + L(k).titre], lecon2: k => LIEN_IMG.lecon(k.split(':')[0]), histoire: k => H(k) && ['histoire-' + k, 'Story: ' + H(k).titre], perso: k => P(k) && ['perso-' + k, P(k).nom], art: k => LIEN_IMG.perso(k), monde: k => byId(D.mondes, k) && ['carte', byId(D.mondes, k).nom] };
function oeuvres() { // chaque image une seule fois, avec tout ce qu'elle illustre
  const s = {}; Object.entries(D.medias.liens).forEach(([k, id]) => { const [t, ...r] = k.split(':'), l = LIEN_IMG[t]?.(r.join(':')); if (l) (s[id] ||= []).push([{ art: 'perso', lecon2: 'lecon' }[t] || t, ...l]); });
  return Object.entries(D.medias.images).filter(([id]) => s[id]).map(([id, m]) => ({ id, m, s: s[id] }));
}
const artiste = m => m.auteur.replace(/\s*\(.*$/, '').replace(/\.$/, '').trim();
const titreO = m => D.medias.legende ? m.alt : m.titre.replace(/, by .*$/, ''), altO = m => D.medias.legende ? m.titre : m.alt;
const dateO = m => m.titre.match(/\(([^()]*\d{3,4}[^()]*)\)\s*$/)?.[1] || '';
const visibles = () => oeuvres().filter(o => (!GA.a || artiste(o.m) === GA.a) && (!GA.t || o.s.some(x => x[0] === GA.t)) && (!GA.q || (o.m.titre + ' ' + o.m.auteur + ' ' + (o.m.alt || '') + ' ' + o.s.map(x => x[2]).join(' ')).toLowerCase().includes(GA.q)));
// Engravings : couleurs de l'appli ou noir et blanc d'origine
const btnGravures = () => `<button class="chip simple ${J.gravures === false ? '' : 'on'}" data-grav aria-pressed="${J.gravures !== false}">Coloured engravings</button>`;
const majGravures = () => { document.documentElement.dataset.gravures = J.gravures === false ? 'off' : 'on'; document.querySelectorAll('[data-grav]').forEach(b => { b.classList.toggle('on', J.gravures !== false); b.setAttribute('aria-pressed', J.gravures !== false); }); };
majGravures(); document.addEventListener('click', e => { if (e.target.closest('[data-grav]')) { J.gravures = J.gravures === false; saveJ(); majGravures(); son('clic'); } });
function vGalerie() {
  const os = oeuvres(), n = {}; os.forEach(o => n[artiste(o.m)] = (n[artiste(o.m)] || 0) + 1); GA.q = GA.a = GA.t = '';
  return `<a class="retour" href="#jeux">← Games</a><h1>Art gallery</h1><p>${os.length} paintings, drawings and sculptures. Open one to see it large, with its artist and its story.</p>
    <p><a class="btn" href="#tableaux">Play “Who is it?”</a> ${os.some(o => o.m.nb) ? btnGravures() : ''}</p>
    <div class="gal-f"><input id="gaQ" type="search" placeholder="Search a scene, a hero, an artist" aria-label="Search the gallery"><select id="gaA" aria-label="Artist"><option value="">All artists</option>${Object.entries(n).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).map(([a, k]) => `<option value="${esc(a)}">${esc(a)} (${k})</option>`).join('')}</select><select id="gaT" aria-label="Subject"><option value="">Every subject</option><option value="perso">Characters</option><option value="histoire">Stories</option><option value="lecon">Lessons</option><option value="monde">Places</option></select></div>
    <p class="meta" id="gaN" role="status"></p><div class="gal"></div><dialog class="gal-v" aria-label="Artwork"></dialog>`;
}
function apresGalerie() {
  const g = app.querySelector('.gal'), d = app.querySelector('.gal-v'); let liste = [], i = 0;
  const f = () => { liste = visibles(); document.getElementById('gaN').textContent = `${liste.length} artwork${liste.length === 1 ? '' : 's'}`; g.innerHTML = liste.map((o, k) => `<button data-o="${k}"><img src="${esc(o.m.petit || o.m.fichier)}" width="${o.m.largeur || 800}" height="${o.m.hauteur || 600}" alt="${esc(o.m.alt || o.m.titre)}"${teinte(o.m)} loading="lazy" decoding="async"><span>${esc(titreO(o.m))}<small>${esc(artiste(o.m))}</small></span></button>`).join(''); };
  const voir = k => { i = (k + liste.length) % liste.length; const { m, s } = liste[i], dt = dateO(m); d.innerHTML = `<button class="cx-x" data-gx="x" aria-label="Close">✕</button><div class="im"><img src="${esc(m.fichier)}" alt="${esc(m.alt || m.titre)}"${teinte(m)} style="background:url('${esc(m.petit || m.fichier)}') center/contain no-repeat"></div><div class="tx"><h2>${esc(titreO(m))}</h2><p class="meta">${esc(m.auteur)}${dt ? ' · ' + esc(dt) : ''} · <a href="${esc(m.source)}" target="_blank" rel="noopener">${esc(m.licence)}, ${esc(m.ou || 'Wikimedia Commons')}</a></p>${altO(m) ? `<p>${esc(altO(m))}</p>` : ''}<div class="chips">${s.map(x => `<a class="chip simple" href="#${esc(x[1])}">${esc(x[2])}</a>`).join('')}</div>${m.nb ? `<p>${btnGravures()}</p>` : ''}<div class="nav"><button class="btn sec" data-gx="-1">← Previous</button><button class="btn sec" data-gx="1">Next →</button></div></div>`; if (!d.open) d.showModal(); d.scrollTop = 0; son('page'); };
  f(); g.onclick = e => { const b = e.target.closest('[data-o]'); if (b) voir(+b.dataset.o); };
  d.onclick = e => { const b = e.target.closest('[data-gx]'); if (e.target === d || b?.dataset.gx === 'x' || e.target.closest('a.chip')) d.close(); else if (b) voir(i + +b.dataset.gx); };
  d.onkeydown = e => { if (e.key === 'ArrowRight') voir(i + 1); if (e.key === 'ArrowLeft') voir(i - 1); };
  document.getElementById('gaQ').oninput = e => { GA.q = e.target.value.toLowerCase().trim(); f(); }; document.getElementById('gaA').onchange = e => { GA.a = e.target.value; f(); }; document.getElementById('gaT').onchange = e => { GA.t = e.target.value; f(); };
}
VUES_PLUS.galerie = vGalerie; APRES_PLUS.galerie = apresGalerie;

/* Le tableau est d'abord montré de tout près, puis de plus en plus large. 3, 2 ou 1 point. */
VUES_PLUS.tableaux = () => `<a class="retour" href="#jeux">← Games</a><h1>Who is it?</h1><p class="qui-i">Ten paintings. Each starts as a close-up: name the character early for more points. Best score: <b id="tbB">${S.tableaux.best}</b>/30.</p><div class="qui-t" id="tb"></div>`;
APRES_PLUS.tableaux = () => {
  const el = document.getElementById('tb'), dit = (o, p) => { const t = (o.m.titre + ' ' + (o.m.alt || '')).toLowerCase(); return o.s.some(x => x[1] === 'perso-' + p.id) || [p.nom, ...(p.autres_noms || [])].some(n => n.length > 2 && t.includes(n.toLowerCase())); };
  let suite, n, pts, z, fait;
  const debut = () => { suite = shuffle(oeuvres().filter(o => o.s.some(x => x[0] === 'perso'))).slice(0, 10); n = pts = 0; tour(); };
  const tour = () => {
    const o = suite[n], sujets = o.s.filter(x => x[0] === 'perso').map(x => P(x[1].slice(6))), c = sujets.find(p => o.m.titre.toLowerCase().includes(p.nom.toLowerCase())) || sujets[0], flou = (MOI().confus || []).filter(g => g.includes(c.id)).flat(), pool = shuffle(D.personnages.filter(p => !dit(o, p) && !flou.includes(p.id))), opts = shuffle([c, ...[...pool.filter(p => p.groupe === c.groupe), ...pool.filter(p => p.groupe !== c.groupe)].slice(0, 3)]); z = 3; fait = false;
    const ox = 40 + Math.random() * 20, oy = 6 + Math.random() * 18, ech = () => ({ 3: 3.6, 2: 2, 1: 1 })[z];
    el.innerHTML = `<p class="meta">Painting ${n + 1} of 10 · Score ${pts}</p><div class="cadre-t"><img src="${esc(o.m.fichier)}" alt="Artwork to recognise"${teinte(o.m)} style="transform-origin:${ox}% ${oy}%;transform:scale(${ech()})"></div><p><button class="btn sec" id="tbZ">Step back (−1 point)</button> <span class="meta" id="tbP">Worth 3 points</span></p><div class="options">${opts.map(p => `<button data-p="${esc(p.id)}">${esc(p.nom)}</button>`).join('')}</div><div id="tbR"></div>`;
    const img = el.querySelector('img'), maj = () => { img.style.transform = `scale(${ech()})`; el.querySelector('#tbP').textContent = `Worth ${z} point${z > 1 ? 's' : ''}`; el.querySelector('#tbZ').disabled = z < 2; };
    el.querySelector('#tbZ').onclick = () => { if (!fait && z > 1) { z--; maj(); son('page'); } };
    el.querySelector('.options').onclick = e => {
      const b = e.target.closest('[data-p]'); if (!b || fait) return; fait = true; const ok = b.dataset.p === c.id, v = z; el.querySelectorAll('[data-p]').forEach(x => { x.disabled = true; if (x.dataset.p === c.id) x.classList.add('bon'); }); if (ok) { pts += v; J.total.bonnes++; saveJ(); evt('bonnes'); } else b.classList.add('faux'); son(ok ? 'hit' : 'faux'); z = 1; maj();
      el.querySelector('#tbR').innerHTML = `<p class="expl"><b>${ok ? `Yes! +${v}` : 'No.'}</b> ${esc(titreO(o.m))}, by ${esc(artiste(o.m))}. ${altO(o.m) ? esc(altO(o.m)) + '. ' : ''}<a href="#perso-${esc(c.id)}">About ${esc(c.nom)}</a></p><p><button class="btn" id="tbN">${n < 9 && n < suite.length - 1 ? 'Next painting' : 'See my score'}</button></p>`; el.querySelector('#tbN').onclick = () => { n++; n < suite.length ? tour() : fin(); }; el.querySelector('#tbN').scrollIntoView({ block: 'nearest' });
    };
  };
  const fin = () => { S.tableaux.n++; const rec = pts > S.tableaux.best; S.tableaux.best = Math.max(pts, S.tableaux.best); save(); gainXP(10 + pts); gagnerMonnaie(Math.round(pts / 2)); son(pts > 14 ? 'victoire' : 'defaite'); document.getElementById('tbB').textContent = S.tableaux.best; verifSucces(); el.innerHTML = `<section class="syswin"><p class="sys-h">◆ GALLERY · RESULT</p><h2>${pts}/30</h2><p>${rec ? 'New record! ' : ''}${pts > 24 ? 'You have the eye of a museum curator.' : pts > 14 ? 'Good eye.' : 'Visit the gallery, then try again.'}</p><p><button class="btn" id="tbE">Play again</button> <a class="btn sec" href="#galerie">Open the gallery</a></p></section>`; el.querySelector('#tbE').onclick = debut; };
  debut();
};
JEUX_PLUS.splice(1, 0, ['galerie', 'Art gallery', 'Every painting of the app, large, with its artist and its story.'], ['tableaux', 'Who is it?', 'A painting, seen from too close. Who is in it?']);
SUCCES.push(['curator', 'Curator', 'Score 25 or more in Who is it?', () => S.tableaux?.best >= 25]);
