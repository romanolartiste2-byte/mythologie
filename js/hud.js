/* ---------- Organisation de l'appli : cinq onglets, une rangée de sous-pages, et le bandeau du joueur ---------- */
const SECTIONS = [
  { id: 'home', nom: 'Home', h: 'accueil', p: [], autres: /^(accueil|aujourdhui|quetes|recherche|sources|stats|semaine)$/, svg: '<path d="M3 11l9-8 9 8M5 9.5V21h14V9.5M10 21v-6h4v6"/>' },
  { id: 'learn', nom: 'Learn', h: 'parcours', p: [['parcours', 'Path'], ['histoires', 'Stories'], ['revision', 'Review'], ['frise', 'Timeline'], ['glossaire', 'Glossary']], autres: /^(lecon|article|histoire)-/, svg: '<path d="M2 5h7a3 3 0 0 1 3 3v12a2 2 0 0 0-2-2H2zM22 5h-7a3 3 0 0 0-3 3v12a2 2 0 0 1 2-2h8z"/>' },
  { id: 'world', nom: 'World', h: 'carte', p: [['carte', 'Map'], ['personnages', 'Gods'], ['arbre', 'Family tree'], ['epopees', 'Sagas'], ['galerie', 'Gallery']], autres: /^(carte|perso|groupe|epopee)-/, svg: '<path d="M9 4 3 6.5v13L9 17l6 2.5 6-2.5V4l-6 2.5zM9 4v13M15 6.5v13"/>' },
  { id: 'play', nom: 'Play', h: 'jeux', p: [['jeux', 'Gates'], ['tour', 'Tower'], ['expedition', 'Expedition'], ['duel', 'Card duel'], ['jeux-plus', 'More games']], autres: /^(gate-|ragnarok$|qui-suis-je$|survie$|chronologie$|echos$|defi$|tableaux$|exo-|qui-a-dit$|ou-est-ce$|intrus$)/, svg: '<path d="M5 3l11 11M3 5V3h2M14.5 17.5l3-3M16 16l4 4M19 3L8 14M21 5V3h-2M9.5 17.5l-3-3M8 16l-4 4"/>' },
  { id: 'cards', nom: 'Cards', h: 'cartes', p: [['cartes', 'Collection'], ['boutique', 'Shop'], ['etude', 'Study'], ['albums', 'Albums'], ['talents', 'Talents'], ['vitrine', 'Showcase'], ['collections', 'More']], autres: /^(cartes-|fiche-|toutes$|reliques$|succes$|runes$|fin$)/, svg: '<rect x="3" y="5" width="11" height="15" rx="2"/><path d="M17 4.5 21 6l-4 14-2-.6"/>' },
];
if (MOI().chantier) { SECTIONS.forEach(s => { s.p = s.p.filter(([k]) => MOI().chantier.pages.test(k)); if (s.p.length) s.h = s.p[0][0]; }); SECTIONS.splice(0, SECTIONS.length, ...SECTIONS.filter(s => s.id === 'home' || s.p.length)); }
const sectionDe = h => SECTIONS.find(s => s.p.some(x => x[0] === h) || s.autres.test(h));

document.querySelector('.top nav').innerHTML = SECTIONS.map(s => `<a href="#${s.h}" data-sec="${s.id}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${s.svg}</svg><span>${s.nom}</span></a>`).join('');
{ const n = document.createElement('nav'); n.className = 'sous'; n.id = 'sous'; n.hidden = true; n.setAttribute('aria-label', 'Pages of this section'); document.querySelector('.top').after(n); }

/* Appelé à chaque changement de page. Les sous-pages ne s'affichent que là où elles servent, pas pendant une leçon ou un combat. */
function navActive(h) {
  const s = sectionDe(h), n = document.getElementById('sous'), ici = s?.p.find(x => x[0] === h || (x[0] === 'cartes' && /^cartes-/.test(h)) || (x[0] === 'carte' && /^carte-/.test(h)) || (x[0] === 'personnages' && /^groupe-/.test(h)));
  document.querySelectorAll('.top nav a').forEach(a => { const on = a.dataset.sec === s?.id; a.classList.toggle('on', on); if (on) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
  n.hidden = !ici; document.documentElement.classList.toggle('a-sous', !!ici);
  if (ici) { n.innerHTML = `<div>${s.p.map(([k, t]) => `<a href="#${k}" class="${k === ici[0] ? 'on' : ''}"${k === ici[0] ? ' aria-current="page"' : ''}>${esc(t)}${pastille(k)}</a>`).join('')}</div>`; const o = n.querySelector('.on'), d = n.firstChild; d.scrollLeft = o.offsetLeft - (d.clientWidth - o.offsetWidth) / 2; }
}
/* Un point signale ce qui attend le joueur : paquets, révisions, points de talent */
function pastille(k) {
  const n = k === 'cartes' ? nbGratuits() + (S.tcg.bonusPack || 0) : k === 'revision' ? (r => r.ratees.length + r.dues.length)(fileRev()) : 0;
  return n ? `<i aria-label="${n} waiting">${n > 99 ? '99+' : n}</i>` : '';
}

/* Bandeau du joueur : qui tu es, ta série, ta bourse. Chaque morceau mène à sa page. */
function majHud() {
  const e = document.getElementById('hud'); if (!e || !D.rangs[MYTHO]) return;
  const { L, x, n } = niveau(), g = grade(L), b = J.bourse < 1e4 ? J.bourse : (J.bourse / 1e3).toFixed(J.bourse < 1e5 ? 1 : 0) + 'k';
  e.innerHTML = `<a class="hd-p" href="#statut" aria-label="Your profile: level ${L}, grade ${g}${J.pts ? `, ${J.pts} stat points to spend` : ''}"><span class="hd-av">${J.av ? `<img src="img/avatars/${esc(J.av)}.webp" alt="">` : ''}<span class="g g-${teinteG(g)}">${g}</span>${J.pts ? '<span class="pt">+</span>' : ''}</span><span class="hd-n"><span class="lv">Lv. <b>${L}</b>${S.prestige ? ` <em class="hud-ng">★${S.prestige}</em>` : ''}</span><span class="xpb"><i style="width:${n ? x / n * 100 : 100}%"></i></span></span></a>
    <a class="hd-f ${J.last === jourN() ? '' : 'attend'}" href="#statut" data-serie aria-label="Streak: ${J.streak} days">🔥<b>${J.streak}</b></a><a class="hud-mon" href="#boutique" aria-label="${J.bourse} ${MON().nom}. Open the shop">${jMon()}<b>${b}</b></a>`;
}
document.addEventListener('click', e => { if (e.target.closest('[data-serie]')) PRO = 'jour'; }, true);

/* Accueil : reprendre, ce qu'il reste à faire aujourd'hui, une histoire, puis les raccourcis */
function vAccueil() {
  const finies = D.lecons.filter(l => S.lecons[l.id]?.fini).length, suiv = D.lecons.find(l => !S.lecons[l.id]?.fini), f = FINAL(), l = etapesJour(), n = l.filter(x => x.ok).length, s1 = l.find(x => !x.ok), q = quetes();
  const hj = D.histoires.length ? D.histoires[Math.floor(Date.now() / 864e5) % D.histoires.length] : null, MOD = T('modules') || {}, m = suiv && media('lecon:' + suiv.id) || media('accueil') || media(MOD.parcours);
  const cible = suiv ? ['lecon-' + suiv.id, finies ? 'Continue the path' : 'Start here', suiv.titre, `Lesson ${D.lecons.indexOf(suiv) + 1} of ${D.lecons.length}`] : f ? ['gate-' + f.id, 'The final gate', 'Face ' + f.nom, 'Every lesson is cleared'] : ['parcours', 'The path', 'Every lesson is cleared', ''];
  const rac = [['histoires', 'Stories', `${Object.keys(S.histoires).length}/${D.histoires.length} read`, MOD.histoires], ['carte', T('carteModule'), 'Travel on the map', MOD.carte], ['personnages', 'Gods and creatures', `${D.personnages.length} profiles`, MOD.personnages], ['jeux', 'Gates', 'Fight the guardians', MOD.jeux], ['epopees', 'Sagas', 'Walk beside a hero', D.epopees[0]?.img], ['galerie', 'Art gallery', 'Every painting, large', 'accueil']].filter(x => !CHANTIER() || CHANTIER().pages.test(x[0]));
  return `${finies ? `<h1 class="cache-lecteur">Home</h1>` : `<header class="ac-t"><p class="sur">${esc(T('sur'))}</p><h1>${esc(T('h1'))}</h1><p>${esc(T('lead'))}</p></header>`}
  <a class="ac-suite" href="#${esc(cible[0])}">${m ? `<img src="${esc(m.fichier)}" srcset="${esc(petit(m))} 800w, ${esc(m.fichier)} 1600w" sizes="(max-width:760px) 100vw, 1080px" alt="">` : ''}<div><p class="sur">${esc(cible[1])}</p><h2>${esc(cible[2])}</h2><span class="barre"><i style="width:${finies / D.lecons.length * 100}%"></i></span><small>${esc(cible[3])}</small></div><span class="btn" aria-hidden="true">${finies ? 'Continue' : 'Start'}</span></a>
  ${CHANTIER() ? `<section class="ac-b ac-guide"><div class="ec-scene">${vif('inari', 'img/shop/inari-f.webp', '', 1280, 548, 'Inari, in a red court robe, behind the counter of a shrine with two white foxes')}</div><p class="ec-dit"><b>Inari</b>${esc(MARCHAND().accueil)}</p><h2>Under construction <small>${D.lecons.length}/${CHANTIER().total}</small></h2><p>This mythology is still being built. Lessons, stories, maps, cards, gates and games are ready. The sagas and the old pictures come next.</p><p><a class="btn" href="#cartes">Open your packs</a> <a class="btn sec" href="#boutique">Visit the shop</a></p></section>` : `${bandeauSem()}<div class="ac-2"><section class="ac-b"><h2>Today <small>${n}/${l.length}</small></h2><ol class="ac-l">${l.map(x => `<li class="${x.ok ? 'ok' : x === s1 ? 'suite1' : ''}"><a href="#${esc(x.h)}"><span class="jo" aria-label="${x.ok ? 'Done' : 'To do'}">${x.ok ? '✓' : ''}</span><b>${x.t}</b><small>${esc(x.d)}</small></a></li>`).join('')}</ol></section>
  <section class="ac-b" id="panQ"><h2>Daily quests <small>🔥 ${J.streak}</small></h2><ul class="qlist">${q.q.map(x => ligneQ(x.id, esc(x.txt.replace('{n}', x.n)), x.p, x.n, x.p >= x.n)).join('')}</ul>${q.penalite && !q.penalite.fait ? '<p class="penal">⚠ You missed a day. Clear a gate without losing a heart to save your streak.</p>' : ''}${lienQuetes()}</section></div>`}
  ${hj ? `<h2 class="orn">Story of the day</h2><div class="recits">${carteH(hj)}</div>` : ''}
  <h2 class="orn">Explore</h2><div class="grille">${rac.map(([h, t, d, k]) => `<a class="carte" href="#${h}">${thumb(k)}<div><h3>${esc(t)}</h3><p>${esc(d)}</p></div></a>`).join('')}</div>`;
}

/* Jeux : les portes d'un côté, tout le reste dans « More games » */
const JEUX_TOUS = () => { const vus = new Set(['glossaire', 'arbre', 'tour', 'duel']); return [...JEUX_PLUS.filter(x => !vus.has(x[0])).map(([h, t, d]) => [h, t, d, tuile(h)]), ['qui-suis-je', 'Who am I?', 'Name the character with as few clues as possible.', thumb(T('modules')?.qsj)], ['echos', 'Echoes', 'Match figures from two mythologies, and learn what truly differs.', tuile('echos')], ['defi', (S.prestige ? '' : '🔒 ') + 'Daily challenge', 'A boss, a twist, a big reward. Opens in New Game+.', tuile('defi')]].filter(x => !CHANTIER() || CHANTIER().pages.test(x[0])); };
const carteJ = ([h, t, d, i]) => `<a class="carte" href="#${h}">${i}<div><h3>${esc(t)}</h3><p>${esc(d)}</p></div></a>`;
VUES_PLUS['jeux-plus'] = () => `<h1>More games</h1><div class="grille">${JEUX_TOUS().map(carteJ).join('')}</div>`;
