// 直笛小樂手 離線快取 v2.10.3（只管 recorder-buddy 開頭的頁面，不影響其他遊戲）
const CACHE = "recorder-buddy-v2.10.3";
const CORE = ["./recorder-buddy.html", "./recorder-manifest.json", "./recorder-icon-192.png", "./recorder-icon-512.png"];
const CDN = ["fonts.googleapis.com", "fonts.gstatic.com", "cdn.jsdelivr.net", "storage.googleapis.com"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("recorder-buddy-") && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const req = e.request;
  if(req.method !== "GET") return;
  const url = new URL(req.url);
  // 字型、手部辨識模型：有快取就用快取
  if(CDN.includes(url.hostname)){
    e.respondWith(caches.open(CACHE).then(async c => {
      const hit = await c.match(req);
      if(hit) return hit;
      const res = await fetch(req);
      if(res.ok || res.type === "opaque") c.put(req, res.clone());
      return res;
    }));
    return;
  }
  // 自己的檔案：先抓網路上最新版，沒網路才用快取
  if(url.origin === location.origin && CORE.some(p => url.pathname.endsWith(p.slice(1)))){
    e.respondWith(fetch(req).then(res => {
      const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); return res;
    }).catch(() => caches.match(req, {ignoreSearch:true})));
  }
});
