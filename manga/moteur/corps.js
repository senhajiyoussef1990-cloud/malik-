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
  FERRAND: { pant: '#18181e', chaus: '#0a0a0e', semelle: '#000' },
  SYLVIE: { pant: '#e89ab4', chaus: '#f4f4f4', semelle: '#c8c8d0' },
  MAELLE: { pant: '#efe9f2', chaus: '#f08ab4', semelle: '#b04a7a' },
  NOAH: { pant: '#22242c', chaus: '#f2f2f4', semelle: '#9a9aa8' },
  SARAH: { pant: '#3a4a7a', chaus: '#f4ece0', semelle: '#b8a890' },
  JADE: { pant: '#1a1a22', chaus: '#14141a', semelle: '#000', bottes: true },
  THEO: { pant: '#5a6a3a', chaus: '#ff8a3a', semelle: '#fff' },
  LUCAS: { pant: '#2a3a5a', chaus: '#f4f4f4', semelle: '#d02a40' },
  ILYES: { pant: '#1c1c22', chaus: '#2a2a32', semelle: '#e8e8e8' },
  MOREL: { pant: '#4a4a3a', chaus: '#4a2a1a', semelle: '#1a0a04' },
  FAURE: { pant: '#4a4a54', chaus: '#1a1a20', semelle: '#000', jupe: true },
  DURAND: { pant: '#3a2a40', chaus: '#1a1014', semelle: '#000', jupe: true },
};
// longueur des vestes sous la ligne des hanches
const PANS = { manteau: 250, blouse: 40, blouseRose: 40, sweat: 30, hoodie: 36, costume: 70, costumeNoir: 70, veste: 16, tailleur: 50, tailleurBlanc: 50, hoodieGris: 34, cardigan: 40, jean: 24, teddy: 20, sweatTeal: 30, hoodieNoir: 50, velours: 60, tailleurGris: 50 };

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
  accroupie: () => ({ ...poseRepos(), jd: [.42, -.85, 1, 1], jg: [-.42, .85, 1, 1], baisse: .2, tete: .1 }),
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
// ---------- membres « dessinés » : contour organique (muscles), plis de tissu, hachures ----------
function contourMembre(A, B, C2, r0, r1, r2, o) {
  const L1 = Math.hypot(B[0] - A[0], B[1] - A[1]) || 1, L2 = Math.hypot(C2[0] - B[0], C2[1] - B[1]) || 1;
  const t1 = [(B[0] - A[0]) / L1, (B[1] - A[1]) / L1], t2 = [(C2[0] - B[0]) / L2, (C2[1] - B[1]) / L2];
  const N = 16, dl = Math.min(L1, L2) * .3, g = [], d = [], ns = [];
  for (let i = 0; i <= N; i++) {
    const sv = i / N * (L1 + L2);
    const P = sv < L1 ? [A[0] + t1[0] * sv, A[1] + t1[1] * sv] : [B[0] + t2[0] * (sv - L1), B[1] + t2[1] * (sv - L1)];
    const w = clamp((sv - (L1 - dl)) / (2 * dl)); let T = [lerp(t1[0], t2[0], w), lerp(t1[1], t2[1], w)]; const tl = Math.hypot(...T) || 1; T = [T[0] / tl, T[1] / tl];
    let r = sv < L1 ? lerp(r0, r1, sv / L1) : lerp(r1, r2, (sv - L1) / L2);
    const u1 = clamp(sv / L1), u2 = clamp((sv - L1) / L2);
    const b1 = sv < L1 ? Math.sin(Math.PI * u1) * o.b1 : 0, b2 = sv >= L1 ? Math.sin(Math.PI * Math.min(1, u2 * 1.6)) * o.b2 * (1 - u2 * .5) : 0;
    const n = [-T[1], T[0]];
    g.push([P[0] + n[0] * r * (1 + b1 * o.cg + b2 * o.cg2), P[1] + n[1] * r * (1 + b1 * o.cg + b2 * o.cg2)]);
    d.push([P[0] - n[0] * r * (1 + b1 * (1 - o.cg) + b2 * (1 - o.cg2)), P[1] - n[1] * r * (1 + b1 * (1 - o.cg) + b2 * (1 - o.cg2))]);
    ns.push({ P, n, r, sv, T });
  }
  return { g, d, ns, L1, L2, t1, t2 };
}
function cheminLisse(c, pts, debut) {
  if (debut) c.moveTo(pts[0][0], pts[0][1]); else c.lineTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length - 1; i++) { const m = [(pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2]; c.quadraticCurveTo(pts[i][0], pts[i][1], m[0], m[1]); }
  const z = pts[pts.length - 1]; c.lineTo(z[0], z[1]);
}
function formeMembre(c, K, r2, r0) {
  const { g, d, ns } = K, e = ns[ns.length - 1], s0 = ns[0];
  c.beginPath(); cheminLisse(c, g, true);
  c.quadraticCurveTo(e.P[0] + e.T[0] * r2 * 1.3, e.P[1] + e.T[1] * r2 * 1.3, d[d.length - 1][0], d[d.length - 1][1]);
  cheminLisse(c, [...d].reverse(), false);
  c.quadraticCurveTo(s0.P[0] - s0.T[0] * r0 * 1.1, s0.P[1] - s0.T[1] * r0 * 1.1, g[0][0], g[0][1]); c.closePath();
}
function hachures(c, K, cote, dens = 1, fin) { return; // (style anime : pas de hachures)
  const pts = (cote > 0 ? K.g : K.d).slice(0, fin || 99);
  trait(c, 1.8, 'rgba(18,13,24,.5)'); c.beginPath();
  for (let i = 2; i < pts.length - 2; i += dens) { const { n, r } = K.ns[i], s = cote > 0 ? -1 : 1, p = pts[i];
    c.moveTo(p[0] + s * n[0] * 2, p[1] + s * n[1] * 2); c.lineTo(p[0] + s * n[0] * r * .42 + K.ns[i].T[0] * 6, p[1] + s * n[1] * r * .42 + K.ns[i].T[1] * 6); }
  c.stroke();
}
function plis(c, K, o) { // plis du tissu au coude / genou, et le long du membre
  const { ns, L1, t1, t2 } = K, cr = t1[0] * t2[1] - t1[1] * t2[0], creux = cr > 0 ? 1 : -1;
  const iB = ns.findIndex(q => q.sv >= L1);
  trait(c, 2.2, 'rgba(60,30,40,.38)'); c.beginPath();
  if (Math.abs(cr) > .12 || o.toujours) for (let j = -1; j <= 1; j++) { const q = ns[clamp(iB + j * 2, 0, ns.length - 1)];
    const p = [q.P[0] + q.n[0] * q.r * .95 * creux, q.P[1] + q.n[1] * q.r * .95 * creux];
    c.moveTo(p[0], p[1]); c.quadraticCurveTo(q.P[0] + q.n[0] * q.r * .4 * creux + q.T[0] * 8, q.P[1] + q.n[1] * q.r * .4 * creux + q.T[1] * 8, q.P[0] + q.n[0] * q.r * .15 * creux - q.T[0] * 6, q.P[1] + q.n[1] * q.r * .15 * creux - q.T[1] * 6); }
  const q1 = ns[3], q2 = ns[Math.max(4, iB - 3)]; // long pli
  c.moveTo(q1.P[0] - q1.n[0] * q1.r * .3, q1.P[1] - q1.n[1] * q1.r * .3); c.quadraticCurveTo(q2.P[0] - q2.n[0] * q2.r * .5, q2.P[1] - q2.n[1] * q2.r * .5, q2.P[0] - q2.n[0] * q2.r * .1, q2.P[1] - q2.n[1] * q2.r * .1);
  if (o.cheville) { const q = ns[ns.length - 3]; for (const k of [-.6, .2]) { c.moveTo(q.P[0] + q.n[0] * q.r * k - q.T[0] * 6, q.P[1] + q.n[1] * q.r * k - q.T[1] * 6); c.lineTo(q.P[0] + q.n[0] * q.r * (k + .35) + q.T[0] * 4, q.P[1] + q.n[1] * q.r * (k + .35) + q.T[1] * 4); } }
  c.stroke();
}
let PEAU_COURANTE = null;
// type : 'bras' | 'jambe' ; tissu : bool (manche / pantalon) ; col2 : couleur du segment bas (peau si manche courte)
function membre(c, A, B, C2, r0, r1, r2, col, colO, col2, o = {}) {
  PEAU_COURANTE = o.peau || null;
  const t1 = [B[0] - A[0], B[1] - A[1]], t2 = [C2[0] - B[0], C2[1] - B[1]];
  const ang = Math.acos(clamp((t1[0] * t2[0] + t1[1] * t2[1]) / ((Math.hypot(...t1) || 1) * (Math.hypot(...t2) || 1)), -1, 1));
  const jambe = o.type === 'jambe';
  const prm = jambe ? { b1: .12, b2: .16, cg: .5, cg2: .35 } : { b1: .14, b2: .18, cg: .55, cg2: .6 };
  const morceaux = ang > 1.45 ? [[A, [(A[0] + B[0]) / 2, (A[1] + B[1]) / 2], B, r0, (r0 + r1) / 2, r1, col], [B, [(B[0] + C2[0]) / 2, (B[1] + C2[1]) / 2], C2, r1, (r1 + r2) / 2, r2, col2 || col]] : [[A, B, C2, r0, r1, r2, null]];
  for (const [P0, P1, P2, ra, rb, rc, cc] of morceaux) {
    const K = contourMembre(P0, P1, P2, ra, rb, rc, prm);
    const deux = !cc && col2 && col2 !== col;
    formeMembre(c, K, rc, ra); c.fillStyle = colO; c.fill();
    c.save(); formeMembre(c, K, rc, ra); c.clip();
    c.save(); c.translate(ra * .38, -3); formeMembre(c, K, rc, ra); c.fillStyle = cc || col; c.fill(); c.restore();
    if (deux) { c.beginPath(); c.arc(P1[0], P1[1], rb * 1.05, 0, 7); const L1 = K.L1; c.save(); c.beginPath(); c.moveTo(P1[0] - K.t2[1] * 300, P1[1] + K.t2[0] * 300); c.lineTo(P1[0] + K.t2[1] * 300, P1[1] - K.t2[0] * 300); c.lineTo(P1[0] + K.t2[1] * 300 + K.t2[0] * 600, P1[1] - K.t2[0] * 300 + K.t2[1] * 600); c.lineTo(P1[0] - K.t2[1] * 300 + K.t2[0] * 600, P1[1] + K.t2[0] * 300 + K.t2[1] * 600); c.closePath(); c.clip();
      c.translate(ra * .38, -3); formeMembre(c, K, rc, ra); c.fillStyle = col2; c.fill(); c.translate(-ra * .38, 3); c.globalCompositeOperation = 'source-atop'; c.fillStyle = alpha(col2, 0); c.restore();
      // ourlet de manche courte
      trait(c, 3); c.beginPath(); c.moveTo(P1[0] + K.t2[1] * rb * 1.25, P1[1] - K.t2[0] * rb * 1.25); c.lineTo(P1[0] - K.t2[1] * rb * 1.25, P1[1] + K.t2[0] * rb * 1.25); c.stroke(); }
    if (!(cc && cc === PEAU_COURANTE)) hachures(c, K, K.g[8][0] < K.d[8][0] ? 1 : -1, 2, deux ? 8 : 99);
    if (o.tissu !== false) plis(c, K, { cheville: jambe });
    c.restore();
    formeMembre(c, K, rc, ra); trait(c, 3.2); c.stroke();
  }
}
function doigt(c, x0, y0, ang, L, w, courbe) {
  const p1 = [x0 + Math.sin(ang) * L * .5, y0 + Math.cos(ang) * L * .5], a2 = ang + courbe, p2 = [p1[0] + Math.sin(a2) * L * .5, p1[1] + Math.cos(a2) * L * .5];
  c.beginPath(); c.moveTo(x0 - w, y0); c.quadraticCurveTo(p1[0] - w, p1[1], p2[0] - w * .7, p2[1]); c.quadraticCurveTo(p2[0], p2[1] + w * 1.2, p2[0] + w * .7, p2[1]); c.quadraticCurveTo(p1[0] + w, p1[1], x0 + w, y0); c.closePath();
}
function mainDessin(c, P, W_, dirAvb, type, r) {
  if (type === 'cachee') return;
  const C = P.perso, ang = Math.atan2(dirAvb[1], dirAvb[0]) - Math.PI / 2;
  c.save(); c.translate(W_[0], W_[1]); c.rotate(ang);
  const peau = () => { c.fillStyle = C.peau; c.fill(); trait(c, 3.2); c.stroke(); };
  const paume = () => { c.beginPath(); c.moveTo(-r * .8, 0); c.quadraticCurveTo(-r * 1.0, r * .9, -r * .78, r * 1.45); c.lineTo(r * .8, r * 1.5); c.quadraticCurveTo(r * 1.0, r * .8, r * .7, 0); c.closePath(); peau(); };
  if (type === 'ouverte') {
    doigt(c, r * .85, r * .5, -.9, r * 1.1, r * .2, .5); peau(); // pouce
    paume();
    [[-r * .55, -.12, 1.05], [-r * .18, -.03, 1.2], [r * .2, .04, 1.15], [r * .55, .14, .9]].forEach(([x, a, k]) => { doigt(c, x, r * 1.35, a, r * 1.25 * k, r * .19, .25); peau(); });
    trait(c, 1.6, alpha(C.ombre, 1)); c.beginPath(); c.moveTo(-r * .5, r * .8); c.quadraticCurveTo(0, r * 1.0, r * .5, r * .7); c.stroke();
  } else if (type === 'poing' || type === 'index' || type === 'telephone' || type === 'stylo') {
    if (type === 'telephone') { c.save(); c.rotate(.15); c.fillStyle = '#16161e'; c.beginPath(); c.roundRect(-r * .8, r * .1, r * 1.6, r * 3, r * .3); c.fill(); trait(c, 3); c.stroke(); c.fillStyle = '#7fd0ff'; c.fillRect(-r * .6, r * .35, r * 1.2, r * 2.5); c.restore(); }
    if (type === 'stylo') { trait(c, 5, '#1a1a1a'); c.beginPath(); c.moveTo(0, r * .4); c.lineTo(r * .4, r * 2.8); c.stroke(); }
    if (type === 'index') { doigt(c, -r * .45, r * 1.2, -.05, r * 1.6, r * .2, 0); peau(); }
    c.beginPath(); c.moveTo(-r * .85, 0); c.quadraticCurveTo(-r * 1.15, r * .9, -r * .85, r * 1.5);
    for (let i = 0; i < 4; i++) { const x = -r * .85 + i * r * .43; if (type === 'index' && i === 0) { c.lineTo(x + r * .43, r * 1.45); continue; } c.quadraticCurveTo(x + r * .21, r * 1.78, x + r * .43, r * 1.5); }
    c.quadraticCurveTo(r * 1.1, r * .8, r * .8, 0); c.closePath(); peau();
    trait(c, 2.2); c.beginPath(); for (let i = 1; i < 4; i++) { const x = -r * .85 + i * r * .43; c.moveTo(x, r * 1.5); c.lineTo(x - r * .05, r * 1.15); } c.stroke();
    doigt(c, -r * .7, r * .55, .9, r * .9, r * .2, .6); peau(); // pouce replié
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

// ---------- têtes de profil et de dos (repère de la tête de face : visage ≈ ±156, menton ≈ F.cy) ----------
function profilCheveux(c, P, couche) { // couche : 'arriere' (derrière le crâne) ou 'avant'
  const C = P.perso, [ch, chO, chL] = C.chev, co = C.coiffure, t = P.t, v = P.vent;
  const remplir = (col) => { c.fillStyle = col; c.fill(); trait(c, 5); c.stroke(); };
  if (couche === 'arriere') {
    if (co === 'longs') { c.beginPath(); c.moveTo(-60, -230); c.bezierCurveTo(-260, -200, -240, 300, -200 - 40 * v + Math.sin(t * 2) * 10, 720); c.lineTo(-40, 700); c.bezierCurveTo(-60, 400, -40, 100, 40, -150); c.closePath(); remplir(chO); }
    if (co === 'couettes') { c.save(); c.translate(-170, -40); c.rotate(.25 + Math.sin(t * 3) * .06); c.beginPath(); c.ellipse(-20, 150, 52, 170, .1, 0, 7); remplir(chO); c.restore(); c.fillStyle = '#ff5a8a'; c.beginPath(); c.ellipse(-178, -40, 26, 18, .4, 0, 7); c.fill(); trait(c, 4); c.stroke(); }
    if (co === 'chignon') { c.beginPath(); c.arc(-178, -150, 70, 0, 7); remplir(chO); }
    if (co === 'carre') { c.beginPath(); c.moveTo(-40, -260); c.bezierCurveTo(-250, -240, -240, 120, -150, 200); c.lineTo(10, 170); c.lineTo(60, -150); c.closePath(); remplir(chO); }
    return;
  }
  // calotte + frange
  c.beginPath(); c.moveTo(-150, co === 'longs' || co === 'carre' ? 200 : 110);
  c.bezierCurveTo(-215, -40, -190, -250, -40, -290);
  c.bezierCurveTo(90, -310, 190, -220, 182, -100);
  if (co === 'plaque') { c.quadraticCurveTo(150, -150, 40, -170); c.quadraticCurveTo(-60, -150, -80, 20); }
  else if (co === 'carre' || co === 'longs') { c.lineTo(178, -40); c.lineTo(110, -50); c.lineTo(60, -150); c.quadraticCurveTo(-40, -120, -60, 40); }
  else { const pk = co === 'meches' ? 46 : 34; c.lineTo(168, -18); c.lineTo(132, -70); c.lineTo(118, -8); c.lineTo(84, -80); c.lineTo(60, -24); c.lineTo(30, -110); c.quadraticCurveTo(-50, -100, -60, 30); c.lineTo(-80, 80); }
  c.closePath(); remplir(ch);
  c.save(); c.clip(); c.filter = 'blur(6px)'; trait(c, 22, alpha(chL, .55)); c.beginPath(); c.ellipse(10, -150, 140, 80, -.2, Math.PI * 1.1, Math.PI * 1.75); c.stroke(); c.filter = 'none'; c.restore();
  if (co === 'meches') { // casquette à l'envers : visière vers l'arrière
    c.beginPath(); c.ellipse(-10, -200, 175, 105, -.1, Math.PI * .98, Math.PI * 2.02); c.closePath(); remplir('#253a6a');
    c.beginPath(); c.moveTo(-170, -190); c.quadraticCurveTo(-280, -170, -300, -130); c.lineTo(-170, -150); c.closePath(); remplir('#1a2a50');
  }
}
function teteProfil(c, P) { // regarde vers +x
  const C = P.perso, F = FORMES[C.visage], fem = C.visage === 'femme' || C.visage === 'enfant', cy = F.cy;
  profilCheveux(c, P, 'arriere');
  const visage = () => { c.beginPath();
    c.moveTo(-150, -60); c.bezierCurveTo(-170, -240, 120, -280, 152, -90);
    c.bezierCurveTo(160, -40, 150, -10, 162, 22); c.lineTo(fem ? 180 : 192, 76); c.lineTo(160, 96);
    c.quadraticCurveTo(172, 118, 160, 136); c.quadraticCurveTo(170, 156, 152, 174);
    c.bezierCurveTo(150, 212, 132, cy - 8, 92, cy - 4); c.bezierCurveTo(30, cy, -40, 200, -70, 150);
    c.bezierCurveTo(-130, 100, -160, 40, -150, -60); c.closePath(); };
  visage(); c.fillStyle = C.peau; c.fill();
  c.save(); visage(); c.clip(); c.fillStyle = C.ombre; c.beginPath(); c.ellipse(-120, 120, 140, 160, 0, 0, 7); c.fill();
  c.fillStyle = 'rgba(255,110,130,.28)'; c.beginPath(); c.ellipse(90, 100, 40, 18, 0, 0, 7); c.fill(); c.restore();
  visage(); trait(c, 5); c.stroke();
  // oreille
  c.beginPath(); c.ellipse(-40, 40, 30, 46, .15, 0, 7); c.fillStyle = C.peau; c.fill(); trait(c, 4); c.stroke(); trait(c, 3, alpha(C.ombre, 1)); c.beginPath(); c.arc(-36, 40, 18, -1.2, 1.4); c.stroke();
  // œil de profil
  const o = P.ouvert * (P.cligne ? clignement(P.t, C.iris[1].charCodeAt(2)) : 1), h = 44 * clamp(o, .05, 1.2) * F.oe;
  if (P.rieurs || o < .12) { trait(c, 7); c.beginPath(); c.moveTo(70, 18); c.quadraticCurveTo(100, P.rieurs ? -8 : 30, 128, 16); c.stroke(); }
  else {
    const oeil = () => { c.beginPath(); c.moveTo(66, 10 - h * .45); c.quadraticCurveTo(110, 4 - h * .6, 132, 4 - h * .35); c.lineTo(126, 18 + h * .45); c.quadraticCurveTo(96, 24 + h * .5, 70, 18 + h * .3); c.closePath(); };
    oeil(); c.fillStyle = '#fff'; c.fill();
    c.save(); oeil(); c.clip(); const px = 114 + P.regard[0] * 4, py = 12 + P.regard[1] * 10;
    c.fillStyle = C.iris[1]; c.beginPath(); c.ellipse(px, py, 15, h * .62, 0, 0, 7); c.fill(); c.fillStyle = C.iris[0]; c.beginPath(); c.ellipse(px + 2, py, 8, h * .38, 0, 0, 7); c.fill();
    c.fillStyle = '#fff'; c.beginPath(); c.arc(px + 4, py - h * .25, 5, 0, 7); c.fill(); c.restore();
    trait(c, fem ? 9 : 7); c.beginPath(); c.moveTo(62, 8 - h * .5); c.quadraticCurveTo(110, 2 - h * .65, 136, 2 - h * .35); c.stroke();
    if (fem) { trait(c, 4); c.beginPath(); c.moveTo(134, 0 - h * .35); c.lineTo(146, -10 - h * .35); c.stroke(); }
    if (P.larmes) { c.fillStyle = 'rgba(160,210,255,.9)'; c.beginPath(); c.ellipse(120, 60 + (P.t * 60) % 80, 6, 12, 0, 0, 7); c.fill(); }
  }
  // sourcil
  const sc = P.colere, st = P.triste;
  trait(c, 9, C.chev[0]); c.beginPath(); c.moveTo(66, -52 + sc * 8 - st * 6); c.quadraticCurveTo(100, -66 + sc * 4, 138, -50 + sc * 16 + st * 8); c.stroke();
  // bouche
  const m = P.parle || 0, b = P.bouche;
  if (m > .05 || b === 'choc' || b === 'grandSourire' || b === 'ouverte') { const ou = Math.max(m, b === 'choc' ? .9 : b === 'grandSourire' ? .5 : .3);
    c.fillStyle = '#7a2030'; c.beginPath(); c.moveTo(130, 146); c.quadraticCurveTo(150, 140, 160, 146); c.quadraticCurveTo(150, 152 + ou * 34, 132, 150 + ou * 18); c.closePath(); c.fill(); trait(c, 4); c.stroke(); }
  else { trait(c, 4); c.beginPath(); c.moveTo(132, 148 + (b === 'triste' ? 4 : 0)); c.quadraticCurveTo(146, b === 'sourire' || b === 'rictus' ? 156 : 146, 158, 148); c.stroke(); }
  if (C.cicatrice) { trait(c, 6, C.peau); c.beginPath(); c.moveTo(104, -72); c.lineTo(96, -38); c.stroke(); }
  profilCheveux(c, P, 'avant');
  if (C.lunettes) { trait(c, 4, '#d4a017'); c.beginPath(); c.rect(74, -14, 62, 48); c.moveTo(74, 4); c.lineTo(-30, 0); c.stroke(); }
  if (C.boucle) { c.fillStyle = '#e02040'; c.beginPath(); c.arc(-34, 96, 9, 0, 7); c.fill(); }
}
function teteDos(c, P) {
  const C = P.perso, F = FORMES[C.visage], H_ = COIFFURES[C.coiffure];
  for (const k of [-1, 1]) { c.beginPath(); c.ellipse(k * (F.w + 8), 40, 26, 44, 0, 0, 7); c.fillStyle = C.peau; c.fill(); trait(c, 4); c.stroke(); }
  cheminVisage(c, F); c.fillStyle = C.chev[1]; c.fill(); trait(c, 5); c.stroke();
  H_.arriere(c, P); c.fillStyle = C.chev[0]; c.fill(); trait(c, 5); c.stroke();
  c.save(); H_.arriere(c, P); c.clip(); trait(c, 4, alpha(C.chev[1], .8)); c.beginPath();
  for (let i = -4; i <= 4; i++) { c.moveTo(i * 30, -200); c.quadraticCurveTo(i * 40, 0, i * 44 + Math.sin(P.t * 2 + i) * 4, 200); } c.stroke();
  c.filter = 'blur(6px)'; trait(c, 24, alpha(C.chev[2], .4)); c.beginPath(); c.ellipse(0, -150, 120, 60, 0, Math.PI * 1.1, Math.PI * 1.9); c.stroke(); c.restore();
  if (C.coiffure === 'meches') { c.beginPath(); c.ellipse(0, -190, 170, 100, 0, Math.PI, 0); c.closePath(); c.fillStyle = '#253a6a'; c.fill(); trait(c, 5); c.stroke(); c.beginPath(); c.roundRect(-90, -130, 180, 60, 20); c.fillStyle = '#1a2a50'; c.fill(); trait(c, 5); c.stroke(); }
}

// IK à deux segments : coude placé du côté « ext » (+1 / -1)
function ik2(S, T, a, b, ext) {
  let dx = T[0] - S[0], dy = T[1] - S[1], d = Math.hypot(dx, dy) || 1;
  const dm = Math.min(d, a + b - 1); const base = Math.atan2(dy, dx);
  const al = Math.acos(clamp((a * a + dm * dm - b * b) / (2 * a * dm), -1, 1));
  const ang = base + ext * al; const Co = [S[0] + Math.cos(ang) * a, S[1] + Math.sin(ang) * a];
  const ux = (T[0] - Co[0]), uy = (T[1] - Co[1]), L = Math.hypot(ux, uy) || 1;
  return { Co, Po: [Co[0] + ux / L * b, Co[1] + uy / L * b] };
}

// Dessine un personnage en pied et renvoie ses repères (coordonnées de la scène).
// o = { sens, orient: 'face'|'dos'|'profil', ecrase (0..1, demi-tour), parle, vent, lumiere, tourne,
//       ik: { d: [x,y], g: [x,y], k }, parties: 'tout'|'corps'|'bras', mesure: true (ne dessine rien), sac, extra }
function personnage(c, nom, expr, x, y, s, t, pose, o = {}) {
  const C = PERSOS[nom], G = GABARITS[C.visage], T = TENUES[C.tenue], B_ = BAS[nom];
  const sens = o.sens || 1, orient = o.orient || 'face', souffle = Math.sin(t * 2.2) * 2.5;
  const ecr = o.ecrase ?? 1, prof = orient === 'profil', dos = orient === 'profil' ? false : orient === 'dos';
  const parties = o.parties || 'tout', dessineCorps = parties !== 'bras' && !o.mesure, dessineBras = parties !== 'corps' && !o.mesure;
  const Lc = G.jambe * G.cuisse, Lt = G.jambe * (1 - G.cuisse);
  const dx0 = pose.dx || 0, dy0 = pose.dy || 0;
  const bassin = [0, -G.jambe * (1 - pose.baisse)];
  const th = pose.penche, up = [Math.sin(th), -Math.cos(th)];
  const cou = [bassin[0] + up[0] * G.tronc, bassin[1] + up[1] * (G.tronc + souffle)];
  const rot = (v, a) => [v[0] * Math.cos(a) - v[1] * Math.sin(a), v[0] * Math.sin(a) + v[1] * Math.cos(a)];
  const lar = (pose.largeur ?? 1) * (prof ? .62 : 1);
  const epaule = k => { const v = rot([prof ? sens * 4 - k * 8 : k * G.epaule * lar, 16], th); return [cou[0] + v[0], cou[1] + v[1]]; };
  const monde = p => [x + (p[0] * ecr + dx0) * s, y + (p[1] + dy0) * s];
  const local = p => [((p[0] - x) / s - dx0) / ecr, (p[1] - y) / s - dy0];
  // bras (géométrie, avec IK éventuelle)
  const bras = (k, Bp) => {
    const S = epaule(k), d1 = dirA(Bp[0]), d2 = dirA(Bp[0] + Bp[1]);
    let Co = [S[0] + d1[0] * G.bras * Bp[2], S[1] + d1[1] * G.bras * Bp[2]], Po = [Co[0] + d2[0] * G.avb, Co[1] + d2[1] * G.avb];
    const cible = o.ik && (k > 0 ? o.ik.d : o.ik.g);
    if (cible) { const r = ik2(S, local(cible), G.bras, G.avb, (o.ik.coude || 1) * k * (prof ? -sens : 1)), kk = o.ik.k ?? 1;
      Co = [lerp(Co[0], r.Co[0], kk), lerp(Co[1], r.Co[1], kk)]; Po = [lerp(Po[0], r.Po[0], kk), lerp(Po[1], r.Po[1], kk)]; }
    const L = Math.hypot(Po[0] - Co[0], Po[1] - Co[1]) || 1;
    return { S, Co, Po, d: [(Po[0] - Co[0]) / L, (Po[1] - Co[1]) / L] };
  };
  const bD = bras(1, pose.bd), bG = bras(-1, pose.bg);
  const tAngBase = th + pose.tete;
  const reperes = { mainD: monde(bD.Po), mainG: monde(bG.Po), epD: monde(epaule(1)), epG: monde(epaule(-1)), cou: monde(cou), tete: monde([cou[0], cou[1] - 300 * G.tete]), dos: monde([cou[0], cou[1] + 60]), s };
  if (o.mesure) return reperes;

  c.save(); c.translate(x, y); c.scale(s, s);
  if (dessineCorps) { c.fillStyle = 'rgba(0,0,0,.28)'; c.beginPath(); c.ellipse(0, 6, 120, 20, 0, 0, 7); c.fill(); }
  c.scale(ecr, 1); c.translate(dx0, dy0);
  const P = etat(nom, expr, t, Object.assign({ parle: o.parle || 0, vent: o.vent || 0, lumiere: o.lumiere || 0, lumiereCol: o.lumiereCol || '255,150,80', sansArriere: true }, o.extra || {}));
  P.tourne = clamp(P.tourne + (o.tourne ?? sens * .35), -1, 1);
  const tAng = tAngBase + (P.penche || 0) * .6;
  const centreTete = (() => { const v = rot([prof ? sens * 14 : 0, -300 * G.tete], tAng); return [cou[0] + v[0], cou[1] + v[1]]; })();
  const EP = 0.85 / G.tete;
  const enTete = f => { c.save(); c.translate(centreTete[0], centreTete[1]); c.rotate(tAng); c.scale(G.tete, G.tete); const e = EPAIS; EPAIS = EP; f(); EPAIS = e; c.restore(); };
  const fonce = col => col; // (les membres « loin » sont assombris via un voile)
  const manche = T.vCol ? 'courte' : 'longue';
  const dessineBrasUn = (b, mt, loin) => {
    membre(c, b.S, b.Co, b.Po, G.rB * 1.05, G.rB * .9, G.rB * .72, T.col, T.colO, manche === 'courte' ? C.peau : T.col, { type: 'bras', peau: C.peau });
    if (manche === 'longue') { capsule(c, [b.Po[0] - b.d[0] * 14, b.Po[1] - b.d[1] * 14], b.Po, G.rB * .78, G.rB * .78); c.fillStyle = C.tenue === 'costume' ? '#f4f4f8' : C.tenue === 'costumeNoir' ? '#2a2a34' : T.colO; c.fill(); trait(c, 3); c.stroke(); }
    mainDessin(c, P, b.Po, b.d, dos && mt === 'telephone' ? 'poing' : mt, G.main);
    if (loin) { c.save(); c.globalCompositeOperation = 'source-atop'; c.restore(); }
  };
  const jambe = (k, J) => {
    const H0 = [bassin[0] + (prof ? -k * 6 : k * G.hanche * .8 * lar), bassin[1]];
    const d1 = dirA(J[0]), d2 = dirA(J[0] + J[1]);
    const K = [H0[0] + d1[0] * Lc * J[2], H0[1] + d1[1] * Lc * J[2]];
    return { H0, K, A: [K[0] + d2[0] * Lt * J[3], K[1] + d2[1] * Lt * J[3]] };
  };
  const jD = jambe(1, pose.jd), jG = jambe(-1, pose.jg);
  const dessineJambe = j => { membre(c, j.H0, j.K, j.A, G.rJ, G.rJ * .78, G.rJ * .6, B_.jupe ? C.peau : B_.pant, B_.jupe ? C.ombre : alpha(ENCRE, .92), B_.jupe ? C.peau : B_.pant, { type: 'jambe', tissu: !B_.jupe }); pied(c, j.A, prof ? sens : (dos ? 0 : sens * .4), B_); };
  const dessineBassin = () => {
    if (B_.jupe || (prof && (PANS[C.tenue] || 30) > 80)) return;
    const hw = (G.hanche * .8 + G.rJ * 1.02) * (prof ? 1 : lar), y0 = bassin[1] - 46, bx = bassin[0];
    c.beginPath();
    if (prof) { const r = G.rJ * 1.1, ar = -sens; // de profil : hanche + fesse vers l'arrière
      c.moveTo(bx + sens * r, y0); c.bezierCurveTo(bx + sens * (r + 6), y0 + 40, bx + sens * (r + 2), y0 + 80, bx + sens * r * .7, y0 + 110);
      c.lineTo(bx + ar * r * .8, y0 + 112); c.bezierCurveTo(bx + ar * (r + 10), y0 + 92, bx + ar * (r + 8), y0 + 30, bx + ar * r, y0); c.closePath();
    } else {
      const dD = dirA(pose.jd[0]), dG = dirA(pose.jg[0]), q = 64;
      const QD = [jD.H0[0] + dD[0] * q, jD.H0[1] + dD[1] * q], QG = [jG.H0[0] + dG[0] * q, jG.H0[1] + dG[1] * q];
      const rq = G.rJ * .98;
      c.moveTo(bx - hw, y0);
      c.bezierCurveTo(bx - hw - 5, y0 + 30, QG[0] - rq - 4, QG[1] - 30, QG[0] - rq, QG[1]);
      c.lineTo(QG[0] + rq, QG[1]);
      c.quadraticCurveTo(bx, bassin[1] + G.rJ * .2, QD[0] - rq, QD[1]);
      c.lineTo(QD[0] + rq, QD[1]);
      c.bezierCurveTo(QD[0] + rq + 4, QD[1] - 30, bx + hw + 5, y0 + 30, bx + hw, y0); c.closePath();
    }
    c.fillStyle = B_.pant; c.fill();
    trait(c, 4); c.stroke();
    if (!prof) { trait(c, 2.2, 'rgba(255,255,255,.12)'); c.beginPath(); c.moveTo(bx, y0 + 20); c.quadraticCurveTo(bx + 2, bassin[1] + 6, bx, bassin[1] + G.rJ * .1); c.stroke(); }
  };
  // ---- torse ----
  const e = G.epaule, h = G.hanche, L = G.tronc, pan = PANS[C.tenue] || 30, flot = Math.sin(t * 3) * 6 * (1 + (o.vent || 0) * 3);
  const torse = () => {
    c.beginPath(); c.moveTo(-e * .42, -4);
    c.bezierCurveTo(-e * .8, 0, -e - 10, 6, -e - 6, 40);
    c.bezierCurveTo(-e - 2, L * .45, -e * .86, L * .72, -h - 24, L);
    c.lineTo(-h - 24 - pan * .22 + flot * (pan / 250), L + pan); c.lineTo(h + 24 + pan * .22 + flot * (pan / 250), L + pan);
    c.lineTo(h + 24, L); c.bezierCurveTo(e * .86, L * .72, e + 2, L * .45, e + 6, 40);
    c.bezierCurveTo(e + 10, 6, e * .8, 0, e * .42, -4); c.closePath();
  };
  const dessineTorse = () => {
    c.save(); c.translate(cou[0], cou[1]); c.rotate(th); c.scale(lar * (prof ? sens : 1), 1); if (prof) c.translate(10, 0);
    torse(); c.fillStyle = T.colO; c.fill();
    c.save(); torse(); c.clip();
    c.save(); c.translate(e * .3, -4); torse(); c.fillStyle = T.col; c.fill(); c.restore();
    if (dos) { trait(c, 3, alpha(ENCRE, .5)); c.beginPath(); c.moveTo(0, 20); c.lineTo(0, L + pan); c.moveTo(-e * .7, 60); c.quadraticCurveTo(0, 90, e * .7, 60); c.stroke();
      if (T.capuche) { c.fillStyle = T.colO; c.beginPath(); c.ellipse(0, 40, e * .75, 70, 0, 0, 7); c.fill(); trait(c, 3.5); c.stroke(); } }
    else if (prof) { // de profil : bord avant de la veste
      trait(c, 3.5); c.beginPath(); c.moveTo(e * .55, 10); c.quadraticCurveTo(e * .75, L * .5, e * .6, L + pan); c.stroke();
      if (T.cravate) { c.fillStyle = T.cravate; c.fillRect(e * .7, 6, 18, 90); }
      if (T.vCol || T.revers) { c.fillStyle = T.interieur === T.col ? C.peau : T.interieur; c.beginPath(); c.moveTo(e * .4, -6); c.lineTo(e * 1.05, -4); c.lineTo(e * .85, 70); c.closePath(); c.fill(); }
    } else detailsTenueFace(c, C, T, e, h, L, pan);
    // plis et hachures du torse (aisselles, taille, ourlet)
    trait(c, 2.2, 'rgba(60,30,40,.35)'); c.beginPath();
    for (const k of [-1, 1]) { c.moveTo(k * e * .95, 60); c.quadraticCurveTo(k * e * .7, 95, k * e * .45, 110); c.moveTo(k * e * .9, 92); c.quadraticCurveTo(k * e * .7, 120, k * e * .5, 128);
      c.moveTo(k * (h + 6), L - 10); c.quadraticCurveTo(k * (h - 20), L + 6, k * (h - 46), L + 4); }
    c.stroke();
    if (0) { c.beginPath(); for (let y = 50; y < L + pan - 20; y += 16) { c.moveTo(-e - 2 + (y / (L + pan)) * (e - h) * .8, y); c.lineTo(-e + 18 + (y / (L + pan)) * (e - h) * .8, y + 10); } c.stroke(); }
    c.restore();
    torse(); trait(c, 3.4); c.stroke();
    c.restore();
  };
  const dessineSac = () => {
    if (!o.sac) return; const S = epaule(prof ? 1 : 1), Hb = [bassin[0] + (prof ? -sens * 50 : -h - 30), bassin[1] + 20];
    trait(c, 6, '#3a2418'); c.beginPath(); c.moveTo(S[0], S[1] + 6); c.lineTo(Hb[0], Hb[1] - 40); c.stroke();
    c.fillStyle = o.sac; c.beginPath(); c.roundRect(Hb[0] - 50, Hb[1] - 50, 100, 80, 14); c.fill(); trait(c, 4); c.stroke();
    c.fillStyle = 'rgba(0,0,0,.2)'; c.fillRect(Hb[0] - 50, Hb[1] - 10, 100, 10);
  };
  const dessineEcharpe = () => {
    if (!T.echarpe) return; const v = o.vent || 0;
    c.save(); c.translate(cou[0], cou[1]); c.rotate(th); if (prof) c.scale(sens, 1);
    const pts = []; for (let i = 0; i <= 12; i++) { const u = i / 12; pts.push([-28 - u * (30 + 200 * v) + Math.sin(t * 7 - u * 5) * 14 * u * (.3 + v), 6 + u * (150 - 120 * v) + Math.sin(t * 6 - u * 4) * 10 * u * v]); }
    c.beginPath(); pts.forEach(([px, py], i) => i ? c.lineTo(px - 14, py) : c.moveTo(px - 14, py)); for (let i = pts.length - 1; i >= 0; i--) c.lineTo(pts[i][0] + 14, pts[i][1]); c.closePath();
    c.fillStyle = '#a81d32'; c.fill(); trait(c, 3.5); c.stroke();
    c.beginPath(); c.ellipse(prof ? 8 : 0, -2, e * (prof ? .42 : .58), 22, 0, 0, 7); c.fillStyle = '#c8243a'; c.fill(); trait(c, 3.5); c.stroke();
    c.restore();
  };
  const dessineCou = () => enTete(() => {
    c.beginPath(); c.moveTo(-60, 170); c.bezierCurveTo(-58, 250, -70, 320, -84, 400); c.lineTo(84, 400); c.bezierCurveTo(70, 320, 58, 250, 60, 170); c.closePath();
    c.fillStyle = C.peau; c.fill(); c.save(); c.clip(); c.fillStyle = C.ombre; c.fillRect(-90, 150, 180, 120); c.restore(); trait(c, 5); c.stroke();
  });
  // le bras « loin » de profil : celui qui est derrière le corps
  const [bLoin, mLoin, bPres, mPres] = sens > 0 ? [bG, pose.mg, bD, pose.md] : [bD, pose.md, bG, pose.mg];
  const voile = (f) => { f(); };
  if (dessineCorps) {
    if (orient === 'face') {
      enTete(() => { const H_ = COIFFURES[C.coiffure]; c.save(); c.translate(P.tourne * 10, 0); H_.arriere(c, P); c.fillStyle = C.chev[1]; c.fill(); trait(c, 5); c.stroke(); c.restore(); });
      dessineJambe(jG); dessineJambe(jD); dessineBassin();
      if (B_.jupe) { c.beginPath(); c.moveTo(-G.hanche - 22, bassin[1] - 30); c.lineTo(G.hanche + 22, bassin[1] - 30); c.lineTo(jD.K[0] + 30, jD.K[1] - 20); c.lineTo(jG.K[0] - 30, jG.K[1] - 20); c.closePath(); c.fillStyle = T.colO; c.fill(); trait(c, 4); c.stroke(); }
      dessineCou(); dessineTorse(); dessineEcharpe(); dessineSac();
      enTete(() => tete(c, P));
    } else if (dos) {
      if (T.echarpe) dessineEcharpe();
      dessineJambe(jG); dessineJambe(jD); dessineBassin();
      if (B_.jupe) { c.beginPath(); c.moveTo(-G.hanche - 22, bassin[1] - 30); c.lineTo(G.hanche + 22, bassin[1] - 30); c.lineTo(jD.K[0] + 30, jD.K[1] - 20); c.lineTo(jG.K[0] - 30, jG.K[1] - 20); c.closePath(); c.fillStyle = T.colO; c.fill(); trait(c, 4); c.stroke(); }
      dessineCou(); dessineTorse(); dessineSac();
      enTete(() => teteDos(c, P));
    } else { // profil
      if (dessineBras) { c.save(); c.filter = 'brightness(.72)'; dessineBrasUn(bLoin, mLoin, true); c.restore(); }
      enTete(() => { c.scale(sens, 1); profilCheveux(c, P, 'arriere'); });
      c.save(); c.filter = 'brightness(.75)'; dessineJambe(sens > 0 ? jG : jD); c.restore();
      dessineJambe(sens > 0 ? jD : jG); dessineBassin();
      if (B_.jupe) { const k1 = jD.K, k2 = jG.K; c.beginPath(); c.moveTo(-40, bassin[1] - 30); c.lineTo(40, bassin[1] - 30); c.lineTo(Math.max(k1[0], k2[0]) + 30, k1[1] - 20); c.lineTo(Math.min(k1[0], k2[0]) - 30, k1[1] - 20); c.closePath(); c.fillStyle = T.colO; c.fill(); trait(c, 4); c.stroke(); }
      dessineCou(); dessineTorse(); dessineSac(); dessineEcharpe();
      enTete(() => { c.scale(sens, 1); P.tourne = 0; teteProfil(c, P); });
    }
  }
  if (dessineBras) {
    if (orient === 'profil') dessineBrasUn(bPres, mPres);
    else for (const [b, mt] of [[bG, pose.mg], [bD, pose.md]]) dessineBrasUn(b, mt);
  }
  c.restore();
  return reperes;
}
function detailsTenueFace(c, C, T, e, h, L, pan) {
  if (C.tenue === 'manteau') {
    trait(c, 3.5); c.beginPath(); c.moveTo(8, 30); c.lineTo(14, L + pan); c.stroke();
    c.fillStyle = T.liseret; c.beginPath(); c.moveTo(-6, 0); c.lineTo(-e * .55, 8); c.lineTo(-4, 110); c.closePath(); c.fill(); trait(c, 3); c.stroke();
    c.fillStyle = '#d8c060'; for (const y of [130, 190, 250]) { c.beginPath(); c.arc(-14, y, 6, 0, 7); c.fill(); }
    trait(c, 4); c.beginPath(); c.moveTo(-e * .9, L * .7); c.lineTo(-20, L * .74); c.moveTo(e * .9, L * .7); c.lineTo(30, L * .74); c.stroke();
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
  const s0 = a.s || 1, evs = [[-1, a.pose || 'repos']], mouv = [];
  for (const e of a.pistes || []) {
    const [te, nom, cible, vit, apres] = e;
    if (!cible) { evs.push([te, nom]); continue; }
    const v = (vit || (nom === 'course' ? 640 : 260)) * s0, dx = cible[0] - x, dy = cible[1] - y, L = Math.hypot(dx, dy), du = Math.max(L / v, .01);
    evs.push([te, nom], [te + du, apres || 'repos']); mouv.push([te, nom, du]);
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
  // orientation : profil pendant les déplacements, sinon piste « orients » ; petit écrasement au demi-tour
  let base = a.orient || 'face', tc = -9;
  for (const [te, n] of a.orients || []) if (te <= t) { base = n; tc = Math.max(tc, te); }
  for (const [te, , du] of mouv) { if (te <= t) tc = Math.max(tc, te); if (te + du <= t) tc = Math.max(tc, te + du); }
  const orient = mouv.some(m => t >= m[0] && t < m[0] + m[2]) ? 'profil' : base;
  const ecrase = .25 + .75 * easeOut(seg(t, tc, tc + .16));
  return { x, y, s: s0, pose, sens, expr, orient, ecrase: tc < 0 ? 1 : ecrase };
}
function dessineActeur(c, a, t, parle, ambiance = {}) {
  const v = evalActeur(a, t);
  personnage(c, a.perso, v.expr, v.x, v.y, v.s, t, v.pose, { sens: v.sens, parle, ...ambiance, tourne: a.tourne !== undefined ? a.tourne : v.sens * .35 });
}
