// Personnages de l'épisode 3 « Les Costauds ». Même style : gros contour brun, dégradés doux, yeux de dessin animé.
// Tous de profil, tête à droite ; origine au sol (sous les pattes). Utilise trace/volume/bouche/ombreSol (ep2_animaux.js).

// patte articulée : liste de points [x, y] (coordonnées de l'animal), épaisseur w
function patte(c, pts, col, w = 14) {
  const p = new Path2D(); p.moveTo(...pts[0]); for (const q of pts.slice(1)) p.lineTo(...q);
  c.save(); c.lineJoin = 'round'; c.lineCap = 'round'; c.strokeStyle = T2; c.lineWidth = w + 8; c.stroke(p); c.strokeStyle = col; c.lineWidth = w; c.stroke(p); c.restore();
}
function brillant(c, x, y, rx, ry, a = -.4, al = .45) { c.save(); c.fillStyle = `rgba(255,255,255,${al})`; c.beginPath(); c.ellipse(x, y, rx, ry, a, 0, 7); c.fill(); c.restore(); }

// ---------------------------------------------------------------- GINETTE, la puce du chat
// o : { ferme, regard, sourire, accroupi 0..1 (ressort comprimé), vol 0..1 (pattes tendues), joues 0..1 (accélération) }
function puce(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, accroupi = 0, vol = 0, joues = 0 } = o;
  const brun = '#9a4a22', fonce = '#6a2e14', clair = '#c8743a';
  c.save(); c.translate(x, y); c.scale(s, s); if (vol < .5) ombreSol(c, 180);
  const bas = accroupi * 30;
  c.translate(0, bas);
  // pattes arrière (énormes), pliées quand accroupie, tendues en vol
  const ph = (k) => lerp(0, 1, k);
  for (const [dx, col] of [[-20, fonce], [0, brun]]) {
    const plie = accroupi * (1 - vol), tendu = vol;
    patte(c, [[-60 + dx, -90 - bas], [-140 + dx - plie * 20, -40 - plie * 40 - bas + tendu * 70], [lerp(-60, -200, tendu) + dx, lerp(0, 80, tendu) - bas], [lerp(-20, -230, tendu) + dx, lerp(-2, 110, tendu) - bas]], col, 20);
  }
  // pattes avant et milieu
  for (const [px, col] of [[60, fonce], [20, fonce], [80, brun], [40, brun]]) patte(c, [[px, -80 - bas], [px + 30, -40 - bas + vol * 30], [px + 20 + vol * 40, -bas + vol * 50]], col, 11);
  // corps : ovale bombé, segmenté, poils raides vers l'arrière
  const corps = lisse([[120, -150], [40, -205], [-80, -200], [-160, -140], [-170, -80], [-110, -50], [0, -55], [100, -70], [140, -110]]);
  trace(c, corps, brun); volume(c, corps, -205, -50, 'rgba(255,220,180,.45)', 'rgba(40,10,0,.35)');
  c.save(); c.clip(corps); c.strokeStyle = 'rgba(60,20,5,.45)'; c.lineWidth = 5; for (const sx of [-110, -55, 0, 55]) { c.beginPath(); c.moveTo(sx, -215); c.quadraticCurveTo(sx - 25, -130, sx - 5, -45); c.stroke(); } c.restore();
  brillant(c, -30, -170, 70, 18, -.2, .4);
  c.strokeStyle = T2; c.lineWidth = 4; c.lineCap = 'round'; for (let i = 0; i < 9; i++) { const bx = -150 + i * 30, by = -190 + Math.abs(i - 4) * 8; c.beginPath(); c.moveTo(bx, by); c.lineTo(bx - 22, by - 14); c.stroke(); }
  // tête (petit casque rond) + trompe
  const tete = lisse([[110, -150], [175, -160], [210, -120], [200, -82], [150, -70], [110, -95]]);
  trace(c, tete, clair); volume(c, tete, -160, -70);
  patte(c, [[196, -88], [212, -50], [206, -30]], fonce, 6);
  c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.moveTo(150, -152); c.quadraticCurveTo(160, -200, 190, -205); c.stroke();
  oeil(c, 165, -122, 22, { iris: '#2a1208', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: clair });
  if (joues > 0) { c.fillStyle = `rgba(255,140,120,${.5 * joues})`; c.beginPath(); c.ellipse(140 - joues * 20, -95, 26 + joues * 20, 14, 0, 0, 7); c.fill(); }
  bouche(c, 196, -96, 172, -90, sourire, 4);
  c.restore();
}

// ---------------------------------------------------------------- FABRICE, la fourmi des bois (rousse et noire)
// o : { ferme, regard, sourire, marche, porte 0..1 (graine levée), cou 0..1 (étirement du cou) }
function fourmi(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, marche = 0, porte = 0, cou = 0 } = o;
  const roux = '#b8482a', noir = '#2a1a18', fonce = '#7a2a18';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 240);
  const pas = (i) => Math.sin(marche * 8 + i * 2.1) * 16;
  // pattes lointaines
  for (const [px, i] of [[-30, 0], [20, 1], [70, 2]]) patte(c, [[px, -100], [px - 40 + pas(i), -70], [px - 70 + pas(i), 0]], '#4a2018', 8);
  // abdomen (gastre) noir brillant
  const gastre = ell(-150, -120, 110, 80, -.15); trace(c, gastre, noir); volume(c, gastre, -200, -40, 'rgba(255,255,255,.25)', 'rgba(0,0,0,.4)'); brillant(c, -180, -165, 45, 14, -.3, .35);
  // pétiole (petite écaille) + thorax roux
  trace(c, ell(-40, -110, 22, 30), fonce, 7);
  const thorax = lisse([[-20, -120], [30, -150], [100, -145], [130, -120], [100, -95], [20, -92]]); trace(c, thorax, roux); volume(c, thorax, -150, -92);
  // cou (articulation) : s'allonge quand on tire dessus
  const cx = 150 + cou * 50;
  c.save(); c.strokeStyle = T2; c.lineWidth = 34; c.lineCap = 'round'; c.beginPath(); c.moveTo(120, -125); c.lineTo(cx, -128); c.stroke(); c.strokeStyle = fonce; c.lineWidth = 22; c.stroke(); c.restore();
  // pattes proches
  for (const [px, i] of [[0, 3], [50, 4], [100, 5]]) patte(c, [[px, -100], [px + 30 + pas(i), -60], [px + 10 + pas(i) * 1.5, 0]], noir, 10);
  // tête
  c.save(); c.translate(cx - 150, 0); c.translate(230, -140); c.rotate(-porte * .25); c.translate(-230, 140);
  const tete = lisse([[160, -175], [230, -195], [290, -170], [300, -120], [260, -95], [190, -100], [155, -130]]); trace(c, tete, noir); volume(c, tete, -195, -95, 'rgba(255,255,255,.25)', 'rgba(0,0,0,.35)');
  // antennes coudées
  c.strokeStyle = T2; c.lineWidth = 7; c.lineCap = 'round'; for (const [dx, ph] of [[0, 0], [16, 1]]) { c.beginPath(); c.moveTo(250 + dx, -185); c.lineTo(300 + dx, -255 + Math.sin(marche * 5 + ph) * 6); c.lineTo(360 + dx, -235 + Math.sin(marche * 5 + ph + 1) * 8); c.stroke(); }
  // mandibules
  trace(c, lisse([[290, -120], [335, -110 - porte * 8], [338, -96], [300, -100]]), fonce, 6);
  oeil(c, 248, -150, 26, { iris: '#1a0a08', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: noir });
  bouche(c, 290, -108, 262, -104, sourire, 4);
  c.restore();
  c.restore();
}

// ---------------------------------------------------------------- BRUNO, le crocodile marin
// o : { ferme, regard, sourire, gueule 0..1, scotch 0..1, marche, eau : niveau de l'eau (y, coordonnées de l'animal) ou null }
function crocodile(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, gueule = 0, scotch = 0, marche = 0, dents = 1 } = o;
  const vert = '#6a7a3a', fonce = '#46522a', ventre = '#d8cf98';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 520);
  const pas = (i) => Math.sin(marche * 5 + i * Math.PI) * 20;
  // queue
  const queue = lisse([[-200, -150], [-420, -120], [-640, -70], [-760, -40], [-640, -40], [-420, -50], [-200, -60]]);
  trace(c, queue, vert); volume(c, queue, -150, -40);
  c.fillStyle = fonce; for (let i = 0; i < 10; i++) { const qx = -230 - i * 50, qy = -150 + i * 10; c.beginPath(); c.moveTo(qx, qy); c.lineTo(qx - 20, qy - 26 + i * 2); c.lineTo(qx - 40, qy + 2); c.fill(); }
  // pattes lointaines
  for (const [px, i] of [[-150, 0], [180, 1]]) patte(c, [[px, -80], [px - 20 + pas(i), -30], [px + 20 + pas(i), 0]], fonce, 26);
  // corps
  const corps = lisse([[260, -150], [100, -190], [-100, -195], [-240, -160], [-260, -80], [-120, -45], [100, -45], [260, -70]]);
  trace(c, corps, vert); volume(c, corps, -195, -45);
  c.save(); c.clip(corps); c.fillStyle = ventre; c.globalAlpha = .7; c.beginPath(); c.ellipse(0, -40, 280, 40, 0, 0, 7); c.fill(); c.globalAlpha = 1;
  c.fillStyle = 'rgba(40,50,20,.35)'; for (let i = 0; i < 7; i++) for (let j = 0; j < 3; j++) { c.beginPath(); c.roundRect(-220 + i * 66 + j * 20, -185 + j * 34, 44, 22, 8); c.fill(); } c.restore();
  c.fillStyle = fonce; for (let i = 0; i < 8; i++) { const bx = -210 + i * 60; c.beginPath(); c.moveTo(bx, -188); c.lineTo(bx + 18, -214); c.lineTo(bx + 36, -190); c.fill(); }
  // tête : mâchoire inférieure, puis supérieure qui s'ouvre (pivot à l'arrière de la tête)
  const pivot = [280, -110], ang = -gueule * .55;
  const bas = lisse([[250, -110], [470, -95], [640, -80], [660, -62], [470, -55], [260, -60]]);
  trace(c, bas, vert); c.save(); c.clip(bas); c.fillStyle = ventre; c.fillRect(250, -75, 420, 30); c.restore();
  if (gueule > 0) { c.fillStyle = '#c84a4a'; c.beginPath(); c.moveTo(270, -100); c.lineTo(650, -82); c.lineTo(640, -80 - gueule * 140); c.closePath(); c.fill(); }
  if (dents) { c.fillStyle = '#fffdf0'; c.strokeStyle = T2; c.lineWidth = 2; for (let i = 0; i < 10; i++) { const dx = 320 + i * 33; c.beginPath(); c.moveTo(dx, -96 + i * 1.2); c.lineTo(dx + 9, -114 + i); c.lineTo(dx + 18, -95 + i * 1.2); c.closePath(); c.fill(); c.stroke(); } }
  c.save(); c.translate(...pivot); c.rotate(ang); c.translate(-pivot[0], -pivot[1]);
  const haut = lisse([[230, -160], [330, -190], [480, -160], [650, -130], [672, -108], [640, -95], [470, -100], [260, -105]]);
  trace(c, haut, vert); volume(c, haut, -190, -95);
  if (dents) { c.fillStyle = '#fffdf0'; c.strokeStyle = T2; c.lineWidth = 2; for (let i = 0; i < 11; i++) { const dx = 300 + i * 32; c.beginPath(); c.moveTo(dx, -102 + i * .5); c.lineTo(dx + 9, -80 + i * .5); c.lineTo(dx + 18, -101 + i * .5); c.closePath(); c.fill(); c.stroke(); } }
  rond(c, 648, -128, 7, T2); // narine
  // œil sur une bosse
  trace(c, ell(360, -190, 48, 34), vert, 7);
  oeil(c, 362, -192, 26, { iris: '#c8a020', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: vert });
  if (gueule < .1 && !scotch) bouche(c, 640, -100, 300, -104, sourire * .6, 5);
  // ruban adhésif
  if (scotch > 0) { c.save(); c.globalAlpha = scotch; c.fillStyle = 'rgba(200,200,200,.85)'; c.strokeStyle = '#888'; c.lineWidth = 3; for (const dx of [520, 560]) { c.beginPath(); c.roundRect(dx, -150, 30, 110, 6); c.fill(); c.stroke(); } c.restore(); }
  c.restore();
  // pattes proches
  for (const [px, i] of [[-110, 1], [220, 0]]) patte(c, [[px, -90], [px - 30 + pas(i), -36], [px + 30 + pas(i), 0]], vert, 30);
  c.restore();
}

// ---------------------------------------------------------------- ROGER, le bousier taureau (noir brillant, deux cornes)
// o : { ferme, regard, sourire, marche, muscles 0..1 (fondu au régime : 0), pousse 0..1 }
function bousier(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, marche = 0, muscles = 1, pousse = 0 } = o;
  const noir = '#1e1c22', reflet = 'rgba(120,140,220,.45)';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 230);
  const pas = (i) => Math.sin(marche * 8 + i * 2.1) * 14;
  const m = .7 + .3 * muscles;
  for (const [px, i] of [[-80, 0], [0, 1], [90, 2]]) patte(c, [[px, -70], [px - 30 + pas(i), -50], [px - 50 + pas(i), 0]], '#2a2830', 10);
  // élytres
  const elytre = lisse([[60, -175], [-60, -190], [-160, -150], [-185, -90], [-150, -45], [-30, -40], [70, -60]]);
  trace(c, elytre, noir); volume(c, elytre, -190, -40, 'rgba(255,255,255,.2)', 'rgba(0,0,0,.4)');
  c.save(); c.clip(elytre); c.strokeStyle = 'rgba(255,255,255,.12)'; c.lineWidth = 4; for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(-170 + i * 10, -160 + i * 25); c.quadraticCurveTo(-60, -170 + i * 28, 60, -150 + i * 22); c.stroke(); } c.restore();
  brillant(c, -70, -160, 70, 16, -.15, .3); c.save(); c.globalCompositeOperation = 'screen'; c.fillStyle = reflet; c.beginPath(); c.ellipse(-40, -120, 90, 30, -.2, 0, 7); c.fill(); c.restore();
  // pronotum (bouclier)
  const prono = lisse([[50, -170], [120, -175], [165, -130], [150, -75], [70, -60], [40, -110]]); trace(c, prono, noir); volume(c, prono, -175, -60, 'rgba(255,255,255,.22)', 'rgba(0,0,0,.4)');
  // tête et cornes (deux, recourbées vers l'arrière)
  c.save(); c.translate(pousse * 20, 0);
  const tete = lisse([[150, -130], [205, -125], [232, -95], [215, -70], [160, -72]]); trace(c, tete, noir);
  for (const [dx, col] of [[-10, '#141218'], [6, noir]]) { const cor = lisse([[186 + dx, -122], [184 + dx, -170], [150 + dx, -212], [122 + dx, -214], [158 + dx, -172], [168 + dx, -122]]); trace(c, cor, col, 7); }
  oeil(c, 196, -100, 20, { iris: '#7a1a10', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: noir });
  bouche(c, 228, -84, 206, -78, sourire, 4);
  c.restore();
  // pattes proches : les pattes avant sont « musclées » (dentées, pour creuser)
  for (const [px, i] of [[-60, 3], [20, 4]]) patte(c, [[px, -70], [px + 30 + pas(i), -44], [px + 10 + pas(i) * 1.4, 0]], '#33303a', 12);
  c.save(); const av = [[120, -80], [180 + pousse * 30, -50], [220 + pousse * 40, -8]]; patte(c, av, '#33303a', 14 * m + 4);
  if (muscles > .3) { c.fillStyle = '#1e1c22'; c.strokeStyle = T2; c.lineWidth = 5; c.beginPath(); c.ellipse(152, -66, 22 * m, 15 * m, .5, 0, 7); c.fill(); c.stroke(); brillant(c, 148, -72, 9, 4, .5, .5); }
  c.restore();
  c.restore();
}

// ---------------------------------------------------------------- MIMI, l'acarien oribate (ronde, brillante, huit pattes)
// o : { ferme, regard, sourire, marche, couronne 0..1, agrippe 0..1 (griffes plantées) }
function acarien(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, marche = 0, couronne: cr = 0, agrippe = 0 } = o;
  const brun = '#7a3a1a', clair = '#b86a38';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 170);
  const pas = (i) => Math.sin(marche * 9 + i * 1.7) * 12;
  for (let i = 0; i < 4; i++) { const px = -90 + i * 50; patte(c, [[px, -70], [px - 30 + pas(i), -60], [px - 40 + pas(i) - agrippe * 10, 0]], '#5a2a14', 8); }
  const corps = ell(-10, -110, 130, 100); trace(c, corps, brun); volume(c, corps, -210, -10, 'rgba(255,220,180,.4)', 'rgba(30,5,0,.45)');
  brillant(c, -50, -170, 55, 22, -.4, .55); brillant(c, 20, -185, 12, 6, -.4, .5);
  c.strokeStyle = 'rgba(40,10,0,.35)'; c.lineWidth = 3; for (let i = 0; i < 6; i++) { const an = -2.6 + i * .35; c.beginPath(); c.moveTo(-10 + Math.cos(an) * 110, -110 + Math.sin(an) * 86); c.lineTo(-10 + Math.cos(an) * 140, -110 + Math.sin(an) * 110); c.stroke(); }
  // avant (gnathosome) arrondi
  const tete = lisse([[90, -140], [150, -130], [170, -95], [140, -65], [95, -75]]); trace(c, tete, clair); volume(c, tete, -140, -65);
  for (let i = 0; i < 4; i++) { const px = -60 + i * 50; patte(c, [[px, -60], [px + 25 + pas(i + 4), -40], [px + 40 + pas(i + 4) + agrippe * 10, 0]], brun, 9); if (agrippe > 0) { c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.moveTo(px + 40 + pas(i + 4) + agrippe * 10, 0); c.lineTo(px + 50 + agrippe * 10, 12 * agrippe); c.stroke(); } }
  oeil(c, 120, -110, 22, { iris: '#1a0800', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: clair });
  bouche(c, 166, -88, 140, -80, sourire, 4);
  c.fillStyle = 'rgba(255,120,120,.4)'; c.beginPath(); c.ellipse(130, -80, 14, 7, 0, 0, 7); c.fill();
  if (cr > 0) { c.save(); c.translate(-10, -205 - (1 - easeOut(cr)) * 60); c.globalAlpha = cr; couronne(c, 0, 0, .55); c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- ROCKY, la crevette-mante paon
// o : { ferme, regard, sourire, frappe 0..1 (massue dépliée), gants 0..1, t, ceinture 0..1 }
function crevetteMante(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .6, frappe = 0, gants = 0, t = 0, ceinture = 0 } = o;
  const vert = '#3aa05a', vertF = '#2a7a44', orange = '#f08a2a', rouge = '#e0303a', bleu = '#3a8ae0';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 300);
  // éventail de la queue (bleu et rouge)
  for (let i = 0; i < 5; i++) { c.save(); c.translate(-290, -60); c.rotate(-.9 + i * .35 + Math.sin(t * 3 + i) * .03); const p = lisse([[0, 0], [-30, -20], [-130, -14], [-130, 14], [-30, 20]]); trace(c, p, i % 2 ? bleu : rouge, 6); c.restore(); }
  // pattes nageuses et pattes marcheuses (orange)
  for (let i = 0; i < 4; i++) { const px = -180 + i * 55; patte(c, [[px, -55], [px + 10 + Math.sin(t * 8 + i) * 6, -20], [px - 5 + Math.sin(t * 8 + i) * 8, 0]], orange, 8); }
  // corps segmenté (abdomen) vert, plus fin vers la queue, bords orange
  for (let i = 0; i < 6; i++) { const sx = -270 + i * 66, hh = 60 + i * 9, seg = lisse([[sx - 6, -40], [sx + 4, -40 - hh], [sx + 72, -44 - hh - 6], [sx + 76, -40], [sx + 2, -34]]); trace(c, seg, i % 2 ? vert : vertF, 7);
    c.save(); c.clip(seg); c.fillStyle = 'rgba(240,140,40,.55)'; c.fillRect(sx + 56, -60 - hh, 20, hh + 30); c.fillStyle = 'rgba(255,240,120,.3)'; c.beginPath(); c.ellipse(sx + 34, -30 - hh, 22, 7, 0, 0, 7); c.fill(); c.restore(); }
  // carapace (céphalothorax), tachetée
  const cara = lisse([[130, -165], [230, -158], [285, -110], [255, -55], [140, -45], [120, -110]]); trace(c, cara, '#4ab06a'); volume(c, cara, -165, -45);
  c.save(); c.clip(cara); for (const [px, py, rr] of [[170, -130, 10], [210, -100, 8], [190, -70, 7], [240, -125, 6]]) rond(c, px, py, rr, 'rgba(240,120,40,.6)'); c.restore();
  // antennes et écailles antennaires
  c.strokeStyle = T2; c.lineWidth = 5; for (const [dx, ph] of [[0, 0], [10, 1]]) { c.beginPath(); c.moveTo(265 + dx, -120); c.quadraticCurveTo(360, -200 + Math.sin(t * 2 + ph) * 10, 420, -150 + Math.sin(t * 2.5 + ph) * 15); c.stroke(); }
  trace(c, ell(300, -150, 40, 14, -.5), orange, 5);
  // yeux sur pédoncules, qui bougent chacun de leur côté
  for (const [dx, ph] of [[-12, 0], [14, 2.1]]) {
    const ex = 262 + dx + Math.sin(t * 1.3 + ph) * 8, ey = -215 + Math.cos(t * 1.1 + ph) * 6;
    patte(c, [[255 + dx * .5, -150], [ex, ey + 18]], vertF, 10);
    trace(c, ell(ex, ey, 30, 24, Math.sin(t + ph) * .3), '#5ac0a0', 6);
    c.save(); c.beginPath(); c.ellipse(ex, ey, 30, 24, Math.sin(t + ph) * .3, 0, 7); c.clip(); c.fillStyle = 'rgba(240,200,60,.8)'; c.fillRect(ex - 34, ey - 4, 68, 8); c.restore();
    if (dx > 0) oeil(c, ex + 2, ey, 15, { iris: '#1a1a3a', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: '#5ac0a0' });
    else { const r2 = [regard[0] * .6 + Math.sin(t * 2) * .5, regard[1]]; oeil(c, ex + 2, ey, 15, { iris: '#1a1a3a', ferme, rx: r2[0], ry: r2[1], trait: T2, paupiere: '#5ac0a0' }); }
  }
  bouche(c, 268, -80, 240, -72, sourire, 5);
  // massues (pattes ravisseuses) : repliées sous la tête ; frappe = dépliées vers l'avant
  for (const [dx, col] of [[-14, '#c86a20'], [0, orange]]) {
    const a = lerp(0, 1, frappe), ex = lerp(220, 420, a) + dx, ey = lerp(-30, -80, a);
    patte(c, [[215 + dx, -70], [lerp(250, 320, a) + dx, lerp(-10, -70, a)], [ex, ey]], col, 18);
    if (gants > 0) { c.save(); c.translate(ex, ey); c.scale(gants, gants); trace(c, ell(0, 0, 40, 34), rouge, 7); brillant(c, -10, -12, 14, 7, -.3, .5); c.restore(); }
    else { trace(c, ell(ex, ey, 22, 18), rouge, 6); }
  }
  if (ceinture > 0) { c.save(); c.globalAlpha = ceinture; c.fillStyle = '#c8a020'; c.strokeStyle = T2; c.lineWidth = 6; c.beginPath(); c.roundRect(-60, -120, 150, 70, 10); c.fill(); c.stroke(); c.fillStyle = '#ffe070'; c.beginPath(); c.arc(15, -85, 28, 0, 7); c.fill(); c.stroke(); titre(c, '1', 15, -85, 34, { couleur: ROUGE, contour: T2, ombre: false }); c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- accessoires
function haltere(c, x, y, s, charge = 'disques', t = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  c.fillStyle = '#c8ccd4'; c.strokeStyle = T2; c.lineWidth = 6; c.beginPath(); c.roundRect(-520, -12, 1040, 24, 12); c.fill(); c.stroke();
  for (const sg of [-1, 1]) {
    if (charge === 'disques') for (let i = 0; i < 3; i++) { c.fillStyle = ['#2a2a30', '#d0303a', '#2a6ad0'][i]; c.beginPath(); c.roundRect(sg * (330 + i * 50) - 22, -120 + i * 20, 44, 240 - i * 40, 10); c.fill(); c.stroke(); }
    else for (let i = 0; i < 3; i++) { c.save(); c.translate(sg * 420, -90 + i * 90 - 90); bus(c, 0, 0, .42); c.restore(); }
  }
  c.restore();
}
function bus(c, x, y, s) {
  // autobus à impériale rouge, vu de côté, centré
  c.save(); c.translate(x, y); c.scale(s, s);
  trace(c, lisse([[-260, -110], [250, -110], [262, -90], [262, 90], [-260, 90]], true), '#d8282a', 8);
  c.fillStyle = '#ffe8a0'; for (const yy of [-80, 0]) for (let i = 0; i < 6; i++) { c.beginPath(); c.roundRect(-230 + i * 80, yy, 60, 50, 8); c.fill(); }
  c.fillStyle = '#ffd200'; c.fillRect(-260, -14, 522, 10);
  for (const wx of [-160, 170]) { rond(c, wx, 92, 34, '#1a1a1a'); rond(c, wx, 92, 14, '#9a9a9a'); }
  c.restore();
}
function bouse(c, x, y, s, t = 0, fumee = 1) {
  c.save(); c.translate(x, y); c.scale(s, s);
  for (let i = 0; i < 3; i++) { const p = lisse([[-260 + i * 40, 0], [-220 + i * 50, -70 + i * 10], [0, -120 + i * 30], [220 - i * 50, -70 + i * 10], [260 - i * 40, 0]]); trace(c, p, ['#5a3a1a', '#6a4520', '#7a5228'][i], 7); }
  brillant(c, -60, -90, 60, 12, -.1, .25);
  if (fumee > 0) for (let i = 0; i < 3; i++) { const q = (t * .4 + i / 3) % 1; c.save(); c.globalAlpha = (1 - q) * .45 * fumee; c.strokeStyle = '#e0d8c8'; c.lineWidth = 10; c.lineCap = 'round'; c.beginPath(); const bx = -60 + i * 60; c.moveTo(bx, -110 - q * 160); c.bezierCurveTo(bx + 30, -150 - q * 160, bx - 30, -190 - q * 160, bx, -230 - q * 160); c.stroke(); c.restore(); }
  c.restore();
}
function crabe(c, x, y, s, o = {}) {
  const { casse = 0, t = 0, fier = 0 } = o;
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 200);
  for (const sg of [-1, 1]) for (let i = 0; i < 3; i++) patte(c, [[sg * 60, -60], [sg * (120 + i * 20), -90 + i * 10], [sg * (150 + i * 25), 0]], '#c0503a', 9);
  for (const sg of [-1, 1]) { patte(c, [[sg * 80, -100], [sg * 130, -170]], '#c0503a', 14); trace(c, ell(sg * 150, -200, 40, 30, sg * .4), '#d0603a', 7); }
  const cara = lisse([[-130, -80], [-90, -150], [90, -150], [130, -80], [80, -40], [-80, -40]]);
  if (casse < .5) { trace(c, cara, '#d8603a'); volume(c, cara, -150, -40); }
  else { const k = casse; c.save(); for (let i = 0; i < 5; i++) { c.save(); c.translate(Math.cos(i * 1.3) * 120 * k, -k * 80 + Math.sin(i * 1.7) * 60 * k); c.rotate(i * k); c.beginPath(); c.moveTo(0, -90); c.lineTo(Math.cos(i) * 80, -60 + Math.sin(i) * 30); c.lineTo(Math.cos(i + 1) * 70, -50); c.closePath(); c.fillStyle = '#d8603a'; c.fill(); c.strokeStyle = T2; c.lineWidth = 6; c.stroke(); c.restore(); } c.restore(); }
  if (casse < .5) for (const dx of [-30, 30]) { patte(c, [[dx, -140], [dx, -180]], '#c0503a', 7); oeil(c, dx, -190, 16, { iris: '#1a1a1a', trait: T2, paupiere: '#d8603a', ferme: fier * .4 }); }
  c.restore();
}
function cadran(c, x, y, r, k, label, t = 0) {
  // jauge à aiguille ; k 0..1+ (au-delà de 1, l'aiguille tremble dans le rouge)
  c.save(); c.translate(x, y);
  trace(c, ell(0, 0, r, r), '#f4f0e8', 10);
  c.lineWidth = r * .14; c.strokeStyle = '#3ab04a'; c.beginPath(); c.arc(0, 0, r * .78, Math.PI * .8, Math.PI * 1.5); c.stroke();
  c.strokeStyle = JAUNE; c.beginPath(); c.arc(0, 0, r * .78, Math.PI * 1.5, Math.PI * 1.9); c.stroke();
  c.strokeStyle = ROUGE; c.beginPath(); c.arc(0, 0, r * .78, Math.PI * 1.9, Math.PI * 2.2); c.stroke();
  const a = Math.PI * .8 + Math.min(k, 1.05) * Math.PI * 1.4 + (k > 1 ? Math.sin(t * 40) * .06 : 0);
  c.strokeStyle = T2; c.lineWidth = 8; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(a) * r * .8, Math.sin(a) * r * .8); c.stroke(); rond(c, 0, 0, r * .1, T2);
  if (label) titre(c, label, 0, r * .55, r * .3, { couleur: BRUN, contour: '#f4f0e8', ombre: false });
  c.restore();
}
function ressort(c, x, y, s, k) {
  // ressort vertical, k = compression 0..1
  c.save(); c.translate(x, y); c.scale(s, s); const h = lerp(200, 70, k), n = 7;
  c.strokeStyle = T2; c.lineWidth = 16; c.lineJoin = 'round'; c.beginPath(); c.moveTo(0, 0); for (let i = 1; i <= n * 2; i++) c.lineTo((i % 2 ? 1 : -1) * 50, -i * h / (n * 2)); c.lineTo(0, -h); c.stroke();
  c.strokeStyle = '#c8d0e0'; c.lineWidth = 8; c.stroke(); c.restore();
}
function centrifugeuse(c, x, y, s, ang, d = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  trace(c, ell(0, 0, 330, 330), '#dfe6ee', 10); trace(c, ell(0, 0, 290, 290), '#c0ccd8', 6);
  c.rotate(ang); for (let i = 0; i < 4; i++) { c.save(); c.rotate(i * Math.PI / 2); trace(c, lisse([[-20, 0], [-20, -250], [20, -250], [20, 0]], true), '#8a96a8', 6); c.restore(); }
  c.save(); c.translate(0, -230); c.rotate(Math.PI / 2); fourmi(c, -150, 130, .55, { ferme: .6, sourire: -1, cou: Math.min(1, d * .5), regard: [0, .2] }); c.restore();
  if (d > 0) { c.globalAlpha = .4; c.strokeStyle = '#fff'; c.lineWidth = 10; for (let i = 0; i < 3; i++) { c.beginPath(); c.arc(0, 0, 160 + i * 40, -1.2 + i * .2, -.2 + i * .2); c.stroke(); } }
  c.restore(); rond(c, x, y, 30 * s, '#5a6a7a');
}
function ceintureChampion(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = '#2a2a30'; c.strokeStyle = T2; c.lineWidth = 6; c.beginPath(); c.roundRect(-260, -40, 520, 80, 20); c.fill(); c.stroke(); c.fillStyle = '#e0b020'; c.beginPath(); c.ellipse(0, 0, 110, 80, 0, 0, 7); c.fill(); c.stroke(); c.fillStyle = '#ffe070'; c.beginPath(); c.ellipse(0, 0, 80, 56, 0, 0, 7); c.fill(); titre(c, 'CHAMPION', 0, 0, 30, { couleur: ROUGE, contour: '#ffe070', ombre: false }); c.restore(); }
function rouleauScotch(c, x, y, s, ang = 0) { c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); trace(c, ell(0, 0, 80, 80), '#d8d8d0', 8); trace(c, ell(0, 0, 40, 40), '#b08a5a', 6); c.fillStyle = 'rgba(220,220,210,.8)'; c.fillRect(60, -20, 120, 40); c.restore(); }

// ---------------------------------------------------------------- GORILLE culturiste (de face, debout) : remplace tout humain
// o : { bras 0 (pendants) .. 1 (levés au-dessus de la tête), ferme, regard, sourire, bouche 'o', sueur 0..1, marche, ceinture 0/1, flechit 0..1 (biceps) }
function gorille(c, x, y, s, o = {}) {
  const { bras = 0, ferme = 0, regard = [0, .1], sourire = .5, bouche: bo = null, sueur = 0, marche = 0, ceinture = 1, flechit = 0 } = o;
  const poil = '#33323a', gris = '#5c5b66', peau = '#4a3e3c', T = T2;
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 190);
  // jambes
  for (const sg of [-1, 1]) { const ph = Math.sin(marche * 7 + (sg > 0 ? 0 : Math.PI)) * 14; c.save(); c.translate(sg * 60, -150 + Math.max(0, ph) * -.5); trace(c, lisse([[-40, 0], [40, 0], [44, 120], [70, 150], [-40, 150], [-44, 120]]), poil); trace(c, ell(sg * 14, 146, 58, 18), peau, 6); c.restore(); }
  // bras (derrière le torse quand levés)
  const brasD = (sg) => {
    const a0 = sg * lerp(.35, 2.85, bras) + (flechit ? sg * .2 : 0), sx = sg * 120, sy = -330;
    const ex = sx + Math.sin(a0) * 120, ey = sy + Math.cos(a0) * 120 * (bras > .5 ? -1 : 1) * (bras > .5 ? 1 : 1);
    const ang = lerp(lerp(sg * .35, sg * 2.95, bras), sg * 1.6, flechit), ex2 = sx + Math.sin(ang) * 120, ey2 = sy + Math.cos(ang) * 120;
    const ang2 = lerp(ang - sg * lerp(.15, -.1, bras), Math.PI * sg, flechit), hx = ex2 + Math.sin(ang2) * 110, hy = ey2 + Math.cos(ang2) * 110;
    c.lineCap = 'round'; c.strokeStyle = T; c.lineWidth = 92; c.beginPath(); c.moveTo(sx, sy); c.lineTo(ex2, ey2); c.lineTo(hx, hy); c.stroke();
    c.strokeStyle = poil; c.lineWidth = 78; c.stroke();
    if (flechit > .5) { trace(c, ell(sx + sg * 70, sy - 40, 52, 42), gris, 6); }
    trace(c, ell(hx, hy, 44, 40), peau, 7); return [hx, hy];
  };
  const mains = bras > .5 || flechit > .5 ? [brasD(-1), brasD(1)] : null;
  // torse
  trace(c, lisse([[-150, -330], [-120, -390], [120, -390], [150, -330], [130, -190], [90, -140], [-90, -140], [-130, -190]]), poil);
  for (const sg of [-1, 1]) trace(c, ell(sg * 58, -300, 62, 46, sg * .15), gris, 6);
  trace(c, ell(0, -205, 70, 55), gris, 6);
  if (ceinture) { plein(c, ROUGE); c.beginPath(); c.roundRect(-112, -175, 224, 42, 10); remplir(c); plein(c, '#ffd23f'); c.beginPath(); c.roundRect(-30, -172, 60, 36, 6); remplir(c); }
  const mainsAvant = !mains ? [brasD(-1), brasD(1)] : null;
  // tête
  c.save(); c.translate(0, -440);
  trace(c, lisse([[-80, 20], [-85, -40], [-50, -95], [0, -112], [50, -95], [85, -40], [80, 20], [40, 50], [-40, 50]]), poil);
  trace(c, lisse([[-62, -28], [62, -28], [70, 20], [40, 48], [-40, 48], [-70, 20]]), peau, 7);
  c.fillStyle = '#2a2224'; c.beginPath(); c.roundRect(-66, -52, 132, 26, 13); c.fill();
  for (const sg of [-1, 1]) oeil(c, sg * 30, -30, 17, { iris: '#5a3010', ferme, rx: regard[0], ry: regard[1], trait: T, paupiere: poil });
  c.fillStyle = '#2a2224'; for (const sg of [-1, 1]) { c.beginPath(); c.ellipse(sg * 12, 4, 9, 6, 0, 0, 7); c.fill(); }
  if (bo === 'o') { c.fillStyle = '#2a1010'; c.beginPath(); c.ellipse(0, 30, 18, 14, 0, 0, 7); c.fill(); } else bouche(c, -30, 26, 30, 26, sourire, 6);
  if (sueur > .05) { c.globalAlpha = sueur; for (const [dx, dy] of [[78, -60], [-86, -30], [70, 0]]) { c.fillStyle = '#9fdcff'; c.beginPath(); c.moveTo(dx, dy - 14); c.quadraticCurveTo(dx + 10, dy + 4, dx, dy + 8); c.quadraticCurveTo(dx - 10, dy + 4, dx, dy - 14); c.fill(); } c.globalAlpha = 1; }
  c.restore();
  c.restore();
  return mains || mainsAvant;
}

// ---------------------------------------------------------------- petits accessoires et figurants des vignettes
function chat(c, x, y, s, o = {}) {
  const { t = 0, gratte = 0, ferme = 0, couleur = '#e8a050' } = o;
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 200);
  const q = Math.sin(t * 3) * .3; c.strokeStyle = T2; c.lineWidth = 40; c.lineCap = 'round'; c.beginPath(); c.moveTo(-170, -130); c.quadraticCurveTo(-300, -200 + q * 60, -260, -330); c.stroke(); c.strokeStyle = couleur; c.lineWidth = 28; c.stroke();
  for (const px of [-120, -60, 80, 140]) trace(c, lisse([[px - 20, -80], [px + 20, -80], [px + 18, 0], [px - 22, 0]]), couleur, 6);
  trace(c, ell(0, -140, 190, 90), couleur);
  c.save(); c.fillStyle = 'rgba(160,80,20,.5)'; for (const xx of [-120, -60, 0, 60]) { c.beginPath(); c.ellipse(xx, -200, 14, 30, .2, 0, 7); c.fill(); } c.restore();
  c.save(); c.translate(190, -220); c.rotate(gratte ? Math.sin(t * 25) * .12 : 0);
  for (const sg of [-1, 1]) trace(c, lisse([[sg * 30 - 20, -60], [sg * 60, -130], [sg * 75, -50]]), couleur, 6);
  trace(c, ell(0, 0, 90, 80), couleur);
  for (const sg of [-1, 1]) oeil(c, sg * 32, -10, 18, { iris: '#6ab020', ferme, trait: T2, paupiere: couleur });
  c.fillStyle = '#e06a7a'; c.beginPath(); c.moveTo(-10, 20); c.lineTo(10, 20); c.lineTo(0, 32); c.fill();
  c.strokeStyle = T2; c.lineWidth = 3; for (const sg of [-1, 1]) for (const k of [-1, 1]) { c.beginPath(); c.moveTo(sg * 30, 30 + k * 6); c.lineTo(sg * 110, 26 + k * 16); c.stroke(); }
  c.restore();
  if (gratte) { c.save(); c.translate(80, -60); c.rotate(Math.sin(t * 30) * .6 - .8); trace(c, lisse([[-16, 0], [16, 0], [14, -110], [-14, -110]]), couleur, 6); c.restore(); }
  c.restore();
}
function chien(c, x, y, s, o = {}) {
  const { t = 0, ferme = 0 } = o, col = '#b07a4a';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 210);
  c.strokeStyle = T2; c.lineWidth = 30; c.lineCap = 'round'; c.beginPath(); c.moveTo(-180, -170); c.lineTo(-250, -240 + Math.sin(t * 14) * 30); c.stroke(); c.strokeStyle = col; c.lineWidth = 18; c.stroke();
  for (const px of [-130, -70, 90, 150]) trace(c, lisse([[px - 22, -90], [px + 22, -90], [px + 20, 0], [px - 24, 0]]), col, 6);
  trace(c, ell(0, -160, 200, 90), col); trace(c, ell(-40, -170, 70, 50), '#f2e2c8', 5);
  c.save(); c.translate(200, -250); trace(c, ell(0, 0, 85, 75), col); trace(c, ell(70, 25, 55, 38), '#f2e2c8', 5); rond(c, 118, 12, 14, '#2a1a10');
  oeil(c, 10, -15, 17, { iris: '#5a3010', ferme, trait: T2, paupiere: col }); trace(c, lisse([[-50, -50], [-90, -10], [-70, 70], [-30, 20]]), '#7a4a2a', 6);
  c.fillStyle = '#e06a7a'; c.beginPath(); c.ellipse(90, 62, 14, 22, .3, 0, 7); c.fill(); c.restore();
  c.restore();
}
function trophee(c, x, y, s, ang = 0) {
  c.save(); c.translate(x, y); c.scale(s, s); c.rotate(ang);
  plein(c, '#8a5a32'); c.beginPath(); c.roundRect(-70, -50, 140, 50, 6); remplir(c);
  plein(c, '#f2c94c'); c.beginPath(); c.rect(-18, -110, 36, 60); remplir(c);
  c.beginPath(); c.moveTo(-90, -260); c.lineTo(90, -260); c.quadraticCurveTo(90, -120, 0, -110); c.quadraticCurveTo(-90, -120, -90, -260); remplir(c);
  c.lineWidth = 14; c.strokeStyle = '#f2c94c'; for (const sg of [-1, 1]) { c.beginPath(); c.arc(sg * 100, -210, 34, sg > 0 ? -1.6 : 1.6, sg > 0 ? 1.6 : 4.7, sg < 0 ? false : false); c.stroke(); }
  c.fillStyle = 'rgba(255,255,255,.6)'; c.beginPath(); c.ellipse(-40, -210, 12, 34, .2, 0, 7); c.fill();
  c.restore();
}
function medaille(c, x, y, s, txt = '1') { c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = '#2a6ad0'; c.beginPath(); c.moveTo(-40, -150); c.lineTo(0, -40); c.lineTo(40, -150); c.lineTo(20, -150); c.lineTo(0, -90); c.lineTo(-20, -150); c.fill(); plein(c, '#f2c94c'); c.beginPath(); c.arc(0, 0, 55, 0, 7); remplir(c); titre(c, txt, 0, 4, 54, { couleur: '#a07010', contour: '#f2c94c', ombre: false }); c.restore(); }
function carton(c, x, y, s, ang = 0) { c.save(); c.translate(x, y); c.scale(s, s); c.rotate(ang); plein(c, '#c8945a'); c.beginPath(); c.rect(-90, -150, 180, 150); remplir(c); c.fillStyle = '#e0b070'; c.fillRect(-14, -150, 28, 150); titre(c, 'FRAGILE', 0, -70, 28, { couleur: ROUGE, contour: '#c8945a', ombre: false }); c.restore(); }
function baguette(c, x, y, s, ang = 0) { c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); plein(c, '#e0a050'); c.beginPath(); c.roundRect(-150, -22, 300, 44, 22); remplir(c); c.strokeStyle = '#a06020'; c.lineWidth = 5; for (let i = -100; i <= 100; i += 50) { c.beginPath(); c.moveTo(i - 14, -12); c.lineTo(i + 14, 10); c.stroke(); } c.restore(); }
function araignee(c, x, y, s, t = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  for (let i = 0; i < 4; i++) for (const sg of [-1, 1]) { const a = (i - 1.5) * .35, w = Math.sin(t * 8 + i) * 6; patte(c, [[sg * 30, -60], [sg * 120, -130 + i * 30 + w], [sg * 170, -10 + i * 4]], '#3a2a3a', 10); }
  trace(c, ell(0, -70, 70, 60), '#4a3a4a'); trace(c, ell(0, -140, 45, 40), '#4a3a4a');
  for (const sg of [-1, 1]) oeil(c, sg * 16, -146, 12, { iris: '#3a2010', trait: T2, paupiere: '#4a3a4a' });
  c.restore();
}
function paonQueue(c, x, y, s, k = 1) {
  c.save(); c.translate(x, y); c.scale(s * k, s * k);
  for (let i = 0; i < 11; i++) { const a = -Math.PI + .15 + i * (Math.PI - .3) / 10; c.save(); c.rotate(a); c.fillStyle = '#2a8a6a'; c.strokeStyle = T2; c.lineWidth = 5; c.beginPath(); c.ellipse(130, 0, 130, 34, 0, 0, 7); c.fill(); c.stroke(); rond(c, 220, 0, 22, '#3a6ad0'); rond(c, 220, 0, 11, '#1a2a5a'); c.restore(); }
  c.restore();
}
function clap(c, x, y, s, ouvre) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#2a2a2a'); c.beginPath(); c.rect(-140, -100, 280, 170); remplir(c); c.save(); c.translate(-140, -100); c.rotate(-ouvre * .5); plein(c, '#2a2a2a'); c.beginPath(); c.rect(0, -44, 280, 44); remplir(c); c.fillStyle = '#fff'; for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(20 + i * 56, -44); c.lineTo(46 + i * 56, -44); c.lineTo(30 + i * 56, 0); c.lineTo(4 + i * 56, 0); c.fill(); } c.restore(); titre(c, 'MIMI : LE FILM', 0, -10, 30, { couleur: '#fff', contour: '#2a2a2a', ombre: false }); c.restore(); }
function dossierSecret(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#e0b060'); c.beginPath(); c.roundRect(-160, -110, 320, 220, 12); remplir(c); c.save(); c.rotate(-.15); c.strokeStyle = ROUGE; c.lineWidth = 8; c.strokeRect(-130, -36, 260, 72); titre(c, 'TOP SECRET', 0, 0, 40, { couleur: ROUGE, contour: '#e0b060', ombre: false }); c.restore(); c.restore(); }
function lunettesSoleil(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = '#151520'; c.strokeStyle = '#151520'; c.lineWidth = 8; for (const sg of [-1, 1]) { c.beginPath(); c.roundRect(sg * 50 - 40, -26, 80, 52, 18); c.fill(); } c.beginPath(); c.moveTo(-12, -8); c.lineTo(12, -8); c.stroke(); c.fillStyle = 'rgba(255,255,255,.4)'; c.fillRect(-70, -16, 20, 8); c.restore(); }
function casque(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#ffc020'); c.beginPath(); c.arc(0, 0, 70, Math.PI, 0); c.closePath(); remplir(c); c.beginPath(); c.roundRect(-90, -8, 180, 20, 8); remplir(c); c.restore(); }
function etoilesTete(c, x, y, r, t) { for (let i = 0; i < 4; i++) { const a = t * 4 + i * 1.57; etoile(c, x + Math.cos(a) * r, y + Math.sin(a) * r * .35, 18, '#ffd23f'); } }
function regle(c, x, y, w, k = 1) { c.save(); c.translate(x, y); plein(c, '#f2d27a'); c.beginPath(); c.rect(0, 0, w * k, 60); remplir(c); c.strokeStyle = BRUN; c.lineWidth = 3; for (let i = 0; i * 20 < w * k; i++) { c.beginPath(); c.moveTo(i * 20, 0); c.lineTo(i * 20, i % 5 ? 18 : 34); c.stroke(); } c.restore(); }
