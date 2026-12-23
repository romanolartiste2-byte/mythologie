/* Page du chasseur : en-tête, série de jours, puis trois onglets. */
let PRO = 'jour'; const PRO_OUV = new Set(); // onglet et réglages ouverts, gardés tant que l'appli reste ouverte
const PALIERS = [3, 7, 14, 30, 60, 100, 200, 365];
const pj = (n, m) => `${n} ${m}${n === 1 ? '' : 's'}`;

function vTete() {
  const { L: lv, x, n } = niveau(), r = rang(lv), proch = (D.rangs[MYTHO] || []).find(k => k.niveau > lv), g = grade(lv);
  return `<header class="pf-tete syswin"><div class="pf-id"><div class="pf-av"><button data-portrait aria-label="Choose your portrait">${J.av ? avatarVif(J.av) : '<span>+</span>'}</button><button class="g g-${teinteG(g)}" data-grades aria-label="Hunter grade ${g}. What is it?">${g}</button></div>
      <div><p class="st-nom"><input id="nomJ" maxlength="24" value="${esc(J.nom)}" placeholder="Name your hunter" aria-label="Hunter name"></p>${J.titre ? `<p class="st-rang"><em>“${esc(J.titre)}”</em></p>` : ''}
      <p class="pf-r"><b>${esc(r.nom)}</b><span>${esc(r.desc)}</span></p></div></div>
    <div class="pf-xp"><p><span>Level <b>${lv}</b></span><small>${lv < LMAX ? `${x} / ${n} XP` : 'MAX'}</small></p><div class="barre sysbar"><i style="width:${n ? x / n * 100 : 100}%"></i></div>${proch ? `<small>Next rank: <b>${esc(proch.nom)}</b> at level ${proch.niveau}</small>` : ''}</div>
    <dialog id="gradesD" class="grades" aria-label="Hunter grades"></dialog><dialog id="portraitD" class="grades" aria-label="Portraits"></dialog></header>`;
}

/* Série : le nombre, ce qu'il reste à faire aujourd'hui, le prochain palier et cinq semaines de calendrier */
function vSerie() {
  const d = quetes(), j = jourN(), s = J.streak, fait = J.last === j, reste = d.q.filter(q => q.p < q.n).length, but = PALIERS.find(p => p > s), avant = [...PALIERS].reverse().find(p => p <= s) || 0, fil = J.objets?.fil || 0;
  const date = k => new Date(Date.now() - (j - k) * 864e5), lundi = j - (date(j).getDay() + 6) % 7, plein = k => J.parf?.[k] || (J.last != null && k <= J.last && k > J.last - s);
  const cases = Array.from({ length: 35 }, (_, i) => { const k = lundi - 28 + i, c = k > j ? 'futur' : plein(k) ? 'plein' : J.jours[k]?.[0] ? 'joue' : 'vide', t = { futur: 'to come', plein: 'streak day', joue: 'played, quests not finished', vide: 'no play recorded' }[c]; return `<li class="${c}${k === j ? ' auj' : ''}" title="${date(k).toLocaleDateString('en-GB', { day: 'numeric', month: 'long' })}: ${t}"><span>${date(k).getDate()}</span></li>`; }).join('');
  const mot = d.penalite && !d.penalite.fait ? 'You missed a day. Clear a gate without losing a heart to save your streak.' : fait ? 'Today is safe. Come back tomorrow to keep the fire alive.' : `${pj(reste, 'daily quest')} left today to ${s ? `reach ${pj(s + 1, 'day')}` : 'light the fire'}.`;
  return `<section class="syswin pf-serie" aria-labelledby="serT"><p class="sys-h" id="serT">◆ SYSTEM · STREAK</p><div class="pf-feu ${fait ? '' : s ? 'attend' : 'eteint'}">${s ? vif('img/anim/f-flamme.webp', 'img/shop/flamme-f.webp', '', 192, 240) : '<img src="img/shop/flamme-f.webp" width="192" height="240" alt="">'}<div><b>${s}</b><span>day${s === 1 ? '' : 's'} in a row</span><small>Best: ${pj(J.best, 'day')}</small></div></div>
    <p class="pf-mot ${fait ? 'ok' : ''}">${mot}</p>
    ${but ? `<div class="pf-but"><p><span>Next goal: <b>${but} days</b></span><small>${but - s} to go</small></p><div class="barre sysbar"><i style="width:${(s - avant) / (but - avant) * 100}%"></i></div></div>` : ''}
    <ol class="pf-jt" aria-hidden="true">${['M', 'T', 'W', 'T', 'F', 'S', 'S'].map(x => `<li>${x}</li>`).join('')}</ol><ol class="pf-cal">${cases}</ol>
    <p class="pf-leg"><span class="plein">Streak day</span><span class="joue">Played</span><span class="vide">No play</span></p>
    <p class="meta">${fil ? `<b>Thread of Fate: ${fil}.</b> It saves your streak if you miss one day.` : 'A Thread of Fate from the <a href="#boutique">shop</a> saves your streak if you miss one day.'}</p></section>`;
}

const vHebdo = () => `<section class="syswin"><p class="sys-h">◆ SYSTEM · WEEKLY MISSIONS</p><ul class="qlist">${SEMAINE.map(q => { const w = semaine(), p = Math.min(q.n, w.c[q.id] || 0); return `<li class="${w.fait.includes(q.id) ? 'ok' : ''}"><span>${esc(q.txt.replace('{n}', q.n))} · ${q.r} ${jMon()}</span><b>${p}/${q.n}</b><i style="width:${p / q.n * 100}%"></i></li>`; }).join('')}</ul></section>`;

function vHeros() {
  const e = effets(), { L: lv } = niveau(), R = D.rangs[MYTHO] || [], ici = R.findLastIndex(k => lv >= k.niveau), rg = k => `<li class="${lv >= k.niveau ? 'ok' : ''} ${k === R[ici] ? 'ici' : ''}"><b>Lv.${k.niveau}</b> ${esc(k.nom)}<small>${esc(k.desc)}</small></li>`;
  const tuile = (v, t, h) => `<a class="pf-t" href="#${h}"><b>${v}</b><span>${t}</span></a>`;
  return `<div class="pf-col"><section class="syswin"><p class="sys-h">◆ SYSTEM · STATS</p>${J.pts ? `<p><span class="pts">${pj(J.pts, 'point')} to spend</span></p>` : ''}
      <div class="stats4">${Object.entries(STATS).map(([k, [nom, ab, d]]) => `<div class="stat4"><span class="ab">${ab}</span><b>${J.stats[k]}</b><span>${nom}</span><small>${d}</small>${J.pts ? `<button class="plus" data-stat="${k}" aria-label="Add a point to ${nom}">+</button>` : ''}</div>`).join('')}</div>
      <p class="sys-pied">In boss fights: ${e.dmg} damage per hit · ${e.temps}s per question · ${pj(e.coeurs, 'heart')} · ${e.astuces} Insight</p></section>
    <section class="syswin"><p class="sys-h">◆ SYSTEM · TITLES</p>${J.titres.length ? `<div class="chips">${J.titres.map(t => `<button class="chip simple ${J.titre === t ? 'on' : ''}" aria-pressed="${J.titre === t}" data-titre="${esc(t)}">${esc(t)}</button>`).join('')}</div>` : '<p class="meta">Defeat a boss to earn your first title.</p>'}</section></div>
    <div class="pf-col"><section class="syswin"><p class="sys-h">◆ SYSTEM · RECORDS</p><div class="pf-ts">${tuile(J.xp.toLocaleString('en-GB'), 'total XP', 'stats')}${tuile(J.total.bonnes, 'right answers', 'stats')}${tuile(J.total.boss, 'gates cleared', 'jeux')}${tuile(J.total.quetes, 'quests done', 'quetes')}${tuile(`${J.succes.length}/${SUCCES.length}`, 'achievements', 'succes')}${tuile(dispo(), 'talent points', 'talents')}</div>
      <p class="hl-btns"><a class="btn sec" href="#stats">My statistics</a><a class="btn sec" href="#collections">My collections</a></p>${S.prestige ? `<p><span class="badge">New Game+ ${S.prestige} ★</span></p>` : ''}</section>
    <section class="syswin"><p class="sys-h">◆ SYSTEM · RANKS</p><div class="rangs2">${Object.keys(MYTHOS).map(m => `<div class="rg ${m === MYTHO ? 'on' : ''}"><i aria-hidden="true">${SIGLE[m]}</i><span><small>${MYTHOS[m]} rank</small><b>${esc(rang(lv, m).nom)}</b></span></div>`).join('')}</div>
      <ol class="rangs">${R.slice(Math.max(0, ici), ici + 3).map(rg).join('')}</ol><details class="pf-tous"><summary>See all ${R.length} ranks</summary><ol class="rangs">${R.map(rg).join('')}</ol></details></section></div>`;
}

const reg = (id, t, d, etat, h, cls = '') => `<details class="pf-reg" id="${id}" ${PRO_OUV.has(id) ? 'open' : ''}><summary><span><b>${t}</b><small>${d}</small></span><em class="${cls}" ${id === 'offl' ? 'id="hl-court"' : ''}>${etat}</em></summary><div>${h}</div></details>`;
function vReglages() {
  const c = syLire(), jr = J.sauv ? Math.floor((Date.now() - J.sauv) / 864e5) : null, pop = J.pop !== false;
  return `<div class="pf-col"><section class="pf-grp"><h2>Preferences</h2>
      <div class="pf-reg fixe"><span><b>Mythology</b><small>Level and stats are shared. Ranks, gates and lessons change.</small></span>${choixMytho()}</div>
      <div class="pf-reg fixe"><span><b>Games, films and books</b><small>Modern versions, always shown apart from the real story.</small></span><button class="inter" role="switch" aria-checked="${pop}" aria-label="Games, films and books" data-pop="${pop ? 0 : 1}"><i></i></button></div>
      <div class="pf-reg fixe haut"><span><b>Sound</b><small>Music, ambience and effects, on this device only.</small></span>${reglagesSon()}</div></section></div>
    <div class="pf-col"><section class="pf-grp"><h2>Your progress</h2>
      ${reg('sync', 'Automatic sync', 'The same progress on your phone and computer', c?.err ? 'Problem' : c?.t ? 'Connected' : 'Off', panneauSync(), c?.err ? 'ko' : c?.t ? 'ok' : '')}
      ${reg('sauv', 'Backup and transfer', 'Keep a copy, or move it by hand', jr === null ? 'No backup' : jr === 0 ? 'Today' : `${pj(jr, 'day')} ago`, panneauSave(), jr === null || jr > 7 ? c?.t ? '' : 'ko' : 'ok')}
      ${reg('offl', 'Offline mode', 'Use the app without internet', '…', panneauHorsLigne())}</section></div>`;
}

const PRO_ONG = { jour: ['Today', () => `<div class="pf-col">${vSerie()}</div><div class="pf-col">${panneauQuetes()}${vHebdo()}${panneauLogin()}</div>`], heros: ['Hunter', vHeros], regl: ['Settings', vReglages] };
function vStatut() {
  return `<h1 class="pf-h1">Your hunter</h1>${vTete()}<div class="pf-ong" role="tablist" aria-label="Profile">${Object.entries(PRO_ONG).map(([k, [n]]) => `<button role="tab" id="ong-${k}" aria-controls="pan-${k}" aria-selected="${k === PRO}" tabindex="${k === PRO ? 0 : -1}" data-ong="${k}">${n}${k === 'heros' && J.pts ? '<i title="Stat points to spend"></i>' : ''}</button>`).join('')}</div>
    ${Object.entries(PRO_ONG).map(([k, [, f]]) => `<div class="pf-pan" role="tabpanel" id="pan-${k}" aria-labelledby="ong-${k}" ${k === PRO ? '' : 'hidden'}>${f()}</div>`).join('')}`;
}
function onglet(k) {
  PRO = k; document.querySelectorAll('[data-ong]').forEach(b => { const on = b.dataset.ong === k; b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1; });
  document.querySelectorAll('.pf-pan').forEach(p => { p.hidden = p.id !== 'pan-' + k; });
}
app.addEventListener('click', e => {
  const o = e.target.closest('[data-ong]'); if (o) { onglet(o.dataset.ong); return; }
  const d = document.getElementById('portraitD'); if (!d) return;
  if (e.target.closest('[data-portrait]')) {
    d.innerHTML = `<button class="cx-x" data-pt-x aria-label="Close">✕</button><h2>Choose your portrait</h2><p class="meta">Characters of ${MYTHOS[MYTHO]} mythology. Switch mythology to see the others.</p><div class="pf-gal">${D.personnages.map(p => `<button data-pt="${esc(p.id)}" class="${J.av === p.id ? 'on' : ''}" aria-pressed="${J.av === p.id}">${avatar(p.id)}<span>${esc(p.nom)}</span></button>`).join('')}</div>`; d.showModal(); return;
  }
  const p = e.target.closest('[data-pt]'); if (p) { J.av = p.dataset.pt; saveJ(); d.close(); document.querySelector('[data-portrait]').innerHTML = avatarVif(J.av); return; }
  if (e.target === d || e.target.closest('[data-pt-x]')) d.close();
});
app.addEventListener('keydown', e => {
  const o = e.target.closest?.('[data-ong]'), s = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (!o || !s) return;
  const L = Object.keys(PRO_ONG), k = L[(L.indexOf(o.dataset.ong) + s + L.length) % L.length]; onglet(k); document.getElementById('ong-' + k).focus();
});
app.addEventListener('toggle', e => { if (e.target.matches?.('details.pf-reg')) PRO_OUV[e.target.open ? 'add' : 'delete'](e.target.id); }, true);
