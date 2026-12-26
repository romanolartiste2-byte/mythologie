// Hors ligne : l'appli et toutes les données sont gardées dès l'installation ;
// les images sont gardées à la première vue, ou toutes d'un coup avec le bouton « Download for offline ».
const C = 'mimir-v101';
const IMG = 'mimir-img';   // gardé d'une version à l'autre : les images changent rarement
const EXT = 'mimir-ext';   // polices Google
const LISTE = 'data/hors-ligne.json';

async function installer() {
  const deja = (await caches.keys()).some(k => k.startsWith('mimir-v') && k !== C);
  const c = await caches.open(C);
  let coeur = ['./', 'index.html', 'css/style.css', 'js/mythos.js', 'js/app.js', 'js/progression.js', 'js/boutique.js', 'js/plus.js', 'js/duel.js', 'js/audio.js', 'js/carte.js', 'js/galerie.js', 'js/tour.js', 'js/traque.js', 'js/collection.js', 'js/confort.js', 'js/exercices.js', 'js/sync.js', 'js/voix.js', 'js/profil.js', 'js/anim.js', 'js/hud.js', 'js/semaine.js', 'js/cartes.js', 'css/carte.css', 'manifest.webmanifest', LISTE];
  try { coeur = [...new Set([...coeur, ...(await (await fetch(LISTE, { cache: 'no-store' })).json()).coeur])]; } catch (e) {}
  // Un fichier en erreur ne doit pas bloquer tout le reste. Mais si le réseau coupe pendant une mise à jour,
  // on garde l'ancienne version entière (le navigateur réessaiera) au lieu de mélanger les deux.
  await Promise.all(coeur.map(u => fetch(u, { cache: 'no-store' }).then(r => { if (!r.ok) throw 0; return c.put(u, r); }).catch(async e => { if (deja && e !== 0) throw e; const v = await caches.match(u); if (v) await c.put(u, v); })));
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
  if (faible || essai) { const j = await c.match(new URL(jumelle(new URL(req.url).pathname), req.url).href); if (j) return j; }
  try {
    // une image qui n'arrive jamais ne doit pas boucher la connexion
    const k = new AbortController(), fin = setTimeout(() => k.abort(), 8000);
    const r = await fetch(req, { signal: k.signal }).finally(() => clearTimeout(fin));
    if (r.ok) c.put(req, r.clone());
    return r;
  } catch (e) {
    return (await c.match(new URL(jumelle(new URL(req.url).pathname), req.url).href)) || Response.error();
  }
}

// Connexion faible (métro, train) : après 1,2 s sans réponse complète, on sert la copie gardée. Un petit essai
// vérifie alors le réseau : s'il est vraiment faible, tout vient de la copie, sans rien télécharger, jusqu'à ce que
// la page (js/app.js, « Connexion faible ») annonce que la connexion est revenue.
const ATTENTE = 1200;
let faible = false, essai = null;
const direFaible = async v => { faible = v; for (const c of await self.clients.matchAll({ includeUncontrolled: true })) c.postMessage({ faible: v }); };
const verifier = () => essai ||= Promise.race([
  fetch('manifest.webmanifest?sonde=' + Date.now(), { cache: 'no-store', signal: AbortSignal.timeout(1500) }).then(r => r.text()).then(() => true, () => false),
  new Promise(f => setTimeout(() => f(false), 1500)),
]).then(ok => { essai = null; if (!ok && !faible) return direFaible(true); });
self.addEventListener('message', e => { if (e.data && 'faible' in e.data) faible = !!e.data.faible; });

async function reseauDabord(req) {
  const c = await caches.open(C);
  const vu = (await c.match(req, { ignoreSearch: true })) || (req.mode === 'navigate' && await c.match('index.html'));
  if (vu && (faible || essai)) return vu;
  // la réponse compte comme arrivée quand tout le fichier est là, pas seulement son début
  const k = new AbortController();
  const net = fetch(req, vu ? { signal: k.signal } : undefined).then(async r => { if (r.ok) await c.put(req, r.clone()); return r; });
  if (!vu) return net.catch(() => Response.error());
  let trop; const attente = new Promise(f => { trop = setTimeout(() => { verifier(); f(vu); k.abort(); }, ATTENTE); });
  return Promise.race([net.catch(() => { verifier(); return vu; }), attente]).finally(() => clearTimeout(trop));
}

async function police(req) {
  const c = await caches.open(EXT);
  const vu = await c.match(req);
  if (vu) return vu;
  if (faible) return Response.error();
  const net = fetch(req).then(r => { if (r.ok || r.type === 'opaque') c.put(req, r.clone()); return r; });
  return Promise.race([net, new Promise(f => setTimeout(() => f(Response.error()), 3000))]); // une police ne doit jamais bloquer l'ouverture
}

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const u = new URL(e.request.url);
  if (/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)) return e.respondWith(police(e.request));
  if (u.origin !== location.origin || u.searchParams.has('sonde')) return;
  if (/\/(img|son)\//.test(u.pathname)) return e.respondWith(image(e.request));
  e.respondWith(reseauDabord(e.request));
});
