// Photo de profil (1080×1080, lisible en rond) : écusson de super-héros « SB », sans animal.
// TAILLE=1080x1080 node anim/apercu_dessin.js <scripts> reseaux/profil.js reseaux/photo_profil.png
function rayons(c, cx, cy, n, r, c1, c2, rot = 0) {
  c.fillStyle = c1; c.fillRect(0, 0, c.canvas.width, c.canvas.height); c.fillStyle = c2;
  for (let i = 0; i < n; i++) { const a = rot + i * 2 * Math.PI / n; c.beginPath(); c.moveTo(cx, cy); c.arc(cx, cy, r, a, a + Math.PI / n); c.closePath(); c.fill(); }
}
function blason(c, x, y, s) {
  // écusson de super-héros
  c.save(); c.translate(x, y); c.scale(s, s); c.lineJoin = 'round';
  const forme = () => { c.beginPath(); c.moveTo(0, -300); c.bezierCurveTo(110, -230, 220, -250, 300, -270); c.bezierCurveTo(310, -40, 230, 170, 0, 320); c.bezierCurveTo(-230, 170, -310, -40, -300, -270); c.bezierCurveTo(-220, -250, -110, -230, 0, -300); c.closePath(); };
  c.save(); c.translate(14, 18); forme(); c.fillStyle = 'rgba(110,40,0,.35)'; c.fill(); c.restore();
  forme(); c.fillStyle = BRUN; c.fill();
  c.save(); c.scale(.9, .9); forme(); const g = c.createLinearGradient(0, -300, 0, 320); g.addColorStop(0, '#ff5a4a'); g.addColorStop(1, '#c0201a'); c.fillStyle = g; c.fill();
  c.lineWidth = 12; c.strokeStyle = JAUNE; c.stroke();
  // reflet
  c.globalAlpha = .18; c.fillStyle = '#fff'; c.beginPath(); c.moveTo(-250, -240); c.bezierCurveTo(-150, -230, -60, -250, 0, -285); c.lineTo(0, 0); c.bezierCurveTo(-120, -10, -220, 40, -270, 80); c.closePath(); c.fill(); c.restore();
  // monogramme
  c.save(); c.rotate(-.06); titre(c, 'SB', 0, 10, 300, { couleur: JAUNE, contour: BRUN, espace: -6 }); c.restore();
  c.restore();
}
function frame(c) {
  const g = c.createRadialGradient(540, 470, 60, 540, 540, 760); g.addColorStop(0, '#ffe07a'); g.addColorStop(1, '#f39a2a');
  rayons(c, 540, 470, 22, 1200, '#f6a83a', 'rgba(255,230,140,.55)', .1); c.globalAlpha = .55; c.fillStyle = g; c.fillRect(0, 0, 1080, 1080); c.globalAlpha = 1;
  blason(c, 540, 470, 1.1);
  c.save(); c.translate(540, 880); c.rotate(-.03); c.fillStyle = ROUGE; c.strokeStyle = BRUN; c.lineWidth = 10;
  c.beginPath(); c.roundRect(-300, -56, 600, 112, 56); c.fill(); c.stroke();
  titre(c, 'SUPER-BÊTES', 0, 4, 76, { couleur: '#fff', contour: '#8a1010' }); c.restore();
}
