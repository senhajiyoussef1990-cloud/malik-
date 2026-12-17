// Personnages de l'épisode 11 « Les Dormeurs ». Profil, tête à droite, origine au sol (au centre pour le dauphin, au point d'accroche pour la chauve-souris).

// ---------------------------------------------------------------- GISÈLE, la girafe ; o : { couche 0..1 (tête posée sur la croupe), mange 0..1, oscille }
function girafe(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, couche = 0, mange = 0, oscille = 0 } = o;
  const J = '#f0c060', T_ = '#b8702a';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 260);
  const k = ease(couche), hy = lerp(-300, -110, k);
  // pattes (debout) ou repliées (couchée)
  if (k < .5) for (const [px, ph] of [[-150, 0], [-110, 1], [90, 2], [130, 3]]) { c.lineCap = 'round'; c.strokeStyle = T2; c.lineWidth = 34; c.beginPath(); c.moveTo(px, hy + 20); c.lineTo(px + 4, -10); c.stroke(); c.strokeStyle = ph % 2 ? '#e0b050' : J; c.lineWidth = 22; c.stroke(); trace(c, ell(px + 6, -6, 16, 9), '#3a2a1a', 4); }
  else for (const px of [-140, 60]) trace(c, ell(px, -26, 90, 26), J, 6);
  // corps
  const corps = lisse([[-200, hy], [-150, hy - 70], [60, hy - 90], [170, hy - 60], [180, hy + 20], [80, hy + 60], [-160, hy + 50]]);
  trace(c, corps, J); c.save(); c.clip(corps); for (let i = 0; i < 18; i++) { c.fillStyle = T_; c.beginPath(); c.roundRect(-200 + (i % 6) * 66 + (Math.floor(i / 6) % 2) * 30, hy - 90 + Math.floor(i / 6) * 50, 52, 40, 10); c.fill(); } c.restore(); volume(c, corps, hy - 90, hy + 60);
  // queue
  c.strokeStyle = T2; c.lineWidth = 8; c.beginPath(); c.moveTo(-196, hy - 30); c.quadraticCurveTo(-236, hy + 20 + Math.sin(t * 2) * 10, -230, hy + 70); c.stroke(); rond(c, -230, hy + 76, 10, '#3a2a1a');
  // cou : de l'épaule vers la tête (debout) ou recourbé vers la croupe (couchée)
  const sw = Math.sin(t * 1.2) * 14 * oscille;
  const p0 = [140, hy - 60], p1 = k < .5 ? [190 + sw, hy - 260] : [120, hy - 250], p2 = k < .5 ? [220 + sw, hy - 400 + mange * -40] : [-120, hy - 120];
  c.lineCap = 'round'; c.strokeStyle = T2; c.lineWidth = 86; c.beginPath(); c.moveTo(...p0); c.quadraticCurveTo(...p1, ...p2); c.stroke(); c.strokeStyle = J; c.lineWidth = 72; c.stroke();
  c.save(); c.setLineDash([30, 38]); c.strokeStyle = T_; c.lineWidth = 40; c.beginPath(); c.moveTo(...p0); c.quadraticCurveTo(...p1, ...p2); c.stroke(); c.restore();
  // crinière
  c.strokeStyle = '#a0602a'; c.lineWidth = 12; c.beginPath(); c.moveTo(p0[0] - 30, p0[1] - 10); c.quadraticCurveTo(p1[0] - 36, p1[1], p2[0] - 30, p2[1] + 10); c.stroke();
  // tête
  c.save(); c.translate(p2[0], p2[1]); if (k >= .5) c.scale(-1, 1);
  for (const dx of [-10, 14]) { c.strokeStyle = T2; c.lineWidth = 8; c.beginPath(); c.moveTo(dx, -40); c.lineTo(dx - 4, -80); c.stroke(); rond(c, dx - 4, -84, 10, '#7a4a2a'); }
  trace(c, ell(-30, -30, 26, 12, -.5), J, 5);
  const tete = lisse([[-30, -46], [40, -50], [110, -20], [120, 10], [60, 26], [-30, 20]]); trace(c, tete, J); volume(c, tete, -50, 26);
  rond(c, 104, -6, 6, '#3a2a1a');
  oeil(c, 30, -20, 13, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: J });
  bouche(c, 70, 16, 112, 12, sourire, 4);
  if (mange > 0) { c.strokeStyle = '#d04a8a'; c.lineWidth = 10; c.lineCap = 'round'; c.beginPath(); c.moveTo(118, 6); c.quadraticCurveTo(150, -10 - Math.sin(t * 6) * 10, 150, -40); c.stroke(); }
  c.restore();
  c.restore();
}

// ---------------------------------------------------------------- DORIAN, le grand dauphin (nage, origine au centre) ; o : { oeil: 1 ouvert / 0 fermé (œil visible), bonnet, souffle }
function dauphin(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .9, t = 0, bonnet = 0, souffle = 0, nage = 1 } = o;
  const G = '#7a8ca8', GC = '#e8eef4';
  c.save(); c.translate(x, y); c.scale(s, s); const q = Math.sin(t * 3) * nage;
  c.save(); c.translate(-280, 0); c.rotate(q * .2); trace(c, lisse([[40, -10], [-30, -10], [-100, -70], [-110, -50], [-70, 0], [-110, 50], [-100, 70], [-30, 10], [40, 10]]), G); c.restore();
  const corps = lisse([[-290, 0], [-160, -60], [20, -90], [150, -70], [220, -30], [300, -6], [300, 10], [200, 20], [40, 60], [-150, 40]]); trace(c, corps, G); c.save(); c.clip(corps); c.fillStyle = GC; c.beginPath(); c.ellipse(40, 60, 260, 50, 0, 0, 7); c.fill(); c.restore(); volume(c, corps, -90, 60);
  trace(c, lisse([[-20, -80], [-60, -150], [-80, -150], [-80, -84]]), G, 6);
  c.save(); c.translate(20, 40); c.rotate(.6 + q * .1); trace(c, ell(0, 30, 20, 50), G, 5); c.restore();
  rond(c, 120, -82, 6, '#2a3a4a');
  if (souffle > 0) { c.save(); c.globalAlpha = souffle; for (let i = 0; i < 8; i++) { const u = (t * 1.2 + i / 8) % 1; rond(c, 120 + Math.sin(i * 2) * 30 * u, -90 - u * 200, 14 + u * 16, 'rgba(255,255,255,.75)'); } c.restore(); }
  oeil(c, 170, -30, 13, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: G });
  bouche(c, 200, 8, 296, 2, sourire, 5);
  if (bonnet > 0) { c.save(); c.globalAlpha = bonnet; plein(c, '#4a7ad8'); c.beginPath(); c.moveTo(90, -84); c.quadraticCurveTo(160, -150, 230, -40); c.lineTo(250, -60); c.quadraticCurveTo(200, -160, 120, -150); c.closePath(); remplir(c); rond(c, 250, -60, 16, '#fff'); c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- BORIS, l'ours brun ; o : { boule 0..1 (endormi roulé), maigre 0..1, ceinture }
function ourson(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, boule = 0, maigre = 0, ceinture = 0 } = o;
  const B = '#8a5a32', BC = '#b8885a';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 280);
  const k = ease(boule), m = 1 - maigre * .25, resp = 1 + Math.sin(t * (boule ? .9 : 2)) * (boule ? .04 : .01);
  if (k > .5) { // roulé en boule, museau dans les pattes
    const b = ell(0, -130, 250 * m * resp, 130 * resp); trace(c, b, B); volume(c, b, -260, 0);
    c.save(); c.clip(b); c.fillStyle = 'rgba(60,30,10,.18)'; for (let i = 0; i < 30; i++) c.fillRect(-250 + hash(i) * 500, -260 + hash(i + 1) * 260, 3, 14); c.restore();
    c.save(); c.translate(140, -90); trace(c, ell(0, 0, 90, 70), B); for (const dx of [-30, 40]) trace(c, ell(dx, -60, 24, 22), B, 5); trace(c, ell(70, 20, 44, 30), BC, 5); trace(c, ell(104, 10, 14, 10), '#2a1a0a', 4); oeil(c, 30, -16, 10, { ferme: 1, trait: T2, paupiere: B }); c.restore();
    trace(c, ell(60, -20, 60, 30), B, 5); for (let i = 0; i < 4; i++) { c.strokeStyle = '#e8dcc0'; c.lineWidth = 5; c.beginPath(); c.moveTo(100 + i * 8, -10); c.lineTo(112 + i * 8, 6); c.stroke(); }
  } else {
    for (const [px, ph] of [[-160, 0], [-90, 1], [110, 2], [170, 3]]) { const g = o.marche ? Math.sin(o.marche + ph * 1.6) * 14 : 0; trace(c, lisse([[px - 32 + g, -150], [px + 30 + g, -150], [px + 26 + g, -10], [px - 30 + g, -10]]), ph % 2 ? '#7a4a28' : B, 7); trace(c, ell(px + 4 + g, -10, 38, 14), '#5a3a1a', 5); }
    const corps = lisse([[-230, -150], [-180, -290], [0, -330 * m - 10], [160, -300], [220, -200], [180, -120], [0, -110], [-200, -110]]); trace(c, corps, B); volume(c, corps, -330, -110);
    if (maigre > 0) { c.strokeStyle = 'rgba(60,30,10,.4)'; c.lineWidth = 4; for (let i = 0; i < 4; i++) { c.beginPath(); c.moveTo(-40 + i * 30, -280); c.quadraticCurveTo(-30 + i * 30, -200, -40 + i * 30, -130); c.stroke(); } }
    if (ceinture > 0) { plein(c, '#3a2a1a'); c.beginPath(); c.rect(-60, -330, 40, 220); remplir(c); plein(c, '#d8b040'); c.beginPath(); c.rect(-66, -240, 52, 40); remplir(c); }
    c.save(); c.translate(230, -290); for (const dx of [-50, 0]) trace(c, ell(dx, -70, 26, 24), B, 5);
    const tete = ell(0, 0, 90, 76); trace(c, tete, B); volume(c, tete, -76, 76);
    trace(c, ell(76, 26, 50, 34), BC, 5); trace(c, ell(118, 12, 18, 13), '#2a1a0a', 4);
    oeil(c, 30, -16, 12, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: B }); bouche(c, 80, 50, 116, 44, sourire, 4); c.restore();
  }
  c.restore();
}

// ---------------------------------------------------------------- KARINE, le koala (assise dans une fourche, origine = assise) ; o : { mache, gratte 0..1, bave, fete }
function koala(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, mache = 0, gratte = 0, bave = 0, fete = 0 } = o;
  const G = '#a8a8b0', GC = '#e8e4e0';
  c.save(); c.translate(x, y); c.scale(s, s);
  const corps = lisse([[-90, 0], [-110, -120], [-60, -200], [40, -200], [90, -120], [70, 0]]); trace(c, corps, G); volume(c, corps, -200, 0);
  c.save(); c.clip(corps); c.fillStyle = GC; c.beginPath(); c.ellipse(20, -60, 60, 70, 0, 0, 7); c.fill(); c.restore();
  // patte arrière qui gratte l'oreille
  trace(c, ell(-20, -10, 60, 26), G, 6);
  // tête
  c.save(); c.translate(30, -250);
  for (const dx of [-80, 90]) { trace(c, ell(dx, -40, 52, 48), G, 6); c.fillStyle = GC; c.beginPath(); c.ellipse(dx, -40, 32, 30, 0, 0, 7); c.fill(); }
  const tete = ell(0, 0, 100, 84); trace(c, tete, G); volume(c, tete, -84, 84);
  trace(c, lisse([[0, -20], [30, -20], [40, 30], [20, 50], [-10, 50], [-24, 30]]), '#2a2a30', 5);
  for (const dx of [-50, 54]) oeil(c, dx, -24, 11, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: G });
  bouche(c, -10, 66 + Math.abs(Math.sin(t * 8)) * 6 * mache, 30, 66, sourire, 4);
  if (mache > 0) { c.save(); c.translate(26, 70); c.rotate(.4); trace(c, ell(30, 0, 40, 12), '#6a9a7a', 4); c.restore(); }
  if (bave > 0) { c.fillStyle = 'rgba(200,230,255,.8)'; c.beginPath(); c.ellipse(-4, 80 + bave * 10, 5, 8 + bave * 8, 0, 0, 7); c.fill(); }
  if (fete > 0) { c.save(); c.globalAlpha = fete; plein(c, '#e04a8a'); c.beginPath(); c.moveTo(-40, -76); c.lineTo(20, -200); c.lineTo(60, -70); c.closePath(); remplir(c); rond(c, 20, -204, 14, JAUNE); c.restore(); }
  c.restore();
  if (gratte > 0) { c.save(); c.translate(-60, -60); c.rotate(lerp(.3, Math.PI - .2, gratte) + Math.sin(t * 20) * .1 * gratte); c.lineCap = 'round'; c.strokeStyle = T2; c.lineWidth = 40; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, 220); c.stroke(); c.strokeStyle = G; c.lineWidth = 28; c.stroke(); rond(c, 0, 224, 20, '#8a8a92'); c.restore(); }
  // bras qui serre la branche
  trace(c, lisse([[50, -170], [110, -150], [130, -120], [90, -120]]), G, 6);
  c.restore();
}

// ---------------------------------------------------------------- LÉON, le loir ; o : { boule 0..1, gras 0..1, mange, echarpe }
function loir(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .6, t = 0, boule = 0, gras = 0, mange = 0 } = o;
  const G = '#9a9aa4', GC = '#e8e4ea';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 160);
  const g = 1 + gras * .35, k = ease(boule);
  // queue en plumeau
  if (k < .5) { c.save(); c.translate(-90, -60); c.rotate(-.6 + Math.sin(t * 2) * .1); trace(c, lisse([[0, 0], [-60, -60], [-130, -150], [-110, -200], [-50, -140], [10, -40]]), G, 6); c.restore(); }
  const corps = ell(0, -70 * g, 110 * g, 70 * g); trace(c, corps, G); volume(c, corps, -140 * g, 0);
  c.save(); c.clip(corps); c.fillStyle = GC; c.beginPath(); c.ellipse(30, -20, 90 * g, 34 * g, 0, 0, 7); c.fill(); c.restore();
  if (k >= .5) { c.save(); c.strokeStyle = T2; c.lineWidth = 46; c.lineCap = 'round'; c.beginPath(); c.arc(0, -70 * g, 96 * g, 2.4, 6.6); c.stroke(); c.strokeStyle = G; c.lineWidth = 34; c.stroke(); c.restore(); }
  // tête
  c.save(); c.translate(lerp(110 * g, 50, k), lerp(-90 * g, -60, k)); c.rotate(k * .8);
  trace(c, ell(-10, -50, 24, 26), G, 5); c.fillStyle = '#e8b8c0'; c.beginPath(); c.ellipse(-10, -50, 12, 14, 0, 0, 7); c.fill();
  const tete = ell(20, 0, 54, 46); trace(c, tete, G); volume(c, tete, -46, 46);
  c.fillStyle = 'rgba(40,40,50,.5)'; c.beginPath(); c.ellipse(26, -8, 30, 16, 0, 0, 7); c.fill();
  trace(c, ell(70, 8, 8, 7), '#3a2a2a', 3);
  oeil(c, 30, -8, 16, { iris: '#0a0a0a', ferme: Math.max(ferme, k), rx: regard[0], ry: regard[1], trait: T2, paupiere: G });
  bouche(c, 46, 26, 68, 22, sourire, 3);
  if (mange > 0) { c.save(); c.translate(70, 36 + Math.sin(t * 14) * 3); trace(c, lisse([[-14, 0], [0, -18], [14, 0], [0, 10]]), '#a0703a', 4); c.restore(); }
  c.restore();
  c.restore();
}

// ---------------------------------------------------------------- BASILE, la petite chauve-souris brune (pendue la tête en bas, origine = pieds) ; o : { enveloppe 0..1, vol, cri, bonnet, rosee }
function pipistrelle(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, enveloppe = 1, vol = 0, cri = 0, bonnet = 0, rosee = 0 } = o;
  const B = '#7a5a3a', A = '#4a3428';
  c.save(); c.translate(x, y); c.scale(s, s);
  if (vol > .5) { c.translate(0, 120); const b = Math.sin(t * 16) * .6; for (const sg of [-1, 1]) { c.save(); c.scale(sg, 1); c.rotate(b); trace(c, lisse([[10, -10], [90, -70], [170, -40], [150, 0], [110, -6], [80, 20], [30, 20]]), A, 6); c.restore(); } trace(c, ell(0, 0, 30, 38), B); for (const sg of [-1, 1]) trace(c, lisse([[sg * 10, -30], [sg * 26, -66], [sg * 30, -26]]), B, 4); for (const sg of [-1, 1]) oeil(c, sg * 11, -12, 6, { iris: '#1a1008', trait: T2 }); if (cri > 0) for (let i = 0; i < 4; i++) { const q = (t * 1.6 + i / 4) % 1; c.strokeStyle = `rgba(150,220,255,${(1 - q) * cri})`; c.lineWidth = 5; c.beginPath(); c.arc(0, 10, 30 + q * 200, .4, Math.PI - .4); c.stroke(); } c.restore(); return; }
  // pieds accrochés
  c.strokeStyle = T2; c.lineWidth = 5; for (const dx of [-10, 10]) { c.beginPath(); c.moveTo(dx, 0); c.lineTo(dx, 30); c.stroke(); c.beginPath(); c.arc(dx, 4, 6, Math.PI, 0); c.stroke(); }
  // corps (la tête en bas)
  const corps = ell(0, 90, 44, 64); trace(c, corps, B); volume(c, corps, 30, 150);
  if (enveloppe > 0) { c.save(); c.globalAlpha = enveloppe; trace(c, lisse([[-50, 30], [-62, 100], [-40, 160], [0, 176], [40, 160], [62, 100], [50, 30], [0, 50]]), A, 6); c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 3; for (const dx of [-30, 0, 30]) { c.beginPath(); c.moveTo(dx, 50); c.lineTo(dx * 1.2, 165); c.stroke(); } c.restore(); }
  // tête en bas
  c.save(); c.translate(0, 170); c.rotate(Math.PI);
  for (const sg of [-1, 1]) trace(c, lisse([[sg * 12, -24], [sg * 32, -66], [sg * 34, -20]]), B, 4);
  trace(c, ell(0, 0, 32, 30), B, 5);
  for (const sg of [-1, 1]) oeil(c, sg * 12, -2, 6, { iris: '#1a1008', ferme, rx: regard[0], ry: -regard[1], trait: T2, paupiere: B });
  trace(c, ell(0, 14, 9, 6), '#3a2a1a', 3); bouche(c, -8, 22, 8, 22, sourire, 2.5);
  if (bonnet > 0) { plein(c, '#5a8ad8'); c.beginPath(); c.moveTo(-28, -20); c.quadraticCurveTo(0, -70, 30, -18); remplir(c); rond(c, 30, -70, 8, '#fff'); }
  c.restore();
  if (rosee > 0) for (let i = 0; i < 8; i++) rond(c, -40 + hash(i) * 80, 40 + hash(i + 2) * 120, 4, `rgba(200,230,255,${.8 * rosee})`);
  c.restore();
}
