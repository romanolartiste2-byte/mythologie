/* ---------- Synchronisation entre appareils ----------
   La progression est gardée dans un gist secret du compte GitHub du joueur (gratuit, sans serveur à nous).
   La clé GitHub reste dans cet appareil : elle n'entre jamais dans les sauvegardes, les liens ou le gist. */
const SY = { cle: 'mytho-sync', api: 'https://api.github.com/gists', fic: 'mythbound-save.json', run: null, ouvert: false };
const syLire = () => { try { return JSON.parse(localStorage.getItem(SY.cle)); } catch (e) { return null; } };
const syEcrire = o => { try { if (o) localStorage.setItem(SY.cle, JSON.stringify(o)); else localStorage.removeItem(SY.cle); } catch (e) {} };
const SY_CLES = () => ['mytho-joueur-v1', ...Object.keys(MYTHOS).map(m => `mytho-${m}-v1`)];
const SY_LOCAL = ['son', 'vol', 'sauv']; // réglages propres à chaque appareil

function syEtat() { // ce qui est partagé, lu dans la mémoire de l'appareil
  save(); saveJ(); const d = {};
  SY_CLES().forEach(k => { const v = localStorage.getItem(k); if (v) d[k] = JSON.parse(v); });
  SY_LOCAL.forEach(k => delete d['mytho-joueur-v1']?.[k]); return d;
}

/* Fusion à trois : b = dernier état commun, l = ici, r = ailleurs. */
const egal = (a, b) => { if (a === b) return true; if (!a || !b || typeof a !== 'object' || typeof b !== 'object' || Array.isArray(a) !== Array.isArray(b)) return false; const x = Object.keys(a), y = Object.keys(b); return x.length === y.length && x.every(k => k in b && egal(a[k], b[k])); };
const SOMME = /^(xp|pts|monnaie|bourse|temps|bonnes|boss|quetes|qsj|revues|ouverts|bonusPack|eclat|wins|talPool|pontsPool|flawless|packs|echosParfait)$/;
const SOMME_CH = /\/(stats|objets|pontsPaye|qs|jours|stat2|semaine\/c)\/|\/tcg\/c\/[^/]+\/(n|s|xp)$|\/tableaux\/n$|\/duel\/[vd]$/;
const BLOC = /^(run|tq|epoRun|deck|equipe|choix|combat|titre|nom)$/;
function fus(b, l, r, ch = '') {
  if (b !== undefined && egal(r, b)) return l;
  if (b !== undefined && egal(l, b)) return r;
  const k = ch.split('/').pop(), somme = b !== undefined && (SOMME.test(k) || SOMME_CH.test(ch));
  if (egal(l, r) && (b === undefined || (typeof l !== 'object' && !somme))) return l; // +10 ici et +10 ailleurs font +20
  if (l === undefined || l === null || l === '') return r ?? l;
  if (r === undefined || r === null || r === '') return l;
  if (BLOC.test(k)) return b === undefined ? r : l;
  if (typeof l === 'number' && typeof r === 'number') {
    if (/\/records\//.test(ch)) return Math.min(l, r);
    return somme ? Math.max(0, l + r - (Number(b) || 0)) : Math.max(l, r);
  }
  if (typeof l !== typeof r || typeof l !== 'object') return typeof l === 'boolean' && k !== 'pop' && k !== 'gravures' ? l || r : b === undefined ? r : l;
  if (Array.isArray(l) && Array.isArray(r)) {
    if (l.length === r.length && l.length && (typeof l[0] === 'object' || SOMME_CH.test(ch + '/'))) return l.map((x, i) => fus(b?.[i], x, r[i], ch + '/' + i));
    if (typeof l[0] === 'object' || typeof r[0] === 'object') return l;
    const B = new Set(b || []); return [...new Set([...l, ...r])].filter(x => !B.has(x) || (l.includes(x) && r.includes(x)));
  }
  if (Array.isArray(l) !== Array.isArray(r)) return l;
  const t = 'jour' in l || 'jour' in r ? 'jour' : k === 'semaine' ? 'n' : ''; // un compteur du jour ne se mélange pas à celui de la veille
  if (t && l[t] !== r[t] && !['exped', 'survie'].includes(k)) return (l[t] ?? -1) > (r[t] ?? -1) ? l : r;
  const o = {}; new Set([...Object.keys(l), ...Object.keys(r)]).forEach(x => { const v = fus(b?.[x], l[x], r[x], ch + '/' + x); if (v !== undefined) o[x] = v; });
  return o;
}
function syFusion(b, l, r) {
  const jo = 'mytho-joueur-v1', o = {}; SY_CLES().forEach(k => { const v = fus(b?.[k], l[k], r[k], ''); if (v !== undefined) o[k] = v; });
  Object.keys(MYTHOS).forEach(m => { // New Game+ : portes et talents repartent de zéro, on suit l'appareil le plus avancé
    const k = `mytho-${m}-v1`, pl = l[k]?.prestige || 0, pr = r[k]?.prestige || 0; if (pl === pr) return;
    const g = pl > pr ? l : r; o[k] = { ...o[k], prestige: g[k].prestige, talents: g[k].talents, talPool: g[k].talPool, fin: g[k].fin };
    const G = { ...o[jo].gates }; Object.keys(G).forEach(x => { if (x.startsWith(m + ':')) delete G[x]; }); Object.entries(g[jo]?.gates || {}).forEach(([x, v]) => { if (x.startsWith(m + ':')) G[x] = v; }); o[jo] = { ...o[jo], gates: G };
  });
  if (b?.[jo] && o[jo]) { const n = x => ptsStat(niveau(x[jo]?.xp || 0).L), plus = n(o) - (n(l) + n(r) - n(b)); if (plus && !egal(o[jo], l[jo]) && !egal(o[jo], r[jo])) o[jo] = { ...o[jo], pts: Math.max(0, (o[jo].pts || 0) + plus) }; }
  return o;
}

/* Échanges avec GitHub */
async function syApi(chemin, opt = {}, cle = syLire()?.t) {
  const r = await fetch(SY.api + chemin, { cache: 'no-store', ...opt, headers: { Accept: 'application/vnd.github+json', Authorization: 'Bearer ' + cle } });
  if (!r.ok) throw Object.assign(new Error('HTTP ' + r.status), { code: r.status });
  return r.json();
}
const syB64 = o => { let s = ''; for (let i = 0; i < o.length; i += 8192) s += String.fromCharCode(...o.subarray(i, i + 8192)); return btoa(s); };
async function syPaquet(d, id) { return JSON.stringify({ files: { [SY.fic]: { content: JSON.stringify({ app: 'mythbound', v: 1, id, date: Date.now(), g: syB64(await flux(new TextEncoder().encode(JSON.stringify(d)), new CompressionStream('gzip'))) }) } } }); }
async function syOuvre(gist) {
  const p = JSON.parse(gist.files?.[SY.fic]?.content || 'null'); if (p?.app !== 'mythbound') throw new Error('format');
  const d = JSON.parse(new TextDecoder().decode(await flux(Uint8Array.from(atob(p.g), c => c.charCodeAt(0)), new DecompressionStream('gzip'))));
  if (!propre(d) || typeof d?.['mytho-joueur-v1'] !== 'object') throw new Error('format');
  return { id: p.id, d };
}
const SY_CALME = /^(accueil|parcours|histoires|personnages|jeux|boutique|statut|collections|galerie|stats|quetes|cartes.*|frise|runes|sources|glossaire|talents|reliques|succes)?$/;
const syCalme = () => SY_CALME.test(location.hash.slice(1)) && !document.querySelector('dialog[open]') && !['INPUT', 'SELECT'].includes(document.activeElement?.tagName);

// Rend true si la page va se recharger avec la progression venue d'ailleurs.
async function syFaire(debut) {
  const c = syLire(); if (!c?.t || !c.g || GEL) return false;
  const brut = await syApi('/' + c.g), ailleurs = await syOuvre(brut), b = c.att && c.att.id === ailleurs.id ? c.att.d : c.b, l = syEtat();
  const neuf = !b || !egal(ailleurs.d, b);
  if (!neuf && egal(l, b)) { syEcrire({ ...c, b, att: null, ok: Date.now(), err: '' }); return false; }
  if (neuf && (!debut || SY.ouvert) && !syCalme()) return false; // jamais au milieu d'une partie : on réessaie à la prochaine page
  let m = neuf ? syFusion(b, l, ailleurs.d) : l;
  if (!egal(m, ailleurs.d)) {
    const id = crypto.randomUUID(); syEcrire({ ...c, b, att: { id, d: l } }); // si la réponse se perd, on saura que l'envoi est arrivé
    const g = await syApi('/' + c.g, { method: 'PATCH', body: await syPaquet(m, id) }), v = g?.history?.[1]?.version;
    if (v && brut.history?.[0] && v !== brut.history[0].version) { // un autre appareil a écrit entre la lecture et l'envoi : on reprend aussi ses gains
      const o = await syOuvre(await syApi(`/${c.g}/${v}`)), id2 = crypto.randomUUID();
      m = syFusion(ailleurs.d, m, o.d); syEcrire({ ...c, b, att: { id: id2, d: l } });
      await syApi('/' + c.g, { method: 'PATCH', body: await syPaquet(m, id2) });
    }
  }
  if (!syLire()?.t) return false;
  if (egal(m, l)) { syEcrire({ ...c, b: m, att: null, ok: Date.now(), err: '' }); return false; }
  const fin = syFusion(l, syEtat(), m); // ce qui a bougé ici pendant l'envoi
  if (localStorage.getItem('mytho-secours') === null) localStorage.setItem('mytho-secours', JSON.stringify(paquetSave()));
  GEL = true; const ici = J;
  SY_CLES().forEach(k => { if (fin[k]) localStorage.setItem(k, JSON.stringify(k === 'mytho-joueur-v1' ? { ...fin[k], ...Object.fromEntries(SY_LOCAL.filter(x => x in ici).map(x => [x, ici[x]])) } : fin[k])); });
  syEcrire({ ...c, b: m, att: null, ok: Date.now(), err: '' });
  sessionStorage.setItem('mytho-sync-vu', '1'); location.reload(); return true;
}
function sync(debut) {
  if (SY.run) return SY.run; if (!syLire()?.t || !navigator.onLine) return Promise.resolve(false);
  return SY.run = syFaire(debut).catch(e => { const c = syLire(); if (c) syEcrire({ ...c, err: e.code === 401 ? 'cle' : e.code === 404 ? 'perdu' : e.message === 'format' ? 'format' : 'reseau' }); return false; }).finally(() => { SY.run = null; syAffiche(); });
}
// Au démarrage : on prend d'abord la progression des autres appareils (2,5 s au plus, sinon l'appli s'ouvre quand même).
async function syncDemarrage() {
  if (sessionStorage.getItem('mytho-sync-vu')) { sessionStorage.removeItem('mytho-sync-vu'); setTimeout(() => toast('Progress synced from your other device.'), 900); }
  if (location.hash.startsWith('#save=')) return false;
  const r = await Promise.race([sync(true), new Promise(f => setTimeout(() => f(false), 2500))]); SY.ouvert = true; return r;
}
const syBouge = () => { const c = syLire(); if (!c?.t) return false; const x = syEtat(), sans = d => ({ ...d, 'mytho-joueur-v1': { ...d?.['mytho-joueur-v1'], temps: 0 } }); return !c.b || !egal(sans(x), sans(c.b)); };
document.addEventListener('visibilitychange', () => { if (document.hidden ? syBouge() : true) sync(); });
addEventListener('online', () => sync());
addEventListener('hashchange', () => setTimeout(() => { if (syCalme() && syBouge()) sync(); }, 1500));
setInterval(() => { if (!document.hidden && syBouge()) sync(); }, 6e4);

/* Panneau de la page Status */
const SY_ERR = { cle: 'GitHub refused the key: it was deleted or has expired. Disconnect, then connect again with a new key.', perdu: 'The online save no longer exists. Disconnect, then connect again to make a new one.', format: 'The online save cannot be read. Your progress here is safe.', reseau: 'The last sync did not go through. It will try again by itself.' };
function sySituation() {
  const c = syLire(), s = c?.ok ? Math.round((Date.now() - c.ok) / 1000) : null;
  return c.err ? `<p class="alerte">${SY_ERR[c.err]}</p>` : `<p class="meta">✓ Connected. Last sync: ${s === null ? 'not yet' : s < 60 ? 'just now' : s < 3600 ? Math.round(s / 60) + ' min ago' : new Date(c.ok).toLocaleString('en-GB')}.</p>`;
}
function panneauSync() {
  const c = syLire();
  if (c?.t) return `<h2 id="sync">Automatic sync</h2><div id="syE" role="status">${sySituation()}</div><p>Your progress follows you by itself on every connected device. Online save: <b>${esc(String(c.g).slice(0, 6))}</b> (this code must be the same on all your devices).</p><p class="hl-btns"><button class="btn" data-sy="go">Sync now</button><button class="btn sec" data-sy="off">Disconnect this device</button></p>`;
  return `<h2 id="sync">Automatic sync</h2><p>Your phone and your computer always show the same progress, by themselves. It is free: the save is kept in your own GitHub account. Set it up once on each device:</p>
    <ol class="sy-et"><li><a class="btn sec" href="https://github.com/settings/tokens/new?scopes=gist&amp;description=${encodeURIComponent(`Mythbound sync ${matchMedia('(pointer:coarse)').matches ? 'phone' : 'computer'} ${Date.now().toString(36).slice(-5)}`)}" target="_blank" rel="noopener">Create a key on GitHub</a><br>Leave only “gist” ticked, set the expiration to “No expiration”, then press “Generate token”.</li><li>Copy the key and paste it here: <span class="sy-l"><input id="syK" type="password" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="ghp_…" aria-label="GitHub key"><button class="btn" data-sy="on">Connect</button></span></li></ol>
    <p class="meta">Never send this key to anyone and never paste it in a chat. It stays on this device, and it can only reach your gists. The save is in a secret gist: it is not listed publicly, but someone who had its address could read your game progress.</p>`;
}
function syAffiche() { const e = document.getElementById('syE'); if (e && syLire()?.t) e.innerHTML = sySituation(); }
app.addEventListener('click', async e => {
  const b = e.target.closest('[data-sy]'), a = b?.dataset.sy; if (!a) return;
  if (a === 'off') { if (confirm('Stop syncing this device? Your progress stays here and online.')) { syEcrire(null); route(); } return; }
  b.disabled = true;
  if (a === 'go') { if (await sync()) return; b.disabled = false; toast(syLire()?.err ? 'The sync did not go through.' : 'Everything is up to date.'); return; }
  const t = document.getElementById('syK').value.trim();
  if (!/^(ghp_|github_pat_)\w{20,}$/.test(t)) { b.disabled = false; toast('This does not look like a GitHub key. It starts with ghp_.'); return; }
  try {
    let g; for (let p = 1; p <= 10 && !g; p++) { const l = await syApi(`?per_page=100&page=${p}`, {}, t); g = l.filter(x => x.files?.[SY.fic]).sort((x, y) => x.created_at < y.created_at ? -1 : 1)[0]; if (l.length < 100) break; }
    const trouve = !!g;
    if (!g) { const d = syEtat(), id = crypto.randomUUID(); g = await syApi('', { method: 'POST', body: JSON.stringify({ description: 'Mythbound: game progress', public: false, ...JSON.parse(await syPaquet(d, id)) }) }, t); syEcrire({ t, g: g.id, b: d, ok: Date.now(), err: '' }); }
    else syEcrire({ t, g: g.id });
    document.activeElement?.blur(); route(); toast(trouve ? 'Your save was found. Syncing…' : 'Connected. A new online save was made.'); if (trouve) sync(true);
  } catch (x) { b.disabled = false; toast(x.code === 401 ? 'GitHub refused this key. Check that you copied all of it.' : x.code === 403 || x.code === 404 ? 'This key has no access to gists. Create it again with “gist” ticked.' : 'GitHub could not be reached. Try again in a moment.'); }
});
