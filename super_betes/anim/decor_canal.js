// Décor « canal de Xochimilco » sous l'eau : surface ondulante, rayons de lumière, plantes qui ondulent,
// fond vaseux avec reflets dansants (caustiques), bulles et particules. Coordonnées écran (1920×1080).
const CANAL = {};
function herbe(c, x, yb, h, larg, t, ph, col, col2) {
  const pts = [], n = 10;
  for (let i = 0; i <= n; i++) { const k = i / n, a = Math.sin(t * .9 + ph + k * 2.2) * .22 * k; pts.push([x + Math.sin(a) * h * k + Math.sin(ph) * 40 * k * k, yb - Math.cos(a) * h * k]); }
  const g = [], d = [];
  for (let i = 0; i <= n; i++) { const w = larg * (1 - i / n * .85) / 2; g.push([pts[i][0] - w, pts[i][1]]); d.push([pts[i][0] + w, pts[i][1]]); }
  const p = lisse([...g, ...d.reverse()]);
  const gr = c.createLinearGradient(x - larg, 0, x + larg, 0); gr.addColorStop(0, col2); gr.addColorStop(.5, col); gr.addColorStop(1, col2);
  c.fillStyle = gr; c.fill(p); c.strokeStyle = 'rgba(10,40,25,.35)'; c.lineWidth = 2; c.stroke(p);
  c.strokeStyle = 'rgba(200,255,200,.18)'; c.lineWidth = 2; c.beginPath(); c.moveTo(...pts[0]); for (const q of pts) c.lineTo(q[0], q[1]); c.stroke();
}
// tige d'élodée : verticilles de petites feuilles
function elodee(c, x, yb, h, t, ph, col, col2) {
  const n = 16; let px = x, py = yb;
  c.strokeStyle = col2; c.lineWidth = 4;
  for (let i = 1; i <= n; i++) {
    const k = i / n, a = Math.sin(t * .8 + ph + k * 2) * .18 * k, nx = x + Math.sin(a) * h * k + Math.sin(ph) * 30 * k, ny = yb - h * k;
    c.beginPath(); c.moveTo(px, py); c.lineTo(nx, ny); c.stroke();
    for (let f = 0; f < 4; f++) {
      const fa = -Math.PI / 2 + (f - 1.5) * .8 + a, L = 26 * (1 - k * .4);
      c.fillStyle = f % 2 ? col : col2; c.beginPath(); c.ellipse(nx + Math.cos(fa) * L * .5, ny + Math.sin(fa) * L * .5, L * .5, 6, fa, 0, 7); c.fill();
    }
    px = nx; py = ny;
  }
}
function prepCanal() {
  if (CANAL.ok) return; CANAL.ok = true;
  const r = rng(5);
  const bg = toile(W, H), b = bg.getContext('2d');
  let g = b.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#a8e0cf'); g.addColorStop(.3, '#5fae9b'); g.addColorStop(.7, '#2b6f66'); g.addColorStop(1, '#163f3b');
  b.fillStyle = g; b.fillRect(0, 0, W, H);
  // silhouettes lointaines (plantes et berge), dans le bleu
  couche(b, 14, (k) => {
    k.fillStyle = 'rgba(20,70,60,.55)';
    for (let i = 0; i < 40; i++) herbe(k, r() * W, H * .85, 250 + r() * 380, 26 + r() * 30, 0, r() * 6, 'rgba(30,90,75,.6)', 'rgba(20,70,60,.6)');
    for (let i = 0; i < 12; i++) elodee(k, r() * W, H * .86, 300 + r() * 300, 0, r() * 6, 'rgba(40,100,80,.6)', 'rgba(25,75,60,.6)');
  });
  couche(b, 5, (k) => { for (let i = 0; i < 26; i++) herbe(k, r() * W, H * .9, 200 + r() * 300, 22 + r() * 22, 0, r() * 6, '#2f7a5e', '#1f5a46'); });
  CANAL.fond = bg;
  // fond vaseux et cailloux
  const sol = toile(W, H), s = sol.getContext('2d');
  const bord = []; for (let x = -20; x <= W + 20; x += 40) bord.push([x, 880 + Math.sin(x / 260) * 26 + Math.sin(x / 90) * 8]);
  const fs = new Path2D(); fs.moveTo(-20, H + 20); for (const p of bord) fs.lineTo(...p); fs.lineTo(W + 20, H + 20); fs.closePath();
  g = s.createLinearGradient(0, 860, 0, H); g.addColorStop(0, '#8a8a5a'); g.addColorStop(.4, '#5f5f3c'); g.addColorStop(1, '#2c2c1c');
  s.fillStyle = g; s.fill(fs); s.save(); s.clip(fs);
  for (let i = 0; i < 3500; i++) { s.fillStyle = r() < .5 ? 'rgba(40,38,20,.25)' : 'rgba(200,200,150,.15)'; s.beginPath(); s.arc(r() * W, 860 + r() * 230, 1 + r() * 2.5, 0, 7); s.fill(); }
  for (let i = 0; i < 70; i++) {
    const x = r() * W, y = 900 + r() * 180, rr = 8 + r() * 26, p = ell(x, y, rr * 1.3, rr * .8, (r() - .5) * .6);
    s.fillStyle = ['#7c7458', '#9a9070', '#5d5845', '#a39a7a'][r() * 4 | 0]; s.fill(p); s.strokeStyle = 'rgba(30,28,15,.5)'; s.lineWidth = 2; s.stroke(p);
    ombrer(s, p, x, y - rr, x, y + rr, [[0, 'rgba(255,255,230,.3)'], [.5, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,.35)']]);
  }
  s.restore(); CANAL.sol = sol; CANAL.formeSol = fs;
  // texture de caustiques (réseau de lignes lumineuses), répétée
  const ca = toile(1024, 1024), q = ca.getContext('2d');
  const pts = Array.from({ length: 70 }, () => [r() * 1024, r() * 1024]);
  q.strokeStyle = 'rgba(255,255,230,.9)'; q.lineCap = 'round';
  for (const [x, y] of pts) for (const [x2, y2] of pts) { const d = Math.hypot(x2 - x, y2 - y); if (d > 40 && d < 150 && r() < .35) { q.lineWidth = 1 + r() * 3; q.beginPath(); q.moveTo(x, y); q.quadraticCurveTo((x + x2) / 2 + (r() - .5) * 50, (y + y2) / 2 + (r() - .5) * 50, x2, y2); q.stroke(); } }
  const ca2 = toile(1024, 1024); couche(ca2.getContext('2d'), 2, (k) => k.drawImage(ca, 0, 0)); CANAL.caustique = ca2;
  CANAL.particules = Array.from({ length: 120 }, () => [r() * W, r() * H, .8 + r() * 2.5, r() * 10, .3 + r() * .7]);
  CANAL.herbes = Array.from({ length: 22 }, () => [r() * W, 930 + r() * 120, 260 + r() * 330, 26 + r() * 22, r() * 6, r() < .5]);
  CANAL.devant = Array.from({ length: 5 }, (_, i) => [i < 3 ? 40 + r() * 220 : W - 40 - r() * 220, H + 40, 600 + r() * 300, 70 + r() * 40, r() * 6]);
}
function bulle(c, x, y, rr) {
  c.strokeStyle = 'rgba(230,255,250,.75)'; c.lineWidth = Math.max(1.5, rr * .14); c.beginPath(); c.arc(x, y, rr, 0, 7); c.stroke();
  c.fillStyle = 'rgba(220,255,250,.12)'; c.fill(); rond(c, x - rr * .35, y - rr * .35, rr * .28, 'rgba(255,255,255,.9)');
}
// cam : { x, y, z } décalage et zoom de la vue ; dessinActeurs(c) en coordonnées écran avant zoom
function sceneCanal(c, t, cam, dessinActeurs, bulles = []) {
  prepCanal();
  const vue = (k) => { c.translate(W / 2, H / 2); c.scale(1 + (cam.z - 1) * k, 1 + (cam.z - 1) * k); c.translate(-W / 2 - cam.x * k, -H / 2 - cam.y * k); };
  c.save(); vue(.3); c.drawImage(CANAL.fond, -100, -60, W + 200, H + 120); c.restore();
  // surface vue du dessous : bande lumineuse ondulante
  c.save(); vue(.5);
  const sg = c.createLinearGradient(0, -60, 0, 140); sg.addColorStop(0, 'rgba(235,255,245,.95)'); sg.addColorStop(1, 'rgba(235,255,245,0)');
  c.fillStyle = sg; c.beginPath(); c.moveTo(-200, -100); for (let x = -200; x <= W + 200; x += 30) c.lineTo(x, 40 + Math.sin(x / 120 + t * 1.4) * 10 + Math.sin(x / 47 - t * 2) * 4); c.lineTo(W + 200, -100); c.closePath(); c.fill();
  c.restore();
  // rayons de lumière
  c.save(); c.globalCompositeOperation = 'screen';
  for (let i = 0; i < 7; i++) {
    const x0 = 100 + i * 290 + Math.sin(t * .35 + i * 1.7) * 60, a = .07 + .05 * Math.sin(t * .8 + i * 2.3);
    const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, `rgba(230,255,220,${a})`); g.addColorStop(1, 'rgba(230,255,220,0)');
    c.fillStyle = g; c.beginPath(); c.moveTo(x0, 0); c.lineTo(x0 + 90, 0); c.lineTo(x0 + 330, H); c.lineTo(x0 + 120, H); c.closePath(); c.fill();
  }
  c.restore();
  // sol + caustiques animées
  c.save(); vue(1); c.drawImage(CANAL.sol, 0, 0);
  c.save(); c.clip(CANAL.formeSol); c.globalCompositeOperation = 'overlay';
  for (const [dx, dy, al] of [[t * 22, t * 9, .5], [-t * 17, t * 13, .4]]) { c.globalAlpha = al; for (let x = -1024; x < W + 1024; x += 1024) for (let y = 700; y < H + 1024; y += 1024) c.drawImage(CANAL.caustique, x + (dx % 1024), y + (dy % 1024) - 300); }
  c.restore();
  // plantes au milieu
  for (const [x, yb, h, l, ph, el] of CANAL.herbes) el ? elodee(c, x, yb, h, t, ph, '#4fa865', '#2f7d4a') : herbe(c, x, yb, h, l, t, ph, '#5fb36a', '#2e7a48');
  c.restore();
  c.save(); c.globalCompositeOperation = 'multiply'; const prof = c.createLinearGradient(0, 0, 0, H); prof.addColorStop(0, 'rgba(215,240,232,1)'); prof.addColorStop(1, 'rgba(130,180,170,1)'); c.fillStyle = prof; c.fillRect(0, 0, W, H); c.restore();
  c.save(); vue(1);
  dessinActeurs(c);
  for (const [x, y, rr] of bulles) bulle(c, x, y, rr);
  c.restore();
  // particules en suspension
  c.save(); c.globalCompositeOperation = 'screen';
  for (const [x0, y0, rr, ph, pr] of CANAL.particules) { const x = ((x0 + Math.sin(t * .4 + ph) * 25 - cam.x * pr) % W + W) % W, y = ((y0 - t * 8 * pr) % H + H) % H; rond(c, x, y, rr, `rgba(230,255,230,${.25 + .25 * Math.sin(t + ph)})`); }
  c.restore();
  // premier plan flou : grandes herbes devant
  c.save(); vue(1.4); c.filter = 'blur(12px)';
  for (const [x, yb, h, l, ph] of CANAL.devant) herbe(c, x, yb, h, l, t, ph, '#1d4d34', '#123826');
  c.restore();
  // légère teinte d'eau par-dessus tout (les personnages gardent leurs couleurs)
  c.save(); c.globalCompositeOperation = 'multiply'; const eau = c.createLinearGradient(0, 0, 0, H); eau.addColorStop(0, 'rgba(235,252,245,1)'); eau.addColorStop(1, 'rgba(200,230,222,1)'); c.fillStyle = eau; c.fillRect(0, 0, W, H); c.restore();
  const v = c.createRadialGradient(W / 2, H / 2, H * .45, W / 2, H / 2, H * 1.05); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(5,25,25,.55)');
  c.fillStyle = v; c.fillRect(0, 0, W, H);
}
