// Personnages de l'épisode 5 « Les Empoisonneurs ». Même style ; profil, tête à droite, origine au sol.
// o commun : { ferme, regard:[x,y], sourire, t }

// ---------------------------------------------------------------- LAURENT, le loris lent (assis sur une branche ; origine = sous les fesses)
// o : { bras 0..1 (bras levés au-dessus de la tête), leche 0..1 (lèche le coude), dents 0..1, glande 0..1 (glande qui brille) }
function loris(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.3, .1], sourire = .5, t = 0, bras = 0, leche = 0, dents = 0, glande = 0 } = o;
  const poil = '#c89a68', fonce = '#7a4a28', clair = '#f0dcc0';
  c.save(); c.translate(x, y); c.scale(s, s);
  // corps (boule assise)
  const corps = lisse([[60, -260], [-20, -280], [-100, -230], [-120, -120], [-90, -20], [0, 0], [90, -30], [110, -140]]);
  trace(c, corps, poil); volume(c, corps, -280, 0);
  c.save(); c.clip(corps); c.fillStyle = clair; c.beginPath(); c.ellipse(40, -110, 60, 100, 0, 0, 7); c.fill(); c.fillStyle = 'rgba(90,50,20,.55)'; c.fillRect(-20, -290, 26, 200); c.restore();
  // pattes arrière qui tiennent la branche
  trace(c, ell(-40, -10, 60, 30), poil, 7); trace(c, ell(60, -8, 40, 22), fonce, 6);
  // bras : levé (posture défensive) ou plié
  const bras1 = (sg, k) => { c.save(); c.translate(sg > 0 ? 90 : -75, -200); const a = sg < 0 ? lerp(.5, 2.45, ease(k)) : lerp(-.4, -2.45, ease(k)); c.rotate(a); trace(c, lisse([[-16, 0], [16, 0], [18, 130], [-12, 130]]), poil, 7); trace(c, ell(2, 142, 22, 16), fonce, 6); if (sg > 0 && glande > 0) { c.save(); c.globalAlpha = glande; const g = c.createRadialGradient(0, 60, 0, 0, 60, 40); g.addColorStop(0, 'rgba(255,240,120,1)'); g.addColorStop(1, 'rgba(255,200,60,0)'); c.fillStyle = g; c.fillRect(-50, 10, 100, 100); rond(c, 0, 60, 10, '#fff4a0'); c.restore(); } c.restore(); };
  bras1(-1, bras); bras1(1, Math.max(bras, leche * .55));
  // tête ronde, gros yeux cerclés
  c.save(); c.translate(40, -300); c.rotate(leche * .35);
  const tete = ell(0, 0, 86, 78); trace(c, tete, poil); volume(c, tete, -78, 78);
  for (const sg of [-1, 1]) trace(c, ell(sg * 64, -54, 18, 16), fonce, 5);
  c.save(); c.clip(tete); c.fillStyle = clair; c.fillRect(-8, -80, 16, 160); c.restore();
  for (const sg of [-1, 1]) { trace(c, ell(sg * 36, -8, 34, 36), '#6a3a1a', 5); oeil(c, sg * 36, -8, 27, { iris: '#c86a10', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: poil }); }
  trace(c, ell(0, 34, 14, 10), '#3a2010', 4);
  if (dents > 0) { c.fillStyle = '#3a1010'; c.beginPath(); c.ellipse(0, 54, 22 * dents, 14 * dents, 0, 0, 7); c.fill(); c.fillStyle = '#fff'; for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(sg * 14, 44); c.lineTo(sg * 8, 58); c.lineTo(sg * 4, 44); c.fill(); } }
  else bouche(c, -16, 50, 16, 50, sourire, 4);
  if (leche > 0) { c.fillStyle = '#e8708a'; c.beginPath(); c.ellipse(16, 62, 12, 18 * leche, .5, 0, 7); c.fill(); }
  c.restore(); c.restore();
}

// ---------------------------------------------------------------- PIERROT, le pitohui bicolore (orange et noir)
function pitohui(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, chante = 0, vol = 0 } = o;
  const orange = '#e07a1a', noir = '#1a1414';
  c.save(); c.translate(x, y); c.scale(s, s); if (vol < .5) ombreSol(c, 140);
  for (const px of [-14, 18]) patte(c, [[px, -60], [px + 6, -20], [px + 20, 0]], '#4a4a50', 7);
  trace(c, lisse([[-80, -120], [-190, -110], [-196, -86], [-86, -88]]), noir, 7);
  const corps = lisse([[60, -180], [0, -200], [-80, -170], [-110, -115], [-70, -60], [20, -50], [85, -85], [100, -140]]);
  trace(c, corps, orange); volume(c, corps, -200, -50);
  c.save(); c.translate(-20, -145); c.rotate(-vol * (1 + Math.sin(t * 30) * .4)); trace(c, lisse([[40, 0], [-40, -12], [-120, 14], [-30, 38]]), noir, 7); c.restore();
  const tete = ell(92, -188, 54, 48); trace(c, tete, noir); brillant(c, 80, -215, 20, 8, -.3, .3);
  const ouv = chante * (.5 + .5 * Math.abs(Math.sin(t * 12)));
  trace(c, lisse([[132, -204], [190, -192 - ouv * 10], [134, -186]]), '#222', 6); if (ouv > .05) trace(c, lisse([[134, -184], [186, -176 + ouv * 14], [134, -172]]), '#222', 6);
  oeil(c, 104, -198, 16, { iris: '#c84a10', ferme, rx: regard[0], ry: regard[1], trait: '#000', paupiere: noir });
  c.restore();
}

// ---------------------------------------------------------------- PATRICE, l'ornithorynque
// o : { nage 0..1, eperon 0..1 (éperon mis en évidence), goutte 0..1, oeuf 0..1 }
function ornithorynque(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, nage = 0, eperon = 0, goutte = 0 } = o;
  const brun = '#7a5234', fonce = '#4a3020', bec = '#3a3a3e';
  c.save(); c.translate(x, y); c.scale(s, s); if (nage < .5) ombreSol(c, 260);
  const bat = Math.sin(t * 10) * 18 * nage;
  // queue de castor
  trace(c, ell(-230, -60, 100, 34, -.1), fonce);
  const corps = lisse([[140, -120], [60, -160], [-80, -160], [-170, -110], [-170, -50], [-80, -20], [60, -20], [150, -50]]);
  trace(c, corps, brun); volume(c, corps, -160, -20);
  c.save(); c.clip(corps); const r = rng(3); for (let i = 0; i < 120; i++) { const px = -170 + r() * 320, py = -160 + r() * 140; c.strokeStyle = 'rgba(255,220,180,.2)'; c.lineWidth = 3; c.beginPath(); c.moveTo(px, py); c.lineTo(px - 12, py + 6); c.stroke(); } c.restore();
  // pattes palmées arrière + éperon
  c.save(); c.translate(-110, -30); c.rotate(bat * .01); trace(c, lisse([[-30, -20], [30, -20], [50, 20], [-40, 24]]), fonce, 7);
  if (eperon > 0 || true) { c.save(); c.translate(22, -6); c.rotate(.5); plein(c, '#e8e0c8'); c.beginPath(); c.moveTo(0, -9); c.lineTo(40 + eperon * 24, 0); c.lineTo(0, 9); c.closePath(); remplir(c); c.restore(); if (goutte > 0) { c.save(); c.globalAlpha = goutte; c.fillStyle = '#b0f070'; c.strokeStyle = '#2a6a10'; c.lineWidth = 4; c.translate(56, 18 + (t * 30 % 20)); c.beginPath(); c.moveTo(0, -14); c.quadraticCurveTo(10, 0, 0, 8); c.quadraticCurveTo(-10, 0, 0, -14); c.fill(); c.stroke(); c.restore(); } }
  c.restore();
  trace(c, lisse([[60, -40], [100, -40], [120, 0 - bat], [50, 4 - bat]]), fonce, 7);
  // tête + bec de canard
  trace(c, ell(150, -100, 60, 52), brun);
  const b = lisse([[180, -120], [300, -116], [330, -96], [300, -78], [180, -78]]); trace(c, b, bec); brillant(c, 260, -108, 40, 6, 0, .3);
  rond(c, 290, -104, 4, '#111'); rond(c, 304, -104, 4, '#111');
  oeil(c, 160, -118, 15, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: brun });
  bouche(c, 196, -84, 240, -82, sourire, 4);
  c.restore();
}

// ---------------------------------------------------------------- BERTRAND, le coléoptère bombardier (orange et noir) ; o : { jet 0..1, angleJet, gluant 0..1, marche }
function bombardier(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, jet = 0, angleJet = 0, gluant = 0, marche = 0 } = o;
  const orange = '#e0702a', noir = '#1a1a2a';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 200);
  const pas = (i) => Math.sin(marche * 8 + i * 2.1) * 14;
  for (const [px, i] of [[-60, 0], [0, 1], [60, 2]]) patte(c, [[px, -60], [px - 30 + pas(i), -30], [px - 40 + pas(i), 0]], '#c86020', 8);
  // élytres noir-bleu
  const ely = lisse([[60, -150], [-40, -170], [-150, -140], [-190, -80], [-150, -40], [-20, -36], [60, -60], [90, -110]]);
  trace(c, ely, noir); c.save(); c.clip(ely); const g = c.createLinearGradient(0, -170, 0, -40); g.addColorStop(0, 'rgba(90,110,200,.5)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(-200, -180, 300, 150); c.strokeStyle = 'rgba(120,140,220,.35)'; c.lineWidth = 3; for (let i = 0; i < 4; i++) { c.beginPath(); c.moveTo(70, -150 + i * 26); c.quadraticCurveTo(-60, -170 + i * 30, -180, -90 + i * 12); c.stroke(); } c.restore();
  brillant(c, -40, -145, 60, 12, -.1, .35);
  for (const [px, i] of [[-30, 1], [30, 2], [80, 0]]) patte(c, [[px, -55], [px + 14 + pas(i), -26], [px + 24 + pas(i), 0]], '#e07a30', 9);
  // thorax et tête oranges
  trace(c, ell(110, -100, 46, 42), orange); trace(c, ell(175, -96, 44, 38), orange); volume(c, ell(175, -96, 44, 38), -134, -58);
  for (const sg of [0, 1]) { c.strokeStyle = T2; c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.moveTo(195 + sg * 8, -126); c.quadraticCurveTo(240 + sg * 20, -190, 280 + sg * 10, -170); c.stroke(); }
  oeil(c, 188, -108, 16, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: orange });
  bouche(c, 196, -80, 214, -78, sourire, 4);
  if (jet > 0) { c.save(); c.translate(-188, -84); c.rotate(Math.PI + angleJet); for (let i = 0; i < 9; i++) { const q = ((t * 9 + i / 9) % 1), L = 380 * jet; c.globalAlpha = (1 - q) * .85; const px = q * L, py = Math.sin(q * 12 + i) * 18 * q; c.fillStyle = i % 2 ? '#fff6c8' : '#ffd070'; c.beginPath(); c.arc(px, py, 14 + q * 40, 0, 7); c.fill(); } c.restore(); }
  if (gluant > 0) { c.save(); c.globalAlpha = gluant * .7; c.fillStyle = '#b8e070'; for (let i = 0; i < 7; i++) { c.beginPath(); c.ellipse(-150 + i * 50, -150 + (i % 2) * 30, 22, 30 + ((t * 40 + i * 13) % 30), 0, 0, 7); c.fill(); } c.restore(); }
  c.restore();
}
// crapaud (prédateur) ; o : { bouche 0..1, vomit 0..1, degout 0..1 }
function crapaud(c, x, y, s, o = {}) {
  const { ferme = 0, t = 0, bouche: ob = 0, degout = 0 } = o, col = '#8a8a4a';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 280);
  trace(c, lisse([[-200, -40], [-260, 0], [-120, 0]]), '#6a6a38', 7);
  const corps = lisse([[200, -150], [80, -230], [-120, -220], [-230, -120], [-210, -30], [-60, 0], [120, -10], [220, -60]]);
  trace(c, corps, col); volume(c, corps, -230, 0); c.save(); c.clip(corps); for (let i = 0; i < 40; i++) rond(c, -200 + hash(i) * 400, -220 + hash(i + 4) * 200, 6 + hash(i + 1) * 10, 'rgba(90,80,30,.5)'); c.restore();
  trace(c, lisse([[120, -40], [170, -40], [200, 0], [100, 0]]), '#7a7a40', 7);
  const ouv = ob * 70; c.fillStyle = '#7a1a2a'; c.beginPath(); c.moveTo(240, -100); c.quadraticCurveTo(200, -100 + ouv, 90, -80 + ouv * .3); c.lineTo(90, -90); c.closePath(); c.fill(); c.strokeStyle = T2; c.lineWidth = 7; c.stroke();
  for (const dx of [0, 60]) { trace(c, ell(100 + dx, -230, 36, 34), col); oeil(c, 100 + dx, -236, 24, { iris: '#b8801a', ferme: Math.max(ferme, degout * .5), trait: T2, paupiere: col, rx: .4 }); }
  if (degout > 0) { c.save(); c.globalAlpha = degout; c.fillStyle = 'rgba(120,200,90,.6)'; c.beginPath(); c.ellipse(60, -140, 120, 70, 0, 0, 7); c.fill(); c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- CORINNE, le cône géographique (coquille + siphon) ; o : { entonnoir 0..1, harpon 0..1 }
function cone(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, entonnoir = 0, harpon = 0 } = o;
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 230);
  // pied (chair rose-brun)
  trace(c, lisse([[-200, -10], [200, -20], [240, 0], [-220, 6]]), '#c89a8a', 7);
  // coquille conique couchée : spire à gauche, ouverture vers le bas
  const co = lisse([[-260, -70], [-200, -120], [0, -170], [200, -150], [250, -90], [210, -30], [0, -20], [-200, -40]]);
  trace(c, co, '#f2e2c0'); c.save(); c.clip(co);
  const r = rng(21); c.fillStyle = '#8a4a2a'; for (let i = 0; i < 26; i++) { c.beginPath(); c.ellipse(-220 + r() * 460, -160 + r() * 140, 20 + r() * 40, 8 + r() * 20, r() * 3, 0, 7); c.fill(); }
  c.strokeStyle = 'rgba(90,40,20,.6)'; c.lineWidth = 3; for (let i = 0; i < 8; i++) { c.beginPath(); c.moveTo(-260, -90 + i * 4); c.lineTo(-180 + i * 10, -150 + i * 16); c.stroke(); }
  c.restore(); volume(c, co, -170, -20, 'rgba(255,255,255,.4)', 'rgba(60,30,10,.3)');
  // siphon + yeux sur tentacules
  c.strokeStyle = T2; c.lineWidth = 22; c.lineCap = 'round'; c.beginPath(); c.moveTo(220, -60); c.quadraticCurveTo(290, -120, 300 + Math.sin(t * 2) * 10, -170); c.stroke(); c.strokeStyle = '#d0907a'; c.lineWidth = 12; c.stroke();
  for (const dx of [0, 30]) { c.strokeStyle = T2; c.lineWidth = 8; c.beginPath(); c.moveTo(230 + dx, -30); c.lineTo(250 + dx, -90); c.stroke(); oeil(c, 252 + dx, -96, 12, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: '#c89a8a' }); }
  // bouche-entonnoir (rostre qui s'ouvre comme un filet)
  if (entonnoir > 0) { c.save(); c.translate(250, -60); plein(c, 'rgba(220,140,150,.85)'); c.beginPath(); c.moveTo(0, -10); c.lineTo(160 * entonnoir, -90 * entonnoir); c.quadraticCurveTo(190 * entonnoir, 0, 160 * entonnoir, 80 * entonnoir); c.lineTo(0, 10); c.closePath(); remplir(c); c.restore(); }
  if (harpon > 0) { c.save(); c.translate(250, -10); c.strokeStyle = T2; c.lineWidth = 12; c.beginPath(); c.moveTo(0, 0); c.lineTo(280 * harpon, -10); c.stroke(); c.strokeStyle = '#f4f0e0'; c.lineWidth = 6; c.stroke(); plein(c, '#f4f0e0'); c.beginPath(); c.moveTo(280 * harpon + 30, -10); c.lineTo(280 * harpon - 6, -26); c.lineTo(280 * harpon - 6, 6); c.closePath(); remplir(c); c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- DOROTHÉE, la grenouille dorée (jaune vif) ; o : { serviette 0..1, terne 0..1 (perd sa couleur) }
function grenouilleDoree(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.4, .1], sourire = .5, t = 0, serviette = 0, terne = 0, saut = 0 } = o;
  const jaune = terne > 0 ? lerpCouleur('#ffd21a', '#c8c0a0', terne) : '#ffd21a';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 200);
  // pattes arrière pliées
  trace(c, lisse([[-120, -40], [-200, -60], [-230, -10], [-140, 0], [-60, -10]]), jaune, 8);
  for (let i = 0; i < 3; i++) rond(c, -230 + i * 24, 2, 9, jaune);
  const corps = lisse([[120, -150], [20, -170], [-110, -140], [-150, -80], [-100, -30], [40, -30], [130, -60]]);
  trace(c, corps, jaune); volume(c, corps, -170, -30, 'rgba(255,255,255,.55)', 'rgba(160,100,0,.3)'); brillant(c, -20, -140, 70, 14, -.1, .55);
  trace(c, lisse([[80, -40], [110, -40], [130, 0], [70, 0]]), jaune, 7); for (let i = 0; i < 3; i++) rond(c, 80 + i * 22, 2, 9, jaune);
  // tête
  trace(c, ell(140, -110, 70, 52), jaune); volume(c, ell(140, -110, 70, 52), -162, -58, 'rgba(255,255,255,.5)', 'rgba(160,100,0,.3)');
  trace(c, ell(130, -160, 32, 30), jaune);
  oeil(c, 132, -166, 24, { iris: '#1a1a1a', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: jaune });
  bouche(c, 150, -88, 206, -96, sourire, 5);
  if (serviette > 0) { c.save(); c.globalAlpha = serviette; plein(c, '#fff'); c.beginPath(); c.moveTo(120, -70); c.lineTo(190, -70); c.lineTo(160, -20); c.closePath(); remplir(c); c.restore(); }
  c.restore();
}
function lerpCouleur(a, b, k) { const p = (h) => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)); const A = p(a), B = p(b); return `rgb(${A.map((v, i) => Math.round(lerp(v, B[i], k))).join(',')})`; }
// étiquette de flacon de produit dangereux, avec têtes de mort ; k = nombre de têtes (0..5)
function teteMort(c, x, y, r, col = '#fff') { c.save(); c.translate(x, y); c.fillStyle = col; c.strokeStyle = BRUN; c.lineWidth = r * .14; c.beginPath(); c.arc(0, -r * .15, r * .8, Math.PI * .85, Math.PI * 2.15); c.lineTo(r * .45, r * .7); c.lineTo(-r * .45, r * .7); c.closePath(); c.fill(); c.stroke(); rond(c, -r * .3, -r * .1, r * .22, BRUN); rond(c, r * .3, -r * .1, r * .22, BRUN); c.restore(); }
function flacon(c, x, y, s, contenu, coul = '#7ad07a') {
  c.save(); c.translate(x, y); c.scale(s, s);
  c.fillStyle = 'rgba(200,240,255,.35)'; c.strokeStyle = BRUN; c.lineWidth = 8; c.beginPath(); c.roundRect(-110, -300, 220, 300, 30); c.fill(); c.stroke();
  plein(c, '#5a3a2a'); c.beginPath(); c.roundRect(-60, -350, 120, 56, 10); remplir(c);
  c.save(); c.beginPath(); c.roundRect(-104, -294, 208, 288, 26); c.clip(); c.fillStyle = coul + '55'; c.fillRect(-110, -150, 220, 150); if (contenu) contenu(c); c.restore();
  c.restore();
}
