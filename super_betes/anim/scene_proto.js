// Prototype Super-Bêtes : plan 1 = ouverture de l'épisode (Gérard le tardigrade), plan 2 = Kévin l'axolotl.
// Minutage calé mot à mot sur les voix (voix/teaser.mp3 démarre à 0,5 s, voix/axolotl.mp3 à P1 + 0,6 s).
const P1 = 34.4, P2 = 22.8, DUREE = P1 + P2;
const PISTES = [['voix/teaser.mp3', .5, 1], ['voix/axolotl.mp3', P1 + .6, 1]];

// interpolation entre images clés [[t, valeur], ...] (valeurs nombres ou tableaux), lissée
function cle(t, ks) {
  if (t <= ks[0][0]) return ks[0][1]; if (t >= ks[ks.length - 1][0]) return ks[ks.length - 1][1];
  for (let i = 0; i < ks.length - 1; i++) { const [t0, a] = ks[i], [t1, b] = ks[i + 1]; if (t <= t1) { const k = ease((t - t0) / (t1 - t0)); return Array.isArray(a) ? a.map((v, j) => lerp(v, b[j], k)) : lerp(a, b, k); } }
}
const fenetre = (t, a, b, f = .35) => Math.min(sstep(a, a + f, t), 1 - sstep(b - f, b, t));
function noir(c, a) { if (a > 0) { c.fillStyle = `rgba(0,0,0,${clamp(a)})`; c.fillRect(0, 0, W, H); } }
function motCle(c, t, txt, a, b, coul, sous) {
  const k = fenetre(t, a, b, .3); if (k <= 0) return;
  const e = 1 + (1 - easeOut((t - a) / .4)) * .35 + (t - a) * .02;
  c.save(); c.shadowColor = coul; c.shadowBlur = 60;
  titre(c, txt, W / 2, H * .2, 120, { couleur: '#ffffff', contour: 'rgba(10,20,40,.9)', alpha: k, echelle: e, espace: 8 });
  if (sous) titre(c, sous, W / 2, H * .2 + 100, 40, { couleur: coul, contour: 'rgba(10,20,40,.9)', poids: 700, alpha: k, espace: 6 });
  c.restore();
}
// carton de prénom : pastille (numéro ou icône) + PRÉNOM + espèce
function cartonPrenom(c, t, a, b, pastille, prenom, espece) {
  const k = fenetre(t, a, b, .35); if (k <= 0) return;
  const x = lerp(-800, 0, easeOut((t - a) / .5)), pop = 1 + Math.sin(clamp((t - a - .25) / .35) * Math.PI) * .12;
  c.save(); c.translate(x, 0); c.globalAlpha = k;
  c.save(); c.translate(175, 885); c.scale(pop, pop); c.rotate(-.05);
  c.fillStyle = '#ffd23f'; c.strokeStyle = '#3a1d0c'; c.lineWidth = 8; c.beginPath(); c.roundRect(-85, -85, 170, 170, 30); c.fill(); c.stroke();
  titre(c, pastille, 0, 2, 66, { couleur: '#3a1d0c', contour: '#ffd23f', ombre: false });
  c.restore();
  titre(c, prenom, 300, 858, 104, { align: 'left', couleur: '#fff6dc', contour: '#3a1d0c', echelle: pop });
  titre(c, espece, 304, 940, 36, { align: 'left', couleur: '#ffd23f', contour: '#3a1d0c', poids: 700 });
  c.restore();
}
function etiquette(c, t, a, b, txt, x, y, ang = -.06) {
  const k = fenetre(t, a, b, .3); if (k <= 0) return;
  const yy = lerp(y - 260, y, easeOut((t - a) / .5));
  c.save(); c.font = '900 46px Montserrat'; const w = c.measureText(txt).width + 90;
  c.globalAlpha = k; c.translate(x, yy); c.rotate(ang);
  c.fillStyle = '#fff6dc'; c.strokeStyle = '#3a1d0c'; c.lineWidth = 8; c.beginPath(); c.roundRect(-w / 2, -60, w, 120, 24); c.fill(); c.stroke();
  titre(c, txt, 0, 0, 46, { couleur: '#3a1d0c', contour: '#fff6dc', ombre: false });
  c.restore();
}

// ---------- Plan 1 : Gérard ----------
const G = { revele: 11.2, recul: 21.0, titre: 28.9, episode: 31.0 };
function plan1(c, t) {
  const marcheT = Math.min(t, G.revele) + Math.min(Math.max(0, t - G.recul), 5);
  const tx = 640 + marcheT * 26, marche = marcheT * 3.6;
  const gros = t >= G.revele && t < G.recul;
  const cam = gros ? { x: tx + 110, y: solY(tx) - 210, z: cle(t, [[G.revele, 2.05], [G.recul, 2.3]]) }
    : t < G.revele ? { x: cle(t, [[0, 940], [G.revele, 1040]]), y: cle(t, [[0, 600], [G.revele, 650]]), z: cle(t, [[0, 1.0], [G.revele, 1.3]]) }
      : { x: cle(t, [[G.recul, tx + 150], [G.recul + 3, 1150]]), y: cle(t, [[G.recul, 650], [G.recul + 3, 600]]), z: cle(t, [[G.recul, 1.5], [G.recul + 3.2, 1.12]]) };
  const nuit = t < G.revele ? cle(t, [[0, 1], [10, .85]]) : 0;
  // regard : vers l'avant, puis vers la caméra quand on dit son prénom
  const regard = gros ? cle(t, [[G.revele, [.6, 0]], [G.revele + .8, [-.15, .25]]]) : t > G.titre ? [-.1, .2] : [.6, .05];
  const blase = fenetre(t, 14.0, 16.2, .25);            // « Oui. Gérard. » : paupières mi-closes, plus de sourire
  const ferme = Math.max(clignement(t, 3), blase * .55);
  const sourire = gros ? .6 - blase * 1.0 : .7;
  const saut = t > G.titre && t < G.titre + 1.4 ? Math.abs(Math.sin((t - G.titre) / .7 * Math.PI)) * 55 : 0;
  const joie = fenetre(t, G.titre - .1, P1 - 1, .3);
  sceneMousse(c, t, cam, (c) => tardigrade(c, tx, solY(tx) - saut, 1, { marche, regard, ferme: Math.max(ferme, joie * .45), sourire: sourire + joie * .8, bouche: joie * .6, respire: t * 2 }), { nuit });
  motCle(c, t, 'VIDE SPATIAL', .6, 3.2, '#8fd0ff', 'il a survécu');
  motCle(c, t, '−272 °C', 3.5, 5.9, '#b8ecff', 'presque le zéro absolu');
  motCle(c, t, 'RADIATIONS ×1000', 6.9, 10.9, '#d6ff7a', 'mortelles pour un humain');
  cartonPrenom(c, t, 12.2, 17.6, 'N°2', 'GÉRARD', 'tardigrade  ·  0,5 mm  ·  increvable');
  etiquette(c, t, 18.6, 20.8, 'ASPIRATEUR RATÉ ?', W * .72, 150);
  etiquette(c, t, 25.3, 28.6, 'ET ENCORE, LUI C\'EST LE PLUS NORMAL', W * .5, 160, .03);
  const kl = fenetre(t, G.titre, P1 - .2, .25);
  if (kl > 0) {
    const e = 1 + (1 - easeOut((t - G.titre) / .5)) * .6 - Math.sin(clamp((t - G.titre) / .5) * Math.PI) * .08;
    c.save(); c.fillStyle = `rgba(10,20,5,${kl * .35})`; c.fillRect(0, 0, W, H); c.restore();
    titre(c, 'SUPER-BÊTES', W / 2, H * .3, 170, { couleur: '#ffd23f', contour: '#3a1d0c', alpha: kl, echelle: e, espace: 6 });
    titre(c, 'ÉPISODE 1  ·  LES IMMORTELS', W / 2, H * .3 + 130, 58, { couleur: '#fff6dc', contour: '#3a1d0c', poids: 800, alpha: fenetre(t, G.episode, P1 - .2, .3), espace: 5, echelle: 1 + (1 - easeOut((t - G.episode) / .4)) * .2 });
  }
  noir(c, Math.max(1 - t / .6, sstep(P1 - .5, P1, t)));
}

// ---------- Plan 2 : Kévin ----------
const K = { proche: 6.3, loin: 10.2, poisson: 11.2, sala: 13.6, jamais: 15.6, cousin: 18.9 };
function plan2(c, u) {
  const ax = cle(u, [[0, -250], [4.6, 860], [P2, 980]]), ay = cle(u, [[0, 600], [4.6, 520], [P2, 500]]) + Math.sin(u * 1.3) * 10;
  const proche = (u > K.proche && u < K.loin) || u > K.cousin;
  const cam = proche ? { x: (ax + 60) - W / 2, y: (ay - 60) - H / 2, z: u > K.cousin ? cle(u, [[K.cousin, 1.5], [P2, 1.7]]) : cle(u, [[K.proche, 1.6], [K.loin, 1.8]]) }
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
  etiquette(c, u, K.cousin + .3, P2 - .3, 'LE PETER PAN DES AMPHIBIENS', W * .5, 150, .03);
  noir(c, Math.max(1 - u / .5, sstep(P2 - .6, P2, u)));
}
function frame(c, t) { if (t < P1) plan1(c, t); else plan2(c, t - P1); }
