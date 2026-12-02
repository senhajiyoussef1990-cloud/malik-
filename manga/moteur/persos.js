// Moteur manga — personnages (tête vue de face, repère : yeux vers y≈30, menton vers y≈260)
'use strict';
const PERSOS = {
  MALIK: { peau: '#ffe3cf', ombre: '#f2b8a2', chev: ['#262d55', '#141836', '#5466ad'], coiffure: 'pointes', iris: ['#0a1f55', '#2a6ee8', '#9fe8ff'], visage: 'homme', tenue: 'manteau' },
  NADIA: { peau: '#f6d2b8', ombre: '#e0a88e', chev: ['#4a2c22', '#2a1610', '#80553f'], coiffure: 'chignon', iris: ['#2e1608', '#86562a', '#e2b276'], visage: 'femme', tenue: 'blouse', cernes: .6 },
  INES: { peau: '#f8d8c0', ombre: '#e6ad94', chev: ['#3e2619', '#22130b', '#74503a'], coiffure: 'couettes', iris: ['#2a1408', '#7e4c22', '#eab878'], visage: 'enfant', tenue: 'sweat' },
  YANIS: { peau: '#c78a5f', ombre: '#a36a45', chev: ['#ff7a2a', '#c24c16', '#ffb878'], coiffure: 'meches', iris: ['#173210', '#3f8a25', '#b2e87a'], visage: 'homme', tenue: 'hoodie', casquette: true },
  VICTOR: { peau: '#f3d6c0', ombre: '#d6a68e', chev: ['#e6e6f0', '#a2a2ba', '#ffffff'], coiffure: 'plaque', iris: ['#4a2e00', '#d4a017', '#fff3a8'], visage: 'mur', tenue: 'costume', lunettes: true },
  LEA: { peau: '#f4dccb', ombre: '#d8ae98', chev: ['#15141f', '#07070d', '#3b3a5a'], coiffure: 'longs', iris: ['#2a0a3a', '#8a3ad0', '#e0b0ff'], visage: 'femme', tenue: 'veste', boucle: true },
  DURAND: { peau: '#f5d3bc', ombre: '#dca690', chev: ['#9a3b2a', '#62211a', '#d0705a'], coiffure: 'carre', iris: ['#1a2a10', '#4f7a2a', '#b8d888'], visage: 'femme', tenue: 'tailleur' },
};
const FORMES = {
  homme: { w: 158, jx: 122, jy: 120, cy: 268, oe: 1, oy: 0 },
  femme: { w: 150, jx: 110, jy: 122, cy: 250, oe: 1.07, oy: 4 },
  enfant: { w: 160, jx: 132, jy: 138, cy: 232, oe: 1.16, oy: 16 },
  mur: { w: 156, jx: 128, jy: 150, cy: 272, oe: .92, oy: -2 },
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
  return Object.assign({ perso: PERSOS[nom], nom, t, vent: 0, ouvert: 1, regard: [0, 0], colere: 0, triste: 0, asym: 0, pupille: 0, bouche: 'neutre', parle: 0, sueur: 0, larmes: 0, rougeur: 0, ombreYeux: 0, lueur: 0, rieurs: 0, reflet: 0, lumiere: 0, lumiereCol: '255,150,80', tourne: 0, cligne: true }, EXPRESSIONS[expr] || {}, o);
}
function clignement(t, seed) { const p = 3.1 + (seed % 7) * .23, k = ((t + seed * .37) % p) / p; return k > .965 ? 0.05 : 1; }

// ---------- visage ----------
function cheminVisage(c, F, dx = 0) {
  const { w, jx, jy, cy } = F;
  c.beginPath();
  c.moveTo(-w + dx, -110);
  c.bezierCurveTo(-w - 8 + dx, -10, -w + 3 + dx, jy - 70, -jx + dx, jy);
  c.quadraticCurveTo(-jx * .5 + dx, cy - 45, dx, cy);
  c.quadraticCurveTo(jx * .5 + dx, cy - 45, jx + dx, jy);
  c.bezierCurveTo(w - 3 + dx, jy - 70, w + 8 + dx, -10, w + dx, -110);
  c.bezierCurveTo(w - 8 + dx, -250, -w + 8 + dx, -250, -w + dx, -110);
  c.closePath();
}

function oeil(c, P, cote, F) {
  const C = P.perso;
  c.save(); c.scale(cote, 1);
  const en = P.colere * (P.asym && cote < 0 ? -.6 : 1), tr = P.triste;
  let o = P.ouvert * (P.cligne ? clignement(P.t, C.iris[1].charCodeAt(2)) : 1);
  if (P.rieurs) {
    trait(c, 9); c.beginPath(); c.moveTo(-46, 10); c.quadraticCurveTo(5, -40, 56, 4); c.stroke();
  } else if (o < 0.1) {
    trait(c, 8); c.beginPath(); c.moveTo(-50, 4); c.quadraticCurveTo(5, 26, 58, -6); c.stroke();
    trait(c, 5); c.beginPath(); c.moveTo(52, -2); c.lineTo(70, -12); c.stroke();
  } else {
    const hl = (C.visage === 'mur' ? .78 : 1);
    const haut = y => -8 + (y + 8) * o * hl;
    c.save();
    c.translate(0, -8); c.scale(1, o * hl); c.translate(0, 8);
    c.beginPath();
    c.moveTo(-50, 2);
    c.bezierCurveTo(-34, -48 + en * 16 - tr * 6, 30, -60 + en * 18 + tr * 8, 58, -30 + en * 8 + tr * 10);
    c.quadraticCurveTo(54, 28, 12, 42); c.quadraticCurveTo(-30, 40, -50, 2); c.closePath();
    c.fillStyle = '#fbfbff'; c.fill();
    c.save(); c.clip();
    const lx = P.regard[0] * 16 * cote, ly = P.regard[1] * 12;
    const pr = 1 - P.pupille * .42;
    const g = c.createLinearGradient(0, -40, 0, 44);
    g.addColorStop(0, C.iris[0]); g.addColorStop(.45, C.iris[1]); g.addColorStop(1, C.iris[2]);
    c.fillStyle = g; c.beginPath(); c.ellipse(lx, 4 + ly, 31 * pr + 4, 42 * pr + 2, 0, 0, 7); c.fill();
    trait(c, 3, C.iris[0]); c.stroke();
    c.fillStyle = 'rgba(255,255,255,.3)'; c.beginPath(); c.ellipse(lx, 22 + ly, 20 * pr, 14 * pr, 0, 0, Math.PI); c.fill();
    c.fillStyle = '#05050f'; c.beginPath(); c.ellipse(lx, 4 + ly, 13 * pr, 19 * pr, 0, 0, 7); c.fill();
    c.fillStyle = 'rgba(60,60,140,.32)';
    c.beginPath(); c.moveTo(-60, -70); c.lineTo(70, -70); c.lineTo(70, -24 + en * 8); c.quadraticCurveTo(5, -36 + en * 14, -60, -6); c.fill();
    c.fillStyle = '#fff';
    if (P.pupille < .8) { c.beginPath(); c.ellipse(lx - 11 * cote, -14 + ly, 10, 13, -.3, 0, 7); c.fill(); }
    c.beginPath(); c.ellipse(lx + 12 * cote, 18 + ly, 4.5, 5, 0, 0, 7); c.fill();
    if (P.larmes) { c.fillStyle = 'rgba(200,235,255,.55)'; c.fillRect(-60, 20, 130, 30); }
    c.restore(); c.restore();
    // cils
    c.fillStyle = ENCRE; c.beginPath();
    c.moveTo(-54, haut(6));
    c.bezierCurveTo(-36, haut(-52 + en * 16 - tr * 6), 30, haut(-66 + en * 18 + tr * 8), 60, haut(-34 + en * 8 + tr * 10));
    c.lineTo(76, haut(-44 + en * 6 + tr * 8)); c.lineTo(62, haut(-18));
    c.bezierCurveTo(32, haut(-50 + en * 18), -30, haut(-42 + en * 16), -50, haut(2));
    c.closePath(); c.fill();
    if (C.visage === 'femme' || C.visage === 'enfant') { c.beginPath(); c.moveTo(58, haut(-36)); c.lineTo(80, haut(-30)); c.lineTo(62, haut(-26)); c.fill(); }
    trait(c, 3.5); c.beginPath(); c.moveTo(16, haut(42)); c.quadraticCurveTo(46, haut(32), 55, haut(8)); c.stroke();
    if (C.cernes) { trait(c, 2.5, 'rgba(120,60,80,.5)'); c.beginPath(); c.moveTo(-30, 56); c.quadraticCurveTo(10, 66, 44, 50); c.stroke(); }
  }
  // sourcil
  const sy = -66 - tr * 14;
  c.fillStyle = C.chev[1];
  c.beginPath();
  c.moveTo(-42, sy + en * 22 - tr * 10); c.quadraticCurveTo(10, sy - 26 + en * 8, 66, sy - 20 - en * 4 + tr * 18);
  c.quadraticCurveTo(12, sy - 14 + en * 10, -40, sy + 10 + en * 24 - tr * 10); c.closePath(); c.fill();
  c.restore();
}

function bouche(c, P) {
  const b = P.bouche, k = P.parle;
  const ouvert = (larg, haut, sourire = 0) => {
    const ch = () => { c.beginPath(); c.moveTo(-larg, 180 - sourire * 8); c.quadraticCurveTo(0, 172 + sourire * 6, larg, 180 - sourire * 8);
      c.quadraticCurveTo(larg * .7, 180 + haut, 0, 182 + haut); c.quadraticCurveTo(-larg * .7, 180 + haut, -larg, 180 - sourire * 8); c.closePath(); };
    ch(); c.fillStyle = '#4c0b1c'; c.fill();
    c.save(); c.clip(); c.fillStyle = '#fff'; c.fillRect(-90, 150, 180, 8 + haut * .22);
    c.fillStyle = '#d24d6b'; c.beginPath(); c.ellipse(0, 184 + haut, larg * .6, haut * .45 + 4, 0, 0, 7); c.fill(); c.restore();
    ch(); trait(c, 4.5); c.stroke();
  };
  if (b === 'cri') return ouvert(54, 60);
  if (b === 'choc') return ouvert(22 + k * 8, 34 + k * 16);
  if (b === 'grandSourire') return ouvert(48, 22 + k * 26, 1.4);
  if (b === 'ouverte') return ouvert(26, 22 + k * 20);
  if (k > .08) {
    const s = b === 'sourire' || b === 'rictus' ? .8 : b === 'triste' || b === 'inquiet' ? -.6 : 0;
    return ouvert(26 + k * 10, 6 + k * 34, s);
  }
  trait(c, 5); c.beginPath();
  if (b === 'sourire') { c.moveTo(-40, 178); c.quadraticCurveTo(0, 200, 40, 178); }
  else if (b === 'rictus') { c.moveTo(-36, 190); c.quadraticCurveTo(10, 194, 44, 174); c.moveTo(44, 174); c.lineTo(50, 168); }
  else if (b === 'triste' || b === 'inquiet') { c.moveTo(-32, 196); c.quadraticCurveTo(0, 182, 32, 196); }
  else if (b === 'moue') { c.moveTo(-30, 192); c.quadraticCurveTo(10, 186, 36, 182); }
  else { c.moveTo(-34, 188); c.quadraticCurveTo(0, 182, 32, 187); }
  c.stroke();
}

// ---------- coiffures : chaque style fournit arriere(c,P) et devant(c,P,dy) (chemins) ----------
const COIFFURES = {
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
    anneau: -200,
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
    rubans: true, anneau: -200,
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
    anneau: -210,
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
  H_.arriere(c, P); c.fillStyle = chevO; c.fill(); trait(c, 5); c.stroke();
  if (H_.rubans) for (const k of [-1, 1]) { c.save(); c.translate(k * 196, -118); c.fillStyle = '#ff5a8a'; c.beginPath(); c.ellipse(-k * 22, 0, 28, 16, k * .5, 0, 7); c.ellipse(k * 22, 0, 28, 16, -k * .5, 0, 7); c.fill(); trait(c, 4); c.stroke(); c.restore(); }
  // oreilles
  for (const s of [-1, 1]) {
    const x = s * (F.w - 6);
    c.beginPath(); c.moveTo(x, -20); c.quadraticCurveTo(x + s * 48, -30, x + s * 36, 40); c.quadraticCurveTo(x + s * 26, 90, x - s * 12, 88);
    c.fillStyle = C.peau; c.fill(); trait(c, 4); c.stroke();
  }
  if (C.boucle) { c.fillStyle = '#d02a40'; c.beginPath(); c.arc(-F.w - 8, 104, 11, 0, 7); c.fill(); trait(c, 3); c.stroke(); trait(c, 3, '#d02a40'); c.beginPath(); c.moveTo(-F.w - 8, 92); c.lineTo(-F.w - 8, 80); c.stroke(); }
  cheminVisage(c, F); c.fillStyle = C.peau; c.fill();
  c.save(); cheminVisage(c, F); c.clip();
  if (P.lumiere > 0) { c.fillStyle = `rgba(${P.lumiereCol},${P.lumiere})`; c.fillRect(-300, -300, 600, 600); cheminVisage(c, F, -16); c.fillStyle = C.peau; c.fill(); }
  H_.devant(c, P, 26); c.fillStyle = C.ombre; c.fill();
  c.beginPath(); c.moveTo(-200, -100); c.lineTo(-120, -100); c.bezierCurveTo(-140, 40, -110, 150, -10, 290); c.lineTo(-200, 290); c.fillStyle = C.ombre + '88'; c.fill();
  if (P.rougeur || C.visage === 'enfant') {
    c.fillStyle = `rgba(255,110,130,${.2 + .2 * P.rougeur})`;
    c.beginPath(); c.ellipse(-98, 112, 42, 18, 0, 0, 7); c.ellipse(98, 112, 42, 18, 0, 0, 7); c.fill();
    trait(c, 2.5, 'rgba(220,80,90,.55)'); c.beginPath(); for (const s of [-1, 1]) for (let k = 0; k < 3; k++) { c.moveTo(s * 80 + k * 14 - 6, 102); c.lineTo(s * 80 + k * 14 - 14, 120); } c.stroke();
  }
  c.restore();
  cheminVisage(c, F); trait(c, 5); c.stroke();
  // traits du visage (décalés quand la tête tourne)
  c.save(); c.translate(P.tourne * 22, F.oy);
  trait(c, 3.5); c.beginPath(); c.moveTo(10, 100); c.lineTo(2, 128); c.lineTo(14, 130); c.stroke();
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
  if (H_.anneau != null) {
    const y0 = H_.anneau; c.fillStyle = chevL; c.beginPath();
    for (let i = 0; i <= 12; i++) { const x = -170 + i * 30; c.lineTo(x, y0 + Math.abs(x) * .25 + (i % 2) * 16); }
    for (let i = 12; i >= 0; i--) { const x = -170 + i * 30; c.lineTo(x, y0 + 20 + Math.abs(x) * .25 + (i % 2 ? 34 : 12)); }
    c.fill();
  }
  if (H_.peigne) { trait(c, 3, chevO); c.beginPath(); for (let x = -140; x <= 140; x += 35) { c.moveTo(x * .55, -170); c.quadraticCurveTo(x * .9, -250, x * 1.05, -300); } c.stroke(); }
  c.restore();
  H_.devant(c, P); trait(c, 5); c.stroke();
  if (H_.meche) { H_.meche(c, P); c.fillStyle = chev; c.fill(); trait(c, 4); c.stroke(); }
  if (C.casquette) {
    c.beginPath(); c.moveTo(-205, -130); c.bezierCurveTo(-215, -330, 215, -330, 205, -130); c.quadraticCurveTo(0, -165, -205, -130); c.closePath();
    c.fillStyle = '#1f2a44'; c.fill(); c.save(); c.clip(); c.fillStyle = '#2e3d63'; c.fillRect(-60, -330, 120, 200); c.restore(); trait(c, 5); c.stroke();
    c.beginPath(); c.ellipse(0, -150, 56, 26, 0, Math.PI, 0); c.fillStyle = C.chev[0]; c.fill(); trait(c, 4); c.stroke();
    c.beginPath(); c.moveTo(-200, -135); c.quadraticCurveTo(0, -172, 200, -135); trait(c, 9, '#f2f2f2'); c.stroke(); trait(c, 3); c.stroke();
  }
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
  c.beginPath();
  pts.forEach(([x, y], i) => { const w = 48 * (1 - i / 30); i ? c.lineTo(x - (1 - clamp(v)) * w, y - clamp(v) * w) : c.moveTo(x - w, y - w); });
  for (let i = pts.length - 1; i >= 0; i--) { const [x, y] = pts[i]; const w = 48 * (1 - i / 30); c.lineTo(x + (1 - clamp(v)) * w, y + clamp(v) * w); }
  c.closePath(); c.fillStyle = '#d02a40'; c.fill(); trait(c, 5); c.stroke();
}
const TENUES = {
  manteau: { col: '#2b1624', colO: '#180b14', liseret: '#6b3550', echarpe: true, interieur: '#e8e4f0', colHaut: true },
  blouse: { col: '#7fb3d9', colO: '#5a8fbf', liseret: '#a8d0ee', interieur: '#7fb3d9', vCol: true, stetho: true },
  sweat: { col: '#ffd23f', colO: '#e0a820', liseret: '#fff0a0', interieur: '#ffd23f', capuche: true, cordons: true, epaules: .82 },
  hoodie: { col: '#3e9b5a', colO: '#2a6e3e', liseret: '#7fd09a', interieur: '#2a2a2a', capuche: true, chaine: true },
  costume: { col: '#4a4e5e', colO: '#303340', liseret: '#7a7f94', interieur: '#f4f4f8', revers: true, cravate: '#7a1428' },
  veste: { col: '#1c1c26', colO: '#0c0c12', liseret: '#4a4a60', interieur: '#5a2a6a', revers: true },
  tailleur: { col: '#6a3a8a', colO: '#48245e', liseret: '#9a6ab8', interieur: '#f6e6c8', revers: true },
};
function buste(c, P) {
  const C = P.perso, T = TENUES[C.tenue], ep = T.epaules || (C.visage === 'femme' ? .9 : 1);
  if (T.echarpe) echarpeQueue(c, P);
  if (T.capuche) { c.beginPath(); c.ellipse(0, 330, 230 * ep, 90, 0, Math.PI, 0); c.fillStyle = T.colO; c.fill(); trait(c, 5); c.stroke(); }
  c.save(); c.scale(ep, 1);
  c.beginPath(); c.moveTo(-95, 320); c.bezierCurveTo(-300, 360, -420, 420, -460, 1100); c.lineTo(460, 1100); c.bezierCurveTo(420, 420, 300, 360, 95, 320); c.closePath();
  c.fillStyle = T.col; c.fill();
  c.save(); c.clip(); c.fillStyle = T.colO; c.beginPath(); c.moveTo(-500, 300); c.lineTo(-200, 300); c.quadraticCurveTo(-260, 600, -120, 1100); c.lineTo(-500, 1100); c.fill();
  c.strokeStyle = T.liseret; c.lineWidth = 6; c.beginPath(); c.moveTo(250, 420); c.quadraticCurveTo(330, 600, 320, 1100); c.stroke(); c.restore();
  trait(c, 5); c.stroke();
  c.restore();
  // cou
  c.beginPath(); c.moveTo(-62, 170); c.lineTo(-66, 360); c.lineTo(66, 360); c.lineTo(62, 170); c.closePath(); c.fillStyle = C.peau; c.fill();
  c.save(); c.clip(); c.fillStyle = C.ombre; c.beginPath(); c.moveTo(-80, 150); c.lineTo(80, 150); c.lineTo(80, 270); c.quadraticCurveTo(0, 310, -80, 250); c.fill(); c.restore();
  trait(c, 5); c.stroke();
  if (T.vCol) { c.beginPath(); c.moveTo(-90, 335); c.lineTo(0, 500); c.lineTo(90, 335); c.lineTo(70, 330); c.lineTo(0, 460); c.lineTo(-70, 330); c.closePath(); c.fillStyle = T.colO; c.fill(); trait(c, 4); c.stroke(); c.beginPath(); c.moveTo(-70, 330); c.lineTo(0, 460); c.lineTo(70, 330); c.fillStyle = C.peau; c.fill(); trait(c, 4); c.stroke(); }
  else { c.beginPath(); c.moveTo(-70, 350); c.lineTo(0, 560); c.lineTo(70, 350); c.closePath(); c.fillStyle = T.interieur; c.fill(); trait(c, 4); c.stroke(); }
  if (T.stetho) { trait(c, 9, '#55606e'); c.beginPath(); c.moveTo(-110, 340); c.bezierCurveTo(-130, 520, -60, 600, -40, 640); c.moveTo(110, 340); c.bezierCurveTo(130, 500, 90, 560, 70, 600); c.stroke(); c.fillStyle = '#c0c8d0'; c.beginPath(); c.arc(70, 610, 22, 0, 7); c.fill(); trait(c, 4); c.stroke();
    c.fillStyle = '#fff'; c.fillRect(150, 620, 90, 14); trait(c, 3); c.strokeRect(150, 620, 90, 14); }
  if (T.cravate) { c.beginPath(); c.moveTo(-18, 370); c.lineTo(18, 370); c.lineTo(30, 560); c.lineTo(0, 600); c.lineTo(-30, 560); c.closePath(); c.fillStyle = T.cravate; c.fill(); trait(c, 4); c.stroke(); }
  if (T.revers) for (const s of [-1, 1]) { c.beginPath(); c.moveTo(s * 70, 345); c.lineTo(s * 150, 380); c.lineTo(s * 110, 470); c.lineTo(s * 150, 500); c.lineTo(s * 30, 700); c.closePath(); c.fillStyle = s < 0 ? T.colO : T.col; c.fill(); trait(c, 4.5); c.stroke(); }
  if (T.revers && T.cravate) { c.fillStyle = '#e0b43a'; c.beginPath(); c.moveTo(250, 560); c.lineTo(310, 548); c.lineTo(300, 580); c.closePath(); c.fill(); trait(c, 3); c.stroke(); }
  if (T.colHaut) for (const s of [-1, 1]) { c.beginPath(); c.moveTo(s * 70, 380); c.lineTo(s * 150, 220); c.quadraticCurveTo(s * 215, 330, s * 230, 470); c.lineTo(s * 40, 620); c.closePath(); c.fillStyle = s < 0 ? T.colO : T.col; c.fill(); trait(c, 5); c.stroke(); }
  if (T.cordons) { trait(c, 6, '#fff'); c.beginPath(); c.moveTo(-40, 370); c.lineTo(-48, 520); c.moveTo(40, 370); c.lineTo(48, 520); c.stroke(); }
  if (T.chaine) { trait(c, 5, '#e0c050'); c.beginPath(); c.moveTo(-60, 360); c.quadraticCurveTo(0, 470, 60, 360); c.stroke(); }
  if (T.echarpe) { c.beginPath(); c.moveTo(-120, 300); c.quadraticCurveTo(0, 340, 120, 300); c.lineTo(130, 380); c.quadraticCurveTo(0, 420, -130, 380); c.closePath(); c.fillStyle = '#d02a40'; c.fill(); c.save(); c.clip(); c.fillStyle = '#8e1528'; c.fillRect(-140, 360, 280, 60); c.restore(); trait(c, 5); c.stroke(); }
  // respiration + hochement quand il parle
  c.save(); c.translate(0, Math.sin(P.t * 2.2) * 3); c.rotate(P.parle * .025 * Math.sin(P.t * 9) + (P.penche || 0));
  tete(c, P);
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
  for (let i = 0; i < 7; i++) { const a = -2.6 + i * .42, w = Math.sin(t * 7 + i) * 6; p.moveTo(Math.cos(a) * 38, -515 + Math.sin(a) * 45); p.lineTo(Math.cos(a + .2) * 80 + 25 * (o.vent ?? 1) + w, -515 + Math.sin(a + .2) * 80 + w); p.lineTo(Math.cos(a + .4) * 38, -515 + Math.sin(a + .4) * 45); }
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
  if (o.pointes) { c.beginPath(); for (let i = 0; i < 7; i++) { const a = -2.8 + i * .45; c.moveTo(Math.cos(a) * 50, -160 + Math.sin(a) * 55); c.lineTo(Math.cos(a + .22) * 100, -160 + Math.sin(a + .22) * 100); c.lineTo(Math.cos(a + .44) * 50, -160 + Math.sin(a + .44) * 55); } c.fill(); }
  if (o.echarpe) { c.fillStyle = o.echarpe; c.beginPath(); c.ellipse(0, -88, 70, 22, 0, 0, 7); c.fill(); }
  c.restore();
}
