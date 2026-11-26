const CACHE='ammgroup-signature-v2';
const APP_SHELL=['/','/offline.html','/assets/styles.css','/assets/main.js','/assets/img/logo-symbole.webp','/assets/img/icon-192.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(APP_SHELL)));self.skipWaiting();});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k!==CACHE).map(k=>caches.delete(k)))));self.clients.claim();});
self.addEventListener('fetch',e=>{const target=new URL(e.request.url);if(e.request.method!=='GET'||target.origin!==self.location.origin||e.request.destination==='video'||target.pathname.startsWith('/assets/video/')||e.request.headers.has('range'))return;
  e.respondWith(fetch(e.request).then(response=>{if(response.ok){const copy=response.clone();caches.open(CACHE).then(cache=>cache.put(e.request,copy));}return response;}).catch(()=>caches.match(e.request).then(r=>r||(e.request.mode==='navigate'?caches.match('/offline.html'):Response.error()))));
});
