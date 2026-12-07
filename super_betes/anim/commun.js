// Outils de dessin communs à Super-Bêtes (Canvas 2D, 1920×1080).
const W = 1920, H = 1080;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = (x) => { x = clamp(x); return x * x * (3 - 2 * x); };
const easeOut = (x) => 1 - Math.pow(1 - clamp(x), 3);
const sstep = (a, b, x) => ease((x - a) / (b - a));
function hash(n) { const s = Math.sin(n * 12.9898 + 78.233) * 43758.5453; return s - Math.floor(s); }
function rng(seed) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }
function toile(w, h) { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; return cv; }

// courbe lisse (Catmull-Rom → Bézier) passant par tous les points
function lisse(pts, ferme = true, p = new Path2D()) {
  const n = pts.length, g = (i) => ferme ? pts[(i + n) % n] : pts[clamp(i, 0, n - 1)];
  p.moveTo(pts[0][0], pts[0][1]);
  for (let i = 0; i < (ferme ? n : n - 1); i++) {
    const p0 = g(i - 1), p1 = g(i), p2 = g(i + 1), p3 = g(i + 2);
    p.bezierCurveTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1]);
  }
  if (ferme) p.closePath();
  return p;
}
function ell(x, y, rx, ry, a = 0) { const p = new Path2D(); p.ellipse(x, y, Math.max(.1, rx), Math.max(.1, ry), a, 0, Math.PI * 2); return p; }
// Plusieurs formes fusionnées en une silhouette : contour unique autour du tout, puis remplissage.
function silhouette(c, formes, couleur, trait, epaisseur) {
  c.save(); c.lineJoin = 'round'; c.strokeStyle = trait; c.lineWidth = epaisseur * 2;
  for (const f of formes) c.stroke(f);
  c.fillStyle = couleur; for (const f of formes) c.fill(f);
  c.restore();
  const u = new Path2D(); for (const f of formes) u.addPath(f); return u;
}
// remplit l'intérieur d'une forme avec un dégradé (ombrage volumique)
function ombrer(c, forme, x0, y0, x1, y1, arrets) {
  c.save(); c.clip(forme); const g = c.createLinearGradient(x0, y0, x1, y1);
  for (const [k, col] of arrets) g.addColorStop(k, col);
  c.fillStyle = g; c.fillRect(-5000, -5000, 10000, 10000); c.restore();
}
function halo(c, forme, x, y, r0, r1, arrets) {
  c.save(); c.clip(forme); const g = c.createRadialGradient(x, y, r0, x, y, r1);
  for (const [k, col] of arrets) g.addColorStop(k, col);
  c.fillStyle = g; c.fillRect(-5000, -5000, 10000, 10000); c.restore();
}
function rond(c, x, y, r, col) { c.fillStyle = col; c.beginPath(); c.arc(x, y, Math.max(.1, r), 0, 7); c.fill(); }

// Œil de dessin animé : blanc, iris, pupille, deux reflets, paupière (fermeture 0..1), regard (dx, dy en -1..1)
function oeil(c, x, y, r, o = {}) {
  const { iris = '#3a2414', ferme = 0, rx = 0, ry = 0, trait = '#3b2416', paupiere = '#e8c9a0', ratio = 1.12 } = o;
  c.save(); c.translate(x, y);
  const blanc = ell(0, 0, r, r * ratio);
  c.fillStyle = '#fffdf7'; c.fill(blanc);
  c.save(); c.clip(blanc);
  const ix = rx * r * .35, iy = ry * r * .3;
  rond(c, ix, iy, r * .7, iris);
  const g = c.createRadialGradient(ix - r * .15, iy - r * .2, 0, ix, iy, r * .7); g.addColorStop(0, 'rgba(255,255,255,.25)'); g.addColorStop(1, 'rgba(0,0,0,.25)');
  c.fillStyle = g; c.beginPath(); c.arc(ix, iy, r * .7, 0, 7); c.fill();
  rond(c, ix, iy, r * .4, '#120a06');
  rond(c, ix - r * .25, iy - r * .3, r * .22, 'rgba(255,255,255,.95)');
  rond(c, ix + r * .22, iy + r * .25, r * .09, 'rgba(255,255,255,.8)');
  // ombre portée de la paupière en haut
  const go = c.createLinearGradient(0, -r * ratio, 0, -r * .2); go.addColorStop(0, 'rgba(60,30,20,.35)'); go.addColorStop(1, 'rgba(60,30,20,0)');
  c.fillStyle = go; c.fillRect(-r, -r * ratio, r * 2, r * 1.2);
  if (ferme > 0) { c.fillStyle = paupiere; c.fillRect(-r * 1.2, -r * ratio * 1.1, r * 2.4, r * ratio * 2.2 * ferme); }
  c.restore();
  c.lineWidth = Math.max(2, r * .14); c.strokeStyle = trait; c.stroke(blanc);
  if (ferme > 0.02) { c.beginPath(); const yy = -r * ratio + r * ratio * 2 * ferme; c.moveTo(-r * .98, yy); c.quadraticCurveTo(0, yy + r * .12, r * .98, yy); c.lineWidth = Math.max(2, r * .12); c.stroke(); }
  c.restore();
}
// clignement naturel : renvoie 0..1 selon des instants pseudo-aléatoires
function clignement(t, graine = 1, periode = 3.6) {
  const n = Math.floor(t / periode), debut = n * periode + hash(n * 7.1 + graine) * (periode - .4), d = t - debut;
  return d > 0 && d < .22 ? Math.sin(d / .22 * Math.PI) : 0;
}
// Texte titre avec contour et ombre
function titre(c, txt, x, y, taille, o = {}) {
  const { couleur = '#fff6dc', contour = '#3a1d0c', poids = 900, align = 'center', alpha = 1, echelle = 1, espace = 0, ombre = true } = o;
  c.save(); c.globalAlpha *= alpha; c.translate(x, y); c.scale(echelle, echelle);
  c.font = `${poids} ${taille}px Montserrat`; c.textAlign = align; c.textBaseline = 'middle';
  if (espace) c.letterSpacing = espace + 'px';
  if (ombre) { c.shadowColor = 'rgba(0,0,0,.45)'; c.shadowBlur = taille * .25; c.shadowOffsetY = taille * .08; }
  c.lineJoin = 'round'; c.strokeStyle = contour; c.lineWidth = taille * .16; c.strokeText(txt, 0, 0);
  c.shadowColor = 'transparent'; c.fillStyle = couleur; c.fillText(txt, 0, 0);
  c.restore();
}
// dessine dans une couche temporaire puis la colle floutée d'un seul coup (bien plus rapide qu'un filtre par forme)
function couche(dest, flou, dessin, w = dest.canvas.width, h = dest.canvas.height) {
  const tmp = toile(w, h), k = tmp.getContext('2d'); dessin(k);
  dest.save(); if (flou) dest.filter = `blur(${flou}px)`; dest.drawImage(tmp, 0, 0); dest.restore();
}
