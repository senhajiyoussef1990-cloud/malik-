// SCÈNE 08 — le renard parle au spectateur (regard caméra, clin d'œil) : « Et toi, quel prix en neuf t'a déjà eu ? »
const A = L.s09a, DUREE = A[0] + A[1] + .8;
function frame(c, t) {
  c.setTransform(1, 0, 0, 1, 0, 0);
  const R = voix(renardBase(t), ['s09a'], t), M = moutonBase(t), la = t - A[0];
  R.x = 420; R.look = [0, 0]; R.sourire = 1; R.handR = [200, -660]; R.poseR = 'pointe'; R.queue = 1; M.x = 720; M.look = [-.6, -.1]; M.sourire = 1; M.handL = [-120, -560]; M.poseL = 'ouverte';
  if (la > A[1] + .1 && la < A[1] + .5) R.wink = 1;
  c.save(); camV(c, t, [[0, 470, 340, 1.4]]);
  dessineSalon(c, t, R, M, { derriere: (cc) => tablePetitDej(cc, { tasse: 1, grillepain: 1, t }) });
  c.restore();
  const k = ease(seg(la, A[1] * .4, A[1] * .4 + .4)); if (k > 0) { c.setTransform(1, 0, 0, 1, 0, 0); c.save(); c.globalAlpha = k; c.translate(W / 2, 95 + (1 - k) * 30);
    c.font = 'bold 40px Georgia'; c.textAlign = 'center'; const s = 'DIS-LE EN COMMENTAIRE ↓', w = c.measureText(s).width + 50; c.fillStyle = '#ffd23a'; c.fillRect(-w / 2, -48, w, 66); c.fillStyle = '#141210'; c.fillText(s, 0, 0); c.restore(); }
}
