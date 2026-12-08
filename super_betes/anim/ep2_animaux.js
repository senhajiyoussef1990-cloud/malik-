// Personnages de l'épisode 2 « Les Arnaqueurs ». Même style que l'épisode 1 : gros contour brun, dégradés doux, yeux de dessin animé.
// Tous de profil, tête à droite ; origine au sol (sous les pattes), sauf mention contraire.
const T2 = '#3a1d0c';
function trace(c, p, col, w = 9, trait = T2) { c.lineJoin = 'round'; c.lineCap = 'round'; c.lineWidth = w; c.strokeStyle = trait; c.stroke(p); c.fillStyle = col; c.fill(p); }
function ombreSol(c, rx = 220, a = .35) { c.save(); const g = c.createRadialGradient(0, 0, 10, 0, 0, rx); g.addColorStop(0, `rgba(20,20,30,${a})`); g.addColorStop(1, 'rgba(20,20,30,0)'); c.fillStyle = g; c.scale(1, .16); c.beginPath(); c.arc(0, 0, rx, 0, 7); c.fill(); c.restore(); }
function volume(c, p, y0, y1, haut = 'rgba(255,255,255,.35)', bas = 'rgba(40,20,10,.3)') { ombrer(c, p, 0, y0, 0, y1, [[0, haut], [.45, 'rgba(255,255,255,0)'], [.7, 'rgba(0,0,0,0)'], [1, bas]]); }
function yeuxX(c, x, y, r) { c.save(); c.strokeStyle = T2; c.lineWidth = r * .35; c.lineCap = 'round'; c.beginPath(); c.moveTo(x - r, y - r); c.lineTo(x + r, y + r); c.moveTo(x + r, y - r); c.lineTo(x - r, y + r); c.stroke(); c.restore(); }
function bouche(c, x0, y0, x1, y1, sourire, w = 6) { c.strokeStyle = T2; c.lineWidth = w; c.lineCap = 'round'; c.beginPath(); c.moveTo(x0, y0); c.quadraticCurveTo((x0 + x1) / 2, (y0 + y1) / 2 + sourire * 14, x1, y1); c.stroke(); }

// ---------------------------------------------------------------- GILBERT, l'opossum
// o : { ferme, regard, sourire, marche, mort 0..1 (sur le dos), langue 0..1, dents 0..1 (gueule ouverte) }
function opossum(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, marche = 0, mort = 0, langue = 0, dents = 0 } = o;
  const gris = '#a9a6a4', fonce = '#3c3633', rose = '#f2a7b0', blanc = '#f4efe8';
  c.save(); c.translate(x, y); c.scale(s, s); ombreSol(c, 300);
  c.translate(0, -95); c.rotate(mort * Math.PI); c.translate(0, 95);
  if (mort > .5) c.translate(0, -12);
  const pas = (i) => Math.sin(marche * 6 + i * Math.PI) * 18 * (1 - mort);
  // queue rose, nue, écailleuse
  c.save(); c.lineCap = 'round'; const q = new Path2D(); q.moveTo(-170, -100); q.bezierCurveTo(-300, -60 + Math.sin(marche * 3) * 10, -330, 20, -440, -20 + Math.sin(marche * 3 + 1) * 15);
  c.strokeStyle = T2; c.lineWidth = 34; c.stroke(q); c.strokeStyle = rose; c.lineWidth = 20; c.stroke(q);
  c.setLineDash([3, 14]); c.strokeStyle = 'rgba(150,70,80,.5)'; c.lineWidth = 18; c.stroke(q); c.restore();
  // pattes lointaines
  for (const [px, i] of [[-110, 1], [90, 0]]) { const p = lisse([[px - 18, -70], [px + 18, -70], [px + 16 + pas(i), -12], [px + 30 + pas(i), 0], [px - 16 + pas(i), 0]]); trace(c, p, '#2a2522', 8); }
  // corps
  const corps = lisse([[150, -170], [60, -200], [-60, -205], [-160, -170], [-205, -110], [-180, -55], [-90, -40], [40, -45], [140, -70]]);
  trace(c, corps, gris);
  c.save(); c.clip(corps); const r = rng(5);
  for (let i = 0; i < 220; i++) { const px = -210 + r() * 370, py = -210 + r() * 170; c.strokeStyle = r() < .6 ? 'rgba(255,255,255,.35)' : 'rgba(60,55,50,.3)'; c.lineWidth = 2.5; c.beginPath(); c.moveTo(px, py); c.lineTo(px - 10, py - 12); c.stroke(); }
  c.fillStyle = 'rgba(245,240,232,.5)'; c.beginPath(); c.ellipse(-10, -60, 160, 30, 0, 0, 7); c.fill(); c.restore();
  volume(c, corps, -205, -40);
  // pattes proches (noires, petites mains roses)
  for (const [px, i] of [[-70, 0], [120, 1]]) { const p = lisse([[px - 22, -80], [px + 22, -80], [px + 18 + pas(i), -14], [px + 34 + pas(i), 0], [px - 18 + pas(i), 0]]); trace(c, p, fonce, 8); for (let d = 0; d < 4; d++) rond(c, px + pas(i) - 10 + d * 13, 2, 7, rose); }
  // tête : visage blanc, long museau rose
  const tete = lisse([[110, -215], [175, -230], [230, -190], [300, -130], [318, -112], [300, -98], [230, -88], [150, -95], [100, -135]]);
  // oreilles noires bordées de rose
  for (const [ox, oy, k] of [[150, -232, .9], [190, -240, 1]]) { const e = ell(ox, oy, 30 * k, 36 * k, -.3); trace(c, e, '#1e1a18', 7); c.fillStyle = rose; c.globalAlpha = .55; c.fill(ell(ox + 3, oy + 4, 15 * k, 20 * k, -.3)); c.globalAlpha = 1; }
  trace(c, tete, blanc);
  volume(c, tete, -230, -88, 'rgba(255,255,255,.4)', 'rgba(120,100,90,.25)');
  c.save(); c.clip(tete); c.fillStyle = 'rgba(80,70,65,.35)'; c.beginPath(); c.ellipse(140, -190, 40, 60, -.4, 0, 7); c.fill(); c.restore();
  // gueule ouverte : 50 dents
  if (dents > 0) {
    const g = lisse([[300, -108], [240, -96 + dents * 20], [190, -98 + dents * 10], [240, -88 - dents * 6]]); trace(c, g, '#6a1a2a', 5);
    c.fillStyle = '#fff'; for (let i = 0; i < 8; i++) { const dx = 200 + i * 12; c.beginPath(); c.moveTo(dx, -98); c.lineTo(dx + 6, -98 + dents * 14); c.lineTo(dx + 12, -98); c.fill(); }
  }
  rond(c, 314, -114, 12, '#e47a8a'); rond(c, 310, -118, 4, 'rgba(255,255,255,.7)');   // truffe
  // langue pendante (faux mort)
  if (langue > 0) { const l = lisse([[260, -96], [282, -96], [290, -96 + langue * 50], [270, -90 + langue * 58], [256, -96 + langue * 40]]); trace(c, l, '#ef6f86', 5); }
  if (mort > .6) yeuxX(c, 205, -158, 14);
  else oeil(c, 205, -160, 19, { iris: '#1a1210', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: blanc });
  if (dents <= 0 && langue <= 0) bouche(c, 300, -104, 240, -96, sourire, 5);
  c.fillStyle = 'rgba(240,140,150,.35)'; c.beginPath(); c.ellipse(240, -125, 20, 9, 0, 0, 7); c.fill();
  c.restore();
}

// ---------------------------------------------------------------- oiseaux perchés (Dédé le drongo, Jean-Michel le coucou, la rousserolle)
const OISEAUX = {
  drongo: { corps: '#1d1f2a', ventre: '#262838', reflet: 'rgba(80,120,220,.45)', iris: '#d0202a', bec: '#15161c', queue: 'fourche', taille: 1, cercle: null },
  coucou: { corps: '#7d8590', ventre: '#eef0ee', reflet: 'rgba(255,255,255,.25)', iris: '#f0b020', bec: '#3a3a3a', queue: 'longue', taille: 1.15, cercle: '#f5c518', rayures: true },
  rousserolle: { corps: '#9a7650', ventre: '#f1dfc0', reflet: 'rgba(255,240,210,.3)', iris: '#2a1a10', bec: '#6a5030', queue: 'courte', taille: .75, cercle: null },
};
// o : { ferme, regard, sourire, bec 0..1 (ouvert), aile 0..1 (battement), lunettes, jumelles }
function oiseauPerche(c, x, y, s, espece, o = {}) {
  const P = OISEAUX[espece], { ferme = 0, regard = [.5, 0], sourire = .4, bec = 0, aile = 0, lunettes = 0, jumelles = 0 } = o;
  c.save(); c.translate(x, y); c.scale(s * P.taille, s * P.taille);
  // queue
  if (P.queue === 'fourche') { for (const sgn of [-1, 1]) { const q = lisse([[-40, -70], [-10, -60], [-90 + sgn * 6, 120], [-150 + sgn * 40, 170 + sgn * 20], [-110, 110]]); trace(c, q, P.corps, 8); } }
  else { const L = P.queue === 'longue' ? 200 : 110; const q = lisse([[-40, -80], [-10, -60], [-60 - L * .45, L * .7], [-90 - L * .5, L * .75], [-80, L * .3]]); trace(c, q, P.corps, 8); if (P.rayures) { c.save(); c.clip(q); c.fillStyle = 'rgba(255,255,255,.7)'; for (let i = 0; i < 6; i++) rond(c, -60 - i * 16, -20 + i * 30, 7, 'rgba(255,255,255,.7)'); c.restore(); } }
  // pattes sur la branche
  c.strokeStyle = '#6a6460'; c.lineWidth = 9; c.lineCap = 'round'; for (const px of [-10, 22]) { c.beginPath(); c.moveTo(px, -50); c.lineTo(px + 6, 0); c.moveTo(px - 10, 2); c.lineTo(px + 22, 2); c.stroke(); }
  // corps
  const corps = lisse([[60, -230], [95, -170], [80, -90], [30, -40], [-40, -40], [-75, -100], [-60, -180], [0, -235]]);
  trace(c, corps, P.corps);
  c.save(); c.clip(corps); c.fillStyle = P.ventre; c.beginPath(); c.ellipse(55, -110, 60, 85, .2, 0, 7); c.fill();
  if (P.rayures) { c.strokeStyle = 'rgba(60,60,70,.6)'; c.lineWidth = 5; for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(10, -190 + i * 18); c.quadraticCurveTo(55, -182 + i * 18, 110, -194 + i * 18); c.stroke(); } }
  c.restore(); volume(c, corps, -235, -40, P.reflet);
  // aile
  c.save(); c.translate(-10, -170); c.rotate(-aile * .9); const ai = lisse([[30, 0], [0, -10], [-60, 30], [-90, 110], [-40, 90], [20, 50]]); trace(c, ai, P.corps, 8); volume(c, ai, -10, 110, P.reflet); c.restore();
  // tête
  const tete = ell(60, -250, 62, 58); trace(c, tete, P.corps); volume(c, tete, -310, -190, P.reflet);
  if (espece === 'drongo') { c.save(); c.clip(tete); c.strokeStyle = 'rgba(30,32,40,1)'; c.lineWidth = 6; for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(20 + i * 12, -300); c.lineTo(10 + i * 14, -330); c.stroke(); } c.restore(); }
  // bec
  const ouv = bec * .5;
  c.save(); c.translate(112, -248); c.rotate(-ouv); trace(c, lisse([[-8, -14], [60, -2], [62, 2], [-8, 6]]), P.bec, 6); c.restore();
  c.save(); c.translate(112, -244); c.rotate(ouv * .7); trace(c, lisse([[-8, -2], [52, 4], [50, 8], [-8, 12]]), P.bec, 6); c.restore();
  if (P.cercle) { c.fillStyle = P.cercle; c.beginPath(); c.arc(80, -262, 26, 0, 7); c.fill(); }
  oeil(c, 80, -262, 20, { iris: P.iris, ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: P.corps });
  if (bec < .2) bouche(c, 112, -244, 92, -238, sourire, 4);
  if (lunettes) { c.save(); c.globalAlpha = lunettes; c.fillStyle = '#111'; c.beginPath(); c.roundRect(52, -284, 64, 40, 10); c.fill(); c.strokeStyle = '#111'; c.lineWidth = 6; c.beginPath(); c.moveTo(52, -270); c.lineTo(10, -276); c.stroke(); c.restore(); }
  if (jumelles) { c.save(); c.globalAlpha = jumelles; c.translate(110, -262); for (const dy of [-18, 18]) { c.fillStyle = '#2a2a30'; c.beginPath(); c.roundRect(-10, dy - 15, 70, 30, 8); c.fill(); rond(c, 62, dy, 14, '#5a8ad0'); } c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- suricate (debout, de face/profil) — origine aux pattes
function suricate(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.4, 0], sourire = .3, peur = 0, couche: bas = 0 } = o;
  const fauve = '#c9a26c', clair = '#ead3a6';
  c.save(); c.translate(x, y); c.scale(s, s * (1 - bas * .5)); ombreSol(c, 120);
  if (peur) c.translate(Math.sin(peur * 80) * 4, 0);
  const qu = new Path2D(); qu.moveTo(-30, -30); qu.quadraticCurveTo(-110, -20, -120, 30); c.strokeStyle = T2; c.lineWidth = 26; c.lineCap = 'round'; c.stroke(qu); c.strokeStyle = fauve; c.lineWidth = 14; c.stroke(qu); c.strokeStyle = '#2a1a10'; c.lineWidth = 15; c.beginPath(); c.moveTo(-115, 20); c.lineTo(-120, 30); c.stroke();
  const corps = lisse([[0, -300], [50, -260], [60, -140], [50, -30], [20, 0], [-30, 0], [-55, -40], [-55, -170], [-35, -270]]);
  trace(c, corps, fauve); c.save(); c.clip(corps); c.fillStyle = clair; c.beginPath(); c.ellipse(25, -150, 40, 120, 0, 0, 7); c.fill();
  c.strokeStyle = 'rgba(90,60,30,.35)'; c.lineWidth = 6; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(-55, -200 + i * 24); c.lineTo(-20, -195 + i * 24); c.stroke(); } c.restore();
  volume(c, corps, -300, 0);
  for (const dx of [-10, 25]) { const b = lisse([[dx, -210], [dx + 18, -200], [dx + 30, -150 - peur * 40], [dx + 16, -146 - peur * 40]]); trace(c, b, fauve, 7); }
  const tete = lisse([[-30, -310], [10, -350], [60, -340], [100, -310], [120, -296], [100, -282], [40, -270], [-20, -280]]); trace(c, tete, clair); volume(c, tete, -350, -270);
  rond(c, -8, -330, 18, '#2a1a10'); c.lineWidth = 6; c.strokeStyle = T2; c.beginPath(); c.arc(-8, -330, 18, 0, 7); c.stroke();
  c.fillStyle = '#3a2416'; c.beginPath(); c.ellipse(52, -318, 24, 18, -.2, 0, 7); c.fill();
  rond(c, 118, -298, 8, '#2a1a10');
  oeil(c, 54, -318, 14 + peur * 4, { iris: '#2a1a10', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: '#3a2416' });
  bouche(c, 112, -288, 80, -284, sourire - peur, 4);
  c.restore();
}

// ---------------------------------------------------------------- VANESSA, la luciole — origine au centre du corps
// o : { lumiere 0..1, vole 0..1, t, ferme, regard, sourire, lunettes, grande }
function luciole(c, x, y, s, o = {}) {
  const { lumiere = 0, vole = 0, t = 0, ferme = 0, regard = [.5, 0], sourire = .4, lunettes = 0, coeur = 0, male = 0 } = o;
  c.save(); c.translate(x, y); c.scale(s, s);
  // halo lumineux
  if (lumiere > 0) { c.save(); c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(-120, 20, 0, -120, 20, 260 * (.6 + lumiere * .4)); g.addColorStop(0, `rgba(230,255,120,${.85 * lumiere})`); g.addColorStop(.3, `rgba(200,255,80,${.35 * lumiere})`); g.addColorStop(1, 'rgba(200,255,80,0)'); c.fillStyle = g; c.fillRect(-420, -280, 600, 600); c.restore(); }
  // ailes transparentes qui battent
  if (vole > 0) for (const k of [0, 1]) { c.save(); c.translate(-10, -50); c.rotate(-.5 - Math.sin(t * 50 + k) * .5 * vole - k * .3); c.globalAlpha = .55 * vole; const a = ell(-110, 0, 130, 38); c.fillStyle = 'rgba(220,240,255,.7)'; c.fill(a); c.strokeStyle = 'rgba(60,80,110,.8)'; c.lineWidth = 4; c.stroke(a); c.restore(); }
  // pattes
  c.strokeStyle = T2; c.lineWidth = 7; c.lineCap = 'round'; for (let i = 0; i < 3; i++) { const px = -40 + i * 45; c.beginPath(); c.moveTo(px, 20); c.lineTo(px - 18, 60); c.lineTo(px - 5, 80); c.stroke(); }
  // abdomen (bout lumineux)
  const abd = lisse([[-20, -30], [-150, -30], [-220, 0], [-210, 34], [-150, 45], [-20, 35]]);
  trace(c, abd, '#5a4430'); c.save(); c.clip(abd);
  c.fillStyle = `rgb(${lerp(230, 250, lumiere) | 0},${lerp(220, 255, lumiere) | 0},${lerp(150, 130, lumiere) | 0})`; c.fillRect(-240, -40, 110, 100);
  c.strokeStyle = 'rgba(60,40,20,.45)'; c.lineWidth = 4; for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(-40 - i * 34, -35); c.lineTo(-46 - i * 34, 50); c.stroke(); } c.restore();
  // élytres noirs bordés de jaune
  const ely = lisse([[40, -55], [-40, -70], [-150, -55], [-180, -20], [-120, -10], [20, -12]]); trace(c, ely, '#2a2622'); c.save(); c.clip(ely); c.strokeStyle = '#d8b040'; c.lineWidth = 10; c.stroke(ely); c.restore(); volume(c, ely, -70, -10, 'rgba(255,255,255,.25)');
  // bouclier (pronotum) rose-orangé avec deux taches
  const pro = lisse([[30, -60], [90, -70], [120, -40], [100, -5], [30, -8]]); trace(c, pro, male ? '#f6d850' : '#f0a060'); rond(c, 75, -38, 12, '#c03030'); rond(c, 95, -30, 8, '#2a1a10');
  // tête
  const tete = ell(120, 0, 52, 44); trace(c, tete, '#3a2c22');
  c.strokeStyle = T2; c.lineWidth = 6; c.beginPath(); c.moveTo(140, -36); c.quadraticCurveTo(170, -110, 230, -120); c.moveTo(150, -30); c.quadraticCurveTo(200, -80, 250, -70); c.stroke();
  oeil(c, 132, -6, 26, { iris: male ? '#3a6ad0' : '#2a6a30', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: '#3a2c22' });
  bouche(c, 150, 26, 126, 30, sourire, 4);
  if (lunettes) { c.save(); c.globalAlpha = lunettes; c.fillStyle = '#0c0c0c'; c.beginPath(); c.roundRect(100, -30, 74, 42, 12); c.fill(); c.strokeStyle = '#d02060'; c.lineWidth = 4; c.stroke(); c.restore(); }
  if (male) { c.save(); c.translate(110, 44); c.fillStyle = '#d02040'; c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.moveTo(0, 0); c.lineTo(-26, -16); c.lineTo(-26, 16); c.closePath(); c.moveTo(0, 0); c.lineTo(26, -16); c.lineTo(26, 16); c.closePath(); c.fill(); c.stroke(); rond(c, 0, 0, 7, '#a01030'); c.restore(); }
  if (coeur > 0) { c.save(); c.globalAlpha = coeur; coeurForme(c, 132, -6, 18, '#ff4a6a'); c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- JESSICA, la mante orchidée — origine sous les pattes
// o : { ferme, regard, sourire, frappe 0..1, t, eclat }
function mante(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.5, 0], sourire = .5, frappe = 0, t = 0, eclat = 0 } = o;
  const blanc = '#fbeef4', rose = '#f3a6c8', trait = '#7a3a5a';
  c.save(); c.translate(x, y); c.scale(s, s);
  const petale = (px, py, rx, ry, a) => { const p = ell(px, py, rx, ry, a); trace(c, p, blanc, 6, trait); c.save(); c.clip(p); const g = c.createRadialGradient(px, py, 0, px, py, Math.max(rx, ry)); g.addColorStop(0, 'rgba(255,255,255,.9)'); g.addColorStop(1, 'rgba(240,140,190,.75)'); c.fillStyle = g; c.fillRect(px - rx * 2, py - ry * 2, rx * 4, ry * 4); c.restore(); };
  // pattes postérieures en pétales
  for (const [px, a, k] of [[-120, -.4, 1], [-10, .4, .9], [-60, -.1, .8]]) { c.strokeStyle = trait; c.lineWidth = 8; c.beginPath(); c.moveTo(px + 30, -110); c.lineTo(px, -40); c.lineTo(px - 10, 0); c.stroke(); petale(px + 10, -70, 46 * k, 26 * k, a); }
  // abdomen relevé (grand pétale)
  const abd = lisse([[0, -120], [-60, -150], [-150, -210], [-210, -230], [-200, -170], [-130, -110], [-40, -95]]); trace(c, abd, blanc, 7, trait);
  c.save(); c.clip(abd); c.fillStyle = 'rgba(243,166,200,.55)'; c.beginPath(); c.ellipse(-120, -150, 90, 30, -.5, 0, 7); c.fill(); c.restore(); volume(c, abd, -230, -95, 'rgba(255,255,255,.5)', 'rgba(180,80,130,.3)');
  // thorax long et fin
  const th = lisse([[-10, -130], [40, -200], [70, -270], [90, -265], [60, -190], [20, -110]]); trace(c, th, blanc, 7, trait);
  // pattes ravisseuses (repliées → frappe)
  c.save(); c.translate(70, -240); c.rotate(-frappe * 1.1); const bras = lisse([[0, 0], [40, 50], [70, 60], [76, 48], [44, 30], [10, -8]]); trace(c, bras, rose, 6, trait);
  c.translate(70, 54); c.rotate(-2.2 + frappe * 2.4); trace(c, lisse([[0, 0], [70, -10], [74, 0], [0, 10]]), rose, 6, trait); c.restore();
  // tête triangulaire
  const tete = lisse([[70, -300], [130, -320], [150, -300], [120, -268], [85, -268]]); trace(c, tete, blanc, 7, trait);
  c.strokeStyle = trait; c.lineWidth = 4; c.beginPath(); c.moveTo(120, -318); c.quadraticCurveTo(160, -380, 210, -390); c.moveTo(130, -314); c.quadraticCurveTo(180, -360, 230, -350); c.stroke();
  oeil(c, 115, -300, 20, { iris: '#c03a7a', ferme, rx: regard[0], ry: regard[1], trait, paupiere: blanc, ratio: 1.2 });
  bouche(c, 140, -282, 122, -278, sourire, 3.5);
  c.fillStyle = 'rgba(240,120,170,.45)'; c.beginPath(); c.ellipse(100, -280, 12, 6, 0, 0, 7); c.fill();
  // éclats « influenceuse »
  if (eclat > 0) for (let i = 0; i < 6; i++) { const an = i / 6 * 6.283 + t; etoile(c, Math.cos(an) * 230, -200 + Math.sin(an) * 170, 18 * eclat * (.7 + .3 * Math.sin(t * 6 + i)), '#fffbe0'); }
  c.restore();
}

// ---------------------------------------------------------------- petite abeille (origine au centre)
function abeille(c, x, y, s, t = 0, o = {}) {
  const { coeurs = 0, regard = [.5, 0], ferme = 0 } = o;
  c.save(); c.translate(x, y); c.scale(s, s);
  for (const k of [0, 1]) { c.save(); c.translate(0, -30); c.rotate(-.6 + Math.sin(t * 60 + k) * .5); c.globalAlpha = .7; c.fillStyle = 'rgba(230,245,255,.9)'; c.strokeStyle = 'rgba(60,80,110,.8)'; c.lineWidth = 4; const a = ell(-30, -30, 26, 44, -.4); c.fill(a); c.stroke(a); c.restore(); }
  const corps = ell(0, 0, 70, 46); trace(c, corps, '#ffc928', 7); c.save(); c.clip(corps); c.fillStyle = '#2a1a10'; for (const dx of [-40, -5, 30]) c.fillRect(dx - 10, -60, 18, 120); c.restore(); volume(c, corps, -46, 46);
  oeil(c, 52, -8, 16, { iris: '#2a1a10', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: '#ffc928' });
  bouche(c, 66, 16, 50, 20, .6, 3);
  c.restore();
  if (coeurs > 0) emote(c, 'coeurs', x, y - 40 * s, 90 * s, t, coeurs);
}

// ---------------------------------------------------------------- nid, œufs, bébé coucou
function oeuf(c, x, y, s, col = '#d8d0a8', taches = '#7a6a4a', graine = 1) {
  c.save(); c.translate(x, y); c.scale(s, s); const p = lisse([[0, -44], [26, -20], [30, 14], [0, 36], [-30, 14], [-26, -20]]); trace(c, p, col, 5);
  c.save(); c.clip(p); const r = rng(graine); for (let i = 0; i < 14; i++) rond(c, -26 + r() * 52, -40 + r() * 76, 2 + r() * 5, taches); c.restore(); volume(c, p, -44, 36, 'rgba(255,255,255,.5)'); c.restore();
}
function nid(c, x, y, s, devant = false) {
  c.save(); c.translate(x, y); c.scale(s, s);
  const p = lisse([[-160, -40], [-120, 30], [0, 60], [120, 30], [160, -40], [100, -10], [0, 0], [-100, -10]]);
  if (!devant) { c.fillStyle = '#5a4026'; c.beginPath(); c.ellipse(0, -40, 160, 34, 0, 0, 7); c.fill(); }
  else { trace(c, p, '#a07a48', 7); c.save(); c.clip(p); const r = rng(9); c.strokeStyle = 'rgba(70,45,20,.6)'; c.lineWidth = 4; for (let i = 0; i < 40; i++) { const a = -150 + r() * 300, b = -40 + r() * 90; c.beginPath(); c.moveTo(a, b); c.quadraticCurveTo(a + 30, b - 10, a + 70 * (r() - .5) * 2, b + 10); c.stroke(); } c.restore(); }
  c.restore();
}
// o : { bec 0..1, gros 0..1 (devient énorme et à plumes), t, ferme }
function bebeCoucou(c, x, y, s, o = {}) {
  const { bec = 0, gros = 0, ferme = .8, t = 0 } = o;
  c.save(); c.translate(x, y); c.scale(s * (1 + gros * 1.2), s * (1 + gros * 1.2));
  const peau = gros > .5 ? '#7a6a5a' : '#f4b4a4';
  const corps = ell(0, -50, 90, 70); trace(c, corps, peau, 7);
  if (gros > 0) { c.save(); c.clip(corps); c.globalAlpha = gros; c.strokeStyle = 'rgba(240,230,210,.6)'; c.lineWidth = 5; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(-80, -90 + i * 18); c.quadraticCurveTo(0, -80 + i * 18, 80, -90 + i * 18); c.stroke(); } c.restore(); }
  volume(c, corps, -120, 20);
  const tete = ell(60, -110, 54, 48); trace(c, tete, peau, 7);
  // bec orange vif grand ouvert
  c.save(); c.translate(100, -110); const o2 = bec * .9;
  const gorge = lisse([[0, -10], [80, -10 - o2 * 70], [90, -4 - o2 * 66], [12, 0], [90, 6 + o2 * 50], [80, 12 + o2 * 54], [0, 12]]); trace(c, gorge, '#ff8a1a', 6);
  if (bec > .2) { c.fillStyle = '#e02a10'; c.beginPath(); c.moveTo(10, 2); c.lineTo(78, -8 - o2 * 56); c.lineTo(78, 8 + o2 * 42); c.closePath(); c.fill(); }
  c.restore();
  oeil(c, 70, -128, 14, { iris: '#2a1a10', ferme, trait: T2, paupiere: peau });
  c.restore();
}

// ---------------------------------------------------------------- MIREILLE, la pieuvre mimétique — origine sur le sable sous le manteau
// o : { mode: 'normal' | 'rascasse' | 'sole' | 'serpent', t, ferme, regard, sourire, chapeau }
function brasRaye(c, pts, w0, w1, brun = '#5a3420', creme = '#f3e4c8') {
  const n = pts.length - 1;
  for (let i = 0; i < n; i++) { const w = lerp(w0, w1, i / n); c.lineCap = 'round'; c.strokeStyle = T2; c.lineWidth = w + 8; c.beginPath(); c.moveTo(...pts[i]); c.lineTo(...pts[i + 1]); c.stroke(); }
  for (let i = 0; i < n; i++) { const w = lerp(w0, w1, i / n); c.strokeStyle = Math.floor(i / 2) % 2 ? creme : brun; c.lineWidth = w; c.beginPath(); c.moveTo(...pts[i]); c.lineTo(...pts[i + 1]); c.stroke(); }
}
function courbeBras(x0, y0, ang, L, ond, t, ph, n = 14) { const p = []; let x = x0, y = y0, a = ang; for (let i = 0; i <= n; i++) { p.push([x, y]); a += Math.sin(t * 2 + ph + i * .5) * ond; x += Math.cos(a) * L / n; y += Math.sin(a) * L / n; } return p; }
function pieuvre(c, x, y, s, o = {}) {
  const { mode = 'normal', t = 0, ferme = 0, regard = [.4, 0], sourire = .5, chapeau = 0 } = o;
  c.save(); c.translate(x, y); c.scale(s, s);
  const manteau = (mx, my, sx, sy, rot = 0) => {
    c.save(); c.translate(mx, my); c.rotate(rot); c.scale(sx, sy);
    const m = lisse([[-80, -40], [-90, -140], [-40, -220], [40, -230], [95, -160], [90, -60], [40, -20], [-40, -20]]); trace(c, m, '#8a5a3a');
    c.save(); c.clip(m); c.fillStyle = '#f0dcc0'; for (let i = 0; i < 4; i++) { c.beginPath(); c.ellipse(0, -200 + i * 48, 130, 12, .1, 0, 7); c.fill(); } c.restore(); volume(c, m, -230, -20);
    c.restore();
  };
  const yeux = (ex, ey, k = 1) => { for (const dx of [-26, 26]) { trace(c, ell(ex + dx, ey, 22 * k, 26 * k), '#8a5a3a', 6); oeil(c, ex + dx, ey - 2, 16 * k, { iris: '#c8901a', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: '#8a5a3a' }); } };
  if (mode === 'normal') {
    for (let i = 0; i < 8; i++) { const cote = i < 4 ? -1 : 1, k = i % 4, ang = cote < 0 ? Math.PI - .15 - k * .32 : .15 + k * .32; const p = courbeBras(cote * 20, -40, ang, 230 + k * 25, cote * .045, t * .8, i, 16); brasRaye(c, p, 28, 7); }
    manteau(0, -20, 1, 1); yeux(10, -40); bouche(c, -14, -6, 30, -6, sourire, 5);
  } else if (mode === 'rascasse') {
    for (let i = 0; i < 8; i++) { const a = -Math.PI * .95 + i * (Math.PI * .9 / 7) + Math.sin(t * 2 + i) * .04; const p = courbeBras(0, -60, a, 320, .02, t, i, 10); brasRaye(c, p, 30, 12, '#6a2a18', '#f6e2c6');
      // nageoires-épines
      const [ex, ey] = p[p.length - 1]; c.strokeStyle = T2; c.lineWidth = 4; c.beginPath(); c.moveTo(ex, ey); c.lineTo(ex + Math.cos(a) * 40, ey + Math.sin(a) * 40); c.stroke(); }
    manteau(0, 0, .8, .7); yeux(0, -60, .8);
  } else if (mode === 'sole') {
    c.save(); c.translate(Math.sin(t * 3) * 6, 0);
    const corps = lisse([[220, -30], [120, -70], [-100, -75], [-260, -30], [-300, -10], [-260, 10], [-100, 15], [120, 10]]); trace(c, corps, '#9a6a44');
    c.save(); c.clip(corps); c.fillStyle = 'rgba(240,220,190,.75)'; for (let i = 0; i < 7; i++) c.fillRect(-280 + i * 70 + Math.sin(t * 4 + i) * 6, -90, 26, 120); c.restore(); volume(c, corps, -75, 15);
    c.strokeStyle = 'rgba(58,29,12,.5)'; c.lineWidth = 4; for (let i = 0; i < 18; i++) { const px = -250 + i * 26, w = Math.sin(t * 6 + i * .6) * 6; c.beginPath(); c.moveTo(px, -60); c.lineTo(px + w, -78); c.moveTo(px, 4); c.lineTo(px + w, 20); c.stroke(); }
    yeux(160, -58, .6); c.restore();
  } else if (mode === 'serpent') {
    // le trou dans le sable, et deux bras rayés qui ondulent en sens opposé
    c.fillStyle = '#2a2018'; c.beginPath(); c.ellipse(0, 0, 110, 26, 0, 0, 7); c.fill();
    for (const sg of [-1, 1]) { const p = []; for (let i = 0; i <= 18; i++) { const k = i / 18; p.push([sg * (40 + k * 380), -10 - Math.sin(k * 3) * 60 * k + Math.sin(t * 5 * sg + k * 8) * 40 * k]); } brasRaye(c, p, 34, 14, '#1a1a1a', '#f4f0e0'); }
    c.save(); c.beginPath(); c.rect(-120, -200, 240, 200); c.clip(); yeux(0, -14, .7); c.restore();
  }
  if (chapeau > 0 && mode === 'normal') { c.save(); c.globalAlpha = chapeau; c.translate(10, -250); c.fillStyle = '#4a3a2a'; c.strokeStyle = T2; c.lineWidth = 6; c.beginPath(); c.ellipse(0, 10, 150, 24, 0, 0, 7); c.fill(); c.stroke(); c.beginPath(); c.roundRect(-80, -80, 160, 92, 20); c.fill(); c.stroke(); c.fillStyle = '#2a1a10'; c.fillRect(-80, -10, 160, 16); c.restore(); }
  c.restore();
}

// ---------------------------------------------------------------- figurants : renard, poisson prédateur, petite demoiselle, rascasse et serpent de mer « vrais »
function renard(c, x, y, s, o = {}) {
  const { ferme = 0, regard = [.4, 0], sourire = .3, nez = 0, marche = 0, sens = -1 } = o;
  const roux = '#e3772a', clair = '#f6a65a', blanc = '#fbf1e2', noir = '#2a1a14', pas = (i) => Math.sin(marche * 6 + i * Math.PI) * 20;
  c.save(); c.translate(x, y); c.scale(s * sens, s); ombreSol(c, 300);
  // grosse queue en panache, bout blanc
  const q = lisse([[-150, -190], [-260, -230], [-370, -200], [-430, -130], [-400, -100], [-320, -130], [-220, -140], [-150, -140]]); trace(c, q, roux);
  c.save(); c.clip(q); rond(c, -420, -125, 55, blanc); ombrer(c, q, 0, -230, 0, -100, [[0, 'rgba(255,220,170,.4)'], [1, 'rgba(120,40,0,.3)']]); c.restore();
  // pattes lointaines (chaussettes noires)
  for (const [px, i] of [[-110, 1], [100, 0]]) trace(c, lisse([[px - 18, -120], [px + 18, -120], [px + 12 + pas(i), -6], [px + 22 + pas(i), 0], [px - 14 + pas(i), 0]]), '#3a2418', 7);
  // corps
  const corps = lisse([[160, -230], [40, -240], [-120, -225], [-180, -170], [-150, -110], [-40, -100], [100, -105], [175, -150]]); trace(c, corps, roux);
  volume(c, corps, -240, -100, 'rgba(255,220,170,.4)', 'rgba(120,40,0,.3)');
  c.save(); c.clip(corps); c.fillStyle = blanc; c.beginPath(); c.ellipse(150, -140, 50, 70, .3, 0, 7); c.fill(); c.restore();
  // pattes proches
  for (const [px, i] of [[-70, 0], [130, 1]]) { trace(c, lisse([[px - 22, -130], [px + 22, -130], [px + 14 + pas(i), -40], [px - 14 + pas(i), -40]]), roux, 7); trace(c, lisse([[px - 15 + pas(i), -50], [px + 15 + pas(i), -50], [px + 14 + pas(i), -6], [px + 28 + pas(i), 0], [px - 16 + pas(i), 0]]), noir, 7); }
  // tête : crâne rond, long museau fin, joues blanches
  c.save(); c.translate(180, -250);
  for (const [ox, k] of [[-10, .9], [40, 1]]) { const e = lisse([[ox - 28, 0], [ox - 10, -95 * k], [ox + 30, 0]]); trace(c, e, roux, 7); c.save(); c.clip(e); c.fillStyle = noir; c.beginPath(); c.moveTo(ox - 30, -60 * k); c.lineTo(ox - 10, -100 * k); c.lineTo(ox + 30, -60 * k); c.fill(); c.fillStyle = 'rgba(255,240,220,.7)'; c.beginPath(); c.ellipse(ox, -25, 10, 30 * k, 0, 0, 7); c.fill(); c.restore(); }
  const tete = lisse([[-40, -10], [10, -50], [70, -40], [110, 10], [190, 50], [200, 68], [150, 85], [60, 95], [-10, 80], [-50, 40]]); trace(c, tete, roux);
  c.save(); c.clip(tete); c.fillStyle = blanc; c.beginPath(); c.moveTo(210, 70); c.quadraticCurveTo(100, 40, 40, 60); c.quadraticCurveTo(-10, 80, -20, 130); c.lineTo(210, 130); c.closePath(); c.fill(); c.restore();
  volume(c, tete, -50, 95, 'rgba(255,220,170,.4)', 'rgba(120,40,0,.25)');
  rond(c, 198, 60, 13, noir); rond(c, 194, 55, 4, 'rgba(255,255,255,.6)');
  oeil(c, 75, 10, 18, { iris: '#c87a10', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: roux });
  bouche(c, 190, 76, 130, 82, sourire, 5);
  if (nez > 0) { c.save(); c.globalAlpha = nez; c.strokeStyle = T2; c.lineWidth = 30; c.lineCap = 'round'; c.beginPath(); c.moveTo(150, 130); c.quadraticCurveTo(190, 110, 205, 70); c.stroke(); c.strokeStyle = '#3a2418'; c.lineWidth = 20; c.stroke(); c.restore(); }
  c.restore(); c.restore();
}
function poisson(c, x, y, s, o = {}) {
  const { t = 0, couleur = '#6a8aa0', sens = 1, bouche: b = 0, ferme = 0, regard = [.5, 0], sourire = 0, salive = 0 } = o;
  c.save(); c.translate(x, y); c.scale(s * sens, s);
  const q = Math.sin(t * 6) * 20;
  trace(c, lisse([[-150, 0], [-230, -60 + q], [-210, 0], [-230, 60 + q]]), couleur);
  const corps = lisse([[170, -10], [100, -80], [-40, -95], [-150, -30], [-150, 30], [-40, 80], [100, 70], [170, 20]]); trace(c, corps, couleur); volume(c, corps, -95, 80);
  c.save(); c.clip(corps); c.fillStyle = 'rgba(255,255,255,.3)'; c.beginPath(); c.ellipse(20, 50, 150, 30, 0, 0, 7); c.fill(); c.restore();
  trace(c, lisse([[0, -88], [-60, -140], [-90, -88]]), couleur, 6);
  if (b > 0) { c.fillStyle = '#4a1a1a'; c.beginPath(); c.moveTo(172, 2); c.lineTo(110, -10 + b * 8); c.lineTo(110, 14 + b * 20); c.closePath(); c.fill(); }
  oeil(c, 100, -24, 24, { iris: '#1a1a1a', ferme, rx: regard[0], ry: regard[1], trait: T2, paupiere: couleur });
  bouche(c, 168, 10, 130, 18, sourire, 5);
  if (salive > 0) { c.fillStyle = 'rgba(200,240,255,.8)'; rond(c, 160, 30 + (t * 60 % 40), 7 * salive, 'rgba(200,240,255,.8)'); }
  c.restore();
}
