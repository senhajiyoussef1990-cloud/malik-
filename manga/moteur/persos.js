// Moteur manga — personnages (tête vue de face, repère : yeux vers y≈30, menton vers y≈260)
'use strict';
const PERSOS = {
  RAYAN: { peau: '#efc29f', ombre: '#d19870', chev: ['#231d2e', '#0f0c16', '#5a628f'], coiffure: 'frange', iris: ['#2a1004', '#b4661a', '#ffd88a'], visage: 'homme', tenue: 'manteau', cicatrice: true },
  NADIA: { peau: '#f6d2b8', ombre: '#e0a88e', chev: ['#4a2c22', '#2a1610', '#80553f'], coiffure: 'chignon', iris: ['#2e1608', '#86562a', '#e2b276'], visage: 'femme', tenue: 'blouse', cernes: .6 },
  INES: { peau: '#f8d8c0', ombre: '#e6ad94', chev: ['#3e2619', '#22130b', '#74503a'], coiffure: 'couettes', iris: ['#2a1408', '#7e4c22', '#eab878'], visage: 'enfant', tenue: 'sweat' },
  YANIS: { peau: '#c78a5f', ombre: '#a36a45', chev: ['#ff7a2a', '#c24c16', '#ffb878'], coiffure: 'meches', iris: ['#173210', '#3f8a25', '#b2e87a'], visage: 'homme', tenue: 'hoodie', casquette: true },
  VICTOR: { peau: '#f3d6c0', ombre: '#d6a68e', chev: ['#e6e6f0', '#a2a2ba', '#ffffff'], coiffure: 'plaque', iris: ['#4a2e00', '#d4a017', '#fff3a8'], visage: 'mur', tenue: 'costume', lunettes: true, rides: true },
  LEA: { peau: '#f4dccb', ombre: '#d8ae98', chev: ['#15141f', '#07070d', '#3b3a5a'], coiffure: 'longs', iris: ['#2a0a3a', '#8a3ad0', '#e0b0ff'], visage: 'femme', tenue: 'veste', boucle: true },
  FERRAND: { peau: '#b07a55', ombre: '#8a5a3c', chev: ['#141218', '#050407', '#4a4a5a'], coiffure: 'plaque', iris: ['#10181c', '#5a7a8a', '#d0e6ee'], visage: 'mur', tenue: 'costumeNoir', barbe: true },
  SYLVIE: { peau: '#f7dcc6', ombre: '#e0b098', chev: ['#d8b070', '#a8803e', '#f4dca0'], coiffure: 'carre', iris: ['#1a2030', '#4a6a9a', '#b0c8f0'], visage: 'femme', tenue: 'blouseRose' },
  MAELLE: { peau: '#f8dfd0', ombre: '#e4b2a0', chev: ['#f4b0c6', '#c2708e', '#ffe3ec'], coiffure: 'vagues', iris: ['#3a0a2a', '#d0408a', '#ffc0dc'], visage: 'femme', tenue: 'tailleurBlanc' },
  NOAH: { peau: '#ecc8ad', ombre: '#d09c80', chev: ['#2c2a34', '#121118', '#6a6880'], coiffure: 'pointes', iris: ['#10202c', '#5a8ab0', '#c8e4f8'], visage: 'homme', tenue: 'hoodieGris', cernes: .8 },
  SARAH: { peau: '#b98462', ombre: '#946246', chev: ['#2a1a14', '#140c08', '#6a4430'], coiffure: 'queue', iris: ['#2a1206', '#9a5a22', '#f0c088'], visage: 'femme', tenue: 'cardigan' },
  JADE: { peau: '#f4e0d2', ombre: '#dab4a0', chev: ['#14182a', '#06070f', '#3a4670'], coiffure: 'bol', iris: ['#0a2a24', '#2a9a80', '#a8f0dc'], visage: 'femme', tenue: 'jean', boucle: true },
  THEO: { peau: '#f6d6c0', ombre: '#e2ac92', chev: ['#e8c060', '#b8902e', '#fff0b0'], coiffure: 'frange', iris: ['#1a2a10', '#6a9a3a', '#d0f0a0'], visage: 'homme', tenue: 'sweatTeal', lunettes: true, taches: true },
  LUCAS: { peau: '#e8c0a0', ombre: '#c89474', chev: ['#5a3a22', '#2e1c10', '#8a6440'], coiffure: 'rase', iris: ['#2a1a08', '#6a4a1a', '#d0a870'], visage: 'mur', tenue: 'teddy', cicatrice: true },
  ILYES: { peau: '#9a6a48', ombre: '#7a4e32', chev: ['#1a1210', '#080504', '#4a3a30'], coiffure: 'boucles', iris: ['#1a0e06', '#5a3a1a', '#c8a070'], visage: 'homme', tenue: 'hoodieNoir' },
  MOREL: { peau: '#eec8b0', ombre: '#d2a08a', chev: ['#7a7068', '#4a423c', '#b0a8a0'], coiffure: 'degarni', iris: ['#1a1a10', '#5a5a3a', '#c0c0a0'], visage: 'mur', tenue: 'velours', lunettes: true, barbe: true, rides: true },
  FAURE: { peau: '#f2d4c2', ombre: '#d8aa96', chev: ['#c8c4cc', '#8a8690', '#f0eef4'], coiffure: 'chignon', iris: ['#1a1020', '#5a4a6a', '#c8b8d8'], visage: 'femme', tenue: 'tailleurGris', lunettes: true, rides: true },
  DURAND: { peau: '#f5d3bc', ombre: '#dca690', chev: ['#9a3b2a', '#62211a', '#d0705a'], coiffure: 'carre', iris: ['#1a2a10', '#4f7a2a', '#b8d888'], visage: 'femme', tenue: 'tailleur' },
};
const FORMES = {
  homme: { w: 156, jx: 138, jy: 138, cy: 254, oe: 1, oy: 0 },
  femme: { w: 150, jx: 128, jy: 136, cy: 242, oe: 1.07, oy: 4 },
  enfant: { w: 160, jx: 144, jy: 138, cy: 230, oe: 1.16, oy: 14 },
  mur: { w: 156, jx: 140, jy: 150, cy: 264, oe: .92, oy: -2 },
};
const EXPRESSIONS = {
  neutre: {}, sombre: { ombreYeux: .55, colere: .35, regard: [0, .3] },
  fatigue: { ouvert: .72, triste: .5 }, inquiet: { triste: .85, bouche: 'inquiet' },
  sourireTriste: { triste: .75, bouche: 'sourire', ouvert: .78 },
  joie: { bouche: 'grandSourire', rieurs: 1, rougeur: 1, colere: -.4 },
  triste: { triste: 1, regard: [0, .55], ouvert: .78, bouche: 'triste' },
  excite: { bouche: 'grandSourire', colere: -.5, pupille: -.2, rougeur: .5 },
  sceptique: { asym: 1, bouche: 'moue', regard: [.45, 0], ouvert: .82 },
  persuasif: { bouche: 'sourire', regard: [-.35, 0], colere: -.1 },
  charme: { bouche: 'sourire', ouvert: .86, colere: .1 },
  ruse: { bouche: 'rictus', ouvert: .7, colere: .55, reflet: 1 },
  presse: { bouche: 'grandSourire', sueur: 1, colere: -.3, pupille: .3 },
  choc: { pupille: 1, ouvert: 1.12, triste: 1, bouche: 'choc', larmes: 1 },
  honte: { regard: [0, .65], ouvert: .6, triste: 1, ombreYeux: .45, sueur: 1, bouche: 'triste' },
  determine: { colere: 1, ombreYeux: .35, lueur: 1, bouche: 'neutre' },
  ebloui: { pupille: -.3, ouvert: 1.08, colere: -.4, lueur: .6, bouche: 'ouverte' },
};
function etat(nom, expr, t, o = {}) {
  const P = Object.assign({ perso: PERSOS[nom], nom, t, vent: 0, ouvert: 1, regard: [0, 0], colere: 0, triste: 0, asym: 0, pupille: 0, bouche: 'neutre', parle: 0, sueur: 0, larmes: 0, rougeur: 0, ombreYeux: 0, lueur: 0, rieurs: 0, reflet: 0, lumiere: 0, lumiereCol: '255,150,80', tourne: 0, cligne: true }, EXPRESSIONS[expr] || {}, o);
  // « vie » : la tête tourne un peu, penche, le regard bouge, hochements sur la parole
  if (!P.fige) {
    const sd = nom.charCodeAt(0) + nom.charCodeAt(1) * .37, v = P.vie ?? 1;
    P.tourne += v * (.22 * bruit(t * .45, sd) + .12 * saccade(t, sd, 2.6));
    P.penche = (P.penche || 0) + v * .05 * bruit(t * .6, sd + 3);
    P.regard = [P.regard[0] + v * .22 * saccade(t, sd + 1, 1.9), P.regard[1] + v * .08 * saccade(t, sd + 5, 2.3)];
    P.hoche = P.parle * (.5 + .5 * Math.sin(t * 5.5 + sd));
  }
  return P;
}
function clignement(t, seed) { const p = 3.1 + (seed % 7) * .23, k = ((t + seed * .37) % p) / p; return k > .965 ? 0.05 : 1; }
const alpha = (hex, a) => hex + Math.round(a * 255).toString(16).padStart(2, '0');

// ---------- visage ----------
function cheminVisage(c, F, dx = 0) {
  const { w, jx, jy, cy } = F;
  c.beginPath();
  c.moveTo(-w + dx, -110);
  c.bezierCurveTo(-w - 8 + dx, -10, -w + 3 + dx, jy - 70, -jx + dx, jy);
  c.bezierCurveTo(-jx * .82 + dx, jy + (cy - jy) * .75, -jx * .42 + dx, cy, dx, cy);
  c.bezierCurveTo(jx * .42 + dx, cy, jx * .82 + dx, jy + (cy - jy) * .75, jx + dx, jy);
  c.bezierCurveTo(w - 3 + dx, jy - 70, w + 8 + dx, -10, w + dx, -110);
  c.bezierCurveTo(w - 8 + dx, -250, -w + 8 + dx, -250, -w + dx, -110);
  c.closePath();
}

function oeil(c, P, cote, F) {
  const C = P.perso;
  c.save(); c.scale(cote, 1);
  const en = P.colere * (P.asym && cote < 0 ? -.6 : 1), tr = P.triste;
  const o = P.ouvert * (P.cligne ? clignement(P.t, C.iris[1].charCodeAt(2)) : 1);
  const fem = C.visage === 'femme' || C.visage === 'enfant';
  if (P.rieurs) {
    trait(c, 9); c.beginPath(); c.moveTo(-46, 10); c.quadraticCurveTo(5, -40, 56, 4); c.stroke();
    trait(c, 3); c.beginPath(); c.moveTo(56, 4); c.lineTo(70, 0); c.moveTo(-10, 18); c.quadraticCurveTo(10, 26, 30, 20); c.stroke();
  } else if (o < 0.1) {
    trait(c, 8); c.beginPath(); c.moveTo(-50, 4); c.quadraticCurveTo(5, 26, 58, -6); c.stroke();
    trait(c, 4); c.beginPath(); c.moveTo(52, -2); c.lineTo(70, -12); c.moveTo(30, 14); c.lineTo(36, 26); c.moveTo(10, 18); c.lineTo(12, 30); c.stroke();
  } else {
    const hl = (C.visage === 'mur' ? .78 : 1);
    const haut = y => -8 + (y + 8) * o * hl;
    c.save();
    c.translate(0, -8); c.scale(1, o * hl); c.translate(0, 8);
    c.beginPath();
    c.moveTo(-50, 2);
    c.bezierCurveTo(-34, -48 + en * 16 - tr * 6, 30, -60 + en * 18 + tr * 8, 58, -30 + en * 8 + tr * 10);
    c.quadraticCurveTo(54, 28, 12, 42); c.quadraticCurveTo(-30, 40, -50, 2); c.closePath();
    const gb = c.createLinearGradient(0, -50, 0, 40); gb.addColorStop(0, '#d6d8ee'); gb.addColorStop(.5, '#fbfbff'); gb.addColorStop(1, '#ffffff');
    c.fillStyle = gb; c.fill();
    c.save(); c.clip();
    const lx = P.regard[0] * 16 * cote, ly = P.regard[1] * 12;
    const pr = 1 - P.pupille * .42, rx = 31 * pr + 4, ry = 42 * pr + 2;
    const g = c.createLinearGradient(0, -40, 0, 44);
    g.addColorStop(0, C.iris[0]); g.addColorStop(.45, C.iris[1]); g.addColorStop(1, C.iris[2]);
    c.fillStyle = g; c.beginPath(); c.ellipse(lx, 4 + ly, rx, ry, 0, 0, 7); c.fill();
    // stries de l'iris
    c.save(); c.translate(lx, 4 + ly); trait(c, 1.6, 'rgba(255,255,255,.22)'); c.beginPath();
    for (let a = 0; a < 18; a++) { const an = a / 18 * Math.PI * 2; c.moveTo(Math.cos(an) * 15 * pr, Math.sin(an) * 21 * pr); c.lineTo(Math.cos(an) * rx * .85, Math.sin(an) * ry * .85); }
    c.stroke();
    trait(c, 4, alpha(C.iris[0], .9)); c.beginPath(); c.ellipse(0, 0, rx - 2, ry - 2, 0, 0, 7); c.stroke();
    c.restore();
    c.fillStyle = 'rgba(255,255,255,.32)'; c.beginPath(); c.ellipse(lx, 22 + ly, 20 * pr, 14 * pr, 0, 0, Math.PI); c.fill();
    c.fillStyle = '#05050f'; c.beginPath(); c.ellipse(lx, 4 + ly, 13 * pr, 19 * pr, 0, 0, 7); c.fill();
    // ombre portée de la paupière
    c.fillStyle = 'rgba(50,40,110,.38)';
    c.beginPath(); c.moveTo(-60, -70); c.lineTo(70, -70); c.lineTo(70, -22 + en * 8); c.quadraticCurveTo(5, -34 + en * 14, -60, -4); c.fill();
    c.fillStyle = '#fff';
    if (P.pupille < .8) { c.beginPath(); c.ellipse(lx - 11 * cote, -14 + ly, 10, 13, -.3, 0, 7); c.fill(); c.beginPath(); c.arc(lx + 4 * cote, -20 + ly, 3.5, 0, 7); c.fill(); }
    c.beginPath(); c.ellipse(lx + 12 * cote, 18 + ly, 4.5, 5, 0, 0, 7); c.fill();
    if (P.larmes) { c.fillStyle = 'rgba(200,235,255,.55)'; c.fillRect(-60, 20, 130, 30); }
    c.restore(); c.restore();
    // pli de la paupière
    trait(c, 2.6, 'rgba(18,13,24,.55)'); c.beginPath(); c.moveTo(-30, haut(-56 + en * 16 - tr * 8)); c.quadraticCurveTo(14, haut(-78 + en * 18 + tr * 6), 54, haut(-50 + en * 8 + tr * 10)); c.stroke();
    // cils
    c.fillStyle = ENCRE; c.beginPath();
    c.moveTo(-54, haut(6));
    c.bezierCurveTo(-36, haut(-52 + en * 16 - tr * 6), 30, haut(-66 + en * 18 + tr * 8), 60, haut(-34 + en * 8 + tr * 10));
    c.lineTo(76, haut(-44 + en * 6 + tr * 8)); c.lineTo(62, haut(-18));
    c.bezierCurveTo(32, haut(-50 + en * 18), -30, haut(-42 + en * 16), -50, haut(2));
    c.closePath(); c.fill();
    if (fem) { c.beginPath(); c.moveTo(58, haut(-36)); c.lineTo(84, haut(-30)); c.lineTo(62, haut(-26)); c.moveTo(48, haut(-46)); c.lineTo(70, haut(-56)); c.lineTo(56, haut(-40)); c.fill(); }
    // cils du bas
    trait(c, 3.2); c.beginPath(); c.moveTo(14, haut(42)); c.quadraticCurveTo(46, haut(32), 55, haut(8)); c.stroke();
    trait(c, 1.8, 'rgba(18,13,24,.6)'); c.beginPath(); c.moveTo(-34, haut(32)); c.quadraticCurveTo(-10, haut(44), 14, haut(42)); c.stroke();
    if (fem) { trait(c, 2.4); c.beginPath(); c.moveTo(40, haut(30)); c.lineTo(48, haut(40)); c.moveTo(28, haut(36)); c.lineTo(32, haut(46)); c.stroke(); }
    if (C.taches) { c.fillStyle = alpha(C.ombre, .8); for (const [x, y] of [[-20, 70], [4, 78], [28, 68], [-6, 92], [18, 96], [40, 84]]) { c.beginPath(); c.arc(x, y, 4, 0, 7); c.fill(); } }
  if (C.cernes) { trait(c, 2.5, 'rgba(120,60,80,.5)'); c.beginPath(); c.moveTo(-30, 58); c.quadraticCurveTo(10, 68, 44, 52); c.stroke(); }
    if (C.rides) { trait(c, 2, 'rgba(120,70,60,.45)'); c.beginPath(); c.moveTo(66, 8); c.lineTo(84, 2); c.moveTo(64, 18); c.lineTo(84, 18); c.stroke(); }
  }
  c.restore();
}
function sourcil(c, P, cote) {
  const C = P.perso, en = P.colere * (P.asym && cote < 0 ? -.6 : 1), tr = P.triste, sy = -66 - tr * 14;
  c.save(); c.scale(cote, 1);
  const forme = () => { c.beginPath();
    c.moveTo(-42, sy + en * 22 - tr * 10); c.quadraticCurveTo(10, sy - 26 + en * 8, 66, sy - 20 - en * 4 + tr * 18);
    c.quadraticCurveTo(12, sy - 14 + en * 10, -40, sy + 10 + en * 24 - tr * 10); c.closePath(); };
  forme(); c.fillStyle = C.chev[1]; c.fill(); trait(c, 2, alpha(ENCRE, .8)); c.stroke();
  if (C.cicatrice && cote > 0) { trait(c, 6, C.peau); c.beginPath(); c.moveTo(24, sy - 34); c.lineTo(14, sy + 14); c.stroke(); }
  c.restore();
}
function nez(c, P) {
  const C = P.perso;
  c.fillStyle = alpha(C.ombre, .9); c.beginPath(); c.moveTo(2, 58); c.quadraticCurveTo(-4, 100, -10, 124); c.lineTo(4, 130); c.quadraticCurveTo(2, 98, 9, 60); c.fill();
  trait(c, 3.2); c.beginPath(); c.moveTo(-10, 126); c.quadraticCurveTo(2, 136, 16, 127); c.stroke();
  trait(c, 2.2, alpha(ENCRE, .6)); c.beginPath(); c.moveTo(-14, 120); c.quadraticCurveTo(-18, 126, -12, 130); c.moveTo(20, 120); c.quadraticCurveTo(24, 126, 18, 130); c.stroke();
  c.fillStyle = 'rgba(255,255,255,.55)'; c.beginPath(); c.ellipse(9, 116, 3.5, 6, 0, 0, 7); c.fill();
}

function bouche(c, P) {
  const C = P.perso, b = P.bouche, k = P.parle;
  const ouvert = (larg, haut, sourire = 0) => {
    const ch = () => { c.beginPath(); c.moveTo(-larg, 180 - sourire * 8); c.quadraticCurveTo(0, 172 + sourire * 6, larg, 180 - sourire * 8);
      c.quadraticCurveTo(larg * .7, 180 + haut, 0, 182 + haut); c.quadraticCurveTo(-larg * .7, 180 + haut, -larg, 180 - sourire * 8); c.closePath(); };
    ch(); c.fillStyle = '#3e0817'; c.fill();
    c.save(); c.clip(); c.fillStyle = '#fff'; c.fillRect(-90, 150, 180, 8 + haut * .22);
    trait(c, 1.5, 'rgba(0,0,0,.15)'); c.beginPath(); for (let x = -larg + 12; x < larg; x += 14) { c.moveTo(x, 150); c.lineTo(x, 172 + haut * .22); } c.stroke();
    c.fillStyle = '#d24d6b'; c.beginPath(); c.ellipse(0, 184 + haut, larg * .6, haut * .45 + 4, 0, 0, 7); c.fill();
    c.fillStyle = 'rgba(255,255,255,.25)'; c.beginPath(); c.ellipse(-8, 178 + haut * .9, larg * .25, 3 + haut * .08, 0, 0, 7); c.fill(); c.restore();
    ch(); trait(c, 4.5); c.stroke();
    c.fillStyle = alpha(C.ombre, .7); c.beginPath(); c.ellipse(0, 196 + haut, 18 + larg * .2, 5, 0, 0, 7); c.fill();
  };
  if (b === 'cri') return ouvert(54, 60);
  if (b === 'choc') return ouvert(22 + k * 8, 34 + k * 16);
  if (b === 'grandSourire') return ouvert(48, 22 + k * 26, 1.4);
  if (b === 'ouverte') return ouvert(26, 22 + k * 20);
  if (k > .08) {
    const s = b === 'sourire' || b === 'rictus' ? .8 : b === 'triste' || b === 'inquiet' ? -.6 : 0;
    return ouvert(26 + k * 10, 6 + k * 34, s);
  }
  trait(c, 4.5); c.beginPath();
  if (b === 'sourire') { c.moveTo(-40, 178); c.quadraticCurveTo(0, 200, 40, 178); }
  else if (b === 'rictus') { c.moveTo(-36, 190); c.quadraticCurveTo(10, 194, 44, 174); c.moveTo(44, 174); c.lineTo(50, 168); }
  else if (b === 'triste' || b === 'inquiet') { c.moveTo(-32, 196); c.quadraticCurveTo(0, 182, 32, 196); }
  else if (b === 'moue') { c.moveTo(-30, 192); c.quadraticCurveTo(10, 186, 36, 182); }
  else { c.moveTo(-34, 188); c.quadraticCurveTo(0, 182, 32, 187); }
  c.stroke();
  // lèvre inférieure suggérée
  c.fillStyle = alpha(C.ombre, .75); c.beginPath(); c.ellipse(0, b === 'sourire' ? 208 : 207, 17, 4.5, 0, 0, 7); c.fill();
  trait(c, 2.2, alpha(ENCRE, .45)); c.beginPath(); c.moveTo(-10, 210); c.quadraticCurveTo(0, 214, 10, 210); c.stroke();
}
// ---------- coiffures : chaque style fournit arriere(c,P) et devant(c,P,dy) (chemins) ----------
const COIFFURES = {
  frange: { // coupe moderne : volume dessus, frange balayée, côtés courts (Rayan)
    arriere(c, P) {
      c.beginPath(); c.moveTo(-178, 60);
      c.bezierCurveTo(-232, -120, -230, -300, -120, -350);
      c.quadraticCurveTo(-60, -400, 10, -380); c.quadraticCurveTo(90, -396, 130, -350); c.quadraticCurveTo(200, -330, 190, -280);
      c.bezierCurveTo(230, -230, 236, -80, 180, 60); c.lineTo(160, 40); c.lineTo(-160, 40); c.closePath();
    },
    devant(c, P, dy = 0) {
      const w = Math.sin(P.t * 2.2) * 4 * (1 + P.vent * 3);
      c.beginPath(); c.moveTo(-168, 34 + dy);
      c.quadraticCurveTo(-202, -120 + dy, -150, -232 + dy);
      const touffes = [[-150, -232, -168, -300], [-92, -296, -96, -362], [-20, -318, -6, -386], [56, -314, 92, -372], [120, -282, 172, -318], [164, -240, 0, 0]];
      for (let i = 0; i < touffes.length - 1; i++) { const [x0, y0, tx, ty] = touffes[i], [x1, y1] = touffes[i + 1]; const w2 = Math.sin(P.t * 3 + i) * 5 * (1 + P.vent * 2);
        c.quadraticCurveTo(x0 + 8, y0 - 40 + dy, tx + w2, ty + dy); c.quadraticCurveTo((tx + x1) / 2 + 10, (ty + y1) / 2 + 12 + dy, x1, y1 + dy); }
      c.quadraticCurveTo(208, -140 + dy, 172, 24 + dy); c.lineTo(152, -24 + dy);
      const meches = [[150, -40, 128, -112], [112, -6, 96, -118], [70, -52, 56, -122], [36, 8, 18, -120], [-10, -34, -26, -122], [-48, 4, -64, -116], [-90, -42, -102, -112], [-124, -4, -140, -102]];
      for (const [tx, ty, rx, ry] of meches) { c.quadraticCurveTo(tx + 20, (ty + ry) / 2 + dy, tx + w, ty + dy); c.quadraticCurveTo(tx - 4, (ty + ry) / 2 - 8 + dy, rx, ry + dy); }
      c.quadraticCurveTo(-150, -60 + dy, -150, 10 + dy); c.closePath();
    },
    meche(c, P) { const w = Math.sin(P.t * 2.6) * 5 * (1 + P.vent * 3); c.beginPath(); c.moveTo(-22, -112); c.quadraticCurveTo(-34, -40, 6 + w, 40); c.quadraticCurveTo(-6, -40, 10, -114); },
    anneau: -215, fines: true,
  },
  pointes: {
    arriere(c, P) {
      const v = P.vent, t = P.t, N = 9; c.beginPath();
      for (let i = 0; i <= N; i++) {
        const a = Math.PI * (0.9 + 1.2 * i / N), r0 = 200, r1 = 340 + [0, 60, 20, 90, 40, 110, 50, 80, 30, 0][i];
        const w = Math.sin(t * 6 + i) * 18 * v, am = a + (Math.PI * 1.2 / N) * .75;
        const bx = Math.cos(a) * r0, by = -70 + Math.sin(a) * r0;
        const tx = Math.cos(am) * r1 + 70 * v + w, ty = -70 + Math.sin(am) * r1 + w * .5;
        if (i === 0) c.moveTo(bx, by + 60); else c.lineTo(bx, by);
        if (i < N) { const nx = Math.cos(a + Math.PI * 1.2 / N) * r0, ny = -70 + Math.sin(a + Math.PI * 1.2 / N) * r0;
          c.quadraticCurveTo(bx * 1.25, by * 1.1 - 40, tx, ty); c.quadraticCurveTo((tx + nx) / 2, (ty + ny) / 2 + 30, nx, ny); }
      }
      c.lineTo(230 + 30 * v, 120); c.lineTo(175, 40); c.lineTo(-175, 40); c.lineTo(-235 + 20 * v, 130); c.closePath();
    },
    devant(c, P, dy = 0) {
      const v = P.vent, t = P.t;
      const pointes = [[-182, 60], [-140, -30], [-92, 0], [-40, -62], [12, -10], [66, -70], [122, -20], [176, 20]];
      c.beginPath(); c.moveTo(-215, -160 + dy); c.lineTo(-200, -40 + dy);
      pointes.forEach(([x, y], i) => {
        const w = Math.sin(t * 7 + i * 1.7) * 10 * v, ry = -120 + dy + (i % 2) * 15;
        c.quadraticCurveTo(x - 32, (ry + y) / 2, x + w + 12 * v, y + dy);
        c.quadraticCurveTo(x + 10, (ry + y) / 2 - 10, x + 24, -115 + dy);
      });
      c.lineTo(210, -40 + dy); c.lineTo(222, -160 + dy);
      c.bezierCurveTo(200, -330 + dy, -200, -330 + dy, -215, -160 + dy); c.closePath();
    },
    meche(c, P) { c.beginPath(); c.moveTo(-10, -250); c.quadraticCurveTo(30 + 20 * Math.sin(P.t * 5), -360, 90 + 30 * P.vent, -330); c.quadraticCurveTo(40, -320, 20, -248); },
    anneau: -170,
  },
  plaque: { // cheveux plaqués en arrière (Victor)
    arriere(c, P) { c.beginPath(); c.ellipse(0, -110, 196, 180, 0, Math.PI * .9, Math.PI * 2.1); c.lineTo(186, 20); c.quadraticCurveTo(205, -40, 196, -110); c.lineTo(-196, -110); c.quadraticCurveTo(-205, -40, -186, 20); c.closePath(); },
    devant(c, P, dy = 0) {
      c.beginPath(); c.moveTo(-172, -40 + dy);
      c.bezierCurveTo(-200, -200 + dy, -130, -305 + dy, 0, -305 + dy); c.bezierCurveTo(130, -305 + dy, 200, -200 + dy, 172, -40 + dy);
      c.quadraticCurveTo(160, -120 + dy, 120, -150 + dy); c.quadraticCurveTo(50, -180 + dy, 8, -150 + dy); c.lineTo(-4, -168 + dy);
      c.quadraticCurveTo(-60, -185 + dy, -125, -150 + dy); c.quadraticCurveTo(-162, -120 + dy, -172, -40 + dy); c.closePath();
    },
    meche(c, P) { const s = Math.sin(P.t * 2) * 4; c.beginPath(); c.moveTo(30, -165); c.bezierCurveTo(70, -140, 60 + s, -80, 40 + s, -40); c.bezierCurveTo(52 + s, -90, 50, -130, 18, -158); },
    peigne: true, anneau: -235,
  },
  chignon: {
    arriere(c, P) {
      c.beginPath(); c.arc(70, -270, 92, 0, 7);
      c.moveTo(-200, 60); c.bezierCurveTo(-230, -150, -150, -300, 0, -300); c.bezierCurveTo(150, -300, 230, -150, 200, 60); c.closePath();
    },
    devant(c, P, dy = 0) {
      c.beginPath(); c.moveTo(-182, 80 + dy);
      c.bezierCurveTo(-214, -150 + dy, -120, -292 + dy, 10, -292 + dy); c.bezierCurveTo(150, -292 + dy, 214, -150 + dy, 184, 40 + dy);
      c.quadraticCurveTo(160, -70 + dy, 110, -140 + dy); c.quadraticCurveTo(70, -175 + dy, 46, -186 + dy);
      c.quadraticCurveTo(-30, -150 + dy, -90, -100 + dy); c.quadraticCurveTo(-150, -40 + dy, -152, 80 + dy); c.closePath();
    },
    meche(c, P) { const s = Math.sin(P.t * 1.6) * 5; c.beginPath(); c.moveTo(-150, -40); c.bezierCurveTo(-178 + s, 40, -150 + s, 120, -168 + s, 180); c.bezierCurveTo(-160 + s, 110, -170 + s, 40, -140, -30); },
    anneau: -200, fines: true,
  },
  couettes: {
    arriere(c, P) {
      const s = Math.sin(P.t * 3) * 8;
      c.beginPath();
      for (const k of [-1, 1]) { c.moveTo(k * 190, -120); c.bezierCurveTo(k * 330, -110, k * (300 + s), 120, k * (250 + s), 260); c.bezierCurveTo(k * 230, 140, k * 220, -10, k * 170, -60); c.closePath(); }
      c.moveTo(-200, 40); c.bezierCurveTo(-230, -160, -150, -300, 0, -300); c.bezierCurveTo(150, -300, 230, -160, 200, 40); c.closePath();
    },
    devant(c, P, dy = 0) {
      c.beginPath(); c.moveTo(-180, 70 + dy);
      c.bezierCurveTo(-214, -150 + dy, -120, -292 + dy, 0, -292 + dy); c.bezierCurveTo(120, -292 + dy, 214, -150 + dy, 180, 70 + dy);
      c.lineTo(156, -20 + dy);
      for (let i = 0; i <= 8; i++) { const x = 150 - i * 37.5; c.lineTo(x - 18, -50 + dy + (i % 2) * 18); c.lineTo(x - 37, -78 + dy + (i % 2 ? 0 : 6)); }
      c.lineTo(-156, -20 + dy); c.closePath();
    },
    rubans: true, anneau: -200, fines: true,
  },
  meches: { // en bataille, sous casquette (Yanis)
    arriere(c, P) {
      c.beginPath(); c.moveTo(-200, 60);
      const pts = [[-238, 20], [-206, -40], [-232, -90], [-196, -140], [196, -140], [232, -90], [206, -40], [238, 20]];
      for (const [x, y] of pts) c.lineTo(x, y + Math.sin(P.t * 5 + x) * 4);
      c.lineTo(200, 60); c.closePath();
    },
    devant(c, P, dy = 0) {
      c.beginPath(); c.moveTo(-205, -140 + dy); c.lineTo(-196, 30 + dy);
      const pts = [[-160, -40], [-130, 30], [-100, -70], [-50, -20], [-20, -95], [30, -30], [70, -100], [120, -10], [150, -70], [196, 30]];
      for (const [x, y] of pts) c.lineTo(x, y + dy);
      c.lineTo(205, -140 + dy); c.closePath();
    },
    anneau: null,
  },
  longs: { // longs cheveux noirs, mèche qui cache un œil (Léa)
    arriere(c, P) { const s = Math.sin(P.t * 1.4) * 6; c.beginPath(); c.moveTo(-215 + s, 470); c.bezierCurveTo(-270, -150, -150, -305, 0, -305); c.bezierCurveTo(150, -305, 270, -150, 215 + s, 470); c.quadraticCurveTo(0, 500, -215 + s, 470); c.closePath(); },
    devant(c, P, dy = 0) {
      c.beginPath(); c.moveTo(-192, 230 + dy);
      c.bezierCurveTo(-218, -150 + dy, -120, -294 + dy, 0, -294 + dy); c.bezierCurveTo(140, -294 + dy, 218, -150 + dy, 196, 230 + dy);
      c.lineTo(162, 230 + dy); c.quadraticCurveTo(176, 40 + dy, 160, -30 + dy);
      c.quadraticCurveTo(130, 60 + dy, 36, 76 + dy); c.quadraticCurveTo(70, 0 + dy, 40, -80 + dy);
      c.quadraticCurveTo(-60, -110 + dy, -150, -60 + dy); c.quadraticCurveTo(-170, 60 + dy, -158, 230 + dy); c.closePath();
    },
    anneau: -210, fines: true,
  },
  vagues: { // longs cheveux ondulés, raie au milieu (Maëlle)
    arriere(c, P) { const s = Math.sin(P.t * 1.4) * 6; c.beginPath(); c.moveTo(-220 + s, 520);
      c.quadraticCurveTo(-275, 400, -230, 300); c.quadraticCurveTo(-190, 200, -245, 90); c.quadraticCurveTo(-280, -120, -150, -260); c.quadraticCurveTo(-60, -310, 0, -305);
      c.quadraticCurveTo(60, -310, 150, -260); c.quadraticCurveTo(280, -120, 245, 90); c.quadraticCurveTo(190, 200, 230, 300); c.quadraticCurveTo(275, 400, 220 + s, 520);
      c.quadraticCurveTo(160, 560, 110, 520); c.quadraticCurveTo(60, 560, 0, 525); c.quadraticCurveTo(-60, 560, -110, 520); c.quadraticCurveTo(-160, 560, -220 + s, 520); c.closePath(); },
    devant(c, P, dy = 0) {
      c.beginPath(); c.moveTo(-196, 260 + dy);
      c.bezierCurveTo(-222, -150 + dy, -120, -294 + dy, 0, -294 + dy); c.bezierCurveTo(120, -294 + dy, 222, -150 + dy, 196, 260 + dy);
      c.lineTo(160, 260 + dy); c.quadraticCurveTo(182, 60 + dy, 150, -40 + dy); c.quadraticCurveTo(120, -150 + dy, 10, -196 + dy);
      c.quadraticCurveTo(-120, -150 + dy, -150, -40 + dy); c.quadraticCurveTo(-182, 60 + dy, -160, 260 + dy); c.closePath();
    },
    anneau: -210, fines: true,
  },
  boucles: { // cheveux bouclés en volume (Ilyes)
    arriere(c, P) { c.beginPath(); const N = 16; for (let i = 0; i <= N; i++) { const a = Math.PI * (.92 + 1.16 * i / N), r = 236 + (i % 2) * 18 + Math.sin(P.t * 2 + i) * 3, x = Math.cos(a) * r, y = -80 + Math.sin(a) * r * .95;
      if (i === 0) c.moveTo(x, y + 90); else c.quadraticCurveTo(Math.cos(a - .1) * (r + 46), -80 + Math.sin(a - .1) * (r + 46) * .95, x, y); } c.lineTo(206, 40); c.lineTo(-206, 40); c.closePath(); },
    devant(c, P, dy = 0) { c.beginPath(); c.moveTo(-200, 10 + dy); c.bezierCurveTo(-236, -200 + dy, -130, -318 + dy, 0, -318 + dy); c.bezierCurveTo(130, -318 + dy, 236, -200 + dy, 200, 10 + dy);
      const b = [[170, -70], [120, -120], [64, -100], [8, -132], [-52, -104], [-110, -126], [-166, -72]]; c.lineTo(186, -20 + dy);
      for (const [x, y] of b) c.quadraticCurveTo(x + 34, y + 54 + dy, x, y + dy); c.lineTo(-186, -20 + dy); c.closePath(); },
    anneau: -230, fines: true,
  },
  rase: { // coupe très courte, presque rasée (Lucas)
    arriere(c, P) { c.beginPath(); c.ellipse(0, -100, 192, 196, 0, Math.PI * .92, Math.PI * 2.08); c.lineTo(178, 20); c.lineTo(-178, 20); c.closePath(); },
    devant(c, P, dy = 0) { c.beginPath(); c.moveTo(-180, -10 + dy); c.bezierCurveTo(-206, -210 + dy, -120, -300 + dy, 0, -300 + dy); c.bezierCurveTo(120, -300 + dy, 206, -210 + dy, 180, -10 + dy);
      c.lineTo(166, -80 + dy); c.quadraticCurveTo(150, -150 + dy, 90, -168 + dy); c.quadraticCurveTo(0, -182 + dy, -90, -168 + dy); c.quadraticCurveTo(-150, -150 + dy, -166, -80 + dy); c.closePath(); },
    anneau: null,
  },
  queue: { // queue de cheval haute (Sarah)
    arriere(c, P) { const s = Math.sin(P.t * 2.4) * 14; c.beginPath(); c.moveTo(-196, 60); c.bezierCurveTo(-226, -150, -140, -300, 0, -300); c.bezierCurveTo(140, -300, 226, -150, 196, 60); c.closePath();
      c.moveTo(120, -250); c.bezierCurveTo(300 + s, -260, 330 + s, -40, 270 + s, 200); c.quadraticCurveTo(250 + s, 60, 200, -120); c.closePath(); },
    devant(c, P, dy = 0) { c.beginPath(); c.moveTo(-184, 70 + dy); c.bezierCurveTo(-216, -150 + dy, -120, -294 + dy, 10, -294 + dy); c.bezierCurveTo(150, -294 + dy, 214, -150 + dy, 186, 50 + dy);
      c.quadraticCurveTo(170, -60 + dy, 130, -130 + dy); c.quadraticCurveTo(60, -190 + dy, -30, -178 + dy); c.quadraticCurveTo(-110, -150 + dy, -132, -60 + dy); c.quadraticCurveTo(-150, 0 + dy, -152, 70 + dy); c.closePath(); },
    meche(c, P) { const s = Math.sin(P.t * 1.8) * 4; c.beginPath(); c.moveTo(-132, -60); c.bezierCurveTo(-160 + s, 20, -140 + s, 90, -158 + s, 140); c.bezierCurveTo(-150 + s, 80, -156 + s, 10, -120, -50); },
    anneau: -205, fines: true,
  },
  bol: { // carré court à frange droite (Jade)
    arriere(c, P) { c.beginPath(); c.moveTo(-214, 150); c.bezierCurveTo(-246, -170, -140, -304, 0, -304); c.bezierCurveTo(140, -304, 246, -170, 214, 150); c.lineTo(-214, 150); c.closePath(); },
    devant(c, P, dy = 0) { c.beginPath(); c.moveTo(-210, 146 + dy); c.bezierCurveTo(-236, -160 + dy, -140, -296 + dy, 0, -296 + dy); c.bezierCurveTo(140, -296 + dy, 236, -160 + dy, 210, 146 + dy);
      c.lineTo(166, 146 + dy); c.quadraticCurveTo(176, 40 + dy, 160, -40 + dy); c.lineTo(-160, -40 + dy); c.quadraticCurveTo(-176, 40 + dy, -166, 146 + dy); c.closePath(); },
    anneau: -200, fines: true,
  },
  degarni: { // tempes dégarnies, cheveux courts sur les côtés (M. Morel)
    arriere(c, P) { c.beginPath(); c.ellipse(0, -100, 194, 190, 0, Math.PI * .95, Math.PI * 2.05); c.lineTo(182, 30); c.lineTo(-182, 30); c.closePath(); },
    devant(c, P, dy = 0) { c.beginPath(); c.moveTo(-184, 20 + dy); c.bezierCurveTo(-200, -120 + dy, -170, -220 + dy, -100, -262 + dy); c.quadraticCurveTo(0, -300 + dy, 100, -262 + dy); c.bezierCurveTo(170, -220 + dy, 200, -120 + dy, 184, 20 + dy);
      c.lineTo(160, -40 + dy); c.quadraticCurveTo(150, -150 + dy, 92, -214 + dy); c.quadraticCurveTo(40, -170 + dy, 0, -200 + dy); c.quadraticCurveTo(-40, -170 + dy, -92, -214 + dy); c.quadraticCurveTo(-150, -150 + dy, -160, -40 + dy); c.closePath(); },
    anneau: null,
  },
  carre: {
    arriere(c, P) { c.beginPath(); c.moveTo(-210, 170); c.bezierCurveTo(-240, -170, -140, -300, 0, -300); c.bezierCurveTo(140, -300, 240, -170, 210, 170); c.quadraticCurveTo(0, 200, -210, 170); },
    devant(c, P, dy = 0) {
      c.beginPath(); c.moveTo(-205, 160 + dy); c.bezierCurveTo(-232, -160 + dy, -140, -292 + dy, 0, -292 + dy); c.bezierCurveTo(140, -292 + dy, 232, -160 + dy, 205, 160 + dy);
      c.lineTo(160, 150 + dy); c.quadraticCurveTo(168, 0, 150, -60 + dy); c.quadraticCurveTo(0, -40 + dy, -150, -60 + dy); c.quadraticCurveTo(-168, 0, -160, 150 + dy); c.closePath();
    },
    anneau: -210,
  },
};

function tete(c, P) {
  const C = P.perso, F = FORMES[C.visage], H_ = COIFFURES[C.coiffure];
  const [chev, chevO, chevL] = C.chev;
  c.save(); c.translate(P.tourne * 10, 0);
  if (!P.sansArriere) { H_.arriere(c, P); c.fillStyle = chevO; c.fill(); trait(c, 5); c.stroke(); }
  else if (C.coiffure !== 'longs') { c.save(); c.beginPath(); c.rect(-400, -500, 800, 680); c.clip(); H_.arriere(c, P); c.fillStyle = chevO; c.fill(); trait(c, 5); c.stroke(); c.restore(); }
  if (H_.rubans) for (const k of [-1, 1]) { c.save(); c.translate(k * 196, -118); c.fillStyle = '#ff5a8a'; c.beginPath(); c.ellipse(-k * 22, 0, 28, 16, k * .5, 0, 7); c.ellipse(k * 22, 0, 28, 16, -k * .5, 0, 7); c.fill(); trait(c, 4); c.stroke(); c.restore(); }
  // oreilles (avec relief intérieur)
  for (const s of [-1, 1]) {
    const x = s * (F.w - 6);
    c.beginPath(); c.moveTo(x, -20); c.quadraticCurveTo(x + s * 48, -30, x + s * 36, 40); c.quadraticCurveTo(x + s * 26, 90, x - s * 12, 88);
    c.fillStyle = C.peau; c.fill(); trait(c, 4); c.stroke();
    c.fillStyle = alpha(C.ombre, .8); c.beginPath(); c.moveTo(x + s * 8, -6); c.quadraticCurveTo(x + s * 34, -10, x + s * 24, 40); c.quadraticCurveTo(x + s * 16, 66, x + s * 2, 60); c.quadraticCurveTo(x + s * 18, 30, x + s * 8, -6); c.fill();
  }
  if (C.boucle) { c.fillStyle = '#d02a40'; c.beginPath(); c.arc(-F.w - 8, 104, 11, 0, 7); c.fill(); trait(c, 3); c.stroke(); trait(c, 3, '#d02a40'); c.beginPath(); c.moveTo(-F.w - 8, 92); c.lineTo(-F.w - 8, 80); c.stroke(); }
  cheminVisage(c, F); c.fillStyle = C.peau; c.fill();
  c.save(); cheminVisage(c, F); c.clip();
  if (P.lumiere > 0) { c.fillStyle = `rgba(${P.lumiereCol},${P.lumiere})`; c.fillRect(-300, -300, 600, 600); cheminVisage(c, F, -16); c.fillStyle = C.peau; c.fill(); }
  // volume du visage
  const gv = c.createRadialGradient(30, -10, 40, 0, 40, 330);
  gv.addColorStop(0, 'rgba(255,255,255,.12)'); gv.addColorStop(.55, 'rgba(255,255,255,0)'); gv.addColorStop(1, alpha(C.ombre, .6));
  c.fillStyle = gv; c.fillRect(-300, -300, 600, 620);
  // ombre portée des cheveux + côté gauche + mâchoire
  H_.devant(c, P, 26); c.fillStyle = C.ombre; c.fill();
  c.beginPath(); c.moveTo(-200, -100); c.lineTo(-120, -100); c.bezierCurveTo(-140, 40, -110, 150, -10, 290); c.lineTo(-200, 290); c.fillStyle = alpha(C.ombre, .55); c.fill();
  c.beginPath(); c.moveTo(F.jx, F.jy); c.bezierCurveTo(F.jx * .82, F.jy + (F.cy - F.jy) * .75, F.jx * .42, F.cy, 0, F.cy); c.lineTo(0, F.cy - 14); c.bezierCurveTo(F.jx * .4, F.cy - 16, F.jx * .75, F.jy + (F.cy - F.jy) * .55, F.jx - 14, F.jy - 10); c.closePath(); c.fillStyle = alpha(C.ombre, .45); c.fill();
  // joues
  const fort = P.rougeur || C.visage === 'enfant' ? .2 + .2 * P.rougeur : .1;
  c.fillStyle = `rgba(255,110,130,${fort})`; c.beginPath(); c.ellipse(-98 + P.tourne * 22, 112, 42, 18, 0, 0, 7); c.ellipse(98 + P.tourne * 22, 112, 42, 18, 0, 0, 7); c.fill();
  if (P.rougeur || C.visage === 'enfant') { trait(c, 2.5, 'rgba(220,80,90,.55)'); c.beginPath(); for (const s of [-1, 1]) for (let k = 0; k < 3; k++) { c.moveTo(s * 80 + k * 14 - 6, 102); c.lineTo(s * 80 + k * 14 - 14, 120); } c.stroke(); }
  c.restore();
  cheminVisage(c, F); trait(c, 5.5); c.stroke();
  // traits du visage (décalés quand la tête tourne)
  c.save(); c.translate(P.tourne * 22, F.oy);
  nez(c, P);
  for (const s of [1, -1]) { c.save(); c.translate(s * 72, 30); c.scale(F.oe, F.oe); oeil(c, P, s, F); c.restore(); }
  if (P.ombreYeux > 0) {
    c.save(); cheminVisage(c, F, -P.tourne * 22); c.clip();
    const g = c.createLinearGradient(0, -120, 0, 90); g.addColorStop(0, `rgba(25,8,40,${P.ombreYeux})`); g.addColorStop(1, 'rgba(25,8,40,0)');
    c.fillStyle = g; c.fillRect(-250, -150, 500, 250); c.restore();
  }
  if (P.lueur > 0) for (const s of [1, -1]) { c.save(); c.translate(s * 72 + P.regard[0] * 16, 26); c.globalAlpha = P.lueur; c.fillStyle = '#fff'; c.beginPath(); c.ellipse(0, 0, 5, 30, 0, 0, 7); c.ellipse(0, 0, 30, 5, 0, 0, 7); c.fill(); c.restore(); }
  if (C.lunettes) {
    for (const s of [1, -1]) {
      c.save(); c.translate(s * 74, 26);
      c.beginPath(); c.roundRect(-62, -38, 124, 74, 14);
      if (P.reflet > 0) { c.fillStyle = `rgba(255,255,255,${.85 * P.reflet})`; c.fill(); c.save(); c.clip(); trait(c, 10, `rgba(200,220,255,${P.reflet})`); c.beginPath(); c.moveTo(-40, 40); c.lineTo(20, -40); c.moveTo(0, 40); c.lineTo(50, -30); c.stroke(); c.restore(); }
      trait(c, 4, '#b88a1e'); c.stroke(); c.restore();
    }
    trait(c, 4, '#b88a1e'); c.beginPath(); c.moveTo(-12, 16); c.quadraticCurveTo(0, 8, 12, 16); c.moveTo(-136, 10); c.lineTo(-160, 0); c.moveTo(136, 10); c.lineTo(160, 0); c.stroke();
  }
  bouche(c, P);
  if (C.barbe) { c.fillStyle = alpha(C.chev[1], .85); c.beginPath(); c.moveTo(-46, 228); c.quadraticCurveTo(0, 214, 46, 228); c.quadraticCurveTo(40, 290, 0, 300); c.quadraticCurveTo(-40, 290, -46, 228); c.fill(); c.fillStyle = alpha(C.chev[1], .18); c.beginPath(); c.ellipse(0, 200, 140, 110, 0, .1, Math.PI - .1); c.fill(); }
  if (C.rides) { trait(c, 2.2, alpha(C.ombre, .9)); c.beginPath(); c.moveTo(-50, 140); c.quadraticCurveTo(-62, 170, -54, 200); c.moveTo(50, 140); c.quadraticCurveTo(62, 170, 54, 200); c.stroke(); }
  c.restore();
  if (P.sueur > 0) {
    c.save(); c.translate(150, -40 + ((P.t * 30) % 60)); c.globalAlpha = clamp(P.sueur);
    c.beginPath(); c.moveTo(0, -30); c.quadraticCurveTo(22, 10, 0, 22); c.quadraticCurveTo(-22, 10, 0, -30);
    c.fillStyle = '#bfe9ff'; c.fill(); trait(c, 3, '#2a6ab0'); c.stroke(); c.restore();
  }
  if (P.larmes > 0) for (const s of [1, -1]) {
    const k = (P.t * .8) % 1;
    c.save(); c.translate(s * 60 + P.tourne * 22, 80 + k * 140); c.globalAlpha = P.larmes * (1 - k);
    c.beginPath(); c.moveTo(0, -18); c.quadraticCurveTo(14, 8, 0, 14); c.quadraticCurveTo(-14, 8, 0, -18); c.fillStyle = '#cdeeff'; c.fill(); trait(c, 2.5, '#3a7ab8'); c.stroke(); c.restore();
  }
  // coiffure de devant
  H_.devant(c, P); c.fillStyle = chev; c.fill();
  c.save(); H_.devant(c, P); c.clip();
  c.fillStyle = chevO; c.beginPath(); c.moveTo(-230, -330); c.lineTo(-60, -330); c.quadraticCurveTo(-130, -120, -230, 100); c.fill();
  if (H_.fines) { // mèches fines
    trait(c, 2.2, alpha(chevO, .6)); c.beginPath();
    for (const x of [-150, -95, -40, 30, 85, 140]) { c.moveTo(x * .9, -140); c.quadraticCurveTo(x * .95, -110, x + (x > 0 ? 12 : -12), -80); }
    c.stroke();
  }
  if (H_.anneau != null) {
    const y0 = H_.anneau; c.save(); c.filter = 'blur(3px)'; c.lineCap = 'round';
    c.lineWidth = 22; c.strokeStyle = alpha(chevL, .45); c.beginPath(); c.moveTo(-150, y0 + 50); c.quadraticCurveTo(0, y0 - 24, 150, y0 + 50); c.stroke(); c.restore();
  }
  if (H_.peigne) { trait(c, 3, chevO); c.beginPath(); for (let x = -140; x <= 140; x += 35) { c.moveTo(x * .55, -170); c.quadraticCurveTo(x * .9, -250, x * 1.05, -300); } c.stroke(); }
  c.restore();
  H_.devant(c, P); trait(c, 5); c.stroke();
  if (H_.meche) { H_.meche(c, P); c.fillStyle = chev; c.fill(); trait(c, 4); c.stroke(); }
  if (C.casquette) {
    c.beginPath(); c.moveTo(-205, -130); c.bezierCurveTo(-215, -330, 215, -330, 205, -130); c.quadraticCurveTo(0, -165, -205, -130); c.closePath();
    c.fillStyle = '#1f2a44'; c.fill(); c.save(); c.clip(); c.fillStyle = '#2e3d63'; c.fillRect(-60, -330, 120, 200); trait(c, 2, 'rgba(255,255,255,.18)'); c.beginPath(); c.moveTo(-60, -330); c.lineTo(-60, -130); c.moveTo(60, -330); c.lineTo(60, -130); c.stroke(); c.restore(); trait(c, 5); c.stroke();
    c.beginPath(); c.ellipse(0, -150, 56, 26, 0, Math.PI, 0); c.fillStyle = C.chev[0]; c.fill(); trait(c, 4); c.stroke();
    c.beginPath(); c.moveTo(-200, -135); c.quadraticCurveTo(0, -172, 200, -135); trait(c, 9, '#f2f2f2'); c.stroke(); trait(c, 3); c.stroke();
  }
  // sourcils par-dessus les cheveux (convention manga : toujours lisibles)
  c.save(); c.translate(P.tourne * 22, F.oy);
  for (const s of [1, -1]) { c.save(); c.translate(s * 72, 30); c.scale(F.oe, F.oe); sourcil(c, P, s); c.restore(); }
  c.restore();
  c.restore();
}

// ---------- corps ----------
function echarpeQueue(c, P) {
  const t = P.t, v = P.vent, pts = [];
  for (let i = 0; i <= 24; i++) {
    const u = i / 24;
    const xv = 120 + u * 760 * (.6 + .4 * Math.min(v, 1)), yv = 360 - u * 260 + Math.sin(t * 9 - u * 7) * 70 * u * v;
    const xp = 80 + u * 40 + Math.sin(t * 1.5 + u * 3) * 6, yp = 360 + u * 520;
    const k = clamp(v); pts.push([lerp(xp, xv, k), lerp(yp, yv, k)]);
  }
  const forme = () => { c.beginPath();
    pts.forEach(([x, y], i) => { const w = 48 * (1 - i / 30); i ? c.lineTo(x - (1 - clamp(v)) * w, y - clamp(v) * w) : c.moveTo(x - w, y - w); });
    for (let i = pts.length - 1; i >= 0; i--) { const [x, y] = pts[i]; const w = 48 * (1 - i / 30); c.lineTo(x + (1 - clamp(v)) * w, y + clamp(v) * w); }
    c.closePath(); };
  forme(); c.fillStyle = '#c8243a'; c.fill();
  c.save(); forme(); c.clip(); trait(c, 3, 'rgba(90,0,20,.35)'); c.beginPath();
  for (let i = 2; i < pts.length; i += 2) { const [x, y] = pts[i]; c.moveTo(x - 50, y - 50 * clamp(v)); c.lineTo(x + 50, y + 50 * clamp(v) + 10 * (1 - clamp(v))); }
  c.stroke(); c.restore();
  // franges au bout
  const [fx, fy] = pts[pts.length - 1]; trait(c, 4, '#c8243a'); c.beginPath(); for (let k = -2; k <= 2; k++) { c.moveTo(fx + k * 8, fy); c.lineTo(fx + k * 8 + 30 * clamp(v), fy + 30 * (1 - clamp(v)) + 10); } c.stroke();
  forme(); trait(c, 5); c.stroke();
}
const TENUES = {
  manteau: { col: '#2b1624', colO: '#180b14', liseret: '#6b3550', echarpe: true, interieur: '#e8e4f0', colHaut: true, boutons: true },
  blouse: { col: '#7fb3d9', colO: '#5a8fbf', liseret: '#b4daf4', interieur: '#7fb3d9', vCol: true, stetho: true, badge: true },
  blouseRose: { col: '#e89ab4', colO: '#c8708e', liseret: '#f8c8d8', interieur: '#e89ab4', vCol: true, badge: true },
  tailleurBlanc: { col: '#f3eff6', colO: '#cbc3d6', liseret: '#ffffff', interieur: '#f08ab4', revers: true, boutons: true },
  hoodieGris: { col: '#5a5f6e', colO: '#3e4250', liseret: '#8a90a2', interieur: '#2a2c34', capuche: true, cordons: true },
  cardigan: { col: '#d9a035', colO: '#b07a20', liseret: '#f0c870', interieur: '#f4eee4', vCol: true, boutons: true },
  jean: { col: '#4a6a9a', colO: '#324c74', liseret: '#8aa8d0', interieur: '#1a1a1a', revers: true, boutons: true },
  teddy: { col: '#8a1c2c', colO: '#5e1020', liseret: '#f2e6d0', interieur: '#f2e6d0', zip: true },
  sweatTeal: { col: '#4ab0a0', colO: '#2e8a7a', liseret: '#a8e8d8', interieur: '#4ab0a0', capuche: true, cordons: true, logo: true },
  hoodieNoir: { col: '#2a2a32', colO: '#16161c', liseret: '#4a4a58', interieur: '#101014', capuche: true, epaules: .95 },
  velours: { col: '#8a6040', colO: '#62422a', liseret: '#b08a60', interieur: '#d8d0c0', revers: true, boutons: true },
  tailleurGris: { col: '#6a6a74', colO: '#4a4a54', liseret: '#9a9aa6', interieur: '#f0f0f4', revers: true, boutons: true },
  sweat: { col: '#ffd23f', colO: '#e0a820', liseret: '#fff0a0', interieur: '#ffd23f', capuche: true, cordons: true, epaules: .82, logo: true },
  hoodie: { col: '#3e9b5a', colO: '#2a6e3e', liseret: '#8fe0aa', interieur: '#2a2a2a', capuche: true, chaine: true, zip: true },
  costumeNoir: { col: '#24242c', colO: '#121218', liseret: '#4a4a5a', interieur: '#2a2a34', revers: true, cravate: '#101014', boutons: true },
  costume: { col: '#4a4e5e', colO: '#303340', liseret: '#8a8fa4', interieur: '#f4f4f8', revers: true, cravate: '#7a1428', boutons: true },
  veste: { col: '#1c1c26', colO: '#0c0c12', liseret: '#5a5a74', interieur: '#5a2a6a', revers: true, cuir: true, zip: true },
  tailleur: { col: '#6a3a8a', colO: '#48245e', liseret: '#a77ac4', interieur: '#f6e6c8', revers: true, boutons: true },
};
function buste(c, P) {
  const C = P.perso, T = TENUES[C.tenue], ep = T.epaules || (C.visage === 'femme' ? .9 : 1);
  const H_ = COIFFURES[C.coiffure];
  c.save(); c.translate(P.tourne * 10, Math.sin(P.t * 2.2) * 3); H_.arriere(c, P); c.fillStyle = C.chev[1]; c.fill(); trait(c, 5); c.stroke(); c.restore();
  P = Object.assign({}, P, { sansArriere: true });
  if (T.echarpe) echarpeQueue(c, P);
  if (T.capuche) { c.beginPath(); c.ellipse(0, 335, 240 * ep, 95, 0, Math.PI, 0); c.fillStyle = T.colO; c.fill(); trait(c, 5); c.stroke(); c.beginPath(); c.ellipse(0, 338, 170 * ep, 55, 0, Math.PI, 0); c.fillStyle = 'rgba(0,0,0,.35)'; c.fill(); }
  // torse + bras : épaules arrondies, pente des trapèzes, séparation des bras
  c.save(); c.scale(ep, 1);
  const corps = () => { c.beginPath(); c.moveTo(-88, 320); c.bezierCurveTo(-200, 336, -300, 360, -350, 420); c.bezierCurveTo(-395, 480, -420, 620, -430, 1100); c.lineTo(430, 1100); c.bezierCurveTo(420, 620, 395, 480, 350, 420); c.bezierCurveTo(300, 360, 200, 336, 88, 320); c.closePath(); };
  corps(); c.fillStyle = T.col; c.fill();
  c.save(); corps(); c.clip();
  c.fillStyle = T.liseret; c.fillRect(-500, 250, 1000, 900);
  c.save(); c.translate(-9, 8); corps(); c.fillStyle = T.col; c.fill(); c.restore();
  c.fillStyle = T.colO; c.beginPath(); c.moveTo(-500, 300); c.lineTo(-210, 300); c.quadraticCurveTo(-270, 620, -150, 1100); c.lineTo(-500, 1100); c.fill();
  if (T.cuir) { trait(c, 6, 'rgba(255,255,255,.14)'); c.beginPath(); c.moveTo(250, 500); c.quadraticCurveTo(300, 650, 290, 800); c.moveTo(-330, 560); c.quadraticCurveTo(-340, 700, -330, 820); c.stroke(); }
  trait(c, 4, alpha(ENCRE, .55)); c.beginPath();
  for (const s of [-1, 1]) { c.moveTo(s * 282, 560); c.bezierCurveTo(s * 298, 700, s * 304, 900, s * 300, 1100); }
  c.stroke();
  trait(c, 3, 'rgba(0,0,0,.3)'); c.beginPath();
  c.moveTo(-280, 600); c.quadraticCurveTo(-220, 640, -170, 720); c.moveTo(280, 612); c.quadraticCurveTo(222, 662, 172, 742);
  c.moveTo(-386, 720); c.quadraticCurveTo(-356, 760, -350, 822); c.moveTo(384, 742); c.quadraticCurveTo(358, 782, 352, 842);
  c.moveTo(-130, 900); c.quadraticCurveTo(-70, 940, -24, 1000); c.moveTo(150, 920); c.quadraticCurveTo(100, 960, 70, 1010);
  c.stroke();
  c.restore();
  corps(); trait(c, 5.5); c.stroke();
  c.restore();
  // cou : tendons, ombre sous le menton
  const cou = () => { c.beginPath(); c.moveTo(-60, 170); c.bezierCurveTo(-58, 250, -70, 320, -84, 356); c.lineTo(84, 356); c.bezierCurveTo(70, 320, 58, 250, 60, 170); c.closePath(); };
  cou(); c.fillStyle = C.peau; c.fill();
  c.save(); cou(); c.clip(); c.fillStyle = C.ombre; c.beginPath(); c.moveTo(-90, 150); c.lineTo(90, 150); c.lineTo(90, 270); c.quadraticCurveTo(0, 318, -90, 250); c.fill();
  trait(c, 2.4, alpha(C.ombre, .95)); c.beginPath(); c.moveTo(-50, 230); c.quadraticCurveTo(-36, 300, -14, 350); c.moveTo(50, 230); c.quadraticCurveTo(36, 300, 14, 350); c.stroke();
  if (C.visage === 'homme' || C.visage === 'mur') { trait(c, 2.4, alpha(ENCRE, .35)); c.beginPath(); c.moveTo(-8, 286); c.quadraticCurveTo(0, 296, 8, 286); c.stroke(); }
  c.restore();
  trait(c, 5); c.beginPath(); c.moveTo(-60, 170); c.bezierCurveTo(-58, 250, -70, 320, -84, 356); c.moveTo(60, 170); c.bezierCurveTo(58, 250, 70, 320, 84, 356); c.stroke();
  // vêtements
  if (T.vCol) {
    c.beginPath(); c.moveTo(-90, 335); c.lineTo(0, 500); c.lineTo(90, 335); c.lineTo(70, 330); c.lineTo(0, 460); c.lineTo(-70, 330); c.closePath(); c.fillStyle = T.colO; c.fill(); trait(c, 4); c.stroke();
    c.beginPath(); c.moveTo(-70, 330); c.lineTo(0, 460); c.lineTo(70, 330); c.fillStyle = C.peau; c.fill(); trait(c, 4); c.stroke();
    trait(c, 2.4, alpha(C.ombre, .95)); c.beginPath(); c.moveTo(-62, 352); c.quadraticCurveTo(-32, 368, -8, 362); c.moveTo(62, 352); c.quadraticCurveTo(32, 368, 8, 362); c.stroke();
  } else { c.beginPath(); c.moveTo(-70, 350); c.lineTo(0, 560); c.lineTo(70, 350); c.closePath(); c.fillStyle = T.interieur; c.fill(); trait(c, 4); c.stroke(); }
  if (T.stetho) { trait(c, 9, '#55606e'); c.beginPath(); c.moveTo(-110, 340); c.bezierCurveTo(-130, 520, -60, 600, -40, 640); c.moveTo(110, 340); c.bezierCurveTo(130, 500, 90, 560, 70, 600); c.stroke(); c.fillStyle = '#c0c8d0'; c.beginPath(); c.arc(70, 610, 22, 0, 7); c.fill(); trait(c, 4); c.stroke(); }
  if (T.badge) {
    c.fillStyle = '#fff'; c.beginPath(); c.roundRect(150, 600, 120, 70, 8); c.fill(); trait(c, 3); c.stroke();
    c.fillStyle = '#9ab'; c.fillRect(160, 610, 30, 40); c.fillStyle = '#556'; c.fillRect(200, 615, 60, 7); c.fillRect(200, 630, 45, 6);
    c.fillStyle = T.colO; c.beginPath(); c.roundRect(-270, 640, 120, 120, 8); c.fill(); trait(c, 3); c.stroke();
    for (const [x, col] of [[-250, '#d02a40'], [-226, '#223'], [-202, '#2a6ee8']]) { c.fillStyle = col; c.fillRect(x, 600, 12, 50); }
  }
  if (T.cravate) {
    c.fillStyle = '#fff'; for (const s of [-1, 1]) { c.beginPath(); c.moveTo(s * 10, 350); c.lineTo(s * 70, 340); c.lineTo(s * 50, 400); c.closePath(); c.fill(); trait(c, 3.5); c.stroke(); }
    c.beginPath(); c.moveTo(-16, 395); c.lineTo(16, 395); c.lineTo(30, 580); c.lineTo(0, 620); c.lineTo(-30, 580); c.closePath(); c.fillStyle = T.cravate; c.fill(); trait(c, 4); c.stroke();
    c.beginPath(); c.moveTo(-24, 356); c.lineTo(24, 356); c.lineTo(16, 398); c.lineTo(-16, 398); c.closePath(); c.fillStyle = T.cravate; c.fill(); trait(c, 4); c.stroke();
    trait(c, 2, 'rgba(255,255,255,.3)'); c.beginPath(); c.moveTo(0, 420); c.lineTo(0, 470); c.stroke();
  }
  if (T.revers) for (const s of [-1, 1]) {
    c.beginPath(); c.moveTo(s * 70, 345); c.lineTo(s * 150, 380); c.lineTo(s * 110, 470); c.lineTo(s * 150, 500); c.lineTo(s * 30, 700); c.closePath();
    c.fillStyle = s < 0 ? T.colO : T.col; c.fill(); trait(c, 4.5); c.stroke();
    c.save(); c.setLineDash([8, 8]); trait(c, 2, alpha(T.liseret, .8)); c.beginPath(); c.moveTo(s * 80, 362); c.lineTo(s * 132, 386); c.lineTo(s * 98, 470); c.stroke(); c.restore();
  }
  if (T.revers && T.cravate) { c.fillStyle = '#e0b43a'; c.beginPath(); c.moveTo(250, 560); c.lineTo(310, 548); c.lineTo(300, 580); c.closePath(); c.fill(); trait(c, 3); c.stroke(); }
  if (T.boutons) for (const y of [780, 920]) { c.fillStyle = alpha(T.liseret, 1); c.beginPath(); c.arc(T.colHaut ? 120 : 40, y, 14, 0, 7); c.fill(); trait(c, 3); c.stroke(); }
  if (T.zip) { trait(c, 5, '#9a9aa8'); c.beginPath(); c.moveTo(T.cuir ? 40 : 0, T.cuir ? 700 : 430); c.lineTo(T.cuir ? 60 : 0, 1100); c.stroke(); trait(c, 2, '#555'); c.beginPath(); for (let y = T.cuir ? 710 : 440; y < 1100; y += 14) { c.moveTo((T.cuir ? 42 : 0) - 6, y); c.lineTo((T.cuir ? 42 : 0) + 6, y); } c.stroke(); }
  if (T.colHaut) for (const s of [-1, 1]) {
    c.beginPath(); c.moveTo(s * 70, 380); c.lineTo(s * 150, 220); c.quadraticCurveTo(s * 215, 330, s * 230, 470); c.lineTo(s * 40, 620); c.closePath();
    c.fillStyle = s < 0 ? T.colO : T.col; c.fill();
    c.save(); c.clip(); c.fillStyle = T.liseret; c.beginPath(); c.moveTo(s * 70, 380); c.lineTo(s * 150, 220); c.lineTo(s * 165, 240); c.lineTo(s * 92, 392); c.fill(); c.restore();
    trait(c, 5); c.stroke();
    c.save(); c.setLineDash([9, 8]); trait(c, 2, alpha(T.liseret, .9)); c.beginPath(); c.moveTo(s * 160, 260); c.quadraticCurveTo(s * 205, 340, s * 212, 460); c.stroke(); c.restore();
  }
  if (T.cordons) { trait(c, 6, '#fff'); c.beginPath(); c.moveTo(-40, 370); c.lineTo(-48, 520); c.moveTo(40, 370); c.lineTo(48, 520); c.stroke(); c.fillStyle = '#bbb'; c.fillRect(-55, 518, 14, 22); c.fillRect(41, 518, 14, 22); }
  if (T.logo) { c.save(); c.translate(-160, 640); c.fillStyle = '#ff5a8a'; c.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 16 : 38; c.lineTo(Math.cos(a) * r, Math.sin(a) * r); } c.closePath(); c.fill(); trait(c, 3); c.stroke(); c.restore(); }
  if (T.chaine) { trait(c, 5, '#e0c050'); c.beginPath(); c.moveTo(-60, 360); c.quadraticCurveTo(0, 470, 60, 360); c.stroke(); c.fillStyle = '#e0c050'; c.beginPath(); c.arc(0, 432, 12, 0, 7); c.fill(); trait(c, 2.5); c.stroke(); }
  if (T.echarpe) {
    const tour = () => { c.beginPath(); c.moveTo(-124, 296); c.quadraticCurveTo(0, 338, 124, 296); c.lineTo(134, 384); c.quadraticCurveTo(0, 426, -134, 384); c.closePath(); };
    tour(); c.fillStyle = '#c8243a'; c.fill(); c.save(); tour(); c.clip(); c.fillStyle = '#8e1528'; c.fillRect(-140, 364, 280, 70);
    trait(c, 3, 'rgba(90,0,20,.4)'); c.beginPath(); for (let x = -120; x <= 120; x += 20) { c.moveTo(x, 300 + Math.abs(x) * -.1); c.lineTo(x * 1.05, 420); } c.stroke(); c.restore();
    tour(); trait(c, 5); c.stroke();
  }
  // respiration + hochement quand il parle
  c.save(); c.translate(P.tourne * 8, Math.sin(P.t * 2.2) * 3 + (P.hoche || 0) * 9); c.rotate(P.parle * .03 * Math.sin(P.t * 9) + (P.penche || 0) + (P.hoche || 0) * .03);
  tete(c, P);
  c.restore();
  if (P.geste) geste(c, P, T);
}

// ---------- gestes : avant-bras + main qui entrent dans le cadre ----------
function main_(c, P, type) {
  const C = P.perso; c.fillStyle = C.peau;
  const contour = () => { trait(c, 5); c.stroke(); };
  if (type === 'paume') { // main ouverte, paume vers le spectateur
    c.beginPath(); c.roundRect(-58, -70, 116, 120, 34); c.fill(); contour();
    const doigts = [[-44, -150, 26, 96], [-14, -170, 27, 112], [17, -164, 27, 106], [46, -138, 24, 84]];
    for (const [x, y, w, h] of doigts) { c.beginPath(); c.roundRect(x - w / 2, y, w, h, 13); c.fill(); contour(); }
    c.beginPath(); c.roundRect(-58, -68, 112, 50, 20); c.fill();
    c.save(); c.translate(-62, -6); c.rotate(-.75); c.beginPath(); c.roundRect(-16, -70, 32, 82, 16); c.fill(); contour(); c.restore();
    c.beginPath(); c.roundRect(-52, -60, 100, 56, 18); c.fill();
    trait(c, 3, alpha(C.ombre, .9)); c.beginPath(); c.moveTo(-34, -20); c.quadraticCurveTo(-4, 6, 34, -6); c.moveTo(-20, -42); c.quadraticCurveTo(10, -38, 40, -50); c.stroke();
  } else { // poing (et index levé)
    if (type === 'index') { c.beginPath(); c.roundRect(-46, -190, 30, 140, 15); c.fill(); contour(); }
    c.beginPath(); c.roundRect(-62, -78, 124, 128, 36); c.fill(); contour();
    trait(c, 4); c.beginPath();
    for (const x of type === 'index' ? [-12, 18, 46] : [-40, -10, 20, 48]) { c.moveTo(x - 14, -74); c.quadraticCurveTo(x, -84, x + 14, -74); }
    c.moveTo(-10, -74); c.lineTo(-10, -50); c.moveTo(20, -74); c.lineTo(20, -50); c.stroke();
    c.save(); c.translate(-50, -16); c.rotate(.9); c.beginPath(); c.roundRect(-16, -48, 34, 74, 16); c.fill(); contour(); c.restore();
    c.fillStyle = alpha(C.ombre, .5); c.beginPath(); c.roundRect(-58, 10, 116, 34, 16); c.fill();
  }
}
function geste(c, P, T) {
  const g = P.geste, k = easeOut(clamp(g.k)); if (k <= 0) return;
  const cote = g.cote || 1, agite = Math.sin(P.t * 6) * 10 * (P.parle || 0);
  const bx = 330 * cote, by = 1200, hx = lerp(bx, 250 * cote, k), hy = lerp(1400, 300, k) + agite;
  c.save();
  // avant-bras (manche)
  c.beginPath(); c.moveTo(bx - 95, by + 60); c.lineTo(hx - 70, hy + 60); c.lineTo(hx + 70, hy + 60); c.lineTo(bx + 95, by + 60); c.closePath();
  c.fillStyle = T.col; c.fill(); trait(c, 6); c.stroke();
  c.save(); c.clip(); c.fillStyle = T.colO; c.globalAlpha = .55; c.fillRect(hx + 20 * cote - 30, hy, 60, 700); c.restore();
  c.beginPath(); c.roundRect(hx - 74, hy + 40, 148, 40, 16); c.fillStyle = T.colO; c.fill(); trait(c, 5); c.stroke();
  c.translate(hx, hy + 30); c.scale(-cote, 1); c.rotate(-.12 * cote + agite * .004);
  c.scale(1.2, 1.2); main_(c, P, g.type);
  c.restore();
}

// silhouette en pied vue de dos (plans larges)
function silhouetteDos(c, t, x, y, s, o = {}) {
  c.save(); c.translate(x, y); c.scale(s, s);
  const v = Math.sin(t * 8) * (o.vent ?? 1), v2 = Math.sin(t * 11 + 1) * (o.vent ?? 1);
  const morceaux = [];
  let cur = null;
  const p = new Proxy({}, { get: (_, k) => k === 'moveTo' ? (a, b) => { cur = new Path2D(); morceaux.push(cur); cur.moveTo(a, b); } : (...a) => cur[k](...a) });
  p.moveTo(-38, 0); p.lineTo(-30, -190); p.lineTo(30, -190); p.lineTo(42, 0); p.lineTo(14, 0); p.lineTo(4, -150); p.lineTo(-10, 0); p.closePath();
  p.moveTo(-70, -430); p.quadraticCurveTo(-95, -300, -85, -170); p.lineTo(-40, -150);
  p.quadraticCurveTo(40, -140 + v * 10, 90 + v * 30, -125 + v2 * 25); p.quadraticCurveTo(100, -260, 72, -430); p.closePath();
  p.moveTo(-36, -470); p.ellipse(0, -505, 44, 55, 0, 0, 7);
  p.moveTo(-50, -500); p.bezierCurveTo(-62, -560, -30, -585, 0, -583); p.bezierCurveTo(40, -585, 64, -560, 52, -500); p.closePath();
  for (let i = 0; i < 6; i++) { const a = -2.7 + i * .5, w = Math.sin(t * 6 + i) * 4 * (o.vent ?? 1); p.moveTo(Math.cos(a) * 44, -520 + Math.sin(a) * 58); p.quadraticCurveTo(Math.cos(a + .2) * 60 + 6 * (o.vent ?? 1), -520 + Math.sin(a + .2) * 72, Math.cos(a + .25) * 66 + 12 * (o.vent ?? 1) + w, -520 + Math.sin(a + .25) * 76 + w); p.lineTo(Math.cos(a + .45) * 44, -520 + Math.sin(a + .45) * 58); }
  p.moveTo(-80, -420); p.quadraticCurveTo(0, -470, 80, -420); p.lineTo(70, -380); p.lineTo(-70, -380); p.closePath();
  const ech = new Path2D(); ech.moveTo(20, -445);
  const vv = o.vent ?? 1;
  for (let i = 0; i <= 12; i++) { const u = i / 12; ech.lineTo(20 + u * 300 * vv + (1 - vv) * 10, -450 - u * 40 * vv + (1 - vv) * u * 250 + Math.sin(t * 9 - u * 6) * 26 * u * vv); }
  for (let i = 12; i >= 0; i--) { const u = i / 12; ech.lineTo(20 + u * 300 * vv + (1 - vv) * 40, -425 - u * 40 * vv + (1 - vv) * u * 250 + Math.sin(t * 9 - u * 6) * 26 * u * vv - u * 8); }
  ech.closePath();
  c.lineJoin = 'round'; c.strokeStyle = o.liseret || '#ffb36b'; c.lineWidth = 9;
  morceaux.forEach(m => c.stroke(m)); c.stroke(ech);
  c.fillStyle = o.couleur || '#0c0712'; morceaux.forEach(m => c.fill(m));
  c.fillStyle = o.echarpe || '#4a0a18'; c.fill(ech);
  c.restore();
}
// tête + épaules en silhouette (public)
function silhouettePublic(c, x, y, s, seed, col, o = {}) {
  const r = rng(seed); c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = col; c.beginPath();
  c.ellipse(0, -150, 52 + r() * 10, 62, 0, 0, 7);
  if (r() > .5) c.ellipse(0, -180, 64, 40, 0, Math.PI, 0); // cheveux
  if (o.casquette) { c.ellipse(0, -190, 60, 30, 0, Math.PI, 0); }
  c.moveTo(-150, 40); c.quadraticCurveTo(-140, -80, -40, -90); c.lineTo(40, -90); c.quadraticCurveTo(140, -80, 150, 40); c.closePath();
  c.fill();
  if (o.pointes) { c.beginPath(); c.ellipse(0, -175, 62, 52, 0, Math.PI, 0); for (let i = 0; i < 6; i++) { const a = -2.8 + i * .5; c.moveTo(Math.cos(a) * 55, -165 + Math.sin(a) * 60); c.quadraticCurveTo(Math.cos(a + .2) * 72, -165 + Math.sin(a + .2) * 76, Math.cos(a + .25) * 80, -165 + Math.sin(a + .25) * 84); c.lineTo(Math.cos(a + .45) * 55, -165 + Math.sin(a + .45) * 60); } c.fill(); }
  if (o.echarpe) { c.fillStyle = o.echarpe; c.beginPath(); c.ellipse(0, -88, 70, 22, 0, 0, 7); c.fill(); }
  c.restore();
}
