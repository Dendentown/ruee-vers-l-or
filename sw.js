/* La Ruée vers l'Or : service worker of the installed app.
   Pages and scripts: the network first (always the latest version), the saved copy when offline.
   Question images (packs): the saved copy first, so a level already played loads at once, even offline,
   and refreshed in the background. */
const CACHE = "ruee-v1";
const SHELL = ["./", "index.html", "tableau.html", "app.js", "data.js", "manifest.webmanifest",
  "lib/firebase-app-compat.js", "lib/firebase-database-compat.js", "lib/qrcode.js",
  "icons/icon-192.png", "icons/icon-512.png", "icons/apple-touch-icon.png", "icons/favicon-32.png"];
self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).catch(() => {}).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== "GET" || url.origin !== location.origin) return; // Firebase, fonts…: untouched
  const key = url.pathname.includes("/packs/") ? url.origin + url.pathname : req; // a pack is the same whatever its ?v=
  if (url.pathname.includes("/packs/")) {
    // the saved copy at once, refreshed in the background for next time
    e.respondWith(caches.open(CACHE).then(c => c.match(key).then(hit => {
      const net = fetch(req).then(r => { if (r.ok) c.put(key, r.clone()); return r; });
      if (hit) { e.waitUntil(net.catch(() => {})); return hit; }
      return net;
    })));
    return;
  }
  e.respondWith(fetch(req).then(r => {
    if (r.ok) { const cp = r.clone(); caches.open(CACHE).then(c => c.put(req, cp)); }
    return r;
  }).catch(() => caches.match(req, { ignoreSearch: true }).then(hit => hit || caches.match("index.html"))));
});
