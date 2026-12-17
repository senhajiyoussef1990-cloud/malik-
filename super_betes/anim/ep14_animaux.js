// Personnages de l'épisode 14 « Les Séducteurs ». Profil, tête à droite, origine au sol (sauf la frégate en vol : au centre).

// ---------------------------------------------------------------- FABIEN, la frégate superbe ; o : { ballon 0..1, ailes 0..1 (ouvertes), vol, tete (levée) }
function fregate(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], t = 0, ballon = 0, ailes = 0, vol = 0, tete = 0 } = o;
  const N = '#1a1a24', NR = '#2a2a3a';
  c.save(); c.translate(x, y); c.scale(s, s); if (!vol) ombreSol(c, 120);
  const by = vol ? 0 : -110, tr = ailes ? Math.sin(t * 30) * .05 * ailes : 0;
  if (!vol) for (const dx of [-10, 20]) { c.strokeStyle = '#3a3a3a'; c.lineWidth = 8; c.beginPath(); c.moveTo(dx, by + 30); c.lineTo(dx, 0); c.stroke(); }
  // ailes
  if (vol) { const a = Math.sin(t * 3) * .25; for (const sg of [-1, 1]) { c.save(); c.translate(0, by - 10); c.scale(1, sg); c.rotate(a * sg); trace(c, lisse([[30, 0], [-40, -150], [-200, -330], [-160, -340], [10, -170], [60, -10]]), N, 6); c.restore(); } }
  else if (ailes > 0) for (const sg of [-1, 1]) { c.save(); c.translate(-10, by - 30); c.rotate(-sg * (1.1 + tr) * ailes - .1); trace(c, lisse([[0, 0], [-80, -60], [-300, -90], [-280, -60], [-60, 10]]), N, 6); c.restore(); }
  // queue fourchue
  trace(c, lisse([[-80, by], [-240, by - 30], [-140, by + 6], [-240, by + 40], [-80, by + 20]]), N, 5);
  const corps = lisse([[-100, by], [-40, by - 50], [60, by - 50], [110, by - 20], [90, by + 30], [-60, by + 34]]); trace(c, corps, N); volume(c, corps, by - 50, by + 34);
  if (!vol && !ailes) trace(c, lisse([[-90, by - 20], [10, by - 44], [60, by - 10], [-40, by + 20]]), NR, 5);
  // tête
  c.save(); c.translate(100, by - 50); c.rotate(-tete * .8);
  // ballon rouge sous le bec
  if (ballon > 0) { const r = 20 + 90 * ballon; c.save(); trace(c, ell(30, 40 + r * .7, r * 1.05, r), '#e0202a', 6); c.fillStyle = 'rgba(255,255,255,.35)'; c.beginPath(); c.ellipse(10, 20 + r * .5, r * .35, r * .2, -.5, 0, 7); c.fill(); c.restore(); }
  trace(c, ell(0, 0, 36, 30), N, 5);
  c.strokeStyle = T2; c.lineWidth = 14; c.lineCap = 'round'; c.beginPath(); c.moveTo(24, 4); c.lineTo(130, 10); c.quadraticCurveTo(142, 12, 136, 26); c.stroke(); c.strokeStyle = '#8a8a90'; c.lineWidth = 8; c.beginPath(); c.moveTo(24, 4); c.lineTo(130, 10); c.quadraticCurveTo(142, 12, 136, 26); c.stroke();
  oeil(c, 8, -8, 10, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: N });
  c.restore();
  c.restore();
}

// ---------------------------------------------------------------- VICTOR, le crabe violoniste ; o : { agite (0..1, phase via t), petite (pince repoussée légère), sans (pince perdue) }
function crabeViolon(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, agite = 0, legere = 0, sans = 0 } = o;
  const C1 = '#3a8ad8', C2 = '#e0a020';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 110);
  // pattes
  for (let i = 0; i < 4; i++) for (const sg of [-1, 1]) { c.strokeStyle = T2; c.lineWidth = 8; c.lineCap = 'round'; c.beginPath(); c.moveTo(sg * 50, -40); c.lineTo(sg * (80 + i * 16), -60 + i * 6); c.lineTo(sg * (90 + i * 20), 0); c.stroke(); }
  // carapace
  const car = lisse([[-90, -40], [-70, -100], [70, -100], [90, -40], [60, -20], [-60, -20]]); trace(c, car, C1); volume(c, car, -100, -20);
  c.fillStyle = 'rgba(255,255,255,.25)'; c.beginPath(); c.ellipse(-20, -76, 40, 12, 0, 0, 7); c.fill();
  // yeux sur pédoncules
  for (const dx of [-24, 24]) { c.strokeStyle = T2; c.lineWidth = 8; c.beginPath(); c.moveTo(dx, -98); c.lineTo(dx, -150); c.stroke(); trace(c, ell(dx, -158, 14, 14), '#f4f0e0', 4); rond(c, dx + regard[0] * 4, -158, 6, '#1a1008'); }
  bouche(c, -16, -50, 16, -50, sourire, 4);
  // petite pince (gauche)
  trace(c, ell(-100, -50, 20, 12), C2, 4);
  // GROSSE pince (droite), levée/baissée
  if (!sans) { const a = agite ? -Math.abs(Math.sin(t * 5)) * 1.2 * agite : 0; c.save(); c.translate(80, -60); c.rotate(a); trace(c, ell(40, -10, 40, 18), legere ? '#f0c060' : C2, 5); c.translate(100, -20); const P = lisse([[-30, -40], [80, -70], [140, -40], [120, 0], [40, 10], [-30, 30]]); trace(c, P, legere ? '#f8e0a0' : C2, 6); c.save(); c.translate(40, 10); trace(c, lisse([[0, 0], [90, 10], [100, 30], [0, 26]]), legere ? '#f0d080' : '#c88010', 5); c.restore(); if (legere) { c.fillStyle = 'rgba(255,255,255,.4)'; c.beginPath(); c.ellipse(40, -30, 50, 14, -.2, 0, 7); c.fill(); } c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- MAXIME, le manakin à tête rouge ; o : { glisse (vitesse des pattes), claque }
function manakin(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .4, t = 0, glisse = 0, claque = 0, femelle = 0 } = o;
  const N = femelle ? '#6a8a3a' : '#1a1a22', TR = femelle ? '#7a9a4a' : '#e0202a';
  c.save(); c.translate(x, y); c.scale(s, s);
  // pattes qui glissent
  for (const ph of [0, Math.PI]) { const k = glisse ? Math.sin(t * 30 + ph) * 16 : 0; c.strokeStyle = '#c8a070'; c.lineWidth = 5; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, -60); c.lineTo(k, -6); c.lineTo(k + 14, 0); c.stroke(); }
  // cuisses jaunes
  if (!femelle) { trace(c, ell(0, -64, 18, 16), '#f4d020', 4); }
  // queue
  trace(c, lisse([[-50, -90], [-110, -80], [-110, -66], [-50, -74]]), N, 4);
  const corps = lisse([[-60, -90], [-10, -130], [50, -126], [70, -90], [40, -56], [-40, -60]]); trace(c, corps, N); volume(c, corps, -130, -56);
  // aile
  const ac = claque ? Math.abs(Math.sin(t * 25)) * .8 : 0; c.save(); c.translate(-10, -110); c.rotate(-ac); trace(c, lisse([[0, 0], [-60, 10], [-50, 30], [20, 20]]), N, 4); c.restore();
  if (claque && Math.sin(t * 25) > .7) { titre(c, 'CLAC', -40, -190, 30, { couleur: JAUNE }); }
  // tête rouge
  trace(c, ell(56, -134, 36, 32), TR, 5);
  plein(c, '#d8d0b0'); c.beginPath(); c.moveTo(86, -134); c.lineTo(110, -128); c.lineTo(86, -122); c.closePath(); remplir(c);
  oeil(c, 66, -140, 9, { iris: '#f4f0e0', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: TR });
  c.restore();
}

// ---------------------------------------------------------------- PAOLO, l'araignée-paon ; o : { eventail 0..1, danse (phase), femelle }
function araigneePaon(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, eventail = 0, danse = 0, femelle = 0 } = o;
  const B = femelle ? '#8a7050' : '#4a3a2a';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 90);
  const bal = danse ? Math.sin(t * 6) * 16 : 0;
  c.translate(bal, 0);
  // pattes arrière
  for (let i = 0; i < 3; i++) for (const sg of [-1, 1]) { c.strokeStyle = T2; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); c.moveTo(sg * 20 + 10, -50); c.lineTo(sg * (60 + i * 16) + 10, -80 + i * 10); c.lineTo(sg * (80 + i * 20) + 10, 0); c.stroke(); }
  // éventail (abdomen déplié, vu de face au-dessus)
  if (!femelle) { const k = ease(eventail); c.save(); c.translate(-20, -70); if (k > .05) { c.save(); c.scale(1, k); const E = lisse([[-120, 0], [-130, -110], [-60, -170], [0, -180], [60, -170], [130, -110], [120, 0]]); trace(c, E, '#e04a2a', 6); c.save(); c.clip(E); for (let i = 0; i < 5; i++) { c.strokeStyle = ['#2a6ad8', '#f4a020', '#2ac0c0', '#f4d040', '#2a6ad8'][i]; c.lineWidth = 18; c.beginPath(); c.arc(0, 10, 50 + i * 30, Math.PI, 0); c.stroke(); } c.fillStyle = 'rgba(255,255,255,.35)'; c.beginPath(); c.ellipse(-40, -120, 30, 10, -.4, 0, 7); c.fill(); c.restore(); c.restore(); }
    else trace(c, ell(-40, 0, 60, 34), '#6a4a2a', 5); c.restore(); }
  else trace(c, ell(-50, -50, 70, 46), B, 5);
  // céphalothorax
  const ce = lisse([[0, -90], [70, -100], [100, -60], [80, -30], [10, -26], [-14, -50]]); trace(c, ce, B); volume(c, ce, -100, -26);
  // pattes avant (levées en dansant)
  const l = danse ? Math.abs(Math.sin(t * 6)) : 0; for (const k of [0, 1]) { c.strokeStyle = T2; c.lineWidth = 8; c.beginPath(); c.moveTo(80, -60); c.lineTo(130 + k * 10, -120 - l * 60 - k * 10); c.lineTo(150 + k * 20, -150 - l * 80); c.stroke(); c.strokeStyle = '#fff'; c.lineWidth = 4; c.beginPath(); c.moveTo(146 + k * 20, -146 - l * 80); c.lineTo(156 + k * 20, -158 - l * 80); c.stroke(); }
  // gros yeux de face
  for (const [ex, er] of [[74, 18], [96, 12]]) oeil(c, ex, -70, er, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: B });
  bouche(c, 70, -42, 96, -42, sourire, 3);
  if (danse && Math.sin(t * 12) > .5) { c.strokeStyle = 'rgba(255,255,255,.7)'; c.lineWidth = 4; for (let i = 1; i < 3; i++) { c.beginPath(); c.ellipse(0, 4, 80 + i * 30, 10 + i * 4, 0, 0, Math.PI); c.stroke(); } }
  c.restore();
}

// ---------------------------------------------------------------- RAPHAËL, la parotia ; o : { tutu 0..1, danse, plumes (rotation) }
function parotia(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .3, t = 0, tutu = 0, danse = 0 } = o;
  const N = '#14141a';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 110);
  const sh = danse ? Math.sin(t * 5) * 14 : 0, hop = danse ? Math.abs(Math.sin(t * 5)) * 12 : 0;
  c.translate(sh, -hop);
  for (const dx of [-10, 14]) { c.strokeStyle = '#3a3a3a'; c.lineWidth = 7; c.beginPath(); c.moveTo(dx, -60); c.lineTo(dx, 0); c.stroke(); }
  if (tutu > 0) { const k = ease(tutu), rx = 70 + 150 * k, ry = 24 + 46 * k; c.save(); c.translate(10, -90); const J = new Path2D(); for (let i = 0; i <= 40; i++) { const a = i / 40 * Math.PI * 2, r = i % 2 ? .9 : 1; i ? J.lineTo(Math.cos(a) * rx * r, Math.sin(a) * ry * r) : J.moveTo(Math.cos(a) * rx * r, Math.sin(a) * ry * r); } J.closePath(); trace(c, J, N, 6); c.strokeStyle = 'rgba(140,140,190,.4)'; c.lineWidth = 3; for (let i = 0; i < 20; i++) { const a = i / 20 * Math.PI * 2; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(a) * rx * .9, Math.sin(a) * ry * .9); c.stroke(); } plein(c, N); c.beginPath(); c.ellipse(0, -30, 50, 50, 0, 0, 7); remplir(c); c.restore(); }
  else { trace(c, lisse([[-70, -80], [-20, -140], [50, -136], [70, -90], [40, -56], [-40, -56]]), N); trace(c, lisse([[-60, -100], [-150, -60], [-140, -44], [-50, -70]]), N, 4); }
  // plastron irisé
  const hue = (t * 60) % 120; c.fillStyle = `hsl(${160 + hue * .6}, 80%, 55%)`; c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.ellipse(50, -110, 20, 26, 0, 0, 7); c.fill(); c.stroke();
  // tête + 6 plumes à disque
  c.save(); c.translate(60, -150);
  const rot = danse ? Math.sin(t * 9) * .5 : 0;
  for (let i = 0; i < 6; i++) { const a = -Math.PI / 2 + (i - 2.5) * .35 + rot; const L = 110; c.strokeStyle = N; c.lineWidth = 3; c.beginPath(); c.moveTo(0, -10); c.quadraticCurveTo(Math.cos(a) * L * .5, Math.sin(a) * L * .5 - 20, Math.cos(a) * L, Math.sin(a) * L); c.stroke(); rond(c, Math.cos(a) * L, Math.sin(a) * L, 9, N); }
  trace(c, ell(0, 0, 30, 28), N, 5);
  c.fillStyle = '#c0d0ff'; c.beginPath(); c.ellipse(-6, -24, 18, 6, 0, 0, 7); c.fill();
  plein(c, '#2a2a2a'); c.beginPath(); c.moveTo(24, 0); c.lineTo(50, 6); c.lineTo(24, 12); c.closePath(); remplir(c);
  oeil(c, 10, -4, 9, { iris: '#4ac0ff', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: N });
  c.restore();
  c.restore();
}

// ---------------------------------------------------------------- LÉOPOLD, le ménure superbe ; o : { lyre 0..1 (queue relevée en voile), chante, danse }
function menure(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .4, t = 0, lyre = 0, chante = 0, danse = 0 } = o;
  const B = '#7a5a3a', BC = '#a07a50';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 120);
  const pas = danse ? Math.sin(t * 6) * 10 : 0; c.translate(pas, 0);
  for (const [dx, ph] of [[-10, 0], [20, 1]]) { const k = danse ? Math.max(0, Math.sin(t * 6 + ph * 3)) * 16 : 0; c.strokeStyle = '#4a4040'; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(dx, -100); c.lineTo(dx, -k); c.lineTo(dx + 24, -k); c.stroke(); }
  // queue en lyre : couchée derrière (lyre 0) ou relevée en voile au-dessus du corps (lyre 1)
  const k = ease(lyre), sec = danse ? Math.sin(t * 8) * .06 : 0;
  c.save(); c.translate(-60, -140); c.rotate(-(1 - k) * 1.35 + sec);
  for (let i = 0; i < 16; i++) { const a = -Math.PI / 2 - .9 + i / 15 * 1.8 + (k > .5 ? 0 : 0); const L = 340; c.strokeStyle = i % 5 === 0 ? '#5a3a20' : 'rgba(230,230,235,.8)'; c.lineWidth = i % 5 === 0 ? 7 : 3; c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(Math.cos(a) * L * .6 - 40, Math.sin(a) * L * .6, Math.cos(a) * L, Math.sin(a) * L + 30); c.stroke(); }
  for (const sg of [-1, 1]) { c.strokeStyle = '#8a5a2a'; c.lineWidth = 12; c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(sg * 60, -120, sg * 200, -200, sg * 150, -330); c.stroke(); c.strokeStyle = '#e0b070'; c.lineWidth = 5; c.setLineDash([10, 10]); c.stroke(); c.setLineDash([]); }
  c.restore();
  const corps = lisse([[-80, -140], [-20, -200], [60, -196], [90, -150], [60, -100], [-40, -96]]); trace(c, corps, B); volume(c, corps, -200, -96);
  trace(c, lisse([[-70, -160], [10, -186], [50, -140], [-30, -116]]), BC, 4);
  // tête
  c.save(); c.translate(80, -208);
  trace(c, ell(0, 0, 32, 28), B, 5);
  const bo = chante ? Math.abs(Math.sin(t * 12)) : 0;
  plein(c, '#3a3030'); c.beginPath(); c.moveTo(26, -4); c.lineTo(66, 0 - bo * 8); c.lineTo(26, 6); c.closePath(); remplir(c); c.beginPath(); c.moveTo(26, 6); c.lineTo(62, 10 + bo * 10); c.lineTo(26, 12); c.closePath(); remplir(c);
  oeil(c, 10, -6, 9, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: B });
  c.restore();
  c.restore();
}

// ---------------------------------------------------------------- accessoires
function coeurJ(c, x, y, r, col = '#e04a7a') { c.save(); c.translate(x, y); plein(c, col); c.beginPath(); c.moveTo(0, r * .9); c.bezierCurveTo(-r * 1.4, -r * .1, -r * .6, -r * 1.1, 0, -r * .45); c.bezierCurveTo(r * .6, -r * 1.1, r * 1.4, -r * .1, 0, r * .9); c.closePath(); remplir(c); c.restore(); }
function bulleSon(c, x, y, r, dessin) { plein(c, '#fff'); c.beginPath(); c.ellipse(x, y, r * 1.2, r, 0, 0, 7); remplir(c); c.save(); c.beginPath(); c.ellipse(x, y, r * 1.1, r * .9, 0, 0, 7); c.clip(); dessin(c); c.restore(); }
function bouleDisco(c, x, y, r, t) { c.strokeStyle = '#8a8a90'; c.lineWidth = 3; c.beginPath(); c.moveTo(x, 0); c.lineTo(x, y - r); c.stroke(); plein(c, '#c8c8d8'); c.beginPath(); c.arc(x, y, r, 0, 7); remplir(c); for (let i = 0; i < 24; i++) { c.fillStyle = Math.sin(t * 6 + i * 2.3) > .3 ? '#fff' : '#8a8aa8'; const a = (i % 6) / 6 * Math.PI * 2 + t, b = Math.floor(i / 6) / 4; c.fillRect(x + Math.cos(a) * r * .7 - 6, y - r + 10 + b * r * 1.8, 12, 12); } }
