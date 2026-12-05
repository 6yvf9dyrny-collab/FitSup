const CACHE = "fitsup-v106";
const PREFIX = "fitsup-";
const FILES = ["./", "./index.html", "./esercizi.json", "./fumo.jpg", "./fonts/BebasNeue-latin.woff2", "./manifest.webmanifest", "./credits.txt", "./icon-192.png", "./icon-512.png", "./icon-maskable-512.png", "./corpo/fronte-addome.png", "./corpo/fronte-adduttori.png", "./corpo/fronte-avambracci.png", "./corpo/fronte-bicipiti.png", "./corpo/fronte-dentato.png", "./corpo/fronte-femorali.png", "./corpo/fronte-glutei.png", "./corpo/fronte-lombari.png", "./corpo/fronte-petto.png", "./corpo/fronte-polpacci.png", "./corpo/fronte-quadricipiti.png", "./corpo/fronte-schiena.png", "./corpo/fronte-deltoidi-anteriori.png", "./corpo/fronte-deltoidi-laterali.png", "./corpo/fronte-tricipiti.png", "./corpo/fronte.png", "./corpo/retro-addome.png", "./corpo/retro-adduttori.png", "./corpo/retro-avambracci.png", "./corpo/retro-dentato.png", "./corpo/retro-femorali.png", "./corpo/retro-glutei.png", "./corpo/retro-lombari.png", "./corpo/retro-polpacci.png", "./corpo/retro-quadricipiti.png", "./corpo/retro-schiena.png", "./corpo/retro-deltoidi-laterali.png", "./corpo/retro-deltoidi-posteriori.png", "./corpo/retro-trapezio.png", "./corpo/retro-tricipiti.png", "./corpo/retro.png", "./corpo/bicipiti.png", "./corpo/bicipiti-capo-lungo.png", "./corpo/bicipiti-capo-breve.png", "./corpo/bicipiti-brachiale.png"];
self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
// «anim-fitsup» era la cache delle animazioni 3D della vecchia Guida: si libera lo spazio
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => (k.indexOf(PREFIX) === 0 && k !== CACHE) || k === "anim-fitsup").map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  if (new URL(e.request.url).pathname.indexOf("/api/") === 0) return; // l'API va sempre in rete
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(r => r || fetch(e.request)));
});
