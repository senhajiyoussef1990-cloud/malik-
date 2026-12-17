// Saison 2, épisode 3 « Les Dormeurs » : l'Hôtel Super-Bêtes. Chaque gag est calé sur un mot de la narration (saison.js).
const TRANSITION = { couleur: ['#3a3a8a', '#0e0e3a'], mot: 'CHAMBRE', fin: 'BONNE NUIT', bandeau: 'HÔTEL SUPER-BÊTES · CHUT !' };
const FICHE_S2 = { entete: 'HÔTEL SUPER-BÊTES', couleur: '#3a4a9a', champ: 'SÉJOUR', jauge: 'SOMMEIL', tampon: 'NE PAS DÉRANGER', tamponCouleur: '#6a3aa0' };
Object.assign(ANCRES, { girafe: [250, -720, 60], dauphin: [170, -30, 50], ourson: [260, -306, 55], koala: [84, -274, 50], loir: [140, -98, 40], pipistrelle: [0, 172, 35] });
const pancarteNPD = (c, x, y, s, ang = 0, txt = 'NE PAS DÉRANGER') => { c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.arc(0, -120, 30, 0, 7); c.stroke(); plein(c, '#f4d040'); c.beginPath(); c.roundRect(-110, -90, 220, 160, 16); remplir(c); titre(c, txt, 0, -10, txt.length > 12 ? 24 : 34, { couleur: BRUN, contour: '#f4d040', ombre: false }); c.restore(); };
const horloge24 = (c, x, y, r, eveille, lbl1 = 'ZZZ', lbl2 = 'RÉVEIL') => { plein(c, '#3a4a9a'); c.beginPath(); c.arc(x, y, r, 0, 7); remplir(c); c.fillStyle = JAUNE; c.beginPath(); c.moveTo(x, y); c.arc(x, y, r - 4, -Math.PI / 2, -Math.PI / 2 + eveille * 6.283); c.closePath(); c.fill(); titre(c, lbl1, x - r * .2, y + r * .3, r * .28, { couleur: '#cfe6ff', contour: '#3a4a9a', ombre: false }); titre(c, lbl2, x + r * .35, y - r * .5, r * .16, { couleur: BRUN, contour: JAUNE, ombre: false }); };
const calendrier = (c, x, y, s, mois) => { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#fff'); c.beginPath(); c.rect(-110, -130, 220, 260); remplir(c); c.fillStyle = ROUGE; c.fillRect(-108, -128, 216, 60); titre(c, mois, 0, 20, mois.length > 6 ? 34 : 44, { couleur: BRUN, contour: '#fff', ombre: false }); c.restore(); };

// ===================================================================== OUVERTURE : le client normal, puis Basile
function secOuverture() {
  const S = TL.S.s0, C = Calques();
  const T = { normal: M('s0_00', 'normal'), heures: M('s0_00', 'heures'), revoir: M('s0_00', 'revoir'), amateur: M('s0_00', 'amateur'), basile: M('s0_01', 'basile'), quatre: M('s0_01', 'quatre'), bienvenue: M('s0_02', 'bienvenue') };
  C.tam(T.amateur, 'AMATEUR', W * .7, H * .3, T.basile - .6, '#6a3aa0');
  C.cpt(M('s0_01', 'chambre') - .1, 0, 3, ' JOURS', W * .3, 300, 120, 'à l\'hôtel', T.quatre - .1);
  C.cpt(T.quatre - .1, 0, 4, ' HEURES', W * .3, 300, 120, 'réveillé en tout', F('s0_01') + .3);
  C.eti(M('s0_02', 'dorment') - .2, 'PLUS · MOINS · OU BIZARREMENT', W * .5, 150, T.bienvenue - .2);
  C.add((c, t) => titreS2(c, t, T.bienvenue, S.fin, 3, 'LES DORMEURS', '#9fb0ff'), true);
  son('cloche', .7, .3); son('ding', T.normal, .4); son('ronfle', T.heures, .4); son('tampon', T.amateur, .5); son('whoosh', T.basile - .5, .5); son('ronfle', T.basile + 1, .3); son('fanfare', T.bienvenue, .45);
  return (c, t) => {
    if (t < T.basile - .5) {
      c.fillStyle = '#2a2a5a'; c.fillRect(0, 0, W, H); c.fillStyle = 'rgba(255,255,255,.05)'; for (let x = 0; x < W; x += 120) c.fillRect(x, 0, 60, 760);
      plein(c, '#5a3a2a'); c.beginPath(); c.rect(0, 760, W, 320); remplir(c);
      pancarteBuffet(c, W / 2, 130, 1, 'HÔTEL SUPER-BÊTES ★★★★★');
      plein(c, '#7a4a2a'); c.beginPath(); c.rect(1100, 560, 500, 200); remplir(c); rond(c, 1350, 548, 16, '#d8b040');
      bonhomme(c, 1420, 900, .75, { animal: 'hibou', haut: '#a01a2a', bas: '#1a1a3a', yeux: 'fermes', bouche: 'o' }); if (Math.sin(t * 1.5) > .5) emote(c, 'zzz', 1460, 470, 60, t, 1);
      const dort = t > T.normal && t < T.revoir; const cx = t < T.normal ? lerp(-200, 500, clamp((t - .5) / 2)) : t < T.revoir ? 500 : lerp(500, -300, clamp((t - T.revoir) / 1.5));
      bonhomme(c, cx, 900, .7, { animal: 'chat', haut: '#3a8ad8', bas: '#2a2a3a', yeux: dort ? 'fermes' : 'ouverts', jambes: dort ? null : t * 8 }); plein(c, '#a0602a'); c.beginPath(); c.roundRect(cx + 50, 760, 90, 70, 8); remplir(c);
      if (dort) emote(c, 'zzz', cx + 40, 520, 70, t, 1);
    } else {
      c.fillStyle = '#1a1414'; c.fillRect(0, 0, W, H); c.fillStyle = '#2a2020'; c.beginPath(); c.moveTo(0, 0); c.lineTo(W, 0); c.lineTo(W, 120); for (let x = W; x > 0; x -= 120) c.lineTo(x - 60, 120 + (x % 240 ? 40 : 10)); c.closePath(); c.fill();
      for (let i = 0; i < 9; i++) pipistrelle(c, 220 + i * 190, 130, .9 + (i % 2) * .1, { t, ferme: 1, enveloppe: 1, regard: [0, 0] });
      const ouvre = t > T.basile + 1.5 && t < T.basile + 2.6; pipistrelle(c, 220 + 4 * 190, 130, 1.4, { t, ferme: ouvre ? 0 : 1, enveloppe: 1 });
      emote(c, 'zzz', 1100, 330, 50, t, 1);
    }
    C.dessine(c, t);
    noir(c, 1 - t / .6);
  };
}

// ===================================================================== 6. GISÈLE, la girafe
const DEC_SAVANE_SOIR = { ciel: ['#e07a4a', '#f8c890'], horizon: 660, soleil: [500, 560, 'rgba(255,190,120,.9)'], arbres: ['acacia', 8, '#5a5a2a'], collines: ['#b8804a', 4], sol: ['#c89a5a', '#8a6a3a'], herbes: ['#b89a4a', '#c8a85a'] };
const etatGisele = (t) => { const [n, p] = cycle(t, 9); return { ferme: p < .55 ? ease(p / .55) : 0, sursaut: fen(p, .55, .65, .03), mange: fen(p, .7, .97, .05) }; };
function secGisele() {
  return sectionAnimal({ sid: 's6', num: 6, prenom: 'Gisèle', espece: 'girafe  ·  savanes d\'Afrique  ·  quelques minutes, debout', ancre: 'girafe', decor: ['savanesoir', DEC_SAVANE_SOIR], X: 820, Y: GSOL, S: .9, cote: 'g', ambiance: 'savane',
    dessin: (c, x, y, s, o, t, T) => { const E = etatGisele(t), a = o.act, co = fen(t, T.couche, T.couche + 9, .8); girafe(c, x, y - E.sursaut * a * 30, s, { ...o, t, ferme: Math.max(o.ferme, a * E.ferme, co, fen(t, T.sieste, T.sieste + 3, .3)), oscille: a, mange: Math.max(a * E.mange, fen(t, T.feuilles, T.feuilles + 6, .4)), couche: co }); },
    monde: (c, t, T) => { arbre(c, 'acacia', 1180, GSOL - 60, 900, '#6a7a2a', () => .5); if (t > T.lion - .5 && t < T.lion + 7) lion(c, 1600, GSOL + 30, .5, t); },
    jeu: [['s6_00', 'cliente', 1.6, 'take'], ['s6_01', 'clignements', 1.4, 'clin'], ['s6_02', 'vendredi', 1.6, 'dort'], ['s6_03', 'genee', 1.6, 'triste']],
    gags: (C, T) => {
      T.sieste = M0('s6_00', 'sieste'); T.lion = M('s6_02', 'savane'); T.couche = M('s6_03', 'replie'); T.feuilles = M('s6_04', 'veille');
      C.eti(M0('s6_00', 'fini') - .2, 'C\'EST FINI', W * .5, 160, M('s6_00', 'numero'));
      v(C, 's6_00', 'cou', '#f8e0c0', (c, d) => { girafe(c, 300, 400, .3, { t: d }); c.strokeStyle = ROUGE; c.lineWidth = 6; c.beginPath(); c.moveTo(470, 380); c.lineTo(470, 60); c.stroke(); lbl(c, '5 M', 540, 220, 44, ROUGE); }, 'g', 'CINQ MÈTRES DE HAUT');
      v(C, 's6_00', 'chambre', '#e8e0f8', (c, d) => { plein(c, '#fff'); c.beginPath(); c.roundRect(120, 220, 400, 100, 20); remplir(c); plein(c, '#e04a6a'); c.beginPath(); c.roundRect(120, 180, 100, 60, 16); remplir(c); lbl(c, 'LIT NEUF', 320, 360, 34, '#2a8a3a'); X(c, 320, 120, 50, pop(d, .8)); }, 'g', 'ELLE N\'Y DORT PAS');
      v(C, 's6_01', 'siestes', '#f8e0c0', (c, d) => { horloge(c, 200, 210, 120, d * 3); const k = (d * 1.2) % 1; girafe(c, 470, 400, .26, { t: d, ferme: k < .5 ? 1 : 0 }); lbl(c, 'QUELQUES MINUTES', 320, 380, 28, ROUGE); }, 'g', 'DES MINI-SIESTES');
      v(C, 's6_02', 'relever', '#f8e0c0', (c, d) => { girafe(c, 320, 380, .22, { t: d, couche: 1 }); fleche(c, 470, 340, 470, 100, 1, ROUGE); lbl(c, 'LONG À SE RELEVER', 320, 60, 30, ROUGE); lion(c, 120, 400, .3, d); }, 'g', 'SE COUCHER, C\'EST RISQUÉ');
      v(C, 's6_02', 'histoire', '#f4ecd8', (c, d) => { plein(c, '#2a5a3a'); c.beginPath(); c.rect(60, 60, 520, 200); remplir(c); lbl(c, 'HISTOIRE · 15 H', 320, 130, 36, '#fff', '#2a5a3a'); bonhomme(c, 320, 420, .35, { animal: 'lapin', haut: '#e0a020', bas: '#3a3a4a', yeux: 'fermes', bouche: 'o' }); emo(c, 'zzz', 360, 260, 60, d); }, 'g', 'COMME TOI LE VENDREDI');
      v(C, 's6_03', 'oreiller', '#f8e0c0', (c, d) => { girafe(c, 340, 400, .45, { t: d, couche: 1, ferme: 1 }); emo(c, 'zzz', 200, 220, 70, d); }, 'g', 'SON OREILLER, C\'EST SES FESSES');
      C.add((c, t) => { const a = M('s6_04', 'defait'); if (t < a - .3 || t > S_fin('s6')) return; pancarteNPD(c, W * .7, lerp(-200, 420, easeOut((t - a) / .6)), 1.2, -.1); });
    },
    fiche: { prenom: 'GISÈLE', ligne: 'QUELQUES MINUTES\nDEBOUT', val: .15 },
  });
}

// ===================================================================== 5. DORIAN, le grand dauphin
const DEC_MER_NUIT = { mer: ['#1a3a6a', '#0a1030'], sol: ['#2a3a5a', '#0e1a30'], teinte: 'rgba(10,20,60,.2)' };
const etatDorian = (t) => { const [n] = cycle(t, 6), a = t * .35; return { dx: Math.cos(a) * 380, dy: Math.sin(a) * 80, sens: -Math.sin(a) >= 0 ? 1 : -1, ferme: n % 2 ? 1 : 0, souffle: fen(cycle(t, 11)[1], .8, .95, .03) }; };
function secDorian() {
  return sectionAnimal({ sid: 's5', num: 5, prenom: 'Dorian', espece: 'grand dauphin  ·  tous les océans  ·  dort à moitié', ancre: 'dauphin', decor: ['mernuit', DEC_MER_NUIT], X: 960, Y: 520, S: 1.1, cote: 'g', ambiance: 'ocean',
    dessin: (c, x, y, s, o, t, T) => { const E = etatDorian(t), a = o.act > .5; c.save(); c.translate(x + (a ? E.dx * o.act : 0), y + (a ? E.dy * o.act : 0)); if (a && E.sens < 0) c.scale(-1, 1); dauphin(c, 0, 0, s, { ...o, t, ferme: Math.max(o.ferme, a ? E.ferme : fen(t, T.moitie, T.moitie + 4, .2)), souffle: Math.max(a ? E.souffle : 0, fen(t, T.event, T.event + 3, .3)), bonnet: fen(t, T.bonnet, S_fin('s5') + 1, .3) }); c.restore(); },
    monde: (c, t, T) => { c.fillStyle = 'rgba(255,255,230,.12)'; c.fillRect(0, 0, W, 40); for (let i = 0; i < 3; i++) dauphin(c, 300 + i * 600 + Math.sin(t * .3 + i) * 80, 260 + (i % 2) * 60, .35, { t: t + i }); },
    jeu: [['s5_00', 'souriant', 1.6, 'fier'], ['s5_01', 'ennuyeux', 1.6, 'dort'], ['s5_03', 'verite', 1.6, 'clin']],
    gags: (C, T) => {
      T.moitie = M0('s5_00', 'moitie'); T.event = M('s5_01', 'event'); T.bonnet = M('s5_04', 'demi');
      v(C, 's5_00', 'noie', '#1a3a6a', (c, d) => { dauphin(c, 320, 260, .5, { t: d, ferme: 1 }); fleche(c, 320, 120, 320, 380, 1, ROUGE); lbl(c, 'GLOU GLOU', 320, 70, 36, '#fff', '#1a3a6a'); }, 'g', 'S\'IL S\'ENDORT, IL SE NOIE');
      v(C, 's5_01', 'volontaire', '#bfe4ff', (c, d) => { plein(c, '#fff'); c.beginPath(); c.roundRect(120, 120, 400, 180, 20); remplir(c); lbl(c, 'RESPIRATION :', 320, 170, 32); lbl(c, 'MANUELLE', 320, 240, 46, ROUGE); }, 'g', 'CHAQUE RESPIRATION EST VOLONTAIRE');
      v(C, 's5_01', 'films', '#1a1a2a', (c, d) => { tele(c, 320, 230, 1.2, d); lbl(c, 'INSPIRE… EXPIRE…', 320, 380, 30, JAUNE, '#1a1a2a'); }, 'g', 'MÊME PENDANT LES FILMS');
      v(C, 's5_02', 'cerveau', '#2a2a4a', (c, d) => { const k = Math.floor(d / 1.6) % 2; for (const sg of [-1, 1]) { const on = (sg > 0) === !!k; plein(c, on ? '#f0a0b0' : '#6a5a8a'); c.beginPath(); c.ellipse(320 + sg * 75, 220, 80, 110, 0, 0, 7); remplir(c); lbl(c, on ? 'ÉVEILLÉ' : 'ZZZ', 320 + sg * 75, 220, 28, on ? BRUN : '#cfe6ff', on ? '#f0a0b0' : '#6a5a8a'); } }, 'g', 'LA MOITIÉ DU CERVEAU DORT');
      v(C, 's5_02', 'colocataires', '#2a2a4a', (c, d) => { bonhomme(c, 200, 400, .35, { animal: 'chat', haut: '#5a8ad8', bas: '#2a2a3a', yeux: 'fermes' }); bonhomme(c, 440, 400, .35, { animal: 'chien', haut: '#e0a020', bas: '#2a2a3a', yeux: 'ouverts' }); lbl(c, 'NUIT', 200, 80, 30, '#cfe6ff', '#2a2a4a'); lbl(c, 'JOUR', 440, 80, 30, JAUNE, '#2a2a4a'); }, 'g', 'DEUX COLOCATAIRES DANS UN CRÂNE');
      v(C, 's5_03', 'requins', '#1a3a6a', (c, d) => { dauphin(c, 220, 220, .4, { t: d, ferme: 0 }); plein(c, '#7a8a9a'); c.beginPath(); c.moveTo(560 - d * 30, 400); c.lineTo(600 - d * 30, 300); c.lineTo(640 - d * 30, 400); c.closePath(); remplir(c); }, 'g', 'UN ŒIL SUR LES REQUINS');
    },
    fiche: { prenom: 'DORIAN', ligne: 'UNE DEMI-CHAMBRE\n(UN ŒIL OUVERT)', val: .5 },
  });
}

// ===================================================================== 4. BORIS, l'ours brun
const DEC_NEIGE = { ciel: ['#8aa0c0', '#d8e4f0'], horizon: 660, arbres: ['sapin', 12, '#2a4a3a'], collines: ['#b8c8d8', 3], sol: ['#f4f8ff', '#c8d4e8'], neige: 1, flocons: .3 };
function activiteBoris(c, t, k) { if (k <= 0) return; c.save(); c.globalAlpha = k; for (let i = 0; i < 3; i++) { const q = (t * .4 + i / 3) % 1; rond(c, 1280 + q * 60, 760 - q * 120, 10 + q * 20, `rgba(255,255,255,${.7 * (1 - q)})`); } c.restore(); }
function secBoris() {
  return sectionAnimal({ sid: 's4', num: 4, prenom: 'Boris', espece: 'ours brun  ·  forêts du Nord  ·  tout l\'hiver', ancre: 'ourson', decor: ['neige', DEC_NEIGE], X: 900, Y: GSOL, S: 1.1, cote: 'g', ambiance: 'hiver',
    dessin: (c, x, y, s, o, t, T) => { const debout = fen(t, T.printemps, T.baies + 1, .6), sort = fen(t, T.baies, S_fin('s4') + 1, .5); ourson(c, x + sort * 300, y, s, { ...o, t, boule: 1 - Math.max(debout, sort), ferme: Math.max(o.ferme, 1 - Math.max(debout, sort)), maigre: debout, ceinture: fen(t, T.printemps, T.regime + 3, .3), marche: sort ? t * 6 : 0 }); },
    activite: (c, t, T, k) => activiteBoris(c, t, k),
    monde: (c, t, T) => { plein(c, '#5a3a24'); c.beginPath(); c.moveTo(400, GSOL + 40); c.quadraticCurveTo(900, 300, 1500, GSOL + 40); c.closePath(); remplir(c); c.fillStyle = '#2a1a10'; c.beginPath(); c.moveTo(500, GSOL + 40); c.quadraticCurveTo(900, 420, 1400, GSOL + 40); c.closePath(); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.moveTo(380, GSOL - 10); c.quadraticCurveTo(900, 260, 1520, GSOL - 10); c.quadraticCurveTo(900, 320, 380, GSOL - 10); c.fill();
      if (t > T.baies - 1) { for (let i = 0; i < 3; i++) { trace(c, ell(1600 + i * 90, GSOL - 60, 80, 70), '#3a7a3a', 5); for (let j = 0; j < 4; j++) rond(c, 1570 + i * 90 + j * 20, GSOL - 80 + (j % 2) * 30, 10, '#c02a4a'); } } },
    jeu: [['s4_00', 'saison', 1.6, 'dort'], ['s4_02', 'heures', 1.6, 'dort']],
    gags: (C, T) => {
      T.printemps = M('s4_03', 'printemps'); T.regime = M('s4_03', 'regime'); T.baies = M('s4_04', 'forme');
      v0(C, 's4_00', 'mars', '#d8e4f0', (c, d) => { calendrier(c, 320, 210, 1.2, ['NOVEMBRE', 'DÉCEMBRE', 'JANVIER', 'FÉVRIER', 'MARS'][Math.min(4, Math.floor(d * 2))]); }, 'g', 'IL N\'A PAS BOUGÉ');
      v(C, 's4_00', 'griffes', '#d8e4f0', (c, d) => { c.save(); c.translate(320, 260); c.scale(2.5, 2.5); trace(c, ell(0, 0, 60, 34), '#8a5a32', 4); for (let i = 0; i < 5; i++) { c.strokeStyle = '#e8dcc0'; c.lineWidth = 5; c.beginPath(); c.moveTo(-36 + i * 18, 24); c.quadraticCurveTo(-30 + i * 18, 50, -40 + i * 18, 60); c.stroke(); } c.restore(); }, 'g', 'DES GRIFFES IMPRESSIONNANTES');
      v(C, 's4_00', 'ete', '#fff4c8', (c, d) => { soleil(c, 160, 160, 60, d, true); lbl(c, 'ÉTÉ : MANGER', 420, 140, 34, '#c8502a'); lbl(c, 'HIVER : DORMIR', 420, 280, 34, '#3a4a9a'); }, 'g', 'UN EMPLOI DU TEMPS SIMPLE');
      C.cpt(M('s4_01', 'sept') - .1, 0, 7, ' MOIS', W * .3, 300, 150, 'd\'hibernation', M('s4_01', 'coeur') - .2);
      C.cpt(M('s4_01', 'quarante') - .1, 40, 8, '', W * .3, 300, 150, 'battements par minute', F('s4_01') + .4);
      C.lst(M('s4_02', 'mange') - .1, [['MANGER', M('s4_02', 'mange'), false], ['BOIRE', M('s4_02', 'boit'), false], ['TOILETTES', M('s4_02', 'toilettes'), false]], 420, 220, 'PENDANT DES MOIS', M('s4_02', 'corps') - .2);
      v(C, 's4_02', 'voiture', '#e8f0f8', (c, d) => { voiture(c, 320, 300, .9, d, false); bonhomme(c, 330, 230, .2, { animal: 'lapin', haut: '#e04a4a', bas: '#2a2a3a', bouche: 'o', yeux: 'ronds', sueur: 1 }); lbl(c, 'ENCORE LOIN ?', 320, 70, 36, ROUGE); }, 'g', 'TOI, EN VOITURE');
      v(C, 's4_03', 'regime', '#f4ecd8', (c, d) => { ourson(c, 180, 380, .35, { t: d, boule: 1 }); fleche(c, 300, 260, 380, 260, 1, BRUN); ourson(c, 470, 380, .28, { t: d, maigre: 1, ceinture: 1 }); lbl(c, 'RÉGIME SOMMEIL', 320, 70, 34, '#2a8a3a'); }, 'g', 'LE RÉGIME LE PLUS SIMPLE');
      v(C, 's4_03', 'petits', '#2a1a10', (c, d) => { ourson(c, 260, 380, .4, { t: d, boule: 1 }); for (let i = 0; i < 2; i++) { trace(c, ell(420 + i * 60, 360, 34, 24), '#8a5a32', 4); rond(c, 444 + i * 60, 352, 4, '#1a1008'); } emo(c, 'coeurs', 420, 200, 70, d); }, 'g', 'DES BÉBÉS EN PLEIN HIVER');
      C.add((c, t) => { const a = M('s4_04', 'menage'); if (t < a - .3 || t > S_fin('s4')) return; pancarteNPD(c, W * .72, lerp(-200, 420, easeOut((t - a) / .6)), 1.2, .08, 'RÉSERVÉ À VIE'); });
    },
    fiche: { prenom: 'BORIS', ligne: 'TOUT L\'HIVER\n(SANS TOILETTES)', val: 1.2 },
  });
}

// ===================================================================== 3. KARINE, le koala
const DEC_EUCA = { ciel: ['#a8d0e8', '#f0f8f0'], horizon: 700, arbres: ['tropical', 9, '#6a9a7a'], collines: ['#9ab8a0', 3], sol: ['#b8a870', '#8a7a4a'], herbes: ['#9a9a5a', '#b8b06a'] };
const etatKarine = (t) => { const [n, p] = cycle(t, 11); return { eveil: fen(p, .5, .95, .06), mache: fen(p, .52, .72, .04), gratte: fen(p, .74, .92, .05) }; };
function secKarine() {
  const Y = 640;
  return sectionAnimal({ sid: 's3', num: 3, prenom: 'Karine', espece: 'koala  ·  forêts d\'eucalyptus d\'Australie  ·  vingt heures par jour', ancre: 'koala', decor: ['euca', DEC_EUCA], X: 980, Y, S: 1.2, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => { const E = etatKarine(t), a = o.act; koala(c, x, y, s, { ...o, t, ferme: Math.max(o.ferme, a * (1 - E.eveil), fen(t, T.dort, T.dort + 4, .3)), mache: Math.max(a * E.mache, fen(t, T.mache, T.mache + 6, .3)), gratte: Math.max(a * E.gratte, fen(t, T.gratte, S_fin('s3'), .4)), bave: a * (1 - E.eveil), fete: fen(t, T.fete, T.faux + 1, .3) }); if (a * (1 - E.eveil) > .5) emote(c, 'zzz', x + 120 * s, y - 330 * s, 50 * s, t, 1); },
    monde: (c, t, T) => { plein(c, '#c8c0b0'); c.beginPath(); c.moveTo(880, H + 20); c.lineTo(920, 0); c.lineTo(1040, 0); c.lineTo(1080, H + 20); c.closePath(); remplir(c); c.beginPath(); c.moveTo(1040, 700); c.quadraticCurveTo(1300, 560, 1700, 420); c.lineTo(1710, 460); c.quadraticCurveTo(1300, 610, 1060, 760); c.closePath(); remplir(c); for (let i = 0; i < 8; i++) { c.save(); c.translate(1300 + i * 60, 520 - i * 14); c.rotate(.9 + (i % 2) * .4); trace(c, ell(40, 0, 50, 12), '#7aa08a', 4); c.restore(); } },
    jeu: [['s3_00', 'peluche', 1.6, 'fier'], ['s3_03', 'econome', 1.6, 'fier']],
    gags: (C, T) => {
      T.dort = M0('s3_00', 'demain'); T.mache = M('s3_02', 'eucalyptus'); T.fete = M('s3_03', 'drogues'); T.faux = M('s3_03', 'faux'); T.gratte = M('s3_04', 'bouger');
      C.eti(M0('s3_00', 'demain') - .1, 'À FAIRE : DEMAIN', W * .5, 160, M('s3_00', 'numero'));
      v(C, 's3_00', 'peluche', '#f4ecf8', (c, d) => { koala(c, 220, 380, .5, { t: d, ferme: 1 }); c.save(); c.translate(460, 380); c.scale(.4, .4); koala(c, 0, 0, 1, { t: 0 }); c.restore(); lbl(c, 'VRAI', 220, 60, 30); lbl(c, 'PELUCHE', 460, 60, 30); emo(c, '?', 340, 200, 60, d); }, 'g', 'LEQUEL EST LA PELUCHE ?');
      v(C, 's3_01', 'vingt', '#2a2a4a', (c, d) => { horloge24(c, 320, 210, 160, 4 / 24); }, 'g', '20 HEURES DE SOMMEIL');
      v(C, 's3_01', 'gratter', '#f4ecd8', (c, d) => { ['MANGER', 'SE DÉPLACER', 'SE GRATTER'].forEach((w, i) => { lbl(c, w, 320, 100 + i * 100, 40, i === 1 ? '#8a8a8a' : BRUN); if (i === 1) X(c, 320, 200, 50, pop(d, .8)); }); }, 'g', '4 HEURES POUR TOUT LE RESTE');
      v(C, 's3_02', 'toxiques', '#f0f8f0', (c, d) => { for (let i = 0; i < 3; i++) { c.save(); c.translate(160 + i * 160, 200); c.rotate(.3); trace(c, ell(0, 0, 70, 22), '#7aa08a', 5); c.restore(); } plein(c, JAUNE); c.beginPath(); c.moveTo(320, 260); c.lineTo(400, 390); c.lineTo(240, 390); c.closePath(); remplir(c); lbl(c, '!', 320, 350, 50); }, 'g', 'DES FEUILLES TOXIQUES');
      v(C, 's3_02', 'digerer', '#f4ecd8', (c, d) => { horloge(c, 200, 210, 120, d * 6); koala(c, 470, 380, .35, { t: d, mache: 1 }); }, 'g', 'DES HEURES DE DIGESTION');
      C.tam(T.faux, 'FAUX', W * .5, H * .4, T.faux + 2.4, ROUGE, -.1, 110);
      v(C, 's3_03', 'rien', '#f4ecd8', (c, d) => { plein(c, '#fff'); c.beginPath(); c.roundRect(140, 80, 360, 260, 20); remplir(c); lbl(c, 'REVENUS : 2 €', 320, 150, 34, '#2a8a3a'); lbl(c, 'DÉPENSES : 2 €', 320, 250, 34, ROUGE); }, 'g', 'UN BUDGET SERRÉ', 2);
      C.add((c, t) => { const a = M('s3_04', 'reveillee'); if (t < a - .3 || t > S_fin('s3')) return; pancarteNPD(c, W * .7, lerp(-200, 420, easeOut((t - a) / .6)), 1.2, -.08); });
    },
    fiche: { prenom: 'KARINE', ligne: 'VINGT HEURES\nPAR JOUR', val: 1.25 },
  });
}

// ===================================================================== 2. LÉON, le loir
const DEC_HETRES = { ciel: ['#e8b880', '#f8e8c8'], horizon: 680, arbres: ['feuillu', 12, '#c8702a'], collines: ['#c8a060', 3], sol: ['#a8784a', '#6a4a2a'] };
const etatLeon = (t) => { const [n, p] = cycle(t, 5); return { mange: p < .7 ? 1 : 0, saut: fen(p, .75, .95, .04) }; };
function activiteLeon(c, t, k) { const E = etatLeon(t); if (k <= 0) return; c.save(); c.globalAlpha = k; for (let i = 0; i < 7; i++) trace(c, lisse([[-14, 0], [0, -18], [14, 0], [0, 10]].map(([a, b]) => [a + 1240 + (i % 4) * 34, b + GSOL - 8 - Math.floor(i / 4) * 22])), '#a0703a', 4); c.restore(); }
function secLeon() {
  return sectionAnimal({ sid: 's2', num: 2, prenom: 'Léon', espece: 'loir  ·  forêts d\'Europe  ·  plus de la moitié de l\'année', ancre: 'loir', decor: ['hetres', DEC_HETRES], X: 960, Y: GSOL, S: 1.6, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => { const E = etatLeon(t), terre = fen(t, T.enterre, T.grenier - .5, .6), fin = fen(t, T.trou, S_fin('s2') + 1, .5), boule = Math.max(terre, fin, fen(t, T.grenier, T.grenier + 6, .4)); loir(c, x, y - E.saut * o.act * 40, s, { ...o, t, gras: Math.max(fen(t, T.gras, T.trou, .8), .2), mange: Math.max(o.act * E.mange, fen(t, T.gras - 2, T.gras + 6)), boule, ferme: Math.max(o.ferme, boule) }); if (boule > .5) emote(c, 'zzz', x + 80 * s, y - 160 * s, 40 * s, t, 1); },
    activite: (c, t, T, k) => activiteLeon(c, t, k),
    monde: (c, t, T) => { for (let i = 0; i < 30; i++) feuille(c, hash(i) * W, GSOL - 60 + hash(i + 3) * 160, 1.6, i, ['#c0642a', '#e0a040', '#8a4a2a'][i % 3]); const k = Math.max(fen(t, T.enterre, T.grenier - .5, .6), fen(t, T.trou, S_fin('s2') + 1, .5)); if (k > 0) { c.save(); c.globalAlpha = k; c.fillStyle = 'rgba(60,40,20,.85)'; c.beginPath(); c.ellipse(960, GSOL - 60, 340, 220, 0, 0, 7); c.fill(); c.restore(); }
      if (t > T.grenier - .5 && t < T.grenier + 7) { c.save(); const a = t * 1.2; const g = c.createRadialGradient(960 + Math.sin(a) * 400, 700, 10, 960 + Math.sin(a) * 400, 700, 220); g.addColorStop(0, 'rgba(255,250,200,.6)'); g.addColorStop(1, 'rgba(255,250,200,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore(); plein(c, '#c8a060'); c.beginPath(); c.rect(1300, GSOL - 200, 220, 200); c.rect(1340, GSOL - 360, 180, 160); remplir(c); } },
    jeu: [['s2_01', 'loin', 1.6, 'fier'], ['s2_03', 'dort', 1.6, 'dort']],
    gags: (C, T) => {
      T.gras = M('s2_01', 'goinfre'); T.enterre = M('s2_01', 'enterre'); T.trou = M('s2_04', 'antiquite'); T.grenier = M('s2_03', 'greniers');
      C.eti(M0('s2_00', 'loir') - .2, '« DORMIR COMME UN LOIR »', W * .5, 160, M0('s2_00', 'original') + 1);
      v(C, 's2_00', 'ecureuil', '#f8e8c8', (c, d) => { loir(c, 320, 380, .9, { t: d, ferme: .7 }); emo(c, 'zzz', 380, 160, 70, d); }, 'g', 'UN ÉCUREUIL ENDORMI ?');
      v(C, 's2_01', 'glands', '#f8e8c8', (c, d) => { for (let i = 0; i < Math.min(9, Math.floor(d * 5)); i++) { c.save(); c.translate(120 + (i % 5) * 90, 200 + Math.floor(i / 5) * 100); trace(c, ell(0, 0, 26, 34), '#a0703a', 5); trace(c, ell(0, -26, 30, 14), '#6a4a2a', 4); c.restore(); } lbl(c, 'GLANDS · FAÎNES · FRUITS', 320, 380, 28); }, 'g', 'IL SE GOINFRE');
      v(C, 's2_01', 'mai', '#2a2a3a', (c, d) => { const m = ['SEPT.', 'OCT.', 'NOV.', 'DÉC.', 'JANV.', 'FÉV.', 'MARS', 'AVRIL', 'MAI']; for (let i = 0; i < 9; i++) { const on = i < d * 4; plein(c, on ? '#3a4a9a' : '#5a5a6a'); c.beginPath(); c.rect(40 + (i % 3) * 190, 30 + Math.floor(i / 3) * 120, 170, 100); remplir(c); lbl(c, on ? 'ZZZ' : m[i], 125 + (i % 3) * 190, 80 + Math.floor(i / 3) * 120, 30, on ? '#cfe6ff' : '#fff', on ? '#3a4a9a' : '#5a5a6a'); } }, 'g', 'DE SEPTEMBRE À MAI');
      C.cpt(M('s2_02', 'onze') - .1, 0, 11, ' MOIS', W * .3, 300, 150, 'd\'hibernation', M('s2_02', 'onze', 2) + 1.5);
      v(C, 's2_02', 'non', '#f8e8c8', (c, d) => { plein(c, '#6a4a2a'); c.beginPath(); c.rect(0, 280, 640, 140); remplir(c); c.fillStyle = '#2a1a10'; c.beginPath(); c.ellipse(320, 280, 90, 30, 0, 0, 7); c.fill(); const k = Math.sin(clamp(d / 1.8) * Math.PI); loir(c, 320, 300 - k * 90, .5, { t: d }); if (k > .6) lbl(c, '« NON. »', 500, 100, 44, ROUGE); }, 'g', 'IL REGARDE DEHORS…');
      v(C, 's2_03', 'colocataire', '#2a2420', (c, d) => { for (let i = 0; i < 3; i++) { plein(c, '#c8a060'); c.beginPath(); c.rect(80 + i * 170, 220, 150, 140); remplir(c); } loir(c, 320, 210, .35, { t: d, boule: 1 }); emo(c, 'zzz', 360, 80, 50, d); }, 'g', 'LE COLOCATAIRE IDÉAL');
      C.add((c, t) => { const a = M('s2_04', 'precise'); if (t < a - .3 || t > S_fin('s2')) return; pancarteNPD(c, W * .7, lerp(-200, 420, easeOut((t - a) / .6)), 1.2, .08, 'RÉVEIL : AU PRINTEMPS'); });
    },
    fiche: { prenom: 'LÉON', ligne: 'PLUS DE LA MOITIÉ\nDE L\'ANNÉE', val: 1.3 },
  });
}

// ===================================================================== 1. BASILE, la petite chauve-souris brune
const DEC_GROTTE = { interieur: ['#1a1414', '#0e0a0a'], sol: ['#3a3028', '#1a1410'], teinte: 'rgba(20,10,30,.2)' };
const etatBasile = (t) => { const [n, p] = cycle(t, 14); return { vol: fen(p, .6, .85, .02), dx: Math.sin((p - .6) / .25 * Math.PI * 2) * 400, dy: Math.sin((p - .6) / .25 * Math.PI) * 300 }; };
function activiteBasile(c, t, k) { if (k <= 0) return; c.save(); c.globalAlpha = k; for (let i = 0; i < 4; i++) mouche(c, 400 + i * 380 + Math.sin(t * 2 + i) * 60, 600 + Math.cos(t * 3 + i) * 80, 1.2, t); c.restore(); }
function secBasile() {
  const Y = 160;
  return sectionAnimal({ sid: 's1', num: 1, prenom: 'Basile', espece: 'petite chauve-souris brune  ·  Amérique du Nord  ·  vingt heures, la tête en bas', ancre: 'pipistrelle', decor: ['grotte', DEC_GROTTE], X: 960, Y, S: 1.8, cote: 'g', ambiance: 'abysses',
    dessin: (c, x, y, s, o, t, T) => { const E = etatBasile(t), a = o.act, vo = Math.max(a * E.vol > .5 ? 1 : 0, fen(t, T.chasse, T.chasse + 7, .2)); pipistrelle(c, x + (vo && a * E.vol > .5 ? E.dx : 0) + (vo && !(a * E.vol > .5) ? Math.sin(t * 1.5) * 400 : 0), y + (vo ? 300 + (a * E.vol > .5 ? E.dy : Math.cos(t * 2) * 100) : 0), s, { ...o, t, vol: vo, cri: vo, enveloppe: 1 - fen(t, T.pieds, T.pieds + 6, .4), ferme: Math.max(o.ferme, vo ? 0 : a), bonnet: fen(t, T.bonnet, S_fin('s1') + 1, .3), rosee: fen(t, T.hiver, T.hiver + 7, .5) }); if (!vo && a > .5) emote(c, 'zzz', x + 60, y + 340, 60, t, 1); },
    activite: (c, t, T, k) => activiteBasile(c, t, k),
    monde: (c, t, T) => { c.fillStyle = '#2a2020'; c.beginPath(); c.moveTo(0, 0); c.lineTo(W, 0); c.lineTo(W, 160); for (let x = W; x > 0; x -= 120) c.lineTo(x - 60, 160 + (x % 240 ? 40 : 10)); c.closePath(); c.fill(); for (let i = 0; i < 8; i++) if (Math.abs(160 + i * 230 - 960) > 200) pipistrelle(c, 160 + i * 230, 170, 1.1, { t: t + i, ferme: 1 }); },
    jeu: [['s1_00', 'sommeil', 1.6, 'fier'], ['s1_02', 'champion', 1.6, 'fier'], ['s1_04', 'reveil', 1.6, 'dort']],
    gags: (C, T) => {
      T.chasse = M('s1_02', 'chasse'); T.pieds = M('s1_03', 'pieds'); T.hiver = M('s1_04', 'hiver'); T.bonnet = M('s1_05', 'travaille');
      v(C, 's1_00', 'euros', '#f4ecd8', (c, d) => { rond(c, 200, 220, 120, '#d8b040'); lbl(c, '2 €', 200, 220, 70, '#8a6a10', '#d8b040'); pipistrelle(c, 470, 60, .9, { t: d, ferme: 1 }); }, 'g', 'PLUS LÉGER QU\'UNE PIÈCE');
      v(C, 's1_01', 'vingt', '#2a2a4a', (c, d) => { horloge24(c, 320, 210, 160, 4 / 24, 'ZZZ', 'CHASSE'); }, 'g', 'VINGT HEURES PAR JOUR');
      v(C, 's1_01', 'dimanche', '#f4ecd8', (c, d) => { canape(c, 320, 360, .9); bonhomme(c, 320, 330, .3, { animal: 'chat', haut: '#3a8ad8', bas: '#2a2a3a', yeux: 'fermes' }); lbl(c, 'DIMANCHE : 12 H', 320, 70, 34, '#3a4a9a'); lbl(c, 'BASILE : 20 H', 320, 140, 34, ROUGE); }, 'g', 'MÊME TOI, LE DIMANCHE');
      C.cpt(M('s1_02', 'centaines') - .1, 0, 600, ' INSECTES', W * .3, 300, 120, 'en une soirée', M('s1_02', 'travaille') - .1);
      v(C, 's1_03', 'tendons', '#f4ecd8', (c, d) => { c.save(); c.translate(320, 120); c.scale(3, 3); c.strokeStyle = T2; c.lineWidth = 4; for (const dx of [-14, 14]) { c.beginPath(); c.moveTo(dx, 0); c.lineTo(dx, 40); c.stroke(); c.beginPath(); c.arc(dx, 6, 9, Math.PI, Math.PI + Math.PI * clamp(d / 1.2)); c.stroke(); } c.restore(); lbl(c, 'VERROUILLÉ', 320, 360, 40, '#2a8a3a'); }, 'g', 'DES PIEDS QUI SE VERROUILLENT');
      v(C, 's1_03', 'branche', '#bfe4ff', (c, d) => { plein(c, '#6a4a2a'); c.beginPath(); c.rect(80, 120, 480, 24); remplir(c); const k = clamp((d - .6) / .8); bonhomme(c, 320, 140 + 300 + k * 200, .3, { animal: 'chat', haut: '#3a8ad8', bas: '#2a2a3a', yeux: k > 0 ? 'ronds' : 'fermes', bouche: k > 0 ? 'o' : 'sourire' }); }, 'g', 'TOI, TU TOMBES');
      C.cpt(M('s1_04', 'centaines') - .1, 400, 20, '', W * .3, 300, 150, 'battements par minute', M('s1_04', 'vingt') - .2);
      C.add((c, t) => { const a = M('s1_05', 'dormir'); if (t < a - .3 || t > S_fin('s1')) return; pancarteNPD(c, W * .7, lerp(1300, 520, easeOut((t - a) / .6)), 1.3, Math.PI + .08); });
    },
    fiche: { prenom: 'BASILE', ligne: 'VINGT HEURES\nLA TÊTE EN BAS', val: 1.3 },
  });
}

// ===================================================================== CONCLUSION
function secConclusion() {
  return conclusionType({
    decor: ['couloir', { interieur: ['#2a2a5a', '#1a1a3a'], sol: ['#6a2a3a', '#3a1a2a'] }],
    fond: (c, t) => { pancarteBuffet(c, W / 2, 130, 1, 'HÔTEL SUPER-BÊTES · CHUT !'); for (let i = 0; i < 6; i++) { const x = W / 2 + (i - 2.5) * 300; plein(c, '#7a4a2a'); c.beginPath(); c.rect(x - 100, 360, 200, 420); remplir(c); rond(c, x + 70, 580, 10, '#d8b040'); pancarteNPD(c, x + 30, 520, .45, .05); } },
    dessins: [(c, x, y, s, t, o) => girafe(c, x - 40, y, .26 * s, o), (c, x, y, s, t, o) => dauphin(c, x, y - 60, .38 * s, { ...o, ferme: 1, bonnet: 1 }), (c, x, y, s, t, o) => ourson(c, x - 20, y, .34 * s, { ...o, boule: 1 }), (c, x, y, s, t, o) => koala(c, x, y, .4 * s, { ...o, ferme: 1 }), (c, x, y, s, t, o) => loir(c, x - 10, y, .6 * s, { ...o, boule: 1 }), (c, x, y, s, t, o) => { plein(c, '#5a4a3a'); c.beginPath(); c.rect(x - 60, y - 230, 120, 12); remplir(c); pipistrelle(c, x, y - 218, .6 * s, { ...o, ferme: 1 }); }],
    noms: ['Gisèle', 'Dorian', 'Boris', 'Karine', 'Léon', 'Basile'], y: 900, pas: 300, echelles: [1.2, 1.2, 1.2, 1.2, 1.2, 1.2],
    commentaire: 'Moi : Karine.', tampon: 'POSE TON TÉLÉPHONE. ET VA DORMIR.',
    gags: (C, T, S) => {
      C.tam(M('sconclusion_00', 'personne'), 'PAS DE PETIT DÉJEUNER', W * .5, H * .4, M('sconclusion_01', 'lecon') - .2, '#6a3aa0');
      C.mot(M('sconclusion_01', 'paresse'), 'PAS DE LA PARESSE', 'économiser l\'énergie, survivre aux saisons', '#9fb0ff', F('sconclusion_01') + .3);
      C.tam(M('sconclusion_03', 'semaine'), 'À SUIVRE : LES BRUYANTS', W * .5, H * .42, S.fin, ROUGE, -.06, 56);
    },
  });
}

monter({ s0: secOuverture(), s6: secGisele(), s5: secDorian(), s4: secBoris(), s3: secKarine(), s2: secLeon(), s1: secBasile(), sconclusion: secConclusion() },
  { s6: ['N°6', 'GISÈLE'], s5: ['N°5', 'DORIAN'], s4: ['N°4', 'BORIS'], s3: ['N°3', 'KARINE'], s2: ['N°2', 'LÉON'], s1: ['N°1', 'BASILE'], sconclusion: ['', 'BONNE NUIT'] });
