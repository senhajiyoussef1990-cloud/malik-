// Aucun humain dans les vidéos : chaque « bonhomme » devient un animal habillé (o.animal), choisi selon le rôle.
// Même corps, mêmes poses et expressions que le bonhomme d'origine ; seules la tête, les mains et les pieds changent.
const ANIMAUX = {
  chat:    { poil: '#f0a050', clair: '#fff1dc', oreilles: 'pointues', museau: 'chat' },
  chien:   { poil: '#c8955a', clair: '#f5e3c8', oreilles: 'tombantes', museau: 'chien', oreilleCol: '#7a5030' },
  ours:    { poil: '#8a5a32', clair: '#d8b088', oreilles: 'rondes', museau: 'chien' },
  lapin:   { poil: '#e8e2dc', clair: '#ffffff', oreilles: 'longues', museau: 'chat', interieur: '#ffb6c8' },
  cochon:  { poil: '#ffb3c0', clair: '#ff98aa', oreilles: 'pointues', museau: 'cochon', interieur: '#ff8aa0' },
  renard:  { poil: '#e8762a', clair: '#fff4e8', oreilles: 'pointues', museau: 'chien', interieur: '#3a2418' },
  panda:   { poil: '#ffffff', clair: '#ffffff', oreilles: 'rondes', museau: 'chien', oreilleCol: '#222', masque: '#222' },
  souris:  { poil: '#a8a8b4', clair: '#e8e8ee', oreilles: 'souris', museau: 'chat', interieur: '#ffb6c8' },
  lion:    { poil: '#f0b848', clair: '#fff0c8', oreilles: 'rondes', museau: 'chat', criniere: '#b8661e' },
  hibou:   { poil: '#9a7048', clair: '#f2e4c8', oreilles: 'plumes', museau: 'bec', grandsYeux: 1 },
  tortue:  { poil: '#8ac060', clair: '#cfe8a0', oreilles: 'aucune', museau: 'court' },
  loutre:  { poil: '#7a5236', clair: '#d8b896', oreilles: 'petites', museau: 'chien' },
  sanglier: { poil: '#6a4a32', clair: '#a8886a', oreilles: 'pointues', museau: 'cochon', interieur: '#3a2418' },
  raton:   { poil: '#9a9aa2', clair: '#e8e8ee', oreilles: 'pointues', museau: 'chien', interieur: '#3a3a40', masque: '#2a2a30' },
};
function teteAnimale(c, a, yeux, bouche, lunettes, cheveux, sueur) {
  const A = ANIMAUX[a] || ANIMAUX.chien, P = A.poil;
  if (A.criniere) { plein(c, A.criniere); c.beginPath(); for (let i = 0; i < 16; i++) { const g = i / 16 * 6.283, r = i % 2 ? 112 : 128; c.lineTo(Math.cos(g) * r, Math.sin(g) * r + 6); } c.closePath(); remplir(c); }
  const oreille = (sx) => {
    c.save(); c.scale(sx, 1); plein(c, A.oreilleCol || P);
    if (A.oreilles === 'pointues') { c.beginPath(); c.moveTo(30, -64); c.lineTo(70, -120); c.lineTo(78, -30); c.closePath(); remplir(c); if (A.interieur) { c.fillStyle = A.interieur; c.beginPath(); c.moveTo(44, -62); c.lineTo(68, -98); c.lineTo(70, -46); c.closePath(); c.fill(); } }
    else if (A.oreilles === 'rondes') { c.beginPath(); c.arc(58, -60, 30, 0, 7); remplir(c); c.fillStyle = A.oreilleCol ? '#444' : A.clair; c.beginPath(); c.arc(58, -60, 15, 0, 7); c.fill(); }
    else if (A.oreilles === 'longues') { c.save(); c.translate(32, -60); c.rotate(.22); c.beginPath(); c.ellipse(0, -70, 24, 78, 0, 0, 7); remplir(c); c.fillStyle = A.interieur; c.beginPath(); c.ellipse(0, -66, 11, 58, 0, 0, 7); c.fill(); c.restore(); }
    else if (A.oreilles === 'tombantes') { c.beginPath(); c.ellipse(80, 0, 26, 62, -.25, 0, 7); remplir(c); }
    else if (A.oreilles === 'souris') { c.beginPath(); c.arc(66, -62, 46, 0, 7); remplir(c); c.fillStyle = A.interieur; c.beginPath(); c.arc(66, -62, 28, 0, 7); c.fill(); }
    else if (A.oreilles === 'petites') { c.beginPath(); c.arc(68, -46, 16, 0, 7); remplir(c); }
    else if (A.oreilles === 'plumes') { c.beginPath(); c.moveTo(28, -70); c.lineTo(66, -116); c.lineTo(70, -54); c.closePath(); remplir(c); }
    c.restore();
  };
  if (A.oreilles !== 'tombantes') { oreille(-1); oreille(1); }
  plein(c, P); c.beginPath(); if (A.oreilles === 'aucune') c.ellipse(0, 0, 70, 78, 0, 0, 7); else c.arc(0, 0, 78, 0, 7); remplir(c);
  if (A.oreilles === 'tombantes') { oreille(-1); oreille(1); }
  if (A.museau === 'bec' || A.grandsYeux) { c.fillStyle = A.clair; c.beginPath(); c.ellipse(-30, -6, 34, 36, 0, 0, 7); c.ellipse(30, -6, 34, 36, 0, 0, 7); c.fill(); }
  if (A.masque) { c.fillStyle = A.masque; for (const sx of [-1, 1]) { c.beginPath(); c.ellipse(sx * 30, -2, 22, 28, sx * -.5, 0, 7); c.fill(); } }
  // museau
  if (A.museau === 'chat' || A.museau === 'chien') {
    const w = A.museau === 'chien' ? 44 : 36, hh = A.museau === 'chien' ? 32 : 26; plein(c, A.clair, BRUN, 5); c.beginPath(); c.ellipse(0, 36, w, hh, 0, 0, 7); remplir(c);
    plein(c, A.museau === 'chien' ? '#2a1a14' : '#ff7a90', BRUN, 4); c.beginPath(); c.ellipse(0, 20, A.museau === 'chien' ? 16 : 11, A.museau === 'chien' ? 11 : 8, 0, 0, 7); remplir(c);
    if (A.museau === 'chat') { c.strokeStyle = BRUN; c.lineWidth = 3; for (const sx of [-1, 1]) for (const dy of [-6, 6]) { c.beginPath(); c.moveTo(sx * 30, 34 + dy); c.lineTo(sx * 74, 30 + dy * 2); c.stroke(); } }
  } else if (A.museau === 'cochon') { plein(c, A.clair, BRUN, 5); c.beginPath(); c.ellipse(0, 30, 34, 24, 0, 0, 7); remplir(c); rond(c, -11, 30, 6, '#a0485a'); rond(c, 11, 30, 6, '#a0485a'); }
  else if (A.museau === 'bec') { plein(c, '#f2a020', BRUN, 5); c.beginPath(); c.moveTo(-14, 14); c.lineTo(14, 14); c.lineTo(0, 44); c.closePath(); remplir(c); }
  // yeux
  c.strokeStyle = BRUN; c.fillStyle = BRUN; c.lineWidth = 7;
  const ey = -6, er = A.grandsYeux ? 1.4 : 1;
  for (const sx of [-1, 1]) {
    if (yeux === 'fermes') { c.beginPath(); c.arc(sx * 30, ey, 12 * er, .2, Math.PI - .2); c.stroke(); }
    else if (yeux === 'ronds') { c.fillStyle = '#fff'; c.beginPath(); c.arc(sx * 30, ey - 4, 20 * er, 0, 7); c.fill(); c.stroke(); rond(c, sx * 30, ey - 2, 8 * er, BRUN); }
    else { if (A.masque || A.grandsYeux) { c.fillStyle = '#fff'; c.beginPath(); c.arc(sx * 30, ey, 15 * er, 0, 7); c.fill(); } rond(c, sx * 30, ey, 10 * er, BRUN); rond(c, sx * 30 + 3, ey - 4, 3, '#fff'); }
  }
  if (lunettes) { c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.arc(-30, ey, 25, 0, 7); c.moveTo(55, ey); c.arc(30, ey, 25, 0, 7); c.moveTo(-5, ey); c.lineTo(5, ey); c.stroke(); }
  if (A.museau !== 'bec' && A.museau !== 'cochon') { rond(c, -54, 22, 11, 'rgba(240,110,110,.35)'); rond(c, 54, 22, 11, 'rgba(240,110,110,.35)'); }
  // bouche (sous le museau)
  const by = A.museau === 'cochon' ? 56 : A.museau === 'bec' ? 54 : 44;
  c.strokeStyle = BRUN; c.lineWidth = 6; c.beginPath();
  if (bouche === 'sourire') { c.arc(0, by - 12, 18, .4, Math.PI - .4); c.stroke(); }
  else if (bouche === 'triste') { c.arc(0, by + 12, 15, Math.PI + .5, -.5); c.stroke(); }
  else if (bouche === 'o') { c.fillStyle = '#5a1a1a'; c.ellipse(0, by + 2, 10, 13, 0, 0, 7); c.fill(); c.stroke(); }
  else if (bouche === 'grand') { c.fillStyle = '#5a1a1a'; c.moveTo(-24, by - 6); c.quadraticCurveTo(0, by + 40, 24, by - 6); c.closePath(); c.fill(); c.stroke(); }
  if (cheveux === 'chignon') { c.save(); c.translate(48, -70); plein(c, '#ff6ab0'); for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(0, 0); c.lineTo(sg * 34, -20); c.lineTo(sg * 34, 20); c.closePath(); remplir(c); } rond(c, 0, 0, 10, '#ff9ad0'); c.restore(); }
  if (cheveux === 'bebe') { c.strokeStyle = BRUN; c.lineWidth = 6; c.beginPath(); c.moveTo(0, -78); c.quadraticCurveTo(24, -110, 8, -120); c.stroke(); }
  if (sueur) { plein(c, '#8fd4ff', '#1a5a8a', 5); c.beginPath(); c.moveTo(84, -40); c.quadraticCurveTo(104, -10, 84, 0); c.quadraticCurveTo(66, -10, 84, -40); remplir(c); }
}
function bonhomme(c, x, y, s, o = {}) {
  const { animal = 'chien', haut = '#3a7bd5', bas = '#2a3a5a', cheveux = 'court', brasG = .3, brasD = -.3, jambes = null, yeux = 'ouverts', bouche = 'sourire', lunettes = 0, sueur = 0, tete = 1 } = o;
  const A = ANIMAUX[animal] || ANIMAUX.chien, P = A.poil;
  c.save(); c.translate(x, y); c.scale(s, s);
  const jamb = (cote) => { const ph = jambes === null ? 0 : Math.sin(jambes + (cote > 0 ? 0 : Math.PI)) * .7; c.save(); c.translate(cote * 22, -150); c.rotate(ph); plein(c, bas, BRUN, 7); c.beginPath(); c.roundRect(-16, 0, 32, 140, 16); remplir(c); plein(c, P); c.beginPath(); c.ellipse(8, 146, 30, 16, 0, 0, 7); remplir(c); c.restore(); };
  jamb(-1); jamb(1);
  if (animal === 'renard' || animal === 'chat' || animal === 'lion' || animal === 'souris') { // queue
    c.save(); c.translate(40, -170); c.strokeStyle = BRUN; c.lineCap = 'round'; c.lineWidth = animal === 'renard' ? 46 : 22; c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(110, 10, 120, -90); c.stroke(); c.strokeStyle = animal === 'souris' ? '#ffb6c8' : P; c.lineWidth -= 12; c.stroke();
    if (animal === 'renard') rond(c, 120, -92, 16, '#fff4e8'); if (animal === 'lion') rond(c, 120, -94, 16, A.criniere); c.restore(); }
  const bras = (cote, a) => { c.save(); c.translate(cote * 52, -290); c.rotate(-cote * a); plein(c, haut); c.beginPath(); c.roundRect(-14, 0, 28, 120, 14); remplir(c); plein(c, P); c.beginPath(); c.arc(0, 126, 19, 0, 7); remplir(c); c.restore(); };
  bras(-1, brasG);
  if (animal === 'tortue') { plein(c, '#7a5a2a'); c.beginPath(); c.ellipse(0, -228, 82, 110, 0, 0, 7); remplir(c); }
  plein(c, haut); c.beginPath(); c.roundRect(-58, -320, 116, 185, 40); remplir(c);
  bras(1, brasD);
  c.save(); c.translate(0, -395); c.scale(tete, tete); teteAnimale(c, animal, yeux, bouche, lunettes, cheveux, sueur); c.restore();
  c.restore();
}
