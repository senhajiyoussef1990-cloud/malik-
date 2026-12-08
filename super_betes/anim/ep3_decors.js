// Décors de l'épisode 3 « Les Costauds ». Même principe que l'épisode 2 (cadre() de ep2_decors.js) :
// fond pré-dessiné en parallaxe lente, plan principal (sol + acteurs), premier plan, lumière et vignette.
const DEC3 = {};

// ---------------------------------------------------------------- la scène du championnat (ouverture, conclusion)
const ASOL = 880;
function prepArene() {
  if (DEC3.arene) return; const r = rng(301), D = DEC3.arene = {};
  const f = toile(W, H), k = f.getContext('2d');
  degrade(k, [[0, '#1a0e2a'], [.6, '#2a1438'], [1, '#3a1a3a']]);
  // rideau rouge plissé
  for (let x = 0; x < W; x += 60) { const g = k.createLinearGradient(x, 0, x + 60, 0); g.addColorStop(0, '#7a1020'); g.addColorStop(.5, '#b02030'); g.addColorStop(1, '#6a0c1a'); k.fillStyle = g; k.fillRect(x, 0, 60, ASOL - 120); }
  k.fillStyle = 'rgba(0,0,0,.35)'; k.fillRect(0, ASOL - 140, W, 30);
  // banderole
  k.save(); k.translate(W / 2, 210); k.rotate(-.01); k.fillStyle = '#ffd23f'; k.strokeStyle = BRUN; k.lineWidth = 8; k.beginPath(); k.roundRect(-560, -60, 1120, 120, 20); k.fill(); k.stroke();
  titre(k, 'CHAMPIONNAT DES COSTAUDS', 0, 2, 66, { couleur: ROUGE, contour: BRUN, ombre: false }); k.restore();
  D.fond = f;
  const s = toile(W, H), q = s.getContext('2d');
  const g = q.createLinearGradient(0, ASOL - 120, 0, H); g.addColorStop(0, '#8a5a32'); g.addColorStop(1, '#4a2a18'); q.fillStyle = g; q.fillRect(0, ASOL - 120, W, H);
  q.strokeStyle = 'rgba(30,10,0,.35)'; q.lineWidth = 3; for (let y = ASOL - 100; y < H; y += 40 + (y - ASOL) * .08) { q.beginPath(); q.moveTo(0, y); q.lineTo(W, y); q.stroke(); }
  q.fillStyle = '#2a1a10'; q.fillRect(0, ASOL - 124, W, 10);
  D.sol = s;
  D.public = Array.from({ length: 26 }, (_, i) => [i * 78 + r() * 30 - 30, r() * 6, .8 + r() * .35, ['#1a1028', '#22142e', '#140c20'][i % 3]]);
}
function sceneArene(c, t, cam, acteurs, o = {}) {
  prepArene(); const D = DEC3.arene, { projo = 1, public: pub = 1, applaudit = 0 } = o;
  cadre(c, cam, D.fond, D.sol, (c) => {
    // halo du projecteur au sol
    if (projo > 0) { c.save(); c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(W / 2, ASOL - 40, 20, W / 2, ASOL - 40, 620); g.addColorStop(0, `rgba(255,240,190,${.45 * projo})`); g.addColorStop(1, 'rgba(255,240,190,0)'); c.fillStyle = g; c.beginPath(); c.ellipse(W / 2, ASOL - 40, 620, 140, 0, 0, 7); c.fill(); c.restore(); }
    acteurs(c);
  }, pub > 0 ? (c) => {
    // le public, en silhouettes au premier plan
    for (const [x, ph, sc, col] of D.public) { const sau = applaudit * Math.abs(Math.sin(t * 9 + ph)) * 26; c.save(); c.translate(x, H + 70 - sau); c.scale(sc, sc); c.fillStyle = col; c.beginPath(); c.arc(0, -150, 52, 0, 7); c.fill(); c.beginPath(); c.roundRect(-80, -100, 160, 200, 60); c.fill();
      if (applaudit > 0) { c.strokeStyle = col; c.lineWidth = 26; c.lineCap = 'round'; for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(sg * 60, -80); c.lineTo(sg * (30 + Math.abs(Math.sin(t * 12 + ph)) * 40), -210); c.stroke(); } } c.restore(); }
  } : null, null, .55);
  if (projo > 0) { c.save(); c.globalCompositeOperation = 'screen'; for (const [x0, x1] of [[300, W / 2 - 200], [W - 300, W / 2 + 200]]) { const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, `rgba(255,240,200,${.28 * projo})`); g.addColorStop(1, 'rgba(255,240,200,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(x0 - 30, -10); c.lineTo(x0 + 30, -10); c.lineTo(x1 + 260, ASOL); c.lineTo(x1 - 260, ASOL); c.closePath(); c.fill(); } c.restore(); }
}
function podium(c, x, y, s) {
  c.save(); c.translate(x, y); c.scale(s, s);
  // 6 marches : hauteur croissante vers la droite (la 1re place à droite)
  const H6 = [60, 90, 120, 150, 190, 250];
  for (let i = 0; i < 6; i++) { const px = -900 + i * 300; plein(c, i === 5 ? '#f2c94c' : '#f4efe4'); c.beginPath(); c.rect(px, -H6[i], 300, H6[i]); remplir(c); titre(c, String(6 - i), px + 150, -H6[i] / 2, 50, { couleur: i === 5 ? ROUGE : '#8a7a6a', contour: i === 5 ? '#f2c94c' : '#f4efe4', ombre: false }); }
  c.restore();
}

// ---------------------------------------------------------------- le pelage du chat (Ginette)
const PESOL = 900;
function poil(k, x, y0, h, larg, a, col, col2) { const g = k.createLinearGradient(x, y0, x, y0 - h); g.addColorStop(0, col2); g.addColorStop(1, col); k.strokeStyle = g; k.lineWidth = larg; k.lineCap = 'round'; k.beginPath(); k.moveTo(x, y0); k.quadraticCurveTo(x + a * .4, y0 - h * .6, x + a, y0 - h); k.stroke(); }
function prepPelage() {
  if (DEC3.pel) return; const r = rng(311), D = DEC3.pel = {};
  const f = toile(W, H), k = f.getContext('2d');
  degrade(k, [[0, '#f6d8a8'], [.6, '#e8b070'], [1, '#c88a50']]);
  couche(k, 10, (q) => { for (let i = 0; i < 90; i++) { const x = r() * W, tig = Math.floor(x / 260) % 2; poil(q, x, H + 40, 700 + r() * 500, 26 + r() * 20, (r() - .3) * 300, tig ? '#c87a3a' : '#f0c890', tig ? '#8a4a20' : '#d8a060'); } });
  couche(k, 3, (q) => { for (let i = 0; i < 45; i++) { const x = r() * W, tig = Math.floor(x / 300) % 2; poil(q, x, PESOL + 20, 500 + r() * 400, 34 + r() * 16, (r() - .3) * 260, tig ? '#b8682a' : '#f4d0a0', tig ? '#7a3a18' : '#c89058'); } });
  D.fond = f;
  const s = toile(W, H), q = s.getContext('2d');
  const g = q.createLinearGradient(0, PESOL - 20, 0, H); g.addColorStop(0, '#f0c0a8'); g.addColorStop(1, '#d89a88'); q.fillStyle = g; q.beginPath(); q.moveTo(0, H); for (let x = 0; x <= W; x += 40) q.lineTo(x, PESOL - 10 + Math.sin(x / 140) * 8); q.lineTo(W, H); q.fill();
  for (let i = 0; i < 300; i++) rond(q, r() * W, PESOL + r() * 180, 2 + r() * 3, 'rgba(180,100,90,.25)');
  for (let i = 0; i < 26; i++) { const x = r() * W; poil(q, x, PESOL + 10 + r() * 60, 360 + r() * 300, 30, (r() - .4) * 200, r() < .5 ? '#f2cc98' : '#c87a3a', r() < .5 ? '#d8a060' : '#8a4a20'); }
  D.sol = s; D.avant = Array.from({ length: 6 }, (_, i) => [i % 2 ? W - 40 - r() * 200 : 40 + r() * 200, 300 + r() * 400, (i % 2 ? 1 : -1) * (40 + r() * 120), r() < .5]); // seulement sur les bords : Ginette reste visible
}
function scenePelage(c, t, cam, acteurs, o = {}) {
  prepPelage(); const D = DEC3.pel;
  cadre(c, cam, D.fond, D.sol, acteurs, (c) => { c.save(); c.filter = 'blur(6px)'; for (const [x, h, a, tig] of D.avant) poil(c, x + Math.sin(t * .6 + x) * 10, H + 80, h + 300, 70, a, tig ? '#c87a3a' : '#f0c890', tig ? '#7a3a18' : '#c89058'); c.restore(); }, 'rgba(255,200,140,.25)', .5);
}

// ---------------------------------------------------------------- le sol de la forêt et la fourmilière (Fabrice)
const FSOL = 880;
function prepForet3() {
  if (DEC3.for) return; const r = rng(321), D = DEC3.for = {};
  const f = toile(W, H), k = f.getContext('2d');
  degrade(k, [[0, '#a8c890'], [.5, '#6a8a58'], [1, '#3a4a30']]);
  couche(k, 9, (q) => { for (let i = 0; i < 12; i++) { const x = r() * W, w = 60 + r() * 80; q.fillStyle = 'rgba(60,45,35,.7)'; q.fillRect(x, 0, w, FSOL); } for (let i = 0; i < 40; i++) { q.fillStyle = 'rgba(80,120,60,.5)'; q.beginPath(); q.arc(r() * W, r() * 400, 60 + r() * 120, 0, 7); q.fill(); } });
  // la fourmilière en dôme de brindilles, au fond à gauche
  couche(k, 2, (q) => { q.fillStyle = '#7a5a3a'; q.beginPath(); q.ellipse(380, FSOL - 40, 480, 320, 0, Math.PI, 0); q.fill(); q.strokeStyle = 'rgba(40,25,15,.6)'; q.lineWidth = 4; for (let i = 0; i < 260; i++) { const an = Math.PI + r() * Math.PI, rr = r(), x = 380 + Math.cos(an) * 470 * rr, y = FSOL - 40 + Math.sin(an) * 310 * rr; q.beginPath(); q.moveTo(x, y); q.lineTo(x + (r() - .5) * 50, y + (r() - .5) * 30); q.stroke(); } });
  D.fond = f;
  const s = toile(W, H), q = s.getContext('2d');
  const g = q.createLinearGradient(0, FSOL - 30, 0, H); g.addColorStop(0, '#7a5a3a'); g.addColorStop(1, '#4a3424'); q.fillStyle = g; q.fillRect(0, FSOL - 30, W, H);
  const fcol = ['#c0642a', '#a8502a', '#d8902a', '#8a6a3a', '#b0803a']; for (let i = 0; i < 70; i++) feuille(q, r() * W, FSOL + r() * 200, .5 + r() * .6, r() * 6, fcol[i % 5]);
  for (let i = 0; i < 40; i++) { q.strokeStyle = '#5a3a22'; q.lineWidth = 5; q.lineCap = 'round'; const x = r() * W, y = FSOL + r() * 160; q.beginPath(); q.moveTo(x, y); q.lineTo(x + 60 + r() * 60, y + (r() - .5) * 20); q.stroke(); }
  D.sol = s; D.cortege = Array.from({ length: 14 }, (_, i) => [i / 14, r()]);
}
function sceneForet3(c, t, cam, acteurs, o = {}) {
  prepForet3(); const D = DEC3.for, { cortege = 1 } = o;
  cadre(c, cam, D.fond, D.sol, (c) => {
    if (cortege > 0) for (const [ph, v] of D.cortege) { const q = (t * .03 + ph) % 1, x = lerp(560, W + 200, q), y = FSOL - 14 + v * 20; fourmi(c, x, y, .16, { marche: t + ph * 10, ferme: 0, sourire: .5, regard: [.5, 0] }); }
    acteurs(c);
  }, (c) => { c.save(); c.filter = 'blur(7px)'; feuille(c, 120, H - 40, 3, .6, '#a8502a'); feuille(c, W - 160, H - 10, 3.4, 2.4, '#c0642a'); c.restore(); }, 'rgba(255,230,160,.2)', .55);
  c.save(); c.globalCompositeOperation = 'screen'; for (let i = 0; i < 4; i++) { const x0 = 300 + i * 450, g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, 'rgba(255,250,200,.14)'); g.addColorStop(1, 'rgba(255,250,200,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(x0, 0); c.lineTo(x0 + 80, 0); c.lineTo(x0 - 120, H); c.lineTo(x0 - 280, H); c.closePath(); c.fill(); } c.restore();
}

// ---------------------------------------------------------------- la mangrove (Bruno). EAU = niveau de l'eau
const EAU = 760;
function prepMangrove() {
  if (DEC3.man) return; const r = rng(331), D = DEC3.man = {};
  const f = toile(W, H), k = f.getContext('2d');
  degrade(k, [[0, '#f8d898'], [.45, '#c8d8a8'], [.7, '#8aa878'], [1, '#5a7050']]);
  couche(k, 8, (q) => { for (let i = 0; i < 16; i++) { const x = r() * W, h = 260 + r() * 220; q.fillStyle = 'rgba(70,100,60,.75)'; q.beginPath(); q.ellipse(x, EAU - 160 - h * .3, 160 + r() * 80, h * .5, 0, 0, 7); q.fill(); } });
  // palétuviers et leurs racines-échasses
  couche(k, 2, (q) => { for (let i = 0; i < 6; i++) { const x = 120 + i * 340 + r() * 80, h = 360 + r() * 140; q.fillStyle = '#3e5a34'; q.beginPath(); q.ellipse(x, EAU - h, 190, 120, 0, 0, 7); q.fill(); q.strokeStyle = '#4a3a2a'; q.lineWidth = 10; for (let j = 0; j < 7; j++) { q.beginPath(); q.moveTo(x + (r() - .5) * 40, EAU - h + 60); q.quadraticCurveTo(x + (j - 3) * 50, EAU - 160, x + (j - 3) * 70, EAU + 10); q.stroke(); } } });
  D.fond = f;
  const s = toile(W, H), q = s.getContext('2d');
  const g = q.createLinearGradient(0, EAU - 40, 0, H); g.addColorStop(0, '#6a7a4a'); g.addColorStop(1, '#3a4a2a'); q.fillStyle = g; q.fillRect(0, EAU - 20, W, H);
  D.sol = s;
}
function sceneMangrove(c, t, cam, acteurs, o = {}) {
  prepMangrove(); const D = DEC3.man;
  cadre(c, cam, D.fond, D.sol, (c) => {
    acteurs(c);
    // l'eau boueuse par-dessus : ce qui est sous EAU est immergé
    c.save(); const g = c.createLinearGradient(0, EAU, 0, H); g.addColorStop(0, 'rgba(90,110,70,.72)'); g.addColorStop(1, 'rgba(50,60,40,.9)'); c.fillStyle = g; c.beginPath(); c.moveTo(-200, H + 200); for (let x = -200; x <= W + 200; x += 30) c.lineTo(x, EAU + Math.sin(x / 90 + t * 1.5) * 5); c.lineTo(W + 200, H + 200); c.fill();
    c.strokeStyle = 'rgba(230,240,210,.45)'; c.lineWidth = 3; for (let i = 0; i < 18; i++) { const x = (i * 137 + t * 20) % (W + 200) - 100; c.beginPath(); c.moveTo(x, EAU + 10 + (i % 4) * 26); c.lineTo(x + 60, EAU + 10 + (i % 4) * 26); c.stroke(); } c.restore();
  }, null, 'rgba(255,220,140,.2)', .5);
}

// ---------------------------------------------------------------- la prairie aux vaches (Roger)
const BSOL = 880;
function prepPre() {
  if (DEC3.pre) return; const r = rng(341), D = DEC3.pre = {};
  const f = toile(W, H), k = f.getContext('2d');
  degrade(k, [[0, '#7ac0f0'], [.55, '#c8e8f8'], [1, '#e8f0d0']]);
  couche(k, 4, (q) => { q.fillStyle = 'rgba(255,255,255,.9)'; for (let i = 0; i < 7; i++) { const x = r() * W, y = 80 + r() * 200; for (let j = 0; j < 4; j++) { q.beginPath(); q.arc(x + j * 50, y + (j % 2) * 16, 50 + r() * 20, 0, 7); q.fill(); } } });
  couche(k, 3, (q) => { q.fillStyle = '#9ad06a'; q.beginPath(); q.moveTo(0, H); for (let x = 0; x <= W; x += 40) q.lineTo(x, 620 + Math.sin(x / 300) * 40); q.lineTo(W, H); q.fill(); q.fillStyle = '#7ab850'; q.beginPath(); q.moveTo(0, H); for (let x = 0; x <= W; x += 40) q.lineTo(x, 700 + Math.sin(x / 200 + 2) * 25); q.lineTo(W, H); q.fill(); });
  // une vache au loin (silhouette noire et blanche)
  couche(k, 1, (q) => { q.save(); q.translate(1500, 690); q.scale(.9, .9); q.fillStyle = '#f4f0ea'; q.strokeStyle = BRUN; q.lineWidth = 6; q.beginPath(); q.roundRect(-150, -120, 300, 130, 50); q.fill(); q.stroke(); q.fillStyle = '#2a2a2a'; q.beginPath(); q.ellipse(-50, -80, 50, 34, 0, 0, 7); q.fill(); q.beginPath(); q.ellipse(70, -40, 40, 30, 0, 0, 7); q.fill(); for (const lx of [-120, -70, 80, 120]) { q.fillStyle = '#f4f0ea'; q.fillRect(lx - 12, 0, 24, 90); q.strokeRect(lx - 12, 0, 24, 90); } q.beginPath(); q.ellipse(190, -100, 60, 46, .3, 0, 7); q.fillStyle = '#f4f0ea'; q.fill(); q.stroke(); q.restore(); });
  D.fond = f;
  const s = toile(W, H), q = s.getContext('2d');
  const g = q.createLinearGradient(0, BSOL - 40, 0, H); g.addColorStop(0, '#6aa840'); g.addColorStop(1, '#3a7020'); q.fillStyle = g; q.fillRect(0, BSOL - 40, W, H);
  herbes(q, r, 700, BSOL - 40, H, 20, 70, ['#5a9a30', '#7ab840', '#4a8a28', '#8ac850']);
  D.sol = s;
}
function scenePre(c, t, cam, acteurs, o = {}) {
  prepPre(); const D = DEC3.pre;
  cadre(c, cam, D.fond, D.sol, acteurs, (c) => { c.save(); c.filter = 'blur(5px)'; c.strokeStyle = '#3a7a20'; c.lineWidth = 14; c.lineCap = 'round'; for (let i = 0; i < 14; i++) { const x = i * 150 + 40; c.beginPath(); c.moveTo(x, H + 40); c.quadraticCurveTo(x + 30, H - 140, x + 60 + Math.sin(t + i) * 20, H - 220 - (i % 3) * 60); c.stroke(); } c.restore(); }, 'rgba(255,240,180,.2)', .45);
}

// ---------------------------------------------------------------- la mousse vue au microscope (Mimi)
const MOSOL = 860;
function prepMousse3() {
  if (DEC3.mou) return; const r = rng(351), D = DEC3.mou = {};
  const f = toile(W, H), k = f.getContext('2d');
  degrade(k, [[0, '#2a5a2a'], [.6, '#3a7a3a'], [1, '#1a3a1a']]);
  couche(k, 14, (q) => { for (let i = 0; i < 40; i++) { q.fillStyle = `rgba(${150 + r() * 80},${200 + r() * 55},${110 + r() * 60},.35)`; q.beginPath(); q.arc(r() * W, r() * H, 40 + r() * 120, 0, 7); q.fill(); } });
  couche(k, 4, (q) => { for (let i = 0; i < 22; i++) brinMousse(q, r() * W, MOSOL + 40, 400 + r() * 400, r, .7); });
  D.fond = f;
  const s = toile(W, H), q = s.getContext('2d');
  q.fillStyle = '#2a5020'; q.fillRect(0, MOSOL - 20, W, H);
  for (let i = 0; i < 40; i++) brinMousse(q, r() * W, H + 60, 160 + r() * 200, r, 1);
  D.sol = s; D.gouttes = Array.from({ length: 6 }, () => [r() * W, 200 + r() * 500, 30 + r() * 50]);
}
function brinMousse(q, x, y, h, r, al) {
  q.save(); q.globalAlpha = al; q.strokeStyle = '#4a8a30'; q.lineWidth = 8; q.beginPath(); q.moveTo(x, y); q.quadraticCurveTo(x + (r() - .5) * 60, y - h / 2, x + (r() - .5) * 40, y - h); q.stroke();
  for (let i = 0; i < 14; i++) { const k = i / 14, py = y - h * k, px = x + Math.sin(k * 3) * 14; for (const sg of [-1, 1]) { q.fillStyle = i % 2 ? '#6ab840' : '#8ad050'; q.beginPath(); q.ellipse(px + sg * 26, py, 30, 9, sg * -.6, 0, 7); q.fill(); } }
  q.restore();
}
function sceneMousse3(c, t, cam, acteurs, o = {}) {
  prepMousse3(); const D = DEC3.mou, { vent = 0 } = o;
  cadre(c, cam, D.fond, D.sol, (c) => {
    for (const [x, y, rr] of D.gouttes) { const g = c.createRadialGradient(x - rr * .3, y - rr * .3, 2, x, y, rr); g.addColorStop(0, 'rgba(255,255,255,.9)'); g.addColorStop(.3, 'rgba(200,240,255,.35)'); g.addColorStop(1, 'rgba(160,220,255,.15)'); c.fillStyle = g; c.strokeStyle = 'rgba(255,255,255,.6)'; c.lineWidth = 3; c.beginPath(); c.arc(x + Math.sin(t * 2) * vent * 200, y, rr, 0, 7); c.fill(); c.stroke(); }
    acteurs(c);
  }, (c) => { if (vent > 0) { c.save(); c.globalAlpha = vent * .6; c.strokeStyle = '#e8fff0'; c.lineWidth = 6; c.lineCap = 'round'; for (let i = 0; i < 14; i++) { const y = 120 + i * 70, x = ((t * 1800 + i * 300) % (W + 600)) - 300; c.beginPath(); c.moveTo(x, y); c.lineTo(x + 240, y + Math.sin(i) * 20); c.stroke(); } c.restore(); } }, 'rgba(200,255,180,.25)', .6);
}

// ---------------------------------------------------------------- le récif (Rocky) : le sable de l'épisode 2 + coraux
function corail(c, x, y, s, col = '#ff8a7a', t = 0) {
  c.save(); c.translate(x, y); c.scale(s, s); c.strokeStyle = T2; c.lineCap = 'round'; c.lineJoin = 'round';
  const br = (x0, y0, a, l, n) => { const x1 = x0 + Math.cos(a) * l, y1 = y0 + Math.sin(a) * l; c.lineWidth = 28 * (n + 1) / 4 + 8; c.strokeStyle = T2; c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1, y1); c.stroke(); c.lineWidth = 28 * (n + 1) / 4; c.strokeStyle = col; c.stroke(); if (n > 0) { br(x1, y1, a - .45 + Math.sin(t + n) * .02, l * .75, n - 1); br(x1, y1, a + .45, l * .7, n - 1); } };
  br(0, 0, -Math.PI / 2, 140, 3); c.restore();
}
function sceneRecif(c, t, cam, acteurs) {
  sceneSable(c, t, cam, (c) => {
    corail(c, 180, SSOL + 30, 1.1, '#ff8a7a', t); corail(c, 1780, SSOL + 30, 1, '#c86ad8', t); corail(c, 1600, SSOL + 50, .7, '#ffb040', t);
    for (const [x, rr] of [[420, 60], [1450, 80]]) trace(c, ell(x, SSOL + 10, rr * 1.6, rr * .7), '#8a8a7a', 7);
    acteurs(c);
  });
}
