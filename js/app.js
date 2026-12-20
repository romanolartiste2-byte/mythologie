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
  return `<figure class="${cls}"><button class="zoom" data-zoom="${esc(m.fichier)}" data-alt="${esc(m.alt || m.titre)}" aria-label="Agrandir l'image : ${esc(m.titre)}"><img src="${esc(petit(m))}"${m.petit ? ` srcset="${esc(m.petit)} 800w, ${esc(m.fichier)} ${esc(m.largeur || 1920)}w" sizes="(max-width: 900px) 100vw, 860px"` : ''} alt="${esc(m.alt || m.titre)}" loading="lazy" decoding="async"${m.nb ? ' class="nb"' : ''}${m.largeur ? ` width="${esc(m.largeur)}" height="${esc(m.hauteur)}"` : ''}></button>
  <figcaption>${esc(m.titre)}${m.auteur && !m.titre.includes(m.auteur.split(' ').pop()) ? ' · ' + esc(m.auteur) : ''} · <a href="${esc(m.source)}" target="_blank" rel="noopener">${esc(m.licence)}, Wikimedia Commons</a></figcaption></figure>`;
}
function banniere(key, tete) {
  const m = media(key);
  if (!m) return `<header class="banniere nue"><div class="ban-txt">${tete}</div></header>`;
  return `<header class="banniere"><button class="zoom ban-img" data-zoom="${esc(m.fichier)}" data-alt="${esc(m.alt || m.titre)}" aria-label="Agrandir l'image : ${esc(m.titre)}"><img src="${esc(petit(m))}"${m.petit ? ` srcset="${esc(m.petit)} 800w, ${esc(m.fichier)} ${esc(m.largeur || 1920)}w" sizes="(max-width: 900px) 100vw, 1100px"` : ''} alt="${esc(m.alt || m.titre)}" decoding="async"${m.nb ? ' class="nb"' : ''}></button>
  <div class="ban-txt">${tete}</div></header>
  <p class="credit">${esc(m.titre)}${m.auteur && !m.titre.includes(m.auteur.split(' ').pop()) ? ' · ' + esc(m.auteur) : ''} · <a href="${esc(m.source)}" target="_blank" rel="noopener">${esc(m.licence)}, Wikimedia Commons</a> · touche l'image pour l'agrandir</p>`;
}
const SVG = d => `<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
const ICO = { wiki: SVG('<path d="M2 5h7a3 3 0 0 1 3 3v12a2 2 0 0 0-2-2H2zM22 5h-7a3 3 0 0 0-3 3v12a2 2 0 0 1 2-2h8z"/>'), texte: SVG('<path d="M6 3h11l3 3v15H6z"/><path d="M9 9h8M9 13h8M9 17h5"/>'), musee: SVG('<path d="M3 21h18M5 21V10M9 21V10M15 21V10M19 21V10M2 10l10-6 10 6z"/>'), article: SVG('<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>') };
function plusLoin(key, titre = 'Pour aller plus loin') {
  const ls = D.liens[key] || []; if (!ls.length) return '';
  return `<div class="liens"><h3>${esc(titre)}</h3><ul>${ls.map(l => `<li><a href="${esc(l.url)}" target="_blank" rel="noopener">${ICO[l.type] || ICO.article} ${esc(l.titre)}</a></li>`).join('')}</ul></div>`;
}
const PLAY = '<svg viewBox="0 0 76 76" aria-hidden="true"><circle cx="38" cy="38" r="37" fill="#a3221b"/><path d="M30 23 L56 38 L30 53 Z" fill="#fff"/></svg>';
function videos(key) {
  return (D.videos[key] || []).map(v => `<div class="video">
    <button class="play" data-yt="${esc(v.id)}" aria-label="Lire la vidéo : ${esc(v.titre)}">${PLAY}<span>${esc(v.titre)}</span></button>
    <p class="vmeta">${esc(v.chaine)}${v.langue && v.langue !== 'fr' ? ' · en anglais' : ''} · <a href="https://www.youtube.com/watch?v=${encodeURIComponent(v.id)}" target="_blank" rel="noopener">Voir sur YouTube</a></p></div>`).join('');
}
const chipP = id => { const p = P(id); return p ? `<a class="chip" href="#perso-${esc(p.id)}">${thumb('perso:' + p.id)}${esc(p.nom)}</a>` : ''; };
const carteH = h => `<a class="carte" href="#histoire-${esc(h.id)}">${thumb('histoire:' + h.id)}<div><h3>${esc(h.titre)}</h3><p>${esc(h.accroche)}</p>${S.histoires[h.id] ? '<span class="badge">Lue</span>' : `<span class="badge" style="color:var(--mute)">${esc(h.temps || 2)} min</span>`}</div></a>`;

function toast(html) {
  toastEl.innerHTML = html; toastEl.classList.add('vu');
  clearTimeout(toast.t); toast.t = setTimeout(() => toastEl.classList.remove('vu'), 3800);
}

/* ---------- Runes : récompenses ---------- */
const SPECIAUX = [
  { txt: 'Lire 10 histoires annexes', ok: () => Object.keys(S.histoires).length >= 10 },
  { txt: 'Explorer les 9 mondes sur la carte d\'Yggdrasil', ok: () => Object.keys(S.mondes).length >= 9 },
  { txt: 'Trouver 10 personnages au jeu Qui suis-je ?', ok: () => S.qsj >= 10 },
  { txt: 'Réviser 50 cartes', ok: () => S.revues >= 50 },
  { txt: 'Obtenir 16/20 ou plus au quiz du Ragnarök', ok: () => S.ragnarok >= 16 }
];
function runesEtat() {
  const nL = Math.min(D.lecons.length, D.runes.length - SPECIAUX.length);
  return D.runes.map((r, i) => {
    if (i < nL) { const l = D.lecons[i]; return { ...r, cond: 'Terminer la leçon « ' + l.titre + ' »', ok: !!S.lecons[l.id]?.fini }; }
    const s = SPECIAUX[i - nL]; return { ...r, cond: s ? s.txt : 'Bonus', ok: s ? s.ok() : false };
  });
}
function verifRunes() {
  const nouvelles = runesEtat().filter(r => r.ok && !S.runesVues.includes(r.nom));
  if (!nouvelles.length) return;
  nouvelles.forEach(r => S.runesVues.push(r.nom)); save();
  const r = nouvelles[0];
  toast(`<b>${esc(r.rune)}</b> Rune ${esc(r.nom)} débloquée !`);
}

/* ---------- Vues ---------- */
function vAccueil() {
  const finies = D.lecons.filter(l => S.lecons[l.id]?.fini).length;
  const runes = runesEtat().filter(r => r.ok).length;
  const suivante = D.lecons.find(l => !S.lecons[l.id]?.fini);
  const jour = Math.floor(Date.now() / 864e5);
  const hj = D.histoires.length ? D.histoires[jour % D.histoires.length] : null;
  const modules = [
    ['parcours', 'Le parcours', D.lecons.length + ' leçons illustrées, de la création au Ragnarök', 'lecon:yggdrasil'],
    ['histoires', 'Histoires annexes', D.histoires.length + ' petits récits à lire en 2 minutes', 'histoire:tresors-nains'],
    ['carte', 'Carte d\'Yggdrasil', 'Explore les neuf mondes accrochés à l\'arbre', 'lecon:yggdrasil'],
    ['personnages', 'Dieux et créatures', 'Fiches et arbre généalogique', 'perso:odin'],
    ['qui-suis-je', 'Qui suis-je ?', 'Devine le personnage avec le moins d\'indices', 'perso:loki'],
    ['revision', 'Révision', 'Cartes à réviser au bon moment', 'perso:mimir'],
    ['frise', 'La grande frise', 'Toute l\'histoire dans l\'ordre', 'lecon:creation'],
    ['ragnarok', 'Quiz du Ragnarök', '20 questions pour l\'épreuve finale', 'lecon:ragnarok']
  ];
  const fond = media('accueil') || media('lecon:yggdrasil');
  return `<section class="une"${fond ? ` style="background-image:image-set(url('${esc(petit(fond))}') 1x, url('${esc(fond.fichier)}') 2x)"` : ''}>
    <div class="une-txt"><p class="sur">Mythologie nordique</p><h1>Apprends les mythes des Vikings</h1>
      <p class="lead">Des leçons courtes, des histoires, des images et des vidéos, d'après les deux Eddas. Chaque leçon terminée te donne une rune.</p>
      <div class="stats"><div class="stat"><b>${finies}/${D.lecons.length}</b><span>leçons</span></div><div class="stat"><b>${runes}/${D.runes.length}</b><span>runes</span></div><div class="stat"><b>${Object.keys(S.histoires).length}</b><span>histoires lues</span></div></div>
      <div class="barre" aria-hidden="true"><i style="width:${D.lecons.length ? finies / D.lecons.length * 100 : 0}%"></i></div>
      ${suivante ? `<a class="btn" href="#lecon-${esc(suivante.id)}">${finies ? 'Continuer' : 'Commencer'} : ${esc(suivante.titre)}</a>` : '<a class="btn" href="#ragnarok">Affronter le quiz du Ragnarök</a>'}
    </div>
    ${fond ? `<p class="credit">${esc(fond.titre)} · <a href="${esc(fond.source)}" target="_blank" rel="noopener">${esc(fond.licence)}</a></p>` : ''}
  </section>
  ${hj ? `<h2 class="orn">L'histoire du jour</h2><div class="vedette">${carteH(hj)}</div>` : ''}
  <h2 class="orn">Explorer</h2>
  <div class="grille">${modules.map(([h, t, d, k]) => `<a class="carte" href="#${h}">${thumb(k)}<div><h3>${esc(t)}</h3><p>${esc(d)}</p></div></a>`).join('')}</div>`;
}

const CHAPITRES = { 1: 'Les origines', 2: 'Les dieux', 3: 'Le monde des mythes', 4: 'La fin des temps' };
function vParcours() {
  const chap = [...new Set(D.lecons.map(l => l.chapitre))];
  return `<h1>Le parcours</h1><p>Suis les leçons dans l'ordre : chacune dure environ 5 minutes et se termine par un petit quiz.</p>` +
    chap.map(c => `<section class="chapitre"><h2>${esc(CHAPITRES[c] || 'Chapitre ' + c)}</h2><div class="lecons">` +
      D.lecons.filter(l => l.chapitre === c).map(l => {
        const i = D.lecons.indexOf(l), r = D.runes[i];
        return `<a class="ligne ${S.lecons[l.id]?.fini ? 'fini' : ''}" href="#lecon-${esc(l.id)}">${thumb('lecon:' + l.id)}<div><h3>${esc(l.titre)}</h3><p>${esc(l.accroche)}</p></div><span class="etat" title="${S.lecons[l.id]?.fini ? 'Terminée' : 'À faire'}">${r ? esc(r.rune) : ''}</span></a>`;
      }).join('') + '</div></section>').join('');
}

function vLecon(id) {
  const l = L(id); if (!l) return v404();
  const i = D.lecons.indexOf(l), prev = D.lecons[i - 1], next = D.lecons[i + 1];
  const secs = l.sections || [];
  return `<article class="lecture">
    ${banniere('lecon:' + l.id, `<a class="retour" href="#parcours">← Parcours</a>
    <p class="meta">${esc(CHAPITRES[l.chapitre] || '')} · leçon ${i + 1} sur ${D.lecons.length} · ${esc(l.duree || 5)} min</p>
    <h1>${esc(l.titre)}</h1><p class="accroche">${esc(l.accroche)}</p>`)}
    ${secs.map((s, k) => `<section><h2>${esc(s.titre)}</h2>${fmt(s.texte)}</section>${k === 0 ? videos('lecon:' + l.id) : ''}`).join('')}
    ${l.a_retenir?.length ? `<div class="encadre"><h3>À retenir</h3><ul>${l.a_retenir.map(x => `<li>${inl(x)}</li>`).join('')}</ul></div>` : ''}
    ${l.personnages?.length ? `<h3>Personnages</h3><div class="chips">${l.personnages.map(chipP).join('')}</div>` : ''}
    ${l.histoires?.length ? `<h2>Pour aller plus loin</h2><div class="grille">${l.histoires.map(H).filter(Boolean).map(carteH).join('')}</div>` : ''}
    ${plusLoin('lecon:' + l.id, 'Liens et textes')}
    <div class="quiz" id="quiz"></div>
    ${l.sources?.length ? `<p class="sources">Sources : ${l.sources.map(esc).join(' ; ')}</p>` : ''}
    <div class="suite">${prev ? `<a class="btn sec" href="#lecon-${esc(prev.id)}">← ${esc(prev.titre)}</a>` : '<span></span>'}${next ? `<a class="btn sec" href="#lecon-${esc(next.id)}">${esc(next.titre)} →</a>` : ''}</div>
  </article>`;
}

/* Quiz générique : questions [{q, choix, bonne, explication}] */
function quiz(el, questions, { titre = 'Petit quiz', seuil, fin } = {}) {
  const qs = questions.map(q => ({ ...q, ordre: shuffle(q.choix.map((_, k) => k)) }));
  let rep = 0, bons = 0;
  el.innerHTML = `<h2>${esc(titre)}</h2>` + qs.map((q, n) => `<div class="question" data-n="${n}"><p class="q">${inl(q.q)}</p><div class="choix">${q.ordre.map(k => `<button data-k="${k}">${esc(q.choix[k])}</button>`).join('')}</div></div>`).join('') + '<div class="resultat"></div>';
  el.onclick = e => {
    const b = e.target.closest('.choix button'); if (!b) return;
    const box = b.closest('.question'); if (box.dataset.fait) return;
    const q = qs[+box.dataset.n], k = +b.dataset.k; box.dataset.fait = 1; rep++;
    box.querySelectorAll('button').forEach(x => { x.disabled = true; if (+x.dataset.k === q.bonne) x.classList.add('bon'); });
    if (k === q.bonne) bons++; else b.classList.add('faux');
    box.insertAdjacentHTML('beforeend', `<p class="expl">${k === q.bonne ? 'Bonne réponse. ' : 'Raté. '}${inl(q.explication || '')}</p>`);
    if (rep === qs.length) {
      const reussi = bons >= (seuil ?? Math.ceil(qs.length * 0.75));
      el.querySelector('.resultat').innerHTML = `<p class="score">${bons}/${qs.length} ${reussi ? '· Réussi !' : '· Encore un effort'}</p><button class="btn sec" id="rejouer">Recommencer le quiz</button>`;
      el.querySelector('#rejouer').onclick = () => quiz(el, questions, { titre, seuil, fin });
      fin?.(bons, reussi);
    }
  };
}

function vHistoires() {
  return `<h1>Histoires annexes</h1><p>De petits récits fidèles aux Eddas, à lire en deux minutes.</p>
  <input type="search" id="cherche" placeholder="Chercher une histoire ou un personnage" aria-label="Chercher une histoire">
  <div class="grille" id="listeH" style="margin-top:16px">${D.histoires.map(carteH).join('')}</div>`;
}
function vHistoire(id) {
  const h = H(id); if (!h) return v404();
  const i = D.histoires.indexOf(h), next = D.histoires[(i + 1) % D.histoires.length];
  return `<article class="lecture">${banniere('histoire:' + h.id, `<a class="retour" href="#histoires">← Histoires</a>
    <p class="meta">Histoire · ${esc(h.temps || 2)} min de lecture</p>
    <h1>${esc(h.titre)}</h1><p class="accroche">${esc(h.accroche)}</p>`)}
    <div class="recit">${fmt(h.texte)}</div><p class="fin" aria-hidden="true">ᛟ</p>
    ${videos('histoire:' + h.id)}
    ${h.le_savais_tu ? `<div class="encadre"><h3>Le savais-tu ?</h3>${fmt(h.le_savais_tu)}</div>` : ''}
    ${h.personnages?.length ? `<div class="chips">${h.personnages.map(chipP).join('')}</div>` : ''}
    ${plusLoin('histoire:' + h.id)}
    ${h.source ? `<p class="sources">Source : ${esc(h.source)}</p>` : ''}
    <div class="suite">${h.lecon && L(h.lecon) ? `<a class="btn sec" href="#lecon-${esc(h.lecon)}">Leçon : ${esc(L(h.lecon).titre)}</a>` : '<span></span>'}
    <a class="btn" href="#histoire-${esc(next.id)}" id="lue">Histoire suivante →</a></div></article>`;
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
  return `<h1>Yggdrasil et les neuf mondes</h1><p>Clique sur un monde pour l'explorer. ${Object.keys(S.mondes).length}/9 explorés.</p>
  <div class="ygg"><svg viewBox="0 0 600 760" role="img" aria-label="Schéma d'Yggdrasil avec les neuf mondes">
    <rect width="600" height="760" rx="14" fill="#13171b"/>
    <ellipse cx="300" cy="140" rx="285" ry="125" fill="#1f3326"/>
    <path d="M280 760 C 270 640 285 560 278 470 C 272 380 262 300 250 200 L 350 200 C 338 300 328 380 322 470 C 315 560 330 640 320 760 Z" fill="#4a3826"/>
    <path d="M285 650 C 220 690 140 700 60 740 M315 650 C 380 690 460 700 540 740 M300 660 L300 760" stroke="#4a3826" stroke-width="14" fill="none" stroke-linecap="round"/>
    <path d="M${(pos.midgard||[300])[0]} ${(pos.midgard||[0,390])[1]} Q 300 260 ${(pos.asgard||[300])[0]} ${(pos.asgard||[0,150])[1]}" stroke="url(#arc)" stroke-width="7" fill="none" opacity=".85"/>
    <defs><linearGradient id="arc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2574c"/><stop offset=".5" stop-color="#d9ae4f"/><stop offset="1" stop-color="#4fa3c6"/></linearGradient></defs>
    <text x="250" y="300" font-size="13" fill="#d9ae4f" font-family="Cinzel,serif">Bifröst</text>
    ${mondes}
  </svg><div class="panneau" id="panneau"><h2 style="margin-top:0">Choisis un monde</h2><p>Les dieux vivent en haut, les humains au milieu, les morts et les forces primitives en bas. Bifröst, le pont arc-en-ciel, relie Midgard à Ásgard.</p></div></div>`;
}
function panneauMonde(id) {
  const m = byId(D.mondes, id); if (!m) return;
  if (!S.mondes[id]) { S.mondes[id] = 1; save(); verifRunes(); }
  document.querySelector(`.monde[data-m="${CSS.escape(id)}"] circle`)?.setAttribute('fill', { haut: '#d9ae4f', milieu: '#6f9a5b', bas: '#5a6f86' }[m.niveau]);
  const p = document.getElementById('panneau');
  p.innerHTML = `${figure('monde:' + m.id)}<h2>${esc(m.nom)}</h2><p class="meta">${esc(m.nom_norrois || '')} · monde du ${esc(m.niveau)}</p>${fmt(m.description)}
    ${m.habitants ? `<p><strong>Habitants :</strong> ${esc(m.habitants)}</p>` : ''}
    ${m.lieux?.length ? `<p><strong>Lieux :</strong> ${m.lieux.map(esc).join(', ')}</p>` : ''}
    ${m.personnages?.length ? `<div class="chips">${m.personnages.map(chipP).join('')}</div>` : ''}${plusLoin('monde:' + m.id)}`;
  if (innerWidth < 820) p.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

/* Personnages */
const GROUPES = ['Ase', 'Vane', 'Géant', 'Créature', 'Nain', 'Norne', 'Humain', 'Autre'];
function vPersonnages(g) {
  const gs = GROUPES.filter(x => D.personnages.some(p => p.groupe === x));
  const liste = D.personnages.filter(p => !g || p.groupe === g);
  return `<h1>Dieux et créatures</h1><div class="chips"><a class="chip simple ${g ? '' : 'on'}" href="#personnages">Tous</a>${gs.map(x => `<a class="chip simple ${g === x ? 'on' : ''}" href="#groupe-${encodeURIComponent(x.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase())}">${esc(x)}s</a>`).join('')}</div>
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
  const arbre = (f.parents.length || f.conjoints.length || f.enfants.length) ? `<h2>Famille</h2><div class="arbre">
    ${f.parents.length ? `<span class="lab">Parents</span><div class="rang">${f.parents.map(x => node(x)).join('')}</div><span class="fl">│</span>` : ''}
    <div class="rang">${node(p, true)}${f.conjoints.map(x => node(x)).join('')}</div>
    ${f.conjoints.length ? `<span class="lab">${f.conjoints.length > 1 ? 'Conjoints' : 'Conjoint'} : à droite</span>` : ''}
    ${f.enfants.length ? `<span class="fl">│</span><span class="lab">Enfants</span><div class="rang">${f.enfants.map(x => node(x)).join('')}</div>` : ''}</div>` : '';
  return `<a class="retour" href="#personnages">← Dieux et créatures</a>
  <div class="fiche"><div>${figure('perso:' + p.id) || ph(p.id)}</div><div>
    <p class="meta">${esc(p.groupe)}</p><h1>${esc(p.nom)}</h1>
    ${p.autres_noms?.length ? `<p class="meta">Aussi appelé : ${p.autres_noms.map(esc).join(', ')}</p>` : ''}
    <p><strong>${esc(p.role)}</strong></p>${fmt(p.resume)}
    ${p.attributs?.length ? `<h3>Attributs</h3><ul>${p.attributs.map(a => `<li>${esc(a)}</li>`).join('')}</ul>` : ''}
    ${plusLoin('perso:' + p.id)}
    ${p.lecon && L(p.lecon) ? `<a class="btn" href="#lecon-${esc(p.lecon)}">Leçon : ${esc(L(p.lecon).titre)}</a>` : ''}
  </div></div>${arbre}
  ${hs.length ? `<h2>Ses histoires</h2><div class="grille">${hs.map(carteH).join('')}</div>` : ''}
  ${p.sources?.length ? `<p class="sources">Sources : ${p.sources.map(esc).join(' ; ')}</p>` : ''}`;
}

/* Jeux */
function vJeux() {
  const j = [['qui-suis-je', 'Qui suis-je ?', 'Des indices de plus en plus clairs : trouve le personnage le plus vite possible.', 'perso:loki'],
    ['revision', 'Révision', 'Des cartes qui reviennent juste avant que tu les oublies.', 'perso:mimir'],
    ['ragnarok', 'Quiz du Ragnarök', '20 questions tirées de tout le parcours. 16 bonnes réponses pour la dernière rune.', 'lecon:ragnarok'],
    ['frise', 'La grande frise', 'Remets l\'histoire du monde dans l\'ordre, de la création à la renaissance.', 'lecon:creation']];
  return `<h1>Jeux et révisions</h1><div class="grille">${j.map(([h, t, d, k]) => `<a class="carte" href="#${h}">${thumb(k)}<div><h3>${esc(t)}</h3><p>${esc(d)}</p></div></a>`).join('')}</div>`;
}

let QSJ = null;
function vQuiSuisJe() { return `<a class="retour" href="#jeux">← Jeux</a><h1>Qui suis-je ?</h1><p>Trois points si tu trouves au premier indice, deux au deuxième, un au troisième. Personnages trouvés en tout : <strong id="qsjTotal">${S.qsj}</strong>.</p><div id="qsj"></div>`; }
function qsjTour() {
  const el = document.getElementById('qsj'); if (!el) return;
  const pool = D.personnages.filter(p => p.indices?.length >= 3);
  if (pool.length < 4) { el.innerHTML = '<p>Pas encore assez de personnages.</p>'; return; }
  const cible = pool[Math.floor(Math.random() * pool.length)];
  const memes = shuffle(pool.filter(p => p.id !== cible.id && p.groupe === cible.groupe));
  const autres = shuffle(pool.filter(p => p.id !== cible.id && p.groupe !== cible.groupe));
  const opts = shuffle([cible, ...memes.slice(0, 3), ...autres].slice(0, 6));
  QSJ = { cible, n: 1, score: QSJ?.score || 0, fini: false };
  const dessine = () => {
    el.innerHTML = `<ol class="indices">${cible.indices.slice(0, QSJ.n).map(x => `<li>${inl(x)}</li>`).join('')}</ol>
    <div class="options">${opts.map(o => `<button data-p="${esc(o.id)}">${esc(o.nom)}</button>`).join('')}</div>
    <p style="margin-top:14px">${QSJ.n < cible.indices.length ? '<button class="btn sec" id="indice">Indice suivant</button>' : ''} <span class="meta">Score de la partie : ${QSJ.score}</span></p><div id="qsjFin"></div>`;
  };
  dessine();
  el.onclick = e => {
    if (e.target.id === 'indice') { if (!QSJ.fini) { const faux = [...el.querySelectorAll('.options .faux')].map(b => b.dataset.p); QSJ.n++; dessine(); faux.forEach(id => el.querySelector(`[data-p="${CSS.escape(id)}"]`)?.classList.add('faux')); } return; }
    if (e.target.id === 'suivant') return qsjTour();
    const b = e.target.closest('.options button'); if (!b || QSJ.fini) return;
    if (b.dataset.p === cible.id) {
      QSJ.fini = true; b.classList.add('bon'); const pts = Math.max(1, 4 - QSJ.n); QSJ.score += pts; S.qsj++; save(); verifRunes();
      document.getElementById('qsjTotal').textContent = S.qsj;
      el.querySelector('#qsjFin').innerHTML = `<div class="encadre"><h3>Bravo : ${esc(cible.nom)} (+${pts})</h3><p>${esc(cible.role)}</p><a href="#perso-${esc(cible.id)}">Voir sa fiche</a></div><button class="btn" id="suivant">Personnage suivant</button>`;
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
  const c = D.personnages.map(p => ({ id: 'p:' + p.id, recto: `Qui est ${p.nom} ?`, verso: p.role }));
  D.lecons.filter(l => S.lecons[l.id]?.fini).forEach(l => (l.quiz || []).forEach((q, k) => c.push({ id: `q:${l.id}:${k}`, recto: q.q, verso: q.choix[q.bonne] + (q.explication ? ' · ' + q.explication : '') })));
  return c;
}
function vRevision() { return `<a class="retour" href="#jeux">← Jeux</a><h1>Révision</h1><p>Les cartes des personnages, plus les questions des leçons que tu as terminées. Celles que tu connais reviennent de plus en plus tard. Cartes révisées : <strong id="nbRev">${S.revues}</strong>.</p><div id="rev"></div>`; }
function revTour() {
  const el = document.getElementById('rev'); if (!el) return;
  const now = Date.now();
  const dues = cartesDispo().filter(c => !S.cartes[c.id] || S.cartes[c.id].due <= now);
  const vieilles = dues.filter(c => S.cartes[c.id]), neuves = shuffle(dues.filter(c => !S.cartes[c.id]));
  const file = [...vieilles.sort((a, b) => S.cartes[a.id].due - S.cartes[b.id].due), ...neuves].slice(0, 15);
  if (!file.length) { el.innerHTML = '<div class="flash"><p>Rien à réviser pour l\'instant. Reviens demain, ou termine une nouvelle leçon pour ajouter des cartes.</p></div>'; return; }
  let i = 0;
  const montre = (verso) => {
    const c = file[i];
    el.innerHTML = `<p class="meta">Carte ${i + 1} sur ${file.length}</p><div class="flash"><div><p>${inl(c.recto)}</p>${verso ? `<p class="rep">${inl(c.verso)}</p>` : ''}</div></div>
    <p class="suite">${verso ? '<button class="btn sec" data-r="0">À revoir</button><button class="btn" data-r="1">Je savais</button>' : '<button class="btn" data-r="v">Voir la réponse</button>'}</p>`;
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
    if (++i < file.length) montre(false); else el.innerHTML = `<div class="flash"><div><p>Série terminée.</p><button class="btn" id="encore">Encore une série</button></div></div>`;
  };
  el.addEventListener('click', e => { if (e.target.id === 'encore') revTour(); });
}

function vFrise() {
  return `<a class="retour" href="#jeux">← Jeux</a><h1>La grande frise</h1><p>Toute l'histoire du monde nordique, de la création à la renaissance après le Ragnarök.</p>
  <ol class="frise">${D.frise.map(f => `<li><h3>${esc(f.titre)}</h3><p>${inl(f.texte)}</p>${f.lecon && L(f.lecon) ? `<a href="#lecon-${esc(f.lecon)}">Leçon : ${esc(L(f.lecon).titre)}</a>` : ''}</li>`).join('')}</ol>`;
}

function vRagnarok() { return `<a class="retour" href="#jeux">← Jeux</a>${figure('lecon:ragnarok', 'hero')}<h1>Quiz du Ragnarök</h1><p>20 questions tirées au hasard dans tout le parcours. Il en faut 16 pour gagner la dernière rune. Meilleur score : <strong>${S.ragnarok}/20</strong>.</p><div class="quiz" id="quizR"></div>`; }

/* Runes */
const TRANSLIT = { a: 'ᚨ', b: 'ᛒ', c: 'ᚲ', d: 'ᛞ', e: 'ᛖ', f: 'ᚠ', g: 'ᚷ', h: 'ᚺ', i: 'ᛁ', j: 'ᛃ', k: 'ᚲ', l: 'ᛚ', m: 'ᛗ', n: 'ᚾ', o: 'ᛟ', p: 'ᛈ', q: 'ᚲ', r: 'ᚱ', s: 'ᛊ', t: 'ᛏ', u: 'ᚢ', v: 'ᚹ', w: 'ᚹ', x: 'ᚲᛊ', y: 'ᛁ', z: 'ᛉ', ' ': ' ' };
const enRunes = t => t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/th/g, 'þ').replace(/ng/g, 'ŋ').replace(/./g, c => c === 'þ' ? 'ᚦ' : c === 'ŋ' ? 'ᛜ' : (TRANSLIT[c] ?? ''));
function vRunes() {
  const r = runesEtat();
  return `<h1>Les runes</h1><p>Le Futhark ancien compte 24 runes. Chaque leçon terminée en débloque une, les cinq dernières récompensent les jeux. Tu en as <strong>${r.filter(x => x.ok).length}/${r.length}</strong>.</p>
  <div class="runes">${r.map(x => `<div class="rune-c ${x.ok ? 'ok' : ''}" title="${esc(x.cond)}"><b>${esc(x.rune)}</b><strong>${esc(x.nom)}</strong><small>« ${esc(x.son)} » · ${esc(x.sens)}</small>${x.ok ? '' : `<small>${esc(x.cond)}</small>`}</div>`).join('')}</div>
  <h2>Écris ton prénom en runes</h2><p>Translittération simple en Futhark ancien (les Vikings écrivaient plutôt avec le Futhark récent, à 16 runes).</p>
  <label for="prenom" class="meta">Ton texte</label><br><input type="text" id="prenom" maxlength="40" autocomplete="off" placeholder="Odin"><p class="translit" id="sortie" aria-live="polite"></p>
  <p class="sources">Noms des runes : formes proto-germaniques reconstruites par les linguistes.</p>`;
}

function vSources() {
  const imgs = Object.values(D.medias.images || {});
  const vids = Object.entries(D.videos).flatMap(([k, vs]) => vs.map(v => ({ ...v, k })));
  return `<article class="lecture" style="max-width:900px"><h1>Sources et choix de version</h1>
  <p>Les mythes nordiques nous sont parvenus par des textes islandais du XIIIe siècle, écrits après la christianisation. Ils ne disent pas toujours la même chose, et les chercheurs débattent de beaucoup de points. Règle de l'appli : <strong>quand les versions divergent, on en choisit une et on s'y tient partout.</strong> Chaque personnage ne reçoit que les histoires de cette version.</p>
  <h2>Les textes utilisés</h2><ul>
  <li><strong>L'Edda de Snorri</strong> (Snorri Sturluson, vers 1220) : la référence principale, parce que c'est le récit le plus complet.</li>
  <li><strong>L'Edda poétique</strong> (manuscrit Codex Regius, vers 1270) : quand Snorri ne raconte pas l'histoire.</li>
  <li><strong>La saga des Ynglingar</strong> (Snorri) : pour la guerre des Ases et des Vanes et la tête de Mímir.</li>
  <li>Non utilisés : Saxo Grammaticus, les textes tardifs, et toutes les versions modernes (films, jeux, séries).</li></ul>
  <p class="sources">Les numéros de chapitres et de strophes changent d'une édition à l'autre : ceux de l'appli suivent la numérotation la plus courante (celle d'Anthony Faulkes pour l'Edda de Snorri). Quand un numéro n'a pas pu être confirmé, seule l'œuvre est citée.</p>
  <h2>Les choix faits</h2>
  <table class="stack"><thead><tr><th>Sujet</th><th>Version retenue</th><th>Version écartée</th></tr></thead><tbody>
  ${D.choix.map(c => `<tr><td>${esc(c.sujet)}</td><td>${esc(c.retenu)}</td><td>${esc(c.ecarte)}</td></tr>`).join('')}</tbody></table>
  <h2>Images</h2><p>Toutes viennent de Wikimedia Commons, sous licence libre ou dans le domaine public.</p>
  <ul class="sources">${imgs.map(m => `<li>${esc(m.titre)} · ${esc(m.auteur)} · <a href="${esc(m.source)}" target="_blank" rel="noopener">${esc(m.licence)}</a></li>`).join('')}</ul>
  <h2>Vidéos</h2><p>Vidéos YouTube de vulgarisation, intégrées avec le lecteur officiel. Elles appartiennent à leurs auteurs.</p>
  <ul class="sources">${vids.map(v => `<li><a href="https://www.youtube.com/watch?v=${encodeURIComponent(v.id)}" target="_blank" rel="noopener">${esc(v.titre)}</a> · ${esc(v.chaine)}</li>`).join('')}</ul></article>`;
}
const v404 = () => `<h1>Page introuvable</h1><p><a href="#accueil">Retour à l'accueil</a></p>`;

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
      ragnarok: () => { const toutes = D.lecons.flatMap(l => l.quiz || []); quiz(document.getElementById('quizR'), shuffle(toutes).slice(0, 20), { titre: 'L\'épreuve', seuil: 16, fin: b => { if (b > S.ragnarok) { S.ragnarok = b; save(); } verifRunes(); } }); },
      runes: () => { const i = document.getElementById('prenom'), o = document.getElementById('sortie'); i.oninput = () => o.textContent = enRunes(i.value); },
      histoires: () => { const i = document.getElementById('cherche'), box = document.getElementById('listeH'); i.oninput = () => { const t = i.value.toLowerCase().trim(); box.innerHTML = D.histoires.filter(x => !t || (x.titre + ' ' + x.accroche + ' ' + (x.personnages || []).map(id => P(id)?.nom || '').join(' ')).toLowerCase().includes(t)).map(carteH).join(''); }; }
    }[h];
  }
  app.innerHTML = html;
  document.querySelectorAll('.top nav a').forEach(a => a.classList.toggle('on', '#' + h === a.getAttribute('href') || !!(type && a.getAttribute('href') === { lecon: '#parcours', histoire: '#histoires', perso: '#personnages', groupe: '#personnages' }[type])));
  window.scrollTo(0, 0);
  apres?.();
  const t = app.querySelector('h1'); document.title = (t && h !== 'accueil' ? t.textContent + ' · ' : '') + 'Le Puits de Mímir';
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
