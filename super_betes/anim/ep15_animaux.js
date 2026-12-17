// Personnages de l'épisode 15 « Les Colocataires ». Profil, tête à droite, origine au sol (au centre pour les poissons, au point d'accroche pour le paresseux).

// ---------------------------------------------------------------- le BUFFLE (colocataire de Pierrette) ; o : { tete (levée), grimace, marche }
function buffle(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], t = 0, tete = 0, grimace = 0, marche = 0 } = o;
  const N = '#2a2624', NC = '#3a3430';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 300);
  for (const [px, ph] of [[-200, 0], [-150, Math.PI], [140, Math.PI], [190, 0]]) { const a = marche ? Math.sin(marche + ph) * .25 : 0; c.save(); c.translate(px, -200); c.rotate(a); c.strokeStyle = T2; c.lineWidth = 50; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, 190); c.stroke(); c.strokeStyle = ph ? NC : N; c.lineWidth = 36; c.stroke(); c.restore(); }
  c.strokeStyle = T2; c.lineWidth = 10; c.beginPath(); c.moveTo(-270, -330); c.quadraticCurveTo(-300, -260 + Math.sin(t * 2) * 14, -290, -170); c.stroke();
  const corps = lisse([[-280, -330], [-200, -400], [60, -430], [240, -400], [280, -300], [220, -190], [-240, -190]]); trace(c, corps, N); volume(c, corps, -430, -190);
  // tête basse et cornes
  c.save(); c.translate(290, -300); c.rotate(-tete * .4);
  const T = lisse([[-40, -70], [60, -60], [130, 40], [130, 110], [70, 130], [10, 60], [-40, 0]]); trace(c, T, NC); volume(c, T, -70, 130);
  for (const sg of [1]) { c.strokeStyle = T2; c.lineWidth = 46; c.lineCap = 'round'; c.beginPath(); c.moveTo(-60, -40); c.quadraticCurveTo(-20, -110, 60, -90); c.quadraticCurveTo(140, -80, 130, -10); c.stroke(); c.strokeStyle = '#8a7a6a'; c.lineWidth = 32; c.stroke(); }
  oeil(c, 50, -10, 13, { iris: '#3a1a0a', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: NC });
  rond(c, 120, 100, 8, '#1a1010');
  if (grimace > 0) { c.strokeStyle = T2; c.lineWidth = 5; c.beginPath(); c.moveTo(80, 120); c.lineTo(100, 110); c.lineTo(120, 124); c.stroke(); }
  c.restore();
  c.restore();
}

// ---------------------------------------------------------------- PIERRETTE, le pique-bœuf ; o : { pique (bec qui fouille), vol, crie }
function piqueBoeuf(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], t = 0, pique = 0, vol = 0, crie = 0 } = o;
  const B = '#8a6a4a', V = '#d8c0a0';
  c.save(); c.translate(x, y); c.scale(s, s);
  const p = pique ? Math.abs(Math.sin(t * 9)) * pique : 0;
  if (!vol) for (const dx of [-8, 12]) { c.strokeStyle = '#3a3030'; c.lineWidth = 5; c.beginPath(); c.moveTo(dx, -40); c.lineTo(dx, 0); c.stroke(); }
  trace(c, lisse([[-50, -50], [-110, -40], [-110, -30], [-50, -36]]), B, 4);
  c.save(); c.rotate(p * .5);
  const corps = lisse([[-60, -50], [-10, -84], [50, -80], [70, -50], [40, -30], [-40, -30]]); trace(c, corps, B); volume(c, corps, -84, -30);
  c.save(); c.fillStyle = V; c.beginPath(); c.ellipse(20, -40, 40, 12, 0, 0, 7); c.fill(); c.restore();
  const a = vol ? Math.sin(t * 18) * .9 : 0; c.save(); c.translate(-10, -66); c.rotate(-a); trace(c, lisse([[0, 0], [-60, 10], [-50, 26], [20, 14]]), '#6a4a30', 4); c.restore();
  c.save(); c.translate(60, -84);
  trace(c, ell(0, 0, 26, 24), B, 4);
  plein(c, '#e03a2a'); c.beginPath(); c.moveTo(20, -6); c.lineTo(56, crie ? -14 : 2); c.lineTo(20, 8); c.closePath(); remplir(c); if (crie) { c.beginPath(); c.moveTo(20, 8); c.lineTo(52, 18); c.lineTo(20, 12); c.closePath(); remplir(c); }
  rond(c, 6, -4, 12, '#f4d020'); oeil(c, 6, -4, 8, { iris: '#c02a1a', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: B });
  c.restore(); c.restore();
  c.restore();
}

// ---------------------------------------------------------------- CLÉMENT, le poisson-clown (origine au centre) ; o : { nage }
function poissonClown(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .6, t = 0, nage = 1, grand = 0 } = o;
  const O = '#f07a1a';
  c.save(); c.translate(x, y); c.scale(s, s); const q = Math.sin(t * 6) * nage;
  c.save(); c.translate(-90, 0); c.rotate(q * .25); trace(c, lisse([[10, 0], [-50, -40], [-60, -30], [-40, 0], [-60, 30], [-50, 40]]), O, 5); c.restore();
  const corps = lisse([[-100, 0], [-40, -60], [50, -56], [100, -10], [96, 20], [40, 50], [-50, 44]]); trace(c, corps, O); volume(c, corps, -60, 50);
  c.save(); c.clip(corps); for (const bx of [60, -10, -80]) { c.fillStyle = '#fff'; c.strokeStyle = '#1a1a1a'; c.lineWidth = 5; c.beginPath(); c.ellipse(bx, 0, 14, 70, 0, 0, 7); c.fill(); c.stroke(); } c.restore();
  trace(c, lisse([[-30, -56], [0, -80], [40, -60]]), O, 4); trace(c, lisse([[0, 40], [20, 70], [40, 46]]), O, 4);
  oeil(c, 70, -14, 12, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: O });
  bouche(c, 86, 14, 102, 10, sourire, 3);
  if (grand) { plein(c, '#e04a8a'); c.beginPath(); c.moveTo(60, -70); c.lineTo(70, -100); c.lineTo(84, -76); c.lineTo(96, -98); c.lineTo(100, -66); c.closePath(); remplir(c); }
  c.restore();
}
// l'anémone de mer (origine au pied) ; pique : flash sur les tentacules
function anemone(c, x, y, s, t = 0, col = '#c86ab0', pique = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  plein(c, '#8a3a6a'); c.beginPath(); c.moveTo(-120, 0); c.quadraticCurveTo(-130, -80, -90, -110); c.lineTo(90, -110); c.quadraticCurveTo(130, -80, 120, 0); c.closePath(); remplir(c);
  for (let i = 0; i < 26; i++) { const bx = -110 + i * 8.8, ph = t * 1.6 + i * .5; c.strokeStyle = T2; c.lineWidth = 18; c.lineCap = 'round'; c.beginPath(); c.moveTo(bx, -100); c.quadraticCurveTo(bx + Math.sin(ph) * 50, -200, bx + Math.sin(ph + 1) * 70, -270 - (i % 3) * 20); c.stroke(); c.strokeStyle = pique && Math.sin(t * 20 + i) > .5 ? '#fff8a0' : col; c.lineWidth = 11; c.stroke(); rond(c, bx + Math.sin(ph + 1) * 70, -272 - (i % 3) * 20, 8, '#f8c0e0'); }
  c.restore();
}

// ---------------------------------------------------------------- BOBBY, le crabe boxeur ; o : { boxe (0..1), seule (une seule anémone), coupe 0..1 (déchire) }
function crabeBoxeur(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, boxe = 0, seule = 0, frotte = 0 } = o;
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 100);
  for (let i = 0; i < 3; i++) for (const sg of [-1, 1]) { c.strokeStyle = T2; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); c.moveTo(sg * 40, -30); c.lineTo(sg * (70 + i * 14), -50 + i * 6); c.lineTo(sg * (80 + i * 18), 0); c.stroke(); }
  const car = lisse([[-80, -36], [-60, -100], [60, -100], [80, -36], [50, -20], [-50, -20]]); trace(c, car, '#f0e0c0'); c.save(); c.clip(car); for (let i = 0; i < 18; i++) { c.strokeStyle = ['#e04a3a', '#6a3a1a', '#f4a040'][i % 3]; c.lineWidth = 5; c.beginPath(); c.rect(-80 + (i % 6) * 28, -100 + Math.floor(i / 6) * 28, 24, 24); c.stroke(); } c.restore(); volume(c, car, -100, -20);
  for (const dx of [-20, 20]) { c.strokeStyle = T2; c.lineWidth = 6; c.beginPath(); c.moveTo(dx, -96); c.lineTo(dx, -130); c.stroke(); trace(c, ell(dx, -136, 11, 11), '#f4f0e0', 4); rond(c, dx + regard[0] * 3, -136, 5, '#1a1008'); }
  bouche(c, -14, -46, 14, -46, sourire, 3);
  // pinces levées avec pompons
  for (const [sg, k] of [[-1, 0], [1, 1]]) { const b = boxe ? Math.max(0, Math.sin(t * 8 + k * Math.PI)) * boxe : 0, fr = frotte ? Math.abs(Math.sin(t * 5 + k)) * frotte : 0; const px = sg * (90 + (sg > 0 ? b * 60 : b * 20)), py = -150 + b * 30 + fr * 140; c.strokeStyle = T2; c.lineWidth = 12; c.beginPath(); c.moveTo(sg * 50, -60); c.quadraticCurveTo(sg * 90, -80, px, py + 30); c.stroke(); c.strokeStyle = '#f0e0c0'; c.lineWidth = 6; c.stroke();
    if (!(seule && sg < 0)) { for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2 + t; c.strokeStyle = '#f8f0f8'; c.lineWidth = 5; c.beginPath(); c.moveTo(px, py); c.lineTo(px + Math.cos(a) * 34, py + Math.sin(a) * 34); c.stroke(); } rond(c, px, py, 16, '#f0c0d8'); } }
  c.restore();
}

// ---------------------------------------------------------------- LOLA, le labre nettoyeur (origine au centre) ; o : { danse, mord }
function labre(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .6, t = 0, danse = 0, mord = 0, tache = 0 } = o;
  const B = '#4a9ae8';
  c.save(); c.translate(x, y); c.rotate(danse ? Math.sin(t * 8) * .15 : 0); c.scale(s, s); const q = Math.sin(t * 7);
  c.save(); c.translate(-120, 0); c.rotate(q * .2); trace(c, lisse([[10, 0], [-40, -26], [-46, 0], [-40, 26]]), B, 4); c.restore();
  const corps = lisse([[-130, 0], [-60, -30], [60, -28], [130, -6], [126, 10], [60, 26], [-60, 26]]); trace(c, corps, B); volume(c, corps, -30, 26);
  c.save(); c.clip(corps); c.fillStyle = '#1a1a2a'; c.beginPath(); c.moveTo(130, -6); c.lineTo(-140, -14); c.lineTo(-140, 10); c.lineTo(130, 6); c.fill(); c.fillStyle = '#e8f4ff'; c.fillRect(-140, 14, 280, 20); c.restore();
  if (tache) rond(c, -20, 18, 10, '#8a4a2a');
  oeil(c, 96, -10, 8, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: B });
  if (mord) { plein(c, '#fff'); c.beginPath(); c.moveTo(126, -4); c.lineTo(140, 0); c.lineTo(126, 6); c.closePath(); remplir(c); } else bouche(c, 112, 6, 128, 2, sourire, 3);
  c.restore();
}
// le mérou (client) : gueule ouverte
function merou(c, x, y, s, o = {}) {
  const { t = 0, gueule = 0, sursaut = 0, ferme = 0 } = o;
  const G = '#8a6a4a';
  c.save(); c.translate(x, y - sursaut * 30); c.rotate(-sursaut * .1); c.scale(s, s);
  c.save(); c.translate(-280, 0); c.rotate(Math.sin(t * 2) * .1); trace(c, lisse([[20, 0], [-80, -70], [-90, 0], [-80, 70]]), G, 5); c.restore();
  const corps = lisse([[-300, 0], [-200, -120], [80, -140], [260, -80], [300, 0], [260, 90], [80, 130], [-200, 110]]); trace(c, corps, G); volume(c, corps, -140, 130);
  c.save(); c.clip(corps); c.fillStyle = 'rgba(60,40,20,.35)'; for (let i = 0; i < 30; i++) { c.beginPath(); c.arc(-250 + (i % 10) * 54, -90 + Math.floor(i / 10) * 70, 12, 0, 7); c.fill(); } c.restore();
  plein(c, '#5a1a1a'); c.beginPath(); c.ellipse(280, 20, 30 + gueule * 30, 10 + gueule * 60, 0, 0, 7); remplir(c);
  oeil(c, 180, -50, 18, { iris: '#c8a020', ferme, trait: T2, paupiere: G });
  c.restore();
}

// ---------------------------------------------------------------- AGATHE, la fourmi de l'acacia ; o : { casque, attaque, porte }
function fourmiAcacia(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .3, t = 0, marche = 0, casque = 0, attaque = 0, porte = 0 } = o;
  const O = '#d0701a';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 90);
  for (let i = 0; i < 3; i++) { const a = marche ? Math.sin(marche + i * 2) * .3 : 0; c.save(); c.translate(-10 + i * 30, -40); c.rotate(a); c.strokeStyle = T2; c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.lineTo(-20 + i * 10, 24); c.lineTo(-30 + i * 14, 40); c.stroke(); c.restore(); }
  trace(c, ell(-80, -50, 46, 32, -.2), O, 5);
  trace(c, ell(-26, -46, 14, 10), O, 4);
  trace(c, ell(20, -54, 34, 20), O, 5);
  c.save(); c.translate(70, -64 - attaque * 10); c.rotate(-attaque * .3);
  trace(c, ell(0, 0, 32, 28), O, 5);
  c.strokeStyle = T2; c.lineWidth = 4; for (const k of [0, 1]) { c.beginPath(); c.moveTo(10, -24); c.quadraticCurveTo(30 + k * 10, -70, 60 + k * 10, -60); c.stroke(); }
  c.strokeStyle = T2; c.lineWidth = 6; c.beginPath(); c.moveTo(28, 14); c.lineTo(50, 22 + attaque * 10); c.moveTo(28, 20); c.lineTo(46, 30 - attaque * 4); c.stroke();
  oeil(c, 12, -6, 9, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: O });
  if (casque > 0) { plein(c, '#3a5a3a'); c.beginPath(); c.arc(0, -8, 34, Math.PI, 0); c.closePath(); remplir(c); }
  if (porte) rond(c, 54, 30, 12, '#f4a020');
  c.restore();
  c.restore();
}
// l'acacia corne-de-bœuf (origine au pied)
function acacia(c, x, y, s, t = 0, k = 1) {
  c.save(); c.translate(x, y); c.scale(s, s);
  c.strokeStyle = T2; c.lineWidth = 46; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -380); c.stroke(); c.strokeStyle = '#7a5a3a'; c.lineWidth = 32; c.stroke();
  for (const [bx, by, a] of [[0, -200, -.9], [0, -280, .8], [0, -360, -.6], [0, -380, .5]]) { c.save(); c.translate(bx, by); c.rotate(a); c.strokeStyle = T2; c.lineWidth = 20; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -220); c.stroke(); c.strokeStyle = '#7a5a3a'; c.lineWidth = 12; c.stroke();
    for (let i = 0; i < 4; i++) { c.save(); c.translate(0, -50 - i * 44); for (const sg of [-1, 1]) { c.save(); c.scale(sg, 1); plein(c, '#e8d8b0'); c.beginPath(); c.moveTo(6, 0); c.quadraticCurveTo(40, -6, 54, -30); c.quadraticCurveTo(34, 6, 6, 10); c.closePath(); remplir(c); c.restore(); } c.restore(); }
    for (let i = 0; i < 8; i++) { c.save(); c.translate(i % 2 ? 26 : -26, -40 - i * 24); c.rotate(i % 2 ? .4 : -.4); trace(c, ell(0, 0, 18, 7), '#6a9a3a', 3); c.restore(); }
    rond(c, 0, -226, 9, '#f4a020'); c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- PAULIN, le paresseux à trois doigts (suspendu, origine à la branche) ; o : { vert 0..1, tourne (tête), descend, papillons }
function paresseux(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .7, t = 0, vert = .5, tourne = 0, papillons = 0, mange = 0 } = o;
  const P = `rgb(${Math.round(160 - vert * 50)},${Math.round(140 + vert * 10)},${Math.round(110 - vert * 40)})`, PS = '#6a5a40';
  c.save(); c.translate(x, y); c.scale(s, s);
  // bras et jambes accrochés à la branche
  for (const [hx, bx] of [[-120, -60], [-50, -10], [70, 30], [140, 80]]) { c.strokeStyle = T2; c.lineWidth = 40; c.lineCap = 'round'; c.beginPath(); c.moveTo(hx, 0); c.quadraticCurveTo(hx + (bx - hx) * .3, 80, bx, 150); c.stroke(); c.strokeStyle = P; c.lineWidth = 28; c.stroke(); c.strokeStyle = '#3a2a1a'; c.lineWidth = 5; for (let k = -1; k <= 1; k++) { c.beginPath(); c.moveTo(hx + k * 8, 10); c.quadraticCurveTo(hx + k * 8 + 6, -14, hx + k * 8 - 6, -16); c.stroke(); } }
  // corps suspendu
  const corps = lisse([[-160, 150], [-60, 110], [80, 110], [180, 160], [160, 230], [0, 260], [-150, 230]]); trace(c, corps, P); volume(c, corps, 110, 260);
  c.save(); c.clip(corps); c.strokeStyle = 'rgba(80,110,40,.45)'; c.lineWidth = 4; for (let i = 0; i < 40; i++) { const px = -150 + hash(i) * 320, py = 110 + hash(i + 3) * 150; c.beginPath(); c.moveTo(px, py); c.lineTo(px + 6, py + 20); c.stroke(); } c.restore();
  // tête (sous le corps, tourne vers nous)
  c.save(); c.translate(180 + tourne * -20, 200); c.rotate(.4 - tourne * .4);
  trace(c, ell(0, 0, 56, 50), P, 6);
  trace(c, ell(10, 10, 40, 32), '#e8dcc0', 4);
  c.fillStyle = '#3a2a1a'; for (const sg of [-1, 1]) { c.beginPath(); c.ellipse(10 + sg * 20, 0, 18, 9, sg * .3, 0, 7); c.fill(); }
  for (const sg of [-1, 1]) oeil(c, 10 + sg * 20, -2, 7, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: '#3a2a1a', paupiere: '#3a2a1a' });
  rond(c, 10, 18, 6, '#2a1a10'); bouche(c, -4, 30, 24, 30, sourire, 3);
  if (mange) { c.save(); c.translate(26, 34); trace(c, ell(0, 0, 14, 8, .4), '#5a9a3a', 3); c.restore(); }
  c.restore();
  if (papillons > 0) { c.save(); c.globalAlpha = papillons; for (let i = 0; i < 8; i++) { const a = t * 1.5 + i * .8, px = Math.cos(a) * (140 + i * 12), py = 180 + Math.sin(a * 1.3) * 120; papillonNuit(c, px, py, .8, t + i); } c.restore(); }
  c.restore();
}
function papillonNuit(c, x, y, s, t) { c.save(); c.translate(x, y); c.scale(s, s); const k = .4 + .6 * Math.abs(Math.sin(t * 14)); c.fillStyle = '#a89070'; c.strokeStyle = T2; c.lineWidth = 2; for (const sg of [-1, 1]) { c.beginPath(); c.ellipse(sg * 10 * k, 0, 12 * k, 8, sg * .3, 0, 7); c.fill(); c.stroke(); } c.fillStyle = '#5a4a3a'; c.fillRect(-2, -8, 4, 16); c.restore(); }
function tique(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); trace(c, ell(0, 0, 10, 8), '#5a3a2a', 2); c.strokeStyle = T2; c.lineWidth = 2; for (let i = 0; i < 4; i++) for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(sg * 6, -4 + i * 3); c.lineTo(sg * 14, -6 + i * 4); c.stroke(); } c.restore(); }
