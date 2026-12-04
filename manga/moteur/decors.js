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
    c.save(); c.globalCompositeOperation = 'screen'; const hz = c.createLinearGradient(0, 1000, 0, 1600); hz.addColorStop(0, 'rgba(255,170,110,0)'); hz.addColorStop(.5, 'rgba(255,190,130,.4)'); hz.addColorStop(1, 'rgba(255,150,100,0)'); c.fillStyle = hz; c.fillRect(-300, 1000, W + 600, 600); c.restore();
    couche(c, t, zoom, 1, () => toitPremierPlan(c, '#3a1a2a', '#ffb070'));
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
    if (o.nuit) c.fillStyle = '#1b2350'; else { const gf = c.createLinearGradient(0, 250, 0, 720); gf.addColorStop(0, '#f6b27a'); gf.addColorStop(1, '#ffe0a8'); c.fillStyle = gf; }
    c.fillRect(90, 250, 380, 470);
    c.save(); c.beginPath(); c.rect(90, 250, 380, 470); c.clip(); c.translate(0, -560); ville(c, 5, 1300, 100, 400, o.nuit ? '#0b0f2a' : '#c98a7a', !!o.nuit, 1.6); c.restore();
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
    if (!o.nuit) { // rayons de soleil par la fenêtre + poussières
      c.save(); c.globalCompositeOperation = 'screen';
      for (let i = 0; i < 5; i++) { const x0 = 110 + i * 75; c.fillStyle = `rgba(255,214,150,${.10 + (i % 2) * .05})`; c.beginPath(); c.moveTo(x0, 260); c.lineTo(x0 + 60, 260); c.lineTo(x0 + 760, 1950); c.lineTo(x0 + 560, 1950); c.fill(); }
      const tache = c.createRadialGradient(560, 1150, 20, 560, 1150, 420); tache.addColorStop(0, 'rgba(255,220,160,.45)'); tache.addColorStop(1, 'rgba(255,200,140,0)'); c.fillStyle = tache; c.fillRect(0, 700, W, 900);
      const rd = rng(4); c.fillStyle = 'rgba(255,240,210,.8)'; for (let i = 0; i < 50; i++) { const x = 150 + rd() * 700 + Math.sin(t * .5 + i) * 20, y = 300 + rd() * 1300 + ((t * 8 * (rd() + .3)) % 200); c.beginPath(); c.arc(x, y, 1.5 + rd() * 2.5, 0, 7); c.fill(); }
      c.restore();
      const coin = c.createRadialGradient(540, 900, 500, 540, 900, 1400); coin.addColorStop(0, 'rgba(90,40,30,0)'); coin.addColorStop(1, 'rgba(90,40,30,.35)'); c.fillStyle = coin; c.fillRect(-500, 0, W + 1000, H);
    }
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
  // rue au coucher du soleil, en perspective (peinte : brume, contre-jour, ombres longues)
  rue(c, t, o = {}) {
    const VX = 560, VY = 1120, F = 1000, CH = 1.25;
    const pr = (X, Y, Z) => [VX + F * X / Z, VY + F * (CH - Y) / Z];
    const brume = Z => 1 - Math.exp(-Z / 38);
    const melange = (a, b, k) => { const p = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)); const A = p(a), B = p(b); return `rgb(${A.map((v, i) => Math.round(lerp(v, B[i], k))).join(',')})`; };
    const CIEL = '#f6c27a';
    // ciel
    ciel(c, [[0, '#6f7fb0'], [.25, '#d9a07c'], [.45, '#f4b56c'], [.58, '#ffd89a'], [.62, '#ffe6b8']], VY + 60);
    const sol = c.createRadialGradient(VX, VY - 40, 10, VX, VY - 40, 700); sol.addColorStop(0, 'rgba(255,250,220,1)'); sol.addColorStop(.12, 'rgba(255,226,160,.85)'); sol.addColorStop(1, 'rgba(255,180,100,0)');
    c.fillStyle = sol; c.fillRect(-300, -200, W + 600, VY + 300);
    // nuages peints
    const rn = rng(5);
    for (let i = 0; i < 14; i++) { const y = 120 + rn() * 650, x = (rn() * 1600 + t * 6 * (1 + rn())) % 1700 - 300, w = 180 + rn() * 380;
      const g = c.createLinearGradient(0, y - 30, 0, y + 30); g.addColorStop(0, 'rgba(255,232,200,.75)'); g.addColorStop(1, 'rgba(214,130,120,.55)');
      c.fillStyle = g; c.beginPath(); for (let k = 0; k < 5; k++) c.ellipse(x + k * w / 5, y + Math.sin(k * 2 + i) * 8, w / 4, 18 + rn() * 16, 0, 0, 7); c.fill(); }
    // collines + ville lointaine dans la brume
    c.fillStyle = 'rgba(214,150,130,.75)'; c.beginPath(); c.moveTo(-300, VY); for (let x = -300; x <= W + 300; x += 40) c.lineTo(x, VY - 60 - Math.sin(x * .008) * 40 - Math.sin(x * .021) * 18); c.lineTo(W + 300, VY + 10); c.fill();
    const rv = rng(9); c.fillStyle = 'rgba(226,168,140,.85)';
    for (let x = 200; x < 920; x += 26 + rv() * 30) { const h = 30 + rv() * 110; c.fillRect(x, VY - h, 22 + rv() * 30, h + 10); }
    c.fillStyle = 'rgba(200,120,110,.7)'; for (const px of [260, 330, 820, 900]) { c.fillRect(px, VY - 150, 4, 150); for (let k = 0; k < 6; k++) { c.beginPath(); c.ellipse(px + 2 + Math.cos(k) * 22, VY - 150 + Math.sin(k) * 6, 26, 6, k, 0, 7); c.fill(); } }
    // chaussée + trottoirs
    const sol0 = c.createLinearGradient(0, VY, 0, H); sol0.addColorStop(0, '#e9b47e'); sol0.addColorStop(.25, '#c98d62'); sol0.addColorStop(1, '#7c5444');
    c.fillStyle = sol0; c.fillRect(-300, VY, W + 600, H);
    for (const k of [-1, 1]) { const q = [pr(k * 3.4, 0, 2), pr(k * 3.4, 0, 90), pr(k * 5, 0, 90), pr(k * 5, 0, 2)];
      poly(c, q); const gt = c.createLinearGradient(0, VY, 0, H); gt.addColorStop(0, '#f0c296'); gt.addColorStop(1, k < 0 ? '#8d6352' : '#a8765a'); c.fillStyle = gt; c.fill();
      trait(c, 3, 'rgba(90,50,40,.5)'); c.beginPath(); const a = pr(k * 3.4, 0, 1.6), b2 = pr(k * 3.4, 0, 90); c.moveTo(a[0], a[1]); c.lineTo(b2[0], b2[1]); c.stroke();
      trait(c, 1.5, 'rgba(90,50,40,.25)'); c.beginPath(); for (let z = 2; z < 60; z *= 1.25) { const p1 = pr(k * 3.4, 0, z), p2 = pr(k * 5, 0, z); c.moveTo(p1[0], p1[1]); c.lineTo(p2[0], p2[1]); } c.stroke(); }
    // texture de la chaussée
    const rs = rng(3); c.fillStyle = 'rgba(90,50,40,.12)'; for (let i = 0; i < 260; i++) { const z = 1.8 + rs() * 40, x = (rs() - .5) * 6.4, p = pr(x, 0, z); c.fillRect(p[0], p[1], 30 / z * 4, 6 / z * 3); }
    // façades : gauche à l'ombre (bleu-vert), droite éclairée (chaude)
    const couleurs = ['#e8d2a8', '#7fb3a8', '#e0a46e', '#d98a6c', '#f0dcb4', '#9cc0b0', '#e6bf86'];
    for (const k of [-1, 1]) {
      const rb = rng(k > 0 ? 71 : 37); let z = 1.6;
      const bats = []; while (z < 80) { const L = 3 + rb() * 6, h = 7 + rb() * 9, col = couleurs[Math.floor(rb() * couleurs.length)]; bats.push([z, z + L, h, col, rb()]); z += L; }
      for (const [z0, z1, h, col, rr] of bats.reverse()) {
        const zm = (z0 + z1) / 2, voile = brume(zm), ombre = k < 0;
        const base = melange(col, ombre ? '#5a6a8a' : '#ffd8a0', ombre ? .35 : .15), cf = melange(base.startsWith('rgb') ? col : col, CIEL, voile);
        const fac = [pr(k * 5, 0, z0), pr(k * 5, 0, z1), pr(k * 5, h, z1), pr(k * 5, h, z0)];
        poly(c, fac); c.fillStyle = melange(col, ombre ? '#4a5a80' : '#ffcf90', ombre ? .38 : .12); c.fill();
        c.fillStyle = `rgba(246,194,122,${voile})`; c.fill();
        // fenêtres et volets
        const nf = Math.max(1, Math.floor((z1 - z0) / 1.6)), ne = Math.floor(h / 3);
        if (zm < 45) for (let e = 0; e < ne; e++) for (let i = 0; i < nf; i++) {
          const za = z0 + (i + .3) * (z1 - z0) / nf, zb = za + (z1 - z0) / nf * .45, ya = 2.6 + e * 3, yb = ya + 1.4;
          if (e === 0) continue;
          const q = [pr(k * 5, ya, za), pr(k * 5, ya, zb), pr(k * 5, yb, zb), pr(k * 5, yb, za)];
          poly(c, q); c.fillStyle = ombre ? `rgba(40,50,80,${.85 - voile})` : `rgba(120,70,60,${.8 - voile})`; c.fill();
          if (!ombre && (i + e) % 3 === 0) { c.fillStyle = `rgba(255,230,170,${.7 - voile})`; c.fill(); }
          if (zm < 20) { trait(c, 2, `rgba(255,240,210,${.6 - voile})`); c.stroke();
            const v = [pr(k * 5, ya, zb), pr(k * 5, ya, zb + .35), pr(k * 5, yb, zb + .35), pr(k * 5, yb, zb)]; poly(c, v); c.fillStyle = `rgba(70,110,100,${.8 - voile})`; c.fill(); }
          if (e === 1 && rr > .4 && zm < 25) { const bl = [pr(k * 4.6, ya - .15, za - .2), pr(k * 4.6, ya - .15, zb + .2), pr(k * 5, ya - .15, zb + .2), pr(k * 5, ya - .15, za - .2)]; poly(c, bl); c.fillStyle = `rgba(60,40,40,${.7 - voile})`; c.fill(); }
        }
        // rez-de-chaussée : boutique + store rayé
        if (zm < 40) { const sa = .9 - voile;
          const ent = [pr(k * 5, 0, z0 + .4), pr(k * 5, 0, z1 - .4), pr(k * 5, 2.3, z1 - .4), pr(k * 5, 2.3, z0 + .4)]; poly(c, ent); c.fillStyle = `rgba(50,40,45,${sa})`; c.fill();
          if (rr > .3) { const st = [pr(k * 5, 2.7, z0 + .2), pr(k * 5, 2.7, z1 - .2), pr(k * 4, 2.2, z1 - .2), pr(k * 4, 2.2, z0 + .2)];
            poly(c, st); c.fillStyle = rr > .65 ? `rgba(200,80,70,${sa})` : `rgba(60,130,120,${sa})`; c.fill();
            c.save(); poly(c, st); c.clip(); for (let zz = z0; zz < z1; zz += .5) { poly(c, [pr(k * 5, 2.7, zz), pr(k * 5, 2.7, zz + .25), pr(k * 4, 2.2, zz + .25), pr(k * 4, 2.2, zz)]); c.fillStyle = `rgba(255,240,220,${sa * .6})`; c.fill(); } c.restore(); }
          // plantes en pot
          if (rr > .5 && zm < 22) { const p = pr(k * 4.7, 0, z0 + .8), sc = 1 / (z0 + .8) * 900; c.fillStyle = `rgba(150,80,50,${sa})`; c.fillRect(p[0] - sc * .18, p[1] - sc * .4, sc * .36, sc * .4);
            c.fillStyle = `rgba(70,110,60,${sa})`; c.beginPath(); for (let j = 0; j < 7; j++) c.ellipse(p[0] + Math.cos(j) * sc * .2, p[1] - sc * (.55 + .15 * Math.sin(j * 2)), sc * .16, sc * .12, j, 0, 7); c.fill(); }
        }
        poly(c, fac); trait(c, 2, `rgba(90,50,50,${.4 * (1 - voile)})`); c.stroke();
        // bord du toit
        const tt = [pr(k * 5, h, z0), pr(k * 5, h, z1), pr(k * 4.6, h + .3, z1), pr(k * 4.6, h + .3, z0)]; poly(c, tt); c.fillStyle = melange(col, '#5a3a3a', .4 + voile * .2); c.fill();
      }
    }
    // passants au loin (silhouettes dans la brume)
    const rp = rng(17);
    for (let i = 0; i < 12; i++) { const z = 12 + rp() * 40, x = (rp() - .5) * 8, dir = rp() > .5 ? 1 : -1, zz = z + (((t * 1.2 * dir + rp() * 20) % 20) + 20) % 20, p = pr(x, 0, zz), hh = 1.7 * F / zz; if (zz < 4) continue;
      const v = brume(zz); c.fillStyle = `rgba(${Math.round(lerp(110, 246, v))},${Math.round(lerp(60, 194, v))},${Math.round(lerp(70, 122, v))},.95)`;
      const bob = Math.abs(Math.sin(t * 6 + i)) * hh * .02; c.beginPath(); c.ellipse(p[0], p[1] - hh * .9 - bob, hh * .09, hh * .1, 0, 0, 7); c.fill();
      c.beginPath(); c.roundRect(p[0] - hh * .12, p[1] - hh * .8 - bob, hh * .24, hh * .45, hh * .06); c.fill();
      c.fillRect(p[0] - hh * .09 + Math.sin(t * 6 + i) * hh * .04, p[1] - hh * .38, hh * .07, hh * .38); c.fillRect(p[0] + hh * .02 - Math.sin(t * 6 + i) * hh * .04, p[1] - hh * .38, hh * .07, hh * .38); }
    // ombres longues des bâtiments (droite → gauche) + rayons
    c.save(); c.globalCompositeOperation = 'multiply';
    for (let z = 3; z < 50; z *= 1.45) { const a = pr(5, 0, z), b2 = pr(5, 0, z * 1.18), c1 = pr(-5, 0, z * 1.05), c2 = pr(-5, 0, z * 1.3); c.fillStyle = 'rgba(150,100,140,.35)'; poly(c, [a, b2, c2, c1]); c.fill(); }
    c.restore();
    c.save(); c.globalCompositeOperation = 'screen';
    for (let i = 0; i < 6; i++) { const a = -.9 + i * .32 + Math.sin(t * .2 + i) * .02; c.fillStyle = `rgba(255,220,160,${.07 + (i % 2) * .04})`; c.beginPath(); c.moveTo(VX, VY - 40); c.lineTo(VX + Math.cos(a) * 2400, VY - 40 + Math.sin(a + 1.2) * 2400); c.lineTo(VX + Math.cos(a + .1) * 2400, VY - 40 + Math.sin(a + 1.3) * 2400); c.fill(); }
    const hz = c.createLinearGradient(0, VY - 300, 0, VY + 250); hz.addColorStop(0, 'rgba(255,214,150,0)'); hz.addColorStop(.5, 'rgba(255,224,170,.55)'); hz.addColorStop(1, 'rgba(255,214,150,0)'); c.fillStyle = hz; c.fillRect(-300, VY - 300, W + 600, 550);
    c.restore();
    // poussières dans la lumière
    const rd = rng(8); c.fillStyle = 'rgba(255,240,200,.7)'; for (let i = 0; i < 40; i++) { const x = (rd() * W + t * 12 * (rd() + .2)) % W, y = 300 + rd() * 1300 + Math.sin(t + i) * 20; c.beginPath(); c.arc(x, y, 1.5 + rd() * 2, 0, 7); c.fill(); }
  },
  // devant le collège, fin d'après-midi : façade de briques claires, grille verte, platanes, trottoir
  // studio d'influenceuse : ring light, néon, écran de likes, sol brillant
  studio(c, t, o = {}) {
    const mur = c.createLinearGradient(0, 0, 0, 1400); mur.addColorStop(0, '#140a24'); mur.addColorStop(1, '#2e1442'); c.fillStyle = mur; c.fillRect(-300, 0, W + 600, 1400);
    // guirlande lumineuse
    trait(c, 3, '#3a2a4a'); c.beginPath(); c.moveTo(-300, 180); for (let x = -300; x <= W + 300; x += 120) c.quadraticCurveTo(x + 60, 240, x + 120, 180); c.stroke();
    for (let x = -240; x < W + 300; x += 60) { const y = 180 + Math.sin(((x + 300) % 120) / 120 * Math.PI) * 45, a = .6 + .4 * Math.sin(t * 3 + x);
      const g = c.createRadialGradient(x, y, 0, x, y, 30); g.addColorStop(0, `rgba(255,220,160,${a})`); g.addColorStop(1, 'rgba(255,220,160,0)'); c.fillStyle = g; c.fillRect(x - 30, y - 30, 60, 60); }
    // néon « TOI D'ABORD »
    c.save(); c.translate(540, 390); c.rotate(-.04); const fl = Math.floor(t * 12) % 37 === 0 ? .4 : 1;
    c.font = 'italic 900 110px "Inter"'; c.textAlign = 'center'; c.lineJoin = 'round';
    c.shadowColor = '#ff4fb0'; c.shadowBlur = 60 * fl; c.lineWidth = 10; c.strokeStyle = `rgba(255,120,200,${fl})`; c.strokeText("TOI D'ABORD", 0, 0);
    c.shadowBlur = 20 * fl; c.fillStyle = `rgba(255,230,245,${fl})`; c.fillText("TOI D'ABORD", 0, 0); c.restore();
    c.save(); c.font = '900 60px "Inter"'; c.fillStyle = '#ff7ad0'; c.shadowColor = '#ff4fb0'; c.shadowBlur = 30; c.textAlign = 'center'; c.fillText('♥', 160, 300); c.fillText('♥', 920, 300); c.restore();
    // grand écran : compteur d'abonnés
    c.fillStyle = '#0a0612'; c.beginPath(); c.roundRect(640, 540, 420, 300, 18); c.fill(); trait(c, 6, '#2a1a3a'); c.stroke();
    const ec = c.createLinearGradient(0, 560, 0, 820); ec.addColorStop(0, '#5a1a6a'); ec.addColorStop(1, '#1a0a3a'); c.fillStyle = ec; c.fillRect(660, 560, 380, 260);
    c.fillStyle = '#fff'; c.font = '900 64px "Inter"'; c.textAlign = 'center'; c.fillText((2000000 + Math.floor(t * 137)).toLocaleString('fr-FR'), 850, 700);
    c.fillStyle = '#ffb0e0'; c.font = '700 30px "Inter"'; c.fillText('abonnés · en direct', 850, 750);
    for (let i = 0; i < 6; i++) { const k = ((t * .5 + i / 6) % 1), x = 700 + i * 60, y = 800 - k * 220; c.globalAlpha = 1 - k; c.fillStyle = '#ff5fa8'; c.font = '40px "Inter"'; c.fillText('♥', x, y); } c.globalAlpha = 1;
    // étagère + plantes + plaque dorée
    c.fillStyle = '#4a2a3a'; c.fillRect(-100, 900, 420, 22);
    for (const [x, h] of [[-20, 120], [90, 90], [230, 140]]) { c.fillStyle = '#e8d8e0'; c.fillRect(x - 30, 900 - 60, 60, 60); trait(c, 3); c.strokeRect(x - 30, 840, 60, 60);
      c.fillStyle = '#4e9a6a'; for (let i = 0; i < 5; i++) { c.beginPath(); c.ellipse(x + (i - 2) * 14, 840 - h * .5, 14, h * .5, (i - 2) * .3 + Math.sin(t + i) * .03, 0, 7); c.fill(); } }
    // ring light sur trépied
    const rx = 200, ry = 740; trait(c, 8, '#1a1a22'); c.beginPath(); c.moveTo(rx, ry + 180); c.lineTo(rx, 1380); c.moveTo(rx, 1380); c.lineTo(rx - 90, 1480); c.moveTo(rx, 1380); c.lineTo(rx + 90, 1480); c.stroke();
    c.save(); c.globalCompositeOperation = 'screen'; const rg = c.createRadialGradient(rx, ry, 100, rx, ry, 420); rg.addColorStop(0, 'rgba(255,240,250,.55)'); rg.addColorStop(1, 'rgba(255,200,240,0)'); c.fillStyle = rg; c.fillRect(rx - 420, ry - 420, 840, 840); c.restore();
    trait(c, 34, '#fff6fc'); c.shadowColor = '#ffd0f0'; c.shadowBlur = 50; c.beginPath(); c.arc(rx, ry, 160, 0, 7); c.stroke(); c.shadowBlur = 0; trait(c, 4, '#c8b0c8'); c.beginPath(); c.arc(rx, ry, 178, 0, 7); c.arc(rx, ry, 142, 0, 7); c.stroke();
    // sol brillant
    const so = c.createLinearGradient(0, 1400, 0, H); so.addColorStop(0, '#3a1a4e'); so.addColorStop(1, '#12081c'); c.fillStyle = so; c.fillRect(-300, 1400, W + 600, H);
    c.save(); c.globalAlpha = .25; c.fillStyle = '#ff7ad0'; c.fillRect(300, 1420, 480, 6); c.fillStyle = '#fff'; c.beginPath(); c.ellipse(rx, 1560, 160, 26, 0, 0, 7); c.fill(); c.restore();
    trait(c, 2, 'rgba(255,150,220,.12)'); c.beginPath(); for (let i = -10; i <= 10; i++) { c.moveTo(540 + i * 60, 1400); c.lineTo(540 + i * 220, H + 40); } c.stroke();
    // bokeh
    const rb = rng(77); for (let i = 0; i < 18; i++) { const x = rb() * W, y = (rb() * 1300 + t * 12 * (rb() + .2)) % 1400, r = 10 + rb() * 26;
      c.fillStyle = `rgba(255,${150 + (i % 3) * 40},230,${.08 + .06 * Math.sin(t * 2 + i)})`; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }
  },
  college(c, t, o = {}) {
    ciel(c, [[0, '#7d8fc4'], [.3, '#e0a888'], [.5, '#ffc98a'], [.62, '#ffe2b0']], 1250);
    const so = c.createRadialGradient(880, 620, 10, 880, 620, 600); so.addColorStop(0, 'rgba(255,245,210,.95)'); so.addColorStop(1, 'rgba(255,190,120,0)'); c.fillStyle = so; c.fillRect(-300, 0, W + 600, 1300);
    ville(c, 52, 1000, 60, 220, 'rgba(214,150,140,.7)', false);
    // bâtiment du collège
    const bx0 = -200, bx1 = 1280, by0 = 560, by1 = 1260;
    const fa = c.createLinearGradient(0, by0, 0, by1); fa.addColorStop(0, '#ecc79c'); fa.addColorStop(1, '#c98f6c'); c.fillStyle = fa; c.fillRect(bx0, by0, bx1 - bx0, by1 - by0);
    c.fillStyle = '#9a5a4c'; c.fillRect(bx0, by0 - 30, bx1 - bx0, 36);
    trait(c, 1.4, 'rgba(120,70,60,.18)'); c.beginPath(); for (let y = by0 + 20; y < by1; y += 22) { c.moveTo(bx0, y); c.lineTo(bx1, y); } c.stroke();
    for (let e = 0; e < 3; e++) for (let i = 0; i < 9; i++) { const x = -150 + i * 165, y = by0 + 50 + e * 190; if (e === 2 && i > 2 && i < 6) continue;
      c.fillStyle = '#6a5a70'; c.fillRect(x, y, 110, 130); c.fillStyle = (i + e) % 4 === 0 ? 'rgba(255,230,170,.8)' : 'rgba(160,190,220,.6)'; c.fillRect(x + 8, y + 8, 94, 114);
      trait(c, 4, '#f6ead8'); c.strokeRect(x + 4, y + 4, 102, 122); c.beginPath(); c.moveTo(x + 55, y + 4); c.lineTo(x + 55, y + 126); c.stroke(); }
    // fronton + nom
    c.fillStyle = '#2e5a6a'; c.beginPath(); c.roundRect(250, 930, 580, 90, 10); c.fill(); trait(c, 4, '#f6ead8'); c.stroke();
    c.fillStyle = '#fff6e6'; c.font = '900 50px "Inter"'; c.textAlign = 'center'; c.fillText(o.nom || 'COLLÈGE JEAN-MOULIN', 540, 992);
    c.fillStyle = '#3a3040'; c.fillRect(380, 1040, 320, 220);
    // drapeaux
    for (const [x, col] of [[250, '#2a4aa0'], [290, '#f4f4f4'], [330, '#d02a40']]) { c.fillStyle = col; c.fillRect(x - 160, 860 + Math.sin(t * 3 + x) * 3, 34, 50); }
    // mur bas + grille verte
    c.fillStyle = '#d8b48c'; c.fillRect(-300, 1260, W + 600, 90); c.fillStyle = '#b48868'; c.fillRect(-300, 1260, W + 600, 14);
    trait(c, 7, '#2f6a4a'); c.beginPath(); for (let x = -300; x < W + 300; x += 34) { if (x > 370 && x < 710) continue; c.moveTo(x, 1262); c.lineTo(x, 1110); } c.moveTo(-300, 1130); c.lineTo(370, 1130); c.moveTo(710, 1130); c.lineTo(W + 300, 1130); c.stroke();
    c.fillStyle = '#2f6a4a'; for (let x = -300; x < W + 300; x += 34) { if (x > 370 && x < 710) continue; c.beginPath(); c.moveTo(x - 7, 1112); c.lineTo(x, 1092); c.lineTo(x + 7, 1112); c.fill(); }
    // portail ouvert
    for (const k of [-1, 1]) { const x = 540 + k * 170; c.fillStyle = '#244f38'; c.fillRect(x - 14, 1060, 28, 300); }
    // trottoir
    const tr = c.createLinearGradient(0, 1350, 0, H); tr.addColorStop(0, '#d9b08c'); tr.addColorStop(1, '#8a6656'); c.fillStyle = tr; c.fillRect(-300, 1350, W + 600, H);
    trait(c, 2, 'rgba(90,60,50,.3)'); c.beginPath(); for (let k = 0; k < 8; k++) { const y = 1360 + Math.pow(k / 7, 1.5) * 560; c.moveTo(-300, y); c.lineTo(W + 300, y); } for (let i = -10; i <= 10; i++) { c.moveTo(540 + i * 60, 1352); c.lineTo(540 + i * 200, H + 40); } c.stroke();
    // platanes
    for (const [x, sc] of [[-40, 1.1], [1060, 1.25]]) {
      c.fillStyle = '#8a7a5a'; c.beginPath(); c.moveTo(x - 26 * sc, 1500); c.quadraticCurveTo(x - 10, 1100, x - 18 * sc, 760); c.lineTo(x + 18 * sc, 760); c.quadraticCurveTo(x + 10, 1100, x + 26 * sc, 1500); c.fill(); trait(c, 4); c.stroke();
      const rf = rng(x + 3); for (let i = 0; i < 16; i++) { const a = rf() * 7, r = rf() * 220 * sc, fx = x + Math.cos(a) * r + Math.sin(t * 1.2 + i) * 4, fy = 640 + Math.sin(a) * r * .55;
        c.fillStyle = ['#6a9a5a', '#8ab468', '#4e7a4a', '#a6c47a'][i % 4]; c.beginPath(); c.ellipse(fx, fy, 110 * sc, 80 * sc, 0, 0, 7); c.fill(); }
    }
    // panneau « attention école »
    c.fillStyle = '#555'; c.fillRect(890, 1150, 10, 360); c.fillStyle = '#fff'; c.beginPath(); c.moveTo(895, 1080); c.lineTo(955, 1180); c.lineTo(835, 1180); c.closePath(); c.fill(); trait(c, 9, '#d02a40'); c.stroke();
    c.fillStyle = '#222'; c.beginPath(); c.arc(880, 1145, 9, 0, 7); c.arc(907, 1150, 8, 0, 7); c.fill();
    // lumière rasante + feuilles qui volent
    c.save(); c.globalCompositeOperation = 'screen'; const lr = c.createLinearGradient(1080, 600, 0, 1600); lr.addColorStop(0, 'rgba(255,214,150,.4)'); lr.addColorStop(1, 'rgba(255,190,120,0)'); c.fillStyle = lr; c.fillRect(-300, 0, W + 600, H); c.restore();
    const rl = rng(21); for (let i = 0; i < 14; i++) { const x = (rl() * W - t * 40 * (rl() + .4)) % W + W, y = (500 + rl() * 1300 + t * 30 * rl() + Math.sin(t * 2 + i) * 30) % 1900;
      c.save(); c.translate(x % W, y); c.rotate(t * 2 + i); c.fillStyle = ['#d8a04a', '#c8743a', '#a6c47a'][i % 3]; c.beginPath(); c.ellipse(0, 0, 12, 6, 0, 0, 7); c.fill(); c.restore(); }
  },
  // sous le pont, au crépuscule : voûte de béton, quai mouillé, rivière et ville au loin, lampadaire orange
  pont(c, t, o = {}) {
    const VX = 540, VY = 1180;
    ciel(c, [[0, '#1d1a44'], [.35, '#4a3170'], [.55, '#b0567a'], [.62, '#f08a5a'], [.66, '#ffc27a']], VY + 40);
    const soleil = c.createRadialGradient(700, VY - 30, 10, 700, VY - 30, 520); soleil.addColorStop(0, 'rgba(255,200,130,.8)'); soleil.addColorStop(1, 'rgba(255,140,100,0)'); c.fillStyle = soleil; c.fillRect(-300, 300, W + 600, 1100);
    ville(c, 41, VY - 10, 60, 260, 'rgba(70,40,90,.9)', true, 1.2);
    ville(c, 43, VY + 4, 30, 140, 'rgba(110,60,100,.85)', false);
    // rivière et reflets
    const ri = c.createLinearGradient(0, VY, 0, 1420); ri.addColorStop(0, '#d9876a'); ri.addColorStop(.4, '#6a4a7a'); ri.addColorStop(1, '#2a2348'); c.fillStyle = ri; c.fillRect(-300, VY, W + 600, 260);
    const rr = rng(6);
    for (let i = 0; i < 70; i++) { const x = rr() * W, y = VY + 6 + rr() * 220, w = 20 + rr() * 90, k = Math.sin(t * 2 + i) * .5 + .5;
      c.fillStyle = rr() > .5 ? `rgba(255,200,140,${.25 + k * .3})` : `rgba(255,240,200,${.15 + k * .25})`; c.fillRect(x + Math.sin(t * 1.5 + i) * 6, y, w * (y - VY) / 220 + 8, 3); }
    // quai pavé mouillé
    const q = c.createLinearGradient(0, 1420, 0, H); q.addColorStop(0, '#4a3d5a'); q.addColorStop(1, '#1e1a2c'); c.fillStyle = q; c.fillRect(-300, 1420, W + 600, H);
    c.fillStyle = '#6a5a6a'; c.fillRect(-300, 1412, W + 600, 14);
    trait(c, 2, 'rgba(10,8,20,.45)'); c.beginPath();
    for (let k = 0; k < 9; k++) { const y = 1430 + Math.pow(k / 8, 1.6) * 520; c.moveTo(-300, y); c.lineTo(W + 300, y); }
    for (let i = -14; i <= 14; i++) { c.moveTo(VX + i * 50, 1426); c.lineTo(VX + i * 170, H + 40); } c.stroke();
    // flaques qui reflètent le ciel et la lampe
    for (const [x, y, w] of [[300, 1700, 220], [760, 1820, 260], [560, 1560, 140]]) { const g = c.createLinearGradient(0, y - 20, 0, y + 20); g.addColorStop(0, 'rgba(240,150,110,.55)'); g.addColorStop(1, 'rgba(120,90,160,.45)'); c.fillStyle = g; c.beginPath(); c.ellipse(x, y, w, w * .12, 0, 0, 7); c.fill(); }
    // voûte du pont (béton), ouverture en arc
    c.save(); c.beginPath(); c.rect(-300, -200, W + 600, 1650); c.moveTo(-160, 1420); c.lineTo(-160, 700); c.bezierCurveTo(-120, 220, 1200, 220, 1240, 700); c.lineTo(1240, 1420); c.closePath();
    const be = c.createLinearGradient(0, 0, 0, 1400); be.addColorStop(0, '#1a1726'); be.addColorStop(1, '#2e2838'); c.fillStyle = be; c.fill('evenodd'); c.restore();
    // nervures de la voûte (perspective)
    trait(c, 6, 'rgba(70,60,90,.6)'); c.beginPath(); for (let i = 0; i < 6; i++) { const y = 40 + i * 60; c.moveTo(-200, y + i * 30); c.quadraticCurveTo(540, y - 120 + i * 40, 1280, y + i * 30); } c.stroke();
    c.fillStyle = 'rgba(255,170,110,.18)'; c.beginPath(); c.moveTo(-160, 700); c.bezierCurveTo(-120, 220, 1200, 220, 1240, 700); c.lineTo(1200, 700); c.bezierCurveTo(1160, 270, -80, 270, -120, 700); c.fill();
    // piliers + graffitis
    for (const [x0, x1] of [[-300, 120], [960, 1380]]) {
      const pg = c.createLinearGradient(x0, 0, x1, 0); pg.addColorStop(0, '#221d2e'); pg.addColorStop(1, '#3a3246'); c.fillStyle = pg; c.fillRect(x0, 500, x1 - x0, 1000);
      const rg = rng(x0 + 999);
      for (let i = 0; i < 4; i++) { const gx = Math.max(x0, 0) + 10 + rg() * 90, gy = 900 + rg() * 420, col = ['#e0508a', '#4ad0c0', '#ffd25a', '#8a6af0'][i];
        c.save(); c.globalAlpha = .55; c.fillStyle = col; c.font = `900 ${40 + rg() * 30 | 0}px "Inter"`; c.translate(gx, gy); c.rotate(-.2 + rg() * .4); c.fillText(['L.', 'ZRK', '★', 'NO'][i], 0, 0); c.restore(); }
      c.fillStyle = 'rgba(60,110,70,.45)'; for (let i = 0; i < 8; i++) { c.beginPath(); c.ellipse(Math.max(x0, 0) + rg() * 120, 1400 - rg() * 60, 20 + rg() * 20, 10, 0, 0, 7); c.fill(); }
    }
    // lampadaire sur le pilier gauche + cône de lumière
    c.fillStyle = '#100c18'; c.fillRect(110, 640, 70, 16); c.fillRect(170, 640, 10, 60);
    c.save(); c.globalCompositeOperation = 'screen';
    const cone = c.createLinearGradient(0, 700, 0, 1800); cone.addColorStop(0, 'rgba(255,170,90,.45)'); cone.addColorStop(1, 'rgba(255,150,80,0)');
    c.fillStyle = cone; c.beginPath(); c.moveTo(150, 700); c.lineTo(210, 700); c.lineTo(760, 1900); c.lineTo(-100, 1900); c.fill();
    const halo = c.createRadialGradient(178, 710, 0, 178, 710, 160); halo.addColorStop(0, 'rgba(255,220,160,1)'); halo.addColorStop(.2, 'rgba(255,180,100,.5)'); halo.addColorStop(1, 'rgba(255,150,80,0)'); c.fillStyle = halo; c.fillRect(0, 540, 360, 340);
    const sl = c.createRadialGradient(330, 1700, 20, 330, 1700, 500); sl.addColorStop(0, 'rgba(255,170,100,.35)'); sl.addColorStop(1, 'rgba(255,150,80,0)'); c.fillStyle = sl; c.fillRect(-200, 1300, 1100, 700);
    c.restore();
    // brume au ras de l'eau + poussières
    c.save(); c.globalCompositeOperation = 'screen'; const br = c.createLinearGradient(0, VY - 120, 0, VY + 200); br.addColorStop(0, 'rgba(255,190,150,0)'); br.addColorStop(.5, 'rgba(255,190,160,.35)'); br.addColorStop(1, 'rgba(255,190,150,0)'); c.fillStyle = br; c.fillRect(-300, VY - 120, W + 600, 320); c.restore();
    const rd = rng(12); c.fillStyle = 'rgba(255,220,180,.7)'; for (let i = 0; i < 30; i++) { const x = (rd() * 700 + t * 10 * (rd() + .2)) % 800, y = 720 + rd() * 1000 + Math.sin(t + i) * 15; c.beginPath(); c.arc(x, y, 1.4 + rd() * 2, 0, 7); c.fill(); }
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
  lycee(c, t, o = {}) { DECORS.college(c, t, { ...o, nom: 'LYCÉE CAMUS' }); },
  // salle de classe : tableau vert, fenêtres à gauche, rangées de tables, horloge
  classe(c, t, o = {}) {
    const mur = c.createLinearGradient(0, 0, 0, 1400); mur.addColorStop(0, '#e9dcc4'); mur.addColorStop(1, '#cdb998'); c.fillStyle = mur; c.fillRect(-300, -300, W + 600, 1800);
    c.fillStyle = '#b09a7a'; c.fillRect(-300, 1180, W + 600, 30);
    for (let i = 0; i < 3; i++) { const x = -120 + i * 250, y = 260; c.fillStyle = '#9ec4e8'; c.fillRect(x, y, 200, 560);
      const g = c.createLinearGradient(x, y, x + 200, y + 560); g.addColorStop(0, 'rgba(255,255,255,.7)'); g.addColorStop(1, 'rgba(255,240,200,.2)'); c.fillStyle = g; c.fillRect(x, y, 200, 560);
      trait(c, 10, '#f4ede0'); c.strokeRect(x, y, 200, 560); c.beginPath(); c.moveTo(x + 100, y); c.lineTo(x + 100, y + 560); c.moveTo(x, y + 280); c.lineTo(x + 200, y + 280); c.stroke(); }
    c.fillStyle = '#6a4a30'; c.fillRect(600, 300, 560, 420); c.fillStyle = '#23463a'; c.fillRect(616, 316, 528, 388);
    c.fillStyle = 'rgba(255,255,255,.06)'; for (let i = 0; i < 6; i++) { c.beginPath(); c.ellipse(700 + i * 90, 420 + (i % 2) * 120, 80, 30, .3, 0, 7); c.fill(); }
    c.fillStyle = 'rgba(240,240,230,.9)'; c.font = 'italic 600 38px "Inter"'; c.textAlign = 'left'; c.fillText(o.tableau || 'Terminale B', 650, 380);
    c.font = '500 32px "Inter"'; c.fillText('Philo : « Qui sommes-nous', 650, 450); c.fillText('quand personne ne regarde ? »', 650, 494);
    c.fillStyle = '#8a6a4a'; c.fillRect(600, 716, 560, 16);
    c.fillStyle = '#fff'; c.beginPath(); c.arc(860, 170, 58, 0, 7); c.fill(); trait(c, 7, '#3a3040'); c.stroke();
    trait(c, 5, '#3a3040'); c.beginPath(); c.moveTo(860, 170); c.lineTo(860, 128); c.moveTo(860, 170); c.lineTo(860 + Math.cos(t * .2) * 40, 170 + Math.sin(t * .2) * 40); c.stroke();
    for (const [x, y, col] of [[440, 330, '#d06a4a'], [470, 560, '#4a8ad0']]) { c.fillStyle = col; c.fillRect(x, y, 110, 150); c.fillStyle = 'rgba(255,255,255,.7)'; c.fillRect(x + 14, y + 20, 82, 10); c.fillRect(x + 14, y + 44, 60, 8); }
    const sol = c.createLinearGradient(0, 1210, 0, H); sol.addColorStop(0, '#a88a6a'); sol.addColorStop(1, '#6a5040'); c.fillStyle = sol; c.fillRect(-300, 1210, W + 600, H);
    trait(c, 2, 'rgba(60,40,30,.25)'); c.beginPath(); for (let i = -12; i <= 12; i++) { c.moveTo(540 + i * 50, 1210); c.lineTo(540 + i * 220, H + 40); } c.stroke();
    for (let r = 0; r < 2; r++) for (let i = -1; i < 5; i++) { const y = 1200 + r * 110, s = 1 + r * .25, x = 80 + i * 250 * s - r * 60;
      c.fillStyle = '#5a5a66'; c.fillRect(x + 10 * s, y, 8 * s, 90 * s); c.fillRect(x + 170 * s, y, 8 * s, 90 * s);
      c.fillStyle = '#d8b88a'; c.fillRect(x, y - 14 * s, 190 * s, 20 * s); trait(c, 3); c.strokeRect(x, y - 14 * s, 190 * s, 20 * s); }
    c.save(); c.globalCompositeOperation = 'screen'; for (let i = 0; i < 3; i++) { c.fillStyle = 'rgba(255,230,170,.16)'; c.beginPath(); c.moveTo(-120 + i * 250, 260); c.lineTo(80 + i * 250, 260); c.lineTo(500 + i * 300, H); c.lineTo(140 + i * 300, H); c.fill(); } c.restore();
    const rp = rng(7); c.fillStyle = 'rgba(255,240,200,.5)'; for (let i = 0; i < 30; i++) { const x = (rp() * W + t * 8) % W, y = 300 + (rp() * 1300 + Math.sin(t + i) * 20); c.fillRect(x, y, 3, 3); }
  },
  // couloir : casiers en perspective, néons, carrelage brillant
  couloir(c, t, o = {}) {
    const fx = 540, fy = 900;
    c.fillStyle = '#d8d4c8'; c.fillRect(-300, -300, W + 600, 2400);
    c.fillStyle = '#eceae2'; c.beginPath(); c.moveTo(-300, -300); c.lineTo(W + 300, -300); c.lineTo(fx + 120, fy - 160); c.lineTo(fx - 120, fy - 160); c.fill();
    c.fillStyle = '#fff6dc'; c.fillRect(fx - 120, fy - 160, 240, 300); c.fillStyle = 'rgba(255,250,230,.9)'; c.fillRect(fx - 90, fy - 130, 80, 250); c.fillRect(fx + 10, fy - 130, 80, 250);
    for (const k of [-1, 1]) for (let i = 0; i < 9; i++) {
      const a = i / 9, b = (i + 1) / 9, f = u => Math.pow(u, .55);
      const x0 = fx + k * (120 + (1 - f(a)) * 900), x1 = fx + k * (120 + (1 - f(b)) * 900), h0 = 160 + (1 - f(a)) * 700, h1 = 160 + (1 - f(b)) * 700;
      c.fillStyle = (i % 2) ? '#3a6a9a' : '#346090'; c.beginPath(); c.moveTo(x0, fy - h0 * .9); c.lineTo(x1, fy - h1 * .9); c.lineTo(x1, fy + 140 + (h1 - 160) * .6); c.lineTo(x0, fy + 140 + (h0 - 160) * .6); c.fill();
      trait(c, 3, '#1a2a40'); c.stroke();
      c.fillStyle = 'rgba(10,20,40,.5)'; for (let v = 0; v < 3; v++) { const xx = lerp(x0, x1, .3), yy = fy - h0 * .7 + v * 12 * (h0 / 400); c.fillRect(Math.min(xx, xx + (x1 - x0) * .4), yy, Math.abs(x1 - x0) * .4, 3); }
      c.fillStyle = '#c0c8d0'; c.fillRect(lerp(x0, x1, .8) - 3, fy, 6, 20 * h0 / 400);
    }
    for (let i = 0; i < 5; i++) { const u = Math.pow(i / 5, .7), y = -200 + u * (fy - 140 + 200), w = 300 * (1 - u) + 40; const on = !(i === 2 && Math.sin(t * 23) > .7);
      c.fillStyle = on ? '#fffef4' : '#8a8a80'; c.fillRect(fx - w / 2, y, w, 14 * (1 - u) + 4); if (on) { c.fillStyle = 'rgba(255,255,230,.12)'; c.beginPath(); c.ellipse(fx, y + 20, w, 60 * (1 - u) + 10, 0, 0, 7); c.fill(); } }
    const sol = c.createLinearGradient(0, fy + 140, 0, H); sol.addColorStop(0, '#b8b0a0'); sol.addColorStop(1, '#7a7268'); c.fillStyle = sol;
    c.beginPath(); c.moveTo(fx - 120, fy + 140); c.lineTo(fx + 120, fy + 140); c.lineTo(W + 400, H + 100); c.lineTo(-400, H + 100); c.fill();
    trait(c, 2, 'rgba(60,50,40,.25)'); c.beginPath(); for (let i = -6; i <= 6; i++) { c.moveTo(fx + i * 20, fy + 140); c.lineTo(fx + i * 260, H + 100); } for (let k = 1; k < 9; k++) { const y = fy + 140 + Math.pow(k / 8, 1.8) * (H - fy); c.moveTo(-400, y); c.lineTo(W + 400, y); } c.stroke();
    c.fillStyle = 'rgba(255,255,240,.18)'; c.beginPath(); c.moveTo(fx - 30, fy + 140); c.lineTo(fx + 30, fy + 140); c.lineTo(fx + 160, H); c.lineTo(fx - 160, H); c.fill();
    c.fillStyle = '#c89a5a'; c.fillRect(fx + 160, fy - 120, 70, 90); c.fillStyle = '#fff'; c.fillRect(fx + 168, fy - 110, 26, 30); c.fillStyle = '#ffd25a'; c.fillRect(fx + 198, fy - 100, 24, 26);
  },
  // vieux gymnase : parquet, gradins, balcon en hauteur (rambarde rouillée), panier de basket. o.nuit / o.fete
  gymnase(c, t, o = {}) {
    const nuit = o.nuit, fete = o.fete;
    const mur = c.createLinearGradient(0, 0, 0, 1300); mur.addColorStop(0, nuit || fete ? '#1a1c30' : '#c8b898'); mur.addColorStop(1, nuit || fete ? '#2a2638' : '#a89070'); c.fillStyle = mur; c.fillRect(-300, -300, W + 600, 1700);
    // hautes fenêtres
    for (let i = 0; i < 5; i++) { const x = -60 + i * 250; c.fillStyle = nuit || fete ? '#20305a' : '#cfe4f4'; c.fillRect(x, 80, 170, 260); trait(c, 8, nuit || fete ? '#101020' : '#e8e0d0'); c.strokeRect(x, 80, 170, 260);
      c.beginPath(); for (let k = 1; k < 4; k++) { c.moveTo(x + k * 42, 80); c.lineTo(x + k * 42, 340); } c.stroke(); if (nuit) { c.fillStyle = 'rgba(200,220,255,.2)'; c.fillRect(x + 4, 84, 162, 252); } }
    // balcon (mezzanine) sur toute la largeur
    c.fillStyle = nuit || fete ? '#2a2430' : '#7a6650'; c.fillRect(-300, 560, W + 600, 70); trait(c, 4); c.strokeRect(-300, 560, W + 600, 70);
    trait(c, 6, nuit || fete ? '#5a4a50' : '#8a4a30'); c.beginPath(); c.moveTo(-300, 450); c.lineTo(W + 300, 450); for (let x = -280; x < W + 300; x += 46) { const casse = o.casse && x > 380 && x < 700; if (casse) continue; c.moveTo(x, 450); c.lineTo(x, 560); } c.stroke();
    if (o.casse) { c.fillStyle = '#05040a'; c.beginPath(); c.moveTo(400, 560); c.lineTo(690, 560); c.lineTo(650, 640); c.lineTo(560, 610); c.lineTo(440, 650); c.fill(); trait(c, 6, '#8a4a30'); c.beginPath(); c.moveTo(380, 450); c.lineTo(470, 520); c.moveTo(700, 450); c.lineTo(620, 540); c.stroke(); }
    c.fillStyle = 'rgba(140,70,40,.5)'; for (let x = -280; x < W + 300; x += 138) c.fillRect(x, 470, 14, 30);
    for (const x of [100, 980]) { c.fillStyle = nuit || fete ? '#20202a' : '#5a4a40'; c.fillRect(x - 14, 630, 28, 640); }
    // panneau « INTERDIT »
    if (!fete) { c.fillStyle = '#f4e8d0'; c.fillRect(380, 640, 320, 70); trait(c, 4, '#d02a40'); c.strokeRect(380, 640, 320, 70); c.fillStyle = '#d02a40'; c.font = '900 30px "Inter"'; c.textAlign = 'center'; c.fillText('BALCON INTERDIT', 540, 688); }
    // panier
    c.fillStyle = '#f4f4f4'; c.fillRect(760, 760, 200, 130); trait(c, 4); c.strokeRect(760, 760, 200, 130); trait(c, 6, '#e06a2a'); c.beginPath(); c.ellipse(860, 900, 50, 12, 0, 0, 7); c.stroke();
    // gradins
    for (let r = 0; r < 4; r++) { c.fillStyle = r % 2 ? (nuit || fete ? '#2a2a3a' : '#8a7a6a') : (nuit || fete ? '#323244' : '#9a8a78'); c.fillRect(-300, 1040 + r * 50, 700 - r * 40, 50); }
    // parquet
    const sol = c.createLinearGradient(0, 1250, 0, H); sol.addColorStop(0, nuit || fete ? '#4a3a30' : '#d8a060'); sol.addColorStop(1, nuit || fete ? '#2a1e18' : '#a8703a'); c.fillStyle = sol; c.fillRect(-300, 1250, W + 600, H);
    trait(c, 2, 'rgba(60,30,10,.3)'); c.beginPath(); for (let i = -14; i <= 14; i++) { c.moveTo(540 + i * 40, 1250); c.lineTo(540 + i * 200, H + 40); } c.stroke();
    trait(c, 6, nuit || fete ? 'rgba(200,200,255,.3)' : 'rgba(255,255,255,.7)'); c.beginPath(); c.ellipse(540, 1560, 420, 120, 0, 0, 7); c.stroke();
    if (nuit) { c.save(); c.globalCompositeOperation = 'screen'; const a = .3 + Math.sin(t * 1.3) * .15; const g = c.createRadialGradient(700, 500, 10, 700, 500, 300); g.addColorStop(0, `rgba(255,240,200,${a})`); g.addColorStop(1, 'rgba(255,240,200,0)'); c.fillStyle = g; c.fillRect(300, 200, 800, 700); c.restore(); vignette(c, .5, '5,5,25'); }
    if (fete) { // spots colorés, guirlandes, boule à facettes
      c.save(); c.globalCompositeOperation = 'screen';
      for (let i = 0; i < 4; i++) { const col = ['255,60,160', '60,160,255', '255,210,60', '120,255,160'][i], a = t * .9 + i * 1.6, x = 540 + Math.cos(a) * 500;
        c.fillStyle = `rgba(${col},.22)`; c.beginPath(); c.moveTo(540, 300); c.lineTo(x - 120, H); c.lineTo(x + 120, H); c.fill(); }
      c.restore();
      for (let k = 0; k < 2; k++) { c.beginPath(); trait(c, 3, '#222'); c.moveTo(-100, 380 + k * 90); c.quadraticCurveTo(540, 520 + k * 90, 1180, 380 + k * 90); c.stroke();
        for (let i = 0; i < 18; i++) { const u = i / 17, x = -100 + u * 1280, y = (1 - u) * (1 - u) * (380 + k * 90) + 2 * u * (1 - u) * (520 + k * 90) + u * u * (380 + k * 90); c.fillStyle = ['#ff4aa0', '#4ab0ff', '#ffd24a', '#7aff9a'][(i + k + Math.floor(t * 3)) % 4]; c.beginPath(); c.arc(x, y + 8, 9, 0, 7); c.fill(); } }
      c.fillStyle = '#c8c8d8'; c.beginPath(); c.arc(540, 250, 46, 0, 7); c.fill(); trait(c, 3); c.stroke(); for (let i = 0; i < 12; i++) { c.fillStyle = (i + Math.floor(t * 8)) % 3 ? '#fff' : '#8a8aa0'; c.fillRect(510 + (i % 4) * 16, 220 + Math.floor(i / 4) * 18, 12, 14); }
    }
  },
  gymnaseNuit(c, t, o = {}) { DECORS.gymnase(c, t, { ...o, nuit: true }); },
  gymnaseFete(c, t, o = {}) { DECORS.gymnase(c, t, { ...o, fete: true }); },
  gymnaseCasse(c, t, o = {}) { DECORS.gymnase(c, t, { ...o, fete: true, casse: true }); },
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
