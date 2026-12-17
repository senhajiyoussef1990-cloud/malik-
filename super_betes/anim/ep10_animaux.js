// Personnages de l'épisode 10 « Les Déguisés ». Profil, tête à droite, origine sur leur support (au centre pour la seiche).

// ---------------------------------------------------------------- PHILIPPE, le phasme (sur une branche, origine = dessus de la branche) ; o : { balance, marche, couleur }
function phasme(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .4, t = 0, balance = 0, marche = 0, couleur = '#8a6a3a' } = o;
  c.save(); c.translate(x, y); c.scale(s, s);
  const sw = Math.sin(t * 2.2) * balance;
  c.translate(sw * 14, 0); c.rotate(sw * .015);
  const by = -64, L = (pts, w = 7) => { c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = T2; c.lineWidth = w + 6; c.beginPath(); pts.forEach(([a, b], i) => i ? c.lineTo(a, b) : c.moveTo(a, b)); c.stroke(); c.strokeStyle = couleur; c.lineWidth = w; c.stroke(); };
  // pattes (longues, genoux hauts)
  const ph = (i) => Math.sin(marche + i * 2) * (marche ? 12 : 0);
  for (const [bx, i] of [[-210, 0], [-80, 1], [60, 2]]) { L([[bx, by], [bx - 50 + ph(i), by - 70], [bx - 90 + ph(i), 0]], 6); L([[bx + 10, by], [bx + 60 - ph(i), by - 60], [bx + 100 - ph(i), 0]], 6); }
  // corps long et fin, avec des nœuds
  L([[-330, by + 6], [-100, by], [190, by - 4]], 20);
  for (const kx of [-260, -150, -30, 90]) { trace(c, ell(kx, by - 2, 16, 13), couleur, 5); }
  // tête, pattes avant tendues et antennes le long
  trace(c, ell(214, by - 6, 28, 17), couleur, 6);
  L([[190, by + 4], [300, by - 6], [390, by - 2]], 5); L([[236, by - 14], [330, by - 30 + Math.sin(t * 3) * 4], [420, by - 26]], 3);
  oeil(c, 224, by - 10, 8, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: couleur });
  bouche(c, 226, by + 4, 240, by + 2, sourire, 3);
  c.restore();
}

// ---------------------------------------------------------------- FERNANDE, le papillon feuille-morte (posé sur une tige, origine = point de pose) ; o : { ouvert 0..1, teinte }
function kallima(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, ouvert = 0, teinte = 0 } = o;
  c.save(); c.translate(x, y); c.scale(s, s);
  const k = ouvert;
  if (k > .02) { // ailes ouvertes vues de face : bleu vif, bande orange
    c.save(); c.translate(30, -120); const b = .3 + .7 * k * (.8 + .2 * Math.abs(Math.cos(t * 6)));
    for (const sg of [-1, 1]) { c.save(); c.scale(sg * b, 1);
      const aile = lisse([[0, -10], [80, -130], [220, -160], [250, -60], [190, 10], [120, 90], [140, 170], [40, 120]]); trace(c, aile, '#1a4ab0', 6);
      c.save(); c.clip(aile); c.fillStyle = '#ff8a1a'; c.beginPath(); c.moveTo(90, -150); c.lineTo(180, -150); c.lineTo(120, 40); c.lineTo(60, 30); c.closePath(); c.fill(); c.fillStyle = 'rgba(120,180,255,.6)'; c.beginPath(); c.ellipse(60, 90, 50, 60, 0, 0, 7); c.fill(); c.restore(); c.restore(); }
    trace(c, ell(0, 20, 14, 70), '#3a2a1a', 4); c.restore();
    c.save(); c.globalAlpha = 1 - clamp(k * 2); }
  // ailes fermées : la feuille morte
  const col = ['#a8784a', '#8a6038', '#c09060'][teinte % 3];
  const feuille = lisse([[-70, -4], [-60, -80], [-30, -170], [40, -240], [110, -230], [120, -150], [80, -70], [20, -40]]);
  trace(c, feuille, col, 6); volume(c, feuille, -240, 0);
  c.save(); c.clip(feuille); c.strokeStyle = 'rgba(70,40,20,.75)'; c.lineWidth = 5; c.beginPath(); c.moveTo(-70, -4); c.quadraticCurveTo(10, -120, 100, -220); c.stroke(); c.lineWidth = 2.5;
  for (let i = 1; i < 6; i++) { const u = i / 6, px = lerp(-70, 100, u), py = lerp(-4, -220, u) - Math.sin(u * Math.PI) * 30; c.beginPath(); c.moveTo(px, py); c.lineTo(px - 40, py - 40); c.moveTo(px, py); c.lineTo(px + 40, py + 14); c.stroke(); }
  for (let i = 0; i < 6; i++) rond(c, -30 + hash(i + teinte * 7) * 130, -200 + hash(i + 3 + teinte) * 170, 6 + hash(i + 5) * 9, 'rgba(70,90,50,.45)');
  c.restore();
  // corps, tête, antennes
  trace(c, ell(40, -40, 30, 14, -.2), '#5a4028', 5); trace(c, ell(78, -52, 15, 13), '#5a4028', 4);
  c.strokeStyle = T2; c.lineWidth = 3; c.beginPath(); c.moveTo(84, -62); c.quadraticCurveTo(120, -110, 150, -116); c.moveTo(80, -64); c.quadraticCurveTo(110, -120, 130, -130); c.stroke();
  oeil(c, 84, -54, 7, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: '#5a4028' });
  c.strokeStyle = T2; c.lineWidth = 3; for (const px of [30, 50]) { c.beginPath(); c.moveTo(px, -30); c.lineTo(px - 6, 0); c.stroke(); }
  if (k > .02) c.restore();
  c.restore();
}

// ---------------------------------------------------------------- SERGE, la chenille-serpent (sur une branche) ; o : { serpent 0..1, mange 0..1, frappe 0..1 }
function chenilleSerpent(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, serpent = 0, mange = 0, frappe = 0 } = o;
  const B = '#8a6a4a', BC = '#c8a878';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 200, .2);
  const n = 10, k = ease(serpent), f = frappe * 60;
  const pts = []; for (let i = 0; i < n; i++) { const u = i / (n - 1); const lift = Math.max(0, (u - .55) / .45); pts.push([-220 + u * 340 + lift * lift * k * (40 + f), -36 - lift * lift * k * (170 + f * .3) - Math.max(0, Math.sin(u * 6 - t * 3)) * 10 * (1 - k)]); }
  for (let i = 0; i < n; i++) { const u = i / (n - 1), lift = Math.max(0, (u - .55) / .45); const r = 32 + lift * k * 34; const [px, py] = pts[i]; trace(c, ell(px, py, r, r), i % 2 ? B : '#9a7a54', 5); if (k < .5) { c.fillStyle = BC; c.beginPath(); c.ellipse(px, py + r * .5, r * .8, r * .4, 0, 0, 7); c.fill(); } }
  for (let i = 0; i < n - 1; i++) { const [px] = pts[i]; c.fillStyle = '#5a4028'; c.beginPath(); c.ellipse(px, -4, 8, 8, 0, 0, 7); c.fill(); }
  const [hx, hy] = pts[n - 1];
  if (k > .3) { // tête de serpent dessinée sous le corps
    c.save(); c.globalAlpha = clamp((k - .3) / .4); c.translate(hx + 10, hy);
    const tete = lisse([[-70, -50], [40, -60], [110, -20], [110, 20], [40, 56], [-70, 50]]); trace(c, tete, '#b89060', 7);
    c.save(); c.clip(tete); c.strokeStyle = 'rgba(80,50,20,.5)'; c.lineWidth = 3; for (let i = 0; i < 8; i++) for (let j = 0; j < 4; j++) { c.beginPath(); c.arc(-60 + i * 22 + (j % 2) * 11, -40 + j * 26, 10, 0, Math.PI); c.stroke(); } c.restore();
    for (const sg of [-1, 1]) { rond(c, 30, sg * 28, 22, '#1a1a1a'); rond(c, 22, sg * 28 - 8, 8, '#fff'); c.strokeStyle = '#d8b070'; c.lineWidth = 5; c.beginPath(); c.arc(30, sg * 28, 24, 0, 7); c.stroke(); }
    c.restore();
  } else { // vraie petite tête de chenille
    c.save(); c.translate(hx + 30, hy + 4 + Math.sin(t * 12) * 3 * mange); trace(c, ell(0, 0, 26, 24), '#5a4028', 5);
    oeil(c, 6, -6, 7, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: '#5a4028' }); bouche(c, 8, 12, 22, 10, sourire, 3); c.restore();
  }
  c.restore();
}

// ---------------------------------------------------------------- ROLAND, le poisson-pierre (au fond) ; o : { epines 0..1, aspire 0..1, algue }
function poissonPierre(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = -.2, t = 0, epines = 0, aspire = 0, chapeau = 0 } = o;
  const col = '#8a7a5a';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 260);
  // épines dorsales
  if (epines > 0) for (let i = 0; i < 9; i++) { const px = -170 + i * 36, h = (40 + (i % 3) * 14) * epines; c.fillStyle = '#c8b8a0'; c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.moveTo(px - 8, -150 + Math.abs(px) * .12); c.lineTo(px + 2, -150 - h + Math.abs(px) * .12); c.lineTo(px + 10, -150 + Math.abs(px) * .12); c.closePath(); c.fill(); c.stroke(); if (epines > .5) rond(c, px + 2, -150 - h + Math.abs(px) * .12, 5, '#a03aa0'); }
  // corps bosselé
  const pts = []; for (let i = 0; i < 26; i++) { const a = i / 26 * Math.PI * 2, r = 1 + (hash(i * 3.3) - .5) * .16; pts.push([Math.cos(a) * 240 * r, -80 + Math.sin(a) * 92 * r * (Math.sin(a) > 0 ? .85 : 1)]); }
  const corps = lisse(pts); trace(c, corps, col); volume(c, corps, -170, 0);
  c.save(); c.clip(corps); for (let i = 0; i < 30; i++) rond(c, -230 + hash(i) * 460, -170 + hash(i + 9) * 170, 8 + hash(i + 4) * 20, i % 3 ? 'rgba(90,110,60,.45)' : 'rgba(160,120,90,.5)'); c.restore();
  // nageoire pectorale en éventail
  c.save(); c.translate(-20, -40); c.rotate(.2 + Math.sin(t * 1.5) * .05); trace(c, lisse([[0, 0], [-120, 40], [-140, 80], [-40, 60]]), '#9a8a6a', 5); c.restore();
  // bouche tournée vers le haut
  if (aspire > 0) { c.fillStyle = '#3a1a1a'; c.beginPath(); c.ellipse(210, -120, 40 * aspire + 6, 50 * aspire + 4, -.6, 0, 7); c.fill(); c.strokeStyle = T2; c.lineWidth = 6; c.stroke(); }
  else { c.strokeStyle = T2; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); c.moveTo(150, -110); c.quadraticCurveTo(200, -120 - sourire * 20, 236, -150); c.stroke(); }
  // yeux sur le dessus
  trace(c, ell(120, -172, 26, 22), col, 5);
  oeil(c, 124, -176, 13, { iris: '#c84a2a', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: col });
  if (chapeau) { c.strokeStyle = '#3a9a4a'; c.lineWidth = 10; c.lineCap = 'round'; c.beginPath(); c.moveTo(40, -168); c.quadraticCurveTo(50 + Math.sin(t * 2) * 20, -260, 20 + Math.sin(t * 2) * 30, -320); c.stroke(); }
  c.restore();
}

// ---------------------------------------------------------------- NICOLE, l'ibijau (dressé au bout d'une branche cassée, origine = bout de la branche) ; o : { yeux 0..1, gueule 0..1, chante }
function ibijau(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], t = 0, yeux = 0, gueule = 0 } = o;
  const G = '#8a8478', GF = '#5a5448';
  c.save(); c.translate(x, y); c.scale(s, s);
  const corps = lisse([[-46, 0], [-58, -120], [-46, -240], [-20, -330], [14, -350], [40, -320], [52, -220], [48, -100], [30, 0]]);
  trace(c, corps, G); volume(c, corps, -350, 0);
  c.save(); c.clip(corps); c.strokeStyle = 'rgba(50,40,30,.5)'; c.lineWidth = 3; for (let i = 0; i < 26; i++) { const py = -20 - i * 13; c.beginPath(); c.moveTo(-60, py + Math.sin(i) * 4); c.quadraticCurveTo(0, py - 6, 60, py + Math.cos(i) * 4); c.stroke(); } for (let i = 0; i < 20; i++) rond(c, -40 + hash(i) * 80, -320 + hash(i + 2) * 300, 3 + hash(i + 3) * 4, 'rgba(30,25,20,.45)'); c.restore();
  // bec vers le ciel (petit) et grande bouche cachée
  if (gueule > 0) { c.save(); c.translate(24, -312); c.fillStyle = '#c86a7a'; c.strokeStyle = T2; c.lineWidth = 6; c.beginPath(); c.ellipse(0, 0, 30 + 40 * gueule, 6 + 34 * gueule, -.15, 0, 7); c.fill(); c.stroke(); c.fillStyle = '#7a2a3a'; c.beginPath(); c.ellipse(0, 4, 18 + 26 * gueule, 3 + 20 * gueule, -.15, 0, 7); c.fill(); c.restore(); }
  trace(c, lisse([[0, -346], [10, -390], [22, -346]]), GF, 4);
  // yeux : fentes (fermés) ou énormes yeux jaunes
  for (const [ex, sz] of [[10, 1], [36, .8]]) {
    if (yeux > .05) { const r = 26 * sz * yeux; rond(c, ex, -268, r + 3, T2); rond(c, ex, -268, r, '#f8d020'); rond(c, ex + regard[0] * 6, -268 + regard[1] * 6, r * .45, '#1a1008'); rond(c, ex - r * .3, -268 - r * .3, r * .18, '#fff'); }
    else { c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.moveTo(ex - 14 * sz, -268); c.lineTo(ex + 14 * sz, -268); c.stroke(); rond(c, ex, -268, 3, '#f8d020'); }
  }
  c.restore();
}

// ---------------------------------------------------------------- SIMONE, la seiche (nage, origine au centre) ; o : { motif:'raye'|'sable'|'algue'|'nuages'|'cailloux', camo 0..1, fond (couleur à imiter) }
function seiche(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, motif = 'raye', camo = 0, fond = '#d8c8a0', bosses = 0 } = o;
  const base = { raye: '#a8745a', sable: '#d8c8a0', algue: '#6a8a4a', nuages: '#b8886a', cailloux: '#8a8478' }[motif] || '#a8745a';
  c.save(); c.translate(x, y); c.scale(s, s); c.globalAlpha *= 1 - camo * .82;
  // nageoire ondulante tout autour du manteau
  c.save(); c.fillStyle = 'rgba(240,230,210,.8)'; c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); for (let i = 0; i <= 40; i++) { const u = i / 40, a = Math.PI * u; c.lineTo(-100 - Math.cos(a) * 190, -Math.sin(a) * 84 - 12 - Math.sin(u * 20 - t * 8) * 7); } for (let i = 40; i >= 0; i--) { const u = i / 40, a = Math.PI * u; c.lineTo(-100 - Math.cos(a) * 190, Math.sin(a) * 84 + 12 + Math.sin(u * 20 - t * 8) * 7); } c.closePath(); c.fill(); c.stroke(); c.restore();
  // manteau
  const corps = ell(-100, 0, 180, 76); trace(c, corps, base); volume(c, corps, -76, 76);
  c.save(); c.clip(corps);
  if (motif === 'raye') { c.strokeStyle = 'rgba(30,20,20,.7)'; c.lineWidth = 12; for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(-260 + i * 40, -80); c.quadraticCurveTo(-250 + i * 40, 0, -270 + i * 40, 80); c.stroke(); } c.fillStyle = 'rgba(255,255,255,.4)'; c.fillRect(-280, -10, 340, 10); }
  if (motif === 'nuages') for (let i = 0; i < 4; i++) { const q = ((t * .9 + i / 4) % 1); c.fillStyle = 'rgba(30,20,30,.6)'; c.beginPath(); c.ellipse(60 - q * 380, 0, 26, 90, .2, 0, 7); c.fill(); }
  if (motif === 'sable') for (let i = 0; i < 60; i++) rond(c, -280 + hash(i) * 360, -70 + hash(i + 1) * 140, 3, 'rgba(120,100,70,.5)');
  if (motif === 'cailloux') for (let i = 0; i < 12; i++) rond(c, -260 + hash(i) * 330, -60 + hash(i + 1) * 120, 14 + hash(i + 2) * 12, 'rgba(60,60,60,.35)');
  if (motif === 'algue') for (let i = 0; i < 14; i++) rond(c, -260 + hash(i) * 330, -60 + hash(i + 1) * 120, 8, 'rgba(40,80,30,.5)');
  c.restore();
  if (bosses > 0 || motif === 'algue') { const b = Math.max(bosses, motif === 'algue' ? 1 : 0); for (let i = 0; i < 10; i++) { const px = -250 + i * 32; c.fillStyle = base; c.strokeStyle = T2; c.lineWidth = 3; c.beginPath(); c.moveTo(px - 8, -70 + Math.abs(px + 100) * .08); c.lineTo(px, -70 - 26 * b + Math.abs(px + 100) * .08); c.lineTo(px + 8, -70 + Math.abs(px + 100) * .08); c.fill(); c.stroke(); } }
  // tête
  const tete = ell(110, 0, 56, 46); trace(c, tete, base); volume(c, tete, -46, 46);
  // bras
  for (let i = 0; i < 4; i++) { const yy = -20 + i * 13; c.strokeStyle = T2; c.lineWidth = 16; c.lineCap = 'round'; c.beginPath(); c.moveTo(150, yy); c.quadraticCurveTo(210, yy + Math.sin(t * 3 + i) * 10, 250 - i * 6, yy + (i - 1.5) * 8 + Math.sin(t * 2 + i) * 8); c.stroke(); c.strokeStyle = base; c.lineWidth = 10; c.stroke(); }
  // œil à pupille en W
  rond(c, 100, -22, 20, '#f4e8b0'); c.strokeStyle = T2; c.lineWidth = 3; c.stroke();
  if (ferme > .5) { c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.moveTo(82, -22); c.lineTo(118, -22); c.stroke(); }
  else { c.save(); c.translate(100 + regard[0] * 4, -22 + regard[1] * 4); c.strokeStyle = '#1a1008'; c.lineWidth = 6; c.lineJoin = 'round'; c.beginPath(); c.moveTo(-12, -4); c.lineTo(-6, 6); c.lineTo(0, -2); c.lineTo(6, 6); c.lineTo(12, -4); c.stroke(); c.restore(); }
  c.restore();
}
