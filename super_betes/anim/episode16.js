// Saison 2, épisode 8 « Les Malins » : le Grand Examen de l'Académie Super-Bêtes. Chaque gag est calé sur un mot de la narration (saison.js).
const TRANSITION = { couleur: ['#3a6ad8', '#14246a'], mot: 'EXAMEN', fin: 'DIPLÔMÉS', bandeau: 'ACADÉMIE SUPER-BÊTES · GRAND EXAMEN DE FIN DE SAISON' };
const FICHE_S2 = { entete: 'COPIE D\'EXAMEN', couleur: '#3a5ab0', champ: 'ÉPREUVE', jauge: 'MALICE', tampon: 'REÇU AVEC MENTION', tamponCouleur: '#c03a3a' };
Object.assign(ANCRES, { abigail: [86, -116, 30], archer: [70, -22, 35], ratR: [140, -108, 30], goffin: [32, -258, 35], chimpanze: [40, -294, 45], corbeauC: [76, -188, 30] });
// le diplôme qui tombe : « REÇU AVEC MENTION »
const recu = (C, a, b, txt = 'REÇU AVEC MENTION', x = W * .72, y = 380) => { son('tampon', a + .5, .5); C.add((c, t) => { if (t < a - .3 || t > b) return; c.save(); c.translate(x, lerp(-260, y, easeOut((t - a) / .6))); c.rotate(-.05); plein(c, '#fffaf0'); c.beginPath(); c.rect(-160, -110, 320, 220); remplir(c); c.strokeStyle = '#c8a030'; c.lineWidth = 6; c.strokeRect(-140, -90, 280, 180); titre(c, 'DIPLÔME', 0, -54, 34, { couleur: '#3a5ab0', contour: '#fffaf0', ombre: false }); rond(c, 110, 60, 26, ROUGE); c.rotate(-.15); titre(c, txt, -10, 30, txt.length > 14 ? 24 : 32, { couleur: '#c03a3a', contour: '#fffaf0', ombre: false }); c.restore(); }); };
// salle d'examen
function salleExamen(c, tableau = '') {
  c.fillStyle = '#e8e0cc'; c.fillRect(0, 0, W, H); c.fillStyle = 'rgba(255,255,255,.25)'; for (let x = 0; x < W; x += 120) c.fillRect(x, 0, 60, 760);
  plein(c, '#2a4a3a'); c.beginPath(); c.rect(420, 90, 1080, 380); remplir(c); c.strokeStyle = '#8a6a4a'; c.lineWidth = 14; c.strokeRect(420, 90, 1080, 380);
  if (tableau) titre(c, tableau, W / 2, 280, 110, { couleur: '#f4f4ec', contour: '#2a4a3a', ombre: false });
  horloge(c, 1700, 170, 70, 0);
  plein(c, '#a88a60'); c.beginPath(); c.rect(0, 760, W, 320); remplir(c);
}

// ===================================================================== OUVERTURE
function secOuverture() {
  const S = TL.S.s0, C = Calques();
  const T = { candidat: M('s0_00', 'candidat'), question: M('s0_00', 'question'), tours: M('s0_00', 'tours'), oublie: M('s0_00', 'oublie'), blanche: M('s0_00', 'blanche'), corentin: M('s0_01', 'corentin'), outil: M('s0_01', 'outil'), etagere: M('s0_01', 'etagere'), malins: M('s0_02', 'malins'), feuille: M('s0_02', 'feuille'), bienvenue: M('s0_02', 'bienvenue') };
  C.eti(T.candidat - .1, 'LE CANDIDAT NORMAL', W * .5, 160, T.tours);
  C.tam(T.blanche, 'COPIE BLANCHE', W * .5, H * .4, T.corentin - .6, '#6a6a7a', -.06, 56);
  C.add((c, t) => { if (t > T.outil - .2 && t < T.etagere) ampoule(c, 1240, 330, .8, Math.sin(t * 8) > -.3); });
  vig(C, P('s0_01', 'etagere'), '#f4ecd8', (c, d) => { c.save(); c.translate(320, 260); c.rotate(pop(d, .6) * .5); plein(c, '#c8a070'); c.beginPath(); c.rect(-200, -14, 400, 28); remplir(c); c.restore(); for (let i = 0; i < 5; i++) rond(c, 180 + i * 50, 380 + Math.sin(i) * 10, 8, '#8a8a90'); lbl(c, 'NOTICE : 48 PAGES', 320, 90, 32, ROUGE); }, 'g', 'L\'ÉTAGÈRE RATÉE');
  C.eti(T.feuille - .1, 'SORTEZ UNE FEUILLE', W * .5, 160, T.bienvenue - .2);
  C.add((c, t) => titreS2(c, t, T.bienvenue, S.fin, 8, 'LES MALINS', '#ffe070'), true);
  son('cloche', T.candidat, .4); son('ding', T.question, .3); son('whoosh', T.tours, .4); son('tampon', T.blanche, .5); son('foret_jour', T.corentin - .5, .3); son('ding', T.outil, .5); son('fanfare', T.bienvenue, .45);
  return (c, t) => {
    if (t < T.corentin - .5) {
      salleExamen(c, 'QUESTION 1 : ?');
      for (const x of [300, 1620]) pupitre(c, x, 860, .6, t);
      plein(c, '#c8904a'); c.beginPath(); c.roundRect(760, 700, 400, 40, 10); remplir(c); c.beginPath(); c.rect(790, 740, 24, 220); c.rect(1106, 740, 24, 220); remplir(c);
      c.save(); c.translate(1040, 690); c.rotate(-.06); plein(c, '#fff'); c.beginPath(); c.rect(-70, -10, 140, 10); remplir(c); c.restore();
      const tour = clamp((t - T.tours) / 2.4) * Math.PI * 6;
      bocal(c, 900, 700, 1, t, tour + Math.sin(t) * .3, fen(t, T.oublie - .2, T.corentin, .3));
    } else {
      scene(c, t, { x: 0, y: 0, z: 1 }, 'foretcal', DEC_FORET_CAL, (c) => {
        plein(c, '#5a3a24'); c.beginPath(); c.rect(300, 730, 1000, 30); remplir(c);
        c.strokeStyle = T2; c.lineWidth = 90; c.beginPath(); c.moveTo(1400, 0); c.lineTo(1400, 1000); c.stroke(); c.strokeStyle = '#6a4a2a'; c.lineWidth = 76; c.stroke(); rond(c, 1366, 520, 22, '#1a1008');
        const k = clamp((t - T.corentin) / 3); const outil = t > T.outil - 1 ? (t > T.outil + 1 ? 'crochet' : 'droit') : 0;
        corbeauC(c, 900, 732, 1.5, { t, outil, ferme: clignement(t, 1), picore: outil === 'crochet' ? Math.abs(Math.sin(t * 2)) * .3 : 0 });
        if (t > T.outil + 2 && t < T.etagere) larve(c, 1290, 520 + Math.sin(t * 2) * 10, 1.4, t);
      });
    }
    C.dessine(c, t);
    noir(c, 1 - t / .6);
  };
}
const DEC_FORET_CAL = { ciel: ['#6aa89a', '#c8e0c0'], horizon: 720, arbres: ['tropical', 12, '#2a5a3a'], collines: ['#3a6a4a', 3], sol: ['#5a4a2a', '#3a2a1a'], brume: 'rgba(220,240,220,.3)' };

// ===================================================================== 6. ABIGAÏL, l'abeille
const DEC_RUCHE = { interieur: ['#d89a2a', '#a06a10'], sol: ['#c88a20', '#8a5a10'] };
function secAbigail() {
  return sectionAnimal({ sid: 's6', num: 6, prenom: 'Abigaïl', espece: 'abeille domestique  ·  partout dans le monde  ·  épreuve : dessiner une carte en dansant', ancre: 'abigail', decor: ['ruche', DEC_RUCHE], X: 860, Y: GSOL, S: 1.7, cote: 'g', ambiance: 'abeille',
    dessin: (c, x, y, s, o, t, T) => { const fr = Math.max(o.act ? fen(t % 8, 1, 6, .3) : 0, fen(t, T.danse0, T.danse0 + 4, .3), fen(t, T.fretille, T.carte + 2, .3)); const zig = fr ? Math.sin(t * 1.4) * 140 : 0; abigail(c, x + zig, y, s, { ...o, t, fretille: fr, marche: fr ? t * 9 : 0, pollen: 1, toque: fen(t, T.toque, S_fin('s6') + 1, .3) }); },
    monde: (c, t, T) => { rayonCire(c, -20, 0, W + 40, GSOL - 110); for (let i = 0; i < 4; i++) { const a = t * .4 + i * 1.6; abeille(c, 860 + Math.cos(a) * (360 + i * 40), GSOL - 160 - i * 40 + Math.sin(a * 2) * 20, .7, t + i, { regard: [Math.cos(a) > 0 ? -.5 : .5, 0] }); }
      if (t > T.balle - .3 && t < F('s6_03') + .5) { const u = clamp((t - T.balle) / 4); for (let k = 3; k > 0; k--) rond(c, 1450, GSOL - 30, k * 50, k % 2 ? '#e04a4a' : '#fff'); rond(c, lerp(1150, 1450, u), GSOL - 40, 20, '#3a8ad8'); abeille(c, lerp(1080, 1380, u), GSOL - 80, .6, t, {}); if (u >= 1) rond(c, 1450, GSOL - 110 - Math.sin(t * 3) * 6, 12, '#f4e060'); } },
    jeu: [['s6_00', 'sesame', 1.6, 'retrecit'], ['s6_03', 'foot', 1.6, 'fier']],
    gags: (C, T) => {
      T.danse0 = M0('s6_00', 'danse'); T.fretille = M('s6_01', 'fretillante'); T.carte = M('s6_01', 'carte'); T.balle = M('s6_03', 'balle'); T.toque = M('s6_04', 'minuscule');
      C.eti(M0('s6_00', 'adresse') - .1, 'ELLE DONNE UNE ADRESSE', W * .5, 160, M('s6_00', 'numero') - .2);
      C.cpt(M('s6_00', 'cerveau') - .1, 0, 1, ' MM³', W * .3, 300, 130, 'de cerveau (environ)', M('s6_00', 'pourtant'));
      v(C, 's6_01', 'soleil', '#bfe4ff', (c, d) => { soleil(c, 520, 90, 50, d); plein(c, '#e8b040'); c.beginPath(); c.roundRect(80, 300, 100, 100, 20); remplir(c); lbl(c, 'RUCHE', 130, 430, 24); for (let i = 0; i < 4; i++) fleurRouge(c, 460 + (i % 2) * 40, 380 - Math.floor(i / 2) * 30, .3, d); fleche(c, 180, 330, 440, 360, pop(d, .4), BRUN); c.strokeStyle = '#e0a020'; c.lineWidth = 4; c.setLineDash([10, 10]); c.beginPath(); c.moveTo(180, 330); c.lineTo(500, 110); c.stroke(); c.setLineDash([]); }, 'g', 'ANGLE = DIRECTION');
      C.lst(M('s6_01', 'direction') - .1, [['DIRECTION = FLEURS', M('s6_01', 'direction'), true], ['DURÉE = DISTANCE', M('s6_01', 'longtemps'), true]], 1300, 220, 'LA DANSE FRÉTILLANTE', M('s6_01', 'dit'));
      C.tam(T.carte, 'CARTE DESSINÉE AUX FESSES', W * .5, H * .3, F('s6_01') + .4, '#3a5ab0', -.05, 46);
      v(C, 's6_02', 'compter', '#f4ecd8', (c, d) => { [2, 3, 0].forEach((n, i) => { const x = 140 + i * 180; plein(c, '#fff'); c.beginPath(); c.rect(x - 70, 120, 140, 200); remplir(c); for (let k = 0; k < n; k++) rond(c, x - 30 + (k % 2) * 60, 170 + Math.floor(k / 2) * 60, 18, '#3a5ab0'); }); abeille(c, 140 + Math.min(2, Math.floor(d)) * 180, 380, .6, d); }, 'g', 'ELLE COMPTE JUSQU\'À 4');
      v(C, 's6_02', 'zero', '#f4ecd8', (c, d) => { titre(c, '0  <  1', 320, 230, 110, { couleur: '#3a5ab0', contour: '#fff' }); }, 'g', 'RIEN < UN');
      C.eti(M('s6_02', 'milliers') - .1, 'LES HUMAINS : DES MILLIERS D\'ANNÉES', W * .5, 160, F('s6_02') + .4);
      v(C, 's6_03', 'eleves', '#f4ecd8', (c, d) => { for (let i = 0; i < 4; i++) { abeille(c, 140 + i * 120, 300, .55, d + i); if (i) toque(c, 168 + i * 120, 262, .3); } lbl(c, 'PROF', 140, 160, 30, ROUGE); }, 'g', 'ELLE A DES ÉLÈVES');
      recu(C, M('s6_04', 'miel') + .1, S_fin('s6'));
    },
    fiche: { prenom: 'ABIGAÏL', ligne: 'DESSINER UNE CARTE\nEN DANSANT', val: .7 },
  });
}

// ===================================================================== 5. ARCHIBALD, le poisson-archer
const DEC_MANGROVE2 = { ciel: ['#9ad0e0', '#d8f0e0'], horizon: 520, arbres: ['tropical', 10, '#3a7a3a'], eau: [540, '#3a6a5a'] };
function secArchibald() {
  const AX = 760, AY = 780, AS = 1.3, BX = AX + 128 * AS, BY = AY - 34 * AS, IX = 1250, IY = 380;
  const tirDepuis = (t, T, act) => { let a = -99; for (const x of T.tirs) if (x <= t && x > a) a = x; if (act > .5) { const p = Math.floor((t - 2) / 8) * 8 + 2; if (p > a && p > T.s0 + 2) a = p; } return a; };
  return sectionAnimal({ sid: 's5', num: 5, prenom: 'Archibald', espece: 'poisson-archer  ·  mangroves d\'Asie et d\'Australie  ·  épreuve : le tir de précision', ancre: 'archer', decor: ['mangrove2', DEC_MANGROVE2], X: AX, Y: AY, S: AS, cote: 'g', ambiance: 'mangrove',
    dessin: (c, x, y, s, o, t, T) => { const a = tirDepuis(t, T, 1); archer(c, x, y + Math.sin(t * 1.3) * 8, s, { ...o, t, crache: fen(t, a - .2, a + .5, .1), lunettes: fen(t, T.lunettes, S_fin('s5') + 1, .3), regard: [.6, -.6] }); },
    monde: (c, t, T) => { for (const rx of [160, 400, 1600, 1800]) for (const [w, col] of [[34, T2], [22, '#6a4a2a']]) { c.strokeStyle = col; c.lineWidth = w; c.lineCap = 'round'; c.beginPath(); c.moveTo(rx, 100); c.lineTo(rx, 480); for (const dx of [-170, -70, 70, 170]) { c.moveTo(rx, 470); c.quadraticCurveTo(rx + dx * .5, 440, rx + dx, GSOL + 80); } c.stroke(); }
      c.strokeStyle = '#5a3a24'; c.lineWidth = 16; c.beginPath(); c.moveTo(1550, 300); c.quadraticCurveTo(1400, 360, IX - 60, IY + 30); c.stroke(); c.save(); c.translate(IX, IY + 26); c.rotate(-.1); trace(c, ell(0, 0, 90, 22), '#5aa040', 4); c.restore();
      c.fillStyle = 'rgba(255,255,255,.35)'; c.fillRect(0, 536, W, 6); },
    activite: (c, t, T, act) => { const a = tirDepuis(t, T, act), d = t - a; jetEau(c, BX, BY, IX, IY, d > 0 && d < 1 ? d / .4 : 0); const tombe = d > .4 && d < 1.6 ? clamp((d - .4) / .8) : 0, cache = d >= 1.2 && d < 2.4; if (!cache) insecte(c, IX, IY - (tombe ? 0 : Math.abs(Math.sin(t * 2)) * 4), 1.1, t, tombe); if (d > 1.1 && d < 1.6) { c.save(); c.strokeStyle = 'rgba(255,255,255,.8)'; c.lineWidth = 5; c.beginPath(); c.ellipse(IX, 540, 40 + (d - 1.1) * 160, 10, 0, 0, 7); c.stroke(); c.restore(); } },
    jeu: [['s5_00', 'vise', 1.6, 'fier'], ['s5_03', 'contrariez', 1.6, 'colere']],
    gags: (C, T) => {
      T.s0 = TL.S.s5.debut; T.lunettes = M('s5_04', 'vise');
      T.tirs = [M0('s5_00', 'insectes'), M('s5_01', 'crache'), M('s5_01', 'jamais'), M('s5_02', 'juste'), M('s5_04', 'tire'), M('s5_04', 'tire') + 1.6, M('s5_04', 'tire') + 3.2];
      for (const a of T.tirs) { son('flash', a, .3); son('plouf', a + 1.1, .4); }
      v(C, 's5_01', 'rainure', '#bfe4ff', (c, d) => { plein(c, '#e8a0a0'); c.beginPath(); c.ellipse(320, 260, 220, 70, 0, 0, 7); remplir(c); plein(c, '#c86a6a'); c.beginPath(); c.ellipse(300, 300 - pop(d, .4) * 30, 180, 30, 0, 0, 7); remplir(c); c.strokeStyle = '#8a2a2a'; c.lineWidth = 10; c.beginPath(); c.moveTo(120, 230); c.lineTo(540, 230); c.stroke(); jetEau(c, 540, 230, 640, 100, clamp((d - .8) / .5)); }, 'g', 'UN CANON À EAU');
      C.cpt(M('s5_01', 'metre') - .1, 0, 150, ' CM', W * .3, 300, 130, 'de portée (et plus)', M('s5_01', 'pistolet'));
      v(C, 's5_02', 'deforme', '#bfe4ff', (c, d) => { c.fillStyle = '#3a8ab0'; c.fillRect(0, 240, 640, 240); c.strokeStyle = '#fff'; c.lineWidth = 4; c.beginPath(); c.moveTo(0, 240); c.lineTo(640, 240); c.stroke(); c.strokeStyle = JAUNE; c.lineWidth = 6; c.beginPath(); c.moveTo(160, 420); c.lineTo(300, 240); c.lineTo(500, 80); c.stroke(); c.globalAlpha = .4; insecte(c, 400, 60, 1.2, d); c.globalAlpha = 1; insecte(c, 500, 80, 1.2, d); lbl(c, 'ICI ?', 400, 30, 22); }, 'g', 'IL N\'EST PAS LÀ !');
      C.tam(M('s5_02', 'calculatrice'), 'SANS CALCULATRICE', W * .6, H * .3, M('s5_02', 'poubelle') - .2, '#3a5ab0');
      v(C, 's5_02', 'poubelle', '#f4ecd8', (c, d) => { poubelle(c, 420, 400, .8, 0); const u = clamp(d / 1); rond(c, lerp(120, 560, u), 300 - Math.sin(u * Math.PI) * 200, 22, '#fff'); if (d > 1) X(c, 540, 300, 60, pop(d, 1)); }, 'g', 'TOI, À LA POUBELLE');
      v(C, 's5_03', 'ecran', '#2a2a3a', (c, d) => { plein(c, '#0e1a2a'); c.beginPath(); c.roundRect(80, 80, 480, 300, 16); remplir(c); [[200, '#e8c8a0', 0], [440, '#a8c8e8', 1]].forEach(([x, col, bon]) => { trace(c, ell(x, 230, 70, 80), col, 5); rond(c, x - 24, 210, 8, T2); rond(c, x + 24, 210, 8, T2); bouche(c, x, 260, 40, 16, bon ? .8 : -.2, 4); if (bon && d > 1) { c.globalAlpha = .8; rond(c, x, 230, 40 * pop(d, 1), '#bfe4ff'); c.globalAlpha = 1; } }); }, 'g', 'IL RECONNAÎT !');
      C.tam(M('s5_03', 'contrariez'), 'NE PAS CONTRARIER', W * .6, H * .3, F('s5_03') + .5, ROUGE);
      C.eti(M('s5_04', 'cantine') - .1, 'INTERDIT DE CANTINE', W * .5, 160, F('s5_04') + .3);
      recu(C, M('s5_04', 'crache') + .1, S_fin('s5'));
    },
    fiche: { prenom: 'ARCHIBALD', ligne: 'LE TIR DE\nPRÉCISION', val: .8 },
  });
}

// ===================================================================== 4. RÉMI, le rat
const DEC_CAGE = { interieur: ['#e8f0f4', '#c8d8e0'], sol: ['#e8d8b0', '#c8b890'] };
function secRemi() {
  const RX = 760;
  return sectionAnimal({ sid: 's4', num: 4, prenom: 'Rémi', espece: 'rat  ·  partout dans le monde  ·  épreuve : jouer, rire et aider un ami', ancre: 'ratR', decor: ['cage', DEC_CAGE], X: RX, Y: GSOL, S: 1.6, cote: 'g', ambiance: null,
    dessin: (c, x, y, s, o, t, T) => { const plume = fen(t, T.chat0, T.chat0b, .3) || fen(t, T.chat1, T.chat1b, .3), cache = t > T.cache && t < T.trouve; if (cache) return;
      const vers = clamp((t - T.tube) / 3), recul = clamp((t - T.liberent) / 2); const xx = lerp(x, 950, vers) - recul * 260 + (plume ? Math.sin(t * 4) * 30 : 0) + (o.act && !vers ? Math.sin(t * .6) * 160 : 0);
      ratR(c, xx, y, s, { ...o, t, rit: Math.max(plume, fen(t, T.trouve, T.trouve + 2.5, .2), fen(t, T.deux, T.deux + 3, .3)), marche: o.act || (t > T.tube && t < T.tube + 3) || (t > T.liberent && t < T.liberent + 2) ? t * 10 : 0, chapeau: fen(t, T.chapeau, S_fin('s4') + 1, .3) }); },
    monde: (c, t, T) => { c.strokeStyle = 'rgba(120,130,140,.35)'; c.lineWidth = 5; for (let x = 30; x < W; x += 70) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, GSOL - 120); c.stroke(); }
      plein(c, 'rgba(120,200,160,.8)'); c.beginPath(); c.roundRect(80, GSOL - 200, 360, 130, 65); remplir(c); plein(c, '#1a3a2a'); c.beginPath(); c.ellipse(440, GSOL - 135, 30, 60, 0, 0, 7); remplir(c);
      if (t > T.cache - 1 && t < F('s4_02') + 1) { plein(c, '#c8904a'); c.beginPath(); c.rect(1400, GSOL - 220, 260, 200); remplir(c); plein(c, '#2a1a10'); c.beginPath(); c.ellipse(1400, GSOL - 80, 20, 50, 0, 0, 7); c.fill(); if (t > T.silence && t < T.trouve) { c.strokeStyle = '#e8b0a8'; c.lineWidth = 8; c.beginPath(); c.moveTo(1390, GSOL - 50); c.quadraticCurveTo(1340, GSOL - 30 + Math.sin(t * 3) * 6, 1300, GSOL - 50); c.stroke(); } }
      if (t > T.tube - .5 && t < S_fin('s4') + 1) { const ouv = clamp((t - T.libere) / .6), sort = clamp((t - T.liberent) / 2.5); c.save(); c.translate(1470 - sort * 330, GSOL); c.scale(-1, 1); ratR(c, 0, 0, .9, { t, marche: sort > 0 && sort < 1 ? t * 10 : 0, sourire: sort ? .8 : .1, rit: fen(t, T.deux, T.deux + 3, .3) }); c.restore(); c.fillStyle = 'rgba(200,230,255,.45)'; c.strokeStyle = T2; c.lineWidth = 5; c.beginPath(); c.roundRect(1300, GSOL - 160, 340, 150, 20); c.fill(); c.stroke(); c.save(); c.translate(1300, GSOL - 160 - ouv * 150); plein(c, '#a8c8e0'); c.beginPath(); c.rect(-10, 0, 20, 150); remplir(c); c.restore();
        if (t > T.choco - .3) { plein(c, '#6a3a1a'); c.beginPath(); c.rect(1700, GSOL - 70, 140, 60); remplir(c); c.strokeStyle = '#4a2a10'; c.lineWidth = 3; for (let i = 1; i < 4; i++) { c.beginPath(); c.moveTo(1700 + i * 35, GSOL - 70); c.lineTo(1700 + i * 35, GSOL - 10); c.stroke(); } } } },
    avant: (c, t, T) => { const k = Math.max(fen(t, T.chat0, T.chat0b, .3), fen(t, T.chat1, T.chat1b, .3)); if (k > 0) plumeBaton(c, lerp(2100, 1130, k) + Math.sin(t * 5) * 30, GSOL - 230, t); },
    jeu: [['s4_00', 'rat', 1.6, 'hop'], ['s4_04', 'camarade', 1.6, 'fier']],
    gags: (C, T) => {
      T.chat0 = M0('s4_00', 'chatouiller') - .5; T.chat0b = M('s4_00', 'numero') - .3; T.chat1 = M('s4_01', 'redemander') - .5; T.chat1b = F('s4_01') + .3;
      T.cache = M('s4_02', 'cacher'); T.silence = M('s4_02', 'silencieux'); T.trouve = M('s4_02', 'trouvent');
      T.tube = M('s4_03', 'enferme'); T.libere = M('s4_03', 'ouvrir'); T.choco = M('s4_03', 'chocolat'); T.liberent = M('s4_03', 'liberent'); T.deux = M('s4_03', 'deux'); T.chapeau = M('s4_04', 'camarade');
      C.eti(M0('s4_00', 'entends') - .1, 'RIRE INAUDIBLE', W * .5, 160, M('s4_00', 'numero') - .2);
      C.eti(M('s4_00', 'avis') - .1, 'VOUS ALLEZ CHANGER D\'AVIS', W * .5, 160, F('s4_00') + .3);
      v(C, 's4_01', 'aigus', '#0e1a2a', (c, d) => { c.strokeStyle = '#40f0a0'; c.lineWidth = 5; c.beginPath(); for (let x = 40; x < 600; x += 4) { const a = Math.sin(x * .5 + d * 20) * (x > 200 && x < 460 ? 90 : 6); c.lineTo(x, 240 + a); } c.stroke(); lbl(c, '50 kHz', 320, 80, 34, '#40f0a0', '#0e1a2a'); }, 'g', 'TROP AIGU POUR NOUS');
      C.tam(M('s4_01', 'rire'), 'C\'EST UN RIRE !', W * .6, H * .3, M('s4_01', 'redemander') - .2, '#3a5ab0');
      C.lst(M('s4_02', 'recompense') - .1, [['RÉCOMPENSE', M('s4_02', 'recompense'), false], ['NOURRITURE', M('s4_02', 'nourriture'), false], ['LE PLAISIR', M('s4_02', 'plaisir'), true]], 1300, 220, 'CACHE-CACHE', F('s4_02') + .4);
      C.tam(T.deux, 'LES DEUX !', W * .5, H * .3, F('s4_03') + .5, '#3a8a3a', -.05, 60);
      recu(C, M('s4_04', 'academie') + .1, S_fin('s4'));
      son('couine', T.chat0 + .6, .4); son('couine', T.chat1 + .6, .4); son('pouf', T.cache, .3); son('couine', T.trouve, .5); son('clac', T.libere, .4);
    },
    fiche: { prenom: 'RÉMI', ligne: 'JOUER, RIRE\nET AIDER UN AMI', val: .85 },
  });
}

// ===================================================================== 3. GUSTAVE, le cacatoès de Goffin
const DEC_LABO = { interieur: ['#e8eef4', '#c0ccd8'], sol: ['#9aa4ae', '#7a848e'] };
function secGustave() {
  const BX = 1250, BY = GSOL - 210;
  return sectionAnimal({ sid: 's3', num: 3, prenom: 'Gustave', espece: 'cacatoès de Goffin  ·  Indonésie  ·  épreuve : ouvrir une serrure en cinq étapes', ancre: 'goffin', decor: ['labo', DEC_LABO], X: 820, Y: GSOL, S: 1.6, cote: 'g', ambiance: null,
    dessin: (c, x, y, s, o, t, T) => { const trav = fen(t, T.L[0] - .5, T.L[5] + 1, .3); goffin(c, x + (o.act ? Math.sin(t * .5) * 80 : 0), y, s, { ...o, t, bec: trav ? Math.abs(Math.sin(t * 6)) : 0, crete: Math.max(trav, fen(t, T.L[5], T.L[5] + 3, .3)), patte: t > T.noix && t < F('s3_01') + 2, outil: fen(t, T.outil, F('s3_02'), .2) > .5, cles: fen(t, T.cles, S_fin('s3') + 1, .3) }); },
    monde: (c, t, T) => { for (let i = 0; i < 4; i++) { plein(c, '#d8e0e8'); c.beginPath(); c.rect(120 + i * 140, 160, 110, 340); remplir(c); } plein(c, '#b8c0c8'); c.beginPath(); c.rect(1000, BY, 520, 26); remplir(c); c.beginPath(); c.rect(1030, BY + 26, 26, 210); c.rect(1464, BY + 26, 26, 210); remplir(c);
      let k = 0; for (const a of T.L) k += clamp((t - a) / .9); if (t > S_fin('s3') - 1) k = 0; boiteVerrous(c, BX, BY, .9, k, t);
      if (t > T.trousse - .3 && t < F('s3_02') + .5) { const objs = [['#c8c8d0', 0], ['#8a6a4a', 1], ['#d8d8e0', 2]]; objs.forEach(([col, i]) => { const u = pop(t - T.trousse, i * .4); c.save(); c.translate(1080 + i * 120, BY - 40 - u * 20); c.rotate(-.6); plein(c, col); c.beginPath(); c.roundRect(-8, -60, 16, 100, 6); remplir(c); if (i === 2) { c.beginPath(); c.ellipse(0, -66, 18, 26, 0, 0, 7); remplir(c); } c.restore(); }); } },
    jeu: [['s3_00', 'curieux', 1.6, 'tourne'], ['s3_03', 'serrurier', 1.6, 'fier']],
    gags: (C, T) => {
      T.L = [M('s3_01', 'goupille'), M('s3_01', 'vis'), M('s3_01', 'boulon'), M('s3_01', 'roue'), M('s3_01', 'loquet'), M('s3_01', 'reussi')]; T.noix = M('s3_01', 'reussi') + 1;
      T.outil = M('s3_02', 'tailler'); T.trousse = M('s3_02', 'trousse'); T.cles = M('s3_04', 'pattes');
      C.cpt(M0('s3_00', 'cinq') - .1, 0, 5, ' VERROUS', W * .3, 300, 130, 'pour une noix de cajou', M('s3_00', 'numero') - .2);
      C.lst(T.L[0] - .1, [['GOUPILLE', T.L[0], true], ['VIS', T.L[1], true], ['BOULON', T.L[2], true], ['ROUE', T.L[3], true], ['LOQUET', T.L[4], true]], 1600, 200, 'DANS L\'ORDRE', M('s3_01', 'cambrioleur') - .2);
      C.tam(M('s3_01', 'cambrioleur'), 'CAMBRIOLEUR', W * .55, H * .3, F('s3_01') + .5, '#3a5ab0', -.05, 56);
      v(C, 's3_02', 'tailler', '#f4ecd8', (c, d) => { c.save(); c.translate(320, 240); c.rotate(-.2); plein(c, '#a07a4a'); c.beginPath(); c.rect(-200, -16, 400, 32); remplir(c); c.restore(); for (let i = 0; i < 6; i++) { const u = (d * .8 + i / 6) % 1; c.save(); c.translate(480 + u * 100, 200 - u * 120); c.rotate(u * 6); plein(c, '#c8a070'); c.beginPath(); c.rect(-8, -3, 16, 6); remplir(c); c.restore(); } }, 'g', 'IL TAILLE SES OUTILS');
      C.lst(M('s3_02', 'couteau') - .1, [['UN COUTEAU', M('s3_02', 'couteau'), true], ['UN LEVIER', M('s3_02', 'levier'), true], ['UNE CUILLÈRE', M('s3_02', 'cuillere'), true]], 1600, 200, 'POUR UNE NOIX', F('s3_02') + .4);
      v(C, 's3_03', 'cages', '#f4ecd8', (c, d) => { c.strokeStyle = '#8a8a90'; c.lineWidth = 6; for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(200 + i * 40, 120); c.lineTo(200 + i * 40, 380); c.stroke(); } c.save(); c.translate(440, 120); c.rotate(-pop(d, .4) * 1.2); c.strokeRect(0, 0, 10, 260); c.restore(); }, 'g', 'IL OUVRE LES CAGES');
      v(C, 's3_03', 'tiroirs', '#f4ecd8', (c, d) => { plein(c, '#c8904a'); c.beginPath(); c.rect(180, 100, 280, 300); remplir(c); for (let i = 0; i < 3; i++) { plein(c, '#d8a060'); c.beginPath(); c.rect(200 + (i === 1 ? pop(d, .3) * 120 : 0), 120 + i * 92, 240, 76); remplir(c); } }, 'g', 'ET LES TIROIRS');
      C.tam(M('s3_03', 'serrurier'), 'SERRURIER', W * .55, H * .3, F('s3_03') + .5, '#c03a3a', -.05, 60);
      v(C, 's3_04', 'coffre', '#2a2a3a', (c, d) => { plein(c, '#7a8a9a'); c.beginPath(); c.rect(180, 100, 280, 280); remplir(c); c.save(); c.translate(180, 100); c.scale(1 - pop(d, .4) * .8, 1); plein(c, '#9aa8b8'); c.beginPath(); c.rect(0, 0, 280, 280); remplir(c); rond(c, 200, 140, 40, '#c8c8d0'); c.restore(); goffin(c, 520, 400, .5, { t: d, cles: 1 }); }, 'g', 'LE COFFRE-FORT');
      recu(C, M('s3_04', 'maximale') + .1, S_fin('s3'), 'REÇU AVEC MENTION', W * .72, 300);
      T.L.slice(0, 5).forEach((a) => son('clac', a, .35)); son('ding', T.L[5], .5);
    },
    fiche: { prenom: 'GUSTAVE', ligne: 'OUVRIR UNE SERRURE\nEN CINQ ÉTAPES', val: .95 },
  });
}

// ===================================================================== 2. CHANTAL, la chimpanzé
const DEC_FORET_AF = { ciel: ['#7aa88a', '#d8e8c0'], horizon: 700, arbres: ['tropical', 14, '#2a6a3a'], collines: ['#4a7a4a', 3], sol: ['#8a6a3a', '#5a4020'], herbes: ['#6a8a3a', '#7a9a4a'] };
function secChantal() {
  const CX = 700, CY = GSOL, CS = 1.6;
  return sectionAnimal({ sid: 's2', num: 2, prenom: 'Chantal', espece: 'chimpanzé  ·  forêts d\'Afrique  ·  épreuve : le test de mémoire', ancre: 'chimpanze', decor: ['foretaf', DEC_FORET_AF], X: CX, Y: CY, S: CS, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => { const ecran = t > T.ecran - .3 && t < F('s2_03'), noix = fen(t, T.pierres, T.pierres + 7, .3) > .5;
      let main = [230 + Math.sin(t * 2) * 20, -120], tige = 1, pierre = 0;
      if (ecran) { tige = 0; const nT = t > T.toucher ? Math.floor((t - T.toucher) / .35) : -1; main = nT >= 0 && nT < 9 ? [300, -260 + Math.sin(t * 18) * 10] : [140, -160]; }
      else if (noix) { tige = 0; pierre = 1; main = [180, -60 - Math.abs(Math.sin(t * 5)) * 80]; }
      else tige = Math.sin(t * .8) > .3 ? 2 : 1;
      chimpanze(c, x, y, s, { ...o, t, main, tige, pierre, bebe: fen(t, T.petits, F('s2_01') + 1, .3) > .5, sourire: ecran ? .9 : .6 }); },
    monde: (c, t, T) => { const ecran = t > T.ecran - .3 && t < F('s2_03'); if (!ecran) termitiere(c, 1260, GSOL + 20, .42, 1, 0, t); else { const ph = t > T.carres ? 1 : 0, nT = t > T.toucher ? clamp(Math.floor((t - T.toucher) / .35), 0, 9) : 0; ecranChiffres(c, 1340, 520, 1, ph, nT); }
      if (fen(t, T.pierres, T.pierres + 7, .3) > .5) { trace(c, ell(1000, GSOL - 10, 70, 24), '#8a8a80', 5); rond(c, 1000, GSOL - 40, 16, '#a07040'); } },
    jeu: [['s2_00', 'chimpanze', 1.6, 'fier'], ['s2_03', 'chaussures', 1.6, 'rire']],
    gags: (C, T) => {
      T.pierres = M('s2_01', 'pierres'); T.petits = M('s2_01', 'petits'); T.ecran = M('s2_02', 'ecran'); T.carres = M('s2_02', 'carres'); T.toucher = M('s2_02', 'toucher');
      C.eti(M0('s2_00', 'fabriquee') - .1, 'FAIT MAISON', W * .5, 160, M('s2_00', 'numero') - .2);
      C.cpt(M('s2_00', 'adn') - .1, 0, 98, ' %', W * .3, 300, 130, 'd\'ADN en commun (environ)', M('s2_00', 'parfois'));
      C.lst(M('s2_01', 'tiges') - .1, [['TIGE → TERMITES', M('s2_01', 'tiges'), true], ['PIERRE → NOIX', M('s2_01', 'pierres'), true], ['FEUILLE → ÉPONGE', M('s2_01', 'feuilles'), true]], 1450, 200, 'SA BOÎTE À OUTILS', M('s2_01', 'techniques'));
      v(C, 's2_01', 'recettes', '#f4ecd8', (c, d) => { plein(c, '#c03a3a'); c.beginPath(); c.rect(160, 100, 320, 280); remplir(c); lbl(c, 'RECETTES', 320, 180, 40, '#fff', '#c03a3a'); lbl(c, 'DE FAMILLE', 320, 240, 34, '#fff', '#c03a3a'); trace(c, ell(320, 320, 40, 16), '#a07040', 3); }, 'g', 'DES TRADITIONS');
      C.eti(M('s2_02', 'seconde') - .1, 'MOINS D\'UNE SECONDE', W * .5, 160, M('s2_02', 'toucher') + .5);
      C.tam(M('s2_02', 'etudiants'), 'CHIMPANZÉ 1 – ÉTUDIANTS 0', W * .5, H * .26, F('s2_02') + .5, '#3a5ab0', -.04, 44);
      v(C, 's2_03', 'etudiants', '#f4ecd8', (c, d) => { bonhomme(c, 180, 430, .4, { animal: 'chat', haut: '#3a8ad8', bas: '#2a2a3a', bouche: 'o', yeux: 'ronds' }); emo(c, 'sueur', 240, 160, 50, d); chimpanze(c, 460, 420, .5, { t: d, main: [170, -150], sourire: .9 }); lbl(c, 'VS', 320, 260, 50, ROUGE); }, 'g', 'ÉTUDIANT VS CHANTAL');
      v(C, 's2_03', 'chaussures', '#f4ecd8', (c, d) => { plein(c, '#5a3a2a'); c.beginPath(); c.ellipse(260, 320, 90, 40, 0, Math.PI, 0); c.closePath(); remplir(c); emo(c, '?', 420, 180, 80, d); }, 'g', 'MES CHAUSSURES ?');
      C.eti(M('s2_04', 'copies') - .1, 'TROP DE COPIES', W * .5, 160, F('s2_04') + .3);
      recu(C, M('s2_04', 'academie') + .1, S_fin('s2'));
      son('ding', T.ecran, .4); son('scintille', T.carres, .4); son('pop', T.toucher, .3);
    },
    fiche: { prenom: 'CHANTAL', ligne: 'LE TEST\nDE MÉMOIRE', val: 1.05 },
  });
}

// ===================================================================== 1. CORENTIN, le corbeau calédonien
function secCorentin() {
  const KX = 820, KY = GSOL - 180, KS = 1.4, TX = KX + 310 * KS, TY = KY - 140 * KS;
  return sectionAnimal({ sid: 's1', num: 1, prenom: 'Corentin', espece: 'corbeau calédonien  ·  Nouvelle-Calédonie  ·  épreuve : fabriquer ses outils', ancre: 'corbeauC', decor: ['foretcal', DEC_FORET_CAL], X: KX, Y: KY, S: KS, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => { const tube = t > T.tube - .3 && t < F('s1_02') + 1; let outil = 0;
      if (t > T.outil0 && t < T.numero) outil = 'droit'; if (t > T.crochet && t < T.crochet + 6) outil = 'crochet'; if (tube) outil = t > T.plie ? 'crochet' : 'droit'; if (t > T.genie) outil = 'crochet';
      corbeauC(c, x, y, s, { ...o, t, outil, picore: (t > T.crochet + 1 && t < T.crochet + 5) ? Math.abs(Math.sin(t * 3)) * .3 : 0, toque: fen(t, T.genie, S_fin('s1') + 1, .3) }); },
    monde: (c, t, T) => { const tube = t > T.tube - .3 && t < F('s1_02') + 1;
      plein(c, '#5a3a24'); c.beginPath(); const bx = tube ? 1180 : 1300; c.moveTo(200, KY + 4); c.lineTo(bx, KY - 10); c.lineTo(bx, KY + 24); c.lineTo(200, KY + 34); c.closePath(); remplir(c);
      if (!tube) { c.strokeStyle = T2; c.lineWidth = 100; c.beginPath(); c.moveTo(1350, 0); c.lineTo(1350, H); c.stroke(); c.strokeStyle = '#6a4a2a'; c.lineWidth = 86; c.stroke(); rond(c, 1312, TY + 10, 24, '#1a1008'); if (t > T.crochet + 1 && t < T.crochet + 5) larve(c, TX + 30, TY + 50, 1.2, t); }
      else { const yb = lerp(GSOL - 40, TY + 90, clamp((t - T.remonte) / 2.5)); c.fillStyle = 'rgba(210,235,255,.45)'; c.strokeStyle = T2; c.lineWidth = 5; c.beginPath(); c.rect(TX - 50, TY + 40, 100, GSOL - TY - 40); c.fill(); c.stroke(); c.strokeStyle = '#8a8a90'; c.lineWidth = 6; c.beginPath(); c.moveTo(TX + 6, TY + 30); c.lineTo(TX + 6, yb - 34); if (t > T.plie) c.quadraticCurveTo(TX + 6, yb - 10, TX - 10, yb - 24); c.stroke(); plein(c, '#a8a8b0'); c.beginPath(); c.moveTo(TX - 30, yb - 30); c.lineTo(TX + 30, yb - 30); c.lineTo(TX + 22, yb); c.lineTo(TX - 22, yb); c.closePath(); remplir(c); for (let i = 0; i < 3; i++) rond(c, TX - 14 + i * 14, yb - 34, 7, '#e8c060'); } },
    jeu: [['s1_00', 'corbeau', 1.6, 'fier'], ['s1_05', 'micro', 1.6, 'clin']],
    gags: (C, T) => {
      T.outil0 = M0('s1_00', 'outil') - .3; T.numero = M('s1_00', 'numero'); T.crochet = M('s1_01', 'crochet'); T.tube = M('s1_02', 'tube'); T.plie = M('s1_02', 'plie'); T.remonte = M('s1_02', 'remonte'); T.genie = M('s1_05', 'genie');
      v0(C, 's1_00', 'trou', '#f4ecd8', (c, d) => { plein(c, '#8a6a3a'); c.beginPath(); c.rect(120, 60, 400, 360); remplir(c); c.fillStyle = '#2a1a10'; c.fillRect(220, 120, 60, 280); larve(c, 250, 380, 1.2, d); plein(c, '#2a2a30'); c.beginPath(); c.moveTo(560, 120); c.lineTo(300, 140); c.lineTo(560, 160); c.closePath(); remplir(c); X(c, 300, 140, 40, pop(d, .8)); }, 'g', 'LE BEC EST TROP COURT');
      C.eti(M('s1_00', 'pigeon') - .1, 'TAILLE : UN PIGEON COSTAUD', W * .5, 160, M('s1_00', 'considere'));
      C.tam(M('s1_00', 'certains'), 'APRÈS… CERTAINS', W * .58, H * .3, F('s1_00') + .5, '#3a5ab0');
      v(C, 's1_01', 'scie', '#e8f0d8', (c, d) => { c.save(); c.translate(320, 240); c.rotate(-.3); plein(c, '#5a9a3a'); c.beginPath(); c.moveTo(-220, -20); for (let i = 0; i <= 11; i++) c.lineTo(-220 + i * 40, i % 2 ? -40 : -20); c.lineTo(220, 20); c.lineTo(-220, 20); c.closePath(); remplir(c); c.restore(); }, 'g', 'UNE FEUILLE-SCIE');
      C.tam(M('s1_01', 'marque'), 'MARQUE DÉPOSÉE', W * .58, H * .3, F('s1_01') + .5, '#3a5ab0');
      C.eti(M('s1_02', 'montre') - .1, 'PERSONNE NE LUI A MONTRÉ', W * .5, 160, M('s1_02', 'tutoriel'));
      v(C, 's1_02', 'serviette', '#f4ecd8', (c, d) => { c.save(); c.translate(320, 240); c.rotate(Math.sin(d * 3) * .2); plein(c, '#fff'); c.beginPath(); c.moveTo(-120, -60); c.lineTo(90, -90); c.lineTo(120, 40); c.lineTo(-60, 80); c.lineTo(-20, 0); c.closePath(); remplir(c); c.restore(); emo(c, '?', 480, 110, 70, d); }, 'g', 'TOI ET LA SERVIETTE');
      C.lst(M('s1_03', 'premier') - .1, [['PETIT BÂTON', M('s1_03', 'premier'), true], ['BÂTON MOYEN', M('s1_03', 'deuxieme'), true], ['LONG BÂTON', M('s1_03', 'troisieme'), true], ['MIAM !', M('s1_03', 'nourriture'), true]], 1500, 200, 'LE PLAN', M('s1_03', 'hasard'));
      C.add((c, t) => { const a = M('s1_03', 'plan'); if (t > a - .2 && t < F('s1_03') + .3) ampoule(c, KX + 100, KY - 440, .7, Math.sin(t * 8) > -.3); });
      v(C, 's1_04', 'assembler', '#f4ecd8', (c, d) => { const k = pop(d, .5, .6); c.strokeStyle = '#b8905a'; c.lineWidth = 14; c.lineCap = 'round'; c.beginPath(); c.moveTo(120 + k * 60, 240); c.lineTo(300 + k * 60, 240); c.stroke(); c.beginPath(); c.moveTo(500 - k * 60, 240); c.lineTo(340 - k * 60 + 60 * k, 240); c.stroke(); lbl(c, k > .9 ? '1 OUTIL' : '2 MORCEAUX', 320, 320, 36, '#3a5ab0'); }, 'g', 'IL ASSEMBLE');
      C.tam(M('s1_04', 'notice'), 'SANS NOTICE', W * .58, H * .3, F('s1_04') + .5, '#c03a3a');
      recu(C, M('s1_05', 'promotion') + .1, S_fin('s1'), 'MAJOR DE PROMOTION');
      C.add((c, t) => confettis(c, t, M('s1_05', 'promotion') + .6, M('s1_05', 'promotion') + 5));
      son('ding', M('s1_03', 'plan'), .5); son('fanfare', M('s1_05', 'promotion') + .5, .4);
    },
    fiche: { prenom: 'CORENTIN', ligne: 'FABRIQUER\nSES OUTILS', val: 1.4 },
  });
}

// ===================================================================== CONCLUSION
function secConclusion() {
  const tq = (c, x, y, s) => toque(c, x, y, s, -.1);
  return conclusionType({
    decor: ['classe', { interieur: ['#e8e0cc', '#d0c8b4'], sol: ['#a88a60', '#8a6a40'] }],
    fond: (c, t) => { salleExamen(c, 'SAISON 2'); },
    dessins: [(c, x, y, s, t, o) => abigail(c, x, y, .7 * s, { ...o, toque: 1, pollen: 1 }), (c, x, y, s, t, o) => { archer(c, x, y - 90, .7 * s, o); tq(c, x + 50 * s, y - 130, .5 * s); }, (c, x, y, s, t, o) => { ratR(c, x - 20, y, .55 * s, o); tq(c, x + 50 * s, y - 80 * s, .45 * s); }, (c, x, y, s, t, o) => { goffin(c, x - 20, y, .6 * s, o); tq(c, x + 4 * s, y - 180 * s, .45 * s); }, (c, x, y, s, t, o) => { chimpanze(c, x - 30, y, .55 * s, { ...o, main: [150, -160] }); tq(c, x - 8 * s, y - 210 * s, .5 * s); }, (c, x, y, s, t, o) => corbeauC(c, x - 40, y, .7 * s, { ...o, toque: 1, outil: 'crochet' })],
    noms: ['Abigaïl', 'Archibald', 'Rémi', 'Gustave', 'Chantal', 'Corentin'], y: 900, pas: 300, echelles: [1.2, 1.2, 1.2, 1.2, 1.2, 1.2],
    commentaire: 'Moi : Corentin (il le sait déjà).', tampon: 'IL LIT LES COMMENTAIRES',
    gags: (C, T, S) => {
      C.tam(M('sconclusion_00', 'professeur'), 'SAUF LE PROFESSEUR', W * .5, H * .3, F('sconclusion_00') + .5, ROUGE, -.06, 54);
      C.cpt(M('sconclusion_01', 'quarante') - .1, 0, 48, ' ANIMAUX', W * .5, 300, 140, 'en saison 2', M('sconclusion_01', 'baleine'));
      C.lst(M('sconclusion_01', 'baleine') - .1, [['BALEINE', M('sconclusion_01', 'baleine'), true], ['SEICHE', M('sconclusion_01', 'seiche'), true], ['STERNE', M('sconclusion_01', 'sterne'), true], ['PARESSEUX', M('sconclusion_01', 'paresseux'), true]], 1560, 60, 'SAISON 2', F('sconclusion_01') + .3);
      C.tam(M('sconclusion_03', 'trois'), 'SAISON 3 : À SUIVRE', W * .5, H * .42, S.fin, ROUGE, -.06, 54);
    },
  });
}

monter({ s0: secOuverture(), s6: secAbigail(), s5: secArchibald(), s4: secRemi(), s3: secGustave(), s2: secChantal(), s1: secCorentin(), sconclusion: secConclusion() },
  { s6: ['N°6', 'ABIGAÏL'], s5: ['N°5', 'ARCHIBALD'], s4: ['N°4', 'RÉMI'], s3: ['N°3', 'GUSTAVE'], s2: ['N°2', 'CHANTAL'], s1: ['N°1', 'CORENTIN'], sconclusion: ['', 'DIPLÔMÉS'] });
