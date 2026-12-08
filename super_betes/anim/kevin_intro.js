// Présentation de Kévin (voix calée à 0,6 s), partagée par le prototype et l'épisode complet.
// ---------- Plan 2 : Kévin ----------
const KEV_DUREE = 23.6;
const K = { proche: 7.1, loin: 10.9, poisson: 11.9, sala: 14.3, jamais: 16.3, cousin: 19.6 };
function plan2(c, u, fondu = true) {
  const ax = cle(u, [[0, -250], [4.6, 860], [KEV_DUREE, 980]]), ay = cle(u, [[0, 600], [4.6, 520], [KEV_DUREE, 500]]) + Math.sin(u * 1.3) * 10;
  const proche = (u > K.proche && u < K.loin) || u > K.cousin;
  const cam = proche ? { x: (ax + 60) - W / 2, y: (ay - 60) - H / 2, z: u > K.cousin ? cle(u, [[K.cousin, 1.3], [KEV_DUREE, 1.42]]) : cle(u, [[K.proche, 1.35], [K.loin, 1.48]]) }
    : { x: cle(u, [[0, -150], [4.6, 0], [K.loin, 60], [K.cousin, 120]]), y: 0, z: cle(u, [[K.loin, 1.15], [K.cousin, 1.25]]) };
  const nage = cle(u, [[0, .9], [4.6, .55], [6.5, .4]]);
  const regard = proche ? [-.1, .15] : [.6, 0];
  const clin = fenetre(u, 21.4, 21.9, .12);               // petit clin d'œil final
  const bulles = [];
  for (let i = 0; i < 14; i++) { const n = Math.floor(u / 1.9) - i, t0 = n * 1.9 + hash(n) * .8, d = u - t0; if (d > 0 && d < 6) bulles.push([ax + 70 + Math.sin(d * 3 + n) * 12 + hash(n + 3) * 40, ay - 120 - d * 110, 5 + hash(n + 1) * 9]); }
  sceneCanal(c, u + 30, cam, (c) => axolotl(c, ax, ay, .85, { t: u * (1 + nage), nage, ferme: Math.max(clignement(u, 5), clin), regard, sourire: proche ? 1.4 : 1, pattes: u * 1.4 }), bulles);
  cartonPrenom(c, u, 2.9, 8.2, 'N°5', 'KÉVIN', 'axolotl  ·  Ambystoma mexicanum  ·  Mexique');
  etiquette(c, u, 8.7, 10.3, 'IL NE SAIT PAS POURQUOI', W * .7, 170);
  const kt = fenetre(u, K.poisson, 13.4, .15);
  if (kt > 0) {
    const e = 1 + (1 - easeOut((u - K.poisson) / .25)) * 1.2;
    c.save(); c.globalAlpha = kt; c.translate(W * .72, H * .24); c.rotate(-.12); c.scale(e, e);
    c.strokeStyle = '#d7263d'; c.lineWidth = 12; c.beginPath(); c.roundRect(-330, -70, 660, 140, 20); c.stroke();
    titre(c, 'PAS UN POISSON', 0, 0, 78, { couleur: '#d7263d', contour: '#fff6dc', ombre: false });
    c.restore();
  }
  const ks = fenetre(u, K.sala, K.cousin - .2, .3);
  if (ks > 0) {
    titre(c, 'UNE SALAMANDRE', W * .72, H * .2, 70, { couleur: '#fff6dc', contour: '#1d3a34', alpha: ks });
    titre(c, '…qui ne grandit jamais', W * .72, H * .2 + 70, 44, { couleur: '#ffd23f', contour: '#1d3a34', poids: 700, alpha: fenetre(u, K.jamais, K.cousin - .2, .3) });
  }
  etiquette(c, u, K.cousin + .3, KEV_DUREE - .3, 'LE PETER PAN DES AMPHIBIENS', W * .5, 150, .03);
  if (fondu) noir(c, Math.max(1 - u / .5, sstep(KEV_DUREE - .6, KEV_DUREE, u)));
}
