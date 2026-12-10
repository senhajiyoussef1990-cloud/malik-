// Miniatures verticales (1080×1920) des 9 Shorts. Rendu : outils/miniatures_shorts.sh
// Chaque miniature : fond à rayons, badge SUPER-BÊTES, titre en 2 lignes, l'animal en très grand, une étiquette.
const MW = 1080, MH = 1920;
// dessine l'animal hors écran à l'échelle 1, mesure sa boîte, puis le pose agrandi dans la zone voulue
function ajuste(c, dessin, cx, cy, maxW, maxH, ang = 0) {
  const q = document.createElement('canvas'); q.width = 3600; q.height = 2600; const k = q.getContext('2d');
  k.translate(1800, 1500); dessin(k); const im = k.getImageData(0, 0, q.width, q.height).data;
  let x0 = q.width, y0 = q.height, x1 = 0, y1 = 0;
  for (let y = 0; y < q.height; y += 2) for (let x = 0; x < q.width; x += 2) if (im[(y * q.width + x) * 4 + 3] > 20) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
  const w = x1 - x0, h = y1 - y0, s = Math.min(maxW / w, maxH / h);
  c.save(); c.translate(cx, cy); c.rotate(ang); c.drawImage(q, x0, y0, w, h, -w * s / 2, -h * s / 2, w * s, h * s); c.restore();
}
function fondRayons(c, c1, c2, cx, cy) {
  const g = c.createRadialGradient(cx, cy, 50, cx, cy, 1300); g.addColorStop(0, c1); g.addColorStop(1, c2); c.fillStyle = g; c.fillRect(0, 0, MW, MH);
  c.save(); c.translate(cx, cy); c.fillStyle = 'rgba(255,255,255,.07)'; for (let i = 0; i < 18; i++) { c.rotate(Math.PI / 9); c.beginPath(); c.moveTo(0, 0); c.lineTo(2400, -180); c.lineTo(2400, 180); c.closePath(); c.fill(); } c.restore();
}
function etoiles(c, n = 90) { for (let i = 0; i < n; i++) rond(c, hash(i) * MW, hash(i + 77) * MH, 2 + hash(i + 3) * 3, 'rgba(255,255,255,.8)'); }
function badge(c) { c.save(); c.translate(MW / 2, 120); c.fillStyle = ROUGE; c.strokeStyle = BRUN; c.lineWidth = 8; c.beginPath(); c.roundRect(-210, -55, 420, 110, 55); c.fill(); c.stroke(); titre(c, 'SUPER-BÊTES', 0, 3, 56, { couleur: '#fff', contour: '#8a1010', ombre: false }); c.restore(); }
function taille(c, txt, t, max) { c.font = `900 ${t}px Montserrat`; const w = c.measureText(txt).width; return w > max ? Math.floor(t * max / w) : t; }
function sticker(c, txt, y, coul = ROUGE, ang = -.08) { c.save(); c.translate(MW / 2, y); c.rotate(ang); const t = taille(c, txt, 84, 860); c.font = `900 ${t}px Montserrat`; const w = c.measureText(txt).width + 90; c.fillStyle = '#fff'; c.strokeStyle = coul; c.lineWidth = 14; c.beginPath(); c.roundRect(-w / 2, -75, w, 150, 24); c.fill(); c.stroke(); titre(c, txt, 0, 4, t, { couleur: coul, contour: '#fff', ombre: false }); c.restore(); }
function titres(c, l1, l2, sous) {
  titre(c, l1, MW / 2, 330, taille(c, l1, 118, 960), { couleur: CREME, contour: BRUN });
  titre(c, l2, MW / 2, 480, taille(c, l2, 150, 960), { couleur: JAUNE, contour: BRUN });
  if (sous) titre(c, sous, MW / 2, 600, 58, { couleur: '#fff', contour: BRUN, poids: 800 });
}
const MINIS = [
  { id: 'gerard_espace', f: (c) => { fondRayons(c, '#1a2a5a', '#05060f', MW / 2, 1150); etoiles(c); planete(c, MW / 2, 2050, 560, .3);
      ajuste(c, (k) => tardigrade(k, 0, 0, 1, { sourire: 1.2, regard: [.2, -.1], salut: .8 }), MW / 2, 1160, 1040, 860);
      titres(c, 'IL A SURVÉCU', "DANS L'ESPACE", '(sans combinaison)'); sticker(c, 'IMMORTEL ?', 1720, '#1a7ad0'); } },
  { id: 'josiane_immortelle', f: (c) => { fondRayons(c, '#2a5aa0', '#08122a', MW / 2, 1150); etoiles(c, 40);
      ajuste(c, (k) => meduse(k, 0, 0, 1, { sourire: 1, brille: 1, regard: [0, .1] }), MW / 2, 1160, 880, 900);
      titres(c, 'CETTE MÉDUSE', 'NE MEURT JAMAIS', '(elle remonte le temps)'); sticker(c, '◀◀ BÉBÉ À NOUVEAU', 1720, '#c0306a'); } },
  { id: 'papy_400_ans', f: (c) => { fondRayons(c, '#2a6a9a', '#061626', MW / 2, 1150);
      ajuste(c, (k) => requin(k, 0, 0, 1, { regard: [.3, .1], sourire: .6 }), MW / 2, 1160, 1060, 760, -.3);
      titres(c, 'CE REQUIN A', '400 ANS', '(et il nage à 1 km/h)'); sticker(c, 'PLUS VIEUX QUE TOUT', 1720, '#1a6a9a'); } },
  { id: 'gilbert_fait_le_mort', f: (c) => { fondRayons(c, '#6a6a5a', '#1a1a14', MW / 2, 1200);
      c.save(); c.strokeStyle = 'rgba(255,255,255,.6)'; c.lineWidth = 8; c.setLineDash([30, 22]); c.beginPath(); c.ellipse(MW / 2, 1220, 500, 300, 0, 0, 7); c.stroke(); c.restore();
      ajuste(c, (k) => opossum(k, 0, 0, 1, { mort: 1, langue: 1, ferme: 1 }), MW / 2, 1180, 1060, 640);
      titres(c, 'IL FAIT', 'LE MORT', '(et il sent le cadavre)'); sticker(c, 'ARNAQUEUR', 1720); } },
  { id: 'vanessa_femme_fatale', f: (c) => { fondRayons(c, '#2a2a6a', '#05051a', MW / 2, 1150); etoiles(c, 60);
      const g = c.createRadialGradient(MW / 2, 1150, 0, MW / 2, 1150, 500); g.addColorStop(0, 'rgba(255,250,150,.55)'); g.addColorStop(1, 'rgba(255,250,150,0)'); c.fillStyle = g; c.fillRect(0, 0, MW, MH);
      ajuste(c, (k) => luciole(k, 0, 0, 1, { lumiere: 1, coeur: 1, sourire: 1, regard: [.2, .1] }), MW / 2, 1160, 1060, 760);
      titres(c, 'LA LUCIOLE', 'FEMME FATALE', '(1er rendez-vous… et dernier)'); sticker(c, '♥ CROC.', 1720); } },
  { id: 'mireille_mille_visages', f: (c) => { fondRayons(c, '#2a8ab0', '#0a2030', MW / 2, 1150);
      ajuste(c, (k) => pieuvre(k, 0, 0, 1, { sourire: 1, chapeau: 1, regard: [.1, .1] }), MW / 2, 1160, 960, 900);
      titres(c, 'CETTE PIEUVRE A', 'MILLE VISAGES', '(elle imite ses ennemis)'); sticker(c, 'MAÎTRE DU DÉGUISEMENT', 1720, '#6a3aa0'); } },
  { id: 'roger_six_autobus', f: (c) => { fondRayons(c, '#7ab84a', '#1a3a10', MW / 2, 1150);
      ajuste(c, (k) => bousier(k, 0, 0, 1, { muscles: 1.4, sourire: 1, regard: [.4, 0] }), MW / 2, 1160, 1040, 800);
      titres(c, 'CE SCARABÉE TIRE', '6 AUTOBUS', '(record du monde)'); sticker(c, '1141 × SON POIDS', 1720, '#c86a1a'); } },
  { id: 'mimi_bat_roger', f: (c) => { fondRayons(c, '#3a9a5a', '#0a2a14', MW / 2, 1150);
      ajuste(c, (k) => acarien(k, 0, 0, 1, { couronne: 1, sourire: 1, regard: [.2, .1] }), MW / 2, 1160, 960, 900);
      titres(c, 'GRANDE COMME', 'UN POINT', '(et plus forte que tous)'); sticker(c, 'N°1 DES INSECTES ?', 1720, '#c8301a'); } },
  { id: 'rocky_poing_80kmh', f: (c) => { fondRayons(c, '#2a7ab0', '#061a2a', MW / 2, 1150);
      ajuste(c, (k) => crevetteMante(k, 0, 0, 1, { frappe: 1, gants: 1, t: 1, sourire: 1, regard: [.5, 0] }), MW / 2, 1160, 1250, 720, -.4);
      titres(c, 'LE POING', '80 KM/H', "(sous l'eau !)"); sticker(c, 'POW !', 1720, '#d0a000'); } },
];
function frame(c) { const m = MINIS[QUEL]; c.save(); m.f(c); c.restore(); badge(c); }
