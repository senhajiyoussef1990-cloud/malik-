// Personnages de l'épisode 9 « Les Gloutons ». Même style : profil, tête à droite, origine au sol (au centre pour les volants/nageurs).
// o commun : { ferme, regard:[x,y], sourire, t }

// ---------------------------------------------------------------- PASCAL, le panda géant (assis) ; o : { mache 0..1, bambou 0..1, couche 0..1, ventre 0..1 }
function panda(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .6, t = 0, mache = 0, bambou: bb = 1, couche = 0, ventre = 0 } = o;
  const B = '#fbfbf6', N = '#26262a';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 240);
  if (couche > 0) { c.translate(0, -80 * couche); c.rotate(-1.35 * couche); c.translate(0, 80 * couche); }
  // pattes arrière (assis, pieds vers l'avant)
  trace(c, ell(-60, -40, 70, 46), N); trace(c, ell(110, -34, 66, 42), N);
  for (const px of [-20, 148]) for (let i = 0; i < 3; i++) rond(c, px + i * 12 - 12, -60, 7, '#4a4a50');
  // corps
  const corps = lisse([[-150, -90], [-140, -250], [-60, -330], [80, -320], [140, -220], [150, -90], [40, -40], [-90, -40]]);
  trace(c, corps, B); volume(c, corps, -330, -40);
  c.save(); c.clip(corps); c.fillStyle = N; c.beginPath(); c.ellipse(0, -300, 200, 46, 0, 0, 7); c.fill(); c.restore(); // bande noire des épaules
  if (ventre > 0) { c.save(); c.globalAlpha = ventre; trace(c, ell(20, -150, 100 + ventre * 30, 80 + ventre * 20), B, 7); c.restore(); }
  // tête
  c.save(); c.translate(110, -380); c.rotate(Math.sin(t * 9) * .02 * mache);
  for (const [ox, oy] of [[-50, -78], [55, -82]]) trace(c, ell(ox, oy, 30, 28), N);
  const tete = ell(0, 0, 100, 88); trace(c, tete, B); volume(c, tete, -88, 88);
  // museau
  const mus = ell(70, 30, 52, 38); trace(c, mus, B, 6);
  trace(c, ell(110, 14, 16, 11), N, 4);
  for (const [ox, a] of [[-22, -.5], [42, .45]]) { c.save(); c.translate(ox, -6); c.rotate(a); trace(c, ell(0, 0, 26, 34), N, 3); c.restore(); }
  oeil(c, 44, -10, 13, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: N, paupiere: N });
  const mq = Math.abs(Math.sin(t * 9)) * mache;
  bouche(c, 70, 50 + mq * 6, 112, 42, sourire, 5);
  c.restore();
  // bras avant : tient une tige de bambou qu'il mâchonne
  const k = mache > 0 ? Math.sin(t * 4.5) * .5 + .5 : 0, ar = -2.2 + k * .15;
  const px = 70 - 110 * Math.sin(ar), py = -250 + 110 * Math.cos(ar);
  if (bb > 0) bambou(c, px - 20, py + 90, 120 + 160 * bb, '#8ac850', .55 + k * .05);
  c.save(); c.translate(70, -250); c.rotate(ar);
  c.lineCap = 'round'; c.strokeStyle = BRUN; c.lineWidth = 70; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, 110); c.stroke(); c.strokeStyle = N; c.lineWidth = 56; c.stroke();
  rond(c, 0, 118, 30, N);
  c.restore();
  c.restore();
}

// ---------------------------------------------------------------- LUCETTE, la chenille du polyphème ; o : { mange 0..1, taille 1, mue 0..1, ondule }
function chenillePoly(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .6, t = 0, mange = 0, mue = 0 } = o;
  const V = '#8ad050', VF = '#5aa030';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 260, .25);
  const n = 8; const pts = [];
  for (let i = 0; i < n; i++) { const u = i / (n - 1); pts.push([-260 + u * 420, -60 - Math.max(0, Math.sin(u * Math.PI * 2 - t * 3)) * 22 * (o.ondule ?? 1)]); }
  if (mue > 0) { c.save(); c.globalAlpha = .55 * mue; c.translate(-180 * mue, 0); for (const [px, py] of pts) trace(c, ell(px, py, 48, 50), '#d8d8b0', 4); c.restore(); }
  // pattes
  for (let i = 0; i < n; i++) { const [px, py] = pts[i]; c.fillStyle = VF; c.strokeStyle = BRUN; c.lineWidth = 4; c.beginPath(); c.ellipse(px, -10, 12, 12, 0, 0, 7); c.fill(); c.stroke(); }
  for (let i = 0; i < n; i++) { const [px, py] = pts[i]; const p = ell(px, py, 50, 52); trace(c, p, i % 2 ? V : '#96d85c', 6); volume(c, p, py - 52, py + 52); }
  // points brillants orangés et argentés
  for (let i = 0; i < n; i++) { const [px, py] = pts[i]; rond(c, px - 10, py - 40, 7, '#ffb040'); rond(c, px + 14, py - 34, 5, '#e8f0ff'); c.strokeStyle = 'rgba(255,230,80,.8)'; c.lineWidth = 4; c.beginPath(); c.moveTo(px - 20, py + 30); c.lineTo(px + 20, py + 30); c.stroke(); }
  // tête
  const [hx, hy] = pts[n - 1]; c.save(); c.translate(hx + 60, hy + 6 + Math.sin(t * 12) * 4 * mange);
  const tete = ell(0, 0, 42, 40); trace(c, tete, '#c89a5a', 6);
  oeil(c, 12, -10, 11, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: '#c89a5a' });
  const mq = mange ? Math.abs(Math.sin(t * 12)) : 0; c.fillStyle = '#5a3a1a'; c.beginPath(); c.ellipse(32, 20, 10, 4 + mq * 6, .3, 0, 7); c.fill();
  bouche(c, 18, 22, 34, 18, sourire, 3);
  c.restore();
  c.restore();
}
// le papillon adulte (polyphème) : grandes ailes brunes à faux yeux bleus ; origine au centre
function papillonPoly(c, x, y, s, t = 0, bat = 1) {
  c.save(); c.translate(x, y); c.scale(s, s); const b = .35 + .65 * Math.abs(Math.cos(t * 7 * bat));
  for (const sg of [-1, 1]) { c.save(); c.scale(sg * b, 1);
    trace(c, lisse([[0, -20], [120, -150], [260, -120], [240, 0], [140, 30]]), '#b8864a', 6); trace(c, lisse([[0, 10], [150, 40], [220, 130], [120, 190], [20, 80]]), '#a8743a', 6);
    rond(c, 160, -60, 34, '#ffe080'); rond(c, 160, -60, 24, '#4a8ad8'); rond(c, 160, -60, 10, '#1a1a2a'); rond(c, 130, 110, 14, '#ffe080');
    c.strokeStyle = '#f0e0c0'; c.lineWidth = 5; c.beginPath(); c.moveTo(20, -10); c.quadraticCurveTo(160, 0, 240, -20); c.stroke(); c.restore(); }
  trace(c, ell(0, 20, 22, 70), '#8a5a2a', 5);
  for (const sg of [-1, 1]) { c.strokeStyle = '#c8a060'; c.lineWidth = 6; c.beginPath(); c.moveTo(sg * 6, -46); c.quadraticCurveTo(sg * 40, -110, sg * 60, -120); c.stroke(); }
  c.restore();
}

// ---------------------------------------------------------------- SUZANNE, la musaraigne étrusque ; o : { course (phase), renifle, coeur 0..1, croque 0..1 }
function musaraigne(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, course = 0, renifle = 1, coeur = 0, croque = 0 } = o;
  const G = '#8a7a74', GC = '#b8aaa0';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 200);
  // queue
  c.strokeStyle = BRUN; c.lineWidth = 14; c.lineCap = 'round'; c.beginPath(); c.moveTo(-110, -60); c.quadraticCurveTo(-220, -50 + Math.sin(t * 5) * 10, -280, -20); c.stroke(); c.strokeStyle = GC; c.lineWidth = 8; c.stroke();
  // pattes
  for (const [px, ph] of [[-70, 0], [-30, Math.PI], [70, Math.PI], [110, 0]]) { const a = course ? Math.sin(course + ph) * 16 : 0; trace(c, ell(px + a, -8, 16, 9), '#e0b0a0', 4); }
  // corps
  const corps = lisse([[-130, -60], [-90, -125], [20, -135], [120, -110], [150, -60], [90, -20], [-80, -20]]);
  trace(c, corps, G); volume(c, corps, -135, -20); c.save(); c.clip(corps); c.fillStyle = GC; c.beginPath(); c.ellipse(10, -20, 140, 34, 0, 0, 7); c.fill(); c.restore();
  if (coeur > 0) { const b = 1 + .25 * Math.abs(Math.sin(t * 30)); c.save(); c.globalAlpha = coeur; coeurForme(c, 40, -78, 20 * b, '#ff4a6a'); c.restore(); }
  // tête et long museau pointu
  c.save(); c.translate(130, -90); c.rotate(Math.sin(t * 22) * .05 * renifle);
  const tete = lisse([[-40, -40], [20, -46], [80, -20], [150, 8], [160, 16], [140, 22], [60, 30], [-30, 30]]); trace(c, tete, G); volume(c, tete, -46, 30);
  trace(c, ell(156, 14, 9, 7), '#e08a8a', 4);
  c.strokeStyle = 'rgba(40,30,30,.6)'; c.lineWidth = 2; for (let i = 0; i < 4; i++) { c.beginPath(); c.moveTo(140, 14); c.lineTo(200 + Math.sin(t * 20 + i) * 4 * renifle, -10 + i * 12); c.stroke(); }
  trace(c, ell(-6, -42, 18, 16), GC, 4);
  oeil(c, 34, -14, 9, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: G });
  if (croque > 0) { c.fillStyle = '#fff'; for (let i = 0; i < 4; i++) { c.beginPath(); c.moveTo(80 + i * 14, 24); c.lineTo(86 + i * 14, 34 + croque * 6); c.lineTo(92 + i * 14, 24); c.fill(); } }
  bouche(c, 70, 24, 130, 20, sourire, 3);
  c.restore();
  c.restore();
}

// ---------------------------------------------------------------- JACKY, le python birman (allongé) ; o : { bosse 0..1, posBosse 0..1, gueule 0..1 (mâchoire grande ouverte), lunettes, langue }
function python(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .3, t = 0, bosse = 0, posBosse = .45, gueule = 0, lunettes = 0, langue = 0, serviette = 0 } = o;
  const col = '#c8a868', tache = '#6a4a2a';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 480, .3);
  const pts = []; for (let i = 0; i <= 40; i++) { const u = i / 40; pts.push([-560 + u * 780, -46 - Math.sin(u * Math.PI * 2.2 + .4) * 34 - (u > .8 ? (u - .8) * 260 : 0)]); }
  const ep = (u) => (u < .1 ? 20 + u * 360 : 56) + bosse * 70 * Math.exp(-Math.pow((u - posBosse) / .09, 2));
  // corps en segments épais
  for (const pass of [0, 1, 2]) for (let i = 0; i < pts.length; i++) { const u = i / 40, [px, py] = pts[i], r = ep(u);
    if (pass === 0) { c.fillStyle = T2; c.beginPath(); c.arc(px, py - r * .3, r + 6, 0, 7); c.fill(); }
    else if (pass === 1) { c.fillStyle = col; c.beginPath(); c.arc(px, py - r * .3, r, 0, 7); c.fill(); }
    else if (i % 4 === 0 && i < 38) { c.fillStyle = tache; c.beginPath(); c.ellipse(px, py - r * .5, r * .55, r * .38, 0, 0, 7); c.fill(); c.strokeStyle = '#3a2410'; c.lineWidth = 3; c.stroke(); } }
  // tête
  const [hx, hy] = pts[40]; c.save(); c.translate(hx + 50, hy - 30);
  if (gueule > 0) { c.save(); c.rotate(-.9 * gueule); trace(c, lisse([[-40, -30], [60, -34], [120, -10], [110, 6], [-30, 10]]), col); c.restore(); trace(c, ell(40, 10 + gueule * 40, 70 * (1 + gueule), 30 + gueule * 60), '#c0404a', 6); c.save(); c.rotate(.5 * gueule); trace(c, lisse([[-40, 0], [100, 6], [110, 24], [-30, 30]]), '#e8d8b0'); c.restore(); }
  else { const tete = lisse([[-50, -36], [60, -40], [130, -14], [130, 14], [60, 26], [-40, 30]]); trace(c, tete, col); volume(c, tete, -40, 30); c.fillStyle = tache; c.beginPath(); c.moveTo(-20, -30); c.lineTo(80, -28); c.lineTo(20, -6); c.closePath(); c.fill(); }
  oeil(c, 70, -16, 13, { iris: '#d8a020', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: col });
  if (!gueule) bouche(c, 70, 12, 126, 6, sourire, 4);
  if (lunettes) { c.fillStyle = '#1a1a2a'; c.beginPath(); c.roundRect(40, -36, 64, 34, 10); c.fill(); c.strokeStyle = '#1a1a2a'; c.lineWidth = 5; c.beginPath(); c.moveTo(40, -24); c.lineTo(-20, -30); c.stroke(); c.fillStyle = 'rgba(255,255,255,.4)'; c.fillRect(52, -30, 14, 6); }
  if (langue && !gueule) { c.strokeStyle = '#d02a3a'; c.lineWidth = 5; c.beginPath(); c.moveTo(128, 4); c.lineTo(170, 6); c.lineTo(186, -6); c.moveTo(170, 6); c.lineTo(186, 18); c.stroke(); }
  if (serviette) { plein(c, '#fff'); c.beginPath(); c.moveTo(-30, 26); c.lineTo(40, 26); c.lineTo(4, 110); c.closePath(); remplir(c); c.strokeStyle = ROUGE; c.lineWidth = 4; c.beginPath(); c.moveTo(-10, 40); c.lineTo(24, 40); c.stroke(); }
  c.restore();
  c.restore();
}

// ---------------------------------------------------------------- COCO, le colibri (en vol, origine au centre) ; o : { boit 0..1, torpeur 0..1, langue }
function colibri(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, torpeur = 0, couverture = 0 } = o;
  const V = '#3ab07a', VF = '#1a7a5a', R = '#e03a5a';
  c.save(); c.translate(x, y); c.scale(s, s);
  const gonfle = 1 + torpeur * .25;
  // ailes : un flou en 8
  if (torpeur < .5) { c.save(); c.translate(-10, -30); for (let i = 0; i < 4; i++) { c.save(); c.rotate(-1.2 + Math.sin(t * 90 + i * 1.6) * .9); c.globalAlpha = .42; c.fillStyle = '#c8f0e0'; c.beginPath(); c.ellipse(0, -80, 26, 90, 0, 0, 7); c.fill(); c.restore(); } c.restore(); }
  else { c.save(); c.translate(-30, -20); trace(c, lisse([[0, 0], [-120, 10], [-150, 30], [-40, 30]]), VF, 5); c.restore(); }
  // queue
  trace(c, lisse([[-60, 20], [-140, 50], [-150, 30], [-130, 10]]), VF, 5);
  // corps
  c.save(); c.scale(gonfle, gonfle);
  const corps = lisse([[-80, 10], [-30, -40], [40, -44], [70, -10], [40, 40], [-40, 44]]); trace(c, corps, V); volume(c, corps, -44, 44);
  c.save(); c.clip(corps); c.fillStyle = R; c.beginPath(); c.ellipse(50, 10, 34, 26, 0, 0, 7); c.fill(); c.fillStyle = '#f4f0e8'; c.beginPath(); c.ellipse(0, 46, 60, 18, 0, 0, 7); c.fill(); c.restore();
  // tête
  const tete = ell(60, -40, 34, 32); trace(c, tete, V); volume(c, tete, -72, -8);
  // bec très long
  c.strokeStyle = T2; c.lineWidth = 12; c.lineCap = 'round'; c.beginPath(); c.moveTo(90, -40); c.lineTo(220, -32); c.stroke(); c.strokeStyle = '#2a2a2a'; c.lineWidth = 6; c.stroke();
  if (o.langue) { c.strokeStyle = '#ff7aa0'; c.lineWidth = 3; c.beginPath(); c.moveTo(220, -32); c.lineTo(250, -36); c.moveTo(220, -32); c.lineTo(250, -26); c.stroke(); }
  oeil(c, 66, -46, 10, { iris: '#1a1008', ferme: Math.max(ferme, torpeur), rx: regard[0], ry: regard[1], trait: T2, paupiere: V });
  c.restore();
  if (couverture > 0) { c.save(); c.globalAlpha = couverture; plein(c, '#5a8ad8'); c.beginPath(); c.moveTo(-110, -40); c.quadraticCurveTo(-20, -90, 60, -50); c.lineTo(40, 30); c.quadraticCurveTo(-30, 50, -100, 30); c.closePath(); remplir(c); c.fillStyle = '#fff'; for (let i = 0; i < 6; i++) rond(c, -80 + i * 24, -30 + (i % 2) * 30, 5, '#fff'); c.restore(); }
  // pattes
  c.strokeStyle = T2; c.lineWidth = 4; for (const px of [-6, 14]) { c.beginPath(); c.moveTo(px, 46); c.lineTo(px + 4, 64); c.stroke(); }
  c.restore();
}

// ---------------------------------------------------------------- BERNADETTE, la baleine bleue (nage, origine au centre) ; o : { gorge 0..1, gueule 0..1, souffle 0..1, nage }
function baleineBleue(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, gorge = 0, gueule = 0, souffle = 0, nage = 1 } = o;
  const B = '#6a8ab8', BF = '#4a6a98', V = '#e8e0f0';
  c.save(); c.translate(x, y); c.scale(s, s);
  const ond = Math.sin(t * 1.6) * nage;
  // queue
  c.save(); c.translate(-560, -10); c.rotate(ond * .2); trace(c, lisse([[60, -20], [-60, -10], [-160, -90], [-180, -70], [-120, 0], [-180, 70], [-160, 90], [-60, 10], [60, 20]]), BF); c.restore();
  // corps
  const corps = lisse([[-560, -20], [-300, -100], [0, -140], [300, -130], [470, -90], [540, -30], [520, 30 + gorge * 60], [300, 80 + gorge * 160], [0, 90 + gorge * 120], [-300, 60], [-560, 20]]);
  trace(c, corps, B, 10); volume(c, corps, -140, 120);
  // taches grises
  c.save(); c.clip(corps); for (let i = 0; i < 40; i++) rond(c, -500 + hash(i) * 980, -120 + hash(i + 4) * 120, 6 + hash(i + 8) * 12, 'rgba(200,220,240,.35)');
  // gorge plissée
  c.fillStyle = gorge > 0 ? '#f0d8e8' : V; c.beginPath(); c.ellipse(240, 70 + gorge * 80, 300, 40 + gorge * 100, 0, 0, 7); c.fill();
  c.strokeStyle = 'rgba(120,100,140,.5)'; c.lineWidth = 4; for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(-60 + i * 20, 70 + i * 4 + gorge * (40 + i * 10)); c.quadraticCurveTo(250, 100 + gorge * 140 + i * 10, 520, 30 + i * 6 + gorge * 40); c.stroke(); }
  c.restore();
  // nageoire pectorale
  c.save(); c.translate(160, 50 + gorge * 60); c.rotate(.5 + ond * .2); trace(c, lisse([[0, 0], [-60, 70], [-120, 110], [-40, 40]]), BF, 6); c.restore();
  // bouche
  if (gueule > 0) { c.save(); c.translate(540, -20); c.fillStyle = '#5a2a3a'; c.beginPath(); c.moveTo(-200, 0); c.lineTo(0, -10 - gueule * 40); c.lineTo(0, 40 + gueule * 120); c.closePath(); c.fill(); c.strokeStyle = '#e8dcc0'; c.lineWidth = 4; for (let i = 0; i < 12; i++) { c.beginPath(); c.moveTo(-180 + i * 15, -4 - i * gueule * 3); c.lineTo(-180 + i * 15, 10 + i * gueule * 6); c.stroke(); } c.restore(); }
  else { c.strokeStyle = T2; c.lineWidth = 6; c.beginPath(); c.moveTo(540, -24); c.quadraticCurveTo(420, -10 + sourire * 20, 320, -20); c.stroke(); }
  oeil(c, 320, -50, 14, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: B });
  // évent et souffle
  rond(c, 260, -132, 8, '#2a3a5a');
  if (souffle > 0) { c.save(); c.globalAlpha = souffle; for (let i = 0; i < 14; i++) { const q = (t * .8 + i / 14) % 1; rond(c, 260 + Math.sin(i * 3) * 50 * q, -140 - q * 320, 20 + q * 30, 'rgba(255,255,255,.7)'); } c.restore(); }
  c.restore();
}
