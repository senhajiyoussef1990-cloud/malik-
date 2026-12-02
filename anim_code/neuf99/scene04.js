// SCÈNE 04 — QUIZ : le renard pose la question, deux réponses dans le cadre vertical, compte à rebours dans le coin.
const A = L.s05a, PAUSE = 3.0, DUREE = A[0] + A[1] + PAUSE + .4;
const Q = { q: ['Pourquoi un seul centime', 'change tout ?'], A: ['On adore', 'les petites pièces'], B: ['On ne lit que', 'le premier chiffre'], bonne: 'B' };
function carteQuiz(cc, t, rev) {
  cc.fillStyle = GRIS.clair; cc.fillRect(0, 0, W, H); cc.textAlign = 'center'; cc.fillStyle = GRIS.noir;
  cc.font = 'bold 50px Georgia'; cc.fillText('À TON AVIS ?', 540, 78); cc.font = 'italic bold 32px Georgia'; Q.q.forEach((l, i) => cc.fillText(l, 540, 126 + i * 40));
  ['A', 'B'].forEach((k, i) => { const y = 200 + i * 150, ok = rev && Q.bonne === k;
    F(cc, poly([[240, y], [840, y], [840, y + 126], [240, y + 126]]), ok ? GRIS.noir : GRIS.blanc, 5);
    F(cc, ell(300, y + 63, 40, 40), ok ? GRIS.blanc : GRIS.noir, 0); cc.fillStyle = ok ? GRIS.noir : GRIS.blanc; cc.font = 'bold 46px Georgia'; cc.fillText(k, 300, y + 79);
    cc.textAlign = 'left'; cc.fillStyle = ok ? GRIS.blanc : GRIS.noir; cc.font = 'bold 34px Georgia'; Q[k].forEach((l, j) => cc.fillText(l, 362, y + 75 + j * 42 - (Q[k].length - 1) * 21)); cc.textAlign = 'center'; });
}
function frame(c, t) {
  c.setTransform(1, 0, 0, 1, 0, 0);
  const la = t - A[0], fin = A[0] + A[1], p = t - fin;
  const [R, M] = herosTV(t, 300, 790); voix(R, ['s05a'], t); R.s = .34; M.s = .32; R.y = 830; M.y = 830;
  R.face = 1; R.look = [.4, -.6]; M.face = -1; M.look = [-.4, -.8]; M.sourcil = 1; M.froncer = .4; R.queue = .6;
  if (la >= 0 && p < 0) { R.handR = [170, -720]; R.poseR = 'pointe'; R.sceptique = .8; }
  if (p >= 0) { M.tilt += Math.sin(t * 5) * .06; M.handL = [-40, -700]; M.poseL = 'pointe'; R.look = [0, 0]; R.sourire = .9; }
  nbEtCouleur(c, t, [[0, 540, 405, 1.0]], (cc) => carteQuiz(cc, t, false), (cc) => heros(cc, R, M));
  if (p >= 0 && p < PAUSE) { const n = 3 - Math.floor(p / (PAUSE / 3)), f = (p % (PAUSE / 3)) / (PAUSE / 3);
    c.setTransform(1, 0, 0, 1, 0, 0); c.save(); c.globalAlpha = 1 - f * .5; c.translate(790, 128); c.scale(.55 - f * .18, .55 - f * .18);
    F(c, ell(0, -40, 110, 110), 'rgba(255,210,58,.95)', 6); c.fillStyle = '#141210'; c.font = 'bold 140px Georgia'; c.textAlign = 'center'; c.fillText(String(n), 0, 8); c.restore(); }
  debutFlash(c, t);
}
