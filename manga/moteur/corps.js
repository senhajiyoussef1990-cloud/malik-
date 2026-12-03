// Moteur manga — personnages EN PIED : squelette 2D articulé, poses, marche / course, gestes.
// Repère : (x, y) = point entre les pieds, au sol. Les angles des membres sont en radians,
// 0 = vers le bas, + = vers la droite de l'écran (direction (sin a, cos a)).
'use strict';

const GABARITS = {
  homme: { jambe: 430, cuisse: .5, tronc: 270, epaule: 96, hanche: 54, bras: 148, avb: 134, tete: .345, rB: 25, rJ: 34, main: 21 },
  mur: { jambe: 430, cuisse: .5, tronc: 270, epaule: 98, hanche: 58, bras: 148, avb: 134, tete: .345, rB: 25, rJ: 34, main: 21 },
  femme: { jambe: 410, cuisse: .5, tronc: 248, epaule: 80, hanche: 58, bras: 138, avb: 124, tete: .345, rB: 21, rJ: 30, main: 19 },
  enfant: { jambe: 295, cuisse: .5, tronc: 195, epaule: 64, hanche: 46, bras: 106, avb: 96, tete: .35, rB: 18, rJ: 25, main: 17 },
};
const BAS = {
  RAYAN: { pant: '#1c1d2a', chaus: '#ecebf2', semelle: '#9a96ae' },
  NADIA: { pant: '#5f93bd', chaus: '#f4f4f4', semelle: '#b8c4cc' },
  INES: { pant: '#3d5c9c', chaus: '#ff6a8a', semelle: '#fff' },
  YANIS: { pant: '#2b2b33', chaus: '#f2f2f2', semelle: '#e04a3a' },
  VICTOR: { pant: '#424654', chaus: '#16101a', semelle: '#000' },
  LEA: { pant: '#121219', chaus: '#24101a', semelle: '#000', bottes: true },
  DURAND: { pant: '#3a2a40', chaus: '#1a1014', semelle: '#000', jupe: true },
};
// longueur des vestes sous la ligne des hanches
const PANS = { manteau: 250, blouse: 40, sweat: 30, hoodie: 36, costume: 70, veste: 16, tailleur: 50 };

// ---------- poses ----------
// bd / bg : bras droit / gauche de l'écran [épaule, coude, raccourci du bras]
// jd / jg : jambes [hanche, genou, raccourci cuisse, raccourci tibia]
function poseRepos() {
  return { bd: [.14, .08, 1], bg: [-.14, -.08, 1], jd: [.05, 0, 1, 1], jg: [-.05, 0, 1, 1], md: 'ouverte', mg: 'ouverte',
    penche: 0, tete: 0, baisse: 0, dx: 0, dy: 0, largeur: 1 };
}
const POSES = {
  repos: () => poseRepos(),
  mainsPoches: () => ({ ...poseRepos(), bd: [.32, -.55, 1], bg: [-.32, .55, 1], md: 'cachee', mg: 'cachee' }),
  brasCroises: () => ({ ...poseRepos(), bd: [.38, -2.05, .9], bg: [-.38, 2.05, .9], md: 'cachee', mg: 'cachee' }),
  mainsHanches: () => ({ ...poseRepos(), bd: [.75, -1.85, 1], bg: [-.75, 1.85, 1], md: 'poing', mg: 'poing', jd: [.12, 0, 1, 1], jg: [-.12, 0, 1, 1] }),
  brasOuverts: () => ({ ...poseRepos(), bd: [1.25, .35, 1], bg: [-1.25, -.35, 1], jd: [.1, 0, 1, 1], jg: [-.1, 0, 1, 1] }),
  presente: () => ({ ...poseRepos(), bd: [1.0, .9, 1], bg: [-.2, -.1, 1], tete: -.04 }), // main tendue vers le public
  pointe: () => ({ ...poseRepos(), bd: [1.55, .05, 1], md: 'index', penche: .03 }),
  indexLeve: () => ({ ...poseRepos(), bd: [.42, 2.55, .85], md: 'index', tete: .03 }),
  poingLeve: () => ({ ...poseRepos(), bd: [.45, 2.6, .8], md: 'poing', bg: [-.18, -.25, 1], mg: 'poing', jd: [.14, 0, 1, 1], jg: [-.14, 0, 1, 1] }),
  poingsSerres: () => ({ ...poseRepos(), bd: [.1, .02, 1], bg: [-.1, -.02, 1], md: 'poing', mg: 'poing', penche: 0, tete: .1 }),
  brasLeves: () => ({ ...poseRepos(), bd: [2.55, .25, 1], bg: [-2.55, -.25, 1], md: 'poing', mg: 'poing' }),
  mainsBouche: () => ({ ...poseRepos(), bd: [.52, -2.88, .47], bg: [-.52, 2.88, .47], md: 'ouverte', mg: 'ouverte', tete: -.05 }),
  telephone: () => ({ ...poseRepos(), bd: [1.0, -3.59, .43], md: 'telephone', tete: .08 }),
  regardeTel: () => ({ ...poseRepos(), bd: [.35, -1.95, .7], bg: [-.35, 1.95, .7], md: 'telephone', mg: 'cachee', tete: .12 }),
  teteBasse: () => ({ ...poseRepos(), bd: [.08, .02, 1], bg: [-.08, -.02, 1], tete: .2, penche: 0, dy: 6 }),
  genoux: () => ({ ...poseRepos(), bd: [.1, .1, 1], bg: [-.1, -.1, 1], jd: [.28, -.1, 1, .25], jg: [-.28, .1, 1, .25], baisse: .5, tete: .25, md: 'ouverte', mg: 'ouverte' }),
  assis: () => ({ ...poseRepos(), bd: [.3, -.9, .9], bg: [-.3, .9, .9], jd: [.2, -.12, .32, 1], jg: [-.2, .12, .32, 1], baisse: .44 }),
  applaudit: t => { const e = Math.abs(Math.sin(t * 9)); return { ...poseRepos(), bd: [.35 + e * .12, -2.0 - e * .25, .7], bg: [-.35 - e * .12, 2.0 + e * .25, .7] }; },
  saute: t => { const k = Math.abs(Math.sin(t * 5.5)); return { ...poseRepos(), bd: [2.4, .3, 1], bg: [-2.4, -.3, 1], md: 'poing', mg: 'poing', jd: [.2, -.6 * k, 1, 1], jg: [-.2, .6 * k, 1, 1], dy: -k * 90 }; },
  sursaut: () => ({ ...poseRepos(), bd: [.9, .9, 1], bg: [-.9, -.9, 1], penche: -.06, dy: -10 }),
  recule: () => ({ ...poseRepos(), bd: [.6, -1.9, .6], bg: [-.6, 1.9, .6], penche: -.08, jd: [.22, 0, 1, 1], jg: [-.05, 0, 1, 1] }),
  signe: t => ({ ...poseRepos(), bd: [.25, -1.55 + Math.sin(t * 14) * .12, .7], md: 'stylo', penche: .1, tete: .18 }),
};
// cycles de déplacement
function poseMarche(phase, sens, course) {
  const A = course ? .72 : .42, s = Math.sin(phase), co = Math.cos(phase);
  const genD = (course ? 1.4 : .75) * Math.max(0, co), genG = (course ? 1.4 : .75) * Math.max(0, -co);
  const bras = course ? .65 : .32;
  return { ...poseRepos(),
    jd: [sens * A * s, -sens * genD, 1, 1], jg: [-sens * A * s, -sens * genG, 1, 1],
    bd: [.12 - sens * bras * s, course ? sens * 1.5 : sens * .22, 1], bg: [-.12 + sens * bras * s, course ? sens * 1.5 : sens * .22, 1],
    md: course ? 'poing' : 'ouverte', mg: course ? 'poing' : 'ouverte',
    penche: sens * (course ? .16 : .04), dy: -(course ? 26 : 11) * Math.abs(co), largeur: .86 };
}
function melangePose(a, b, k) {
  if (k <= 0) return a; if (k >= 1) return b;
  const r = {};
  for (const n in b) {
    const va = a[n], vb = b[n];
    if (Array.isArray(vb)) r[n] = vb.map((v, i) => lerp(va[i] ?? v, v, k));
    else if (typeof vb === 'number') r[n] = lerp(va ?? vb, vb, k);
    else r[n] = k < .5 ? va : vb;
  }
  return r;
}

// ---------- dessin ----------
const dirA = a => [Math.sin(a), Math.cos(a)];
function capsule(c, A, B, ra, rb) {
  const dx = B[0] - A[0], dy = B[1] - A[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L, ang = Math.atan2(dy, dx);
  c.beginPath();
  c.moveTo(A[0] + nx * ra, A[1] + ny * ra); c.lineTo(B[0] + nx * rb, B[1] + ny * rb);
  c.arc(B[0], B[1], rb, ang + Math.PI / 2, ang - Math.PI / 2, true);
  c.lineTo(A[0] - nx * ra, A[1] - ny * ra);
  c.arc(A[0], A[1], ra, ang - Math.PI / 2, ang + Math.PI / 2, true);
  c.closePath();
}
// un membre en deux segments, ombré à gauche (lumière venant de la droite)
function membre(c, A, B, C2, r0, r1, r2, col, colO, col2) {
  for (const [P0, P1, ra, rb, cc] of [[A, B, r0, r1, col], [B, C2, r1, r2, col2 || col]]) {
    capsule(c, P0, P1, ra, rb); c.fillStyle = colO; c.fill();
    c.save(); capsule(c, P0, P1, ra, rb); c.clip(); c.translate(ra * .42, -2); capsule(c, P0, P1, ra, rb); c.fillStyle = cc; c.fill(); c.restore();
    capsule(c, P0, P1, ra, rb); trait(c, 4); c.stroke();
  }
  // efface la couture au coude / genou
  c.fillStyle = col2 || col; c.beginPath(); c.arc(B[0] + r1 * .2, B[1], r1 - 3, 0, 7); c.fill();
}
function mainDessin(c, P, W_, dirAvb, type, r) {
  if (type === 'cachee') return;
  const C = P.perso, ang = Math.atan2(dirAvb[1], dirAvb[0]) - Math.PI / 2;
  c.save(); c.translate(W_[0], W_[1]); c.rotate(ang);
  c.fillStyle = C.peau;
  const enc = () => { trait(c, 3.5); c.stroke(); };
  if (type === 'poing') { c.beginPath(); c.ellipse(0, r * .7, r * 1.05, r * 1.0, 0, 0, 7); c.fill(); enc(); trait(c, 2.5); c.beginPath(); c.moveTo(-r * .5, r * 1.2); c.lineTo(-r * .5, r * .8); c.moveTo(r * .1, r * 1.3); c.lineTo(r * .1, r * .9); c.stroke(); }
  else if (type === 'index') { capsule(c, [r * .3, r * .9], [r * .3, r * 2.6], r * .32, r * .28); c.fill(); enc(); c.beginPath(); c.ellipse(0, r * .7, r, r * .95, 0, 0, 7); c.fill(); enc(); }
  else if (type === 'telephone' || type === 'stylo') {
    if (type === 'telephone') { c.save(); c.rotate(.15); c.fillStyle = '#16161e'; c.beginPath(); c.roundRect(-r * .8, r * .2, r * 1.6, r * 3, r * .3); c.fill(); trait(c, 3); c.stroke(); c.fillStyle = '#7fd0ff'; c.fillRect(-r * .6, r * .45, r * 1.2, r * 2.5); c.restore(); }
    else { trait(c, 5, '#1a1a1a'); c.beginPath(); c.moveTo(0, r * .4); c.lineTo(r * .3, r * 2.6); c.stroke(); }
    c.fillStyle = C.peau; c.beginPath(); c.ellipse(0, r * .8, r * .95, r * .9, 0, 0, 7); c.fill(); enc();
  } else { // ouverte (moufle + pouce)
    c.beginPath(); c.ellipse(0, r * 1.0, r * .9, r * 1.35, 0, 0, 7); c.fill(); enc();
    c.beginPath(); c.ellipse(r * .75, r * .55, r * .3, r * .62, -.5, 0, 7); c.fill(); enc();
    trait(c, 2, alpha(C.ombre, .9)); c.beginPath(); c.moveTo(-r * .3, r * 1.6); c.lineTo(-r * .3, r * 2.1); c.moveTo(r * .15, r * 1.65); c.lineTo(r * .15, r * 2.2); c.stroke();
  }
  c.restore();
}
function pied(c, A, sens, B_, couleurPant) {
  c.save(); c.translate(A[0], A[1]);
  if (B_.bottes) { c.fillStyle = B_.chaus; c.beginPath(); c.roundRect(-20, -70, 40, 80, 12); c.fill(); trait(c, 3.5); c.stroke(); }
  c.fillStyle = B_.semelle; c.beginPath(); c.ellipse(sens * 12, 14, 33, 12, 0, 0, 7); c.fill(); trait(c, 3.5); c.stroke();
  c.fillStyle = B_.chaus; c.beginPath(); c.ellipse(sens * 10, 6, 31, 16, 0, Math.PI, 0); c.lineTo(sens * 10 + 31, 12); c.lineTo(sens * 10 - 31, 12); c.closePath(); c.fill(); trait(c, 3.5); c.stroke();
  c.restore();
}

// Dessine un personnage en pied. o = { perso, expr, x, y, s, t, pose, sens (regard -1/1), parle, vent, lumiere... }
function personnage(c, nom, expr, x, y, s, t, pose, o = {}) {
  const C = PERSOS[nom], G = GABARITS[C.visage], T = TENUES[C.tenue], B_ = BAS[nom], F = FORMES[C.visage];
  const sens = o.sens || 1, souffle = Math.sin(t * 2.2) * 2.5;
  c.save(); c.translate(x, y); c.scale(s, s);
  // ombre portée
  c.fillStyle = 'rgba(0,0,0,.28)'; c.beginPath(); c.ellipse(0, 6, 120, 20, 0, 0, 7); c.fill();
  c.translate(pose.dx || 0, pose.dy || 0);
  const Lc = G.jambe * G.cuisse, Lt = G.jambe * (1 - G.cuisse);
  const bassin = [0, -G.jambe * (1 - pose.baisse)];
  const th = pose.penche, up = [Math.sin(th), -Math.cos(th)];
  const cou = [bassin[0] + up[0] * G.tronc, bassin[1] + up[1] * (G.tronc + souffle)];
  const rot = (v, a) => [v[0] * Math.cos(a) - v[1] * Math.sin(a), v[0] * Math.sin(a) + v[1] * Math.cos(a)];
  const lar = pose.largeur ?? 1;
  const epaule = k => { const v = rot([k * G.epaule * lar, 16], th); return [cou[0] + v[0], cou[1] + v[1]]; };
  const P = etat(nom, expr, t, Object.assign({ parle: o.parle || 0, vent: o.vent || 0, lumiere: o.lumiere || 0, lumiereCol: o.lumiereCol || '255,150,80', sansArriere: true }, o.extra || {}));
  P.tourne = clamp(P.tourne + (o.tourne ?? sens * .35), -1, 1);
  const tAng = th + pose.tete + (P.penche || 0) * .6;
  const centreTete = (() => { const v = rot([0, -300 * G.tete], tAng); return [cou[0] + v[0], cou[1] + v[1]]; })();
  const EP = 0.85 / G.tete;
  const enTete = f => { c.save(); c.translate(centreTete[0], centreTete[1]); c.rotate(tAng); c.scale(G.tete, G.tete); const e = EPAIS; EPAIS = EP; f(); EPAIS = e; c.restore(); };
  // 1. cheveux arrière (derrière le corps)
  enTete(() => { const H_ = COIFFURES[C.coiffure]; c.save(); c.translate(P.tourne * 10, 0); H_.arriere(c, P); c.fillStyle = C.chev[1]; c.fill(); trait(c, 5); c.stroke(); c.restore(); });
  // 2. jambes
  const jambe = (k, J) => {
    const H0 = [bassin[0] + k * G.hanche * lar, bassin[1]];
    const d1 = dirA(J[0]), d2 = dirA(J[0] + J[1]);
    const K = [H0[0] + d1[0] * Lc * J[2], H0[1] + d1[1] * Lc * J[2]];
    const A = [K[0] + d2[0] * Lt * J[3], K[1] + d2[1] * Lt * J[3]];
    return { H0, K, A };
  };
  const jD = jambe(1, pose.jd), jG = jambe(-1, pose.jg);
  const colJ = B_.jupe ? C.peau : B_.pant, colJO = B_.jupe ? C.ombre : alpha(ENCRE, .0) ;
  for (const j of [jG, jD]) {
    membre(c, j.H0, j.K, j.A, G.rJ, G.rJ * .78, G.rJ * .6, B_.jupe ? C.peau : B_.pant, B_.jupe ? C.ombre : '#0c0c14', B_.jupe ? C.peau : B_.pant);
    pied(c, j.A, sens, B_);
  }
  if (B_.jupe) { // jupe droite jusqu'au genou
    c.beginPath(); c.moveTo(bassin[0] - G.hanche - 22, bassin[1] - 30); c.lineTo(bassin[0] + G.hanche + 22, bassin[1] - 30);
    c.lineTo(jD.K[0] + 30, jD.K[1] - 20); c.lineTo(jG.K[0] - 30, jG.K[1] - 20); c.closePath(); c.fillStyle = T.colO; c.fill(); trait(c, 4); c.stroke();
  }
  // 3. cou
  enTete(() => {
    c.beginPath(); c.moveTo(-60, 170); c.bezierCurveTo(-58, 250, -70, 320, -84, 400); c.lineTo(84, 400); c.bezierCurveTo(70, 320, 58, 250, 60, 170); c.closePath();
    c.fillStyle = C.peau; c.fill(); c.save(); c.clip(); c.fillStyle = C.ombre; c.fillRect(-90, 150, 180, 120); c.restore(); trait(c, 5); c.stroke();
  });
  // 4. torse (repère tourné : origine à la base du cou, y vers le bas)
  c.save(); c.translate(cou[0], cou[1]); c.rotate(th); c.scale(lar, 1);
  const e = G.epaule, h = G.hanche, L = G.tronc, pan = PANS[C.tenue] || 30, flot = Math.sin(t * 3) * 6 * (1 + (o.vent || 0) * 3);
  const torse = () => {
    c.beginPath(); c.moveTo(-e * .42, -4);
    c.bezierCurveTo(-e * .8, 0, -e - 10, 6, -e - 6, 40);
    c.bezierCurveTo(-e - 2, L * .45, -e * .82, L * .7, -h - 14, L);
    c.lineTo(-h - 14 - pan * .22 + flot * (pan / 250), L + pan); c.lineTo(h + 14 + pan * .22 + flot * (pan / 250), L + pan);
    c.lineTo(h + 14, L); c.bezierCurveTo(e * .82, L * .7, e + 2, L * .45, e + 6, 40);
    c.bezierCurveTo(e + 10, 6, e * .8, 0, e * .42, -4); c.closePath();
  };
  torse(); c.fillStyle = T.colO; c.fill();
  c.save(); torse(); c.clip();
  c.save(); c.translate(e * .3, -4); torse(); c.fillStyle = T.col; c.fill(); c.restore();
  // détails de tenue
  if (C.tenue === 'manteau') { // ouverture du manteau + revers + boutons
    trait(c, 3.5); c.beginPath(); c.moveTo(8, 30); c.lineTo(14, L + pan); c.stroke();
    c.fillStyle = T.liseret; c.beginPath(); c.moveTo(-6, 0); c.lineTo(-e * .55, 8); c.lineTo(-4, 110); c.closePath(); c.fill(); trait(c, 3); c.stroke();
    c.fillStyle = '#d8c060'; for (const y of [130, 190, 250]) { c.beginPath(); c.arc(-14, y, 6, 0, 7); c.fill(); }
    trait(c, 4); c.beginPath(); c.moveTo(-e * .9, L * .7); c.lineTo(-20, L * .74); c.moveTo(e * .9, L * .7); c.lineTo(30, L * .74); c.stroke(); // poches
  }
  if (T.vCol) { c.fillStyle = C.peau; c.beginPath(); c.moveTo(-26, -6); c.lineTo(0, 60); c.lineTo(26, -6); c.fill(); trait(c, 3.5); c.stroke();
    trait(c, 4, '#3a3f48'); c.beginPath(); c.moveTo(-34, 0); c.quadraticCurveTo(-46, 110, -10, 140); c.moveTo(34, 0); c.quadraticCurveTo(50, 90, 40, 120); c.stroke(); c.fillStyle = '#aab'; c.beginPath(); c.arc(-8, 142, 9, 0, 7); c.fill();
    c.fillStyle = '#fff'; c.fillRect(e * .3, L * .45, 36, 24); trait(c, 2.5); c.strokeRect(e * .3, L * .45, 36, 24); }
  if (T.revers) { c.fillStyle = T.interieur; c.beginPath(); c.moveTo(-24, -6); c.lineTo(0, 120); c.lineTo(24, -6); c.fill();
    if (T.cravate) { c.fillStyle = T.cravate; c.beginPath(); c.moveTo(-8, 4); c.lineTo(8, 4); c.lineTo(12, 100); c.lineTo(0, 118); c.lineTo(-12, 100); c.closePath(); c.fill(); trait(c, 2.5); c.stroke(); }
    c.fillStyle = T.liseret; for (const k of [-1, 1]) { c.beginPath(); c.moveTo(k * 24, -6); c.lineTo(k * 44, 30); c.lineTo(k * 30, 50); c.lineTo(k * 4, 130); c.closePath(); c.fill(); trait(c, 3); c.stroke(); }
    if (T.boutons) { c.fillStyle = ENCRE; for (const y of [160, 210]) { c.beginPath(); c.arc(6, y, 5, 0, 7); c.fill(); } }
    if (T.zip) { trait(c, 3, '#999'); c.beginPath(); c.moveTo(4, 130); c.lineTo(4, L + pan); c.stroke(); } }
  if (T.capuche) { c.fillStyle = T.colO; c.beginPath(); c.ellipse(0, 4, e * .7, 22, 0, 0, Math.PI); c.fill(); trait(c, 3.5); c.stroke(); }
  if (T.cordons) { trait(c, 3.5, '#fff'); c.beginPath(); c.moveTo(-14, 10); c.lineTo(-16, 70); c.moveTo(14, 10); c.lineTo(16, 70); c.stroke(); }
  if (T.logo) { c.save(); c.translate(-e * .35, L * .5); c.fillStyle = '#ff5a8a'; c.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 6 : 15; c.lineTo(Math.cos(a) * r, Math.sin(a) * r); } c.closePath(); c.fill(); c.restore(); }
  if (C.tenue === 'hoodie') { trait(c, 3, '#bbb'); c.beginPath(); c.moveTo(0, 20); c.lineTo(0, L + pan); c.stroke(); trait(c, 3.5, '#e0c050'); c.beginPath(); c.moveTo(-20, 0); c.quadraticCurveTo(0, 50, 20, 0); c.stroke(); }
  if (C.tenue === 'sweat' || C.tenue === 'hoodie') { c.fillStyle = T.colO; c.fillRect(-h - 40, L + pan - 18, 2 * h + 80, 18); }
  c.restore();
  torse(); trait(c, 4.5); c.stroke();
  c.restore();
  // écharpe de Rayan (tour de cou + pan qui flotte)
  if (T.echarpe) {
    const v = o.vent || 0;
    c.save(); c.translate(cou[0], cou[1]); c.rotate(th);
    const pts = []; for (let i = 0; i <= 12; i++) { const u = i / 12; pts.push([-28 - u * (30 + 200 * v) + Math.sin(t * 7 - u * 5) * 14 * u * (.3 + v), 6 + u * (150 - 120 * v) + Math.sin(t * 6 - u * 4) * 10 * u * v]); }
    c.beginPath(); pts.forEach(([px, py], i) => i ? c.lineTo(px - 14, py) : c.moveTo(px - 14, py)); for (let i = pts.length - 1; i >= 0; i--) c.lineTo(pts[i][0] + 14, pts[i][1]); c.closePath();
    c.fillStyle = '#a81d32'; c.fill(); trait(c, 3.5); c.stroke();
    c.beginPath(); c.ellipse(0, -2, e * .58, 22, 0, 0, 7); c.fillStyle = '#c8243a'; c.fill(); trait(c, 3.5); c.stroke();
    c.restore();
  }
  // 5. tête (avec la vraie tête détaillée du moteur, en petit)
  enTete(() => tete(c, P));
  // 6. bras (par-dessus le torse)
  const manche = T.vCol ? 'courte' : 'longue';
  for (const [k, Bp, mt] of [[-1, pose.bg, pose.mg], [1, pose.bd, pose.md]]) {
    const S = epaule(k), d1 = dirA(Bp[0]), d2 = dirA(Bp[0] + Bp[1]);
    const Co = [S[0] + d1[0] * G.bras * Bp[2], S[1] + d1[1] * G.bras * Bp[2]];
    const Po = [Co[0] + d2[0] * G.avb, Co[1] + d2[1] * G.avb];
    membre(c, S, Co, Po, G.rB, G.rB * .85, G.rB * .7, T.col, T.colO, manche === 'courte' ? C.peau : T.col);
    if (manche === 'longue') { c.save(); capsule(c, [Po[0] - d2[0] * 14, Po[1] - d2[1] * 14], Po, G.rB * .78, G.rB * .78); c.fillStyle = C.tenue === 'costume' ? '#f4f4f8' : T.colO; c.fill(); trait(c, 3); c.stroke(); c.restore(); }
    mainDessin(c, P, Po, d2, mt, G.main);
  }
  c.restore();
}

// ---------- acteur : position + poses dans le temps ----------
// a = { perso, expr | [[t, expr]...], x, y, s, sens, pistes: [[t, pose, [x,y]?, vitesse?, poseArrivee?], ...] }
function miroirPose(p) {
  const r = { ...p };
  r.bd = [-p.bg[0], -p.bg[1], p.bg[2]]; r.bg = [-p.bd[0], -p.bd[1], p.bd[2]]; r.md = p.mg; r.mg = p.md;
  r.jd = [-p.jg[0], -p.jg[1], p.jg[2], p.jg[3]]; r.jg = [-p.jd[0], -p.jd[1], p.jd[2], p.jd[3]];
  r.penche = -p.penche; r.dx = -(p.dx || 0); return r;
}
function evalActeur(a, t) {
  let x = a.x, y = a.y, dist = 0, sens = a.sens || a.regard || 1, cour = null;
  const s0 = a.s || 1, evs = [[-1, a.pose || 'repos']];
  for (const e of a.pistes || []) {
    const [te, nom, cible, vit, apres] = e;
    if (!cible) { evs.push([te, nom]); continue; }
    const v = (vit || (nom === 'course' ? 640 : 260)) * s0, dx = cible[0] - x, dy = cible[1] - y, L = Math.hypot(dx, dy), du = Math.max(L / v, .01);
    evs.push([te, nom], [te + du, apres || 'repos']);
    if (t >= te) {
      const k = clamp((t - te) / du); x += dx * k; y += dy * k; dist += L * k;
      if (Math.abs(dx) > 1) sens = Math.sign(dx);
      if (k < 1) cour = { nom, sens };
    }
  }
  if (!cour) { if (a.regard !== undefined) sens = a.regard; for (const e of a.regards || []) if (e[0] <= t) sens = e[1]; }
  evs.sort((p, q) => p[0] - q[0]);
  let i = 0; while (i + 1 < evs.length && evs[i + 1][0] <= t) i++;
  const phase = dist / (130 * s0) * Math.PI * .5;
  const P_ = nom => {
    if (nom === 'marche' || nom === 'course') return poseMarche(phase, cour ? cour.sens : sens, nom === 'course');
    const q = (POSES[nom] || POSES.repos)(t); return sens < 0 ? miroirPose(q) : q;
  };
  let pose = P_(evs[i][1]);
  if (i > 0) pose = melangePose(P_(evs[i - 1][1]), pose, easeInOut(seg(t, evs[i][0], evs[i][0] + .3)));
  let expr = a.expr;
  if (Array.isArray(expr)) { let ex = expr[0][1]; for (const [te, n] of expr) if (te <= t) ex = n; expr = ex; }
  return { x, y, s: s0, pose, sens, expr };
}
function dessineActeur(c, a, t, parle, ambiance = {}) {
  const v = evalActeur(a, t);
  personnage(c, a.perso, v.expr, v.x, v.y, v.s, t, v.pose, { sens: v.sens, parle, ...ambiance, tourne: a.tourne !== undefined ? a.tourne : v.sens * .35 });
}
