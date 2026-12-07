// Bernard, le rat-taupe nu — de profil, tête à droite. Origine : au sol, sous le milieu du corps.
// o : { marche, ferme, regard, sourire, lunettes: 0..1, mache: phase de mastication }
const RAT = { peau: '#f2b8a6', clair: '#fbd6c8', fonce: '#d98f7c', trait: '#7a3a2c', dent: '#f3dc8a' };
function ratTaupe(c, x, y, s, o = {}) {
  const { marche = 0, ferme = 0, regard = [.4, 0], sourire = .5, lunettes = 0, mache = 0 } = o;
  const R = RAT, bob = Math.sin(marche * 2) * 3;
  c.save(); c.translate(x, y); c.scale(s, s);
  c.save(); const og = c.createRadialGradient(0, 0, 10, 0, 0, 300); og.addColorStop(0, 'rgba(30,15,5,.45)'); og.addColorStop(1, 'rgba(30,15,5,0)'); c.fillStyle = og; c.scale(1, .14); c.beginPath(); c.arc(0, 0, 300, 0, 7); c.fill(); c.restore();
  const contour = (p, col, w = 8) => { c.lineJoin = 'round'; c.lineWidth = w; c.strokeStyle = R.trait; c.stroke(p); c.fillStyle = col; c.fill(p); };
  const patte = (bx, loin, ph) => {
    const fx = bx + Math.sin(marche + ph) * 14, lift = Math.max(0, Math.cos(marche + ph)) * 8, col = loin ? R.fonce : R.peau;
    contour(lisse([[bx - 20, -50 + bob], [bx + 20, -50 + bob], [fx + 14, -8 - lift], [fx - 12, -8 - lift]]), col, 7);
    for (let d = 0; d < 5; d++) { const ex = fx - 14 + d * 8; c.strokeStyle = R.trait; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(fx, -8 - lift); c.lineTo(ex + 6, -lift); c.stroke(); c.strokeStyle = col; c.lineWidth = 4.5; c.stroke(); }
  };
  patte(-130, true, 1.6); patte(90, true, 4.7);
  // queue fine
  c.strokeStyle = R.trait; c.lineWidth = 15; c.lineCap = 'round'; c.beginPath(); c.moveTo(-230, -60 + bob); c.quadraticCurveTo(-300, -50, -330, -20 + Math.sin(marche) * 8); c.stroke();
  c.strokeStyle = R.peau; c.lineWidth = 8; c.stroke();
  c.save(); c.translate(0, bob);
  // corps saucisse + tête plus étroite
  const corps = lisse([[-245, -78], [-210, -142], [-100, -172], [30, -168], [120, -150], [175, -142], [235, -114], [268, -82], [272, -56], [240, -40], [150, -34], [0, -30], [-150, -32], [-238, -46]]);
  contour(corps, R.peau);
  ombrer(c, corps, 0, -170, 0, -30, [[0, 'rgba(255,240,235,.5)'], [.4, 'rgba(255,240,235,0)'], [.7, 'rgba(0,0,0,0)'], [1, 'rgba(150,70,55,.4)']]);
  c.save(); c.clip(corps);
  // plis de la peau fripée
  c.lineCap = 'round';
  // plis irréguliers : surtout au cou, aux épaules et aux hanches
  const rp = rng(3);
  for (const [cx, n, amp] of [[150, 7, 1], [80, 4, .7], [-150, 5, .9], [-30, 3, .5]]) for (let i = 0; i < n; i++) {
    const px = cx + (i - n / 2) * 16 + (rp() - .5) * 10, y0 = -150 - rp() * 15, y1 = y0 + (50 + rp() * 70) * amp;
    c.strokeStyle = 'rgba(160,80,60,.42)'; c.lineWidth = 3.5 + rp() * 2; c.beginPath(); c.moveTo(px, y0); c.quadraticCurveTo(px + 10 + rp() * 10, (y0 + y1) / 2, px - 2, y1); c.stroke();
    c.strokeStyle = 'rgba(255,235,228,.45)'; c.lineWidth = 2.5; c.beginPath(); c.moveTo(px - 6, y0 + 4); c.quadraticCurveTo(px + 4, (y0 + y1) / 2, px - 8, y1 - 2); c.stroke();
  }
  c.fillStyle = 'rgba(255,255,255,.45)'; c.beginPath(); c.ellipse(-40, -150, 110, 9, -.04, 0, 7); c.fill();
  const r = rng(9); for (let i = 0; i < 60; i++) rond(c, -230 + r() * 500, -160 + r() * 120, 1.5 + r() * 2, 'rgba(170,90,70,.25)');
  c.restore();
  // dents (incisives qui sortent toujours de la bouche)
  const dent = (x0, y0, x1, y1, w) => { const p = lisse([[x0 - w, y0], [x0 + w, y0], [x1 + w * .7, y1], [x1 - w * .5, y1 + 2]]); contour(p, R.dent, 5); c.fillStyle = 'rgba(255,255,255,.5)'; c.fillRect(Math.min(x0, x1) - w * .3, Math.min(y0, y1) + 4, 4, Math.abs(y1 - y0) - 8); };
  const m = Math.sin(mache * 8) * 4;
  dent(250, -64, 262, -14 + m, 9); dent(236, -40 + m, 246, -10 + m, 7);
  // nez rose, moustaches, joue
  c.fillStyle = '#e88c88'; c.strokeStyle = R.trait; c.lineWidth = 4; c.beginPath(); c.ellipse(272, -80, 12, 10, 0, 0, 7); c.fill(); c.stroke();
  c.strokeStyle = 'rgba(90,50,40,.6)'; c.lineWidth = 2;
  for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(250, -78 + k * 6); c.quadraticCurveTo(300, -95 + k * 14, 330, -100 + k * 22); c.stroke(); }
  c.fillStyle = 'rgba(230,110,100,.35)'; c.beginPath(); c.ellipse(200, -80, 24, 12, 0, 0, 7); c.fill();
  // bouche
  c.strokeStyle = R.trait; c.lineWidth = 5; c.beginPath(); c.moveTo(232, -54); c.quadraticCurveTo(210, -50 + sourire * 10, 190, -60); c.stroke();
  // petit œil plissé (les rats-taupes voient très mal)
  if (lunettes < 1) {
    oeil(c, 206, -118, 13, { iris: '#2a1410', ferme: Math.max(ferme, .35), rx: regard[0], ry: regard[1], trait: R.trait, paupiere: R.peau, ratio: 1 });
    c.strokeStyle = R.trait; c.lineWidth = 4; c.beginPath(); c.moveTo(188, -136); c.quadraticCurveTo(206, -142, 222, -134); c.stroke();
  }
  if (lunettes > 0) {
    c.save(); c.globalAlpha = lunettes; const yy = lerp(-260, -122, easeOut(lunettes));
    const verre = new Path2D(); verre.roundRect(172, yy - 22, 70, 42, 14);
    c.fillStyle = '#111'; c.fill(verre); c.strokeStyle = '#000'; c.lineWidth = 5; c.stroke(verre);
    c.fillStyle = 'rgba(255,255,255,.35)'; c.beginPath(); c.moveTo(182, yy - 14); c.lineTo(200, yy - 14); c.lineTo(186, yy + 10); c.closePath(); c.fill();
    c.strokeStyle = '#111'; c.lineWidth = 7; c.beginPath(); c.moveTo(172, yy - 8); c.lineTo(110, yy - 16); c.stroke();
    c.restore();
  }
  c.restore();
  patte(-100, false, 0); patte(120, false, 3.1);
  c.restore();
}
