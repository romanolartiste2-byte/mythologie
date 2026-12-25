// Hors ligne : l'appli et toutes les données sont gardées dès l'installation ;
// les images sont gardées à la première vue, ou toutes d'un coup avec le bouton « Download for offline ».
const C = 'mimir-v95';
const IMG = 'mimir-img';   // gardé d'une version à l'autre : les images changent rarement
const EXT = 'mimir-ext';   // polices Google
const LISTE = 'data/hors-ligne.json';

async function installer() {
  const c = await caches.open(C);
  let coeur = ['./', 'index.html', 'css/style.css', 'js/mythos.js', 'js/app.js', 'js/progression.js', 'js/boutique.js', 'js/plus.js', 'js/duel.js', 'js/audio.js', 'js/carte.js', 'js/galerie.js', 'js/tour.js', 'js/traque.js', 'js/collection.js', 'js/confort.js', 'js/exercices.js', 'js/sync.js', 'js/voix.js', 'js/profil.js', 'js/anim.js', 'js/hud.js', 'js/semaine.js', 'js/cartes.js', 'css/carte.css', 'manifest.webmanifest', LISTE];
  try { coeur = [...new Set([...coeur, ...(await (await fetch(LISTE, { cache: 'no-store' })).json()).coeur])]; } catch (e) {}
  // Un fichier en erreur ne doit pas bloquer tout le reste.
  await Promise.all(coeur.map(u => fetch(u, { cache: 'no-store' }).then(r => { if (!r.ok) throw 0; return c.put(u, r); }).catch(async () => { const v = await caches.match(u); if (v) await c.put(u, v); })));
}
self.addEventListener('install', e => e.waitUntil(installer().then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys()
  .then(ks => Promise.all(ks.filter(k => ![C, IMG, EXT].includes(k)).map(k => caches.delete(k))))
  .then(() => caches.open(IMG)).then(c => Promise.all(['nord-voyage', 'nord-combat', 'grec-voyage', 'grec-combat', 'grec-foyer'].map(n => c.delete(new URL(`son/${n}.mp3`, self.registration.scope).href)))) // anciennes musiques
  .then(() => caches.open(IMG)).then(async c => { for (const r of await c.keys()) if (r.url.includes('/img/anim/')) await c.delete(r); }) // anciennes animations
  .then(() => self.clients.claim())));

// La miniature et la grande image se remplacent l'une l'autre si une seule est gardée.
const jumelle = p => p.endsWith('-800.jpg') ? p.replace(/-800\.jpg$/, '.jpg') : p.replace(/\.jpg$/, '-800.jpg');

async function image(req) {
  const c = await caches.open(IMG);
  // les dessins de l'appli viennent avec chaque version : ils passent avant les images déjà vues
  const vu = (await (await caches.open(C)).match(req, { ignoreSearch: true })) || (await c.match(req, { ignoreSearch: true }));
  if (vu) return vu;
  try {
    const r = await fetch(req);
    if (r.ok) c.put(req, r.clone());
    return r;
  } catch (e) {
    return (await c.match(new URL(jumelle(new URL(req.url).pathname), req.url).href)) || Response.error();
  }
}

// Réseau très faible (métro, train) : après 3 s sans réponse, on sert la copie gardée,
// puis on la sert tout de suite pendant une minute. Le réseau continue derrière et met la copie à jour.
let lent = 0;
async function reseauDabord(req) {
  const c = await caches.open(C);
  const vu = (await c.match(req, { ignoreSearch: true })) || (req.mode === 'navigate' && await c.match('index.html'));
  const net = fetch(req).then(r => { lent = 0; if (r.ok) c.put(req, r.clone()); return r; });
  try {
    if (!vu) return await net;
    let trop; const attente = new Promise(f => { trop = setTimeout(() => { lent = Date.now() + 6e4; f(vu); }, Date.now() < lent ? 0 : 3000); });
    return await Promise.race([net, attente]).finally(() => clearTimeout(trop));
  } catch (e) {
    if (vu) return vu;
    return Response.error();
  }
}

async function police(req) {
  const c = await caches.open(EXT);
  const vu = await c.match(req);
  if (vu) return vu;
  const net = fetch(req).then(r => { if (r.ok || r.type === 'opaque') c.put(req, r.clone()); return r; });
  return Promise.race([net, new Promise(f => setTimeout(() => f(Response.error()), 3000))]); // une police ne doit jamais bloquer l'ouverture
}

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const u = new URL(e.request.url);
  if (/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)) return e.respondWith(police(e.request));
  if (u.origin !== location.origin) return;
  if (/\/(img|son)\//.test(u.pathname)) return e.respondWith(image(e.request));
  e.respondWith(reseauDabord(e.request));
});
