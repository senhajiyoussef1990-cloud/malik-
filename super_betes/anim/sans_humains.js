// Aucun humain dans les vidéos : chaque « bonhomme » des inserts devient un gorille, avec la même expression
// (yeux, bouche, bras, sueur) et un rappel de l'accessoire (perruque → couronne, chignon → nœud, lunettes).
function bonhomme(c, x, y, s, o = {}) {
  const { brasG = .3, brasD = -.3, jambes = null, yeux = 'ouverts', bouche = 'sourire', lunettes = 0, sueur = 0, cheveux = 'court' } = o;
  const g = s * .8, bras = clamp((Math.max(Math.abs(brasG), Math.abs(brasD)) - .4) / 2.2);
  gorille(c, x, y, g, { bras, ferme: yeux === 'fermes' ? 1 : 0, regard: yeux === 'ronds' ? [0, 0] : [0, .1], bouche: (bouche === 'o' || bouche === 'grand') ? 'o' : null,
    sourire: bouche === 'triste' ? -1 : .8, sueur, marche: jambes === null ? 0 : jambes / 7, ceinture: 0 });
  const hx = x, hy = y - 440 * g;
  if (cheveux === 'perruque') couronne(c, hx, hy - 100 * g, .9 * g);
  if (cheveux === 'chignon') { c.save(); c.translate(hx + 60 * g, hy - 95 * g); c.scale(g, g); plein(c, '#ff6ab0'); for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(0, 0); c.lineTo(sg * 50, -28); c.lineTo(sg * 50, 28); c.closePath(); remplir(c); } rond(c, 0, 0, 14, '#ff9ad0'); c.restore(); }
  if (lunettes) { c.save(); c.strokeStyle = BRUN; c.lineWidth = 6 * g; for (const sg of [-1, 1]) { c.beginPath(); c.arc(hx + sg * 30 * g, hy - 30 * g, 26 * g, 0, 7); c.stroke(); } c.restore(); }
}
