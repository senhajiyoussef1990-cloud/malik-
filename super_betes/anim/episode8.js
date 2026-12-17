// Épisode 8 « Les Super-Sens » (fin de saison) : recrutement de la « Ligue des Super-Bêtes ». Chaque gag est calé sur un mot de la narration (saison.js).
const TRANSITION = { couleur: ['#2a2a8a', '#0e0e2a'], mot: 'CANDIDAT', fin: 'LA LIGUE', bandeau: 'LIGUE DES SUPER-BÊTES · RECRUTEMENT' };
function FICHE(c, x, y, s, f, tampon) { ficheHeros(c, x, y, s, f.prenom, f.pouvoir, f.vals, 1, .03, tampon); }
const nuitV = (c) => ciel(c, '#0e1430', '#2a3a6a');
const ondes = (c, x, y, d, col = 'rgba(160,220,255,', n = 4, r0 = 20, dr = 50) => { for (let i = 0; i < n; i++) { const q = (d * .8 + i / n) % 1; c.strokeStyle = col + (1 - q) + ')'; c.lineWidth = 5; c.beginPath(); c.arc(x, y, r0 + q * dr * n, -.7, .7); c.stroke(); } };
const sourisT = (c, x, y, s, chaud = 0, t = 0) => { c.save(); c.translate(x, y); c.scale(s, s); if (chaud) { const g = c.createRadialGradient(0, -30, 5, 0, -30, 90); g.addColorStop(0, `rgba(255,240,120,${chaud})`); g.addColorStop(.5, `rgba(255,100,40,${chaud * .7})`); g.addColorStop(1, 'rgba(255,0,0,0)'); c.fillStyle = g; c.beginPath(); c.arc(0, -30, 90, 0, 7); c.fill(); } plein(c, chaud ? '#ffd040' : '#a8a8b4'); c.beginPath(); c.ellipse(0, -30, 50, 32, 0, 0, 7); remplir(c); c.beginPath(); c.arc(-30, -60, 16, 0, 7); remplir(c); rond(c, 46, -36, 5, BRUN); c.strokeStyle = BRUN; c.lineWidth = 4; c.beginPath(); c.moveTo(-50, -20); c.quadraticCurveTo(-90, -10 + Math.sin(t * 6) * 10, -110, -30); c.stroke(); c.restore(); };
const verTerre = (c, x, y, s, t = 0) => { c.save(); c.translate(x, y); c.scale(s, s); c.strokeStyle = '#e09090'; c.lineWidth = 16; c.lineCap = 'round'; c.beginPath(); c.moveTo(-40, 0); c.quadraticCurveTo(0, -20 + Math.sin(t * 5) * 10, 40, 0); c.stroke(); c.restore(); };

// ===================================================================== OUVERTURE : le candidat refusé, puis Colette
function secOuverture() {
  const S = TL.S.s0, C = Calques();
  const T = { ligue: M('s0_00', 'ligue'), ligne: M('s0_00', 'ligne'), tel: M('s0_00', 'telephone'), gateau: M('s0_00', 'gateau'), rappel: M('s0_00', 'rappellera'), colette: M('s0_01', 'colette'), traverse: M('s0_01', 'traverse'), revenue: M('s0_01', 'revenue'), sourds: M('s0_02', 'sourds'), bienvenue: M('s0_02', 'bienvenue') };
  C.tam(T.rappel, 'REFUSÉ', W * .72, H * .3, T.colette - .5, ROUGE);
  C.lst(M('s0_01', 'carte') - .1, [['CARTE', M('s0_01', 'carte'), false], ['GPS', M('s0_01', 'gps'), false], ['DEMANDER SON CHEMIN', M('s0_01', 'demander'), false]], 420, 200, 'L\'ÉQUIPEMENT DE COLETTE', M('s0_02', 'dernier') - .3);
  C.eti(T.sourds - .4, 'VOUS ÊTES TOUS UN PEU AVEUGLES ET UN PEU SOURDS', W * .5, 150, T.bienvenue - .2);
  C.add((c, t) => titreEpisode(c, t, T.bienvenue, S.fin, 8, 'LES SUPER-SENS', '#9fe0ff'), true);
  son('ding', T.ligne, .4); son('ding', T.tel, .4); son('ding', T.gateau, .4); son('tampon', T.rappel, .5); son('whoosh', T.colette - .5, .5); son('ocean', T.colette, .3); son('fanfare', T.bienvenue, .45);
  return (c, t) => {
    if (t < T.colette - .5) {
      c.fillStyle = '#e8e4f0'; c.fillRect(0, 0, W, H); plein(c, '#2a2a6a'); c.beginPath(); c.rect(0, 0, W, 120); remplir(c); titre(c, 'LIGUE DES SUPER-BÊTES · RECRUTEMENT', W / 2, 62, 50, { couleur: '#fff', contour: '#0e0e2a', ombre: false });
      plein(c, '#b8a8c8'); c.beginPath(); c.rect(0, 880, W, 200); remplir(c);
      // tableau des lettres
      plein(c, '#fff'); c.beginPath(); c.rect(1420, 200, 300, 400); remplir(c); ['E', 'F P', 'T O Z', 'L P E D', 'P E C F D'].forEach((l, i) => lbl(c, l, 1570, 250 + i * 72, 64 - i * 10, i === 2 && t > T.ligne ? ROUGE : BRUN));
      bonhomme(c, 1250, 900, .95, { animal: 'chien', haut: '#fff', bas: '#3a3a5a', lunettes: 1, brasD: -1.2 });
      bonhomme(c, 600, 900, .85, { animal: 'souris', haut: '#d03a3a', bas: '#2a2a6a', yeux: t > T.rappel ? 'ronds' : 'ouverts', bouche: t > T.rappel ? 'o' : 'sourire', brasD: -1.6 + Math.sin(t * 3) * .2 });
      plein(c, ROUGE); c.beginPath(); c.moveTo(560, 560); c.lineTo(440, 900); c.lineTo(640, 880); c.closePath(); remplir(c); // cape
      if (t > T.tel && t < T.gateau) { emote(c, 'notes', 800, 520, 70, t, 1); lbl(c, 'DRING', 880, 420, 60, ROUGE); }
      if (t > T.gateau && t < T.rappel + .5) { lbl(c, 'ÇA BRÛLE', 880, 420, 50, ROUGE); for (let i = 0; i < 3; i++) rond(c, 880 + Math.sin(t * 3 + i) * 20, 340 - ((t * 60 + i * 30) % 90), 14, 'rgba(80,80,80,.5)'); }
    } else {
      const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0e1a40'); g.addColorStop(1, '#3a4a7a'); c.fillStyle = g; c.fillRect(0, 0, W, H); rond(c, 1550, 200, 70, '#fffbe8'); for (let i = 0; i < 60; i++) rond(c, hash(i) * W, hash(i + 2) * 500, 2, 'rgba(255,255,255,.7)');
      c.fillStyle = '#2a5a9a'; c.fillRect(0, 560, W, 200); c.fillStyle = '#d8c8a0'; c.fillRect(0, 760, W, 320);
      const k = clamp((t - T.traverse) / (T.revenue - T.traverse + 1));
      if (t < T.traverse) caouanne(c, 960, 900, .5, { t, bebe: 1, nage: 0, sable: 1 }); else if (k < 1) caouanne(c, 300 + k * 1300, 640, .4, { t, nage: 1, bebe: 1 - k }); else caouanne(c, 960, 920, .9, { t, nage: 0, sable: 1 });
    }
    figurants(c, t, FIGURANTS.s0); C.dessine(c, t);
    noir(c, 1 - t / .6);
  };
}

// ===================================================================== 6. MÉLANIE, la fausse teigne
const DEC_JARDIN_NUIT = { ciel: ['#0e1430', '#2a3a6a'], horizon: 640, etoiles: 100, lune: [1550, 180], arbres: ['feuillu', 18, '#14281a'], collines: ['#14243a', 3], sol: ['#2a4a2a', '#14281a'], herbes: ['#2a5a2a', '#3a6a3a'], teinte: 'rgba(20,30,80,.15)' };
function secMelanie() {
  return sectionAnimal({ sid: 's6', num: 6, prenom: 'Mélanie', espece: 'fausse teigne de la cire  ·  dans les ruches  ·  oreilles de légende', ancre: 'teigne', decor: ['jardinnuit', DEC_JARDIN_NUIT], X: 1150, Y: 640, S: 1.0, cote: 'g', ambiance: 'grillons',
    dessin: (c, x, y, s, o, t, T) => { const ch = fen(t, T.tombe, T.tombe + 2, .1), M8 = etatMelanie(t); teigne(c, x + M8.dx * o.act, y + ch * clamp((t - T.tombe) / .6) * 300 + M8.dy * o.act, s, { ...o, t, ecouteurs: fen(t, T.pouvoir, T.pouvoir + 6, .3), tympan: fen(t, T.tympan, T.tympan + 4, .3), vol: 1 - ch }); },
    activite: (c, t, T, k) => activiteMelanie(c, t, k),
    monde: (c, t, T) => { plein(c, '#d8b060'); c.beginPath(); c.roundRect(500, 680, 300, 260, 30); remplir(c); for (let i = 0; i < 4; i++) { c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.moveTo(500, 740 + i * 50); c.lineTo(800, 740 + i * 50); c.stroke(); } plein(c, '#1a1a1a'); c.beginPath(); c.ellipse(650, 900, 30, 14, 0, 0, 7); remplir(c);
      if (t > T.chauve - 1 && t < T.tombe + 2.5) { const k = clamp((t - T.chauve + 1) / 4); chauveSouris(c, lerp(2200, 1300, k), 420 + Math.sin(t * 3) * 40, 1, t, Math.sin(t * 8) > 0 ? 1 : 0); } },
    jeu: [['s6_00', 'mere', 1.6, 'triste'], ['s6_01', 'murs', 1.6, 'clin'], ['s6_02', 'record', 1.6, 'fier'], ['s6_04', 'ventre', 1.6, 'fier']],
    gags: (C, T) => {
      T.pouvoir = M('s6_02', 'super'); T.chauve = M('s6_03', 'chauves'); T.tombe = M('s6_03', 'tomber'); T.tympan = M('s6_04', 'tympans');
      v(C, 's6_00', 'pull', '#2a3a6a', (c, d) => { plein(c, '#d04a4a'); c.beginPath(); c.roundRect(120, 60, 400, 300, 40); remplir(c); c.strokeStyle = 'rgba(255,255,255,.2)'; c.lineWidth = 6; for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(140, 90 + i * 30); c.lineTo(500, 90 + i * 30); c.stroke(); } teigne(c, 330, 220, .35, { t: d }); for (let i = 0; i < 3; i++) rond(c, 230 + i * 70, 280, 12, '#d8c8b0'); lbl(c, 'CHERCHE MÉLANIE', 320, 390, 28, '#fff', '#2a3a6a'); }, 'g', 'UNE PELUCHE DE LAINE');
      v(C, 's6_01', 'ruches', '#f4e8c8', (c, d) => { for (let i = 0; i < 12; i++) { const x = 100 + (i % 4) * 140, y = 110 + Math.floor(i / 4) * 110; c.save(); c.translate(x, y); plein(c, i === 5 || i === 6 ? '#8a6a3a' : '#f0c040'); c.beginPath(); for (let a = 0; a < 6; a++) c.lineTo(Math.cos(a * 1.047) * 60, Math.sin(a * 1.047) * 60); c.closePath(); remplir(c); c.restore(); } c.strokeStyle = '#f4ecd8'; c.lineWidth = 22; c.lineCap = 'round'; c.beginPath(); c.moveTo(280, 220); c.quadraticCurveTo(330, 200 + Math.sin(d * 6) * 10, 380, 220); c.stroke(); }, 'g', 'LA CHENILLE MANGE LA CIRE');
      v(C, 's6_01', 'apiculteurs', '#f4e8c8', (c, d) => { bonhomme(c, 220, 400, .6, { animal: 'ours', haut: '#fff', bas: '#fff', brasD: -1.8, bouche: 'grand', yeux: 'ronds' }); plein(c, 'rgba(40,40,40,.4)'); c.beginPath(); c.ellipse(220, 140, 80, 70, 0, 0, 7); c.fill(); lbl(c, 'SQUATTEUSE !', 460, 120, 36, ROUGE); }, 'g', 'L\'APICULTEUR EST FÂCHÉ');
      C.cpt(M('s6_02', '20') - .1, 0, 20000, '', W * .3, 300, 130, 'Hz : nous', M('s6_02', 'melanie', 2) - .1);
      C.cpt(M('s6_02', 'melanie', 2), 0, 300000, '', W * .3, 300, 130, 'Hz : Mélanie', M('s6_02', 'record') + 1.4);
      C.tam(M('s6_02', 'record'), 'RECORD ANIMAL', W * .7, H * .3, F('s6_02') + .6, '#1a6ab0');
      v(C, 's6_03', 'echo', '#0e1430', (c, d) => { nuitV(c); chauveSouris(c, 200, 200, .5, d, 1); ondes(c, 260, 200, d); teigne(c, 520, 220, .2, { t: d, vol: 1, ecouteurs: 1 }); }, 'g', 'L\'ÉCHO DES CHAUVES-SOURIS');
      v(C, 's6_03', 'tomber', '#0e1430', (c, d) => { nuitV(c); chauveSouris(c, 200 + d * 60, 150, .5, d, 1); const k = clamp(d / 1); teigne(c, 460, 150 + k * 220, .2, { t: d, vol: 1 - k }); if (k >= 1) lbl(c, 'RATÉ !', 300, 80, 40, ROUGE, '#fff'); }, 'g', 'PLOUF : ELLE SE LAISSE TOMBER');
      v(C, 's6_04', 'tympans', '#2a3a6a', (c, d) => { c.save(); c.translate(320, 230); c.scale(2.6, 2.6); c.translate(-40, 30); teigne(c, 0, 0, .5, { t: d, tympan: 1 }); c.restore(); c.strokeStyle = ROUGE; c.lineWidth = 6; c.beginPath(); c.arc(300, 250, 50 + Math.sin(d * 6) * 6, 0, 7); c.stroke(); lbl(c, 'OREILLES ICI', 320, 60, 32, '#fff', '#2a3a6a'); }, 'g', 'SUR LE CÔTÉ DU VENTRE');
    },
    fiche: { prenom: 'MÉLANIE', pouvoir: 'OUÏE ULTRA-AIGUË', vals: [.3, 1.6, .4, .3, .3] },
  });
}

// ===================================================================== 5. RAYMOND, le crotale
const DEC_DESERT = { ciel: ['#e07a4a', '#f8d8a0'], horizon: 640, soleil: [1500, 560, 'rgba(255,190,120,.9)'], arbres: ['cactus', 10, '#4a8a4a'], collines: ['#c87a4a', 4], sol: ['#e8b880', '#b8804a'], rochers: 4 };
function secRaymond() {
  return sectionAnimal({ sid: 's5', num: 5, prenom: 'Raymond', espece: 'crotale (serpent à sonnette)  ·  déserts d\'Amérique  ·  vision thermique', ancre: 'crotale', decor: ['desert', DEC_DESERT], X: 1050, Y: GSOL, S: 1.15, cote: 'g', ambiance: 'vent',
    dessin: (c, x, y, s, o, t, T) => crotale(c, x, y, s, { ...o, t, sonnette: Math.max(fen(t, T.sonnette, T.sonnette + 3, .2), o.act * etatRaymond(t).sonnette), fossette: fen(t, T.fossette, T.fossette + 5, .3), frappe: t > T.frappe && t < T.frappe + .8 ? Math.sin((t - T.frappe) / .8 * Math.PI) : 0, langue: Math.sin(t * (o.act > .5 ? 6 : 3)) > .7 ? 1 : 0 }),
    activite: (c, t, T, k) => activiteRaymond(c, t, k),
    avant: (c, t, T) => { const k = fen(t, T.noir, T.noir + 7, .4); if (k > 0) { c.save(); c.globalAlpha = k * .8; vueThermique(c, W, H, 0, 0, 1, t); c.restore(); } },
    jeu: [['s5_00', 'poli', 1.4, 'fier'], ['s5_01', 'vouloir', 1.6, 'clin'], ['s5_04', 'gratuitement', 1.6, 'fier']],
    gags: (C, T) => {
      T.sonnette = M('s5_00', 'tck'); T.fossette = M('s5_02', 'trou'); T.noir = M('s5_03', 'noir'); T.frappe = M('s5_04', 'frapper');
      son('ressort', T.sonnette, .4); son('clac', T.frappe + .3, .5);
      v(C, 's5_00', 'previent', '#f8d8a0', (c, d) => { plein(c, '#fff'); c.beginPath(); c.roundRect(100, 80, 440, 240, 16); remplir(c); lbl(c, 'AVIS DE MORSURE', 320, 130, 36, ROUGE); lbl(c, 'Cher voisin, je vais', 320, 190, 22); lbl(c, 'vous mordre. Cordialement.', 320, 225, 22); lbl(c, '— Raymond', 400, 280, 22, '#6a3aa0'); }, 'g', 'IL PRÉVIENT AVANT');
      v(C, 's5_01', 'anneaux', '#f8d8a0', (c, d) => { const n = 3 + Math.floor(d * 2) % 6; for (let i = 0; i < n; i++) { plein(c, '#d8b080'); c.beginPath(); c.ellipse(160 + i * 50, 220, 26, 40, 0, 0, 7); remplir(c); } lbl(c, n + ' ANNEAUX = ' + n + ' ANS ?', 320, 70, 32, ROUGE); X(c, 320, 70, 200, pop(d, 1.6)); }, 'g', 'LE MYTHE DE L\'ÂGE');
      v(C, 's5_01', 'cassent', '#f8d8a0', (c, d) => { for (let i = 0; i < 6; i++) { const f = i < 2 ? clamp((d - .8) / 1) : 0; plein(c, '#d8b080'); c.beginPath(); c.ellipse(140 + i * 60 - f * 80, 220 + f * 150, 26, 40, f * 2, 0, 7); remplir(c); } lbl(c, 'CRAC', 140, 100, 40, ROUGE); lbl(c, 'ÂGE : ???', 450, 360, 32, '#6a3aa0'); }, 'g', 'IL MENT SANS LE VOULOIR');
      v(C, 's5_02', 'narine', '#f8d8a0', (c, d) => { c.save(); c.translate(320, 220); c.scale(1.6, 1.6); plein(c, '#b89060'); c.beginPath(); c.ellipse(0, 0, 160, 90, 0, 0, 7); remplir(c); rond(c, -40, -30, 18, '#1a1a1a'); rond(c, 110, -10, 7, '#1a1a1a'); plein(c, '#2a1a0a'); c.beginPath(); c.ellipse(50, -10, 14, 10, 0, 0, 7); remplir(c); c.restore(); c.strokeStyle = ROUGE; c.lineWidth = 6; c.beginPath(); c.arc(400, 204, 40 + Math.sin(d * 6) * 5, 0, 7); c.stroke(); lbl(c, 'FOSSETTE', 470, 340, 30, ROUGE); }, 'g', 'CE N\'EST PAS UNE OREILLE');
      v(C, 's5_03', 'lampe', '#0a0a1a', (c, d) => { c.fillStyle = '#0a0a1a'; c.fillRect(0, 0, 640, 420); sourisT(c, 200 + (d * 80) % 300, 330, .8, 1, d); lbl(c, 'VUE PAR RAYMOND', 320, 60, 30, '#ffb040', '#0a0a1a'); }, 'g', 'UNE LAMPE QUI SE PROMÈNE');
      v(C, 's5_03', 'sapin', '#0a0a1a', (c, d) => { c.fillStyle = '#0a0a1a'; c.fillRect(0, 0, 640, 420); const on = Math.sin(d * 8) > 0; sourisT(c, 320, 300, 1, on ? 1 : .4, d); plein(c, '#fff'); c.beginPath(); c.roundRect(380, 80, 200, 70, 20); remplir(c); lbl(c, 'JE SUIS CACHÉE', 480, 115, 22); }, 'g', 'DISCRÈTE COMME UN SAPIN DE NOËL');
      v(C, 's5_04', 'militaires', '#3a4a2a', (c, d) => { plein(c, '#4a5a3a'); c.beginPath(); c.roundRect(120, 140, 240, 140, 20); remplir(c); rond(c, 360, 210, 56, '#2a2a2a'); rond(c, 360, 210, 30, '#ff6a2a'); lbl(c, '1 000 000 €', 240, 90, 36, '#ffd040', '#3a4a2a'); crotale(c, 520, 380, .22, { t: d, fossette: 1 }); lbl(c, '0 €', 520, 240, 40, '#3ad06a', '#3a4a2a'); }, 'g', 'RAYMOND : GRATUIT');
    },
    fiche: { prenom: 'RAYMOND', pouvoir: 'VISION DE LA CHALEUR', vals: [1.4, .3, .8, .3, .5] },
  });
}

// ===================================================================== 4. ÉLÉONORE, l'éléphante
const DEC_SAVANE8 = { ciel: ['#e8a060', '#fff0c8'], horizon: 640, soleil: [500, 380, 'rgba(255,220,150,.85)'], arbres: ['acacia', 7, '#7a8a3a'], collines: ['#c8a060', 4], sol: ['#d8b070', '#a87a40'], herbes: ['#c8a050', '#d8b060'] };
function secEleonore() {
  return sectionAnimal({ sid: 's4', num: 4, prenom: 'Éléonore', espece: 'éléphante d\'Afrique  ·  savane  ·  écoute avec les pieds', ancre: 'elephant', decor: ['savane8', DEC_SAVANE8], X: 900, Y: GSOL + 40, S: .8, cote: 'g', ambiance: 'savane',
    dessin: (c, x, y, s, o, t, T) => elephant(c, x, y, s, { ...o, t, patte: fen(t, T.patte, T.patte + 6, .4) + fen(t, T.penche, T.penche + 4, .4) + o.act * etatEleonore(t).patte, trompe: Math.max(fen(t, T.odorat, T.odorat + 6, .4), o.act * etatEleonore(t).trompe), ondes: fen(t, T.grond, T.grond + 8, .4) }),
    activite: (c, t, T, k) => activiteEleonore(c, t, k),
    avant: (c, t, T) => { const k = fen(t, T.orage, T.orage + 5, .5); if (k > 0) { c.save(); c.globalAlpha = k * .6; c.fillStyle = '#3a3a5a'; c.beginPath(); c.ellipse(1700, 200, 400, 120, 0, 0, 7); c.fill(); if (Math.sin(t * 7) > .9) { c.strokeStyle = '#ffe060'; c.lineWidth = 10; c.beginPath(); c.moveTo(1700, 260); c.lineTo(1660, 400); c.lineTo(1720, 400); c.lineTo(1680, 560); c.stroke(); } c.restore(); } },
    jeu: [['s4_00', 'ecoute', 1.6, 'fier'], ['s4_02', 'chaussures', 1.6, 'clin'], ['s4_03', 'devrait', 1.6, 'rire'], ['s4_04', 'raison', 1.8, 'fier']],
    gags: (C, T) => {
      T.patte = M('s4_00', 'patte'); T.grond = M('s4_01', 'grondements'); T.penche = M('s4_02', 'penche'); T.odorat = M('s4_03', 'odorat'); T.orage = M('s4_04', 'orage');
      v(C, 's4_00', 'classique', '#fff0f4', (c, d) => { plein(c, '#f4c0d8'); c.beginPath(); c.ellipse(320, 280, 200, 30, 0, 0, 7); remplir(c); elephant(c, 300, 330, .22, { t: d, patte: 1 }); X(c, 470, 100, 50, pop(d, 1)); lbl(c, 'TUTU ?', 470, 190, 30); }, 'g', 'CE N\'EST PAS DU BALLET');
      v(C, 's4_01', 'graves', '#fff0c8', (c, d) => { c.strokeStyle = '#7a5aa0'; c.lineWidth = 8; c.beginPath(); for (let x = 40; x < 600; x += 4) c.lineTo(x, 210 + Math.sin(x * .02 + d * 3) * 80); c.stroke(); bonhomme(c, 540, 400, .3, { animal: 'lapin', haut: '#5ab0f0', bas: '#3a3a4a', bouche: 'o', yeux: 'ronds' }); lbl(c, '?', 560, 230, 50); lbl(c, 'TROP GRAVE POUR NOUS', 260, 380, 28, '#6a3aa0'); }, 'g', 'DES GRONDEMENTS INAUDIBLES');
      v(C, 's4_01', 'kilometres', '#fff0c8', (c, d) => { vsol(c, 260, '#d8b070'); for (let i = 0; i < 5; i++) { const q = (d * .5 + i / 5) % 1; c.strokeStyle = `rgba(122,90,160,${1 - q})`; c.lineWidth = 6; c.beginPath(); c.ellipse(120, 300, 40 + q * 500, 10 + q * 60, 0, 0, 7); c.stroke(); } elephant(c, 120, 270, .12, { t: d }); elephant(c, 540, 270, .1, { t: d, patte: 1 }); lbl(c, 'PLUSIEURS KM', 320, 80, 34, '#6a3aa0'); }, 'g', 'PAR LE SOL');
      v(C, 's4_02', 'capteurs', '#fff0c8', (c, d) => { plein(c, '#8a8a8a'); c.beginPath(); c.ellipse(320, 230, 200, 140, 0, 0, 7); remplir(c); for (let i = 0; i < 40; i++) { const a = i * 2.4, r = Math.sqrt(i) * 28; const on = Math.sin(d * 6 + i) > .3; rond(c, 320 + Math.cos(a) * r, 230 + Math.sin(a) * r * .7, 7, on ? '#ffd040' : '#6a6a6a'); } lbl(c, 'DESSOUS DU PIED', 320, 400, 26); }, 'g', 'UN COUSSIN PLEIN DE CAPTEURS');
      v(C, 's4_02', 'ecouteurs', '#f4ecd8', (c, d) => { bonhomme(c, 180, 400, .5, { animal: 'chat', haut: '#e080a0', bas: '#3a3a4a', bouche: 'sourire' }); c.strokeStyle = '#1a1a1a'; c.lineWidth = 10; c.beginPath(); c.arc(180, 150, 60, Math.PI, 0); c.stroke(); lbl(c, 'VS', 320, 220, 40, ROUGE); c.save(); c.translate(470, 330); plein(c, '#8a8a8a'); c.beginPath(); c.ellipse(0, 0, 80, 40, 0, 0, 7); remplir(c); plein(c, '#d03a3a'); c.beginPath(); c.roundRect(-90, 20, 180, 30, 10); remplir(c); c.restore(); }, 'g', 'ÉCOUTEURS VS CHAUSSURES');
      C.cpt(M('s4_03', 'environ') - .1, 0, 2000, ' GÈNES', W * .3, 300, 140, "de l'odorat", M('s4_03', 'chien') + .2);
      v(C, 's4_03', 'adoine', '#e8e8f0', (c, d) => { bonhomme(c, 220, 400, .55, { animal: 'chien', haut: '#1a3a6a', bas: '#1a3a6a', bouche: 'sourire', lunettes: 0 }); lbl(c, '★', 220, 230, 40, '#ffd040'); const k = pop(d, 1.2); if (k > 0) { elephant(c, 500, 420, .16, { t: d, trompe: 1 }); lbl(c, '×2', 500, 120, 60, ROUGE); } }, 'g', 'LE CHIEN DE LA DOUANE');
      v(C, 's4_04', 'meteo', '#bfe4ff', (c, d) => { plein(c, '#2a2a2a'); c.beginPath(); c.roundRect(200, 40, 240, 340, 30); remplir(c); c.fillStyle = '#5ab0f0'; c.fillRect(220, 80, 200, 260); soleil(c, 320, 180, 40, d, false); X(c, 320, 210, 110, pop(d, .8)); }, 'g', 'PAS D\'APPLI MÉTÉO');
    },
    fiche: { prenom: 'ÉLÉONORE', pouvoir: 'OUÏE PAR LES PIEDS + NEZ', vals: [.5, 1.3, 1.6, 1.2, .8] },
  });
}

// ===================================================================== 3. HECTOR, la chouette effraie
const DEC_GRANGE = { interieur: ['#3a2a3a', '#2a1a2a'], sol: ['#c8a050', '#8a6a2a'], teinte: 'rgba(30,20,60,.2)' };
function secHector() {
  return sectionAnimal({ sid: 's3', num: 3, prenom: 'Hector', espece: 'chouette effraie  ·  granges du monde entier  ·  visage-antenne', ancre: 'effraie', decor: ['grange', DEC_GRANGE], X: 1150, Y: 600, S: 1.0, cote: 'g', ambiance: 'grillons',
    dessin: (c, x, y, s, o, t, T) => { const vo = fen(t, T.fond, T.fond + 2.5, .2), H8 = etatHector(t), a8 = vo > 0 ? 0 : o.act; effraie(c, x - vo * clamp((t - T.fond) / 1.5) * 500 + H8.dx * a8, y + vo * clamp((t - T.fond) / 1.5) * 280 + H8.dy * a8, s, { ...o, t, tourne: fen(t, T.tourne, T.tourne + 3, .5) * Math.sin(clamp((t - T.tourne) / 3) * Math.PI) * 1.4 + H8.tourne * a8, disque: fen(t, T.antenne, T.antenne + 6, .3), vol: Math.max(vo, H8.vol * a8) }); },
    activite: (c, t, T, k) => activiteHector(c, t, k),
    monde: (c, t, T) => { for (let i = 0; i < 5; i++) { plein(c, '#5a3a24'); c.beginPath(); c.rect(200 + i * 400, 0, 50, 900); remplir(c); } plein(c, '#5a3a24'); c.beginPath(); c.rect(0, 600, W, 40); remplir(c); for (let i = 0; i < 6; i++) { plein(c, '#e0b850'); c.beginPath(); c.roundRect(100 + i * 300, 800, 240, 120, 20); remplir(c); }
      if (t > T.souris - 1) { const k = clamp((t - T.souris + 1) / 8); sourisT(c, 900 - k * 400, GSOL - 10, .8, 0, t); } },
    jeu: [['s3_00', 'gênant', 1.6, 'clin'], ['s3_01', 'figure', 1.6, 'fier'], ['s3_04', 'injuste', 1.4, 'clin'], ['s3_04', 'super', 1.8, 'fier']],
    gags: (C, T) => {
      T.tourne = M('s3_00', 'tourner'); T.antenne = M('s3_01', 'antenne'); T.souris = M('s3_03', 'souris'); T.fond = M('s3_04', 'fond');
      v(C, 's3_00', 'derriere', '#2a1a2a', (c, d) => { effraie(c, 320, 400, .6, { t: d, tourne: Math.sin(d * 1.5) * 1.4 }); lbl(c, '270°', 520, 80, 50, '#ffd040', '#2a1a2a'); }, 'g', 'TROIS QUARTS DE TOUR');
      v(C, 's3_00', 'genant', '#e8e0d0', (c, d) => { bonhomme(c, 200, 400, .55, { animal: 'lapin', haut: '#5ab0f0', bas: '#3a3a4a', yeux: 'ronds', sueur: 1 }); effraie(c, 460, 380, .4, { t: d, tourne: 1.4 }); lbl(c, '…', 340, 120, 60); }, 'g', 'TRÈS GÊNANT');
      v(C, 's3_01', 'parabolique', '#2a1a2a', (c, d) => { c.save(); c.translate(180, 230); plein(c, '#f4f0e8'); c.beginPath(); c.ellipse(0, 0, 110, 130, 0, 0, 7); remplir(c); c.restore(); lbl(c, '=', 330, 230, 60, '#fff', '#2a1a2a'); c.save(); c.translate(480, 230); c.rotate(-.4); plein(c, '#d8d8e0'); c.beginPath(); c.ellipse(0, 0, 100, 110, 0, -1.6, 1.6); remplir(c); c.restore(); ondes(c, 80, 230, d, 'rgba(255,220,120,', 3, 10, 40); }, 'g', 'UNE ANTENNE PARABOLIQUE');
      v(C, 's3_02', 'hauteur', '#2a1a2a', (c, d) => { c.save(); c.translate(320, 220); plein(c, '#f4f0e8'); c.beginPath(); c.ellipse(0, 0, 160, 180, 0, 0, 7); remplir(c); rond(c, -60, -10, 18, '#1a1a1a'); rond(c, 60, -10, 18, '#1a1a1a'); c.strokeStyle = ROUGE; c.lineWidth = 6; c.beginPath(); c.arc(-140, -50, 22, 0, 7); c.stroke(); c.beginPath(); c.arc(140, 40, 22, 0, 7); c.stroke(); c.restore(); lbl(c, 'HAUTE', 120, 100, 24, ROUGE, '#2a1a2a'); lbl(c, 'BASSE', 520, 300, 24, ROUGE, '#2a1a2a'); }, 'g', 'DES OREILLES DÉCALÉES');
      v(C, 's3_03', 'paille', '#0a0a0a', (c, d) => { c.fillStyle = '#0a0a0a'; c.fillRect(0, 0, 640, 420); for (let i = 0; i < 4; i++) { const k = (d * 1.5 + i * .3) % 1; lbl(c, 'tap', 120 + i * 100 + k * 40, 320 - (i % 2) * 20, 22, '#888', '#0a0a0a'); } lbl(c, 'NOIR TOTAL', 320, 80, 34, '#fff', '#0a0a0a'); }, 'g', 'IL L\'ENTEND MARCHER');
      v(C, 's3_04', 'peigne', '#2a1a2a', (c, d) => { c.save(); c.translate(320, 230); c.rotate(-.2); plein(c, '#f0e0c0'); c.beginPath(); c.moveTo(-220, 40); c.quadraticCurveTo(0, -120, 220, 20); c.lineTo(220, 60); c.quadraticCurveTo(0, -60, -220, 80); c.closePath(); remplir(c); c.strokeStyle = BRUN; c.lineWidth = 3; for (let i = 0; i < 20; i++) { c.beginPath(); c.moveTo(-200 + i * 20, 60 - Math.sin(i / 20 * Math.PI) * 80); c.lineTo(-210 + i * 20, 30 - Math.sin(i / 20 * Math.PI) * 80); c.stroke(); } c.restore(); lbl(c, 'MODE SILENCIEUX', 320, 380, 30, '#9fe0ff', '#2a1a2a'); }, 'g', 'PLUMES-PEIGNES');
    },
    fiche: { prenom: 'HECTOR', pouvoir: 'OUÏE 3D + VOL SILENCIEUX', vals: [1.1, 1.5, .4, .5, .6] },
  });
}

// ===================================================================== 2. ÉTIENNE, le condylure étoilé
const DEC_TUNNEL = { interieur: ['#5a3a20', '#3a2410'], sol: ['#4a3018', '#2a1a0a'] };
function secEtienne() {
  return sectionAnimal({ sid: 's2', num: 2, prenom: 'Étienne', espece: 'condylure étoilé  ·  marais d\'Amérique du Nord  ·  nez-main', ancre: 'condylure', decor: ['tunnel', DEC_TUNNEL], X: 1050, Y: GSOL, S: 1.6, cote: 'g', ambiance: 'terrier',
    dessin: (c, x, y, s, o, t, T) => condylure(c, x, y, s, { ...o, t, tapote: Math.max(fen(t, T.tapote, T.tapote + 5, .2), o.act * etatEtienne(t).tapote), bulle: fen(t, T.bulle, T.bulle + 4, .3), etoile: 1 }),
    activite: (c, t, T, k) => activiteEtienne(c, t, k),
    monde: (c, t, T) => { for (let i = 0; i < 40; i++) { c.fillStyle = 'rgba(20,10,0,.25)'; c.beginPath(); c.ellipse(hash(i) * W, hash(i + 9) * 700, 10 + hash(i + 2) * 30, 6 + hash(i + 4) * 14, 0, 0, 7); c.fill(); } if (t > T.ver - .5 && t < T.ver + .4) verTerre(c, 1450, GSOL - 10, 1.2, t); },
    jeu: [['s2_00', 'souris', 1.6, 'fier'], ['s2_02', 'lumiere', 1.6, 'fier'], ['s2_03', 'fois', 1.6, 'rire'], ['s2_04', 'unique', 2, 'fier']],
    gags: (C, T) => {
      T.tapote = M('s2_02', 'tapote'); T.ver = M('s2_03', 'ver'); T.bulle = M('s2_04', 'bulles');
      v(C, 's2_00', 'doigts', '#f4ecd8', (c, d) => { c.save(); c.translate(320, 220); for (let i = 0; i < 22; i++) { const a = i / 22 * 6.283, l = 90 + Math.sin(d * 8 + i) * 10; c.save(); c.rotate(a); plein(c, '#ff8aa0'); c.beginPath(); c.ellipse(l * .6, 0, l * .45, 14, 0, 0, 7); remplir(c); c.restore(); } rond(c, 0, 0, 40, '#ffb0c0'); c.restore(); lbl(c, '22 DOIGTS', 320, 390, 30, '#e05a8a'); }, 'g', 'UNE ÉTOILE ROSE');
      v(C, 's2_00', 'monstre', '#1a1a1a', (c, d) => { plein(c, '#1a1a1a'); c.beginPath(); c.rect(0, 0, 640, 420); remplir(c); condylure(c, 320, 370, .5, { t: d }); lbl(c, 'LA CHOSE DU MARAIS', 320, 60, 36, '#3ad06a', '#1a1a1a'); lbl(c, '(taille réelle : une souris)', 320, 110, 22, '#aaa', '#1a1a1a'); }, 'g', null);
      C.cpt(M('s2_01', '25') - .1, 0, 25000, ' CAPTEURS', W * .3, 300, 120, 'sur 22 petits doigts', M('s2_01', 'organes') - .1);
      v(C, 's2_01', 'main', '#f4ecd8', (c, d) => { c.save(); c.translate(180, 240); plein(c, '#f0c8a0'); c.beginPath(); c.ellipse(0, 20, 60, 70, 0, 0, 7); remplir(c); for (let i = 0; i < 5; i++) { c.save(); c.rotate(-.8 + i * .4); plein(c, '#f0c8a0'); c.beginPath(); c.roundRect(-12, -140, 24, 90, 12); remplir(c); c.restore(); } c.restore(); lbl(c, '× 5', 340, 230, 60, ROUGE); c.save(); c.translate(500, 230); for (let i = 0; i < 22; i++) { c.save(); c.rotate(i / 22 * 6.283); plein(c, '#ff8aa0'); c.beginPath(); c.ellipse(40, 0, 30, 8, 0, 0, 7); remplir(c); c.restore(); } c.restore(); }, 'g', 'PLUS SENSIBLE QUE TA MAIN');
      v(C, 's2_02', 'doigts', '#f4ecd8', (c, d) => { const n = Math.floor(d * 10); lbl(c, n + ' TAPS', 200, 200, 50, '#e05a8a'); c.save(); c.translate(470, 220); c.rotate(Math.sin(d * 3) * .2); plein(c, '#f0c8a0'); c.beginPath(); c.ellipse(0, 0, 50, 60, 0, 0, 7); remplir(c); c.restore(); lbl(c, Math.floor(d * 3) + ' CLAQUES', 470, 340, 30); }, 'g', 'PLUS VITE QUE TES DOIGTS');
      v(C, 's2_03', 'ralenti', '#2a2a2a', (c, d) => { plein(c, '#1a1a1a'); c.beginPath(); c.rect(0, 0, 640, 420); remplir(c); const k = clamp(d / 2.5); lbl(c, (k * .12).toFixed(3) + ' s', 470, 80, 40, '#3aff6a', '#1a1a1a'); condylure(c, 260, 350, .38, { t: d * .2, tapote: 1 }); if (k < .8) verTerre(c, 400, 340, .8, d); }, 'g', 'LE PLUS RAPIDE DU MONDE');
      C.tam(M('s2_03', 'appetit'), 'DÉJÀ FINI', W * .7, H * .3, F('s2_03') + .6, '#2a8a3a');
      v(C, 's2_04', 'bulles', '#3a7a9a', (c, d) => { eauV(c, 0, '#3a7a9a'); condylure(c, 260, 340, .4, { t: d, bulle: 1 }); for (let i = 0; i < 4; i++) { const q = (d * 1.2 + i / 4) % 1; c.strokeStyle = 'rgba(255,255,255,.9)'; c.lineWidth = 4; c.beginPath(); c.arc(400 + Math.sin(q * 6) * 10, 320 - q * 40, 10 + q * 14, 0, 7); c.stroke(); } lbl(c, 'SNIFF', 470, 120, 40, '#fff', '#2a5a7a'); }, 'g', 'IL RENIFLE SOUS L\'EAU');
    },
    fiche: { prenom: 'ÉTIENNE', pouvoir: 'TOUCHER ÉCLAIR', vals: [.1, .5, 1.1, 1.6, .5] },
  });
}

// ===================================================================== 1. COLETTE, la tortue caouanne
const DEC_PLAGE_NUIT = { ciel: ['#0e1a40', '#3a4a7a'], horizon: 600, etoiles: 120, lune: [600, 200], eau: [620, '#2a4a8a'], sol: ['#d8c8a0', '#a89870'], rochers: 2 };
function secColette() {
  return sectionAnimal({ sid: 's1', num: 1, prenom: 'Colette', espece: 'tortue caouanne  ·  tous les océans chauds  ·  sens magnétique', ancre: 'caouanne', decor: ['plagenuit', DEC_PLAGE_NUIT], X: 1150, Y: GSOL, S: 1.0, cote: 'g', ambiance: 'ocean',
    dessin: (c, x, y, s, o, t, T) => caouanne(c, x, y, s, { ...o, t, nage: 0, sable: 1, bebe: t < T.adulte ? 1 - clamp((t - T.tour) / 4) : 0 }),
    activite: (c, t, T, k) => activiteColette(c, t, k),
    monde: (c, t, T) => { if (t > T.lampadaires - .5 && t < T.eteins + 2) { const on = t < T.eteins; plein(c, '#3a3a4a'); c.beginPath(); c.rect(1780, 300, 24, 600); remplir(c); if (on) { const g = c.createRadialGradient(1790, 300, 10, 1790, 300, 400); g.addColorStop(0, 'rgba(255,230,140,.8)'); g.addColorStop(1, 'rgba(255,230,140,0)'); c.fillStyle = g; c.fillRect(1390, 0, 800, 800); } rond(c, 1792, 300, 26, on ? '#fff4a0' : '#555'); }
      if (t > T.sprint - .5 && t < T.sprint + 6) for (let i = 0; i < 6; i++) { const k = clamp((t - T.sprint - i * .3) / 5); caouanne(c, 500 + i * 120 - k * 200, GSOL + 40 - k * 200, .3, { t: t + i, nage: 0, bebe: 1, sable: 1 }); }
      if (t > T.crabes - .5 && t < T.crabes + 3) crabe(c, 600, GSOL + 30, .6, { t }); },
    jeu: [['s1_00', 'biscuit', 1.4, 'retrecit'], ['s1_01', 'eteins', 1.4, 'oui'], ['s1_03', 'tete', 1.6, 'fier'], ['s1_05', 'existe', 2, 'fier']],
    gags: (C, T) => {
      T.sprint = M('s1_00', 'sprint'); T.crabes = M('s1_00', 'crabes'); T.lampadaires = M('s1_01', 'lampadaires'); T.eteins = M('s1_01', 'eteins'); T.tour = M('s1_02', 'tour'); T.adulte = M('s1_05', 'adulte');
      v(C, 's1_00', 'biscuit', '#f4ecd8', (c, d) => { plein(c, '#e0b070'); c.beginPath(); c.roundRect(120, 160, 160, 120, 14); remplir(c); for (let i = 0; i < 6; i++) rond(c, 150 + (i % 3) * 50, 195 + Math.floor(i / 3) * 50, 6, '#b88040'); lbl(c, '=', 330, 220, 60); caouanne(c, 470, 260, .22, { t: d, bebe: 1, nage: 0 }); }, 'g', 'TAILLE D\'UN BISCUIT');
      v(C, 's1_01', 'horizon', '#0e1a40', (c, d) => { nuitV(c); c.fillStyle = '#2a4a8a'; c.fillRect(0, 200, 640, 80); rond(c, 160, 100, 40, '#fffbe8'); c.fillStyle = 'rgba(255,255,220,.3)'; c.fillRect(120, 200, 80, 80); c.fillStyle = '#d8c8a0'; c.fillRect(0, 280, 640, 140); caouanne(c, 340 - d * 40, 360, .15, { t: d, bebe: 1, nage: 0 }); fleche(c, 300, 330, 180, 250, 1, '#9fe0ff'); }, 'g', 'VERS LA LUMIÈRE DE LA MER');
      v(C, 's1_01', 'ville', '#0e1a40', (c, d) => { nuitV(c); c.fillStyle = '#d8c8a0'; c.fillRect(0, 280, 640, 140); plein(c, '#5a5a6a'); c.beginPath(); c.rect(480, 100, 140, 180); remplir(c); for (let i = 0; i < 6; i++) { c.fillStyle = '#ffe080'; c.fillRect(500 + (i % 2) * 60, 120 + Math.floor(i / 2) * 50, 30, 30); } caouanne(c, 300 + d * 40, 360, .15, { t: d, bebe: 1, nage: 0 }); X(c, 400, 200, 60, pop(d, 1)); }, 'g', 'OUPS : VERS LA VILLE');
      v(C, 's1_02', 'kilometres', '#2a4a8a', (c, d) => { planete(c, 320, 210, 170, d * .2); c.strokeStyle = '#ffd040'; c.lineWidth = 5; c.setLineDash([12, 10]); c.beginPath(); c.ellipse(320, 210, 200, 120, .3, 0, clamp(d / 3) * 6.283); c.stroke(); c.setLineDash([]); const a = clamp(d / 3) * 6.283; caouanne(c, 320 + Math.cos(a) * 200, 210 + Math.sin(a) * 120, .1, { t: d }); }, 'g', 'LE TOUR DE L\'OCÉAN');
      v(C, 's1_02', 'magnetique', '#0e1a40', (c, d) => { nuitV(c); planete(c, 320, 210, 100, d * .2); c.strokeStyle = 'rgba(160,220,255,.6)'; c.lineWidth = 3; for (let i = 1; i <= 4; i++) { c.beginPath(); c.ellipse(320 - 60 * i * .35, 210, 60 * i * .7, 120 + i * 30, 0, 0, 7); c.stroke(); c.beginPath(); c.ellipse(320 + 60 * i * .35, 210, 60 * i * .7, 120 + i * 30, 0, 0, 7); c.stroke(); } }, 'g', 'LE CHAMP MAGNÉTIQUE');
      v(C, 's1_03', 'signature', '#f4ecd8', (c, d) => { plein(c, '#fff'); c.beginPath(); c.rect(80, 60, 480, 300); remplir(c); for (let i = 0; i < 4; i++) { lbl(c, ['MAROC', 'BRÉSIL', 'FLORIDE', 'CAP-VERT'][i], 200, 110 + i * 64, 24); c.strokeStyle = ['#e05a3a', '#3a8ad0', '#2a8a3a', '#e0a020'][i]; c.lineWidth = 4; c.beginPath(); for (let x = 300; x < 520; x += 6) c.lineTo(x, 110 + i * 64 + Math.sin(x * (.03 + i * .02) + i) * 14); c.stroke(); } }, 'g', 'CHAQUE ENDROIT A SA SIGNATURE');
      v(C, 's1_03', 'boussole', '#0e1a40', (c, d) => { nuitV(c); caouanne(c, 320, 300, .4, { t: d, nage: 1 }); boussole(c, 420, 130, 60, Math.sin(d * 2) * .6); }, 'g', 'BOUSSOLE INTÉGRÉE');
      v(C, 's1_04', 'bobines', '#e8e8f0', (c, d) => { c.fillStyle = '#5ab0f0'; c.beginPath(); c.arc(320, 230, 130, 0, 7); c.fill(); c.strokeStyle = '#c87a2a'; c.lineWidth = 14; for (let i = 0; i < 3; i++) { c.beginPath(); c.ellipse(320, 230, 170 + i * 16, 50 + i * 6, 0, 0, 7); c.stroke(); } const a = [-.6, .8, 2.2][Math.floor(d / 1.2) % 3]; caouanne(c, 320, 240, .16, { t: d, bebe: 1 }); fleche(c, 320, 230, 320 + Math.cos(a) * 100, 230 + Math.sin(a) * 100, 1, ROUGE); lbl(c, ['« FLORIDE »', '« AÇORES »', '« MEXIQUE »'][Math.floor(d / 1.2) % 3], 320, 390, 30, '#6a3aa0'); }, 'g', 'L\'OCÉAN EN LABORATOIRE');
      v(C, 's1_05', 'pondre', '#0e1a40', (c, d) => { nuitV(c); c.fillStyle = '#d8c8a0'; c.fillRect(0, 280, 640, 140); caouanne(c, 320, 370, .45, { t: d, nage: 0, sable: 1 }); for (let i = 0; i < 6; i++) if (d > .5 + i * .3) rond(c, 180 + i * 16, 390, 8, '#fffaf0'); lbl(c, 'MAISON', 320, 80, 40, '#ffd040', '#0e1a40'); }, 'g', 'RETOUR À LA MAISON');
      C.mot(M('s1_05', 'sixieme'), 'LE SIXIÈME SENS EXISTE', 'et c\'est une tortue qui l\'a', '#9fe0ff', S_fin('s1') - .2);
      C.add((c, t) => confettis(c, t, M('s1_05', 'tortue', 2), S_fin('s1')));
    },
    fiche: { prenom: 'COLETTE', pouvoir: 'SENS MAGNÉTIQUE', vals: [.8, .5, .7, .5, 1.6] },
  });
}

// ===================================================================== CONCLUSION : la Ligue au complet + le récap de saison
function secConclusion() {
  // récapitulatif de la saison (sconclusion_02) : un portrait par animal cité
  const R = 'sconclusion_02', rec = [['tardigrade', (c, x, y) => tardigrade(c, x, y + 60, .5, { sourire: .9 })], ['meduse', (c, x, y) => meduse(c, x, y, .45, { t: 0 })], ['visages', (c, x, y) => pieuvre(c, x, y + 60, .35, {})], ['boxe', (c, x, y) => crevetteMante(c, x - 30, y + 60, .45, {})], ['artiste', (c, x, y) => poissonGlobe(c, x, y, .45, { sourire: 1 })], ['grenouille', (c, x, y) => grenouilleDoree(c, x - 20, y + 60, .5, {})], ['faucon', (c, x, y) => faucon(c, x, y + 100, .4, {})], ['oeufs', (c, x, y) => pieuvreFonds(c, x, y + 80, .35, {})]];
  return conclusionType({
    decor: ['ligue', { interieur: ['#1a1a4a', '#0e0e2a'], sol: ['#3a3a6a', '#1a1a3a'] }],
    fond: (c, t) => { plein(c, ROUGE); c.beginPath(); c.rect(0, 90, W, 130); remplir(c); titre(c, 'LIGUE DES SUPER-BÊTES', W / 2, 155, 70, { couleur: '#fff', contour: '#8a1010', ombre: false });
      const p = ['OUÏE', 'CHALEUR', 'PIEDS', 'OUÏE 3D', 'TOUCHER', '6e SENS'];
      for (let i = 0; i < 6; i++) { const x = W / 2 + (i - 2.5) * 300; c.save(); c.translate(x, 430); c.rotate(i % 2 ? .04 : -.04); plein(c, '#2a2a6a'); c.beginPath(); c.roundRect(-110, -120, 220, 200, 14); remplir(c); lbl(c, p[i], 0, -80, 28, '#9fe0ff', '#2a2a6a'); c.strokeStyle = '#3ad06a'; c.lineWidth = 6; c.save(); c.rotate(-.2); c.strokeRect(-90, -10, 180, 56); lbl(c, 'RECRUTÉ', 0, 18, 30, '#3ad06a', '#2a2a6a'); c.restore(); c.restore(); } },
    dessins: [(c, x, y, s, t, o) => teigne(c, x - 20, y - 60, .28 * s, { ...o, vol: 1 }), (c, x, y, s, t, o) => crotale(c, x - 20, y, .3 * s, o), (c, x, y, s, t, o) => elephant(c, x - 30, y, .17 * s, o), (c, x, y, s, t, o) => effraie(c, x, y, .32 * s, o), (c, x, y, s, t, o) => condylure(c, x - 20, y, .42 * s, o), (c, x, y, s, t, o) => caouanne(c, x - 10, y, .3 * s, { ...o, nage: 0, sable: 1 })],
    noms: ['Mélanie', 'Raymond', 'Éléonore', 'Hector', 'Étienne', 'Colette'], y: 900, pas: 300, echelles: [1.2, 1.2, 1.2, 1.2, 1.2, 1.2],
    commentaire: 'Le narrateur. Évidemment.', tampon: 'PAS UN ANIMAL. (MERCI QUAND MÊME)',
    gags: (C, T, S) => {
      const a = TL.R[R].t, b = F(R) + .2;
      C.cpt(M(R, 'huit') - .1, 0, 48, ' ANIMAUX', W * .5, 300, 150, 'en huit épisodes', M(R, 'tardigrade') - .1);
      C.add((c, t) => { if (t < a || t > b) return; const k = fen(t, M(R, 'tardigrade') - .3, b, .3); if (k <= 0) return; c.save(); c.globalAlpha = k; c.fillStyle = 'rgba(10,10,40,.85)'; c.fillRect(0, 0, W, H); titre(c, 'SAISON 1', W / 2, 140, 80, { couleur: JAUNE, contour: BRUN }); rec.forEach(([mot, f], i) => { const ti = M(R, mot); if (t < ti - .1) return; const x = 260 + (i % 4) * 470, y = 420 + Math.floor(i / 4) * 360, e = easeOut(clamp((t - ti + .1) / .4)); c.save(); c.translate(x, y); c.scale(e, e); c.translate(-x, -y); plein(c, '#2a2a6a'); c.beginPath(); c.roundRect(x - 200, y - 150, 400, 300, 20); remplir(c); c.save(); c.beginPath(); c.roundRect(x - 190, y - 140, 380, 280, 16); c.clip(); f(c, x, y + 20); c.restore(); c.restore(); }); c.restore(); });
      C.tam(M('sconclusion_04', 'saison'), 'SAISON 2 : CANDIDATURES OUVERTES', W * .5, H * .42, S.fin, '#6a3aa0', -.06, 50);
    },
  });
}

monter({ s0: secOuverture(), s6: secMelanie(), s5: secRaymond(), s4: secEleonore(), s3: secHector(), s2: secEtienne(), s1: secColette(), sconclusion: secConclusion() },
  { s6: ['N°6', 'MÉLANIE'], s5: ['N°5', 'RAYMOND'], s4: ['N°4', 'ÉLÉONORE'], s3: ['N°3', 'HECTOR'], s2: ['N°2', 'ÉTIENNE'], s1: ['N°1', 'COLETTE'], sconclusion: ['', 'LA LIGUE'] });
