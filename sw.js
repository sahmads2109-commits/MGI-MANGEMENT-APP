const C='mgi-app-v21-1.8.0';const F=['./','./index.html','./manifest.json','./icon-192.png','./icon-512.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(u=>new Request(u,{cache:'reload'})))));self.skipWaiting();});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()));});
function isPage(r){const u=new URL(r.url);return r.mode==='navigate'||u.pathname.endsWith('/')||u.pathname.endsWith('/index.html');}
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;
 if(isPage(r)){e.respondWith(fetch(r,{cache:'no-store'}).then(res=>{if(res&&res.ok){const cp=res.clone();caches.open(C).then(c=>c.put('./index.html',cp));}return res;}).catch(()=>caches.match('./index.html').then(m=>m||caches.match('./'))));return;}
 e.respondWith(caches.match(r,{ignoreSearch:true}).then(m=>m||fetch(r).then(res=>{if(res&&res.ok){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp));}return res;})));});
