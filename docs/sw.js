
const CACHE = 'today-shell-v185';
const SHELL = ['/Daily-Journal-App/manifest.json', '/Daily-Journal-App/icons/icon.svg',
               '/Daily-Journal-App/icons/icon.svg', '/Daily-Journal-App/icons/icon.svg'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL))
    .then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(
    keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  // Pages, API and everything else: network only, never cached,
  // so the app can never show a stale page.
  if (e.request.method !== 'GET' || !SHELL.includes(url.pathname)) return;
  e.respondWith(caches.match(e.request).then(hit => hit || fetch(e.request)));
});
