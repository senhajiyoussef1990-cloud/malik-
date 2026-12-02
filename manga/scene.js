// Scène test "style manga" : rendu 100 % code sur canvas 1080×1920.
// window.dessiner(t) dessine l'image au temps t (en secondes).
'use strict';
const W = 1080, H = 1920, DUREE = 12;
const cv = document.getElementById('c');
const ctx = cv.getContext('2d');
const OFF = document.createElement('canvas'); OFF.width = W; OFF.height = H;
const octx = OFF.getContext('2d');

// ---------- outils ----------
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const lerp = (a, b, k) => a + (b - a) * k;
const seg = (t, a, b) => clamp((t - a) / (b - a));
const easeOut = k => 1 - Math.pow(1 - k, 3);
const easeInOut = k => k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
const backOut = k => { const s = 1.7; k -= 1; return k * k * ((s + 1) * k + s) + 1; };
function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let x = Math.imul(seed ^ seed >>> 15, 1 | seed); x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; }; }
const ENCRE = '#120d18';
function trait(c, w, col = ENCRE) { c.lineWidth = w; c.strokeStyle = col; c.lineJoin = 'round'; c.lineCap = 'round'; }

// trame (screentone) façon manga
const trame = (() => {
  const p = document.createElement('canvas'); p.width = p.height = 14;
  const g = p.getContext('2d'); g.fillStyle = '#000';
  g.beginPath(); g.arc(3.5, 3.5, 2.4, 0, 7); g.arc(10.5, 10.5, 2.4, 0, 7); g.fill();
  return ctx.createPattern(p, 'repeat');
})();

// ---------- personnage ----------
const PEAU = '#ffe3cf', PEAU_OMBRE = '#f2b8a2', CHEV = '#262d55', CHEV_OMBRE = '#141836', CHEV_LUM = '#5466ad';
const MANTEAU = '#2b1624', MANTEAU_OMBRE = '#180b14', ECHARPE = '#d02a40', ECHARPE_OMBRE = '#8e1528';

function cheminVisage(c, dx = 0) {
  c.beginPath();
  c.moveTo(-158 + dx, -110);
  c.bezierCurveTo(-166 + dx, -10, -155 + dx, 50, -122 + dx, 120);
  c.quadraticCurveTo(-60 + dx, 220, 0 + dx, 268);
  c.quadraticCurveTo(60 + dx, 220, 122 + dx, 120);
  c.bezierCurveTo(155 + dx, 50, 166 + dx, -10, 158 + dx, -110);
  c.bezierCurveTo(150 + dx, -250, -150 + dx, -250, -158 + dx, -110);
  c.closePath();
}

// mèches de devant : liste de pointes (x, y) entre des racines
function cheminFrange(c, P, dy = 0) {
  const v = P.vent, t = P.t;
  const pointes = [[-182, 60], [-140, -30], [-92, 0], [-40, -62], [12, -10], [66, -70], [122, -20], [176, 20]];
  c.beginPath();
  c.moveTo(-215, -160 + dy);
  c.lineTo(-200, -40 + dy);
  pointes.forEach(([x, y], i) => {
    const w = Math.sin(t * 7 + i * 1.7) * 10 * v;
    const rx = x - 28, ry = -120 + dy + (i % 2) * 15;
    c.quadraticCurveTo(rx - 4, (ry + y) / 2, x + w + 12 * v, y + dy);
    c.quadraticCurveTo(x + 10, (ry + y) / 2 - 10, x + 24, -115 + dy);
  });
  c.lineTo(210, -40 + dy);
  c.lineTo(222, -160 + dy);
  c.bezierCurveTo(200, -330 + dy, -200, -330 + dy, -215, -160 + dy);
  c.closePath();
}

function cheminChevArriere(c, P) {
  const v = P.vent, t = P.t;
  c.beginPath();
  const N = 9;
  for (let i = 0; i <= N; i++) {
    const a = Math.PI * (0.9 + 1.2 * i / N); // de la gauche vers la droite en passant par le haut
    const r0 = 200, r1 = 340 + [0, 60, 20, 90, 40, 110, 50, 80, 30, 0][i];
    const w = Math.sin(t * 6 + i) * 18 * v;
    const am = a + (Math.PI * 1.2 / N) * .75;
    const bx = Math.cos(a) * r0, by = -70 + Math.sin(a) * r0;
    const tx = Math.cos(am) * r1 + 70 * v + w, ty = -70 + Math.sin(am) * r1 + w * .5;
    if (i === 0) c.moveTo(bx, by + 60); else c.lineTo(bx, by);
    if (i < N) { const nx = Math.cos(a + Math.PI * 1.2 / N) * r0, ny = -70 + Math.sin(a + Math.PI * 1.2 / N) * r0;
      c.quadraticCurveTo(bx * 1.25, by * 1.1 - 40, tx, ty); c.quadraticCurveTo((tx + nx) / 2, (ty + ny) / 2 + 30, nx, ny); }
  }
  // pointes latérales qui tombent sur les côtés
  c.lineTo(230 + 30 * v, 120); c.lineTo(175, 40);
  c.lineTo(-175, 40); c.lineTo(-235 + 20 * v, 130);
  c.closePath();
}

function oeil(c, P, cote) {
  // dessiné pour l'œil droit (à l'écran), miroir pour le gauche
  c.save();
  c.scale(cote, 1);
  const o = P.ouvert, en = P.colere;
  if (o < 0.08) {
    trait(c, 8); c.beginPath(); c.moveTo(-50, 4); c.quadraticCurveTo(5, 26, 58, -6); c.stroke();
    trait(c, 5); c.beginPath(); c.moveTo(52, -2); c.lineTo(70, -12); c.stroke();
  } else {
    c.save();
    c.translate(0, -8); c.scale(1, o); c.translate(0, 8);
    c.beginPath();
    c.moveTo(-50, 2);
    c.bezierCurveTo(-34, -48 + en * 16, 30, -60 + en * 18, 58, -30 + en * 8);
    c.quadraticCurveTo(54, 28, 12, 42);
    c.quadraticCurveTo(-30, 40, -50, 2);
    c.closePath();
    c.fillStyle = '#fbfbff'; c.fill();
    c.save(); c.clip();
    const lx = P.regard[0] * 16 * cote, ly = P.regard[1] * 10;
    const pr = 1 - P.pupille * .45;
    const g = c.createLinearGradient(0, -40, 0, 44);
    g.addColorStop(0, '#0a1f55'); g.addColorStop(.45, '#2a6ee8'); g.addColorStop(1, '#9fe8ff');
    c.fillStyle = g;
    c.beginPath(); c.ellipse(lx, 4 + ly, 31 * pr + 4, 42 * pr + 2, 0, 0, 7); c.fill();
    trait(c, 3, '#06133a'); c.stroke();
    c.fillStyle = 'rgba(160,230,255,.55)';
    c.beginPath(); c.ellipse(lx, 22 + ly, 20 * pr, 14 * pr, 0, 0, Math.PI); c.fill();
    c.fillStyle = '#040b22';
    c.beginPath(); c.ellipse(lx, 4 + ly, 13 * pr, 19 * pr, 0, 0, 7); c.fill();
    // ombre de la paupière
    c.fillStyle = 'rgba(70,80,160,.35)';
    c.beginPath(); c.moveTo(-60, -70); c.lineTo(70, -70); c.lineTo(70, -24 + en * 8); c.quadraticCurveTo(5, -36 + en * 14, -60, -6); c.fill();
    // reflets
    c.fillStyle = '#fff';
    c.beginPath(); c.ellipse(lx - 11 * cote, -14 + ly, 10, 13, -.3, 0, 7); c.fill();
    c.beginPath(); c.ellipse(lx + 12 * cote, 18 + ly, 4.5, 5, 0, 0, 7); c.fill();
    c.restore();
    c.restore();
    // cils
    const yo = v => -8 + (v + 8) * o;
    c.fillStyle = ENCRE;
    c.beginPath();
    c.moveTo(-54, yo(6));
    c.bezierCurveTo(-36, yo(-52 + en * 16), 30, yo(-66 + en * 18), 60, yo(-34 + en * 8));
    c.lineTo(76, yo(-44 + en * 6));
    c.lineTo(62, yo(-18));
    c.bezierCurveTo(32, yo(-50 + en * 18), -30, yo(-42 + en * 16), -50, yo(2));
    c.closePath(); c.fill();
    trait(c, 3.5); c.beginPath(); c.moveTo(16, yo(42)); c.quadraticCurveTo(46, yo(32), 55, yo(8)); c.stroke();
  }
  // sourcil
  c.fillStyle = CHEV;
  c.beginPath();
  c.moveTo(-42, -66 + en * 22); c.quadraticCurveTo(10, -92 + en * 8, 66, -86 - en * 4);
  c.quadraticCurveTo(12, -80 + en * 10, -40, -56 + en * 24); c.closePath(); c.fill();
  trait(c, 2.5); c.stroke();
  c.restore();
}

function bouche(c, P) {
  if (P.bouche === 'cri') {
    const k = P.cri;
    const ch = () => { c.beginPath();
      c.moveTo(-42 * k - 14, 176);
      c.quadraticCurveTo(0, 166, 42 * k + 14, 176);
      c.quadraticCurveTo(30 * k, 178 + 52 * k, 0, 180 + 56 * k);
      c.quadraticCurveTo(-30 * k, 178 + 52 * k, -42 * k - 14, 176);
      c.closePath(); };
    ch(); c.fillStyle = '#4c0b1c'; c.fill();
    c.save(); c.clip();
    c.fillStyle = '#fff'; c.fillRect(-90, 150, 180, 30);
    c.fillStyle = '#d24d6b'; c.beginPath(); c.ellipse(0, 184 + 56 * k, 30 * k, 22 * k, 0, 0, 7); c.fill();
    c.restore();
    ch(); trait(c, 5); c.stroke();
  } else if (P.bouche === 'dents') {
    c.beginPath(); c.moveTo(-60, 175); c.quadraticCurveTo(0, 165, 60, 175); c.lineTo(52, 205); c.quadraticCurveTo(0, 214, -52, 205); c.closePath();
    c.fillStyle = '#fff'; c.fill(); trait(c, 5); c.stroke();
    trait(c, 2.5); c.beginPath(); c.moveTo(-56, 190); c.quadraticCurveTo(0, 186, 56, 190);
    for (let x = -40; x <= 40; x += 20) { c.moveTo(x, 170); c.lineTo(x, 210); }
    c.stroke();
  } else {
    trait(c, 5); c.beginPath(); c.moveTo(-36, 188); c.quadraticCurveTo(0, 180, 32, 186); c.stroke();
    trait(c, 3); c.beginPath(); c.moveTo(-14, 206); c.lineTo(14, 206); c.stroke();
  }
}

function tete(c, P) {
  cheminChevArriere(c, P); c.fillStyle = CHEV_OMBRE; c.fill(); trait(c, 5); c.stroke();
  // oreilles
  for (const s of [-1, 1]) {
    c.beginPath(); c.moveTo(s * 150, -20); c.quadraticCurveTo(s * 200, -30, s * 188, 40); c.quadraticCurveTo(s * 178, 90, s * 140, 90);
    c.fillStyle = PEAU; c.fill(); trait(c, 4); c.stroke();
  }
  // visage + liseré de lumière chaude
  cheminVisage(c); c.fillStyle = PEAU; c.fill();
  c.save(); cheminVisage(c); c.clip();
  if (P.lumiere > 0) { c.fillStyle = `rgba(255,150,80,${P.lumiere})`; c.fillRect(-300, -300, 600, 600); cheminVisage(c, -16); c.fillStyle = PEAU; c.fill(); }
  // ombre portée de la frange (cel shading)
  cheminFrange(c, P, 26); c.fillStyle = PEAU_OMBRE; c.fill();
  // ombre côté gauche
  c.beginPath(); c.moveTo(-200, -100); c.lineTo(-120, -100); c.bezierCurveTo(-140, 40, -110, 150, -10, 270); c.lineTo(-200, 270); c.fillStyle = 'rgba(232,160,140,.55)'; c.fill();
  // rougeur
  c.fillStyle = 'rgba(255,120,130,.28)';
  c.beginPath(); c.ellipse(-98, 112, 42, 18, 0, 0, 7); c.ellipse(98, 112, 42, 18, 0, 0, 7); c.fill();
  trait(c, 2.5, 'rgba(220,80,90,.6)');
  c.beginPath(); for (const s of [-1, 1]) for (let k = 0; k < 3; k++) { c.moveTo(s * 80 + k * 14 - 6, 102); c.lineTo(s * 80 + k * 14 - 14, 120); } c.stroke();
  c.restore();
  cheminVisage(c); trait(c, 5); c.stroke();
  // nez
  trait(c, 3.5); c.beginPath(); c.moveTo(10, 100); c.lineTo(2, 128); c.lineTo(14, 130); c.stroke();
  oeil(c, P, 1); c.save(); c.translate(0, 0); oeil(c, P, -1); c.restore();
  bouche(c, P);
  // goutte de sueur
  if (P.sueur > 0) {
    c.save(); c.translate(150, -40 + P.sueur * 30); c.globalAlpha = clamp(P.sueur * 3);
    c.beginPath(); c.moveTo(0, -30); c.quadraticCurveTo(22, 10, 0, 22); c.quadraticCurveTo(-22, 10, 0, -30);
    c.fillStyle = '#bfe9ff'; c.fill(); trait(c, 3, '#2a6ab0'); c.stroke(); c.restore();
  }
  // frange par-dessus
  cheminFrange(c, P); c.fillStyle = CHEV; c.fill();
  c.save(); cheminFrange(c, P); c.clip();
  c.fillStyle = CHEV_OMBRE; c.beginPath(); c.moveTo(-230, -330); c.lineTo(-60, -330); c.quadraticCurveTo(-130, -120, -230, 100); c.fill();
  // anneau de lumière (angel ring) en zigzag
  c.fillStyle = CHEV_LUM; c.beginPath();
  for (let i = 0; i <= 12; i++) { const x = -170 + i * 30; c.lineTo(x, -170 + Math.abs(x) * .25 + (i % 2) * 16); }
  for (let i = 12; i >= 0; i--) { const x = -170 + i * 30; c.lineTo(x, -150 + Math.abs(x) * .25 + (i % 2 ? 34 : 12)); }
  c.fill();
  c.restore();
  cheminFrange(c, P); trait(c, 5); c.stroke();
  // mèches rebelles (ahoge)
  c.beginPath(); c.moveTo(-10, -250); c.quadraticCurveTo(30 + 20 * Math.sin(P.t * 5), -360, 90 + 30 * P.vent, -330); c.quadraticCurveTo(40, -320, 20, -248);
  c.fillStyle = CHEV; c.fill(); trait(c, 4); c.stroke();
}

function echarpeQueue(c, P) {
  const t = P.t, v = P.vent, pts = [];
  for (let i = 0; i <= 24; i++) {
    const u = i / 24;
    pts.push([120 + u * 760 * (.6 + .4 * v), 360 - u * 260 + Math.sin(t * 9 - u * 7) * 70 * u * v]);
  }
  c.beginPath();
  pts.forEach(([x, y], i) => { const w = 48 * (1 - i / 30); i ? c.lineTo(x, y - w) : c.moveTo(x, y - w); });
  for (let i = pts.length - 1; i >= 0; i--) { const [x, y] = pts[i]; c.lineTo(x, y + 48 * (1 - i / 30)); }
  c.closePath(); c.fillStyle = ECHARPE; c.fill();
  c.save(); c.clip(); c.strokeStyle = ECHARPE_OMBRE; c.lineWidth = 26; c.beginPath(); pts.forEach(([x, y], i) => i ? c.lineTo(x, y + 30) : c.moveTo(x, y + 30)); c.stroke(); c.restore();
  trait(c, 5); c.stroke();
}

function buste(c, P) {
  echarpeQueue(c, P);
  // épaules / manteau
  c.beginPath(); c.moveTo(-95, 320); c.bezierCurveTo(-300, 360, -420, 420, -460, 1000); c.lineTo(460, 1000); c.bezierCurveTo(420, 420, 300, 360, 95, 320); c.closePath();
  c.fillStyle = MANTEAU; c.fill();
  c.save(); c.clip(); c.fillStyle = MANTEAU_OMBRE; c.beginPath(); c.moveTo(-500, 300); c.lineTo(-200, 300); c.quadraticCurveTo(-260, 600, -120, 1000); c.lineTo(-500, 1000); c.fill();
  c.strokeStyle = '#6b3550'; c.lineWidth = 6; c.beginPath(); c.moveTo(250, 420); c.quadraticCurveTo(330, 600, 320, 1000); c.stroke(); c.restore();
  trait(c, 5); c.stroke();
  // cou
  c.beginPath(); c.moveTo(-62, 170); c.lineTo(-66, 360); c.lineTo(66, 360); c.lineTo(62, 170); c.closePath(); c.fillStyle = PEAU; c.fill();
  c.save(); c.clip(); c.fillStyle = PEAU_OMBRE; c.beginPath(); c.moveTo(-80, 150); c.lineTo(80, 150); c.lineTo(80, 270); c.quadraticCurveTo(0, 310, -80, 250); c.fill(); c.restore();
  trait(c, 5); c.stroke();
  // chemise
  c.beginPath(); c.moveTo(-70, 360); c.lineTo(0, 560); c.lineTo(70, 360); c.closePath(); c.fillStyle = '#e8e4f0'; c.fill(); trait(c, 4); c.stroke();
  // col haut du manteau
  for (const s of [-1, 1]) {
    c.beginPath(); c.moveTo(s * 70, 380); c.lineTo(s * 150, 220); c.quadraticCurveTo(s * 215, 330, s * 230, 470); c.lineTo(s * 40, 620); c.closePath();
    c.fillStyle = s < 0 ? MANTEAU_OMBRE : MANTEAU; c.fill(); trait(c, 5); c.stroke();
  }
  // écharpe autour du cou
  c.beginPath(); c.moveTo(-120, 300); c.quadraticCurveTo(0, 340, 120, 300); c.lineTo(130, 380); c.quadraticCurveTo(0, 420, -130, 380); c.closePath();
  c.fillStyle = ECHARPE; c.fill(); c.save(); c.clip(); c.fillStyle = ECHARPE_OMBRE; c.fillRect(-140, 360, 280, 60); c.restore(); trait(c, 5); c.stroke();
  tete(c, P);
}

function persoDefaut(t, o = {}) {
  return Object.assign({ t, vent: 1, ouvert: 1, regard: [0, 0], colere: .4, pupille: 0, bouche: 'neutre', cri: 1, sueur: 0, lumiere: .7 }, o);
}

// ---------- décor du toit au coucher de soleil ----------
function ville(c, seed, baseY, hMin, hMax, col, fenetres) {
  const r = rng(seed);
  c.fillStyle = col; let x = -200;
  const bats = [];
  while (x < W + 200) { const w = 50 + r() * 110, h = hMin + r() * (hMax - hMin); bats.push([x, w, h, r()]); x += w + r() * 8; }
  c.beginPath();
  for (const [bx, w, h, k] of bats) {
    c.rect(bx, baseY - h, w, h + 900);
    if (k > .7) c.rect(bx + w * .45, baseY - h - 60, 5, 60);
    if (k < .2) { c.moveTo(bx, baseY - h); c.lineTo(bx + w / 2, baseY - h - 40); c.lineTo(bx + w, baseY - h); }
  }
  c.fill();
  if (fenetres) {
    for (const [bx, w, h] of bats) for (let yy = baseY - h + 20; yy < baseY + 200; yy += 26) for (let xx = bx + 10; xx < bx + w - 14; xx += 20) {
      const k = r(); if (k > .82) { c.fillStyle = `rgba(255,${180 + k * 60 | 0},120,${.4 + k * .5})`; c.fillRect(xx, yy, 9, 13); }
    }
  }
}

function silhouette(c, t, x, y, s) {
  // (c est réassigné temporairement vers un Path2D dans forme())
  c.save(); c.translate(x, y); c.scale(s, s);
  const v = Math.sin(t * 8), v2 = Math.sin(t * 11 + 1);
  const morceaux = [];
  const forme = () => {
    morceaux.length = 0;
    let cur = null; const orig = c;
    // chaque moveTo démarre un morceau séparé, rempli seul : pas de trous entre morceaux qui se chevauchent
    c = new Proxy({}, { get: (_, k) => k === 'moveTo' ? (x, y) => { cur = new Path2D(); morceaux.push(cur); cur.moveTo(x, y); } : (...a) => cur[k](...a) });
    // jambes
    c.moveTo(-38, 0); c.lineTo(-30, -190); c.lineTo(30, -190); c.lineTo(42, 0); c.lineTo(14, 0); c.lineTo(4, -150); c.lineTo(-10, 0); c.closePath();
    // manteau qui flotte
    c.moveTo(-70, -430); c.quadraticCurveTo(-95, -300, -85, -170); c.lineTo(-40, -150);
    c.quadraticCurveTo(40, -140 + v * 10, 120 + v * 30, -120 + v2 * 25); c.quadraticCurveTo(110, -260, 72, -430); c.closePath();
    // tête + cheveux
    c.moveTo(-36, -470); c.ellipse(0, -505, 44, 55, 0, 0, 7);
    for (let i = 0; i < 7; i++) { const a = -2.6 + i * .42, w = Math.sin(t * 7 + i) * 6; c.moveTo(Math.cos(a) * 38, -515 + Math.sin(a) * 45); c.lineTo(Math.cos(a + .2) * 80 + 25 + w, -515 + Math.sin(a + .2) * 80 + w); c.lineTo(Math.cos(a + .4) * 38, -515 + Math.sin(a + .4) * 45); }
    // épaules
    c.moveTo(-80, -420); c.quadraticCurveTo(0, -470, 80, -420); c.lineTo(70, -380); c.lineTo(-70, -380); c.closePath();
    c = orig;
  };
  const echarpe = () => {
    c.beginPath(); c.moveTo(20, -445);
    for (let i = 0; i <= 12; i++) { const u = i / 12; c.lineTo(20 + u * 300, -450 - u * 40 + Math.sin(t * 9 - u * 6) * 26 * u); }
    for (let i = 12; i >= 0; i--) { const u = i / 12; c.lineTo(20 + u * 300, -425 - u * 40 + Math.sin(t * 9 - u * 6) * 26 * u - u * 8); }
    c.closePath();
  };
  c.lineJoin = 'round';
  forme(); c.strokeStyle = '#ffb36b'; c.lineWidth = 9; morceaux.forEach(m => c.stroke(m));
  echarpe(); c.stroke();
  c.fillStyle = '#0c0712'; morceaux.forEach(m => c.fill(m));
  echarpe(); c.fillStyle = '#4a0a18'; c.fill();
  c.restore();
}

function petales(c, t, n, seed, zoom = 1) {
  const r = rng(seed);
  for (let i = 0; i < n; i++) {
    const x0 = r() * W * 1.4, y0 = r() * H, vit = 120 + r() * 220, ph = r() * 7, taille = (10 + r() * 12) * zoom;
    const x = ((x0 + t * vit) % (W * 1.4)) - 150, y = (y0 + t * vit * .35 + Math.sin(t * 2 + ph) * 60) % H;
    c.save(); c.translate(x, y); c.rotate(t * 3 + ph); c.scale(1, Math.cos(t * 4 + ph));
    c.fillStyle = r() > .5 ? '#ffc4d8' : '#ffe0ea';
    c.beginPath(); c.moveTo(0, -taille); c.quadraticCurveTo(taille, 0, 0, taille); c.quadraticCurveTo(-taille, 0, 0, -taille); c.fill();
    c.restore();
  }
}

function planLarge(c, t, zoom) {
  // ciel
  const g = c.createLinearGradient(0, 0, 0, 1350);
  g.addColorStop(0, '#170c33'); g.addColorStop(.35, '#55286e'); g.addColorStop(.62, '#d6436a'); g.addColorStop(.82, '#ff8a45'); g.addColorStop(1, '#ffd27a');
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  // étoiles
  const r = rng(7); c.fillStyle = '#fff';
  for (let i = 0; i < 60; i++) { const x = r() * W, y = r() * 500, a = .3 + .7 * Math.abs(Math.sin(t * 2 + i)); c.globalAlpha = a * .7; c.fillRect(x, y, 2.5, 2.5); }
  c.globalAlpha = 1;
  const couche = (d, f) => { c.save(); const z = 1 + (zoom - 1) * d; c.translate(540, 1350); c.scale(z, z); c.translate(-540 - t * 6 * d, -1350); f(); c.restore(); };
  // soleil + rayons
  couche(.15, () => {
    const sg = c.createRadialGradient(540, 1100, 120, 540, 1100, 800);
    sg.addColorStop(0, 'rgba(255,240,180,.95)'); sg.addColorStop(.3, 'rgba(255,190,110,.5)'); sg.addColorStop(1, 'rgba(255,120,80,0)');
    c.fillStyle = sg; c.fillRect(-300, 200, W + 600, 1800);
    c.save(); c.globalCompositeOperation = 'lighter'; c.translate(540, 1100); c.rotate(t * .05);
    for (let i = 0; i < 16; i++) { c.rotate(Math.PI * 2 / 16); c.fillStyle = 'rgba(255,220,170,.06)'; c.beginPath(); c.moveTo(0, 0); c.lineTo(1600, -90); c.lineTo(1600, 90); c.fill(); }
    c.restore();
    c.fillStyle = '#fff4cf'; c.beginPath(); c.arc(540, 1100, 230, 0, 7); c.fill();
    // nuages en bandes
    const rn = rng(3);
    for (let i = 0; i < 9; i++) {
      const y = 620 + rn() * 520, w = 300 + rn() * 500, x = ((rn() * W * 1.6 + t * (14 + rn() * 20)) % (W * 1.6)) - 300;
      c.fillStyle = i % 2 ? 'rgba(120,40,90,.75)' : 'rgba(255,150,130,.7)';
      c.beginPath(); c.ellipse(x, y, w / 2, 14 + rn() * 14, 0, 0, 7); c.ellipse(x + w * .2, y - 10, w / 3, 12, 0, 0, 7); c.fill();
    }
  });
  couche(.3, () => ville(c, 11, 1330, 80, 260, '#a8456e', false));
  couche(.5, () => ville(c, 21, 1420, 120, 380, '#5e2350', false));
  couche(.75, () => ville(c, 31, 1540, 160, 520, '#2c1031', true));
  // toit + perso
  couche(1, () => {
    c.fillStyle = '#120a1a'; c.fillRect(-200, 1560, W + 400, 500);
    c.fillStyle = '#ff9a5a'; c.fillRect(-200, 1556, W + 400, 6);
    c.fillStyle = '#120a1a'; for (let x = -100; x < W + 200; x += 120) c.fillRect(x, 1470, 12, 90);
    c.fillRect(-200, 1466, W + 400, 12);
    silhouette(c, t, 560, 1562, 1.05);
  });
  petales(c, t, 34, 5);
}

// ---------- effets manga ----------
function lignesFocus(c, cx, cy, rIn, n, seed, col = 'rgba(0,0,0,.85)') {
  const r = rng(seed); c.fillStyle = col; c.beginPath();
  for (let i = 0; i < n; i++) {
    const a = r() * Math.PI * 2, ri = rIn * (1 + r() * .5), w = .004 + r() * .012;
    c.moveTo(cx + Math.cos(a) * ri, cy + Math.sin(a) * ri);
    c.lineTo(cx + Math.cos(a - w) * 2200, cy + Math.sin(a - w) * 2200);
    c.lineTo(cx + Math.cos(a + w) * 2200, cy + Math.sin(a + w) * 2200);
  }
  c.fill();
}

function lignesVitesse(c, t, seed, col) {
  const r = rng(seed + Math.floor(t * 20)); c.fillStyle = col;
  for (let i = 0; i < 60; i++) { const y = r() * H, l = 200 + r() * 700, x = r() * W; c.fillRect(x - l / 2, y, l, 2 + r() * 5); }
}

function onomato(c, txt, x, y, taille, rot, rempl, contour, vertical = false) {
  c.save(); c.translate(x, y); c.rotate(rot);
  c.font = `bold ${taille}px "IPAGothic", sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle';
  const chars = vertical ? [...txt] : [txt];
  chars.forEach((ch, i) => {
    const yy = vertical ? (i - (chars.length - 1) / 2) * taille * .95 : 0;
    c.lineJoin = 'round'; c.lineWidth = taille * .22; c.strokeStyle = contour; c.strokeText(ch, 0, yy);
    c.fillStyle = rempl; c.fillText(ch, 0, yy);
  });
  c.restore();
}

function aura(c, t, cx, cy, k) {
  if (k <= 0) return;
  c.save(); c.globalCompositeOperation = 'lighter';
  const r = rng(99);
  for (let i = 0; i < 26; i++) {
    const x = cx + (r() - .5) * 1100, h = 300 + r() * 600, ph = r() * 10;
    const y = cy + 700 - ((t * (500 + r() * 400) + r() * 1500) % 1500);
    c.fillStyle = `rgba(${120 + r() * 80 | 0},${180 + r() * 60 | 0},255,${.18 * k})`;
    c.beginPath(); c.moveTo(x - 40, y + h); c.quadraticCurveTo(x - 60 + Math.sin(t * 9 + ph) * 30, y + h / 2, x, y); c.quadraticCurveTo(x + 60, y + h / 2, x + 40, y + h); c.fill();
  }
  c.restore();
}

function secousse(c, force, t) { c.translate(Math.sin(t * 91) * force, Math.cos(t * 73) * force); }

// ---------- plans ----------
function planGros(c, t, o = {}) {
  // fond orange + lignes de focus
  const g = c.createRadialGradient(540, 900, 100, 540, 900, 1300);
  g.addColorStop(0, '#ffe2a8'); g.addColorStop(.5, '#ff7a3d'); g.addColorStop(1, '#8a1438');
  c.fillStyle = g; c.fillRect(-100, -100, W + 200, H + 200);
  lignesFocus(c, 540, 860, 560, 150, 1 + Math.floor(t * 15) % 3, 'rgba(60,10,30,.55)');
  aura(c, t, 540, 900, o.aura || 0);
  c.save(); c.translate(540, o.y || 900); c.scale(o.s || 1.9, o.s || 1.9);
  buste(c, persoDefaut(t, o.p));
  c.restore();
}

function cases(c, t) {
  const tp = t - 3.6;
  c.fillStyle = '#f3efe6'; c.fillRect(0, 0, W, H);
  c.save(); c.globalAlpha = .08; c.fillStyle = trame; c.fillRect(0, 0, W, H); c.restore();
  const C = [
    { poly: [[40, 160], [1040, 160], [1040, 720], [40, 880]], debut: 0, dx: -1 },
    { poly: [[40, 920], [1040, 760], [1040, 1320], [40, 1250]], debut: .45, dx: 1 },
    { poly: [[40, 1290], [1040, 1360], [1040, 1760], [40, 1760]], debut: .9, dx: -1 },
  ];
  C.forEach((p, i) => {
    const k = easeOut(seg(tp, p.debut, p.debut + .35));
    if (k <= 0) return;
    c.save(); c.translate(p.dx * (1 - k) * 1100, 0);
    const chemin = () => { c.beginPath(); p.poly.forEach(([x, y], j) => j ? c.lineTo(x, y) : c.moveTo(x, y)); c.closePath(); };
    chemin(); c.save(); c.clip();
    if (i === 0) {
      // très gros plan sur l'œil qui s'ouvre
      const ouv = easeOut(seg(tp, 1.5, 1.75));
      c.fillStyle = PEAU; c.fillRect(0, 0, W, H);
      c.save(); c.translate(540, 520); c.scale(5.2, 5.2); c.translate(-72, -30);
      tete(c, persoDefaut(t, { ouvert: ouv, colere: .7, lumiere: 0, vent: .4 }));
      c.restore();
      if (ouv > .9) { const e = seg(tp, 1.75, 2.1); c.save(); c.globalAlpha = 1 - e; lignesFocus(c, 560, 500, 300 + e * 200, 60, 4, '#000'); c.restore(); onomato(c, 'キッ', 870, 330, 150, .15, '#fff', ENCRE); }
    } else if (i === 1) {
      // dents serrées, noir et blanc tramé
      const e = octx; e.setTransform(1, 0, 0, 1, 0, 0); e.clearRect(0, 0, W, H);
      e.fillStyle = '#fff'; e.fillRect(0, 0, W, H);
      e.save(); e.globalAlpha = .35; e.fillStyle = trame; e.fillRect(0, 0, W, H); e.restore();
      e.save(); e.translate(560, 450); e.scale(3.2, 3.2); e.rotate(-.08); tete(e, persoDefaut(t, { bouche: 'dents', colere: 1, lumiere: 0, sueur: seg(tp, .6, 2), vent: .5 })); e.restore();
      lignesVitesse(e, t, 3, 'rgba(0,0,0,.6)');
      c.filter = 'grayscale(1) contrast(1.35)'; c.drawImage(OFF, 0, 0); c.filter = 'none';
      onomato(c, 'ギリ…', 860, 1080, 110, -.1, ENCRE, '#fff');
    } else {
      // silhouette au vent, plan large en N&B
      const e = octx; e.setTransform(1, 0, 0, 1, 0, 0);
      e.save(); e.translate(540, 1560); e.scale(1.25, 1.25); e.translate(-560, -1560 + 330); planLarge(e, t, 1); e.restore();
      c.filter = 'grayscale(1) contrast(1.6) brightness(1.05)'; c.drawImage(OFF, 0, 0); c.filter = 'none';
      c.save(); c.globalAlpha = .25; c.fillStyle = trame; c.fillRect(0, 1300, W, 500); c.restore();
      onomato(c, 'ザァァ', 230, 1420, 100, -.2, '#fff', ENCRE);
    }
    c.restore();
    chemin(); trait(c, 10); c.stroke();
    c.restore();
  });
}

function carteTitre(c, t) {
  const k = t - 9.5;
  c.fillStyle = '#0b0710'; c.fillRect(0, 0, W, H);
  lignesFocus(c, 540, 960, 380, 120, 8, 'rgba(255,255,255,.06)');
  // coup de pinceau rouge
  const p = easeOut(seg(k, 0, .35));
  c.save(); c.translate(540, 960); c.rotate(-.18);
  const r = rng(12); c.fillStyle = '#d02a40'; c.beginPath();
  const L = 1300 * p;
  c.moveTo(-650, -60);
  for (let i = 0; i <= 30; i++) c.lineTo(-650 + L * i / 30, -95 + Math.sin(i * 1.3) * 12 + r() * 14 + i * 1.5);
  for (let i = 30; i >= 0; i--) c.lineTo(-650 + L * i / 30, 95 - Math.sin(i) * 14 - r() * 18 - i * 1.2);
  c.fill();
  c.restore();
  const tk = backOut(seg(k, .25, .6));
  c.save(); c.translate(540, 950); c.rotate(-.18); c.scale(tk, tk); c.transform(1, 0, -.18, 1, 0, 0);
  c.font = '900 210px "Inter Display", "Inter", sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.lineWidth = 22; c.strokeStyle = '#0b0710'; c.lineJoin = 'round'; c.strokeText("L'ÉVEIL", 0, 0);
  c.fillStyle = '#fff'; c.fillText("L'ÉVEIL", 0, 0);
  c.restore();
  const a = seg(k, .7, 1.1);
  c.globalAlpha = a;
  c.font = '700 46px "Inter", sans-serif'; c.textAlign = 'center'; c.fillStyle = '#ffb3c0'; c.fillText('ÉPISODE 01', 540, 1220);
  onomato(c, '覚醒', 540, 640, 150, 0, '#d02a40', '#0b0710');
  c.globalAlpha = 1;
  petales(c, t, 20, 9, 1.2);
}

// ---------- montage ----------
function dessiner(t) {
  const c = ctx; c.setTransform(1, 0, 0, 1, 0, 0); c.filter = 'none'; c.globalAlpha = 1;
  if (t < 3.6) {
    planLarge(c, t, lerp(1, 1.18, easeInOut(seg(t, 0, 3.6))));
    // bandes cinéma
    c.fillStyle = '#000'; c.fillRect(0, 0, W, 150); c.fillRect(0, H - 150, W, 150);
    if (t < .6) { c.fillStyle = `rgba(0,0,0,${1 - t / .6})`; c.fillRect(0, 0, W, H); }
    const f = seg(t, 3.35, 3.6); if (f > 0) { c.fillStyle = `rgba(255,255,255,${f})`; c.fillRect(0, 0, W, H); }
  } else if (t < 6.4) {
    cases(c, t);
    const f = seg(t, 6.2, 6.4); if (f > 0) { c.fillStyle = `rgba(0,0,0,${f})`; c.fillRect(0, 0, W, H); }
  } else if (t < 9.1) {
    const k = t - 6.4;
    const cri = easeOut(seg(k, 1.3, 1.6));
    c.save();
    secousse(c, 2 + cri * 14, t);
    const s = lerp(1.75, 2.05, easeInOut(seg(k, 0, 2.7)));
    planGros(c, t, {
      s, y: 940 + (s - 1.75) * 200, aura: seg(k, .8, 1.5),
      p: { colere: lerp(.5, 1, seg(k, 1.0, 1.4)), bouche: cri > 0 ? 'cri' : 'neutre', cri: Math.max(.2, cri), pupille: seg(k, 1.2, 1.5), regard: [0, 0], vent: 1 + cri },
    });
    if (k > .6) {
      const a = seg(k, .6, .9);
      c.globalAlpha = a;
      onomato(c, 'ゴゴゴ', 120, 700 + Math.sin(t * 30) * 6, 120, -.08, '#5a1a7a', '#fff', true);
      onomato(c, 'ゴゴゴ', 960, 1100 + Math.cos(t * 30) * 6, 120, .08, '#5a1a7a', '#fff', true);
      c.globalAlpha = 1;
    }
    if (k < .25) { c.fillStyle = `rgba(0,0,0,${1 - k / .25})`; c.fillRect(-50, -50, W + 100, H + 100); }
    c.restore();
  } else if (t < 9.5) {
    // image d'impact : négatif noir et blanc
    const e = octx; e.setTransform(1, 0, 0, 1, 0, 0);
    planGros(e, 9.05, { s: 2.1, y: 1010, aura: 1, p: { colere: 1, bouche: 'cri', cri: 1, pupille: 1, vent: 2 } });
    c.save(); secousse(c, 30, t);
    c.filter = (Math.floor(t * 30) % 2) ? 'invert(1) grayscale(1) contrast(4)' : 'grayscale(1) contrast(3)';
    c.drawImage(OFF, -40, -40, W + 80, H + 80); c.filter = 'none';
    lignesFocus(c, 540, 960, 250, 200, 77, Math.floor(t * 30) % 2 ? '#000' : '#fff');
    onomato(c, 'ドン!!', 540, 1500, 260, -.12, '#fff', ENCRE);
    c.restore();
    c.fillStyle = `rgba(255,255,255,${1 - seg(t, 9.1, 9.25)})`; c.fillRect(0, 0, W, H);
  } else {
    carteTitre(c, t);
    if (t > 11.5) { c.fillStyle = `rgba(0,0,0,${seg(t, 11.5, 12)})`; c.fillRect(0, 0, W, H); }
  }
}
window.dessiner = dessiner; window.DUREE = DUREE;
