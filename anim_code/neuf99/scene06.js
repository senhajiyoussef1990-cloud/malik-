// SCÈNE 06 — le fait choc : la même robe s'est mieux vendue à 39 $ qu'à 34 $ (expérience de terrain, Anderson et Simester, 2003).
const A = L.s07a, DUREE = A[0] + A[1] + .4;
function frame(c, t) {
  c.setTransform(1, 0, 0, 1, 0, 0);
  enNoirEtBlanc(c, t, (cc) => { cam(cc, t, [[0, 540, 405, 1.0], [A[0] + A[1] * .62, 545, 440, 1.12]]); robeTest(cc, t, seg(t, A[0], A[0] + A[1])); });
  debutFlash(c, t);
}
