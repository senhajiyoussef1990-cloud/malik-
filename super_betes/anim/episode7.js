// Épisode 7 « Les Parents » : le « Prix des Parents », avec carnet de notes sur 20. Chaque gag est calé sur un mot de la narration (saison.js).
const TRANSITION = { couleur: ['#3a9a5a', '#0e3a1e'], mot: 'BULLETIN', fin: 'LA REMISE DES PRIX', bandeau: 'PRIX DES PARENTS SUPER-BÊTES' };
function FICHE(c, x, y, s, f, tampon) { bulletin(c, x, y, s, f.prenom, f.methode, tampon ? f.note : null, .04); }
const horloge = (c, x, y, r, h, m) => { plein(c, '#fff'); c.beginPath(); c.arc(x, y, r, 0, 7); remplir(c); c.strokeStyle = BRUN; c.lineCap = 'round'; c.lineWidth = r * .1; const a = (h % 12 + m / 60) / 12 * 6.283 - 1.571, b = m / 60 * 6.283 - 1.571; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(a) * r * .5, y + Math.sin(a) * r * .5); c.stroke(); c.lineWidth = r * .06; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(b) * r * .8, y + Math.sin(b) * r * .8); c.stroke(); };
const glace = (c, y) => { c.fillStyle = '#e8f4ff'; c.fillRect(0, y, 640, 420 - y); c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.moveTo(0, y); c.lineTo(640, y); c.stroke(); };
const neigeV = (c, d, n = 40) => { c.fillStyle = 'rgba(255,255,255,.9)'; for (let i = 0; i < n; i++) { const x = (hash(i) * 640 - d * 300 + 9999) % 640, y = (hash(i + 3) * 420 + d * 120) % 420; c.beginPath(); c.arc(x, y, 3 + hash(i + 5) * 3, 0, 7); c.fill(); } };

// ===================================================================== OUVERTURE : la maman panda à 3 h 12, puis Odette
function secOuverture() {
  const S = TL.S.s0, C = Calques();
  const T = { maman: M('s0_00', 'maman'), trois: M('s0_00', 'reveillee'), quatre: M('s0_00', 'dormi'), cafe: M('s0_00', 'cafe'), respect: M('s0_00', 'respect'), odette: M('s0_01', 'odette'), oeufs: M('s0_01', 'oeufs'), manger: M('s0_01', 'manger'), ans: M('s0_01', 'quatre'), excuser: M('s0_02', 'excuser'), bienvenue: M('s0_02', 'bienvenue') };
  C.cpt(T.trois, 0, 3, ' RÉVEILS', W * .72, 260, 110, 'cette nuit', T.quatre - .1);
  C.cpt(T.quatre, 0, 4, ' H', W * .72, 260, 130, 'de sommeil', T.cafe - .1);
  C.tam(T.respect, 'RESPECT', W * .72, H * .3, T.odette - .5, '#2a8a3a');
  C.lst(M('s0_01', 'partir') - .1, [['PARTIR', M('s0_01', 'partir'), false], ['MANGER', T.manger, false]], 420, 200, 'LE PLANNING D\'ODETTE', T.ans - .1);
  C.cpt(T.ans, 0, 4, ' ANS ½', W * .5, 280, 160, 'à garder ses œufs', M('s0_02', 'parents') - .2);
  C.eti(T.excuser - .5, 'APPELLE TES PARENTS. MAINTENANT.', W * .5, 150, T.bienvenue - .2);
  C.add((c, t) => titreEpisode(c, t, T.bienvenue, S.fin, 7, 'LES PARENTS', '#9ae0a0'), true);
  son('couine', T.trois - .3, .4); son('couine', T.trois + .3, .4); son('ronfle', T.quatre, .4); son('whoosh', T.odette - .5, .5); son('abysses', T.odette, .3); son('fanfare', T.bienvenue, .45);
  return (c, t) => {
    if (t < T.odette - .5) {
      c.fillStyle = '#2a2a4a'; c.fillRect(0, 0, W, H); plein(c, '#3a3a5a'); c.beginPath(); c.rect(0, 800, W, 280); remplir(c);
      plein(c, '#0e1430'); c.beginPath(); c.roundRect(1300, 140, 300, 240, 10); remplir(c); rond(c, 1480, 220, 34, '#fffbe0');
      horloge(c, 400, 260, 90, 3, 12); lbl(c, '3 H 12', 400, 400, 44, '#fff', '#2a2a4a');
      plein(c, '#e8dcc8'); c.beginPath(); c.roundRect(1100, 700, 160, 120, 20); remplir(c); c.fillStyle = '#6a4a2a'; c.fillRect(1115, 710, 130, 30); // tasse froide
      bonhomme(c, 900, 930, 1.05, { animal: 'panda', haut: '#c8a0d0', bas: '#8a7a9a', yeux: 'fermes', sueur: 1, brasD: -.6, brasG: .4, bouche: t > T.cafe ? 'o' : 'triste' });
      c.save(); c.translate(780, 720); c.rotate(Math.sin(t * 8) * .1); plein(c, '#fff'); c.beginPath(); c.ellipse(0, 0, 70, 50, 0, 0, 7); remplir(c); rond(c, 30, -10, 36, '#fff'); rond(c, 18, -40, 12, '#222'); rond(c, 50, -40, 12, '#222'); c.restore();
      if (Math.sin(t * 6) > 0) lbl(c, 'OUIIIN', 700, 580, 50, '#9fd4ff', '#2a2a4a');
    } else {
      c.fillStyle = '#050a1a'; c.fillRect(0, 0, W, H); for (let i = 0; i < 80; i++) rond(c, (hash(i) * W + Math.sin(t + i) * 10), (hash(i + 3) * H + t * 20) % H, 2, 'rgba(255,255,255,.4)');
      const g = c.createRadialGradient(960, 640, 50, 960, 640, 700); g.addColorStop(0, 'rgba(120,180,255,.35)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
      plein(c, '#3a3a4a'); c.beginPath(); c.ellipse(960, 1000, 700, 260, 0, Math.PI, 0); remplir(c);
      pieuvreFonds(c, 960, 800, 1.1, { t, oeufs: 1, regard: [0, .2], ferme: clignement(t, 2) });
    }
    C.dessine(c, t);
    noir(c, 1 - t / .6);
  };
}

// ===================================================================== 6. BRIGITTE, le kiwi
const DEC_NZ = { ciel: ['#2a3a6a', '#7a8ac0'], horizon: 620, lune: [1600, 200], etoiles: 60, arbres: ['feuillu', 30, '#1a4a2a'], collines: ['#2a4a3a', 4], sol: ['#4a6a2a', '#2a3a1a'], herbes: ['#3a6a2a', '#5a8a3a'], teinte: 'rgba(30,40,90,.12)' };
function secBrigitte() {
  return sectionAnimal({ sid: 's6', num: 6, prenom: 'Brigitte', espece: 'kiwi  ·  Nouvelle-Zélande  ·  œuf XXL', ancre: 'kiwi', decor: ['nz', DEC_NZ], X: 1100, Y: GSOL, S: 1.2, cote: 'g', ambiance: 'grillons',
    dessin: (c, x, y, s, o, t, T) => kiwi(c, x, y, s, { ...o, t, renifle: Math.max(fen(t, T.renifle, T.renifle + 3, .3) * (Math.sin(t * 10) > 0 ? 1 : .5), o.act * etatBrigitte(t).renifle), gonfle: fen(t, T.pond - 2, T.papa, .5), oeuf: fen(t, T.oeuf, T.papa, .3) }),
    activite: (c, t, T, k) => activiteBrigitte(c, t, k),
    monde: (c, t, T) => { if (t > T.papa - .5) { const k = clamp((t - T.papa + .5) / 1.5); kiwi(c, lerp(2300, 1700, k), GSOL, 1.0, { t, papa: 1, oeuf: 1, regard: [-.5, .1], ferme: clignement(t, 9) }); } },
    jeu: [['s6_01', 'quel', 1.4, 'take'], ['s6_02', 'comprend', 1.6, 'triste'], ['s6_03', 'equitable', 1.6, 'fier'], ['s6_04', 'gouter', 1.6, 'rire']],
    gags: (C, T) => {
      T.renifle = M('s6_00', 'renifle'); T.pond = M('s6_01', 'pond'); T.oeuf = M('s6_01', 'oeuf'); T.papa = M('s6_03', 'papa');
      v(C, 's6_00', 'vole', '#7a8ac0', (c, d) => { kiwi(c, 300, 360, .5, { t: d }); X(c, 470, 160, 60, pop(d, .5)); lbl(c, 'VOL', 470, 260, 30, '#fff', '#2a3a6a'); }, 'g', 'UN OISEAU QUI NE VOLE PAS');
      v(C, 's6_00', 'aspirateur', '#e8e0d0', (c, d) => { vsol(c, 340, '#b89a7a'); kiwi(c, 200, 340, .4, { t: d, renifle: Math.sin(d * 10) > 0 ? 1 : 0 }); c.save(); c.translate(470, 330); plein(c, '#d03a3a'); c.beginPath(); c.roundRect(-60, -80, 120, 80, 20); remplir(c); c.strokeStyle = BRUN; c.lineWidth = 10; c.beginPath(); c.moveTo(-60, -40); c.quadraticCurveTo(-140, -40, -150, 0); c.stroke(); c.restore(); lbl(c, '=', 320, 230, 60); }, 'g', 'LE NEZ AU BOUT DU BEC');
      v(C, 's6_01', 'cinquieme', '#f4ecd8', (c, d) => { kiwi(c, 220, 370, .42, { t: d }); oeufKiwi(c, 450, 380, 1.1 + .1 * Math.sin(d * 3)); lbl(c, '1/5 DE SON POIDS', 320, 60, 36, ROUGE); }, 'g', 'L\'ŒUF');
      v(C, 's6_01', 'enfant', '#fff0f4', (c, d) => { bonhomme(c, 220, 400, .55, { animal: 'chat', haut: '#e080a0', bas: '#5a5a7a', yeux: 'ronds', sueur: 1 }); bonhomme(c, 420, 400, .4, { animal: 'chat', haut: '#5ab0f0', bas: '#3a3a5a', bouche: 'sourire' }); lbl(c, '4 ANS', 420, 140, 36, ROUGE); lbl(c, '?!', 220, 80, 50, ROUGE); }, 'g', 'À NOTRE ÉCHELLE');
      v(C, 's6_02', 'flaques', '#7a8ac0', (c, d) => { plein(c, '#5ab0f0'); c.beginPath(); c.ellipse(320, 360, 220, 40, 0, 0, 7); remplir(c); kiwi(c, 320, 370, .5, { t: d, gonfle: 1, ferme: .7, sourire: .8 }); for (let i = 0; i < 3; i++) { const q = (d * .8 + i / 3) % 1; c.strokeStyle = `rgba(255,255,255,${1 - q})`; c.lineWidth = 4; c.beginPath(); c.ellipse(320, 360, 220 + q * 60, 40 + q * 10, 0, 0, 7); c.stroke(); } emo(c, 'froid', 380, 230, 50, d); }, 'g', 'LE BAIN DE SIÈGE');
      v(C, 's6_03', 'couve', '#2a3a6a', (c, d) => { horloge(c, 160, 160, 70, d * 30, (d * 360) % 60); lbl(c, '≈ 80 JOURS', 160, 300, 30, '#fff', '#2a3a6a'); kiwi(c, 450, 380, .45, { papa: 1, oeuf: 1, t: d, ferme: .6 }); }, 'g', 'PAPA COUVE');
      C.tam(M('s6_03', 'equitable'), 'ÉQUITABLE', W * .7, H * .3, F('s6_03') + .6, '#2a8a3a');
      v(C, 's6_04', 'nourrit', '#f4ecd8', (c, d) => { kiwi(c, 380, 380, .35, { t: d }); c.save(); c.translate(200, 300); plein(c, '#fff'); c.beginPath(); c.roundRect(-30, -80, 60, 120, 14); remplir(c); c.fillStyle = '#f4f0d8'; c.fillRect(-26, -40, 52, 76); c.restore(); X(c, 200, 280, 70, pop(d, .6)); }, 'g', 'PAS DE BIBERON');
      v(C, 's6_04', 'reserves', '#f4ecd8', (c, d) => { c.save(); c.beginPath(); c.ellipse(320, 210, 140, 170, 0, 0, 7); c.fillStyle = '#fffaf0'; c.fill(); c.clip(); c.fillStyle = '#f0c040'; c.beginPath(); c.ellipse(320, 290 - clamp(d / 2) * 0, 140 * (1 - clamp(d / 2.5) * .7), 90 * (1 - clamp(d / 2.5) * .7), 0, 0, 7); c.fill(); c.restore(); c.strokeStyle = BRUN; c.lineWidth = 6; c.beginPath(); c.ellipse(320, 210, 140, 170, 0, 0, 7); c.stroke(); kiwi(c, 320, 260, .18, { t: d, ferme: .5 }); }, 'g', 'LE GOÛTER INTÉGRÉ');
    },
    fiche: { prenom: 'BRIGITTE', methode: 'ŒUF GÉANT, PUIS SALUT', note: '14/20' },
  });
}

// ===================================================================== 5. SABINE, la cécilie
const DEC_TERRIER = { interieur: ['#6a4a2a', '#4a2a14'], sol: ['#5a3a1e', '#3a2410'] };
function secSabine() {
  return sectionAnimal({ sid: 's5', num: 5, prenom: 'Sabine', espece: 'cécilie (Boulengerula taitana)  ·  Kenya, sous terre  ·  maman buffet', ancre: 'cecilie', decor: ['terrier', DEC_TERRIER], X: 1100, Y: GSOL, S: .85, cote: 'g', ambiance: 'terrier',
    dessin: (c, x, y, s, o, t, T) => cecilie(c, x, y, s, { ...o, t, peau: fen(t, T.peau, S_fin('s5'), .8), rampe: t * .5 }),
    activite: (c, t, T, k) => activiteSabine(c, t, k),
    monde: (c, t, T) => { for (let i = 0; i < 40; i++) { c.fillStyle = 'rgba(30,15,5,.25)'; c.beginPath(); c.ellipse(hash(i) * W, hash(i + 9) * 700, 10 + hash(i + 2) * 30, 6 + hash(i + 4) * 14, 0, 0, 7); c.fill(); } for (let i = 0; i < 4; i++) { c.strokeStyle = '#3a2a14'; c.lineWidth = 6; c.beginPath(); c.moveTo(200 + i * 400, 0); c.quadraticCurveTo(240 + i * 400, 200, 180 + i * 400, 360); c.stroke(); }
      if (t > T.bebes) for (let i = 0; i < 6; i++) { const a = t * 1.2 + i * 1.05; bebeCecilie(c, 1150 + Math.cos(a) * 260, GSOL - 30 + Math.sin(a) * 40, .55, t + i, fen(t, T.grattent, T.grattent + 8, .3)); } },
    jeu: [['s5_00', 'ver', 1.4, 'boude'], ['s5_00', 'tete', 1.6, 'penche'], ['s5_01', 'repas', 1.8, 'fier'], ['s5_03', 'maman', 1.6, 'triste'], ['s5_04', 'tout', 1.6, 'fier']],
    gags: (C, T) => {
      T.peau = M('s5_01', 'peau'); T.bebes = M('s5_02', 'bebes'); T.grattent = M('s5_02', 'grattent');
      C.lst(M('s5_00', 'pattes') - .1, [['PATTES', M('s5_00', 'pattes'), false], ['YEUX (OU PRESQUE)', M('s5_00', 'yeux'), false], ['VUE SUR JARDIN', M('s5_00', 'terre'), false]], W - 540, 170, 'LA FICHE DE SABINE', M('s5_00', 'dirait') - .1);
      v(C, 's5_00', 'amphibien', '#e8f4e0', (c, d) => { cecilie(c, 180, 330, .45, { t: d }); lbl(c, '≠', 320, 240, 60); c.strokeStyle = '#e09090'; c.lineWidth = 22; c.lineCap = 'round'; c.beginPath(); c.moveTo(400, 320); c.quadraticCurveTo(460, 280, 520, 320); c.stroke(); lbl(c, 'VER', 460, 380, 26); lbl(c, '= GRENOUILLE (COUSINE)', 320, 60, 28, '#2a8a3a'); }, 'g', 'PAS UN VER');
      v(C, 's5_01', 'epaisse', '#f4ecd8', (c, d) => { cecilie(c, 320, 340, .7, { t: d, peau: clamp(d / 2) }); lbl(c, 'MODE MAMAN : ON', 320, 60, 34, '#e0702a'); }, 'g', 'LA PEAU CHANGE');
      C.tam(M('s5_01', 'repas', 2), 'SABINE = LE REPAS', W * .7, H * .3, F('s5_01') + .6, ROUGE);
      v(C, 's5_02', 'dents', '#f4ecd8', (c, d) => { c.save(); c.translate(320, 210); c.scale(3, 3); bebeCecilie(c, 0, 0, 1, d, 1); c.restore(); for (let i = 0; i < 4; i++) { plein(c, '#fff'); c.beginPath(); c.moveTo(380 + i * 14, 205); c.lineTo(386 + i * 14, 222); c.lineTo(392 + i * 14, 205); c.fill(); } lbl(c, 'DENTS-RÂPES', 320, 360, 30, ROUGE); }, 'g', 'DES PETITES DENTS SPÉCIALES');
      v(C, 's5_02', 'repousse', '#f4ecd8', (c, d) => { const j = Math.floor(d / .7) % 2; lbl(c, j ? 'REPOUSSE' : 'MIAM', 320, 60, 40, j ? '#2a8a3a' : ROUGE); cecilie(c, 320, 340, .6, { t: d, peau: j ? 1 : .3 }); }, 'g', 'LE BUFFET À VOLONTÉ');
      v(C, 's5_02', 'table', '#fff', (c, d) => { plein(c, '#fff'); c.beginPath(); c.roundRect(60, 80, 520, 260, 14); remplir(c); lbl(c, 'DERMATOPHAGIE', 320, 160, 46, '#6a3aa0'); lbl(c, '(n.f.) : manger la peau', 320, 230, 26); lbl(c, '(pas à table)', 320, 300, 26, ROUGE); }, 'g', 'LE MOT DU JOUR');
      v(C, 's5_03', 'maigrit', '#f4ecd8', (c, d) => { cecilie(c, 200, 330, .5 - clamp(d / 3) * .12, { t: d, peau: .6 }); for (let i = 0; i < 3; i++) bebeCecilie(c, 420 + i * 60, 330, .3 + clamp(d / 3) * .25, d + i, 1); fleche(c, 160, 120, 160, 200, 1, ROUGE); fleche(c, 480, 200, 480, 120, 1, '#2a8a3a'); }, 'g', 'MAMAN ↓   BÉBÉS ↑');
      v(C, 's5_03', 'soir', '#fff8e8', (c, d) => { plein(c, '#fff'); c.beginPath(); c.roundRect(40, 60, 260, 100, 20); remplir(c); lbl(c, 'ON MANGE QUOI ?', 170, 110, 26); plein(c, '#fff'); c.beginPath(); c.roundRect(340, 60, 260, 100, 20); remplir(c); lbl(c, 'OÙ EST MAMAN ?', 470, 110, 26); lbl(c, '=', 320, 110, 40, ROUGE); for (let i = 0; i < 3; i++) bebeCecilie(c, 220 + i * 100, 300, .5, d + i, 1); }, 'g', 'LA MÊME QUESTION');
      v(C, 's5_04', 'lait', '#f4ecd8', (c, d) => { cecilie(c, 220, 330, .45, { t: d }); c.save(); c.translate(460, 300); plein(c, '#fff'); c.beginPath(); c.roundRect(-50, -120, 100, 160, 12); remplir(c); c.fillStyle = '#5ab0f0'; c.fillRect(-50, -120, 100, 40); lbl(c, 'LAIT', 0, -100, 20, '#fff', '#5ab0f0'); lbl(c, 'DE', 0, -40, 22); lbl(c, 'CÉCILIE', 0, -10, 18); c.restore(); }, 'g', 'UNE COUSINE FAIT DU LAIT');
    },
    fiche: { prenom: 'SABINE', methode: 'BUFFET DE PEAU À VOLONTÉ', note: '17/20' },
  });
}

// ===================================================================== 4. PASCALE, le pipa
const DEC_MARE = { mer: ['#6a7a3a', '#2a3a1a'], horizon: 520, sol: ['#5a4a2a', '#3a2a14'], rochers: 2, teinte: 'rgba(90,110,40,.2)' };
function secPascale() {
  return sectionAnimal({ sid: 's4', num: 4, prenom: 'Pascale', espece: 'pipa (crapaud du Suriname)  ·  Amazonie  ·  dos-crèche', ancre: 'pipa', decor: ['mare', DEC_MARE], X: 1050, Y: GSOL - 40, S: 1.3, cote: 'g', ambiance: 'mangrove',
    dessin: (c, x, y, s, o, t, T) => { const sal = fen(t, T.salto, T.salto + 3, .2); const P7 = etatPascale(t); c.save(); c.translate(x + (P7.nage + P7.dx) * o.act, y - Math.sin((t - T.salto) * 2) * 160 * sal); c.rotate(sal * (t - T.salto) * 3); pipa(c, 0, 0, s, { ...o, t, bosses: fen(t, T.gonfle, S_fin('s4'), .8) * (1 - fen(t, T.sortent, S_fin('s4'), .5) * .5), sortie: fen(t, T.sortent, T.sortent + 6, .3) }); c.restore(); },
    activite: (c, t, T, k) => activitePascale(c, t, k),
    jeu: [['s4_00', 'plat', 1.4, 'retrecit'], ['s4_00', 'continuer', 1.6, 'fier'], ['s4_02', 'eclater', 1.6, 'tremble'], ['s4_04', 'amazonie', 1.8, 'fier']],
    gags: (C, T) => {
      T.salto = M('s4_01', 'saltos'); T.gonfle = M('s4_02', 'gonfle'); T.sortent = M('s4_03', 'sortent');
      v(C, 's4_00', 'rouleau', '#f4ecd8', (c, d) => { const k = clamp(d / 1.5); plein(c, '#8a7a4a'); c.beginPath(); c.ellipse(320, 330, 160, lerp(70, 14, k), 0, 0, 7); remplir(c); c.save(); c.translate(lerp(100, 540, k), 330 - lerp(70, 14, k) - 40); plein(c, '#d8b080'); c.beginPath(); c.roundRect(-40, -40, 80, 80, 40); remplir(c); c.fillRect(-140, -10, 100, 20); c.fillRect(40, -10, 100, 20); c.restore(); }, 'g', 'APLATIE AU ROULEAU');
      v(C, 's4_01', 'salto', '#6a7a3a', (c, d) => { eauV(c, 0, '#6a7a3a'); for (let i = 0; i < 2; i++) { c.save(); c.translate(260 + i * 120, 210); c.rotate(d * 3 + i * Math.PI); pipa(c, 0, 60, .25, { t: d }); c.restore(); } for (let i = 0; i < 6; i++) { const q = (d * .7 + i / 6) % 1; rond(c, 200 + i * 50, 120 + q * 220, 8, '#f8f0c0'); } }, 'g', 'BALLET AQUATIQUE');
      v(C, 's4_02', 'bulle', '#f4f0e0', (c, d) => { plein(c, '#e0e8f0'); c.beginPath(); c.rect(80, 80, 480, 260); remplir(c); for (let i = 0; i < 8; i++) for (let j = 0; j < 4; j++) { c.fillStyle = 'rgba(255,255,255,.9)'; c.strokeStyle = 'rgba(120,140,170,.7)'; c.lineWidth = 3; c.beginPath(); c.arc(120 + i * 58, 120 + j * 60, 22, 0, 7); c.fill(); c.stroke(); } lbl(c, 'NE PAS ÉCLATER', 320, 380, 32, ROUGE); }, 'g', 'LE DOS-PAPIER BULLE');
      v(C, 's4_03', 'tetard', '#f4ecd8', (c, d) => { c.save(); c.translate(180, 220); plein(c, '#3a3a2a'); c.beginPath(); c.ellipse(0, 0, 40, 30, 0, 0, 7); remplir(c); c.strokeStyle = '#3a3a2a'; c.lineWidth = 12; c.beginPath(); c.moveTo(-30, 0); c.quadraticCurveTo(-80, Math.sin(d * 8) * 20, -110, 0); c.stroke(); c.restore(); X(c, 160, 220, 80, pop(d, .4)); pipa(c, 470, 260, .2, { t: d }); OK(c, 470, 320, 30, pop(d, .9)); }, 'g', 'DIRECTEMENT EN CRAPAUDS');
      C.tam(M('s4_03', 'dos', 2), 'SORTIE PAR LE DOS', W * .7, H * .3, F('s4_03') + .6, '#6a3aa0');
      v(C, 's4_04', 'bouchons', '#f4ecd8', (c, d) => { pipa(c, 320, 360, .55, { t: d, bosses: 1, sortie: clamp(d / 2) }); for (let i = 0; i < 6; i++) { const k = pop(d, .2 + i * .25); if (k > 0 && k < 1) lbl(c, 'POP', 160 + i * 60, 120 - k * 40, 26, '#e0702a'); } }, 'g', 'POP ! POP ! POP !');
      v(C, 's4_04', 'degoutantes', '#f4ecd8', (c, d) => { for (let i = 0; i < 3; i++) bonhomme(c, 140 + i * 180, 400, .42, { animal: ['lapin', 'souris', 'chat'][i], haut: ['#e080a0', '#5ab0f0', '#8ac04a'][i], bas: '#3a3a4a', yeux: 'ronds', bouche: 'grand', sueur: 1 }); lbl(c, 'BEURK', 320, 60, 50, '#6a8a1a'); }, 'g', null);
      v(C, 's4_04', 'creche', '#6a7a3a', (c, d) => { eauV(c, 0, '#6a7a3a'); pipa(c, 320, 330, .5, { t: d, bosses: 1 }); for (let i = 0; i < 2; i++) { const a = d + i * 3; poisson(c, 320 + Math.cos(a) * 240, 120 + i * 60, .4, { t: d, couleur: '#8a6a4a' }); } lbl(c, 'CRÈCHE PRIVÉE', 320, 380, 30, '#fff', '#2a3a1a'); }, 'g', 'LA CRÈCHE LA PLUS SÛRE');
    },
    fiche: { prenom: 'PASCALE', methode: 'BÉBÉS DANS LE DOS', note: '16/20' },
  });
}

// ===================================================================== 3. MARCEL, le manchot empereur
const DEC_ANTARCTIQUE = { ciel: ['#8ab0d8', '#e8f0f8'], horizon: 640, collines: ['#d8e8f4', 5], sol: ['#f4f8ff', '#c8d8e8'], neige: 1, flocons: 1 };
function secMarcel() {
  return sectionAnimal({ sid: 's3', num: 3, prenom: 'Marcel', espece: 'manchot empereur  ·  Antarctique  ·  papa couveuse', ancre: 'manchot', decor: ['antarctique', DEC_ANTARCTIQUE], X: 1150, Y: GSOL, S: .95, cote: 'g', ambiance: 'hiver',
    dessin: (c, x, y, s, o, t, T) => { const da = o.act * Math.sin(t * 3.2) * .07; c.save(); c.translate(x + o.act * Math.sin(t * 1.6) * 40, y); c.rotate(da); manchot(c, 0, 0, s, { ...o, t, oeuf: fen(t, T.oeuf, T.poussin, .4), poussin: fen(t, T.poussin, S_fin('s3') + 1, .4), maigre: clamp((t - T.oeuf) / (T.revient - T.oeuf)) * (1 - fen(t, T.mange, T.mange + 9, 1)), givre: fen(t, T.froid, T.revient, 1) }); c.restore(); },
    activite: (c, t, T, k) => activiteMarcel(c, t, k),
    monde: (c, t, T) => { if (t > T.part - 1 && t < T.part + 3) { const k = clamp((t - T.part) / 2.5); manchot(c, 1500 + k * 700, GSOL, .85, { t, valise: 1, regard: [.6, 0] }); } if (t > T.revient - 1) { const k = clamp((t - T.revient + 1) / 2); manchot(c, lerp(2200, 1500, k), GSOL, .85, { t, valise: 1, regard: [-.6, 0] }); }
      if (t > T.boule - .5 && t < T.boule + 9) for (let i = 0; i < 12; i++) { const a = (t - T.boule) * .3 + i / 12 * 6.283; manchot(c, 600 + Math.cos(a) * 200, GSOL - 30 + Math.sin(a) * 40, .45, { t: t + i, givre: Math.sin(a) < 0 ? 1 : 0 }); } },
    jeu: [['s3_00', 'demande', 1.6, 'boude'], ['s3_02', 'rien', 1.6, 'triste'], ['s3_03', 'attente', 1.6, 'fier'], ['s3_05', 'pieds', 2, 'fier']],
    gags: (C, T) => {
      T.oeuf = M('s3_01', 'roule'); T.part = M('s3_01', 'part'); T.froid = M('s3_02', 'temperatures'); T.boule = M('s3_03', 'boule'); T.poussin = M('s3_04', 'poussin'); T.revient = M('s3_05', 'revient'); T.mange = M('s3_05', 'manger');
      v(C, 's3_00', 'metre', '#e8f0f8', (c, d) => { manchot(c, 260, 390, .55, { t: d }); c.strokeStyle = ROUGE; c.lineWidth = 5; c.beginPath(); c.moveTo(440, 390); c.lineTo(440, 80); c.stroke(); lbl(c, '1,10 M', 520, 230, 34, ROUGE); }, 'g', 'LE PLUS GRAND DES MANCHOTS');
      v(C, 's3_00', 'hiver', '#8ab0d8', (c, d) => { glace(c, 320); neigeV(c, d, 60); c.save(); c.translate(320, 200); plein(c, '#fff'); c.beginPath(); c.roundRect(-180, -90, 360, 180, 14); remplir(c); lbl(c, 'NAISSANCE PRÉVUE :', 0, -40, 24); lbl(c, 'HIVER POLAIRE', 0, 10, 36, '#1a5aa0'); lbl(c, '(choix personnel)', 0, 55, 20); c.restore(); }, 'g', 'PERSONNE NE LUI A DEMANDÉ');
      v(C, 's3_01', 'delicatement', '#e8f0f8', (c, d) => { glace(c, 330); c.save(); c.translate(320, 300); c.scale(1.6, 1.6); plein(c, '#3a3a3a'); c.beginPath(); c.ellipse(-30, 18, 40, 12, 0, 0, 7); c.ellipse(40, 18, 40, 12, 0, 0, 7); remplir(c); const k = clamp(d / 1.5); oeuf(c, lerp(-120, 0, k), 10, .4, '#f8f4e8', 'rgba(0,0,0,0)'); c.restore(); lbl(c, 'NE PAS POSER SUR LA GLACE', 320, 70, 28, ROUGE); }, 'g', 'LA PASSE DE L\'ŒUF');
      C.cpt(M('s3_02', 'moins') - .1, 0, -40, ' °C', W * .3, 300, 150, 'et des vents terribles', M('s3_02', 'pendant', 2) - .2);
      v(C, 's3_02', 'mange', '#e8f0f8', (c, d) => { plein(c, '#fff'); c.beginPath(); c.ellipse(320, 230, 160, 40, 0, 0, 7); remplir(c); lbl(c, 'ASSIETTE VIDE', 320, 330, 30, '#888'); const n = Math.min(120, Math.floor(d * 40)); lbl(c, 'JEÛNE : ' + n + ' JOURS', 320, 80, 34, ROUGE); }, 'g', 'IL NE MANGE RIEN');
      v(C, 's3_03', 'centre', '#8ab0d8', (c, d) => { glace(c, 330); neigeV(c, d, 50); for (let i = 0; i < 9; i++) { const a = d * .6 + i / 9 * 6.283; manchot(c, 320 + Math.cos(a) * 160, 330 + Math.sin(a) * 30, .2, { t: d + i, givre: Math.sin(a) < 0 ? 1 : 0 }); } manchot(c, 320, 330, .2, { t: d }); }, 'g', 'LA TORTUE TOURNANTE');
      C.tam(M('s3_03', 'tour'), 'CHACUN SON TOUR', W * .7, H * .3, F('s3_03') + .6, '#1a5aa0');
      v(C, 's3_04', 'lait', '#e8f0f8', (c, d) => { manchot(c, 320, 390, .55, { t: d, poussin: 1, maigre: .7 }); lbl(c, 'LAIT DE GORGE', 320, 60, 34, '#5ab0f0'); emo(c, 'coeurs', 380, 220, 50, d); }, 'g', 'APRÈS 3 MOIS SANS MANGER');
      v(C, 's3_05', 'voix', '#8ab0d8', (c, d) => { glace(c, 330); for (let i = 0; i < 18; i++) manchot(c, 40 + (i % 9) * 72, 300 + Math.floor(i / 9) * 50, .14, { t: d + i }); c.strokeStyle = ROUGE; c.lineWidth = 6; c.beginPath(); c.arc(40 + 5 * 72, 270, 46 + Math.sin(d * 6) * 6, 0, 7); c.stroke(); emo(c, 'notes', 300, 140, 50, d); }, 'g', 'RETROUVÉ À LA VOIX');
      v(C, 's3_05', 'poids', '#e8f0f8', (c, d) => { manchot(c, 200, 380, .5, { t: d, maigre: 1 }); plein(c, '#fff'); c.beginPath(); c.roundRect(380, 140, 200, 200, 14); remplir(c); lbl(c, '−40 %', 480, 220, 50, ROUGE); lbl(c, 'DE SON POIDS', 480, 280, 22); }, 'g', 'ENFIN, IL VA MANGER');
    },
    fiche: { prenom: 'MARCEL', methode: 'COUVEUSE SUR PATTES', note: '19/20' },
  });
}

// ===================================================================== 2. HIPPOLYTE, l'hippocampe
const DEC_HERBIER = { mer: ['#3ab0b0', '#0a4a5a'], horizon: 520, sol: ['#e8d8a8', '#c0b080'], rochers: 2, teinte: 'rgba(30,140,150,.18)' };
function secHippolyte() {
  return sectionAnimal({ sid: 's2', num: 2, prenom: 'Hippolyte', espece: 'hippocampe  ·  herbiers marins  ·  papa enceint', ancre: 'hippo', decor: ['herbier', DEC_HERBIER], X: 1150, Y: GSOL - 20, S: 1.0, cote: 'g', ambiance: 'sousmarin',
    dessin: (c, x, y, s, o, t, T) => hippocampe(c, x, y, s, { ...o, t, ventre: fen(t, T.poche, T.accouche + 4, .8), contraction: fen(t, T.accouche, T.accouche + 4, .2) * (.5 + .5 * Math.sin(t * 5)), couleur: t > T.danse && t < T.danse + 4 ? lerpCouleur('#f0b830', '#f06a8a', .5 + .5 * Math.sin(t * 2)) : '#f0b830' }),
    activiteFond: (c, t, T, k) => activiteHippolyteFond(c, t, k),
    activite: (c, t, T, k) => activiteHippolyte(c, t, k),
    monde: (c, t, T) => { for (let i = 0; i < 10; i++) { c.strokeStyle = '#3a8a4a'; c.lineWidth = 14; c.lineCap = 'round'; c.beginPath(); c.moveTo(500 + i * 140, GSOL + 40); c.quadraticCurveTo(530 + i * 140 + Math.sin(t + i) * 30, GSOL - 200, 500 + i * 140 + Math.sin(t * 1.2 + i) * 40, GSOL - 420); c.stroke(); }
      if (t > T.danse - .5 && t < T.poche + 3) hippocampe(c, 1500, GSOL - 20, .95, { t, couleur: '#f08aa0', regard: [-.5, 0] });
      if (t > T.accouche + .8) for (let i = 0; i < 40; i++) { const q = clamp((t - T.accouche - .8 - i * .05) / 5); if (q > 0) bebeHippo(c, 1200 + Math.cos(i * 2.4) * q * 600, GSOL - 300 - q * 400 * hash(i), .8, Math.sin(t * 3 + i) * .3); } },
    jeu: [['s2_00', 'lent', 2, 'dort'], ['s2_02', 'rire', 1.6, 'fier'], ['s2_05', 'cafes', 1.6, 'clin']],
    gags: (C, T) => {
      T.danse = M('s2_01', 'dansent'); T.poche = M('s2_02', 'poche'); T.accouche = M('s2_04', 'accouche');
      v(C, 's2_00', 'cheval', '#e0f4f4', (c, d) => { hippocampe(c, 160, 380, .35, { t: d }); lbl(c, '=', 300, 220, 50); c.save(); c.translate(420, 220); plein(c, '#a0602a'); c.beginPath(); c.ellipse(0, 0, 60, 90, .3, 0, 7); remplir(c); c.restore(); lbl(c, '+', 500, 220, 50); c.strokeStyle = '#7a5a3a'; c.lineWidth = 14; c.beginPath(); c.arc(580, 260, 30, 0, 5); c.stroke(); lbl(c, 'CHEVAL', 420, 340, 22); lbl(c, 'SINGE', 580, 340, 22); }, 'g', 'TÊTE DE CHEVAL, QUEUE DE SINGE');
      v(C, 's2_00', 'courant', '#3ab0b0', (c, d) => { eauV(c, 0, '#3ab0b0'); c.strokeStyle = '#3a8a4a'; c.lineWidth = 14; c.beginPath(); c.moveTo(320, 420); c.quadraticCurveTo(340 + Math.sin(d * 3) * 40, 200, 300, 60); c.stroke(); hippocampe(c, 300 + Math.sin(d * 3) * 30, 300, .4, { t: d, sourire: -.3 }); for (let i = 0; i < 5; i++) { const q = (d + i / 5) % 1; c.strokeStyle = 'rgba(255,255,255,.6)'; c.lineWidth = 4; c.beginPath(); c.moveTo(q * 640, 80 + i * 60); c.lineTo(q * 640 + 60, 80 + i * 60); c.stroke(); } }, 'g', 'IL S\'ACCROCHE');
      v(C, 's2_01', 'salon', '#fff0f8', (c, d) => { for (let i = 0; i < 8; i++) etoile(c, 320 + Math.cos(d + i) * 260, 200 + Math.sin(d + i) * 150, 12, '#ffd0e0'); c.save(); c.translate(320, 230); c.rotate(Math.sin(d * 2) * .2); hippocampe(c, -70, 150, .35, { t: d, couleur: lerpCouleur('#f0b830', '#f06a8a', .5 + .5 * Math.sin(d * 2)) }); c.scale(-1, 1); hippocampe(c, -70, 150, .35, { t: d, couleur: '#f08aa0' }); c.restore(); emo(c, 'notes', 330, 160, 50, d); }, 'g', 'LA DANSE DU MATIN');
      v(C, 's2_02', 'ventre', '#e0f4f4', (c, d) => { hippocampe(c, 320, 400, .62, { t: d, ventre: clamp(d / 1.5) }); for (let i = 0; i < 6; i++) { const k = clamp((d - i * .15) / .8); if (k < 1) rond(c, lerp(560, 340, k), lerp(120, 250, k), 8, '#f8e080'); } }, 'g', 'LIVRAISON DANS LA POCHE');
      C.tam(M('s2_02', 'enceint'), 'PAPA ENCEINT', W * .7, H * .3, F('s2_02') + .6, '#e05a8a');
      v(C, 's2_03', 'oxygene', '#e0f4f4', (c, d) => { c.save(); c.beginPath(); c.ellipse(320, 210, 200, 150, 0, 0, 7); c.fillStyle = '#f8e0a0'; c.fill(); c.strokeStyle = BRUN; c.lineWidth = 6; c.stroke(); c.clip(); for (let i = 0; i < 12; i++) bebeHippo(c, 200 + (i % 4) * 80, 130 + Math.floor(i / 4) * 70, .6, Math.sin(d * 2 + i) * .3); for (let i = 0; i < 8; i++) { const q = (d * .5 + i / 8) % 1; rond(c, 160 + i * 40, 360 - q * 300, 6, 'rgba(255,255,255,.8)'); } c.restore(); }, 'g', 'LA POCHE : TOUT COMPRIS');
      v(C, 's2_03', 'bonjour', '#e0f4f4', (c, d) => { hippocampe(c, 220, 400, .45, { t: d, ventre: 1 }); hippocampe(c, 460 + Math.sin(d) * 10, 400, .4, { t: d, couleur: '#f08aa0', regard: [-.5, 0] }); lbl(c, 'COUCOU !', 460, 80, 36, '#e05a8a'); }, 'g', 'MAMAN PASSE DIRE BONJOUR');
      C.cpt(M('s2_04', 'plus') - .1, 0, 1000, ' BÉBÉS', W * .3, 300, 150, 'gros comme un grain de riz', F('s2_04') + .4);
      v(C, 's2_05', 'conge', '#fff', (c, d) => { plein(c, '#fff'); c.beginPath(); c.rect(120, 60, 400, 300); remplir(c); lbl(c, 'DEMANDE DE CONGÉ', 320, 100, 30); lbl(c, 'PATERNITÉ', 320, 140, 26); hippocampe(c, 320, 330, .25, { t: d, ventre: 1 }); X(c, 320, 120, 90, pop(d, 1)); }, 'g', 'JAMAIS DEMANDÉ');
      v(C, 's2_05', 'cafes', '#f4ead8', (c, d) => { for (let i = 0; i < 5; i++) { const k = pop(d, i * .3); if (k > 0) { c.save(); c.translate(100 + i * 110, 300); c.scale(k, k); plein(c, '#fff'); c.beginPath(); c.roundRect(-36, -50, 72, 70, 10); remplir(c); c.fillStyle = '#6a4a2a'; c.fillRect(-30, -44, 60, 14); c.restore(); } } lbl(c, 'GROSSESSE N°5', 320, 80, 36, '#e05a8a'); }, 'g', 'IL ENCHAÎNE');
    },
    fiche: { prenom: 'HIPPOLYTE', methode: 'PAPA ENCEINT', note: '19/20' },
  });
}

// ===================================================================== 1. ODETTE, la pieuvre des grands fonds
const DEC_ABYSSES = { mer: ['#0a1a3a', '#02060e'], horizon: 520, sol: ['#3a3a4a', '#1a1a24'], rochers: 4, neigeMarine: 1, teinte: 'rgba(10,20,60,.25)' };
function secOdette() {
  return sectionAnimal({ sid: 's1', num: 1, prenom: 'Odette', espece: 'pieuvre des grands fonds (Graneledone)  ·  Californie, −1 400 m  ·  53 mois', ancre: 'odette', decor: ['abysses', DEC_ABYSSES], X: 1150, Y: GSOL - 20, S: 1.05, cote: 'g', ambiance: 'abysses',
    dessin: (c, x, y, s, o, t, T) => { if (t > T.vide) return; pieuvreFonds(c, x, y, s, { ...o, t, pale: clamp((t - TL.S.s1.debut) / (T.vide - TL.S.s1.debut)), oeufs: 1 }); },
    activite: (c, t, T, k) => { if (t < T.vide) activiteOdette(c, t, k); },
    monde: (c, t, T) => { plein(c, '#3a3a4a'); c.beginPath(); c.ellipse(1150, GSOL + 60, 420, 140, 0, Math.PI, 0); remplir(c);
      if (t > T.vide) for (let i = 0; i < 14; i++) { c.fillStyle = 'rgba(240,240,255,.5)'; c.strokeStyle = BRUN; c.lineWidth = 3; c.beginPath(); c.ellipse(1000 + (i % 7) * 50, GSOL - 60 + Math.floor(i / 7) * 30, 16, 22, 0, 0, 7); c.fill(); c.stroke(); }
      if (t > T.robot - 1 && t < T.robot + 12) { const k = clamp((t - T.robot + 1) / 2); robotSousMarin(c, lerp(-300, 450, k), 380 + Math.sin(t) * 20, .9, t, 1); }
      if (t > T.crabe - .5 && t < T.crabe + 5) { const k = clamp((t - T.crabe + .5) / 4); c.save(); c.translate(lerp(1700, 1450, Math.sin(k * Math.PI)), GSOL - 20); plein(c, '#e05a3a'); c.beginPath(); c.ellipse(0, -30, 60, 36, 0, 0, 7); remplir(c); for (const sx of [-1, 1]) { c.strokeStyle = BRUN; c.lineWidth = 8; c.beginPath(); c.moveTo(sx * 40, -10); c.lineTo(sx * 70, 20); c.stroke(); } rond(c, -20, -70, 8, '#1a1a1a'); rond(c, 20, -70, 8, '#1a1a1a'); c.restore(); } },
    jeu: [['s1_00', 'sonner', 1.6, 'dort'], ['s1_03', 'bougeait', 2, 'dort'], ['s1_04', 'faire', 1.6, 'fier']],
    gags: (C, T) => {
      T.robot = M('s1_01', 'robot'); T.crabe = M('s1_03', 'crabe'); T.vide = M('s1_05', 'coquilles') - .2;
      v(C, 's1_00', 'profondeur', '#0a1a3a', (c, d) => { const g = c.createLinearGradient(0, 0, 0, 420); g.addColorStop(0, '#5ab0f0'); g.addColorStop(1, '#02060e'); c.fillStyle = g; c.fillRect(0, 0, 640, 420); const k = clamp(d / 2); lbl(c, '−' + Math.round(k * 1400) + ' M', 470, 80 + k * 260, 40, '#fff', '#0a1a3a'); lbl(c, '3 °C', 160, 360, 40, '#9fd4ff', '#02060e'); c.strokeStyle = 'rgba(255,255,255,.5)'; c.lineWidth = 3; c.setLineDash([10, 10]); c.beginPath(); c.moveTo(380, 0); c.lineTo(380, 80 + k * 260); c.stroke(); c.setLineDash([]); }, 'g', 'DANS LE NOIR, À 3 °C');
      v(C, 's1_01', 'cicatrices', '#0a1a3a', (c, d) => { c.save(); c.translate(320, 210); plein(c, '#c8a0d8'); c.beginPath(); c.roundRect(-240, -40, 480, 80, 40); remplir(c); for (let i = 0; i < 6; i++) rond(c, -200 + i * 80, 30, 14, '#f0e0f0'); c.strokeStyle = '#7a4a8a'; c.lineWidth = 6; c.beginPath(); c.moveTo(-40, -30); c.lineTo(10, 10); c.moveTo(60, -30); c.lineTo(100, 0); c.stroke(); c.restore(); lbl(c, 'SIGNE PARTICULIER', 320, 80, 30, '#fff', '#0a1a3a'); }, 'g', 'RECONNUE À SES CICATRICES');
      C.cpt(M('s1_02', '18') - .1, 0, 18, ' VISITES', W * .3, 300, 150, 'en plus de quatre ans', M('s1_02', 'chaque') - .1);
      v(C, 's1_02', 'nettoyait', '#0a1a3a', (c, d) => { for (let i = 0; i < 14; i++) { c.fillStyle = 'rgba(240,240,255,.8)'; c.strokeStyle = BRUN; c.lineWidth = 3; c.beginPath(); c.ellipse(160 + (i % 7) * 50, 260 + Math.floor(i / 7) * 40, 16, 22, 0, 0, 7); c.fill(); c.stroke(); } c.save(); c.translate(320 + Math.sin(d * 4) * 140, 230); c.strokeStyle = '#c8a0d8'; c.lineWidth = 18; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, -200); c.quadraticCurveTo(20, -60, 0, 0); c.stroke(); c.restore(); emo(c, 'etoiles', 320, 200, 40, d); }, 'g', 'MÉNAGE QUOTIDIEN');
      v(C, 's1_02', 'manger', '#0a1a3a', (c, d) => { plein(c, '#fff'); c.beginPath(); c.rect(120, 60, 400, 300); remplir(c); lbl(c, 'REPAS OBSERVÉS', 320, 110, 30); lbl(c, '0', 320, 230, 120, ROUGE); }, 'g', 'PAS UNE SEULE FOIS');
      v(C, 's1_03', 'buffet', '#0a1a3a', (c, d) => { pieuvreFonds(c, 220, 380, .32, { t: d, oeufs: 1, ferme: .6 }); c.save(); c.translate(470, 330); plein(c, '#e05a3a'); c.beginPath(); c.ellipse(0, 0, 60, 36, 0, 0, 7); remplir(c); c.restore(); lbl(c, 'BUFFET OFFERT', 470, 230, 28, '#fff', '#0a1a3a'); X(c, 470, 330, 60, pop(d, 1.2)); }, 'g', 'NON MERCI');
      C.cpt(M('s1_03', 'cinquante') - .1, 0, 53, ' MOIS', W * .3, 300, 160, 'RECORD ABSOLU', M('s1_03', 'quatre') + 1.5);
      v(C, 's1_04', 'froid', '#0a1a3a', (c, d) => { horloge(c, 320, 200, 120, d * .5, (d * 6) % 60); lbl(c, 'TEMPS DES ABYSSES', 320, 370, 30, '#9fd4ff', '#0a1a3a'); }, 'g', 'AU FROID, TOUT RALENTIT');
      v(C, 's1_04', 'adultes', '#0a1a3a', (c, d) => { for (let i = 0; i < 3; i++) { c.save(); c.translate(160 + i * 160, 300); c.scale(.3, .3); pieuvreFonds(c, 0, 0, 1, { t: d + i, oeufs: 0, sourire: .8 }); c.restore(); } lbl(c, 'PRÊTS À L\'EMPLOI', 320, 80, 34, '#9ae0a0', '#0a1a3a'); }, 'g', 'DÉJÀ AUTONOMES');
      C.mot(M('s1_05', 'parent'), 'PARENT DE L\'ANNÉE', 'et de la décennie', '#c8a0ff', S_fin('s1') - .2);
    },
    fiche: { prenom: 'ODETTE', methode: '53 MOIS SANS MANGER', note: '20/20' },
  });
}

// ===================================================================== CONCLUSION : la remise des prix
function secConclusion() {
  return conclusionType({
    decor: ['prix', { interieur: ['#5a2a4a', '#3a1a2a'], sol: ['#8a3a3a', '#5a1a1a'] }],
    fond: (c, t) => { plein(c, '#3a9a5a'); c.beginPath(); c.rect(0, 90, W, 130); remplir(c); titre(c, 'PRIX DES PARENTS SUPER-BÊTES', W / 2, 155, 64, { couleur: '#fff', contour: '#0e3a1e', ombre: false });
      const n = ['14', '17', '16', '19', '19', '20'];
      for (let i = 0; i < 6; i++) { const x = W / 2 + (i - 2.5) * 300; c.save(); c.translate(x, 420); c.rotate(i % 2 ? .04 : -.04); plein(c, '#fbf6e8'); c.beginPath(); c.rect(-100, -120, 200, 200); remplir(c); c.fillStyle = '#5aa05a'; c.fillRect(-100, -120, 200, 40); lbl(c, 'NOTE', 0, -100, 22, '#fff', '#5aa05a'); lbl(c, n[i] + '/20', 0, -10, 54, ROUGE, '#fbf6e8'); c.restore(); }
      for (let i = 0; i < 10; i++) { c.fillStyle = 'rgba(255,240,180,.08)'; c.beginPath(); c.moveTo(200 + i * 180, 0); c.lineTo(260 + i * 180, 0); c.lineTo(340 + i * 170, H); c.lineTo(260 + i * 170, H); c.fill(); } },
    dessins: [(c, x, y, s, t, o) => kiwi(c, x - 30, y, .34 * s, o), (c, x, y, s, t, o) => cecilie(c, x - 10, y, .24 * s, o), (c, x, y, s, t, o) => pipa(c, x - 20, y, .28 * s, o), (c, x, y, s, t, o) => manchot(c, x, y, .32 * s, { ...o, poussin: 1 }), (c, x, y, s, t, o) => hippocampe(c, x, y, .36 * s, { ...o, ventre: 1 }), (c, x, y, s, t, o) => pieuvreFonds(c, x, y, .34 * s, o)],
    noms: ['Brigitte', 'Sabine', 'Pascale', 'Marcel', 'Hippolyte', 'Odette'], y: 900, pas: 300, echelles: [1.2, 1.2, 1.2, 1.2, 1.2, 1.2],
    commentaire: 'Brigitte. Au moins elle ne m\'aurait pas mangé.', tampon: 'ARGUMENT RECEVABLE',
    gags: (C, T, S) => { C.tam(M('sconclusion_03', 'super', 2), 'FINAL DE SAISON : LES SUPER-SENS', W * .5, H * .42, S.fin, '#1a6ab0', -.06, 56); },
  });
}

monter({ s0: secOuverture(), s6: secBrigitte(), s5: secSabine(), s4: secPascale(), s3: secMarcel(), s2: secHippolyte(), s1: secOdette(), sconclusion: secConclusion() },
  { s6: ['N°6', 'BRIGITTE'], s5: ['N°5', 'SABINE'], s4: ['N°4', 'PASCALE'], s3: ['N°3', 'MARCEL'], s2: ['N°2', 'HIPPOLYTE'], s1: ['N°1', 'ODETTE'], sconclusion: ['', 'LA REMISE DES PRIX'] });
