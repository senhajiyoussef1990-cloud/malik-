// Sandrine, la grenouille des bois — assise, de profil, tête à droite. Origine : au sol, sous le ventre.
// o : { ferme, regard, sourire, gel: 0..1 (congelée), respire, saut: 0..1 (détente des pattes) }
const GRE = { peau: '#c08a58', clair: '#e2b27e', ventre: '#f3e1bf', masque: '#4b2c19', trait: '#4a2814' };
function grenouille(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .6, gel = 0, respire = 0, saut = 0 } = o;
  const G = GRE, gorge = Math.sin(respire * 3) * 4 * (1 - gel);
  c.save(); c.translate(x, y); c.scale(s, s);
  // ombre
  c.save(); const og = c.createRadialGradient(0, 0, 10, 0, 0, 260); og.addColorStop(0, 'rgba(20,20,30,.4)'); og.addColorStop(1, 'rgba(20,20,30,0)'); c.fillStyle = og; c.scale(1, .15); c.beginPath(); c.arc(0, 0, 260, 0, 7); c.fill(); c.restore();
  const contour = (p, col, w = 9) => { c.lineJoin = 'round'; c.lineWidth = w; c.strokeStyle = G.trait; c.stroke(p); c.fillStyle = col; c.fill(p); };
  // patte arrière lointaine (pied seulement)
  contour(lisse([[-150, -6], [-60, -12], [10, -8], [40, 2], [-140, 6]]), '#9a6a40');
  // corps : profil de grenouille assise
  const corps = lisse([[238, -112], [205, -150], [140, -176], [60, -168], [-20, -176], [-90, -196], [-150, -160], [-180, -90], [-150, -22], [-40, -18], [70, -34 + gorge], [160, -60 + gorge], [222, -92]]);
  contour(ell(140, -172, 50, 46), G.peau);   // bosse de l'œil, recouverte en bas par la tête
  contour(corps, G.peau);
  ombrer(c, corps, 0, -200, 0, -10, [[0, 'rgba(255,235,200,.45)'], [.45, 'rgba(255,235,200,0)'], [.7, 'rgba(0,0,0,0)'], [1, 'rgba(60,30,10,.35)']]);
  // ventre clair
  c.save(); c.clip(corps); c.fillStyle = G.ventre; c.beginPath(); c.ellipse(70, -15 + gorge, 140, 55, -.15, 0, 7); c.fill();
  // taches sombres et grain de peau
  const r = rng(21);
  for (let i = 0; i < 9; i++) { c.fillStyle = 'rgba(90,50,25,.35)'; c.beginPath(); c.ellipse(-140 + r() * 230, -170 + r() * 90, 10 + r() * 14, 6 + r() * 8, r() * 3, 0, 7); c.fill(); }
  for (let i = 0; i < 160; i++) rond(c, -170 + r() * 370, -200 + r() * 190, 1.5 + r() * 3, r() < .5 ? 'rgba(255,240,210,.3)' : 'rgba(80,40,15,.18)');
  // masque noir qui traverse l'œil jusqu'au tympan, liseré clair de la lèvre
  const masque = lisse([[240, -114], [180, -146], [90, -150], [20, -134], [24, -96], [110, -98], [190, -102]]);
  c.fillStyle = G.masque; c.fill(masque);
  c.strokeStyle = '#f6e6c6'; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(226, -96); c.quadraticCurveTo(140, -80, 44, -88); c.stroke();
  rond(c, 52, -118, 17, '#6a4128'); c.strokeStyle = 'rgba(30,15,5,.6)'; c.lineWidth = 3; c.beginPath(); c.arc(52, -118, 17, 0, 7); c.stroke(); // tympan
  // crête dorsale claire
  c.strokeStyle = 'rgba(245,215,170,.75)'; c.lineWidth = 6; c.beginPath(); c.moveTo(110, -170); c.quadraticCurveTo(-60, -192, -160, -120); c.stroke();
  c.fillStyle = 'rgba(255,255,255,.4)'; c.beginPath(); c.ellipse(-60, -184, 70, 9, -.2, 0, 7); c.fill();
  c.restore();
  // cuisse repliée + pied posé devant (patte arrière proche)
  const det = saut * 60;
  const cuisse = ell(-95, -70 - det * .3, 100, 52, -.3);
  contour(cuisse, G.peau);
  ombrer(c, cuisse, -85, -130, -85, -14, [[0, 'rgba(255,235,200,.35)'], [.6, 'rgba(0,0,0,0)'], [1, 'rgba(60,30,10,.3)']]);
  c.save(); c.clip(cuisse); c.strokeStyle = 'rgba(80,40,15,.4)'; c.lineWidth = 7; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(-170 + k * 40, -118); c.quadraticCurveTo(-150 + k * 40, -70, -140 + k * 40, -20); c.stroke(); } c.restore();
  const tibia = lisse([[-30, -40], [-10, -24], [-120, -10], [-160, -24]]);
  contour(tibia, G.clair, 8);
  // pied palmé
  const pied = lisse([[-150, -6], [-90, -14], [-20, -14], [40, -6], [46, 4], [-148, 6]]);
  contour(pied, G.clair, 8);
  for (let d = 0; d < 4; d++) { const a = -.25 + d * .17, ex = 36 + Math.cos(a) * (46 + d * 6), ey = -2 + Math.sin(a) * 30; c.strokeStyle = G.trait; c.lineWidth = 13; c.lineCap = 'round'; c.beginPath(); c.moveTo(20, -4); c.lineTo(ex, ey); c.stroke(); c.strokeStyle = G.clair; c.lineWidth = 7; c.stroke(); rond(c, ex, ey, 7, G.clair); }
  // bras avant
  contour(lisse([[126, -84], [156, -76], [166, -8], [146, -4], [134, -40]]), G.clair, 8);
  for (let d = 0; d < 4; d++) { const fx = 140 + d * 14; c.strokeStyle = G.trait; c.lineWidth = 12; c.lineCap = 'round'; c.beginPath(); c.moveTo(154, -6); c.lineTo(fx, 2); c.stroke(); c.strokeStyle = G.clair; c.lineWidth = 6; c.stroke(); rond(c, fx, 2, 6, G.clair); }
  // œil globuleux sur le dessus de la tête (iris doré)
  oeil(c, 140, -172, 38, { iris: '#c89a2a', ferme, rx: regard[0], ry: regard[1], trait: G.trait, paupiere: G.peau, ratio: 1 });
  // bouche
  c.strokeStyle = G.trait; c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.moveTo(236, -108); c.bezierCurveTo(205, -90 + sourire * 10, 150, -84 + sourire * 12, 104, -96); c.stroke();
  rond(c, 226, -132, 3.5, G.trait);
  c.fillStyle = 'rgba(235,120,100,.35)'; c.beginPath(); c.ellipse(172, -112, 22, 10, 0, 0, 7); c.fill();
  // congélation : voile bleu glacé + cristaux + reflets
  if (gel > 0) {
    const tout = new Path2D(); tout.addPath(corps); tout.addPath(cuisse); tout.addPath(pied); tout.addPath(ell(140, -176, 48, 46));
    c.save(); c.clip(tout); c.globalAlpha = gel;
    c.fillStyle = 'rgba(175,215,250,.42)'; c.fillRect(-300, -300, 600, 320);
    const rr = rng(4); c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 3;
    for (let i = 0; i < 28; i++) { const cx = -170 + rr() * 380, cy = -200 + rr() * 200, L = 8 + rr() * 16; for (let a = 0; a < 3; a++) { const an = a * Math.PI / 3 + rr(); c.beginPath(); c.moveTo(cx - Math.cos(an) * L, cy - Math.sin(an) * L); c.lineTo(cx + Math.cos(an) * L, cy + Math.sin(an) * L); c.stroke(); } }
    c.fillStyle = 'rgba(255,255,255,.7)'; c.beginPath(); c.ellipse(-10, -170, 120, 14, -.15, 0, 7); c.fill();
    c.restore();
    c.save(); c.globalAlpha = gel; c.strokeStyle = 'rgba(225,245,255,.95)'; c.lineWidth = 5; c.stroke(corps); c.restore();
  }
  c.restore();
}
