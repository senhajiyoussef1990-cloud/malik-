// SCÈNE 01 — salon, plan serré : le mouton, fier, sautille avec son grille-pain « 9,99 € » ; le renard ajuste sa cravate : « Ah, tu crois vraiment… ? » ; plongée dans la télé.
const A = L.s02a, B = L.s02b, ZD = 1.0, Z0 = B[0] + B[1] + .15, DUREE = Z0 + ZD + .05;
function frame(c, t) {
  c.setTransform(1, 0, 0, 1, 0, 0);
  if (t > Z0 + ZD) { enNoirEtBlanc(c, t, (cc) => { cam(cc, t, [[0, 800, 405, 1.0]]); rivauxNB(cc, t, {}); }); return; }
  const R = voix(renardBase(t), ['s02b'], t), M = voix(moutonBase(t), ['s02a'], t), la = t - A[0], lb = t - B[0];
  M.look = [-.5, .4]; M.sourire = 1.2; M.sourcil = 1; M.froncer = .2; M.handL = [-180, -560]; M.poseL = 'pointe'; M.handR = [160, -660]; M.poseR = 'ouverte';
  if (lb < 0) { M.bob += Math.abs(Math.sin(t * 7.5)) * 14; M.tilt = (M.tilt || 0) + Math.sin(t * 7.5) * .05; }     // il sautille de fierté
  R.look = [.9, .25]; R.lid = .55; R.queue = 0;
  if (lb >= 0) { ticCravate(R, lb); R.look = [.9, .1]; R.sourire = .7; R.queue = .9; M.look = [-1, 0]; M.sourire = -.1; M.handL = [-110, -430]; M.poseL = 'repos'; M.handR = [104, -366]; M.poseR = 'repos'; M.choc = clamp((lb - B[1] * .55) * 2) * .6; }
  const z = ease(seg(t, Z0, Z0 + ZD)), de = [430, 450, 1.3];
  c.save(); if (z > 0) camEcran(c, z, de); else camV(c, t, [[0, 660, 455, 1.38], [A[0] + A[1] * .55, 590, 470, 1.25], [B[0] - .1, 420, 390, 1.32], [B[0] + 1.5, 540, 430, 1.18]]);
  dessineSalon(c, t, R, M, { tv: clamp((t - B[0]) / .4), ecran: (cc, tt) => { rivauxNB(cc, tt, {}); plaqueEpoque(cc, 'Un village — autrefois', 1); }, derriere: (cc) => tablePetitDej(cc, { tasse: 1, grillepain: 1, t }) });
  c.restore(); flash(c, ease(seg(t, Z0 + ZD - .2, Z0 + ZD)));
  if (lb < 0) texteChoc(c, [['9,99 €', 110, '#ffd23a', '#141210'], ['MÊME PAS 10 € !', 46, 'rgba(20,18,16,.88)', '#fff']], seg(t, .05, .45), 105);
  else if (t < Z0) texteChoc(c, [['= 10 € ?', 84, '#ffd23a', '#141210']], seg(lb, B[1] * .5, B[1] * .5 + .3), 560);
}
