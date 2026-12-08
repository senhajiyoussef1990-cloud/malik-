function bulleCavitation(c, x, y, k) {
  // k 0..1 : la bulle grossit (0..0.6) puis s'effondre en éclair (0.6..1)
  if (k <= 0 || k >= 1) return; const r = k < .6 ? 140 * Math.sin(k / .6 * Math.PI / 2) : 140 * (1 - (k - .6) / .25);
  if (r > 2) { const g = c.createRadialGradient(x - r * .3, y - r * .3, 2, x, y, r); g.addColorStop(0, 'rgba(255,255,255,.9)'); g.addColorStop(.4, 'rgba(200,240,255,.35)'); g.addColorStop(1, 'rgba(160,220,255,.2)'); c.fillStyle = g; c.strokeStyle = 'rgba(255,255,255,.8)'; c.lineWidth = 4; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.stroke(); }
  if (k > .8) { const e = (k - .8) / .2; c.save(); c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(x, y, 0, x, y, 260 * e + 20); g.addColorStop(0, `rgba(255,255,220,${1 - e})`); g.addColorStop(1, 'rgba(255,255,200,0)'); c.fillStyle = g; c.fillRect(x - 300, y - 300, 600, 600); c.strokeStyle = `rgba(255,255,255,${1 - e})`; c.lineWidth = 6; c.beginPath(); c.arc(x, y, 300 * e, 0, 7); c.stroke(); c.restore(); }
}function frame(c) {
  sceneRecif(c, 3, { x: 0, y: 60, z: 1.08 }, (c) => {
    crevetteMante(c, 1000, SSOL + 30, 1.2, { frappe: 1, gants: 1, t: 1, sourire: 1, regard: [.5, -.05] });
    crabe(c, 1720, SSOL + 20, .95, { casse: 1, t: .4 });
    c.save(); c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(1630, SSOL - 110, 0, 1630, SSOL - 110, 220); g.addColorStop(0, 'rgba(255,255,220,.95)'); g.addColorStop(1, 'rgba(255,255,200,0)'); c.fillStyle = g; c.fillRect(0, 0, 3000, 2000); c.restore();
    bulleCavitation(c, 1790, SSOL - 110, .55);
  });
  { const g = c.createLinearGradient(0, 0, 1100, 0); g.addColorStop(0, 'rgba(0,10,30,.65)'); g.addColorStop(.6, 'rgba(0,10,30,.35)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); }
  titre(c, 'LE POING', 470, 230, 160, { couleur: CREME, contour: BRUN });
  titre(c, '80 KM/H', 470, 410, 200, { couleur: JAUNE, contour: BRUN });
  titre(c, '(sous l\'eau !)', 470, 545, 66, { couleur: '#fff', contour: BRUN, poids: 800 });
  c.save(); c.translate(470, 770); c.rotate(-.1); c.strokeStyle = ROUGE; c.lineWidth = 14; c.strokeRect(-320, -80, 640, 160); titre(c, 'N°1 MONDIAL', 0, 0, 92, { couleur: ROUGE, contour: '#fff' }); c.restore();
  c.save(); c.translate(1700, 130); c.rotate(.08); c.fillStyle = ROUGE; c.strokeStyle = BRUN; c.lineWidth = 8; c.beginPath(); c.roundRect(-190, -50, 380, 100, 50); c.fill(); c.stroke(); titre(c, 'SUPER-BÊTES', 0, 2, 50, { couleur: '#fff', contour: '#8a1010', ombre: false }); c.restore();
  titre(c, 'POW !', 1620, 330, 150, { couleur: JAUNE, contour: BRUN });
}
