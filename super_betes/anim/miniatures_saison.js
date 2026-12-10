// Miniatures des épisodes 4 à 8 : 5 miniatures 16:9 (MINIS16) et 15 couvertures de Shorts (ajoutées à MINIS).
// Chargé après miniatures_shorts.js (fondRayons, ajuste, titres, sticker, badge). Rendu : anim/rendu_miniatures.sh
// ---------------------------------------------------------------- 16:9 (1920×1080)
function mini16(c, o) {
  const g = c.createRadialGradient(1350, 560, 60, 1350, 560, 1400); g.addColorStop(0, o.fond[0]); g.addColorStop(1, o.fond[1]); c.fillStyle = g; c.fillRect(0, 0, W, H);
  c.save(); c.translate(1350, 560); c.fillStyle = 'rgba(255,255,255,.07)'; for (let i = 0; i < 18; i++) { c.rotate(Math.PI / 9); c.beginPath(); c.moveTo(0, 0); c.lineTo(2400, -180); c.lineTo(2400, 180); c.closePath(); c.fill(); } c.restore();
  if (o.deco) o.deco(c);
  ajuste(c, o.animal, o.ax || 1350, o.ay || 600, o.aw || 1000, o.ah || 860, o.ang || 0);
  const d = c.createLinearGradient(0, 0, 1100, 0); d.addColorStop(0, 'rgba(0,0,0,.6)'); d.addColorStop(.6, 'rgba(0,0,0,.3)'); d.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = d; c.fillRect(0, 0, W, H);
  const tl = (txt, t) => { c.font = `900 ${t}px Montserrat`; const w = c.measureText(txt).width; return w > 880 ? Math.floor(t * 880 / w) : t; };
  titre(c, o.l1, 480, 250, tl(o.l1, 140), { couleur: CREME, contour: BRUN });
  titre(c, o.l2, 480, 430, tl(o.l2, 190), { couleur: JAUNE, contour: BRUN });
  if (o.sous) titre(c, o.sous, 480, 570, 60, { couleur: '#fff', contour: BRUN, poids: 800 });
  { c.save(); c.translate(480, 790); c.rotate(-.08); c.font = '900 80px Montserrat'; const w0 = c.measureText(o.sticker).width, ts = Math.min(80, Math.floor(80 * 740 / w0)), w = w0 * ts / 80 + 90; c.fillStyle = '#fff'; c.strokeStyle = o.coul || ROUGE; c.lineWidth = 14; c.beginPath(); c.roundRect(-w / 2, -75, w, 150, 18); c.fill(); c.stroke(); titre(c, o.sticker, 0, 0, ts, { couleur: o.coul || ROUGE, contour: '#fff', ombre: false }); c.restore(); }
  c.save(); c.translate(1700, 110); c.rotate(.08); c.fillStyle = ROUGE; c.strokeStyle = BRUN; c.lineWidth = 8; c.beginPath(); c.roundRect(-190, -50, 380, 100, 50); c.fill(); c.stroke(); titre(c, 'SUPER-BÊTES', 0, 2, 50, { couleur: '#fff', contour: '#8a1010', ombre: false }); c.restore();
  if (o.num) { c.save(); c.translate(1790, 980); titre(c, '#' + o.num, 0, 0, 90, { couleur: '#fff', contour: BRUN }); c.restore(); }
}
const MINIS16 = [
  (c) => mini16(c, { num: 4, fond: ['#e8d8a8', '#3a6a8a'], deco: (c) => rosace(c, 1350, 760, 900, 1, .4, 'rgba(120,100,60,.5)'), animal: (k) => poissonGlobe(k, 0, 0, 1, { sourire: 1, regard: [-.3, .1], nage: 1 }), ay: 560, aw: 880, ah: 640, ang: -.1,
    l1: 'CE POISSON', l2: 'EST UN ARTISTE', sous: '(2 mètres… sans les mains)', sticker: 'CHEF-D\'ŒUVRE', coul: '#1a6ab0' }),
  (c) => mini16(c, { num: 5, fond: ['#ffe060', '#3a1a5a'], deco: (c) => { for (let i = 0; i < 5; i++) teteMort(c, 820 + i * 200, 990, 46); }, animal: (k) => grenouilleDoree(k, 0, 0, 1, { sourire: .9, regard: [-.2, .2] }), ay: 640, aw: 1000, ah: 720,
    l1: 'NE LA TOUCHEZ', l2: 'SURTOUT PAS', sous: '(5 cm… et 5 têtes de mort)', sticker: 'NE PAS LÉCHER', coul: '#6a3aa0' }),
  (c) => mini16(c, { num: 6, fond: ['#bfe4ff', '#1a3a7a'], deco: (c) => { radar(c, 1780, 900, 1.2, .25, '389', 0, 0); for (let i = 0; i < 8; i++) { c.strokeStyle = 'rgba(255,255,255,.7)'; c.lineWidth = 10; c.beginPath(); c.moveTo(1150 + i * 40, 40); c.lineTo(1150 + i * 40, 300); c.stroke(); } }, animal: (k) => faucon(k, 0, 0, 1, { pique: 1, membrane: 0 }), ay: 560, aw: 620, ah: 900, ang: .5,
    l1: 'FLASHÉ À', l2: '389 KM/H', sous: '(sans moteur, sans essence)', sticker: 'RECORD DU MONDE' }),
  (c) => mini16(c, { num: 7, fond: ['#3a5aa0', '#02060e'], deco: (c) => { for (let i = 0; i < 60; i++) rond(c, 700 + hash(i) * 1220, hash(i + 3) * H, 3, 'rgba(255,255,255,.4)'); }, animal: (k) => pieuvreFonds(k, 0, 0, 1, { oeufs: 1, sourire: .6, regard: [-.2, .2] }), ay: 600, aw: 900, ah: 860,
    l1: '4 ANS ½', l2: 'SANS MANGER', sous: '(pour garder ses œufs)', sticker: 'MÈRE DE L\'ANNÉE', coul: '#2a8a3a' }),
  (c) => mini16(c, { num: 8, fond: ['#3a6ab0', '#0a1430'], deco: (c) => { boussole(c, 1720, 830, 150, .6); planete(c, 1050, 250, 140, .4); }, animal: (k) => caouanne(k, 0, 0, 1, { nage: 1, sourire: .9, regard: [-.3, .1] }), ay: 600, aw: 1000, ah: 760, ang: -.08,
    l1: 'ELLE A UN', l2: '6e SENS', sous: '(et elle traverse l\'océan avec)', sticker: 'FIN DE SAISON', coul: '#1a6ab0' }),
];
// ---------------------------------------------------------------- couvertures des Shorts (1080×1920)
MINIS.push(
  // ép. 4 · Les Bâtisseurs
  { id: 'herve_artiste', f: (c) => { fondRayons(c, '#e8d8a8', '#2a5a7a', MW / 2, 1150); rosace(c, MW / 2, 1300, 1000, 1, .45, 'rgba(120,100,60,.5)');
      ajuste(c, (k) => poissonGlobe(k, 0, 0, 1, { sourire: 1, regard: [.2, .1], nage: 1 }), MW / 2, 1120, 900, 640, -.08);
      titres(c, 'CE POISSON', 'EST UN ARTISTE', '(2 mètres de dessin)'); sticker(c, 'SANS LES MAINS', 1720, '#1a6ab0'); } },
  { id: 'didier_vu_espace', f: (c) => { fondRayons(c, '#1a2a5a', '#05060f', MW / 2, 1150); etoiles(c); planete(c, MW / 2, 2050, 560, .3);
      ajuste(c, (k) => castor(k, 0, 0, 1, { casque: 1, sourire: 1, regard: [.2, 0] }), MW / 2, 1150, 1000, 760);
      titres(c, 'SON BARRAGE', 'SE VOIT DE L\'ESPACE', '(850 mètres, sans permis)'); sticker(c, 'CHANTIER EN COURS', 1720, '#e0a020'); } },
  { id: 'thierry_garconniere', f: (c) => { fondRayons(c, '#9ad0ff', '#1a2a6a', MW / 2, 1150); decoBleue(c, MW / 2, 1500, 2.2, 1);
      ajuste(c, (k) => jardinier(k, 0, 0, 1, { objet: 'bouchon', sourire: 1, regard: [.2, 0] }), MW / 2, 1120, 960, 760);
      titres(c, 'IL DÉCORE', 'TOUT EN BLEU', '(et il sabote le voisin)'); sticker(c, 'DRAGUEUR DE L\'ANNÉE', 1720, '#3a5ab0'); } },
  // ép. 5 · Les Empoisonneurs
  { id: 'dorothee_mortelle', f: (c) => { fondRayons(c, '#ffe060', '#2a0e4a', MW / 2, 1150); for (let i = 0; i < 5; i++) teteMort(c, 180 + i * 180, 1500, 50);
      ajuste(c, (k) => grenouilleDoree(k, 0, 0, 1, { sourire: .9, regard: [0, .2] }), MW / 2, 1110, 1000, 700);
      titres(c, '5 CENTIMÈTRES', 'ET MORTELLE', '(assez pour 10 humains)'); sticker(c, 'NE PAS LÉCHER', 1720, '#6a3aa0'); } },
  { id: 'bertrand_crapaud', f: (c) => { fondRayons(c, '#ffb070', '#3a1a0a', MW / 2, 1150);
      ajuste(c, (k) => { crapaud(k, -150, 0, 1, { degout: 1, bouche: 1 }); bombardier(k, 450, -20, .7, { jet: 1, gluant: 1, sourire: 1 }); }, MW / 2, 1150, 1040, 700);
      titres(c, 'AVALÉ…', 'ET IL RESSORT', '(le crapaud vomit)'); sticker(c, 'BOUM.', 1720); } },
  { id: 'laurent_coude', f: (c) => { fondRayons(c, '#4a5aa0', '#0a1030', MW / 2, 1150); etoiles(c, 40);
      ajuste(c, (k) => loris(k, 0, 0, 1, { bras: 1, dents: 1, glande: 1, sourire: .2 }), MW / 2, 1140, 900, 860);
      titres(c, 'IL LÈCHE SON COUDE', 'POUR MORDRE', '(primate venimeux)'); sticker(c, 'PAS DE CHATOUILLES', 1720); } },
  // ép. 6 · Les Rapides
  { id: 'frederic_389', f: (c) => { fondRayons(c, '#9fd4ff', '#1a3a7a', MW / 2, 1150); for (let i = 0; i < 9; i++) { c.strokeStyle = 'rgba(255,255,255,.7)'; c.lineWidth = 10; c.beginPath(); c.moveTo(300 + i * 60, 700); c.lineTo(300 + i * 60, 900); c.stroke(); } radar(c, 880, 1780, 1, .25, '389', 0, 0);
      ajuste(c, (k) => faucon(k, 0, 0, 1, { pique: 1 }), MW / 2, 1180, 560, 900, .4);
      titres(c, 'FLASHÉ À', '389 KM/H', '(le plus rapide du monde)'); sticker(c, 'SANS MOTEUR', 1720); } },
  { id: 'hugo_menteur', f: (c) => { fondRayons(c, '#3aa0e0', '#0a2a5a', MW / 2, 1150);
      ajuste(c, (k) => voilier(k, 0, 0, 1, { rayures: 1 }), MW / 2, 1150, 1040, 760, -.15);
      titres(c, 'LE POISSON LE + RAPIDE ?', 'IL A MENTI', '(sur son CV)'); sticker(c, '110 → 35 KM/H', 1720); } },
  { id: 'odile_ejectable', f: (c) => { fondRayons(c, '#8ad0a0', '#0a2a14', MW / 2, 1150);
      ajuste(c, (k) => fourmiPiege(k, 0, 0, 1, { ouvert: 1, sourire: 1 }), MW / 2, 1150, 1000, 760, -.35);
      titres(c, 'ELLE S\'ÉJECTE', 'AVEC SES DENTS', '(mâchoires à 230 km/h)'); sticker(c, 'CLAC !', 1720, '#e0702a'); } },
  // ép. 7 · Les Parents
  { id: 'odette_53_mois', f: (c) => { fondRayons(c, '#2a4a8a', '#02060e', MW / 2, 1150); etoiles(c, 60);
      ajuste(c, (k) => pieuvreFonds(k, 0, 0, 1, { oeufs: 1, sourire: .6 }), MW / 2, 1150, 960, 900);
      titres(c, '4 ANS ½', 'SANS MANGER', '(pour garder ses œufs)'); sticker(c, 'RECORD ABSOLU', 1720, '#2a8a3a'); } },
  { id: 'hippolyte_papa_enceint', f: (c) => { fondRayons(c, '#3ab0b0', '#0a3a4a', MW / 2, 1150); for (let i = 0; i < 40; i++) bebeHippo(c, hash(i) * MW, 800 + hash(i + 5) * 900, 1, hash(i + 2) - .5);
      ajuste(c, (k) => hippocampe(k, 0, 0, 1, { ventre: 1, sourire: 1 }), MW / 2, 1150, 700, 960);
      titres(c, 'CE PAPA', 'EST ENCEINT', '(et pas pour de rire)'); sticker(c, 'JUSQU\'À 1000 BÉBÉS', 1720, '#e05a8a'); } },
  { id: 'sabine_maman_buffet', f: (c) => { fondRayons(c, '#c89a6a', '#2a1408', MW / 2, 1150);
      ajuste(c, (k) => { cecilie(k, 0, 0, 1, { peau: 1 }); for (let i = 0; i < 3; i++) bebeCecilie(k, -200 + i * 220, 160, 1.2, i, 1); }, MW / 2, 1150, 1000, 700);
      titres(c, 'SES BÉBÉS', 'MANGENT SA PEAU', '(et elle est d\'accord)'); sticker(c, 'MAMAN BUFFET', 1720); } },
  // ép. 8 · Les Super-Sens
  { id: 'melanie_300000', f: (c) => { fondRayons(c, '#4a4a9a', '#0a0a2a', MW / 2, 1150); etoiles(c, 60);
      ajuste(c, (k) => teigne(k, 0, 0, 1, { ecouteurs: 1, vol: 1, sourire: 1 }), MW / 2, 1150, 960, 800);
      titres(c, 'ELLE ENTEND', '300 000 HZ', '(record du monde animal)'); sticker(c, 'OREILLES SUR LE VENTRE', 1720, '#1a6ab0'); } },
  { id: 'raymond_chaleur', f: (c) => { fondRayons(c, '#ff8a3a', '#2a0a1a', MW / 2, 1150);
      ajuste(c, (k) => crotale(k, 0, 0, 1, { fossette: 1, sonnette: 1, langue: 1 }), MW / 2, 1150, 1000, 800);
      titres(c, 'IL VOIT', 'LA CHALEUR', '(dans le noir total)'); sticker(c, 'INFRAROUGE GRATUIT', 1720, '#e0702a'); } },
  { id: 'etienne_eclair', f: (c) => { fondRayons(c, '#ff9ab0', '#2a0a14', MW / 2, 1150);
      ajuste(c, (k) => condylure(k, 0, 0, 1, { etoile: 1, tapote: 1 }), MW / 2, 1150, 1000, 700);
      titres(c, 'IL MANGE EN', '0,12 SECONDE', '(avec une étoile sur le nez)'); sticker(c, 'PLUS RAPIDE DU MONDE', 1720, '#e05a8a'); } },
);
