// Personnages de l'épisode 8 « Les Super-Sens ». Même style ; profil, tête à droite, origine au sol (ou au centre pour les volants/nageurs).
// o commun : { ferme, regard:[x,y], sourire, t }

// ---------------------------------------------------------------- MÉLANIE, la fausse teigne (papillon de nuit gris-beige, ailes en toit) ; o : { ecouteurs 0..1, tombe 0..1, vol 0..1 }
function teigne(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, ecouteurs = 0, vol = 0, tympan = 0 } = o;
  const beige = '#b8a890', fonce = '#7a6a58';
  c.save(); c.translate(x, y); c.scale(s, s); if (vol < .5) ombreSol(c, 200);
  if (vol < .5) for (const px of [-20, 40, 90]) patte(c, [[px, -50], [px + 10, -20], [px + 24, 0]], '#8a7a68', 6);
  // ailes en toit (au repos) ou ouvertes (vol)
  if (vol > .5) { for (const sg of [-1, 1]) { c.save(); c.translate(0, -90); c.rotate(sg * Math.sin(t * 30) * .5); c.scale(1, sg); trace(c, lisse([[60, 0], [-40, -40], [-200, -150], [-240, -100], [-140, 0]]), sg > 0 ? beige : fonce, 7); c.restore(); } }
  else { const aile = lisse([[120, -80], [40, -150], [-140, -150], [-230, -70], [-200, -40], [60, -40]]); trace(c, aile, beige); c.save(); c.clip(aile); for (let i = 0; i < 40; i++) rond(c, -220 + hash(i) * 330, -150 + hash(i + 8) * 110, 4 + hash(i + 2) * 6, 'rgba(90,70,50,.35)'); c.strokeStyle = 'rgba(90,70,50,.45)'; c.lineWidth = 4; c.beginPath(); c.moveTo(-200, -90); c.quadraticCurveTo(-50, -140, 100, -80); c.stroke(); c.restore(); volume(c, aile, -150, -40); }
  if (tympan > 0) { c.save(); c.globalAlpha = tympan; trace(c, ell(-20, -50, 18, 12), '#fff2c0', 4); for (let i = 0; i < 3; i++) { c.strokeStyle = `rgba(255,220,80,${1 - i * .3})`; c.lineWidth = 4; c.beginPath(); c.arc(-20, -50, 24 + i * 14 + (t * 30 % 14), -2.2, -.9); c.stroke(); } c.restore(); }
  const tete = ell(130, -80, 40, 36); trace(c, tete, fonce); c.save(); c.clip(tete); c.fillStyle = 'rgba(255,255,255,.2)'; c.fillRect(90, -120, 80, 30); c.restore();
  for (const sg of [0, 1]) { c.strokeStyle = T2; c.lineWidth = 5; c.beginPath(); c.moveTo(146 + sg * 8, -110); c.quadraticCurveTo(170 + sg * 14, -190, 240 + sg * 20, -170 + Math.sin(t * 3 + sg) * 8); c.stroke(); }
  oeil(c, 148, -86, 15, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: fonce });
  bouche(c, 150, -60, 166, -62, sourire, 3);
  if (ecouteurs > 0) { c.save(); c.globalAlpha = ecouteurs; c.strokeStyle = '#2a2a2a'; c.lineWidth = 10; c.beginPath(); c.arc(130, -80, 54, Math.PI * 1.05, Math.PI * 1.95); c.stroke(); trace(c, ell(84, -70, 18, 26), '#e0303a', 5); trace(c, ell(176, -70, 14, 22), '#e0303a', 5); c.restore(); }
  c.restore();
}
// chauve-souris en vol (origine au centre)
function chauveSouris(c, x, y, s, t = 0, cri = 0) {
  c.save(); c.translate(x, y); c.scale(s, s); const b = Math.sin(t * 14) * .5;
  for (const sg of [-1, 1]) { c.save(); c.scale(sg, 1); c.rotate(b); trace(c, lisse([[20, -10], [120, -90], [240, -60], [210, -10], [170, 10], [120, -10], [60, 20]]), '#4a3a4a', 7); c.restore(); }
  trace(c, ell(0, 0, 40, 50), '#5a4a5a'); for (const sg of [-1, 1]) trace(c, lisse([[sg * 14, -40], [sg * 30, -86], [sg * 36, -36]]), '#5a4a5a', 5);
  for (const sg of [-1, 1]) oeil(c, sg * 14, -14, 8, { iris: '#1a1008', trait: T2 });
  if (cri > 0) for (let i = 0; i < 4; i++) { const q = (t * 1.5 + i / 4) % 1; c.strokeStyle = `rgba(150,220,255,${(1 - q) * cri})`; c.lineWidth = 6; c.beginPath(); c.arc(0, 20, 40 + q * 300, .3, Math.PI - .3); c.stroke(); }
  c.restore();
}

// ---------------------------------------------------------------- RAYMOND, le crotale (enroulé ; origine au sol) ; o : { sonnette 0..1 (agitée), frappe 0..1, fossette 0..1 (mise en évidence), langue }
function crotale(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .3, t = 0, sonnette = 0, frappe = 0, fossette = 0, langue = 0 } = o;
  const col = '#c8a46a', tache = '#6a4a2a';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 280);
  // anneaux du corps enroulé
  const corps = new Path2D(); corps.moveTo(-60, -40); corps.bezierCurveTo(-300, -40, -300, -170, -40, -170); corps.bezierCurveTo(200, -170, 220, -40, 0, -40);
  c.save(); c.lineCap = 'round'; c.strokeStyle = T2; c.lineWidth = 84; c.stroke(corps); c.strokeStyle = col; c.lineWidth = 70; c.stroke(corps); c.setLineDash([30, 40]); c.strokeStyle = tache; c.lineWidth = 46; c.stroke(corps); c.setLineDash([]); c.restore();
  // queue + sonnette
  const sx = -230 + Math.sin(t * 60) * 8 * sonnette; c.save(); c.translate(sx, -80); c.rotate(-1.1); for (let i = 0; i < 6; i++) trace(c, ell(0, -i * 20, 18 - i, 13), '#e8dcc0', 4); c.restore();
  if (sonnette > 0) for (let i = 0; i < 3; i++) { c.strokeStyle = `rgba(60,30,10,${.5 * sonnette})`; c.lineWidth = 4; c.beginPath(); c.arc(sx - 50, -160, 30 + i * 18, -2.4, -1.2); c.stroke(); }
  // cou dressé + tête triangulaire (frappe = avance)
  const fx = frappe * 260, fy = frappe * 120;
  c.save(); c.lineCap = 'round'; c.strokeStyle = T2; c.lineWidth = 64; c.beginPath(); c.moveTo(40, -100); c.quadraticCurveTo(80, -320 + fy, 160 + fx, -300 + fy); c.stroke(); c.strokeStyle = col; c.lineWidth = 50; c.stroke(); c.restore();
  c.save(); c.translate(190 + fx, -300 + fy);
  const tete = lisse([[-40, -40], [60, -36], [110, -6], [70, 30], [-30, 34]]); trace(c, tete, col); volume(c, tete, -40, 34);
  c.fillStyle = tache; c.beginPath(); c.moveTo(-20, -30); c.lineTo(50, -26); c.lineTo(10, -8); c.fill();
  // fossette loréale
  rond(c, 76, 2, 7, '#2a1a10'); if (fossette > 0) { c.save(); c.globalAlpha = fossette; c.strokeStyle = '#ff7a2a'; c.lineWidth = 5; for (let i = 0; i < 3; i++) { c.beginPath(); c.arc(76, 2, 16 + i * 14 + (t * 40 % 14), 0, 7); c.stroke(); } c.restore(); }
  oeil(c, 40, -10, 14, { iris: '#c8a020', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: col });
  c.save(); c.fillStyle = '#1a1008'; c.fillRect(38, -20, 4, 20); c.restore();
  if (langue > 0 || frappe > .5) { c.strokeStyle = '#d02a3a'; c.lineWidth = 5; c.beginPath(); c.moveTo(108, 6); c.lineTo(150, 8); c.lineTo(166, -4); c.moveTo(150, 8); c.lineTo(166, 18); c.stroke(); }
  c.restore();
  c.restore();
}
// vue thermique : remplit la zone en dégradé bleu-violet et dessine une souris chaude
function vueThermique(c, w, h, sx, sy, s = 1, t = 0) {
  const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#0a0a3a'); g.addColorStop(1, '#1a0a4a'); c.fillStyle = g; c.fillRect(0, 0, w, h);
  c.save(); c.translate(sx, sy); c.scale(s, s); const r = c.createRadialGradient(0, -30, 4, 0, -30, 90); r.addColorStop(0, '#fffbe0'); r.addColorStop(.3, '#ffd23a'); r.addColorStop(.7, '#ff5a1a'); r.addColorStop(1, 'rgba(160,0,120,0)'); c.fillStyle = r; c.beginPath(); c.ellipse(0, -30, 90, 60, 0, 0, 7); c.fill(); c.beginPath(); c.ellipse(70, -60, 40, 34, 0, 0, 7); c.fill(); c.strokeStyle = '#ff7a2a'; c.lineWidth = 8; c.beginPath(); c.moveTo(-80, -20); c.quadraticCurveTo(-160, -10 + Math.sin(t * 4) * 20, -200, -50); c.stroke(); c.restore();
}

// ---------------------------------------------------------------- ÉLÉONORE, l'éléphante d'Afrique ; o : { patte 0..1 (patte avant levée), trompe 0..1 (trompe levée), ondes 0..1 }
function elephant(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, patte: pl = 0, trompe = 0, ondes = 0 } = o;
  const gris = '#9a948e', fonce = '#6a6460';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 420);
  const jambe = (px, lev, col) => { c.save(); c.translate(px, -260); c.rotate(-lev * .35); trace(c, lisse([[-46, 0], [46, 0], [44, 250 - lev * 60], [-46, 250 - lev * 60]]), col, 8); for (let i = 0; i < 3; i++) rond(c, -24 + i * 24, 244 - lev * 60, 9, '#e8e0d0'); c.restore(); };
  jambe(-200, 0, fonce); jambe(160, 0, fonce);
  c.strokeStyle = T2; c.lineWidth = 16; c.lineCap = 'round'; c.beginPath(); c.moveTo(-330, -400); c.quadraticCurveTo(-370, -300 + Math.sin(t * 2) * 20, -360, -230); c.stroke(); c.strokeStyle = gris; c.lineWidth = 8; c.stroke();
  const corps = lisse([[200, -520], [0, -560], [-220, -540], [-340, -440], [-340, -300], [-240, -230], [0, -220], [200, -240], [280, -360]]);
  trace(c, corps, gris); volume(c, corps, -560, -220); c.save(); c.clip(corps); c.strokeStyle = 'rgba(60,50,40,.2)'; c.lineWidth = 3; for (let i = 0; i < 26; i++) { c.beginPath(); c.moveTo(-340 + i * 26, -560); c.quadraticCurveTo(-330 + i * 26, -390, -340 + i * 26, -220); c.stroke(); } c.restore();
  jambe(-140, 0, gris); jambe(230, pl, gris);
  // tête, oreille en carte d'Afrique, trompe, défense
  trace(c, ell(300, -470, 120, 120), gris);
  const or = lisse([[230, -600], [120, -580], [70, -480], [100, -360], [170, -300], [230, -380], [260, -480]]); trace(c, or, '#a8a29c'); c.save(); c.clip(or); c.fillStyle = 'rgba(220,150,150,.3)'; c.beginPath(); c.ellipse(170, -460, 60, 100, 0, 0, 7); c.fill(); c.restore();
  const tr = new Path2D(); const tx = lerp(430, 560, trompe), ty = lerp(-120, -560, trompe); tr.moveTo(380, -420); tr.bezierCurveTo(440, -380, lerp(450, 520, trompe), lerp(-260, -420, trompe), tx, ty);
  c.save(); c.lineCap = 'round'; c.strokeStyle = T2; c.lineWidth = 64; c.stroke(tr); c.strokeStyle = gris; c.lineWidth = 50; c.stroke(tr); c.strokeStyle = 'rgba(60,50,40,.3)'; c.lineWidth = 50; c.setLineDash([3, 14]); c.stroke(tr); c.restore();
  c.strokeStyle = T2; c.lineWidth = 22; c.lineCap = 'round'; c.beginPath(); c.moveTo(370, -380); c.quadraticCurveTo(430, -340, 470, -380); c.stroke(); c.strokeStyle = '#f4ecd8'; c.lineWidth = 12; c.stroke();
  oeil(c, 340, -500, 15, { iris: '#3a2410', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: gris });
  if (ondes > 0) for (let i = 0; i < 4; i++) { const q = (t * .7 + i / 4) % 1; c.strokeStyle = `rgba(255,220,120,${(1 - q) * ondes})`; c.lineWidth = 8; c.beginPath(); c.ellipse(230, 0, 80 + q * 600, 14 + q * 60, 0, 0, Math.PI); c.stroke(); }
  c.restore();
}

// ---------------------------------------------------------------- HECTOR, la chouette effraie ; o : { tourne 0..1 (tête tournée vers l'arrière), vol 0..1, disque 0..1 (ondes vers le visage) }
function effraie(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [0, .1], sourire = .3, t = 0, tourne = 0, vol = 0, disque = 0 } = o;
  const dore = '#d8a85a', blanc = '#fbf6ec';
  c.save(); c.translate(x, y); c.scale(s, s); if (vol < .5) ombreSol(c, 160);
  if (vol > .5) { for (const sg of [-1, 1]) { c.save(); c.translate(0, -200); c.scale(sg, 1); c.rotate(Math.sin(t * 6) * .3); const a = lisse([[30, 0], [180, -80], [330, -40], [300, 10], [200, 40], [60, 50]]); trace(c, a, dore, 7); c.save(); c.clip(a); c.strokeStyle = 'rgba(255,255,255,.7)'; c.lineWidth = 3; for (let i = 0; i < 18; i++) { c.beginPath(); c.moveTo(60 + i * 14, 50); c.lineTo(60 + i * 14, 30); c.stroke(); } c.restore(); c.restore(); } }
  else for (const px of [-20, 30]) patte(c, [[px, -60], [px + 4, -20], [px + 16, 0]], '#e8dcc0', 9);
  const corps = lisse([[80, -300], [0, -320], [-90, -280], [-110, -160], [-70, -60], [40, -50], [100, -150]]);
  trace(c, corps, dore); c.save(); c.clip(corps); c.fillStyle = blanc; c.beginPath(); c.ellipse(30, -150, 70, 110, 0, 0, 7); c.fill(); for (let i = 0; i < 18; i++) rond(c, -60 + hash(i) * 150, -260 + hash(i + 2) * 200, 3, '#7a6a5a'); c.restore(); volume(c, corps, -320, -50);
  if (vol < .5) trace(c, lisse([[-40, -260], [-110, -200], [-100, -80], [-40, -120]]), '#c8984a', 7);
  // tête : disque facial en cœur (tourne = vue de dos)
  c.save(); c.translate(10, -340);
  if (tourne > .5) { trace(c, ell(0, 0, 100, 90), dore); for (let i = 0; i < 12; i++) rond(c, -60 + hash(i) * 120, -50 + hash(i + 4) * 100, 4, '#7a6a5a'); c.restore(); c.restore(); return; }
  const coeur = new Path2D(); coeur.moveTo(0, 90); coeur.bezierCurveTo(-150, 20, -120, -110, 0, -60); coeur.bezierCurveTo(120, -110, 150, 20, 0, 90);
  trace(c, ell(0, -6, 110, 100), dore); trace(c, coeur, blanc, 6);
  if (disque > 0) for (let i = 0; i < 4; i++) { const q = (t * 1.2 + i / 4) % 1; c.strokeStyle = `rgba(120,200,255,${(1 - q) * disque})`; c.lineWidth = 6; c.beginPath(); c.arc(0, 0, 260 - q * 200, -.6, .6); c.stroke(); c.beginPath(); c.arc(0, 0, 260 - q * 200, Math.PI - .6, Math.PI + .6); c.stroke(); }
  for (const sg of [-1, 1]) oeil(c, sg * 40, -10, 20, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: blanc });
  trace(c, lisse([[-10, 20], [10, 20], [0, 50]]), '#e8c8a0', 4);
  c.restore();
  c.restore();
}

// ---------------------------------------------------------------- ÉTIENNE, le condylure étoilé ; o : { etoile 0..1 (agitation), tapote 0..1, bulle 0..1 }
function condylure(c, x, y, s, o = {}) {
  const { ferme = 1, sourire = .4, t = 0, etoile: ag = 1, tapote = 0, bulle = 0 } = o;
  const noir = '#2a2428';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 200);
  // queue épaisse
  c.strokeStyle = T2; c.lineWidth = 30; c.lineCap = 'round'; c.beginPath(); c.moveTo(-160, -60); c.quadraticCurveTo(-230, -50, -260, -90); c.stroke(); c.strokeStyle = noir; c.lineWidth = 18; c.stroke();
  // grosses pattes-pelles
  for (const px of [-90, 100]) trace(c, lisse([[px - 30, -50], [px + 30, -50], [px + 60, 0], [px - 30, 4]]), '#e8b0a0', 6);
  const corps = lisse([[150, -130], [40, -170], [-110, -160], [-180, -100], [-150, -40], [0, -30], [140, -60], [180, -100]]);
  trace(c, corps, noir); c.save(); c.clip(corps); const r = rng(5); for (let i = 0; i < 120; i++) { const px = -180 + r() * 360, py = -170 + r() * 140; c.strokeStyle = 'rgba(255,255,255,.12)'; c.lineWidth = 3; c.beginPath(); c.moveTo(px, py); c.lineTo(px - 10, py + 6); c.stroke(); } c.restore(); volume(c, corps, -170, -30, 'rgba(255,255,255,.15)', 'rgba(0,0,0,.3)');
  // museau + étoile rose de 22 tentacules
  trace(c, lisse([[170, -120], [230, -110], [240, -80], [170, -70]]), noir, 7);
  const ex = 262 + Math.sin(t * 30) * 6 * tapote, ey = -96;
  for (let i = 0; i < 22; i++) { const a = i / 22 * 6.283, L = (i < 2 || (i > 10 && i < 13) ? 30 : 46) * (1 + Math.sin(t * 20 + i) * .08 * ag); c.save(); c.translate(ex, ey); c.rotate(a); c.strokeStyle = T2; c.lineWidth = 15; c.lineCap = 'round'; c.beginPath(); c.moveTo(10, 0); c.lineTo(L, Math.sin(t * 12 + i) * 4 * ag); c.stroke(); c.strokeStyle = '#f07a9a'; c.lineWidth = 9; c.stroke(); c.restore(); }
  rond(c, ex, ey, 14, '#f8a0b8');
  // œil minuscule (presque aveugle)
  c.strokeStyle = 'rgba(255,255,255,.6)'; c.lineWidth = 3; c.beginPath(); c.arc(170, -118, 6, Math.PI * 1.1, Math.PI * 1.9); c.stroke();
  if (bulle > 0) { const q = (t * 1.2) % 1; c.save(); c.globalAlpha = bulle; trace(c, ell(ex + 60, ey - q * 20, 20 + Math.sin(q * 3.14) * 10, 18), 'rgba(200,240,255,.6)', 3); c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- COLETTE, la tortue caouanne (origine au centre en nage, au sol sur la plage) ; o : { nage, bebe 0..1 (proportions de bébé), boussole 0..1 }
function caouanne(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, nage = 1, bebe = 0, sable = 0 } = o;
  const cara = '#a8602a', peau = '#d8a868';
  c.save(); c.translate(x, y); c.scale(s, s);
  const b = Math.sin(t * 3) * .35 * nage;
  // nageoires
  c.save(); c.translate(70, 20); c.rotate(.5 + b); trace(c, lisse([[0, 0], [-40, 140], [10, 150], [30, 10]]), peau, 7); c.restore();
  c.save(); c.translate(-110, 30); c.rotate(.8 - b * .6); trace(c, lisse([[0, 0], [-30, 70], [10, 70], [20, 0]]), peau, 7); c.restore();
  const k = 1 - bebe * .2;
  const cp = lisse([[160 * k, 0], [100 * k, -90], [-60, -110 * k], [-200 * k, -50], [-200 * k, 20], [-60, 50], [120 * k, 40]]);
  trace(c, cp, cara); c.save(); c.clip(cp); c.strokeStyle = 'rgba(70,30,10,.6)'; c.lineWidth = 6; for (const [ax, ay, bx, by] of [[-120, -90, -100, 40], [-40, -110, -40, 50], [40, -100, 40, 50], [110, -80, 110, 40], [-200, -10, 160, -10]]) { c.beginPath(); c.moveTo(ax * k, ay); c.lineTo(bx * k, by); c.stroke(); } c.restore();
  volume(c, cp, -110, 50, 'rgba(255,220,160,.4)', 'rgba(60,20,0,.35)');
  c.save(); c.translate(-80, -10); c.rotate(-.4 + b * .5); trace(c, lisse([[0, 0], [-40, -90], [10, -80], [30, 0]]), peau, 7); c.restore();
  // tête (grosse chez la caouanne)
  const hs = 1 + bebe * .5;
  c.save(); c.translate(180 * k, -10); c.scale(hs, hs); const tete = ell(40, 0, 56, 44); trace(c, tete, cara); c.save(); c.clip(tete); c.fillStyle = peau; c.beginPath(); c.ellipse(40, 30, 60, 22, 0, 0, 7); c.fill(); c.restore();
  oeil(c, 52, -12, 14, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: cara }); bouche(c, 62, 22, 94, 16, sourire, 4);
  c.restore();
  if (sable > 0) { c.save(); c.globalAlpha = sable; for (let i = 0; i < 8; i++) { const q = (t * 2 + i / 8) % 1; rond(c, -220 - q * 120, 40 - Math.sin(q * 3.14) * 80, 8, '#e8d4a0'); } c.restore(); }
  c.restore();
}
// boussole
function boussole(c, x, y, r, a = 0) { c.save(); c.translate(x, y); trace(c, ell(0, 0, r, r), '#f4ecd8', r * .1); c.strokeStyle = BRUN; c.lineWidth = r * .04; for (let i = 0; i < 8; i++) { const q = i / 8 * 6.283; c.beginPath(); c.moveTo(Math.cos(q) * r * .8, Math.sin(q) * r * .8); c.lineTo(Math.cos(q) * r * .9, Math.sin(q) * r * .9); c.stroke(); } c.rotate(a); plein(c, ROUGE); c.beginPath(); c.moveTo(0, -r * .75); c.lineTo(r * .14, 0); c.lineTo(-r * .14, 0); c.closePath(); remplir(c); plein(c, '#f4f4f4'); c.beginPath(); c.moveTo(0, r * .75); c.lineTo(r * .14, 0); c.lineTo(-r * .14, 0); c.closePath(); remplir(c); rond(c, 0, 0, r * .08, BRUN); c.restore(); }
// fiche de super-héros + sensomètre en étoile (valeurs 0..1 : vue, ouïe, odorat, toucher, 6e sens)
function sensometre(c, x, y, r, vals, k = 1) {
  c.save(); c.translate(x, y); const n = 5, labels = ['VUE', 'OUÏE', 'ODORAT', 'TOUCHER', '6e SENS'];
  c.strokeStyle = 'rgba(255,255,255,.35)'; c.lineWidth = 2; for (const f of [.33, .66, 1]) { c.beginPath(); for (let i = 0; i <= n; i++) { const a = -Math.PI / 2 + i / n * 6.283; c.lineTo(Math.cos(a) * r * f, Math.sin(a) * r * f); } c.stroke(); }
  c.fillStyle = 'rgba(255,210,63,.6)'; c.strokeStyle = JAUNE; c.lineWidth = 5; c.beginPath(); for (let i = 0; i <= n; i++) { const a = -Math.PI / 2 + i / n * 6.283, v = Math.min(1.6, vals[i % n]) * k; c.lineTo(Math.cos(a) * r * v, Math.sin(a) * r * v); } c.fill(); c.stroke();
  for (let i = 0; i < n; i++) { const a = -Math.PI / 2 + i / n * 6.283; titre(c, labels[i], Math.cos(a) * (r + 40), Math.sin(a) * (r + 24), 17, { couleur: '#fff', contour: '#1a1a3a', ombre: false }); }
  c.restore();
}
function ficheHeros(c, x, y, s, prenom, pouvoir, vals, k = 1, ang = .03, recrute = false) {
  c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s);
  c.fillStyle = 'rgba(0,0,0,.3)'; c.fillRect(-150, -190, 320, 440);
  const g = c.createLinearGradient(0, -200, 0, 240); g.addColorStop(0, '#2a2a6a'); g.addColorStop(1, '#14143a'); c.fillStyle = g; c.strokeStyle = BRUN; c.lineWidth = 6; c.beginPath(); c.roundRect(-160, -200, 320, 440, 16); c.fill(); c.stroke();
  c.fillStyle = ROUGE; c.beginPath(); c.roundRect(-160, -200, 320, 60, [16, 16, 0, 0]); c.fill(); titre(c, 'LIGUE DES SUPER-BÊTES', 0, -170, 22, { couleur: '#fff', contour: '#8a1010', ombre: false });
  titre(c, prenom, 0, -100, 46, { couleur: CREME, contour: '#0e0e2a' });
  titre(c, pouvoir, 0, -50, pouvoir.length > 20 ? 18 : 24, { couleur: '#9fe0ff', contour: '#0e0e2a', poids: 800 });
  sensometre(c, 0, 100, 74, vals, k);
  if (recrute) { c.save(); c.translate(30, 40); c.rotate(-.2); c.strokeStyle = '#3ad06a'; c.lineWidth = 8; c.strokeRect(-140, -36, 280, 72); titre(c, 'RECRUTÉ', 0, 0, 46, { couleur: '#3ad06a', contour: '#14143a', ombre: false }); c.restore(); }
  c.restore();
}
