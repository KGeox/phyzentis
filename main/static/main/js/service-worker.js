const CACHE = 'phyzentis-public-v1';
const PAGES = ["/", "/simulations/", "/pendulum/", "/string/", "/double_slit/", "/circular_motion/", "/h_circular_motion/", "/banked_track/", "/photoelectric/", "/atoms/", "/weightlessness/", "/heat_conduction/", "/sim/projectile-motion/", "/sim/newtons-laws/", "/sim/momentum-collisions/", "/sim/work-energy-power/", "/sim/gravity-orbits/", "/sim/progressive-waves/", "/sim/wave-superposition/", "/sim/stationary-waves/", "/sim/refraction-tir/", "/sim/diffraction/", "/sim/electric-fields/", "/sim/rc-capacitor/", "/sim/dc-circuits/", "/sim/magnetic-force/", "/sim/induction/", "/sim/kinetic-gas/", "/sim/specific-heat/", "/sim/radioactive-decay/", "/sim/binding-energy/", "/sim/atomic-spectra/"];
const ASSETS = ["/static/main/css/physim.css", "/static/main/js/physics-core.js", "/static/main/js/physim-tools.js", "/static/main/js/new-simulations.js", "/static/main/js/theme-picker.js"];
self.addEventListener('install', event => {
  event.waitUntil(caches.open(CACHE).then(cache => cache.addAll(
    [...PAGES, ...ASSETS].map(path => new Request(path, {credentials: 'omit'}))
  )).then(() => self.skipWaiting()));
});
self.addEventListener('activate', event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(keys
    .filter(key => key.startsWith('phyzentis-public-') && key !== CACHE)
    .map(key => caches.delete(key)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', event => {
  const request = event.request;
  const url = new URL(request.url);
  if (request.method !== 'GET' || url.origin !== self.location.origin) return;
  if (url.search || ![...PAGES, ...ASSETS].includes(url.pathname)) return;
  event.respondWith(fetch(request).catch(() => caches.match(url.pathname)));
});
