// Photo de profil (1080×1080, lisible en rond) : Gérard le tardigrade en super-héros.
// TAILLE=1080x1080 node anim/apercu_dessin.js <scripts> reseaux/profil.js reseaux/photo_profil.png
function rayons(c, cx, cy, n, r, c1, c2, rot = 0) {
  c.fillStyle = c1; c.fillRect(0, 0, c.canvas.width, c.canvas.height); c.fillStyle = c2;
  for (let i = 0; i < n; i++) { const a = rot + i * 2 * Math.PI / n; c.beginPath(); c.moveTo(cx, cy); c.arc(cx, cy, r, a, a + Math.PI / n); c.closePath(); c.fill(); }
}
function cape(c, x, y, s) {
  // attachée au cou (x, y), elle flotte vers l'arrière et vers le haut, par-dessus le dos
  c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = '#e0302a'; c.strokeStyle = BRUN; c.lineWidth = 9; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(-120, -40, -260, -150, -420, -150);
  c.quadraticCurveTo(-400, -100, -440, -60); c.quadraticCurveTo(-380, -50, -400, 0); c.quadraticCurveTo(-330, -10, -330, 50);
  c.bezierCurveTo(-220, 50, -100, 60, 0, 40); c.closePath(); c.fill(); c.stroke();
  c.strokeStyle = 'rgba(120,10,10,.45)'; c.lineWidth = 7; c.beginPath(); c.moveTo(-60, 0); c.quadraticCurveTo(-200, -40, -330, -90); c.moveTo(-80, 30); c.quadraticCurveTo(-200, 20, -310, 10); c.stroke();
  // fermoir doré
  c.fillStyle = JAUNE; c.lineWidth = 7; c.strokeStyle = BRUN; c.beginPath(); c.arc(0, 20, 26, 0, 7); c.fill(); c.stroke(); c.restore();
}
function frame(c) {
  const g = c.createRadialGradient(540, 470, 60, 540, 540, 760); g.addColorStop(0, '#ffe07a'); g.addColorStop(1, '#f39a2a');
  rayons(c, 540, 470, 22, 1200, '#f6a83a', 'rgba(255,230,140,.55)', .1); c.globalAlpha = .55; c.fillStyle = g; c.fillRect(0, 0, 1080, 1080); c.globalAlpha = 1;
  // ombre au sol
  c.save(); c.translate(20, -45);
  c.fillStyle = 'rgba(120,50,0,.25)'; c.beginPath(); c.ellipse(540, 775, 330, 38, 0, 0, 7); c.fill();
  tardigrade(c, 500, 770, 1.1, { regard: [.1, .1], sourire: 1.4, bouche: .45 });
  cape(c, 655, 475, 1); c.restore();
  // bandeau du nom, dans le cercle
  c.save(); c.translate(540, 880); c.rotate(-.03); c.fillStyle = ROUGE; c.strokeStyle = BRUN; c.lineWidth = 10;
  c.beginPath(); c.roundRect(-300, -56, 600, 112, 56); c.fill(); c.stroke();
  titre(c, 'SUPER-BÊTES', 0, 4, 76, { couleur: '#fff', contour: '#8a1010' }); c.restore();
}
