// Saison 2, épisode 5 « Les Voyageurs » : l'Agence de voyages Super-Bêtes. Chaque gag est calé sur un mot de la narration (saison.js).
const TRANSITION = { couleur: ['#2a8ad8', '#0e3a6a'], mot: 'DÉPART', fin: 'ARRIVÉE', bandeau: 'AGENCE SUPER-BÊTES · AUCUN CLIENT N\'A BESOIN DE NOUS' };
const FICHE_S2 = { entete: 'CARTE D\'EMBARQUEMENT', couleur: '#2a7ad8', champ: 'DESTINATION', jauge: 'KILOMÈTRES', tampon: 'BON VOYAGE', tamponCouleur: '#2a8a3a' };
Object.assign(ANCRES, { gnou: [220, -310, 60], anguille: [260, -6, 30], monarque: [0, -84, 30], baleineBosse: [300, 30, 60], barge: [98, -190, 35], sterne: [96, -26, 30] });
// tracés sur le planisphère (coordonnées relatives)
const ROUTES = {
  gnou: [[.54, .5], [.56, .44], [.58, .48], [.56, .54], [.54, .5]],
  anguille: [[.47, .2], [.4, .28], [.3, .34], [.24, .32]],
  monarque: [[.16, .18], [.18, .28], [.17, .38], [.15, .42]],
  bosse: [[.27, .92], [.26, .7], [.25, .55]],
  barge: [[.05, .16], [.0, .4], [.0, .6], [.92, .78]],
  sterne: [[.34, .06], [.42, .3], [.44, .6], [.4, .94], [.3, .7], [.28, .4], [.34, .06]],
};
const agence = (c, t) => { c.fillStyle = '#e8d8b0'; c.fillRect(0, 0, W, H); c.fillStyle = 'rgba(255,255,255,.25)'; for (let x = 0; x < W; x += 160) c.fillRect(x, 0, 80, 760); plein(c, '#a0703a'); c.beginPath(); c.rect(0, 760, W, 320); remplir(c);
  for (const [x, col, txt] of [[260, '#5ac0e0', 'PLAGES'], [1660, '#7ab06a', 'MONTAGNES']]) { plein(c, col); c.beginPath(); c.rect(x - 140, 260, 280, 200); remplir(c); titre(c, txt, x, 420, 30, { couleur: '#fff', contour: col, ombre: false }); soleil(c, x + 70, 320, 34, t, false); }
  pancarteBuffet(c, W / 2, 130, 1, 'AGENCE DE VOYAGES SUPER-BÊTES'); };

// ===================================================================== OUVERTURE
function secOuverture() {
  const S = TL.S.s0, C = Calques();
  const T = { normal: M('s0_00', 'normal'), valise: M('s0_00', 'valise'), part: M('s0_00', 'vacances'), perdu: M('s0_00', 'perdu'), steph: M('s0_01', 'stephane'), chocolat: M('s0_01', 'chocolat'), pole: M('s0_01', 'pole'), billet: M('s0_01', 'billet'), ceinture: M('s0_02', 'ceinture'), bienvenue: M('s0_02', 'bienvenue') };
  C.eti(T.normal - .1, 'CLIENT NORMAL', W * .5, 280, T.part);
  C.cpt(T.part, 0, 200, ' KM', W * .5, 300, 130, 'de vacances', T.perdu - .1);
  C.tam(T.perdu, 'PERDU', W * .62, H * .42, T.steph - .6, ROUGE);
  C.lst(T.billet - .1, [['BILLET', T.billet, false], ['CARTE', M('s0_01', 'carte'), false], ['VALISE', M('s0_01', 'valise'), false]], 420, 220, 'STÉPHANE N\'A PAS DE…', T.ceinture - .2);
  C.add((c, t) => titreS2(c, t, T.bienvenue, S.fin, 5, 'LES VOYAGEURS', '#8ad0ff'), true);
  son('cloche', .4, .3); son('ding', T.normal, .4); son('klaxon', T.perdu - .3, .4); son('tampon', T.perdu, .5); son('vent', T.steph - .5, .4); son('whoosh', T.pole, .5); son('fanfare', T.bienvenue, .45);
  return (c, t) => {
    if (t < T.steph - .5) {
      agence(c, t);
      const sortie = t > T.part, retour = t > T.perdu - 1.2; const hx = !sortie ? lerp(-200, 760, clamp((t - .4) / 2)) : !retour ? lerp(760, W + 300, clamp((t - T.part) / 1.4)) : lerp(W + 300, 1200, clamp((t - T.perdu + 1.2) / 1.2));
      bonhomme(c, hx, 920, .75, { animal: 'hamster', haut: '#3a8ad8', bas: '#2a2a3a', jambes: (t < T.part - .8 || (sortie && t < T.perdu)) ? t * 8 : null, yeux: retour ? 'ronds' : 'ouverts', bouche: retour ? 'o' : 'sourire', sueur: retour ? 1 : 0 });
      valise(c, hx + 110, 920, .8);
      if (t > T.valise - .2 && t < T.part) { ['PASSEPORT', 'GPS', 'CARTE'].forEach((w, i) => { if (t > T.valise + i * .5) { c.save(); c.translate(hx - 40 + i * 70, 560 - i * 40); plein(c, ['#7a2a3a', '#2a2a3a', '#e8d8a0'][i]); c.beginPath(); c.roundRect(-40, -30, 80, 60, 8); remplir(c); c.restore(); } }); }
      if (retour) emote(c, '?', 1200, 560, 80, t, 1);
    } else {
      const u = clamp((t - T.steph + .5) / (T.billet - T.steph + .5));
      c.fillStyle = '#7ab8e8'; c.fillRect(0, 0, W, H);
      const k = clamp((t - T.pole) / 3);
      if (k < 1) { plein(c, '#f4f8ff'); c.beginPath(); c.rect(0, 760, W, 320); remplir(c); c.fillStyle = '#4a8ac0'; c.fillRect(0, 740, W, 30); }
      if (k > 0) { c.save(); c.globalAlpha = k; planisphere(c, 360, 140, 1200, 800); trajet(c, 360, 140, 1200, 800, ROUTES.sterne, clamp((t - T.pole) / 4), ROUGE, 10); c.restore(); }
      if (k < 1) sterne(c, lerp(400, 1400, u), 480 - Math.sin(u * 3) * 80, 1.3 * (1 - k * .7), { t });
      else { const p = ROUTES.sterne, m = clamp((t - T.pole) / 4) * (p.length - 1), i = Math.min(p.length - 2, Math.floor(m)), f = m - i; sterne(c, 360 + (p[i][0] + (p[i + 1][0] - p[i][0]) * f) * 1200, 140 + (p[i][1] + (p[i + 1][1] - p[i][1]) * f) * 800, .35, { t }); }
      if (t > T.chocolat - .2 && t < T.pole) { c.save(); c.translate(1500, 300); plein(c, '#6a3a1a'); c.beginPath(); c.roundRect(-120, -60, 240, 120, 10); remplir(c); c.strokeStyle = '#4a2a10'; c.lineWidth = 4; for (let i = -1; i <= 1; i++) { c.beginPath(); c.moveTo(i * 60, -60); c.lineTo(i * 60, 60); c.stroke(); } c.restore(); titre(c, '≈ 100 G', 1500, 420, 44, { couleur: '#fff' }); }
    }
    C.dessine(c, t);
    noir(c, 1 - t / .6);
  };
}

// ===================================================================== 6. GAËTAN, le gnou
const DEC_SAV_SECHE = { ciel: ['#e8b870', '#f8e8c0'], horizon: 640, arbres: ['acacia', 6, '#6a6a3a'], collines: ['#c8a060', 3], sol: ['#d0b070', '#a88a50'], herbes: ['#b8a050', '#c8b060'], brume: 'rgba(230,200,150,.35)' };
function secGaetan() {
  return sectionAnimal({ sid: 's6', num: 6, prenom: 'Gaëtan', espece: 'gnou  ·  savanes d\'Afrique de l\'Est  ·  le grand tour', ancre: 'gnou', decor: ['savseche', DEC_SAV_SECHE], X: 900, Y: GSOL, S: 1, cote: 'g', ambiance: 'savane',
    dessin: (c, x, y, s, o, t, T) => { const saute = fen(t, T.saute, T.saute + 1.4, .2); gnou(c, x, y - Math.sin(saute * Math.PI) * 160, s, { ...o, t, marche: o.act > .3 ? t * 5 : 0, sac: fen(t, T.gps - 4, S_fin('s6') + 1, .3), lunettes: fen(t, T.gps - 4, S_fin('s6') + 1, .3) }); },
    monde: (c, t, T) => { const off = (t * 60) % 300; for (let r = 0; r < 2; r++) for (let i = -1; i < 8; i++) gnou(c, i * 300 - off + r * 150, GSOL - 180 + r * 40, .35 + r * .05, { t, marche: t * 5 + i }); c.fillStyle = 'rgba(220,190,130,.35)'; c.fillRect(0, GSOL - 300, W, 200);
      const ri = fen(t, T.riviere, T.bebe - .3, .5); if (ri > 0) { c.save(); c.globalAlpha = ri; c.fillStyle = '#8a7a4a'; c.fillRect(0, GSOL - 30, W, 260); for (let i = 0; i < 3; i++) { const cx = 300 + i * 600; rond(c, cx, GSOL + 40, 22, '#4a6a3a'); rond(c, cx + 50, GSOL + 40, 22, '#4a6a3a'); oeil(c, cx, GSOL + 36, 10, { iris: '#c8a020', trait: T2, paupiere: '#4a6a3a' }); oeil(c, cx + 50, GSOL + 36, 10, { iris: '#c8a020', trait: T2, paupiere: '#4a6a3a' }); } c.restore(); }
      const be = fen(t, T.bebe, T.tete + 2, .4); if (be > 0) { const tomb = t < T.bebe + 1.4; c.save(); c.globalAlpha = be; c.translate(1450, GSOL); if (tomb) c.rotate(Math.sin(t * 6) * .3); gnou(c, 0, 0, .45, { t, marche: tomb ? 0 : t * 8 }); c.restore(); } },
    jeu: [['s6_00', 'parle', 1.6, 'boude'], ['s6_02', 'saute', 1.4, 'hop'], ['s6_04', 'gps', 1.6, 'fier']],
    gags: (C, T) => {
      T.riviere = M('s6_02', 'riviere'); T.saute = M('s6_02', 'saute'); T.bebe = M('s6_03', 'bebes'); T.tete = M('s6_03', 'tete'); T.gps = M('s6_04', 'gps');
      C.cpt(M0('s6_00', 'million') - .2, 0, 1000000, '', W * .3, 300, 120, 'gnous dans le bouchon', M('s6_00', 'numero'));
      v(C, 's6_00', 'dessine', '#f8e8c0', (c, d) => { gnou(c, 320, 400, .5, { t: d }); for (const [x, y, n] of [[200, 120, 'TÊTE : PAUL'], [470, 140, 'BARBE : LÉA'], [260, 390, 'PATTES : TOM']]) lbl(c, n, x, y, 26, ROUGE); }, 'g', 'DESSINÉ À PLUSIEURS');
      v(C, 's6_01', 'tanzanie', '#5aa0d8', (c, d) => { planisphere(c, -320, -110, 1280, 720); trajet(c, -320, -110, 1280, 720, ROUTES.gnou, clamp(d / 3), ROUGE, 8); }, 'g', 'TANZANIE ⇄ KENYA');
      v(C, 's6_01', 'pluie', '#bfe4ff', (c, d) => { nuage(c, 320, 120, 90, 1, '200,210,230'); c.strokeStyle = '#4a8ad8'; c.lineWidth = 5; for (let i = 0; i < 10; i++) { const py = 180 + ((d * 200 + i * 37) % 120); c.beginPath(); c.moveTo(240 + i * 18, py); c.lineTo(234 + i * 18, py + 20); c.stroke(); } c.fillStyle = '#5ab04a'; for (let i = 0; i < 12; i++) { const h = 20 + clamp(d / 2) * 60; c.fillRect(140 + i * 30, 400 - h, 10, h); } }, 'g', 'ILS SUIVENT LA PLUIE');
      C.cpt(M('s6_01', 'centaines') - .1, 0, 800, ' KM', W * .3, 300, 130, 'de défilé (environ)', F('s6_01') + .4);
      v(C, 's6_02', 'voisin', '#bfe4ff', (c, d) => { gnou(c, 200, 400, .3, { t: d }); gnou(c, 440, 400 - Math.max(0, Math.sin(clamp((d - .6) / 1) * Math.PI)) * 100, .3, { t: d }); lbl(c, '« ET HOP »', 320, 80, 44, ROUGE); }, 'g', 'IL SAUTE PARCE QUE L\'AUTRE A SAUTÉ');
      v(C, 's6_03', 'savais', '#f4ecd8', (c, d) => { c.save(); c.translate(320, 420); c.rotate(Math.sin(d * 5) * .25); bonhomme(c, 0, 0, .4, { animal: 'lapin', haut: '#f8d0d8', bas: '#f8d0d8', yeux: 'ronds', bouche: 'o' }); c.restore(); lbl(c, 'BÉBÉ HUMAIN : 0 / 10', 320, 90, 32, ROUGE); }, 'g', 'TOI, À QUELQUES MINUTES');
    },
    fiche: { prenom: 'GAËTAN', ligne: 'LE GRAND TOUR\nDE LA SAVANE', val: .2 },
  });
}

// ===================================================================== 5. ANNIE, l'anguille
const DEC_RIVIERE_NUIT = { mer: ['#1a3a4a', '#0a1a24'], sol: ['#3a3020', '#1a1410'], teinte: 'rgba(10,20,30,.2)' };
function secAnnie() {
  return sectionAnimal({ sid: 's5', num: 5, prenom: 'Annie', espece: 'anguille européenne  ·  rivières d\'Europe  ·  la mer des Sargasses', ancre: 'anguille', decor: ['rivnuit', DEC_RIVIERE_NUIT], X: 900, Y: 560, S: 1.3, cote: 'g', ambiance: 'lac',
    dessin: (c, x, y, s, o, t, T) => { const ar = fen(t, T.transforme, S_fin('s5') + 1, 1.2), part = fen(t, T.profondeur, S_fin('s5') + 1, 2); c.save(); c.translate(x + part * 300, y + part * 200); c.scale(1 - part * .5, 1 - part * .5); anguille(c, 0, 0, s, { ...o, t: t * (o.act > .3 ? 1 : .4), argent: ar }); c.restore(); },
    monde: (c, t, T) => { c.strokeStyle = '#3a6a3a'; c.lineWidth = 10; for (let i = 0; i < 14; i++) { const bx = 80 + i * 140; c.beginPath(); c.moveTo(bx, H); c.quadraticCurveTo(bx + Math.sin(t + i) * 30, H - 160, bx + Math.sin(t * 1.3 + i) * 40, H - 300 - (i % 3) * 60); c.stroke(); }
      if (t < T.transforme) { c.save(); c.translate(1500, 300); plein(c, '#e8d8a0'); c.beginPath(); c.rect(-190, -50, 380, 100); remplir(c); titre(c, 'DIRECTION : LÀ-BAS', 0, 0, 28, { couleur: BRUN, contour: '#e8d8a0', ombre: false }); c.restore(); } },
    jeu: [['s5_00', 'mysteres', 1.6, 'clin'], ['s5_04', 'discrete', 1.6, 'fier']],
    gags: (C, T) => {
      T.transforme = M('s5_02', 'transforme'); T.profondeur = M('s5_02', 'profondeur');
      C.cpt(M0('s5_00', 'vingt') - .1, 0, 20, ' ANS', W * .3, 300, 150, 'dans la même rivière', M('s5_00', 'numero'));
      v(C, 's5_01', 'sargasses', '#5aa0d8', (c, d) => { planisphere(c, -10, 0, 660, 440); trajet(c, -10, 0, 660, 440, [...ROUTES.anguille].reverse(), clamp(d / 2.5), '#e0e8f0', 7); c.fillStyle = 'rgba(200,160,40,.8)'; for (let i = 0; i < 8; i++) rond(c, 150 + (i % 4) * 10, 140 + Math.floor(i / 4) * 10, 5, '#c8a020'); }, 'g', 'NÉE DE L\'AUTRE CÔTÉ');
      v(C, 's5_01', 'feuille', '#1a4a6a', (c, d) => { c.save(); c.translate(320, 220); c.rotate(Math.sin(d * 2) * .2); c.fillStyle = 'rgba(220,240,255,.5)'; c.strokeStyle = '#fff'; c.lineWidth = 3; c.beginPath(); c.ellipse(0, 0, 200, 50, 0, 0, 7); c.fill(); c.stroke(); rond(c, 170, -6, 8, '#1a1a1a'); c.restore(); }, 'g', 'TRANSPARENTE COMME UNE FEUILLE');
      v(C, 's5_02', 'manger', '#1a3a4a', (c, d) => { plat(c, 320, 300, 1, d); X(c, 320, 260, 100, pop(d, .6)); }, 'g', 'ELLE ARRÊTE DE MANGER');
      C.cpt(M('s5_02', 'milliers') - .1, 0, 6000, ' KM', W * .3, 300, 130, 'à la nage, sans manger', M('s5_02', 'aller') - .2);
      C.tam(M('s5_02', 'aller'), 'ALLER SIMPLE', W * .62, H * .4, F('s5_02') + .5, '#2a7ad8');
      v(C, 's5_03', 'pondre', '#0e2a4a', (c, d) => { titre(c, '?', 320, 230, 260, { couleur: JAUNE, contour: '#0e2a4a' }); for (let i = 0; i < 3; i++) { plein(c, '#e04a3a'); c.beginPath(); c.arc(120 + i * 200, 380, 20, Math.PI, 0); remplir(c); } }, 'g', 'PERSONNE NE L\'A JAMAIS VU');
      v(C, 's5_03', 'invites', '#2a1a4a', (c, d) => { plein(c, '#fff'); c.beginPath(); c.roundRect(140, 100, 360, 240, 14); remplir(c); lbl(c, 'SOIRÉE SECRÈTE', 320, 170, 34, '#6a3aa0'); lbl(c, 'INVITÉS : 0', 320, 260, 34, ROUGE); }, 'g', 'ET ON N\'EST PAS INVITÉS');
    },
    fiche: { prenom: 'ANNIE', ligne: 'LA MER\nDES SARGASSES', val: .5 },
  });
}

// ===================================================================== 4. MARGUERITE, le monarque
const DEC_PRE_CANADA = { ciel: ['#8ac8f0', '#f0f8e0'], horizon: 680, arbres: ['feuillu', 10, '#5a8a3a'], collines: ['#8ab060', 3], sol: ['#8ab050', '#6a9040'], herbes: ['#7aa040', '#9ac060'] };
function secMarguerite() {
  return sectionAnimal({ sid: 's4', num: 4, prenom: 'Marguerite', espece: 'papillon monarque  ·  du Canada au Mexique  ·  les montagnes du Mexique', ancre: 'monarque', decor: ['precanada', DEC_PRE_CANADA], X: 900, Y: 480, S: 1.4, cote: 'g', ambiance: 'prairie',
    dessin: (c, x, y, s, o, t, T) => { const a = o.act; monarque(c, x + Math.sin(t * .8) * 140 * a, y + Math.sin(t * 1.6) * 60 * a, s, { ...o, t, bat: 1, horloge: fen(t, T.horloge, T.horloge + 6, .3), regard: [0, -1] }); },
    monde: (c, t, T) => { for (let i = 0; i < 10; i++) fleurRouge(c, 100 + i * 190, GSOL + 20 + (i % 3) * 30, .8, t); const sp = fen(t, T.sapin - .5, T.sapin + 8, .6); if (sp > 0) { c.save(); c.globalAlpha = sp; for (const bx of [300, 1550]) { plein(c, '#2a5a3a'); c.beginPath(); c.moveTo(bx, 120); c.lineTo(bx - 220, GSOL); c.lineTo(bx + 220, GSOL); c.closePath(); remplir(c); for (let i = 0; i < 40; i++) { const py = 200 + hash(i + bx) * (GSOL - 260), w = (py - 120) / (GSOL - 120) * 200; monarque(c, bx + (hash(i * 3 + bx) - .5) * 2 * w, py, .12, { t: t + i, bat: Math.sin(t + i) > .8 }); } } c.restore(); }
      const vol = fen(t, M0('s4_00', 'trois') - 1, T.sapin - .5, .5); if (vol > 0) { c.save(); c.globalAlpha = vol * .8; for (let i = 0; i < 18; i++) { const u = (t * .05 + hash(i)) % 1; monarque(c, W * (1 - u), 120 + hash(i + 5) * 300 + Math.sin(t * 2 + i) * 20, .12, { t: t + i }); } c.restore(); } },
    jeu: [['s4_00', 'remarque', 1.6, 'fier'], ['s4_04', 'route', 1.6, 'clin']],
    gags: (C, T) => {
      T.horloge = M('s4_02', 'horloge'); T.sapin = M('s4_01', 'orange');
      v0(C, 's4_00', 'gramme', '#f4ecd8', (c, d) => { balance(c, 320, 300, 1, -.1); monarque(c, 230, 200, .3, { t: d }); lbl(c, '< 1 G', 420, 160, 44, ROUGE); }, 'g', 'MOINS D\'UN GRAMME');
      C.cpt(M0('s4_00', 'trois') - .1, 0, 3000, ' KM', W * .3, 300, 130, 'et plus', M('s4_00', 'numero'));
      v(C, 's4_00', 'manger', '#f4ecd8', (c, d) => { oiseauPerche(c, 240, 380, 1.6, 'rousserolle', { bec: 1 }); monarque(c, 440, 200, .35, { t: d }); emo(c, 'colere', 240, 140, 50, d); lbl(c, 'BEURK', 460, 380, 40, '#2a8a3a'); }, 'g', 'ELLE N\'EST PAS BONNE À MANGER');
      v(C, 's4_01', 'mexique', '#5aa0d8', (c, d) => { planisphere(c, -10, -30, 1300, 860); trajet(c, -10, -30, 1300, 860, ROUTES.monarque, clamp(d / 2.5), '#f08a1a', 9); }, 'g', 'DU CANADA AU MEXIQUE');
      v(C, 's4_02', 'boussole', '#f8f0c8', (c, d) => { soleil(c, 180, 160, 70, d, false); boussole(c, 440, 240, 110, Math.sin(d * 2) * .3); }, 'g', 'LE SOLEIL COMME BOUSSOLE');
      v(C, 's4_02', 'gps', '#f8f0c8', (c, d) => { monarque(c, 320, 300, .7, { t: d, bat: 0 }); plein(c, '#2a2a3a'); c.beginPath(); c.roundRect(240, 40, 160, 80, 12); remplir(c); lbl(c, 'GPS', 320, 80, 34, '#7af07a', '#2a2a3a'); }, 'g', 'UN GPS DANS LES ANTENNES');
      v(C, 's4_03', 'generations', '#f4ecd8', (c, d) => { for (let i = 0; i < 4; i++) { const on = d > i * .5; c.save(); c.globalAlpha = on ? 1 : .2; monarque(c, 100 + i * 150, 360 - i * 80, .22, { t: d + i }); c.restore(); if (i) fleche(c, 130 + (i - 1) * 150, 330 - (i - 1) * 80, 70 + i * 150, 380 - i * 80, on ? 1 : .2, BRUN); } lbl(c, 'MAMAN → FILLE → PETITE-FILLE → …', 320, 420, 22); }, 'g', 'UN RELAIS DE GÉNÉRATIONS');
      v(C, 's4_04', 'telecommande', '#f4ecd8', (c, d) => { plein(c, '#2a2a3a'); c.beginPath(); c.roundRect(150, 200, 120, 220, 20); remplir(c); for (let i = 0; i < 6; i++) rond(c, 180 + (i % 2) * 60, 250 + Math.floor(i / 2) * 50, 14, ['#e04a3a', '#3ac06a'][i % 2]); fleche(c, 300, 300, 420, 300, 1, BRUN); monarque(c, 500, 300, .3, { t: d }); }, 'g', 'ON SE PASSE LA ROUTE');
    },
    fiche: { prenom: 'MARGUERITE', ligne: 'LES MONTAGNES\nDU MEXIQUE', val: .6 },
  });
}

// ===================================================================== 3. BASTIEN, la baleine à bosse
const DEC_MER_FROIDE = { mer: ['#3a8a8a', '#0e3a4a'], sol: ['#2a4a4a', '#0e2a2a'], teinte: 'rgba(20,60,60,.15)' };
const etatBastien = (t) => { const [n, p] = cycle(t, 12); return { saut: fen(p, .5, .75, .05) }; };
function secBastien() {
  return sectionAnimal({ sid: 's3', num: 3, prenom: 'Bastien', espece: 'baleine à bosse  ·  tous les océans  ·  d\'un bout de l\'océan à l\'autre', ancre: 'baleineBosse', decor: ['merfroide', DEC_MER_FROIDE], X: 900, Y: 560, S: .95, cote: 'g', ambiance: 'ocean',
    dessin: (c, x, y, s, o, t, T) => { const E = etatBastien(t), sa = Math.max(o.act * E.saut, fen(t, T.saut, T.saut + 2.5, .4), fen(t, T.plats, T.plats + 2.5, .4)), ch = fen(t, T.chante, T.modes + 2, .5); c.save(); c.translate(x, y - sa * 380); c.rotate(-sa * .7 + ch * 1.2); baleineBosse(c, 0, 0, s * (1 - ch * .35), { ...o, t, chante: ch }); c.restore(); if (sa > .3 && sa < .9 && Math.sin(t * 3) > 0) { for (let i = 0; i < 10; i++) rond(c, x + (i - 5) * 50, 200 + Math.abs(i - 5) * 14, 30, 'rgba(255,255,255,.7)'); } },
    monde: (c, t, T) => { c.fillStyle = 'rgba(255,255,255,.12)'; c.fillRect(0, 0, W, 60); const ch = fen(t, T.chaud - .5, S_fin('s3') - 4, 1); if (ch > 0) { c.save(); c.globalAlpha = ch * .5; c.fillStyle = '#2aa0e0'; c.fillRect(0, 0, W, H); c.restore(); } else { c.fillStyle = 'rgba(220,240,240,.5)'; for (let i = 0; i < 40; i++) rond(c, (hash(i) * W + t * 30) % W, 200 + hash(i + 9) * 700, 5, '#cfe'); } },
    jeu: [['s3_00', 'tonnes', 1.6, 'fier'], ['s3_02', 'expres', 1.6, 'clin']],
    gags: (C, T) => {
      T.saut = M('s3_00', 'saute'); T.chaud = M('s3_01', 'chaudes'); T.chante = M('s3_03', 'chantent'); T.modes = M('s3_03', 'modes'); T.plats = M('s3_04', 'plats');
      C.cpt(M('s3_00', 'quinze') - .1, 0, 15, ' M', W * .3, 300, 150, 'de long', M('s3_00', 'trentaine') - .1);
      C.cpt(M('s3_00', 'trentaine') - .1, 0, 30, ' TONNES', W * .3, 300, 150, 'en l\'air', M('s3_00', 'ailes') + 1);
      v(C, 's3_01', 'froides', '#5aa0d8', (c, d) => { planisphere(c, -10, -30, 660, 440); trajet(c, -10, -30, 660, 440, ROUTES.bosse, clamp(d / 2.5), '#fff', 7); }, 'g', 'DU FROID AU CHAUD');
      v(C, 's3_01', 'residence', '#bfe4ff', (c, d) => { for (const [x, col, txt] of [[180, '#9ac8e0', 'ÉTÉ : MANGER'], [460, '#f8d870', 'HIVER : BÉBÉS']]) { plein(c, col); c.beginPath(); c.rect(x - 110, 160, 220, 160); c.moveTo(x - 130, 160); c.lineTo(x, 70); c.lineTo(x + 130, 160); remplir(c); lbl(c, txt, x, 370, 26); } }, 'g', 'DEUX RÉSIDENCES');
      v(C, 's3_02', 'buffet', '#2aa0e0', (c, d) => { pancarteBuffet(c, 320, 120, .8, 'BUFFET FERMÉ'); plat(c, 320, 330, 1, d); }, 'g', 'EXPRÈS');
      v(C, 's3_03', 'chanson', '#0e3a6a', (c, d) => { for (let i = 0; i < 3; i++) baleineBosse(c, 160 + i * 170, 200 + i * 80, .14, { t: d + i, chante: 1 }); lbl(c, 'TOUS LA MÊME CHANSON', 320, 400, 28, '#fff', '#0e3a6a'); }, 'g', 'UNE CHORALE');
      v(C, 's3_03', 'tubes', '#2a1a4a', (c, d) => { plein(c, '#fff'); c.beginPath(); c.roundRect(120, 80, 400, 280, 16); remplir(c); lbl(c, 'TOP 3 DES BALEINES', 320, 130, 30, '#c03a7a'); ['1. OUOUOU-OU', '2. MMMM-OUÏ', '3. BLOUP'].forEach((w, i) => lbl(c, w, 320, 200 + i * 50, 28)); }, 'g', 'DES TUBES ET DES MODES');
    },
    fiche: { prenom: 'BASTIEN', ligne: 'D\'UN BOUT DE L\'OCÉAN\nÀ L\'AUTRE', val: .75 },
  });
}

// ===================================================================== 2. BARBARA, la barge rousse
const DEC_ALASKA = { ciel: ['#a8c0d8', '#f0e8d8'], horizon: 640, collines: ['#8a9aa8', 3], sol: ['#e8d8b0', '#c8b890'], eau: [620, '#5a8ab0'] };
function secBarbara() {
  return sectionAnimal({ sid: 's2', num: 2, prenom: 'Barbara', espece: 'barge rousse  ·  de l\'Alaska à la Nouvelle-Zélande  ·  11 jours sans escale', ancre: 'barge', decor: ['alaska', DEC_ALASKA], X: 900, Y: GSOL, S: 1.5, cote: 'g', ambiance: 'vent',
    dessin: (c, x, y, s, o, t, T) => { const vol = fen(t, T.traverse, T.mange - .5, .3) > .5 || fen(t, T.balise, T.balise + 8, .3) > .5, gras = fen(t, T.mange, T.retrecit + 3, .6), arr = fen(t, T.arrive, S_fin('s2') + 1, .3); if (vol) barge(c, x + Math.sin(t * .7) * 200, 520 + Math.sin(t * 1.4) * 40, s * .8, { ...o, t, vol: 1, balise: fen(t, T.balise, S_fin('s2'), .3) }); else barge(c, x, y, s, { ...o, t, gras, maigre: arr, couche: arr > .5 && t < T.arrive + 3, ferme: Math.max(o.ferme, arr > .5 && t < T.arrive + 3 ? 1 : 0), balise: fen(t, T.balise, S_fin('s2'), .3) }); },
    monde: (c, t, T) => { const mer = fen(t, T.traverse, T.mange - .5, .4) > .5 || fen(t, T.balise, T.balise + 8, .3) > .5; if (mer) { c.fillStyle = '#3a6a9a'; c.fillRect(0, 560, W, H); c.strokeStyle = 'rgba(255,255,255,.5)'; c.lineWidth = 4; for (let i = 0; i < 20; i++) { const px = (i * 137 - t * 200) % W + W, py = 620 + (i % 5) * 90; c.beginPath(); c.moveTo(px % W, py); c.quadraticCurveTo(px % W + 30, py - 10, px % W + 60, py); c.stroke(); } } },
    jeu: [['s2_00', 'special', 1.6, 'fier'], ['s2_04', 'touristes', 1.6, 'fier']],
    gags: (C, T) => {
      T.traverse = M('s2_01', 'traverse'); T.mange = M('s2_02', 'mange'); T.retrecit = M('s2_02', 'retrecissent'); T.balise = M('s2_03', 'balises'); T.arrive = M('s2_04', 'arrive');
      v(C, 's2_01', 'pacifique', '#5aa0d8', (c, d) => { planisphere(c, -10, -30, 660, 440); trajet(c, -10, -30, 660, 440, ROUTES.barge, clamp(d / 2.5), ROUGE, 7); }, 'g', 'ALASKA → NOUVELLE-ZÉLANDE');
      C.cpt(M('s2_01', 'onze') - .1, 0, 11000, ' KM', W * .3, 300, 130, 'd\'une seule traite', M('s2_01', 'dizaine') - .2);
      C.lst(M('s2_01', 'poser') - .1, [['SE POSER', M('s2_01', 'poser'), false], ['MANGER', M('s2_01', 'manger'), false], ['BOIRE', M('s2_01', 'boire'), false]], 1300, 220, 'PENDANT LE VOL', M('s2_01', 'dizaine') - .2);
      C.cpt(M('s2_01', 'dizaine') - .1, 0, 11, ' JOURS', W * .3, 300, 150, 'jour et nuit', F('s2_01') + .3);
      v(C, 's2_02', 'double', '#f4ecd8', (c, d) => { balance(c, 320, 340, 1, .15); barge(c, 240, 260, .45, { gras: 1 }); lbl(c, '× 2', 470, 160, 60, ROUGE); }, 'g', 'ELLE DOUBLE SON POIDS');
      v(C, 's2_02', 'consigne', '#f4ecd8', (c, d) => { plein(c, '#c8c0b0'); c.beginPath(); c.rect(80, 120, 220, 260); remplir(c); plein(c, '#f0a0a0'); c.beginPath(); c.ellipse(190, 250, 60, 40, 0, 0, 7); remplir(c); lbl(c, 'CONSIGNE', 190, 90, 30); valise(c, 460, 380, 1.2, '#f4d070'); lbl(c, 'GRAISSE', 460, 320, 26, BRUN); }, 'g', 'L\'ESTOMAC À LA CONSIGNE');
      v(C, 's2_03', 'satellite', '#0e1a3a', (c, d) => { plein(c, '#c8c8d0'); c.beginPath(); c.rect(260, 60, 120, 60); remplir(c); c.fillStyle = '#3a6ad8'; c.fillRect(140, 70, 110, 40); c.fillRect(390, 70, 110, 40); c.strokeStyle = 'rgba(120,255,120,.8)'; c.lineWidth = 4; c.setLineDash([10, 8]); c.beginPath(); c.moveTo(320, 130); c.lineTo(320, 340); c.stroke(); c.setLineDash([]); barge(c, 320, 370, .3, { vol: 1, t: d, balise: 1 }); }, 'g', 'SUIVIE PAR SATELLITE');
      C.cpt(M('s2_03', 'treize') - .1, 0, 13000, ' KM', W * .3, 300, 130, 'record d\'une jeune barge', M('s2_03', 'toi') - .1);
      v(C, 's2_03', 'arrives', '#bfe4ff', (c, d) => { voiture(c, 320, 330, .9, d, true); lbl(c, '« ON EST BIENTÔT ARRIVÉS ? »', 320, 90, 28, ROUGE); lbl(c, '20 MIN', 320, 160, 40); }, 'g', 'TOI, EN VOITURE');
    },
    fiche: { prenom: 'BARBARA', ligne: '11 JOURS\nSANS ESCALE', val: 1.1 },
  });
}

// ===================================================================== 1. STÉPHANE, la sterne arctique
const DEC_BANQUISE = { ciel: ['#f0c8a0', '#fff0d8'], horizon: 640, soleil: [1500, 560, 'rgba(255,210,150,.9)'], sol: ['#f4f8ff', '#c8d8e8'], eau: [600, '#4a8ac0'], neige: 1 };
const etatSteph = (t) => { const [n, p] = cycle(t, 9); return { pique: fen(p, .5, .7, .05) }; };
function secStephane() {
  return sectionAnimal({ sid: 's1', num: 1, prenom: 'Stéphane', espece: 'sterne arctique  ·  d\'un pôle à l\'autre  ·  le record du monde', ancre: 'sterne', decor: ['banquise', DEC_BANQUISE], X: 900, Y: 400, S: 1.4, cote: 'g', ambiance: 'vent',
    dessin: (c, x, y, s, o, t, T) => { const E = etatSteph(t), a = o.act, pq = Math.max(a * E.pique, fen(t, T.attaque, T.attaque + 6, .3) * (Math.sin(t * 2) > 0 ? 1 : 0)); sterne(c, x + Math.sin(t * .6) * 300 * a, y + pq * 260, s, { ...o, t, pique: pq, colere: fen(t, T.attaque, T.ironique + 1, .3) }); },
    monde: (c, t, T) => { const rf = fen(t, T.attaque, T.ironique + 1, .4); if (rf > 0) { const fuit = t > T.attaque + 2.5; renard(c, fuit ? lerp(1300, 2300, clamp((t - T.attaque - 2.5) / 2)) : 1300, GSOL + 20, .9, { sens: fuit ? 1 : -1, marche: fuit ? t * 10 : 0, ferme: 0 }); } },
    jeu: [['s1_00', 'animal', 1.6, 'fier'], ['s1_03', 'carte', 1.6, 'fier'], ['s1_05', 'lui', 1.6, 'fier']],
    gags: (C, T) => {
      T.attaque = M('s1_04', 'attaque'); T.ironique = M('s1_04', 'ironique');
      v(C, 's1_00', 'beret', '#f4f8ff', (c, d) => { sterne(c, 320, 280, 1.2, { t: d, vol: 0 }); }, 'g', 'UN BÉRET NOIR');
      v(C, 's1_00', 'chocolat', '#f4ecd8', (c, d) => { balance(c, 320, 340, 1, 0); sterne(c, 230, 240, .35, { vol: 0 }); plein(c, '#6a3a1a'); c.beginPath(); c.roundRect(360, 200, 120, 60, 6); remplir(c); lbl(c, '≈ 100 G', 320, 70, 40, BRUN); }, 'g', 'UNE TABLETTE DE CHOCOLAT');
      v(C, 's1_01', 'antarctique', '#5aa0d8', (c, d) => { planisphere(c, -10, -30, 660, 440); trajet(c, -10, -30, 660, 440, ROUTES.sterne, clamp(d / 3), ROUGE, 7); }, 'g', 'ARCTIQUE ⇄ ANTARCTIQUE');
      C.cpt(M('s1_01', 'soixante') - .1, 0, 70000, ' KM', W * .3, 300, 130, 'par an', F('s1_01') + .3);
      v(C, 's1_02', 'etes', '#fff0d8', (c, d) => { for (const [x, lb] of [[180, 'NORD'], [460, 'SUD']]) { soleil(c, x, 180, 70, d, true); lbl(c, 'ÉTÉ ' + lb, x, 340, 34, '#c8502a'); } }, 'g', 'DEUX ÉTÉS PAR AN');
      v(C, 's1_02', 'novembre', '#f4ecd8', (c, d) => { calendrierS(c, 320, 230, 1.1, 'NOVEMBRE'); emo(c, '?', 470, 120, 70, d); }, 'g', 'C\'EST QUOI, NOVEMBRE ?');
      C.cpt(M('s1_03', 'millions') - .1, 0, 2000000, ' KM', W * .3, 300, 110, 'dans sa vie', M('s1_03', 'lune') - .2);
      v(C, 's1_03', 'lune', '#0e1a3a', (c, d) => { rond(c, 520, 120, 70, '#e8e8d0'); rond(c, 100, 360, 50, '#4a8ad8'); const u = (d * .5) % 1; fusee(c, lerp(140, 480, u), lerp(330, 150, u), .25, d); sterne(c, lerp(140, 500, (u + .25) % 1), lerp(320, 140, (u + .25) % 1), .2, { t: d }); lbl(c, '× 3 ALLERS-RETOURS', 300, 410, 30, JAUNE, '#0e1a3a'); }, 'g', 'TROIS FOIS LA LUNE');
      v(C, 's1_04', 'ours', '#f4f8ff', (c, d) => { ours(c, 320, 400, .5, d); sterne(c, 320 + Math.sin(d * 3) * 120, 120 + Math.abs(Math.sin(d * 3)) * 60, .5, { t: d, pique: .5, colere: 1 }); emo(c, 'sueur', 360, 200, 50, d); }, 'g', 'MÊME LES OURS');
      C.add((c, t) => { const a = M('s1_05', 'fermer'); if (t < a - .3 || t > S_fin('s1')) return; c.save(); c.translate(W * .72, lerp(-200, 380, easeOut((t - a) / .6))); c.rotate(.06); plein(c, '#e04a3a'); c.beginPath(); c.roundRect(-170, -60, 340, 120, 14); remplir(c); titre(c, 'AGENCE FERMÉE', 0, 0, 40, { couleur: '#fff', contour: '#e04a3a', ombre: false }); c.restore(); });
    },
    fiche: { prenom: 'STÉPHANE', ligne: 'D\'UN PÔLE\nÀ L\'AUTRE', val: 1.4 },
  });
}
const calendrierS = (c, x, y, s, mois) => { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#fff'); c.beginPath(); c.rect(-120, -130, 240, 260); remplir(c); c.fillStyle = ROUGE; c.fillRect(-118, -128, 236, 60); titre(c, mois, 0, 20, 34, { couleur: BRUN, contour: '#fff', ombre: false }); c.restore(); };

// ===================================================================== CONCLUSION
function secConclusion() {
  return conclusionType({
    decor: ['agence', { interieur: ['#e8d8b0', '#c8b890'], sol: ['#a0703a', '#7a5028'] }],
    fond: (c, t) => { c.fillStyle = '#e8d8b0'; c.fillRect(0, 0, W, 760); planisphere(c, 460, 60, 1000, 560); const ks = [['gnou', '#e0a020'], ['anguille', '#9aa8b8'], ['monarque', '#f08a1a'], ['bosse', '#3a4a5a'], ['barge', '#b8784a'], ['sterne', ROUGE]]; ks.forEach(([k, col], i) => trajet(c, 460, 60, 1000, 560, ROUTES[k], clamp((t - TL.S.sconclusion.debut - 1 - i * 1.2) / 2), col, 7)); },
    dessins: [(c, x, y, s, t, o) => gnou(c, x - 20, y, .36 * s, o), (c, x, y, s, t, o) => anguille(c, x, y - 80, .38 * s, o), (c, x, y, s, t, o) => monarque(c, x, y - 110, .5 * s, o), (c, x, y, s, t, o) => baleineBosse(c, x, y - 90, .2 * s, o), (c, x, y, s, t, o) => barge(c, x - 10, y, .55 * s, o), (c, x, y, s, t, o) => sterne(c, x - 10, y, .6 * s, { ...o, vol: 0 })],
    noms: ['Gaëtan', 'Annie', 'Marguerite', 'Bastien', 'Barbara', 'Stéphane'], y: 900, pas: 300, echelles: [1.2, 1.2, 1.2, 1.2, 1.2, 1.2],
    commentaire: 'Moi : Stéphane (deux étés !)', tampon: 'PRÉVOIS UN BON MAILLOT',
    gags: (C, T, S) => {
      C.eti(M('sconclusion_00', 'cles'), 'OÙ SONT MES CLÉS ?', W * .5, 700, F('sconclusion_00') + .3);
      C.mot(M('sconclusion_01', 'soleil'), 'SOLEIL · ÉTOILES · MAGNÉTISME', 'et une mémoire de champion', '#8ad0ff', F('sconclusion_01') + .3);
      C.tam(M('sconclusion_03', 'semaine'), 'À SUIVRE : LES SÉDUCTEURS', W * .5, H * .42, S.fin, ROUGE, -.06, 56);
    },
  });
}

monter({ s0: secOuverture(), s6: secGaetan(), s5: secAnnie(), s4: secMarguerite(), s3: secBastien(), s2: secBarbara(), s1: secStephane(), sconclusion: secConclusion() },
  { s6: ['N°6', 'GAËTAN'], s5: ['N°5', 'ANNIE'], s4: ['N°4', 'MARGUERITE'], s3: ['N°3', 'BASTIEN'], s2: ['N°2', 'BARBARA'], s1: ['N°1', 'STÉPHANE'], sconclusion: ['', 'ARRIVÉE'] });
