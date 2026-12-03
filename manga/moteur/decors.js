// Moteur manga — décors (dessinés dans le repère 1080×1920)
'use strict';
function ville(c, seed, baseY, hMin, hMax, col, fenetres, lumFen = 1) {
  const r = rng(seed); c.fillStyle = col; let x = -300;
  const bats = [];
  while (x < W + 300) { const w = 50 + r() * 110, h = hMin + r() * (hMax - hMin); bats.push([x, w, h, r()]); x += w + r() * 8; }
  c.beginPath();
  for (const [bx, w, h, k] of bats) {
    c.rect(bx, baseY - h, w, h + 900);
    if (k > .7) c.rect(bx + w * .45, baseY - h - 60, 5, 60);
    if (k < .2) { c.moveTo(bx, baseY - h); c.lineTo(bx + w / 2, baseY - h - 40); c.lineTo(bx + w, baseY - h); }
  }
  c.fill();
  if (fenetres) for (const [bx, w, h] of bats) for (let yy = baseY - h + 20; yy < baseY + 200; yy += 26) for (let xx = bx + 10; xx < bx + w - 14; xx += 20) {
    const k = r(); if (k > 1 - .18 * lumFen) { c.fillStyle = `rgba(255,${180 + k * 60 | 0},120,${.4 + k * .5})`; c.fillRect(xx, yy, 9, 13); }
  }
}
function ciel(c, stops, h = 1350) { const g = c.createLinearGradient(0, 0, 0, h); stops.forEach(([k, col]) => g.addColorStop(k, col)); c.fillStyle = g; c.fillRect(-200, -200, W + 400, H + 400); }
function etoiles(c, t, n, seed, hMax = 600) { const r = rng(seed); c.fillStyle = '#fff'; for (let i = 0; i < n; i++) { const x = r() * W, y = r() * hMax; c.globalAlpha = (.3 + .7 * Math.abs(Math.sin(t * 2 + i))) * .7; c.fillRect(x, y, 2.5, 2.5); } c.globalAlpha = 1; }
function couche(c, t, zoom, d, f, ancre = [540, 1350], derive = 6) { c.save(); const z = 1 + (zoom - 1) * d; c.translate(ancre[0], ancre[1]); c.scale(z, z); c.translate(-ancre[0] - t * derive * d, -ancre[1]); f(); c.restore(); }

const DECORS = {
  toit(c, t, o = {}) {
    const zoom = o.zoom || 1;
    ciel(c, [[0, '#170c33'], [.35, '#55286e'], [.62, '#d6436a'], [.82, '#ff8a45'], [1, '#ffd27a']]);
    etoiles(c, t, 60, 7, 500);
    couche(c, t, zoom, .15, () => {
      const sg = c.createRadialGradient(540, 1100, 120, 540, 1100, 800);
      sg.addColorStop(0, 'rgba(255,240,180,.95)'); sg.addColorStop(.3, 'rgba(255,190,110,.5)'); sg.addColorStop(1, 'rgba(255,120,80,0)');
      c.fillStyle = sg; c.fillRect(-300, 200, W + 600, 1800);
      c.save(); c.globalCompositeOperation = 'lighter'; c.translate(540, 1100); c.rotate(t * .05);
      for (let i = 0; i < 16; i++) { c.rotate(Math.PI * 2 / 16); c.fillStyle = 'rgba(255,220,170,.06)'; c.beginPath(); c.moveTo(0, 0); c.lineTo(1600, -90); c.lineTo(1600, 90); c.fill(); }
      c.restore();
      c.fillStyle = '#fff4cf'; c.beginPath(); c.arc(540, 1100, 230, 0, 7); c.fill();
      nuages(c, t, 3, ['rgba(120,40,90,.75)', 'rgba(255,150,130,.7)']);
    });
    couche(c, t, zoom, .3, () => ville(c, 11, 1330, 80, 260, '#a8456e', false));
    couche(c, t, zoom, .5, () => ville(c, 21, 1420, 120, 380, '#5e2350', false));
    couche(c, t, zoom, .75, () => ville(c, 31, 1540, 160, 520, '#2c1031', true));
    couche(c, t, zoom, 1, () => toitPremierPlan(c, '#120a1a', '#ff9a5a'));
  },
  toitNuit(c, t, o = {}) {
    const zoom = o.zoom || 1;
    ciel(c, [[0, '#03040f'], [.45, '#0d1338'], [.8, '#2a2160'], [1, '#4a3070']]);
    etoiles(c, t, 140, 8, 1000);
    couche(c, t, zoom, .1, () => {
      const g = c.createRadialGradient(780, 420, 40, 780, 420, 420); g.addColorStop(0, 'rgba(200,210,255,.5)'); g.addColorStop(1, 'rgba(120,130,255,0)');
      c.fillStyle = g; c.fillRect(300, 0, 900, 900);
      c.fillStyle = '#eef0ff'; c.beginPath(); c.arc(780, 420, 120, 0, 7); c.fill();
      c.fillStyle = 'rgba(180,185,220,.5)'; c.beginPath(); c.arc(740, 390, 22, 0, 7); c.arc(820, 460, 14, 0, 7); c.arc(800, 370, 10, 0, 7); c.fill();
      nuages(c, t, 4, ['rgba(40,40,90,.7)', 'rgba(70,60,130,.5)']);
    });
    couche(c, t, zoom, .3, () => ville(c, 11, 1330, 80, 260, '#1d1a48', true, .6));
    couche(c, t, zoom, .5, () => ville(c, 21, 1420, 120, 380, '#120f30', true, .9));
    couche(c, t, zoom, .75, () => ville(c, 31, 1540, 160, 520, '#08061a', true, 1.4));
    couche(c, t, zoom, 1, () => toitPremierPlan(c, '#04030b', '#5a6ad0'));
  },
  cuisine(c, t, o = {}) {
    c.fillStyle = '#f2d6ae'; c.fillRect(-500, 0, W + 1000, H);
    // papier peint à motifs
    c.fillStyle = 'rgba(200,150,100,.18)'; for (let y = 40; y < 1100; y += 90) for (let x = (y / 90 % 2) * 45 - 450; x < W + 450; x += 90) { c.beginPath(); c.arc(x, y, 9, 0, 7); c.fill(); }
    // fenêtre de nuit
    c.fillStyle = '#1b2350'; c.fillRect(90, 250, 380, 470);
    c.save(); c.beginPath(); c.rect(90, 250, 380, 470); c.clip(); c.translate(0, -560); ville(c, 5, 1300, 100, 400, '#0b0f2a', true, 1.6); c.restore();
    c.fillStyle = '#fff6e4'; c.fillRect(70, 230, 420, 22); c.fillRect(70, 718, 420, 26); c.fillRect(268, 250, 18, 470); c.fillRect(90, 470, 380, 14);
    c.fillStyle = '#e8597a'; c.beginPath(); c.moveTo(60, 220); c.quadraticCurveTo(110, 500, 80, 760); c.lineTo(40, 760); c.lineTo(40, 220); c.fill();
    c.beginPath(); c.moveTo(500, 220); c.quadraticCurveTo(450, 500, 480, 760); c.lineTo(520, 760); c.lineTo(520, 220); c.fill();
    // carrelage + plan de travail
    c.fillStyle = '#fbf3e6'; c.fillRect(-500, 1000, W + 1000, 300);
    trait(c, 2, 'rgba(150,120,90,.35)'); c.beginPath(); for (let x = -490; x < W + 490; x += 70) { c.moveTo(x, 1000); c.lineTo(x, 1300); } for (let y = 1000; y < 1300; y += 70) { c.moveTo(-500, y); c.lineTo(W + 500, y); } c.stroke();
    c.fillStyle = '#8a5a3a'; c.fillRect(-500, 1290, W + 1000, 60); c.fillStyle = '#6a4028'; c.fillRect(-500, 1350, W + 1000, 600);
    c.fillStyle = '#5a3420'; for (let x = -520; x < W + 400; x += 270) { c.fillRect(x, 1380, 240, 500); } c.fillStyle = '#d8b070'; for (let x = -520; x < W + 400; x += 270) c.fillRect(x + 100, 1420, 40, 10);
    // placards hauts
    c.fillStyle = '#a06c46'; c.fillRect(560, 160, 520, 420); c.fillStyle = '#8a5a3a'; c.fillRect(580, 180, 230, 380); c.fillRect(830, 180, 230, 380);
    // frigo avec dessins
    c.fillStyle = '#eef2f6'; c.fillRect(820, 640, 260, 1300); trait(c, 4, '#b8c2cc'); c.strokeRect(820, 640, 260, 1300); c.beginPath(); c.moveTo(820, 1080); c.lineTo(1080, 1080); c.stroke();
    c.fillStyle = '#fff'; c.fillRect(850, 700, 110, 140); c.fillStyle = '#ffd23f'; c.beginPath(); c.arc(905, 750, 24, 0, 7); c.fill(); c.fillStyle = '#4fa0e8'; c.fillRect(870, 790, 70, 30);
    c.fillStyle = '#ff5a8a'; c.beginPath(); c.arc(905, 702, 8, 0, 7); c.fill();
    c.fillStyle = '#fff'; c.fillRect(970, 860, 90, 120); trait(c, 3, '#e86060'); c.beginPath(); c.moveTo(985, 900); c.lineTo(1015, 875); c.lineTo(1045, 900); c.lineTo(1045, 960); c.lineTo(985, 960); c.closePath(); c.stroke();
    // calendrier
    c.fillStyle = '#fff'; c.fillRect(600, 640, 170, 210); c.fillStyle = '#d02a40'; c.fillRect(600, 640, 170, 44);
    trait(c, 2, '#999'); c.beginPath(); for (let y = 700; y < 850; y += 30) { c.moveTo(610, y); c.lineTo(760, y); } c.stroke();
    // lampe suspendue + halo
    trait(c, 4, '#3a2a20'); c.beginPath(); c.moveTo(540, 0); c.lineTo(540, 200); c.stroke();
    c.fillStyle = '#e8a040'; c.beginPath(); c.moveTo(470, 260); c.lineTo(610, 260); c.lineTo(570, 200); c.lineTo(510, 200); c.closePath(); c.fill();
    const g = c.createRadialGradient(540, 280, 20, 540, 300, 900); g.addColorStop(0, 'rgba(255,230,160,.6)'); g.addColorStop(1, 'rgba(255,200,120,0)');
    c.fillStyle = g; c.fillRect(-500, 0, W + 1000, H);
    if (o.nuit) { c.fillStyle = 'rgba(10,15,60,.62)'; c.fillRect(-500, 0, W + 1000, H); const g2 = c.createRadialGradient(540, 280, 10, 540, 300, 500); g2.addColorStop(0, 'rgba(255,220,150,.45)'); g2.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = g2; c.fillRect(-500, 0, W + 1000, H); }
  },
  cuisineNuit(c, t, o = {}) { DECORS.cuisine(c, t, { ...o, nuit: true }); },
  // cuisine vue plus large, avec le sol (pour les plans en pied)
  cuisineSol(c, t, o = {}) {
    c.save(); c.translate(540, 0); c.scale(.74, .74); c.translate(-540, 0); DECORS.cuisine(c, t, { nuit: o.nuit }); c.restore();
    const y0 = 1420, g = c.createLinearGradient(0, y0, 0, H); g.addColorStop(0, '#9a6e4a'); g.addColorStop(1, '#5e3e28'); c.fillStyle = g; c.fillRect(-300, y0, W + 600, H - y0 + 100);
    trait(c, 3, 'rgba(60,30,15,.45)'); c.beginPath();
    for (let i = -12; i <= 12; i++) { c.moveTo(540 + i * 70, y0); c.lineTo(540 + i * 230, H + 100); }
    for (let k = 0; k < 7; k++) { const y = y0 + Math.pow(k / 6, 1.7) * (H - y0 + 60); c.moveTo(-300, y); c.lineTo(W + 300, y); }
    c.stroke();
    c.fillStyle = 'rgba(255,220,160,.12)'; c.beginPath(); c.ellipse(540, 1620, 520, 120, 0, 0, 7); c.fill();
    c.fillStyle = '#4a2c1a'; c.fillRect(-300, y0 - 8, W + 600, 14);
    if (o.nuit) { c.fillStyle = 'rgba(10,15,60,.55)'; c.fillRect(-300, y0, W + 600, H); }
  },
  cuisineNuitSol(c, t, o = {}) { DECORS.cuisineSol(c, t, { ...o, nuit: true }); },
  rue(c, t, o = {}) {
    ciel(c, [[0, '#050818'], [.6, '#16204a'], [1, '#3a2a5a']], 1200);
    etoiles(c, t, 50, 3, 500);
    // barres d'immeubles (HLM)
    const r = rng(44);
    for (const [x, w, h, col] of [[-60, 420, 1300, '#1a1d3a'], [380, 360, 1100, '#22264a'], [700, 460, 1400, '#181b36']]) {
      c.fillStyle = col; c.fillRect(x, 1500 - h, w, h);
      for (let yy = 1500 - h + 40; yy < 1460; yy += 70) for (let xx = x + 30; xx < x + w - 40; xx += 64) { const k = r(); c.fillStyle = k > .55 ? `rgba(255,${190 + k * 50 | 0},120,${.5 + k * .4})` : 'rgba(40,50,90,.8)'; c.fillRect(xx, yy, 36, 44); }
      c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(x, 1500 - h, 14, h);
    }
    // sol mouillé
    const g = c.createLinearGradient(0, 1500, 0, H); g.addColorStop(0, '#2a2c48'); g.addColorStop(1, '#0c0d1c'); c.fillStyle = g; c.fillRect(0, 1500, W, 500);
    c.save(); c.globalAlpha = .25; c.translate(0, 3000); c.scale(1, -1); c.beginPath(); c.rect(0, 1500, W, 420); c.clip(); c.filter = 'blur(6px)';
    for (const [x, w, h, col] of [[-60, 420, 1300, '#3a3d6a'], [380, 360, 1100, '#42467a'], [700, 460, 1400, '#383b66']]) { c.fillStyle = col; c.fillRect(x, 1500 - h, w, h); }
    c.filter = 'none'; c.restore();
    // lampadaires
    for (const x of [150, 930]) {
      c.fillStyle = '#0b0b16'; c.fillRect(x - 8, 900, 16, 640); c.fillRect(x - 8, 900, x < 540 ? 90 : -90, 14);
      const lx = x + (x < 540 ? 80 : -80);
      c.save(); c.globalCompositeOperation = 'lighter';
      const cone = c.createLinearGradient(0, 910, 0, 1560); cone.addColorStop(0, 'rgba(255,200,120,.35)'); cone.addColorStop(1, 'rgba(255,180,100,0)');
      c.fillStyle = cone; c.beginPath(); c.moveTo(lx - 20, 915); c.lineTo(lx + 20, 915); c.lineTo(lx + 230, 1560); c.lineTo(lx - 230, 1560); c.fill();
      const halo = c.createRadialGradient(lx, 915, 0, lx, 915, 120); halo.addColorStop(0, 'rgba(255,230,170,.9)'); halo.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = halo; c.fillRect(lx - 120, 795, 240, 240);
      c.restore();
    }
    // abribus
    c.fillStyle = 'rgba(120,180,255,.15)'; c.fillRect(420, 1260, 260, 260); trait(c, 6, '#2a3050'); c.strokeRect(420, 1260, 260, 260);
    c.fillStyle = '#e8eef8'; c.fillRect(440, 1290, 90, 130);
    pluieLumiere(c, t, 14, 9, 'rgba(255,190,120,.25)');
  },
  seminaire(c, t, o = {}) {
    c.fillStyle = '#0b0818'; c.fillRect(0, 0, W, H);
    // grand écran
    const ec = c.createLinearGradient(0, 220, 0, 980); ec.addColorStop(0, '#1a1050'); ec.addColorStop(1, '#3a1a6a');
    c.fillStyle = ec; c.fillRect(60, 220, 960, 760); trait(c, 10, '#000'); c.strokeRect(60, 220, 960, 760);
    c.save(); c.beginPath(); c.rect(60, 220, 960, 760); c.clip();
    // courbe qui monte
    trait(c, 14, '#3dff9a'); c.beginPath(); c.moveTo(120, 900); for (let i = 1; i <= 10; i++) c.lineTo(120 + i * 84, 900 - Math.pow(i / 10, 2.2) * 560 + Math.sin(i * 2) * 25); c.stroke();
    c.fillStyle = 'rgba(61,255,154,.15)'; c.lineTo(960, 960); c.lineTo(120, 960); c.fill();
    c.font = '900 120px "Inter", sans-serif'; c.textAlign = 'center'; c.fillStyle = '#ffd25a'; c.fillText('+100 %', 640, 440);
    c.restore();
    c.font = '800 54px "Inter", sans-serif'; c.textAlign = 'center'; c.fillStyle = '#ffd25a'; c.fillText('CERCLE INVEST', 540, 190);
    c.beginPath(); c.arc(540, 120, 36, 0, 7); trait(c, 8, '#ffd25a'); c.stroke(); c.beginPath(); c.arc(540, 120, 16, 0, 7); c.stroke();
    // bannières latérales
    for (const x of [0, 1000]) { c.fillStyle = '#4a1a6a'; c.fillRect(x, 300, 80, 1000); c.fillStyle = '#ffd25a'; c.fillRect(x + 30, 320, 20, 960); }
    // scène
    c.fillStyle = '#1a1030'; c.fillRect(0, 1280, W, 700); c.fillStyle = '#ffd25a'; c.fillRect(0, 1276, W, 6);
    // projecteurs
    c.save(); c.globalCompositeOperation = 'lighter';
    for (const [x, a] of [[200, .35], [880, -.35], [540, 0]]) {
      const sw = Math.sin(t * .7 + x) * .08;
      c.save(); c.translate(x, -20); c.rotate(a + sw);
      const g = c.createLinearGradient(0, 0, 0, 1600); g.addColorStop(0, 'rgba(255,230,180,.35)'); g.addColorStop(1, 'rgba(255,200,150,0)');
      c.fillStyle = g; c.beginPath(); c.moveTo(-30, 0); c.lineTo(30, 0); c.lineTo(260, 1600); c.lineTo(-260, 1600); c.fill(); c.restore();
    }
    c.restore();
    pluieLumiere(c, t, 24, 4, 'rgba(255,210,120,.3)');
  },
  chambre(c, t, o = {}) {
    c.fillStyle = '#10142a'; c.fillRect(0, 0, W, H);
    c.fillStyle = '#1a2040'; c.fillRect(0, 0, W, 1300);
    for (const [x, y, w, h, col] of [[120, 300, 240, 340, '#3a2050'], [420, 260, 200, 280, '#20405a'], [700, 340, 260, 200, '#503020']]) { c.fillStyle = col; c.fillRect(x, y, w, h); trait(c, 4, '#0a0a18'); c.strokeRect(x, y, w, h); }
    c.fillStyle = '#0c0f22'; c.fillRect(0, 1300, W, 700);
    const g = c.createRadialGradient(540, 1400, 30, 540, 1400, 900); g.addColorStop(0, 'rgba(120,170,255,.45)'); g.addColorStop(1, 'rgba(60,100,255,0)');
    c.fillStyle = g; c.fillRect(0, 0, W, H);
  },
};
function nuages(c, t, seed, cols) {
  const rn = rng(seed);
  for (let i = 0; i < 9; i++) {
    const y = 620 + rn() * 520, w = 300 + rn() * 500, x = ((rn() * W * 1.6 + t * (14 + rn() * 20)) % (W * 1.6)) - 300;
    c.fillStyle = cols[i % 2]; c.beginPath(); c.ellipse(x, y, w / 2, 14 + rn() * 14, 0, 0, 7); c.ellipse(x + w * .2, y - 10, w / 3, 12, 0, 0, 7); c.fill();
  }
}
function toitPremierPlan(c, col, rim) {
  c.fillStyle = col; c.fillRect(-300, 1560, W + 600, 600);
  c.fillStyle = rim; c.fillRect(-300, 1556, W + 600, 6);
  c.fillStyle = col; for (let x = -200; x < W + 300; x += 120) c.fillRect(x, 1470, 12, 90);
  c.fillRect(-300, 1466, W + 600, 12);
}
