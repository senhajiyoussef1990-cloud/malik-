// Le tardigrade (« ourson d'eau ») — vue de profil, tête à droite.
// Origine : au sol, sous le milieu du corps. Le corps mesure ~460 unités de long.
// o : { marche: phase de marche (radians), regard: [dx,dy], ferme: 0..1, sourire: 0..1, bouche: 0..1 (ouverture), salut: 0..1 }
const TARDI = {
  peau: '#f1dcb4', clair: '#fff3da', fonce: '#c79a6c', rose: '#eeb39a', trait: '#5a3620',
  segs: [[-150, -112, 92, 96], [-62, -122, 100, 108], [28, -122, 100, 108], [112, -114, 90, 98]],
  tete: [188, -104, 74, 74],
  pattes: [-178, -82, 10, 98],            // abscisses d'attache des 4 paires (de l'arrière vers l'avant)
};
function tardigrade(c, x, y, s, o = {}) {
  const { marche = 0, regard = [0.5, 0], ferme = 0, sourire = 0.6, bouche = 0, salut = 0, respire = 0, tonne = 0, casque = 0 } = o;
  const T = TARDI;
  c.save(); c.translate(x, y); c.scale(s, s);
  const bob = Math.sin(marche * 2) * 4 + Math.sin(respire) * 2;
  // ombre au sol
  c.save(); const og = c.createRadialGradient(0, 0, 10, 0, 0, 300); og.addColorStop(0, 'rgba(20,35,10,.45)'); og.addColorStop(1, 'rgba(20,35,10,0)');
  c.fillStyle = og; c.scale(1, .16); c.beginPath(); c.arc(10, 0, 300, 0, 7); c.fill(); c.restore();

  const patte = (i, loin) => {
    if (tonne > .9) return;
    const ph = marche + i * 1.55 + (loin ? Math.PI : 0);
    const bx = T.pattes[i] + (loin ? 16 : 0);
    const fx = bx + Math.sin(ph) * 20 + (i === 0 ? -26 : 0), lift = Math.max(0, Math.cos(ph)) * 14;
    const fy = -lift, ty = -92 + bob;
    let fx2 = fx, fy2 = fy;
    if (tonne > 0) { fx2 = lerp(fx, bx * .8, tonne); fy2 = lerp(fy, ty + 20, tonne); }
    if (!loin && i === 3 && salut > 0) { fx2 = lerp(fx, bx + 70, salut); fy2 = lerp(fy, -70 + Math.sin(salut * 30) * 14 * salut, salut); }
    const pts = [[bx - 32, ty - 20], [bx + 32, ty - 20], [lerp(bx, fx2, .5) + 30, (ty + fy2) / 2], [fx2 + 26, fy2 - 14], [fx2 + 12, fy2 + 2], [fx2 - 16, fy2 + 2], [fx2 - 28, fy2 - 14], [lerp(bx, fx2, .5) - 30, (ty + fy2) / 2]];
    const p = lisse(pts);
    const col = loin ? '#d6b388' : T.peau;
    c.lineJoin = 'round'; c.lineWidth = 11; c.strokeStyle = T.trait; c.stroke(p); c.fillStyle = col; c.fill(p);
    ombrer(c, p, bx - 30, 0, bx + 30, 0, [[0, 'rgba(255,255,255,.18)'], [.6, 'rgba(0,0,0,0)'], [1, 'rgba(90,50,20,.25)']]);
    // griffes
    c.strokeStyle = '#3d2414'; c.lineCap = 'round'; c.lineWidth = 5;
    // bourrelet du « genou » et griffes recourbées bien visibles
    c.strokeStyle = 'rgba(120,75,40,.35)'; c.lineWidth = 4; c.beginPath(); c.moveTo(lerp(bx, fx2, .55) - 22, (ty + fy2) / 2 + 12); c.quadraticCurveTo(lerp(bx, fx2, .55), (ty + fy2) / 2 + 20, lerp(bx, fx2, .55) + 22, (ty + fy2) / 2 + 12); c.stroke();
    c.strokeStyle = '#3d2414'; c.lineWidth = 5.5;
    for (let k = 0; k < 4; k++) {
      const gx = fx2 - 14 + k * 10;
      c.beginPath(); c.moveTo(gx, fy2 - 4); c.quadraticCurveTo(gx + 10, fy2 + 10, gx + 20, fy2 + 3); c.stroke();
    }
  };
  for (let i = 0; i < 4; i++) patte(i, true);
  for (let i = 0; i < 4; i++) if (!(i === 3 && salut > 0)) patte(i, false);

  // corps : segments + tête fusionnés
  c.save(); c.translate(0, bob - 40 + tonne * 52); if (tonne > 0) { c.translate(0, -110); c.scale(1 - tonne * .22, 1 - tonne * .16); c.translate(0, 110); }
  const formes = T.segs.map(([sx, sy, rx, ry], i) => ell(sx, sy + Math.sin(marche * 2 + i) * 2, rx, ry));
  const [hx, hy, hr, hry] = T.tete;
  const tete = ell(hx, hy, hr, hry), museau = ell(hx + 62, hy + 10, 34, 30);
  formes.push(tete, museau);
  const corps = silhouette(c, formes, T.peau, T.trait, 6);
  // volume : lumière en haut à gauche, ombre dessous, cœur rosé translucide
  ombrer(c, corps, 0, -240, 0, -10, [[0, 'rgba(255,248,232,.65)'], [.45, 'rgba(255,248,232,0)'], [.75, 'rgba(150,90,50,0)'], [1, 'rgba(150,90,50,.45)']]);
  halo(c, corps, 0, -100, 20, 260, [[0, 'rgba(240,160,140,.28)'], [1, 'rgba(240,160,140,0)']]);
  // plis entre les segments
  c.save(); c.clip(corps); c.lineCap = 'round';
  for (const px of [-108, -16, 72, 146]) {
    c.strokeStyle = 'rgba(130,80,45,.32)'; c.lineWidth = 7;
    c.beginPath(); c.moveTo(px - 8, -228); c.quadraticCurveTo(px + 14, -120, px - 4, -20); c.stroke();
    c.strokeStyle = 'rgba(255,250,235,.35)'; c.lineWidth = 3;
    c.beginPath(); c.moveTo(px - 18, -215); c.quadraticCurveTo(px + 2, -120, px - 14, -30); c.stroke();
  }
  // petites bosses de la cuticule
  const r = rng(7);
  for (let k = 0; k < 140; k++) {
    const bx = -240 + r() * 470, by = -235 + r() * 225, rr = 2 + r() * 4.5;
    rond(c, bx, by, rr, r() < .5 ? 'rgba(255,250,235,.35)' : 'rgba(140,90,50,.18)');
  }
  c.restore();
  // reflets brillants (cuticule humide)
  c.save(); c.clip(corps); c.fillStyle = 'rgba(255,255,255,.55)';
  c.beginPath(); c.ellipse(-60, -205, 70, 14, -.12, 0, 7); c.fill();
  c.beginPath(); c.ellipse(170, -160, 26, 9, -.5, 0, 7); c.fill();
  c.restore();

  if (tonne > 0) { c.save(); c.clip(corps); c.fillStyle = `rgba(150,105,60,${tonne * .55})`; c.fillRect(-400, -400, 800, 500); c.strokeStyle = `rgba(90,55,25,${tonne * .5})`; c.lineWidth = 4; for (let k = 0; k < 9; k++) { c.beginPath(); c.moveTo(-230 + k * 55, -250); c.quadraticCurveTo(-200 + k * 55, -120, -235 + k * 55, 0); c.stroke(); } c.restore(); }
  // visage
  const ex = 206, ey = -128;
  oeil(c, ex, ey, 26, { iris: '#4a2c18', ferme, rx: regard[0], ry: regard[1], trait: T.trait, paupiere: '#e7c8a0' });
  oeil(c, ex - 44, ey - 4, 21, { iris: '#4a2c18', ferme, rx: regard[0], ry: regard[1], trait: T.trait, paupiere: '#dcbb92' }); // œil lointain, partiellement caché
  // joue rosée
  c.fillStyle = 'rgba(238,140,120,.35)'; c.beginPath(); c.ellipse(200, -82, 26, 14, 0, 0, 7); c.fill();
  // bouche au bout du museau (rond typique du tardigrade) + sourire
  const mx = hx + 88, my = hy + 14;
  c.fillStyle = '#7a3a2a'; c.beginPath(); c.ellipse(mx, my, 8 + bouche * 6, 11 + bouche * 8, 0, 0, 7); c.fill();
  c.strokeStyle = T.trait; c.lineWidth = 4; c.stroke();
  c.lineCap = 'round'; c.lineWidth = 5;
  c.beginPath(); c.moveTo(mx - 52, my + 16); c.quadraticCurveTo(mx - 30, my + 16 + sourire * 18, mx - 12, my + 10); c.stroke();
  // sourcils
  c.lineWidth = 6; c.beginPath(); c.moveTo(ex - 18, ey - 42); c.quadraticCurveTo(ex + 2, ey - 50 - sourire * 4, ex + 22, ey - 40); c.stroke();
  if (casque > 0) {
    c.save(); c.globalAlpha = casque; const cx = hx + 30, cy = hy - 10;
    c.fillStyle = 'rgba(200,235,255,.18)'; c.beginPath(); c.arc(cx, cy, 150, 0, 7); c.fill();
    c.strokeStyle = 'rgba(230,245,255,.95)'; c.lineWidth = 8; c.stroke();
    c.fillStyle = 'rgba(255,255,255,.7)'; c.beginPath(); c.ellipse(cx - 70, cy - 80, 40, 18, -.7, 0, 7); c.fill();
    c.fillStyle = '#dfe6ee'; c.strokeStyle = T.trait; c.lineWidth = 6; c.beginPath(); c.roundRect(cx - 150, cy + 110, 300, 40, 16); c.fill(); c.stroke();
    c.restore();
  }
  c.restore();

  if (salut > 0) patte(3, false);
  c.restore();
}
