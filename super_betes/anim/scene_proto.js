// Prototype Super-Bêtes : plan 1 = ouverture de l'épisode (tardigrade), plan 2 = présentation de l'axolotl.
// Minutage calé sur les voix (voix/teaser.mp3 démarre à 0,5 s, voix/axolotl.mp3 à 24,6 s).
const P1 = 24, P2 = 13.4, DUREE = P1 + P2;
const PISTES = [['voix/teaser.mp3', .5, 1], ['voix/axolotl.mp3', P1 + .6, 1]];

// interpolation entre images clés [[t, valeur], ...] (valeurs nombres ou tableaux), lissée
function cle(t, ks) {
  if (t <= ks[0][0]) return ks[0][1]; if (t >= ks[ks.length - 1][0]) return ks[ks.length - 1][1];
  for (let i = 0; i < ks.length - 1; i++) { const [t0, a] = ks[i], [t1, b] = ks[i + 1]; if (t <= t1) { const k = ease((t - t0) / (t1 - t0)); return Array.isArray(a) ? a.map((v, j) => lerp(v, b[j], k)) : lerp(a, b, k); } }
}
const fenetre = (t, a, b, f = .35) => Math.min(sstep(a, a + f, t), 1 - sstep(b - f, b, t));
function motCle(c, t, txt, a, b, coul, sous) {
  const k = fenetre(t, a, b, .3); if (k <= 0) return;
  const e = 1 + (1 - easeOut((t - a) / .4)) * .35 + (t - a) * .02;
  c.save(); c.globalCompositeOperation = 'source-over';
  c.shadowColor = coul; c.shadowBlur = 60; titre(c, txt, W / 2, H * .2, 120, { couleur: '#ffffff', contour: 'rgba(10,20,40,.9)', alpha: k, echelle: e, espace: 8 });
  if (sous) titre(c, sous, W / 2, H * .2 + 100, 40, { couleur: coul, contour: 'rgba(10,20,40,.9)', poids: 700, alpha: k, espace: 6 });
  c.restore();
}

function plan1(c, t) {
  // marche : avance pendant l'ouverture, s'arrête pour le gros plan, repart ensuite
  const avance = Math.min(t, 10.2) * 26 + Math.min(Math.max(0, t - 15.3), 3.2) * 26;
  const tx = 700 + avance, marche = (Math.min(t, 10.2) + Math.min(Math.max(0, t - 15.3), 3.2)) * 3.6;
  const gros = t >= 10.2 && t < 15.3;
  const cam = gros ? { x: tx + 110, y: solY(tx) - 210, z: cle(t, [[10.2, 2.05], [15.3, 2.25]]) }
    : t < 10.2 ? { x: cle(t, [[0, 1000], [10.2, 1080]]), y: cle(t, [[0, 600], [10.2, 650]]), z: cle(t, [[0, 1.0], [10.2, 1.3]]) }
      : { x: cle(t, [[15.3, tx + 150], [18, 1150]]), y: cle(t, [[15.3, 650], [18, 600]]), z: cle(t, [[15.3, 1.5], [18.2, 1.12]]) };
  const nuit = t < 10.2 ? cle(t, [[0, 1], [9, .85]]) : 0;
  // regard : vers l'avant, puis vers la caméra (pupilles au centre, un peu vers le bas) pendant la blague
  const regard = gros ? cle(t, [[10.2, [.6, 0]], [11.2, [-.15, .25]]]) : t > 18.6 ? [-.1, .2] : [.6, .05];
  const ferme = gros ? Math.max(clignement(t, 3), fenetre(t, 13.6, 14.6, .25) * .55) : clignement(t, 3);
  const saut = t > 18.7 && t < 20.1 ? Math.abs(Math.sin((t - 18.7) / .7 * Math.PI)) * 55 : 0; // deux petits sauts de joie
  const joie = fenetre(t, 18.6, 22.6, .3);
  sceneMousse(c, t, cam, (c) => tardigrade(c, tx, solY(tx) - saut, 1, { marche, regard, ferme: Math.max(ferme, joie * .45), sourire: gros ? cle(t, [[10.2, .6], [12.6, .6], [13.4, -.4]]) : 0.7 + joie * .8, bouche: joie * .6, respire: t * 2 }), { nuit });
  // mots-clés dramatiques de l'ouverture
  motCle(c, t, 'VIDE SPATIAL', .6, 2.7, '#8fd0ff', 'il a survécu');
  motCle(c, t, '−272 °C', 3.1, 5.2, '#b8ecff', 'presque le zéro absolu');
  motCle(c, t, 'RADIATIONS ×1000', 5.6, 9.9, '#d6ff7a', 'mortelles pour un humain');
  // « bulle » de pensée pendant le gros plan : petite étiquette qui tombe
  if (gros) {
    const k = fenetre(t, 11.6, 15.1, .3), y = lerp(-120, 150, easeOut((t - 11.6) / .5));
    c.save(); c.globalAlpha = k; c.translate(W * .73, y); c.rotate(-.06);
    c.fillStyle = '#fff6dc'; c.strokeStyle = '#3a1d0c'; c.lineWidth = 8; c.beginPath(); c.roundRect(-330, -60, 660, 120, 24); c.fill(); c.stroke();
    titre(c, 'ASPIRATEUR RATÉ ?', 0, 0, 46, { couleur: '#3a1d0c', contour: '#fff6dc', ombre: false });
    c.restore();
  }
  // titre de la série
  const kl = fenetre(t, 18.7, P1 - .2, .25);
  if (kl > 0) {
    const e = 1 + (1 - easeOut((t - 18.7) / .5)) * .6 - Math.sin(clamp((t - 18.7) / .5) * Math.PI) * .08;
    c.save(); c.fillStyle = `rgba(10,20,5,${kl * .35})`; c.fillRect(0, 0, W, H); c.restore();
    titre(c, 'SUPER-BÊTES', W / 2, H * .3, 170, { couleur: '#ffd23f', contour: '#3a1d0c', alpha: kl, echelle: e, espace: 6 });
    const ks = fenetre(t, 20.9, P1 - .2, .3);
    titre(c, 'ÉPISODE 1  ·  LES IMMORTELS', W / 2, H * .3 + 130, 58, { couleur: '#fff6dc', contour: '#3a1d0c', poids: 800, alpha: ks, espace: 5, echelle: 1 + (1 - easeOut((t - 20.9) / .4)) * .2 });
  }
  noir(c, Math.max(1 - t / .6, sstep(P1 - .5, P1, t)));
}

function plan2(c, u) {
  const ax = cle(u, [[0, -250], [4.2, 880], [13.4, 960]]), ay = cle(u, [[0, 600], [4.2, 520], [13.4, 500]]) + Math.sin(u * 1.3) * 10;
  const proche = u > 2.2 && u < 5.6;
  const cam = proche ? { x: (ax + 60) - W / 2, y: (ay - 60) - H / 2, z: cle(u, [[2.2, 1.6], [5.6, 1.8]]) } : { x: cle(u, [[0, -150], [4, 0], [5.6, 60], [13.4, 120]]), y: 0, z: cle(u, [[5.6, 1.15], [13.4, 1.25]]) };
  const nage = cle(u, [[0, .9], [4.2, .55], [6, .4]]);
  const regard = proche ? [-.1, .15] : [.6, 0];
  const bulles = [];
  for (let i = 0; i < 14; i++) { const n = Math.floor(u / 1.9) - i, t0 = n * 1.9 + hash(n) * .8; const d = u - t0; if (d > 0 && d < 6) bulles.push([ax * 1 + 70 + Math.sin(d * 3 + n) * 12 + hash(n + 3) * 40, ay - 120 - d * 110, 5 + hash(n + 1) * 9]); }
  sceneCanal(c, u + 30, cam, (c) => axolotl(c, ax, ay, .85, { t: u * (1 + nage), nage, ferme: clignement(u, 5), regard, sourire: proche ? 1.4 : 1, pattes: u * 1.4 }), bulles);
  // bandeau d'animal : numéro + nom + nom scientifique
  const kb = fenetre(u, .8, 5.4, .35);
  if (kb > 0) {
    const x = lerp(-700, 0, easeOut((u - .8) / .5));
    c.save(); c.translate(x, 0); c.globalAlpha = kb;
    c.fillStyle = '#ffd23f'; c.strokeStyle = '#3a1d0c'; c.lineWidth = 8; c.beginPath(); c.roundRect(90, 800, 170, 170, 30); c.fill(); c.stroke();
    titre(c, 'N°5', 175, 885, 66, { couleur: '#3a1d0c', contour: '#ffd23f', ombre: false });
    titre(c, "L'AXOLOTL", 300, 860, 92, { align: 'left', couleur: '#fff6dc', contour: '#3a1d0c' });
    titre(c, 'Ambystoma mexicanum  ·  Mexique', 304, 935, 36, { align: 'left', couleur: '#ffd23f', contour: '#3a1d0c', poids: 700 });
    c.restore();
  }
  // tampon « PAS UN POISSON »
  const kt = fenetre(u, 6.3, 8.4, .15);
  if (kt > 0) {
    const e = 1 + (1 - easeOut((u - 6.3) / .25)) * 1.2;
    c.save(); c.globalAlpha = kt; c.translate(W * .72, H * .24); c.rotate(-.12); c.scale(e, e);
    c.strokeStyle = '#d7263d'; c.lineWidth = 12; c.beginPath(); c.roundRect(-330, -70, 660, 140, 20); c.stroke();
    titre(c, 'PAS UN POISSON', 0, 0, 78, { couleur: '#d7263d', contour: '#fff6dc', ombre: false });
    c.restore();
  }
  const ks = fenetre(u, 8.3, P2, .3);
  if (ks > 0) {
    titre(c, 'UNE SALAMANDRE', W * .72, H * .2, 70, { couleur: '#fff6dc', contour: '#1d3a34', alpha: ks });
    titre(c, '…qui ne grandit jamais', W * .72, H * .2 + 70, 44, { couleur: '#ffd23f', contour: '#1d3a34', poids: 700, alpha: fenetre(u, 9.7, P2, .3) });
  }
  noir(c, Math.max(1 - u / .5, sstep(P2 - .6, P2, u)));
}
function noir(c, a) { if (a > 0) { c.fillStyle = `rgba(0,0,0,${clamp(a)})`; c.fillRect(0, 0, W, H); } }
function frame(c, t) { if (t < P1) plan1(c, t); else plan2(c, t - P1); }
