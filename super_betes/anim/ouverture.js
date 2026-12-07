// Ouverture de l'épisode 1 (Gérard), partagée par le prototype et l'épisode complet. Voix calée à 0,5 s.
const OUV_DUREE = 34.4;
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
  const joie = fenetre(t, G.titre - .1, OUV_DUREE - 1, .3);
  sceneMousse(c, t, cam, (c) => tardigrade(c, tx, solY(tx) - saut, 1, { marche, regard, ferme: Math.max(ferme, joie * .45), sourire: sourire + joie * .8, bouche: joie * .6, respire: t * 2 }), { nuit });
  motCle(c, t, 'VIDE SPATIAL', .6, 3.2, '#8fd0ff', 'il a survécu');
  motCle(c, t, '−272 °C', 3.5, 5.9, '#b8ecff', 'presque le zéro absolu');
  motCle(c, t, 'RADIATIONS ×1000', 6.9, 10.9, '#d6ff7a', 'mortelles pour un humain');
  cartonPrenom(c, t, 12.2, 17.6, 'N°2', 'GÉRARD', 'tardigrade  ·  0,5 mm  ·  increvable');
  etiquette(c, t, 18.6, 20.8, 'ASPIRATEUR RATÉ ?', W * .72, 150);
  etiquette(c, t, 25.3, 28.6, 'ET ENCORE, LUI C\'EST LE PLUS NORMAL', W * .5, 160, .03);
  const kl = fenetre(t, G.titre, OUV_DUREE - .2, .25);
  if (kl > 0) {
    const e = 1 + (1 - easeOut((t - G.titre) / .5)) * .6 - Math.sin(clamp((t - G.titre) / .5) * Math.PI) * .08;
    c.save(); c.fillStyle = `rgba(10,20,5,${kl * .35})`; c.fillRect(0, 0, W, H); c.restore();
    titre(c, 'SUPER-BÊTES', W / 2, H * .3, 170, { couleur: '#ffd23f', contour: '#3a1d0c', alpha: kl, echelle: e, espace: 6 });
    titre(c, 'ÉPISODE 1  ·  LES IMMORTELS', W / 2, H * .3 + 130, 58, { couleur: '#fff6dc', contour: '#3a1d0c', poids: 800, alpha: fenetre(t, G.episode, OUV_DUREE - .2, .3), espace: 5, echelle: 1 + (1 - easeOut((t - G.episode) / .4)) * .2 });
  }
  noir(c, Math.max(1 - t / .6, sstep(OUV_DUREE - .5, OUV_DUREE, t)));
}

