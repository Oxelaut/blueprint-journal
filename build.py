def generate_html():
    css = """
:root {
  --bg-main: #0a0a0a;
  --bg-card: #111111;
  --bg-input: #1a1a1a;
  --accent-main: #c9a84c;
  --accent-secondary: #8B6914;
  --text-main: #ffffff;
  --text-secondary: #888888;
  --success: #22c55e;
  --warning: #f59e0b;
  --danger: #ef4444;
  --border: #333333;
}
* { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Inter', sans-serif; }
body { background: var(--bg-main); color: var(--text-main); line-height: 1.5; padding-bottom: 70px; overflow-x: hidden; }

/* LAYOUT */
.app-container { display: flex; flex-direction: column; min-height: 100vh; }
.content { flex: 1; padding: 20px; max-width: 800px; margin: 0 auto; width: 100%; }
.view { display: none; animation: fadeIn 0.2s ease; }
.view.active { display: block; }
@keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }

/* NAVIGATION */
.bottom-nav { position: fixed; bottom: 0; left: 0; width: 100%; background: var(--bg-card); display: flex; justify-content: space-around; padding: 10px 0; border-top: 1px solid var(--border); z-index: 100; }
.nav-item { display: flex; flex-direction: column; align-items: center; color: var(--text-secondary); text-decoration: none; font-size: 12px; cursor: pointer; transition: 0.2s; }
.nav-item.active { color: var(--accent-main); }
.nav-icon { font-size: 24px; margin-bottom: 4px; }
.top-bar { display: flex; justify-content: space-between; align-items: center; padding: 20px; background: var(--bg-card); border-bottom: 1px solid var(--border); }
.brand { font-weight: 800; font-size: 20px; color: var(--accent-main); }
.settings-icon { font-size: 24px; cursor: pointer; }

@media (min-width: 768px) {
  .bottom-nav { width: 200px; height: 100vh; flex-direction: column; justify-content: flex-start; top: 0; border-right: 1px solid var(--border); border-top: none; padding-top: 80px; }
  .nav-item { padding: 20px; font-size: 16px; flex-direction: row; }
  .nav-icon { margin-right: 15px; margin-bottom: 0; }
  body { padding-bottom: 0; padding-left: 200px; }
  .top-bar { padding-left: 220px; }
}

/* TYPOGRAPHY & COMPONENTS */
h1 { font-weight: 800; font-size: 28px; margin-bottom: 20px; }
h2 { font-weight: 700; font-size: 20px; margin: 20px 0 15px 0; color: var(--accent-main); border-bottom: 1px solid var(--border); padding-bottom: 5px;}
.card { background: var(--bg-card); border-radius: 16px; padding: 20px; margin-bottom: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.3); }
input, select, textarea { width: 100%; background: var(--bg-input); border: 1px solid var(--border); color: var(--text-main); padding: 12px; border-radius: 8px; margin-bottom: 15px; font-size: 16px; transition: 0.2s; }
input:focus, select:focus, textarea:focus { outline: none; border-color: var(--accent-main); }
button { width: 100%; background: var(--accent-main); color: #000; border: none; padding: 15px; border-radius: 8px; font-weight: 700; font-size: 16px; cursor: pointer; transition: 0.2s; margin-bottom: 15px; }
button:hover { background: var(--accent-secondary); }
button.secondary { background: var(--bg-input); color: var(--text-main); border: 1px solid var(--border); }
button.secondary:hover { background: var(--border); }
button.danger { background: var(--danger); color: #fff; }
button:disabled { opacity: 0.5; cursor: not-allowed; }

/* SLIDERS & RADIOS */
input[type=range] { -webkit-appearance: none; background: transparent; }
input[type=range]::-webkit-slider-thumb { -webkit-appearance: none; height: 20px; width: 20px; border-radius: 50%; background: var(--accent-main); cursor: pointer; margin-top: -8px; }
input[type=range]::-webkit-slider-runnable-track { width: 100%; height: 4px; cursor: pointer; background: var(--border); border-radius: 2px; }
.radio-group, .checkbox-group { display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 15px; }
.radio-group label, .checkbox-group label { background: var(--bg-input); padding: 10px 15px; border-radius: 8px; border: 1px solid var(--border); cursor: pointer; display: flex; align-items: center; gap: 10px; flex: 1; min-width: 120px; justify-content: center; transition: 0.2s; }
.radio-group input, .checkbox-group input { display: none; }
.radio-group input:checked + label, .checkbox-group input:checked + label { background: var(--accent-main); color: #000; border-color: var(--accent-main); font-weight: 700; }
.checklist label { justify-content: flex-start; text-align: left; }

/* SPECIFIC UI ELEMENTS */
.egg-counter { display: flex; align-items: center; justify-content: center; gap: 20px; font-size: 24px; margin-bottom: 15px; }
.egg-btn { width: 50px; height: 50px; padding: 0; border-radius: 25px; font-size: 24px; display: flex; align-items: center; justify-content: center; margin: 0; }
.nofap-display { text-align: center; }
.nofap-number { font-size: 64px; font-weight: 800; color: var(--accent-main); line-height: 1; }
.nofap-label { color: var(--text-secondary); font-size: 14px; margin-bottom: 15px; }

/* GAUGE */
.gauge-container { position: relative; width: 200px; height: 100px; overflow: hidden; margin: 0 auto 20px auto; }
.gauge-bg { width: 200px; height: 200px; border-radius: 50%; background: var(--bg-input); position: absolute; top: 0; left: 0; }
.gauge-fill { width: 200px; height: 200px; border-radius: 50%; background: var(--accent-main); position: absolute; top: 0; left: 0; transform-origin: center; transform: rotate(180deg); clip-path: polygon(0 50%, 100% 50%, 100% 100%, 0 100%); transition: transform 1s ease-out; }
.gauge-cover { width: 160px; height: 160px; border-radius: 50%; background: var(--bg-card); position: absolute; top: 20px; left: 20px; display: flex; align-items: flex-start; justify-content: center; padding-top: 20px;}
.gauge-score { font-size: 48px; font-weight: 800; line-height: 1; z-index: 2; }
.score-details { font-size: 14px; color: var(--danger); line-height: 1.4; }
.score-details div { margin-bottom: 5px; }

/* ALERTS */
.alert { padding: 15px; border-radius: 8px; margin-bottom: 15px; font-weight: 700; display: flex; gap: 10px; align-items: flex-start;}
.alert.red { background: rgba(239, 68, 68, 0.2); border: 1px solid var(--danger); color: var(--danger); }
.alert.yellow { background: rgba(245, 158, 11, 0.2); border: 1px solid var(--warning); color: var(--warning); }
.alert.green { background: rgba(34, 197, 94, 0.2); border: 1px solid var(--success); color: var(--success); }

/* CALENDAR */
.calendar-grid { display: grid; grid-template-columns: repeat(52, 12px); grid-template-rows: repeat(7, 12px); gap: 4px; overflow-x: auto; padding-bottom: 10px; }
.day-square { width: 12px; height: 12px; background: var(--bg-input); border-radius: 2px; cursor: pointer; }
.day-square:hover { outline: 1px solid #fff; }
.day-c0 { background: var(--bg-input); }
.day-c1 { background: var(--danger); }
.day-c2 { background: var(--warning); }
.day-c3 { background: #84cc16; }
.day-c4 { background: var(--success); }
.day-c5 { background: var(--accent-main); }
.calendar-wrapper { overflow-x: auto; }

/* MODAL */
.modal { display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.8); z-index: 1000; justify-content: center; align-items: center; }
.modal.active { display: flex; }
.modal-content { background: var(--bg-card); padding: 20px; border-radius: 16px; width: 90%; max-width: 500px; max-height: 90vh; overflow-y: auto; }
.close-modal { float: right; cursor: pointer; font-size: 24px; color: var(--text-secondary); }

/* MISC */
.flex-between { display: flex; justify-content: space-between; align-items: center; }
.text-small { font-size: 12px; color: var(--text-secondary); }
.badge { display: inline-block; padding: 4px 8px; border-radius: 4px; font-size: 12px; background: var(--bg-input); border: 1px solid var(--border); margin: 2px; }
.chart-container { position: relative; height: 250px; width: 100%; margin-bottom: 20px;}
.stats-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin-bottom: 20px; }
.stat-card { background: var(--bg-input); padding: 15px; border-radius: 8px; text-align: center; }
.stat-value { font-size: 24px; font-weight: 800; color: var(--accent-main); }
.stat-label { font-size: 12px; color: var(--text-secondary); }
"""

    html = """<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>Blueprint Journal</title>
    <link rel="manifest" href="manifest.json">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700;800&display=swap" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        {css}
    </style>
</head>
<body>

<div class="top-bar">
    <div class="brand">Blueprint Journal</div>
    <div class="settings-icon" onclick="App.navigate('settings')">⚙️</div>
</div>

<div class="app-container">
    <nav class="bottom-nav">
        <a class="nav-item active" onclick="App.navigate('today')" id="nav-today">
            <span class="nav-icon">☀️</span>
            <span>Aujourd'hui</span>
        </a>
        <a class="nav-item" onclick="App.navigate('week')" id="nav-week">
            <span class="nav-icon">📊</span>
            <span>Semaine</span>
        </a>
        <a class="nav-item" onclick="App.navigate('history')" id="nav-history">
            <span class="nav-icon">📅</span>
            <span>Historique</span>
        </a>
        <a class="nav-item" onclick="App.navigate('fitbit')" id="nav-fitbit">
            <span class="nav-icon">❤️</span>
            <span>Fitbit</span>
        </a>
    </nav>

    <main class="content">
        <!-- VUE AUJOURD'HUI -->
        <div id="view-today" class="view active">
            <div id="alerts-container"></div>
            
            <div class="card" id="score-display" style="display:none; text-align:center;">
                <h2>Score Blueprint</h2>
                <div class="gauge-container">
                    <div class="gauge-bg"></div>
                    <div class="gauge-fill" id="score-gauge-fill"></div>
                    <div class="gauge-cover">
                        <span class="gauge-score" id="score-gauge-text">0</span>
                    </div>
                </div>
                <div class="score-details" id="score-deductions"></div>
            </div>

            <h1>Journal du jour</h1>
            <p class="text-small" id="fitbit-sync-status">Dernière sync : Jamais</p>

            <form id="daily-form">
                <!-- SOMMEIL -->
                <div class="card">
                    <h2>Sommeil 🌙</h2>
                    <div class="flex-between">
                        <div style="width: 48%;">
                            <label class="text-small">Endormissement</label>
                            <input type="time" id="sleep-start" onchange="App.Today.calculateSleep()">
                        </div>
                        <div style="width: 48%;">
                            <label class="text-small">Réveil</label>
                            <input type="time" id="sleep-end" onchange="App.Today.calculateSleep()">
                        </div>
                    </div>
                    <div style="text-align: center; margin-bottom: 15px; font-weight: bold;" id="sleep-duration">Durée : 0h 0min</div>
                    
                    <label class="text-small">Qualité subjective: <span id="sleep-quality-val">5</span>/10 (<span id="sleep-quality-label">Moyen</span>)</label>
                    <input type="range" min="1" max="10" value="5" id="sleep-quality" oninput="App.Today.updateQualityLabel('sleep-quality')">
                    
                    <div id="sleep-fitbit-badges" style="margin-top: 10px;"></div>
                </div>

                <!-- SPORT -->
                <div class="card">
                    <h2>Entraînement 💪</h2>
                    <div class="radio-group">
                        <input type="radio" name="sport-type" id="sport-push" value="Push"><label for="sport-push">Push</label>
                        <input type="radio" name="sport-type" id="sport-pull" value="Pull"><label for="sport-pull">Pull</label>
                        <input type="radio" name="sport-type" id="sport-legs" value="Legs"><label for="sport-legs">Legs</label>
                        <input type="radio" name="sport-type" id="sport-climb" value="Escalade"><label for="sport-climb">Escalade</label>
                        <input type="radio" name="sport-type" id="sport-rest" value="Repos" checked><label for="sport-rest">Repos</label>
                    </div>
                    
                    <label class="text-small">Qualité: <span id="sport-quality-val">5</span>/10</label>
                    <input type="range" min="1" max="10" value="5" id="sport-quality" oninput="document.getElementById('sport-quality-val').innerText = this.value">
                    
                    <label class="text-small">Congestion: <span id="sport-pump-val">5</span>/10</label>
                    <input type="range" min="1" max="10" value="5" id="sport-pump" oninput="document.getElementById('sport-pump-val').innerText = this.value">
                    
                    <textarea id="sport-notes" rows="2" placeholder="Notes courtes sur la séance..."></textarea>
                </div>

                <!-- NUTRITION -->
                <div class="card">
                    <h2>Nutrition 🥚</h2>
                    <label class="text-small">Kcal estimées (0-5000)</label>
                    <input type="number" id="nut-kcal" min="0" max="5000" value="2800">
                    
                    <label class="text-small" style="display:block; text-align:center;">Œufs mangés</label>
                    <div class="egg-counter">
                        <button type="button" class="egg-btn secondary" onclick="App.Today.changeEggs(-1)">-</button>
                        <span id="egg-count-display">4</span>
                        <input type="hidden" id="nut-eggs" value="4">
                        <button type="button" class="egg-btn secondary" onclick="App.Today.changeEggs(1)">+</button>
                    </div>
                    <div style="text-align:center; font-size:24px; margin-bottom:15px;" id="egg-emojis">🥚🥚🥚🥚</div>
                    
                    <div class="checkbox-group">
                        <input type="checkbox" id="nut-lastmeal"><label for="nut-lastmeal">Repas av. 18h30</label>
                    </div>
                    
                    <label class="text-small">Checklist aliments clés :</label>
                    <div class="checkbox-group checklist">
                        <input type="checkbox" id="nut-sardines"><label for="nut-sardines">🐟 Sardines</label>
                        <input type="checkbox" id="nut-kefir"><label for="nut-kefir">🥛 Kéfir</label>
                        <input type="checkbox" id="nut-carrots"><label for="nut-carrots">🥕 Carottes</label>
                        <input type="checkbox" id="nut-sweetpotato"><label for="nut-sweetpotato">🍠 Patate douce</label>
                        <input type="checkbox" id="nut-peanuts"><label for="nut-peanuts">🥜 Cacahuètes</label>
                        <input type="checkbox" id="nut-raisins"><label for="nut-raisins">🍇 Raisins secs</label>
                    </div>
                </div>

                <!-- SUPPLEMENTS -->
                <div class="card">
                    <h2>Suppléments 💊</h2>
                    <div id="boron-status" class="alert green" style="font-size: 14px; padding: 10px;">Cycle de Bore : Calcul en cours...</div>
                    <div class="checkbox-group checklist">
                        <input type="checkbox" id="sup-d3"><label for="sup-d3">☀️ Vitamine D3 (matin)</label>
                        <input type="checkbox" id="sup-zinc"><label for="sup-zinc">🛡️ Zinc (soir)</label>
                        <input type="checkbox" id="sup-cod"><label for="sup-cod">🐟 Huile foie de morue</label>
                        <input type="checkbox" id="sup-boron"><label for="sup-boron">⚛️ Bore</label>
                        <input type="checkbox" id="sup-mag"><label for="sup-mag">⚡ Mag Bisglycinate (soir)</label>
                    </div>
                </div>

                <!-- ETAT GENERAL -->
                <div class="card">
                    <h2>État Général 🧠</h2>
                    <div class="nofap-display">
                        <div class="nofap-label">NoFap Streak Actuel</div>
                        <div class="nofap-number" id="nofap-streak-val">0</div>
                        <div class="text-small" id="nofap-start-date" style="margin-bottom:15px;">Depuis le --</div>
                        <div class="flex-between" style="gap:10px;">
                            <button type="button" onclick="App.Today.incrementNoFap()">+1 Jour</button>
                            <button type="button" class="danger" onclick="App.Today.resetNoFap()">Reset</button>
                        </div>
                    </div>
                    
                    <label class="text-small mt-3">Stress: <span id="men-stress-val">3</span>/10</label>
                    <input type="range" min="1" max="10" value="3" id="men-stress" oninput="document.getElementById('men-stress-val').innerText = this.value">
                    
                    <label class="text-small">Énergie: <span id="men-energy-val">7</span>/10</label>
                    <input type="range" min="1" max="10" value="7" id="men-energy" oninput="document.getElementById('men-energy-val').innerText = this.value">
                    
                    <label class="text-small">Allergie rhinite: <span id="men-allergy-val">1</span>/10</label>
                    <input type="range" min="1" max="10" value="1" id="men-allergy" oninput="document.getElementById('men-allergy-val').innerText = this.value">
                    
                    <label class="text-small">Acné (1=Parfait, 10=Poussée): <span id="men-acne-val">1</span>/10</label>
                    <input type="range" min="1" max="10" value="1" id="men-acne" oninput="document.getElementById('men-acne-val').innerText = this.value">
                </div>

                <!-- PROTOCOLES -->
                <div class="card">
                    <h2>Protocoles ✅</h2>
                    <div class="checkbox-group checklist">
                        <input type="checkbox" id="pro-mewing"><label for="pro-mewing">🗿 Mewing 24h</label>
                        <input type="checkbox" id="pro-differine"><label for="pro-differine">🧴 Differine (soir)</label>
                        <input type="checkbox" id="pro-elastics"><label for="pro-elastics">🦷 Élastiques (nuit)</label>
                        <input type="checkbox" id="pro-coldshower"><label for="pro-coldshower">🚿 Douche froide</label>
                        <input type="checkbox" id="pro-sunlight"><label for="pro-sunlight">☀️ Lumière matin</label>
                        <input type="checkbox" id="pro-breathing"><label for="pro-breathing">🫁 Cohérence cardiaque</label>
                    </div>
                </div>

                <!-- NOTES -->
                <div class="card">
                    <h2>Notes du jour 📝</h2>
                    <textarea id="daily-notes" rows="4" placeholder="Observations, sensations, idées..."></textarea>
                </div>

                <button type="button" onclick="App.Today.save()" style="font-size:20px; padding:20px;">Sauvegarder la journée</button>
                <div id="save-msg" style="color:var(--success); text-align:center; font-weight:bold; display:none;">✅ Journée sauvegardée !</div>
            </form>
        </div>

        <!-- VUE SEMAINE -->
        <div id="view-week" class="view">
            <h1>Tableau de bord Semaine</h1>
            <button onclick="App.Week.exportReport()" class="secondary">📤 Exporter rapport semaine (.txt)</button>
            
            <div class="stats-grid" id="week-stats">
                <!-- Rempli en JS -->
            </div>

            <div class="card">
                <h2>Score Blueprint (7 derniers j)</h2>
                <div class="chart-container"><canvas id="chart-score"></canvas></div>
            </div>

            <div class="card">
                <h2>Sommeil (7 derniers j)</h2>
                <div class="chart-container"><canvas id="chart-sleep"></canvas></div>
            </div>
            
            <div class="card" id="fitbit-charts" style="display:none;">
                <h2>HRV & RHR (Fitbit)</h2>
                <div class="chart-container"><canvas id="chart-hrv"></canvas></div>
            </div>

            <div class="card">
                <h2>Volume d'entraînement</h2>
                <div class="chart-container"><canvas id="chart-sport"></canvas></div>
            </div>

            <div class="card">
                <h2>Corrélations</h2>
                <div id="correlations-container"></div>
            </div>
            
            <div class="card">
                <h2>Récapitulatif</h2>
                <div style="overflow-x:auto;">
                    <table style="width:100%; text-align:left; border-collapse:collapse;" id="week-table">
                        <thead>
                            <tr style="border-bottom:1px solid var(--border);">
                                <th style="padding:10px 5px;">Jour</th>
                                <th style="padding:10px 5px;">Score</th>
                                <th style="padding:10px 5px;">Sport</th>
                                <th style="padding:10px 5px;">Sommeil</th>
                            </tr>
                        </thead>
                        <tbody></tbody>
                    </table>
                </div>
            </div>
        </div>

        <!-- VUE HISTORIQUE -->
        <div id="view-history" class="view">
            <h1>Historique Annuel</h1>
            
            <div class="stats-grid" id="history-stats"></div>

            <div class="card">
                <h2>Calendrier Blueprint</h2>
                <p class="text-small mb-3">52 dernières semaines</p>
                <div class="calendar-wrapper">
                    <div class="calendar-grid" id="calendar-grid"></div>
                </div>
                <div class="flex-between mt-3 text-small">
                    <span>Moins bien</span>
                    <div style="display:flex; gap:5px;">
                        <div class="day-square day-c1"></div>
                        <div class="day-square day-c2"></div>
                        <div class="day-square day-c3"></div>
                        <div class="day-square day-c4"></div>
                        <div class="day-square day-c5"></div>
                    </div>
                    <span>Excellent</span>
                </div>
            </div>
        </div>

        <!-- VUE FITBIT -->
        <div id="view-fitbit" class="view">
            <h1>Connexion Fitbit</h1>
            
            <div class="card text-center">
                <h2>Statut Actuel</h2>
                <div id="fitbit-status-display" style="font-size:20px; font-weight:bold; margin:20px 0;">Non connecté ❌</div>
                <p class="text-small" id="fitbit-profile-name"></p>
                <button id="btn-fitbit-connect" onclick="App.Fitbit.connect()">Connecter mon Fitbit</button>
                <button id="btn-fitbit-disconnect" class="danger" style="display:none;" onclick="App.Fitbit.disconnect()">Déconnecter</button>
                <button id="btn-fitbit-sync" class="secondary" style="display:none;" onclick="App.Fitbit.forceSync()">Forcer la synchronisation</button>
            </div>

            <div class="card">
                <h2>Configuration (Étape 1)</h2>
                <label>Client ID OAuth2</label>
                <input type="text" id="fitbit-client-id" placeholder="Ex: 23ABC4">
                <button class="secondary" onclick="App.Fitbit.saveClientId()">Sauvegarder le Client ID</button>
                
                <div class="alert yellow mt-3" style="font-size: 14px; flex-direction:column;">
                    <strong>Instructions pour obtenir l'ID :</strong>
                    <ol style="margin-left:20px; margin-top:10px;">
                        <li>Va sur dev.fitbit.com/apps/new et connecte-toi</li>
                        <li>Remplis les champs : App Name = Blueprint Journal</li>
                        <li>Application Type = Personal</li>
                        <li>OAuth 2.0 Application Type = Client</li>
                        <li>Callback URL = <code id="current-url" style="background:#000;padding:2px 5px;"></code></li>
                        <li>Default Access Type = Read Only</li>
                        <li>Crée l'app et copie le "OAuth 2.0 Client ID" ici.</li>
                    </ol>
                </div>
            </div>
        </div>

        <!-- VUE PARAMETRES -->
        <div id="view-settings" class="view">
            <h1>Paramètres</h1>
            
            <div class="card">
                <h2>Configuration Quotidienne</h2>
                <label>Heure cible du dernier repas</label>
                <input type="time" id="set-meal" value="18:30" onchange="App.Settings.save()">
                
                <label>Heure cible du coucher</label>
                <input type="time" id="set-bed" value="21:30" onchange="App.Settings.save()">
                
                <label>Date de début cycle Bore</label>
                <input type="date" id="set-boron" onchange="App.Settings.save()">
                
                <label>Date de début NoFap</label>
                <input type="date" id="set-nofap" onchange="App.Settings.save()">
            </div>
            
            <div class="card">
                <h2>Données</h2>
                <button class="secondary" onclick="App.Settings.exportJSON()">Exporter toutes mes données (JSON)</button>
                
                <label class="text-small" style="display:block; margin-top:15px;">Importer données (écrasera les actuelles)</label>
                <input type="file" id="import-file" accept=".json">
                <button class="secondary" onclick="App.Settings.importJSON()">Importer</button>
                
                <hr style="border-color:var(--border); margin:20px 0;">
                <button class="danger" onclick="App.Settings.clearAll()">Effacer toutes les données</button>
            </div>
        </div>

    </main>
</div>

<!-- Modal Historique -->
<div class="modal" id="history-modal">
    <div class="modal-content">
        <span class="close-modal" onclick="document.getElementById('history-modal').classList.remove('active')">&times;</span>
        <h2 id="modal-date" style="margin-top:0;">Date</h2>
        <div id="modal-body"></div>
    </div>
</div>

<script>
    // Le code JS sera injecté ici
</script>
</body>
</html>
"""
    
    js = """
// -----------------------------------------
// APPLICATION STATE & UTILS
// -----------------------------------------
const App = {
    data: {},
    settings: {
        mealTime: "18:30",
        bedTime: "21:30",
        boronStart: "",
        nofapStart: ""
    },
    fitbit: {
        clientId: "",
        token: null
    },
    todayStr: new Date().toISOString().split('T')[0],
    
    init() {
        this.loadSettings();
        this.checkFitbitReturn();
        this.setupRouter();
        this.registerSW();
        
        const hash = window.location.hash;
        if(hash.includes('access_token')) return; // handled by checkFitbitReturn
        
        this.navigate('today');
        
        if (this.Fitbit.isConnected()) {
            this.Fitbit.autoSync();
        }
        
        this.Alerts.check();
        
        // Document URL for Fitbit config
        document.getElementById('current-url').innerText = window.location.origin + window.location.pathname;
    },
    
    loadSettings() {
        const storedSets = localStorage.getItem('bp_settings');
        if (storedSets) this.settings = { ...this.settings, ...JSON.parse(storedSets) };
        
        const storedFitbit = localStorage.getItem('bp_fitbit');
        if (storedFitbit) this.fitbit = JSON.parse(storedFitbit);
        
        if (!this.settings.boronStart) {
            this.settings.boronStart = this.todayStr;
            this.saveSettings();
        }
        if (!this.settings.nofapStart) {
            this.settings.nofapStart = this.todayStr;
            this.saveSettings();
        }
    },
    
    saveSettings() {
        localStorage.setItem('bp_settings', JSON.stringify(this.settings));
        localStorage.setItem('bp_fitbit', JSON.stringify(this.fitbit));
    },
    
    navigate(viewId) {
        document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
        document.getElementById('view-' + viewId).classList.add('active');
        
        if(window.innerWidth < 768) {
            document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active'));
            const navBtn = document.getElementById('nav-' + viewId);
            if(navBtn) navBtn.classList.add('active');
        }
        
        window.scrollTo(0,0);
        
        if (viewId === 'today') this.Today.render();
        if (viewId === 'week') this.Week.render();
        if (viewId === 'history') this.History.render();
        if (viewId === 'fitbit') this.Fitbit.render();
        if (viewId === 'settings') this.Settings.render();
    },
    
    getJournal(date) {
        return JSON.parse(localStorage.getItem('journal_' + date) || 'null');
    },
    
    setJournal(date, data) {
        localStorage.setItem('journal_' + date, JSON.stringify(data));
    },
    
    getFitbitData(date) {
        return JSON.parse(localStorage.getItem('fitbit_data_' + date) || 'null');
    },
    
    registerSW() {
        if ('serviceWorker' in navigator) {
            navigator.serviceWorker.register('./sw.js').then(reg => {
                Notification.requestPermission().then(perm => {
                    if (perm === 'granted' && reg.active) {
                        reg.active.postMessage({type: 'START_NOTIFICATIONS'});
                    }
                });
            });
        }
    },
    
    checkFitbitReturn() {
        const hash = window.location.hash;
        if (hash.includes('access_token')) {
            const params = new URLSearchParams(hash.substring(1));
            const token = params.get('access_token');
            const expires_in = parseInt(params.get('expires_in'), 10);
            const user_id = params.get('user_id');
            
            if (token) {
                this.fitbit.token = {
                    access_token: token,
                    expires_at: Date.now() + (expires_in * 1000),
                    user_id: user_id
                };
                this.saveSettings();
                history.replaceState(null, null, ' '); // clear hash
                this.Fitbit.fetchProfile();
                this.navigate('fitbit');
            }
        }
    }
};

// -----------------------------------------
// TODAY VIEW LOGIC
// -----------------------------------------
App.Today = {
    render() {
        const journal = App.getJournal(App.todayStr);
        const fbData = App.getFitbitData(App.todayStr);
        
        // Boron Status
        const msPerDay = 1000 * 3600 * 24;
        const daysBoron = Math.floor((new Date(App.todayStr) - new Date(App.settings.boronStart)) / msPerDay);
        const boronWeek = Math.floor(daysBoron / 7);
        const boronPhase = (boronWeek % 3 < 2) ? "ON ✅" : "OFF ⏸️";
        const boronDiv = document.getElementById('boron-status');
        boronDiv.innerText = `Cycle de Bore : Semaine ${boronWeek + 1} - Phase ${boronPhase}`;
        boronDiv.className = (boronWeek % 3 < 2) ? "alert green" : "alert yellow";
        
        // NoFap Status
        const daysNoFap = Math.floor((new Date(App.todayStr) - new Date(App.settings.nofapStart)) / msPerDay);
        document.getElementById('nofap-streak-val').innerText = Math.max(0, daysNoFap);
        document.getElementById('nofap-start-date').innerText = "Depuis le " + App.settings.nofapStart;
        
        // Set Default or Pre-fill
        if (journal) {
            this.populateForm(journal);
            this.showScore(journal);
        } else {
            // Set defaults
            document.getElementById('sleep-start').value = "22:00";
            document.getElementById('sleep-end').value = "07:00";
            this.calculateSleep();
        }
        
        // Merge Fitbit if available and not yet saved over
        if (fbData && (!journal || !journal.fitbitSynced)) {
            if (fbData.sleep) {
                document.getElementById('sleep-start').value = this.formatTime(fbData.sleep.startTime);
                document.getElementById('sleep-end').value = this.formatTime(fbData.sleep.endTime);
                this.calculateSleep();
                
                const badges = `<span class="badge">Deep: ${fbData.sleep.deep}m</span>
                                <span class="badge">REM: ${fbData.sleep.rem}m</span>
                                <span class="badge">Éveil: ${fbData.sleep.wake}m</span>
                                <span class="badge">Efficacité: ${fbData.sleep.efficiency}%</span>`;
                document.getElementById('sleep-fitbit-badges').innerHTML = badges;
            }
        }
        
        // Update Sync Status Text
        const lastSync = localStorage.getItem('fitbit_last_sync');
        if (lastSync) {
            const diffH = Math.floor((Date.now() - parseInt(lastSync)) / 3600000);
            const diffM = Math.floor(((Date.now() - parseInt(lastSync)) % 3600000) / 60000);
            document.getElementById('fitbit-sync-status').innerText = `Dernière sync : il y a ${diffH}h ${diffM}m`;
        }
    },
    
    formatTime(dateTimeStr) {
        if(!dateTimeStr) return "";
        const d = new Date(dateTimeStr);
        return `${d.getHours().toString().padStart(2,'0')}:${d.getMinutes().toString().padStart(2,'0')}`;
    },
    
    calculateSleep() {
        const start = document.getElementById('sleep-start').value;
        const end = document.getElementById('sleep-end').value;
        if (!start || !end) return;
        
        const [h1, m1] = start.split(':').map(Number);
        const [h2, m2] = end.split(':').map(Number);
        
        let min1 = h1 * 60 + m1;
        let min2 = h2 * 60 + m2;
        
        if (min2 <= min1) min2 += 24 * 60; // crossed midnight
        
        const diff = min2 - min1;
        const hours = Math.floor(diff / 60);
        const mins = diff % 60;
        
        document.getElementById('sleep-duration').innerText = `Durée : ${hours}h ${mins}min`;
        return diff / 60; // return hours
    },
    
    updateQualityLabel(id) {
        const val = parseInt(document.getElementById(id).value);
        document.getElementById(id+'-val').innerText = val;
        let label = "Moyen";
        if(val <= 3) label = "Mauvais";
        else if(val <= 6) label = "Moyen";
        else if(val <= 8) label = "Bon";
        else label = "Excellent";
        if(document.getElementById(id+'-label')) document.getElementById(id+'-label').innerText = label;
    },
    
    changeEggs(delta) {
        let val = parseInt(document.getElementById('nut-eggs').value) + delta;
        if (val < 0) val = 0;
        if (val > 12) val = 12;
        document.getElementById('nut-eggs').value = val;
        document.getElementById('egg-count-display').innerText = val;
        document.getElementById('egg-emojis').innerText = '🥚'.repeat(val);
    },
    
    incrementNoFap() {
        // Technically this just adds to UI, but true logic is based on start date.
        // If they want to increment without changing date, it implies today matches.
        // Actually, if we just rely on date difference, no action needed, but prompt says "bouton +1 jour".
        // Let's shift the start date by -1 day if they click it.
        const d = new Date(App.settings.nofapStart);
        d.setDate(d.getDate() - 1);
        App.settings.nofapStart = d.toISOString().split('T')[0];
        App.saveSettings();
        this.render();
    },
    
    resetNoFap() {
        if(confirm("Tu es sûr ? Cette action est irréversible.")) {
            App.settings.nofapStart = App.todayStr;
            App.saveSettings();
            this.render();
        }
    },
    
    save() {
        const data = {
            date: App.todayStr,
            fitbitSynced: !!App.getFitbitData(App.todayStr),
            sleep: {
                start: document.getElementById('sleep-start').value,
                end: document.getElementById('sleep-end').value,
                duration: this.calculateSleep(),
                quality: parseInt(document.getElementById('sleep-quality').value)
            },
            sport: {
                type: document.querySelector('input[name="sport-type"]:checked').value,
                quality: parseInt(document.getElementById('sport-quality').value),
                pump: parseInt(document.getElementById('sport-pump').value),
                notes: document.getElementById('sport-notes').value
            },
            nutrition: {
                kcal: parseInt(document.getElementById('nut-kcal').value),
                eggs: parseInt(document.getElementById('nut-eggs').value),
                lastMeal: document.getElementById('nut-lastmeal').checked,
                sardines: document.getElementById('nut-sardines').checked,
                kefir: document.getElementById('nut-kefir').checked,
                carrots: document.getElementById('nut-carrots').checked,
                sweetpotato: document.getElementById('nut-sweetpotato').checked,
                peanuts: document.getElementById('nut-peanuts').checked,
                raisins: document.getElementById('nut-raisins').checked
            },
            supplements: {
                d3: document.getElementById('sup-d3').checked,
                zinc: document.getElementById('sup-zinc').checked,
                cod: document.getElementById('sup-cod').checked,
                boron: document.getElementById('sup-boron').checked,
                mag: document.getElementById('sup-mag').checked
            },
            mental: {
                stress: parseInt(document.getElementById('men-stress').value),
                energy: parseInt(document.getElementById('men-energy').value),
                allergy: parseInt(document.getElementById('men-allergy').value),
                acne: parseInt(document.getElementById('men-acne').value)
            },
            protocols: {
                mewing: document.getElementById('pro-mewing').checked,
                differine: document.getElementById('pro-differine').checked,
                elastics: document.getElementById('pro-elastics').checked,
                coldshower: document.getElementById('pro-coldshower').checked,
                sunlight: document.getElementById('pro-sunlight').checked,
                breathing: document.getElementById('pro-breathing').checked
            },
            notes: document.getElementById('daily-notes').value
        };
        
        const scoreObj = this.calculateScore(data);
        data.score = scoreObj.score;
        data.deductions = scoreObj.deductions;
        
        App.setJournal(App.todayStr, data);
        
        document.getElementById('save-msg').style.display = 'block';
        setTimeout(() => document.getElementById('save-msg').style.display = 'none', 2000);
        
        this.showScore(data);
    },
    
    calculateScore(data) {
        let score = 0;
        let deductions = [];
        
        // SOMMEIL (35 pts)
        const dur = data.sleep.duration || 0;
        if(dur >= 9) score += 20;
        else if(dur >= 8) { score += 12; deductions.push(`-8 pts : Sommeil < 9h (${dur.toFixed(1)}h)`); }
        else { deductions.push(`-20 pts : Sommeil insuffisant (${dur.toFixed(1)}h)`); }
        
        const h = parseInt(data.sleep.start.split(':')[0]);
        const m = parseInt(data.sleep.start.split(':')[1]);
        const bedTimeDec = h + (m/60);
        const adjBed = bedTimeDec < 12 ? bedTimeDec + 24 : bedTimeDec;
        
        if (adjBed <= 21.5) score += 10;
        else if (adjBed <= 22.5) { score += 5; deductions.push(`-5 pts : Coucher > 21h30`); }
        else deductions.push(`-10 pts : Coucher trop tardif`);
        
        const fbData = App.getFitbitData(App.todayStr);
        if (fbData && fbData.sleep && fbData.sleep.efficiency >= 85) score += 5;
        else if (fbData) deductions.push(`-5 pts : Efficacité sommeil < 85%`);
        else score += 5; // give points if no fitbit data to avoid penalizing
        
        // NUTRITION (20 pts)
        if (data.nutrition.lastMeal) score += 10; else deductions.push(`-10 pts : Repas tardif`);
        if (data.nutrition.eggs >= 8) score += 5;
        else if (data.nutrition.eggs >= 6) { score += 3; deductions.push(`-2 pts : Manque d'œufs`); }
        else deductions.push(`-5 pts : Pas assez d'œufs`);
        if (data.nutrition.kcal >= 2800) score += 5; else deductions.push(`-5 pts : Kcal < 2800`);
        
        // SPORT (15 pts)
        if (data.sport.type !== 'Repos') {
            score += 10;
            if (data.sport.quality >= 7) score += 5; else deductions.push(`-5 pts : Qualité sport < 7`);
        } else {
            deductions.push(`-15 pts : Jour de repos`);
        }
        
        // SUPPS (10 pts)
        let supps = Object.values(data.supplements).filter(Boolean).length;
        if (supps === 5) score += 10;
        else if (supps >= 3) { score += 6; deductions.push(`-4 pts : Suppléments manquants`); }
        else if (supps >= 1) { score += 3; deductions.push(`-7 pts : Beaucoup de suppléments manquants`); }
        else deductions.push(`-10 pts : Aucun supplément`);
        
        // PROTOCOLES (10 pts)
        let protPts = { mewing:2, differine:2, elastics:2, coldshower:2, sunlight:2 };
        for (let k in protPts) {
            if (data.protocols[k]) score += protPts[k]; else deductions.push(`-${protPts[k]} pts : Manque ${k}`);
        }
        
        // MENTAL (10 pts)
        if (data.mental.stress <= 3) score += 5;
        else if (data.mental.stress <= 5) { score += 3; deductions.push(`-2 pts : Stress moyen`); }
        else deductions.push(`-5 pts : Stress élevé`);
        
        if (data.mental.energy >= 8) score += 5;
        else if (data.mental.energy >= 6) { score += 3; deductions.push(`-2 pts : Énergie moyenne`); }
        else deductions.push(`-5 pts : Énergie basse`);
        
        return { score: Math.min(100, Math.max(0, score)), deductions };
    },
    
    showScore(data) {
        document.getElementById('score-display').style.display = 'block';
        document.getElementById('score-gauge-text').innerText = data.score;
        
        // Rotation gauge (0 to 180 deg)
        const rot = (data.score / 100) * 180;
        document.getElementById('score-gauge-fill').style.transform = `rotate(${rot}deg)`;
        
        let color = '#c9a84c'; // or
        if(data.score < 50) color = '#ef4444';
        else if(data.score < 70) color = '#f59e0b';
        else if(data.score < 90) color = '#22c55e';
        document.getElementById('score-gauge-fill').style.background = color;
        
        let html = '';
        data.deductions.slice(0, 5).forEach(d => { html += `<div>${d}</div>`; }); // max 5 to display
        document.getElementById('score-deductions').innerHTML = html;
        
        // Scroll to top to see score
        window.scrollTo(0,0);
    },
    
    populateForm(data) {
        document.getElementById('sleep-start').value = data.sleep.start;
        document.getElementById('sleep-end').value = data.sleep.end;
        document.getElementById('sleep-quality').value = data.sleep.quality;
        this.updateQualityLabel('sleep-quality');
        this.calculateSleep();
        
        document.querySelector(`input[name="sport-type"][value="${data.sport.type}"]`).checked = true;
        document.getElementById('sport-quality').value = data.sport.quality;
        document.getElementById('sport-pump').value = data.sport.pump;
        this.updateQualityLabel('sport-quality');
        document.getElementById('sport-pump-val').innerText = data.sport.pump;
        document.getElementById('sport-notes').value = data.sport.notes;
        
        document.getElementById('nut-kcal').value = data.nutrition.kcal;
        document.getElementById('nut-eggs').value = data.nutrition.eggs;
        this.changeEggs(0);
        document.getElementById('nut-lastmeal').checked = data.nutrition.lastMeal;
        ['sardines','kefir','carrots','sweetpotato','peanuts','raisins'].forEach(k => {
            document.getElementById('nut-'+k).checked = data.nutrition[k];
        });
        
        for (let k in data.supplements) document.getElementById('sup-'+k).checked = data.supplements[k];
        
        document.getElementById('men-stress').value = data.mental.stress;
        document.getElementById('men-energy').value = data.mental.energy;
        document.getElementById('men-allergy').value = data.mental.allergy;
        document.getElementById('men-acne').value = data.mental.acne;
        ['stress','energy','allergy','acne'].forEach(k => document.getElementById('men-'+k+'-val').innerText = data.mental[k]);
        
        for (let k in data.protocols) document.getElementById('pro-'+k).checked = data.protocols[k];
        
        document.getElementById('daily-notes').value = data.notes;
    }
};

// -----------------------------------------
// ALERTS LOGIC
// -----------------------------------------
App.Alerts = {
    check() {
        const container = document.getElementById('alerts-container');
        container.innerHTML = '';
        let alerts = [];
        
        const today = new Date(App.todayStr);
        const yDay = new Date(today); yDay.setDate(yDay.getDate()-1);
        const yStr = yDay.toISOString().split('T')[0];
        const jY = App.getJournal(yStr);
        const fbY = App.getFitbitData(yStr);
        
        // URGENTE
        if (!jY) {
            alerts.push({c:'red', t:"Tu n'as pas rempli ton journal hier. Le tracking est ta fondation."});
        }
        
        // ATTENTION
        if (jY && jY.sleep.duration < 7) {
            alerts.push({c:'yellow', t:"GH compromise cette nuit. Priorité : 21h30 ce soir sans exception."});
        }
        
        if (jY && jY.mental.stress > 7) {
            alerts.push({c:'yellow', t:"Stress élevé hier. Applique le Physiological Sigh maintenant."});
        }
        
        // POSITIF
        const daysNoFap = Math.floor((today - new Date(App.settings.nofapStart)) / (1000*3600*24));
        if (daysNoFap === 7) {
            alerts.push({c:'green', t:"7 jours de streak : pic de testostérone. Maximise ta prochaine séance."});
        }
        
        // Contextual
        if (jY && jY.mental.allergy > 6) {
            alerts.push({c:'yellow', t:"Allergie élevée. Réduis l'intensité de ta séance, histamine élevée."});
        }
        
        // Render top 2
        alerts.slice(0, 2).forEach(a => {
            const div = document.createElement('div');
            div.className = `alert ${a.c}`;
            let icon = a.c==='red'?'🔴':a.c==='yellow'?'🟡':'🟢';
            div.innerHTML = `<span>${icon}</span> <span>${a.t}</span>`;
            container.appendChild(div);
        });
    }
};

// -----------------------------------------
// WEEK VIEW LOGIC
// -----------------------------------------
let charts = {};
App.Week = {
    render() {
        const days = [];
        const labels = [];
        let totalScore = 0, count = 0;
        
        let sPush=0, sPull=0, sLegs=0, sClimb=0, sRest=0;
        let sleepData = [];
        let scoreData = [];
        let hrvData = [];
        let rhrData = [];
        
        const tbody = document.querySelector('#week-table tbody');
        tbody.innerHTML = '';
        
        const msPerDay = 1000 * 3600 * 24;
        
        for (let i = 6; i >= 0; i--) {
            const d = new Date(new Date(App.todayStr) - i * msPerDay);
            const dStr = d.toISOString().split('T')[0];
            const j = App.getJournal(dStr);
            const f = App.getFitbitData(dStr);
            
            const dayName = d.toLocaleDateString('fr-FR', {weekday: 'short'});
            labels.push(dayName);
            
            if (j) {
                totalScore += j.score;
                count++;
                scoreData.push(j.score);
                sleepData.push(j.sleep.duration);
                
                if(j.sport.type === 'Push') sPush++;
                else if(j.sport.type === 'Pull') sPull++;
                else if(j.sport.type === 'Legs') sLegs++;
                else if(j.sport.type === 'Escalade') sClimb++;
                else sRest++;
                
                // Table
                let tr = document.createElement('tr');
                tr.style.borderBottom = "1px solid var(--border)";
                let color = j.score > 80 ? 'var(--success)' : j.score > 60 ? 'var(--warning)' : 'var(--danger)';
                tr.innerHTML = `
                    <td style="padding:10px 5px;">${dayName}</td>
                    <td style="padding:10px 5px; color:${color}; font-weight:bold;">${j.score}</td>
                    <td style="padding:10px 5px;">${j.sport.type}</td>
                    <td style="padding:10px 5px;">${j.sleep.duration.toFixed(1)}h</td>
                `;
                tbody.appendChild(tr);
                
                days.push({name: dayName, str: dStr, score: j.score});
                
            } else {
                scoreData.push(null);
                sleepData.push(null);
                tbody.innerHTML += `<tr><td style="padding:10px 5px;">${dayName}</td><td colspan="3" style="padding:10px 5px; color:var(--text-secondary);">Pas de données</td></tr>`;
            }
            
            if (f) {
                hrvData.push(f.hrv || null);
                rhrData.push(f.rhr || null);
            } else {
                hrvData.push(null);
                rhrData.push(null);
            }
        }
        
        const avgScore = count ? Math.round(totalScore / count) : 0;
        let bestDay = {name: '-', score: 0};
        let worstDay = {name: '-', score: 100};
        
        days.forEach(d => {
            if(d.score > bestDay.score) bestDay = d;
            if(d.score < worstDay.score) worstDay = d;
        });
        
        document.getElementById('week-stats').innerHTML = `
            <div class="stat-card">
                <div class="stat-value">${avgScore}/100</div>
                <div class="stat-label">Score Moyen</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">${sPush+sPull+sLegs+sClimb}</div>
                <div class="stat-label">Séances Sport</div>
            </div>
            <div class="stat-card">
                <div class="stat-value" style="color:var(--success)">${bestDay.name} (${bestDay.score})</div>
                <div class="stat-label">Meilleur Jour</div>
            </div>
            <div class="stat-card">
                <div class="stat-value" style="color:var(--danger)">${worstDay.score==100?'-':worstDay.name} (${worstDay.score==100?0:worstDay.score})</div>
                <div class="stat-label">Pire Jour</div>
            </div>
        `;
        
        // Draw Charts
        this.drawChart('chart-score', 'line', labels, [{label: 'Score Blueprint', data: scoreData, borderColor: '#c9a84c'}]);
        this.drawChart('chart-sleep', 'bar', labels, [{label: 'Sommeil (h)', data: sleepData, backgroundColor: '#8B6914'}]);
        
        this.drawChart('chart-sport', 'pie', ['Push', 'Pull', 'Legs', 'Escalade', 'Repos'], [{
            data: [sPush, sPull, sLegs, sClimb, sRest],
            backgroundColor: ['#ef4444', '#f59e0b', '#22c55e', '#3b82f6', '#1a1a1a']
        }]);
        
        if (hrvData.some(v => v !== null)) {
            document.getElementById('fitbit-charts').style.display = 'block';
            this.drawChart('chart-hrv', 'line', labels, [
                {label: 'HRV (ms)', data: hrvData, borderColor: '#22c55e'},
                {label: 'RHR (bpm)', data: rhrData, borderColor: '#ef4444'}
            ]);
        }
        
        // Correlations
        let html = '';
        if (count > 0) {
            let goodSleep = []; let badSleep = [];
            for(let i=6; i>=0; i--) {
                const dStr = new Date(new Date(App.todayStr) - i * msPerDay).toISOString().split('T')[0];
                const j = App.getJournal(dStr);
                if(j) {
                    if(j.sleep.duration >= 8.5) goodSleep.push(j.mental.energy);
                    else badSleep.push(j.mental.energy);
                }
            }
            if(goodSleep.length && badSleep.length) {
                let gAvg = goodSleep.reduce((a,b)=>a+b,0)/goodSleep.length;
                let bAvg = badSleep.reduce((a,b)=>a+b,0)/badSleep.length;
                html += `<div class="badge" style="display:block; padding:10px; margin-bottom:10px;">📊 Sommeil > 8.5h = Énergie moy ${gAvg.toFixed(1)}/10 (vs ${bAvg.toFixed(1)}/10)</div>`;
            }
        }
        document.getElementById('correlations-container').innerHTML = html || "<p class='text-small'>Pas assez de données pour des corrélations.</p>";
    },
    
    drawChart(id, type, labels, datasets) {
        if(charts[id]) charts[id].destroy();
        const ctx = document.getElementById(id).getContext('2d');
        Chart.defaults.color = '#888888';
        Chart.defaults.font.family = 'Inter';
        
        let options = {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { position: 'bottom' } }
        };
        
        if (type !== 'pie') {
            options.scales = {
                y: { grid: { color: '#333333' } },
                x: { grid: { color: '#333333' } }
            };
        }
        
        charts[id] = new Chart(ctx, {
            type: type,
            data: { labels, datasets },
            options: options
        });
    },
    
    exportReport() {
        const msPerDay = 1000 * 3600 * 24;
        let text = `═══════════════════════════════════════\nBLUEPRINT JOURNAL - RAPPORT SEMAINE\nExporté le : ${new Date().toLocaleString('fr-FR')}\n═══════════════════════════════════════\n\n`;
        
        for (let i = 6; i >= 0; i--) {
            const d = new Date(new Date(App.todayStr) - i * msPerDay);
            const dStr = d.toISOString().split('T')[0];
            const j = App.getJournal(dStr);
            text += `${dStr} : ${j ? j.score+'/100' : 'Pas de données'}\n`;
        }
        
        text += `\n═══════════════════════════════════════\nFIN DU RAPPORT\n═══════════════════════════════════════\n`;
        
        const blob = new Blob([text], {type: 'text/plain'});
        const a = document.createElement('a');
        a.href = URL.createObjectURL(blob);
        a.download = `blueprint_semaine_${App.todayStr}.txt`;
        a.click();
    }
};

// -----------------------------------------
// HISTORY VIEW LOGIC
// -----------------------------------------
App.History = {
    render() {
        const grid = document.getElementById('calendar-grid');
        grid.innerHTML = '';
        
        const msPerDay = 1000 * 3600 * 24;
        const today = new Date(App.todayStr);
        const startDate = new Date(today - (364 * msPerDay)); // 52 weeks * 7 days
        
        let totalTracked = 0;
        let sumScore = 0;
        let sportCount = 0;
        let currentStreak = 0;
        let bestStreak = 0;
        
        for (let i = 0; i < 365; i++) {
            const d = new Date(startDate.getTime() + (i * msPerDay));
            const dStr = d.toISOString().split('T')[0];
            const j = App.getJournal(dStr);
            
            const square = document.createElement('div');
            square.className = 'day-square';
            square.title = dStr;
            
            if (j) {
                totalTracked++;
                sumScore += j.score;
                if(j.sport.type !== 'Repos') sportCount++;
                if(j.score >= 70) {
                    currentStreak++;
                    if(currentStreak > bestStreak) bestStreak = currentStreak;
                } else {
                    currentStreak = 0;
                }
                
                if(j.score >= 95) square.classList.add('day-c5');
                else if(j.score >= 80) square.classList.add('day-c4');
                else if(j.score >= 60) square.classList.add('day-c3');
                else if(j.score >= 40) square.classList.add('day-c2');
                else square.classList.add('day-c1');
            } else {
                square.classList.add('day-c0');
                currentStreak = 0;
            }
            
            square.onclick = () => this.showModal(dStr, j);
            grid.appendChild(square);
        }
        
        document.getElementById('history-stats').innerHTML = `
            <div class="stat-card"><div class="stat-value">${totalTracked}</div><div class="stat-label">Jours trackés</div></div>
            <div class="stat-card"><div class="stat-value">${totalTracked?Math.round(sumScore/totalTracked):0}</div><div class="stat-label">Score Moyen</div></div>
            <div class="stat-card"><div class="stat-value">${bestStreak}</div><div class="stat-label">Max Streak (>70)</div></div>
            <div class="stat-card"><div class="stat-value">${sportCount}</div><div class="stat-label">Total Séances Sport</div></div>
        `;
    },
    
    showModal(dStr, data) {
        document.getElementById('modal-date').innerText = dStr;
        const body = document.getElementById('modal-body');
        if(!data) {
            body.innerHTML = "<p>Aucune donnée pour ce jour.</p>";
        } else {
            body.innerHTML = `
                <div style="text-align:center; font-size:36px; font-weight:800; color:var(--accent-main); margin-bottom:20px;">Score: ${data.score}</div>
                <p><strong>Sommeil:</strong> ${data.sleep.duration.toFixed(1)}h (Qualité ${data.sleep.quality}/10)</p>
                <p><strong>Sport:</strong> ${data.sport.type} (Qualité ${data.sport.quality}/10)</p>
                <p><strong>Nutrition:</strong> ${data.nutrition.kcal} kcal, ${data.nutrition.eggs} œufs</p>
                <p><strong>Mental:</strong> Stress ${data.mental.stress}/10, Énergie ${data.mental.energy}/10</p>
                <p style="margin-top:15px; font-style:italic;">"${data.notes}"</p>
            `;
        }
        document.getElementById('history-modal').classList.add('active');
    }
};

// -----------------------------------------
// FITBIT LOGIC
// -----------------------------------------
App.Fitbit = {
    render() {
        const idInput = document.getElementById('fitbit-client-id');
        idInput.value = App.fitbit.clientId || '';
        
        const btnConnect = document.getElementById('btn-fitbit-connect');
        const btnDisconnect = document.getElementById('btn-fitbit-disconnect');
        const btnSync = document.getElementById('btn-fitbit-sync');
        const statusDisp = document.getElementById('fitbit-status-display');
        const profileName = document.getElementById('fitbit-profile-name');
        
        if (!App.fitbit.clientId) {
            btnConnect.disabled = true;
        } else {
            btnConnect.disabled = false;
        }
        
        const state = this.getConnectionState();
        if (state === 'connected') {
            statusDisp.innerHTML = 'Connecté ✅';
            btnConnect.style.display = 'none';
            btnDisconnect.style.display = 'inline-block';
            btnSync.style.display = 'inline-block';
            const profile = JSON.parse(localStorage.getItem('fitbit_profile') || '{}');
            if(profile.firstName) profileName.innerText = "Connecté en tant que : " + profile.firstName;
        } else if (state === 'expired') {
            statusDisp.innerHTML = 'Session expirée ⚠️';
            btnConnect.style.display = 'inline-block';
            btnDisconnect.style.display = 'inline-block';
            btnSync.style.display = 'none';
        } else {
            statusDisp.innerHTML = 'Non connecté ❌';
            btnConnect.style.display = 'inline-block';
            btnDisconnect.style.display = 'none';
            btnSync.style.display = 'none';
            profileName.innerText = "";
        }
    },
    
    saveClientId() {
        App.fitbit.clientId = document.getElementById('fitbit-client-id').value.trim();
        App.saveSettings();
        this.render();
        alert("Client ID sauvegardé.");
    },
    
    connect() {
        if (!App.fitbit.clientId) return;
        const redirect = encodeURIComponent(window.location.origin + window.location.pathname);
        const url = `https://www.fitbit.com/oauth2/authorize?response_type=token&client_id=${App.fitbit.clientId}&redirect_uri=${redirect}&scope=activity%20heartrate%20sleep%20profile&expires_in=604800`;
        window.location.href = url;
    },
    
    disconnect() {
        App.fitbit.token = null;
        localStorage.removeItem('fitbit_profile');
        App.saveSettings();
        this.render();
    },
    
    getConnectionState() {
        if (!App.fitbit.token) return 'disconnected';
        if (Date.now() > App.fitbit.token.expires_at) return 'expired';
        return 'connected';
    },
    
    async fetchAPI(endpoint) {
        if (this.getConnectionState() !== 'connected') return null;
        try {
            const res = await fetch(`https://api.fitbit.com${endpoint}`, {
                headers: { 'Authorization': `Bearer ${App.fitbit.token.access_token}` }
            });
            if (res.status === 401) { this.disconnect(); return null; }
            if (res.status === 429) { alert("Limite API Fitbit atteinte. Attends 1h."); return null; }
            if (!res.ok) return null;
            return await res.json();
        } catch(e) {
            console.error("Fitbit API Error", e);
            return null;
        }
    },
    
    async fetchProfile() {
        const data = await this.fetchAPI('/1/user/-/profile.json');
        if (data && data.user) {
            localStorage.setItem('fitbit_profile', JSON.stringify({firstName: data.user.firstName}));
        }
        this.render();
    },
    
    async autoSync() {
        const lastSync = localStorage.getItem('fitbit_last_sync');
        if (lastSync && (Date.now() - parseInt(lastSync) < 14400000)) return; // 4 hours
        await this.forceSync();
    },
    
    async forceSync() {
        const date = App.todayStr;
        let dataToSave = {};
        
        // RHR
        const heartData = await this.fetchAPI(`/1/user/-/activities/heart/date/${date}/1d.json`);
        if (heartData && heartData['activities-heart'] && heartData['activities-heart'][0].value) {
            dataToSave.rhr = heartData['activities-heart'][0].value.restingHeartRate;
        }
        
        // Sleep
        const sleepData = await this.fetchAPI(`/1.2/user/-/sleep/date/${date}.json`);
        if (sleepData && sleepData.sleep && sleepData.sleep.length > 0) {
            const mainSleep = sleepData.sleep.find(s => s.isMainSleep) || sleepData.sleep[0];
            dataToSave.sleep = {
                startTime: mainSleep.startTime,
                endTime: mainSleep.endTime,
                efficiency: mainSleep.efficiency,
                deep: mainSleep.levels?.summary?.deep?.minutes || 0,
                rem: mainSleep.levels?.summary?.rem?.minutes || 0,
                light: mainSleep.levels?.summary?.light?.minutes || 0,
                wake: mainSleep.levels?.summary?.wake?.minutes || 0
            };
        }
        
        // HRV
        const hrvData = await this.fetchAPI(`/1/user/-/hrv/date/${date}.json`);
        if (hrvData && hrvData.hrv && hrvData.hrv.length > 0) {
            dataToSave.hrv = hrvData.hrv[0].value.dailyRmssd;
        }
        
        localStorage.setItem(`fitbit_data_${date}`, JSON.stringify(dataToSave));
        localStorage.setItem('fitbit_last_sync', Date.now().toString());
        
        if (document.getElementById('view-today').classList.contains('active')) {
            App.Today.render();
        }
    }
};

// -----------------------------------------
// SETTINGS LOGIC
// -----------------------------------------
App.Settings = {
    render() {
        document.getElementById('set-meal').value = App.settings.mealTime;
        document.getElementById('set-bed').value = App.settings.bedTime;
        document.getElementById('set-boron').value = App.settings.boronStart;
        document.getElementById('set-nofap').value = App.settings.nofapStart;
    },
    
    save() {
        App.settings.mealTime = document.getElementById('set-meal').value;
        App.settings.bedTime = document.getElementById('set-bed').value;
        App.settings.boronStart = document.getElementById('set-boron').value;
        App.settings.nofapStart = document.getElementById('set-nofap').value;
        App.saveSettings();
    },
    
    exportJSON() {
        const data = {};
        for(let i=0; i<localStorage.length; i++) {
            const key = localStorage.key(i);
            data[key] = localStorage.getItem(key);
        }
        const blob = new Blob([JSON.stringify(data)], {type: 'application/json'});
        const a = document.createElement('a');
        a.href = URL.createObjectURL(blob);
        a.download = `blueprint_backup_${App.todayStr}.json`;
        a.click();
    },
    
    importJSON() {
        const file = document.getElementById('import-file').files[0];
        if(!file) return alert("Sélectionne un fichier");
        const reader = new FileReader();
        reader.onload = e => {
            try {
                const data = JSON.parse(e.target.result);
                for(let key in data) localStorage.setItem(key, data[key]);
                alert("Importation réussie. L'application va recharger.");
                window.location.reload();
            } catch(err) {
                alert("Erreur de lecture du fichier.");
            }
        };
        reader.readAsText(file);
    },
    
    clearAll() {
        if(confirm("Toutes les données seront définitivement perdues. Continuer ?")) {
            if(confirm("Dernière confirmation : effacer ?")) {
                localStorage.clear();
                window.location.reload();
            }
        }
    }
};

window.onload = () => App.init();
"""
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html.replace('{css}', css).replace('// Le code JS sera injecté ici', js))

generate_html()
