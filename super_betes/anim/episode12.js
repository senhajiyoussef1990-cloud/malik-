// Saison 2, épisode 4 « Les Bruyants » : le Festival Super-Bêtes. Chaque gag est calé sur un mot de la narration (saison.js).
const TRANSITION = { couleur: ['#e04a8a', '#3a1a5a'], mot: 'SCÈNE', fin: 'RIDEAU', bandeau: 'FESTIVAL SUPER-BÊTES · BOUCHONS D\'OREILLES FOURNIS' };
const FICHE_S2 = { entete: 'FESTIVAL SUPER-BÊTES', couleur: '#c03a7a', champ: 'TUBE', jauge: 'DÉCIBELS', tampon: 'PLAINTE DES VOISINS', tamponCouleur: ROUGE };
Object.assign(ANCRES, { coqui: [64, -120, 40], cigale: [134, -42, 30], hurleur: [100, -260, 50], kakapo: [108, -212, 50], crevettePistolet: [112, -66, 30], cachalot: [60, 20, 60] });
const tremble = (c, t, a, b, f = 8) => { const k = fen(t, a, b, .05); if (k > 0) c.translate(Math.sin(t * 70) * f * k, Math.cos(t * 53) * f * k); };
const ondes = (c, x, y, t, k, col = 'rgba(255,255,255,.8)', r0 = 40, r1 = 400, a0 = -.8, a1 = .8) => { if (k <= 0) return; c.save(); c.strokeStyle = col; c.lineWidth = 8; for (let i = 0; i < 3; i++) { const u = (t * 1.5 + i / 3) % 1; c.globalAlpha = k * (1 - u); c.beginPath(); c.arc(x, y, r0 + u * (r1 - r0), a0, a1); c.stroke(); } c.restore(); };
const scene12 = (c, t) => { c.fillStyle = '#2a1a4a'; c.fillRect(0, 0, W, H); for (let i = 0; i < 5; i++) { const g = c.createLinearGradient(300 + i * 330, 0, 300 + i * 330 + Math.sin(t + i) * 200, 760); g.addColorStop(0, ['rgba(255,120,200,.35)', 'rgba(120,200,255,.35)', 'rgba(255,230,120,.35)'][i % 3]); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(300 + i * 330, 0); c.lineTo(200 + i * 330 + Math.sin(t + i) * 200, 760); c.lineTo(420 + i * 330 + Math.sin(t + i) * 200, 760); c.closePath(); c.fill(); } plein(c, '#3a2a2a'); c.beginPath(); c.rect(200, 700, W - 400, 80); remplir(c); };
const publicFoule = (c, t, applaudit = 0, y = 1000) => { const anx = ['chat', 'chien', 'lapin', 'ours', 'cochon', 'renard', 'panda', 'souris']; for (let i = 0; i < 9; i++) bonhomme(c, 120 + i * 210, y + (i % 2) * 30 + (applaudit ? Math.abs(Math.sin(t * 6 + i)) * -10 : 0), .45, { animal: anx[i % anx.length], haut: ['#e04a4a', '#3a8ad8', '#2a8a3a', '#e0a020'][i % 4], bas: '#2a2a3a', yeux: 'ouverts' }); };

// ===================================================================== OUVERTURE : le petit cui-cui, puis Charles
function secOuverture() {
  const S = TL.S.s0, C = Calques();
  const T = { normal: M('s0_00', 'normal'), cui: M('s0_00', 'joli'), applaudit: M('s0_00', 'applaudit'), suivant: M('s0_00', 'suivant'), charles: M('s0_01', 'charles'), bonjour: M('s0_01', 'bonjour'), enceintes: M('s0_01', 'enceintes'), scene: M('s0_01', 'scene'), public: M('s0_01', 'public'), baissez: M('s0_02', 'baissez'), bienvenue: M('s0_02', 'bienvenue') };
  C.eti(T.normal - .1, 'ARTISTE NORMAL', W * .5, 150, T.suivant + .4);
  C.eti(T.baissez - .1, '🔉 BAISSEZ LE SON', W * .5, 150, T.bienvenue - .2);
  C.add((c, t) => titreS2(c, t, T.bienvenue, S.fin, 4, 'LES BRUYANTS', '#ff8ac0'), true);
  son('public', .2, .2); son('piaille', T.cui, .5); son('public', T.applaudit, .35); son('abysses', T.charles - 1, .4); son('clac', T.bonjour, .9); son('fissure', T.enceintes, .6); son('pouf', T.scene, .6); son('whoosh', T.public, .5); son('fanfare', T.bienvenue, .45);
  return (c, t) => {
    c.save();
    if (t < T.charles - .8 || t > T.bonjour + .3) {
      tremble(c, t, T.bonjour + .3, T.bonjour + 1.4, 14);
      scene12(c, t);
      const casse = (k) => t > k; const xs = [330, 1590];
      xs.forEach((x, i) => { if (!casse(T.enceintes + i * .3)) enceinte(c, x, 700, 1.2, t, 1); else { plein(c, '#2a2a2e'); c.beginPath(); c.moveTo(x - 100, 700); c.lineTo(x - 70, 600); c.lineTo(x + 10, 640); c.lineTo(x + 90, 580); c.lineTo(x + 100, 700); c.closePath(); remplir(c); emote(c, 'eclair', x, 520, 80, t, 1); } });
      if (!casse(T.scene)) { micro(c, W / 2, 700, 1); if (t < T.bonjour + .3) { oiseauPerche(c, W / 2 - 70, 700, 1.3, 'rousserolle', { t, bec: t > T.cui && t < T.cui + 1.6 ? Math.abs(Math.sin(t * 10)) : 0, lunettes: 1 }); } else { const u = t - T.bonjour - .3; oiseauPerche(c, W / 2 - 70 + u * 500, 700 - u * 400, 1.3, 'rousserolle', { t, aile: Math.abs(Math.sin(t * 20)), bec: 1, lunettes: 1 }); } }
      else { plein(c, '#5a3a2a'); for (let i = 0; i < 6; i++) { c.save(); c.translate(400 + i * 220, 760); c.rotate((i - 2.5) * .3); c.beginPath(); c.rect(-90, -16, 180, 32); remplir(c); c.restore(); } }
      if (t > T.cui && t < T.cui + 1.6) emote(c, 'notes', W / 2, 420, 80, t, 1);
      if (!casse(T.public)) publicFoule(c, t, t > T.applaudit && t < T.suivant); else { c.fillStyle = 'rgba(0,0,0,.5)'; c.fillRect(0, 900, W, 180); }
    } else {
      c.fillStyle = '#04081a'; c.fillRect(0, 0, W, H);
      const u = clamp((t - T.charles + .8) / 6); cachalot(c, lerp(-700, 900, u), 560, 1, { t, clic: fen(t, T.bonjour - .2, T.bonjour + 1, .1) });
    }
    c.restore();
    C.dessine(c, t);
    noir(c, 1 - t / .6);
  };
}

// ===================================================================== 6. CORALIE, la grenouille coqui
const DEC_PR_NUIT = { ciel: ['#0e1a3a', '#2a3a6a'], horizon: 700, lune: [1600, 180], arbres: ['tropical', 10, '#1a3a2a'], collines: ['#1a2a3a', 3], sol: ['#2a3a2a', '#1a2a1a'], herbes: ['#2a4a2a', '#3a5a3a'], etoiles: 1 };
const etatCoralie = (t) => { const [n, p] = cycle(t, 2.4); return { gonfle: fen(p, .1, .45, .08) }; };
function secCoralie() {
  return sectionAnimal({ sid: 's6', num: 6, prenom: 'Coralie', espece: 'grenouille coqui  ·  Porto Rico  ·  « Co-qui ! » toute la nuit', ancre: 'coqui', decor: ['prnuit', DEC_PR_NUIT], X: 900, Y: GSOL - 220, S: 1.5, cote: 'g', ambiance: 'grillons',
    dessin: (c, x, y, s, o, t, T) => { const E = etatCoralie(t); coqui(c, x, y, s, { ...o, t, gonfle: Math.max(o.act * E.gonfle, fen(t, T.ballon, T.ballon + 3, .2)), couronne: fen(t, T.star, S_fin('s6') + 1, .3) }); if (o.act * E.gonfle > .5) titre(c, Math.floor(t / 2.4) % 2 ? 'QUI !' : 'CO-', x + 260 * s * .7, y - 260, 60, { couleur: JAUNE }); },
    monde: (c, t, T) => { plein(c, '#2a5a3a'); c.save(); c.translate(900, GSOL - 220); c.beginPath(); c.ellipse(0, 10, 320, 50, -.05, 0, 7); remplir(c); c.restore(); c.strokeStyle = '#3a2a1a'; c.lineWidth = 30; c.beginPath(); c.moveTo(1240, GSOL - 200); c.quadraticCurveTo(1300, GSOL, 1350, H); c.stroke();
      if (t > T.hawai - .3) { for (let i = 0; i < 14; i++) coqui(c, 120 + (i % 7) * 260 + (i > 6 ? 120 : 0), 300 + Math.floor(i / 7) * 160, .5, { t, gonfle: (Math.sin(t * 6 + i) > .3) ? 1 : 0 }); } },
    jeu: [['s6_00', 'vocabulaire', 1.6, 'fier'], ['s6_02', 'efficace', 1.6, 'fier'], ['s6_04', 'artistes', 1.6, 'clin']],
    gags: (C, T) => {
      T.ballon = M('s6_01', 'ballon'); T.hawai = M('s6_03', 'milliers'); T.star = M('s6_04', 'star');
      v0(C, 's6_00', 'alarme', '#0e1a3a', (c, d) => { voiture(c, 320, 300, .9, d, false); rond(c, 320, 160, 30 + Math.sin(d * 12) * 8, Math.sin(d * 12) > 0 ? ROUGE : '#ff9a4a'); }, 'g', 'UNE ALARME ?');
      v0(C, 's6_00', 'piece', '#f4ecd8', (c, d) => { rond(c, 320, 240, 130, '#d8b040'); lbl(c, '1 €', 320, 240, 70, '#8a6a10', '#d8b040'); coqui(c, 330, 300, .7, { t: d }); }, 'g', 'LA TAILLE D\'UNE PIÈCE');
      C.add((c, t) => { const a = M('s6_01', 'tondeuse'), b = F('s6_01'); if (t < a - .2 || t > b) return; c.save(); c.globalAlpha = fen(t, a - .2, b, .3); jaugeDb(c, 1720, 900, 560, .78 * clamp((t - a + .2) / 1.2), [[.78, 'TONDEUSE']]); c.restore(); });
      v(C, 's6_01', 'tondeuse', '#bfe8a0', (c, d) => { plein(c, ROUGE); c.beginPath(); c.roundRect(200, 240, 200, 100, 16); remplir(c); c.strokeStyle = T2; c.lineWidth = 8; c.beginPath(); c.moveTo(380, 240); c.lineTo(480, 120); c.stroke(); rond(c, 230, 350, 30, '#2a2a2a'); rond(c, 370, 350, 30, '#2a2a2a'); lbl(c, '=', 520, 280, 60); coqui(c, 580, 340, .3, { t: d, gonfle: 1 }); }, 'g', 'AUSSI FORTE QU\'UNE TONDEUSE');
      v(C, 's6_02', 'parties', '#0e1a3a', (c, d) => { lbl(c, 'CO', 200, 320, 80, '#7ac0ff', '#0e1a3a'); lbl(c, 'QUI', 440, 120, 80, '#ff8ac0', '#0e1a3a'); c.strokeStyle = '#fff'; c.lineWidth = 6; c.beginPath(); c.moveTo(260, 320); c.lineTo(380, 140); c.stroke(); }, 'g', 'DEUX NOTES');
      v(C, 's6_02', 'rival', '#0e1a3a', (c, d) => { coqui(c, 180, 360, .7, { t: d }); emo(c, 'colere', 200, 140, 60, d); lbl(c, '« CO »', 460, 200, 50, '#7ac0ff', '#0e1a3a'); }, 'g', 'LES MÂLES : « CO » = UN RIVAL');
      v(C, 's6_02', 'amoureux', '#0e1a3a', (c, d) => { coqui(c, 180, 360, .7, { t: d }); emo(c, 'coeurs', 200, 140, 60, d); lbl(c, '« QUI »', 460, 200, 50, '#ff8ac0', '#0e1a3a'); }, 'g', 'LES FEMELLES : « QUI » = L\'AMOUR');
      v(C, 's6_03', 'symbole', '#bfe4ff', (c, d) => { c.fillStyle = '#2a7ad8'; c.fillRect(60, 60, 520, 300); plein(c, '#3a9a4a'); c.beginPath(); c.ellipse(320, 230, 200, 60, 0, 0, 7); remplir(c); coqui(c, 330, 220, .6, { t: d, couronne: 1 }); }, 'g', 'LE SYMBOLE DE PORTO RICO');
      v(C, 's6_03', 'dorment', '#0e1a3a', (c, d) => { for (let i = 0; i < 3; i++) { plein(c, '#5a4a6a'); c.beginPath(); c.rect(80 + i * 170, 180, 140, 200); remplir(c); c.fillStyle = d > i * .4 ? JAUNE : '#2a2a3a'; c.fillRect(110 + i * 170, 220, 80, 70); } emo(c, 'colere', 320, 100, 60, d); }, 'g', 'À HAWAÏ, PLUS PERSONNE NE DORT');
    },
    fiche: { prenom: 'CORALIE', ligne: '« CO-QUI ! »\nTOUTE LA NUIT', val: .55 },
  });
}

// ===================================================================== 5. CYRIL, la cigale
const DEC_PROVENCE = { ciel: ['#5ab0f0', '#f8f0c8'], horizon: 700, soleil: [1600, 200, 'rgba(255,240,150,.9)'], arbres: ['pin', 8, '#4a6a3a'], collines: ['#c8b080', 3], sol: ['#e0c890', '#b8a060'], herbes: ['#c8b060', '#a89040'] };
const etatCyril = (t) => { const [n, p] = cycle(t, 6); return { vibre: p < .75 ? 1 : 0 }; };
function secCyril() {
  return sectionAnimal({ sid: 's5', num: 5, prenom: 'Cyril', espece: 'cigale  ·  régions chaudes du monde  ·  le bruit de la chaleur', ancre: 'cigale', decor: ['provence', DEC_PROVENCE], X: 860, Y: 520, S: 1.5, cote: 'g', ambiance: 'prairie',
    dessin: (c, x, y, s, o, t, T) => { const E = etatCyril(t), lv = fen(t, T.larve, T.remonte, .4), sil = fen(t, T.frais, T.thermo, .2); c.save(); c.translate(x, y); c.rotate(-Math.PI / 2 * (1 - lv)); cigale(c, 0, 0, s, { ...o, t, vibre: (1 - sil) * Math.max(o.act * E.vibre, fen(t, T.muscle, T.muscle + 4, .2)), coupe: fen(t, T.caisse, T.caisse + 4, .3), larve: lv }); c.restore(); if (sil < .5 && o.act * E.vibre > .5) ondes(c, x + 60, y, t, 1, 'rgba(255,255,255,.8)', 60, 360, -1, 1); },
    monde: (c, t, T) => { const lv = fen(t, T.larve, T.remonte, .4); plein(c, '#8a6a4a'); c.beginPath(); c.moveTo(760, H + 20); c.lineTo(790, -20); c.lineTo(950, -20); c.lineTo(980, H + 20); c.closePath(); remplir(c); c.save(); c.strokeStyle = 'rgba(60,40,20,.4)'; c.lineWidth = 5; for (let i = 0; i < 14; i++) { c.beginPath(); c.moveTo(790 + (i % 4) * 44, i * 80); c.lineTo(800 + (i % 4) * 44, i * 80 + 60); c.stroke(); } c.restore();
      if (lv > 0) { c.save(); c.globalAlpha = lv; c.fillStyle = '#6a4a2a'; c.fillRect(0, 0, W, H); c.strokeStyle = '#c8a070'; c.lineWidth = 18; for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(200 + i * 360, 0); c.quadraticCurveTo(300 + i * 300, 400, 600 + i * 200, H); c.stroke(); } c.restore(); } },
    jeu: [['s5_00', 'musique', 1.6, 'fier'], ['s5_01', 'ailes', 1.6, 'danse'], ['s5_04', 'longtemps', 1.6, 'fier']],
    gags: (C, T) => {
      T.muscle = M('s5_01', 'muscle'); T.caisse = M('s5_01', 'caisse'); T.frais = M('s5_03', 'frais'); T.thermo = M('s5_03', 'thermometre'); T.larve = M('s5_04', 'terre'); T.remonte = M('s5_04', 'remonte');
      v0(C, 's5_00', 'sud', '#f8f0c8', (c, d) => { soleil(c, 160, 140, 70, d, true); for (let i = 0; i < 3; i++) { c.save(); c.translate(300 + i * 100, 300); c.strokeStyle = '#4a6a3a'; c.lineWidth = 12; c.beginPath(); c.moveTo(0, 80); c.lineTo(0, -40); c.stroke(); rond(c, 0, -80, 60, '#4a6a3a'); c.restore(); } lbl(c, 'CRRRRR…', 440, 100, 40, '#8a6a10'); }, 'g', 'TU L\'AS DÉJÀ ENTENDU');
      v(C, 's5_01', 'cymbales', '#f8f0c8', (c, d) => { const k = Math.sin(d * 30) > 0; plein(c, '#c8c080'); c.beginPath(); c.ellipse(320, 230, 120, k ? 140 : 110, 0, 0, 7); remplir(c); c.strokeStyle = '#8a8a40'; c.lineWidth = 6; for (let i = -2; i <= 2; i++) { c.beginPath(); c.moveTo(220, 230 + i * 40); c.quadraticCurveTo(320, 230 + i * 40 + (k ? 20 : -20), 420, 230 + i * 40); c.stroke(); } lbl(c, 'CLIC-CLIC-CLIC', 320, 410, 34, ROUGE); }, 'g', 'DES CYMBALES SUR LE VENTRE');
      C.cpt(M('s5_01', 'centaines') - .1, 0, 400, ' / SEC.', W * .3, 300, 130, 'clics', M('s5_01', 'caisse') - .2);
      v(C, 's5_01', 'guitare', '#f8f0c8', (c, d) => { plein(c, '#c87a3a'); c.beginPath(); c.ellipse(260, 260, 120, 110, 0, 0, 7); c.ellipse(380, 260, 90, 80, 0, 0, 7); remplir(c); rond(c, 300, 260, 34, '#3a2a1a'); c.fillStyle = '#6a3a1a'; c.fillRect(440, 240, 160, 30); cigale(c, 320, 110, .5, { t: d, vibre: 1 }); }, 'g', 'UNE GUITARE AVEC DES AILES');
      C.add((c, t) => { const a = M('s5_02', 'marteau'), b = F('s5_02'); if (t < a - .2 || t > b) return; c.save(); c.globalAlpha = fen(t, a - .2, b, .3); jaugeDb(c, 1720, 900, 560, .9 * clamp((t - a + .2) / 1.2), [[.78, 'TONDEUSE'], [.9, 'MARTEAU-PIQUEUR']]); c.restore(); });
      v(C, 's5_02', 'chantier', '#f8d870', (c, d) => { c.fillStyle = '#2a2a2a'; for (let i = 0; i < 8; i++) c.fillRect(60 + i * 70, 340, 35, 30); c.save(); c.translate(320, 220 + Math.sin(d * 40) * 6); plein(c, '#e0a020'); c.beginPath(); c.rect(-30, -120, 60, 160); remplir(c); c.strokeStyle = T2; c.lineWidth = 12; c.beginPath(); c.moveTo(0, 40); c.lineTo(0, 120); c.stroke(); c.restore(); }, 'g', 'PLUS FORT QU\'UN CHANTIER');
      v(C, 's5_02', 'arbre', '#bfe4ff', (c, d) => { c.strokeStyle = '#6a4a2a'; c.lineWidth = 30; c.beginPath(); c.moveTo(320, 420); c.lineTo(320, 200); c.stroke(); rond(c, 320, 150, 150, '#4a7a3a'); for (let i = 0; i < 12; i++) cigale(c, 200 + (i % 4) * 80, 90 + Math.floor(i / 4) * 70, .18, { t: d + i, vibre: 1 }); }, 'g', 'DES CENTAINES DANS LE MÊME ARBRE');
      v(C, 's5_03', 'chaud', '#f8f0c8', (c, d) => { const k = clamp(d / 2); plein(c, '#fff'); c.beginPath(); c.roundRect(280, 60, 80, 300, 40); remplir(c); c.fillStyle = ROUGE; c.fillRect(300, 340 - k * 240, 40, k * 240); rond(c, 320, 370, 50, ROUGE); lbl(c, k > .5 ? 'CRRRRR !' : 'crr…', 500, 200, 30 + k * 20, ROUGE); }, 'g', 'PLUS IL FAIT CHAUD, PLUS IL CHANTE');
      v(C, 's5_03', 'silence', '#2a3a5a', (c, d) => { c.strokeStyle = '#9ac0ff'; c.lineWidth = 4; for (let i = 0; i < 30; i++) { const px = (i * 61) % 640, py = ((i * 37) + d * 400) % 420; c.beginPath(); c.moveTo(px, py); c.lineTo(px - 8, py + 30); c.stroke(); } lbl(c, '…', 320, 220, 90, '#fff', '#2a3a5a'); }, 'g', 'PLUIE = SILENCE');
      v(C, 's5_04', 'semaines', '#f8f0c8', (c, d) => { calendrier(c, 320, 130, .6, 'ÉTÉ'); lbl(c, 'SOUS TERRE : DES ANNÉES', 320, 270, 30, '#6a4a2a'); lbl(c, 'DEHORS : QUELQUES SEMAINES', 320, 340, 30, ROUGE); }, 'g', 'IL EN PROFITE');
    },
    fiche: { prenom: 'CYRIL', ligne: 'LE BRUIT\nDE LA CHALEUR', val: .9 },
  });
}
const calendrier = (c, x, y, s, mois) => { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#fff'); c.beginPath(); c.rect(-110, -130, 220, 260); remplir(c); c.fillStyle = ROUGE; c.fillRect(-108, -128, 216, 60); titre(c, mois, 0, 20, 44, { couleur: BRUN, contour: '#fff', ombre: false }); c.restore(); };

// ===================================================================== 4. HUBERT, le singe hurleur
const DEC_AUBE = { ciel: ['#f0a070', '#fde0b0'], horizon: 720, soleil: [1500, 640, 'rgba(255,200,140,.9)'], arbres: ['tropical', 12, '#3a6a3a'], collines: ['#5a8a5a', 4], sol: ['#3a6a3a', '#2a4a2a'], brume: 'rgba(255,230,210,.35)' };
const etatHubert = (t) => { const [n, p] = cycle(t, 8); return { hurle: fen(p, .4, .75, .06) }; };
function secHubert() {
  return sectionAnimal({ sid: 's4', num: 4, prenom: 'Hubert', espece: 'singe hurleur noir  ·  forêts d\'Amérique du Sud  ·  le réveil du matin', ancre: 'hurleur', decor: ['aube', DEC_AUBE], X: 900, Y: 620, S: 1.1, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => { const E = etatHubert(t); hurleur(c, x, y, s, { ...o, t, hurle: Math.max(o.act * E.hurle, fen(t, T.amplifie, T.amplifie + 3, .2), fen(t, T.chez, T.chez + 3, .2)), coupe: fen(t, T.cou, T.cou + 6, .3), ferme: Math.max(o.ferme, fen(t, T.dort, T.dort + 4, .3)) }); },
    avant: (c, t, T) => { plein(c, '#5a3a24'); c.beginPath(); c.moveTo(-20, 640); c.quadraticCurveTo(900, 600, W + 20, 660); c.lineTo(W + 20, 700); c.quadraticCurveTo(900, 650, -20, 690); c.closePath(); remplir(c); },
    monde: (c, t, T) => { if (t > T.groupes - .3 && t < T.groupes + 9) { for (const [x, k] of [[200, 0], [1720, 1]]) { hurleur(c, x, 520, .5, { t, hurle: Math.sin(t * 2 + k * 3) > .2 ? 1 : 0 }); } } },
    jeu: [['s4_00', 'nom', 1.6, 'fier'], ['s4_02', 'ecole', 1.6, 'clin']],
    gags: (C, T) => {
      T.cou = M('s4_01', 'cou'); T.amplifie = M('s4_01', 'amplifiee'); T.chez = M('s4_03', 'chez'); T.groupes = M('s4_03', 'groupes', 2); T.dort = M('s4_04', 'dort');
      v0(C, 's4_00', 'cinq', '#fde0b0', (c, d) => { horloge(c, 320, 220, 150, 5 / 12 + .0); lbl(c, '5 H 00', 320, 410, 40, ROUGE); }, 'g', 'CINQ HEURES DU MATIN');
      v0(C, 's4_00', 'reveillee', '#fde0b0', (c, d) => { for (let i = 0; i < 3; i++) bonhomme(c, 160 + i * 160, 400, .3, { animal: ['ours', 'lapin', 'renard'][i], haut: '#5a8ad8', bas: '#2a2a3a', yeux: 'ronds', bouche: 'o' }); emo(c, 'colere', 320, 100, 60, d); }, 'g', 'MERCI, HUBERT');
      C.lst(M('s4_00', 'feuilles') - .1, [['MANGER DES FEUILLES', M('s4_00', 'feuilles'), true], ['DORMIR', M('s4_00', 'dort'), true], ['HURLER', M('s4_00', 'hurle'), true]], 420, 220, 'AU PROGRAMME', F('s4_00') + .4);
      v(C, 's4_01', 'haut', '#fde0b0', (c, d) => { enceinte(c, 220, 380, .9, d, 1); hurleur(c, 450, 380, .45, { t: d, hurle: 1 }); }, 'g', 'UN HAUT-PARLEUR SOUS LE MENTON');
      v(C, 's4_02', 'kilometres', '#cfe8c0', (c, d) => { c.fillStyle = '#4a8a4a'; for (let i = 0; i < 30; i++) rond(c, 40 + (i % 10) * 64, 80 + Math.floor(i / 10) * 120, 40, i % 2 ? '#4a8a4a' : '#3a7a3a'); ondes(c, 100, 240, d, 1, 'rgba(255,255,255,.9)', 20, 560, -1.2, 1.2); hurleur(c, 100, 280, .2, { t: d, hurle: 1 }); lbl(c, '≈ 5 KM', 460, 380, 44, ROUGE); }, 'g', 'ENTENDU À DES KILOMÈTRES');
      v(C, 's4_02', 'rue', '#f4ecd8', (c, d) => { for (let i = 0; i < 4; i++) { plein(c, ['#e0a080', '#a0c0e0', '#e0d080', '#c0a0e0'][i]); c.beginPath(); c.rect(40 + i * 150, 140, 130, 200); remplir(c); c.fillStyle = JAUNE; c.fillRect(70 + i * 150, 180, 60, 50); } horloge(c, 540, 80, 50, 7.5 / 12); lbl(c, 'TOUT LE MONDE À L\'HEURE', 320, 390, 28, '#2a8a3a'); }, 'g', 'TOUT LE QUARTIER À L\'HEURE');
      v(C, 's4_03', 'battre', '#f4ecd8', (c, d) => { lbl(c, 'CRIER', 180, 160, 50, '#2a8a3a'); lbl(c, 'SE BATTRE', 460, 160, 50, '#8a8a8a'); X(c, 460, 160, 70, pop(d, .6)); hurleur(c, 180, 380, .3, { t: d, hurle: 1 }); }, 'g', 'CRIER POUR NE PAS SE BATTRE');
      v(C, 's4_03', 'classe', '#2a5a3a', (c, d) => { plein(c, '#2a5a3a'); c.beginPath(); c.rect(60, 60, 520, 200); remplir(c); lbl(c, 'CHUT !', 320, 160, 70, '#fff', '#2a5a3a'); }, 'g', 'PAS EN CLASSE');
      v(C, 's4_04', 'sourds', '#2a1a4a', (c, d) => { for (let i = 0; i < 3; i++) bonhomme(c, 160 + i * 160, 400, .3, { animal: ['chat', 'chien', 'lapin'][i], haut: '#c03a7a', bas: '#2a2a3a', yeux: 'ronds', bouche: 'o' }); lbl(c, '« QUOI ? »', 320, 90, 50, JAUNE, '#2a1a4a'); }, 'g', 'LES MUSICIENS SONT SOURDS');
    },
    fiche: { prenom: 'HUBERT', ligne: 'LE RÉVEIL\nÀ 5 KILOMÈTRES', val: 1 },
  });
}

// ===================================================================== 3. GASPARD, le kakapo
const DEC_NZ_NUIT = { ciel: ['#0e1a3a', '#2a3a5a'], horizon: 700, lune: [400, 180], arbres: ['sapin', 8, '#1a2a2a'], collines: ['#2a3a3a', 3], sol: ['#3a4a3a', '#2a3a2a'], herbes: ['#3a5a3a', '#4a6a4a'], etoiles: 1 };
const etatGaspard = (t) => { const [n, p] = cycle(t, 3.2); return { gonfle: fen(p, .1, .55, .1), boum: fen(p, .35, .6, .05) }; };
function secGaspard() {
  return sectionAnimal({ sid: 's3', num: 3, prenom: 'Gaspard', espece: 'kakapo  ·  Nouvelle-Zélande  ·  « Boum » dans un trou', ancre: 'kakapo', decor: ['nznuit', DEC_NZ_NUIT], X: 900, Y: GSOL, S: 1.2, cote: 'g', ambiance: 'grillons',
    dessin: (c, x, y, s, o, t, T) => { const E = etatGaspard(t), a = o.act; kakapo(c, x, y, s, { ...o, t, gonfle: Math.max(a * E.gonfle, fen(t, T.ballon, T.ballon + 4, .3)), boum: Math.max(a * E.boum, fen(t, T.km, T.km + 5, .3)), bol: Math.max(fen(t, T.bol, S_fin('s3') + 1, .5), a) }); },
    monde: (c, t, T) => { c.fillStyle = 'rgba(80,90,60,.5)'; c.beginPath(); c.ellipse(900, GSOL + 40, 900, 160, 0, Math.PI, 0); c.fill(); if (t > T.km - .3 && t < T.km + 8) kakapo(c, 1700, GSOL - 160, .3, { t, regard: [-1, 0] }); },
    jeu: [['s3_00', 'voler', 1.6, 'non'], ['s3_03', 'nationale', 1.6, 'fier'], ['s3_04', 'ridicule', 1.6, 'boude']],
    gags: (C, T) => {
      T.bol = M('s3_01', 'bol'); T.ballon = M('s3_01', 'ballon'); T.km = M('s3_02', 'kilometres');
      v0(C, 's3_00', 'tambour', '#2a3a5a', (c, d) => { plein(c, '#c04a3a'); c.beginPath(); c.ellipse(320, 160, 140, 40, 0, 0, 7); c.rect(180, 160, 280, 180); c.ellipse(320, 340, 140, 40, 0, 0, 7); remplir(c); X(c, 320, 240, 120, pop(d, .8)); }, 'g', 'PAS UN TAMBOUR');
      v(C, 's3_00', 'chat', '#f4ecd8', (c, d) => { kakapo(c, 200, 360, .5, { t: d }); bonhomme(c, 480, 400, .35, { animal: 'chat', haut: '#e0a020', bas: '#2a2a3a' }); lbl(c, '≈ 2 À 4 KG', 320, 70, 38, BRUN); }, 'g', 'GROS COMME UN CHAT');
      v(C, 's3_00', 'miel', '#f8e8b0', (c, d) => { plein(c, '#e0a020'); c.beginPath(); c.roundRect(240, 160, 160, 200, 20); remplir(c); lbl(c, 'MIEL', 320, 260, 40, BRUN, '#e0a020'); emo(c, 'coeurs', 500, 140, 60, d); }, 'g', 'IL SENT LE MIEL');
      v(C, 's3_01', 'concert', '#2a1a4a', (c, d) => { kakapo(c, 320, 380, .6, { t: d, bol: 1, gonfle: (Math.sin(d * 3) > 0) ? 1 : 0 }); lbl(c, 'SALLE DE CONCERT', 320, 60, 36, JAUNE, '#2a1a4a'); }, 'g', 'FAITE MAISON, AVEC SES PATTES');
      C.cpt(M('s3_02', 'milliers') - .1, 0, 1000, ' BOUMS', W * .3, 300, 130, 'par nuit (au moins)', M('s3_02', 'voisin') - .2);
      v(C, 's3_02', 'batteur', '#2a2a3a', (c, d) => { plein(c, '#c04a3a'); c.beginPath(); c.ellipse(320, 300, 120, 40, 0, 0, 7); remplir(c); bonhomme(c, 320, 280, .3, { animal: 'ours', haut: '#2a2a2a', bas: '#2a2a3a', bras: Math.sin(d * 14) }); lbl(c, 'BOUM BOUM BOUM', 320, 80, 36, JAUNE, '#2a2a3a'); }, 'g', 'LE VOISIN BATTEUR');
      C.cpt(M('s3_03', 'cinquantaine') - .1, 0, 50, '', W * .3, 300, 150, 'kakapos dans les années 90', M('s3_03', 'grace') - .2);
      C.cpt(M('s3_03', 'grace') - .1, 50, 250, '', W * .3, 300, 150, 'aujourd\'hui (environ)', M('s3_03', 'chanteur'));
      v(C, 's3_03', 'nom', '#f4ecd8', (c, d) => { for (let i = 0; i < 3; i++) { kakapo(c, 140 + i * 180, 380, .3, { t: d + i }); plein(c, '#fff'); c.beginPath(); c.rect(90 + i * 180, 200, 110, 50); remplir(c); lbl(c, ['ROGER', 'BLUE', 'SINBAD'][i], 145 + i * 180, 225, 22); } }, 'g', 'CHAQUE KAKAPO A UN NOM');
      C.add((c, t) => { const a = M('s3_04', 'loge'); if (t < a - .3 || t > S_fin('s3')) return; c.save(); c.translate(W * .72, lerp(-200, 380, easeOut((t - a) / .6))); plein(c, '#f4d040'); c.beginPath(); c.roundRect(-140, -60, 280, 120, 14); remplir(c); titre(c, 'LOGE : GASPARD', 0, -10, 32, { couleur: BRUN, contour: '#f4d040', ombre: false }); titre(c, '+ TERRE', 0, 32, 26, { couleur: '#6a4a2a', contour: '#f4d040', ombre: false }); c.restore(); });
    },
    fiche: { prenom: 'GASPARD', ligne: '« BOUM »\nDANS UN TROU', val: .85 },
  });
}

// ===================================================================== 2. PATRICK, la crevette-pistolet
const DEC_RECIF = { mer: ['#2a9ac0', '#0e4a7a'], sol: ['#e8d8a0', '#c8b070'], coraux: 1 };
const etatPatrick = (t) => { const [n, p] = cycle(t, 4); return { ouvre: p < .6 ? ease(p / .6) : 0, clac: fen(p, .6, .8, .01) }; };
function secPatrick() {
  return sectionAnimal({ sid: 's2', num: 2, prenom: 'Patrick', espece: 'crevette-pistolet  ·  mers chaudes du monde  ·  le claquement qui fait des étincelles', ancre: 'crevettePistolet', decor: ['recif', DEC_RECIF], X: 700, Y: 640, S: 1.3, cote: 'g', ambiance: 'ocean',
    dessin: (c, x, y, s, o, t, T) => { const E = etatPatrick(t), a = o.act, cl = Math.max(a * E.clac, fen(t, T.bulle, T.bulle + 1, .05), fen(t, T.eclair, T.eclair + 1.5, .05)); crevettePistolet(c, x, y, s, { ...o, t, ouvre: Math.max(a * E.ouvre, fen(t, T.ferme - .8, T.ferme, .3)), clac: cl }); if (cl > .5) ondes(c, x + 540 * s, y - 13 * s, t, 1, 'rgba(255,255,255,.9)', 60, 500, -1.5, 1.5); },
    monde: (c, t, T) => { for (let i = 0; i < 6; i++) { plein(c, ['#e06a8a', '#f0a040', '#a06ae0'][i % 3]); c.beginPath(); c.ellipse(120 + i * 340, GSOL - 30, 90, 140, 0, Math.PI, 0); remplir(c); } if (t > T.poisson - .3 && t < T.poisson + 6) { const st = t > T.poisson + 1.6; poissonFin(c, 1500, 560 + (st ? 40 : 0), 1.3, st ? Math.PI : 0, '#f4d040'); if (st) emote(c, 'etoiles', 1500, 470, 60, t, 1); }
      if (t > T.friture - .3 && t < T.friture + 10) for (let i = 0; i < 20; i++) if (Math.sin(t * 9 + i * 3.1) > .85) { c.fillStyle = 'rgba(255,255,220,.9)'; c.beginPath(); c.arc(80 + (i * 97) % W, GSOL - 20 - (i % 4) * 30, 18, 0, 7); c.fill(); } },
    jeu: [['s2_00', 'boxe', 1.6, 'fier'], ['s2_03', 'savoir', 1.6, 'fier']],
    gags: (C, T) => {
      T.ferme = M('s2_01', 'ferme'); T.bulle = M('s2_01', 'ecrase'); T.eclair = M('s2_02', 'eclair'); T.friture = M('s2_03', 'friture'); T.poisson = M0('s2_00', 'tirer');
      v(C, 's2_00', 'boxe', '#bfe4ff', (c, d) => { plein(c, ROUGE); c.beginPath(); c.ellipse(320, 220, 140, 110, 0, 0, 7); remplir(c); c.fillStyle = '#fff'; c.fillRect(220, 300, 200, 60); lbl(c, '=', 320, 400, 50); }, 'g', 'UN GANT DE BOXE');
      v(C, 's2_01', 'bulle', '#0e4a7a', (c, d) => { const k = clamp(d / 1.2); crevettePistolet(c, 160, 230, .35, { t: d, ouvre: 1 - k, clac: 0 }); c.strokeStyle = '#fff'; c.lineWidth = 6; c.setLineDash([14, 10]); c.beginPath(); c.moveTo(300, 225); c.lineTo(300 + k * 160, 225); c.stroke(); c.setLineDash([]); rond(c, 470, 225, 20 + k * 40, 'rgba(220,240,255,.7)'); lbl(c, 'JET D\'EAU → BULLE', 320, 380, 30, '#fff', '#0e4a7a'); }, 'g', 'IL CRÉE UNE BULLE');
      v(C, 's2_01', 'doigts', '#f4ecd8', (c, d) => { lbl(c, 'CLAC !', 320, 200, 90 + Math.sin(d * 8) * 10, ROUGE); rond(c, 320, 330, 50, 'rgba(220,240,255,.9)'); }, 'g', 'C\'EST LA BULLE QUI CLAQUE');
      v(C, 's2_02', 'degres', '#0e1a3a', (c, d) => { const k = clamp(d / 1.5); plein(c, '#fff'); c.beginPath(); c.roundRect(130, 60, 70, 300, 35); remplir(c); c.fillStyle = ROUGE; c.fillRect(148, 340 - k * 260, 34, k * 260); rond(c, 165, 370, 44, ROUGE); soleil(c, 440, 200, 90, d, false); lbl(c, '≈', 300, 200, 70, '#fff', '#0e1a3a'); }, 'g', 'PRESQUE LA SURFACE DU SOLEIL');
      v(C, 's2_03', 'mondiale', '#0e3a5a', (c, d) => { plein(c, '#5a6a5a'); c.beginPath(); c.ellipse(320, 220, 240, 60, 0, 0, 7); remplir(c); c.beginPath(); c.rect(280, 130, 70, 50); remplir(c); for (let i = 0; i < 10; i++) if (Math.sin(d * 9 + i * 2) > .6) rond(c, 60 + i * 55, 380, 12, '#fff8c0'); lbl(c, 'CHUT !', 320, 60, 40, '#fff', '#0e3a5a'); }, 'g', 'LES SOUS-MARINS SE CACHAIENT');
      C.add((c, t) => { const a = M('s2_04', 'aquariums'); if (t < a - .3 || t > S_fin('s2')) return; for (let i = 0; i < 3; i++) { c.save(); c.translate(1300 + i * 200, 360); plein(c, 'rgba(160,220,255,.6)'); c.beginPath(); c.rect(-80, -70, 160, 140); remplir(c); c.strokeStyle = '#fff'; c.lineWidth = 5; c.beginPath(); c.moveTo(-60, -60); c.lineTo(10, 0); c.lineTo(-20, 60); c.moveTo(10, 0); c.lineTo(70, -30); c.stroke(); c.restore(); } });
    },
    fiche: { prenom: 'PATRICK', ligne: 'LE CLAQUEMENT\nQUI FAIT DES ÉTINCELLES', val: 1.15 },
  });
}

// ===================================================================== 1. CHARLES, le cachalot
const DEC_ABYSSES = { mer: ['#0e2a5a', '#02040e'], sol: ['#0e1420', '#04060a'], teinte: 'rgba(0,10,40,.25)' };
const etatCharles = (t) => { const [n, p] = cycle(t, 5); return { clic: fen(p, .2, .7, .05) }; };
function secCharles() {
  return sectionAnimal({ sid: 's1', num: 1, prenom: 'Charles', espece: 'cachalot  ·  tous les océans  ·  le clic le plus fort du monde', ancre: 'cachalot', decor: ['abysses', DEC_ABYSSES], X: 820, Y: 520, S: .95, cote: 'g', ambiance: 'abysses',
    dessin: (c, x, y, s, o, t, T) => { const E = etatCharles(t), a = o.act; cachalot(c, x + Math.sin(t * .3) * 40 * a, y, s, { ...o, t, clic: Math.max(a * E.clic, fen(t, T.ecoute, T.ecoute + 6, .3), fen(t, T.codes, T.codes + 6, .3)), coupe: fen(t, T.huile, T.huile + 8, .4), souffle: fen(t, T.affiche, S_fin('s1') + 1, .4), plonge: fen(t, T.plonge, T.ecoute + 6, .6) * .35 }); },
    monde: (c, t, T) => { const k = fen(t, T.ecoute + 1, T.ecoute + 8, .5); if (k > 0) { c.save(); c.globalAlpha = k; c.strokeStyle = '#7af0ff'; c.lineWidth = 6; c.shadowColor = '#7af0ff'; c.shadowBlur = 20; c.save(); c.translate(1560, 760); c.beginPath(); c.ellipse(0, 0, 120, 40, 0, 0, 7); c.stroke(); for (let i = 0; i < 6; i++) { c.beginPath(); c.moveTo(-110, -10 + i * 4); c.quadraticCurveTo(-200, -20 + i * 14 + Math.sin(t * 3 + i) * 10, -300, i * 10); c.stroke(); } c.restore(); c.restore(); }
      if (t > T.codes - .3 && t < T.codes + 10) for (let i = 0; i < 2; i++) cachalot(c, 300 + i * 1300, 220 + i * 60, .25, { t: t + i, clic: 1 }); },
    jeu: [['s1_00', 'cerveau', 1.6, 'clin'], ['s1_03', 'cache', 1.6, 'rire']],
    gags: (C, T) => {
      T.huile = M('s1_01', 'huile'); T.plonge = M('s1_03', 'plonge'); T.ecoute = M('s1_03', 'ecoute'); T.codes = M('s1_04', 'codes'); T.affiche = M('s1_05', 'affiche');
      v(C, 's1_00', 'autobus', '#bfe4ff', (c, d) => { plein(c, JAUNE); c.beginPath(); c.roundRect(80, 300, 480, 100, 16); remplir(c); for (let i = 0; i < 5; i++) { c.fillStyle = '#bfe4ff'; c.fillRect(110 + i * 90, 315, 60, 40); } cachalot(c, 320, 170, .4, { t: d }); lbl(c, '≈ 15 M', 320, 40, 34); }, 'g', 'LA TAILLE D\'UN AUTOBUS');
      v(C, 's1_00', 'tiers', '#0e2a5a', (c, d) => { cachalot(c, 320, 240, .45, { t: d, coupe: 0 }); c.strokeStyle = JAUNE; c.lineWidth = 6; c.beginPath(); c.moveTo(366, 140); c.lineTo(366, 330); c.stroke(); lbl(c, '1/3', 450, 100, 50, JAUNE, '#0e2a5a'); }, 'g', 'UN TIERS DE TÊTE');
      v(C, 's1_01', 'lampe', '#1a1a2a', (c, d) => { plein(c, '#8a8a90'); c.beginPath(); c.roundRect(80, 200, 160, 60, 14); remplir(c); c.fillStyle = 'rgba(255,240,150,.7)'; c.beginPath(); c.moveTo(240, 210); c.lineTo(580, 100); c.lineTo(580, 360); c.lineTo(240, 250); c.closePath(); c.fill(); }, 'g', 'COMME UNE LAMPE DE POCHE');
      v(C, 's1_01', 'enceinte', '#0e2a5a', (c, d) => { enceinte(c, 320, 400, 1.1, d, 1); oeil(c, 230, 220, 14, { iris: '#1a1008', trait: T2, paupiere: '#2a2a2e' }); oeil(c, 410, 220, 14, { iris: '#1a1008', trait: T2, paupiere: '#2a2a2e' }); }, 'g', 'UNE ENCEINTE AVEC DES YEUX');
      C.add((c, t) => { const a = M('s1_02', 'forts'), b = F('s1_02'); if (t < a - .2 || t > b) return; c.save(); c.globalAlpha = fen(t, a - .2, b, .3); jaugeDb(c, 1720, 900, 560, 1.2 * clamp((t - a + .2) / 1.5), [[.55, 'CORALIE'], [.78, 'CYRIL'], [.9, 'HUBERT'], [1, 'PATRICK']]); c.restore(); });
      v(C, 's1_02', 'terre', '#f4ecd8', (c, d) => { c.save(); c.translate(Math.sin(d * 40) * 6, 0); plein(c, '#c8a070'); c.beginPath(); c.rect(40, 260, 560, 120); remplir(c); c.strokeStyle = T2; c.lineWidth = 6; c.beginPath(); c.moveTo(320, 260); c.lineTo(290, 320); c.lineTo(340, 350); c.lineTo(310, 380); c.stroke(); c.restore(); lbl(c, '« BONJOUR »', 320, 120, 50, ROUGE); }, 'g', 'UN TREMBLEMENT DE TERRE POLI');
      C.cpt(M('s1_03', 'mille') - .1, 0, 1000, ' M', W * .3, 300, 150, 'de profondeur (et plus)', M('s1_03', 'envoie') - .2);
      v(C, 's1_04', 'accent', '#0e2a5a', (c, d) => { for (let i = 0; i < 2; i++) { plein(c, '#fff'); c.beginPath(); c.roundRect(60 + i * 300, 80 + i * 140, 260, 100, 20); remplir(c); lbl(c, i ? '• • — • •' : '• • • — —', 190 + i * 300, 130 + i * 140, 34, BRUN); } }, 'g', 'CHAQUE FAMILLE A SON ACCENT');
      v(C, 's1_04', 'bateaux', '#0e2a5a', (c, d) => { plein(c, '#a03a3a'); c.beginPath(); c.moveTo(120, 120); c.lineTo(520, 120); c.lineTo(460, 200); c.lineTo(180, 200); c.closePath(); remplir(c); c.strokeStyle = '#fff'; c.lineWidth = 4; for (let i = 0; i < 3; i++) { c.beginPath(); c.arc(480, 250, 30 + i * 30, .3, 1.4); c.stroke(); } cachalot(c, 260, 340, .22, { t: d }); emo(c, 'colere', 340, 270, 50, d); }, 'g', 'ILS SE PLAIGNENT DES BATEAUX ?');
      C.add((c, t) => { const a = M('s1_05', 'maillot'); if (t < a - .3 || t > S_fin('s1')) return; c.save(); c.translate(W * .72, lerp(-200, 360, easeOut((t - a) / .6))); plein(c, '#3a8ad8'); c.beginPath(); c.moveTo(-90, -60); c.lineTo(90, -60); c.lineTo(60, 60); c.quadraticCurveTo(0, 20, -60, 60); c.closePath(); remplir(c); c.restore(); });
    },
    fiche: { prenom: 'CHARLES', ligne: 'LE CLIC\nLE PLUS FORT DU MONDE', val: 1.4 },
  });
}

// ===================================================================== CONCLUSION
function secConclusion() {
  return conclusionType({
    decor: ['festival', { interieur: ['#2a1a4a', '#1a0e2a'], sol: ['#3a2a2a', '#1a1010'] }],
    fond: (c, t) => { scene12(c, t); pancarteBuffet(c, W / 2, 130, 1, 'FESTIVAL SUPER-BÊTES'); enceinte(c, 160, 700, 1, t, 1); enceinte(c, W - 160, 700, 1, t, 1); },
    dessins: [(c, x, y, s, t, o) => coqui(c, x, y, .6 * s, { ...o, gonfle: 1 }), (c, x, y, s, t, o) => cigale(c, x, y - 60, .45 * s, { ...o, vibre: 1 }), (c, x, y, s, t, o) => hurleur(c, x - 10, y, .4 * s, { ...o, hurle: Math.sin(t * 2) > 0 ? 1 : 0 }), (c, x, y, s, t, o) => kakapo(c, x - 20, y, .5 * s, { ...o, bol: 1 }), (c, x, y, s, t, o) => crevettePistolet(c, x - 60, y - 50, .3 * s, o), (c, x, y, s, t, o) => { plein(c, 'rgba(120,200,255,.7)'); c.beginPath(); c.roundRect(x - 140, y - 120, 280, 120, 12); remplir(c); cachalot(c, x, y - 110, .22 * s, o); }],
    noms: ['Coralie', 'Cyril', 'Hubert', 'Gaspard', 'Patrick', 'Charles'], y: 900, pas: 300, echelles: [1.2, 1.2, 1.2, 1.2, 1.2, 1.2],
    commentaire: 'Moi : le narrateur.', tampon: 'JE T\'ENTENDS. MALHEUREUSEMENT.',
    gags: (C, T, S) => {
      C.eti(M('sconclusion_00', 'pardon'), 'BOUCHONS D\'OREILLES : INUTILES', W * .5, 300, F('sconclusion_00') + .3);
      C.mot(M('sconclusion_01', 'rien'), 'JAMAIS POUR RIEN', 'séduire · « c\'est chez moi » · chasser · voir', '#ff8ac0', F('sconclusion_01') + .3);
      C.tam(M('sconclusion_03', 'semaine'), 'À SUIVRE : LES VOYAGEURS', W * .5, H * .42, S.fin, ROUGE, -.06, 56);
    },
  });
}

monter({ s0: secOuverture(), s6: secCoralie(), s5: secCyril(), s4: secHubert(), s3: secGaspard(), s2: secPatrick(), s1: secCharles(), sconclusion: secConclusion() },
  { s6: ['N°6', 'CORALIE'], s5: ['N°5', 'CYRIL'], s4: ['N°4', 'HUBERT'], s3: ['N°3', 'GASPARD'], s2: ['N°2', 'PATRICK'], s1: ['N°1', 'CHARLES'], sconclusion: ['', 'RIDEAU'] });
