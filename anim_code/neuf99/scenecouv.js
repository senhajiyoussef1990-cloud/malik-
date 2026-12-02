// IMAGE DE COUVERTURE — gros plan : le mouton stupéfait (casquette qui saute, laine qui frise), le renard sourcil levé.
const DUREE = 1;
function frame(c, t) {
  c.setTransform(1, 0, 0, 1, 0, 0);
  const R = renardBase(1.3), M = moutonBase(1.3); R.x = 380; M.x = 640;
  M.choc = 1; M.beret = .45; M.frise = .9; M.look = [-.2, -.1]; M.handL = [-150, -660]; M.poseL = 'ouverte'; M.handR = [150, -660]; M.poseR = 'ouverte'; M.sourcil = 1.3;
  R.look = [.9, .1]; R.sceptique = 1; R.sourire = .7; R.lid = .4; R.queue = .9; R.handR = [18, -700]; R.poseR = 'poing';
  c.save(); camV(c, t, [[0, 560, 400, 1.42]]);
  dessineSalon(c, t, R, M, { derriere: (cc) => tablePetitDej(cc, { tasse: 1, grillepain: 1, t }) });
  c.restore();
}
