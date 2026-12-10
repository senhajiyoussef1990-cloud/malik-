// Personnages de l'épisode 6 « Les Rapides ». Même style ; profil, tête à droite, origine au sol (ou au centre pour les nageurs/volants).
// o commun : { ferme, regard:[x,y], sourire, t }

// ---------------------------------------------------------------- HUGO, le voilier (origine au centre du corps)
// o : { voile 0..1 (nageoire dorsale dressée), rayures 0..1, coup 0..1 (coup de rostre latéral), honte 0..1 }
function voilier(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, voile = 1, rayures = 0, coup = 0 } = o;
  const dos = '#1a3a7a', ventre = '#d8e4ee';
  c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-coup * .25);
  const bat = Math.sin(t * 6) * .12;
  c.save(); c.translate(-330, 0); c.rotate(bat); trace(c, lisse([[0, 0], [-110, -110], [-70, 0], [-110, 110]]), dos, 8); c.restore();
  // grande voile dorsale
  if (voile > 0) { const v = lisse([[180, -60], [140, -60 - 260 * voile], [-40, -70 - 240 * voile], [-200, -60 - 120 * voile], [-260, -40], [0, -50]]); trace(c, v, '#2a5ac0'); c.save(); c.clip(v); c.strokeStyle = 'rgba(10,30,80,.6)'; c.lineWidth = 5; for (let i = 0; i < 12; i++) { c.beginPath(); c.moveTo(160 - i * 36, -50); c.lineTo(140 - i * 34, -340); c.stroke(); } for (let i = 0; i < 40; i++) rond(c, 150 - hash(i) * 400, -80 - hash(i + 2) * 200, 6, 'rgba(20,20,60,.5)'); c.restore(); }
  const corps = lisse([[260, -10], [150, -70], [-100, -70], [-330, -10], [-330, 10], [-100, 60], [150, 55], [260, 15]]);
  trace(c, corps, dos); c.save(); c.clip(corps); c.fillStyle = ventre; c.beginPath(); c.ellipse(0, 50, 340, 40, 0, 0, 7); c.fill();
  if (rayures > 0) { c.globalAlpha = rayures; c.strokeStyle = '#5ae0ff'; c.lineWidth = 12; for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(160 - i * 50, -70); c.lineTo(150 - i * 50, 40); c.stroke(); } c.globalAlpha = 1; }
  c.restore(); volume(c, corps, -70, 60);
  // rostre (épée)
  trace(c, lisse([[250, -14], [520, -4], [250, 12]]), '#2a3a5a', 6);
  c.save(); c.translate(60, 30); c.rotate(.5 + bat); trace(c, lisse([[0, 0], [-40, 80], [-10, 10]]), '#2a4a90', 6); c.restore();
  oeil(c, 200, -16, 22, { iris: '#1a1a2a', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: dos });
  bouche(c, 222, 18, 250, 14, sourire, 4);
  c.restore();
}
function sardine(c, x, y, s, a = 0) { c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); trace(c, lisse([[40, 0], [10, -12], [-30, -8], [-40, 0], [-30, 8], [10, 12]]), '#c8d8e8', 4); trace(c, lisse([[-38, 0], [-56, -12], [-56, 12]]), '#9ab0c8', 4); rond(c, 24, -3, 3, '#111'); c.restore(); }

// ---------------------------------------------------------------- GASTON, le guépard
// o : { course 0..1 (allure), phase, epuise 0..1 (langue), cri 0..1 (petit « piou ») }
function guepard(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, course = 0, phase = 0, epuise = 0, cri = 0 } = o;
  const jaune = '#e8b860', clair = '#f6e4c0';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 300);
  const ph = phase * 2 * Math.PI, et = course * Math.sin(ph), ramasse = course * Math.cos(ph);
  // queue (gouvernail)
  c.save(); c.lineCap = 'round'; c.strokeStyle = T2; c.lineWidth = 32; c.beginPath(); c.moveTo(-200, -220); c.quadraticCurveTo(-330, -200 + et * 40, -420, -150 - et * 60); c.stroke(); c.strokeStyle = jaune; c.lineWidth = 20; c.stroke(); c.restore();
  for (let i = 0; i < 3; i++) rond(c, -360 - i * 22, -170 - et * 40 + i * 4, 8, '#2a1a10');
  // jambes longues
  const jambe = (px, a, col) => { c.save(); c.translate(px, -200); c.rotate(a); trace(c, lisse([[-24, 0], [24, 0], [14, 190], [30, 200], [-16, 204], [-14, 190]]), col, 7); c.restore(); };
  jambe(-150, -.2 - et * .7, '#d8a850'); jambe(130, .2 + et * .7, '#d8a850');
  // corps fin
  const corps = lisse([[200, -300], [60, -300 + ramasse * 20], [-120, -290], [-220, -250], [-210, -180], [-80, -170 - ramasse * 20], [100, -180], [210, -220]]);
  trace(c, corps, jaune); c.save(); c.clip(corps); c.fillStyle = clair; c.beginPath(); c.ellipse(0, -170, 220, 30, 0, 0, 7); c.fill(); for (let i = 0; i < 60; i++) rond(c, -210 + hash(i) * 420, -300 + hash(i + 5) * 110, 7 + hash(i + 9) * 4, '#2a1a10'); c.restore(); volume(c, corps, -300, -170);
  jambe(-110, .25 + et * .7, jaune); jambe(170, -.25 - et * .7, jaune);
  // tête petite, larmes noires
  c.save(); c.translate(250, -300); const tete = ell(0, 0, 66, 56); trace(c, tete, jaune);
  for (const ox of [-30, 10]) trace(c, ell(ox, -50, 16, 14), jaune, 6);
  trace(c, ell(46, 20, 30, 22), clair, 5); trace(c, ell(66, 8, 10, 8), '#2a1a10', 4);
  c.strokeStyle = '#1a1008'; c.lineWidth = 8; c.lineCap = 'round'; c.beginPath(); c.moveTo(22, -2); c.quadraticCurveTo(30, 24, 44, 40); c.stroke();
  oeil(c, 16, -14, 17, { iris: '#c88a1a', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: jaune });
  if (epuise > 0) { c.fillStyle = '#e8607a'; c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.ellipse(52, 50 + epuise * 16, 12, 24 * epuise, .2, 0, 7); c.fill(); c.stroke(); }
  else if (cri > 0) { c.fillStyle = '#5a1a1a'; c.beginPath(); c.ellipse(50, 40, 10 * cri, 8 * cri, 0, 0, 7); c.fill(); }
  else bouche(c, 30, 38, 56, 36, sourire, 4);
  c.restore();
  c.restore();
}

// ---------------------------------------------------------------- THIBAULT, la cicindèle (vert métallisé) ; o : { course 0..1, phase, aveugle 0..1 (yeux en spirale), antennes 0..1 (tendues droit devant) }
function cicindele(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, course = 0, phase = 0, aveugle = 0, antennes = 0 } = o;
  const vert = '#2aa060', fonce = '#0e5a34';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 200);
  const ph = phase * 6.283;
  for (const [px, i] of [[-60, 0], [0, 1], [60, 2]]) patte(c, [[px, -70], [px - 50 + Math.sin(ph + i * 2) * 40 * course, -50], [px - 70 + Math.sin(ph + i * 2) * 60 * course, 0]], '#7a5a2a', 7);
  const ely = lisse([[70, -150], [-30, -170], [-150, -140], [-190, -90], [-150, -50], [0, -50], [80, -80]]);
  trace(c, ely, vert); c.save(); c.clip(ely); const g = c.createLinearGradient(-190, -170, 80, -50); g.addColorStop(0, 'rgba(120,255,180,.45)'); g.addColorStop(.5, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(80,40,160,.35)'); c.fillStyle = g; c.fillRect(-200, -180, 300, 140); for (const [bx, by] of [[-120, -120], [-60, -90], [-20, -140]]) rond(c, bx, by, 10, '#f4ecc0'); c.restore();
  brillant(c, -60, -148, 60, 10, -.1, .45);
  for (const [px, i] of [[-30, 1], [30, 2], [80, 0]]) patte(c, [[px, -60], [px + 20 + Math.sin(ph + i * 2 + 1) * 40 * course, -30], [px + 30 + Math.sin(ph + i * 2 + 1) * 60 * course, 0]], '#9a7a3a', 8);
  trace(c, ell(110, -100, 40, 34), fonce);
  const tete = ell(170, -110, 48, 42); trace(c, tete, vert); volume(c, tete, -152, -68);
  // mandibules en faucilles
  c.strokeStyle = T2; c.lineWidth = 9; c.lineCap = 'round'; for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(206, -96 + sg * 8); c.quadraticCurveTo(250, -100 + sg * 30, 236, -80 + sg * 40); c.stroke(); } c.strokeStyle = '#f0e0b0'; c.lineWidth = 4; for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(206, -96 + sg * 8); c.quadraticCurveTo(250, -100 + sg * 30, 236, -80 + sg * 40); c.stroke(); }
  // antennes : souples ou tendues droit devant (cannes)
  c.strokeStyle = T2; c.lineWidth = 5; for (const sg of [0, 1]) { c.beginPath(); c.moveTo(186 + sg * 8, -146); if (antennes > .5) c.lineTo(400 + sg * 20, -160 + sg * 10); else c.quadraticCurveTo(230 + sg * 20, -230, 290 + sg * 20, -210 + Math.sin(t * 4 + sg) * 10); c.stroke(); }
  if (aveugle > .5) { c.save(); c.translate(178, -122); c.strokeStyle = '#fff'; c.lineWidth = 4; trace(c, ell(0, 0, 22, 24), '#fffdf7', 4); c.strokeStyle = T2; c.lineWidth = 3; c.beginPath(); for (let a = 0; a < 14; a += .3) c.lineTo(Math.cos(a + t * 10) * a * 1.4, Math.sin(a + t * 10) * a * 1.4); c.stroke(); c.restore(); }
  else oeil(c, 178, -122, 22, { iris: '#1a2a1a', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: vert });
  c.restore();
}

// ---------------------------------------------------------------- ODILE, la fourmi à mâchoires-piège ; o : { ouvert 0..1 (mâchoires ouvertes à 180°), saut 0..1 (vrille) }
function fourmiPiege(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, ouvert = 1, marche = 0 } = o;
  const brun = '#8a4a20', fonce = '#4a2410';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 220);
  const pas = (i) => Math.sin(marche * 8 + i * 2.1) * 16;
  for (const [px, i] of [[-30, 0], [20, 1], [70, 2]]) patte(c, [[px, -100], [px - 40 + pas(i), -70], [px - 70 + pas(i), 0]], '#5a2a10', 8);
  const gastre = ell(-150, -120, 100, 72, -.15); trace(c, gastre, fonce); volume(c, gastre, -190, -50, 'rgba(255,255,255,.25)', 'rgba(0,0,0,.4)'); brillant(c, -170, -160, 40, 12, -.3, .35);
  trace(c, ell(-40, -110, 18, 28), brun, 7);
  const thorax = lisse([[-20, -120], [30, -150], [100, -145], [130, -120], [100, -95], [20, -92]]); trace(c, thorax, brun); volume(c, thorax, -150, -92);
  for (const [px, i] of [[20, 1], [70, 2], [110, 0]]) patte(c, [[px, -100], [px + 20 + pas(i), -60], [px + 30 + pas(i), 0]], '#6a3416', 9);
  const tete = lisse([[140, -170], [200, -180], [240, -150], [240, -110], [200, -95], [150, -105]]); trace(c, tete, brun); volume(c, tete, -180, -95);
  // mâchoires longues : fermées (parallèles, vers l'avant) ou ouvertes à plat
  const a = lerp(.08, .95, ouvert);
  for (const sg of [-1, 1]) { c.save(); c.translate(236, -134 + sg * 14); c.rotate(sg * a); c.strokeStyle = T2; c.lineWidth = 16; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.lineTo(110, 0); c.lineTo(122, sg * -18); c.stroke(); c.strokeStyle = '#b8602a'; c.lineWidth = 9; c.stroke(); c.restore(); }
  // poils déclencheurs
  if (ouvert > .5) { c.strokeStyle = '#f0d0a0'; c.lineWidth = 3; for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(240, -134 + sg * 6); c.lineTo(276, -134 + sg * 12); c.stroke(); } }
  c.strokeStyle = T2; c.lineWidth = 5; c.beginPath(); c.moveTo(190, -176); c.quadraticCurveTo(220, -260, 270, -240); c.stroke();
  oeil(c, 196, -146, 18, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: brun });
  c.restore();
}

// ---------------------------------------------------------------- MARTINE, le martinet noir (en vol, vue de dessous/profil, origine au centre)
// o : { bat (battement), bouche 0..1, masque 0..1, ailes 0..1 (repliées 0 / déployées 1) }
function martinet(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], t = 0, bouche: ob = 0, masque = 0, ailes = 1, bat = 1 } = o;
  const brun = '#3a3030', gorge = '#d8d0c8';
  c.save(); c.translate(x, y); c.scale(s, s);
  const b = Math.sin(t * 16) * .35 * bat;
  // ailes en faucille
  for (const sg of [-1, 1]) { c.save(); c.translate(0, -10); c.rotate(sg * b); c.scale(1, sg); const L = lerp(.35, 1, ailes); const aile = lisse([[30, 0], [-60, -40 * L], [-260 * L, -160 * L], [-330 * L, -170 * L], [-200 * L, -70 * L], [-40, 14]]); trace(c, aile, sg > 0 ? '#2a2424' : brun, 7); c.restore(); }
  const corps = lisse([[120, -10], [60, -40], [-60, -36], [-140, -10], [-60, 24], [60, 26]]); trace(c, corps, brun); volume(c, corps, -40, 26, 'rgba(255,255,255,.18)', 'rgba(0,0,0,.3)');
  trace(c, lisse([[-130, -6], [-220, -40], [-190, 0], [-220, 34]]), brun, 7);
  trace(c, ell(116, -6, 40, 32), brun); c.fillStyle = gorge; c.beginPath(); c.ellipse(130, 14, 20, 10, 0, 0, 7); c.fill();
  if (ob > 0) { c.fillStyle = '#8a3a3a'; c.beginPath(); c.moveTo(150, -6); c.lineTo(200, -20 * ob - 4); c.lineTo(200, 14 * ob + 4); c.closePath(); c.fill(); c.strokeStyle = T2; c.lineWidth = 4; c.stroke(); }
  else trace(c, lisse([[150, -8], [172, -2], [150, 4]]), '#222', 4);
  oeil(c, 126, -14, 13, { iris: '#1a1008', ferme: Math.max(ferme, masque * .95), rx: regard[0], ry: regard[1], trait: '#111', paupiere: brun });
  if (masque > 0) { c.save(); c.globalAlpha = masque; c.fillStyle = '#d070b0'; c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.roundRect(100, -30, 54, 24, 10); c.fill(); c.stroke(); c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- FRÉDÉRIC, le faucon pèlerin ; o : { pique 0..1 (ailes repliées, goutte), perche (posé), paupiere 0..1 (membrane) }
function faucon(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, pique = 0, gonfle = 0, membrane = 0 } = o;
  const gris = '#5a6a80', clair = '#eee8dc';
  c.save(); c.translate(x, y); c.scale(s, s);
  if (pique > .5) { // goutte : vu de profil, tête en bas
    c.rotate(Math.PI / 2 * .9);
    const g = lisse([[200, 0], [120, -60], [-120, -50], [-260, 0], [-120, 50], [120, 60]]); trace(c, g, gris); c.save(); c.clip(g); c.fillStyle = clair; c.beginPath(); c.ellipse(60, 40, 180, 30, 0, 0, 7); c.fill(); c.restore(); volume(c, g, -60, 60);
    c.save(); c.translate(160, -10); trace(c, ell(0, 0, 50, 44), '#2a3240'); c.fillStyle = clair; c.beginPath(); c.ellipse(10, 26, 30, 16, 0, 0, 7); c.fill(); trace(c, lisse([[40, -8], [78, 6], [44, 18]]), '#f0c040', 5); oeil(c, 14, -10, 14, { iris: '#2a1a10', ferme, trait: T2, paupiere: '#f0c040' }); c.restore();
    c.restore(); return;
  }
  ombreSol(c, 140);
  for (const px of [-14, 22]) patte(c, [[px, -60], [px + 4, -20], [px + 20, 0]], '#f0c040', 8);
  trace(c, lisse([[-60, -110], [-150, -40], [-120, -30], [-40, -80]]), '#4a5a70', 7);
  const k = 1 + gonfle * .12;
  const corps = lisse([[70, -260 * k], [-10, -270 * k], [-80, -210], [-90, -120], [-40, -60], [40, -60], [80, -120], [90, -200]]);
  trace(c, corps, gris); c.save(); c.clip(corps); c.fillStyle = clair; c.beginPath(); c.ellipse(50, -140, 50, 90, 0, 0, 7); c.fill(); c.strokeStyle = 'rgba(40,40,60,.55)'; c.lineWidth = 4; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(14, -190 + i * 22); c.lineTo(90, -186 + i * 22); c.stroke(); } c.restore(); volume(c, corps, -270, -60);
  trace(c, lisse([[0, -230], [-70, -200], [-110, -90], [-40, -110]]), '#4a5a70', 7);
  const tete = ell(60, -290, 54, 48); trace(c, tete, '#2a3240'); c.save(); c.clip(tete); c.fillStyle = clair; c.beginPath(); c.ellipse(80, -262, 34, 26, 0, 0, 7); c.fill(); c.restore();
  // moustache noire
  c.strokeStyle = '#1a1e28'; c.lineWidth = 12; c.lineCap = 'round'; c.beginPath(); c.moveTo(66, -284); c.quadraticCurveTo(64, -260, 54, -246); c.stroke();
  trace(c, lisse([[100, -304], [138, -290], [128, -276], [100, -280]]), '#f0c040', 5); rond(c, 108, -296, 4, '#2a2a2a');
  trace(c, ell(76, -300, 19, 19), '#f0c040', 4);
  oeil(c, 76, -300, 15, { iris: '#2a1a10', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: '#f0c040' });
  if (membrane > 0) { c.save(); c.globalAlpha = .55; c.fillStyle = '#cfe8ff'; c.beginPath(); c.ellipse(76 + (1 - membrane) * 30, -300, 16 * membrane, 17, 0, 0, 7); c.fill(); c.restore(); }
  c.restore();
}
// faucon en vol, ailes ouvertes (vu de profil), origine au centre
function fauconVol(c, x, y, s, t = 0) { c.save(); c.translate(x, y); c.scale(s, s); const b = Math.sin(t * 9) * .3; for (const sg of [-1, 1]) { c.save(); c.rotate(sg * b); c.scale(1, sg); trace(c, lisse([[40, 0], [-20, -60], [-140, -200], [-200, -190], [-110, -60], [-40, 10]]), sg > 0 ? '#4a5a70' : '#5a6a80', 7); c.restore(); } trace(c, ell(0, 0, 110, 36), '#5a6a80'); trace(c, ell(110, -6, 36, 30), '#2a3240'); trace(c, lisse([[140, -12], [170, 0], [140, 6]]), '#f0c040', 4); oeil(c, 116, -12, 10, { iris: '#2a1a10', trait: T2 }); c.restore(); }

// ---------------------------------------------------------------- accessoires
// radar automatique (cabine grise) ; flash 0..1, affiche = texte, fume 0..1
function radar(c, x, y, s, flash = 0, affiche = '', fume = 0, t = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  plein(c, '#8a8f98'); c.beginPath(); c.rect(-18, -300, 36, 300); remplir(c);
  plein(c, '#b8bcc4'); c.beginPath(); c.roundRect(-110, -470, 220, 190, 18); remplir(c);
  trace(c, ell(-40, -400, 40, 40), '#20242c'); rond(c, -40, -400, 18, '#4a5a7a'); rond(c, -48, -408, 6, '#cfe0ff');
  c.fillStyle = '#0a1a10'; c.beginPath(); c.roundRect(10, -440, 86, 60, 8); c.fill(); if (affiche) titre(c, affiche, 53, -410, affiche.length > 3 ? 22 : 34, { couleur: '#ff5050', contour: '#0a1a10', ombre: false });
  plein(c, '#f2c94c'); c.beginPath(); c.rect(-110, -300, 220, 22); remplir(c);
  if (fume > 0) for (let i = 0; i < 5; i++) { const q = (t * .6 + i / 5) % 1; c.globalAlpha = (1 - q) * fume * .7; rond(c, Math.sin(i * 3 + t) * 30, -480 - q * 200, 30 + q * 50, '#8a8a8a'); } c.globalAlpha = 1;
  if (flash > 0) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(-40, -400, 0, -40, -400, 500 * flash); g.addColorStop(0, `rgba(255,255,255,${flash})`); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.fillRect(-600, -900, 1200, 1200); c.restore(); }
  c.restore();
}
// voiture de course rouge, conducteur chien casqué
function voitureCourse(c, x, y, s, t = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  plein(c, '#d02a2a'); c.beginPath(); c.moveTo(-300, -40); c.lineTo(-280, -110); c.lineTo(-60, -120); c.lineTo(20, -170); c.lineTo(140, -170); c.lineTo(220, -110); c.lineTo(320, -90); c.lineTo(330, -40); c.closePath(); remplir(c);
  c.fillStyle = '#bfe4ff'; c.beginPath(); c.moveTo(40, -160); c.lineTo(130, -160); c.lineTo(190, -112); c.lineTo(30, -112); c.closePath(); c.fill();
  c.save(); c.translate(80, -150); trace(c, ell(0, 0, 34, 30), '#b07a4a', 5); plein(c, '#f2f2f2'); c.beginPath(); c.arc(0, -6, 36, Math.PI, 0); remplir(c); rond(c, 22, 6, 6, '#111'); c.restore();
  titre(c, '6', -150, -80, 50, { couleur: '#fff', contour: '#d02a2a', ombre: false });
  for (const wx of [-200, 220]) { c.save(); c.translate(wx, -36); c.rotate(t * 20); rond(c, 0, 0, 46, '#1a1a1a'); rond(c, 0, 0, 20, '#aaa'); c.fillStyle = '#666'; c.fillRect(-4, -20, 8, 40); c.restore(); }
  c.restore();
}
// avis de contravention (PV) : fond blanc, bandeau bleu
function pv(c, x, y, s, prenom, vitesse, ang = .04, record = null) {
  c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s);
  c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(-150, -190, 320, 420);
  c.fillStyle = '#fbfbf4'; c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.roundRect(-160, -200, 320, 420, 10); c.fill(); c.stroke();
  c.fillStyle = '#1a3a8a'; c.fillRect(-160, -200, 320, 60); titre(c, 'AVIS DE CONTRAVENTION', 0, -170, 22, { couleur: '#fff', contour: '#1a3a8a', ombre: false });
  c.strokeStyle = 'rgba(0,0,0,.15)'; c.lineWidth = 2; for (let i = 0; i < 7; i++) { c.beginPath(); c.moveTo(-130, -40 + i * 32); c.lineTo(130, -40 + i * 32); c.stroke(); }
  titre(c, prenom, 0, -100, 44, { couleur: BRUN, contour: '#fbfbf4', ombre: false });
  titre(c, vitesse, 0, 60, vitesse.length > 9 ? 30 : 44, { couleur: ROUGE, contour: '#fbfbf4', ombre: false });
  if (record) { c.save(); c.translate(20, 150); c.rotate(-.15); c.strokeStyle = ROUGE; c.lineWidth = 7; c.strokeRect(-130, -32, 260, 64); titre(c, record, 0, 0, 30, { couleur: ROUGE, contour: '#fbfbf4', ombre: false }); c.restore(); }
  c.restore();
}
