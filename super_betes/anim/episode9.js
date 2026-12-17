// Saison 2, épisode 1 « Les Gloutons » : le Buffet à volonté Super-Bêtes. Chaque gag est calé sur un mot de la narration (saison.js).
const TRANSITION = { couleur: ['#c8502a', '#6a1a0a'], mot: 'CLIENT', fin: 'L\'ADDITION', bandeau: 'BUFFET À VOLONTÉ SUPER-BÊTES' };
const FICHE_S2 = { entete: 'BUFFET SUPER-BÊTES', couleur: '#c8502a', champ: 'COMMANDE DU JOUR', jauge: 'ESTOMAC', tampon: 'INTERDIT DE BUFFET' };
Object.assign(ANCRES, { panda: [154, -390, 55], chenillePoly: [232, -64, 40], musaraigne: [164, -104, 35], python: [340, -173, 50], colibri: [66, -46, 30], baleine: [320, -50, 90] });
const plat = (c, x, y, s, contenu) => { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#fff'); c.beginPath(); c.ellipse(0, 0, 120, 30, 0, 0, 7); remplir(c); if (contenu) contenu(c); c.restore(); };
const cloche = (c, x, y, s, k = 0) => { c.save(); c.translate(x, y - k * 80); c.scale(s, s); plein(c, '#d8dce4'); c.beginPath(); c.ellipse(0, 0, 100, 80, 0, Math.PI, 0); c.closePath(); remplir(c); rond(c, 0, -84, 12, '#d8dce4'); c.restore(); };
const pancarteBuffet = (c, x, y, s, txt = 'BUFFET À VOLONTÉ') => { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#7a2a10'); const w = Math.max(600, txt.length * 34); c.beginPath(); c.roundRect(-w / 2, -70, w, 140, 20); remplir(c); titre(c, txt, 0, 0, 56, { couleur: JAUNE, contour: '#3a0a00', ombre: false }); c.restore(); };
const serveur = (c, x, y, s, o = {}) => bonhomme(c, x, y, s, { animal: 'raton', haut: '#fff', bas: '#1a1a1a', brasD: -1.5, ...o });
const horloge = (c, x, y, r, a) => { plein(c, '#fff'); c.beginPath(); c.arc(x, y, r, 0, 7); remplir(c); c.strokeStyle = BRUN; c.lineWidth = r * .08; c.lineCap = 'round'; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.sin(a) * r * .75, y - Math.cos(a) * r * .75); c.moveTo(x, y); c.lineTo(x + Math.sin(a / 12) * r * .5, y - Math.cos(a / 12) * r * .5); c.stroke(); };
const balance = (c, x, y, s, pente) => { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#8a8a9a'); c.beginPath(); c.rect(-10, -200, 20, 200); remplir(c); c.rotate(pente); c.strokeStyle = BRUN; c.lineWidth = 10; c.beginPath(); c.moveTo(-200, -200); c.lineTo(200, -200); c.stroke(); for (const sg of [-1, 1]) { plein(c, '#d8d8e0'); c.beginPath(); c.ellipse(sg * 180, -170, 70, 14, 0, 0, 7); remplir(c); } c.restore(); };

// ===================================================================== OUVERTURE : le client normal, puis Bernadette
function secOuverture() {
  const S = TL.S.s0, C = Calques();
  const T = { client: M('s0_00', 'client'), addition: M('s0_00', 'addition'), parfait: M('s0_00', 'parfait'), bern: M('s0_01', 'bernadette'), faillite: M('s0_01', 'faillite'), vide: M('s0_02', 'vide'), bienvenue: M('s0_02', 'bienvenue') };
  C.tam(T.parfait, 'CLIENT PARFAIT', W * .7, H * .3, T.bern - .5, '#2a8a3a');
  C.mot(M('s0_01', 'gros'), 'LE PLUS GROS ANIMAL', 'qui ait jamais existé', '#9fe0ff', M('s0_01', 'volonte') - .2);
  C.tam(T.faillite, 'FAILLITE', W * .5, H * .35, T.faillite + 2.6, ROUGE);
  C.eti(M('s0_02', 'trop') - .2, 'TROP · TROP VITE · TROP SOUVENT', W * .5, 150, T.bienvenue - .2);
  C.add((c, t) => titreS2(c, t, T.bienvenue, S.fin, 1, 'LES GLOUTONS', '#ffb060'), true);
  son('ding', T.client, .4); son('pop', T.addition, .4); son('tampon', T.parfait, .5); son('whoosh', T.bern - .5, .5); son('ocean', T.bern, .3); son('gloup', T.bern + 2, .6); son('fanfare', T.bienvenue, .45);
  return (c, t) => {
    if (t < T.bern - .5) {
      c.fillStyle = '#f4e4c8'; c.fillRect(0, 0, W, H); c.fillStyle = 'rgba(200,80,40,.12)'; for (let x = 0; x < W; x += 120) c.fillRect(x, 0, 60, 700);
      plein(c, '#a06a3a'); c.beginPath(); c.rect(0, 700, W, 380); remplir(c);
      pancarteBuffet(c, W / 2, 130, 1);
      // longue table du buffet
      plein(c, '#fff'); c.beginPath(); c.rect(1100, 560, 760, 60); remplir(c); plein(c, '#7a4a2a'); c.beginPath(); c.rect(1130, 620, 30, 240); c.rect(1800, 620, 30, 240); remplir(c);
      for (let i = 0; i < 4; i++) { plat(c, 1200 + i * 180, 560, .6); cloche(c, 1200 + i * 180, 552, .6, i === 1 ? .3 + .3 * Math.sin(t * 2) : 0); }
      serveur(c, 1500, 900, .8, { bouche: t > T.parfait ? 'sourire' : 'o', yeux: 'ouverts', brasD: -1.6 + Math.sin(t * 2) * .1 });
      // le client normal : un hamster en serviette
      plein(c, '#7a4a2a'); c.beginPath(); c.rect(380, 640, 420, 40); remplir(c); c.beginPath(); c.rect(400, 680, 24, 200); c.rect(760, 680, 24, 200); remplir(c);
      const n = clamp(Math.floor((t - T.client) / .8) + 1, 0, 3); plat(c, 590, 640, .7, (k) => { for (let i = 0; i < 3 - n; i++) rond(k, -30 + i * 30, -12, 10, '#e0c070'); });
      bonhomme(c, 420, 900, .7, { animal: 'hamster', haut: '#e04a4a', bas: '#3a3a5a', bouche: t > T.addition ? 'sourire' : 'o', brasD: t > T.addition ? -2.4 : -.8 });
      plein(c, '#fff'); c.beginPath(); c.moveTo(390, 650); c.lineTo(450, 650); c.lineTo(420, 720); c.closePath(); remplir(c);
      if (t > T.addition) { plein(c, '#fff'); c.beginPath(); c.roundRect(470, 380, 150, 80, 10); remplir(c); lbl(c, 'L\'ADDITION', 545, 420, 22); }
    } else {
      const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#2a7ac0'); g.addColorStop(1, '#0a1a4a'); c.fillStyle = g; c.fillRect(0, 0, W, H);
      for (let i = 0; i < 8; i++) { c.fillStyle = 'rgba(200,240,255,.08)'; c.beginPath(); c.moveTo(200 + i * 240, 0); c.lineTo(260 + i * 240, 0); c.lineTo(400 + i * 240, H); c.lineTo(300 + i * 240, H); c.fill(); }
      const k = clamp((t - T.bern) / 2.5), g2 = fen(t, T.bern + .3, T.bern + 3, .5);
      nuageKrill(c, 1450, 540, 220, t, 60, 1 - clamp((t - T.bern - 1.8) / .6));
      baleineBleue(c, lerp(300, 820, k), 560, .95, { t, gueule: g2, gorge: clamp((t - T.bern - 1.4) / 1.2), ferme: clignement(t, 2), sourire: .8 });
      if (t > T.faillite - .3) { c.save(); c.translate(W - 340, 300); c.rotate(Math.sin(t * 30) * .03); pancarteBuffet(c, 0, 0, .5, 'FERMÉ'); c.restore(); }
    }
    C.dessine(c, t);
    noir(c, 1 - t / .6);
  };
}
function titreS2(c, t, a, b, n, nom, coul) {
  const k = fenetre(t, a, b, .4); if (k <= 0) return;
  c.save(); c.globalAlpha = k; c.fillStyle = `rgba(10,5,20,${.55 * k})`; c.fillRect(0, 0, W, H); c.restore();
  const e = 1 + (1 - easeOut((t - a) / .5)) * .4;
  titre(c, 'SUPER-BÊTES', W / 2, H * .36, 150, { couleur: JAUNE, contour: BRUN, alpha: k, echelle: e });
  titre(c, 'SAISON 2 · ÉPISODE ' + n, W / 2, H * .52, 56, { couleur: CREME, contour: BRUN, alpha: k, espace: 8 });
  titre(c, nom, W / 2, H * .66, 120, { couleur: coul, contour: BRUN, alpha: k, echelle: e });
}

// ===================================================================== 6. PASCAL, le panda géant
const DEC_BAMBOUS = { ciel: ['#c8dcc0', '#eef4e0'], horizon: 660, arbres: ['feuillu', 10, '#6a9a5a'], collines: ['#9ab88a', 4], brume: 'rgba(240,250,240,.8)', sol: ['#8ab060', '#5a7a3a'], herbes: ['#6a9a4a', '#8ab85a'] };
const etatPascal = (t) => { const [n, p] = cycle(t, 7); return { n, p, bb: 1 - .75 * p }; };
function activitePascal(c, t, k) {
  const P = etatPascal(t); if (k <= 0) return;
  c.save(); c.globalAlpha = k;
  // miettes de bambou
  for (let i = 0; i < 5; i++) { const q = (t * 1.4 + i / 5) % 1; c.fillStyle = '#9ad060'; c.fillRect(1190 + Math.sin(i * 3) * 30 + q * 20, 520 + q * 300, 8, 4); }
  if (P.p > .9) { const q = (P.p - .9) / .1; c.save(); c.translate(lerp(1180, 820, q), 600 + Math.sin(q * Math.PI) * -150 + q * 260); c.rotate(q * 4); bambou(c, 0, 0, 60, '#c8d890'); c.restore(); }
  c.restore();
}
function secPascal() {
  return sectionAnimal({ sid: 's6', num: 6, prenom: 'Pascal', espece: 'panda géant  ·  montagnes de Chine  ·  30 kilos de bambou', ancre: 'panda', decor: ['bambous', DEC_BAMBOUS], X: 980, Y: GSOL, S: 1.15, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => { const P = etatPascal(t), dort = fen(t, T.zen - 1.5, S_fin('s6'), .6); panda(c, x, y, s, { ...o, t, mache: dort > .5 ? 0 : 1, bambou: o.act > .5 ? P.bb : 1, couche: dort, ferme: Math.max(o.ferme, dort), ventre: fen(t, T.ventre, T.ventre + 6, .4) }); },
    activite: (c, t, T, k) => activitePascal(c, t, k),
    monde: (c, t, T) => { for (let i = 0; i < 14; i++) bambou(c, 60 + i * 140 + (i % 3) * 30, GSOL - 120 - (i % 2) * 20, 700 + (i % 4) * 80, i % 2 ? '#7ab84a' : '#8ac858', (i % 3 - 1) * .04);
      const n = Math.min(14, 3 + Math.floor((t - TL.S.s6.debut) / 7)); for (let i = 0; i < n; i++) { c.save(); c.translate(560 + (i % 5) * 26, GSOL - 10 - Math.floor(i / 5) * 22); c.rotate(-1.57 + (i % 3) * .1); bambou(c, 0, 0, 160, '#c8d890'); c.restore(); } },
    jeu: [['s6_00', 'gentil', 1.6, 'fier'], ['s6_01', 'quatorze', 1.4, 'oui'], ['s6_02', 'carnivore', 1.6, 'take'], ['s6_03', 'toilettes', 1.6, 'boude']],
    gags: (C, T) => {
      T.ventre = M('s6_02', 'ventre'); T.zen = M('s6_04', 'zen'); for (const w of ['mange', 'bambou', 'macher']) son('crunch', M('s6_01', w), .3);
      v0(C, 's6_00', 'quatre', '#f4ecd8', (c, d) => { horloge(c, 320, 210, 150, d * 4); lbl(c, '16 H 00', 320, 390, 36, ROUGE); }, 'g', 'IL N\'A PAS FINI');
      v(C, 's6_00', 'salade', '#eef8e0', (c, d) => { for (let i = 0; i < Math.min(6, 1 + Math.floor(d * 2.5)); i++) plat(c, 120 + (i % 3) * 200, 160 + Math.floor(i / 3) * 160, .7, (k) => { k.fillStyle = '#6ac04a'; k.beginPath(); k.arc(0, -16, 40, Math.PI, 0); k.fill(); }); }, 'g', 'UNE SALADE… PUIS TOUTES');
      C.cpt(M('s6_01', 'douze') - .1, 12, 38, ' KG', W * .3, 300, 140, 'de bambou par jour', M('s6_01', 'avaler') - .2);
      v(C, 's6_01', 'mâcher', '#f4ecd8', (c, d) => { horloge(c, 200, 210, 120, d * 25); panda(c, 470, 400, .35, { t: d, mache: 1 }); lbl(c, '14 H / JOUR', 320, 60, 36, ROUGE); }, 'g', 'IL MÂCHE');
      v(C, 's6_01', 'ecole', '#e8f0ff', (c, d) => { plein(c, '#2a5a3a'); c.beginPath(); c.rect(80, 60, 480, 260); remplir(c); lbl(c, 'ÉCOLE : 8 H', 320, 140, 40, '#fff', '#2a5a3a'); lbl(c, 'PASCAL : 14 H', 320, 230, 40, JAUNE, '#2a5a3a'); }, 'g', 'PLUS LONG QUE L\'ÉCOLE');
      v(C, 's6_02', 'carnivore', '#fff0e8', (c, d) => { plein(c, '#f4c0b0'); c.beginPath(); c.roundRect(120, 120, 400, 180, 90); remplir(c); c.strokeStyle = '#c86a6a'; c.lineWidth = 30; c.lineCap = 'round'; c.beginPath(); c.moveTo(180, 210); c.bezierCurveTo(280, 140, 360, 280, 460, 210); c.stroke(); const k = (d * .4) % 1; bambou(c, lerp(150, 480, k), 230, 50, '#8ac850', 1.57); lbl(c, 'CARNIVORE', 320, 360, 36, ROUGE); }, 'g', 'UN VENTRE D\'OURS');
      v(C, 's6_02', 'ressort', '#eef8e0', (c, d) => { const k = clamp(d / 1.5); bambou(c, 100 + k * 420, 260, 80, '#8ac850', 1.57); lbl(c, 'ENTRÉE', 110, 120, 30); lbl(c, 'SORTIE', 520, 120, 30); fleche(c, 160, 170, 480, 170, 1, BRUN); lbl(c, 'PRESQUE INTACT', 320, 300, 30, ROUGE); }, 'g', 'IL RESSORT PRESQUE INTACT');
      v(C, 's6_02', 'steak', '#fff4e8', (c, d) => { plat(c, 200, 260, 1, (k) => { k.fillStyle = '#6ac04a'; k.beginPath(); k.arc(0, -16, 50, Math.PI, 0); k.fill(); }); lbl(c, '≠', 320, 240, 80); plein(c, '#a03a2a'); c.beginPath(); c.ellipse(460, 240, 80, 50, .2, 0, 7); remplir(c); }, 'g', 'SALADE ≠ STEAK');
      C.cpt(M('s6_03', 'quarante') - .1, 0, 40, '', W * .3, 300, 150, 'crottes par jour', M('s6_03', 'buffet') - .2);
      v(C, 's6_03', 'toilettes', '#e8f0f8', (c, d) => { plein(c, '#fff'); c.beginPath(); c.rect(360, 60, 200, 300); remplir(c); lbl(c, 'WC', 460, 120, 50, '#2a6ab0'); plein(c, '#7a4a2a'); c.beginPath(); c.rect(60, 260, 260, 30); remplir(c); lbl(c, 'RÉSERVÉ', 190, 230, 28, ROUGE); panda(c, 190, 400, .25, { t: d, mache: 1 }); }, 'g', 'TABLE RÉSERVÉE');
      v(C, 's6_04', 'plaint', '#eef8e0', (c, d) => { panda(c, 320, 390, .5, { t: d, mache: 1, sourire: 1, ferme: .5 }); emo(c, 'notes', 380, 120, 80, d); }, 'g', 'IL NE SE PLAINT JAMAIS');
    },
    fiche: { prenom: 'PASCAL', ligne: '30 KG DE BAMBOU\n(14 H DE MÂCHAGE)', val: 1.05 },
  });
}

// ===================================================================== 5. LUCETTE, la chenille du polyphème
const DEC_CHENE = { ciel: ['#9ad0f0', '#e8f8ff'], horizon: 700, soleil: [1600, 200, 'rgba(255,240,180,.9)'], arbres: ['feuillu', 12, '#4a8a3a'], collines: ['#7aa86a', 3], sol: ['#6a9a4a', '#3a6a2a'], herbes: ['#5a9a3a', '#7ab84a'] };
const etatLucette = (t) => { const [n, p] = cycle(t, 6); return { n, p }; };
function activiteLucette(c, t, k) {
  const L = etatLucette(t); if (k <= 0) return;
  c.save(); c.globalAlpha = k; feuilleChene(c, 1560, 600, 1.4, Math.PI - .08, L.p * .95, '#6ab048'); c.restore();
}
function secLucette() {
  const Y = 700;
  return sectionAnimal({ sid: 's5', num: 5, prenom: 'Lucette', espece: 'chenille du polyphème  ·  forêts d\'Amérique du Nord  ·  toutes les feuilles', ancre: 'chenillePoly', decor: ['chene', DEC_CHENE], X: 900, Y, S: 1.4, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => { const co = fen(t, T.cocon, T.papillon, .5), pa = fen(t, T.papillon, S_fin('s5') + 1, .5); if (pa > 0) { papillonPoly(c, x + 60, y - 170 - Math.sin(t) * 30, .75, t); return; } if (co > .5) { trace(c, ell(x, y - 90, 180, 110), '#c8b890'); c.strokeStyle = 'rgba(120,100,60,.5)'; c.lineWidth = 3; for (let i = 0; i < 8; i++) { c.beginPath(); c.ellipse(x, y - 90, 170 - i * 18, 100 - i * 10, .1 * i, 0, 7); c.stroke(); } lbl(c, 'FERMÉ POUR TRAVAUX', x, y - 260, 34, ROUGE); return; } chenillePoly(c, x, y, s * (1 + fen(t, T.grossit, T.grossit + 5, .5) * .25), { ...o, t, mange: Math.max(o.act, fen(t, T.mange, T.mange + 4)), mue: fen(t, T.mue, T.mue + 5, .4) }); },
    activite: (c, t, T, k) => activiteLucette(c, t, k),
    monde: (c, t, T) => { plein(c, '#7a5232'); c.beginPath(); c.moveTo(-50, Y + 40); c.quadraticCurveTo(900, Y - 20, 2000, Y + 10); c.lineTo(2000, Y + 90); c.quadraticCurveTo(900, Y + 50, -50, Y + 120); c.closePath(); remplir(c); for (let i = 0; i < 9; i++) feuilleChene(c, 80 + i * 210, Y + 60 + (i % 2) * 20, 1.1, .4 + (i % 3) * .3, i === 4 ? .6 : 0, i % 2 ? '#5aa040' : '#4a9030'); },
    jeu: [['s5_03', 'rien', 1.4, 'take'], ['s5_01', 'camion', 1.6, 'fier'], ['s5_02', 'ecolo', 1.4, 'oui']],
    gags: (C, T) => {
      T.mange = M0('s5_00', 'secondes'); T.grossit = M('s5_01', 'milliers'); T.mue = M('s5_02', 'mue'); T.cocon = M('s5_03', 'cocon'); T.papillon = M('s5_04', 'lucette');
      v0(C, 's5_00', 'entiere', '#e8f8ff', (c, d) => { feuilleChene(c, 160, 220, 2, 0, clamp(d / 1.5) * .95); lbl(c, 'IL Y A 30 SECONDES', 320, 360, 30, ROUGE); }, 'g', 'LA FEUILLE ÉTAIT ENTIÈRE');
      v(C, 's5_00', 'yeux', '#2a2a3a', (c, d) => { papillonPoly(c, 320, 210, .7, d * .3); }, 'g', 'FUTUR PAPILLON DE NUIT');
      v(C, 's5_01', 'millimetres', '#f4f8e8', (c, d) => { rond(c, 200, 240, 12, '#f4f0d8'); chenillePoly(c, 420, 260, .12, { t: d }); lbl(c, 'QUELQUES MM', 320, 360, 34, ROUGE); }, 'g', 'MINUSCULE');
      v(C, 's5_01', 'milliers', '#f4f8e8', (c, d) => { const k = 1 + clamp(d / 2) * 4; chenillePoly(c, 280, 360, .1 * k, { t: d, mange: 1 }); lbl(c, '× DES MILLIERS', 320, 70, 40, ROUGE); }, 'g', 'SON POIDS EXPLOSE');
      v(C, 's5_01', 'camion', '#e8f0f8', (c, d) => { plein(c, '#d04a3a'); c.beginPath(); c.roundRect(120, 160, 300, 150, 10); c.roundRect(420, 200, 110, 110, 10); remplir(c); rond(c, 200, 320, 34, '#2a2a2a'); rond(c, 460, 320, 34, '#2a2a2a'); lbl(c, 'TOI À LA RENTRÉE', 320, 80, 34, BRUN); }, 'g', 'SI TU GRANDISSAIS COMME ELLE');
      v(C, 's5_02', 'pull', '#f4ecf8', (c, d) => { plein(c, '#5a8ad8'); c.beginPath(); c.roundRect(140, 120, 360, 200, 40); remplir(c); const k = clamp(d / 1.5); for (let i = 0; i < 4; i++) { c.strokeStyle = ROUGE; c.lineWidth = 6; c.beginPath(); c.moveTo(200 + i * 80, 120 - k * 30); c.lineTo(220 + i * 80, 160); c.stroke(); } lbl(c, 'TROP SERRÉ', 320, 370, 36, ROUGE); }, 'g', 'LA PEAU DEVIENT TROP PETITE');
      v(C, 's5_02', 'peau', '#f4f8e8', (c, d) => { chenillePoly(c, 340, 330, .45, { t: d, mue: 1, mange: 1 }); lbl(c, 'MIAM', 140, 120, 40, ROUGE); }, 'g', 'ELLE MANGE SA VIEILLE PEAU', 2);
      v(C, 's5_03', 'bouche', '#2a2a3a', (c, d) => { papillonPoly(c, 320, 230, .6, d); X(c, 320, 200, 60, pop(d, .8)); lbl(c, 'PAS DE BOUCHE', 320, 380, 34, '#fff', '#2a2a3a'); }, 'g', 'LE PAPILLON NE MANGE PLUS');
      v(C, 's5_04', 'vacances', '#fff4c8', (c, d) => { soleil(c, 500, 100, 60, d, true); for (let i = 0; i < Math.min(12, Math.floor(d * 6)); i++) plat(c, 100 + (i % 4) * 140, 220 + Math.floor(i / 4) * 70, .4); lbl(c, '80 ANS DE REPAS', 220, 70, 30, ROUGE); }, 'g', 'TOUS TES REPAS EN UN ÉTÉ');
      C.tam(M('s5_04', 'organise'), 'TRÈS ORGANISÉ', W * .3, H * .3, F('s5_04') + .3, '#2a6ab0');
    },
    fiche: { prenom: 'LUCETTE', ligne: 'TOUTES LES FEUILLES\nDE L\'ARBRE', val: 1.2 },
  });
}

// ===================================================================== 4. SUZANNE, la musaraigne étrusque
const DEC_LITIERE = { ciel: ['#d8c8a0', '#f4ecd0'], horizon: 640, arbres: ['feuillu', 9, '#7a8a4a'], collines: ['#a89a6a', 3], sol: ['#a8784a', '#6a4a2a'], rochers: 2 };
const etatSuzanne = (t) => { const [n, p] = cycle(t, 5); const dash = p < .3 ? ease(p / .3) : p > .75 ? 1 - ease((p - .75) / .25) : 1; const sens = n % 2 ? -1 : 1; return { dx: sens * dash * 260 - (sens < 0 ? -0 : 0), course: (p < .3 || p > .75) ? t * 30 : 0, croque: p > .35 && p < .7 ? 1 : 0, p, n }; };
function activiteSuzanne(c, t, k) {
  const E = etatSuzanne(t); if (k <= 0) return;
  c.save(); c.globalAlpha = k; if (E.p < .33) grillon(c, 1000 + (E.n % 2 ? -260 : 260) * 1.6 + 120, GSOL - 4, .9, t); c.restore();
  if (E.croque) { c.save(); c.globalAlpha = k; for (let i = 0; i < 4; i++) { const q = (t * 2 + i / 4) % 1; rond(c, 1000 + E.dx * 1.1 + 280 + Math.sin(i * 2) * 30, GSOL - 120 - q * 60, 5, '#3a2a1a'); } c.restore(); }
}
function secSuzanne() {
  return sectionAnimal({ sid: 's4', num: 4, prenom: 'Suzanne', espece: 'pachyure étrusque (musaraigne)  ·  bords de la Méditerranée  ·  son poids par jour', ancre: 'musaraigne', decor: ['litiere', DEC_LITIERE], X: 900, Y: GSOL, S: 1.5, cote: 'g', ambiance: 'grillons',
    dessin: (c, x, y, s, o, t, T) => { const E = etatSuzanne(t), a = o.act; musaraigne(c, x + E.dx * a, y, s, { ...o, t, course: a * E.course + fen(t, T.bus, T.bus + 3) * t * 30, coeur: fen(t, T.coeur, T.coeur + 6, .3), croque: Math.max(a * E.croque, fen(t, T.saut, T.saut + 3)) }); },
    activite: (c, t, T, k) => activiteSuzanne(c, t, k),
    monde: (c, t, T) => { for (let i = 0; i < 40; i++) feuille(c, hash(i) * W, GSOL - 60 + hash(i + 3) * 160, 1.6, i, ['#c0642a', '#e0a040', '#8a4a2a'][i % 3]); if (t > T.saut - .5 && t < T.saut + 4) sauterelle(c, 1500, GSOL, 1.4, t, 1); },
    jeu: [['s4_00', 'euro', 1.4, 'retrecit'], ['s4_01', 'bus', 1.4, 'take'], ['s4_03', 'extreme', 1.6, 'fier']],
    gags: (C, T) => {
      T.coeur = M('s4_01', 'coeur'); T.bus = M('s4_01', 'bus'); T.saut = M('s4_04', 'insectes');
      v(C, 's4_00', 'euro', '#f4ecd8', (c, d) => { rond(c, 220, 220, 120, '#d8b040'); lbl(c, '1 €', 220, 220, 70, '#8a6a10', '#d8b040'); musaraigne(c, 420, 330, .5, { t: d }); lbl(c, '1,8 G', 450, 130, 40, ROUGE); }, 'g', 'PLUS LÉGÈRE QU\'UNE PIÈCE');
      v(C, 's4_00', 'lundi', '#fff0e0', (c, d) => { musaraigne(c, 300, 340, .6, { t: d, croque: 1 }); emo(c, 'colere', 360, 160, 90, d); lbl(c, 'J\'AI FAIM', 320, 60, 40, ROUGE); }, 'g', 'TOUJOURS AFFAMÉE');
      C.cpt(M('s4_01', 'mille') - .1, 70, 1000, '', W * .3, 300, 150, 'battements par minute', M('s4_01', 'tien') - .1);
      v(C, 's4_01', 'tien', '#fff0f0', (c, d) => { coeurForme(c, 180, 220, 70 + 6 * Math.abs(Math.sin(d * 3))); lbl(c, 'TOI : 70', 180, 360, 34); coeurForme(c, 470, 220, 50 + 10 * Math.abs(Math.sin(d * 40)), '#ff4a6a'); lbl(c, 'SUZANNE : 1000', 470, 360, 30, ROUGE); }, 'g', 'TOI CONTRE SUZANNE');
      v(C, 's4_01', 'bus', '#e8f0f8', (c, d) => { vsol(c, 340, '#9a9aa0'); plein(c, '#f0c030'); c.beginPath(); c.roundRect(380 - d * 60, 160, 240, 140, 16); remplir(c); rond(c, 420 - d * 60, 310, 26, '#2a2a2a'); rond(c, 570 - d * 60, 310, 26, '#2a2a2a'); musaraigne(c, 150 + d * 30, 340, .4, { t: d, course: d * 30 }); }, 'g', 'ELLE A RATÉ SON BUS');
      v(C, 's4_02', 'poids', '#f4ecd8', (c, d) => { balance(c, 320, 380, 1, Math.sin(d * 2) * .05); musaraigne(c, 140, 195, .3, { t: d }); for (let i = 0; i < 4; i++) grillon(c, 470 + (i % 2) * 40, 200 - Math.floor(i / 2) * 26, .5, d); lbl(c, 'CHAQUE JOUR', 320, 60, 36, ROUGE); }, 'g', 'SON POIDS EN INSECTES');
      C.cpt(M('s4_02', 'quarante') - .1, 0, 40, ' KG', W * .3, 300, 150, 'pour toi, chaque jour', M('s4_02', 'mere') - .2);
      v(C, 's4_03', 'sieste', '#1a2040', (c, d) => { const ph = d % 1.6 < .8; musaraigne(c, 320, 330, .55, { t: d, ferme: ph ? 1 : 0, croque: ph ? 0 : 1 }); if (ph) emo(c, 'zzz', 380, 150, 80, d); else lbl(c, 'MIAM !', 470, 100, 40, JAUNE, '#1a2040'); }, 'g', 'MANGER, DORMIR, MANGER');
      v(C, 's4_03', 'heures', '#2a2a3a', (c, d) => { horloge(c, 320, 210, 140, d * 3); lbl(c, 'DANGER', 320, 380, 40, ROUGE, '#fff'); }, 'g', 'QUELQUES HEURES À JEUN');
      v(C, 's4_04', 'gros', '#f4ecd8', (c, d) => { vsol(c, 340, '#a8784a'); sauterelle(c, 420, 340, 1.4, d, 1); musaraigne(c, 170, 340, .5, { t: d, croque: 1 }); emo(c, 'eclair', 300, 200, 90, d); }, 'g', 'PRESQUE AUSSI GROSSE QU\'ELLE');
      v(C, 's4_04', 'serveur', '#f4e4c8', (c, d) => { serveur(c, 470, 400, .45, { bouche: 'o', yeux: 'ronds', sueur: 1 }); for (let i = 0; i < 3; i++) plat(c, 160, 360 - i * 50, .6); musaraigne(c, 160, 200, .3, { t: d, croque: 1 }); }, 'g', 'PLUS RAPIDE QUE LE SERVICE');
    },
    fiche: { prenom: 'SUZANNE', ligne: 'SON PROPRE POIDS\nTOUS LES JOURS', val: 1.15 },
  });
}

// ===================================================================== 3. JACKY, le python birman
const DEC_MARAIS = { ciel: ['#e8d890', '#f8f0c8'], horizon: 660, soleil: [1500, 300, 'rgba(255,230,150,.85)'], arbres: ['feuillu', 9, '#4a6a3a'], collines: ['#7a8a5a', 3], eau: [700, '#5a7a5a'], sol: ['#8a8a4a', '#5a5a2a'], herbes: ['#6a8a3a', '#8aa04a'] };
const etatJacky = (t) => ({ langue: Math.sin(t * 2.2) > .85 ? 1 : 0, pos: .42 + .06 * Math.sin(t * .3) });
function activiteJacky(c, t, k) { if (k <= 0) return; c.save(); c.globalAlpha = k; const x = 1300 + Math.sin(t * .7) * 300, y = 420 + Math.sin(t * 2.3) * 60; c.fillStyle = 'rgba(225,245,255,.85)'; c.strokeStyle = BRUN; c.lineWidth = 3; for (const sg of [-1, 1]) for (const dx of [-12, 10]) { c.save(); c.translate(x + dx, y - 4); c.rotate(sg * (.5 + Math.sin(t * 60) * .3)); c.beginPath(); c.ellipse(0, -34, 9, 34, 0, 0, 7); c.fill(); c.stroke(); c.restore(); } c.strokeStyle = BRUN; c.lineWidth = 14; c.lineCap = 'round'; c.beginPath(); c.moveTo(x - 60, y); c.lineTo(x + 24, y); c.stroke(); c.strokeStyle = '#3a8ad0'; c.lineWidth = 8; c.stroke(); rond(c, x + 30, y, 10, '#2a6ab0'); c.restore(); }
function secJacky() {
  return sectionAnimal({ sid: 's3', num: 3, prenom: 'Jacky', espece: 'python birman  ·  Asie du Sud-Est (et Floride)  ·  un alligator entier', ancre: 'python', decor: ['marais', DEC_MARAIS], X: 1080, Y: GSOL, S: .95, cote: 'g', ambiance: 'roseaux',
    dessin: (c, x, y, s, o, t, T) => { const J = etatJacky(t); python(c, x, y, s, { ...o, t, bosse: 1 - fen(t, T.mois, T.mois + 8, .8) * .8, posBosse: o.act ? J.pos : .45, langue: o.act * J.langue, gueule: fen(t, T.machoire, T.machoire + 4, .4), lunettes: fen(t, T.mois, T.mois + 10, .3), serviette: fen(t, T.panneau - 4, S_fin('s3'), .3) }); },
    activite: (c, t, T, k) => activiteJacky(c, t, k),
    monde: (c, t, T) => { if (t > T.mois - .3 && t < T.mois + 10) { plein(c, '#e04a4a'); c.beginPath(); c.rect(500, GSOL - 30, 900, 20); remplir(c); } },
    jeu: [['s3_00', 'mâche', 1.6, 'non'], ['s3_02', 'ventre', 1.6, 'gonfle'], ['s3_03', 'idéal', 1.6, 'clin']],
    gags: (C, T) => {
      T.machoire = M('s3_01', 'machoire'); T.mois = M('s3_03', 'mois'); T.panneau = M('s3_04', 'panneau');
      v0(C, 's3_00', 'jours', '#f8f0c8', (c, d) => { plein(c, '#fff'); c.beginPath(); c.rect(200, 60, 240, 280); remplir(c); c.fillStyle = ROUGE; c.fillRect(200, 60, 240, 60); lbl(c, 'JOUR ' + (1 + Math.min(2, Math.floor(d * 1.5))), 320, 230, 50); }, 'g', 'DEPUIS TROIS JOURS');
      v(C, 's3_00', 'dent', '#f8f0c8', (c, d) => { python(c, 360, 400, .5, { t: d, gueule: .6 }); X(c, 500, 120, 50, pop(d, .8)); lbl(c, 'PAS DE MOLAIRES', 300, 60, 32, ROUGE); }, 'g', 'IL NE MÂCHE JAMAIS');
      v(C, 's3_01', 'chaussette', '#f4ecf8', (c, d) => { const k = clamp(d / 1.6); rond(c, 320, 220, 110, '#e04a6a'); plein(c, '#5ab0f0'); c.beginPath(); c.moveTo(220, 220 - 110 * k); c.lineTo(420, 220 - 110 * k); c.lineTo(400, 400); c.lineTo(240, 400); c.closePath(); remplir(c); }, 'g', 'UNE CHAUSSETTE SUR UN BALLON');
      v(C, 's3_01', 'alligators', '#d8e8c8', (c, d) => { python(c, 380, 420, .45, { t: d, bosse: 1, posBosse: .4 }); crocodile(c, 160, 200, .12, { sourire: -.5 }); lbl(c, '?!', 280, 100, 60, ROUGE); }, 'g', 'MÊME DES ALLIGATORS');
      v(C, 's3_02', 'organes', '#fff0f0', (c, d) => { const g = 1 + .35 * ease(clamp(d / 1.5)); coeurForme(c, 200, 200, 50 * g); plein(c, '#a04a3a'); c.beginPath(); c.ellipse(420, 200, 80 * g, 50 * g, 0, 0, 7); remplir(c); lbl(c, 'CŒUR', 200, 340, 30); lbl(c, 'FOIE', 420, 340, 30); }, 'g', 'SES ORGANES GROSSISSENT');
      v(C, 's3_02', 'ceinture', '#f4ecd8', (c, d) => { plein(c, '#7a4a2a'); c.beginPath(); c.rect(80, 180, 480, 60); remplir(c); plein(c, '#d8b040'); c.beginPath(); c.rect(290, 170, 60, 80); remplir(c); X(c, 320, 210, 100, pop(d, .8)); }, 'g', 'PAS BESOIN DE CEINTURE');
      v(C, 's3_03', 'mois', '#fff8e0', (c, d) => { for (let i = 0; i < 6; i++) { const q = clamp(d * 2 - i * .3); c.save(); c.translate(320, 220 + q * 300); c.rotate(q * (i % 2 ? .5 : -.5)); plein(c, '#fff'); c.beginPath(); c.rect(-110, -120, 220, 240); remplir(c); lbl(c, ['JANV.', 'FÉV.', 'MARS', 'AVRIL', 'MAI', 'JUIN'][i], 0, 0, 40); c.restore(); } }, 'g', 'DES MOIS SANS MANGER');
      v(C, 's3_03', 'idéal', '#f4e4c8', (c, d) => { plein(c, '#fff'); c.beginPath(); c.roundRect(100, 80, 440, 260, 20); remplir(c); lbl(c, 'CLIENT IDÉAL', 320, 140, 40, '#2a8a3a'); lbl(c, 'VISITES : 1 / AN', 320, 230, 34); }, 'g', 'UNE FOIS PAR AN');
      v(C, 's3_04', 'suzanne', '#f4ecd8', (c, d) => { musaraigne(c, 160, 330, .35, { t: d, course: d * 30 }); lbl(c, 'TOUT LE TEMPS', 160, 120, 28, ROUGE); python(c, 470, 360, .25, { t: d, ferme: 1, bosse: 1 }); lbl(c, 'PRESQUE JAMAIS', 470, 120, 28, '#2a6ab0'); }, 'g', 'L\'INVERSE DE SUZANNE');
      C.eti(M('s3_04', 'merci'), '« MERCI DE NE PAS AVALER LES AUTRES CLIENTS »', W * .5, 160, F('s3_04') + .5);
    },
    fiche: { prenom: 'JACKY', ligne: 'UN ALLIGATOR ENTIER\n(UNE FOIS PAR AN)', val: 1.3 },
  });
}

// ===================================================================== 2. COCO, le colibri
const DEC_JARDIN = { ciel: ['#8ad0f8', '#e8f8ff'], horizon: 680, soleil: [300, 200, 'rgba(255,240,180,.9)'], arbres: ['tropical', 10, '#3a8a4a'], collines: ['#6ab06a', 3], sol: ['#6ab04a', '#3a7a2a'], herbes: ['#4a9a3a', '#6ab84a'] };
const FLEURS_COCO = [[1180, 560], [700, 600]];
const etatCoco = (t) => { const [n, p] = cycle(t, 6); const de = FLEURS_COCO[n % 2], a = FLEURS_COCO[(n + 1) % 2], k = p > .7 ? ease((p - .7) / .3) : 0; return { x: lerp(de[0], a[0], k) - 1000 - 330, y: lerp(de[1], a[1], k) - 500 + 48, boit: p < .65 ? 1 : 0, f: k > 0 ? -1 : 0 }; };
function secCoco() {
  return sectionAnimal({ sid: 's2', num: 2, prenom: 'Coco', espece: 'colibri  ·  Amériques  ·  du sucre toutes les dix minutes', ancre: 'colibri', decor: ['jardin', DEC_JARDIN], X: 1000, Y: 500, S: 1.5, cote: 'g', ambiance: 'prairie',
    dessin: (c, x, y, s, o, t, T) => { const E = etatCoco(t), a = o.act, nuit = fen(t, T.nuit, T.matin, .8); colibri(c, x + E.x * a, y + E.y * a + Math.sin(t * 5) * 6 + nuit * 160, s, { ...o, t, langue: a * E.boit || fen(t, T.nectar, T.nectar + 4), torpeur: nuit, couverture: fen(t, T.torpeur, T.matin, .4), ferme: Math.max(o.ferme, nuit) }); },
    monde: (c, t, T) => { for (const [fx, fy] of FLEURS_COCO) fleurRouge(c, fx, fy, 1.1, t); for (let i = 0; i < 8; i++) fleurRouge(c, 120 + i * 240, 760 + (i % 2) * 40, .7, t + i, ['#e0303a', '#ff6a3a', '#e03a8a'][i % 3]);
      if (t > T.nuit - .5 && t < T.matin + 1) { plein(c, '#6a4a2a'); c.beginPath(); c.rect(600, 700, 900, 26); remplir(c); } },
    avant: (c, t, T) => { const k = fen(t, T.nuit, T.matin, .8); if (k > 0) { c.save(); c.globalAlpha = k * .55; c.fillStyle = '#0a1040'; c.fillRect(-500, -500, 3000, 2500); c.restore(); } },
    jeu: [['s2_00', 'arriere', 1.6, 'fier'], ['s2_01', 'mobylette', 1.4, 'take'], ['s2_04', 'redemarre', 1.4, 'hop']],
    gags: (C, T) => {
      T.nectar = M('s2_02', 'nectar'); T.nuit = M('s2_03', 'nuit'); T.torpeur = M('s2_03', 'torpeur'); T.matin = M('s2_04', 'matin');
      v0(C, 's2_00', 'insecte', '#e8f8ff', (c, d) => { abeille(c, 200, 220, 1.4, d, {}); lbl(c, 'VRRRRR', 320, 80, 50, ROUGE); X(c, 200, 220, 80, pop(d, 1)); colibri(c, 480, 230, .6, { t: d }); }, 'g', 'CE N\'EST PAS UN INSECTE');
      v(C, 's2_00', 'piece', '#f4ecd8', (c, d) => { rond(c, 200, 230, 110, '#c8c8d0'); lbl(c, '2 G', 200, 230, 60, '#5a5a6a', '#c8c8d0'); colibri(c, 470, 230, .6, { t: d }); }, 'g', 'QUELQUES GRAMMES');
      v(C, 's2_00', 'arriere', '#e8f8ff', (c, d) => { colibri(c, 420 - (d * 100) % 300, 220, .7, { t: d }); fleche(c, 500, 360, 180, 360, 1, ROUGE); lbl(c, 'MARCHE ARRIÈRE', 320, 60, 36, ROUGE); }, 'g', 'IL VOLE EN ARRIÈRE');
      C.cpt(M('s2_01', 'dizaines') - .1, 0, 50, '', W * .3, 300, 150, 'battements d\'ailes / seconde', M('s2_01', 'moteurs') - .1);
      C.cpt(M('s2_01', 'mille') - .1, 0, 1000, '', W * .3, 300, 150, 'battements de cœur / minute', M('s2_01', 'voiture') - .3);
      v(C, 's2_01', 'voiture', '#f4ecd8', (c, d) => { voiture(c, 320, 300, .9, d, false); plein(c, '#3a8a3a'); c.beginPath(); c.roundRect(400, 120, 90, 60, 10); remplir(c); lbl(c, 'RÉSERVOIR', 445, 90, 22); }, 'g', 'UNE VOITURE DE COURSE');
      v(C, 's2_02', 'sucree', '#fff0f4', (c, d) => { fleurRouge(c, 220, 200, 1, d); for (let i = 0; i < 4; i++) { const q = (d + i / 4) % 1; rond(c, 220, 200 + q * 100, 10, 'rgba(255,220,120,.9)'); } lbl(c, 'EAU + SUCRE', 460, 200, 40, '#c8302a'); }, 'g', 'LE NECTAR');
      C.cpt(M('s2_02', 'centaines') - .1, 0, 1000, ' FLEURS', W * .3, 300, 130, 'par jour', M('s2_02', 'dejeune') - .2);
      v(C, 's2_02', 'sirop', '#fff4e0', (c, d) => { plein(c, '#e8a040'); c.beginPath(); c.roundRect(240, 120, 160, 240, 20); remplir(c); lbl(c, 'SIROP', 320, 240, 40, '#fff', '#a8602a'); horloge(c, 520, 120, 60, d * 6); }, 'g', 'TOUTES LES DIX MINUTES');
      v(C, 's2_03', 'avion', '#1a2050', (c, d) => { plein(c, '#2a2a2a'); c.beginPath(); c.roundRect(220, 40, 200, 340, 30); remplir(c); c.fillStyle = '#4a6ad8'; c.fillRect(240, 80, 160, 260); c.save(); c.translate(320, 210); c.rotate(-.8); plein(c, '#fff'); c.beginPath(); c.moveTo(-60, 0); c.lineTo(60, 0); c.lineTo(70, -8); c.lineTo(-50, -8); c.closePath(); remplir(c); c.restore(); }, 'g', 'LE MODE AVION');
      v(C, 's2_04', 'confiture', '#fff4e0', (c, d) => { plein(c, '#e04a5a'); c.beginPath(); c.roundRect(200, 140, 200, 220, 30); remplir(c); plein(c, '#fff'); c.beginPath(); c.rect(190, 120, 220, 40); remplir(c); c.strokeStyle = '#ff7ab0'; c.lineWidth = 14; c.beginPath(); c.moveTo(300, 120); c.lineTo(380, 20); c.stroke(); colibri(c, 470, 80, .5, { t: d, langue: 1 }); }, 'g', 'LE POT ET LA PAILLE');
    },
    fiche: { prenom: 'COCO', ligne: 'DU SUCRE TOUTES\nLES DIX MINUTES', val: 1.1 },
  });
}

// ===================================================================== 1. BERNADETTE, la baleine bleue
const DEC_OCEAN = { mer: ['#2a7ac0', '#0a1a4a'], sol: ['#3a5a7a', '#1a2a4a'], teinte: 'rgba(10,40,90,.12)' };
const etatBern = (t) => { const [n, p] = cycle(t, 9); return { n, p, gueule: fen(p, .3, .55, .08), gorge: fen(p, .4, .8, .12), krill: p < .45 ? 1 : 1 - clamp((p - .45) / .1) }; };
function activiteBernFond(c, t, k) { const B = etatBern(t); if (k <= 0) return; c.save(); c.globalAlpha = k * B.krill; nuageKrill(c, 1420 - B.p * 200, 560, 130, t, 30); c.restore(); }
function secBernadette() {
  return sectionAnimal({ sid: 's1', num: 1, prenom: 'Bernadette', espece: 'baleine bleue  ·  tous les océans  ·  des tonnes de crevettes', ancre: 'baleine', decor: ['ocean', DEC_OCEAN], X: 760, Y: 560, S: .72, cote: 'g', ambiance: 'ocean',
    dessin: (c, x, y, s, o, t, T) => { const B = etatBern(t), a = o.act; baleineBleue(c, x, y + Math.sin(t * .8) * 14, s, { ...o, t, gueule: Math.max(a * B.gueule, fen(t, T.ouvre, T.ouvre + 3, .4)), gorge: Math.max(a * B.gorge, fen(t, T.gorge, T.gorge + 5, .5)), souffle: fen(t, T.souffle, T.souffle + 4, .3) }); },
    activiteFond: (c, t, T, k) => activiteBernFond(c, t, k),
    monde: (c, t, T) => { if (t > T.krill - .5 && t < T.ouvre + 2) nuageKrill(c, 1450, 540, 200, t, 50); for (let i = 0; i < 6; i++) poissonFin(c, (hash(i) * 2400 + t * 40 * (1 + hash(i + 2))) % 2400 - 200, 200 + hash(i + 5) * 300, .6, 0, '#9ac8e0'); },
    jeu: [['s1_00', 'dinosaures', 1.6, 'fier'], ['s1_01', 'aperitifs', 1.6, 'clin'], ['s1_03', 'cuisine', 1.6, 'fier']],
    gags: (C, T) => {
      T.krill = M('s1_01', 'krill'); T.ouvre = M('s1_02', 'ouvre'); son('gloup', M('s1_02', 'referme'), .5); T.gorge = M('s1_02', 'gorge'); T.souffle = M('s1_05', 'bernadette');
      v0(C, 's1_00', 'autobus', '#e8f4ff', (c, d) => { for (let i = 0; i < 3; i++) { plein(c, '#f0c030'); c.beginPath(); c.roundRect(20 + i * 200, 280, i === 2 ? 90 : 190, 90, 10); remplir(c); } baleineBleue(c, 320, 170, .25, { t: d }); }, 'g', 'DEUX AUTOBUS ET DEMI');
      v0(C, 's1_00', 'ongle', '#e8f4ff', (c, d) => { krill(c, 320, 220, 4, d); lbl(c, 'LE REPAS', 320, 70, 40, ROUGE); }, 'g', 'LA TAILLE D\'UN ONGLE');
      v(C, 's1_00', 'dinosaures', '#f4ecd8', (c, d) => { vsol(c, 360, '#c8a870'); c.save(); c.translate(160, 360); plein(c, '#6a9a5a'); c.beginPath(); c.ellipse(0, -60, 110, 50, 0, 0, 7); remplir(c); c.beginPath(); c.moveTo(60, -80); c.quadraticCurveTo(110, -220, 140, -240); c.lineTo(150, -220); c.quadraticCurveTo(120, -160, 100, -60); remplir(c); c.restore(); baleineBleue(c, 470, 220, .28, { t: d }); lbl(c, '<', 300, 200, 80, ROUGE); }, 'g', 'PLUS GROSSE QUE LES DINOSAURES');
      v(C, 's1_00', 'voiture', '#fff0f0', (c, d) => { coeurForme(c, 200, 220, 110 + 8 * Math.sin(d * 3)); lbl(c, '=', 360, 220, 70); voiture(c, 500, 300, .5, d, false); }, 'g', 'UN CŒUR GROS COMME UNE VOITURE');
      v(C, 's1_00', 'langue', '#f4ecd8', (c, d) => { balance(c, 320, 380, 1, 0); plein(c, '#f08aa0'); c.beginPath(); c.ellipse(140, 190, 80, 30, 0, 0, 7); remplir(c); elephant(c, 470, 205, .08, { t: d }); }, 'g', 'UNE LANGUE = UN ÉLÉPHANT');
      v(C, 's1_01', 'krill', '#2a6ab0', (c, d) => { nuageKrill(c, 320, 210, 200, d, 50); c.strokeStyle = '#fff'; c.lineWidth = 10; c.beginPath(); c.arc(420, 160, 70, 0, 7); c.stroke(); c.beginPath(); c.moveTo(470, 210); c.lineTo(540, 290); c.stroke(); lbl(c, 'KRILL · 5 CM', 320, 380, 34, '#fff', '#2a6ab0'); }, 'g', 'DE TOUTES PETITES CREVETTES');
      v(C, 's1_02', 'parachute', '#2a6ab0', (c, d) => { baleineBleue(c, 330, 190, .42, { t: d, gueule: .3, gorge: clamp(d / 1.5) }); }, 'g', 'LA GORGE GONFLE');
      v(C, 's1_02', 'fanons', '#2a6ab0', (c, d) => { plein(c, '#3a3a4a'); c.beginPath(); c.rect(120, 60, 400, 300); remplir(c); c.strokeStyle = '#e8dcc0'; c.lineWidth = 8; for (let i = 0; i < 18; i++) { c.beginPath(); c.moveTo(140 + i * 21, 70); c.lineTo(140 + i * 21, 340); c.stroke(); } for (let i = 0; i < 6; i++) { const q = (d * .8 + i / 6) % 1; rond(c, 320 + q * 260, 120 + i * 40, 10, 'rgba(160,220,255,.9)'); } for (let i = 0; i < 6; i++) krill(c, 200 + (i % 3) * 50, 140 + i * 36, .6, d); }, 'g', 'UNE PASSOIRE GÉANTE');
      C.cpt(M('s1_03', 'tonnes') - .1, 0, 4, ' TONNES', W * .3, 300, 150, 'de krill par jour', M('s1_03', 'millions') - .1);
      v(C, 's1_03', 'cuisine', '#f4e4c8', (c, d) => { plein(c, '#d8d8e0'); c.beginPath(); c.rect(120, 140, 400, 220); remplir(c); for (let i = 0; i < 3; i++) { rond(c, 200 + i * 120, 140, 40, '#5a5a6a'); } baleineBleue(c, 320 + Math.sin(d * 3) * 10, 100, .2, { t: d, gueule: .8 }); }, 'g', 'ELLE PREND LA CUISINE');
      v(C, 's1_04', 'reserves', '#0a2a5a', (c, d) => { baleineBleue(c, 320, 200, .4, { t: d }); plein(c, '#fff'); c.beginPath(); c.roundRect(200, 320, 240, 60, 14); remplir(c); lbl(c, 'FERMÉ', 320, 350, 36, ROUGE); }, 'g', 'DES MOIS SANS MANGER');
      C.tam(M('s1_05', 'interdite'), 'INTERDIT DE BUFFET', W * .5, H * .3, M('s1_05', 'ocean') - .2, ROUGE, -.1, 90);
    },
    fiche: { prenom: 'BERNADETTE', ligne: 'DES TONNES\nDE CREVETTES', val: 1.3 },
  });
}

// ===================================================================== CONCLUSION
function secConclusion() {
  return conclusionType({
    decor: ['buffet', { interieur: ['#c8502a', '#7a2a10'], sol: ['#a06a3a', '#6a3a1a'] }],
    fond: (c, t) => { pancarteBuffet(c, W / 2, 150, 1.1, 'BUFFET SUPER-BÊTES : FERMÉ'); plein(c, '#fff'); c.beginPath(); c.rect(80, 780, W - 160, 60); remplir(c);
    },
    dessins: [(c, x, y, s, t, o) => panda(c, x - 30, y, .42 * s, { ...o, mache: 1 }), (c, x, y, s, t, o) => chenillePoly(c, x + 10, y, .5 * s, o), (c, x, y, s, t, o) => musaraigne(c, x - 30, y, .6 * s, o), (c, x, y, s, t, o) => python(c, x + 20, y, .26 * s, { ...o, bosse: 1, serviette: 1 }), (c, x, y, s, t, o) => colibri(c, x - 70, y - 120, .8 * s, o), (c, x, y, s, t, o) => baleineBleue(c, x - 20, y - 80, .2 * s, o)],
    noms: ['Pascal', 'Lucette', 'Suzanne', 'Jacky', 'Coco', 'Bernadette'], y: 900, pas: 300, echelles: [1.2, 1.2, 1.2, 1.2, 1.2, 1.2],
    commentaire: 'Moi : Suzanne !', tampon: 'VA MANGER QUELQUE CHOSE. TOUT DE SUITE.',
    gags: (C, T, S) => {
      C.tam(M('sconclusion_00', 'definitivement'), 'FERMÉ DÉFINITIVEMENT', W * .5, H * .4, M('sconclusion_01', 'lecon') - .2, ROUGE);
      C.mot(M('sconclusion_01', 'survie'), 'UNE QUESTION DE SURVIE', 'pas de la gourmandise', '#9fe0ff', F('sconclusion_01') + .3);
      C.tam(M('sconclusion_03', 'semaine'), 'À SUIVRE : LES DÉGUISÉS', W * .5, H * .42, S.fin, '#6a3aa0', -.06, 56);
    },
  });
}

monter({ s0: secOuverture(), s6: secPascal(), s5: secLucette(), s4: secSuzanne(), s3: secJacky(), s2: secCoco(), s1: secBernadette(), sconclusion: secConclusion() },
  { s6: ['N°6', 'PASCAL'], s5: ['N°5', 'LUCETTE'], s4: ['N°4', 'SUZANNE'], s3: ['N°3', 'JACKY'], s2: ['N°2', 'COCO'], s1: ['N°1', 'BERNADETTE'], sconclusion: ['', 'L\'ADDITION'] });
