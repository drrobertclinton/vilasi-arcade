/* Vilasi Arcade service worker: makes repeat visits fast.
   - Pages (html): network first, so an update always shows up; the saved copy is used if the network is slow or down.
   - Versioned files (?v=...), fonts and three.js: saved on first use, then served from the saved copy (a new ?v= is a new file).
   - Thumbnails (no version): shown from the saved copy right away and refreshed in the background.
   Multiplayer and everything else on other sites is never touched. Bump CACHE to throw away every saved copy. */
const CACHE='va-v1';
const THREE_URL='https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js';
const SLOW_MS=4000;

self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(
  caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));

function save(req,res){if(res&&(res.ok||res.type==='opaque')){const c=res.clone();caches.open(CACHE).then(ch=>ch.put(req,c)).catch(()=>{});}return res;}

function networkFirst(req){
  return new Promise(ok=>{
    let done=false;
    const fall=()=>caches.match(req).then(m=>{if(m&&!done){done=true;ok(m);}});
    const t=setTimeout(fall,SLOW_MS);
    fetch(req).then(res=>{clearTimeout(t);if(!done){done=true;ok(save(req,res));}else save(req,res);},()=>{clearTimeout(t);caches.match(req).then(m=>{if(!done){done=true;ok(m||Response.error());}});});
  });
}
function cacheFirst(req){
  return caches.match(req).then(m=>m||fetch(req).then(res=>save(req,res)));
}
function staleWhileRevalidate(req){
  return caches.match(req).then(m=>{const net=fetch(req).then(res=>save(req,res),()=>m||Response.error());return m||net;});
}

self.addEventListener('fetch',e=>{
  const req=e.request;if(req.method!=='GET')return;
  const url=new URL(req.url);
  if(url.href===THREE_URL){e.respondWith(cacheFirst(req));return;}
  if(url.origin!==self.location.origin)return;
  if(req.mode==='navigate'||req.destination==='document'||url.pathname.endsWith('.html')||url.pathname.endsWith('/')){e.respondWith(networkFirst(req));return;}
  if(url.pathname.endsWith('/sw.js'))return;
  if(url.search.indexOf('v=')>=0||/\/fonts\//.test(url.pathname)){e.respondWith(cacheFirst(req));return;}
  if(/\/thumbs\//.test(url.pathname)){e.respondWith(staleWhileRevalidate(req));return;}
});
