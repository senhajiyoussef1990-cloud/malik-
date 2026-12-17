// Personnages de l'épisode 16 « Les Malins ». Profil, tête à droite, origine au sol (au centre pour les poissons).

// ---------------------------------------------------------------- ABIGAÏL, l'abeille ; o : { fretille, marche, toque, pollen }
function abigail(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .7, t = 0, fretille = 0, marche = 0, toque: tq = 0, pollen = 0 } = o;
  const J = '#ffc928', N = '#2a1a10';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 130);
  // pattes
  for (let i = 0; i < 3; i++) { const a = marche ? Math.sin(marche + i * 2) * .3 : 0; c.save(); c.translate(-10 + i * 34, -70); c.rotate(a); c.strokeStyle = N; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.lineTo(-14 + i * 8, 40); c.lineTo(-22 + i * 12, 70); c.stroke(); if (pollen && i === 2) rond(c, -6, 44, 14, '#f4a020'); c.restore(); }
  // ailes
  for (const k of [0, 1]) { c.save(); c.translate(0, -140); c.rotate(-.5 - k * .3 + Math.sin(t * 50 + k) * (fretille ? .4 : .12)); c.globalAlpha = .75; c.fillStyle = 'rgba(230,245,255,.9)'; c.strokeStyle = 'rgba(60,80,110,.8)'; c.lineWidth = 4; const a = ell(-40, -40, 34, 64, -.4); c.fill(a); c.stroke(a); c.restore(); }
  // abdomen (frétille)
  c.save(); c.translate(-30, -100); c.rotate(Math.sin(t * 26) * .22 * fretille);
  const ab = ell(-60, 0, 76, 52, .1); trace(c, ab, J, 6); c.save(); c.clip(ab); c.fillStyle = N; for (const dx of [-110, -70, -30]) c.fillRect(dx - 12, -60, 22, 120); c.restore(); volume(c, ab, -52, 52);
  c.fillStyle = N; c.beginPath(); c.moveTo(-134, 8); c.lineTo(-156, 14); c.lineTo(-132, 20); c.fill();
  c.restore();
  // thorax velu
  trace(c, ell(20, -110, 44, 40), '#c88a2a', 6);
  c.strokeStyle = 'rgba(90,50,10,.35)'; c.lineWidth = 3; for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; c.beginPath(); c.moveTo(20 + Math.cos(a) * 38, -110 + Math.sin(a) * 28); c.lineTo(20 + Math.cos(a) * 46, -110 + Math.sin(a) * 42); c.stroke(); }
  // tête
  c.save(); c.translate(80, -118);
  c.strokeStyle = N; c.lineWidth = 5; for (const k of [0, 1]) { c.beginPath(); c.moveTo(6 + k * 8, -26); c.quadraticCurveTo(20 + k * 14, -70, 40 + k * 16, -76 + Math.sin(t * 3 + k) * 6); c.stroke(); rond(c, 40 + k * 16, -76 + Math.sin(t * 3 + k) * 6, 5, N); }
  trace(c, ell(0, 0, 38, 34), '#3a2a1a', 6);
  oeil(c, 6, 2, 16, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: '#3a2a1a' });
  bouche(c, 24, 22, 18, 10, sourire, 3);
  if (tq > 0) toque(c, -4, -30, .5 * tq, -.15);
  c.restore();
  c.restore();
}
// rayon de cire (alvéoles hexagonales)
function rayonCire(c, x0, y0, w, h, r = 46, col = '#f0b030') {
  c.save(); c.beginPath(); c.rect(x0, y0, w, h); c.clip();
  for (let j = 0; j * r * 1.5 < h + r; j++) for (let i = 0; i * r * 1.73 < w + r; i++) {
    const cx = x0 + i * r * 1.73 + (j % 2) * r * .865, cy = y0 + j * r * 1.5; c.beginPath();
    for (let k = 0; k < 6; k++) { const a = Math.PI / 6 + k * Math.PI / 3; c.lineTo(cx + Math.cos(a) * r * .95, cy + Math.sin(a) * r * .95); }
    c.closePath(); c.fillStyle = hash(i * 7 + j * 13) > .6 ? '#e89a10' : col; c.fill(); c.strokeStyle = '#a0650a'; c.lineWidth = 5; c.stroke();
  }
  c.restore();
}
// toque de diplômé (origine au bas de la toque)
function toque(c, x, y, s, ang = 0) {
  c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s);
  plein(c, '#1a1a2a'); c.beginPath(); c.rect(-40, -30, 80, 30); remplir(c);
  c.beginPath(); c.moveTo(-90, -40); c.lineTo(0, -70); c.lineTo(90, -40); c.lineTo(0, -12); c.closePath(); remplir(c);
  c.strokeStyle = JAUNE; c.lineWidth = 5; c.beginPath(); c.moveTo(0, -42); c.quadraticCurveTo(60, -40, 70, 10); c.stroke(); rond(c, 70, 14, 8, JAUNE);
  c.restore();
}

// ---------------------------------------------------------------- ARCHIBALD, le poisson-archer (origine au centre) ; o : { crache, lunettes }
function archer(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, -.3], sourire = .4, t = 0, crache = 0, lunettes = 0 } = o;
  const A = '#c8d4dc';
  c.save(); c.translate(x, y); c.scale(s, s); const q = Math.sin(t * 5);
  c.save(); c.translate(-110, 0); c.rotate(q * .2); trace(c, lisse([[10, 0], [-50, -46], [-64, -36], [-44, 0], [-64, 36], [-50, 46]]), '#a8b4bc', 5); c.restore();
  trace(c, lisse([[-40, -60], [10, -90], [40, -60]]), '#a8b4bc', 4); trace(c, lisse([[-50, 50], [-10, 84], [30, 54]]), '#a8b4bc', 4);
  const corps = lisse([[-120, 0], [-60, -64], [40, -70], [110, -40], [130, -30], [120, 10], [60, 56], [-60, 56]]); trace(c, corps, A); volume(c, corps, -70, 56);
  c.save(); c.clip(corps); c.fillStyle = '#1a1a22'; for (const [bx, w] of [[60, 18], [0, 22], [-60, 20], [-104, 14]]) { c.beginPath(); c.ellipse(bx, -40, w, 40, 0, 0, 7); c.fill(); } c.restore();
  // bouche vers le haut
  c.strokeStyle = T2; c.lineWidth = 5; c.beginPath(); c.moveTo(130, -30); c.lineTo(100, -10 + crache * 8); c.stroke();
  if (crache > 0) { c.save(); c.translate(128, -34); c.scale(.4 + crache * .6, .4 + crache * .6); plein(c, '#3a1a1a'); c.beginPath(); c.ellipse(0, 0, 10, 7, -.6, 0, 7); remplir(c); c.restore(); }
  oeil(c, 70, -22, 22, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: A });
  if (lunettes > 0) { c.save(); c.globalAlpha = lunettes; c.fillStyle = '#1a1a1a'; c.beginPath(); c.roundRect(44, -44, 56, 34, 10); c.fill(); c.strokeStyle = '#1a1a1a'; c.lineWidth = 6; c.beginPath(); c.moveTo(44, -30); c.lineTo(-10, -40); c.stroke(); c.fillStyle = 'rgba(255,255,255,.5)'; c.fillRect(54, -38, 14, 6); c.restore(); }
  c.restore();
}
// jet d'eau de (x1,y1) vers (x2,y2), k = avancée (0..1)
function jetEau(c, x1, y1, x2, y2, k) {
  if (k <= 0) return; const xe = lerp(x1, x2, clamp(k)), ye = lerp(y1, y2, clamp(k)), xs = lerp(x1, x2, clamp(k - .45)), ys = lerp(y1, y2, clamp(k - .45));
  c.save(); c.strokeStyle = 'rgba(200,235,255,.95)'; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(xs, ys); c.lineTo(xe, ye); c.stroke();
  c.strokeStyle = '#fff'; c.lineWidth = 3; c.stroke(); for (let i = 0; i < 5; i++) rond(c, xe + Math.sin(i * 2.1) * 16, ye + Math.cos(i * 1.7) * 16, 4, 'rgba(220,245,255,.9)'); c.restore();
}
// petit insecte posé (origine au centre) ; tombe : 0..1
function insecte(c, x, y, s, t = 0, tombe = 0) {
  c.save(); c.translate(x, y + tombe * tombe * 400); c.rotate(tombe * 6); c.scale(s, s);
  for (const k of [0, 1]) { c.save(); c.rotate(-.5 + Math.sin(t * 40 + k) * .3 * (1 - tombe)); c.globalAlpha = .7; c.fillStyle = '#e8f4ff'; c.beginPath(); c.ellipse(-10, -22, 12, 22, -.4, 0, 7); c.fill(); c.restore(); }
  trace(c, ell(0, 0, 26, 12), '#3a5a2a', 3); rond(c, 26, -2, 9, '#2a3a1a'); rond(c, 30, -4, 3, '#fff');
  c.strokeStyle = T2; c.lineWidth = 2.5; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(-10 + i * 10, 8); c.lineTo(-16 + i * 12, 20); c.stroke(); }
  c.restore();
}

// ---------------------------------------------------------------- RÉMI, le rat ; o : { rit, marche, chapeau, cache }
function ratR(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .7, t = 0, rit = 0, marche = 0, chapeau = 0 } = o;
  const B = '#8a5a3a', Bl = '#f4efe6';
  const saut = rit ? Math.abs(Math.sin(t * 9)) * 30 * rit : 0;
  c.save(); c.translate(x, y - saut); c.scale(s, s); ombreSol(c, 150);
  // queue
  c.strokeStyle = T2; c.lineWidth = 14; c.lineCap = 'round'; c.beginPath(); c.moveTo(-120, -50); c.quadraticCurveTo(-220, -10 + Math.sin(t * 3) * 20, -300, -40); c.stroke(); c.strokeStyle = '#e8b0a8'; c.lineWidth = 8; c.stroke();
  // pattes
  for (const [px, ph] of [[-80, 0], [60, Math.PI]]) { const a = marche ? Math.sin(marche + ph) * .4 : 0; c.save(); c.translate(px, -30); c.rotate(a); trace(c, ell(0, 18, 16, 22), Bl, 4); rond(c, 8, 38, 8, '#e8b0a8'); c.restore(); }
  const corps = lisse([[-140, -50], [-90, -120], [20, -130], [100, -100], [110, -40], [40, -10], [-110, -10]]); trace(c, corps, Bl); volume(c, corps, -130, -10);
  c.save(); c.clip(corps); c.fillStyle = B; c.beginPath(); c.ellipse(-20, -126, 120, 24, 0, 0, 7); c.fill(); c.restore();
  // tête brune
  c.save(); c.translate(120, -90); c.rotate(rit ? Math.sin(t * 9) * .1 : 0);
  trace(c, ell(-10, -60, 26, 30), '#e8b0a8', 5); trace(c, ell(-10, -60, 14, 18), '#f4c8c0', 3);
  const T = lisse([[-40, -40], [10, -50], [70, -14], [80, 6], [40, 20], [-30, 20]]); trace(c, T, B); volume(c, T, -50, 20);
  rond(c, 82, 2, 9, '#e87a8a');
  c.strokeStyle = 'rgba(40,20,10,.6)'; c.lineWidth = 2; for (const k of [-1, 0, 1]) { c.beginPath(); c.moveTo(66, 4); c.lineTo(120, 4 + k * 14); c.stroke(); }
  oeil(c, 20, -18, 11, { iris: '#1a0808', ferme: rit ? 1 : ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: B });
  bouche(c, 56, 14, 22, 12, rit ? 1 : sourire, 3);
  if (chapeau > 0) { c.save(); c.translate(-6, -46); c.rotate(-.3); c.scale(chapeau, chapeau); plein(c, '#e04a8a'); c.beginPath(); c.moveTo(-24, 0); c.lineTo(0, -70); c.lineTo(24, 0); c.closePath(); remplir(c); rond(c, 0, -70, 10, JAUNE); rond(c, -6, -30, 5, JAUNE); rond(c, 8, -16, 5, '#40c9ff'); c.restore(); }
  c.restore();
  c.restore();
}
// la plume au bout d'un bâton (entre par la droite), pointe en (x, y)
function plumeBaton(c, x, y, t) {
  c.save(); c.translate(x, y); c.rotate(-.3 + Math.sin(t * 12) * .15);
  c.strokeStyle = '#8a6a4a'; c.lineWidth = 14; c.lineCap = 'round'; c.beginPath(); c.moveTo(80, 0); c.lineTo(700, 0); c.stroke();
  plein(c, '#f4e8ff'); c.beginPath(); c.moveTo(90, 0); c.quadraticCurveTo(40, -36, -10, -6); c.quadraticCurveTo(40, 30, 90, 0); remplir(c);
  c.restore();
}

// ---------------------------------------------------------------- GUSTAVE, le cacatoès de Goffin ; o : { bec (ouvert), patte (lève une patte), cles, outil }
function goffin(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], t = 0, bec = 0, patte = 0, cles = 0, outil = 0, crete = 0 } = o;
  const B = '#f8f8f4';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 90);
  // pattes
  c.strokeStyle = '#8a8a90'; c.lineWidth = 10; c.lineCap = 'round'; c.beginPath(); c.moveTo(-14, -60); c.lineTo(-20, 0); c.stroke();
  if (!patte) { c.beginPath(); c.moveTo(16, -60); c.lineTo(20, 0); c.stroke(); }
  // queue
  trace(c, lisse([[-40, -90], [-110, -20], [-90, -10], [-20, -70]]), '#ecece6', 5);
  const corps = lisse([[-50, -110], [-20, -200], [40, -210], [70, -150], [50, -70], [-10, -56], [-56, -80]]); trace(c, corps, B); volume(c, corps, -210, -56);
  c.save(); c.translate(-10, -150); c.rotate(.3); trace(c, lisse([[0, -40], [-50, 10], [-36, 40], [20, 10]]), '#e8e8e0', 4); c.restore();
  if (patte) { c.save(); c.translate(40, -110); c.strokeStyle = '#8a8a90'; c.lineWidth = 10; c.beginPath(); c.moveTo(0, 0); c.lineTo(40, -30); c.stroke(); trace(c, ell(54, -40, 20, 14, -.4), '#c89a5a', 3); c.restore(); }
  if (cles > 0) { c.save(); c.globalAlpha = cles; c.strokeStyle = '#c8a030'; c.lineWidth = 5; c.beginPath(); c.ellipse(30, -190, 40, 24, .2, 0, Math.PI); c.stroke(); for (let i = 0; i < 3; i++) { c.save(); c.translate(14 + i * 16, -164); c.rotate(.3 - i * .2 + Math.sin(t * 4 + i) * .1); plein(c, '#e8c040'); c.beginPath(); c.arc(0, 6, 8, 0, 7); c.rect(-3, 10, 6, 26); remplir(c); c.restore(); } c.restore(); }
  // tête
  c.save(); c.translate(40, -250);
  for (let i = 0; i < 4; i++) { c.save(); c.translate(-30 + i * 6, -40); c.rotate(-1.6 - i * .25 - crete * .5); trace(c, ell(0, -20 - crete * 10, 9, 26 + crete * 12), '#f4f0e8', 3); c.restore(); }
  trace(c, ell(0, 0, 52, 48), B, 6);
  c.fillStyle = 'rgba(240,160,170,.6)'; c.beginPath(); c.ellipse(-4, 22, 20, 12, 0, 0, 7); c.fill();
  c.fillStyle = '#e8eef8'; c.beginPath(); c.arc(-8, -8, 17, 0, 7); c.fill();
  oeil(c, -8, -8, 12, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: B });
  // bec crochu
  plein(c, '#d8d0c0'); c.beginPath(); c.moveTo(36, -18); c.quadraticCurveTo(84, -16, 76, 26); c.quadraticCurveTo(62, 6, 36, 10); c.closePath(); remplir(c);
  plein(c, '#c8c0b0'); c.beginPath(); c.moveTo(38, 14 + bec * 10); c.quadraticCurveTo(60, 18 + bec * 14, 56, 30 + bec * 14); c.quadraticCurveTo(44, 32 + bec * 10, 36, 24 + bec * 6); c.closePath(); remplir(c);
  if (outil) { c.strokeStyle = T2; c.lineWidth = 10; c.lineCap = 'round'; c.beginPath(); c.moveTo(56, 16); c.lineTo(140, 40); c.stroke(); c.strokeStyle = '#c8a070'; c.lineWidth = 6; c.stroke(); }
  c.restore();
  c.restore();
}
// la boîte à cinq verrous (origine au bas, au centre) ; k = nombre de verrous ouverts (0..5, fractions animées)
function boiteVerrous(c, x, y, s, k = 0, t = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  plein(c, 'rgba(220,240,255,.55)'); c.beginPath(); c.rect(-200, -260, 400, 260); remplir(c);
  if (k < 5.9) { trace(c, ell(0, -60, 40, 20), '#e8c890', 4); c.strokeStyle = 'rgba(120,80,40,.6)'; c.lineWidth = 3; c.beginPath(); c.arc(-6, -64, 22, .3, 2.6); c.stroke(); }
  const L = [(u) => { c.strokeStyle = T2; c.lineWidth = 12; c.beginPath(); c.moveTo(-170 - u * 60, -230); c.lineTo(-110 - u * 60, -230); c.stroke(); c.strokeStyle = '#c8c8d0'; c.lineWidth = 7; c.stroke(); rond(c, -110 - u * 60, -230, 8, '#c8c8d0'); },
    (u) => { c.save(); c.translate(-60, -200 - u * 20); c.rotate(u * 9); rond(c, 0, 0, 18, '#a8a8b0'); c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.moveTo(-12, 0); c.lineTo(12, 0); c.stroke(); c.restore(); },
    (u) => { c.save(); c.translate(30, -210 - u * 60); plein(c, '#8a8a98'); c.beginPath(); for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; c.lineTo(Math.cos(a) * 20, Math.sin(a) * 20); } c.closePath(); remplir(c); c.restore(); },
    (u) => { c.save(); c.translate(110, -200); c.rotate(u * Math.PI * 2); plein(c, '#d06a3a'); c.beginPath(); c.arc(0, 0, 26, 0, 7); remplir(c); c.strokeStyle = T2; c.lineWidth = 5; c.beginPath(); c.moveTo(0, -26); c.lineTo(0, 26); c.moveTo(-26, 0); c.lineTo(26, 0); c.stroke(); c.restore(); },
    (u) => { plein(c, '#c8a030'); c.beginPath(); c.rect(150 + u * 50, -130, 60, 24); remplir(c); }];
  L.forEach((f, i) => { const u = clamp(k - i); c.save(); c.globalAlpha = 1 - clamp((u - .6) / .4); f(u); c.restore(); });
  // couvercle
  const ouv = clamp(k - 5); c.save(); c.translate(-200, -260); c.rotate(-ouv * .8); plein(c, 'rgba(200,225,245,.75)'); c.beginPath(); c.rect(0, -20, 400, 20); remplir(c); c.restore();
  c.restore();
}

// ---------------------------------------------------------------- CHANTAL, la chimpanzé (assise) ; o : { main:[x,y] (main droite, repère local), tige, pierre }
function chimpanze(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .6, t = 0, main = [150, -150], tige = 0, pierre = 0, bebe = 0 } = o;
  const P = '#3a2a22', V = '#d8b898';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 180);
  // bras gauche (derrière)
  c.strokeStyle = T2; c.lineWidth = 50; c.lineCap = 'round'; c.beginPath(); c.moveTo(-20, -200); c.quadraticCurveTo(-70, -110, -30, -30); c.stroke(); c.strokeStyle = '#2a1e18'; c.lineWidth = 36; c.stroke();
  const corps = lisse([[-110, -60], [-90, -200], [0, -250], [80, -210], [100, -80], [60, -10], [-80, -10]]); trace(c, corps, P); volume(c, corps, -250, -10);
  // jambes repliées
  trace(c, ell(40, -40, 80, 40, -.1), P, 6); trace(c, ell(110, -16, 36, 18), V, 4);
  // tête
  c.save(); c.translate(40, -280);
  trace(c, ell(-60, 0, 26, 30), V, 5); trace(c, ell(54, -6, 22, 26), V, 5);
  trace(c, ell(0, -10, 62, 58), P, 6);
  const vis = lisse([[-34, -40], [34, -40], [48, 0], [36, 46], [0, 60], [-36, 46], [-46, 0]]); trace(c, vis, V, 5);
  c.strokeStyle = 'rgba(60,40,30,.6)'; c.lineWidth = 6; c.beginPath(); c.moveTo(-34, -30); c.quadraticCurveTo(0, -44, 34, -30); c.stroke();
  for (const sg of [-1, 1]) oeil(c, sg * 18, -14, 10, { iris: '#3a1a0a', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: V });
  rond(c, -6, 14, 4, '#5a3a2a'); rond(c, 6, 14, 4, '#5a3a2a');
  bouche(c, 0, 36, 40, 18, sourire, 4);
  c.restore();
  // bras droit (vers main)
  const [mx, my] = main, ex = (60 + mx) / 2 + 30, ey = (-200 + my) / 2 + 40;
  c.strokeStyle = T2; c.lineWidth = 50; c.beginPath(); c.moveTo(50, -200); c.quadraticCurveTo(ex, ey, mx, my); c.stroke(); c.strokeStyle = P; c.lineWidth = 36; c.stroke();
  trace(c, ell(mx, my, 24, 20), V, 4);
  if (tige) { c.strokeStyle = '#8a6a3a'; c.lineWidth = 6; c.beginPath(); c.moveTo(mx, my); c.lineTo(mx + 150, my + 70); c.stroke(); if (tige > 1) for (let i = 0; i < 6; i++) rond(c, mx + 100 + i * 9, my + 46 + i * 4, 4, '#e8d8b0'); }
  if (pierre) trace(c, ell(mx, my - 10, 30, 22), '#8a8a80', 4);
  c.restore();
  if (bebe) chimpanze(c, x - 260 * s, y, s * .5, { t, main: [140, -100 - Math.abs(Math.sin(t * 3)) * 40], pierre: 1, ferme: clignement(t, 7) });
}
// écran tactile : phase 0 = chiffres, 1 = carrés blancs ; touches = nombre de carrés touchés
function ecranChiffres(c, x, y, s, phase, touches = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  plein(c, '#2a2a3a'); c.beginPath(); c.roundRect(-280, -200, 560, 400, 20); remplir(c); c.fillStyle = '#0e1a2a'; c.fillRect(-250, -170, 500, 340);
  const pos = [[-180, -110], [60, -40], [180, 100], [-80, 60], [140, -120], [-200, 110], [20, 120], [-30, -130], [200, 10]];
  pos.forEach(([px, py], i) => { if (i < touches) return; if (phase < 1) titre(c, String(i + 1), px, py, 54, { couleur: '#fff', contour: '#0e1a2a', ombre: false }); else { c.fillStyle = '#fff'; c.fillRect(px - 24, py - 24, 48, 48); } });
  if (touches >= 9) titre(c, '9 / 9 !', 0, 0, 100, { couleur: '#40f0a0', contour: '#0e1a2a' });
  c.restore();
}

// ---------------------------------------------------------------- CORENTIN, le corbeau calédonien (perché, origine aux pattes) ; o : { outil: 0 | 'droit' | 'crochet', picore }
function corbeauC(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], t = 0, outil = 0, picore = 0, toque: tq = 0 } = o;
  const N = '#1e1e26', NC = '#2e2e3a';
  c.save(); c.translate(x, y); c.scale(s, s);
  c.strokeStyle = '#4a4a50'; c.lineWidth = 8; c.lineCap = 'round'; for (const dx of [-10, 14]) { c.beginPath(); c.moveTo(dx, -50); c.lineTo(dx + 4, 0); c.stroke(); c.beginPath(); c.moveTo(dx - 10, 2); c.lineTo(dx + 20, 2); c.stroke(); }
  trace(c, lisse([[-50, -80], [-150, -20], [-140, -6], [-40, -50]]), NC, 5);
  const corps = lisse([[-70, -80], [-30, -150], [40, -160], [80, -120], [60, -60], [0, -44], [-56, -56]]); trace(c, corps, N); volume(c, corps, -160, -44, 'rgba(120,130,170,.35)');
  c.save(); c.translate(-10, -120); c.rotate(.25); trace(c, lisse([[20, -30], [-90, 10], [-80, 30], [30, 14]]), NC, 4); c.restore();
  c.save(); c.translate(70, -180); c.rotate(picore * .5);
  trace(c, ell(0, 0, 42, 38), N, 6);
  plein(c, '#2a2a30'); c.beginPath(); c.moveTo(30, -12); c.lineTo(104, 0); c.lineTo(30, 14); c.closePath(); remplir(c);
  rond(c, 6, -8, 11, '#e8e0d0'); oeil(c, 6, -8, 8, { iris: '#2a1a10', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: N });
  if (outil) { c.strokeStyle = T2; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(80, 2); c.lineTo(230, 20); if (outil === 'crochet') c.quadraticCurveTo(250, 26, 240, 40); c.stroke(); c.strokeStyle = '#b8905a'; c.lineWidth = 5; c.stroke(); }
  if (tq > 0) toque(c, -4, -30, .55 * tq, -.1);
  c.restore();
  c.restore();
}
// la larve (origine au centre)
function larve(c, x, y, s, t = 0) { c.save(); c.translate(x, y); c.scale(s, s); for (let i = 4; i >= 0; i--) trace(c, ell(-i * 16, Math.sin(t * 4 + i) * 4, 14 - i, 12 - i * .8), '#f4ecd0', 3); rond(c, 8, -2, 3, T2); c.restore(); }
// bocal du poisson rouge (origine au fond) ; tour : angle de nage
function bocal(c, x, y, s, t = 0, tour = 0, oubli = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  c.fillStyle = 'rgba(190,225,255,.55)'; c.strokeStyle = T2; c.lineWidth = 6; c.beginPath(); c.moveTo(-70, -230); c.quadraticCurveTo(-150, -120, -80, 0); c.lineTo(80, 0); c.quadraticCurveTo(150, -120, 70, -230); c.fill(); c.stroke();
  c.fillStyle = 'rgba(120,180,230,.35)'; c.beginPath(); c.moveTo(-118, -170); c.quadraticCurveTo(-150, -110, -80, 0); c.lineTo(80, 0); c.quadraticCurveTo(150, -110, 118, -170); c.closePath(); c.fill();
  const dir = Math.cos(tour) >= 0 ? 1 : -1; c.save(); c.translate(Math.sin(tour) * 50, -90); c.scale(dir * .6, .6);
  trace(c, lisse([[-50, 0], [-90, -26], [-90, 26]]), '#f08a1a', 4); const p = ell(10, 0, 56, 36); trace(c, p, '#f4801a'); oeil(c, 36, -8, 11, { iris: '#1a1008', trait: T2, paupiere: '#f4801a' }); bouche(c, 56, 12, 14, 8, .2, 3);
  c.restore();
  if (oubli > 0) emote(c, '?', 0, -300, 60, t, oubli);
  c.restore();
}
