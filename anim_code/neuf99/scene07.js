// SCÈNE 07 — retour au salon : le mouton s'affaisse (« il coûte dix euros »), sa laine frise ; le renard note la morale au carnet.
const A = L.s08a, B = L.s08b, ZD = .9, DUREE = B[0] + B[1] + .6;
function frame(c, t) {
  c.setTransform(1, 0, 0, 1, 0, 0);
  const R = voix(renardBase(t), ['s08b'], t), M = voix(moutonBase(t), ['s08a'], t), la = t - A[0], lb = t - B[0];
  M.look = [-.6, .5]; M.sourcil = .6; R.look = [.9, .1]; R.queue = .4;
  if (la >= 0 && lb < 0) { const k = ease(seg(la, 0, A[1] * .6)); M.lean = -.08 * k; M.tilt = (M.tilt || 0) - .12 * k; M.handL = [-90, -340]; M.handR = [90, -340]; M.froncer = .9; M.sourire = -.5; M.look = [-.3, .8];
    if (la > A[1] * .6) gagMouton(M, la - A[1] * .6); }
  if (lb >= 0) { R.handR = [200, -600]; R.poseR = 'ouverte'; R.sourire = .9; R.queue = .9; M.look = [-.9, 0]; M.sourire = .7; M.sourcil = 1; }
  const z = ease(seg(t, 0, ZD)), u = seg(lb, 0, B[1]);
  c.save(); if (z < 1) camEcran(c, 1 - z, [540, 440, 1.3]); else camV(c, t, [[ZD, 660, 455, 1.38], [B[0] - .1, 430, 390, 1.32], [B[0] + B[1] * .5, 540, 430, 1.18]]);
  dessineSalon(c, t, R, M, { tv: 1, ecran: (cc, tt) => robeTest(cc, tt, 1), derriere: (cc) => tablePetitDej(cc, { tasse: 1, grillepain: 1, t }) }, (cc) => {
    if (lb >= 0) { const r = mainScene(R, -1); carnet(cc, r[0] + 40, r[1] + 40, .6, [['9,99 €', clamp(u * 3)], ['≈ 10 € !', clamp(u * 3 - .6)], ['j’arrondis', clamp(u * 3 - 1.3)], ['au-dessus', clamp(u * 3 - 2)]], 1, -.04); }
  });
  c.restore(); flash(c, 1 - ease(seg(t, 0, .25)));
  if (lb >= 0) texteChoc(c, [['9,99 € ≈ 10 €', 76, '#ffd23a', '#141210']], seg(lb, .3, .7), 560);
}
