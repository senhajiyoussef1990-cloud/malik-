// Outils de mise en scène partagés : images clés, apparitions, cartons de prénom, étiquettes.
// interpolation entre images clés [[t, valeur], ...] (valeurs nombres ou tableaux), lissée
function cle(t, ks) {
  if (t <= ks[0][0]) return ks[0][1]; if (t >= ks[ks.length - 1][0]) return ks[ks.length - 1][1];
  for (let i = 0; i < ks.length - 1; i++) { const [t0, a] = ks[i], [t1, b] = ks[i + 1]; if (t <= t1) { const k = ease((t - t0) / (t1 - t0)); return Array.isArray(a) ? a.map((v, j) => lerp(v, b[j], k)) : lerp(a, b, k); } }
}
const fenetre = (t, a, b, f = .35) => Math.min(sstep(a, a + f, t), 1 - sstep(b - f, b, t));
function noir(c, a) { if (a > 0) { c.fillStyle = `rgba(0,0,0,${clamp(a)})`; c.fillRect(0, 0, W, H); } }
function motCle(c, t, txt, a, b, coul, sous) {
  const k = fenetre(t, a, b, .3); if (k <= 0) return;
  const e = 1 + (1 - easeOut((t - a) / .4)) * .35 + (t - a) * .02;
  c.font = '900 120px Montserrat'; const larg = c.measureText(txt).width + txt.length * 8, ajuste = Math.min(1, 1650 / larg);
  c.save(); c.shadowColor = coul; c.shadowBlur = 60;
  titre(c, txt, W / 2, H * .2, 120, { couleur: '#ffffff', contour: 'rgba(10,20,40,.9)', alpha: k, echelle: e * ajuste, espace: 8 });
  if (sous) titre(c, sous, W / 2, H * .2 + 100, 40, { couleur: coul, contour: 'rgba(10,20,40,.9)', poids: 700, alpha: k, espace: 6 });
  c.restore();
}
// carton de prénom : pastille (numéro ou icône) + PRÉNOM + espèce
function cartonPrenom(c, t, a, b, pastille, prenom, espece) {
  const k = fenetre(t, a, b, .35); if (k <= 0) return;
  const x = lerp(-800, 0, easeOut((t - a) / .5)), pop = 1 + Math.sin(clamp((t - a - .25) / .35) * Math.PI) * .12;
  c.save(); c.translate(x, 0); c.globalAlpha = k;
  c.save(); c.translate(175, 885); c.scale(pop, pop); c.rotate(-.05);
  c.fillStyle = '#ffd23f'; c.strokeStyle = '#3a1d0c'; c.lineWidth = 8; c.beginPath(); c.roundRect(-85, -85, 170, 170, 30); c.fill(); c.stroke();
  titre(c, pastille, 0, 2, 66, { couleur: '#3a1d0c', contour: '#ffd23f', ombre: false });
  c.restore();
  titre(c, prenom, 300, 858, 104, { align: 'left', couleur: '#fff6dc', contour: '#3a1d0c', echelle: pop });
  titre(c, espece, 304, 940, 36, { align: 'left', couleur: '#ffd23f', contour: '#3a1d0c', poids: 700 });
  c.restore();
}
function etiquette(c, t, a, b, txt, x, y, ang = -.06) {
  const k = fenetre(t, a, b, .3); if (k <= 0) return;
  const yy = lerp(y - 260, y, easeOut((t - a) / .5));
  c.save(); c.font = '900 46px Montserrat'; const w = c.measureText(txt).width + 90;
  c.globalAlpha = k; c.translate(x, yy); c.rotate(ang);
  c.fillStyle = '#fff6dc'; c.strokeStyle = '#3a1d0c'; c.lineWidth = 8; c.beginPath(); c.roundRect(-w / 2, -60, w, 120, 24); c.fill(); c.stroke();
  titre(c, txt, 0, 0, 46, { couleur: '#3a1d0c', contour: '#fff6dc', ombre: false });
  c.restore();
}

