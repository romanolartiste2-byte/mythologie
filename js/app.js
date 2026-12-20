{
/* Le Puits de Mímir : moteur de l'appli. Données dans data/<mythologie>/*.json */
const MYTHO = 'nordique';
const KEY = 'mytho-' + MYTHO + '-v1';
const D = { lecons: [], histoires: [], personnages: [], mondes: [], frise: [], runes: [], choix: [], medias: { images: {}, liens: {} }, videos: {}, liens: {} };
const app = document.getElementById('app');
const toastEl = document.getElementById('toast');

/* ---------- Sauvegarde locale ---------- */
let S = {};
try { S = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { S = {}; }
S.lecons ??= {}; S.histoires ??= {}; S.mondes ??= {}; S.cartes ??= {};
S.qsj ??= 0; S.revues ??= 0; S.ragnarok ??= 0; S.runesVues ??= [];
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };

/* ---------- Outils ---------- */
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const inl = s => esc(s).replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
const fmt = t => String(t ?? '').split(/\n\s*\n/).filter(p => p.trim()).map(p => '<p>' + inl(p).replace(/\n/g, '<br>') + '</p>').join('');
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const byId = (list, id) => list.find(x => x.id === id);
const P = id => byId(D.personnages, id);
const H = id => byId(D.histoires, id);
const L = id => byId(D.lecons, id);
const RUNE_PH = 'ᚱᚢᚦᚨᚠᚲᚷᚹᚺᚾᛁᛃ';
const ph = seed => `<div class="ph" aria-hidden="true">${RUNE_PH[[...String(seed)].reduce((a, c) => a + c.charCodeAt(0), 0) % RUNE_PH.length]}</div>`;

function media(key) { const id = D.medias.liens?.[key]; return id ? D.medias.images?.[id] : null; }
const petit = m => m.petit || m.fichier;
function thumb(key) { const m = media(key); return m ? `<img src="${esc(petit(m))}" alt="" loading="lazy" decoding="async"${m.nb ? ' class="nb"' : ''}>` : ph(key); }
function figure(key, cls = '') {
  const m = media(key); if (!m) return '';
  return `<figure class="${cls}"><button class="zoom" data-zoom="${esc(m.fichier)}" data-alt="${esc(m.alt || m.titre)}" aria-label="Enlarge image: ${esc(m.titre)}"><img src="${esc(petit(m))}"${m.petit ? ` srcset="${esc(m.petit)} 800w, ${esc(m.fichier)} ${esc(m.largeur || 1920)}w" sizes="(max-width: 900px) 100vw, 860px"` : ''} alt="${esc(m.alt || m.titre)}" loading="lazy" decoding="async"${m.nb ? ' class="nb"' : ''}${m.largeur ? ` width="${esc(m.largeur)}" height="${esc(m.hauteur)}"` : ''}></button>
  <figcaption>${esc(m.titre)}${m.auteur && !m.titre.includes(m.auteur.split(' ').pop()) ? ' · ' + esc(m.auteur) : ''} · <a href="${esc(m.source)}" target="_blank" rel="noopener">${esc(m.licence)}, Wikimedia Commons</a></figcaption></figure>`;
}
function banniere(key, tete) {
  const m = media(key);
  if (!m) return `<header class="banniere nue"><div class="ban-txt">${tete}</div></header>`;
  return `<header class="banniere"><button class="zoom ban-img" data-zoom="${esc(m.fichier)}" data-alt="${esc(m.alt || m.titre)}" aria-label="Enlarge image: ${esc(m.titre)}"><img src="${esc(petit(m))}"${m.petit ? ` srcset="${esc(m.petit)} 800w, ${esc(m.fichier)} ${esc(m.largeur || 1920)}w" sizes="(max-width: 900px) 100vw, 1100px"` : ''} alt="${esc(m.alt || m.titre)}" decoding="async"${m.nb ? ' class="nb"' : ''}></button>
  <div class="ban-txt">${tete}</div></header>
  <p class="credit">${esc(m.titre)}${m.auteur && !m.titre.includes(m.auteur.split(' ').pop()) ? ' · ' + esc(m.auteur) : ''} · <a href="${esc(m.source)}" target="_blank" rel="noopener">${esc(m.licence)}, Wikimedia Commons</a> · tap the image to enlarge</p>`;
}
const SVG = d => `<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
const ICO = { wiki: SVG('<path d="M2 5h7a3 3 0 0 1 3 3v12a2 2 0 0 0-2-2H2zM22 5h-7a3 3 0 0 0-3 3v12a2 2 0 0 1 2-2h8z"/>'), texte: SVG('<path d="M6 3h11l3 3v15H6z"/><path d="M9 9h8M9 13h8M9 17h5"/>'), musee: SVG('<path d="M3 21h18M5 21V10M9 21V10M15 21V10M19 21V10M2 10l10-6 10 6z"/>'), article: SVG('<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>') };
function plusLoin(key, titre = 'Further reading') {
  const ls = D.liens[key] || []; if (!ls.length) return '';
  return `<div class="liens"><h3>${esc(titre)}</h3><ul>${ls.map(l => `<li><a href="${esc(l.url)}" target="_blank" rel="noopener">${ICO[l.type] || ICO.article} ${esc(l.titre)}</a></li>`).join('')}</ul></div>`;
}
const TYPES = { game: 'Game', film: 'Film', series: 'Series', book: 'Book', comic: 'Comic' };
function fiction(item) {
  const fs = item?.fiction || []; if (!fs.length) return '';
  return `<div class="fiction"><h3>In modern fiction</h3><p class="spoil">May contain spoilers.</p><ul>${fs.map(f => `<li><span class="ftype">${esc(TYPES[f.type] || f.type)}</span><strong>${esc(f.work)}</strong><p>${inl(f.note)}</p></li>`).join('')}</ul></div>`;
}
const PLAY = '<svg viewBox="0 0 76 76" aria-hidden="true"><circle cx="38" cy="38" r="37" fill="#a3221b"/><path d="M30 23 L56 38 L30 53 Z" fill="#fff"/></svg>';
function videos(key) {
  return (D.videos[key] || []).map(v => `<div class="video">
    <button class="play" data-yt="${esc(v.id)}" aria-label="Play video: ${esc(v.titre)}">${PLAY}<span>${esc(v.titre)}</span></button>
    <p class="vmeta">${esc(v.chaine)}${v.langue && v.langue !== 'en' ? ' · in ' + ({fr:'French',de:'German',no:'Norwegian',is:'Icelandic',sv:'Swedish'}[v.langue] || v.langue) : ''} · <a href="https://www.youtube.com/watch?v=${encodeURIComponent(v.id)}" target="_blank" rel="noopener">Watch on YouTube</a></p></div>`).join('');
}
const chipP = id => { const p = P(id); return p ? `<a class="chip" href="#perso-${esc(p.id)}">${thumb('perso:' + p.id)}${esc(p.nom)}</a>` : ''; };
const carteH = h => `<a class="carte" href="#histoire-${esc(h.id)}">${thumb('histoire:' + h.id)}<div><h3>${esc(h.titre)}</h3><p>${esc(h.accroche)}</p>${S.histoires[h.id] ? '<span class="badge">Read</span>' : `<span class="badge" style="color:var(--mute)">${esc(h.temps || 2)} min</span>`}</div></a>`;

function toast(html) {
  toastEl.innerHTML = html; toastEl.classList.add('vu');
  clearTimeout(toast.t); toast.t = setTimeout(() => toastEl.classList.remove('vu'), 3800);
}

/* ---------- Runes : récompenses ---------- */
const SPECIAUX = [
  { txt: 'Read 10 side stories', ok: () => Object.keys(S.histoires).length >= 10 },
  { txt: 'Explore all 9 worlds on the Yggdrasil map', ok: () => Object.keys(S.mondes).length >= 9 },
  { txt: 'Guess 10 characters in Who Am I?', ok: () => S.qsj >= 10 },
  { txt: 'Review 50 flashcards', ok: () => S.revues >= 50 },
  { txt: 'Score 16/20 or more on the Ragnarok quiz', ok: () => S.ragnarok >= 16 }
];
function runesEtat() {
  const nL = Math.min(D.lecons.length, D.runes.length - SPECIAUX.length);
  return D.runes.map((r, i) => {
    if (i < nL) { const l = D.lecons[i]; return { ...r, cond: 'Finish the lesson "' + l.titre + '"', ok: !!S.lecons[l.id]?.fini }; }
    const s = SPECIAUX[i - nL]; return { ...r, cond: s ? s.txt : 'Bonus', ok: s ? s.ok() : false };
  });
}
function verifRunes() {
  const nouvelles = runesEtat().filter(r => r.ok && !S.runesVues.includes(r.nom));
  if (!nouvelles.length) return;
  nouvelles.forEach(r => S.runesVues.push(r.nom)); save();
  const r = nouvelles[0];
  toast(`<b>${esc(r.rune)}</b> Rune ${esc(r.nom)} unlocked!`);
}

/* ---------- Vues ---------- */
function vAccueil() {
  const finies = D.lecons.filter(l => S.lecons[l.id]?.fini).length;
  const runes = runesEtat().filter(r => r.ok).length;
  const suivante = D.lecons.find(l => !S.lecons[l.id]?.fini);
  const jour = Math.floor(Date.now() / 864e5);
  const hj = D.histoires.length ? D.histoires[jour % D.histoires.length] : null;
  const modules = [
    ['parcours', 'The path', D.lecons.length + ' illustrated lessons, from creation to Ragnarok', 'lecon:yggdrasil'],
    ['histoires', 'Side stories', D.histoires.length + ' short tales, two minutes each', 'histoire:tresors-nains'],
    ['carte', 'Yggdrasil map', 'Explore the nine worlds hanging from the tree', 'lecon:yggdrasil'],
    ['personnages', 'Gods and creatures', 'Profiles and family trees', 'perso:odin'],
    ['qui-suis-je', 'Who am I?', 'Guess the character with as few clues as possible', 'perso:loki'],
    ['revision', 'Review', 'Flashcards that come back at the right time', 'perso:mimir'],
    ['frise', 'The great timeline', 'The whole story, in order', 'lecon:creation'],
    ['ragnarok', 'Ragnarok quiz', '20 questions for the final trial', 'lecon:ragnarok']
  ];
  const fond = media('accueil') || media('lecon:yggdrasil');
  return `<section class="une"${fond ? ` style="background-image:image-set(url('${esc(petit(fond))}') 1x, url('${esc(fond.fichier)}') 2x)"` : ''}>
    <div class="une-txt"><p class="sur">Norse mythology</p><h1>Learn the myths of the Vikings</h1>
      <p class="lead">Short lessons, stories, art and videos, drawn from the two Eddas, plus where the myths show up in games and films. Every lesson you finish earns you a rune.</p>
      <div class="stats"><div class="stat"><b>${finies}/${D.lecons.length}</b><span>lessons</span></div><div class="stat"><b>${runes}/${D.runes.length}</b><span>runes</span></div><div class="stat"><b>${Object.keys(S.histoires).length}</b><span>stories read</span></div></div>
      <div class="barre" aria-hidden="true"><i style="width:${D.lecons.length ? finies / D.lecons.length * 100 : 0}%"></i></div>
      ${suivante ? `<a class="btn" href="#lecon-${esc(suivante.id)}">${finies ? 'Continue' : 'Start'}: ${esc(suivante.titre)}</a>` : '<a class="btn" href="#ragnarok">Face the Ragnarok quiz</a>'}
    </div>
    ${fond ? `<p class="credit">${esc(fond.titre)} · <a href="${esc(fond.source)}" target="_blank" rel="noopener">${esc(fond.licence)}</a></p>` : ''}
  </section>
  ${hj ? `<h2 class="orn">Story of the day</h2><div class="vedette">${carteH(hj)}</div>` : ''}
  <h2 class="orn">Explore</h2>
  <div class="grille">${modules.map(([h, t, d, k]) => `<a class="carte" href="#${h}">${thumb(k)}<div><h3>${esc(t)}</h3><p>${esc(d)}</p></div></a>`).join('')}</div>`;
}

const CHAPITRES = { 1: 'Origins', 2: 'The gods', 3: 'The world of the myths', 4: 'The end of days' };
function vParcours() {
  const chap = [...new Set(D.lecons.map(l => l.chapitre))];
  return `<h1>The path</h1><p>Follow the lessons in order: each takes about five minutes and ends with a short quiz.</p>` +
    chap.map(c => `<section class="chapitre"><h2>${esc(CHAPITRES[c] || 'Chapter ' + c)}</h2><div class="lecons">` +
      D.lecons.filter(l => l.chapitre === c).map(l => {
        const i = D.lecons.indexOf(l), r = D.runes[i];
        return `<a class="ligne ${S.lecons[l.id]?.fini ? 'fini' : ''}" href="#lecon-${esc(l.id)}">${thumb('lecon:' + l.id)}<div><h3>${esc(l.titre)}</h3><p>${esc(l.accroche)}</p></div><span class="etat" title="${S.lecons[l.id]?.fini ? 'Finished' : 'To do'}">${r ? esc(r.rune) : ''}</span></a>`;
      }).join('') + '</div></section>').join('');
}

function vLecon(id) {
  const l = L(id); if (!l) return v404();
  const i = D.lecons.indexOf(l), prev = D.lecons[i - 1], next = D.lecons[i + 1];
  const secs = l.sections || [];
  return `<article class="lecture">
    ${banniere('lecon:' + l.id, `<a class="retour" href="#parcours">← Path</a>
    <p class="meta">${esc(CHAPITRES[l.chapitre] || '')} · lesson ${i + 1} of ${D.lecons.length} · ${esc(l.duree || 5)} min</p>
    <h1>${esc(l.titre)}</h1><p class="accroche">${esc(l.accroche)}</p>`)}
    ${secs.map((s, k) => `<section><h2>${esc(s.titre)}</h2>${fmt(s.texte)}</section>${k === 0 ? videos('lecon:' + l.id) : ''}`).join('')}
    ${l.a_retenir?.length ? `<div class="encadre"><h3>Key points</h3><ul>${l.a_retenir.map(x => `<li>${inl(x)}</li>`).join('')}</ul></div>` : ''}
    ${l.personnages?.length ? `<h3>Characters</h3><div class="chips">${l.personnages.map(chipP).join('')}</div>` : ''}
    ${l.histoires?.length ? `<h2>Related stories</h2><div class="grille">${l.histoires.map(H).filter(Boolean).map(carteH).join('')}</div>` : ''}
    ${fiction(l)}
    ${plusLoin('lecon:' + l.id, 'Links and texts')}
    <div class="quiz" id="quiz"></div>
    ${l.sources?.length ? `<p class="sources">Sources: ${l.sources.map(esc).join(' ; ')}</p>` : ''}
    <div class="suite">${prev ? `<a class="btn sec" href="#lecon-${esc(prev.id)}">← ${esc(prev.titre)}</a>` : '<span></span>'}${next ? `<a class="btn sec" href="#lecon-${esc(next.id)}">${esc(next.titre)} →</a>` : ''}</div>
  </article>`;
}

/* Quiz générique : questions [{q, choix, bonne, explication}] */
function quiz(el, questions, { titre = 'Quick quiz', seuil, fin } = {}) {
  const qs = questions.map(q => ({ ...q, ordre: shuffle(q.choix.map((_, k) => k)) }));
  let rep = 0, bons = 0;
  el.innerHTML = `<h2>${esc(titre)}</h2>` + qs.map((q, n) => `<div class="question" data-n="${n}"><p class="q">${inl(q.q)}</p><div class="choix">${q.ordre.map(k => `<button data-k="${k}">${esc(q.choix[k])}</button>`).join('')}</div></div>`).join('') + '<div class="resultat"></div>';
  el.onclick = e => {
    const b = e.target.closest('.choix button'); if (!b) return;
    const box = b.closest('.question'); if (box.dataset.fait) return;
    const q = qs[+box.dataset.n], k = +b.dataset.k; box.dataset.fait = 1; rep++;
    box.querySelectorAll('button').forEach(x => { x.disabled = true; if (+x.dataset.k === q.bonne) x.classList.add('bon'); });
    if (k === q.bonne) bons++; else b.classList.add('faux');
    box.insertAdjacentHTML('beforeend', `<p class="expl">${k === q.bonne ? 'Correct. ' : 'Not quite. '}${inl(q.explication || '')}</p>`);
    if (rep === qs.length) {
      const reussi = bons >= (seuil ?? Math.ceil(qs.length * 0.75));
      el.querySelector('.resultat').innerHTML = `<p class="score">${bons}/${qs.length} ${reussi ? '· Passed!' : '· Keep going'}</p><button class="btn sec" id="rejouer">Retry the quiz</button>`;
      el.querySelector('#rejouer').onclick = () => quiz(el, questions, { titre, seuil, fin });
      fin?.(bons, reussi);
    }
  };
}

function vHistoires() {
  return `<h1>Side stories</h1><p>Short tales that stay true to the Eddas, two minutes each.</p>
  <input type="search" id="cherche" placeholder="Search a story or a character" aria-label="Search stories">
  <div class="grille" id="listeH" style="margin-top:16px">${D.histoires.map(carteH).join('')}</div>`;
}
function vHistoire(id) {
  const h = H(id); if (!h) return v404();
  const i = D.histoires.indexOf(h), next = D.histoires[(i + 1) % D.histoires.length];
  return `<article class="lecture">${banniere('histoire:' + h.id, `<a class="retour" href="#histoires">← Stories</a>
    <p class="meta">Story · ${esc(h.temps || 2)} min read</p>
    <h1>${esc(h.titre)}</h1><p class="accroche">${esc(h.accroche)}</p>`)}
    <div class="recit">${fmt(h.texte)}</div><p class="fin" aria-hidden="true">ᛟ</p>
    ${videos('histoire:' + h.id)}
    ${h.le_savais_tu ? `<div class="encadre"><h3>Did you know?</h3>${fmt(h.le_savais_tu)}</div>` : ''}
    ${h.personnages?.length ? `<div class="chips">${h.personnages.map(chipP).join('')}</div>` : ''}
    ${fiction(h)}
    ${plusLoin('histoire:' + h.id)}
    ${h.source ? `<p class="sources">Source: ${esc(h.source)}</p>` : ''}
    <div class="suite">${h.lecon && L(h.lecon) ? `<a class="btn sec" href="#lecon-${esc(h.lecon)}">Lesson: ${esc(L(h.lecon).titre)}</a>` : '<span></span>'}
    <a class="btn" href="#histoire-${esc(next.id)}" id="lue">Next story →</a></div></article>`;
}

/* Carte d'Yggdrasil */
function vCarte() {
  const niv = { haut: 150, milieu: 390, bas: 630 };
  const pos = {};
  for (const n of Object.keys(niv)) {
    const ms = D.mondes.filter(m => m.niveau === n);
    ms.forEach((m, k) => pos[m.id] = [ms.length === 1 ? 300 : (ms.length > 3 ? 70 : 110) + k * ((ms.length > 3 ? 460 : 380) / (ms.length - 1)), niv[n] + (k % 2 ? 30 : 0)]);
  }
  const coul = { haut: '#d9ae4f', milieu: '#6f9a5b', bas: '#5a6f86' };
  const mondes = D.mondes.map(m => { const [x, y] = pos[m.id] || [300, 390]; const vu = S.mondes[m.id];
    return `<g class="monde" tabindex="0" role="button" data-m="${esc(m.id)}" aria-label="${esc(m.nom)}"><circle cx="${x}" cy="${y}" r="56" fill="${vu ? coul[m.niveau] : '#22272e'}" stroke="${coul[m.niveau] || '#888'}"/><text x="${x}" y="${y + 6}" text-anchor="middle" font-size="17" fill="${vu ? '#111' : '#f1ede6'}">${esc(m.nom)}</text></g>`; }).join('');
  return `<h1>Yggdrasil and the nine worlds</h1><p>Tap a world to explore it. ${Object.keys(S.mondes).length}/9 explored.</p>
  <div class="ygg"><svg viewBox="0 0 600 760" role="img" aria-label="Diagram of Yggdrasil and the nine worlds">
    <rect width="600" height="760" rx="14" fill="#13171b"/>
    <ellipse cx="300" cy="140" rx="285" ry="125" fill="#1f3326"/>
    <path d="M280 760 C 270 640 285 560 278 470 C 272 380 262 300 250 200 L 350 200 C 338 300 328 380 322 470 C 315 560 330 640 320 760 Z" fill="#4a3826"/>
    <path d="M285 650 C 220 690 140 700 60 740 M315 650 C 380 690 460 700 540 740 M300 660 L300 760" stroke="#4a3826" stroke-width="14" fill="none" stroke-linecap="round"/>
    <path d="M${(pos.midgard||[300])[0]} ${(pos.midgard||[0,390])[1]} Q 300 260 ${(pos.asgard||[300])[0]} ${(pos.asgard||[0,150])[1]}" stroke="url(#arc)" stroke-width="7" fill="none" opacity=".85"/>
    <defs><linearGradient id="arc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2574c"/><stop offset=".5" stop-color="#d9ae4f"/><stop offset="1" stop-color="#4fa3c6"/></linearGradient></defs>
    <text x="250" y="300" font-size="13" fill="#d9ae4f" font-family="Cinzel,serif">Bifrost</text>
    ${mondes}
  </svg><div class="panneau" id="panneau"><h2 style="margin-top:0">Pick a world</h2><p>The gods live at the top, humans in the middle, the dead and the primal forces at the bottom. Bifrost, the rainbow bridge, links Midgard to Asgard.</p></div></div>`;
}
function panneauMonde(id) {
  const m = byId(D.mondes, id); if (!m) return;
  if (!S.mondes[id]) { S.mondes[id] = 1; save(); verifRunes(); }
  document.querySelector(`.monde[data-m="${CSS.escape(id)}"] circle`)?.setAttribute('fill', { haut: '#d9ae4f', milieu: '#6f9a5b', bas: '#5a6f86' }[m.niveau]);
  const p = document.getElementById('panneau');
  p.innerHTML = `${figure('monde:' + m.id)}<h2>${esc(m.nom)}</h2><p class="meta">${esc(m.nom_norrois || '')} · ${esc({ haut: 'upper', milieu: 'middle', bas: 'lower' }[m.niveau] || m.niveau)} world</p>${fmt(m.description)}
    ${m.habitants ? `<p><strong>Inhabitants:</strong> ${esc(m.habitants)}</p>` : ''}
    ${m.lieux?.length ? `<p><strong>Places:</strong> ${m.lieux.map(esc).join(', ')}</p>` : ''}
    ${m.personnages?.length ? `<div class="chips">${m.personnages.map(chipP).join('')}</div>` : ''}${fiction(m)}${plusLoin('monde:' + m.id)}`;
  if (innerWidth < 820) p.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

/* Personnages */
const GROUPES = ['Aesir', 'Vanir', 'Giant', 'Creature', 'Dwarf', 'Norn', 'Human', 'Other'];
function vPersonnages(g) {
  const gs = GROUPES.filter(x => D.personnages.some(p => p.groupe === x));
  const liste = D.personnages.filter(p => !g || p.groupe === g);
  return `<h1>Gods and creatures</h1><div class="chips"><a class="chip simple ${g ? '' : 'on'}" href="#personnages">All</a>${gs.map(x => `<a class="chip simple ${g === x ? 'on' : ''}" href="#groupe-${encodeURIComponent(x.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase())}">${esc({ Aesir: 'Aesir', Vanir: 'Vanir', Other: 'Others' }[x] || x + 's')}</a>`).join('')}</div>
  <div class="grille">${liste.map(p => `<a class="carte" href="#perso-${esc(p.id)}">${thumb('perso:' + p.id)}<div><h3>${esc(p.nom)}</h3><p>${esc(p.role)}</p></div></a>`).join('')}</div>`;
}
function famille(p) {
  const pr = new Set([p.pere, p.mere].filter(Boolean)), en = new Set(p.enfants || []), cj = new Set(p.conjoints || []);
  D.personnages.forEach(x => { if ((x.enfants || []).includes(p.id)) pr.add(x.id); if (x.pere === p.id || x.mere === p.id) en.add(x.id); if ((x.conjoints || []).includes(p.id)) cj.add(x.id); });
  const f = s => [...s].map(P).filter(Boolean);
  return { parents: f(pr), conjoints: f(cj), enfants: f(en) };
}
const node = (x, moi) => `<a class="node ${moi ? 'moi' : ''}" href="#perso-${esc(x.id)}">${thumb('perso:' + x.id)}<b>${esc(x.nom)}</b><small>${esc(x.groupe)}</small></a>`;
function vPerso(id) {
  const p = P(id); if (!p) return v404();
  const f = famille(p);
  const hs = D.histoires.filter(h => (h.personnages || []).includes(p.id));
  const arbre = (f.parents.length || f.conjoints.length || f.enfants.length) ? `<h2>Family</h2><div class="arbre">
    ${f.parents.length ? `<span class="lab">Parents</span><div class="rang">${f.parents.map(x => node(x)).join('')}</div><span class="fl">│</span>` : ''}
    <div class="rang">${node(p, true)}${f.conjoints.map(x => node(x)).join('')}</div>
    ${f.conjoints.length ? `<span class="lab">${f.conjoints.length > 1 ? 'Spouses' : 'Spouse'}: on the right</span>` : ''}
    ${f.enfants.length ? `<span class="fl">│</span><span class="lab">Children</span><div class="rang">${f.enfants.map(x => node(x)).join('')}</div>` : ''}</div>` : '';
  return `<a class="retour" href="#personnages">← Gods and creatures</a>
  <div class="fiche"><div>${figure('perso:' + p.id) || ph(p.id)}</div><div>
    <p class="meta">${esc(p.groupe)}</p><h1>${esc(p.nom)}</h1>
    ${p.autres_noms?.length ? `<p class="meta">Also known as: ${p.autres_noms.map(esc).join(', ')}</p>` : ''}
    <p><strong>${esc(p.role)}</strong></p>${fmt(p.resume)}
    ${p.attributs?.length ? `<h3>Attributes</h3><ul>${p.attributs.map(a => `<li>${esc(a)}</li>`).join('')}</ul>` : ''}
    ${fiction(p)}
    ${plusLoin('perso:' + p.id)}
    ${p.lecon && L(p.lecon) ? `<a class="btn" href="#lecon-${esc(p.lecon)}">Lesson: ${esc(L(p.lecon).titre)}</a>` : ''}
  </div></div>${arbre}
  ${hs.length ? `<h2>Their stories</h2><div class="grille">${hs.map(carteH).join('')}</div>` : ''}
  ${p.sources?.length ? `<p class="sources">Sources: ${p.sources.map(esc).join(' ; ')}</p>` : ''}`;
}

/* Jeux */
function vJeux() {
  const j = [['qui-suis-je', 'Who am I?', 'Clues get clearer and clearer: name the character as fast as you can.', 'perso:loki'],
    ['revision', 'Review', 'Flashcards that come back just before you forget them.', 'perso:mimir'],
    ['ragnarok', 'Ragnarok quiz', '20 questions from the whole path. Get 16 right for the last rune.', 'lecon:ragnarok'],
    ['frise', 'The great timeline', 'The history of the world in order, from creation to rebirth.', 'lecon:creation']];
  return `<h1>Games and review</h1><div class="grille">${j.map(([h, t, d, k]) => `<a class="carte" href="#${h}">${thumb(k)}<div><h3>${esc(t)}</h3><p>${esc(d)}</p></div></a>`).join('')}</div>`;
}

let QSJ = null;
function vQuiSuisJe() { return `<a class="retour" href="#jeux">← Games</a><h1>Who am I?</h1><p>Three points on the first clue, two on the second, one on the third. Characters guessed so far: <strong id="qsjTotal">${S.qsj}</strong>.</p><div id="qsj"></div>`; }
function qsjTour() {
  const el = document.getElementById('qsj'); if (!el) return;
  const pool = D.personnages.filter(p => p.indices?.length >= 3);
  if (pool.length < 4) { el.innerHTML = '<p>Not enough characters yet.</p>'; return; }
  const cible = pool[Math.floor(Math.random() * pool.length)];
  const memes = shuffle(pool.filter(p => p.id !== cible.id && p.groupe === cible.groupe));
  const autres = shuffle(pool.filter(p => p.id !== cible.id && p.groupe !== cible.groupe));
  const opts = shuffle([cible, ...memes.slice(0, 3), ...autres].slice(0, 6));
  QSJ = { cible, n: 1, score: QSJ?.score || 0, fini: false };
  const dessine = () => {
    el.innerHTML = `<ol class="indices">${cible.indices.slice(0, QSJ.n).map(x => `<li>${inl(x)}</li>`).join('')}</ol>
    <div class="options">${opts.map(o => `<button data-p="${esc(o.id)}">${esc(o.nom)}</button>`).join('')}</div>
    <p style="margin-top:14px">${QSJ.n < cible.indices.length ? '<button class="btn sec" id="indice">Next clue</button>' : ''} <span class="meta">Game score: ${QSJ.score}</span></p><div id="qsjFin"></div>`;
  };
  dessine();
  el.onclick = e => {
    if (e.target.id === 'indice') { if (!QSJ.fini) { const faux = [...el.querySelectorAll('.options .faux')].map(b => b.dataset.p); QSJ.n++; dessine(); faux.forEach(id => el.querySelector(`[data-p="${CSS.escape(id)}"]`)?.classList.add('faux')); } return; }
    if (e.target.id === 'suivant') return qsjTour();
    const b = e.target.closest('.options button'); if (!b || QSJ.fini) return;
    if (b.dataset.p === cible.id) {
      QSJ.fini = true; b.classList.add('bon'); const pts = Math.max(1, 4 - QSJ.n); QSJ.score += pts; S.qsj++; save(); verifRunes();
      document.getElementById('qsjTotal').textContent = S.qsj;
      el.querySelector('#qsjFin').innerHTML = `<div class="encadre"><h3>Well done: ${esc(cible.nom)} (+${pts})</h3><p>${esc(cible.role)}</p><a href="#perso-${esc(cible.id)}">See profile</a></div><button class="btn" id="suivant">Next character</button>`;
      el.querySelector('#indice')?.remove();
    } else {
      b.classList.add('faux'); b.disabled = true;
      if (QSJ.n < cible.indices.length) { const faux = [...el.querySelectorAll('.options .faux')].map(x => x.dataset.p); QSJ.n++; dessine(); faux.forEach(id => { const x = el.querySelector(`[data-p="${CSS.escape(id)}"]`); if (x) { x.classList.add('faux'); x.disabled = true; } }); }
    }
  };
}

/* Révision : boîtes de Leitner */
const INTERVALLES = [0, 1, 2, 4, 8, 16]; // jours
function cartesDispo() {
  const c = D.personnages.map(p => ({ id: 'p:' + p.id, recto: `Who is ${p.nom}?`, verso: p.role }));
  D.lecons.filter(l => S.lecons[l.id]?.fini).forEach(l => (l.quiz || []).forEach((q, k) => c.push({ id: `q:${l.id}:${k}`, recto: q.q, verso: q.choix[q.bonne] + (q.explication ? ' · ' + q.explication : '') })));
  return c;
}
function vRevision() { return `<a class="retour" href="#jeux">← Games</a><h1>Review</h1><p>Character cards, plus the questions from lessons you have finished. The ones you know come back later and later. Cards reviewed: <strong id="nbRev">${S.revues}</strong>.</p><div id="rev"></div>`; }
function revTour() {
  const el = document.getElementById('rev'); if (!el) return;
  const now = Date.now();
  const dues = cartesDispo().filter(c => !S.cartes[c.id] || S.cartes[c.id].due <= now);
  const vieilles = dues.filter(c => S.cartes[c.id]), neuves = shuffle(dues.filter(c => !S.cartes[c.id]));
  const file = [...vieilles.sort((a, b) => S.cartes[a.id].due - S.cartes[b.id].due), ...neuves].slice(0, 15);
  if (!file.length) { el.innerHTML = '<div class="flash"><p>Nothing to review right now. Come back tomorrow, or finish a new lesson to add cards.</p></div>'; return; }
  let i = 0;
  const montre = (verso) => {
    const c = file[i];
    el.innerHTML = `<p class="meta">Card ${i + 1} of ${file.length}</p><div class="flash"><div><p>${inl(c.recto)}</p>${verso ? `<p class="rep">${inl(c.verso)}</p>` : ''}</div></div>
    <p class="suite">${verso ? '<button class="btn sec" data-r="0">Again</button><button class="btn" data-r="1">I knew it</button>' : '<button class="btn" data-r="v">Show answer</button>'}</p>`;
  };
  montre(false);
  el.onclick = e => {
    const r = e.target.closest('[data-r]')?.dataset.r; if (!r) return;
    if (r === 'v') return montre(true);
    const c = file[i], st = S.cartes[c.id] || { b: 0 };
    st.b = r === '1' ? Math.min(st.b + 1, INTERVALLES.length - 1) : 0;
    st.due = Date.now() + (r === '1' ? INTERVALLES[st.b] * 864e5 : 10 * 6e4);
    S.cartes[c.id] = st; S.revues++; save(); verifRunes();
    document.getElementById('nbRev').textContent = S.revues;
    if (++i < file.length) montre(false); else el.innerHTML = `<div class="flash"><div><p>Set finished.</p><button class="btn" id="encore">Another set</button></div></div>`;
  };
  el.addEventListener('click', e => { if (e.target.id === 'encore') revTour(); });
}

function vFrise() {
  return `<a class="retour" href="#jeux">← Games</a><h1>The great timeline</h1><p>The whole history of the Norse world, from creation to the rebirth after Ragnarok.</p>
  <ol class="frise">${D.frise.map(f => `<li><h3>${esc(f.titre)}</h3><p>${inl(f.texte)}</p>${f.lecon && L(f.lecon) ? `<a href="#lecon-${esc(f.lecon)}">Lesson: ${esc(L(f.lecon).titre)}</a>` : ''}</li>`).join('')}</ol>`;
}

function vRagnarok() { return `<a class="retour" href="#jeux">← Games</a>${figure('lecon:ragnarok', 'hero')}<h1>Ragnarok quiz</h1><p>20 random questions from the whole path. Get 16 right to win the last rune. Best score: <strong>${S.ragnarok}/20</strong>.</p><div class="quiz" id="quizR"></div>`; }

/* Runes */
const TRANSLIT = { a: 'ᚨ', b: 'ᛒ', c: 'ᚲ', d: 'ᛞ', e: 'ᛖ', f: 'ᚠ', g: 'ᚷ', h: 'ᚺ', i: 'ᛁ', j: 'ᛃ', k: 'ᚲ', l: 'ᛚ', m: 'ᛗ', n: 'ᚾ', o: 'ᛟ', p: 'ᛈ', q: 'ᚲ', r: 'ᚱ', s: 'ᛊ', t: 'ᛏ', u: 'ᚢ', v: 'ᚹ', w: 'ᚹ', x: 'ᚲᛊ', y: 'ᛁ', z: 'ᛉ', ' ': ' ' };
const enRunes = t => t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/th/g, 'þ').replace(/ng/g, 'ŋ').replace(/./g, c => c === 'þ' ? 'ᚦ' : c === 'ŋ' ? 'ᛜ' : (TRANSLIT[c] ?? ''));
function vRunes() {
  const r = runesEtat();
  return `<h1>Runes</h1><p>The Elder Futhark has 24 runes. Each lesson you finish unlocks one; the last five reward the games. You have <strong>${r.filter(x => x.ok).length}/${r.length}</strong>.</p>
  <div class="runes">${r.map(x => `<div class="rune-c ${x.ok ? 'ok' : ''}" title="${esc(x.cond)}"><b>${esc(x.rune)}</b><strong>${esc(x.nom)}</strong><small>"${esc(x.son)}" · ${esc(x.sens)}</small>${x.ok ? '' : `<small>${esc(x.cond)}</small>`}</div>`).join('')}</div>
  <h2>Write your name in runes</h2><p>A simple transliteration into the Elder Futhark (the Vikings themselves mostly used the Younger Futhark, with 16 runes).</p>
  <label for="prenom" class="meta">Your text</label><br><input type="text" id="prenom" maxlength="40" autocomplete="off" placeholder="Odin"><p class="translit" id="sortie" aria-live="polite"></p>
  <p class="sources">Rune names: Proto-Germanic forms reconstructed by linguists.</p>`;
}

function vSources() {
  const imgs = Object.values(D.medias.images || {});
  const vids = Object.entries(D.videos).flatMap(([k, vs]) => vs.map(v => ({ ...v, k })));
  return `<article class="lecture" style="max-width:900px"><h1>Sources and version choices</h1>
  <p>The Norse myths reached us through 13th-century Icelandic texts, written down after the conversion to Christianity. They don't always agree, and scholars debate many points. The app's rule: <strong>when versions differ, pick one and stick to it everywhere.</strong> Each character only gets the stories of that version.</p>
  <h2>Texts used</h2><ul>
  <li><strong>The Prose Edda</strong> (Snorri Sturluson, c. 1220): the main reference, because it is the most complete account.</li>
  <li><strong>The Poetic Edda</strong> (Codex Regius manuscript, c. 1270): when Snorri does not tell the story.</li>
  <li><strong>Ynglinga saga</strong> (Snorri): for the Aesir-Vanir war and Mimir's head.</li>
  <li>Not used as sources: Saxo Grammaticus, late texts, and all modern retellings. Games, films and series appear only in the "In modern fiction" boxes, which say where they follow the myths and where they don't.</li></ul>
  <p class="sources">Chapter and stanza numbers vary between editions: the app follows the most common numbering (Anthony Faulkes's for the Prose Edda). When a number could not be confirmed, only the work is cited.</p>
  <h2>Choices made</h2>
  <table class="stack"><thead><tr><th>Topic</th><th>Version kept</th><th>Version set aside</th></tr></thead><tbody>
  ${D.choix.map(c => `<tr><td>${esc(c.sujet)}</td><td>${esc(c.retenu)}</td><td>${esc(c.ecarte)}</td></tr>`).join('')}</tbody></table>
  <h2>Images</h2><p>All come from Wikimedia Commons, under a free licence or in the public domain.</p>
  <ul class="sources">${imgs.map(m => `<li>${esc(m.titre)} · ${esc(m.auteur)} · <a href="${esc(m.source)}" target="_blank" rel="noopener">${esc(m.licence)}</a></li>`).join('')}</ul>
  <h2>Videos</h2><p>Educational YouTube videos, embedded with the official player. They belong to their creators.</p>
  <ul class="sources">${vids.map(v => `<li><a href="https://www.youtube.com/watch?v=${encodeURIComponent(v.id)}" target="_blank" rel="noopener">${esc(v.titre)}</a> · ${esc(v.chaine)}</li>`).join('')}</ul></article>`;
}
const v404 = () => `<h1>Page not found</h1><p><a href="#accueil">Back to home</a></p>`;

/* ---------- Routeur ---------- */
function route() {
  const h = decodeURIComponent(location.hash.slice(1)) || 'accueil';
  const [, type, id] = h.match(/^(lecon|histoire|perso|groupe)-(.+)$/) || [];
  let html, apres;
  if (type === 'lecon') { html = vLecon(id); apres = () => { const l = L(id), el = document.getElementById('quiz'); if (l?.quiz?.length && el) quiz(el, l.quiz, { fin: (b, ok) => { const st = S.lecons[id] || {}; st.score = Math.max(st.score || 0, b); if (ok) st.fini = true; S.lecons[id] = st; save(); verifRunes(); } }); }; }
  else if (type === 'histoire') { html = vHistoire(id); apres = () => { if (H(id) && !S.histoires[id]) { S.histoires[id] = 1; save(); verifRunes(); } }; }
  else if (type === 'perso') html = vPerso(id);
  else if (type === 'groupe') html = vPersonnages(GROUPES.find(g => g.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase() === id));
  else {
    const vues = { accueil: vAccueil, parcours: vParcours, histoires: vHistoires, carte: vCarte, personnages: () => vPersonnages(), jeux: vJeux, 'qui-suis-je': vQuiSuisJe, revision: vRevision, frise: vFrise, ragnarok: vRagnarok, runes: vRunes, sources: vSources };
    html = (vues[h] || v404)();
    apres = { 'qui-suis-je': qsjTour, revision: revTour,
      ragnarok: () => { const toutes = D.lecons.flatMap(l => l.quiz || []); quiz(document.getElementById('quizR'), shuffle(toutes).slice(0, 20), { titre: 'The trial', seuil: 16, fin: b => { if (b > S.ragnarok) { S.ragnarok = b; save(); } verifRunes(); } }); },
      runes: () => { const i = document.getElementById('prenom'), o = document.getElementById('sortie'); i.oninput = () => o.textContent = enRunes(i.value); },
      histoires: () => { const i = document.getElementById('cherche'), box = document.getElementById('listeH'); i.oninput = () => { const t = i.value.toLowerCase().trim(); box.innerHTML = D.histoires.filter(x => !t || (x.titre + ' ' + x.accroche + ' ' + (x.personnages || []).map(id => P(id)?.nom || '').join(' ')).toLowerCase().includes(t)).map(carteH).join(''); }; }
    }[h];
  }
  app.innerHTML = html;
  document.querySelectorAll('.top nav a').forEach(a => a.classList.toggle('on', '#' + h === a.getAttribute('href') || !!(type && a.getAttribute('href') === { lecon: '#parcours', histoire: '#histoires', perso: '#personnages', groupe: '#personnages' }[type])));
  window.scrollTo(0, 0);
  apres?.();
  const t = app.querySelector('h1'); document.title = (t && h !== 'accueil' ? t.textContent + ' · ' : '') + 'Mimir\'s Well';
}

/* Clics globaux : vidéos et mondes */
app.addEventListener('click', e => {
  const z = e.target.closest('.zoom[data-zoom]');
  if (z) { const d = document.getElementById('loupe'); d.querySelector('img').src = z.dataset.zoom; d.querySelector('img').alt = z.dataset.alt; d.showModal(); return; }
  const b = e.target.closest('.play[data-yt]');
  if (b) { const f = document.createElement('iframe'); f.src = `https://www.youtube-nocookie.com/embed/${encodeURIComponent(b.dataset.yt)}?autoplay=1&rel=0`; f.title = b.getAttribute('aria-label'); f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true; b.replaceWith(f); return; }
  const m = e.target.closest('.monde'); if (m) panneauMonde(m.dataset.m);
});
document.getElementById('loupe')?.addEventListener('click', e => { if (e.target.tagName !== 'BUTTON') e.currentTarget.close(); });
app.addEventListener('keydown', e => { const m = e.target.closest?.('.monde'); if (m && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); panneauMonde(m.dataset.m); } });

/* ---------- Chargement ---------- */
async function getJSON(u, def) { try { const r = await fetch(u); if (!r.ok) throw 0; return await r.json(); } catch (e) { return def; } }
(async () => {
  const b = 'data/' + MYTHO + '/';
  [D.lecons, D.histoires, D.personnages, D.mondes, D.frise, D.runes, D.choix, D.medias, D.videos, D.liens] = await Promise.all([
    getJSON(b + 'lecons.json', []), getJSON(b + 'histoires.json', []), getJSON(b + 'personnages.json', []), getJSON(b + 'mondes.json', []),
    getJSON(b + 'frise.json', []), getJSON(b + 'runes.json', []), getJSON(b + 'choix.json', []), getJSON('data/medias.json', { images: {}, liens: {} }), getJSON('data/videos.json', {}), getJSON('data/liens.json', {})]);
  D.medias.images ??= {}; D.medias.liens ??= {};
  addEventListener('hashchange', route);
  route();
  S.runesVues = S.runesVues.filter(n => runesEtat().some(r => r.ok && r.nom === n)); save();
})();

if ('serviceWorker' in navigator && location.protocol === 'https:' && !/claude/.test(location.hostname)) {
  navigator.serviceWorker.register('sw.js').catch(() => {});
}
}
