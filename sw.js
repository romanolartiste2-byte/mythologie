// Hors ligne : l'appli et les données déjà vues restent disponibles sans réseau.
const C = 'mimir-v9';
const BASE = ['./', 'index.html', 'css/style.css', 'js/app.js', 'js/progression.js', 'manifest.webmanifest'];
self.addEventListener('install', e => e.waitUntil(caches.open(C).then(c => c.addAll(BASE)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  // Réseau d'abord (contenu à jour), cache en secours.
  e.respondWith(fetch(e.request).then(r => { const copie = r.clone(); caches.open(C).then(c => c.put(e.request, copie)); return r; }).catch(() => caches.match(e.request)));
});
