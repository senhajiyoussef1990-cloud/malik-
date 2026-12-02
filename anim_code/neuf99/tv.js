// Monde du téléviseur, épisode « La mauvaise haleine » : Amérique des années 1920 — l’hôpital, l’agence de réclame, le dictionnaire, la noce, les magazines.
function briques(c, x0, y0, x1, y1, col) {
  F(c, poly([[x0, y0], [x1, y0], [x1, y1], [x0, y1]]), col, 0);
  for (let y = y0 + 4, r = 0; y < y1; y += 18, r++) { ink(c, 1.2, 'rgba(0,0,0,.16)'); c.beginPath(); c.moveTo(x0, y); c.lineTo(x1, y); c.stroke(); for (let x = x0 + (r % 2) * 20; x < x1; x += 40) { c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 18); c.stroke(); } }
}
function paves(c, y0) { c.fillStyle = '#8e8a80'; c.fillRect(0, y0, W, H - y0); for (let y = y0 + 8; y < H; y += 24) for (let x = ((y / 24) % 2) * 22; x < W + 22; x += 44) { const p = ell(x, y, 20, 10); F(c, p, '#a29e94', 1.5); reflet(c, p, x - 6, y - 3, 7, 3, .35, 0); } }
function maison(c, x, w, h, col, k) {
  const top = 520 - h; F(c, poly([[x, 520], [x + w, 520], [x + w, top], [x, top]]), col, 4);
  F(c, poly([[x - 14, top], [x + w + 14, top], [x + w / 2, top - 70]]), GRIS.fonce, 4);
  for (let y = top - 60; y < top; y += 12) { ink(c, 1, 'rgba(255,255,255,.18)'); c.beginPath(); c.moveTo(x + w / 2 - (y - top + 70) * w / 140, y); c.lineTo(x + w / 2 + (y - top + 70) * w / 140, y); c.stroke(); }   // tuiles
  F(c, poly([[x + w * .7, top - 40], [x + w * .7 + 20, top - 40], [x + w * .7 + 20, top - 80], [x + w * .7, top - 80]]), GRIS.moyen, 2);
  for (let r = 0; r < 2; r++) for (let q = 0; q < 2; q++) { const wx = x + 24 + q * (w - 80), wy = top + 30 + r * 100; if (wy > 400) continue; F(c, poly([[wx, wy], [wx + 40, wy], [wx + 40, wy + 60], [wx, wy + 60]]), (k + r + q) % 3 ? GRIS.blanc : '#6a6660', 3); ink(c, 2); c.beginPath(); c.moveTo(wx + 20, wy); c.lineTo(wx + 20, wy + 60); c.stroke();
    for (const sd of [-1, 1]) F(c, poly([[wx + (sd < 0 ? -16 : 40), wy], [wx + (sd < 0 ? 0 : 56), wy], [wx + (sd < 0 ? 0 : 56), wy + 60], [wx + (sd < 0 ? -16 : 40), wy + 60]]), GRIS.fonce, 2); }   // volets
}
// ---------------------------------------------------------------- la place du village
function craieNB(c, pts, u, w) { if (u <= 0) return; const n = Math.max(2, Math.ceil(pts.length * u)); ink(c, w, GRIS.noir); c.beginPath(); c.moveTo(...pts[0]); for (let i = 1; i < n; i++) c.lineTo(...pts[Math.min(i, pts.length - 1)]); c.stroke(); }
// ---------------------------------------------------------------- personnages
function figurant(t, x, v, o = {}) { const tq = step(t); return Object.assign({ x, y: 760, s: .5, t: tq, v, face: 1, look: [.5, 0], blink: ((t + v * .7) % 3.1) < .1 ? 1 : 0, tilt: wob(tq, .4, .03, v), bob: bnc(tq, v * .3) * 2.5, handL: [-80, -420], handR: [80, -420] }, o); }
function marche(P, t, vit = 9) { P.walk = t * vit; P.bob = Math.abs(Math.sin(t * vit)) * 7; return P; }
function dessine(c, P, f) { if (typeof VIVANT_AUTO !== 'undefined' && P.souffle == null && P.t != null) vivant(P, P.t, { phase: (P.x || 0) * .013 + (P.v || 0), parle: [], ecoute: [] }); if (P.souffle != null) { dessineVivant(c, P, f || drawFigurant); return; } c.save(); c.translate(0, -(P.bob || 0)); (f || drawFigurant)(c, P); c.restore(); }
function mainF(P, cote) { const h = cote > 0 ? P.handR : P.handL; return [P.x + h[0] * P.s * (P.face || 1), P.y - (P.bob || 0) + (h[1] + 30) * P.s]; }
function debutFlash(c, t) { if (t < .3) { c.fillStyle = `rgba(255,255,255,${1 - ease(t / .3)})`; c.fillRect(0, 0, W, H); } }
const VEILLEUR = (t, x, o = {}) => figurant(t, x, 3, Object.assign({ chapeau: COIFFE.kepi, s: .5 }, o));
const VOISINE = (t, x, o = {}) => figurant(t, x, 1, Object.assign({ chapeau: COIFFE.foulard, s: .48, tablier: 'blanc' }, o));
const BOULANGER = (t, x, o = {}) => figurant(t, x, 0, Object.assign({ chapeau: COIFFE.toque, tablier: 'blanc', s: .52 }, o));
// le monde N&B avec, par-dessus, le renard et le mouton en couleur (ils entrent dans l'histoire)
function nbEtCouleur(c, t, keys, dessinNB, dessinCouleur) {
  enNoirEtBlanc(c, t, (cc) => { cam(cc, t, keys); dessinNB(cc); });
  c.save(); cam(c, t, keys); dessinCouleur(c); c.restore();
  c.fillStyle = `rgba(255,250,235,${.03 + hash(Math.floor(t * 24)) * .05})`; c.fillRect(0, 0, W, H);
}
function heros(c, R, M) { const t = (R || M).t; if (R) vivantAuto(R, t, 'renard', M ? M.x : null, 0); if (M) vivantAuto(M, t, 'mouton', R ? R.x : null, 1.7); for (const P of [R, M]) if (P) { if (P.souffle != null) dessineVivant(c, P, P === R ? drawRenard : drawMouton); else { c.save(); c.translate(0, -(P.bob || 0)); (P === R ? drawRenard : drawMouton)(c, P); c.restore(); } } }
function herosTV(t, rx, mx) { const R = renardBase(t), M = moutonBase(t); R.x = rx; R.y = 800; R.s = .5; M.x = mx; M.y = 810; M.s = .47; R.look = [rx < mx ? .8 : -.8, 0]; M.look = [rx < mx ? -.8 : .8, 0]; return [R, M]; }
const LUNETTES = (grosses) => (c, hy) => { const r = grosses ? 22 : 15; for (const sd of [-1, 1]) { ink(c, grosses ? 6 : 3, GRIS.noir); c.beginPath(); c.arc(sd * 18, hy - 10, r, 0, 7); c.stroke(); } ink(c, 3, GRIS.noir); c.beginPath(); c.moveTo(-18 + r, hy - 12); c.lineTo(18 - r, hy - 12); c.stroke(); };
function habitBlouse(c, shY) { const b = smooth([[-70, shY + 10], [70, shY + 10], [86, -140], [-86, -140]]); F(c, b, GRIS.blanc, 4); ombre(c, b, -80, 0, 80, 0, .2); F(c, poly([[-18, shY + 8], [18, shY + 8], [0, shY + 80]]), GRIS.fonce, 2); for (const y of [-520, -440, -360, -280]) F(c, ell(0, y, 5, 5), GRIS.moyen, 1.5); F(c, poly([[34, -480], [66, -480], [66, -440], [34, -440]]), GRIS.clair, 2); ink(c, 3, GRIS.noir); c.beginPath(); c.moveTo(44, -490); c.lineTo(44, -462); c.stroke(); }
// ---------------------------------------------------------------- objets N&B
function oeufNB(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); F(c, smooth([[-40, 4], [-34, -20], [-10, -30], [18, -28], [38, -12], [40, 10], [20, 26], [-10, 28], [-32, 20]]), GRIS.blanc, 2.5); F(c, ell(4, -2, 15, 13), GRIS.moyen, 2.5); c.fillStyle = 'rgba(255,255,255,.8)'; c.beginPath(); c.ellipse(-1, -7, 5, 3, -.5, 0, 7); c.fill(); c.restore(); }
function trancheNB(c, x, y, s, rot = 0) { c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); const h = [], b = []; for (let k = 0; k <= 8; k++) { const u = k / 8, xx = -60 + u * 120, w = Math.sin(u * Math.PI * 3) * 6; h.push([xx, -10 + w]); b.unshift([xx, 10 + w]); } F(c, smooth(h.concat(b)), GRIS.fonce, 2.5); ink(c, 3.5, GRIS.clair); c.beginPath(); for (let k = 0; k <= 8; k++) { const u = k / 8, xx = -56 + u * 112, w = Math.sin(u * Math.PI * 3) * 6; k ? c.lineTo(xx, w) : c.moveTo(xx, w); } c.stroke(); c.restore(); }
function assietteNB(c, x, y, s, menu, fumee = 0) {
  c.save(); c.translate(x, y); c.scale(s, s); F(c, ell(0, 0, 120, 44), GRIS.blanc, 3); ink(c, 2.5, GRIS.moyen); c.beginPath(); c.ellipse(0, 0, 108, 38, 0, 0, 7); c.stroke();
  if (menu === 'copieux') { trancheNB(c, -36, -10, .5, -.2); trancheNB(c, -26, 8, .5, -.05); oeufNB(c, 44, -6, .72); oeufNB(c, 30, 14, .62); }
  else { F(c, smooth([[-60, 10], [-56, -16], [0, -26], [56, -16], [60, 10], [0, 18]]), GRIS.clair, 3); ink(c, 1.5, 'rgba(0,0,0,.3)'); for (let k = -2; k <= 2; k++) { c.beginPath(); c.moveTo(k * 20 - 6, -14); c.lineTo(k * 20 + 6, 4); c.stroke(); } }   // un morceau de pain
  if (fumee) for (let k = 0; k < 3; k++) { const u = (fumee * .6 + k * .33) % 1; ink(c, 3, `rgba(255,255,255,${.6 * (1 - u)})`); c.beginPath(); c.moveTo(-20 + k * 24, -30 - u * 70); c.bezierCurveTo(-36 + k * 24, -56 - u * 70, -4 + k * 24, -72 - u * 70, -20 + k * 24, -96 - u * 70); c.stroke(); }
  c.restore();
}
function tasseNB(c, x, y, s, fumee = 0) { c.save(); c.translate(x, y); c.scale(s, s); F(c, ell(0, 6, 40, 10), GRIS.blanc, 2); F(c, smooth([[-26, -36], [26, -36], [22, 0], [-22, 0]]), GRIS.blanc, 3); F(c, ell(0, -36, 26, 6), GRIS.noir, 2); ink(c, 5, GRIS.blanc); c.beginPath(); c.arc(30, -20, 10, -1.4, 1.4); c.stroke(); if (fumee) for (let k = 0; k < 2; k++) { const u = (fumee * .7 + k * .5) % 1; ink(c, 2.5, `rgba(255,255,255,${.7 * (1 - u)})`); c.beginPath(); c.moveTo(-6 + k * 12, -44 - u * 50); c.quadraticCurveTo(-16 + k * 12, -60 - u * 50, -6 + k * 12, -80 - u * 50); c.stroke(); } c.restore(); }
function calendrier(c, x, y, s, annee, mois = 'AVRIL') { c.save(); c.translate(x, y); c.scale(s, s); F(c, poly([[-60, -80], [60, -80], [60, 80], [-60, 80]]), GRIS.blanc, 3); F(c, poly([[-60, -80], [60, -80], [60, -44], [-60, -44]]), GRIS.noir, 2); c.textAlign = 'center'; c.fillStyle = GRIS.blanc; c.font = 'bold 18px Georgia'; c.fillText(mois, 0, -56); c.fillStyle = GRIS.noir; c.font = 'bold 50px Georgia'; c.fillText(String(annee), 0, 24); ink(c, 1, 'rgba(0,0,0,.3)'); for (let r = 0; r < 3; r++) { c.beginPath(); c.moveTo(-46, 44 + r * 12); c.lineTo(46, 44 + r * 12); c.stroke(); } F(c, ell(0, -86, 6, 6), GRIS.fonce, 2); c.restore(); }
function telephone(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); F(c, ell(0, 0, 34, 10), GRIS.noir, 2); F(c, poly([[-6, 0], [6, 0], [5, -110], [-5, -110]]), GRIS.noir, 2); F(c, smooth([[-18, -110], [18, -110], [14, -134], [-14, -134]]), GRIS.noir, 2); F(c, poly([[24, -70], [34, -70], [36, -40], [22, -40]]), GRIS.noir, 2); ink(c, 3, GRIS.noir); c.beginPath(); c.moveTo(0, -60); c.quadraticCurveTo(40, -30, 28, -40); c.stroke(); c.restore(); }
function enveloppe(c, x, y, s, rot = 0, oui = 0) { c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); F(c, poly([[-50, -32], [50, -32], [50, 32], [-50, 32]]), GRIS.blanc, 2.5); ink(c, 2, GRIS.moyen); c.beginPath(); c.moveTo(-50, -32); c.lineTo(0, 6); c.lineTo(50, -32); c.stroke(); F(c, poly([[26, -26], [44, -26], [44, -8], [26, -8]]), GRIS.clair, 1.5); if (oui) { c.save(); c.rotate(-.2); c.globalAlpha = oui; ink(c, 4, GRIS.noir); c.strokeRect(-36, -6, 64, 30); c.font = 'bold 24px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.noir; c.fillText('OUI', -4, 18); c.restore(); } c.restore(); }
// la une : « LES MÉDECINS RECOMMANDENT UN PETIT-DÉJEUNER COPIEUX »
function uneJournal(c, x, y, s, o = {}) {
  c.save(); c.translate(x, y); c.rotate(o.rot || 0); c.scale(s, s);
  F(c, poly([[-200, -270], [200, -270], [200, 270], [-200, 270]]), GRIS.blanc, 4); ombre(c, poly([[-200, -270], [200, -270], [200, 270], [-200, 270]]), -200, -270, 200, 270, .15);
  c.textAlign = 'center'; c.fillStyle = GRIS.noir; c.font = 'bold 40px Georgia'; c.fillText('THE DAILY NEWS', 0, -222); F(c, poly([[-186, -206], [186, -206], [186, -200], [-186, -200]]), GRIS.noir, 0);
  c.font = 'italic 13px Georgia'; c.fillText('New York — édition du matin — 1925', 0, -184);
  const u = o.titre == null ? 1 : o.titre, lignes = ['LES MÉDECINS', 'RECOMMANDENT UN', 'PETIT-DÉJEUNER', 'COPIEUX !']; c.font = 'bold 34px Georgia';
  lignes.forEach((l, k) => { const v = clamp(u * 4 - k); if (v > 0) { c.save(); c.globalAlpha = v; c.fillText(l, 0, -128 + k * 46); c.restore(); } });
  c.font = 'italic bold 18px Georgia'; c.fillText('« 4 500 docteurs sur 5 000 l’affirment »', 0, 70);
  F(c, poly([[-180, 90], [-10, 90], [-10, 240], [-180, 240]]), GRIS.clair, 2); if (o.photo !== false) { assietteNB(c, -95, 180, .62, 'copieux'); }
  ink(c, 1.2, 'rgba(0,0,0,.35)'); for (let r = 0; r < 10; r++) { c.beginPath(); c.moveTo(10, 96 + r * 15); c.lineTo(184, 96 + r * 15); c.stroke(); }
  c.restore();
}
// la carte du pays : des assiettes qui apparaissent de ville en ville
const VILLES = [[260, 300], [380, 420], [520, 330], [640, 460], [760, 300], [840, 420], [330, 560], [600, 580], [900, 250], [460, 200], [720, 560], [200, 440]];
function carteNB(c, t, u) {
  c.fillStyle = GRIS.clair; c.fillRect(0, 0, W, H);
  const pays = smooth([[120, 260], [260, 180], [500, 170], [760, 180], [960, 160], [990, 300], [930, 420], [960, 560], [820, 640], [640, 610], [520, 690], [380, 610], [200, 600], [110, 470]]);
  F(c, pays, GRIS.blanc, 5); ombre(c, pays, 120, 160, 990, 690, .15); ink(c, 1.4, 'rgba(0,0,0,.2)'); c.setLineDash([6, 6]); for (const xx of [300, 500, 700, 860]) { c.beginPath(); c.moveTo(xx, 170); c.lineTo(xx + 30, 660); c.stroke(); } c.setLineDash([]);
  c.font = 'bold 30px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.noir; c.fillText('ÉTATS-UNIS — 1925', 540, 90);
  VILLES.forEach(([x, y], k) => { const v = clamp(u * VILLES.length - k); if (v <= 0) return; const p = v < 1 ? 1 + Math.sin(v * Math.PI) * .4 : 1; F(c, ell(x, y + 16, 8, 3), 'rgba(0,0,0,.3)', 0); assietteNB(c, x, y, .55 * p * Math.min(1, v * 2), 'copieux'); });
}
// le schéma : VENDEUR → BLOUSE → PUBLIC
function schemaNB(c, t, u, cache = 0) {
  c.fillStyle = GRIS.clair; c.fillRect(0, 0, W, H);
  const pos = [[200, 400], [540, 400], [880, 400]], noms = ['LE VENDEUR', 'LE MÉDECIN', 'LE PUBLIC'];
  pos.forEach(([x, y], k) => { const v = ease(clamp(u * 3 - k)); if (v <= 0) return; c.save(); c.globalAlpha = v; F(c, ell(x, y, 120, 120), GRIS.blanc, 5);
    if (k === 0) { trancheNB(c, x, y - 10, .9, -.1); trancheNB(c, x, y + 20, .9, .05); }
    if (k === 1) { const b = smooth([[x - 56, y - 70], [x + 56, y - 70], [x + 70, y + 80], [x - 70, y + 80]]); F(c, b, GRIS.blanc, 4); F(c, poly([[x - 16, y - 70], [x + 16, y - 70], [x, y]]), GRIS.fonce, 2); for (const yy of [y + 10, y + 40]) F(c, ell(x, yy, 5, 5), GRIS.moyen, 1.5); ink(c, 5, GRIS.noir); c.beginPath(); c.moveTo(x - 30, y - 64); c.quadraticCurveTo(x - 40, y + 10, x - 10, y + 20); c.stroke(); F(c, ell(x - 10, y + 24, 9, 9), GRIS.fonce, 2); }
    if (k === 2) for (let q = 0; q < 5; q++) { const px = x - 70 + q * 35, py = y + 20 + (q % 2) * 16; F(c, ell(px, py - 40, 15, 17), GRIS.peau, 2.5); F(c, smooth([[px - 20, py - 18], [px + 20, py - 18], [px + 24, py + 30], [px - 24, py + 30]]), [GRIS.fonce, GRIS.moyen][q % 2], 2.5); }
    c.font = 'bold 28px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.noir; c.fillText(noms[k], x, y + 170); c.restore(); });
  for (let k = 0; k < 2; k++) { const v = clamp(u * 3 - k - .8); if (v <= 0) continue; const x0 = pos[k][0] + 130, x1 = lerp(x0, pos[k + 1][0] - 130, v); ink(c, 8, GRIS.noir); c.beginPath(); c.moveTo(x0, 400); c.lineTo(x1, 400); c.stroke(); if (v > .9) F(c, poly([[x1, 384], [x1 + 24, 400], [x1, 416]]), GRIS.noir, 0); }
  if (cache > 0) { c.save(); c.globalAlpha = cache; F(c, ell(200, 400, 128, 128), 'rgba(28,26,24,.72)', 0); c.font = 'italic bold 30px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.blanc; c.fillText('caché', 200, 410); c.restore(); }
}
// ---------------------------------------------------------------- la cuisine d'une famille (o.menu : 'leger' | 'copieux' ; o.annee)
let _cuisNB = null;
function fondCuisine() {
  const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const c = cv.getContext('2d');
  c.fillStyle = '#d8d4ca'; c.fillRect(0, 0, W, 430); for (let x = 0; x < W; x += 36) { c.fillStyle = (x / 36) % 2 ? 'rgba(0,0,0,.06)' : 'rgba(255,255,255,.12)'; c.fillRect(x, 0, 18, 430); }   // papier peint rayé
  for (let y = 430; y < 640; y += 30) for (let x = ((y - 430) / 30 % 2) * 30; x < W; x += 60) F(c, poly([[x, y], [x + 30, y], [x + 30, y + 30], [x, y + 30]]), (x / 30 + y / 30) % 2 ? GRIS.blanc : GRIS.clair, .8);   // carrelage
  F(c, poly([[0, 424], [W, 424], [W, 436], [0, 436]]), GRIS.fonce, 2);
  c.fillStyle = '#7e7a70'; c.fillRect(0, 640, W, H - 640); for (let y = 650; y < H; y += 26) { ink(c, 1.4, 'rgba(0,0,0,.3)'); c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); }
  // fenêtre avec rideaux bonne femme
  F(c, poly([[620, 90], [860, 90], [860, 380], [620, 380]]), GRIS.blanc, 6); const ciel = c.createLinearGradient(0, 100, 0, 370); ciel.addColorStop(0, '#f8f8f4'); ciel.addColorStop(1, '#c8c6be'); c.fillStyle = ciel; c.fillRect(632, 102, 216, 266);
  for (const [x, h] of [[640, 120], [700, 80], [770, 140], [820, 100]]) F(c, poly([[x, 368], [x + 50, 368], [x + 50, 368 - h], [x, 368 - h]]), GRIS.moyen, 1.5);   // immeubles au loin
  ink(c, 6, GRIS.blanc); c.beginPath(); c.moveTo(740, 100); c.lineTo(740, 370); c.moveTo(630, 235); c.lineTo(850, 235); c.stroke();
  for (const sd of [-1, 1]) { const x = sd < 0 ? 612 : 868; F(c, smooth([[x, 80], [x - sd * 70, 80], [x - sd * 40, 240], [x - sd * 70, 390], [x, 390]]), GRIS.blanc, 3); ink(c, 1.2, 'rgba(0,0,0,.25)'); for (let k = 1; k < 4; k++) { c.beginPath(); c.moveTo(x - sd * k * 15, 84); c.quadraticCurveTo(x - sd * (k * 10 + 10), 240, x - sd * k * 15, 386); c.stroke(); } }
  F(c, poly([[596, 70], [884, 70], [884, 86], [596, 86]]), GRIS.fonce, 2);
  // cuisinière en fonte, à gauche
  F(c, poly([[30, 640], [300, 640], [300, 420], [30, 420]]), GRIS.noir, 5); F(c, poly([[20, 420], [310, 420], [310, 400], [20, 400]]), GRIS.fonce, 4);
  for (const x of [90, 230]) { F(c, ell(x, 402, 46, 8), GRIS.fonce, 2.5); } F(c, poly([[60, 470], [270, 470], [270, 590], [60, 590]]), GRIS.fonce, 3); F(c, ell(165, 530, 26, 26), GRIS.moyen, 3); ink(c, 3, GRIS.clair); c.beginPath(); c.moveTo(120, 480); c.lineTo(210, 480); c.stroke();
  F(c, poly([[150, 400], [180, 400], [180, 60], [150, 60]]), GRIS.noir, 3);   // tuyau du poêle
  // étagère avec pots
  F(c, poly([[330, 250], [560, 250], [560, 262], [330, 262]]), GRIS.fonce, 3); for (let k = 0; k < 5; k++) F(c, smooth([[350 + k * 44, 250], [346 + k * 44, 212], [384 + k * 44, 212], [380 + k * 44, 250]]), [GRIS.blanc, GRIS.moyen, GRIS.clair][k % 3], 2.5);
  return cv;
}
function chaise(c, x, y, sd) { F(c, poly([[x - 40, y - 150], [x + 40, y - 150], [x + 40, y - 136], [x - 40, y - 136]]), GRIS.fonce, 3); for (const dx of [-36, 36]) { ink(c, 7, GRIS.noir); c.beginPath(); c.moveTo(x + dx, y - 136); c.lineTo(x + dx, y); c.stroke(); } ink(c, 7, GRIS.noir); c.beginPath(); c.moveTo(x - sd * 36, y - 150); c.lineTo(x - sd * 40, y - 330); c.moveTo(x - sd * 36 + 0, y - 260); c.lineTo(x - sd * 36 + sd * 0, y - 260); c.stroke(); F(c, poly([[x - sd * 34, y - 320], [x - sd * 44, y - 320], [x - sd * 44, y - 200], [x - sd * 34, y - 200]]), GRIS.fonce, 2); }
function tableNB(c, x, y, w) {
  const nappe = poly([[x - w, y], [x + w, y], [x + w + 20, y + 120], [x - w - 20, y + 120]]); F(c, nappe, GRIS.blanc, 4);
  c.save(); c.clip(nappe); for (let xx = x - w - 30; xx < x + w + 30; xx += 28) { c.fillStyle = 'rgba(0,0,0,.14)'; c.fillRect(xx, y, 14, 130); } for (let yy = y; yy < y + 130; yy += 28) { c.fillStyle = 'rgba(0,0,0,.1)'; c.fillRect(x - w - 30, yy, 2 * w + 60, 14); } c.restore(); ink(c, 4); c.stroke(nappe);
  for (const dx of [-w + 20, w - 20]) { ink(c, 10, GRIS.noir); c.beginPath(); c.moveTo(x + dx, y + 120); c.lineTo(x + dx, y + 250); c.stroke(); }
}
// o.menu 'leger'|'copieux', o.annee, o.pere/o.mere : objets « figurant » (ou false), o.fumee
function cuisineNB(c, t, o = {}) {
  if (!_cuisNB) _cuisNB = fondCuisine(); c.drawImage(_cuisNB, 0, 0);
  calendrier(c, 960, 200, .9, o.annee || 1925);
  F(c, ell(450, 150, 40, 40), GRIS.blanc, 4); ink(c, 3); const a = t * .2; c.beginPath(); c.moveTo(450, 150); c.lineTo(450 + Math.sin(a) * 26, 150 - Math.cos(a) * 26); c.moveTo(450, 150); c.lineTo(462, 128); c.stroke();   // pendule
  if (o.poele) { F(c, ell(90, 396, 54, 12), GRIS.noir, 3); ink(c, 8, GRIS.noir); c.beginPath(); c.moveTo(140, 396); c.lineTo(220, 380); c.stroke(); if (o.menu === 'copieux') { trancheNB(c, 80, 388, .4); oeufNB(c, 104, 390, .4); } for (let k = 0; k < 3; k++) { const u = (t * .7 + k * .33) % 1; ink(c, 3, `rgba(255,255,255,${.6 * (1 - u)})`); c.beginPath(); c.moveTo(70 + k * 20, 380 - u * 90); c.quadraticCurveTo(56 + k * 20, 340 - u * 90, 70 + k * 20, 300 - u * 90); c.stroke(); } }
  chaise(c, 360, 760, -1); chaise(c, 820, 760, 1);
  if (o.pere) dessine(c, o.pere); if (o.mere) dessine(c, o.mere);
  tableNB(c, 590, 600, 230);
  const fm = o.fumee == null ? t : o.fumee;
  assietteNB(c, 470, 610, .7, o.menu, o.menu === 'copieux' ? fm : 0); assietteNB(c, 710, 610, .7, o.menu, o.menu === 'copieux' ? fm + .5 : 0);
  tasseNB(c, 560, 600, .7, fm); tasseNB(c, 630, 604, .7, fm + .3);
  if (o.menu !== 'copieux') { F(c, smooth([[540, 640], [550, 614], [640, 614], [650, 640]]), GRIS.clair, 3); }   // la corbeille de pain
  else { F(c, poly([[560, 640], [640, 640], [636, 600], [564, 600]]), GRIS.fonce, 2.5); for (let k = 0; k < 3; k++) oeufNB(c, 574 + k * 26, 600, .3); }
  if (o.journal) uneJournal(c, o.journal[0], o.journal[1], o.journal[2], { rot: o.journal[3] || 0, photo: true });
}
// ---------------------------------------------------------------- le bureau de la salaison
let _burNB = null;
function cochonNB(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); F(c, ell(0, 0, 80, 54), GRIS.blanc, 3); F(c, ell(70, -10, 32, 28), GRIS.blanc, 3); F(c, ell(96, -6, 12, 10), GRIS.clair, 2); for (const dy of [-10, -2]) F(c, ell(98, dy, 2.5, 3), GRIS.noir, 0); F(c, ell(70, -22, 4, 4), GRIS.noir, 0); F(c, poly([[56, -34], [68, -54], [76, -32]]), GRIS.clair, 2); for (const dx of [-50, -20, 20, 50]) F(c, poly([[dx - 8, 44], [dx + 8, 44], [dx + 8, 70], [dx - 8, 70]]), GRIS.blanc, 2); ink(c, 3); c.beginPath(); c.moveTo(-80, -6); c.bezierCurveTo(-100, -20, -110, 10, -94, 4); c.stroke(); c.restore(); }
function fondBureau() {
  const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const c = cv.getContext('2d');
  c.fillStyle = '#cfcac0'; c.fillRect(0, 0, W, 640); F(c, poly([[0, 440], [W, 440], [W, 640], [0, 640]]), GRIS.moyen, 0); for (let x = 0; x < W; x += 90) { const p = poly([[x + 8, 456], [x + 82, 456], [x + 82, 624], [x + 8, 624]]); F(c, p, '#9a968c', 2); }
  F(c, poly([[0, 432], [W, 432], [W, 446], [0, 446]]), GRIS.fonce, 2);
  c.fillStyle = '#6e6a62'; c.fillRect(0, 640, W, H - 640); for (let y = 650; y < H; y += 26) { ink(c, 1.4, 'rgba(0,0,0,.3)'); c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); }
  // fenêtre : l'usine et ses cheminées
  F(c, poly([[60, 80], [330, 80], [330, 380], [60, 380]]), GRIS.fonce, 6); c.fillStyle = '#ecebe6'; c.fillRect(72, 92, 246, 276);
  F(c, poly([[80, 368], [310, 368], [310, 270], [250, 300], [250, 270], [190, 300], [190, 270], [130, 300], [130, 270], [80, 300]]), GRIS.moyen, 2);
  for (const x of [110, 260]) F(c, poly([[x, 300], [x + 22, 300], [x + 18, 160], [x + 4, 160]]), GRIS.fonce, 2);
  ink(c, 6, GRIS.fonce); c.beginPath(); c.moveTo(195, 90); c.lineTo(195, 370); c.moveTo(70, 230); c.lineTo(320, 230); c.stroke();
  // l'enseigne et l'affiche du cochon
  F(c, poly([[400, 60], [760, 60], [760, 130], [400, 130]]), GRIS.noir, 4); c.font = 'bold 34px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.blanc; c.fillText('BACON SUPRÊME', 580, 108);
  F(c, poly([[430, 160], [600, 160], [600, 380], [430, 380]]), GRIS.blanc, 4); cochonNB(c, 505, 270, .7); c.font = 'bold 18px Georgia'; c.fillStyle = GRIS.noir; c.fillText('LE MEILLEUR', 515, 355);
  // la porte à droite
  F(c, poly([[880, 160], [1040, 160], [1040, 640], [880, 640]]), GRIS.fonce, 5); F(c, poly([[900, 190], [1020, 190], [1020, 330], [900, 330]]), GRIS.clair, 3); c.font = 'italic bold 16px Georgia'; c.fillStyle = GRIS.noir; c.fillText('DIRECTION', 960, 268); F(c, ell(1012, 420, 9, 9), GRIS.clair, 2);
  return cv;
}
function tableauVentes(c, x, y, s, u) {                        // le graphique des ventes : plat (u=0) → s'envole (u=1)
  c.save(); c.translate(x, y); c.scale(s, s);
  for (const sd of [-1, 1]) { ink(c, 6, GRIS.noir); c.beginPath(); c.moveTo(sd * 80, 150); c.lineTo(sd * 60, -150); c.stroke(); }
  F(c, poly([[-120, -170], [120, -170], [120, 90], [-120, 90]]), GRIS.blanc, 4); c.font = 'bold 20px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.noir; c.fillText('VENTES', 0, -140);
  ink(c, 3, GRIS.noir); c.beginPath(); c.moveTo(-96, -116); c.lineTo(-96, 60); c.lineTo(100, 60); c.stroke();
  const pts = []; for (let k = 0; k <= 8; k++) { const xx = -90 + k * 23, yy = 20 + Math.sin(k * 1.7) * 6 - (k > 4 ? (k - 4) * 34 * u : 0); pts.push([xx, yy]); }
  ink(c, 5, GRIS.noir); c.beginPath(); pts.forEach(([xx, yy], k) => k ? c.lineTo(xx, yy) : c.moveTo(xx, yy)); c.stroke();
  if (u > .9) F(c, poly([[pts[8][0] - 10, pts[8][1] + 4], [pts[8][0] + 14, pts[8][1] - 14], [pts[8][0] + 2, pts[8][1] + 16]]), GRIS.noir, 0);
  c.restore();
}
function bureauNB(c, t, o = {}) {
  if (!_burNB) _burNB = fondBureau(); c.drawImage(_burNB, 0, 0);
  tableauVentes(c, 740, 360, .9, o.ventes || 0);
  if (o.porte) { c.save(); F(c, poly([[880, 160], [880 + 160 * (1 - o.porte), 160 - 10 * o.porte], [880 + 160 * (1 - o.porte), 650 + 10 * o.porte], [880, 640]]), GRIS.noir, 3); c.restore(); }
  if (o.derriere) o.derriere(c);
  // le bureau
  F(c, poly([[200, 600], [640, 600], [660, 620], [180, 620]]), GRIS.fonce, 4); F(c, poly([[200, 620], [640, 620], [640, 760], [200, 760]]), '#4a4640', 4); for (const y of [650, 700]) { ink(c, 2, GRIS.moyen); c.strokeRect(220, y, 140, 40); F(c, ell(290, y + 20, 6, 4), GRIS.clair, 1); }
  telephone(c, 260, 600, .8); for (let k = 0; k < 4; k++) F(c, poly([[420 + k * 3, 600 - k * 6], [560 + k * 3, 600 - k * 6], [560 + k * 3, 594 - k * 6], [420 + k * 3, 594 - k * 6]]), GRIS.blanc, 1.5);
  F(c, poly([[580, 600], [620, 600], [620, 540], [580, 540]]), GRIS.clair, 2.5); trancheNB(c, 600, 530, .3, -.3);
  if (o.feuille) { c.save(); c.translate(o.feuille[0], o.feuille[1]); c.rotate(-.06); F(c, poly([[-90, -60], [90, -60], [90, 60], [-90, 60]]), GRIS.blanc, 3); c.font = 'bold 22px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.noir; c.fillText('« Mangez du BACON »', 0, -6); if (o.rature) { ink(c, 7, GRIS.noir); const r = clamp(o.rature); c.beginPath(); c.moveTo(-84, -16); c.lineTo(-84 + 170 * r, 6); c.moveTo(-84, 8); c.lineTo(-84 + 170 * r, -20); c.stroke(); } c.font = 'italic 16px Georgia'; c.fillText(o.rature > .9 ? '→ parler de SANTÉ' : '', 0, 38); c.restore(); }
}
// ---------------------------------------------------------------- le cabinet du médecin
let _cabNB = null;
function fondCabinet() {
  const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const c = cv.getContext('2d');
  c.fillStyle = '#dcd8cf'; c.fillRect(0, 0, W, 640); briques(c, 0, 440, W, 640, '#bdb8ad');
  F(c, poly([[0, 432], [W, 432], [W, 446], [0, 446]]), GRIS.fonce, 2); c.fillStyle = '#76726a'; c.fillRect(0, 640, W, H - 640); for (let y = 650; y < H; y += 26) { ink(c, 1.4, 'rgba(0,0,0,.3)'); c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); }
  // bibliothèque
  F(c, poly([[40, 90], [320, 90], [320, 640], [40, 640]]), GRIS.fonce, 5); for (let r = 0; r < 4; r++) { const y = 130 + r * 120; F(c, poly([[52, y + 90], [308, y + 90], [308, y + 100], [52, y + 100]]), GRIS.noir, 2); for (let k = 0; k < 11; k++) { const h = 60 + hash(r * 11 + k) * 26; F(c, poly([[58 + k * 22, y + 90], [76 + k * 22, y + 90], [76 + k * 22, y + 90 - h], [58 + k * 22, y + 90 - h]]), [GRIS.blanc, GRIS.clair, GRIS.moyen][(r + k) % 3], 1.5); } }
  // diplômes encadrés
  for (const [x, y] of [[470, 150], [640, 150]]) { F(c, poly([[x - 70, y - 50], [x + 70, y - 50], [x + 70, y + 50], [x - 70, y + 50]]), GRIS.fonce, 6); F(c, poly([[x - 58, y - 38], [x + 58, y - 38], [x + 58, y + 38], [x - 58, y + 38]]), GRIS.blanc, 1.5); c.font = 'italic bold 16px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.noir; c.fillText('Doctorat', x, y - 6); ink(c, 1.2); c.beginPath(); c.moveTo(x - 40, y + 14); c.lineTo(x + 40, y + 14); c.stroke(); F(c, ell(x + 34, y + 26, 9, 9), GRIS.moyen, 1.5); }
  // planche d'anatomie et toise
  F(c, poly([[780, 80], [940, 80], [940, 380], [780, 380]]), GRIS.blanc, 4); F(c, ell(860, 130, 26, 30), GRIS.clair, 2.5); F(c, smooth([[820, 170], [900, 170], [910, 300], [810, 300]]), GRIS.clair, 2.5); ink(c, 2, GRIS.noir); for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(830, 190 + k * 24); c.quadraticCurveTo(860, 200 + k * 24, 890, 190 + k * 24); c.stroke(); }
  c.font = 'bold 14px Georgia'; c.fillStyle = GRIS.noir; c.fillText('ANATOMIE', 860, 360);
  return cv;
}
function cabinetNB(c, t, o = {}) {
  if (!_cabNB) _cabNB = fondCabinet(); c.drawImage(_cabNB, 0, 0);
  if (o.derriere) o.derriere(c);
  F(c, poly([[360, 600], [880, 600], [900, 620], [340, 620]]), GRIS.fonce, 4); F(c, poly([[360, 620], [880, 620], [880, 760], [360, 760]]), '#4a4640', 4);   // bureau
  ink(c, 5, GRIS.noir); c.beginPath(); c.moveTo(420, 598); c.bezierCurveTo(440, 560, 500, 560, 520, 596); c.stroke(); F(c, ell(522, 596, 12, 8), GRIS.moyen, 2);   // stéthoscope
  F(c, poly([[560, 600], [600, 600], [600, 560], [560, 560]]), GRIS.noir, 2); ink(c, 3, GRIS.noir); c.beginPath(); c.moveTo(590, 560); c.lineTo(620, 500); c.stroke();   // encrier + plume
  const n = Math.floor(o.lettres || 0); for (let k = 0; k < Math.min(n, 18); k++) enveloppe(c, 720 + (k % 2) * 6, 590 - k * 10, .9, (hash(k) - .5) * .1);
  const m = Math.floor(o.oui || 0); for (let k = 0; k < Math.min(m, 18); k++) enveloppe(c, 820 + (k % 2) * 6, 590 - k * 10, .9, (hash(k + 3) - .5) * .1, 1);
}
// ---------------------------------------------------------------- personnages
const CHARCUTIER = (t, x, o = {}) => figurant(t, x, 0, Object.assign({ s: .54, y: 780, tablier: 'taches', chapeau: (c, hy) => { F(c, ell(0, hy - 58, 60, 9), GRIS.blanc, 3); F(c, poly([[-40, hy - 60], [40, hy - 60], [36, hy - 92], [-36, hy - 92]]), GRIS.blanc, 3); } }, o));
const BERNAYS = (t, x, o = {}) => { const tq = step(t); return Object.assign({ x, y: 780, s: .48, t: tq, face: -1, look: [.6, 0], blink: (t % 3.3) < .1 ? 1 : 0, tilt: wob(tq, .4, .03), bob: bnc(tq, .4) * 2.5, chapeau: true }, o); };
const DOCTEUR = (t, x, o = {}) => figurant(t, x, 3, Object.assign({ s: .5, y: 780, face: -1, habit: habitBlouse, chapeau: LUNETTES(false) }, o));
const MERE = (t, x, o = {}) => figurant(t, x, 1, Object.assign({ s: .48, y: 790, tablier: 'blanc', chapeau: COIFFE.foulard }, o));
const PERE = (t, x, o = {}) => figurant(t, x, 2, Object.assign({ s: .5, y: 790, teteNue: true }, o));
// le fond « années folles » derrière le titre de l'époque
function plaqueEpoque(c, txt, a) { if (a <= 0) return; c.save(); c.globalAlpha = a; F(c, poly([[290, 690], [790, 690], [790, 770], [290, 770]]), GRIS.noir, 4); ink(c, 2, GRIS.blanc); c.strokeRect(300, 700, 480, 60); c.font = 'italic bold 34px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.blanc; c.fillText(txt, 540, 742); c.restore(); }
function etiquette(c, x, y, txt, s = 1, rot = 0) { c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); F(c, poly([[-46, -20], [40, -20], [52, 0], [40, 20], [-46, 20]]), GRIS.blanc, 2.5); F(c, ell(-34, 0, 4, 4), GRIS.fonce, 1); c.font = 'bold 20px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.noir; c.fillText(txt, 4, 7); c.restore(); }
function projecteur2(c, x, a) { if (a <= 0) return; const g = c.createRadialGradient(x, 80, 10, x, 500, 300); g.addColorStop(0, `rgba(255,255,255,${.55 * a})`); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(x - 30, 60); c.lineTo(x + 30, 60); c.lineTo(x + 220, 560); c.lineTo(x - 220, 560); c.fill(); F(c, ell(x, 540, 200, 20), `rgba(255,255,255,${.3 * a})`, 0); }
// ================================================================ ÉPISODE HALEINE
// ---------------------------------------------------------------- l'étiquette de prix (noir et blanc)
function prixNB(c, x, y, txt, s = 1, rot = 0, o = {}) { c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); F(c, poly([[-56, -26], [48, -26], [62, 0], [48, 26], [-56, 26]]), o.fond || GRIS.blanc, 2.5); F(c, ell(-44, 0, 4, 4), GRIS.fonce, 1); c.font = `bold ${o.taille || 24}px Georgia`; c.textAlign = 'center'; c.fillStyle = GRIS.noir; c.fillText(txt, 4, 9); c.restore(); }
// l'épicerie du village : comptoir, balance, bocaux, sacs, étagères étiquetées
const PRIX_RONDS = ['1 F', '2 F', '10 F', '5 F', '1 F', '3 F'], PRIX_NEUF = ['0,99 F', '1,99 F', '9,99 F', '4,99 F', '0,99 F', '2,99 F'];
function fondEpicerie() { const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const c = cv.getContext('2d'); c.fillStyle = '#d6d2c8'; c.fillRect(0, 0, W, 620); for (let x = 0; x < W; x += 90) { ink(c, 2, 'rgba(0,0,0,.1)'); c.beginPath(); c.moveTo(x, 0); c.lineTo(x, 620); c.stroke(); } c.fillStyle = '#7a766e'; c.fillRect(0, 620, W, H - 620); for (let x = 0; x < W; x += 70) { ink(c, 1.4, 'rgba(0,0,0,.2)'); c.beginPath(); c.moveTo(x, 620); c.lineTo(x - 40, H); c.stroke(); }
  F(c, poly([[330, 24], [750, 24], [750, 90], [330, 90]]), GRIS.noir, 4); c.font = 'bold 36px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.blanc; c.fillText('ÉPICERIE', 540, 72);
  for (let r = 0; r < 3; r++) { F(c, poly([[60, 220 + r * 120], [1020, 220 + r * 120], [1020, 232 + r * 120], [60, 232 + r * 120]]), GRIS.fonce, 2); for (let k = 0; k < 6; k++) { const x = 110 + k * 160; if (r === 0) { F(c, smooth([[x - 30, 220], [x + 30, 220], [x + 34, 150], [x + 20, 140], [x - 20, 140], [x - 34, 150]]), 'rgba(235,235,232,.85)', 2.5); F(c, poly([[x - 22, 140], [x + 22, 140], [x + 22, 128], [x - 22, 128]]), GRIS.moyen, 2); for (let j = 0; j < 5; j++) F(c, ell(x - 16 + j * 8, 200 - (j % 2) * 10, 6, 6), GRIS.fonce, 0); } else if (r === 1) { for (let j = 0; j < 3; j++) F(c, poly([[x - 40 + j * 28, 340], [x - 18 + j * 28, 340], [x - 18 + j * 28, 280], [x - 40 + j * 28, 280]]), j % 2 ? GRIS.clair : GRIS.blanc, 2); } else { for (let j = 0; j < 4; j++) F(c, ell(x - 30 + j * 20, 446, 10, 14), GRIS.moyen, 2); } } }
  // sacs de toile au sol et le comptoir
  for (const [x, w] of [[90, 70], [180, 60]]) { F(c, smooth([[x - w, 760], [x + w, 760], [x + w - 10, 640], [x - w + 10, 640]]), '#c4c0b4', 3); F(c, ell(x, 640, w - 10, 12), '#9a968a', 2); c.font = 'bold 18px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.noir; c.fillText(x < 150 ? 'RIZ' : 'SUCRE', x, 710); }
  F(c, poly([[330, 560], [1000, 560], [1020, 590], [310, 590]]), GRIS.fonce, 4); F(c, poly([[320, 590], [1010, 590], [1010, 770], [320, 770]]), '#4a4640', 4); for (let k = 0; k < 3; k++) F(c, poly([[360 + k * 220, 610], [540 + k * 220, 610], [540 + k * 220, 750], [360 + k * 220, 750]]), '#5a564e', 2);
  // la balance à plateaux
  ink(c, 4, GRIS.noir); c.beginPath(); c.moveTo(860, 560); c.lineTo(860, 470); c.moveTo(790, 470); c.lineTo(930, 470); c.stroke(); for (const x of [790, 930]) { ink(c, 2, GRIS.noir); c.beginPath(); c.moveTo(x, 470); c.lineTo(x - 26, 510); c.moveTo(x, 470); c.lineTo(x + 26, 510); c.stroke(); F(c, ell(x, 512, 32, 7), GRIS.clair, 2); } F(c, ell(860, 562, 40, 8), GRIS.moyen, 2); return cv; }
let _epi = null;
function epicerieNB(c, t, o = {}) { if (!_epi) _epi = fondEpicerie(); c.drawImage(_epi, 0, 0); const u = clamp(o.neuf || 0);
  for (let r = 0; r < 3; r++) for (let k = 0; k < 6; k++) { const i = (r * 2 + k) % 6, v = clamp(u * 18 - (r * 6 + k)); const x = 110 + k * 160, y = 250 + r * 120; c.save(); c.translate(x, y); c.scale(1, Math.abs(Math.cos(v * Math.PI)) || .05); prixNB(c, 0, 0, v > .5 ? PRIX_NEUF[i] : PRIX_RONDS[i], .7, 0, { taille: 22 }); c.restore(); }
  if (o.derriere) o.derriere(c); }
const EPICIER = (t, x, o = {}) => figurant(t, x, 0, Object.assign({ s: .5, y: 790, tablier: 'blanc', chapeau: (c, hy) => { F(c, ell(0, hy - 64, 44, 10), GRIS.blanc, 2); F(c, smooth([[-40, hy - 64], [-34, hy - 96], [34, hy - 96], [40, hy - 64]]), GRIS.blanc, 2); } }, o));
const CLIENTE = (t, x, o = {}) => figurant(t, x, 1, Object.assign({ s: .5, y: 790, chapeau: (c, hy) => { F(c, ell(0, hy - 60, 64, 10), GRIS.fonce, 2); F(c, smooth([[-34, hy - 62], [-28, hy - 92], [28, hy - 92], [34, hy - 62]]), GRIS.fonce, 2); F(c, smooth([[20, hy - 90], [60, hy - 130], [40, hy - 84]]), GRIS.blanc, 1.5); } }, o));
// deux épiceries face à face : prix ronds contre prix en 99, la file d'attente chez le rival
function rivauxNB(c, t, o = {}) { c.fillStyle = '#cfcbc2'; c.fillRect(0, 0, W, H); briques(c, 0, 0, W, 600); c.fillStyle = '#8a867e'; c.fillRect(0, 600, W, H - 600); for (let x = 0; x < W; x += 80) for (let y = 610; y < H; y += 40) F(c, poly([[x + (y / 40 % 2) * 40, y], [x + 76 + (y / 40 % 2) * 40, y], [x + 76 + (y / 40 % 2) * 40, y + 36], [x + (y / 40 % 2) * 40, y + 36]]), '#96928a', 1);
  for (const [x, nom, p] of [[60, 'CHEZ MARTIN', '1 F'], [580, 'CHEZ DUPONT', '0,99 F']]) { F(c, poly([[x, 140], [x + 440, 140], [x + 440, 600], [x, 600]]), '#e2ded6', 5); F(c, poly([[x - 10, 100], [x + 450, 100], [x + 450, 160], [x - 10, 160]]), GRIS.noir, 4); c.font = 'bold 30px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.blanc; c.fillText(nom, x + 220, 142);
    for (let k = 0; k < 7; k++) F(c, poly([[x + k * 64, 160], [x + k * 64 + 64, 160], [x + k * 64 + 54, 210], [x + k * 64 + 10, 210]]), k % 2 ? GRIS.blanc : GRIS.moyen, 2);
    F(c, poly([[x + 40, 260], [x + 260, 260], [x + 260, 520], [x + 40, 520]]), '#bcb8b0', 4); for (let k = 0; k < 3; k++) F(c, ell(x + 90 + k * 60, 480, 24, 30), GRIS.clair, 2); prixNB(c, x + 150, 330, p, 1.3); F(c, poly([[x + 300, 300], [x + 400, 300], [x + 400, 600], [x + 300, 600]]), GRIS.fonce, 4); }
  if (o.derriere) o.derriere(c); }
// l'œil qui lit de gauche à droite, le premier chiffre qui saute aux yeux
function oeilLecture(c, t, u, o = {}) { c.fillStyle = GRIS.clair; c.fillRect(0, 0, W, H); const v = clamp(u);
  F(c, smooth([[180, 200], [360, 90], [540, 70], [720, 90], [900, 200], [720, 310], [540, 330], [360, 310]]), GRIS.blanc, 6); const px = lerp(380, 700, Math.min(1, v * 1.6)); F(c, ell(px, 200, 90, 90), GRIS.moyen, 4); F(c, ell(px, 200, 42, 42), GRIS.noir, 0); F(c, ell(px - 20, 180, 12, 12), GRIS.blanc, 0);
  const txt = o.texte || ['0', ',', '9', '9']; c.font = 'bold 170px Georgia'; c.textAlign = 'center'; const xs = txt.map((_, k) => 300 + k * 160 - (txt.length - 4) * 80);
  txt.forEach((d, k) => { c.fillStyle = (o.premier !== false && k === (o.idx || 0) && v > .5) ? GRIS.noir : 'rgba(40,40,40,.4)'; c.fillText(d, xs[k], 640); });
  ink(c, 5, GRIS.fonce); c.beginPath(); c.moveTo(240, 690); c.lineTo(860, 690); c.lineTo(830, 670); c.moveTo(860, 690); c.lineTo(830, 710); c.stroke(); c.font = 'italic 26px Georgia'; c.fillStyle = GRIS.noir; c.fillText('de gauche à droite', 540, 740);
  if (v > .5 && o.premier !== false) { ink(c, 6, GRIS.noir); c.beginPath(); c.ellipse(xs[o.idx || 0], 590, 70, 100, 0, 0, 7); c.stroke(); } }
// deux étiquettes côte à côte : 0,99 commence par 0 (ou 9), 1,00 commence par 1
function deuxPremiers(c, t, u) { c.fillStyle = GRIS.clair; c.fillRect(0, 0, W, H); const v = clamp(u); for (const [x, txt, d] of [[300, '99 c', '9'], [780, '1 F', '1']]) { prixNB(c, x, 330, txt, 3.2); if (v > .4) { c.font = 'bold 120px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.noir; c.fillText(d, x, 650); ink(c, 6, GRIS.noir); c.beginPath(); c.ellipse(x, 610, 80, 90, 0, 0, 7); c.stroke(); } } c.font = 'italic bold 30px Georgia'; c.fillStyle = GRIS.noir; c.textAlign = 'center'; c.fillText('le premier chiffre', 540, 760); }
// le cerveau et ses tiroirs : petits prix / gros prix
function cerveauTiroirs(c, t, u) { c.fillStyle = GRIS.clair; c.fillRect(0, 0, W, H); F(c, smooth([[200, 400], [230, 200], [380, 110], [560, 100], [740, 130], [870, 240], [880, 400], [800, 470], [300, 470]]), '#c8c4bc', 6); for (let k = 0; k < 7; k++) { ink(c, 3, 'rgba(0,0,0,.3)'); c.beginPath(); c.moveTo(260 + k * 90, 150 + (k % 2) * 40); c.quadraticCurveTo(290 + k * 90, 260, 250 + k * 90, 430); c.stroke(); }
  for (const [x, n] of [[320, 'PETITS PRIX'], [760, 'GROS PRIX']]) { F(c, poly([[x - 170, 500], [x + 170, 500], [x + 170, 720], [x - 170, 720]]), GRIS.fonce, 5); F(c, poly([[x - 150, 520], [x + 150, 520], [x + 150, 700], [x - 150, 700]]), '#6a665e', 3); F(c, ell(x, 560, 30, 10), GRIS.clair, 2); c.font = 'bold 30px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.blanc; c.fillText(n, x, 650); }
  const v = ease(clamp(u)); prixNB(c, lerp(540, 320, v), lerp(300, 560, v), '0,99 F', 1.6, lerp(0, -.3, v)); }
// les gros prix en 9, l'un après l'autre
function prixGeants(c, t, u) { c.fillStyle = GRIS.fonce; c.fillRect(0, 0, W, H); [['9,99 F', 200, 220, -.1], ['99 F', 560, 400, .06], ['999 F', 820, 620, -.04]].forEach(([p, x, y, r], k) => { const v = ease(clamp(u * 3 - k)); if (v <= 0) return; prixNB(c, x, y, p, 2.6 * v, r, { taille: 26 }); }); }
// la rue des magasins : des 99 partout
function rue99(c, t, u) { c.fillStyle = '#cfcbc2'; c.fillRect(0, 0, W, H); c.fillStyle = '#8a867e'; c.fillRect(0, 620, W, H - 620); const n = ['MODE', 'MEUBLES', 'RADIOS', 'CHAUSSURES']; for (let k = 0; k < 4; k++) { const x = 20 + k * 265; F(c, poly([[x, 120], [x + 250, 120], [x + 250, 620], [x, 620]]), k % 2 ? '#dcd8d0' : '#e6e2da', 4); F(c, poly([[x, 120], [x + 250, 120], [x + 250, 180], [x, 180]]), GRIS.noir, 3); c.font = 'bold 26px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.blanc; c.fillText(n[k], x + 125, 160); F(c, poly([[x + 20, 220], [x + 230, 220], [x + 230, 520], [x + 20, 520]]), '#bcb8b0', 3); if (clamp(u) * 4 > k) prixNB(c, x + 125, 380, ['49,99', '199,99', '99,99', '29,99'][k], 1.3, (k - 1.5) * .05); }
  for (let k = 0; k < 4; k++) dessine(c, marche(figurant(t, (k * 290 + t * 60) % 1200 - 60, k, { s: .42, y: 800, face: 1, look: [.6, -.3] }), t, 6)); }
// le compteur : des milliers de fois
function compteurOeil(c, t, u) { c.fillStyle = GRIS.clair; c.fillRect(0, 0, W, H); F(c, smooth([[300, 300], [420, 220], [540, 200], [660, 220], [780, 300], [660, 380], [540, 400], [420, 380]]), GRIS.blanc, 5); F(c, ell(540, 300, 60, 60), GRIS.moyen, 3); F(c, ell(540, 300, 28, 28), GRIS.noir, 0); const n = Math.floor(Math.pow(clamp(u), 2) * 9999); F(c, poly([[300, 480], [780, 480], [780, 620], [300, 620]]), GRIS.noir, 4); c.font = 'bold 90px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.blanc; c.fillText(n.toLocaleString('fr-FR'), 540, 584); c.font = 'italic 30px Georgia'; c.fillStyle = GRIS.noir; c.fillText('fois trompé… gratuitement', 540, 690); prixNB(c, 840, 220, '0,99', 1.2, .2); }
// le chercheur au tableau : l'effet du chiffre de gauche
function tableauChercheur(c, t, u) { c.fillStyle = '#d6d2c8'; c.fillRect(0, 0, W, 640); c.fillStyle = '#7a766e'; c.fillRect(0, 640, W, H - 640); F(c, poly([[300, 80], [1020, 80], [1020, 520], [300, 520]]), '#2e2e2c', 8); c.font = 'bold 34px Georgia'; c.textAlign = 'center'; c.fillStyle = 'rgba(240,240,230,.92)'; c.fillText('L’EFFET DU CHIFFRE', 660, 150); c.fillText('DE GAUCHE', 660, 196);
  const v = clamp(u); c.font = 'bold 110px Georgia'; if (v > .3) { c.fillText('9,99', 660, 380); ink(c, 4, 'rgba(240,240,230,.9)'); c.beginPath(); c.ellipse(572, 345, 50, 66, 0, 0, 7); c.stroke(); } if (v > .6) { c.font = 'italic 30px Georgia'; c.fillText('lu : « 9 et quelques »', 660, 470); } if (typeof LUNETTES !== 'undefined') {} }
// arrondir : 9,99 → ≈ 10, flèche vers le haut
function arrondir(c, t, u) { c.fillStyle = GRIS.clair; c.fillRect(0, 0, W, H); const v = ease(clamp(u)); prixNB(c, 300, 400, '9,99', 3); c.save(); c.globalAlpha = v; ink(c, 8, GRIS.noir); c.beginPath(); c.moveTo(500, 400); c.lineTo(640, 400); c.lineTo(610, 370); c.moveTo(640, 400); c.lineTo(610, 430); c.stroke(); c.font = 'bold 150px Georgia'; c.textAlign = 'center'; c.fillStyle = GRIS.noir; c.fillText('≈ 10', 820, 450); c.font = 'italic bold 32px Georgia'; c.fillText('arrondis au-dessus !', 540, 700); ink(c, 6, GRIS.noir); c.beginPath(); c.moveTo(980, 520); c.lineTo(980, 260); c.lineTo(955, 290); c.moveTo(980, 260); c.lineTo(1005, 290); c.stroke(); c.restore(); }

// ================================================================ FORMAT VERTICAL
// le vendeur gominé à moustache : le « méchant » qui revient d'épisode en épisode (ici, il tient l'épicerie d'en face)
const VENDEUR = (t, x, o = {}) => { const tq = step(t); return Object.assign({ x, y: 790, s: .5, t: tq, face: 1, look: [.6, 0], blink: (t % 3.3) < .1 ? 1 : 0, tilt: wob(tq, .4, .03), bob: bnc(tq, .4) * 2.5, handL: [-96, -400], handR: [96, -400], mechant: 1 }, o); };
// « le cerveau entend » : 9,99 € → le 9 saute aux yeux → « 9 € », le 10 barré
function entend9(c, t, u) { c.fillStyle = GRIS.clair; c.fillRect(0, 0, W, H); const v = clamp(u); c.textAlign = 'center';
  prixNB(c, 540, 200, '9,99 €', 3.0, -.04, { taille: 26 });
  if (v > .25) { const k = ease(seg(v, .25, .45)); ink(c, 8, GRIS.noir); c.beginPath(); c.ellipse(430, 200, 60 * k + 1, 76 * k + 1, 0, 0, 7); c.stroke(); }
  if (v > .45) { const k = ease(seg(v, .45, .65)); c.globalAlpha = k; c.font = 'bold 120px Georgia'; c.fillStyle = GRIS.noir; c.fillText('« 9 € »', 540, 470); c.globalAlpha = 1; }
  if (v > .7) { const k = ease(seg(v, .7, .9)); c.font = 'bold 90px Georgia'; c.fillStyle = 'rgba(40,40,40,.5)'; c.fillText('10 €', 540, 650); ink(c, 10, GRIS.noir); c.beginPath(); c.moveTo(420, 640 - 40 * k); c.lineTo(420 + 240 * k, 600 + 20 * k); c.stroke(); }
  c.font = 'italic bold 30px Georgia'; c.fillStyle = GRIS.noir; c.fillText('ce que ton cerveau entend', 540, 760); }
// l'expérience des robes : la même robe, à 34 $ et à 39 $ — les ventes montent… à 39 $
function robe(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); ink(c, 4, GRIS.fonce); c.beginPath(); c.moveTo(0, -200); c.lineTo(0, -230); c.arc(10, -230, 10, Math.PI, 0); c.stroke();
  F(c, smooth([[-40, -196], [-20, -200], [0, -180], [20, -200], [40, -196], [46, -120], [30, -100], [90, 60], [-90, 60], [-30, -100], [-46, -120]]), GRIS.blanc, 4);
  for (let k = 0; k < 5; k++) F(c, ell(-50 + k * 25, 20 - (k % 2) * 30, 7, 7), GRIS.moyen, 0); ink(c, 3, GRIS.fonce); c.beginPath(); c.moveTo(-34, -96); c.quadraticCurveTo(0, -84, 34, -96); c.stroke(); c.restore(); }
function robeTest(c, t, u) { c.fillStyle = GRIS.clair; c.fillRect(0, 0, W, H); const v = clamp(u); c.textAlign = 'center'; c.fillStyle = GRIS.noir; c.font = 'bold 40px Georgia'; c.fillText('LA MÊME ROBE', 540, 66);
  [[380, '34 $', .55], [700, '39 $', .82]].forEach(([x, p, h], k) => { robe(c, x, 330, .95); prixNB(c, x + 40, 380, p, 1.5, k ? .08 : -.08, { taille: 26 });
    const hb = 230 * h * ease(seg(v, .35 + k * .15, .8 + k * .1)); F(c, poly([[x - 70, 720], [x + 70, 720], [x + 70, 720 - hb], [x - 70, 720 - hb]]), k ? GRIS.noir : GRIS.moyen, 4); });
  ink(c, 4, GRIS.noir); c.beginPath(); c.moveTo(260, 722); c.lineTo(820, 722); c.stroke(); c.font = 'italic bold 28px Georgia'; c.fillStyle = GRIS.noir; c.fillText('ventes', 540, 770);
  if (v > .85) { const k = ease(seg(v, .85, 1)); c.save(); c.translate(700, 450); c.rotate(-.12); c.globalAlpha = k; F(c, poly([[-90, -30], [90, -30], [90, 30], [-90, 30]]), GRIS.blanc, 5); c.font = 'bold 32px Georgia'; c.fillStyle = GRIS.noir; c.fillText('PLUS !', 0, 12); c.restore(); } }
