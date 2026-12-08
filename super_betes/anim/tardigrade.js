// Gérard, le tardigrade (« ourson d'eau ») — v2, vue de profil, tête à droite.
// Origine : au sol, sous le milieu du corps. Corps dodu en haricot (~520 unités), plis en accordéon,
// intérieur translucide (on devine l'intestin vert), museau-tube en « embout d'aspirateur », 8 pattes griffues.
// o : { marche, regard: [dx,dy], ferme, sourire, bouche: 0..1, salut: 0..1, respire, tonne: 0..1 (boule sèche), casque: 0..1 }
const TARDI = {
  peau: '#eab07a', clair: '#fbdcb0', ventre: '#f6cf9c', fonce: '#b97a48', trait: '#4a2a16', griffe: '#2b170b',
  pattes: [-200, -92, 18, 122],            // attaches des 4 paires (de l'arrière vers l'avant)
};
function tardigrade(c, x, y, s, o = {}) {
  const { marche = 0, regard = [0.5, 0], ferme = 0, sourire = 0.6, bouche = 0, salut = 0, respire = 0, tonne = 0, casque = 0 } = o;
  const T = TARDI;
  c.save(); c.translate(x, y); c.scale(s, s);
  const bob = Math.sin(marche * 2) * 4 + Math.sin(respire) * 2.5;
  // ombre au sol
  c.save(); const og = c.createRadialGradient(0, 0, 10, 0, 0, 320); og.addColorStop(0, 'rgba(20,35,10,.45)'); og.addColorStop(1, 'rgba(20,35,10,0)');
  c.fillStyle = og; c.scale(1, .15); c.beginPath(); c.arc(20, 0, 320, 0, 7); c.fill(); c.restore();

  // ---- pattes : moignons dodus, bourrelet, 4 griffes recourbées
  const patte = (i, loin) => {
    if (tonne > .9) return;
    const ph = marche + i * 1.55 + (loin ? Math.PI : 0);
    const bx = T.pattes[i] + (loin ? 24 : 0);
    const arriere = i === 0 ? -34 : 0, fx = bx + Math.sin(ph) * 22 + arriere, lift = Math.max(0, Math.cos(ph)) * 16;
    const fy = -lift, ty = -86 + bob;
    let fx2 = fx, fy2 = fy;
    if (tonne > 0) { fx2 = lerp(fx, bx * .8, tonne); fy2 = lerp(fy, ty + 20, tonne); }
    if (!loin && i === 3 && salut > 0) { fx2 = lerp(fx, bx + 80, salut); fy2 = lerp(fy, -80 + Math.sin(salut * 30) * 14 * salut, salut); }
    const mx = lerp(bx, fx2, .55), my = (ty + fy2) / 2;
    const pts = [[bx - 40, ty - 26], [bx + 40, ty - 26], [mx + 34, my], [fx2 + 30, fy2 - 16], [fx2 + 16, fy2 + 1], [fx2 - 18, fy2 + 1], [fx2 - 32, fy2 - 16], [mx - 34, my]];
    const p = lisse(pts);
    c.lineJoin = 'round'; c.lineWidth = 12; c.strokeStyle = T.trait; c.stroke(p); c.fillStyle = loin ? '#c98d5c' : T.peau; c.fill(p);
    ombrer(c, p, bx - 36, 0, bx + 36, 0, [[0, 'rgba(255,240,210,.35)'], [.55, 'rgba(0,0,0,0)'], [1, 'rgba(110,60,25,.3)']]);
    // bourrelet (anneau) au milieu de la patte
    c.strokeStyle = 'rgba(110,60,25,.45)'; c.lineWidth = 5; c.lineCap = 'round';
    c.beginPath(); c.moveTo(mx - 30, my + 4); c.quadraticCurveTo(mx, my + 16, mx + 30, my + 4); c.stroke();
    c.strokeStyle = 'rgba(255,240,210,.5)'; c.lineWidth = 3; c.beginPath(); c.moveTo(mx - 26, my - 3); c.quadraticCurveTo(mx, my + 8, mx + 26, my - 3); c.stroke();
    // griffes : 4 crochets sombres bien lisibles
    c.strokeStyle = T.griffe; c.lineWidth = 7;
    for (let k = 0; k < 4; k++) {
      const gx = fx2 - 18 + k * 12;
      c.beginPath(); c.moveTo(gx, fy2 - 6); c.quadraticCurveTo(gx + 6, fy2 + 12, gx + 22, fy2 + 6); c.stroke();
    }
  };
  for (let i = 0; i < 4; i++) patte(i, true);
  for (let i = 0; i < 4; i++) if (!(i === 3 && salut > 0)) patte(i, false);

  // ---- corps (haricot) + tête ronde + museau-tube, fusionnés en une silhouette
  c.save(); c.translate(0, bob - 40 + tonne * 52); if (tonne > 0) { c.translate(0, -110); c.scale(1 - tonne * .22, 1 - tonne * .16); c.translate(0, 110); }
  const ond = (k) => Math.sin(marche * 2 + k) * 2.5;
  const dos = lisse([[-250, -60], [-282, -138 + ond(0)], [-246, -226], [-152, -272 + ond(1)], [-40, -286], [64, -274 + ond(2)], [140, -236], [174, -164], [164, -64], [80, -24], [-40, -18], [-172, -24]]);
  const hx = 196, hy = -116, tete = ell(hx, hy, 84, 80), museau = ell(hx + 74, hy + 16, 42, 34), tube = ell(hx + 108, hy + 18, 22, 26);
  const corps = silhouette(c, [dos, tete, museau, tube], T.peau, T.trait, 7);
  // volume : lumière dessus, ventre clair, ombre dessous
  ombrer(c, corps, 0, -260, 0, -10, [[0, 'rgba(255,236,200,.75)'], [.35, 'rgba(255,236,200,0)'], [.7, 'rgba(150,80,40,0)'], [1, 'rgba(130,70,35,.5)']]);
  c.save(); c.clip(corps);
  // ventre plus clair (bande basse)
  c.fillStyle = 'rgba(255,225,185,.45)'; c.beginPath(); c.ellipse(-40, -40, 250, 46, 0, 0, 7); c.fill();
  // intérieur translucide : intestin verdâtre et cellules de réserve
  const gi = c.createRadialGradient(-50, -120, 10, -50, -120, 170); gi.addColorStop(0, 'rgba(120,150,60,.16)'); gi.addColorStop(1, 'rgba(120,150,60,0)');
  c.fillStyle = gi; c.beginPath(); c.ellipse(-50, -120, 190, 80, -.05, 0, 7); c.fill();
  const r = rng(11);
  for (let k = 0; k < 10; k++) { const bx = -230 + r() * 360, by = -190 + r() * 140, rr = 6 + r() * 7; c.fillStyle = 'rgba(255,245,215,.16)'; c.beginPath(); c.arc(bx, by, rr, 0, 7); c.fill(); c.strokeStyle = 'rgba(160,100,50,.18)'; c.lineWidth = 2; c.stroke(); }
  // plis en accordéon (sillons sombres + rebord clair), plus marqués sur le dos
  for (const px of [-178, -88, 4, 92]) {
    const g = c.createLinearGradient(0, -290, 0, -10); g.addColorStop(0, 'rgba(120,60,25,.55)'); g.addColorStop(.7, 'rgba(120,60,25,.3)'); g.addColorStop(1, 'rgba(120,60,25,0)');
    c.strokeStyle = g; c.lineWidth = 9; c.lineCap = 'round';
    c.beginPath(); c.moveTo(px - 18, -290); c.bezierCurveTo(px + 48, -200, px + 48, -80, px + 2, -10); c.stroke();
    c.strokeStyle = 'rgba(255,240,210,.5)'; c.lineWidth = 4;
    c.beginPath(); c.moveTo(px - 32, -286); c.bezierCurveTo(px + 32, -200, px + 32, -80, px - 12, -14); c.stroke();
  }
  // petites papilles sur le dos
  for (let k = 0; k < 9; k++) { const bx = -230 + k * 48; rond(c, bx, -262 + Math.abs(bx + 40) * .12 + (k % 2) * 6, 6, 'rgba(255,240,210,.5)'); }
  // reflet humide
  c.fillStyle = 'rgba(255,255,255,.55)'; c.beginPath(); c.ellipse(-80, -250, 95, 14, -.06, 0, 7); c.fill();
  c.beginPath(); c.ellipse(176, -176, 30, 10, -.55, 0, 7); c.fill();
  c.restore();
  // séparation tête / corps (pli du cou)
  c.save(); c.clip(corps); c.strokeStyle = 'rgba(110,55,22,.35)'; c.lineWidth = 7; c.beginPath(); c.moveTo(130, -200); c.quadraticCurveTo(108, -120, 132, -40); c.stroke(); c.restore();

  if (tonne > 0) { c.save(); c.clip(corps); c.fillStyle = `rgba(150,100,55,${tonne * .55})`; c.fillRect(-400, -400, 800, 500); c.strokeStyle = `rgba(90,55,25,${tonne * .5})`; c.lineWidth = 4; for (let k = 0; k < 9; k++) { c.beginPath(); c.moveTo(-250 + k * 58, -260); c.quadraticCurveTo(-220 + k * 58, -120, -255 + k * 58, 0); c.stroke(); } c.restore(); }

  // ---- visage
  const ex = 206, ey = -128;
  oeil(c, ex - 46, ey - 6, 22, { iris: '#3a2010', ferme, rx: regard[0], ry: regard[1], trait: T.trait, paupiere: '#d99d68' }); // œil lointain
  oeil(c, ex, ey, 30, { iris: '#3a2010', ferme, rx: regard[0], ry: regard[1], trait: T.trait, paupiere: '#efc08a' });
  // sourcils expressifs
  c.strokeStyle = T.trait; c.lineCap = 'round'; c.lineWidth = 7;
  c.beginPath(); c.moveTo(ex - 22, ey - 46); c.quadraticCurveTo(ex + 2, ey - 56 - sourire * 5, ex + 26, ey - 44); c.stroke();
  c.lineWidth = 5; c.beginPath(); c.moveTo(ex - 64, ey - 44); c.quadraticCurveTo(ex - 50, ey - 50, ex - 34, ey - 46); c.stroke();
  // joue
  c.fillStyle = 'rgba(235,110,90,.38)'; c.beginPath(); c.ellipse(ex - 4, ey + 46, 28, 15, 0, 0, 7); c.fill();
  // museau-tube : anneau buccal plissé (l'« embout d'aspirateur »)
  const mx = hx + 116, my = hy + 18, ouv = 1 + bouche * .7;
  c.fillStyle = '#f7c99a'; c.strokeStyle = T.trait; c.lineWidth = 5; c.beginPath(); c.ellipse(mx, my, 15 * ouv, 21 * ouv, 0, 0, 7); c.fill(); c.stroke();
  c.fillStyle = '#6a2a1e'; c.beginPath(); c.ellipse(mx + 2, my, 7 * ouv + bouche * 3, 11 * ouv + bouche * 5, 0, 0, 7); c.fill();
  c.strokeStyle = 'rgba(110,55,22,.55)'; c.lineWidth = 3;
  for (let k = 0; k < 8; k++) { const a = k / 8 * 6.283; c.beginPath(); c.moveTo(mx + Math.cos(a) * 9 * ouv, my + Math.sin(a) * 13 * ouv); c.lineTo(mx + Math.cos(a) * 15 * ouv, my + Math.sin(a) * 21 * ouv); c.stroke(); }
  // sourire (sous le museau)
  c.strokeStyle = T.trait; c.lineWidth = 6; c.beginPath(); c.moveTo(mx - 64, my + 30); c.quadraticCurveTo(mx - 40, my + 32 + sourire * 22, mx - 16, my + 22); c.stroke();
  if (casque > 0) {
    c.save(); c.globalAlpha = casque; const cx = hx + 30, cy = hy - 10;
    c.fillStyle = 'rgba(200,235,255,.18)'; c.beginPath(); c.arc(cx, cy, 160, 0, 7); c.fill();
    c.strokeStyle = 'rgba(230,245,255,.95)'; c.lineWidth = 8; c.stroke();
    c.fillStyle = 'rgba(255,255,255,.7)'; c.beginPath(); c.ellipse(cx - 74, cy - 86, 42, 18, -.7, 0, 7); c.fill();
    c.fillStyle = '#dfe6ee'; c.strokeStyle = T.trait; c.lineWidth = 6; c.beginPath(); c.roundRect(cx - 160, cy + 118, 320, 40, 16); c.fill(); c.stroke();
    c.restore();
  }
  c.restore();

  if (salut > 0) patte(3, false);
  c.restore();
}
