// Personnages de l'épisode 13 « Les Voyageurs ». Profil, tête à droite. Origine au sol (gnou), au centre pour les nageurs et les oiseaux en vol.

// ---------------------------------------------------------------- GAËTAN, le gnou ; o : { marche (phase), sac, lunettes }
function gnou(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .3, t = 0, marche = 0, sac = 0, lunettes = 0 } = o;
  const G = '#6a6a72', GF = '#4a4a52';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 200);
  // pattes fines
  for (const [px, ph] of [[-130, 0], [-100, Math.PI], [90, Math.PI], [120, 0]]) { const a = marche ? Math.sin(marche + ph) * .3 : 0; c.save(); c.translate(px, -170); c.rotate(a); c.lineCap = 'round'; c.strokeStyle = T2; c.lineWidth = 24; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, 166); c.stroke(); c.strokeStyle = ph ? GF : G; c.lineWidth = 14; c.stroke(); trace(c, ell(2, 166, 12, 7), '#2a2a2a', 3); c.restore(); }
  // queue
  c.strokeStyle = T2; c.lineWidth = 8; c.beginPath(); c.moveTo(-170, -260); c.quadraticCurveTo(-210, -200 + Math.sin(t * 3) * 10, -200, -150); c.stroke(); c.strokeStyle = '#1a1a1a'; c.lineWidth = 16; c.beginPath(); c.moveTo(-202, -180); c.lineTo(-198, -140); c.stroke();
  // corps (avant plus haut que l'arrière)
  const corps = lisse([[-180, -250], [-100, -290], [60, -330], [160, -320], [180, -230], [120, -160], [-150, -160]]); trace(c, corps, G); volume(c, corps, -330, -160);
  c.save(); c.clip(corps); c.strokeStyle = 'rgba(30,30,40,.35)'; c.lineWidth = 8; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(20 + i * 24, -330); c.lineTo(0 + i * 24, -170); c.stroke(); } c.restore();
  // crinière
  c.fillStyle = '#1a1a1a'; for (let i = 0; i < 8; i++) { c.beginPath(); c.moveTo(40 + i * 16, -330 + i * 4); c.lineTo(36 + i * 16, -360 + i * 4); c.lineTo(52 + i * 16, -330 + i * 4); c.fill(); }
  if (sac > 0) { c.save(); c.globalAlpha = sac; plein(c, '#d04a3a'); c.beginPath(); c.roundRect(-60, -340, 110, 90, 16); remplir(c); c.restore(); }
  // tête (grosse, carrée, museau large)
  c.save(); c.translate(200, -290);
  // cornes
  c.strokeStyle = T2; c.lineWidth = 16; c.lineCap = 'round'; c.beginPath(); c.moveTo(-10, -50); c.quadraticCurveTo(-80, -60, -60, -110); c.stroke(); c.strokeStyle = '#d8d0c0'; c.lineWidth = 8; c.stroke();
  const tete = lisse([[-40, -60], [30, -70], [80, 20], [110, 110], [70, 140], [20, 120], [-30, 10]]); trace(c, tete, GF); volume(c, tete, -70, 140);
  // barbe
  c.fillStyle = '#1a1a1a'; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(0 + i * 10, 100 + i * 6); c.lineTo(-6 + i * 10, 150 + i * 6); c.lineTo(14 + i * 10, 104 + i * 6); c.fill(); }
  trace(c, ell(-26, -30, 20, 10, -.6), GF, 4);
  oeil(c, 20, -20, 12, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: GF });
  rond(c, 96, 112, 7, '#1a1a1a');
  if (lunettes > 0) { c.save(); c.globalAlpha = lunettes; c.fillStyle = '#1a1a1a'; c.beginPath(); c.roundRect(-4, -36, 50, 30, 8); c.fill(); c.restore(); }
  c.restore();
  c.restore();
}

// ---------------------------------------------------------------- ANNIE, l'anguille (origine au centre) ; o : { argent 0..1 (devenue argentée, gros yeux), civelle (transparente, petite) }
function anguille(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .4, t = 0, argent = 0, civelle = 0 } = o;
  const C1 = civelle ? 'rgba(220,240,255,.45)' : argent > .5 ? '#9aa8b8' : '#6a6a3a', V = civelle ? 'rgba(255,255,255,.3)' : argent > .5 ? '#e8eef4' : '#c8b870';
  c.save(); c.translate(x, y); c.scale(s, s);
  const n = 24, pts = [], L = 600;
  for (let i = 0; i <= n; i++) { const u = i / n; pts.push([L / 2 - u * L, Math.sin(t * 4 - u * 7) * 40 * u]); }
  const W_ = (u) => 30 * (1 - u * .8);
  const haut = pts.map(([px, py], i) => [px, py - W_(i / n)]), bas = pts.map(([px, py], i) => [px, py + W_(i / n)]).reverse();
  const corps = lisse([...haut, ...bas]); trace(c, corps, C1); c.save(); c.clip(corps); c.fillStyle = V; c.beginPath(); bas.forEach(([px, py], i) => i ? c.lineTo(px, py) : c.moveTo(px, py)); pts.slice().reverse().forEach(([px, py]) => c.lineTo(px, py + 8)); c.fill(); c.restore();
  // nageoire dorsale continue
  c.strokeStyle = civelle ? 'rgba(200,220,240,.5)' : '#4a4a2a'; c.lineWidth = 4; c.beginPath(); haut.slice(6).forEach(([px, py], i) => i ? c.lineTo(px, py - 8) : c.moveTo(px, py - 8)); c.stroke();
  oeil(c, L / 2 - 40, -6, 8 + argent * 7, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: C1 });
  bouche(c, L / 2 - 20, 12, L / 2 + 4, 6, sourire, 3);
  c.restore();
}

// ---------------------------------------------------------------- MARGUERITE, le papillon monarque (vue de dessus, origine au centre) ; o : { bat (phase), horloge }
function monarque(c, x, y, s, o = {}) {
  const { ferme = 0, t = 0, bat = 1, horloge = 0, regard = [0, -1] } = o;
  c.save(); c.translate(x, y); c.scale(s, s);
  const k = bat ? .35 + .65 * Math.abs(Math.cos(t * 8)) : 1;
  for (const sg of [-1, 1]) { c.save(); c.scale(sg * k, 1);
    const ah = lisse([[6, -10], [60, -90], [150, -110], [170, -60], [120, 0], [10, 6]]), ab = lisse([[6, 4], [110, 10], [130, 70], [80, 110], [20, 60]]);
    for (const a of [ah, ab]) { trace(c, a, '#f08a1a', 6); c.save(); c.clip(a); c.strokeStyle = '#1a1a1a'; c.lineWidth = 7; for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(8, 0); c.lineTo(40 + i * 30, -110 + i * 46); c.stroke(); } c.lineWidth = 22; c.stroke(a); c.restore(); }
    for (let i = 0; i < 6; i++) rond(c, 150 - i * 10, -100 + i * 16, 4, '#fff'); for (let i = 0; i < 5; i++) rond(c, 120 - i * 18, 90 - i * 6, 4, '#fff');
    c.restore(); }
  trace(c, ell(0, 0, 10, 70), '#1a1a1a', 3);
  rond(c, 0, -80, 14, '#1a1a1a');
  c.strokeStyle = '#1a1a1a'; c.lineWidth = 3; for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(sg * 4, -90); c.quadraticCurveTo(sg * 20, -140, sg * 40, -150); c.stroke(); rond(c, sg * 40, -150, 6, '#1a1a1a'); }
  for (const sg of [-1, 1]) oeil(c, sg * 7, -84, 5, { iris: '#1a1008', ferme, trait: '#1a1a1a', paupiere: '#1a1a1a', rx: regard[0], ry: regard[1] });
  if (horloge > 0) { c.save(); c.globalAlpha = horloge; horlogeMini(c, 0, -190, 30, t); c.restore(); }
  c.restore();
}
function horlogeMini(c, x, y, r, t) { plein(c, '#fff'); c.beginPath(); c.arc(x, y, r, 0, 7); remplir(c); c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(t) * r * .7, y + Math.sin(t) * r * .7); c.moveTo(x, y); c.lineTo(x, y - r * .5); c.stroke(); }

// ---------------------------------------------------------------- BASTIEN, la baleine à bosse (origine au centre) ; o : { saut 0..1 (incliné), chante, assiette }
function baleineBosse(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, chante = 0, nage = 1, souffle = 0 } = o;
  const B = '#3a4a5a', V = '#e8eef4';
  c.save(); c.translate(x, y); c.scale(s, s); const q = Math.sin(t * 1.8) * nage;
  // queue (dessous blanc tacheté)
  c.save(); c.translate(-520, 0); c.rotate(q * .18); trace(c, lisse([[60, -16], [-20, -16], [-110, -100], [-140, -70], [-80, 0], [-140, 70], [-110, 100], [-20, 16], [60, 16]]), B); c.restore();
  const corps = lisse([[-540, 0], [-380, -70], [-100, -140], [160, -130], [380, -70], [470, -10], [460, 40], [300, 100], [0, 120], [-300, 70]]); trace(c, corps, B); volume(c, corps, -140, 120);
  c.save(); c.clip(corps); c.fillStyle = V; c.beginPath(); c.moveTo(470, 30); c.quadraticCurveTo(200, 150, -200, 90); c.lineTo(-200, 200); c.lineTo(500, 200); c.fill(); c.strokeStyle = 'rgba(120,130,150,.6)'; c.lineWidth = 6; for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(440 - i * 50, 50 + i * 4); c.lineTo(400 - i * 60, 80 + i * 6); c.stroke(); } c.restore();
  // bosses sur la tête
  for (let i = 0; i < 4; i++) rond(c, 300 + i * 40, -96 + i * 18, 8, '#5a6a7a');
  // petite nageoire dorsale
  trace(c, lisse([[-200, -96], [-250, -140], [-290, -110]]), B, 5);
  // très longue nageoire pectorale blanche
  c.save(); c.translate(120, 60); c.rotate(.6 + q * .15); const nag = lisse([[0, -20], [60, 20], [70, 300], [30, 330], [-10, 300], [-30, 20]]); trace(c, nag, V, 6); c.fillStyle = 'rgba(80,90,110,.3)'; for (let i = 0; i < 5; i++) { c.beginPath(); c.arc(10 + (i % 2) * 20, 60 + i * 50, 8, 0, 7); c.fill(); } c.restore();
  oeil(c, 300, 30, 12, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: B });
  bouche(c, 340, 50, 466, 26, sourire, 5);
  if (souffle > 0) { c.save(); c.globalAlpha = souffle; for (let i = 0; i < 8; i++) { const u = (t * 1.2 + i / 8) % 1; rond(c, 250 + Math.sin(i * 2) * 40 * u, -150 - u * 220, 16 + u * 20, 'rgba(255,255,255,.75)'); } c.restore(); }
  if (chante > 0) { c.save(); c.globalAlpha = chante; for (let i = 0; i < 4; i++) { const u = (t * .7 + i / 4) % 1; titre(c, i % 2 ? '♪' : '♫', 480 + u * 500, -40 - Math.sin(u * 6 + i) * 60, 60, { couleur: '#fff', contour: '#2a5a8a', ombre: false }); } c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- BARBARA, la barge rousse ; o : { vol 0..1, gras 0..1, maigre 0..1, balise, epuise }
function barge(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .3, t = 0, vol = 0, gras = 0, maigre = 0, balise = 0, couche = 0 } = o;
  const R = '#b8784a', RS = '#8a5a3a', V = '#e8c8a0';
  c.save(); c.translate(x, y); c.scale(s, s); if (!vol) ombreSol(c, 90);
  if (couche) c.rotate(.12);
  const gx = 1 + gras * .35 - maigre * .2, gy = 1 + gras * .4 - maigre * .2;
  if (!vol && !couche) for (const dx of [-10, 20]) { c.strokeStyle = '#3a3a3a'; c.lineWidth = 6; c.beginPath(); c.moveTo(dx, -110); c.lineTo(dx + 4, 0); c.lineTo(dx + 22, 0); c.stroke(); }
  const by = vol ? 0 : -150;
  c.save(); c.translate(0, by); c.scale(gx, gy);
  const corps = lisse([[-120, 0], [-40, -50], [60, -46], [100, -10], [70, 40], [-40, 46]]); trace(c, corps, R); volume(c, corps, -50, 46);
  c.save(); c.clip(corps); c.fillStyle = 'rgba(90,50,20,.35)'; for (let i = 0; i < 16; i++) { c.beginPath(); c.ellipse(-90 + (i % 8) * 24, -30 + Math.floor(i / 8) * 20, 8, 4, .3, 0, 7); c.fill(); } c.restore();
  if (balise > 0) { c.save(); c.globalAlpha = balise; plein(c, '#3a3a3a'); c.beginPath(); c.roundRect(-30, -66, 44, 22, 5); remplir(c); c.strokeStyle = '#3a3a3a'; c.lineWidth = 3; c.beginPath(); c.moveTo(-26, -66); c.lineTo(-50, -100); c.stroke(); if (Math.sin(t * 6) > 0) rond(c, 4, -56, 4, '#e04a3a'); c.restore(); }
  c.restore();
  // aile
  if (vol) { const a = Math.sin(t * 9) * .7; for (const sg of [1]) { c.save(); c.translate(-10, by - 20); c.rotate(-a); trace(c, lisse([[0, 0], [-60, -180], [-20, -200], [40, -20]]), RS, 5); c.restore(); } }
  else trace(c, lisse([[-100, by - 20], [0, by - 40], [50, by - 10], [-60, by + 10]]), RS, 5);
  // queue
  trace(c, lisse([[-110, by - 6], [-170, by - 10], [-170, by + 10], [-110, by + 12]]), RS, 4);
  // tête + long bec relevé
  c.save(); c.translate(90 * gx, by - 40 * gy);
  trace(c, ell(0, 0, 34, 30), R, 5);
  c.strokeStyle = T2; c.lineWidth = 12; c.lineCap = 'round'; c.beginPath(); c.moveTo(28, 6); c.quadraticCurveTo(110, 10, 170, -14); c.stroke(); c.strokeStyle = '#d87a8a'; c.lineWidth = 6; c.beginPath(); c.moveTo(28, 6); c.quadraticCurveTo(80, 8, 100, 4); c.stroke(); c.strokeStyle = '#3a3a3a'; c.beginPath(); c.moveTo(100, 4); c.quadraticCurveTo(140, 0, 168, -14); c.stroke();
  oeil(c, 8, -6, 9, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: R });
  c.restore();
  c.restore();
}

// ---------------------------------------------------------------- STÉPHANE, la sterne arctique ; o : { vol 0..1, pique (plongeon), beret }
function sterne(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .3, t = 0, vol = 1, pique = 0, colere = 0 } = o;
  const B = '#f4f6fa', G = '#c8d0dc';
  c.save(); c.translate(x, y); c.rotate(pique * 1.1); c.scale(s, s);
  if (!vol) ombreSol(c, 70);
  const by = vol ? 0 : -80;
  if (!vol) for (const dx of [-10, 10]) { c.strokeStyle = '#d04a3a'; c.lineWidth = 6; c.beginPath(); c.moveTo(dx, -40); c.lineTo(dx, 0); c.stroke(); }
  // queue fourchue
  trace(c, lisse([[-80, by - 6], [-210, by - 40], [-140, by], [-210, by + 26], [-80, by + 10]]), G, 4);
  const corps = lisse([[-100, by], [-20, by - 34], [70, by - 30], [100, by], [60, by + 30], [-60, by + 24]]); trace(c, corps, B); volume(c, corps, by - 34, by + 30);
  // ailes
  const a = vol ? Math.sin(t * 7) * .8 : 0;
  c.save(); c.translate(0, by - 10); c.rotate(-a - (vol ? .2 : 1.4)); trace(c, lisse([[20, 0], [-40, -200], [-10, -220], [50, -10]]), G, 5); c.restore();
  // tête + béret noir + bec rouge
  c.save(); c.translate(84, by - 24);
  trace(c, ell(0, 0, 30, 26), B, 5);
  plein(c, '#1a1a1a'); c.beginPath(); c.ellipse(-2, -12, 32, 16, -.1, Math.PI, 0); remplir(c);
  plein(c, '#e03a2a'); c.beginPath(); c.moveTo(24, -2); c.lineTo(90, 4); c.lineTo(24, 12); c.closePath(); remplir(c);
  oeil(c, 12, -2, 7, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: B });
  if (colere > 0) { c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.moveTo(0, -14); c.lineTo(20, -8); c.stroke(); }
  c.restore();
  c.restore();
}

// ---------------------------------------------------------------- cartes (planisphère simple)
function planisphere(c, x, y, w, h, fond = '#5aa0d8') {
  c.save(); c.translate(x, y); plein(c, fond); c.beginPath(); c.roundRect(0, 0, w, h, 18); remplir(c);
  const P = (pts) => { c.beginPath(); pts.forEach(([px, py], i) => i ? c.lineTo(px * w, py * h) : c.moveTo(px * w, py * h)); c.closePath(); c.fill(); c.stroke(); };
  c.fillStyle = '#7ac06a'; c.strokeStyle = BRUN; c.lineWidth = 3;
  P([[.06, .2], [.18, .12], [.3, .16], [.3, .3], [.24, .42], [.2, .5], [.16, .44], [.1, .34]]); // Am. du Nord
  P([[.22, .52], [.3, .55], [.32, .68], [.27, .86], [.24, .86], [.22, .66]]); // Am. du Sud
  P([[.44, .16], [.56, .12], [.58, .24], [.5, .3], [.44, .28]]); // Europe
  P([[.45, .34], [.58, .32], [.62, .46], [.57, .7], [.52, .72], [.46, .5]]); // Afrique
  P([[.58, .12], [.86, .1], [.92, .24], [.8, .4], [.68, .42], [.6, .3]]); // Asie
  P([[.8, .64], [.9, .62], [.92, .74], [.82, .76]]); // Australie
  P([[.9, .82], [.94, .8], [.95, .86]]); // NZ
  c.fillStyle = '#fff'; P([[.2, 0], [.8, 0], [.7, .06], [.3, .06]]); P([[0, .94], [1, .94], [1, 1], [0, 1]]);
  c.restore();
}
function trajet(c, x, y, w, h, pts, k, col = ROUGE, lw = 8) { if (k <= 0) return; c.save(); c.translate(x, y); c.strokeStyle = col; c.lineWidth = lw; c.lineCap = 'round'; c.setLineDash([lw * 2, lw * 1.4]); const n = pts.length - 1, m = k * n; c.beginPath(); c.moveTo(pts[0][0] * w, pts[0][1] * h); for (let i = 1; i <= Math.ceil(m); i++) { const u = Math.min(1, m - (i - 1)); const [ax, ay] = pts[i - 1], [bx, by] = pts[i]; c.lineTo((ax + (bx - ax) * u) * w, (ay + (by - ay) * u) * h); } c.stroke(); c.restore(); }
function valise(c, x, y, s, col = '#c8502a') { c.save(); c.translate(x, y); c.scale(s, s); c.strokeStyle = T2; c.lineWidth = 8; c.beginPath(); c.roundRect(-30, -150, 60, 40, 10); c.stroke(); plein(c, col); c.beginPath(); c.roundRect(-90, -120, 180, 120, 16); remplir(c); c.fillStyle = 'rgba(0,0,0,.2)'; c.fillRect(-40, -120, 14, 120); c.fillRect(26, -120, 14, 120); c.restore(); }
