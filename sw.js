const CACHE_NAME = 'blueprint-journal-v1';
const urlsToCache = [
  './',
  './index.html',
  './manifest.json',
  'https://cdn.jsdelivr.net/npm/chart.js'
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then(cache => cache.addAll(urlsToCache))
  );
  self.skipWaiting();
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(cacheNames => {
      return Promise.all(
        cacheNames.map(cacheName => {
          if (cacheName !== CACHE_NAME) {
            return caches.delete(cacheName);
          }
        })
      );
    })
  );
  self.clients.claim();
});

self.addEventListener('fetch', event => {
  // Ne pas cacher les appels à l'API Fitbit
  if (event.request.url.includes('api.fitbit.com')) {
    return;
  }
  
  event.respondWith(
    caches.match(event.request)
      .then(response => {
        if (response) {
          return response; // Cache hit
        }
        return fetch(event.request);
      })
  );
});

// Gestion des notifications locales simulées (Attention: peut être suspendu par le système sur mobile)
let notificationTimer = null;
let lastNotified = {};

self.addEventListener('message', event => {
  if (event.data && event.data.type === 'START_NOTIFICATIONS') {
    if (!notificationTimer) {
      notificationTimer = setInterval(checkAndShowNotifications, 60000); // Vérifie chaque minute
    }
  }
});

function checkAndShowNotifications() {
  const now = new Date();
  const timeString = `${now.getHours().toString().padStart(2, '0')}h${now.getMinutes().toString().padStart(2, '0')}`;
  
  // Tableau des alertes programmées
  const schedule = {
    '07h30': "🌅 Lumière naturelle + 4 œufs.",
    '12h30': "🥚 Rappel midi : 4 œufs restants, sardines, patate douce",
    '17h45': "⏰ Dernier repas dans 45 minutes (18h30)",
    '18h20': "🍽️ DERNIER REPAS : dans 10 minutes. Après : zéro calorie.",
    '20h15': "📵 Écrans OFF dans 15 minutes. Prépare Differine + Élastiques + Magnésium.",
    '21h00': "💊 Zinc + Magnésium + Protocole sommeil. Remplis ton journal.",
    '21h15': "🌙 Dodo dans 15 minutes. Chambre froide. Noir total. Respiration 5,5s."
  };

  if (schedule[timeString] && !lastNotified[timeString]) {
    self.registration.showNotification("Blueprint Journal", {
      body: schedule[timeString],
      icon: "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' fill='%230a0a0a'/><text x='50' y='65' font-size='50' text-anchor='middle' fill='%23c9a84c'>B</text></svg>",
      vibrate: [200, 100, 200]
    });
    
    lastNotified[timeString] = true;
    
    // Réinitialise le statut le jour suivant
    setTimeout(() => {
      lastNotified[timeString] = false;
    }, 120000); // On reset après 2 min pour être sûr qu'on ne re-notifie pas aujourd'hui
  }
}
