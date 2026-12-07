// Décor « forêt d'Alaska » : sapins et bouleaux, tapis de feuilles mortes, neige qui tombe. Coordonnées écran.
// o.neige : 0 = automne, 1 = hiver enneigé
const FORET = {}, FSOL = 860;
function sapin(c, x, yb, h, col, col2) {
  const l = h * .38;
  c.fillStyle = col2; c.fillRect(x - h * .025, yb - h * .15, h * .05, h * .15);
  for (let i = 0; i < 6; i++) {
    const k = i / 6, y0 = yb - h * .12 - h * .85 * k, w = l * (1 - k * .82);
    c.fillStyle = i % 2 ? col : col2; c.beginPath(); c.moveTo(x, y0 - h * .22); c.lineTo(x + w, y0); c.quadraticCurveTo(x, y0 - h * .05, x - w, y0); c.closePath(); c.fill();
  }
}
function bouleau(c, x, yb, h, larg, r) {
  const p = new Path2D(); p.moveTo(x - larg / 2, yb); p.lineTo(x - larg * .4, yb - h); p.lineTo(x + larg * .4, yb - h); p.lineTo(x + larg / 2, yb); p.closePath();
  c.fillStyle = '#ece6da'; c.fill(p);
  ombrer(c, p, x - larg / 2, 0, x + larg / 2, 0, [[0, 'rgba(255,255,255,.4)'], [.5, 'rgba(0,0,0,0)'], [1, 'rgba(60,60,80,.45)']]);
  c.save(); c.clip(p); c.fillStyle = '#2b2622';
  for (let i = 0; i < h / 22; i++) { const y = yb - r() * h, w = larg * (.2 + r() * .5); c.beginPath(); c.ellipse(x + (r() - .5) * larg * .6, y, w / 2, 2 + r() * 4, 0, 0, 7); c.fill(); }
  c.restore(); c.strokeStyle = 'rgba(40,35,30,.5)'; c.lineWidth = 2; c.stroke(p);
}
function prepForet() {
  if (FORET.ok) return; FORET.ok = true;
  const r = rng(77);
  const bg = toile(W, H), b = bg.getContext('2d');
  let g = b.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#dfe8ef'); g.addColorStop(.55, '#b9c9d6'); g.addColorStop(1, '#8fa3b3');
  b.fillStyle = g; b.fillRect(0, 0, W, H);
  couche(b, 9, (k) => { for (let i = 0; i < 45; i++) sapin(k, r() * W, FSOL - 60 + r() * 30, 260 + r() * 260, 'rgba(90,110,120,.55)', 'rgba(75,95,105,.55)'); });
  couche(b, 4, (k) => { for (let i = 0; i < 26; i++) sapin(k, r() * W, FSOL - 20 + r() * 30, 380 + r() * 300, '#4f6a63', '#3f5853'); for (let i = 0; i < 8; i++) bouleau(k, r() * W, FSOL + 10, 700, 26 + r() * 10, r); });
  FORET.fond = bg;
  // sol : feuilles mortes
  const sol = toile(W, H), s = sol.getContext('2d');
  const bord = []; for (let x = -20; x <= W + 20; x += 30) bord.push([x, FSOL + Math.sin(x / 300) * 16 + Math.sin(x / 70) * 5]);
  const fs = new Path2D(); fs.moveTo(-20, H + 20); for (const p of bord) fs.lineTo(...p); fs.lineTo(W + 20, H + 20); fs.closePath();
  g = s.createLinearGradient(0, FSOL, 0, H); g.addColorStop(0, '#7a5434'); g.addColorStop(1, '#3d2716'); s.fillStyle = g; s.fill(fs);
  s.save(); s.clip(fs);
  for (let i = 0; i < 900; i++) {
    const x = r() * W, y = FSOL - 10 + Math.pow(r(), .7) * 240, L = 14 + r() * 22 * (1 + (y - FSOL) / 200), a = r() * 7;
    const f = new Path2D(); f.moveTo(x - Math.cos(a) * L, y - Math.sin(a) * L * .45); f.quadraticCurveTo(x, y - L * .4, x + Math.cos(a) * L, y + Math.sin(a) * L * .45); f.quadraticCurveTo(x, y + L * .4, x - Math.cos(a) * L, y - Math.sin(a) * L * .45);
    s.fillStyle = ['#b5652a', '#d08a3a', '#8e4a22', '#c9a046', '#6e3b1c'][r() * 5 | 0]; s.fill(f); s.strokeStyle = 'rgba(40,20,8,.4)'; s.lineWidth = 1.2; s.stroke(f);
  }
  s.restore(); FORET.sol = sol; FORET.formeSol = fs;
  // couche de neige (révélée selon o.neige)
  const ne = toile(W, H), n = ne.getContext('2d');
  const fn = new Path2D(); fn.moveTo(-20, H + 20); for (const [x, y] of bord) fn.lineTo(x, y - 14 - Math.sin(x / 45) * 6); fn.lineTo(W + 20, H + 20); fn.closePath();
  g = n.createLinearGradient(0, FSOL - 20, 0, H); g.addColorStop(0, '#ffffff'); g.addColorStop(.3, '#e6eef6'); g.addColorStop(1, '#b8c8d8'); n.fillStyle = g; n.fill(fn);
  n.save(); n.clip(fn); for (let i = 0; i < 1500; i++) rond(n, r() * W, FSOL + r() * 240, 1 + r() * 2.5, r() < .5 ? 'rgba(255,255,255,.8)' : 'rgba(150,175,200,.35)'); n.restore();
  FORET.neigeSol = ne;
  FORET.flocons = Array.from({ length: 220 }, () => [r() * W, r() * H, 1.5 + r() * 4.5, r() * 10, .4 + r() * .8]);
  FORET.avant = [[-30, H + 60, 1100], [W + 40, H + 60, 1100]];
}
function sceneForet(c, t, cam, dessinActeurs, o = {}) {
  prepForet();
  const { neige = 0, chuteNeige = neige } = o;
  const vue = (k) => { c.translate(W / 2, H / 2); c.scale(1 + (cam.z - 1) * k, 1 + (cam.z - 1) * k); c.translate(-W / 2 - cam.x * k, -H / 2 - cam.y * k); };
  c.save(); vue(.3); c.drawImage(FORET.fond, -100, -60, W + 200, H + 120);
  if (neige > 0) { c.globalAlpha = neige * .6; c.fillStyle = '#eef3f8'; c.fillRect(-200, -200, W + 400, H + 400); c.globalAlpha = 1; }
  c.restore();
  c.save(); vue(1); c.drawImage(FORET.sol, 0, 0);
  if (neige > 0) { c.globalAlpha = clamp(neige); c.drawImage(FORET.neigeSol, 0, 0); c.globalAlpha = 1; }
  dessinActeurs(c);
  c.restore();
  // flocons
  if (chuteNeige > 0) {
    c.save(); c.globalAlpha = clamp(chuteNeige);
    for (const [x0, y0, rr, ph, pr] of FORET.flocons) { const x = ((x0 + Math.sin(t * .8 + ph) * 40 + t * 15 * pr) % W + W) % W, y = ((y0 + t * 60 * pr) % H + H) % H; rond(c, x, y, rr * pr, 'rgba(255,255,255,.85)'); }
    c.restore();
  }
  // premier plan flou : troncs sombres sur les côtés
  c.save(); vue(1.5); c.filter = 'blur(14px)';
  for (const [x, yb, h] of FORET.avant) { c.fillStyle = 'rgba(42,36,32,.85)'; c.fillRect(x - 70, yb - h, 140, h); }
  c.restore();
  // lumière froide + vignette
  c.save(); c.globalCompositeOperation = 'soft-light'; c.fillStyle = `rgba(${lerp(255, 160, neige) | 0},${lerp(200, 200, neige) | 0},${lerp(140, 255, neige) | 0},.35)`; c.fillRect(0, 0, W, H); c.restore();
  const v = c.createRadialGradient(W / 2, H / 2, H * .45, W / 2, H / 2, H * 1.05); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(10,15,25,.5)');
  c.fillStyle = v; c.fillRect(0, 0, W, H);
}
