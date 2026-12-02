// SCÈNE 03 — TV + héros. La cliente : « Même pas un franc ? J'en prends trois ! » ; le mouton : « Trois ?! » — la casquette saute, la laine frise.
const A = L.s04a, B = L.s04b, DUREE = B[0] + B[1] + .5;
function frame(c, t) {
  c.setTransform(1, 0, 0, 1, 0, 0);
  const la = t - A[0], lb = t - B[0];
  const [R, M] = herosTV(t, 300, 440); voix(M, ['s04b'], t); R.s = .44; M.s = .42; R.y = 810; M.y = 815;
  R.look = [.9, 0]; M.look = [.9, 0]; R.queue = .3;
  if (lb >= 0) { gagMouton(M, lb); M.look = [-.6, -.3]; M.face = 1; M.handR = [150, -660]; M.poseR = 'ouverte'; M.handL = [-150, -660]; M.poseL = 'ouverte'; M.sourcil = 1.3; R.look = [.7, -.1]; R.sourire = .6; R.sceptique = .6; }
  nbEtCouleur(c, t, lb < 0 ? [[0, 640, 420, 1.15], [A[0] + A[1] * .5, 700, 380, 1.35]] : [[B[0], 470, 440, 1.3]], (cc) => epicerieNB(cc, t, { neuf: 1, derriere: (c2) => {
    dessineVivant(c2, VENDEUR(t, 830, { face: -1, look: [-.6, 0], sourire: 1.3, handL: [-120, -560], poseL: 'ouverte' }), drawVendeur);
    dessine(c2, voix(CLIENTE(t, 650, { face: 1, look: [.6, -.2], sourire: 1.2, handR: [110, -700], poseR: 'ouverte', handL: [-90, -600], poseL: 'pointe' }), ['s04a'], t)); } }), (cc) => heros(cc, R, M));
  if (la >= 0 && lb < 0) texteChoc(c, [['×3', 120, '#ffd23a', '#141210']], seg(la, A[1] * .6, A[1] * .6 + .3), 120);
  debutFlash(c, t);
}
