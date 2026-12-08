// Inserts illustrés plein écran (style case de BD) qui montrent ce que raconte la voix off.
// insert(c, t, a, b, couleur, dessin) : entrée en zoom/rotation, fond à rayons + trame, dessin(c, d) en coordonnées écran.
function insert(c, t, a, b, couleur, dessin) {
  if (t < a || t > b) return;
  const d = t - a, kin = easeOut(clamp(d / .28)), kout = sstep(b - .22, b, t);
  c.save();
  // entrée : la case jaillit en tournant légèrement ; sortie : elle s'envole vers le haut
  c.translate(W / 2, H / 2 - kout * H * 1.1); c.rotate((1 - kin) * -.25 + kout * .15); c.scale(lerp(.3, 1, kin), lerp(.3, 1, kin)); c.translate(-W / 2, -H / 2);
  c.fillStyle = couleur; c.fillRect(-20, -20, W + 40, H + 40);
  // rayons qui tournent
  c.save(); c.translate(W / 2, H / 2); c.rotate(d * .15); c.fillStyle = 'rgba(255,255,255,.13)';
  for (let i = 0; i < 18; i++) { c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1600, i / 18 * 6.283, (i + .5) / 18 * 6.283); c.closePath(); c.fill(); }
  c.restore();
  // trame de points
  c.fillStyle = 'rgba(0,0,0,.06)'; for (let y = 0; y < H; y += 26) for (let x = (y / 26 % 2) * 13; x < W; x += 26) { c.beginPath(); c.arc(x, y, 4, 0, 7); c.fill(); }
  dessin(c, d);
  // cadre de BD
  c.strokeStyle = BRUN; c.lineWidth = 22; c.strokeRect(0, 0, W, H);
  c.restore();
}
const plein = (c, col, trait = BRUN, ep = 7) => { c.fillStyle = col; c.strokeStyle = trait; c.lineWidth = ep; c.lineJoin = 'round'; c.lineCap = 'round'; };
const remplir = (c) => { c.fill(); c.stroke(); };

// ---------- personnage humain simple ----------
// o : { peau, haut, bas, cheveux: 'court'|'chignon'|'chauve'|'perruque'|'bebe', couleurCheveux, brasG, brasD (angles, 0 = vers le bas), jambes (phase de course),
//       yeux: 'ouverts'|'fermes'|'ronds', bouche: 'sourire'|'o'|'triste'|'grand', lunettes, slip, sueur }
function bonhomme(c, x, y, s, o = {}) {
  const { peau = '#f2c7a0', haut = '#3a7bd5', bas = '#2a3a5a', cheveux = 'court', couleurCheveux = '#4a2c18', brasG = .3, brasD = -.3, jambes = null, yeux = 'ouverts', bouche = 'sourire', lunettes = 0, slip = 0, sueur = 0, tete = 1 } = o;
  c.save(); c.translate(x, y); c.scale(s, s);
  const jamb = (cote) => { const ph = jambes === null ? 0 : Math.sin(jambes + (cote > 0 ? 0 : Math.PI)) * .7; c.save(); c.translate(cote * 22, -150); c.rotate(ph); plein(c, slip ? peau : bas, BRUN, 7); c.beginPath(); c.roundRect(-16, 0, 32, 150, 16); remplir(c); plein(c, '#3a2a20'); c.beginPath(); c.ellipse(10, 150, 30, 14, 0, 0, 7); remplir(c); c.restore(); };
  jamb(-1); jamb(1);
  const bras = (cote, a) => { c.save(); c.translate(cote * 52, -290); c.rotate(-cote * a); plein(c, slip ? peau : haut); c.beginPath(); c.roundRect(-14, 0, 28, 120, 14); remplir(c); plein(c, peau); c.beginPath(); c.arc(0, 126, 18, 0, 7); remplir(c); c.restore(); };
  bras(-1, brasG);
  plein(c, slip ? peau : haut); c.beginPath(); c.roundRect(-58, -320, 116, 185, 40); remplir(c);
  if (slip) { plein(c, '#ffffff'); c.beginPath(); c.moveTo(-58, -175); c.lineTo(58, -175); c.lineTo(50, -128); c.lineTo(0, -110); c.lineTo(-50, -128); c.closePath(); remplir(c); c.fillStyle = '#e0505a'; for (let i = -2; i <= 2; i++) { c.beginPath(); c.arc(i * 20, -150, 6, 0, 7); c.fill(); } }
  bras(1, brasD);
  // tête
  c.save(); c.translate(0, -395); c.scale(tete, tete);
  plein(c, peau); c.beginPath(); c.arc(0, 0, 78, 0, 7); remplir(c);
  plein(c, couleurCheveux);
  if (cheveux === 'court') { c.beginPath(); c.arc(0, -10, 80, Math.PI * 1.05, Math.PI * 1.95); c.quadraticCurveTo(10, -40, -76, -30); c.closePath(); remplir(c); }
  if (cheveux === 'chignon') { c.beginPath(); c.arc(0, -96, 34, 0, 7); remplir(c); c.beginPath(); c.arc(0, -8, 80, Math.PI * 1.02, Math.PI * 1.98); c.quadraticCurveTo(0, -50, -78, -20); c.closePath(); remplir(c); }
  if (cheveux === 'perruque') { for (const sx of [-1, 1]) for (let i = 0; i < 4; i++) { c.beginPath(); c.arc(sx * 78, -40 + i * 42, 34, 0, 7); remplir(c); } c.beginPath(); c.arc(0, -40, 84, Math.PI, 0); remplir(c); }
  if (cheveux === 'bebe') { c.lineWidth = 6; c.beginPath(); c.moveTo(0, -78); c.quadraticCurveTo(24, -110, 8, -120); c.stroke(); }
  // yeux
  c.strokeStyle = BRUN; c.fillStyle = BRUN; c.lineWidth = 7;
  for (const sx of [-1, 1]) {
    if (yeux === 'fermes') { c.beginPath(); c.arc(sx * 28, 0, 12, .2, Math.PI - .2); c.stroke(); }
    else if (yeux === 'ronds') { c.fillStyle = '#fff'; c.beginPath(); c.arc(sx * 28, -4, 20, 0, 7); c.fill(); c.stroke(); rond(c, sx * 28, -2, 8, BRUN); }
    else rond(c, sx * 28, 0, 10, BRUN);
  }
  if (lunettes) { c.lineWidth = 5; c.beginPath(); c.arc(-28, 0, 24, 0, 7); c.moveTo(52, 0); c.arc(28, 0, 24, 0, 7); c.moveTo(-4, 0); c.lineTo(4, 0); c.stroke(); }
  rond(c, -50, 26, 12, 'rgba(240,110,110,.4)'); rond(c, 50, 26, 12, 'rgba(240,110,110,.4)');
  c.lineWidth = 7; c.beginPath();
  if (bouche === 'sourire') { c.arc(0, 26, 26, .3, Math.PI - .3); c.stroke(); }
  else if (bouche === 'triste') { c.arc(0, 56, 22, Math.PI + .4, -.4); c.stroke(); }
  else if (bouche === 'o') { c.fillStyle = '#5a1a1a'; c.ellipse(0, 40, 14, 18, 0, 0, 7); c.fill(); c.stroke(); }
  else if (bouche === 'grand') { c.fillStyle = '#5a1a1a'; c.moveTo(-34, 26); c.quadraticCurveTo(0, 90, 34, 26); c.closePath(); c.fill(); c.stroke(); }
  if (sueur) { plein(c, '#8fd4ff', '#1a5a8a', 5); c.beginPath(); c.moveTo(80, -40); c.quadraticCurveTo(100, -10, 80, 0); c.quadraticCurveTo(62, -10, 80, -40); remplir(c); }
  c.restore();
  c.restore();
}

// ---------- objets ----------
function soleil(c, x, y, r, d, lunettes = true) {
  c.save(); c.translate(x, y); c.rotate(d * .4); plein(c, '#ffb92e', BRUN, 7);
  for (let i = 0; i < 12; i++) { c.save(); c.rotate(i / 12 * 6.283); c.beginPath(); c.moveTo(r + 10, -16); c.lineTo(r + 60, 0); c.lineTo(r + 10, 16); c.closePath(); remplir(c); c.restore(); }
  c.rotate(-d * .4); plein(c, '#ffd23f'); c.beginPath(); c.arc(0, 0, r, 0, 7); remplir(c);
  if (lunettes) { plein(c, '#1a1a1a'); c.beginPath(); c.roundRect(-r * .7, -r * .3, r * .6, r * .4, 12); c.roundRect(r * .1, -r * .3, r * .6, r * .4, 12); remplir(c); c.beginPath(); c.moveTo(-r * .1, -r * .15); c.lineTo(r * .1, -r * .15); c.stroke(); }
  c.lineWidth = 7; c.beginPath(); c.arc(0, r * .2, r * .4, .3, Math.PI - .3); c.stroke();
  c.restore();
}
function palmier(c, x, y, h, d) {
  c.save(); c.translate(x, y); plein(c, '#a86a3a'); c.beginPath(); c.moveTo(-20, 0); c.quadraticCurveTo(-10, -h / 2, 20, -h); c.lineTo(40, -h); c.quadraticCurveTo(14, -h / 2, 20, 0); c.closePath(); remplir(c);
  c.translate(30, -h); plein(c, '#3fa44a');
  for (let i = 0; i < 6; i++) { c.save(); c.rotate(-2.6 + i * .95 + Math.sin(d * 2 + i) * .06); c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(80, -60, 190, 10); c.quadraticCurveTo(90, -10, 0, 0); remplir(c); c.restore(); }
  c.restore();
}
function ours(c, x, y, s, d) {
  c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#8a5a32');
  c.beginPath(); c.ellipse(0, 0, 220, 110, 0, 0, 7); remplir(c);
  c.beginPath(); c.arc(190, -40, 80, 0, 7); remplir(c);
  c.beginPath(); c.arc(160, -110, 26, 0, 7); c.arc(230, -105, 26, 0, 7); remplir(c);
  plein(c, '#c99a6a'); c.beginPath(); c.ellipse(250, -20, 36, 26, 0, 0, 7); remplir(c); rond(c, 272, -28, 9, BRUN);
  c.strokeStyle = BRUN; c.lineWidth = 6; c.beginPath(); c.arc(190, -50, 12, .2, Math.PI - .2); c.stroke();
  c.save(); c.translate(-40, -110 - Math.abs(Math.sin(d * 2)) * 6); plein(c, '#3a7bd5'); c.beginPath(); c.moveTo(150, 30); c.lineTo(250, -60); c.lineTo(260, 20); c.closePath(); remplir(c); rond(c, 250, -60, 16, '#fff'); c.restore();
  c.restore();
}
function grotte(c, x, y, w, h) { c.save(); plein(c, '#6a6a72'); c.beginPath(); c.moveTo(x - w, y); c.quadraticCurveTo(x - w, y - h * 1.4, x, y - h * 1.3); c.quadraticCurveTo(x + w, y - h * 1.4, x + w, y); c.closePath(); remplir(c); plein(c, '#1a1420'); c.beginPath(); c.moveTo(x - w * .7, y); c.quadraticCurveTo(x - w * .7, y - h, x, y - h); c.quadraticCurveTo(x + w * .7, y - h, x + w * .7, y); c.closePath(); remplir(c); c.restore(); }
function coeurGlace(c, x, y, r, gel, d) {
  const b = gel < .5 ? 1 + Math.abs(Math.sin(d * 7)) * .12 * (1 - gel * 2) : 1;
  coeurForme(c, x, y, r * b, gel > .5 ? '#9ad4f0' : '#e0283a');
  if (gel > .5) { c.save(); c.strokeStyle = '#fff'; c.lineWidth = 5; c.beginPath(); c.moveTo(x - r * .4, y - r * .2); c.lineTo(x - r * .1, y + r * .1); c.lineTo(x + r * .2, y - r * .1); c.lineTo(x + r * .4, y + r * .3); c.stroke(); for (let i = 0; i < 5; i++) etoile(c, x - r + hash(i) * r * 2, y - r * .6 + hash(i + 3) * r * 1.2, 14, '#ffffff'); c.restore(); }
}
function cellule(c, x, y, r, d) {
  c.save(); c.translate(x, y);
  for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283 + d * .1, rr = r + 70 + hash(i) * 70; c.save(); c.translate(Math.cos(a) * rr, Math.sin(a) * rr); c.rotate(a); plein(c, 'rgba(200,240,255,.9)', '#4a90b8', 5); c.beginPath(); for (let k = 0; k < 6; k++) { const q = k / 6 * 6.283; c.lineTo(Math.cos(q) * 34, Math.sin(q) * 34); } c.closePath(); remplir(c); c.restore(); }
  plein(c, '#ffd9a8', BRUN, 9); c.beginPath(); c.arc(0, 0, r, 0, 7); remplir(c);
  plein(c, '#f0a060'); c.beginPath(); c.arc(-r * .2, -r * .1, r * .28, 0, 7); remplir(c);
  for (let i = 0; i < 9; i++) sucre(c, Math.cos(i * 2.4) * r * .6, Math.sin(i * 2.4) * r * .55 + Math.sin(d * 3 + i) * 6, .9, i + d);
  c.restore();
}
function coupeGlace(c, x, y, s, d) {
  c.save(); c.translate(x, y); c.scale(s, s);
  plein(c, '#e8b46a'); c.beginPath(); c.moveTo(-110, -40); c.lineTo(110, -40); c.lineTo(0, 260); c.closePath(); remplir(c);
  c.strokeStyle = 'rgba(120,70,20,.5)'; c.lineWidth = 4; for (let i = -3; i <= 3; i++) { c.beginPath(); c.moveTo(i * 30 - 60, -40); c.lineTo(i * 30 + 40, 200); c.stroke(); }
  // boule = Sandrine en sorbet
  plein(c, '#c08a58'); c.beginPath(); c.arc(0, -110, 120, Math.PI * .9, Math.PI * 2.1); c.quadraticCurveTo(60, -20, 0, -30); c.quadraticCurveTo(-60, -20, -118, -70); remplir(c);
  plein(c, '#4b2c19'); c.beginPath(); c.ellipse(20, -120, 90, 30, 0, 0, 7); c.fill();
  oeil(c, -10, -120, 24, { iris: '#c89a2a', ferme: .45, trait: BRUN, paupiere: '#c08a58' }); oeil(c, 60, -120, 24, { iris: '#c89a2a', ferme: .45, trait: BRUN, paupiere: '#c08a58' });
  c.strokeStyle = BRUN; c.lineWidth = 7; c.beginPath(); c.arc(25, -50, 30, Math.PI + .5, -.5); c.stroke();
  plein(c, '#e0283a'); c.beginPath(); c.arc(30, -235, 22, 0, 7); remplir(c); c.beginPath(); c.moveTo(30, -255); c.quadraticCurveTo(40, -290, 60, -295); c.stroke();
  for (let i = 0; i < 6; i++) etoile(c, Math.cos(d * 2 + i) * 170, -110 + Math.sin(d * 2 + i) * 130, 14 * Math.abs(Math.sin(d * 3 + i)), '#e8f8ff');
  c.restore();
}
function facture(c, x, y, s, ang, txt = '€€€') {
  c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); plein(c, '#ffffff'); c.beginPath(); c.rect(-90, -120, 180, 240); remplir(c);
  c.strokeStyle = '#999'; c.lineWidth = 6; for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(-60, -70 + i * 30); c.lineTo(60 - (i % 2) * 40, -70 + i * 30); c.stroke(); }
  titre(c, txt, 0, 90, 44, { couleur: ROUGE, contour: '#fff', ombre: false }); c.restore();
}
function sapinNoel(c, x, y, h, d) {
  c.save(); plein(c, '#2f7a3a');
  for (let i = 0; i < 3; i++) { const w = h * (.45 - i * .1), yy = y - i * h * .28; c.beginPath(); c.moveTo(x - w, yy); c.lineTo(x, yy - h * .42); c.lineTo(x + w, yy); c.closePath(); remplir(c); }
  for (let i = 0; i < 8; i++) rond(c, x - h * .3 + hash(i) * h * .6, y - hash(i + 2) * h * .7, 14, [ROUGE, JAUNE, '#40c9ff'][i % 3]);
  etoile(c, x, y - h * .98, 40 * (1 + Math.sin(d * 5) * .1), JAUNE); c.restore();
}
function croix(c, x, y, r, k) { if (k <= 0) return; c.save(); c.translate(x, y); c.scale(easeOut(k), easeOut(k)); c.strokeStyle = ROUGE; c.lineWidth = 34; c.lineCap = 'round'; c.beginPath(); c.moveTo(-r, -r); c.lineTo(r, r); c.moveTo(r, -r); c.lineTo(-r, r); c.stroke(); c.restore(); }
function couteau(c, x, y, s, ang) { c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); plein(c, '#dfe6ee'); c.beginPath(); c.moveTo(0, 0); c.lineTo(260, -10); c.quadraticCurveTo(300, 20, 260, 40); c.lineTo(0, 40); c.closePath(); remplir(c); plein(c, '#5a3a22'); c.beginPath(); c.roundRect(-170, -4, 170, 48, 18); remplir(c); c.restore(); }
// doigt vu de côté (pointe à droite) ; etat : 0 normal, 1 coupure, 2 points de suture, 3 pansement
function doigt(c, x, y, s, etat) {
  c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#f2c7a0'); c.beginPath(); c.roundRect(-400, -70, 560, 140, 70); remplir(c);
  plein(c, '#fde6e0'); c.beginPath(); c.roundRect(60, -70, 90, 70, [30, 60, 10, 10]); remplir(c);
  c.strokeStyle = 'rgba(160,100,70,.6)'; c.lineWidth = 5; for (const xx of [-230, -60]) { c.beginPath(); c.moveTo(xx, -40); c.quadraticCurveTo(xx + 10, 0, xx, 40); c.stroke(); }
  if (etat >= 1) { c.strokeStyle = ROUGE; c.lineWidth = 10; c.beginPath(); c.moveTo(-160, -60); c.lineTo(-120, 60); c.stroke(); if (etat === 1) for (let i = 0; i < 3; i++) rond(c, -130 + i * 8, 80 + i * 30, 10, ROUGE); }
  if (etat >= 2) { c.strokeStyle = '#202020'; c.lineWidth = 6; for (let i = 0; i < 4; i++) { const yy = -45 + i * 30, xx = -152 + i * 10; c.beginPath(); c.moveTo(xx - 22, yy - 8); c.lineTo(xx + 22, yy + 8); c.stroke(); } }
  if (etat >= 3) { plein(c, '#f0c890'); c.beginPath(); c.roundRect(-210, -80, 150, 160, 18); remplir(c); c.fillStyle = 'rgba(160,110,60,.5)'; for (let i = 0; i < 6; i++) c.fillRect(-180 + (i % 3) * 36, -30 + Math.floor(i / 3) * 40, 10, 10); }
  c.restore();
}
function microscope(c, x, y, s) {
  c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#e8e8f0');
  c.beginPath(); c.roundRect(-120, -30, 240, 40, 12); remplir(c); c.beginPath(); c.moveTo(40, -30); c.quadraticCurveTo(120, -160, 40, -260); c.lineTo(10, -240); c.quadraticCurveTo(80, -150, 10, -30); c.closePath(); remplir(c);
  plein(c, '#3a7bd5'); c.save(); c.translate(-10, -220); c.rotate(-.5); c.beginPath(); c.roundRect(-30, -120, 60, 200, 14); remplir(c); c.restore(); plein(c, '#cfd6e0'); c.beginPath(); c.roundRect(-90, -110, 140, 24, 8); remplir(c);
  c.restore();
}
function seringue(c, x, y, s, ang) { c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); plein(c, 'rgba(220,240,255,.9)'); c.beginPath(); c.roundRect(-120, -34, 240, 68, 14); remplir(c); c.fillStyle = 'rgba(120,220,160,.8)'; c.fillRect(-40, -26, 150, 52); plein(c, '#cfd6e0'); c.beginPath(); c.rect(-200, -8, 80, 16); remplir(c); c.beginPath(); c.rect(-220, -40, 20, 80); remplir(c); c.beginPath(); c.moveTo(120, -6); c.lineTo(230, 0); c.lineTo(120, 6); remplir(c); c.restore(); }
function croixMedicale(c, x, y, r) { c.save(); plein(c, ROUGE); c.beginPath(); c.roundRect(x - r * .33, y - r, r * .66, r * 2, 14); c.roundRect(x - r, y - r * .33, r * 2, r * .66, 14); remplir(c); c.restore(); }
function souris(c, x, y, s, d) {
  c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#b8b8c0');
  c.strokeStyle = BRUN; c.lineWidth = 7; c.beginPath(); c.moveTo(-120, -20); c.quadraticCurveTo(-220, -60, -230, 20); c.stroke();
  c.beginPath(); c.ellipse(0, -60, 130, 80, 0, 0, 7); remplir(c); c.beginPath(); c.arc(70, -150, 50, 0, 7); remplir(c); plein(c, '#f2b0c0'); c.beginPath(); c.arc(70, -150, 28, 0, 7); c.fill();
  plein(c, '#b8b8c0'); c.beginPath(); c.moveTo(80, -110); c.quadraticCurveTo(200, -90, 170, -40); c.quadraticCurveTo(110, -20, 80, -40); remplir(c); rond(c, 172, -60, 10, '#e07080'); rond(c, 120, -84, 9, BRUN);
  c.restore();
}
function gateau(c, x, y, s, nb, d, txt) {
  c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#f6d2a0'); c.beginPath(); c.roundRect(-150, -140, 300, 140, 20); remplir(c);
  plein(c, '#ff8fb0'); c.beginPath(); c.moveTo(-150, -110); for (let i = 0; i <= 6; i++) c.quadraticCurveTo(-150 + i * 50 - 25, -70, -150 + i * 50, -110); c.lineTo(150, -140); c.lineTo(-150, -140); c.closePath(); remplir(c);
  for (let i = 0; i < nb; i++) { const xx = -100 + (nb > 1 ? i * 200 / (nb - 1) : 100); plein(c, '#40c9ff'); c.beginPath(); c.roundRect(xx - 10, -210, 20, 70, 6); remplir(c); c.fillStyle = '#ffb92e'; c.beginPath(); c.ellipse(xx + Math.sin(d * 9 + i) * 3, -228, 10, 18, 0, 0, 7); c.fill(); }
  if (txt) titre(c, txt, 0, -60, 70, { couleur: '#fff', contour: BRUN, ombre: false });
  c.restore();
}
function voiture(c, x, y, s, d, elec) {
  c.save(); c.translate(x, y); c.scale(s, s); plein(c, elec ? '#40c98a' : ROUGE);
  c.beginPath(); c.roundRect(-220, -130, 440, 100, 30); remplir(c); c.beginPath(); c.moveTo(-120, -130); c.lineTo(-70, -220); c.lineTo(90, -220); c.lineTo(150, -130); c.closePath(); remplir(c);
  plein(c, '#bfe6ff'); c.beginPath(); c.moveTo(-90, -135); c.lineTo(-55, -200); c.lineTo(10, -200); c.lineTo(10, -135); c.closePath(); remplir(c); c.beginPath(); c.moveTo(30, -135); c.lineTo(30, -200); c.lineTo(80, -200); c.lineTo(125, -135); c.closePath(); remplir(c);
  for (const xx of [-130, 130]) { c.save(); c.translate(xx, -30); c.rotate(d * 12); plein(c, '#2a2a2a'); c.beginPath(); c.arc(0, 0, 50, 0, 7); remplir(c); plein(c, '#cfd6e0'); c.beginPath(); c.arc(0, 0, 20, 0, 7); remplir(c); c.fillStyle = BRUN; c.fillRect(-4, -20, 8, 40); c.restore(); }
  if (elec) { c.strokeStyle = JAUNE; c.lineWidth = 12; c.beginPath(); c.moveTo(-10, -100); c.lineTo(-30, -60); c.lineTo(5, -60); c.lineTo(-15, -20); c.stroke(); }
  else for (let i = 0; i < 4; i++) { const q = (d * 2 + i / 4) % 1; c.globalAlpha = 1 - q; rond(c, -240 - q * 160, -50 - q * 30, 20 + q * 30, '#8a8a8a'); c.globalAlpha = 1; }
  c.restore();
}
function ampoule(c, x, y, s, on) { c.save(); c.translate(x, y); c.scale(s, s); if (on) { c.fillStyle = 'rgba(255,240,150,.5)'; c.beginPath(); c.arc(0, -40, 130, 0, 7); c.fill(); } plein(c, on ? '#fff3a0' : '#e8e8e8'); c.beginPath(); c.arc(0, -60, 70, Math.PI * .8, Math.PI * 2.2); c.lineTo(30, 30); c.lineTo(-30, 30); c.closePath(); remplir(c); plein(c, '#9aa4ae'); c.beginPath(); c.roundRect(-34, 30, 68, 50, 8); remplir(c); c.restore(); }
function tele(c, x, y, s, d) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#8a5a32'); c.beginPath(); c.roundRect(-170, -130, 340, 250, 30); remplir(c); plein(c, '#7ad0ff'); c.beginPath(); c.roundRect(-140, -100, 230, 190, 30); remplir(c); for (let i = 0; i < 40; i++) rond(c, -130 + hash(i + Math.floor(d * 12)) * 210, -90 + hash(i + 7 + Math.floor(d * 12)) * 170, 4, 'rgba(255,255,255,.7)'); c.strokeStyle = BRUN; c.lineWidth = 7; c.beginPath(); c.moveTo(-40, -130); c.lineTo(-90, -220); c.moveTo(40, -130); c.lineTo(90, -220); c.stroke(); rond(c, 125, -40, 14, '#ffd23f'); rond(c, 125, 10, 14, '#ffd23f'); c.restore(); }
function ordi(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#cfd6e0'); c.beginPath(); c.roundRect(-170, -230, 340, 220, 18); remplir(c); plein(c, '#3a7bd5'); c.beginPath(); c.roundRect(-145, -205, 290, 170, 10); remplir(c); c.strokeStyle = '#fff'; c.lineWidth = 10; for (let i = 1; i <= 3; i++) { c.beginPath(); c.arc(0, -70, i * 32, -2.4, -.75); c.stroke(); } rond(c, 0, -72, 12, '#fff'); plein(c, '#aab4c0'); c.beginPath(); c.moveTo(-200, 0); c.lineTo(200, 0); c.lineTo(230, 40); c.lineTo(-230, 40); c.closePath(); remplir(c); c.restore(); }
function couronne(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#ffd23f'); c.beginPath(); c.moveTo(-80, 0); c.lineTo(-80, -70); c.lineTo(-40, -30); c.lineTo(0, -90); c.lineTo(40, -30); c.lineTo(80, -70); c.lineTo(80, 0); c.closePath(); remplir(c); rond(c, 0, -20, 12, ROUGE); c.restore(); }
function thermometre(c, x, y, s, niv, col) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#ffffff'); c.beginPath(); c.roundRect(-40, -380, 80, 380, 40); remplir(c); c.beginPath(); c.arc(0, 30, 70, 0, 7); remplir(c); c.fillStyle = col; c.beginPath(); c.arc(0, 30, 52, 0, 7); c.fill(); c.fillRect(-20, -360 * niv, 40, 360 * niv + 40); c.strokeStyle = BRUN; c.lineWidth = 5; for (let i = 1; i < 8; i++) { c.beginPath(); c.moveTo(40, -i * 45); c.lineTo(65, -i * 45); c.stroke(); } c.restore(); }
function marmite(c, x, y, s, d) { c.save(); c.translate(x, y); c.scale(s, s); for (let i = 0; i < 5; i++) { const q = (d * .8 + i / 5) % 1; c.globalAlpha = (1 - q) * .8; rond(c, -80 + i * 40 + Math.sin(d * 3 + i) * 20, -170 - q * 250, 30 + q * 40, '#f4f4f4'); } c.globalAlpha = 1; plein(c, '#6a7480'); c.beginPath(); c.moveTo(-200, -150); c.lineTo(200, -150); c.lineTo(170, 60); c.lineTo(-170, 60); c.closePath(); remplir(c); plein(c, '#7ad0ff'); c.beginPath(); c.ellipse(0, -150, 200, 34, 0, 0, 7); remplir(c); for (let i = 0; i < 7; i++) rond(c, -150 + hash(i) * 300, -150 + Math.sin(d * 8 + i) * 10, 14, '#d8f2ff'); plein(c, '#ff7a2a', '#a03a10'); for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(-120 + i * 60, 140); c.quadraticCurveTo(-140 + i * 60, 90 - Math.abs(Math.sin(d * 9 + i)) * 40, -100 + i * 60, 140); remplir(c); } c.restore(); }
function radiation(c, x, y, r, d) { c.save(); c.translate(x, y); c.rotate(d * .8); plein(c, JAUNE); c.beginPath(); c.arc(0, 0, r, 0, 7); remplir(c); c.fillStyle = '#1a1a1a'; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, r * .85, i * 2.094 - .52, i * 2.094 + .52); c.closePath(); c.fill(); } rond(c, 0, 0, r * .2, JAUNE); rond(c, 0, 0, r * .13, '#1a1a1a'); c.restore(); }
function fusee(c, x, y, s, d) {
  c.save(); c.translate(x, y); c.scale(s, s);
  for (let i = 0; i < 6; i++) { const q = (d * 3 + i / 6) % 1; c.globalAlpha = 1 - q; rond(c, Math.sin(i * 3) * 40 * q, 220 + q * 300, 40 + q * 60, '#e8e8e8'); } c.globalAlpha = 1;
  plein(c, '#ff7a2a', '#a03a10'); c.beginPath(); c.moveTo(-50, 160); c.quadraticCurveTo(0, 300 + Math.sin(d * 30) * 30, 50, 160); remplir(c); plein(c, JAUNE, '#a07010'); c.beginPath(); c.moveTo(-28, 160); c.quadraticCurveTo(0, 240 + Math.sin(d * 25) * 20, 28, 160); remplir(c);
  plein(c, ROUGE); c.beginPath(); c.moveTo(-80, 60); c.lineTo(-150, 180); c.lineTo(-70, 160); c.closePath(); remplir(c); c.beginPath(); c.moveTo(80, 60); c.lineTo(150, 180); c.lineTo(70, 160); c.closePath(); remplir(c);
  plein(c, '#f4f4f8'); c.beginPath(); c.moveTo(0, -260); c.quadraticCurveTo(100, -140, 80, 170); c.lineTo(-80, 170); c.quadraticCurveTo(-100, -140, 0, -260); remplir(c);
  plein(c, '#7ad0ff'); c.beginPath(); c.arc(0, -60, 44, 0, 7); remplir(c); plein(c, ROUGE); c.beginPath(); c.moveTo(0, -260); c.quadraticCurveTo(50, -200, 58, -170); c.lineTo(-58, -170); c.quadraticCurveTo(-50, -200, 0, -260); remplir(c);
  c.restore();
}
function congelateur(c, x, y, s, d) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#eef6fb'); c.beginPath(); c.roundRect(-220, -440, 440, 440, 26); remplir(c); c.beginPath(); c.moveTo(-220, -300); c.lineTo(220, -300); c.stroke(); plein(c, '#9aa4ae'); c.beginPath(); c.roundRect(170, -260, 20, 120, 8); remplir(c); plein(c, '#d8f2ff', '#6ab0d8', 5); for (let i = 0; i < 7; i++) { c.beginPath(); c.moveTo(-200 + i * 60, -300); c.lineTo(-185 + i * 60, -270 - (i % 3) * 14); c.lineTo(-170 + i * 60, -300); remplir(c); } c.restore(); }
function pupitre(c, x, y, s, d) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#c8904a'); c.beginPath(); c.roundRect(-300, -60, 600, 50, 10); remplir(c); c.beginPath(); c.rect(-270, -10, 30, 200); c.rect(240, -10, 30, 200); remplir(c); c.save(); c.translate(-40, -70); c.rotate(-.08); plein(c, '#fff'); c.beginPath(); c.rect(-120, -150, 240, 150, 6); remplir(c); titre(c, 'MATHS', 0, -120, 30, { couleur: BRUN, contour: '#fff', ombre: false }); c.strokeStyle = '#999'; c.lineWidth = 5; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(-90, -80 + i * 25); c.lineTo(60, -80 + i * 25); c.stroke(); } c.restore(); c.restore(); }
function coccinelle(c, x, y, s, d) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#1a1a1a'); c.beginPath(); c.arc(70, 0, 40, 0, 7); remplir(c); plein(c, ROUGE); c.beginPath(); c.arc(0, 0, 80, 0, 7); remplir(c); c.beginPath(); c.moveTo(0, -80); c.lineTo(0, 80); c.stroke(); for (const [px, py] of [[-40, -30], [30, -40], [-35, 35], [35, 30]]) rond(c, px, py, 14, '#1a1a1a'); rond(c, 85, -12, 8, '#fff'); c.restore(); }
function lion(c, x, y, s, d) {
  c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#c8741a'); c.beginPath(); for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283, r = i % 2 ? 150 : 125; c.lineTo(Math.cos(a) * r, Math.sin(a) * r); } c.closePath(); remplir(c);
  plein(c, '#f0b04a'); c.beginPath(); c.arc(0, 0, 95, 0, 7); remplir(c); rond(c, -34, -15, 10, BRUN); rond(c, 34, -15, 10, BRUN); plein(c, '#7a3a1a'); c.beginPath(); c.moveTo(-16, 18); c.lineTo(16, 18); c.lineTo(0, 34); c.closePath(); remplir(c); c.strokeStyle = BRUN; c.lineWidth = 6; c.beginPath(); c.arc(-14, 40, 14, 0, Math.PI); c.arc(14, 40, 14, 0, Math.PI); c.stroke(); c.restore();
}
function aigle(c, x, y, s, d) {
  c.save(); c.translate(x, y); c.scale(s, s); const b = Math.sin(d * 5) * .2; plein(c, '#6a4a2a');
  for (const sx of [-1, 1]) { c.save(); c.scale(sx, 1); c.rotate(b); c.beginPath(); c.moveTo(20, 0); c.quadraticCurveTo(150, -110, 260, -40); c.lineTo(220, -20); c.lineTo(240, 10); c.lineTo(190, 10); c.lineTo(200, 40); c.quadraticCurveTo(100, 30, 20, 40); c.closePath(); remplir(c); c.restore(); }
  c.beginPath(); c.ellipse(0, 30, 50, 80, 0, 0, 7); remplir(c); plein(c, '#fff'); c.beginPath(); c.arc(0, -60, 50, 0, 7); remplir(c); plein(c, JAUNE); c.beginPath(); c.moveTo(30, -70); c.quadraticCurveTo(80, -60, 50, -30); c.lineTo(30, -45); c.closePath(); remplir(c); rond(c, 10, -70, 8, BRUN); c.restore();
}
function plongeur(c, x, y, s, d) {
  c.save(); c.translate(x, y); c.rotate(-1.3); bonhomme(c, 0, 0, s, { animal: 'loutre', haut: '#1a1a1a', bas: '#1a1a1a', jambes: d * 6, brasG: 2.8, brasD: 2.6, bouche: 'o', yeux: 'ronds', lunettes: 1 }); c.restore();
  for (let i = 0; i < 6; i++) { const q = (d * .7 + i / 6) % 1; c.globalAlpha = 1 - q; bulle(c, x + 140 + Math.sin(d * 3 + i) * 20, y - 120 - q * 400, 10 + i * 3); c.globalAlpha = 1; }
}
function porte(c, x, y, s, ferme) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#8a5a32'); c.beginPath(); c.rect(-130, -400, 260, 400); remplir(c); c.save(); c.translate(-130, 0); c.scale(lerp(.25, 1, ferme), 1); plein(c, '#b87a42'); c.beginPath(); c.rect(0, -390, 250, 390); remplir(c); rond(c, 215, -190, 14, JAUNE); c.restore(); c.restore(); }
function bouclier(c, x, y, s, d) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#40c9ff'); c.beginPath(); c.moveTo(0, -180); c.quadraticCurveTo(120, -150, 160, -140); c.quadraticCurveTo(160, 80, 0, 190); c.quadraticCurveTo(-160, 80, -160, -140); c.quadraticCurveTo(-120, -150, 0, -180); remplir(c); plein(c, '#fff'); c.beginPath(); c.moveTo(0, -120); c.lineTo(0, 120); c.moveTo(-100, -20); c.lineTo(100, -20); c.lineWidth = 30; c.strokeStyle = '#fff'; c.stroke(); for (let i = 0; i < 4; i++) etoile(c, Math.cos(d * 2 + i * 1.6) * 230, Math.sin(d * 2 + i * 1.6) * 200, 24 * Math.abs(Math.sin(d * 3 + i)), JAUNE); c.restore(); }
function canape(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#a04a6a'); c.beginPath(); c.roundRect(-320, -260, 640, 170, 40); remplir(c); c.beginPath(); c.roundRect(-340, -120, 680, 120, 30); remplir(c); c.beginPath(); c.roundRect(-380, -200, 90, 200, 30); c.roundRect(290, -200, 90, 200, 30); remplir(c); c.restore(); }
function planete(c, x, y, r, d) { c.save(); c.translate(x, y); plein(c, '#2a7ad0'); c.beginPath(); c.arc(0, 0, r, 0, 7); remplir(c); c.save(); c.beginPath(); c.arc(0, 0, r - 4, 0, 7); c.clip(); c.fillStyle = '#5ab84a'; for (let i = 0; i < 5; i++) { c.beginPath(); c.ellipse(((hash(i) * 2 - 1) * r + d * 30) % (r * 2) - r * .2, (hash(i + 4) * 2 - 1) * r * .7, r * .35, r * .2, hash(i + 1) * 3, 0, 7); c.fill(); } c.restore(); c.restore(); }
function oeilCoupe(c, x, y, r, d) { c.save(); c.translate(x, y); plein(c, '#ffffff'); c.beginPath(); c.arc(0, 0, r, 0, 7); remplir(c); for (let i = 1; i <= 8; i++) { c.strokeStyle = i % 2 ? '#c89a5a' : '#e8c890'; c.lineWidth = 10; c.beginPath(); c.arc(0, 0, r * .85 * i / 8 * Math.min(1, d / 2 + .3), 0, 7); c.stroke(); } c.restore(); }
function vagues(c, y, d, col = '#2a7ad0') { c.save(); plein(c, col); c.beginPath(); c.moveTo(-20, H + 20); for (let x = -20; x <= W + 20; x += 40) c.lineTo(x, y + Math.sin(x / 90 + d * 3) * 14); c.lineTo(W + 20, H + 20); c.closePath(); remplir(c); c.restore(); }
function sol(c, y, col = '#7ac04a') { c.save(); plein(c, col); c.beginPath(); c.rect(-20, y, W + 40, H - y + 30); remplir(c); c.restore(); }
