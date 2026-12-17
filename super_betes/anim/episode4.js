// Épisode 4 « Les Bâtisseurs » : agence « Super-Bêtes Immobilier ». Chaque gag est calé sur un mot de la narration (saison.js).
const TRANSITION = { couleur: ['#2a7a5a', '#0e3a2a'], mot: 'ANNONCE', fin: 'LA VITRINE', bandeau: 'SUPER-BÊTES IMMOBILIER' };
// petite annonce d'agence : portrait, prénom, type de bien, étiquette énergie, tampon
function FICHE(c, x, y, s, f, tampon) {
  c.save(); c.translate(x, y); c.rotate(.04); c.scale(s, s);
  c.fillStyle = 'rgba(0,0,0,.3)'; c.fillRect(-150, -190, 320, 430);
  c.fillStyle = '#fbf8f0'; c.strokeStyle = BRUN; c.lineWidth = 6; c.beginPath(); c.roundRect(-160, -200, 320, 430, 14); c.fill(); c.stroke();
  c.fillStyle = '#2a7a5a'; c.beginPath(); c.roundRect(-160, -200, 320, 58, [14, 14, 0, 0]); c.fill(); titre(c, 'À VENDRE', 0, -171, 30, { couleur: '#fff', contour: '#14402e', ombre: false });
  c.save(); c.beginPath(); c.roundRect(-130, -128, 260, 170, 10); c.fillStyle = '#e4f0e8'; c.fill(); c.clip(); f.portrait(c); c.restore();
  titre(c, f.prenom, 0, 82, 46, { couleur: BRUN, contour: '#fbf8f0', ombre: false });
  titre(c, f.bien, 0, 128, f.bien.length > 20 ? 20 : 24, { couleur: '#2a7a5a', contour: '#fbf8f0', ombre: false, poids: 800 });
  const cols = ['#2aa84a', '#7ac04a', '#d8d020', '#f0a020', '#e0602a']; cols.forEach((col, i) => { c.fillStyle = col; c.fillRect(-120 + i * 48, 160, 44, 30); }); c.strokeStyle = BRUN; c.lineWidth = 4; c.strokeRect(-122, 156, 48, 38); titre(c, 'A', -98, 175, 22, { couleur: '#fff', contour: '#1a5a2a', ombre: false });
  if (tampon) { c.save(); c.translate(10, -30); c.rotate(-.22); c.strokeStyle = ROUGE; c.lineWidth = 9; c.strokeRect(-140, -40, 280, 80); titre(c, f.tampon, 0, 0, f.tampon.length > 8 ? 34 : 48, { couleur: ROUGE, contour: '#fbf8f0', ombre: false }); c.restore(); }
  c.restore();
}

// ===================================================================== OUVERTURE : le studio, puis Hervé et sa rosace
function secOuverture() {
  const S = TL.S.s0, C = Calques();
  const T = { studio: M('s0_00', 'studio'), carres: M('s0_00', 'carres'), etage: M('s0_00', 'etage'), lit: M('s0_00', 'lit'), affaire: M('s0_00', 'affaire'), herve: M('s0_01', 'herve'), nageoires: M('s0_01', 'nageoires'), semaine: M('s0_01', 'semaine'), construisent: M('s0_02', 'construisent'), permis: M('s0_02', 'permis'), bienvenue: M('s0_02', 'bienvenue') };
  C.add((c, t) => { const k = fen(t, T.carres - .2, T.herve - .4, .3); if (k <= 0) return; c.save(); c.globalAlpha = k; c.translate(W - 380, 300); c.rotate(.05); plein(c, '#fff'); c.beginPath(); c.roundRect(-250, -130, 500, 260, 16); remplir(c); lbl(c, 'STUDIO DE CHARME', 0, -80, 36, '#2a7a5a'); lbl(c, '9 m²', -120, -10, 54, BRUN); if (t > T.etage) lbl(c, '6e SANS ASC.', 110, -10, 30, BRUN); if (t > T.lit) lbl(c, '900 € / MOIS', 0, 70, 52, ROUGE); c.restore(); });
  C.tam(T.affaire, 'UNE AFFAIRE', W * .72, H * .62, T.herve - .5, ROUGE, -.12, 90);
  C.cpt(T.semaine - .9, 0, 2, ' MÈTRES', W * .5, 220, 120, 'dessinés avec des nageoires', F('s0_01') + .3);
  C.tam(T.permis, 'SANS PERMIS', W * .72, H * .3, T.bienvenue - .2, '#2a7a5a');
  C.add((c, t) => titreEpisode(c, t, T.bienvenue, S.fin, 4, 'LES BÂTISSEURS', '#7ae0a0'), true);
  ambiance('foule', S.debut, T.herve - .5, .05); son('ding', T.affaire, .45); son('whoosh', T.herve - .5, .5); son('scintille', T.semaine, .4); son('fanfare', T.bienvenue, .45);
  const studio = (c, t) => {
    c.fillStyle = '#f2dcc0'; c.fillRect(0, 0, W, H); c.fillStyle = '#d8b890'; c.beginPath(); c.moveTo(0, 0); c.lineTo(W, 0); c.lineTo(W, 260); c.lineTo(0, 420); c.fill(); // toit mansardé
    plein(c, '#bfe4ff'); c.beginPath(); c.roundRect(860, 120, 200, 150, 8); remplir(c);
    plein(c, '#a07a5a'); c.beginPath(); c.rect(0, 880, W, 200); remplir(c);
    // cuisine + lit dans la cuisine + douche dans le placard
    plein(c, '#e8e8ec'); c.beginPath(); c.rect(1150, 620, 420, 260); remplir(c); for (const xx of [1220, 1320]) rond(c, xx, 640, 30, '#333');
    plein(c, '#5a8ad0'); c.beginPath(); c.roundRect(1180, 700, 380, 110, 20); remplir(c); plein(c, '#fff'); c.beginPath(); c.roundRect(1190, 690, 90, 50, 14); remplir(c);
    plein(c, '#c89a6a'); c.beginPath(); c.rect(1620, 420, 220, 460); remplir(c); c.fillStyle = '#9fd4f4'; c.fillRect(1640, 440, 180, 420); for (let i = 0; i < 12; i++) rond(c, 1660 + (i % 4) * 46, 470 + Math.floor(i / 4) * 30 + (t * 120 % 30), 4, '#fff');
    bonhomme(c, 600, 900, .95, { animal: 'lapin', haut: '#2a3a5a', bas: '#2a3a5a', brasD: -1.2 - Math.sin(t * 3) * .2, bouche: 'sourire' });
    bonhomme(c, 330, 900, .8, { animal: 'chat', haut: '#c04a7a', bas: '#3a3a5a', brasG: .2, yeux: t > T.lit ? 'ronds' : 'ouverts', bouche: t > T.lit ? 'o' : 'sourire' });
    bonhomme(c, 180, 900, .75, { animal: 'renard', haut: '#4a8a5a', bas: '#3a3a5a', couleur: 1, yeux: t > T.carres ? 'ronds' : 'ouverts', sueur: t > T.etage ? 1 : 0 });
  };
  const fond = (c, t, d) => { c.fillStyle = '#e8dcb8'; c.fillRect(0, 0, W, H); const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, 'rgba(40,120,180,.55)'); g.addColorStop(1, 'rgba(40,120,180,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
    rosace(c, W / 2, 700, 720, clamp((t - T.herve + .5) / (T.semaine - T.herve + .5)), .42);
    const k = clamp((t - T.herve) / (T.semaine - T.herve)), a = k * 18, rr = 700 * (.4 + .6 * ((a * 7) % 1));
    poissonGlobe(c, W / 2 + Math.cos(a) * rr * .9, 720 + Math.sin(a) * rr * .35, .55, { t, nage: 1, regard: [.5, .2] }); };
  return (c, t) => {
    if (t < T.herve - .5) studio(c, t); else fond(c, t);
    if (t < T.herve - .5) figurants(c, t, FIGURANTS.s0); C.dessine(c, t);
    noir(c, 1 - t / .6);
  };
}

// ===================================================================== 6. DIDIER, le castor
const DEC_RIVIERE = { ciel: ['#8fcdf2', '#e4f4ff'], horizon: 600, collines: ['#6a9a7a', 5], arbres: ['sapin', 34, '#2a6a3a'], sol: ['#7ab04a', '#4a7a2a'], herbes: ['#5a9a3a', '#7ac04a'], eau: [700, '#4a9ad0'] };
function secDidier() {
  return sectionAnimal({ sid: 's6', num: 6, prenom: 'Didier', espece: 'castor du Canada  ·  Amérique du Nord  ·  barrage avec vue sur lac', ancre: 'castor', decor: ['riviere', DEC_RIVIERE], X: 1220, Y: GSOL, S: 1.15, cote: 'g', ambiance: 'lac',
    dessin: (c, x, y, s, o, t, T) => castor(c, x, y, s, { ...o, t, casque: fen(t, T.metier, TL.S.s6.fin, .4), ronge: t > T.orange && t < T.orange + 3 || o.act > .4 ? 1 : 0 }),
    activite: (c, t, T, k) => { const S6 = TL.S.s6, e = clamp((t - S6.debut - 6) / (S6.fin - S6.debut - 6)); if (t > S6.debut + 5) souche(c, 1220 + 420 * 1.15, GSOL + 10, 1.2, e); if (k > .05) copeaux(c, 1220 + 330 * 1.15, GSOL - 200 * 1.15, t, k); },
    monde: (c, t, T) => { barrage(c, 420, GSOL - 20, 700, 220, .3 + .7 * clamp((t - TL.S.s6.debut) / 60)); },
    jeu: [['s6_00', 'orange', 1.4, 'fier'], ['s6_00', 'hygiene', 1.3, 'boude'], ['s6_02', 'fuites', 1.4, 'boude'], ['s6_03', 'ouvre', 1.5, 'rire'], ['s6_04', 'loin', 1.2, 'take'], ['s6_05', 'genie', 1.2, 'triste'], ['s6_05', 'paix', 1.5, 'dort']],
    gags: (C, T) => {
      T.orange = M('s6_00', 'orange'); T.metier = M('s6_01', 'metier');
      v(C, 's6_00', 'raquette', '#eaf6ff', (c, d) => { vsol(c, 340, '#9ad06a'); c.save(); c.translate(220, 230); c.rotate(-.3); trace(c, ell(0, 0, 90, 120), '#f4e8c0', 8); c.strokeStyle = 'rgba(90,60,30,.5)'; c.lineWidth = 3; for (let i = -80; i < 90; i += 20) { c.beginPath(); c.moveTo(i, -110); c.lineTo(i, 110); c.stroke(); c.beginPath(); c.moveTo(-90, i); c.lineTo(90, i); c.stroke(); } plein(c, '#8a5a32'); c.beginPath(); c.roundRect(-12, 118, 24, 120, 8); remplir(c); c.restore(); lbl(c, '=', 330, 220, 70); c.save(); c.translate(470, 240); c.rotate(-.3 + Math.sin(d * 3) * .05); trace(c, ell(0, 0, 70, 120), '#4a3a38'); c.restore(); }, 'g', 'UNE QUEUE-RAQUETTE');
      v(C, 's6_00', 'hygiene', '#fff4e0', (c, d) => { c.save(); c.translate(320, 200); plein(c, '#f08a1a'); c.beginPath(); c.roundRect(-90, -120, 80, 220, 14); c.roundRect(10, -120, 80, 220, 14); remplir(c); c.restore(); c.save(); c.translate(320 + Math.sin(d * 10) * 60, 120); c.rotate(.3); plein(c, '#3ac0e0'); c.beginPath(); c.roundRect(-120, -14, 200, 28, 10); remplir(c); c.fillStyle = '#fff'; c.fillRect(40, -40, 50, 26); c.restore(); X(c, 320, 210, 140, pop(d, .6)); }, 'g', 'PAS UN PROBLÈME DE BROSSE');
      C.eti(M('s6_00', 'fer'), 'DU FER DANS LES DENTS', W * .5, 150, F('s6_00') + .5);
      v(C, 's6_01', 'coupe', '#d8f0ff', (c, d) => { vsol(c, 330, '#7ab04a'); const k = clamp((d - .6) / .8); c.save(); c.translate(380, 330); c.rotate(-k * 1.45); plein(c, '#8a5a32'); c.beginPath(); c.rect(-20, -260, 40, 260); remplir(c); c.fillStyle = '#3a8a4a'; c.beginPath(); c.arc(0, -280, 80, 0, 7); c.fill(); c.restore(); castor(c, 200, 340, .42, { ronge: 1, t: d }); for (let i = 0; i < 6; i++) rond(c, 340 + Math.sin(d * 9 + i) * 40, 320 - ((d * 120 + i * 30) % 90), 5, '#d8b080'); }, 'g', 'TRONÇONNEUSE : LES DENTS');
      C.lst(M('s6_01', 'plan') - .1, [['PLAN', M('s6_01', 'plan'), false], ['DEVIS', M('s6_01', 'devis'), false], ['ASSURANCE', M('s6_01', 'assurance'), false]], W - 500, 170, 'LE CHANTIER DE DIDIER', M('s6_01', 'jamais') - .1);
      C.tam(M('s6_01', 'jamais'), 'TRAVAUX EN COURS', W * .7, H * .3, F('s6_01') + .6, '#e0a020');
      v(C, 's6_02', 'moteur', '#eef6ff', (c, d) => { plein(c, '#b8c0c8'); c.beginPath(); c.roundRect(120, 80, 220, 50, 14); c.roundRect(300, 80, 40, 140, 10); remplir(c); for (let i = 0; i < 4; i++) { const q = (d * 1.5 + i / 4) % 1; c.fillStyle = '#5ab0f0'; c.beginPath(); c.ellipse(320, 230 + q * 170, 12, 18, 0, 0, 7); c.fill(); } castor(c, 520, 390, .32, { t: d, regard: [-.4, -.2], sourire: -.4 }); emo(c, '!', 470, 250, 60, d); }, 'g', 'PLIC… PLOC…');
      v(C, 's6_02', 'cache', '#dff0d0', (c, d) => { vsol(c, 320, '#7ab04a'); c.save(); c.translate(320, 300); plein(c, '#2a2a2a'); c.beginPath(); c.roundRect(-60, -130, 120, 130, 12); remplir(c); rond(c, 0, -80, 34, '#555'); rond(c, 0, -80, 14, '#111'); c.restore(); const k = clamp((d - 1.2) / 1.4); for (let i = 0; i < 16 * k; i++) { c.save(); c.translate(260 + (i % 5) * 30, 300 - Math.floor(i / 5) * 40); c.rotate((i % 3 - 1) * .6); c.strokeStyle = BRUN; c.lineWidth = 14; c.beginPath(); c.moveTo(-60, 0); c.lineTo(60, 0); c.stroke(); c.strokeStyle = '#9a6a40'; c.lineWidth = 8; c.stroke(); c.restore(); } if (k < .9) for (let i = 0; i < 3; i++) emo(c, 'notes', 330, 170, 40, d + i); }, 'g', 'GLOU GLOU (ENREGISTRÉ)');
      C.tam(M('s6_02', 'enceinte'), 'ENCEINTE BOUCHÉE', W * .7, H * .3, F('s6_02') + .6, '#5a5ad0');
      v(C, 's6_03', 'lac', '#bfe4ff', (c, d) => { ciel(c); const k = clamp(d / 2); c.fillStyle = '#4a9ad0'; c.fillRect(0, 340 - k * 140, 400, 420); barrage(c, 450, 380, 220, 260, 1); c.fillStyle = '#4a9ad0'; c.fillRect(560, 360, 80, 60); }, 'g', 'UN BARRAGE = UN LAC');
      v(C, 's6_03', 'hutte', '#bfe4ff', (c, d) => { ciel(c); eauV(c, 260); hutte(c, 320, 300, .9 + .05 * Math.sin(d * 2)); const k = pop(d, .3); if (k > 0) { c.save(); c.globalAlpha = k; c.fillStyle = 'rgba(20,60,120,.6)'; c.fillRect(0, 260, 640, 160); c.strokeStyle = '#fff'; c.lineWidth = 6; c.setLineDash([12, 10]); c.beginPath(); c.moveTo(560, 390); c.quadraticCurveTo(420, 400, 360, 300); c.stroke(); c.setLineDash([]); castor(c, 560, 400, .2, { t: d }); c.restore(); } }, 'g', "L'ENTRÉE EST SOUS L'EAU");
      v(C, 's6_03', 'loups', '#c8dcee', (c, d) => { ciel(c, '#9ab0d0', '#d0dcee'); eauV(c, 300, '#4a7ab0'); hutte(c, 420, 320, .8); bonhomme(c, 160, 330, .5, { animal: 'chien', haut: '#7a7a8a', bas: '#4a4a5a', brasD: -1.6 + Math.abs(Math.sin(d * 8)) * .5, bouche: 'grand' }); if (Math.sin(d * 8) > .6) lbl(c, 'TOC TOC', 220, 80, 40, ROUGE); lbl(c, 'ABSENT', 450, 150, 34, '#2a7a5a'); }, 'g', 'PERSONNE N\'OUVRE');
      C.cpt(M('s6_04', 'familles') - .1, 0, 850, ' M', W * .5, 300, 150, 'de barrage', M('s6_04', 'decouvert') - .1);
      v(C, 's6_04', 'decouvert', '#0e1a3a', (c, d) => { for (let i = 0; i < 40; i++) rond(c, hash(i) * 640, hash(i + 50) * 420, 2, '#fff'); planete(c, 320, 520, 300, d * .1); c.save(); c.translate(120 + d * 60, 110); plein(c, '#c8ccd4'); c.beginPath(); c.rect(-30, -20, 60, 40); remplir(c); c.fillStyle = '#2a5aa0'; c.fillRect(-110, -14, 70, 28); c.fillRect(40, -14, 70, 28); c.restore(); c.strokeStyle = ROUGE; c.lineWidth = 6; c.beginPath(); c.arc(330, 280, 40 + Math.sin(d * 6) * 6, 0, 7); c.stroke(); }, 'g', 'REPÉRÉ PAR SATELLITE');
      C.tam(M('s6_04', 'fallu'), 'VU DE L\'ESPACE', W * .7, H * .3, F('s6_04') + .6, '#1a5aa0');
      v(C, 's6_05', 'genie', '#fff4d8', (c, d) => { ampoule(c, 320, 180, 1.3, false); lbl(c, '?', 440, 120, 80, '#9fe0ff'); }, 'g', 'PAS UN GÉNIE');
      v(C, 's6_05', 'especes', '#bfe4ff', (c, d) => { ciel(c); eauV(c, 260, '#4a9ad0'); const pops2 = [(x, y) => poisson(c, x, y, .3, { t: d }), (x, y) => tortue(c, x, y, .5, d), (x, y) => oiseau(c, x, y - 100, .8, d + 1), (x, y) => escargot(c, x, y, .6, d)];
        pops2.forEach((f, i) => { const k = pop(d, .2 + i * .35); if (k > 0) { c.save(); const x = 90 + i * 115, y = 300; c.translate(x, y); c.scale(k, k); c.translate(-x, -y); f(x, y); c.restore(); } }); }, 'g', 'DES CENTAINES DE VOISINS');
      C.eti(M('s6_05', 'village'), 'IL A CONSTRUIT UN VILLAGE', W * .5, 150, F('s6_05') + .3);
    },
    fiche: { prenom: 'DIDIER', bien: 'BARRAGE AVEC VUE SUR LAC', tampon: 'VENDU', portrait: (c) => { c.fillStyle = '#9fd4f4'; c.fillRect(-130, -128, 260, 170); castor(c, -20, 40, .42, { sourire: 1, casque: 1, regard: [-.1, .2] }); } },
  });
}

// ===================================================================== 5. MONIQUE, le tisserin républicain
const DEC_KALAHARI = { ciel: ['#f4c070', '#ffe8b8'], horizon: 640, soleil: [1500, 300, 'rgba(255,230,150,.9)'], arbres: ['acacia', 8, '#6a8a3a'], sol: ['#e0b070', '#b87a40'], herbes: ['#c8a050', '#a8803a'], rochers: 4 };
function secMonique() {
  return sectionAnimal({ sid: 's5', num: 5, prenom: 'Monique', espece: 'tisserin républicain  ·  désert du Kalahari  ·  immeuble collectif', ancre: 'tisserin', decor: ['kalahari', DEC_KALAHARI], X: 1430, Y: 560, S: 1.0, cote: 'g', ambiance: 'savane',
    dessin: (c, x, y, s, o, t, T) => tisserin(c, x, y, s, { ...o, t, couverture: fen(t, T.climat, T.climat + 4, .3), brindille: t < T.climat - 1 || o.act > .4 ? 1 : 0, vol: o.act * pulse(t, 4.2, .05, .35) }),
    activite: (c, t, T, k) => { if (k > .05) for (let i = 0; i < 3; i++) { const [m, p] = cycle(t, 2.4, i * .8); c.save(); c.globalAlpha = k * (1 - p); c.translate(1430 + 120 + p * 40, 560 - 160 + p * 380); c.rotate(p * 6 + i); c.strokeStyle = '#d8c070'; c.lineWidth = 5; c.lineCap = 'round'; c.beginPath(); c.moveTo(-26, 0); c.lineTo(26, 4); c.stroke(); c.restore(); } },
    monde: (c, t, T) => { // acacia et grand nid colonial
      c.strokeStyle = BRUN; c.lineWidth = 60; c.lineCap = 'round'; c.beginPath(); c.moveTo(1150, GSOL + 40); c.quadraticCurveTo(1130, 600, 1200, 420); c.stroke(); c.strokeStyle = '#6a4a2a'; c.lineWidth = 44; c.stroke();
      c.strokeStyle = BRUN; c.lineWidth = 26; c.beginPath(); c.moveTo(1200, 430); c.quadraticCurveTo(1300, 360, 1560, 380); c.moveTo(1190, 440); c.quadraticCurveTo(1000, 380, 820, 400); c.stroke(); c.strokeStyle = '#6a4a2a'; c.lineWidth = 14; c.stroke();
      c.fillStyle = '#6a8a3a'; c.beginPath(); c.ellipse(1190, 340, 520, 90, 0, 0, 7); c.fill();
      nidColonial(c, 1150, 560, 620, 220, .7 + .3 * clamp((t - TL.S.s5.debut) / 20), 12);
      // perchoir de Monique
      c.strokeStyle = '#6a4a2a'; c.lineWidth = 12; c.beginPath(); c.moveTo(1380, 562); c.lineTo(1560, 556); c.stroke();
      if (t > T.faucon - .5 && t < F('s5_03') + 1) { const k = clamp((t - T.faucon + .5) / 1.2); faucon(c, lerp(1900, 1250, k), 600 + (1 - k) * -200, .38, { t, regard: [-.4, .1] }); }
      for (let i = 0; i < 5; i++) { const q = (t * .15 + i / 5) % 1; tisserin(c, 900 + i * 110 + Math.sin(t + i) * 20, 610 + Math.sin(q * 6.28) * 30, .35, { vol: 1, t: t + i }); }
    },
    jeu: [['s5_00', 'rien', 1.4, 'triste'], ['s5_00', 'jamais', 1.6, 'danse'], ['s5_01', 'longues', 1.6, 'dort'], ['s5_03', 'bizarre', 1.2, 'take'], ['s5_03', 'dire', 1.5, 'non'], ['s5_04', 'ans', 1.4, 'fier']],
    gags: (C, T) => {
      T.climat = M('s5_02', 'climatisation'); T.faucon = M('s5_03', 'fauconnet');
      C.cpt(M('s5_00', 'petit') - .1, 0, 15, ' CM', W * .3, 300, 130, 'tout mouillé', M('s5_00', 'seul') - .1);
      v(C, 's5_00', 'seule', '#ffe8b8', (c, d) => { for (let i = 0; i < 18; i++) { const k = pop(d, .1 + i * .06); if (k > 0) tisserin(c, 80 + (i % 6) * 96, 160 + Math.floor(i / 6) * 110, .3 * k, { t: d + i }); } }, 'g', 'TOUJOURS EN BANDE');
      v(C, 's5_01', 'immeuble', '#ffe8b8', (c, d) => { c.strokeStyle = '#6a4a2a'; c.lineWidth = 16; c.beginPath(); c.moveTo(0, 80); c.lineTo(640, 70); c.stroke(); nidColonial(c, 320, 290, 520, 200, pop(d, 0, 1.2), 9); for (let i = 0; i < 9; i++) if (d > 1.2 + i * .1) { const px = 320 + (-.4 + .8 * (i + .5) / 9) * 520; c.save(); c.translate(px, 330); c.fillStyle = '#fff'; c.strokeStyle = BRUN; c.lineWidth = 3; c.beginPath(); c.roundRect(-20, 0, 40, 26, 4); c.fill(); c.stroke(); lbl(c, String(i + 1), 0, 13, 18); c.restore(); } }, 'g', 'DES DIZAINES D\'APPARTEMENTS');
      v(C, 's5_01', 'reunions', '#f4ead8', (c, d) => { plein(c, '#c89a6a'); c.beginPath(); c.roundRect(120, 240, 400, 40, 10); remplir(c); for (let i = 0; i < 5; i++) { tisserin(c, 150 + i * 85, 240, .32, { t: d + i, ferme: i === 2 ? 1 : 0, sourire: i % 2 ? -.4 : .3 }); } lbl(c, 'ORDRE DU JOUR : POINT 47', 320, 60, 30, ROUGE); emo(c, 'zzz', 330, 150, 50, d); }, 'g', 'ASSEMBLÉE GÉNÉRALE');
      v(C, 's5_02', 'brulant', '#ffd890', (c, d) => { const jour = Math.sin(d * 1.6) > 0; ciel(c, jour ? '#ffb040' : '#1a2a5a', jour ? '#ffe8a0' : '#3a4a7a'); if (jour) soleil(c, 160, 120, 60, d, true); else { rond(c, 160, 120, 50, '#fffbe0'); for (let i = 0; i < 20; i++) rond(c, hash(i) * 640, hash(i + 1) * 200, 2, '#fff'); } thermometre(c, 480, 340, .9, jour ? .95 : .1, jour ? ROUGE : '#5ab0f0'); lbl(c, jour ? 'JOUR : BRÛLANT' : 'NUIT : GLACIALE', 320, 380, 34, jour ? ROUGE : '#1a5aa0'); }, 'g', null);
      v(C, 's5_02', 'isolation', '#ffe8b8', (c, d) => { nidColonial(c, 320, 300, 540, 220, 1, 7); c.save(); c.beginPath(); c.ellipse(320, 210, 120, 70, 0, 0, 7); c.fillStyle = '#5a3a1a'; c.fill(); c.clip(); tisserin(c, 300, 270, .4, { couverture: 1, ferme: .6, t: d }); c.restore(); thermometre(c, 560, 330, .6, .5, '#2aa84a'); }, 'g', 'TOUJOURS 25 °C À L\'INTÉRIEUR');
      C.tam(T.climat + .2, 'SANS FACTURE', W * .7, H * .3, F('s5_02') + .6, '#2a7a5a');
      C.eti(T.faucon + .2, 'LOCATAIRE : UN FAUCON', W * .5, 150, M('s5_03', 'parait') + .2);
      v(C, 's5_03', 'construit', '#ffe8b8', (c, d) => { nidColonial(c, 320, 260, 540, 200, 1, 5); faucon(c, 330, 250 + Math.sin(d * 2) * 4, .38, { ferme: .5, t: d }); plein(c, '#a0602a'); c.beginPath(); c.roundRect(420, 200, 70, 50, 8); remplir(c); lbl(c, 'NE FAIT RIEN', 320, 380, 34, ROUGE); }, 'g', null);
      v(C, 's5_03', 'bebes', '#f4ead8', (c, d) => { faucon(c, 200, 380, .42, { t: d, regard: [.5, 0] }); for (let i = 0; i < 3; i++) { const k = 1 - pop(d, .6 + i * .4); if (k > 0) { c.save(); c.globalAlpha = k; oeuf(c, 420 + i * 60, 360, .5); c.restore(); } } lbl(c, 'MIAM ?', 460, 150, 40, ROUGE); }, 'g', 'LE VOISIN QUI DÉRANGE');
      v(C, 's5_04', '100', '#ffe8b8', (c, d) => { const an = 1920 + Math.min(105, Math.floor(d * 40)); nidColonial(c, 320, 300, 300 + Math.min(1, d / 2.6) * 260, 120 + Math.min(1, d / 2.6) * 120, 1, 6); plein(c, '#fff'); c.beginPath(); c.roundRect(240, 40, 160, 70, 10); remplir(c); lbl(c, String(an), 320, 76, 44, ROUGE); }, 'g', 'PLUS DE 100 ANS');
      v(C, 's5_04', 'plusieurs', '#ffe8b8', (c, d) => { tisserin(c, 160, 330, .5, { t: d, sourire: -.2 }); plein(c, '#d8b860'); c.beginPath(); c.ellipse(160, 160, 50, 40, 0, 0, 7); remplir(c); lbl(c, 'SEUL', 160, 390, 28); nidColonial(c, 460, 260, 280, 160, 1, 6); for (let i = 0; i < 6; i++) tisserin(c, 360 + i * 40, 330, .2, { t: d + i, vol: (d + i) % 2 > 1 ? 1 : 0 }); lbl(c, 'ENSEMBLE', 460, 390, 28); }, 'g', null);
    },
    fiche: { prenom: 'MONIQUE', bien: 'IMMEUBLE COLLECTIF', tampon: 'COMPLET', portrait: (c) => { c.fillStyle = '#ffe8b8'; c.fillRect(-130, -128, 260, 170); nidColonial(c, 0, 0, 240, 100, 1, 6); tisserin(c, 40, 40, .4, { sourire: 1, regard: [-.1, .2] }); } },
  });
}

// ===================================================================== 4. NADINE, l'araignée de Darwin
const DEC_MADA = { ciel: ['#7ac0e0', '#d8f0e8'], horizon: 560, collines: ['#3a7a4a', 6], arbres: ['tropical', 40, '#2a7a3a'], eau: [660, '#5aa0b0'], sol: ['#6a9a3a', '#3a6a2a'], herbes: ['#4a8a3a', '#6aaa4a'], brume: 'rgba(220,240,230,.6)' };
function secNadine() {
  return sectionAnimal({ sid: 's4', num: 4, prenom: 'Nadine', espece: 'araignée de Darwin  ·  Madagascar  ·  pont suspendu', ancre: 'araignee', decor: ['madagascar', DEC_MADA], X: 1380, Y: 420, S: .9, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t) => araigneeDarwin(c, x, y, s, { ...o, t, marche: t }),
    activite: (c, t, T, k) => { if (k <= .05) return; const [m, p] = cycle(t, 3, 0), ax = 1380 - 260 - (m % 3) * 160, ay = 420 - 200 + (m % 2) * 120; fil(c, 1380, 420 + 30, lerp(1380, ax, easeOut(clamp(p / .7))), lerp(450, ay, easeOut(clamp(p / .7))), k, t); for (let i = 0; i < Math.min(m % 6, 5); i++) fil(c, 1380 - 200 - i * 70, 420 - 260 + i * 30, 1380 - 120 - i * 90, 420 - 120 + i * 40, k * .6, t + i); },
    monde: (c, t, T) => { // branche, fil tendu au-dessus de la rivière, toile
      c.strokeStyle = BRUN; c.lineWidth = 40; c.lineCap = 'round'; c.beginPath(); c.moveTo(1950, 300); c.quadraticCurveTo(1600, 330, 1300, 360); c.stroke(); c.strokeStyle = '#6a4a2a'; c.lineWidth = 28; c.stroke();
      filSoie(c, 1320, 360, -100, 330, clamp((t - T.lance) / 2.5), 1, t);
      if (t > T.toile) toileRonde(c, 700, 470, 260, clamp((t - T.toile) / 2));
    },
    jeu: [['s4_00', 'crier', 1.2, 'non'], ['s4_00', 'moustique', 1.6, 'rire'], ['s4_01', 'attend', 1.6, 'dort'], ['s4_02', 'etagere', 1.6, 'rire'], ['s4_04', 'peage', 1.6, 'fier'], ['s4_05', 'tete', 1.5, 'triste']],
    gags: (C, T) => {
      T.lance = M('s4_01', 'lance'); T.toile = M('s4_02', 'toile');
      v(C, 's4_00', 'mesure', '#d8f0e8', (c, d) => { c.save(); c.translate(320, 230); c.rotate(-.1); plein(c, '#8a6a4a'); c.beginPath(); c.roundRect(-220, -60, 440, 120, 30); remplir(c); c.strokeStyle = 'rgba(40,20,10,.4)'; c.lineWidth = 4; for (let i = 0; i < 10; i++) { c.beginPath(); c.moveTo(-200 + i * 44, -50); c.lineTo(-180 + i * 40, 50); c.stroke(); } c.restore(); const k = pop(d, 1); araigneeDarwin(c, 340, 220, .22, { ferme: 1 - k, regard: [0, .3] }); }, 'g', 'TROUVEZ NADINE');
      v(C, 's4_00', 'moustique', '#fff0f0', (c, d) => { toileRonde(c, 320, 200, 170, 1); c.save(); c.translate(360, 230); c.strokeStyle = BRUN; c.lineWidth = 4; c.beginPath(); c.moveTo(-20, 0); c.lineTo(20, 0); c.stroke(); rond(c, 0, 0, 10, '#6a6a6a'); c.fillStyle = 'rgba(200,220,255,.8)'; c.beginPath(); c.ellipse(-8, -14, 14, 6, -.6, 0, 7); c.ellipse(8, -14, 14, 6, .6, 0, 7); c.fill(); c.restore(); emo(c, '!', 340, 230, 50, d); araigneeDarwin(c, 260, 160, .2, { regard: [.6, .3], sourire: 1 }); }, 'g', 'SAUF POUR LES MOUSTIQUES');
      v(C, 's4_01', 'nage', '#bfe4ff', (c, d) => { ciel(c); eauV(c, 260, '#5aa0b0'); X(c, 200, 200, 60, pop(d, .2)); lbl(c, 'NAGER', 200, 300, 30); X(c, 440, 200, 60, pop(d, .7)); lbl(c, 'VOLER', 440, 300, 30); araigneeDarwin(c, 320, 120, .2, { sourire: -.3 }); }, 'g', null);
      v(C, 's4_01', 'peche', '#bfe4ff', (c, d) => { ciel(c); eauV(c, 300, '#5aa0b0'); c.strokeStyle = BRUN; c.lineWidth = 16; c.beginPath(); c.moveTo(0, 120); c.lineTo(100, 130); c.stroke(); araigneeDarwin(c, 100, 120, .14, {}); const k = clamp(d / 2); filSoie(c, 110, 130, lerp(110, 560, k), lerp(130, 80, k), 1, 1, d); c.strokeStyle = BRUN; c.lineWidth = 16; c.beginPath(); c.moveTo(560, 70); c.lineTo(640, 60); c.stroke(); for (let i = 0; i < 3; i++) emo(c, 'notes', 300, 80, 30, d + i); }, 'g', 'LA PÊCHE À LA LIGNE, À L\'ENVERS');
      C.cpt(M('s4_02', 'riviere') - .1, 0, 25, ' MÈTRES', W * .5, 300, 150, 'de fil', M('s4_02', 'connue') - .1);
      v(C, 's4_02', 'etagere', '#f4ead8', (c, d) => { plein(c, '#c89a6a'); c.save(); c.translate(320, 200); c.rotate(.3 + Math.sin(d * 4) * .05); c.beginPath(); c.rect(-180, -12, 360, 24); remplir(c); c.restore(); bonhomme(c, 320, 410, .45, { animal: 'ours', haut: '#e0a020', bas: '#3a5a8a', brasG: 2.4, brasD: -2.2, sueur: 1, yeux: 'ronds' }); lbl(c, 'JOUR 21', 520, 60, 34, ROUGE); }, 'g', 'NOUS : UNE ÉTAGÈRE');
      v(C, 's4_03', 'acier', '#e8eef4', (c, d) => { const k = clamp(d / 2); c.strokeStyle = '#8a9aaa'; c.lineWidth = 10; c.beginPath(); c.moveTo(80, 120); c.lineTo(80 + 200 + k * 60, 120); c.stroke(); if (k > .7) { c.strokeStyle = ROUGE; c.lineWidth = 6; c.beginPath(); c.moveTo(330, 100); c.lineTo(350, 140); c.stroke(); lbl(c, 'CRAC', 430, 80, 34, ROUGE); } lbl(c, 'ACIER', 160, 70, 30); filSoie(c, 80, 280, 80 + 200 + k * 200, 280, 1, 0, d); lbl(c, 'NADINE', 160, 230, 30, '#2a7a5a'); OK(c, 540, 290, 30, pop(d, 1.6)); }, 'g', 'PLUS SOLIDE QUE L\'ACIER');
      v(C, 's4_03', 'gilet', '#5a7a8a', (c, d) => { plein(c, '#f4f4f8'); c.beginPath(); c.roundRect(200, 100, 240, 250, 40); remplir(c); for (let i = 0; i < 12; i++) filSoie(c, 210, 120 + i * 20, 430, 120 + i * 20, 1, 0, 0); for (let i = 0; i < 8; i++) { const k = pop(d, .4 + i * .12); if (k > 0) araigneeDarwin(c, 90 + (i > 3 ? 460 : 0), 110 + (i % 4) * 80, .16 * k, {}); } }, 'g', 'IL EN FAUDRAIT BEAUCOUP');
      v(C, 's4_04', 'autoroute', '#bfe4ff', (c, d) => { ciel(c); eauV(c, 300, '#5aa0b0'); toileRonde(c, 320, 180, 150, 1); for (let i = 0; i < 6; i++) { const x = ((d * 160 + i * 120) % 760) - 60; c.save(); c.translate(x, 100 + (i % 3) * 60); c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.moveTo(-24, 0); c.lineTo(24, 0); c.stroke(); c.fillStyle = 'rgba(200,230,255,.85)'; c.beginPath(); c.ellipse(-4, -12, 18, 6, -.4, 0, 7); c.ellipse(-4, 12, 18, 6, .4, 0, 7); c.fill(); c.restore(); } }, 'g', 'L\'AUTOROUTE DES INSECTES');
      C.tam(M('s4_04', 'restaurant'), 'PÉAGE', W * .7, H * .3, F('s4_04') + .6, '#e0a020');
      v(C, 's4_05', 'darwin', '#f4ead8', (c, d) => { plein(c, '#2a5a3a'); c.save(); c.translate(320, 220); c.rotate(-.1); c.beginPath(); c.roundRect(-110, -150, 220, 300, 10); remplir(c); lbl(c, "L'ORIGINE", 0, -60, 26, '#f2c94c', '#2a5a3a'); lbl(c, 'DES ESPÈCES', 0, -26, 24, '#f2c94c', '#2a5a3a'); lbl(c, '1859', 0, 40, 34, '#f2c94c', '#2a5a3a'); c.restore(); plein(c, '#fff'); c.beginPath(); c.roundRect(440, 300, 160, 70, 12); remplir(c); lbl(c, '+150 ANS', 520, 336, 30, ROUGE); }, 'g', 'DÉCOUVERTE EN 2009');
      v(C, 's4_05', 'siecles', '#bfe4ff', (c, d) => { ciel(c); eauV(c, 300, '#5aa0b0'); filSoie(c, 0, 90, 640, 70, 1, 0, 0); araigneeDarwin(c, 300, 90, .12, {}); for (let i = 0; i < 3; i++) bonhomme(c, 140 + i * 180, 300, .3, { animal: ['chien', 'cochon', 'lapin'][i], haut: ['#c04a4a', '#4a8ac0', '#8ac04a'][i], bas: '#3a3a4a', jambes: d * 6 + i }); }, 'g', 'PERSONNE NE LEVAIT LA TÊTE');
    },
    fiche: { prenom: 'NADINE', bien: 'PONT SUSPENDU (25 M)', tampon: 'CLASSÉ', portrait: (c) => { c.fillStyle = '#bfe4ff'; c.fillRect(-130, -128, 260, 170); filSoie(c, -130, -60, 130, -70, 1, 0, 0); araigneeDarwin(c, 0, -10, .3, { sourire: 1 }); } },
  });
}

// ===================================================================== 3. PAULETTE, la termite
const DEC_SAVANE = { ciel: ['#7ab8e8', '#f4e0b0'], horizon: 620, soleil: [400, 260, 'rgba(255,220,150,.8)'], arbres: ['acacia', 6, '#7a8a3a'], collines: ['#c89a5a', 3], sol: ['#d0904a', '#a0602a'], herbes: ['#c8a050', '#d8b060'] };
function secPaulette() {
  return sectionAnimal({ sid: 's3', num: 3, prenom: 'Paulette', espece: 'termite champignonniste  ·  savane africaine  ·  tour climatisée', ancre: 'termite', decor: ['savane', DEC_SAVANE], X: 980, Y: GSOL, S: 1.25, cote: 'g', ambiance: 'savane',
    dessin: (c, x, y, s, o, t, T) => termite(c, x, y, s, { ...o, t, lunettes: fen(t, T.aveugle, T.aveugle + 3.5, .3), boulette: t > T.boulette && t < T.boulette + 4 ? 1 : o.act * pulse(t, 3.2, .1, .65), marche: o.act > .4 ? t * 1.5 : 0, tablier: fen(t, T.jardin, F('s3_03') + .5, .3) }),
    activite: (c, t, T, k) => { const S3 = TL.S.s3; if (t > S3.debut + 6) boulettes(c, 980 + 330 * 1.25, GSOL + 10, Math.min(10, Math.floor((t - S3.debut - 6) / 3.2) + 1)); },
    monde: (c, t, T) => { termitiere(c, 1650, GSOL + 20, .75, .5 + .5 * clamp((t - TL.S.s3.debut) / 18), fen(t, T.interieur, F('s3_02') + .3, .4), t); for (let i = 0; i < 8; i++) { const q = (t * .2 + i / 8) % 1; termite(c, 1500 + q * 300, GSOL + 30 - q * 260 * .75, .18, { boulette: 1, marche: t * 2 + i }); } },
    jeu: [['s3_00', 'molle', 1.2, 'gonfle'], ['s3_00', 'original', 1.5, 'fier'], ['s3_01', 'finit', 1.6, 'danse'], ['s3_03', 'tracteur', 1.4, 'fier'], ['s3_04', 'jamais', 1.6, 'boude'], ['s3_05', 'gratuitement', 1.6, 'triste']],
    gags: (C, T) => {
      T.aveugle = M('s3_00', 'aveugle'); T.boulette = M('s3_01', 'boulette'); T.interieur = M('s3_02', 'interieur'); T.jardin = M('s3_03', 'jardin');
      C.tam(T.aveugle + .1, 'ARCHITECTE AVEUGLE', W * .7, H * .3, F('s3_00') + .5, '#5a5ad0');
      v(C, 's3_01', 'millions', '#f4e0b0', (c, d) => { for (let i = 0; i < 40; i++) { const k = pop(d, i * .04); if (k > 0) termite(c, 40 + (i % 8) * 80, 90 + Math.floor(i / 8) * 75, .16 * k, { marche: d * 3 + i }); } }, 'g', 'DES MILLIONS DE PAULETTE');
      v(C, 's3_01', 'girafe', '#bfe4ff', (c, d) => { ciel(c); vsol(c, 400, '#d0904a'); termitiere(c, 220, 400, .38, pop(d, 0, 1.5)); c.save(); c.translate(470, 400); plein(c, '#f2c060'); c.beginPath(); c.rect(-30, -150, 60, 150); c.rect(-12, -320, 24, 180); remplir(c); c.beginPath(); c.ellipse(16, -330, 34, 20, 0, 0, 7); remplir(c); for (let i = 0; i < 6; i++) rond(c, -10 + (i % 2) * 20, -100 - i * 34, 8, '#a8602a'); rond(c, 30, -336, 5, BRUN); c.restore(); }, 'g', 'PLUS HAUTE QU\'UNE GIRAFE');
      C.lst(M('s3_01', 'plan') - .1, [['PLAN', M('s3_01', 'plan'), false], ['CHEF DE CHANTIER', M('s3_01', 'chef'), false], ['YEUX', M('s3_01', 'voir'), false]], W - 520, 170, 'LE CHANTIER DE PAULETTE', M('s3_01', 'chacune') - .1);
      v(C, 's3_01', 'chacune', '#bfe4ff', (c, d) => { ciel(c); vsol(c, 400, '#d0904a'); const n = Math.floor(clamp(d / 2.2) * 30); for (let i = 0; i < n; i++) trace(c, ell(320 + ((i % 5) - 2) * 40, 380 - Math.floor(i / 5) * 46, 22, 20), '#c0603a', 4); termite(c, 470, 400, .2, { boulette: 1, marche: d * 3 }); }, 'g', 'UNE BOULETTE À LA FOIS');
      v(C, 's3_02', 'respirer', '#f4e0b0', (c, d) => { termitiere(c, 320, 420, .42, 1, 1, d); lbl(c, 'AIR CHAUD', 470, 80, 26, ROUGE); lbl(c, 'AIR FRAIS', 140, 340, 26, '#1a6ab0'); }, 'g', 'LA TOUR RESPIRE');
      C.tam(M('s3_02', 'ventilateur'), 'VENTILATION INTÉGRÉE', W * .7, H * .3, F('s3_02') + .5, '#1a6ab0');
      v(C, 's3_03', 'champignons', '#5a2a1a', (c, d) => { meuleChampignon(c, 320, 280, 1.4); termite(c, 160, 360, .32, { tablier: 1, t: d, marche: d }); c.save(); c.translate(500, 250); c.rotate(-.5 + Math.sin(d * 4) * .2); plein(c, '#4a8ad0'); c.beginPath(); c.roundRect(-40, -30, 80, 60, 10); remplir(c); c.restore(); }, 'g', 'LE POTAGER DE PAULETTE');
      v(C, 's3_03', 'digerent', '#f4ead8', (c, d) => { const st = [(x) => { plein(c, '#a8703a'); c.beginPath(); c.roundRect(x - 50, 170, 100, 60, 10); remplir(c); }, (x) => meuleChampignon(c, x, 200, .6), (x) => termite(c, x + 30, 240, .25, { sourire: 1 })]; st.forEach((f, i) => { if (d > i * .8) f(110 + i * 210); if (i < 2 && d > i * .8 + .4) fleche(c, 170 + i * 210, 200, 250 + i * 210, 200, 1, BRUN); }); lbl(c, 'BOIS', 110, 320, 26); lbl(c, 'CHAMPIGNON', 320, 320, 26); lbl(c, 'TERMITE', 530, 320, 26); }, 'g', 'LA CHAÎNE ALIMENTAIRE');
      C.tam(M('s3_03', 'agricultrice'), 'AGRICULTRICE', W * .7, H * .3, M('s3_03', 'tracteur') + .4, '#2a8a3a');
      v(C, 's3_04', 'reine', '#5a2a1a', (c, d) => { reineTermite(c, 470, 330, .55, { t: d }); for (let i = 0; i < 4; i++) termite(c, 90 + i * 40, 380, .14, { marche: d * 3 + i }); const n = Math.floor(d * 600); plein(c, '#fff'); c.beginPath(); c.roundRect(40, 40, 220, 70, 12); remplir(c); lbl(c, n.toLocaleString('fr-FR') + ' ŒUFS', 150, 76, 26, ROUGE); }, 'g', 'LA REINE');
      v(C, 's3_04', 'leve', '#f4ead8', (c, d) => { const items = ['CONSTRUIRE', 'CULTIVER', 'NOURRIR']; items.forEach((s, i) => { if (d > i * .6) { lbl(c, s, 180, 90 + i * 70, 30); OK(c, 340, 90 + i * 70, 22, pop(d, i * .6 + .2)); } }); reineTermite(c, 520, 380, .28, { t: d }); emo(c, 'zzz', 470, 320, 40, d); }, 'g', 'PAULETTE : TOUT. LA REINE : RIEN.');
      v(C, 's3_05', 'architectes', '#dff0ff', (c, d) => { ciel(c); vsol(c, 380, '#9a9aa0'); plein(c, '#c8b8a0'); c.beginPath(); c.rect(140, 120, 360, 260); remplir(c); for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) { c.fillStyle = '#8ac0e0'; c.fillRect(170 + i * 85, 150 + j * 70, 50, 40); } for (let i = 0; i < 4; i++) { plein(c, '#8a7a6a'); c.beginPath(); c.rect(170 + i * 85, 70, 30, 60); remplir(c); } for (let i = 0; i < 3; i++) { const q = (d * .8 + i / 3) % 1; c.strokeStyle = `rgba(255,255,255,${1 - q})`; c.lineWidth = 6; c.beginPath(); c.arc(220 + i * 100, 60 - q * 50, 16, 0, 7); c.stroke(); } }, 'g', 'INSPIRÉ DES TERMITES');
      v(C, 's3_05', 'cours', '#2a4a3a', (c, d) => { plein(c, '#1a3a2a'); c.beginPath(); c.rect(60, 50, 520, 240); remplir(c); termitiere(c, 200, 270, .2, 1); c.strokeStyle = '#fff'; c.lineWidth = 4; c.beginPath(); c.moveTo(300, 120); c.lineTo(520, 120); c.moveTo(300, 170); c.lineTo(480, 170); c.stroke(); termite(c, 120, 400, .22, { lunettes: 1 }); for (let i = 0; i < 3; i++) bonhomme(c, 330 + i * 100, 410, .22, { animal: ['chien', 'renard', 'souris'][i], haut: '#fff', bas: '#3a3a4a', lunettes: 1 }); }, 'g', 'COURS GRATUITS');
    },
    fiche: { prenom: 'PAULETTE', bien: 'TOUR CLIMATISÉE', tampon: 'VENDU', portrait: (c) => { c.fillStyle = '#bfe4ff'; c.fillRect(-130, -128, 260, 170); termitiere(c, 60, 50, .17, 1); termite(c, -50, 30, .4, { lunettes: 1, sourire: 1 }); } },
  });
}

// ===================================================================== 2. THIERRY, le jardinier satiné
const DEC_AUSTRALIE = { ciel: ['#8acde8', '#e8f6e0'], horizon: 600, arbres: ['feuillu', 30, '#4a8a4a'], collines: ['#5a9a5a', 4], sol: ['#9ab05a', '#6a8a3a'], herbes: ['#7aa04a', '#9ac05a'] };
function secThierry() {
  return sectionAnimal({ sid: 's2', num: 2, prenom: 'Thierry', espece: 'jardinier satiné  ·  Australie  ·  garçonnière décorée', ancre: 'jardinier', decor: ['australie', DEC_AUSTRALIE], X: 1420, Y: GSOL, S: 1.25, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => jardinier(c, x, y, s, { ...o, t, objet: t > T.deco && t < T.peinture || o.act > .5 ? ['plume', 'bouchon', 'paille', 'stylo'][Math.floor(Math.abs(t - T.deco) / 2.5) % 4] : null, pinceau: fen(t, T.peinture, F('s2_03'), .3) ? 1 : 0, cagoule: fen(t, T.sombre, F('s2_04') + .3, .3), danse: Math.max(fen(t, T.danse - .3, T.danse + 2.5, .3), o.act * pulse(t, 7, .55, .9)) }),
    monde: (c, t, T) => { allee(c, 1000, GSOL - 10, 1.3, clamp((t - TL.S.s2.debut) / 12), clamp((t - T.peinture) / 4)); decoBleue(c, 1000, GSOL + 40, 1.1, clamp((t - T.deco) / 6)); if (t > T.femelle - .5) { const k = clamp((t - T.femelle + .5) / 1.2), part = clamp((t - T.suivante) / 2); jardiniere(c, lerp(-200, 650, k) + part * -900, GSOL, 1.1, { t, regard: [.5, .1] }); } },
    jeu: [['s2_00', 'sait', 1.5, 'fier'], ['s2_01', 'garconniere', 1.5, 'clin'], ['s2_02', 'stylo', 1.4, 'penche'], ['s2_04', 'pitie', 1.5, 'rire'], ['s2_05', 'suivante', 1.8, 'triste'], ['s2_05', 'bouchons', 1.6, 'fier']],
    gags: (C, T) => {
      T.deco = M('s2_02', 'deco'); T.peinture = M('s2_03', 'peinture'); T.sombre = M('s2_04', 'sombre'); T.femelle = M('s2_05', 'femelle'); T.danse = M('s2_05', 'danse'); T.suivante = M('s2_05', 'suivante');
      v(C, 's2_00', 'violets', '#2a2a4a', (c, d) => { c.save(); c.translate(320, 210); c.scale(2.4, 2.4); c.translate(-100, 200); jardinier(c, 0, 0, 1, { regard: [.2, .1], ferme: .3 * (Math.sin(d * 3) > .7 ? 1 : 0) }); c.restore(); for (let i = 0; i < 5; i++) etoile(c, 380 + Math.cos(d * 2 + i) * 120, 170 + Math.sin(d * 2 + i) * 80, 14, '#c8a0ff'); }, 'g', 'DES YEUX VIOLETS');
      v(C, 's2_01', 'murets', '#e8f6e0', (c, d) => { allee(c, 320, 330, .9, clamp(d / 2)); jardinier(c, 520, 380, .35, { t: d, regard: [-.4, .1] }); }, 'g', 'DEUX MURETS BIEN DROITS');
      C.lst(M('s2_01', 'maison') - .1, [['UNE MAISON', M('s2_01', 'maison'), false], ['UN NID', M('s2_01', 'nid'), false], ['UNE GARÇONNIÈRE', M('s2_01', 'garconniere'), true]], W - 500, 170, 'L\'ALLÉE DE THIERRY, C\'EST…', M('s2_01', 'installation') + 1.5);
      v(C, 's2_02', 'bleues', '#e8f6e0', (c, d) => { decoBleue(c, 320, 200, 1.2, clamp(d / 2)); }, 'g', 'TOUT EN BLEU');
      v(C, 's2_02', 'sait', '#e8f6e0', (c, d) => { jardinier(c, 240, 380, .55, { objet: 'stylo', t: d, regard: [.5, -.1] }); lbl(c, '?', 420, 120, 90, '#9fe0ff'); lbl(c, 'BLEU = OK', 470, 320, 34, '#1a4ad0'); }, 'g', null);
      v(C, 's2_03', 'mache', '#e8f6e0', (c, d) => { allee(c, 300, 360, .9, 1, clamp(d / 2.5)); jardinier(c, 520, 390, .35, { pinceau: 1, t: d }); for (let i = 0; i < 3; i++) rond(c, 80 + i * 30, 370, 12, '#3a3aa0'); }, 'g', 'IL REPEINT SES MURS');
      C.tam(M('s2_03', 'outil'), 'DÉCORATEUR', W * .7, H * .3, F('s2_03') + .6, '#3a5ab0');
      v(C, 's2_04', 'saboter', '#2a3a2a', (c, d) => { allee(c, 220, 360, .7, 1 - pop(d, 1.5, 1) * .7); const k = clamp(d / 2.5); jardinier(c, lerp(120, 520, k), 380, .35, { cagoule: 1, objet: d > .8 ? 'bouchon' : null, t: d }); decoBleue(c, 220, 400, .6, 1 - k); }, 'g', 'OPÉRATION SABOTAGE');
      C.tam(M('s2_04', 'pitie'), 'SANS PITIÉ', W * .7, H * .3, F('s2_04') + .6, '#1a1a1a');
      v(C, 's2_05', 'inspecte', '#e8f6e0', (c, d) => { jardiniere(c, 300, 380, .5, { regard: [.6 * Math.sin(d * 2), .1] }); plein(c, '#fff'); c.beginPath(); c.roundRect(420, 80, 180, 220, 10); remplir(c); for (let i = 0; i < 4; i++) { lbl(c, ['MURS', 'DÉCO', 'DANSE', 'BLEU'][i], 490, 120 + i * 46, 22); if (d > .5 + i * .4) (i === 2 ? X : OK)(c, 570, 120 + i * 46, 14, 1); } }, 'g', 'L\'INSPECTRICE');
      v(C, 's2_05', 'demain', '#ffe8d0', (c, d) => { allee(c, 300, 360, .9, 1); jardinier(c, 480, 380, .4, { t: d, objet: 'bouchon' }); decoBleue(c, 300, 400, .7, 1); lbl(c, 'JOUR 2', 320, 60, 40, '#3a5ab0'); }, 'g', 'ON RECOMMENCE');
    },
    fiche: { prenom: 'THIERRY', bien: 'GARÇONNIÈRE DÉCORÉE', tampon: 'À RELOUER', portrait: (c) => { c.fillStyle = '#e8f6e0'; c.fillRect(-130, -128, 260, 170); allee(c, -30, 30, .45, 1, 1); jardinier(c, 70, 40, .35, { sourire: 1, objet: 'bouchon' }); } },
  });
}

// ===================================================================== 1. HERVÉ, le poisson-globe
const DEC_MERJAPON = { mer: ['#2a8ac0', '#0a3a5a'], horizon: 520, sol: ['#e8dcb0', '#c8b888'], rochers: 2, teinte: 'rgba(40,140,200,.25)' };
function secHerve() {
  return sectionAnimal({ sid: 's1', num: 1, prenom: 'Hervé', espece: 'poisson-globe à taches blanches  ·  mers du Japon  ·  œuvre d\'art', ancre: 'globe', decor: ['merjapon', DEC_MERJAPON], X: 1350, Y: GSOL - 60, S: 1.1, cote: 'g', ambiance: 'sousmarin',
    dessin: (c, x, y, s, o, t, T) => poissonGlobe(c, x + Math.sin(t * .8) * 30, y + Math.sin(t * 1.3) * 10, s, { ...o, t, nage: 1, gonfle: fen(t, T.prenom + .2, T.prenom + 2.2, .3), coquillage: fen(t, T.coquillage, T.coquillage + 3, .3) }),
    activite: (c, t, T, k) => { if (k > .05) sable(c, 1350 + Math.sin(t * .8) * 30 - 120 * 1.1, GSOL - 60 + 40, t, k); },
    monde: (c, t, T) => { // la rosace grandit, puis le courant l'efface
      const k = clamp((t - T.sillon + .5) / (T.ca - T.sillon + 1)), efface = clamp((t - T.efface) / 3);
      c.save(); c.globalAlpha = 1 - efface; rosace(c, 760, GSOL - 20, 560, k, .3); c.restore();
      if (t > T.femelle && t < T.efface) { const kk = clamp((t - T.femelle) / 1.5); poissonGlobe(c, lerp(-200, 650, kk), GSOL - 50, .7, { t, regard: [.5, .2] }); } },
    jeu: [['s1_00', 'expres', 1.6, 'clin'], ['s1_02', 'herve', 1.6, 'fier', {}, 1], ['s1_04', 'garder', 1.6, 'fier'], ['s1_05', 'mer', 2, 'danse']],
    gags: (C, T) => {
      T.sillon = M('s1_01', 'couche'); T.ca = M('s1_02', 'semaine'); T.coquillage = M('s1_03', 'coquillage'); T.femelle = M('s1_04', 'vient'); T.efface = M('s1_05', 'courant');
      C.eti(M('s1_00', 'episode'), 'LE CHEF-D\'ŒUVRE', W * .5, 150, T.prenom - .2);
      v(C, 's1_00', 'moins', '#dff0ff', (c, d) => { const ch = [(x) => castor(c, x, 300, .25, {}), (x) => termitiere(c, x, 310, .14, 1), (x) => jardinier(c, x, 310, .3, {}), (x) => poissonGlobe(c, x, 300, .3, { regard: [-.2, .2], sourire: -.2 })]; ch.forEach((f, i) => f(90 + i * 150)); c.strokeStyle = ROUGE; c.lineWidth = 6; c.beginPath(); c.arc(540, 260, 70, 0, 7); c.stroke(); }, 'g', 'À PREMIÈRE VUE…');
      C.lst(M('s1_01', 'mains') - .1, [['MAINS', M('s1_01', 'mains'), false], ['PATTES', M('s1_01', 'pattes'), false], ['OUTILS', M('s1_01', 'outils'), false], ['VENTRE + NAGEOIRES', M('s1_01', 'ventre'), true]], W - 520, 170, 'LA BOÎTE À OUTILS D\'HERVÉ', M('s1_01', 'couche') - .1);
      v(C, 's1_01', 'sillon', '#e8dcb0', (c, d) => { c.fillStyle = '#e8dcb0'; c.fillRect(0, 0, 640, 420); const k = clamp(d / 2); c.strokeStyle = 'rgba(150,130,90,.6)'; c.lineWidth = 20; c.lineCap = 'round'; c.beginPath(); c.moveTo(60, 260); c.lineTo(60 + k * 480, 260); c.stroke(); poissonGlobe(c, 60 + k * 480, 300, .38, { nage: 1, t: d }); for (let i = 0; i < 5; i++) rond(c, 60 + k * 480 - 60 - i * 20, 240 - Math.sin(d * 10 + i) * 20, 5, '#d8c8a0'); }, 'g', 'UN SILLON');
      v(C, 's1_01', 'directions', '#e8dcb0', (c, d) => { c.fillStyle = '#e8dcb0'; c.fillRect(0, 0, 640, 420); rosace(c, 320, 220, 260, clamp(d / 3), .6); const a = d * 5; poissonGlobe(c, 320 + Math.cos(a) * 180, 230 + Math.sin(a) * 90, .25, { t: d, nage: 1 }); }, 'g', 'ENCORE. ET ENCORE.');
      C.cpt(M('s1_02', 'rosace') - .1, 0, 2, ' MÈTRES', W * .3, 300, 150, 'de large', M('s1_02', 'cercles') - .1);
      v(C, 's1_02', 'extraterrestres', '#0e1a3a', (c, d) => { for (let i = 0; i < 30; i++) rond(c, hash(i) * 640, hash(i + 50) * 420, 2, '#fff'); c.save(); c.translate(320, 160 + Math.sin(d * 3) * 10); plein(c, '#b8c8d8'); c.beginPath(); c.ellipse(0, 0, 160, 40, 0, 0, 7); remplir(c); plein(c, '#9fe0ff'); c.beginPath(); c.ellipse(0, -30, 70, 50, 0, Math.PI, 0); remplir(c); c.restore(); c.fillStyle = 'rgba(200,255,200,.3)'; c.beginPath(); c.moveTo(260, 190); c.lineTo(380, 190); c.lineTo(460, 420); c.lineTo(180, 420); c.fill(); rosace(c, 320, 380, 180, 1, .3); X(c, 320, 170, 90, pop(d, 1.4)); }, 'g', 'LES EXTRATERRESTRES ?');
      C.tam(M('s1_02', 'herve'), 'C\'ÉTAIT HERVÉ', W * .7, H * .3, F('s1_02') + .6, '#1a6ab0');
      v(C, 's1_03', 'mousse', '#f4ead8', (c, d) => { plein(c, '#fff'); c.beginPath(); c.ellipse(320, 230, 180, 120, 0, 0, 7); remplir(c); c.fillStyle = '#c89a6a'; c.beginPath(); c.ellipse(320, 230, 150, 96, 0, 0, 7); c.fill(); c.fillStyle = '#f4e8d0'; c.beginPath(); c.ellipse(310 + Math.sin(d * 3) * 6, 230, 70, 40, .4, 0, 7); c.fill(); lbl(c, '« FOURMI »', 320, 380, 34, ROUGE); }, 'g', 'MOI, AVEC DEUX MAINS');
      v(C, 's1_04', 'pond', '#e8dcb0', (c, d) => { c.fillStyle = '#e8dcb0'; c.fillRect(0, 0, 640, 420); rosace(c, 320, 240, 300, 1, .55); poissonGlobe(c, 300, 270, .3, { t: d, regard: [.3, .2] }); for (let i = 0; i < 10; i++) if (d > 1 + i * .1) rond(c, 300 + Math.cos(i) * 30, 260 + Math.sin(i * 1.7) * 14, 6, '#fff8c0'); emo(c, 'coeurs', 320, 200, 50, d); }, 'g', 'ELLE POND AU CENTRE');
      v(C, 's1_04', 'seul', '#e8dcb0', (c, d) => { c.fillStyle = '#e8dcb0'; c.fillRect(0, 0, 640, 420); rosace(c, 320, 240, 300, 1, .55); for (let i = 0; i < 10; i++) rond(c, 320 + Math.cos(i) * 30, 250 + Math.sin(i * 1.7) * 14, 6, '#fff8c0'); poissonGlobe(c, 330, 300, .34, { t: d, ferme: .4 }); poissonGlobe(c, 640 - d * 120, 100, .22, { t: d }); }, 'g', 'PAPA GARDE LES ŒUFS');
      v(C, 's1_05', 'zero', '#e8dcb0', (c, d) => { c.fillStyle = '#e8dcb0'; c.fillRect(0, 0, 640, 420); c.save(); c.globalAlpha = 1 - clamp(d / 1.5); rosace(c, 220, 240, 220, 1, .55); c.restore(); for (let i = 0; i < 8; i++) { const q = (d * .8 + i / 8) % 1; c.strokeStyle = 'rgba(255,255,255,.6)'; c.lineWidth = 4; c.beginPath(); c.moveTo(q * 640, 120 + i * 30); c.lineTo(q * 640 + 60, 120 + i * 30); c.stroke(); } if (d > 1.5) { rosace(c, 470, 260, 150, clamp((d - 1.5) / 2), .55); poissonGlobe(c, 470, 300, .22, { t: d, nage: 1 }); } }, 'g', 'TOUT RECOMMENCER');
      C.mot(M('s1_05', 'artiste'), 'LE PLUS GRAND ARTISTE', 'de la mer', '#7ae0ff', S_fin('s1') - .2);
      C.add((c, t) => confettis(c, t, M('s1_05', 'artiste'), S_fin('s1')));
    },
    fiche: { prenom: 'HERVÉ', bien: 'ŒUVRE D\'ART (ÉPHÉMÈRE)', tampon: 'CHEF-D\'ŒUVRE', portrait: (c) => { c.fillStyle = '#e8dcb0'; c.fillRect(-130, -128, 260, 170); rosace(c, 0, -10, 140, 1, .5); poissonGlobe(c, 0, 20, .3, { sourire: 1 }); } },
  });
}

// ===================================================================== CONCLUSION : la vitrine de l'agence
function secConclusion() {
  return conclusionType({
    decor: ['agence', { interieur: ['#e8e0d0', '#c8b89a'], sol: ['#b89a7a', '#8a6a4a'] }],
    fond: (c, t) => { plein(c, '#2a7a5a'); c.beginPath(); c.rect(0, 90, W, 130); remplir(c); titre(c, 'SUPER-BÊTES IMMOBILIER', W / 2, 155, 70, { couleur: '#fff', contour: '#14402e', ombre: false });
      const biens = ['BARRAGE', 'IMMEUBLE', 'PONT', 'TOUR', 'GARÇONNIÈRE', 'ŒUVRE D\'ART'], tps = ['VENDU', 'COMPLET', 'CLASSÉ', 'VENDU', 'À RELOUER', 'UNIQUE'];
      for (let i = 0; i < 6; i++) { c.save(); c.translate(W / 2 + (i - 2.5) * 300, 420); c.rotate(i % 2 ? .03 : -.03); plein(c, '#fbf8f0'); c.beginPath(); c.rect(-120, -150, 240, 260); remplir(c); c.fillStyle = '#2a7a5a'; c.fillRect(-120, -150, 240, 50); lbl(c, biens[i], 0, -125, 24, '#fff', '#2a7a5a'); c.rotate(-.25); c.strokeStyle = ROUGE; c.lineWidth = 6; c.strokeRect(-95, -10, 190, 60); lbl(c, tps[i], 0, 20, tps[i].length > 7 ? 26 : 34, ROUGE, '#fbf8f0'); c.restore(); } },
    dessins: [(c, x, y, s, t, o) => castor(c, x - 20, y, .42 * s, o), (c, x, y, s, t, o) => tisserin(c, x - 20, y, .6 * s, o), (c, x, y, s, t, o) => { filSoie(c, x - 150, y - 260, x + 150, y - 260, 1, 0, 0); araigneeDarwin(c, x, y - 120, .4 * s, o); }, (c, x, y, s, t, o) => termite(c, x - 20, y, .55 * s, o), (c, x, y, s, t, o) => jardinier(c, x - 20, y, .5 * s, { ...o, objet: 'bouchon' }), (c, x, y, s, t, o) => { rosace(c, x, y + 20, 130, 1, .35); poissonGlobe(c, x, y, .5 * s, o); }],
    noms: ['Didier', 'Monique', 'Nadine', 'Paulette', 'Thierry', 'Hervé'], y: 900, pas: 300, echelles: [1.15, 1.25, 1.2, 1.15, 1.2, 1.25],
    commentaire: 'La hutte de Didier. Entrée sous l\'eau, zéro démarcheur.', tampon: 'LA GARÇONNIÈRE ? UN PIÈGE.',
    gags: (C, T, S) => { C.tam(M('sconclusion_03', 'empoisonneurs'), 'PROCHAINEMENT : LES EMPOISONNEURS', W * .5, H * .42, S.fin, '#6a3aa0', -.06, 60); },
    final: (c, t, T, S) => { const a = M('sconclusion_03', 'rien') + .3; if (t > a) { const k = fen(t, a, S.fin + 3, .1); c.save(); c.globalAlpha = k; c.translate(W / 2, H / 2); c.rotate(-.2); c.strokeStyle = ROUGE; c.lineWidth = 16; c.strokeRect(-330, -100, 660, 200); titre(c, 'VENDU', 0, 0, 140, { couleur: ROUGE, contour: CREME }); c.restore(); } },
  });
}

monter({ s0: secOuverture(), s6: secDidier(), s5: secMonique(), s4: secNadine(), s3: secPaulette(), s2: secThierry(), s1: secHerve(), sconclusion: secConclusion() },
  { s6: ['N°6', 'DIDIER'], s5: ['N°5', 'MONIQUE'], s4: ['N°4', 'NADINE'], s3: ['N°3', 'PAULETTE'], s2: ['N°2', 'THIERRY'], s1: ['N°1', 'HERVÉ'], sconclusion: ['', 'LA VITRINE'] });
