// Papy Jean-Claude, le requin du Groenland — de profil, tête à droite. Origine : centre du corps.
// Corps massif, museau arrondi, petites nageoires, peau gris-brun tachetée, sourcils de papy, parasite à l'œil.
// o : { t, ferme, regard, sourire, bouquet: 0..1, parasite: 0..1 (coucou du parasite) }
const REQ = { peau: '#76695d', clair: '#a3968a', ventre: '#c2b6a8', trait: '#2e2620' };
function requin(c, x, y, s, o = {}) {
  const { t = 0, ferme = 0, regard = [.4, 0], sourire = 0, bouquet = 0, parasite = 0 } = o;
  const R = REQ;
  c.save(); c.translate(x, y); c.scale(s, s);
  const N = 30, L = 1150, ep = [];
  for (let i = 0; i <= N; i++) { const k = i / N; ep.push([380 - L * k, Math.sin(k * 4 - t * 1.2) * 18 * Math.pow(k, 1.6)]); }
  const hh = (k) => k < .2 ? lerp(110, 150, Math.sqrt(k / .2)) : k < .55 ? lerp(150, 120, (k - .2) / .35) : lerp(120, 22, (k - .55) / .45);
  const nor = (i) => { const a = ep[Math.max(0, i - 1)], b = ep[Math.min(N, i + 1)], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy); return [dy / l, -dx / l]; };
  const haut = [], bas = [];
  for (let i = 0; i <= N; i++) { const [px, py] = ep[i], [nx, ny] = nor(i), k = i / N; haut.push([px - nx * hh(k), py - ny * hh(k)]); bas.push([px + nx * hh(k) * .85, py + ny * hh(k) * .85]); }
  // museau arrondi devant
  const corps = lisse([[470, -10], [440, -90], ...haut.slice(1), [ep[N][0] - 10, ep[N][1]], ...bas.slice(1).reverse(), [440, 80]]);
  const contour = (p, col, w = 8) => { c.lineJoin = 'round'; c.lineWidth = w; c.strokeStyle = R.trait; c.stroke(p); c.fillStyle = col; c.fill(p); };
  const fin = (pts, col = R.peau) => contour(lisse(pts), col, 7);
  // nageoire caudale (presque symétrique), nageoires lointaines
  const [qx, qy] = ep[N], sw = Math.sin(t * 1.2 - 4) * 20;
  fin([[qx + 40, qy - 10], [qx - 60, qy - 150 + sw], [qx - 95, qy - 140 + sw], [qx - 30, qy], [qx - 85, qy + 120 + sw], [qx - 55, qy + 125 + sw], [qx + 40, qy + 15]]);
  fin([[150, 90], [110, 210], [70, 200], [60, 100]], '#58534f');
  contour(corps, R.peau);
  // lumière qui vient de la banquise : liseré clair sur le dos
  c.save(); c.strokeStyle = 'rgba(190,235,255,.55)'; c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.moveTo(...haut[1]); for (const p of haut.slice(2, N - 2)) c.lineTo(...p); c.stroke(); c.restore();
  ombrer(c, corps, 0, -160, 0, 140, [[0, 'rgba(200,195,185,.35)'], [.4, 'rgba(0,0,0,0)'], [.62, 'rgba(185,178,168,0)'], [.8, 'rgba(185,178,168,.55)'], [1, 'rgba(20,20,25,.4)']]);
  c.save(); c.clip(corps);
  const r = rng(13);
  for (let i = 0; i < 260; i++) { const k = r() * .95, i0 = Math.round(k * N), [px, py] = ep[i0]; rond(c, px + (r() - .5) * 40, py - hh(k) * (r() * 1.5 - .4), 2 + r() * 5, r() < .5 ? 'rgba(40,36,34,.35)' : 'rgba(200,195,185,.25)'); }
  // cicatrices de vieux loup de mer
  c.strokeStyle = 'rgba(210,205,195,.55)'; c.lineWidth = 3; for (const [a, b] of [[-80, -70], [-300, -40], [-120, 20]]) { c.beginPath(); c.moveTo(a, b); c.lineTo(a + 60, b + 14); c.stroke(); }
  // fentes branchiales
  c.strokeStyle = 'rgba(30,26,24,.6)'; c.lineWidth = 5; for (let g = 0; g < 5; g++) { c.beginPath(); c.moveTo(250 - g * 18, -40); c.quadraticCurveTo(240 - g * 18, 10, 252 - g * 18, 55); c.stroke(); }
  c.fillStyle = 'rgba(255,255,255,.22)'; c.beginPath(); c.ellipse(80, -130, 260, 12, 0, 0, 7); c.fill();
  c.restore();
  // petites dorsales très en arrière (typique), pectorale proche
  const [d1x, d1y] = ep[Math.round(N * .45)], [d2x, d2y] = ep[Math.round(N * .62)];
  fin([[d1x + 40, d1y - 118], [d1x - 10, d1y - 190], [d1x - 40, d1y - 180], [d1x - 50, d1y - 115]]);
  fin([[d2x + 30, d2y - 95], [d2x - 10, d2y - 150], [d2x - 35, d2y - 140], [d2x - 40, d2y - 92]]);
  fin([[200, 70], [150, 200 + Math.sin(t) * 10], [110, 195 + Math.sin(t) * 10], [120, 80]]);
  // bouche : sourire de papy en coin
  c.strokeStyle = R.trait; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); c.moveTo(440, 40); c.bezierCurveTo(400, 62 + sourire * 12, 350, 66 + sourire * 10, 320, 50 - sourire * 8); c.stroke();
  rond(c, 452, -30, 5, R.trait);
  // œil + sourcil broussailleux blanc de papy
  oeil(c, 362, -50, 31, { iris: '#1e2a33', ferme: Math.max(ferme, .3), rx: regard[0], ry: regard[1], trait: R.trait, paupiere: R.peau, ratio: 1 });
  c.strokeStyle = '#e8e4dc'; c.lineCap = 'round';
  for (let i = 0; i < 11; i++) { c.lineWidth = 11 - i * .5; c.beginPath(); c.moveTo(318 + i * 9, -86 - Math.sin(i / 10 * Math.PI) * 12); c.lineTo(310 + i * 11, -118 - Math.sin(i / 10 * Math.PI) * 14 + (i % 2) * 8); c.stroke(); }
  // parasite accroché à l'œil (petit ver avec un chapeau)
  if (parasite > 0) {
    const sw2 = Math.sin(t * 3) * .3;
    c.save(); c.translate(378, -26); c.rotate(.3 + sw2); c.scale(1.8, 1.8);
    c.strokeStyle = '#7a6a2a'; c.lineWidth = 12; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(10, 30, 0, 52); c.stroke();
    c.strokeStyle = '#e8d06a'; c.lineWidth = 7; c.stroke();
    rond(c, 0, 58, 10, '#e8d06a'); c.strokeStyle = '#7a6a2a'; c.lineWidth = 3; c.beginPath(); c.arc(0, 58, 10, 0, 7); c.stroke();
    rond(c, -3, 57, 2.5, '#222'); rond(c, 4, 57, 2.5, '#222');
    c.fillStyle = '#3a2a5a'; c.fillRect(-10, 64, 20, 4); c.fillRect(-6, 68, 12, 10); // chapeau (à l'envers : il pend)
    if (parasite > .5) { c.strokeStyle = '#e8d06a'; c.lineWidth = 3; c.beginPath(); c.moveTo(8, 52); c.lineTo(20, 44 + Math.sin(t * 10) * 6); c.stroke(); } // coucou
    c.restore();
  }
  if (bouquet > 0) {
    c.save(); c.globalAlpha = bouquet; c.translate(200, 190); c.rotate(-.3);
    c.strokeStyle = '#3b7a3a'; c.lineWidth = 6; for (let i = -2; i <= 2; i++) { c.beginPath(); c.moveTo(0, 0); c.lineTo(i * 14, -90); c.stroke(); }
    const cols = ['#e84a6a', '#f2c94c', '#ff8fb1', '#e84a6a', '#9b6bff'];
    for (let i = -2; i <= 2; i++) for (let p = 0; p < 6; p++) { const a = p / 6 * Math.PI * 2; rond(c, i * 14 + Math.cos(a) * 12, -98 + Math.sin(a) * 12, 9, cols[i + 2]); } for (let i = -2; i <= 2; i++) rond(c, i * 14, -98, 7, '#fff3b0');
    c.restore();
  }
  c.restore();
}
