// Personnages de l'épisode 12 « Les Bruyants ». Profil, tête à droite. Origine au sol, au centre pour les nageurs, au siège pour le singe.

// ---------------------------------------------------------------- CORALIE, la grenouille coqui ; o : { gonfle 0..1 (sac vocal), couronne }
function coqui(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .6, t = 0, gonfle = 0, couronne = 0 } = o;
  const B = '#a8784a', BC = '#d8b080';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 110);
  // patte arrière repliée
  trace(c, lisse([[-90, -10], [-110, -60], [-40, -70], [-10, -20], [-60, 0]]), B, 6);
  trace(c, lisse([[-70, 0], [-20, -6], [10, 0], [-20, 6]]), B, 5);
  for (const dx of [0, 12, 24]) rond(c, 4 + dx, 2, 7, BC);
  // corps
  const corps = lisse([[-110, -40], [-60, -110], [40, -120], [110, -90], [130, -50], [90, -20], [-40, -14]]); trace(c, corps, B); volume(c, corps, -120, -14);
  for (const [px, py] of [[-40, -90], [10, -100], [-70, -60]]) rond(c, px, py, 8, 'rgba(90,50,20,.35)');
  // sac vocal
  if (gonfle > 0) { const r = 20 + 60 * gonfle; c.save(); c.globalAlpha = .95; trace(c, ell(110, -20 + r * .3, r, r * .9), '#f0e0b0', 5); c.fillStyle = 'rgba(255,255,255,.45)'; c.beginPath(); c.ellipse(96, -30, r * .35, r * .25, -.4, 0, 7); c.fill(); c.restore(); }
  // patte avant
  c.strokeStyle = T2; c.lineWidth = 16; c.lineCap = 'round'; c.beginPath(); c.moveTo(60, -40); c.lineTo(70, -2); c.stroke(); c.strokeStyle = B; c.lineWidth = 9; c.stroke(); for (const dx of [-10, 6, 20]) rond(c, 70 + dx, 0, 7, BC);
  // œil
  trace(c, ell(60, -118, 30, 30), B, 5);
  oeil(c, 64, -120, 22, { iris: '#2a1a0a', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: B });
  bouche(c, 80, -60, 128, -58, sourire, 4);
  if (couronne > 0) { c.save(); c.globalAlpha = couronne; plein(c, '#f4d040'); c.beginPath(); c.moveTo(20, -140); c.lineTo(20, -180); c.lineTo(40, -160); c.lineTo(56, -190); c.lineTo(72, -160); c.lineTo(92, -180); c.lineTo(92, -140); c.closePath(); remplir(c); c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- CYRIL, la cigale (vue de profil, posée, origine au centre) ; o : { vibre 0..1, larve 0..1, coupe }
function cigale(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], t = 0, vibre = 0, larve = 0, coupe = 0 } = o;
  const N = '#4a4a2a', V = '#7a8a3a';
  c.save(); c.translate(x, y); c.scale(s, s);
  if (larve > .5) {
    const L = lisse([[-120, 0], [-100, -50], [40, -60], [110, -30], [110, 20], [40, 40], [-100, 30]]); trace(c, L, '#e8d0a0'); c.save(); c.clip(L); c.strokeStyle = 'rgba(120,80,40,.4)'; c.lineWidth = 4; for (let i = -80; i < 60; i += 26) { c.beginPath(); c.moveTo(i, -70); c.lineTo(i, 50); c.stroke(); } c.restore();
    for (let i = 0; i < 2; i++) { c.save(); c.translate(70 + i * 20, 30); c.rotate(.5); trace(c, ell(0, 20, 14, 30), '#d0a870', 4); c.restore(); }
    oeil(c, 86, -20, 10, { iris: '#3a1a0a', ferme, trait: T2, paupiere: '#e8d0a0' });
    c.restore(); return;
  }
  const v = Math.sin(t * 60) * 3 * vibre;
  // pattes
  for (const [px, a] of [[-10, .4], [30, .2], [70, -.1]]) { c.strokeStyle = T2; c.lineWidth = 8; c.beginPath(); c.moveTo(px, 20); c.lineTo(px + 10, 60); c.lineTo(px + 30 * a + 10, 80); c.stroke(); }
  // abdomen
  c.save(); c.translate(v, 0);
  const ab = lisse([[-170, 0], [-130, -40], [-20, -50], [20, -30], [20, 30], [-60, 40], [-150, 20]]); trace(c, ab, N); volume(c, ab, -50, 40);
  c.save(); c.clip(ab); c.strokeStyle = 'rgba(200,200,120,.35)'; c.lineWidth = 5; for (let i = -150; i < 10; i += 26) { c.beginPath(); c.moveTo(i, -60); c.lineTo(i, 50); c.stroke(); } c.restore();
  // cymbale
  plein(c, vibre > .3 && Math.sin(t * 60) > 0 ? '#f0e8a0' : '#c8c080'); c.beginPath(); c.ellipse(-20, -10, 22, 26, 0, 0, 7); remplir(c);
  if (coupe > 0) { c.save(); c.globalAlpha = coupe; c.fillStyle = 'rgba(255,255,255,.7)'; c.beginPath(); c.ellipse(-90, 0, 60, 26, 0, 0, 7); c.fill(); c.strokeStyle = ROUGE; c.lineWidth = 4; c.setLineDash([8, 8]); c.stroke(); c.restore(); }
  c.restore();
  // thorax + tête
  const th = lisse([[0, -50], [80, -60], [130, -40], [140, 10], [110, 40], [10, 40]]); trace(c, th, V); volume(c, th, -60, 40);
  c.strokeStyle = '#2a3a1a'; c.lineWidth = 5; c.beginPath(); c.moveTo(30, -50); c.quadraticCurveTo(70, -20, 40, 30); c.stroke();
  // ailes transparentes
  c.save(); c.fillStyle = 'rgba(220,240,255,.45)'; c.strokeStyle = T2; c.lineWidth = 4; const fl = Math.sin(t * 40) * .03 * vibre;
  for (const [dy, l] of [[-6, 260], [10, 220]]) { c.save(); c.translate(60, -54 + dy); c.rotate(.08 + fl); c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(-l * .5, -40, -l, 6); c.quadraticCurveTo(-l * .5, 40, 0, 14); c.closePath(); c.fill(); c.stroke(); c.strokeStyle = 'rgba(60,60,40,.5)'; c.lineWidth = 2; for (let i = 1; i < 5; i++) { c.beginPath(); c.moveTo(-l * .15 * i, -10); c.lineTo(-l * .18 * i - 10, 16); c.stroke(); } c.restore(); }
  c.restore();
  // œil
  trace(c, ell(130, -40, 22, 20), '#5a5a3a', 4);
  oeil(c, 134, -42, 14, { iris: '#a04a2a', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: '#5a5a3a' });
  c.restore();
}

// ---------------------------------------------------------------- HUBERT, le singe hurleur noir (assis, origine au siège) ; o : { hurle 0..1, coupe }
function hurleur(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], t = 0, hurle = 0, coupe = 0 } = o;
  const N = '#2a2420', NC = '#4a4038';
  c.save(); c.translate(x, y); c.scale(s, s);
  // queue enroulée sous la branche
  c.strokeStyle = T2; c.lineWidth = 26; c.lineCap = 'round'; c.beginPath(); c.moveTo(-90, -20); c.quadraticCurveTo(-200, 40, -170, 140); c.quadraticCurveTo(-150, 200, -110, 160); c.stroke(); c.strokeStyle = N; c.lineWidth = 16; c.stroke();
  // corps
  const corps = lisse([[-110, 0], [-120, -120], [-60, -220], [40, -220], [80, -120], [60, 0]]); trace(c, corps, N); volume(c, corps, -220, 0);
  // jambes
  for (const dx of [-60, 20]) { c.strokeStyle = T2; c.lineWidth = 40; c.beginPath(); c.moveTo(dx, -20); c.lineTo(dx + 50, 10); c.lineTo(dx + 40, 60); c.stroke(); c.strokeStyle = NC; c.lineWidth = 28; c.stroke(); }
  // bras
  c.strokeStyle = T2; c.lineWidth = 34; c.beginPath(); c.moveTo(40, -170); c.lineTo(100, -80); c.lineTo(80, 10); c.stroke(); c.strokeStyle = N; c.lineWidth = 22; c.stroke();
  // tête
  const ha = -hurle * .5; c.save(); c.translate(40, -230); c.rotate(ha);
  // barbe / gorge gonflée
  trace(c, lisse([[-10, 10], [60, 30], [90, 80], [40, 110], [-20, 60]]), N, 6);
  if (coupe > 0) { c.save(); c.globalAlpha = coupe; trace(c, ell(40, 60, 40, 34), '#f0e0c0', 5); c.strokeStyle = ROUGE; c.lineWidth = 4; for (let i = 1; i < 3; i++) { c.beginPath(); c.arc(40, 60, 14 * i, -1, 1); c.stroke(); } c.restore(); }
  const tete = lisse([[-40, -40], [20, -80], [90, -60], [110, 0], [80, 40], [0, 40], [-40, 10]]); trace(c, tete, N); volume(c, tete, -80, 40);
  trace(c, lisse([[20, -50], [110, -20], [120, 20], [90, 40], [30, 30], [10, -10]]), '#6a5444', 5);
  oeil(c, 56, -24, 15, { iris: '#a06a2a', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: N });
  if (hurle > .1) { plein(c, '#5a1a1a'); c.beginPath(); c.ellipse(108, 20, 14 + hurle * 8, 8 + hurle * 26, -.3, 0, 7); remplir(c); }
  else bouche(c, 90, 20, 118, 18, .3, 4);
  c.restore();
  if (hurle > .1) { c.save(); c.globalAlpha = hurle; c.strokeStyle = 'rgba(255,255,255,.8)'; c.lineWidth = 8; for (let i = 0; i < 3; i++) { const r = 60 + ((t * 2 + i / 3) % 1) * 260; c.globalAlpha = hurle * (1 - (r - 60) / 260); c.beginPath(); c.arc(160, -300, r, -1.2, .1); c.stroke(); } c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- GASPARD, le kakapo ; o : { gonfle 0..1, bol 0..1 (cuvette de terre), boum (cercles) }
function kakapo(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .3, t = 0, gonfle = 0, bol = 0, boum = 0 } = o;
  const V = '#7aa040', VS = '#5a7a2a', J = '#c8c060';
  c.save(); c.translate(x, y); c.scale(s, s);
  if (bol > 0) { c.save(); c.globalAlpha = bol; plein(c, '#7a5a3a'); c.beginPath(); c.ellipse(0, 10, 220, 50, 0, 0, 7); remplir(c); c.fillStyle = '#4a3420'; c.beginPath(); c.ellipse(0, 4, 180, 34, 0, 0, 7); c.fill(); c.restore(); }
  else ombreSol(c, 150);
  // pattes
  for (const dx of [-30, 30]) { c.strokeStyle = '#9a8a8a'; c.lineWidth = 14; c.beginPath(); c.moveTo(dx, -30); c.lineTo(dx, 0); c.lineTo(dx + 24, 4); c.stroke(); }
  // corps
  const g = 1 + gonfle * .35;
  c.save(); c.scale(g, 1 + gonfle * .15);
  const corps = lisse([[-160, -40], [-120, -170], [0, -230], [110, -190], [150, -90], [120, -20], [-90, -10]]); trace(c, corps, V); volume(c, corps, -230, -10);
  c.save(); c.clip(corps); for (let i = 0; i < 40; i++) { const px = -160 + hash(i) * 310, py = -230 + hash(i + 7) * 220; c.strokeStyle = i % 2 ? VS : '#2a3a1a'; c.lineWidth = 4; c.beginPath(); c.moveTo(px, py); c.quadraticCurveTo(px + 8, py + 6, px + 4, py + 16); c.stroke(); } c.fillStyle = 'rgba(200,200,90,.35)'; c.beginPath(); c.ellipse(70, -60, 80, 60, 0, 0, 7); c.fill(); c.restore();
  // aile
  trace(c, lisse([[-120, -150], [-10, -170], [40, -100], [-40, -40], [-150, -50]]), VS, 5);
  c.restore();
  // tête (disque facial de chouette)
  c.save(); c.translate(90 * g, -200 - gonfle * 20);
  trace(c, ell(0, 0, 76, 70), J, 6); c.save(); c.strokeStyle = 'rgba(120,110,40,.5)'; c.lineWidth = 3; for (let a = -1.2; a < 1.4; a += .3) { c.beginPath(); c.moveTo(20, 10); c.lineTo(20 + Math.cos(a) * 70, 10 + Math.sin(a) * 64); c.stroke(); } c.restore();
  oeil(c, 18, -12, 14, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: J });
  plein(c, '#d8d0c0'); c.beginPath(); c.moveTo(50, -6); c.quadraticCurveTo(96, 0, 80, 46); c.quadraticCurveTo(60, 30, 50, 20); c.closePath(); remplir(c);
  c.restore();
  if (boum > 0) { c.save(); c.strokeStyle = 'rgba(255,240,200,.9)'; c.lineWidth = 10; for (let i = 0; i < 3; i++) { const q = (t * .8 + i / 3) % 1; c.globalAlpha = boum * (1 - q); c.beginPath(); c.ellipse(0, -120, 200 + q * 600, 120 + q * 360, 0, 0, 7); c.stroke(); } c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- PATRICK, la crevette-pistolet (origine au centre) ; o : { ouvre 0..1, clac 0..1 (bulle + éclair), lunettes }
function crevettePistolet(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, ouvre = 0, clac = 0 } = o;
  const R = '#e88a6a', RC = '#f8c0a0';
  c.save(); c.translate(x, y); c.scale(s, s);
  // queue en éventail
  trace(c, lisse([[-200, 0], [-260, -40], [-270, 0], [-260, 40]]), R, 5);
  // corps segmenté
  const corps = lisse([[-210, -10], [-150, -60], [0, -70], [120, -50], [150, 0], [100, 30], [-150, 30]]); trace(c, corps, R); volume(c, corps, -70, 30);
  c.save(); c.clip(corps); c.strokeStyle = 'rgba(160,60,40,.45)'; c.lineWidth = 5; for (let i = -170; i < 20; i += 34) { c.beginPath(); c.moveTo(i, -70); c.quadraticCurveTo(i + 14, -20, i, 40); c.stroke(); } c.restore();
  // pattes
  for (let i = 0; i < 5; i++) { c.strokeStyle = T2; c.lineWidth = 5; c.beginPath(); c.moveTo(-100 + i * 36, 24); c.lineTo(-110 + i * 36 + Math.sin(t * 8 + i) * 6, 70); c.stroke(); }
  // antennes
  c.strokeStyle = T2; c.lineWidth = 4; for (const k of [0, 1]) { c.beginPath(); c.moveTo(130, -40); c.quadraticCurveTo(220, -140 - k * 30, 320, -80 - k * 60 + Math.sin(t * 2 + k) * 10); c.stroke(); }
  // petite pince
  c.save(); c.translate(130, 20); c.rotate(.3); trace(c, ell(40, 0, 40, 14), RC, 4); c.restore();
  // GROSSE pince (gant de boxe)
  c.save(); c.translate(140, -10); trace(c, ell(60, 0, 60, 30), R, 5);
  c.translate(120, 0); trace(c, ell(70, 0, 90, 64), '#e0604a', 6); c.fillStyle = 'rgba(255,255,255,.3)'; c.beginPath(); c.ellipse(60, -24, 40, 16, 0, 0, 7); c.fill();
  c.save(); c.translate(130, 20); c.rotate(-ouvre * .8); trace(c, lisse([[0, 0], [90, -6], [100, 14], [0, 24]]), '#c04a3a', 5); c.restore();
  if (clac > 0) { c.save(); c.globalAlpha = clac; const r = 40 + (1 - clac) * 60; rond(c, 280, 20, r, 'rgba(220,240,255,.7)'); c.strokeStyle = '#fff'; c.lineWidth = 4; c.beginPath(); c.arc(280, 20, r, 0, 7); c.stroke(); c.fillStyle = '#fff8a0'; c.beginPath(); for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283, rr = i % 2 ? r * .4 : r * 1.3; c.lineTo(280 + Math.cos(a) * rr, 20 + Math.sin(a) * rr); } c.closePath(); c.fill(); c.restore(); }
  c.restore();
  // œil sur pédoncule
  trace(c, ell(110, -64, 18, 18), RC, 4);
  oeil(c, 112, -66, 12, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: RC });
  c.restore();
}

// ---------------------------------------------------------------- CHARLES, le cachalot (origine au centre) ; o : { clic 0..1 (cercles de son), souffle 0..1, coupe 0..1 (organe d'huile), plonge (angle) }
function cachalot(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .4, t = 0, clic = 0, souffle = 0, coupe = 0, plonge = 0 } = o;
  const G = '#5a6478', GC = '#8a94a8';
  c.save(); c.translate(x, y); c.rotate(plonge); c.scale(s, s); const q = Math.sin(t * 1.5);
  // queue
  c.save(); c.translate(-560, -10); c.rotate(q * .15); trace(c, lisse([[60, -20], [-20, -20], [-90, -100], [-110, -80], [-70, -6], [-110, 70], [-90, 90], [-20, 16], [60, 20]]), G); c.restore();
  // corps + tête carrée (1/3 du corps)
  const corps = lisse([[-580, -10], [-400, -90], [-100, -150], [100, -180], [380, -180], [420, -140], [420, 60], [380, 90], [100, 100], [-200, 80], [-480, 30]]); trace(c, corps, G); volume(c, corps, -180, 100);
  c.save(); c.clip(corps); c.strokeStyle = 'rgba(40,40,60,.25)'; c.lineWidth = 6; for (let i = 0; i < 12; i++) { const px = -400 + hash(i) * 760, py = -140 + hash(i + 2) * 200; c.beginPath(); c.moveTo(px, py); c.quadraticCurveTo(px + 30, py + 4, px + 60, py - 2); c.stroke(); } c.restore();
  if (coupe > 0) { c.save(); c.globalAlpha = coupe; trace(c, lisse([[110, -160], [380, -160], [400, -100], [380, -40], [120, -40], [90, -100]]), '#f4e8a0', 5); titre(c, 'HUILE', 250, -100, 40, { couleur: '#8a6a10', contour: '#f4e8a0', ombre: false }); c.strokeStyle = ROUGE; c.lineWidth = 6; c.setLineDash([16, 10]); c.beginPath(); c.moveTo(120, -20); c.lineTo(400, -20); c.lineTo(400, -80); c.lineTo(440, -80); c.stroke(); c.restore(); }
  // mâchoire inférieure étroite, avec dents
  trace(c, lisse([[40, 60], [300, 70], [340, 90], [300, 104], [60, 100]]), GC, 5);
  for (let i = 0; i < 7; i++) { plein(c, '#fff'); c.beginPath(); c.moveTo(90 + i * 34, 68); c.lineTo(100 + i * 34, 52); c.lineTo(110 + i * 34, 68); c.closePath(); remplir(c); }
  // nageoire
  c.save(); c.translate(-60, 70); c.rotate(.5 + q * .1); trace(c, ell(0, 30, 24, 54), G, 5); c.restore();
  // évent (à l'avant, décalé)
  rond(c, 380, -182, 8, '#2a2a3a');
  if (souffle > 0) { c.save(); c.globalAlpha = souffle; for (let i = 0; i < 10; i++) { const u = (t * 1.2 + i / 10) % 1; rond(c, 380 + u * 140, -190 - u * 180, 16 + u * 22, 'rgba(255,255,255,.75)'); } c.restore(); }
  oeil(c, 60, 20, 12, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: G });
  if (clic > 0) { c.save(); c.strokeStyle = 'rgba(200,240,255,.95)'; c.lineWidth = 10; for (let i = 0; i < 4; i++) { const u = (t * 1.5 + i / 4) % 1; c.globalAlpha = clic * (1 - u); c.beginPath(); c.arc(420, -60, 40 + u * 600, -.5, .5); c.stroke(); } c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- accessoires du festival
function enceinte(c, x, y, s, t = 0, boum = 0) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#2a2a2e'); c.beginPath(); c.roundRect(-90, -300, 180, 300, 12); remplir(c); const p = 1 + boum * .12 * Math.max(0, Math.sin(t * 20)); for (const [cy, r] of [[-220, 40], [-90, 66]]) { rond(c, 0, cy, r * p, '#4a4a50'); rond(c, 0, cy, r * .4 * p, '#1a1a1e'); } c.restore(); }
function micro(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); c.strokeStyle = '#3a3a40'; c.lineWidth = 10; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -300); c.stroke(); c.lineWidth = 8; c.beginPath(); c.moveTo(-60, 0); c.lineTo(60, 0); c.stroke(); plein(c, '#8a8a90'); c.beginPath(); c.roundRect(-20, -370, 40, 80, 18); remplir(c); c.restore(); }
function jaugeDb(c, x, y, h, val, crans) {
  plein(c, '#2a2a3a'); c.beginPath(); c.roundRect(x - 50, y - h, 100, h, 16); remplir(c);
  const v = Math.min(val, 1.15), n = 20; for (let i = 0; i < n; i++) { if (i / n > v) break; c.fillStyle = i < n * .5 ? '#3ac06a' : i < n * .8 ? '#f4c030' : '#e04a3a'; c.fillRect(x - 36, y - 14 - (i + 1) * (h - 20) / n, 72, (h - 20) / n - 4); }
  for (const [p, txt] of crans || []) { c.strokeStyle = '#fff'; c.lineWidth = 3; c.beginPath(); c.moveTo(x + 50, y - p * h); c.lineTo(x + 70, y - p * h); c.stroke(); titre(c, txt, x + 80 + txt.length * 8, y - p * h, 22, { couleur: '#fff', contour: '#2a2a3a', ombre: false }); }
  if (val > 1) titre(c, 'MAX !', x, y - h - 40, 44, { couleur: ROUGE, contour: '#fff' });
}
