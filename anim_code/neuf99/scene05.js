// SCÈNE 05 — la réponse B (le renard, clin d'œil), puis « ce que ton cerveau entend » : 9,99 € → « 9 € ».
const A = L.s06a, B = L.s06b, DUREE = B[0] + B[1] + .35;
const Q = { B: ['On ne lit que', 'le premier chiffre'], bonne: 'B' };
function frame(c, t) {
  c.setTransform(1, 0, 0, 1, 0, 0);
  const la = t - A[0], lb = t - B[0];
  if (lb < 0) { const [R, M] = herosTV(t, 330, 760); voix(R, ['s06a'], t); R.s = .4; M.s = .37; R.y = 820; M.y = 825; R.face = 1; R.look = [.5, -.4]; R.handR = [170, -700]; R.poseR = 'ouverte'; R.sourire = .8; R.queue = 1; M.face = -1; M.look = [-.5, -.6]; M.sourcil = 1.2; M.sourire = .3;
    if (la > A[1] - .6 && la < A[1] - .2) R.wink = 1;
    nbEtCouleur(c, t, [[0, 540, 405, 1.0], [A[0] + A[1] * .45, 540, 330, 1.25]], (cc) => { cc.fillStyle = GRIS.clair; cc.fillRect(0, 0, W, H); cc.textAlign = 'center'; cc.fillStyle = GRIS.noir; cc.font = 'bold 52px Georgia'; cc.fillText('RÉPONSE B', 540, 100);
      F(cc, poly([[240, 170], [840, 170], [840, 380], [240, 380]]), GRIS.noir, 5); cc.fillStyle = GRIS.blanc; cc.font = 'bold 40px Georgia'; Q.B.forEach((l, j) => cc.fillText(l, 540, 268 + j * 50 - 25));
      cc.font = 'italic bold 30px Georgia'; cc.fillStyle = GRIS.noir; cc.fillText('de gauche à droite →', 540, 450); }, (cc) => heros(cc, R, M)); }
  else enNoirEtBlanc(c, t, (cc) => { cam(cc, t, [[B[0], 540, 405, 1.0], [B[0] + B[1] * .5, 540, 420, 1.08]]); entend9(cc, t, seg(lb, 0, B[1] * .95)); });
  debutFlash(c, t);
}
