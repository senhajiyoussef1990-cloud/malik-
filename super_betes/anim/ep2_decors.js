// Décors de l'épisode 2. Même principe que l'épisode 1 : un fond pré-dessiné (parallaxe lente), un plan principal
// où jouent les acteurs, un premier plan flou, puis lumière et vignette. cam = { x, y, z } (décalage depuis le centre).
const DEC2 = {};
const vue2 = (c, cam, k) => { c.translate(W / 2, H / 2); c.scale(1 + (cam.z - 1) * k, 1 + (cam.z - 1) * k); c.translate(-W / 2 - cam.x * k, -H / 2 - cam.y * k); };
function cadre(c, cam, fond, sol, acteurs, avant, teinte, vignette = .5) {
  c.save(); vue2(c, cam, .3); c.drawImage(fond, -100, -60, W + 200, H + 120); c.restore();
  c.save(); vue2(c, cam, 1); if (sol) c.drawImage(sol, 0, 0); acteurs(c); c.restore();
  if (avant) { c.save(); vue2(c, cam, 1.5); avant(c); c.restore(); }
  if (teinte) { c.save(); c.globalCompositeOperation = 'soft-light'; c.fillStyle = teinte; c.fillRect(0, 0, W, H); c.restore(); }
  const v = c.createRadialGradient(W / 2, H / 2, H * .45, W / 2, H / 2, H * 1.05); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(10,10,20,${vignette})`); c.fillStyle = v; c.fillRect(0, 0, W, H);
}
function degrade(k, arrets) { const g = k.createLinearGradient(0, 0, 0, H); for (const [a, col] of arrets) g.addColorStop(a, col); k.fillStyle = g; k.fillRect(0, 0, W, H); }
function herbes(k, r, n, y0, y1, h0, h1, cols) { for (let i = 0; i < n; i++) { const x = r() * W, y = y0 + r() * (y1 - y0), h = h0 + r() * (h1 - h0), a = (r() - .5) * .5; k.strokeStyle = cols[r() * cols.length | 0]; k.lineWidth = 3 + r() * 4; k.lineCap = 'round'; k.beginPath(); k.moveTo(x, y); k.quadraticCurveTo(x + a * h * .5, y - h * .6, x + a * h, y - h); k.stroke(); } }

// ---------------------------------------------------------------- bord de route (Gilbert). o.nuit 0..1, o.pluie 0..1, o.ruban 0..1, o.craie 0..1
const RSOL = 870;
function prepRoute() {
  if (DEC2.route) return; const r = rng(31), D = DEC2.route = {};
  const f = toile(W, H), k = f.getContext('2d');
  degrade(k, [[0, '#f4c98a'], [.5, '#e8a070'], [1, '#9a6a5a']]);
  couche(k, 8, (q) => { for (let i = 0; i < 30; i++) { const x = r() * W, h = 300 + r() * 300; q.fillStyle = 'rgba(90,80,90,.6)'; q.beginPath(); q.ellipse(x, RSOL - 120 - h * .4, 90 + r() * 80, h * .45, 0, 0, 7); q.fill(); q.fillRect(x - 10, RSOL - 200, 20, 200); } });
  couche(k, 3, (q) => { for (let i = 0; i < 9; i++) { const x = r() * W, h = 400 + r() * 300; q.fillStyle = '#5a6a48'; q.beginPath(); q.ellipse(x, RSOL - 200 - h * .4, 130 + r() * 60, h * .4, 0, 0, 7); q.fill(); q.fillStyle = '#4a3a2a'; q.fillRect(x - 16, RSOL - 260, 32, 260); } });
  D.fond = f;
  const s = toile(W, H), q = s.getContext('2d');
  q.fillStyle = '#6a7a3a'; q.fillRect(0, RSOL - 30, W, 90); herbes(q, r, 500, RSOL - 20, RSOL + 60, 20, 60, ['#5a6a2a', '#7a8a3a', '#4a5a22']);
  const g = q.createLinearGradient(0, RSOL + 50, 0, H); g.addColorStop(0, '#4a4a50'); g.addColorStop(1, '#2a2a30'); q.fillStyle = g; q.fillRect(0, RSOL + 50, W, H);
  for (let i = 0; i < 600; i++) rond(q, r() * W, RSOL + 55 + r() * 160, 1 + r() * 2, r() < .5 ? 'rgba(255,255,255,.08)' : 'rgba(0,0,0,.15)');
  q.fillStyle = '#e8d070'; for (let x = 40; x < W; x += 260) q.fillRect(x, RSOL + 150, 150, 14);
  D.sol = s; D.gouttes = Array.from({ length: 260 }, () => [r() * W, r() * H, .6 + r() * .8]);
}
function poubelle(c, x, y, s, renverse = 0) {
  c.save(); c.translate(x, y); c.rotate(renverse * Math.PI / 2); c.scale(s, s);
  trace(c, lisse([[-70, 0], [-80, -200], [80, -200], [70, 0]], true), '#7a8a8a', 8); c.strokeStyle = 'rgba(40,50,50,.5)'; c.lineWidth = 6; for (const dx of [-40, 0, 40]) { c.beginPath(); c.moveTo(dx, -180); c.lineTo(dx * .9, -20); c.stroke(); }
  trace(c, ell(0, -205, 92, 20), '#8a9a9a', 8); c.restore();
}
function sceneRoute(c, t, cam, acteurs, o = {}) {
  prepRoute(); const D = DEC2.route, { nuit = 0, pluie = 0, ruban = 0, gyro = 0 } = o;
  cadre(c, cam, D.fond, D.sol, acteurs, ruban > 0 ? (c) => {
    c.save(); c.globalAlpha = ruban; c.translate(0, 0);
    for (const [y0, y1] of [[RSOL - 330, RSOL - 260]]) { c.fillStyle = '#ffd200'; c.beginPath(); c.moveTo(-100, y0); c.lineTo(W + 100, y1); c.lineTo(W + 100, y1 + 70); c.lineTo(-100, y0 + 70); c.closePath(); c.fill(); c.save(); c.clip(); c.font = '900 44px Montserrat'; c.fillStyle = '#111'; for (let x = -100; x < W; x += 560) { c.save(); c.translate(x, y0 + 50 + (x + 100) / (W + 200) * (y1 - y0)); c.rotate(Math.atan2(y1 - y0, W + 200)); c.fillText('SCÈNE DE CRIME', 0, 0); c.restore(); } c.restore(); }
    c.restore();
  } : null, null, .45);
  if (nuit > 0) { c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = `rgba(40,60,120,${nuit * .75})`; c.fillRect(0, 0, W, H); c.restore(); }
  if (gyro > 0) { c.save(); c.globalCompositeOperation = 'screen'; const b = Math.sin(t * 9) > 0; const g = c.createRadialGradient(b ? 0 : W, 200, 0, b ? 0 : W, 200, 1200); g.addColorStop(0, b ? `rgba(255,40,40,${.5 * gyro})` : `rgba(40,90,255,${.5 * gyro})`); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore(); }
  if (pluie > 0) { c.save(); c.globalAlpha = pluie; c.strokeStyle = 'rgba(200,220,255,.55)'; c.lineWidth = 2; for (const [x0, y0, p] of D.gouttes) { const y = (y0 + t * 1400 * p) % (H + 60) - 30, x = (x0 + y * .15) % W; c.beginPath(); c.moveTo(x, y); c.lineTo(x + 6, y + 40 * p); c.stroke(); } c.restore(); }
}

// ---------------------------------------------------------------- Kalahari (Dédé et les suricates). Branche morte à gauche, terrier au centre.
const KSOL = 880, BRANCHE = [560, 430];
function prepKalahari() {
  if (DEC2.kal) return; const r = rng(44), D = DEC2.kal = {};
  const f = toile(W, H), k = f.getContext('2d');
  degrade(k, [[0, '#8fd0f0'], [.55, '#f6e0b0'], [1, '#e0a060']]);
  couche(k, 6, (q) => { for (let i = 0; i < 6; i++) { const x = r() * W; q.fillStyle = 'rgba(210,120,70,.7)'; q.beginPath(); q.ellipse(x, KSOL - 60, 500 + r() * 300, 160, 0, Math.PI, 0); q.fill(); } });
  couche(k, 2, (q) => { const x = 1500; q.strokeStyle = '#4a3020'; q.lineWidth = 30; q.lineCap = 'round'; q.beginPath(); q.moveTo(x, KSOL - 40); q.lineTo(x - 10, KSOL - 300); q.lineTo(x - 140, KSOL - 420); q.moveTo(x - 10, KSOL - 300); q.lineTo(x + 140, KSOL - 440); q.stroke(); q.fillStyle = '#6a7a3a'; q.beginPath(); q.ellipse(x, KSOL - 470, 330, 70, 0, 0, 7); q.fill(); q.fillStyle = '#556a2e'; q.beginPath(); q.ellipse(x - 40, KSOL - 490, 230, 40, 0, 0, 7); q.fill(); });
  D.fond = f;
  const s = toile(W, H), q = s.getContext('2d');
  const g = q.createLinearGradient(0, KSOL - 40, 0, H); g.addColorStop(0, '#e8b070'); g.addColorStop(1, '#b8743a'); q.fillStyle = g; q.beginPath(); q.moveTo(0, H); for (let x = 0; x <= W; x += 40) q.lineTo(x, KSOL - 30 + Math.sin(x / 260) * 14); q.lineTo(W, H); q.fill();
  for (let i = 0; i < 900; i++) rond(q, r() * W, KSOL - 20 + r() * 220, 1 + r() * 2.5, r() < .5 ? 'rgba(255,230,190,.4)' : 'rgba(120,60,20,.2)');
  herbes(q, r, 80, KSOL - 10, KSOL + 100, 30, 80, ['#b8a050', '#c8b060', '#9a8a40']);
  // terrier
  q.fillStyle = '#5a3018'; q.beginPath(); q.ellipse(1080, KSOL + 70, 120, 34, 0, 0, 7); q.fill(); q.fillStyle = '#c8884a'; q.beginPath(); q.ellipse(1080, KSOL + 50, 170, 30, 0, Math.PI, 0); q.fill();
  // branche morte (perchoir de Dédé)
  q.strokeStyle = '#8a6a48'; q.lineCap = 'round'; q.lineWidth = 34; q.beginPath(); q.moveTo(420, KSOL + 40); q.quadraticCurveTo(470, 700, 520, BRANCHE[1] + 30); q.stroke();
  q.strokeStyle = '#8a6a48'; q.lineWidth = 22; q.beginPath(); q.moveTo(380, BRANCHE[1] + 10); q.lineTo(700, BRANCHE[1] - 10); q.stroke(); q.strokeStyle = '#b89870'; q.lineWidth = 8; q.beginPath(); q.moveTo(390, BRANCHE[1] + 2); q.lineTo(690, BRANCHE[1] - 16); q.stroke();
  D.sol = s;
}
function sceneKalahari(c, t, cam, acteurs) {
  prepKalahari(); const D = DEC2.kal;
  cadre(c, cam, D.fond, D.sol, acteurs, (c) => { c.filter = 'blur(10px)'; c.fillStyle = 'rgba(140,90,40,.85)'; c.beginPath(); c.ellipse(-60, H + 40, 380, 200, 0, 0, 7); c.fill(); c.beginPath(); c.ellipse(W + 80, H + 60, 420, 200, 0, 0, 7); c.fill(); }, 'rgba(255,200,120,.35)', .4);
  // chaleur qui tremble
  c.save(); c.globalAlpha = .08; c.fillStyle = '#fff'; for (let i = 0; i < 6; i++) c.fillRect(0, 700 + i * 30 + Math.sin(t * 3 + i) * 6, W, 3); c.restore();
}

// ---------------------------------------------------------------- prairie de nuit (Vanessa) : herbes hautes, lucioles qui clignotent
const PSOL = 900;
function prepPrairie() {
  if (DEC2.prai) return; const r = rng(53), D = DEC2.prai = {};
  const f = toile(W, H), k = f.getContext('2d');
  degrade(k, [[0, '#0a1430'], [.6, '#1a2a4a'], [1, '#22304a']]);
  for (let i = 0; i < 260; i++) rond(k, r() * W, r() * H * .6, .5 + r() * 1.6, `rgba(255,255,240,${.3 + r() * .6})`);
  const lune = k.createRadialGradient(1550, 180, 0, 1550, 180, 220); lune.addColorStop(0, 'rgba(255,250,220,1)'); lune.addColorStop(.25, 'rgba(255,250,220,1)'); lune.addColorStop(.3, 'rgba(255,250,220,.25)'); lune.addColorStop(1, 'rgba(255,250,220,0)'); k.fillStyle = lune; k.fillRect(1300, 0, 500, 450);
  couche(k, 6, (q) => { for (let i = 0; i < 16; i++) { const x = r() * W; q.fillStyle = 'rgba(10,20,30,.9)'; q.beginPath(); q.ellipse(x, PSOL - 230, 120 + r() * 80, 220 + r() * 100, 0, 0, 7); q.fill(); } });
  D.fond = f;
  const s = toile(W, H), q = s.getContext('2d');
  q.fillStyle = '#14281e'; q.fillRect(0, PSOL - 40, W, H); herbes(q, r, 900, PSOL - 30, H, 60, 200, ['#1e3a28', '#24442e', '#183020', '#2a4a30']);
  D.sol = s; D.mouches = Array.from({ length: 70 }, () => [r() * W, 200 + r() * 650, r() * 10, .5 + r()]);
}
function scenePrairie(c, t, cam, acteurs, o = {}) {
  prepPrairie(); const D = DEC2.prai, { mouches = 1 } = o;
  cadre(c, cam, D.fond, D.sol, (c) => {
    if (mouches > 0) { c.save(); c.globalCompositeOperation = 'screen'; for (const [x0, y0, ph, v] of D.mouches) { const a = Math.max(0, Math.sin(t * 2.2 * v + ph)) ** 3 * mouches, x = x0 + Math.sin(t * .4 * v + ph) * 60, y = y0 + Math.cos(t * .5 * v + ph) * 30; if (a < .02) continue; const g = c.createRadialGradient(x, y, 0, x, y, 30); g.addColorStop(0, `rgba(240,255,140,${a})`); g.addColorStop(1, 'rgba(200,255,80,0)'); c.fillStyle = g; c.fillRect(x - 30, y - 30, 60, 60); } c.restore(); }
    acteurs(c);
  }, (c) => { c.filter = 'blur(12px)'; c.strokeStyle = 'rgba(8,16,12,.95)'; c.lineWidth = 24; c.lineCap = 'round'; for (let i = 0; i < 14; i++) { const x = i < 7 ? -60 + i * 40 : W - 300 + (i - 7) * 50; c.beginPath(); c.moveTo(x, H + 40); c.quadraticCurveTo(x + 30, H - 250, x + 60 + Math.sin(t + i) * 10, H - 420); c.stroke(); } }, 'rgba(80,120,200,.3)', .55);
}

// ---------------------------------------------------------------- forêt tropicale (Jessica) : feuillage, branche fleurie, fleurs roses
const JBR = [700, 760];
function fleurRose(q, x, y, s, r) { q.save(); q.translate(x, y); q.scale(s, s); for (let i = 0; i < 5; i++) { q.save(); q.rotate(i / 5 * 6.283 + r * .3); const p = ell(0, -38, 22, 40); q.fillStyle = '#f7c8dc'; q.fill(p); q.strokeStyle = '#a04a70'; q.lineWidth = 4; q.stroke(p); q.restore(); } rond(q, 0, 0, 14, '#f0c030'); q.restore(); }
function prepJungle() {
  if (DEC2.jun) return; const r = rng(61), D = DEC2.jun = {};
  const f = toile(W, H), k = f.getContext('2d');
  degrade(k, [[0, '#cfe8c0'], [.5, '#6aa070'], [1, '#2a5a3a']]);
  couche(k, 10, (q) => { for (let i = 0; i < 40; i++) { const x = r() * W, y = r() * H; q.fillStyle = `rgba(${40 + r() * 40 | 0},${110 + r() * 60 | 0},${60 + r() * 30 | 0},.75)`; q.beginPath(); q.ellipse(x, y, 120 + r() * 150, 50 + r() * 60, r() * 3, 0, 7); q.fill(); } });
  couche(k, 3, (q) => { for (let i = 0; i < 26; i++) { const x = r() * W, y = r() * H * .9, a = r() * 6; q.save(); q.translate(x, y); q.rotate(a); q.fillStyle = r() < .5 ? '#2f6a3a' : '#3a7a44'; q.beginPath(); q.moveTo(0, 0); q.quadraticCurveTo(110, -60, 240, 0); q.quadraticCurveTo(110, 60, 0, 0); q.fill(); q.strokeStyle = 'rgba(200,240,190,.4)'; q.lineWidth = 3; q.beginPath(); q.moveTo(0, 0); q.lineTo(240, 0); q.stroke(); q.restore(); } });
  D.fond = f;
  const s = toile(W, H), q = s.getContext('2d');
  q.strokeStyle = '#5a3a22'; q.lineCap = 'round'; q.lineWidth = 40; q.beginPath(); q.moveTo(-50, JBR[1] + 80); q.quadraticCurveTo(600, JBR[1] - 20, 1300, JBR[1] + 30); q.quadraticCurveTo(1700, JBR[1] + 60, W + 60, JBR[1] - 20); q.stroke();
  q.strokeStyle = 'rgba(255,220,180,.25)'; q.lineWidth = 10; q.beginPath(); q.moveTo(-50, JBR[1] + 66); q.quadraticCurveTo(600, JBR[1] - 34, 1300, JBR[1] + 16); q.stroke();
  for (let i = 0; i < 12; i++) { const x = 1150 + r() * 700, y = JBR[1] - 30 - r() * 130; fleurRose(q, x, y, .8 + r() * .5, r()); }
  for (let i = 0; i < 8; i++) { const x = r() * 400, y = JBR[1] - 20 - r() * 100; fleurRose(q, x, y, .6 + r() * .4, r()); }
  D.sol = s;
}
function sceneJungle(c, t, cam, acteurs) {
  prepJungle(); const D = DEC2.jun;
  cadre(c, cam, D.fond, D.sol, acteurs, (c) => { c.filter = 'blur(14px)'; c.fillStyle = 'rgba(20,60,30,.9)'; for (const [x, y, a] of [[-100, 150, .6], [W + 80, 900, 2.5], [W - 50, 100, 2.2]]) { c.save(); c.translate(x, y); c.rotate(a); c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(200, -140, 480, 0); c.quadraticCurveTo(200, 140, 0, 0); c.fill(); c.restore(); } }, 'rgba(255,240,180,.25)', .45);
  // rayons de soleil
  c.save(); c.globalCompositeOperation = 'screen'; for (let i = 0; i < 4; i++) { const x0 = 300 + i * 380 + Math.sin(t * .3 + i) * 20; const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, 'rgba(255,250,200,.18)'); g.addColorStop(1, 'rgba(255,250,200,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(x0, 0); c.lineTo(x0 + 80, 0); c.lineTo(x0 + 300, H); c.lineTo(x0 + 120, H); c.closePath(); c.fill(); } c.restore();
}

// ---------------------------------------------------------------- roselière au printemps (Jean-Michel) : étang, roseaux, nid accroché
const NID = [1100, 720];
function roseau(q, x, yb, h, a, col = '#7a9a3a') { q.strokeStyle = col; q.lineWidth = 10; q.lineCap = 'round'; q.beginPath(); q.moveTo(x, yb); q.quadraticCurveTo(x + a * .3, yb - h * .6, x + a, yb - h); q.stroke(); q.fillStyle = '#7a5a32'; q.beginPath(); q.ellipse(x + a, yb - h - 30, 14, 44, a * .002, 0, 7); q.fill(); }
function prepRoseaux() {
  if (DEC2.ros) return; const r = rng(72), D = DEC2.ros = {};
  const f = toile(W, H), k = f.getContext('2d');
  degrade(k, [[0, '#bfe4f4'], [.6, '#e8f0d8'], [1, '#a8c890']]);
  couche(k, 8, (q) => { for (let i = 0; i < 80; i++) roseau(q, r() * W, 760, 300 + r() * 250, (r() - .5) * 80, 'rgba(120,150,80,.7)'); });
  D.fond = f;
  const s = toile(W, H), q = s.getContext('2d');
  const g = q.createLinearGradient(0, 800, 0, H); g.addColorStop(0, '#6a9ab0'); g.addColorStop(1, '#3a6a80'); q.fillStyle = g; q.fillRect(0, 820, W, H);
  q.strokeStyle = 'rgba(255,255,255,.35)'; q.lineWidth = 3; for (let i = 0; i < 40; i++) { const x = r() * W, y = 840 + r() * 220; q.beginPath(); q.moveTo(x, y); q.lineTo(x + 60 + r() * 80, y); q.stroke(); }
  for (const x of [NID[0] - 140, NID[0] - 60, NID[0] + 70, NID[0] + 150]) roseau(q, x, H + 20, 820 + r() * 120, (r() - .5) * 40);
  for (let i = 0; i < 16; i++) roseau(q, r() * W, H + 20, 500 + r() * 400, (r() - .5) * 80, '#6a8a32');
  D.sol = s;
}
function sceneRoseaux(c, t, cam, acteurs) {
  prepRoseaux(); const D = DEC2.ros;
  cadre(c, cam, D.fond, D.sol, acteurs, (c) => { c.filter = 'blur(12px)'; for (const x of [-40, 60, W - 80, W + 10]) roseau(c, x, H + 100, 1000, 30 + Math.sin(t * .8 + x) * 20, '#3a5a1a'); }, 'rgba(255,240,200,.25)', .4);
}

// ---------------------------------------------------------------- fond sableux d'Indonésie (Mireille) : sable gris, rayons, particules
const SSOL = 860;
function prepSable() {
  if (DEC2.sab) return; const r = rng(84), D = DEC2.sab = {};
  const f = toile(W, H), k = f.getContext('2d');
  degrade(k, [[0, '#3a8ab0'], [.6, '#1e5a7a'], [1, '#164a60']]);
  couche(k, 10, (q) => { q.fillStyle = 'rgba(120,140,140,.5)'; q.beginPath(); q.moveTo(0, H); for (let x = 0; x <= W; x += 60) q.lineTo(x, 700 + Math.sin(x / 300) * 40); q.lineTo(W, H); q.fill(); });
  D.fond = f;
  const s = toile(W, H), q = s.getContext('2d');
  const g = q.createLinearGradient(0, SSOL - 30, 0, H); g.addColorStop(0, '#a8a898'); g.addColorStop(1, '#6a6a60'); q.fillStyle = g; q.beginPath(); q.moveTo(0, H); for (let x = 0; x <= W; x += 40) q.lineTo(x, SSOL - 20 + Math.sin(x / 200) * 10); q.lineTo(W, H); q.fill();
  for (let i = 0; i < 1400; i++) rond(q, r() * W, SSOL - 10 + r() * 240, .8 + r() * 2, r() < .5 ? 'rgba(255,255,240,.25)' : 'rgba(40,40,30,.25)');
  q.strokeStyle = 'rgba(70,70,60,.3)'; q.lineWidth = 4; for (let i = 0; i < 20; i++) { const y = SSOL + 20 + i * 11; q.beginPath(); for (let x = 0; x <= W; x += 30) q.lineTo(x, y + Math.sin(x / 40 + i) * 4); q.stroke(); }
  D.sol = s; D.part = Array.from({ length: 160 }, () => [r() * W, r() * H, .6 + r() * 2, r() * 10, .2 + r() * .8]);
}
function sceneSable(c, t, cam, acteurs) {
  prepSable(); const D = DEC2.sab;
  cadre(c, cam, D.fond, D.sol, acteurs, null, 'rgba(120,200,230,.3)', .55);
  c.save(); c.globalCompositeOperation = 'screen';
  for (let i = 0; i < 5; i++) { const x0 = 200 + i * 360 + Math.sin(t * .35 + i) * 40, a = .06 + .03 * Math.sin(t * .7 + i); const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, `rgba(200,240,255,${a})`); g.addColorStop(1, 'rgba(200,240,255,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(x0, 0); c.lineTo(x0 + 90, 0); c.lineTo(x0 - 100, H); c.lineTo(x0 - 260, H); c.closePath(); c.fill(); }
  for (const [x0, y0, rr, ph, pr] of D.part) { const x = ((x0 + Math.sin(t * .3 + ph) * 30 - cam.x * pr * .4) % W + W) % W, y = ((y0 - t * 8 * pr) % H + H) % H; rond(c, x, y, rr, `rgba(220,240,255,${.1 + .2 * pr})`); }
  // caustiques sur le sable
  c.globalAlpha = .12; c.strokeStyle = '#fff'; c.lineWidth = 3; for (let i = 0; i < 12; i++) { const x = (i * 170 + t * 30) % (W + 200) - 100; c.beginPath(); c.ellipse(x, SSOL + 60 + (i % 3) * 50, 70, 16, Math.sin(t + i) * .3, 0, 7); c.stroke(); }
  c.restore();
}

// ---------------------------------------------------------------- tableau de liège d'enquêteur (fil rouge) et salle d'identification
function fichePolice(c, x, y, s, prenom, num, chef, portrait, ang = 0, tampon = null) {
  c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s);
  c.fillStyle = 'rgba(0,0,0,.3)'; c.fillRect(-150, -170, 316, 390);
  c.fillStyle = '#fbf6e8'; c.strokeStyle = '#8a7a5a'; c.lineWidth = 3; c.fillRect(-160, -180, 320, 390); c.strokeRect(-160, -180, 320, 390);
  c.fillStyle = '#c8d4dc'; c.fillRect(-130, -150, 260, 220); c.save(); c.beginPath(); c.rect(-130, -150, 260, 220); c.clip();
  c.strokeStyle = 'rgba(60,70,80,.4)'; c.lineWidth = 2; for (let i = 0; i < 8; i++) { c.beginPath(); c.moveTo(-130, -140 + i * 28); c.lineTo(130, -140 + i * 28); c.stroke(); }
  portrait(c); c.restore();
  c.fillStyle = '#1a1a1a'; c.fillRect(-90, 40, 180, 44); titre(c, num, 0, 62, 28, { couleur: '#fff', contour: '#1a1a1a', ombre: false });
  titre(c, prenom, 0, 118, 40, { couleur: BRUN, contour: '#fbf6e8', ombre: false });
  titre(c, chef, 0, 168, Math.min(26, 26 * 300 / Math.max(1, chef.length * 17)), { couleur: ROUGE, contour: '#fbf6e8', poids: 800, ombre: false });
  rond(c, 0, -170, 14, ROUGE); rond(c, -4, -174, 4, 'rgba(255,255,255,.7)');
  if (tampon) { c.save(); c.rotate(-.25); c.globalAlpha = .85; c.strokeStyle = ROUGE; c.lineWidth = 8; c.strokeRect(-150, -40, 300, 80); titre(c, tampon, 0, 0, 40, { couleur: ROUGE, contour: 'rgba(0,0,0,0)', ombre: false }); c.restore(); }
  c.restore();
}
function liege(c) {
  if (!DEC2.lie) { const f = toile(W, H), k = f.getContext('2d'), r = rng(91); k.fillStyle = '#c08a4a'; k.fillRect(0, 0, W, H); for (let i = 0; i < 9000; i++) rond(k, r() * W, r() * H, .8 + r() * 2.2, r() < .5 ? 'rgba(90,50,20,.35)' : 'rgba(250,210,150,.3)'); const v = k.createRadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 1200); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(40,20,5,.6)'); k.fillStyle = v; k.fillRect(0, 0, W, H); k.strokeStyle = '#5a3a1a'; k.lineWidth = 40; k.strokeRect(0, 0, W, H); DEC2.lie = f; }
  c.drawImage(DEC2.lie, 0, 0);
}
function filRouge(c, x0, y0, x1, y1, k = 1) { if (k <= 0) return; const x = lerp(x0, x1, k), y = lerp(y0, y1, k); c.save(); c.strokeStyle = '#d0202a'; c.lineWidth = 6; c.beginPath(); c.moveTo(x0, y0); c.quadraticCurveTo((x0 + x) / 2, (y0 + y) / 2 + 30 * k, x, y); c.stroke(); c.restore(); }
function salleIdentification(c, t) {
  degrade(c, [[0, '#9aa4a8'], [1, '#6a7478']]);
  c.strokeStyle = 'rgba(30,30,30,.55)'; c.lineWidth = 4; c.font = '700 30px Montserrat'; c.fillStyle = 'rgba(30,30,30,.7)'; c.textAlign = 'left';
  for (let i = 0; i < 9; i++) { const y = 900 - i * 90; c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); c.fillText(`${(i * .5).toFixed(1).replace('.', ',')} m`, 20, y - 10); }
  c.fillStyle = '#4a4e50'; c.fillRect(0, 900, W, H - 900);
  c.save(); c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(W / 2, 0, 0, W / 2, 0, 1100); g.addColorStop(0, 'rgba(255,250,230,.35)'); g.addColorStop(1, 'rgba(255,250,230,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore();
}
