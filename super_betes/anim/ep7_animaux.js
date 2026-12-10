// Personnages de l'épisode 7 « Les Parents ». Même style ; profil, tête à droite, origine au sol (ou au centre pour les nageurs).
// o commun : { ferme, regard:[x,y], sourire, t }

// ---------------------------------------------------------------- BRIGITTE, le kiwi ; o : { oeuf 0..1 (radiographie : œuf géant visible), gonfle 0..1, renifle 0..1 }
function kiwi(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, oeuf = 0, gonfle = 0, renifle = 0, papa = 0 } = o;
  const brun = papa ? '#7a5a3a' : '#8a6440', fonce = '#5a3e24';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 200);
  for (const px of [-30, 30]) patte(c, [[px, -70], [px + 10, -24], [px + 34, 0]], '#d8c8a0', 12);
  const g = 1 + gonfle * .18;
  const corps = lisse([[120, -170 * g], [40, -230 * g], [-90, -230 * g], [-180 * g, -160], [-170 * g, -80], [-80, -50], [60, -50], [140, -100]]);
  trace(c, corps, brun);
  c.save(); c.clip(corps); const r = rng(13); for (let i = 0; i < 220; i++) { const px = -190 + r() * 340, py = -240 + r() * 200; c.strokeStyle = r() < .5 ? 'rgba(255,230,190,.3)' : 'rgba(40,20,5,.35)'; c.lineWidth = 3; c.beginPath(); c.moveTo(px, py); c.lineTo(px - 14, py + 12); c.stroke(); }
  if (oeuf > 0) { c.globalAlpha = oeuf; c.fillStyle = 'rgba(20,40,80,.55)'; c.fillRect(-200, -260, 360, 230); trace(c, ell(-30, -130, 120 * g, 80 * g, -.1), '#fffaf0', 6); c.globalAlpha = 1; }
  c.restore(); volume(c, corps, -230, -50);
  // tête + très long bec (narines au bout)
  trace(c, ell(134, -166, 40, 36), brun);
  c.strokeStyle = T2; c.lineWidth = 18; c.lineCap = 'round'; c.beginPath(); c.moveTo(166, -150); c.quadraticCurveTo(280, -130, 360, -40); c.stroke(); c.strokeStyle = '#e8d8b0'; c.lineWidth = 11; c.stroke();
  rond(c, 356, -42, 4, T2);
  if (renifle > 0) for (let i = 0; i < 3; i++) { const q = (t * 2 + i / 3) % 1; c.strokeStyle = `rgba(255,255,255,${(1 - q) * renifle})`; c.lineWidth = 4; c.beginPath(); c.arc(340 + q * 40, -50, 10 + q * 20, -1, 1); c.stroke(); }
  oeil(c, 146, -172, 11, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: brun });
  c.restore();
}
function oeufKiwi(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); trace(c, ell(0, -70, 60, 72), '#fffaf0', 6); brillant(c, -20, -110, 16, 24, -.3, .6); c.restore(); }

// ---------------------------------------------------------------- SABINE, la cécilie (sans pattes, comme un gros ver ; origine au sol, enroulée)
// o : { peau 0..1 (peau épaisse pâle « menu »), longueur }
function cecilie(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, peau = 0, rampe = 0 } = o;
  const col = peau > 0 ? lerpCouleur('#8a7a90', '#e8d4c8', peau) : '#8a7a90';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 300, .25);
  const pts = []; for (let i = 0; i <= 40; i++) { const u = i / 40, a = u * 4.4 + .3; pts.push([Math.cos(a) * (240 - u * 120) * (1 - u * .1) - 30 + Math.sin(t * 2 + u * 8) * 8 * rampe, -60 - Math.sin(a) * (60 - u * 30) - u * 20]); }
  const p = new Path2D(); pts.forEach(([a, b], i) => i ? p.lineTo(a, b) : p.moveTo(a, b));
  c.save(); c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = T2; c.lineWidth = 66; c.stroke(p); c.strokeStyle = col; c.lineWidth = 52; c.stroke(p);
  c.strokeStyle = 'rgba(60,40,70,.35)'; c.lineWidth = 52; c.setLineDash([4, 16]); c.stroke(p); c.setLineDash([]);
  c.strokeStyle = 'rgba(255,255,255,.25)'; c.lineWidth = 12; c.stroke(p); c.restore();
  // tête au début du tracé
  const [hx, hy] = pts[0]; c.save(); c.translate(hx + 10, hy); trace(c, ell(0, 0, 40, 30), col, 7);
  oeil(c, 6, -12, 7, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: col });
  rond(c, 30, 4, 4, T2); bouche(c, 12, 12, 34, 8, sourire, 3);
  c.restore();
  c.restore();
}
function bebeCecilie(c, x, y, s, t = 0, k = 0) { c.save(); c.translate(x, y); c.scale(s, s); c.strokeStyle = T2; c.lineWidth = 30; c.lineCap = 'round'; c.beginPath(); c.moveTo(-60, 0); c.quadraticCurveTo(0, -30 + Math.sin(t * 6 + k) * 10, 50, -6); c.stroke(); c.strokeStyle = '#b8a8c0'; c.lineWidth = 20; c.stroke(); oeil(c, 52, -12, 5, { iris: '#111', trait: T2 }); c.restore(); }

// ---------------------------------------------------------------- PASCALE, le pipa (crapaud plat) ; o : { bosses 0..1 (œufs dans le dos), sortie 0..1 (bébés qui sortent) }
function pipa(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.3, -.1], sourire = .3, t = 0, bosses = 0, sortie = 0 } = o;
  const col = '#8a7a58', fonce = '#5a4a34';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 300, .25);
  // pattes arrière immenses, palmées
  trace(c, lisse([[-200, -30], [-330, -20], [-380, 10], [-260, 10], [-180, 0]]), fonce, 7);
  const corps = lisse([[250, -40], [180, -80], [0, -90], [-180, -80], [-240, -40], [-180, -4], [0, 0], [200, -4]]);
  trace(c, corps, col); volume(c, corps, -90, 0, 'rgba(255,255,255,.2)', 'rgba(30,20,10,.3)');
  // doigts en étoile (pattes avant)
  for (const px of [170, 230]) { c.strokeStyle = T2; c.lineWidth = 6; c.beginPath(); c.moveTo(px, -20); c.lineTo(px + 40, 0); c.stroke(); for (let i = 0; i < 4; i++) { const a = -.8 + i * .5; rond(c, px + 40 + Math.cos(a) * 12, Math.sin(a) * 12, 5, '#f0e0b0'); } }
  // œufs dans le dos
  const n = Math.round(14 * bosses); for (let i = 0; i < n; i++) { const bx = -150 + (i % 7) * 45 + (Math.floor(i / 7) ? 20 : 0), by = -82 - Math.floor(i / 7) * 14; trace(c, ell(bx, by, 20, 10), '#b8a878', 4); if (sortie > 0) { const q = clamp((sortie * 1.5 - i / 14)); if (q > 0) { c.save(); c.translate(bx, by - q * 30); c.scale(.25 + q * .25, .25 + q * .25); trace(c, ell(0, 0, 40, 26), '#9a8a60', 6); oeil(c, 20, -10, 10, { iris: '#111', trait: T2 }); c.restore(); } } }
  // tête triangulaire, petits yeux
  trace(c, lisse([[200, -70], [300, -40], [200, -10]]), col, 7);
  oeil(c, 220, -56, 9, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: col });
  bouche(c, 240, -26, 290, -38, sourire, 4);
  c.restore();
}

// ---------------------------------------------------------------- MARCEL, le manchot empereur ; o : { oeuf 0..1 (œuf sur les pieds), poussin 0..1, maigre 0..1, valise 0..1 (maman) }
function manchot(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, oeuf = 0, poussin = 0, maigre = 0, valise = 0, givre = 0 } = o;
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 180);
  const m = 1 - maigre * .22;
  for (const px of [-30, 40]) trace(c, ell(px, -6, 40, 14), '#2a2a2a', 6);
  const corps = lisse([[60 * m, -500], [-30 * m, -520], [-110 * m, -420], [-140 * m, -220], [-110 * m, -40], [0, -20], [100 * m, -50], [130 * m, -220], [110 * m, -420]]);
  trace(c, corps, '#24262e'); c.save(); c.clip(corps); c.fillStyle = '#f6f2ea'; c.beginPath(); c.ellipse(50 * m, -230, 80 * m, 220, 0, 0, 7); c.fill(); const g = c.createLinearGradient(0, -420, 0, -280); g.addColorStop(0, 'rgba(255,210,80,.9)'); g.addColorStop(1, 'rgba(255,240,200,0)'); c.fillStyle = g; c.beginPath(); c.ellipse(50 * m, -230, 80 * m, 220, 0, 0, 7); c.fill(); c.restore(); volume(c, corps, -520, -20, 'rgba(255,255,255,.15)', 'rgba(0,0,0,.25)');
  // aileron
  trace(c, lisse([[-80 * m, -380], [-160 * m, -220], [-140 * m, -200], [-60 * m, -320]]), '#1a1c22', 7);
  // tête + oreillon orange + bec
  trace(c, ell(30, -520, 64, 56), '#1a1c22'); c.fillStyle = '#f0a020'; c.beginPath(); c.ellipse(-4, -482, 20, 30, .3, 0, 7); c.fill();
  trace(c, lisse([[80, -530], [170, -500], [84, -506]]), '#2a2a2a', 6); c.fillStyle = '#f07a6a'; c.fillRect(100, -518, 40, 8);
  oeil(c, 48, -534, 13, { iris: '#1a1008', ferme, rx: regard[0], ry: regard[1], trait: '#000', paupiere: '#1a1c22' });
  if (oeuf > 0) { c.save(); c.globalAlpha = oeuf; c.fillStyle = 'rgba(40,40,50,.9)'; c.beginPath(); c.ellipse(20, -40, 80, 34, 0, Math.PI, 0); c.fill(); trace(c, ell(20, -40, 34, 26), '#fffaf0', 5); c.restore(); }
  if (poussin > 0) { c.save(); c.translate(30, -30); c.scale(poussin, poussin); trace(c, ell(0, -50, 46, 52), '#b8b8c0', 6); trace(c, ell(10, -110, 36, 32), '#e8e8ee', 6); c.fillStyle = '#111'; c.beginPath(); c.ellipse(10, -124, 34, 18, 0, Math.PI, 0); c.fill(); oeil(c, 22, -112, 8, { iris: '#111', trait: '#111' }); c.restore(); }
  if (valise > 0) { c.save(); c.globalAlpha = valise; plein(c, '#a0602a'); c.beginPath(); c.roundRect(-230, -160, 110, 80, 10); remplir(c); c.strokeStyle = BRUN; c.lineWidth = 7; c.beginPath(); c.arc(-175, -160, 18, Math.PI, 0); c.stroke(); c.restore(); }
  if (givre > 0) { c.save(); c.globalAlpha = givre * .8; c.fillStyle = '#fff'; for (let i = 0; i < 18; i++) rond(c, -100 + hash(i) * 200, -520 + hash(i + 3) * 60, 6 + hash(i + 1) * 8, '#ffffff'); c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- HIPPOLYTE, l'hippocampe (origine au bout de la queue, accrochée) ; o : { ventre 0..1 (poche pleine), contraction 0..1, couleur }
function hippocampe(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, t = 0, ventre = 0, contraction = 0, couleur = '#f0b830' } = o;
  c.save(); c.translate(x, y); c.scale(s, s);
  const pli = Math.sin(contraction * Math.PI) * .25;
  c.rotate(-pli);
  // queue enroulée
  c.save(); c.lineCap = 'round'; const q = new Path2D(); q.moveTo(-10, -140); q.quadraticCurveTo(-40, -40, 20, -20); q.arc(10, -20, 22, 0, Math.PI * 1.6, true); c.strokeStyle = T2; c.lineWidth = 36; c.stroke(q); c.strokeStyle = couleur; c.lineWidth = 24; c.stroke(q); c.restore();
  // corps courbé, ventre (poche)
  const v = ventre * 40;
  const corps = lisse([[40, -380], [70, -320], [60 + v, -240], [30 + v * .6, -160], [-10, -130], [-40, -200], [-30, -300], [-10, -360]]);
  trace(c, corps, couleur); c.save(); c.clip(corps); c.strokeStyle = 'rgba(120,70,0,.45)'; c.lineWidth = 6; for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(-60, -360 + i * 28); c.lineTo(100, -350 + i * 28); c.stroke(); } c.restore(); volume(c, corps, -380, -130);
  if (ventre > 0) { c.save(); c.globalAlpha = .5 * ventre; c.fillStyle = '#ffe8a0'; c.beginPath(); c.ellipse(50 + v * .7, -220, 30 * ventre + 6, 50, 0, 0, 7); c.fill(); c.restore(); }
  // nageoire dorsale
  c.save(); c.translate(-36, -260); c.rotate(Math.sin(t * 20) * .2); trace(c, lisse([[0, -30], [-40, 0], [0, 30]]), '#ffe080', 5); c.restore();
  // couronne + tête de cheval + museau en tube
  for (let i = 0; i < 4; i++) trace(c, lisse([[0 + i * 14, -420], [6 + i * 14, -450], [12 + i * 14, -420]]), couleur, 4);
  trace(c, ell(40, -400, 46, 40), couleur);
  c.strokeStyle = T2; c.lineWidth = 32; c.lineCap = 'round'; c.beginPath(); c.moveTo(70, -390); c.lineTo(150, -360); c.stroke(); c.strokeStyle = couleur; c.lineWidth = 20; c.stroke();
  oeil(c, 50, -410, 14, { iris: '#2a1a08', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: couleur });
  c.restore();
}
function bebeHippo(c, x, y, s, a = 0) { c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); c.strokeStyle = T2; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, -30); c.quadraticCurveTo(10, 0, 0, 14); c.arc(-4, 14, 5, 0, 4, false); c.stroke(); c.strokeStyle = '#f8d060'; c.lineWidth = 5; c.stroke(); rond(c, 4, -34, 7, '#f8d060'); rond(c, 6, -36, 2, '#111'); c.restore(); }

// ---------------------------------------------------------------- ODETTE, la pieuvre des grands fonds (violette pâle, sur son rocher) ; o : { pale 0..1, couve 1 (enroulée autour des œufs), oeufs 0..1, cicatrices }
function pieuvreFonds(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.4, .2], sourire = .3, t = 0, pale = 0, oeufs = 1, eclos = 0 } = o;
  const col = lerpCouleur('#b48ac8', '#e4d8ec', pale);
  c.save(); c.translate(x, y); c.scale(s, s);
  // grappe d'œufs sous elle
  if (oeufs > 0) for (let i = 0; i < 26; i++) { const bx = -140 + (i % 9) * 34 + (Math.floor(i / 9) % 2) * 16, by = -20 - Math.floor(i / 9) * 26; if (eclos > hash(i)) { c.strokeStyle = 'rgba(255,255,240,.6)'; c.lineWidth = 3; c.beginPath(); c.ellipse(bx, by, 14, 20, 0, 3.6, 6); c.stroke(); } else { trace(c, ell(bx, by, 14 + oeufs * 4, 20 + oeufs * 6), 'rgba(240,236,220,.92)', 3); rond(c, bx, by + 4, 5 * oeufs, 'rgba(150,110,170,.6)'); } }
  // bras enroulés autour
  for (let i = 0; i < 8; i++) { const sg = i % 2 ? 1 : -1, a = (i / 8) * Math.PI, ond = Math.sin(t * 1.2 + i) * 10; c.save(); c.lineCap = 'round'; c.strokeStyle = T2; c.lineWidth = 34 - i; const p = new Path2D(); p.moveTo(sg * 30, -150); p.quadraticCurveTo(sg * (150 + i * 8), -140 + ond, sg * (170 + i * 6), -40 - i * 4); p.quadraticCurveTo(sg * (160 + i * 6), 10, sg * (80 + i * 10), 20 + ond * .3); c.stroke(p); c.strokeStyle = col; c.lineWidth = 22 - i; c.stroke(p); c.restore(); }
  // manteau (tête)
  const man = lisse([[0, -380], [80, -340], [100, -240], [60, -160], [-60, -160], [-100, -240], [-80, -340]]);
  trace(c, man, col); volume(c, man, -380, -160, 'rgba(255,255,255,.4)', 'rgba(60,20,80,.3)');
  c.strokeStyle = 'rgba(120,60,120,.5)'; c.lineWidth = 4; c.beginPath(); c.moveTo(-60, -260); c.lineTo(-40, -230); c.moveTo(-50, -280); c.lineTo(-28, -250); c.stroke();
  for (const sg of [-1, 1]) oeil(c, sg * 40, -200, 18, { iris: '#3a1a40', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: col });
  bouche(c, -14, -170, 14, -170, sourire, 4);
  c.restore();
}
// robot sous-marin (ROV) avec phares
function robotSousMarin(c, x, y, s, t = 0, phare = 1) {
  c.save(); c.translate(x, y); c.scale(s, s);
  if (phare > 0) { const g = c.createRadialGradient(160, 0, 0, 160, 0, 900); g.addColorStop(0, `rgba(255,250,210,${.45 * phare})`); g.addColorStop(1, 'rgba(255,250,210,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(150, -20); c.lineTo(1100, -400); c.lineTo(1100, 500); c.closePath(); c.fill(); }
  plein(c, '#f2c02a'); c.beginPath(); c.roundRect(-160, -100, 320, 160, 20); remplir(c); plein(c, '#3a3a40'); c.beginPath(); c.roundRect(-180, 50, 360, 40, 10); remplir(c);
  for (const px of [-100, 0, 100]) { c.strokeStyle = BRUN; c.lineWidth = 6; c.beginPath(); c.moveTo(px, -100); c.lineTo(px, -140); c.stroke(); }
  trace(c, ell(150, -20, 30, 30), '#e8f4ff', 6); trace(c, ell(110, -60, 22, 22), '#1a2a3a', 5); rond(c, 104, -66, 6, '#9fd0ff');
  c.strokeStyle = '#f0a020'; c.lineWidth = 8; c.beginPath(); c.moveTo(-160, -60); c.quadraticCurveTo(-400, -300 + Math.sin(t) * 40, -700, -600); c.stroke();
  c.restore();
}
// carnet de notes (bulletin) ; note = '20/20'
function bulletin(c, x, y, s, prenom, methode, note = null, ang = .03) {
  c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s);
  c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(-150, -190, 320, 420);
  c.fillStyle = '#fbf6e8'; c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.roundRect(-160, -200, 320, 420, 10); c.fill(); c.stroke();
  c.fillStyle = '#5aa05a'; c.fillRect(-160, -200, 320, 60); titre(c, 'CARNET DE PARENT', 0, -170, 24, { couleur: '#fff', contour: '#3a7a3a', ombre: false });
  c.strokeStyle = 'rgba(90,140,200,.35)'; c.lineWidth = 2; for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(-140, -100 + i * 32); c.lineTo(140, -100 + i * 32); c.stroke(); } c.strokeStyle = 'rgba(220,60,60,.4)'; c.beginPath(); c.moveTo(-110, -140); c.lineTo(-110, 210); c.stroke();
  titre(c, prenom, 0, -100, 44, { couleur: BRUN, contour: '#fbf6e8', ombre: false });
  titre(c, methode, 0, -30, methode.length > 18 ? 20 : 26, { couleur: '#3a5a9a', contour: '#fbf6e8', ombre: false, poids: 800 });
  if (note) { c.save(); c.translate(30, 110); c.rotate(-.12); c.strokeStyle = ROUGE; c.lineWidth = 7; c.beginPath(); c.ellipse(0, 0, 110, 60, 0, 0, 7); c.stroke(); titre(c, note, 0, 2, 54, { couleur: ROUGE, contour: '#fbf6e8', ombre: false }); c.restore(); }
  c.restore();
}
