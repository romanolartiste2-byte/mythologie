/* Le Puits de Mímir : moteur de l'appli. Données dans data/<mythologie>/*.json */
let MYTHO = Object.keys(MYTHOS)[0];
const MOI = () => REG[MYTHO]; // ce qui est propre à la mythologie en cours
try { const m = localStorage.getItem('mytho-choix'); if (MYTHOS[m]) MYTHO = m; } catch (e) {}
const T = k => D.jeu.textes?.[k] ?? '';
const FINAL = () => (D.jeu.boss || []).find(b => !b.chapitre && !b.secret);
function changerMytho(m, garder) { // garder : on reste sur la même page si elle existe dans l'autre mythologie
  if (!MYTHOS[m] || m === MYTHO) return; try { localStorage.setItem('mytho-choix', m); } catch (e) {}
  const h = location.hash.slice(1), g = garder && h.match(/^(lecon|article|histoire|perso|groupe|gate|carte|epopee|fiche|cartes|albums)-/)?.[1];
  if (!garder || g) location.hash = '#' + (g ? { lecon: 'parcours', article: 'parcours', histoire: 'histoires', perso: 'personnages', groupe: 'personnages', gate: 'jeux', carte: 'carte', epopee: 'carte', fiche: 'cartes', cartes: 'cartes', albums: 'albums' }[g] : 'accueil');
  location.reload();
}
const choixMytho = () => `<div class="mythos" role="group" aria-label="Choose a mythology">${Object.entries(MYTHOS).map(([k, n]) => `<button data-mytho="${k}" class="${k === MYTHO ? 'on' : ''}" aria-pressed="${k === MYTHO}">${n}</button>`).join('')}</div>`;
const KEY = 'mytho-' + MYTHO + '-v1';
const D = { lecons: [], histoires: [], personnages: [], mondes: [], frise: [], runes: [], choix: [], medias: { images: {}, liens: {} }, videos: {}, liens: {}, jeu: {}, rangs: {} };
const app = document.getElementById('app');
const toastEl = document.getElementById('toast');

/* ---------- Sauvegarde locale ---------- */
let S = {};
try { S = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { S = {}; }
S.lecons ??= {}; S.histoires ??= {}; S.mondes ??= {}; S.cartes ??= {};
S.qsj ??= 0; S.revues ??= 0; S.ragnarok ??= 0; S.runesVues ??= [];
let GEL = false; // vrai pendant qu'une progression venue d'ailleurs s'installe
const save = () => { if (GEL) return; try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };

/* ---------- Outils ---------- */
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const inl = s => esc(s).replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>').replace(/\*([^*\s](?:[^*\n]*[^*\s])?)\*/g, '<em>$1</em>');
const fmt = t => String(t ?? '').split(/\n\s*\n/).filter(p => p.trim()).map(p => p.split(/\n(?=- )|(?<=\n- .*)\n(?!- )/).reduce((h, l) => /^- /.test(l) ? h.replace(/<\/ul>$/, '') + (h.endsWith('</ul>') ? '' : '<ul>') + '<li>' + inl(l.slice(2)) + '</li></ul>' : h + '<p>' + inl(l).replace(/\n/g, '<br>') + '</p>', '')).join('');
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const byId = (list, id) => list.find(x => x.id === id);
const P = id => byId(D.personnages, id);
const H = id => byId(D.histoires, id);
const L = id => byId(D.lecons, id);
const RUNE_PH = 'ᚱᚢᚦᚨᚠᚲᚷᚹᚺᚾᛁᛃ';
const ph = seed => { const g = MOI().kami && MOI().prons[String(seed).split(':').pop()] ? [...MOI().prons[String(seed).split(':').pop()].split('|')[1]][0] : D.runes.length ? D.runes.map(r => r.rune).join('') : MOI().glyphes || RUNE_PH; return `<div class="ph" aria-hidden="true">${[...g][[...String(seed)].reduce((a, c) => a + c.charCodeAt(0), 0) % [...g].length]}</div>`; };

function media(key) { const id = D.medias.liens?.[key]; return id ? D.medias.images?.[id] : null; }
const petit = m => m.petit || m.fichier;
// Gravures en noir et blanc : une palette selon la scène, appliquée à l'affichage (les fichiers restent d'origine).
const TEINTES = {
  feu: 'atli-hall-gehrts surt-dollman2 ragnarok-gehrts brynhild-woken-gehrts sigurd-gram-gehrts loki-flight sigurd-fafnir-rackham mead-pogany',
  glace: 'frostgiants-king skadi-coll2 skadi-huard2 ull-heine hrungnir-pietsch skrymir-huard2 thor-winge3b',
  mer: 'aegir-heine njord-sea ran2 hymir-line sinfjotli-odin-gehrts argos-riviere mimir-brindley',
  foret: 'idun-ward nornes-gehrts2 yggdrasil-heine ask-embla-frolich vidar-coll svadilfari2 sigmunds-sword-gehrts goats-frolich odin-sacrifice-coll freyr-walhall',
  nuit: 'hermod-dollman2 hel-walhall odin-hel-coll volva-helhound-frolich mani-sol-frolich tyr-feeding loki-children2 thrym-frolich2 loki-sigyn2 odin-fenris-hardy frigg-spinning2',
  aube: 'freyja-cats frey-lovesick2 skirnir-gerd thor-bride2 gudrun-sigurd-bier-gehrts sif-dollman2 frigg-fulla'
};
const teinte = m => { if (!m.nb) return ''; m.t ??= Object.keys(TEINTES).find(t => TEINTES[t].split(' ').some(id => D.medias.images[id] === m)) || 'or'; return ` class="nb t-${m.t}"`; };
function thumb(key) { if (key === 'boutique') return tuile(key); const m = media(key), k = !m && MOI().kami && String(key).startsWith('perso:') && key.slice(6); if (k && k !== MARCHAND().perso && MOI().kami.includes(k)) return `<img class="px" src="img/kami/${esc(k)}.webp" alt="" loading="lazy" decoding="async">`; return m ? `<img src="${esc(petit(m))}" alt="" loading="lazy" decoding="async"${teinte(m)}>` : ph(key); }
const leg = m => D.medias.legende ? `${esc(m.alt)} · ` : ''; // titres de livres peu parlants : on dit d'abord ce que montre l'image
function figure(key, cls = '') {
  const m = media(key); if (!m) return '';
  return `<figure class="${cls}"><button class="zoom" data-zoom="${esc(m.fichier)}" data-alt="${esc(m.alt || m.titre)}" aria-label="Enlarge image: ${esc(m.titre)}"><img src="${esc(petit(m))}"${m.petit ? ` srcset="${esc(m.petit)} 800w, ${esc(m.fichier)} ${esc(m.largeur || 1920)}w" sizes="(max-width: 900px) 100vw, 860px"` : ''} alt="${esc(m.alt || m.titre)}" loading="lazy" decoding="async"${teinte(m)}${m.largeur ? ` width="${esc(m.largeur)}" height="${esc(m.hauteur)}"` : ''}></button>
  <figcaption>${leg(m)}${esc(m.titre)}${m.auteur && !m.titre.includes(m.auteur.split(' ').pop()) ? ' · ' + esc(m.auteur) : ''} · <a href="${esc(m.source)}" target="_blank" rel="noopener">${esc(m.licence)}, ${esc(m.ou || 'Wikimedia Commons')}</a></figcaption></figure>`;
}
function banniere(key, tete) {
  const m = media(key);
  if (!m) return `<header class="banniere nue"><div class="ban-txt">${tete}</div></header>`;
  const ent = D.medias.legende && m.largeur < m.hauteur * 1.25; // image en hauteur : montrée entière sur un fond flou
  return `<header class="banniere"><button class="zoom ban-img${ent ? ' entiere' : ''}"${ent ? ` style="--im:url('${esc(new URL(petit(m), document.baseURI).href)}')"` : ''} data-zoom="${esc(m.fichier)}" data-alt="${esc(m.alt || m.titre)}" aria-label="Enlarge image: ${esc(m.titre)}"><img src="${esc(petit(m))}"${m.petit ? ` srcset="${esc(m.petit)} 800w, ${esc(m.fichier)} ${esc(m.largeur || 1920)}w" sizes="(max-width: 900px) 100vw, 1100px"` : ''} alt="${esc(m.alt || m.titre)}" decoding="async"${teinte(m)}></button>
  <div class="ban-txt">${tete}</div></header>
  <p class="credit">${leg(m)}${esc(m.titre)}${m.auteur && !m.titre.includes(m.auteur.split(' ').pop()) ? ' · ' + esc(m.auteur) : ''} · <a href="${esc(m.source)}" target="_blank" rel="noopener">${esc(m.licence)}, ${esc(m.ou || 'Wikimedia Commons')}</a> · tap the image to enlarge</p>`;
}
const SVG = d => `<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
const ICO = { wiki: SVG('<path d="M2 5h7a3 3 0 0 1 3 3v12a2 2 0 0 0-2-2H2zM22 5h-7a3 3 0 0 0-3 3v12a2 2 0 0 1 2-2h8z"/>'), texte: SVG('<path d="M6 3h11l3 3v15H6z"/><path d="M9 9h8M9 13h8M9 17h5"/>'), musee: SVG('<path d="M3 21h18M5 21V10M9 21V10M15 21V10M19 21V10M2 10l10-6 10 6z"/>'), article: SVG('<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>') };
function plusLoin(key, titre = 'Further reading') {
  const ls = (D.liens[key] || []).filter(l => l.type !== 'wiki'); if (!ls.length) return '';
  return `<div class="liens"><h3>${esc(titre)}</h3><ul>${ls.map(l => `<li><a href="${esc(l.url)}" target="_blank" rel="noopener">${ICO[l.type] || ICO.article} ${esc(l.titre)}</a></li>`).join('')}</ul></div>`;
}
const TYPES = { game: 'Game', film: 'Film', series: 'Series', book: 'Book', comic: 'Comic', music: 'Musical' };
// Pop culture : parallèles à part de la vraie histoire, qui ne vient que des sources anciennes.
const lienDesign = (nom, oeuvre, m = MYTHO) => 'https://www.google.com/search?tbm=isch&q=' + encodeURIComponent(`${nom} ${oeuvre ? oeuvre.replace(/\s*\(.*?\)/g, '') : MYTHOS[m].toLowerCase() + ' mythology'} character design`);
function fiction(item) {
  const fs = item?.fiction || []; if (!fs.length || J.pop === false) return '';
  const vus = new Set(), design = f => item.groupe && !vus.has(f.work) && vus.add(f.work) ? `<a class="meta" href="${esc(lienDesign(item.nom, f.work))}" target="_blank" rel="noopener">See the design ↗</a>` : '';
  return `<div class="fiction"><h3>Parallels with games and films</h3><p class="spoil">The real story is the one above, from the ancient texts. These are modern versions, compared with it. May contain spoilers. <button class="lien-btn" data-pop="0">Hide pop culture</button></p><ul>${fs.map(f => `<li><span class="ftype">${esc(TYPES[f.type] || f.type)}</span><strong>${esc(f.work)}</strong><p>${inl(f.note)}</p>${design(f)}</li>`).join('')}</ul></div>`;
}
const PLAY = '<svg viewBox="0 0 76 76" aria-hidden="true"><circle cx="38" cy="38" r="37" fill="#a3221b"/><path d="M30 23 L56 38 L30 53 Z" fill="#fff"/></svg>';
// Chaînes tenues par un universitaire, un musée ou un théâtre. Toutes les autres portent l'étiquette « vulgarisation ».
const CHAINES_PRO = new Set(['Jackson Crawford', 'JORVIK Viking Centre', 'The Fitzwilliam Museum', 'National Theatre', 'The British Museum', 'Harvard Museum of the Ancient Near East', 'Penn Museum', 'Carlos Museum', 'Getty Museum', 'The Met', 'The Egypt Centre', 'NationalMuseumsScotland', 'Putnam Museum', 'Smarthistory', 'ARCENational', "DSAAM - Università Ca' Foscari Venezia", 'Asian Art Museum', 'Centre for Japanese Studies, UEA', 'University of Michigan Center for Japanese Studies', 'Villanova University', 'Museum of International Folk Art', 'The Spurlock Museum of World Cultures', 'derbymuseums', 'Bibliographical Society of Australia & New Zealand', 'Noh Open Course Ware [Doshisha univesity]', '観世九皐会・矢来能楽堂【公式】', 'Japan Foundation国際交流基金', 'Japan Cultural Expo 日本博', 'TheJapanSociety']);
const VULG = '<span class="vulg">For a general audience</span>';
function videos(key) {
  return (D.videos[key] || []).map(v => `<div class="video">
    <button class="play" data-yt="${esc(v.id)}" aria-label="Play video: ${esc(v.titre)}">${PLAY}<span>${esc(v.titre)}</span></button>
    <p class="vmeta">${esc(v.chaine)}${v.langue && v.langue !== 'en' ? ' · in ' + ({fr:'French',de:'German',no:'Norwegian',is:'Icelandic',sv:'Swedish',ja:'Japanese'}[v.langue] || v.langue) : ''} · <a href="https://www.youtube.com/watch?v=${encodeURIComponent(v.id)}" target="_blank" rel="noopener">Watch on YouTube</a>${CHAINES_PRO.has(v.chaine) ? '' : `<br>${VULG} If it differs from the text here, trust the text.`}</p></div>`).join('');
}
// Petit portrait en pixel art : un par personnage (img/avatars). Les tableaux restent sur les cartes et les profils.
const sansPortrait = id => !!MOI().kami && D.personnages.some(p => p.id === id) && !MOI().kami.includes(id); // pas encore dessiné
const avatar = (id, c = '') => sansPortrait(id) ? '' : `<img class="av-px ${c}" src="img/avatars/${esc(id)}.webp" width="168" height="168" alt="" loading="lazy" decoding="async">`;
const grandPx = (id, leg = '') => MOI().kami?.includes(id) && id !== MARCHAND().perso ? `${leg && '<figure>'}<img class="kami-px" src="img/kami/${esc(id)}.webp" width="640" height="640" alt="${leg && 'Pixel art portrait of ' + esc(P(id).nom)}" loading="lazy" decoding="async">${leg && `<figcaption>${leg}</figcaption></figure>`}` : ''; // grand portrait, tant qu'il n'y a pas d'image ancienne
const chipP = id => { const p = P(id); return p ? `<a class="chip" href="#perso-${esc(p.id)}">${avatar(p.id)}${esc(p.nom)}</a>` : ''; };
const tuile = h => { if (h === 'boutique') return `<img class="px" src="${MARCHAND().img.replace('.webp', '-t.webp')}" alt="" loading="lazy" decoding="async">`; const v = D.jeu.tuiles?.[h]; if (v?.startsWith('img/')) return `<img class="px" src="${esc(v)}" alt="" loading="lazy" decoding="async">`; const m = D.medias.images[v]; return m ? `<img src="${esc(petit(m))}" alt="" loading="lazy" decoding="async"${teinte(m)}${m.hauteur > m.largeur ? ' style="object-position:50% 20%"' : ''}>` : ph(h); };
const carteH = h => `<a class="carte" href="#histoire-${esc(h.id)}">${thumb('histoire:' + h.id)}<div><h3>${esc(h.titre)}</h3><p>${esc(h.accroche)}</p>${S.histoires[h.id] ? `<span class="badge">Read${S.hq?.[h.id] ? ` · ${S.hq[h.id]}/3` : ''}${S.hql?.[h.id] ? ` · full ${S.hql[h.id]}/3` : ''}</span>` : `<span class="badge" style="color:var(--mute)">${esc(recitLong(h.id)?.t || h.temps || 2)} min</span>`}</div></a>`;

function toast(html) {
  toastEl.innerHTML = html; toastEl.classList.remove('sys'); toastEl.classList.add('vu');
  clearTimeout(toast.t); toast.t = setTimeout(() => toastEl.classList.remove('vu'), 3800);
}

/* ---------- Runes : récompenses ---------- */
const SPECIAUX = [
  { txt: 'Read 10 side stories', ok: () => Object.keys(S.histoires).length >= 10 },
  { get txt() { return `Explore all ${D.mondes.length || 9} ${T('monde') || 'world'}s on the map`; }, ok: () => D.mondes.length > 0 && Object.keys(S.mondes).length >= D.mondes.length },
  { txt: 'Guess 10 characters in Who Am I?', ok: () => S.qsj >= 10 },
  { txt: 'Review 50 flashcards', ok: () => S.revues >= 50 },
  { get txt() { return T('finalCond') || 'Clear the final gate'; }, ok: () => S.ragnarok >= 16 }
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
  nouvelles.forEach(r => notif(`${{ nordique: 'Rune', grecque: 'Letter', egyptienne: 'Hieroglyph', japonaise: 'Kanji' }[MYTHO]} unlocked: ${esc(r.rune)} ${esc(r.nom)}`, esc(r.sens || '')));
}

/* ---------- Le Système : niveaux, stats, quêtes du jour (profil commun à toutes les mythologies) ---------- */
const JKEY = 'mytho-joueur-v1';
let J = {};
try { J = JSON.parse(localStorage.getItem(JKEY)) || {}; } catch (e) { J = {}; }
J.xp ??= 0; J.pts ??= 0; J.stats ??= { val: 10, wis: 10, vit: 10, cun: 10 }; J.streak ??= 0; J.best ??= 0; J.last ??= null;
J.daily ??= null; J.titres ??= []; J.titre ??= ''; J.gates ??= {}; J.nom ??= ''; J.total ??= { bonnes: 0, boss: 0, quetes: 0 };
const saveJ = () => { if (GEL) return; try { localStorage.setItem(JKEY, JSON.stringify(J)); } catch (e) {} clearTimeout(saveJ.t); saveJ.t = setTimeout(() => window.majHud?.(), 40); };
const LMAX = 500;
const need = L => L > 100 ? 2000 + 2 * (L - 100) : 30 + 10 * L + Math.floor(L * L / 10);
function niveau(xp = J.xp) { let L = 1, x = xp; while (L < LMAX && x >= need(L)) { x -= need(L); L++; } return { L, x, n: L < LMAX ? need(L) : 0 }; }
// De Z à A (sans le S de l'alphabet, réservé au grand rang), puis S, SS, SSS. Le EX demande en plus une vraie fin.
const SEUILS = [1, 3, 6, 10, 14, 18, 23, 28, 34, 40, 47, 54, 62, 70, 78, 87, 96, 106, 118, 132, 148, 166, 186, 210, 240];
const GRADES = [...'ZYXWVUTRQPONMLKJIHGFEDCBA'].map((l, i) => [SEUILS[i], l]).concat([[280, 'S'], [380, 'SS'], [500, 'SSS']]).reverse();
const ptsStat = L => 3 * (Math.min(L, 100) - 1) + Math.max(0, L - 100); // 3 points par niveau jusqu'à 100, puis 1
const teinteG = g => { const i = GRADES.findIndex(x => x[1] === g); return i < 3 ? 'S' : 'n' + Math.floor((27 - i) / 5); };
const grade = L => L >= LMAX && Object.values(J.fins || {}).some(Boolean) ? 'EX' : GRADES.find(([n]) => L >= n)[1];
const rang = (L, m = MYTHO) => [...(D.rangs[m] || [])].reverse().find(r => L >= r.niveau) || { nom: 'Hunter', desc: '' };
const STATS = {
  val: ['Valor', 'STR', 'Each point adds damage to your strikes on bosses.'],
  wis: ['Wisdom', 'INT', 'Every 4 points add 1 second to answer in a boss fight.'],
  vit: ['Vitality', 'VIT', 'Every 8 points above 10 add 1 heart in boss fights.'],
  cun: ['Cunning', 'AGI', 'Every 6 points above 10 give 1 Insight: wipes out 2 wrong answers.']
};
const effets = () => { const b = typeof bonus === 'function' ? bonus() : { dmg: 0, temps: 0, coeur: 0, astuce: 0, crit: 0, bouclier: 0, soin: 0 }; return { dmg: Math.round((14 + (J.stats.val - 10) * 1.2) * (1 + b.dmg)), temps: 12 + Math.floor((J.stats.wis - 10) / 4) + b.temps, coeurs: 3 + Math.floor((J.stats.vit - 10) / 8) + b.coeur, astuces: Math.floor((J.stats.cun - 10) / 6) + b.astuce, crit: 0.1 + (J.stats.cun - 10) * 0.01 + b.crit, bouclier: b.bouclier, soin: b.soin }; };

function systeme(titre, corps) {
  toastEl.innerHTML = `<span class="sys-h">◆ SYSTEM</span><b>${titre}</b>${corps ? `<span>${corps}</span>` : ''}`;
  toastEl.classList.add('vu', 'sys');
  clearTimeout(toast.t); toast.t = setTimeout(() => toastEl.classList.remove('vu'), 4200);
}
const fileSys = []; let sysOcc = false;
function notif(t, c) { fileSys.push([t, c]); if (!sysOcc) defile(); }
function defile() { const n = fileSys.shift(); if (!n) { sysOcc = false; return; } sysOcc = true; systeme(...n); setTimeout(defile, 2600); }

function gainXP(n, raison) {
  if (!n) return;
  if (typeof bonus === 'function') { n = Math.round(n * (1 + bonus().xp + (J.boost > Date.now() ? .5 : 0))); marqueJour(); }
  const avant = niveau().L, rAvant = rang(avant).nom;
  J.xp += n; const apres = niveau().L;
  if (apres > avant) {
    const gain = ptsStat(apres) - ptsStat(avant); J.pts += gain; saveJ();
    if (typeof animNiveau === 'function') animNiveau(apres);
    notif(`Level up! Lv. ${apres}`, `+${gain} stat point${gain > 1 ? 's' : ''} to spend. You are getting stronger.`);
    if (rang(apres).nom !== rAvant) notif(`New rank: ${esc(rang(apres).nom)}`, esc(rang(apres).desc));
    if (grade(apres) !== grade(avant)) notif(`Hunter grade ${grade(apres)}`, 'You climbed one more letter.');
  } else saveJ();
  majHud(); if (typeof verifSucces === 'function') setTimeout(verifSucces, 0);
  if (raison) { const f = document.createElement('div'); f.className = 'xpflot'; f.textContent = `+${n} XP`; document.body.append(f); setTimeout(() => f.remove(), 1300); }
}

/* Quêtes du jour */
const jourN = () => { const d = new Date(); return Math.floor((d.getTime() - d.getTimezoneOffset() * 6e4) / 864e5); };
const QPOOL = [
  { id: 'bonnes', n: 15, txt: 'Answer {n} questions correctly' },
  { id: 'lecon', n: 1, txt: 'Clear {n} lesson (new or replayed)' },
  { id: 'histoire', n: 1, txt: 'Read {n} story' },
  { id: 'revue', n: 15, txt: 'Review {n} flashcards' },
  { id: 'boss', n: 1, txt: 'Clear {n} gate (boss fight)' },
  { id: 'qsj', n: 3, txt: 'Unmask {n} characters in Who am I?' },
  { id: 'combo', n: 5, txt: 'Land a {n}-hit combo on a boss' },
  { id: 'deux', n: 1, txt: 'Train in two mythologies today' },
  { id: 'echos', n: 1, txt: 'Play {n} round of Echoes' },
  { id: 'pack', n: 1, txt: 'Open {n} card pack' }
];
// Le premier jour, pas de quête impossible : une porte ouverte ou une leçon finie sont nécessaires
const queteOk = q => q.id === 'boss' ? Object.keys(J.gates).length > 0 || (D.jeu?.boss || []).some(b => bossOuvert(b)) : q.id === 'revue' ? Object.values(S.lecons).some(l => l.fini) : true;
// Où aller pour faire la quête
const LIEN_Q = { bonnes: 'revision', lecon: 'parcours', lecons: 'parcours', histoire: 'histoires', revue: 'revision', boss: 'jeux', gates: 'jeux', qsj: 'qui-suis-je', combo: 'tour', echos: 'echos', pack: 'cartes', packs: 'cartes' };
function ligneQ(id, txt, p, n, ok) {
  const suiv = D.lecons.find(l => !S.lecons[l.id]?.fini), m = id === 'deux' && AUTRES().find(x => !J.double?.m?.[x]);
  const h = suiv && /^(bonnes|lecons?)$/.test(id) ? 'lecon-' + suiv.id : LIEN_Q[id], c = `<span>${txt}</span><b>${p}/${n}</b>`;
  return `<li class="${ok ? 'ok' : ''}">${ok || !(h || m) ? c : m ? `<button data-vers="${m}" data-h="parcours">${c}</button>` : `<a href="#${esc(h)}">${c}</a>`}<i style="width:${p / n * 100}%"></i></li>`;
}
function quetes() {
  const j = jourN();
  if (J.daily?.jour === j) return J.daily;
  // Série : le dernier jour complet était hier = on continue ; avant-hier = quête de pénalité ; plus vieux = série perdue
  const ecart = J.last == null ? null : j - J.last;
  let penalite = false;
  if (ecart === 2 && J.streak > 0) { if (J.objets?.fil > 0) { J.objets.fil--; J.last = j - 1; setTimeout(() => notif(nomArtId('fil'), `It held: your ${J.streak}-day streak is safe.`), 1200); } else penalite = true; }
  else if (ecart != null && ecart > 2) J.streak = 0;
  let s = j * 9301 + 49297; const rnd = () => (s = (s * 9301 + 49297) % 233280) / 233280;
  const autres = QPOOL.slice(1).filter(queteOk).map(q => [rnd(), q]).sort((a, b) => a[0] - b[0]).map(x => x[1]).slice(0, 3);
  const lv = niveau().L, mult = lv >= 40 ? 2 : lv >= 20 ? 1.5 : 1;
  J.daily = { jour: j, bonus: false, penalite: penalite ? { fait: false, serie: J.streak } : null,
    q: [QPOOL[0], ...autres].map(q => ({ id: q.id, txt: q.txt, n: ['lecon', 'boss', 'histoire', 'deux', 'echos', 'pack'].includes(q.id) ? q.n : Math.round(q.n * mult), p: 0 })) };
  saveJ(); return J.daily;
}
// Ce qui a été fait aujourd'hui, par mythologie (page du jour).
const faitJour = () => { S.fait ??= {}; const n = jourN(); Object.keys(S.fait).forEach(k => { if (+k < n - 2) delete S.fait[k]; }); return S.fait[n] ??= {}; };
function evt(id, k = 1) {
  const fj = faitJour(); fj[id] = (fj[id] || 0) + 1; save();
  const d = quetes(); let chg = false;
  d.q.forEach(q => { if (q.id === id && q.p < q.n) { q.p = id === 'combo' ? Math.max(q.p, k) : Math.min(q.n, q.p + k); chg = true; if (q.p >= q.n) { J.total.quetes++; notif('Quest complete', esc(q.txt.replace('{n}', q.n)) + ' · +40 XP'); gainXP(40); gagnerMonnaie(15, true); } } });
  if (id === 'sansdegat' && d.penalite && !d.penalite.fait) { d.penalite.fait = true; chg = true; notif('Penalty quest cleared', 'Your streak is saved.'); if (d.bonus) { J.streak += d.penalite.serie || 0; J.best = Math.max(J.best, J.streak); } else J.last = jourN() - 1; }
  if (!d.bonus && d.q.every(q => q.p >= q.n)) {
    d.bonus = true; chg = true; const pf = J.parf ??= {}; pf[jourN()] = 1; Object.keys(pf).forEach(k => { if (k < jourN() - 60) delete pf[k]; });
    if (J.last !== jourN()) { J.streak = (J.last === jourN() - 1 ? J.streak : 0) + 1; J.best = Math.max(J.best, J.streak); J.last = jourN(); }
    J.pts += 1; notif('Daily quests: all clear!', `+100 XP · +1 stat point · Streak: ${J.streak} day${J.streak > 1 ? 's' : ''}`); gainXP(100); gagnerMonnaie(50, true); evtSem('jours');
  }
  if (chg) { saveJ(); majHud(); const p = document.getElementById('panQ'); if (p) p.outerHTML = panneauQuetes(); }
}
function panneauQuetes() {
  const d = quetes();
  return `<section class="syswin" id="panQ"><p class="sys-h">◆ SYSTEM · DAILY QUESTS</p>
  <ul class="qlist">${d.q.map(q => ligneQ(q.id, esc(q.txt.replace('{n}', q.n)), q.p, q.n, q.p >= q.n)).join('')}</ul>
  ${d.penalite ? `<p class="penal ${d.penalite.fait ? 'ok' : ''}">⚠ PENALTY QUEST: you missed a day. Clear a gate without losing a single heart to save your ${J.streak}-day streak.${d.penalite.fait ? ' · CLEARED' : ''}</p>` : ''}
  <p class="sys-pied">${d.bonus ? 'All clear. Come back tomorrow for new quests.' : 'Clear all four: +100 XP, +1 stat point, and your streak grows.'} · Streak 🔥 ${J.streak}</p>${lienQuetes()}</section>`;
}

/* HUD dans l'en-tête */
// Explication des lettres
function vGrades() {
  const { L } = niveau(), g = grade(L), ord = [...GRADES].reverse(), pr = ord.find(([n]) => n > L);
  return `<button class="cx-x" data-grades-x aria-label="Close">✕</button><h2>Hunter grade ${g}</h2><p>The letter shows how far you have come. It grows with your level, from Z up to A, then S, SS and SSS.${pr ? ` Next: <b>${pr[1]}</b> at level <b>${pr[0]}</b>.` : ''}</p>
    <ol class="echelle">${ord.map(([n, l]) => `<li class="${L >= n ? 'ok' : ''} ${l === g ? 'ici' : ''}"><span class="g g-${teinteG(l)}">${l}</span><small>Lv.${n}</small></li>`).join('')}<li class="${g === 'EX' ? 'ok ici' : ''}"><span class="g g-S">?</span><small>???</small></li></ol>
    <p class="meta">Below it you see one rank per mythology. They rise with the same level, each with the names of its own world.</p>`;
}
document.addEventListener('click', e => {
  const d = document.getElementById('gradesD'); if (!d) return;
  if (e.target.closest('[data-grades]')) { d.innerHTML = vGrades(); d.showModal(); d.querySelector('.ici')?.scrollIntoView({ block: 'nearest' }); }
  else if (e.target === d || e.target.closest('[data-grades-x]')) d.close();
});

/* ---------- Leçon en étapes ---------- */
/* Qui est qui : les personnages d'une leçon, rangés par famille */
const NOMS_GR = { Other: 'Others', Primordial: 'Primordials', Hero: 'Heroes', Mortal: 'Mortals', Ennead: 'The Ennead', Aesir: 'Aesir', Vanir: 'Vanir', Dwarf: 'Dwarves', Yokai: 'Yokai', 'Animal kami': 'Animal kami', 'Force of nature': 'Forces of nature', 'Spirit of the dead': 'Spirits of the dead', 'Noble child': 'Noble children', 'Family of the sun': 'Family of the sun', 'Family of the sea': 'Family of the sea', 'God of luck': 'Gods of luck', 'Being of the sky': 'Beings of the sky', 'Ruler or warrior': 'Rulers and warriors' };
const nomGr = x => NOMS_GR[x] || x + 's';
function quiEstQui(l) {
  const gr = new Map();
  (l.personnages || []).map(P).filter(Boolean).slice(0, 9).forEach(p => gr.set(p.groupe, [...(gr.get(p.groupe) || []), p]));
  return [...gr].map(([g, ps]) => `<section class="qui"><h3>${esc(nomGr(g))}</h3>${D.jeu.familles?.[g] ? `<p class="fam">${esc(D.jeu.familles[g])}</p>` : ''}<ul>${ps.map(p => `<li>${avatar(p.id)}<span><b>${esc(p.nom)}</b><small>${esc(p.role)}</small></span></li>`).join('')}</ul></section>`).join('');
}
function etapes(l) {
  const cartes = [{ t: 'intro' }];
  if (l.avant) cartes.push({ t: 'avant' });
  if (l.personnages?.length > 1) cartes.push({ t: 'qui' });
  const paras = [];
  (l.sections || []).forEach((s, k) => String(s.texte || '').split(/\n\s*\n/).filter(p => p.trim()).forEach((p, i) => paras.push({ t: 'texte', k: k + 1, h: i === 0 ? s.titre : '', p, video: k === 0 && i === 0 })));
  // Une question vient toujours après la section (q.s) qui donne sa réponse.
  const der = (l.sections || []).length, fin = q => Math.min(Math.max(q.s ?? der, 1), der), qs = tirage(l);
  paras.forEach((c, i) => { cartes.push(c); if (paras[i + 1]?.k !== c.k) qs.filter(q => fin(q) === c.k).forEach(q => cartes.push({ t: 'q', q })); });
  cartes.push(...exosLecon(l));
  if (l.a_retenir?.length) cartes.push({ t: 'retenir' });
  cartes.push({ t: 'fin' });
  return cartes;
}
let LE = null;
function vLeconJeu(id) {
  const l = L(id); if (!l) return v404();
  LE = { l, c: etapes(l), i: 0, bons: 0, total: nQ(l), rep: false };
  return `<div class="jeu-l"><div class="jl-top"><a class="retour" href="#parcours" aria-label="Quit the lesson">✕</a><div class="barre jl-bar"><i id="jlBar"></i></div><span class="meta" id="jlN"></span></div><div id="carteL" class="carteL"></div></div>`;
}
function carteLecon() {
  const el = document.getElementById('carteL'); if (!el || !LE) return;
  const { l, c, i } = LE, k = c[i];
  document.getElementById('jlBar').style.width = (i / (c.length - 1) * 100) + '%';
  document.getElementById('jlN').textContent = `${i + 1}/${c.length}`;
  const suite = (txt = 'Continue') => `<button class="btn suiv" id="jlSuiv">${txt}</button>`;
  let h = '';
  if (k.t === 'intro') h = `${figure('lecon:' + l.id, 'hero')}<p class="meta">${esc(D.jeu.chapitres?.[l.chapitre] || '')} · Lesson ${D.lecons.indexOf(l) + 1}</p><h1>${esc(l.titre)}</h1><p class="accroche">${esc(l.accroche)}</p><p class="meta">${c.length - 2} cards · ${LE.total} questions · up to ${60 + LE.total * 5} XP</p>${suite('Start')}<p><a class="meta" href="#article-${esc(l.id)}">Prefer to read it as an article?</a></p>`;
  else if (k.t === 'avant') h = `<p class="sur">Before you start</p><div class="para">${fmt(l.avant)}</div>${suite()}`;
  else if (k.t === 'qui') h = `<p class="sur">Who is who</p>${quiEstQui(l)}${suite()}`;
  else if (k.t === 'texte') h = `${k.h ? `<p class="sur">${esc(k.h)}</p>` : ''}<div class="para">${fmt(k.p)}</div>${k.h ? figure(`lecon2:${l.id}:${k.k - 1}`, 'passage') : ''}${k.video ? videos('lecon:' + l.id) : ''}${suite()}`;
  else if (k.t === 'q') { LE.ord = shuffle(k.q.choix.map((_, j) => j)); h = `<p class="sur">Question</p><p class="q">${inl(k.q.q)}</p><div class="choix">${LE.ord.map(j => `<button data-k="${j}">${esc(k.q.choix[j])}</button>`).join('')}</div><div id="jlExp"></div>`; }
  else if (k.t === 'retenir') h = `<p class="sur">Key points</p><ul class="retenir">${l.a_retenir.map(x => `<li>${inl(x)}</li>`).join('')}</ul>${suite()}`;
  else if (k.t === 'fin') {
    const ok = LE.bons >= Math.ceil(LE.total * 0.75), st = S.lecons[l.id] || {}, premiere = ok && !st.fini;
    st.score = Math.max(st.score || 0, LE.bons); if (ok) st.fini = true; S.lecons[l.id] = st; save();
    const xp = ok ? (premiere ? 60 : 20) : 10; gainXP(xp); if (ok) { evt('lecon'); evtSem('lecons'); gagnerMonnaie(premiere ? 15 : 4, true); } verifRunes();
    const next = D.lecons[D.lecons.indexOf(l) + 1];
    h = `<div class="fin-l ${ok ? 'gagne' : ''}"><p class="sys-h">◆ SYSTEM</p><h1>${ok ? 'Lesson cleared' : 'Not cleared yet'}</h1><p class="score">${LE.bons}/${LE.total}</p><p>+${xp} XP${ok ? '' : ` · You need ${Math.ceil(LE.total * 0.75)} correct answers to clear it.`}</p>
      <div class="suite">${ok ? (next ? `<a class="btn" href="#lecon-${esc(next.id)}">Next: ${esc(next.titre)}</a>` : '<a class="btn" href="#parcours">Back to the path</a>') : `<button class="btn" id="jlRejouer">Try again</button>`}${ok && !next ? '' : '<a class="btn sec" href="#parcours">Path</a>'}</div></div>
      ${l.personnages?.length ? `<h3>Characters</h3><div class="chips">${l.personnages.map(chipP).join('')}</div>` : ''}
      ${l.histoires?.length ? `<h2>Side stories</h2><div class="grille">${l.histoires.map(H).filter(Boolean).map(carteH).join('')}</div>` : ''}
      ${fiction(l)}${surCarte('l', l.id)}${plusLoin('lecon:' + l.id, 'Links and texts')}`;
  }
  else if (k.t === 'exo') h = `<p class="sur">${TITRE_EXO[k.k]}</p><div class="ex-c"></div><div id="jlExp"></div>`;
  el.innerHTML = `<div class="carte-in">${h}</div>`; el.scrollTop = 0; window.scrollTo(0, 0);
  if (k.t === 'exo') EXO[k.k](el.querySelector('.ex-c'), k.v, (ok, expl) => { gainExo(ok); document.getElementById('jlExp').innerHTML = `<p class="expl">${ok ? 'Correct! ' : 'Not quite. '}${expl}</p>${suite()}`; });
  el.onclick = e => {
    if (e.target.id === 'jlSuiv') { LE.i++; return carteLecon(); }
    if (e.target.id === 'jlRejouer') { location.hash = ''; location.hash = '#lecon-' + l.id; return; }
    const b = e.target.closest('.choix button'); if (!b || k.t !== 'q' || b.disabled) return;
    const bon = +b.dataset.k === k.q.bonne; noteRep(k.q, bon);
    el.querySelectorAll('.choix button').forEach(x => { x.disabled = true; if (+x.dataset.k === k.q.bonne) x.classList.add('bon'); });
    if (bon) { LE.bons++; J.total.bonnes++; gainXP(5, 1); evt('bonnes'); } else b.classList.add('faux');
    document.getElementById('jlExp').innerHTML = `<p class="expl">${bon ? 'Correct! ' : 'Not quite. '}${inl(k.q.explication || '')}</p>${suite()}`;
  };
}

/* ---------- Combats de boss (portails) ---------- */
const TIERS = ['E', 'D', 'C', 'B', 'A', 'S'];
const B = id => (D.jeu.boss || []).find(b => b.id === id);
const imgBoss = b => b.image || 'perso:' + b.perso;
/* Scènes de combat en pixel art : -f image fixe, -h boss touché */
const SCENES = new Set(['ox-head-and-horse-face', 'izanami', 'orochi', 'white-boar-of-ibuki', 'tenjin', 'sojobo', 'tomomori', 'shuten-doji', 'tamamo', 'endless-night', 'nue', 'giant-centipede', 'tsuchigumo', 'nurikabe', 'umibozu', 'namazu', 'skeleton-of-soma', 'mikaboshi', 'heavenly-dog', 'jewel-dragon', 'wani', 'eight-thunders', 'room-of-snakes', 'ningyo', 'serpent-of-the-ka', 'great-cat-of-heliopolis', 'gengen-wer', 'winged-snakes', 'sag-of-beni-hasan', 'long-necked-beasts', 'tutu-of-kellis', 'medjed', 'nehebkau', 'many-faced-serpent', 'apshait', 'eternal-devourer', 'demons-with-knives', 'gate-serpent-flame-face', 'sekhmet', 'set', 'maga', 'babi', 'ammit', 'undying-serpent', 'shezmu', 'apophis', 'nun', 'ymir', 'utgarda-loki', 'jormungand', 'fenrir', 'fafnir', 'glam', 'surt', 'nidhogg-reborn', 'kronos', 'python', 'hydra', 'polyphemus', 'sphinx', 'chimera', 'typhon', 'gigantes', 'skoll-hati', 'hyrrokkin', 'mokkurkalfi', 'hafgufa', 'grafvitnir-snakes', 'thjazi', 'lyngbakr', 'icelands-guardians', 'mara', 'garm', 'thrym', 'thora-serpent', 'lejre-beast', 'ladon', 'tityos', 'erinyes', 'otus-ephialtes', 'medusa', 'hundred-handers', 'thanatos', 'minotaur', 'talos', 'harpies', 'calydonian-boar', 'antaeus', 'trojan-sea-monster', 'laestrygonians', 'cerberus', 'scylla-charybdis', 'nidhogg']);
const scene = (id, v = '') => { if (!SCENES.has(id)) return ''; const n = id === 'nidhogg' ? 'nidhogg-reborn' : id; return v ? `<img class="scene-px" src="img/boss/${n}${v}.webp" width="768" height="400" alt="">` : vif(n, `img/boss/${n}-f.webp`, 'scene-px', 768, 400); };
const icoBoss = (b, op) => { const s = scene(b.id, '-f'); return s && `<span class="nd-px ${op ? '' : 'loin'}">${s}</span>${op ? '' : '<em>🔒</em>'}`; };
const cadreBoss = (id, sinon) => SCENES.has(id) ? `<div class="boss-img scene">${scene(id)}${scene(id, '-h')}</div>` : `<div class="boss-img">${sinon}</div>`;
function bossOuvert(b) {
  if ((J.gates[MYTHO + ':' + b.id] ?? -1) >= 0) return true; // déjà battu : reste ouvert même si un chapitre est ajouté
  if (b.secret) return (J.gates[MYTHO + ':' + FINAL()?.id] ?? -1) >= 4;
  return b.chapitre ? D.lecons.filter(l => l.chapitre === b.chapitre).every(l => S.lecons[l.id]?.fini) : (D.jeu.boss || []).filter(x => x.chapitre).every(x => (J.gates[MYTHO + ':' + x.id] ?? -1) >= 0);
}
const pouvoir = b => S.prestige > 0 ? PG().pouvoirs?.[b.id] : null;
const chrono = ms => `${Math.floor(ms / 60000)}:${String(Math.floor(ms / 1000) % 60).padStart(2, '0')}`;
function vGate(id) {
  const b = B(id); if (!b) return v404();
  const max = J.gates[MYTHO + ':' + b.id] ?? -1, ouvert = bossOuvert(b), pw = pouvoir(b);
  const cond = b.secret ? `Defeat ${esc(FINAL()?.nom || 'the final boss')} at rank A or higher.` : b.chapitre ? `Clear every lesson of chapter ${b.chapitre} (${esc(D.jeu.chapitres?.[b.chapitre] || '')}).` : `Defeat the ${(D.jeu.boss || []).filter(x => x.chapitre).length} chapter bosses first.`;
  return `<a class="retour" href="#jeux">← Gates</a><section class="gate-in">${SCENES.has(b.id) ? `<div class="boss-img scene">${scene(b.id)}</div>` : figure(imgBoss(b), 'hero')}<p class="sur">${b.secret ? 'Secret gate · ' : ''}${esc(b.sous)}${S.prestige ? ` · New Game+ ${S.prestige}` : ''}</p><h1>${esc(b.nom)}</h1><p class="cri">“${esc(b.cri)}”</p>
  ${b.secret && b.intro ? `<p>${esc(b.intro)}</p><p class="meta">${esc(b.source || '')}</p>` : ''}
  ${pw ? `<p class="eveil">⚡ Awakened power: <b>${esc(pw.nom)}</b>. ${esc(pw.desc)}</p>` : ''}
  ${ouvert ? `<p>Pick the gate rank. Higher ranks: more HP, less time, more XP. Clearing a rank opens the next.</p>
  <div class="tiers">${TIERS.map((t, k) => { const rec = S.records[b.id + ':' + k]; return `<button class="tier g-${t}" data-tier="${k}" ${k > max + 1 ? 'disabled' : ''}><b>${t}</b><small>${k <= max ? `Cleared · ${20 * (k + 1)} XP` : k === max + 1 ? `${bossHP(k, b)} HP · ${80 * (k + 1)} XP` : 'Locked'}</small>${rec ? `<small class="rec">⏱ ${chrono(rec)}</small>` : ''}</button>`; }).join('')}</div>
  <p class="meta">Your power: ${effets().dmg} dmg · ${effets().temps}s · ${effets().coeurs} hearts · ${effets().astuces} Insight. Raise it in the <a href="#statut">Status window</a>, the <a href="#talents">talent tree</a> and your <a href="#cartes">battle deck</a>.</p>${sacHTML()}` : `<p class="verrou">🔒 Gate sealed. ${cond}</p>`}</section><div id="combat"></div>${SCENES.has(b.id) && figure(imgBoss(b)) ? `<section class="gate-art"><h2>In art</h2>${figure(imgBoss(b))}</section>` : ''}`;
}
const bossHP = (t, b) => Math.round(100 * (1 + 0.7 * t) * (b?.secret ? 1.5 : 1) * (1 + 0.5 * S.prestige));
function combat(b, t, modif) {
  let pool = D.lecons.filter(l => !b.chapitre || l.chapitre === b.chapitre).flatMap(l => l.quiz || []);
  if (S.prestige > 0) { const m = questionsMaitre(); pool = pool.concat(shuffle(m).slice(0, Math.round(pool.length * 0.4))); }
  const e = effets(), pw = pouvoir(b), fort = modif?.id === 'eveil' ? 2 : 1;
  const hpMax = bossHP(t, b) * (modif?.id === 'brut' ? 2 : 1);
  const tBase = Math.max(6, e.temps - t) * (modif?.id === 'temps' ? 0.5 : 1);
  const coeurs = modif?.id === 'coeur1' ? 1 : e.coeurs;
  const ob = consommer(); e.dmg = Math.round(e.dmg * (1 + ob.dmg));
  const C = { hp: hpMax, coeurs: coeurs + ob.coeur, max: coeurs + ob.coeur, astuces: (modif?.id === 'brut' ? 0 : e.astuces) + ob.astuce, bouclier: (e.bouclier ? 1 : 0) + ob.bouclier, combo: 0, bestCombo: 0, file: shuffle(pool), n: 0, perdu: 0, fautes: 0, coups: 0, fini: false, timer: null, debut: Date.now() };
  const zone = document.getElementById('combat'); document.querySelector('.gate-in').classList.add('masque');
  const parti = () => { if (document.body.contains(zone)) return false; C.fini = true; clearTimeout(C.timer); return true; }; // page quittée en plein combat
  const tour = () => {
    if (C.fini || parti()) return;
    if (!C.file.length) C.file = shuffle(pool);
    const q = C.file.pop(), ord = shuffle(q.choix.map((_, j) => j)); C.n++;
    let temps = tBase;
    if (pw?.type === 'rage' && C.hp < hpMax / 2) temps = Math.max(4, temps - 3 * fort);
    if (pw?.type === 'malediction' && C.n % (fort > 1 ? 2 : 4) === 0) temps = Math.max(4, temps / 2);
    zone.innerHTML = `<div class="arene"><div class="boss-hp"><span>${esc(b.nom)} · Rank ${TIERS[t]}${pw ? ' · ⚡' : ''}</span><div class="hp"><i style="width:${Math.max(0, C.hp) / hpMax * 100}%"></i></div><small>${Math.max(0, C.hp)}/${hpMax}</small></div>
      ${cadreBoss(b.id, thumb(imgBoss(b)))}
      <div class="joueur"><span class="coeurs">${'❤'.repeat(Math.max(0, C.coeurs))}<s>${'❤'.repeat(Math.max(0, C.max - C.coeurs))}</s></span>${C.bouclier ? '<span class="combo">🛡</span>' : ''}${C.combo > 1 ? `<span class="combo">Combo ×${C.combo}</span>` : ''}<span class="chrono"><i id="chr"></i></span></div>
      <p class="q">${inl(q.q)}</p><div class="choix">${ord.map(j => `<button data-k="${j}">${esc(q.choix[j])}</button>`).join('')}</div>
      ${C.astuces ? `<button class="btn sec astuce" id="ast">Insight (${C.astuces})</button>` : ''}<div id="cbMsg"></div></div>`;
    const chr = document.getElementById('chr'); chr.style.transition = 'none'; chr.style.width = '100%';
    requestAnimationFrame(() => requestAnimationFrame(() => { chr.style.transition = `width ${temps}s linear`; chr.style.width = '0%'; }));
    clearTimeout(C.timer); C.timer = setTimeout(() => repond(null), temps * 1000);
    if (pw?.type === 'illusion') setTimeout(() => { const box = zone.querySelector('.choix'); if (box && zone.dataset.lock !== '1') { [...box.children].sort(() => Math.random() - .5).forEach(x => box.append(x)); box.classList.add('illusion'); } }, 1500 / fort);
    zone.onclick = ev => {
      if (ev.target.id === 'ast' && C.astuces) { C.astuces--; let n = 0; zone.querySelectorAll('.choix button').forEach(x => { if (+x.dataset.k !== q.bonne && n < 2 && !x.disabled) { x.disabled = true; x.classList.add('efface'); n++; } }); ev.target.remove(); return; }
      const bt = ev.target.closest('.choix button'); if (bt && !bt.disabled) repond(+bt.dataset.k, bt);
    };
    function repond(k, bt) {
      if (parti() || zone.dataset.lock === '1') return; zone.dataset.lock = '1'; clearTimeout(C.timer);
      zone.querySelectorAll('.choix button').forEach(x => { x.disabled = true; if (+x.dataset.k === q.bonne) x.classList.add('bon'); });
      const msg = document.getElementById('cbMsg'); noteRep(q, k === q.bonne);
      if (k === q.bonne) {
        C.combo++; C.fautes = 0; C.coups++; C.bestCombo = Math.max(C.bestCombo, C.combo); J.total.bonnes++; evt('bonnes'); evt('combo', C.combo);
        const crit = Math.random() < e.crit;
        let dmg = Math.round(e.dmg * Math.min(2.5, 1 + 0.25 * (C.combo - 1)) * (crit ? 2 : 1));
        if (pw?.type === 'armure' && C.coups <= 3 * fort) dmg = Math.round(dmg / 2);
        C.hp -= dmg; son(crit ? 'crit' : 'hit');
        let soin = '';
        if (e.soin && C.combo % 5 === 0 && C.coeurs < C.max) { C.coeurs++; soin = ' · +1 ❤'; }
        msg.innerHTML = `<p class="coup">${crit ? 'CRITICAL! ' : ''}−${dmg} HP${pw?.type === 'armure' && C.coups <= 3 * fort ? ' (armour)' : ''}${soin}</p>`;
        zone.querySelector('.boss-img').classList.add('touche');
      } else {
        if (bt) bt.classList.add('faux'); C.combo = 0; C.fautes++; son('faux');
        let txt = '';
        if (C.bouclier) { C.bouclier--; txt = '🛡 Shield absorbs the blow.'; } else { C.coeurs--; C.perdu++; txt = '−1 ❤'; }
        if (pw?.type === 'regen' && C.fautes >= 2) { const h = Math.round(hpMax * 0.15 * fort); C.hp = Math.min(hpMax, C.hp + h); C.fautes = 0; txt += ` · ${esc(b.nom)} regrows +${h} HP`; }
        msg.innerHTML = `<p class="aie">${k === null ? 'Too slow!' : 'Wrong!'} ${txt} · ${inl(q.explication || '')}</p>`; zone.querySelector('.arene').classList.add('secousse'); zone.querySelector('.boss-img').classList.add('attaque');
      }
      const t0 = Date.now();
      apresRep(k === q.bonne, msg, 900, () => { if (parti()) return; if (k !== q.bonne) C.debut += Date.now() - t0; zone.dataset.lock = '0'; // lire l'explication ne compte pas dans le temps
        if (C.hp <= 0) return fin(true); if (C.coeurs <= 0) return fin(false); tour(); });
    }
  };
  const fin = gagne => {
    C.fini = true; clearTimeout(C.timer); finBoss();
    const cle = MYTHO + ':' + b.id, avant = J.gates[cle] ?? -1, duree = Date.now() - C.debut; let gain = 15, extra = '', mon = 5;
    if (!gagne) son('defaite');
    if (gagne) {
      const deja = modif ? S.defi?.jour === jourN() : t <= avant; // déjà gagné : un quart de l'XP
      gain = 80 * (t + 1) * (deja ? .25 : 1); if (deja) extra += '<p class="meta">Already cleared: a quarter of the XP.</p>'; mon = 25 * (t + 1); J.total.boss++;
      if (!modif) {
        if (t > avant) J.gates[cle] = t; (J.dernierBoss ??= {})[MYTHO] = b.id;
        const rk = b.id + ':' + t; if (!S.records[rk] || duree < S.records[rk]) { if (S.records[rk]) extra += `<p>⏱ New record: <b>${chrono(duree)}</b> (was ${chrono(S.records[rk])})</p>`; S.records[rk] = duree; }
      }
      if (!J.titres.includes(b.titre)) { J.titres.push(b.titre); if (!J.titre) J.titre = b.titre; extra += `<p>New title unlocked: <b>“${esc(b.titre)}”</b></p>`; notif('Title acquired', `“${esc(b.titre)}”`); }
      if (t === 5) { const tt = b.titre + ' · S-Rank'; if (!J.titres.includes(tt)) { J.titres.push(tt); extra += `<p>Title unlocked: <b>“${esc(tt)}”</b></p>`; } }
      if (S.prestige > 0) (PG().reliques || []).filter(r => r.boss === b.id && r.tier <= t && !S.reliques.includes(r.id)).forEach(r => { S.reliques.push(r.id); son('carte', 4); extra += `<div class="drop">${pixelSVG(r.pixel)}<p>Relic found: <b>${esc(r.nom)}</b></p></div>`; notif('Relic found', esc(r.nom)); });
      if (!b.chapitre && !b.secret) { S.ragnarok = Math.max(S.ragnarok, 16); }
      if (b.secret && !S.fin) { S.fin = true; J.fins[MYTHO] = true; const tu = PG().fin?.titre_ultime; if (tu && !J.titres.includes(tu)) { J.titres.push(tu); J.titre = tu; } extra += `<p><a class="btn" href="#fin">Read the true ending</a></p>`; }
      if (modif && S.defi?.jour !== jourN()) { S.defi = { jour: jourN(), gagne: true }; mon += 250; S.tcg.bonusPack = (S.tcg.bonusPack || 0) + 1; gain += 150; extra += `<p>Daily challenge won: a free card pack is waiting in the <a href="#boutique">shop</a>.</p>`; }
      save(); evt('boss'); evtSem('gates'); if (C.perdu === 0) { evt('sansdegat'); J.stat2.flawless++; }
    }
    saveJ(); gainXP(gain); const mg = gagnerMonnaie(mon, true); verifRunes(); verifSucces();
    zone.innerHTML = `<div class="fin-l ${gagne ? 'gagne' : ''}"><p class="sys-h">◆ SYSTEM</p><h1>${gagne ? 'Gate cleared' : 'You fell'}</h1>
      <p>${gagne ? `${esc(b.nom)} is defeated at rank ${TIERS[t]} in ${chrono(duree)}.` : `${esc(b.nom)} still stands with ${C.hp} HP.`} Best combo ×${C.bestCombo}. +${gain} XP · +${mg} ${jMon()}</p>${extra}
      <div class="suite"><button class="btn" id="encoreB">${modif ? 'Fight again' : gagne && t < 5 ? `Try rank ${TIERS[t + 1]}` : 'Fight again'}</button><a class="btn sec" href="#statut">Status</a></div></div>`;
    const encore = () => combat(b, !modif && gagne && t < 5 ? t + 1 : t, modif);
    zone.querySelector('#encoreB').onclick = encore;
    if (gagne) triomphe({ nom: b.nom, sous: `Gate cleared · Rank ${TIERS[t]}`, img: scene(b.id, '-h') || thumb(imgBoss(b)), butin: [[gain, 'XP'], [mg, MON().nom || 'coins'], ['×' + C.bestCombo, 'Best combo'], [chrono(duree), 'Time']], extra, boutons: `<button class="btn" data-tri="encore">${modif ? 'Fight again' : t < 5 ? `Try rank ${TIERS[t + 1]}` : 'Fight again'}</button><button class="btn sec" data-tri="">Continue</button>`, apres: a => { if (a) encore(); } });
  };
  entreeBoss(b.nom, `Gate · Rank ${TIERS[t]}`, scene(b.id) || thumb(imgBoss(b)), () => { if (document.body.contains(zone) && !C.fini) { C.debut = Date.now(); tour(); } });
}

/* ---------- Vues ---------- */
let CHAPITRES = {};
function vParcours() {
  const chap = [...new Set(D.lecons.map(l => l.chapitre))];
  let ouvert = true, n = 0;
  const noeud = (cls, href, ico, titre, sous, k) => `<li class="nd ${cls}" style="--x:${Math.round(Math.sin(k * 0.9) * 34)}%"><a ${href ? `href="${href}"` : 'aria-disabled="true"'} class="nd-b">${ico}</a><div class="nd-t"><b>${titre}</b><small>${sous}</small></div></li>`;
  return `<h1>The path</h1><p class="intro">Clear each lesson to open the next. ${CHANTIER() ? `Under construction: ${D.lecons.length} of ${CHANTIER().total} lessons written.` : 'A guardian waits at the end of every chapter.'}</p>` +
    chap.map(c => {
      const ls = D.lecons.filter(l => l.chapitre === c), b = (D.jeu.boss || []).find(x => x.chapitre === c);
      const items = ls.map(l => {
        const i = D.lecons.indexOf(l), fini = S.lecons[l.id]?.fini, etat = fini ? 'fait' : ouvert ? 'courant' : 'ferme';
        if (!fini) ouvert = false;
        return noeud(etat, etat === 'ferme' ? '' : '#lecon-' + l.id, etat === 'ferme' ? '🔒' : esc(D.runes[i % (D.runes.length || 1)]?.rune || '•'), esc(l.titre), etat === 'fait' ? `Cleared · ${S.lecons[l.id].score}/${nQ(l)}` : etat === 'courant' ? 'Start here' : 'Locked', n++);
      });
      if (b) { const max = J.gates[MYTHO + ':' + b.id] ?? -1, op = bossOuvert(b); items.push(noeud('boss ' + (max >= 0 ? 'fait' : op ? 'courant' : 'ferme'), '#gate-' + b.id, icoBoss(b, op) || (op ? '☠' : '🔒'), 'Boss: ' + esc(b.nom), max >= 0 ? `Cleared up to rank ${TIERS[max]}` : op ? 'Gate open' : 'Gate sealed', n++)); }
      const nf = ls.filter(l => S.lecons[l.id]?.fini).length, tout = nf === ls.length && (!b || (J.gates[MYTHO + ':' + b.id] ?? -1) >= 0), ici = !tout && items.some(x => x.includes('courant'));
      return `<details class="chapitre ${tout ? 'fini' : ''}" ${ici ? 'open' : ''}><summary><h2>${esc(CHAPITRES[c] || 'Chapter ' + c)}</h2><small>${tout ? '✓ Cleared' : `${nf}/${ls.length} lessons`}</small></summary><ol class="qmap">${items.join('')}</ol></details>`;
    }).join('') + (() => { const f = FINAL(); if (!f) return ''; const max = J.gates[MYTHO + ':' + f.id] ?? -1, op = bossOuvert(f); return `<section class="chapitre"><h2 class="orn">Final gate</h2><ol class="qmap">${noeud('boss final ' + (max >= 0 ? 'fait' : op ? 'courant' : 'ferme'), '#gate-' + f.id, icoBoss(f, op) || (op ? '🔥' : '🔒'), 'Final gate: ' + esc(f.nom), max >= 0 ? `Cleared up to rank ${TIERS[max]}` : op ? 'The end of the world awaits' : 'Defeat every chapter boss first', n)}${(() => { const sb = (D.jeu.boss || []).find(x => x.secret); if (!sb) return ''; const m2 = J.gates[MYTHO + ':' + sb.id] ?? -1, o2 = bossOuvert(sb); return noeud('boss final secret ' + (m2 >= 0 ? 'fait' : o2 ? 'courant' : 'ferme'), o2 || m2 >= 0 ? '#gate-' + sb.id : '', o2 || m2 >= 0 ? icoBoss(sb, true) || '✦' : '?', o2 || m2 >= 0 ? 'Secret gate: ' + esc(sb.nom) : '???', m2 >= 0 ? 'True ending reached' : o2 ? 'Something stirs beyond the end' : 'Clear the final gate at rank A', n + 1); })()}</ol></section>`; })();
}

function vLecon(id) {
  const l = L(id); if (!l) return v404();
  const i = D.lecons.indexOf(l), prev = D.lecons[i - 1], next = D.lecons[i + 1];
  const secs = l.sections || [];
  return `<article class="lecture">
    ${banniere('lecon:' + l.id, `<a class="retour" href="#lecon-${esc(l.id)}">← Back to the cards</a>
    <p class="meta">${esc(CHAPITRES[l.chapitre] || '')} · lesson ${i + 1} of ${D.lecons.length} · ${esc(l.duree || 5)} min</p>
    <h1>${esc(l.titre)}</h1><p class="accroche">${esc(l.accroche)}</p>`)}
    ${l.avant ? `<div class="encadre"><h3>Before you start</h3>${fmt(l.avant)}</div>` : ''}${l.personnages?.length > 1 ? `<details class="encadre"><summary><b>Who is who</b></summary>${quiEstQui(l)}</details>` : ''}
    ${secs.map((s, k) => `<section><h2>${esc(s.titre)}</h2>${fmt(s.texte)}${figure(`lecon2:${l.id}:${k}`, 'passage')}</section>${k === 0 ? videos('lecon:' + l.id) : ''}`).join('')}
    ${l.a_retenir?.length ? `<div class="encadre"><h3>Key points</h3><ul>${l.a_retenir.map(x => `<li>${inl(x)}</li>`).join('')}</ul></div>` : ''}
    ${l.personnages?.length ? `<h3>Characters</h3><div class="chips">${l.personnages.map(chipP).join('')}</div>` : ''}
    ${l.histoires?.length ? `<h2>Related stories</h2><div class="grille">${l.histoires.map(H).filter(Boolean).map(carteH).join('')}</div>` : ''}
    ${fiction(l)}
    ${surCarte('l', l.id)}${plusLoin('lecon:' + l.id, 'Links and texts')}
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
    noteRep(q, k === q.bonne);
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
  return `<h1>Side stories</h1><p>${esc(T('histoiresIntro'))}</p>${choixRecit()}
  <input type="search" id="cherche" placeholder="Search a story or a character" aria-label="Search stories" value="${esc(FH.t)}">
  <div class="filtres" id="filtreH" style="margin-top:12px"></div><p class="meta" id="nbH" role="status"></p>
  <div class="recits" id="listeH"></div>`;
}
const FH = { t: '', f: '' }; // filtre des récits, gardé quand on revient à la liste
function listeH() {
  const t = FH.t.toLowerCase().trim(), nq = h => (h.quiz || []).length, F = [['', 'All', () => true], ['lire', 'To read', h => !S.histoires[h.id]], ['quiz', 'Questions left', h => S.histoires[h.id] && nq(h) && (S.hq?.[h.id] || 0) < nq(h)], ['lu', 'Read', h => S.histoires[h.id]]];
  const l = D.histoires.filter(F.find(x => x[0] === FH.f)[2]).filter(x => !t || (x.titre + ' ' + x.accroche + ' ' + (x.personnages || []).map(id => P(id)?.nom || '').join(' ')).toLowerCase().includes(t));
  document.getElementById('filtreH').innerHTML = F.map(([k, n, f]) => `<button class="chip simple ${FH.f === k ? 'on' : ''}" aria-pressed="${FH.f === k}" data-fh="${k}">${n} <small>${D.histoires.filter(f).length}</small></button>`).join('');
  document.getElementById('nbH').textContent = l.length ? '' : FH.f === 'lire' && !t ? 'You have read every story.' : 'No story here.';
  document.getElementById('listeH').innerHTML = l.map(carteH).join('');
}
/* Deux versions d'un récit : complète (par défaut) ou courte. Le choix est gardé pour tous les récits. */
J.recit ??= 'long';
const recitLong = id => J.recit === 'long' ? D.longs?.[id] : null;
const choixRecit = id => `<div class="recit-v" role="group" aria-label="Length of the stories">${[['court', 'Short', 'the essentials, 2 min'], ['long', 'Full', 'every detail, the versions, harder questions']].map(([k, n, d]) => `<button data-recit="${k}" class="${J.recit === k ? 'on' : ''}" aria-pressed="${J.recit === k}"><b>${n}</b><small>${d}</small></button>`).join('')}</div>${id && J.recit === 'long' && !D.longs?.[id] ? '<p class="meta">The full version of this story is still being written. Here is the short one.</p>' : ''}`;
app.addEventListener('click', e => { const b = e.target.closest('[data-recit]'); if (!b || b.dataset.recit === J.recit) return; J.recit = b.dataset.recit; saveJ(); const y = scrollY; route(); scrollTo(0, y); });
function vHistoire(id) {
  const h = H(id); if (!h) return v404();
  const i = D.histoires.indexOf(h), next = D.histoires[(i + 1) % D.histoires.length];
  const g = recitLong(h.id);
  return `<article class="lecture">${banniere('histoire:' + h.id, `<a class="retour" href="#histoires">← Stories</a>
    <p class="meta">Story · ${esc(g ? g.t : h.temps || 2)} min read</p>
    <h1>${esc(h.titre)}</h1><p class="accroche">${esc(h.accroche)}</p>`)}
    ${choixRecit(h.id)}${h.personnages?.length ? `<details class="encadre qq"><summary><b>Who is who</b> <small>${h.personnages.map(P).filter(Boolean).slice(0, 9).map(p => esc(p.nom)).join(', ')}</small></summary>${quiEstQui(h)}</details>` : ''}<div class="recit">${g ? g.s.map(([t, x]) => `<h2>${esc(t)}</h2>${fmt(x)}`).join('') : fmt(h.texte)}</div><p class="fin" aria-hidden="true">${MYTHO === 'nordique' ? 'ᛟ' : MOI().sigle}</p>
    ${videos('histoire:' + h.id)}
    ${h.le_savais_tu ? `<div class="encadre"><h3>Did you know?</h3>${fmt(h.le_savais_tu)}</div>` : ''}
    ${h.personnages?.length ? `<div class="chips">${h.personnages.map(chipP).join('')}</div>` : ''}
    ${h.cartes?.length ? `<h2>Cards of this story</h2><div class="tcg-grille">${h.cartes.map(CARTE).filter(Boolean).map(c => carteHTML(c, { nav: true })).join('')}</div>` : ''}${fiction(h)}
    ${ordreHTML(h.id)}<div class="quiz" id="quizH"></div>
    ${surCarte('h', h.id)}${plusLoin('histoire:' + h.id)}
    ${h.source ? `<p class="sources">Source: ${esc(g?.src || h.source)}</p>` : ''}
    <div class="suite">${h.lecon && L(h.lecon) ? `<a class="btn sec" href="#lecon-${esc(h.lecon)}">Lesson: ${esc(L(h.lecon).titre)}</a>` : '<span></span>'}
    <a class="btn" href="#histoire-${esc(next.id)}" id="lue">Next story →</a></div></article>`;
}

/* Carte : arbre (nordique) ou monde grec (Olympe, terre et mer, monde souterrain) */

/* Personnages */
const GROUPES_ = () => D.jeu.groupes || [...new Set(D.personnages.map(p => p.groupe))];
function vPersonnages(g) {
  const gs = GROUPES_().filter(x => D.personnages.some(p => p.groupe === x));
  const liste = D.personnages.filter(p => !g || p.groupe === g);
  return `<h1>Gods and creatures</h1><div class="chips defile"><a class="chip simple ${g ? '' : 'on'}" href="#personnages">All</a>${gs.map(x => `<a class="chip simple ${g === x ? 'on' : ''}" href="#groupe-${encodeURIComponent(x.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase())}">${esc(nomGr(x))}</a>`).join('')}</div>${D.jeu.familles?.[g] ? `<p class="accroche">${esc(D.jeu.familles[g])}</p>` : ''}
  <div class="grille dieux">${liste.map(p => `<a class="carte" href="#perso-${esc(p.id)}">${!media('perso:' + p.id) && grandPx(p.id) || thumb('perso:' + p.id)}<div>${!media('perso:' + p.id) && grandPx(p.id) ? '' : avatar(p.id, 'coin')}<h3>${esc(p.nom)}</h3><p>${esc(p.role)}</p></div></a>`).join('')}</div>`;
}
function famille(p) {
  const pr = new Set([p.pere, p.mere].filter(Boolean)), en = new Set(p.enfants || []), cj = new Set(p.conjoints || []);
  D.personnages.forEach(x => { if ((x.enfants || []).includes(p.id)) pr.add(x.id); if (x.pere === p.id || x.mere === p.id) en.add(x.id); if ((x.conjoints || []).includes(p.id)) cj.add(x.id); });
  const f = s => [...s].map(P).filter(Boolean);
  return { parents: f(pr), conjoints: f(cj), enfants: f(en) };
}
const node = (x, moi) => `<a class="node ${moi ? 'moi' : ''}" href="#perso-${esc(x.id)}">${avatar(x.id)}<b>${esc(x.nom)}</b><small>${esc(x.groupe)}</small></a>`;
// Sous un passage de la fiche, « p.plus » ouvre sur place l'histoire (ou la section de leçon) qui le raconte en détail.
function detail(v) {
  const m = v?.match(/^(histoire|lecon)-([^#]+)(?:#(\d+))?$/), h = m?.[1] === 'histoire' && H(m[2]), l = m?.[1] === 'lecon' && L(m[2]), s = l && l.sections[m[3] - 1];
  if (!h && !s) return '';
  return `<details class="plus-h"><summary><small>${h ? 'The story in detail' : 'More about this'}</small><b>${esc(h ? h.titre : s.titre)}</b></summary><div>${fmt(h ? h.texte : s.texte)}<a class="btn sec" href="#${h ? 'histoire-' + esc(h.id) : 'lecon-' + esc(l.id)}">${h ? 'Open the full story' : 'Open the lesson'}</a></div></details>`;
}
const avecPlus = (t, plus) => t.split(/\n\s*\n/).map((x, i) => fmt(x) + detail(plus?.[i])).join('');
const resumeP = p => avecPlus(p.resume, p.plus);
function vPerso(id) {
  const p = P(id); if (!p) return v404();
  const f = famille(p);
  const hs = D.histoires.filter(h => (h.personnages || []).includes(p.id));
  const arbre = (f.parents.length || f.conjoints.length || f.enfants.length) ? `<h2>Family</h2><div class="arbre">
    ${f.parents.length ? `<span class="lab">Parents</span><div class="rang">${f.parents.map(x => node(x)).join('')}</div><span class="fl">│</span>` : ''}
    <div class="rang">${node(p, true)}${f.conjoints.map(x => node(x)).join('')}</div>
    ${f.conjoints.length ? `<span class="lab">${f.conjoints.length > 1 ? 'Partners' : 'Partner'}: on the right</span>` : ''}
    ${f.enfants.length ? `<span class="fl">│</span><span class="lab">Children</span><div class="rang">${f.enfants.map(x => node(x)).join('')}</div>` : ''}</div>` : '';
  return `<a class="retour" href="#personnages">← Gods and creatures</a>
  <div class="fiche"><div>${figure('perso:' + p.id) || grandPx(p.id, 'Pixel art drawn for this app. An original design.') || ph(p.id)}${media('art:' + p.id) ? `<h3>In old art</h3>${figure('art:' + p.id)}` : ''}</div><div>
    <div class="av-tete">${avatarVif(p.id, 'grand')}<div><p class="meta">${esc(p.groupe)}</p><h1>${esc(p.nom)}</h1>${pronHTML(p)}</div></div>
    ${p.autres_noms?.length ? `<p class="meta">Also known as: ${p.autres_noms.map(esc).join(', ')}</p>` : ''}
    <p><strong>${esc(p.role)}</strong></p>${resumeP(p)}
    ${p.attributs?.length ? `<h3>Attributes</h3><ul>${p.attributs.map(a => `<li>${esc(a)}</li>`).join('')}</ul>` : ''}
    ${fiction(p)}
    ${surCarte('p', p.id)}${plusLoin('perso:' + p.id)}
    ${p.lecon && L(p.lecon) ? `<a class="btn" href="#lecon-${esc(p.lecon)}">Lesson: ${esc(L(p.lecon).titre)}</a>` : ''}
  </div></div>${arbre}
  ${hs.length ? `<h2>Their stories</h2><div class="grille">${hs.map(carteH).join('')}</div>` : ''}
  ${p.sources?.length ? `<p class="sources">Sources: ${p.sources.map(esc).join(' ; ')}</p>` : ''}`;
}

/* Jeux */
function vJeux() {
  const gates = (D.jeu.boss || []).filter(b => !b.secret || bossOuvert(b) || (J.gates[MYTHO + ':' + b.id] ?? -1) >= 0).map(b => { const max = J.gates[MYTHO + ':' + b.id] ?? -1, op = bossOuvert(b); return `<a class="carte gate ${op ? '' : 'scelle'}" href="#gate-${esc(b.id)}">${scene(b.id, '-f') || thumb(imgBoss(b))}<div><h3>${op ? '' : '🔒 '}${esc(b.secret && !op && max < 0 ? '???' : b.nom)}</h3><p>${esc(b.sous)}</p><span class="badge">${max >= 0 ? 'Cleared · rank ' + TIERS[max] : op ? 'Gate open' : 'Sealed'}</span></div></a>`; }).join('');
  return `<h1>Gates</h1><p class="intro">Each chapter ends with a guardian. Beat it, then come back at higher ranks.</p><div class="grille portes">${gates}</div><h2 class="orn">Other games</h2><div class="grille">${[['tour', 'Endless tower', 'A boss every 10 floors, and no last floor.', tuile('tour')], ['expedition', 'Expedition', 'Take 3 of your cards on a journey.', tuile('expedition')], ['duel', 'Card duel', 'A turn-based battle with your own cards.', tuile('duel')], ['jeux-plus', 'More games', 'Survival, Who am I?, paintings, quotes…', tuile('survie')]].map(carteJ).join('')}</div>`;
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
      QSJ.fini = true; b.classList.add('bon'); const pts = Math.max(1, 4 - QSJ.n); QSJ.score += pts; S.qsj++; save(); gainXP(pts * 5); evt('qsj'); verifRunes();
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
const INTERVALLES = [0, 1, 3, 7, 16, 35, 90]; // jours (la révision est dans plus.js)
function vFrise() {
  return `${MOI().chantier ? '' : '<a class="retour" href="#jeux">← Games</a>'}<h1>The great timeline</h1><p>${esc(T('friseIntro'))}</p>
  <ol class="frise">${D.frise.map(f => `<li><h3>${esc(f.titre)}</h3>${avecPlus(f.texte, f.plus)}${f.lecon && L(f.lecon) && !Object.values(f.plus || {}).some(v => v.startsWith('lecon-' + f.lecon + '#')) ? `<a href="#lecon-${esc(f.lecon)}">Lesson: ${esc(L(f.lecon).titre)}</a>` : ''}</li>`).join('')}</ol>`;
}


/* Runes */
function enRunes(t) {
  const tab = D.jeu.translit || {}, cles = Object.keys(tab).sort((a, b) => b.length - a.length);
  t = t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); let o = '';
  for (let i = 0; i < t.length;) { const k = cles.find(c => t.startsWith(c, i)); if (k) { o += tab[k]; i += k.length; } else i++; }
  return o.replace(/σ( |$)/g, 'ς$1');
}
function vRunes() {
  const r = runesEtat();
  return `<h1>${esc(T('runesTitre'))}</h1><p>${esc(T('runesIntro'))} You have <strong>${r.filter(x => x.ok).length}/${r.length}</strong>.</p>
  <div class="runes">${r.map(x => `<div class="rune-c ${x.ok ? 'ok' : ''}" title="${esc(x.cond)}"><b>${esc(x.rune)}</b><strong>${esc(x.nom)}</strong><small>"${esc(x.son)}" · ${esc(x.sens)}</small>${x.ok ? '' : `<small>${esc(x.cond)}</small>`}</div>`).join('')}</div>
  <h2>${esc(T('ecrireTitre'))}</h2><p>${esc(T('ecrireIntro'))}</p>
  <label for="prenom" class="meta">Your text</label><br><input type="text" id="prenom" maxlength="40" autocomplete="off" placeholder="${esc(D.jeu.exemple || '')}"><p class="translit" id="sortie" aria-live="polite"></p>
  <p class="sources">${esc(T('runesNote'))}</p>`;
}

function vSources() {
  const imgs = Object.values(D.medias.images || {});
  const vids = Object.entries(D.videos).flatMap(([k, vs]) => vs.map(v => ({ ...v, k })));
  return `<article class="lecture" style="max-width:900px"><h1>Sources and version choices</h1>
  ${T('sources')}
  <h2>Choices made</h2>
  <table class="stack"><thead><tr><th>Topic</th><th>Version kept</th><th>Version set aside</th></tr></thead><tbody>
  ${D.choix.map(c => `<tr><td>${esc(c.sujet)}</td><td>${esc(c.retenu)}</td><td>${esc(c.ecarte)}</td></tr>`).join('')}</tbody></table>
  <h2>Maps, music and sounds</h2><p>The maps were drawn for this app. The relief of the geographic maps uses open elevation data (<a href="https://github.com/tilezen/joerd/blob/master/docs/attribution.md" target="_blank" rel="noopener">Terrain Tiles by Mapzen</a>: SRTM and GMTED2010 courtesy of the U.S. Geological Survey, ETOPO1 courtesy of NOAA, EU-DEM © European Union, Copernicus Land Monitoring Service). The course of the Nile comes from Natural Earth (public domain). The Egyptian signs are drawn with Noto Sans Egyptian Hieroglyphs, SIL Open Font License. All music, ambience and sound effects were made for this app. One Greek theme quotes the Seikilos epitaph, the oldest complete melody we have, with a free rhythm. The Japanese pieces use the sound of the koto, shamisen, biwa, sho, bamboo flutes and taiko drums, on two old Japanese scales; the melodies are new.</p>
  <h2>Images</h2><p>They come from Wikimedia Commons, the open collection of The Metropolitan Museum of Art, The Cleveland Museum of Art, and old illustrated books on Project Gutenberg. All are in the public domain or under a free licence.</p>
  <ul class="sources">${imgs.map(m => `<li>${esc(m.titre)} · ${esc(m.auteur)} · <a href="${esc(m.source)}" target="_blank" rel="noopener">${esc(m.licence)}</a></li>`).join('')}</ul>
  <h2>Card emblems</h2><p>Emblems by the artists of <a href="https://game-icons.net" target="_blank" rel="noopener">game-icons.net</a> (Lorc, Delapouite and contributors), under the <a href="https://creativecommons.org/licenses/by/3.0/" target="_blank" rel="noopener">CC BY 3.0</a> licence, recoloured for this app.</p>
  <h2>Videos</h2><p>Educational YouTube videos, embedded with the official player. They belong to their creators. The label ${VULG} marks the videos that do not come from a scholar, a museum or a theatre: they are good introductions, but they may simplify.</p>
  <ul class="sources">${vids.map(v => `<li><a href="https://www.youtube.com/watch?v=${encodeURIComponent(v.id)}" target="_blank" rel="noopener">${esc(v.titre)}</a> · ${esc(v.chaine)}${CHAINES_PRO.has(v.chaine) ? '' : ' ' + VULG}</li>`).join('')}</ul></article>`;
}
/* Mythologie en chantier : seules les pages déjà écrites s'ouvrent (réglage `chantier` de js/mythos/<id>.js) */
const CHANTIER = () => MOI().chantier, vChantier = () => `<h1>Under construction</h1><p>This page is not ready for ${esc(MYTHOS[MYTHO])} mythology yet. It comes after the lessons. Your cards, games and maps are waiting in the other mythologies.</p><p><a class="btn" href="#parcours">Back to the path</a></p>`;
const v404 = () => `<h1>Page not found</h1><p><a href="#accueil">Back to home</a></p>`;

/* ---------- Routeur ---------- */
function route() {
  const h = decodeURIComponent(location.hash.slice(1)) || 'accueil';
  const [, type, id] = h.match(/^(lecon|article|histoire|perso|groupe|gate)-(.+)$/) || [];
  let html, apres;
  if (CHANTIER() && !CHANTIER().pages.test(h)) html = vChantier();
  else if (type === 'lecon') { html = vLeconJeu(id); apres = carteLecon; }
  else if (type === 'gate') { html = vGate(id); }
  else if (type === 'article') { html = vLecon(id); apres = () => { const l = L(id), el = document.getElementById('quiz'); if (l?.quiz?.length && el) quiz(el, tirage(l), { fin: (b, ok) => { const st = S.lecons[id] || {}; st.score = Math.max(st.score || 0, b); if (ok) { const nouv = !st.fini; st.fini = true; gainXP(nouv ? 60 : 20); evt('lecon'); evtSem('lecons'); gagnerMonnaie(nouv ? 15 : 4, true); } S.lecons[id] = st; save(); verifRunes(); } }); }; }
  else if (type === 'histoire') { html = vHistoire(id); apres = () => { if (!H(id)) return; if (!S.histoires[id]) { S.histoires[id] = 1; save(); gainXP(30); gagnerMonnaie(8, true); verifRunes(); } evt('histoire'); quizRecit(id); }; }
  else if (type === 'perso') html = vPerso(id);
  else if (type === 'groupe') html = vPersonnages(GROUPES_().find(g => g.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase() === id));
  else {
    const vues = { accueil: vAccueil, parcours: vParcours, histoires: vHistoires, personnages: () => vPersonnages(), jeux: vJeux, 'qui-suis-je': vQuiSuisJe, revision: vRevision, frise: vFrise, ragnarok: () => FINAL() ? vGate(FINAL().id) : v404(), runes: vRunes, sources: vSources, statut: vStatut, talents: vTalents, boutique: vBoutique, cartes: () => vCollection(), albums: () => vCollection('', 'albums'), reliques: vReliques, succes: vSucces, fin: vFin, defi: vDefi, echos: vEchos, collections: vCentre, expedition: vExpedition, ...VUES_PLUS };
    if (/^cartes-/.test(h)) vues[h] = () => vCollection(h.slice(7));
    if (/^fiche-/.test(h)) vues[h] = () => vFicheC(h.slice(6));
    html = (vues[h] || v404)();
    apres = { 'qui-suis-je': qsjTour, revision: revTour, echos: echosTour, ...APRES_PLUS, expedition: () => runX()?.combat && combatX(),
      runes: () => { const i = document.getElementById('prenom'), o = document.getElementById('sortie'); i.oninput = () => o.textContent = enRunes(i.value); },
      histoires: () => { const i = document.getElementById('cherche'); listeH(); i.oninput = () => { FH.t = i.value; listeH(); }; document.getElementById('filtreH').onclick = e => { const b = e.target.closest('[data-fh]'); if (b) { FH.f = b.dataset.fh; listeH(); document.querySelector(`[data-fh="${FH.f}"]`).focus(); } }; },
      parcours: () => { if (Object.values(S.lecons).some(x => x.fini)) (app.querySelector('.nd.courant:not(.boss)') || app.querySelector('.nd.courant'))?.scrollIntoView({ block: 'center' }); }
    }[h] || (h.startsWith('fiche-') ? apresAutre : null);
  }
  document.documentElement.dataset.vue = CHANTIER() && !CHANTIER().pages.test(h) ? '' : /^(carte($|-)|epopee-)/.test(h) ? 'atlas' : /^lecon-/.test(h) ? 'lecon' : '';
  app.innerHTML = html;
  navActive(h);
  window.scrollTo(0, 0);
  apres?.();
  const t = app.querySelector('h1'); document.title = (t && h !== 'accueil' ? t.textContent + ' · ' : '') + 'Mythbound';
}

/* Image pas encore gardée et pas d'internet : un cadre calme à la place de l'icône d'image cassée */
let imgDit = false;
document.addEventListener('error', e => {
  if (e.target.tagName !== 'IMG') return; e.target.classList.add('sans-img');
  if (!navigator.onLine && !imgDit) { imgDit = true; toast('Some pictures are not saved yet. When you are online again, tap your level at the top, then Offline mode, to keep them all.'); }
}, true);
/* Photos de musée sur fond blanc (data/blancs.json) : un peu assombries, pour ne pas éblouir le soir */
let BLANCS = null;
const tamise = i => BLANCS && i.classList.toggle('blanc', BLANCS.has((i.currentSrc || i.src).replace(/^.*\/img\//, '').replace(/(-800|-c)?\.\w+$/, '')));
document.addEventListener('load', e => { if (e.target.tagName === 'IMG') { e.target.classList.remove('sans-img'); tamise(e.target); } }, true);
fetch('data/blancs.json').then(r => r.json()).then(l => { BLANCS = new Set(l); document.querySelectorAll('img').forEach(tamise); }).catch(() => {});

/* Connexion faible : le service worker prévient, on passe sur la copie gardée et on réessaie toutes les 10 s.
   Il faut deux bons essais de suite pour repasser en ligne, sinon l'appli changerait d'avis sans arrêt. */
const NET = { faible: false, bons: 0, t: 0, el: null };
function netFaible(v) {
  if (NET.faible === v) return; NET.faible = v; NET.bons = 0; clearInterval(NET.t);
  navigator.serviceWorker?.controller?.postMessage({ faible: v });
  if (!NET.el) { NET.el = document.createElement('div'); NET.el.id = 'net'; NET.el.textContent = 'Offline mode'; document.body.append(NET.el); }
  NET.el.hidden = !v; toast(v ? 'Weak connection: using the copy saved on your device.' : 'Connection is back.');
  if (v) { NET.vite?.(false); NET.t = setInterval(netEssai, 10000); } else { document.querySelectorAll('img.sans-img').forEach(i => { i.src = i.src; }); if (typeof sync === 'function') sync(); }
}
async function netEssai() {
  if (document.hidden && NET.faible) return;
  const t0 = performance.now(), k = new AbortController(), fin = setTimeout(() => k.abort(), 1500); let ok = false;
  try { await (await fetch('manifest.webmanifest?sonde=' + Date.now(), { cache: 'no-store', signal: k.signal })).text(); ok = performance.now() - t0 < 1200; } catch (e) {}
  clearTimeout(fin);
  if (!ok) { NET.bons = 0; netFaible(true); navigator.serviceWorker?.controller?.postMessage({ faible: true }); }
  else if (NET.faible && ++NET.bons >= 2) netFaible(false);
}
if ('serviceWorker' in navigator && navigator.serviceWorker.controller) {
  navigator.serviceWorker.addEventListener('message', e => { if (e.data?.faible) netFaible(true); });
  addEventListener('offline', () => netFaible(true));
  addEventListener('online', netEssai);
  navigator.connection?.addEventListener?.('change', netEssai);
  setInterval(() => { if (!NET.faible && !document.hidden) netEssai(); }, 60000);
  if (!navigator.onLine || /2g/.test(navigator.connection?.effectiveType || '')) netFaible(true); else netEssai();
}

/* Clics globaux : vidéos et mondes */
app.addEventListener('click', e => {
  const z = e.target.closest('.zoom[data-zoom]');
  if (z) { const d = document.getElementById('loupe'); d.querySelector('img').className = z.querySelector('img')?.className || ''; d.querySelector('img').src = z.dataset.zoom; d.querySelector('img').alt = z.dataset.alt; d.showModal(); return; }
  const b = e.target.closest('.play[data-yt]');
  if (b && !navigator.onLine) { toast('You are offline: videos need the internet.'); return; }
  if (b) { const f = document.createElement('iframe'); f.src = `https://www.youtube-nocookie.com/embed/${encodeURIComponent(b.dataset.yt)}?autoplay=1&rel=0`; f.title = b.getAttribute('aria-label'); f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true; b.replaceWith(f); return; }
  const po = e.target.closest('[data-pop]'); if (po) { J.pop = po.dataset.pop === '1'; saveJ(); toast(J.pop ? 'Pop culture references on.' : 'Pop culture references off. Turn them back on in the Status window.'); route(); return; }
  const my = e.target.closest('button[data-mytho]'); if (my) { changerMytho(my.dataset.mytho); return; }
  const st = e.target.closest('[data-stat]'); if (st && J.pts > 0) { J.stats[st.dataset.stat]++; J.pts--; saveJ(); majHud(); app.innerHTML = vStatut(); return; }
  const ti = e.target.closest('[data-titre]'); if (ti) { J.titre = J.titre === ti.dataset.titre ? '' : ti.dataset.titre; saveJ(); app.innerHTML = vStatut(); return; }
  const tr = e.target.closest('[data-tier]'); if (tr && !tr.disabled) { const b = B(decodeURIComponent(location.hash.slice(6))); if (b) combat(b, +tr.dataset.tier); return; }
});
document.getElementById('loupe')?.addEventListener('click', e => { if (e.target.tagName !== 'BUTTON') e.currentTarget.close(); });
app.addEventListener('change', e => { if (e.target.id === 'nomJ') { J.nom = e.target.value.replace(/[<>]/g, '').trim().slice(0, 24); saveJ(); } });

/* ---------- Chargement ---------- */
async function getJSON(u, def) { try { const r = await fetch(u); if (!r.ok) throw 0; return await r.json(); } catch (e) { return def; } }
(async () => {
  const b = 'data/' + MYTHO + '/', r = MOI().racine || b;
  const suite = Promise.all([getJSON(b + 'plus.json', {}), getJSON(b + 'progression.json', {}), getJSON('data/echos.json', []), getJSON(b + 'cartes.json', { planches: [] }), getJSON(b + 'epopees.json', []), getJSON(b + 'collection.json', {}), getJSON(b + 'traque.json', {}), getJSON('data/glossaire.json', {}), getJSON(b + 'exercices.json', {}), getJSON(b + 'longs.json', {})]);
  [D.lecons, D.histoires, D.personnages, D.mondes, D.frise, D.runes, D.choix, D.medias, D.videos, D.liens, D.jeu, D.rangs] = await Promise.all([
    getJSON(b + 'lecons.json', []), getJSON(b + 'histoires.json', []), getJSON(b + 'personnages.json', []), getJSON(b + 'mondes.json', []),
    getJSON(b + 'frise.json', []), getJSON(b + 'runes.json', []), getJSON(b + 'choix.json', []), getJSON(r + 'medias.json', { images: {}, liens: {} }), getJSON(r + 'videos.json', {}), getJSON(r + 'liens.json', {}), getJSON(b + 'jeu.json', {}), getJSON('data/rangs.json', {})]);
  if (document.readyState === 'loading') await new Promise(r => addEventListener('DOMContentLoaded', r, { once: true }));
  [D.plus, D.prog, D.echos, D.cartes, D.epopees, D.collection, D.traque, D.noms, D.exos, D.longs] = await suite;
  prepExos();
  if (D.collection.sets) (D.prog.sets ||= []).push(...D.collection.sets);
  prepAtlas();
  if (D.prog.boss_secret) (D.jeu.boss ||= []).push({ ...D.prog.boss_secret, secret: true });
  Object.entries(D.prog.media || {}).forEach(([k, m]) => { D.medias.images[k] = m; D.medias.liens[k] = k; });
  prepCartes(); D.glossaire = D.noms.mots.filter(x => !x[3] || x[3] === MYTHO); D.communs = D.noms.communs;
  D.medias.images ??= {}; D.medias.liens ??= {}; CHAPITRES = D.jeu.chapitres || {};
  if (await syncDemarrage()) return;
  quetes(); connexion(); majHud(); verifSucces();
  document.querySelector('.logo .rune').textContent = SIGLE[MYTHO];
  [['navCarte', 'carteNav'], ['navRunes', 'Recompenses'], ['pied', 'pied']].forEach(([i, k]) => { const el = document.getElementById(i); if (el && T(k)) el.textContent = T(k); });
  document.documentElement.dataset.mytho = MYTHO;
  // Retour en arrière : on retrouve la page là où on l'avait laissée. Un lien normal ouvre en haut, un filtre ne bouge pas.
  history.scrollRestoration = 'manual'; const POS = {}; let clic = '', yy = 0;
  addEventListener('click', e => { const a = e.target.closest?.('a[href^="#"]'); clic = !a || a.matches('.retour') ? '' : a.closest('.filtres') ? 'reste' : 'lien'; if (a) { yy = scrollY; setTimeout(() => { clic = ''; }, 400); } }, true);
  addEventListener('scroll', () => { yy = scrollY; }, { passive: true });
  addEventListener('hashchange', e => { const y = yy, c = clic; clic = ''; POS[new URL(e.oldURL).hash] = y; if (lienEntrant()) return; route(); const v = c === 'reste' ? y : c ? 0 : POS[location.hash]; if (v) scrollTo(0, v); });
  await Promise.race([imgsPretes, new Promise(r => setTimeout(r, 800))]);
  lienEntrant(); prepNoms(); route(); tutoPage();
  S.runesVues = S.runesVues.filter(n => runesEtat().some(r => r.ok && r.nom === n)); save();
})();

if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost') && !/claude/.test(location.hostname)) {
  navigator.serviceWorker.register('sw.js').catch(() => {});
}
