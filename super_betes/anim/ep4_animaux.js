// Personnages de l'épisode 4 « Les Bâtisseurs ». Même style : gros contour brun, dégradés doux, yeux de dessin animé.
// Tous de profil, tête à droite ; origine au sol. Utilise trace/volume/bouche/ombreSol (ep2_animaux.js) et patte/brillant (ep3_animaux.js).
// o commun : { ferme, regard:[x,y], sourire, t }

// ---------------------------------------------------------------- DIDIER, le castor
// o : { casque 0..1, ronge 0..1 (dents visibles), mouille 0..1 }
function castor(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, casque = 0, ronge = 0, mouille = 0 } = o;
  const brun = '#8a5530', fonce = '#5a3418', clair = '#b07a4a';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 260);
  // queue plate en raquette, écailles
  c.save(); c.translate(-210, -40); c.rotate(-.15 + Math.sin(t * 2) * .05); const q = ell(-90, 0, 120, 42); trace(c, q, '#4a3a38'); c.save(); c.clip(q); c.strokeStyle = 'rgba(255,255,255,.18)'; c.lineWidth = 3; for (let i = -220; i < 40; i += 22) { c.beginPath(); c.moveTo(i, -50); c.lineTo(i + 40, 50); c.stroke(); c.beginPath(); c.moveTo(i + 40, -50); c.lineTo(i, 50); c.stroke(); } c.restore(); c.restore();
  // pattes arrière palmées
  for (const px of [-120, -40]) trace(c, lisse([[px - 30, -60], [px + 30, -60], [px + 46, -4], [px - 34, 0]]), fonce, 7);
  // corps rond
  const corps = lisse([[120, -200], [20, -250], [-120, -230], [-200, -150], [-190, -60], [-100, -20], [40, -20], [140, -60], [170, -140]]);
  trace(c, corps, brun); volume(c, corps, -250, -20);
  c.save(); c.clip(corps); const r = rng(11); for (let i = 0; i < 160; i++) { const px = -200 + r() * 380, py = -250 + r() * 230; c.strokeStyle = r() < .5 ? 'rgba(255,220,180,.25)' : 'rgba(40,20,5,.25)'; c.lineWidth = 3; c.beginPath(); c.moveTo(px, py); c.lineTo(px - 12, py + 10); c.stroke(); } c.restore();
  // patte avant (petite main)
  trace(c, lisse([[110, -90], [140, -100], [170, -40], [150, -30]]), fonce, 7);
  // tête
  const tete = lisse([[130, -250], [210, -270], [280, -230], [310, -180], [290, -140], [220, -130], [150, -150]]);
  for (const ox of [150, 175]) trace(c, ell(ox, -262, 18, 16), fonce, 6);
  trace(c, tete, clair); volume(c, tete, -270, -130);
  // museau, nez, moustaches
  trace(c, ell(285, -170, 38, 30), '#c89868', 6); trace(c, ell(312, -190, 16, 12), '#2a1a12', 5);
  c.strokeStyle = T2; c.lineWidth = 3; for (const k of [-1, 0, 1]) { c.beginPath(); c.moveTo(300, -170 + k * 8); c.lineTo(350, -175 + k * 16); c.stroke(); }
  // dents orange
  plein(c, '#f08a1a'); c.beginPath(); c.roundRect(282, -150, 14, 26 + ronge * 10, 3); c.roundRect(298, -150, 14, 26 + ronge * 10, 3); remplir(c, 4);
  oeil(c, 236, -222, 20, { iris: '#2a1208', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: clair });
  bouche(c, 250, -150, 278, -145, sourire, 5);
  if (casque > 0) { c.save(); c.globalAlpha = clamp(casque); c.translate(215, -265 - (1 - casque) * 60); plein(c, '#f2c02a'); c.beginPath(); c.arc(0, 0, 78, Math.PI, 0); c.lineTo(100, 0); c.lineTo(-90, 0); c.closePath(); remplir(c); c.fillStyle = 'rgba(255,255,255,.4)'; c.fillRect(-12, -76, 24, 70); c.restore(); }
  if (mouille > 0) { for (let i = 0; i < 6; i++) { const q2 = (t * .8 + i / 6) % 1; c.globalAlpha = (1 - q2) * mouille; rond(c, -150 + i * 60, -230 + q2 * 220, 9, '#8fd4ff'); } c.globalAlpha = 1; }
  c.restore();
}

// ---------------------------------------------------------------- MONIQUE, le tisserin républicain (petit oiseau brun à calotte, bavette noire)
// o : { vol 0..1 (ailes ouvertes), brindille 0..1, couverture 0..1 }
function tisserin(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, vol = 0, brindille = 0, couverture = 0 } = o;
  const brun = '#a8865a', fonce = '#6a4a28', ecaille = '#3a2414';
  c.save(); c.translate(x, y); c.scale(s, s); if (vol < .5) ombreSol(c, 120);
  if (vol < .5) for (const px of [-10, 20]) patte(c, [[px, -60], [px + 6, -20], [px + 20, 0]], '#c89a6a', 6);
  // queue
  trace(c, lisse([[-80, -110], [-170, -90], [-180, -70], [-90, -80]]), fonce, 7);
  const corps = lisse([[60, -170], [0, -190], [-80, -160], [-110, -110], [-60, -60], [20, -50], [80, -80], [100, -130]]);
  trace(c, corps, brun); volume(c, corps, -190, -50);
  // flancs écaillés
  c.save(); c.clip(corps); for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) { c.strokeStyle = ecaille; c.lineWidth = 4; c.beginPath(); c.arc(-60 + i * 30, -120 + j * 22, 10, .2, Math.PI - .2); c.stroke(); } c.fillStyle = 'rgba(255,240,210,.5)'; c.beginPath(); c.ellipse(40, -90, 50, 30, 0, 0, 7); c.fill(); c.restore();
  // aile
  c.save(); c.translate(-20, -140); c.rotate(-vol * (1.1 + Math.sin(t * 30) * .4)); const aile = lisse([[30, 0], [-40, -10], [-110, 20], [-40, 40]]); trace(c, aile, fonce, 7); c.restore();
  // tête : calotte brune, bavette noire, bec gris-bleu
  const tete = ell(90, -175, 52, 46); trace(c, tete, '#c8a878'); c.save(); c.clip(tete); c.fillStyle = '#8a6a40'; c.fillRect(30, -240, 140, 40); c.fillStyle = '#1a1210'; c.beginPath(); c.ellipse(96, -134, 30, 13, -.2, 0, 7); c.fill(); c.restore(); c.lineWidth = 7; c.strokeStyle = T2; c.stroke(tete);
  trace(c, lisse([[132, -190], [190, -172], [134, -156]]), '#9ab0c0', 6);
  oeil(c, 104, -188, 15, { iris: '#2a1208', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: '#c8a878' });
  if (brindille > 0) { c.strokeStyle = '#d8b060'; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); c.moveTo(150, -175); c.quadraticCurveTo(220, -200, 290, -170); c.stroke(); c.strokeStyle = T2; c.lineWidth = 2; c.stroke(); }
  if (couverture > 0) { c.save(); c.globalAlpha = couverture; plein(c, '#d0505a'); c.beginPath(); c.moveTo(-130, -40); c.quadraticCurveTo(-60, -190, 70, -150); c.lineTo(80, -40); c.closePath(); remplir(c, 6); c.fillStyle = 'rgba(255,255,255,.6)'; for (let i = 0; i < 5; i++) rond(c, -90 + i * 34, -70 - (i % 2) * 30, 7, '#fff'); c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- NADINE, l'araignée de Darwin (vue de dessus/face, origine au centre du corps)
// o : { fil 0..1 (fil qui part vers le haut droit), marche }
function araigneeDarwin(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [0, .2], sourire = .5, t = 0, marche = 0 } = o;
  const brun = '#7a5a40', gris = '#a89a88';
  c.save(); c.translate(x, y); c.scale(s, s);
  for (const sg of [-1, 1]) for (let i = 0; i < 4; i++) { const a = (i - 1.5) * .5 + Math.sin(marche * 6 + i + (sg > 0 ? 1 : 0)) * .12, L = 150 + (i === 0 ? 20 : 0); patte(c, [[sg * 30, -20 + i * 14], [sg * (90 + i * 6), -90 + i * 50 + Math.sin(a) * 30], [sg * (L + 10), -20 + i * 60 + Math.sin(a) * 40]], i % 2 ? brun : '#5a4030', 12); }
  // abdomen bosselé (tubercules)
  const abdo = lisse([[0, 10], [70, 40], [90, 120], [50, 190], [0, 210], [-50, 190], [-90, 120], [-70, 40]]);
  trace(c, abdo, gris); volume(c, abdo, 10, 210, 'rgba(255,255,255,.3)', 'rgba(40,20,10,.35)');
  c.save(); c.clip(abdo); c.fillStyle = 'rgba(90,60,40,.5)'; for (const [bx, by] of [[-40, 80], [40, 80], [0, 140], [-30, 170], [30, 170]]) { c.beginPath(); c.ellipse(bx, by, 18, 12, 0, 0, 7); c.fill(); } c.restore();
  for (const sg of [-1, 1]) trace(c, ell(sg * 40, 60, 20, 16), '#8a7a68', 5);
  // céphalothorax + yeux
  const ceph = ell(0, -40, 60, 56); trace(c, ceph, brun); volume(c, ceph, -96, 16);
  for (const sg of [-1, 1]) oeil(c, sg * 22, -60, 17, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: brun });
  for (const sg of [-1, 1]) rond(c, sg * 46, -82, 6, '#1a1008');
  bouche(c, -16, -20, 16, -20, sourire, 4);
  c.restore();
}

// ---------------------------------------------------------------- PAULETTE, la termite ouvrière (blanche, molle, aveugle : pas d'yeux, juste des lunettes noires possibles)
// o : { boulette 0..1, tablier 0..1, lunettes 0..1, marche }
function termite(c, x, y, s, o = {}) {
  const { sourire = .5, t = 0, boulette = 0, tablier = 0, lunettes = 0, marche = 0 } = o;
  const blanc = '#f2e6d0', ocre = '#d89a4a';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 200);
  const pas = (i) => Math.sin(marche * 8 + i * 2.1) * 14;
  for (const [px, i] of [[-50, 0], [0, 1], [50, 2]]) patte(c, [[px, -70], [px - 30 + pas(i), -40], [px - 40 + pas(i), 0]], '#d8c4a0', 8);
  const abdo = lisse([[-10, -120], [-100, -130], [-190, -100], [-210, -60], [-170, -30], [-60, -30], [0, -50]]);
  trace(c, abdo, blanc); volume(c, abdo, -130, -30, 'rgba(255,255,255,.5)', 'rgba(120,90,50,.25)');
  c.save(); c.clip(abdo); c.strokeStyle = 'rgba(170,130,80,.4)'; c.lineWidth = 4; for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(-40 - i * 32, -135); c.quadraticCurveTo(-55 - i * 32, -80, -40 - i * 32, -25); c.stroke(); } c.restore();
  trace(c, ell(30, -80, 50, 36), blanc);
  for (const [px, i] of [[-20, 1], [30, 2], [70, 0]]) patte(c, [[px, -70], [px + 10 + pas(i), -30], [px + 20 + pas(i), 0]], '#e8d6b0', 9);
  const tete = ell(120, -100, 56, 48); trace(c, tete, ocre); volume(c, tete, -148, -52);
  // antennes en perles
  for (const sg of [0, 1]) for (let i = 0; i < 6; i++) rond(c, 150 + i * 14 + sg * 10, -140 - i * 14 + sg * 6 + Math.sin(t * 3 + i * .4 + sg) * 3, 7, sg ? '#c08040' : '#a86a30');
  // mandibules
  c.strokeStyle = T2; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); c.moveTo(168, -82); c.quadraticCurveTo(196, -78, 190, -60); c.stroke();
  bouche(c, 150, -76, 170, -72, sourire, 5);
  // pas d'yeux : deux petits plis. Lunettes noires si demandé.
  c.strokeStyle = 'rgba(80,40,10,.6)'; c.lineWidth = 4; c.beginPath(); c.arc(140, -112, 10, Math.PI * 1.1, Math.PI * 1.9); c.stroke();
  if (lunettes > 0) { c.save(); c.globalAlpha = lunettes; c.fillStyle = '#111'; c.beginPath(); c.roundRect(118, -126, 44, 26, 8); c.fill(); c.fillRect(100, -116, 20, 5); c.restore(); }
  if (boulette > 0) { trace(c, ell(205, -60, 22 * boulette, 20 * boulette), '#a8502a', 5); }
  if (tablier > 0) { c.save(); c.globalAlpha = tablier; plein(c, '#4a8ad0'); c.beginPath(); c.roundRect(0, -112, 70, 70, 10); remplir(c, 5); c.restore(); }
  c.restore();
}
// la reine termite : énorme abdomen en boudin, petite tête (origine au sol)
function reineTermite(c, x, y, s, o = {}) {
  const { t = 0, sourire = .3, couronne = 1 } = o;
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 420);
  const k = 1 + Math.sin(t * 2) * .02, ab = lisse([[-40, -40], [-200, -170 * k], [-480, -180 * k], [-620, -100], [-600, -20], [-300, 0], [-40, -10]]);
  trace(c, ab, '#f4e8d0'); volume(c, ab, -180, 0, 'rgba(255,255,255,.5)', 'rgba(150,110,60,.3)');
  c.save(); c.clip(ab); c.strokeStyle = 'rgba(160,110,60,.55)'; c.lineWidth = 12; for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(-80 - i * 60, -200); c.lineTo(-90 - i * 60, 20); c.stroke(); } c.restore();
  trace(c, ell(10, -40, 46, 36), '#d89a4a'); trace(c, ell(70, -50, 34, 30), '#c88a3a');
  bouche(c, 76, -36, 96, -34, sourire, 4);
  c.strokeStyle = 'rgba(80,40,10,.6)'; c.lineWidth = 4; c.beginPath(); c.arc(76, -62, 8, Math.PI * 1.1, Math.PI * 1.9); c.stroke();
  if (couronne) { c.save(); c.translate(70, -86); plein(c, '#f2c94c'); c.beginPath(); c.moveTo(-26, 0); c.lineTo(-26, -24); c.lineTo(-12, -10); c.lineTo(0, -30); c.lineTo(12, -10); c.lineTo(26, -24); c.lineTo(26, 0); c.closePath(); remplir(c, 4); c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- THIERRY, le jardinier satiné (noir à reflets bleus, yeux violets)
// o : { danse 0..1 (plumes gonflées), objet ('bouchon'|'plume'|'paille'|'stylo'|null), pinceau 0..1, cagoule 0..1 }
function jardinier(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, danse = 0, objet = null, pinceau = 0, cagoule = 0 } = o;
  const noir = '#1e2240', bleu = '#3a5ab0';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 160);
  for (const px of [-20, 20]) patte(c, [[px, -60], [px + 6, -20], [px + 22, 0]], '#d8c890', 7);
  trace(c, lisse([[-90, -120], [-200, -100], [-210, -78], [-95, -86]]), noir, 7);
  const g = 1 + danse * .2;
  const corps = lisse([[70, -190 * g], [0, -215 * g], [-90, -180], [-120, -120], [-70, -60], [20, -50], [90, -90], [110, -150]]);
  trace(c, corps, noir);
  c.save(); c.clip(corps); const gr = c.createLinearGradient(-100, -220, 60, -60); gr.addColorStop(0, 'rgba(90,140,255,.55)'); gr.addColorStop(.5, 'rgba(60,90,200,.1)'); gr.addColorStop(1, 'rgba(120,170,255,.4)'); c.fillStyle = gr; c.fillRect(-200, -260, 400, 260); c.restore();
  c.save(); c.translate(-30, -150); c.rotate(-danse * (.5 + Math.sin(t * 12) * .3)); trace(c, lisse([[40, 0], [-40, -14], [-120, 16], [-30, 40]]), '#262a50', 7); c.restore();
  const tete = ell(100, -195, 52, 46); trace(c, tete, noir); c.save(); c.clip(tete); c.fillStyle = 'rgba(100,150,255,.35)'; c.fillRect(50, -245, 110, 40); c.restore();
  trace(c, lisse([[140, -210], [192, -190], [140, -176]]), '#e8e0a0', 6);
  oeil(c, 112, -205, 17, { iris: '#7a3ad0', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: noir });
  if (objet) { c.save(); c.translate(196, -192); if (objet === 'bouchon') { trace(c, ell(14, 0, 22, 16), '#2a6ae0', 5); } else if (objet === 'plume') { c.rotate(.3); trace(c, ell(40, 0, 50, 12), '#3a7af0', 4); } else if (objet === 'paille') { c.fillStyle = '#3a8af0'; c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.roundRect(0, -6, 120, 12, 5); c.fill(); c.stroke(); } else if (objet === 'stylo') { c.fillStyle = '#1a4ad0'; c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.roundRect(0, -7, 110, 14, 4); c.fill(); c.stroke(); c.fillStyle = '#fff'; c.fillRect(96, -7, 14, 14); } c.restore(); }
  if (pinceau > 0) { c.save(); c.translate(196, -192); c.rotate(-.3); trace(c, lisse([[0, -6], [60, -8], [70, 8], [0, 6]]), '#8a5a30', 4); c.restore(); }
  if (cagoule > 0) { c.save(); c.globalAlpha = cagoule; c.fillStyle = '#111'; c.beginPath(); c.ellipse(100, -200, 56, 50, 0, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.roundRect(88, -218, 44, 26, 10); c.fill(); c.restore(); oeil(c, 112, -205, 13, { iris: '#7a3ad0', trait: T2 }); }
  c.restore();
}
// la femelle jardinier : vert olive, pointillée
function jardiniere(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], t = 0 } = o;
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 150);
  for (const px of [-20, 20]) patte(c, [[px, -60], [px + 6, -20], [px + 22, 0]], '#d8c890', 7);
  trace(c, lisse([[-90, -120], [-190, -100], [-200, -80], [-95, -86]]), '#6a7a3a', 7);
  const corps = lisse([[70, -185], [0, -205], [-90, -175], [-115, -120], [-70, -60], [20, -50], [90, -90], [105, -150]]);
  trace(c, corps, '#8a9a4a'); c.save(); c.clip(corps); for (let i = 0; i < 30; i++) rond(c, -80 + hash(i) * 170, -150 + hash(i + 9) * 100, 4, 'rgba(60,70,20,.5)'); c.restore(); volume(c, corps, -205, -50);
  trace(c, ell(98, -190, 48, 44), '#9aaa5a');
  trace(c, lisse([[136, -204], [184, -186], [136, -172]]), '#3a3a2a', 6);
  oeil(c, 110, -200, 16, { iris: '#5a3ad0', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: '#9aaa5a' });
  c.restore();
}

// ---------------------------------------------------------------- HERVÉ, le poisson-globe à taches blanches (origine au sol, sous le ventre)
// o : { gonfle 0..1, nage (battement des nageoires), coquillage 0..1 (dans la bouche) }
function poissonGlobe(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, gonfle = 0, nage = 0, coquillage = 0 } = o;
  const gris = '#9a9890', clair = '#e8e4d8';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 170, .25);
  const g = 1 + gonfle * .55, bat = Math.sin(t * 14) * (.3 + nage * .5);
  c.translate(0, -110);
  // nageoire caudale
  c.save(); c.translate(-140 * g, 0); c.rotate(bat * .5); trace(c, lisse([[0, 0], [-70, -50], [-60, 0], [-70, 50]]), '#8a887e', 7); c.restore();
  const corps = lisse([[150 * g, -10], [100 * g, -80 * g], [0, -100 * g], [-110 * g, -70 * g], [-150 * g, 0], [-100 * g, 70 * g], [0, 90 * g], [110 * g, 60 * g]]);
  trace(c, corps, gris);
  c.save(); c.clip(corps); c.fillStyle = clair; c.beginPath(); c.ellipse(10, 60 * g, 150 * g, 50 * g, 0, 0, 7); c.fill(); for (let i = 0; i < 26; i++) rond(c, (-120 + hash(i) * 220) * g, (-80 + hash(i + 3) * 110) * g, 6 + hash(i + 7) * 5, 'rgba(255,255,255,.85)'); if (gonfle > .2) { c.strokeStyle = 'rgba(60,50,40,.5)'; c.lineWidth = 4; for (let i = 0; i < 30; i++) { const a = i / 30 * 6.283; c.beginPath(); c.moveTo(Math.cos(a) * 120 * g, Math.sin(a) * 80 * g); c.lineTo(Math.cos(a) * 140 * g, Math.sin(a) * 96 * g); c.stroke(); } } c.restore();
  volume(c, corps, -100 * g, 90 * g, 'rgba(255,255,255,.3)', 'rgba(40,30,20,.25)');
  // nageoires pectorales et dorsale
  c.save(); c.translate(30, 20); c.rotate(-.3 + bat); trace(c, lisse([[0, 0], [-50, -30], [-60, 10]]), '#b4b2a6', 6); c.restore();
  trace(c, lisse([[-40 * g, -88 * g], [-80 * g, -130 * g], [-100 * g, -76 * g]]), '#8a887e', 6);
  oeil(c, 80 * g, -30 * g, 26, { iris: '#2a3a20', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: gris });
  // petite bouche en bec
  trace(c, ell(150 * g, 8, 12, 10), '#c8c4b0', 5);
  if (coquillage > 0) { c.save(); c.translate(172 * g, 12); plein(c, '#f8e8d8'); c.beginPath(); c.moveTo(0, 0); c.lineTo(28, -14); c.lineTo(30, 14); c.closePath(); remplir(c, 4); c.restore(); }
  else bouche(c, 128 * g, 22, 146 * g, 24, sourire, 4);
  c.restore();
}

// ---------------------------------------------------------------- décors et accessoires
// rosace de sable du poisson-globe, vue en perspective (k : avancement 0..1)
function rosace(c, x, y, r, k = 1, persp = .35, coul = 'rgba(150,130,90,.55)') {
  if (k <= 0) return; c.save(); c.translate(x, y); c.scale(1, persp);
  const n = 26, kr = clamp(k * 1.3), kc = clamp(k * 2 - .4);
  c.strokeStyle = coul; c.lineCap = 'round';
  for (let i = 0; i < n * kr; i++) { const a = i / n * 6.283; c.lineWidth = r * .045; c.beginPath(); c.moveTo(Math.cos(a) * r * .42, Math.sin(a) * r * .42); c.lineTo(Math.cos(a) * r, Math.sin(a) * r); c.stroke(); }
  if (kc > 0) { c.lineWidth = r * .03; for (const rr of [.42, .7, 1]) { c.beginPath(); c.arc(0, 0, r * rr, 0, 6.283 * kc); c.stroke(); } c.setLineDash([r * .04, r * .05]); c.beginPath(); c.arc(0, 0, r * .25, 0, 6.283 * kc); c.stroke(); c.setLineDash([]); }
  if (k > .8) for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283; c.fillStyle = `rgba(250,240,225,${(k - .8) * 5})`; c.beginPath(); c.ellipse(Math.cos(a) * r * .14, Math.sin(a) * r * .14, r * .03, r * .02, a, 0, 7); c.fill(); }
  c.restore();
}
// barrage de castor (de profil, k = hauteur 0..1)
function barrage(c, x, y, w, h, k = 1) {
  if (k <= 0) return; c.save(); c.translate(x, y);
  const hh = h * k; plein(c, '#7a5a3a'); c.beginPath(); c.moveTo(-w / 2, 0); c.quadraticCurveTo(-w * .3, -hh, 0, -hh); c.quadraticCurveTo(w * .3, -hh, w / 2, 0); c.closePath(); remplir(c, 7);
  const r = rng(4); for (let i = 0; i < 40 * k; i++) { const px = (r() - .5) * w * .8, py = -r() * hh * .9; c.save(); c.translate(px, py); c.rotate((r() - .5) * 1.2); c.strokeStyle = T2; c.lineWidth = 16; c.lineCap = 'round'; c.beginPath(); c.moveTo(-50, 0); c.lineTo(50, 0); c.stroke(); c.strokeStyle = r() < .5 ? '#b08050' : '#9a6a40'; c.lineWidth = 9; c.stroke(); c.restore(); }
  c.restore();
}
// hutte de castor au milieu de l'eau
function hutte(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); barrage(c, 0, 0, 420, 220, 1); c.fillStyle = 'rgba(30,20,10,.7)'; c.beginPath(); c.ellipse(60, -20, 40, 26, 0, Math.PI, 0); c.fill(); c.restore(); }
// nid colonial du tisserin (meule de paille sous une branche), k = croissance
function nidColonial(c, x, y, w, h, k = 1, trous = 9) {
  c.save(); c.translate(x, y); const ww = w * (.4 + .6 * k), hh = h * (.4 + .6 * k);
  plein(c, '#c8a860'); c.beginPath(); c.moveTo(-ww / 2, 0); c.quadraticCurveTo(-ww / 2 - 30, -hh, 0, -hh * 1.05); c.quadraticCurveTo(ww / 2 + 30, -hh, ww / 2, 0); c.quadraticCurveTo(0, hh * .25, -ww / 2, 0); remplir(c, 8);
  c.save(); c.clip(); const r = rng(8); c.strokeStyle = 'rgba(120,90,40,.5)'; c.lineWidth = 3; for (let i = 0; i < 160; i++) { const px = (r() - .5) * ww, py = -r() * hh; c.beginPath(); c.moveTo(px, py); c.lineTo(px + (r() - .5) * 40, py + 18); c.stroke(); } c.restore();
  for (let i = 0; i < trous; i++) { const px = (-.4 + .8 * (i + .5) / trous) * ww, py = hh * .06 + Math.sin(i * 1.7) * 6; c.fillStyle = '#2a1a0a'; c.beginPath(); c.ellipse(px, py, 16, 11, 0, 0, 7); c.fill(); }
  c.restore();
}
// termitière (tour de terre rouge avec cheminées), k = hauteur
function termitiere(c, x, y, s, k = 1, coupe = 0, t = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  const h = 900 * k; plein(c, '#c0603a'); const p = new Path2D(); p.moveTo(-300, 0); p.bezierCurveTo(-260, -h * .4, -150, -h * .7, -90, -h * .85); p.lineTo(-60, -h * 1.0); p.lineTo(-20, -h * .9); p.lineTo(20, -h * 1.05); p.lineTo(70, -h * .82); p.bezierCurveTo(160, -h * .6, 250, -h * .35, 300, 0); p.closePath();
  c.lineWidth = 9; c.strokeStyle = T2; c.stroke(p); c.fillStyle = '#c0603a'; c.fill(p); c.save(); c.clip(p); const g = c.createLinearGradient(-300, 0, 300, 0); g.addColorStop(0, 'rgba(255,200,150,.25)'); g.addColorStop(1, 'rgba(60,20,10,.35)'); c.fillStyle = g; c.fillRect(-320, -h - 50, 640, h + 60);
  c.strokeStyle = 'rgba(90,30,10,.35)'; c.lineWidth = 6; for (let i = 0; i < 12; i++) { c.beginPath(); c.moveTo(-280 + i * 50, 0); c.quadraticCurveTo(-240 + i * 40, -h * .5, -40 + i * 7, -h); c.stroke(); }
  if (coupe > 0) { c.globalAlpha = coupe; c.fillStyle = '#5a2a1a'; c.beginPath(); c.ellipse(0, -h * .2, 170, 90, 0, 0, 7); c.fill(); c.strokeStyle = '#3a1a10'; c.lineWidth = 26; for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(-120 + i * 60, -h * .25); c.bezierCurveTo(-140 + i * 70, -h * .5, -40 + i * 20, -h * .7, -20 + i * 10, -h * .95); c.stroke(); }
    c.strokeStyle = 'rgba(255,120,80,.8)'; c.lineWidth = 8; c.setLineDash([20, 26]); c.lineDashOffset = -t * 120; c.beginPath(); c.moveTo(0, -h * .3); c.lineTo(0, -h * 1.0); c.stroke(); c.strokeStyle = 'rgba(120,200,255,.8)'; c.lineDashOffset = t * 120; c.beginPath(); c.moveTo(-200, -60); c.quadraticCurveTo(-150, -h * .15, -40, -h * .2); c.stroke(); c.setLineDash([]);
    for (let i = 0; i < 9; i++) rond(c, -70 + (i % 3) * 70, -h * .2 - 20 + Math.floor(i / 3) * 24, 16, '#f4ecd8'); }
  c.restore(); c.restore();
}
// allée de brindilles du jardinier (vue de 3/4), k = construction 0..1, peint 0..1
function allee(c, x, y, s, k = 1, peint = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  plein(c, '#a8885a'); c.beginPath(); c.ellipse(0, 0, 260, 50, 0, 0, 7); remplir(c, 5);
  const n = Math.round(18 * k);
  for (const side of [-1, 1]) for (let i = 0; i < n; i++) { const px = -130 + i * 15, a = side * (.25 + hash(i + side * 9) * .1); c.save(); c.translate(px, side * 16); c.rotate(a); c.strokeStyle = T2; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -170 - hash(i) * 30); c.stroke(); c.strokeStyle = peint > hash(i * 3) ? '#5a5ab0' : '#c8a468'; c.lineWidth = 5; c.stroke(); c.restore(); }
  c.restore();
}
// petits objets bleus de la déco (k : nombre visible 0..1)
function decoBleue(c, x, y, s, k = 1) {
  const objs = [(c) => trace(c, ell(0, 0, 22, 14), '#2a6ae0', 5), (c) => { c.rotate(.4); trace(c, ell(0, 0, 44, 10), '#3a7af0', 4); }, (c) => { c.fillStyle = '#3a8af0'; c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.roundRect(-50, -6, 100, 12, 5); c.fill(); c.stroke(); }, (c) => { for (let i = 0; i < 5; i++) rond(c, Math.cos(i * 1.26) * 14, Math.sin(i * 1.26) * 14, 10, '#4a7ae8'); rond(c, 0, 0, 7, JAUNE); }, (c) => rond(c, 0, 0, 14, '#2a3ab0'), (c) => { c.fillStyle = '#1a4ad0'; c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.roundRect(-50, -7, 100, 14, 4); c.fill(); c.stroke(); }];
  c.save(); c.translate(x, y); c.scale(s, s); const n = Math.round(14 * k);
  for (let i = 0; i < n; i++) { c.save(); c.translate(-200 + (i % 7) * 66 + (Math.floor(i / 7) ? 30 : 0), Math.floor(i / 7) * 36); objs[i % objs.length](c); c.restore(); }
  c.restore();
}
// fil de soie tendu (de a à b), k = avancement
function filSoie(c, x0, y0, x1, y1, k = 1, flotte = 0, t = 0) {
  if (k <= 0) return; const xm = lerp(x0, x1, k), ym = lerp(y0, y1, k) + Math.sin(t * 3) * 20 * flotte;
  c.save(); c.strokeStyle = 'rgba(255,255,255,.95)'; c.lineWidth = 3; c.shadowColor = 'rgba(255,255,255,.8)'; c.shadowBlur = 6; c.beginPath(); c.moveTo(x0, y0); c.quadraticCurveTo((x0 + xm) / 2, (y0 + ym) / 2 + 30 + flotte * 40 * Math.sin(t * 2), xm, ym); c.stroke(); c.restore();
}
// toile ronde (vue de face)
function toileRonde(c, x, y, r, k = 1) {
  if (k <= 0) return; c.save(); c.translate(x, y); c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 2.5;
  for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(a) * r * clamp(k * 2), Math.sin(a) * r * clamp(k * 2)); c.stroke(); }
  const n = Math.round(14 * clamp(k * 2 - 1)); for (let j = 1; j <= n; j++) { const rr = r * j / 14; c.beginPath(); for (let i = 0; i <= 16; i++) { const a = i / 16 * 6.283; c.lineTo(Math.cos(a) * rr, Math.sin(a) * rr); } c.stroke(); }
  c.restore();
}
// champignon de termitière (meule blanche)
function meuleChampignon(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#e8dcc0'); c.beginPath(); c.ellipse(0, 0, 90, 50, 0, 0, 7); remplir(c, 6); c.strokeStyle = 'rgba(150,120,80,.5)'; c.lineWidth = 4; for (let i = 0; i < 6; i++) { c.beginPath(); c.arc(-40 + i * 16, -10 + (i % 2) * 14, 14, 0, 3.4); c.stroke(); } for (let i = 0; i < 9; i++) rond(c, -60 + i * 15, -38 - (i % 3) * 6, 7, '#fffaf0'); c.restore(); }
