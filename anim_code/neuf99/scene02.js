// SCÈNE 02 — TV. « Chez Dupont », le vendeur gominé (le méchant qui revient) crie ses prix en 99 ; en face, chez Martin, prix ronds… et boutique vide.
const A = L.s03a, B = L.s03b, DUREE = B[0] + B[1] + .3;
function frame(c, t) {
  c.setTransform(1, 0, 0, 1, 0, 0);
  const la = t - A[0], lb = t - B[0];
  enNoirEtBlanc(c, t, (cc) => {
    if (lb < 0) { camV(cc, t, [[0, 780, 430, 1.05], [A[0] + A[1] * .5, 790, 360, 1.3]]); rivauxNB(cc, t, { derriere: (c2) => { const V = voix(VENDEUR(t, 790, { face: -1, look: [-.3, .2], sourire: 1.3, handR: [180, -640], poseR: 'ouverte', handL: [-150, -700], poseL: 'pointe' }), ['s03a'], t); dessineVivant(c2, V, drawVendeur); prixNB(c2, 720, 330, '0,99 F', 1.6, -.1); } }); }
    else { camV(cc, t, [[B[0], 300, 420, 1.1], [B[0] + B[1] * .55, 760, 430, 1.05]]); rivauxNB(cc, t, { derriere: (c2) => { dessine(c2, EPICIER(t, 250, { face: 1, look: [.9, 0], froncer: .8, sourcil: 1, sourire: -.3, handL: [-60, -380], handR: [60, -380] })); for (let k = 0; k < 4; k++) dessine(c2, figurant(t - k * .3, 900 - k * 70 - Math.max(0, lb - .4) * 40, [1, 4, 0, 2][k], { s: .44, y: 800, face: 1, look: [.6, -.1] })); } }); }
  });
  debutFlash(c, t);
}
