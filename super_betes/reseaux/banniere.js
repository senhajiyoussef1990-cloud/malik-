// Bannière / photo de couverture, dessinée en coordonnées 1920×1080 puis mise à l'échelle du canevas.
// YouTube : TAILLE=2560x1440. Zone visible partout (mobile) : x 380–1540, y 381–699 ; ordinateur : toute la largeur, y 381–699.
function fit(c, t, s, max) { c.font = `900 ${s}px Montserrat`; return Math.min(s, s * max / c.measureText(t).width); }
function colline(c, y0, amp, ph, col) {
  c.fillStyle = col; c.beginPath(); c.moveTo(0, 1080); for (let x = 0; x <= 1920; x += 20) c.lineTo(x, y0 + Math.sin(x / 260 + ph) * amp + Math.sin(x / 97 + ph * 2) * amp * .25); c.lineTo(1920, 1080); c.fill();
}
function frame(c) {
  // format bandeau (3:1, X / Facebook) : seule la bande y 165–805, sans les invités du haut et du bas
  const bande = c.canvas.width / c.canvas.height > 2.5, k = c.canvas.width / 1920;
  c.scale(k, k); if (bande) c.translate(0, -165);
  const g = c.createLinearGradient(0, 0, 0, 760); g.addColorStop(0, '#3a9ad8'); g.addColorStop(.55, '#8fd0f0'); g.addColorStop(1, '#ffe9a8');
  c.fillStyle = g; c.fillRect(0, 0, 1920, 1080);
  // rayons de soleil derrière le titre
  c.save(); c.globalAlpha = .18; c.fillStyle = '#fff8d0';
  for (let i = 0; i < 24; i++) { const a = i * Math.PI / 12; c.beginPath(); c.moveTo(960, 530); c.arc(960, 530, 1400, a, a + Math.PI / 24); c.closePath(); c.fill(); }
  c.restore();
  // nuages
  c.fillStyle = 'rgba(255,255,255,.85)';
  for (const [x, y, r] of [[520, 140, 50], [1420, 110, 60], [880, 250, 36], [1780, 300, 40], [140, 330, 38]]) { for (const [dx, dy, k] of [[0, 0, 1], [r, 10, .8], [-r, 12, .75], [r * .4, -r * .5, .8]]) { c.beginPath(); c.arc(x + dx, y + dy, r * k, 0, 7); c.fill(); } }
  colline(c, 610, 24, 0, '#9cd27a'); colline(c, 650, 12, 2, '#6fb85a');
  c.fillStyle = '#5aa04a'; c.fillRect(0, 680, 1920, 400);
  if (!bande) {
  // mare (en bas à gauche, hors zone visible sur ordinateur) pour les aquatiques
  c.save(); c.beginPath(); c.ellipse(420, 960, 470, 200, 0, 0, 7); c.fillStyle = '#3f8f3a'; c.fill();
  c.beginPath(); c.ellipse(420, 965, 440, 180, 0, 0, 7); const e = c.createLinearGradient(0, 790, 0, 1080); e.addColorStop(0, '#5ab8e0'); e.addColorStop(1, '#1f6a9a'); c.fillStyle = e; c.fill(); c.clip();
  requin(c, 300, 1010, .3, {}); axolotl(c, 560, 900, .36, {}); meduse(c, 150, 930, .34, { t: 1.2 }); c.restore();
  // invités hors zone mobile (visibles sur ordinateur et TV)
  luciole(c, 1700, 215, .55, { lumiere: 1, vole: 1, t: .3 });
  oiseauPerche(c, 1120, 1000, .55, 'coucou', {});
  mante(c, 1440, 990, .5, {});
  ratTaupe(c, 1720, 950, .4, {});
  }
  // la bande des Super-Bêtes, pieds sur l'herbe, entière dans la bande y 381–699
  tardigrade(c, 120, 675, .38, { sourire: 1.3 });
  grenouille(c, 310, 676, .36, {});
  pieuvre(c, 1850, 662, .25, {});
  oiseauPerche(c, 1745, 672, .4, 'drongo', {});
  opossum(c, 1600, 676, .34, {});
  // titre (zone mobile)
  c.save(); c.translate(960, 425); c.rotate(-.015); c.fillStyle = ROUGE; c.strokeStyle = BRUN; c.lineWidth = 6;
  const p = 'DESSIN ANIMÉ · SCIENCE · HUMOUR'; c.font = '900 30px Montserrat'; const lp = c.measureText(p).width / 2 + 34;
  c.beginPath(); c.roundRect(-lp, -27, lp * 2, 54, 27); c.fill(); c.stroke(); titre(c, p, 0, 2, 30, { couleur: '#fff', contour: '#8a1010', ombre: false }); c.restore();
  c.save(); c.translate(960, 532); c.rotate(-.02); titre(c, 'SUPER-BÊTES', 0, 0, fit(c, 'SUPER-BÊTES', 150, 1000), { couleur: JAUNE, contour: BRUN }); c.restore();
  const t2 = 'Les vrais super-pouvoirs des animaux (racontés sans pitié)';
  titre(c, t2, 960, 640, fit(c, t2, 42, 1080), { couleur: '#fff', contour: BRUN, poids: 800 });
}
