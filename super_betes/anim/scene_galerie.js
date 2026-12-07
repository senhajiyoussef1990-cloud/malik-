// Planche des personnages de l'épisode 1 : une image par animal, dans son décor, avec son carton de prénom.
const DUREE = 6, PISTES = [];
const carton = (c, n, p, e) => cartonPrenom(c, 5, 0, 99, n, p, e);
function frame(c, t) {
  const i = Math.round(t);
  if (i === 0) { sceneForet(c, 2, { x: 0, y: 0, z: 1 }, (c) => grenouille(c, 1000, 930, 2.1, { regard: [.3, .1], sourire: .8 }), { neige: 0 }); carton(c, 'N°6', 'SANDRINE', 'grenouille des bois  ·  Alaska'); }
  if (i === 1) { sceneCanal(c, 31, { x: 0, y: 0, z: 1 }, (c) => axolotl(c, 1050, 470, .9, { t: 1, nage: .4, regard: [-.1, .15], sourire: 1.3 }), [[1190, 280, 10], [1150, 350, 6]]); carton(c, 'N°5', 'KÉVIN', 'axolotl  ·  Ambystoma mexicanum  ·  Mexique'); }
  if (i === 2) { sceneTunnel(c, 2, { x: 0, y: 0, z: 1 }, (c) => ratTaupe(c, 1000, TSOL, 1.9, { marche: 1, regard: [.3, .1], lunettes: 1, sourire: 1 })); carton(c, 'N°4', 'BERNARD', 'rat-taupe nu  ·  Afrique de l\'Est'); }
  if (i === 3) { sceneArctique(c, 2, { x: 0, y: 0, z: 1 }, (c) => requin(c, 860, 520, .95, { t: 3, regard: [.3, .1], parasite: 1, sourire: .6, bouquet: 1 })); carton(c, 'N°3', 'PAPY JEAN-CLAUDE', 'requin du Groenland  ·  océan Arctique'); }
  if (i === 4) { sceneMousse(c, 12, { x: 1150, y: 640, z: 1.3 }, (c) => tardigrade(c, 1000, solY(1000), 1, { marche: 1, regard: [-.15, .25], sourire: 1.2, bouche: .4 })); carton(c, 'N°2', 'GÉRARD', 'tardigrade  ·  0,5 mm  ·  increvable'); }
  if (i === 5) { sceneNuit(c, 1, { x: 0, y: 0, z: 1 }, (c) => meduse(c, 1060, 430, 1.6, { t: 1, pulse: 1, sourire: .9 })); carton(c, 'N°1', 'JOSIANE', 'méduse immortelle  ·  Méditerranée'); }
}
