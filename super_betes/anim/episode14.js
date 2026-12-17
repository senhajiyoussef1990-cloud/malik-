// Saison 2, épisode 6 « Les Séducteurs » : Super-Bêtes Rencontres. Chaque gag est calé sur un mot de la narration (saison.js).
const TRANSITION = { couleur: ['#f05a9a', '#7a1a4a'], mot: 'RENCARD', fin: 'MATCH', bandeau: 'SUPER-BÊTES RENCONTRES · LE JURY EST SÉVÈRE' };
const FICHE_S2 = { entete: 'PROFIL DE RENCONTRE', couleur: '#e04a8a', champ: 'TECHNIQUE', jauge: 'CHARME', tampon: 'C\'EST UN MATCH !', tamponCouleur: '#e04a8a' };
Object.assign(ANCRES, { fregate: [108, -168, 40], crabeViolon: [0, -158, 40], manakin: [66, -140, 30], araigneePaon: [84, -70, 30], parotia: [70, -154, 30], menure: [90, -214, 35] });
const plateau = (c, t) => { c.fillStyle = '#5a1a3a'; c.fillRect(0, 0, W, H); for (let i = 0; i < 14; i++) coeurJ(c, (i * 173) % W, 80 + (i * 97) % 600 + Math.sin(t + i) * 10, 24 + (i % 3) * 10, ['rgba(255,120,180,.35)', 'rgba(255,200,220,.3)'][i % 2]); plein(c, '#c03a6a'); c.beginPath(); c.rect(0, 780, W, 300); remplir(c); pancarteBuffet(c, W / 2, 110, 1, 'SUPER-BÊTES RENCONTRES ♥'); };
const matchTombe = (C, a, b, x = W * .72, y = 380, txt = 'C\'EST UN MATCH !') => C.add((c, t) => { if (t < a - .3 || t > b) return; c.save(); c.translate(x, lerp(-200, y, easeOut((t - a) / .6))); c.rotate(-.06); coeurJ(c, 0, 0, 110, '#e04a8a'); titre(c, txt, 0, 0, txt.length > 12 ? 28 : 36, { couleur: '#fff', contour: '#a01a5a', ombre: false }); c.restore(); });

// ===================================================================== OUVERTURE
function secOuverture() {
  const S = TL.S.s0, C = Calques();
  const T = { normal: M('s0_00', 'normal'), cou: M('s0_00', 'cou'), rond: M('s0_00', 'rond'), roucoule: M('s0_00', 'roucoule'), tel: M('s0_00', 'telephone'), rateau: M('s0_00', 'rateau'), leo: M('s0_01', 'leopold'), vingt: M('s0_01', 'vingt'), alarme: M('s0_01', 'alarme'), quoi: M('s0_02', 'vraiment'), bienvenue: M('s0_02', 'bienvenue') };
  C.eti(T.normal - .1, 'CANDIDAT NORMAL', W * .5, 280, T.tel);
  C.tam(T.rateau, 'RÂTEAU', W * .5, H * .42, T.leo - .6, '#6a6a7a');
  C.cpt(T.vingt - .1, 0, 20, ' CHANTS', W * .3, 300, 130, 'différents, à lui tout seul', T.alarme - .1);
  C.eti(T.quoi - .1, 'VRAIMENT N\'IMPORTE QUOI', W * .5, 160, T.bienvenue - .2);
  C.add((c, t) => titreS2(c, t, T.bienvenue, S.fin, 6, 'LES SÉDUCTEURS', '#ff9ac8'), true);
  son('public', .3, .2); son('ding', T.normal, .4); son('piaille', T.roucoule, .35); son('tampon', T.rateau, .5); son('foret_jour', T.leo - .5, .3); son('photo', T.vingt + 1, .5); son('klaxon', T.alarme, .5); son('fanfare', T.bienvenue, .45);
  return (c, t) => {
    if (t < T.leo - .5) {
      plateau(c, t);
      const gonfle = t > T.cou ? 1 : 0, tourne = t > T.rond && t < T.tel;
      c.save(); c.translate(760, 860); if (tourne) c.scale(Math.cos(t * 4) > 0 ? 1 : -1, 1); c.translate(-760, -860); oiseauPerche(c, 760, 860, 1.4 * (1 + gonfle * .1), 'coucou', { t, bec: t > T.roucoule && t < T.tel ? Math.abs(Math.sin(t * 8)) : 0 }); c.restore();
      
      c.save(); c.translate(1240, 860); c.scale(-1, 1); oiseauPerche(c, 0, 0, 1.4, 'rousserolle', { t, regard: [0, .6] }); c.restore();
      if (t > T.tel - .3) { plein(c, '#2a2a3a'); c.beginPath(); c.roundRect(1100, 640, 70, 120, 12); remplir(c); c.fillStyle = '#7ac0ff'; c.fillRect(1108, 650, 54, 90); }
    } else {
      c.fillStyle = '#2a4a2a'; c.fillRect(0, 0, W, H);
      const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#5a8a5a'); g.addColorStop(1, '#2a4a2a'); c.fillStyle = g; c.fillRect(0, 0, W, H);
      for (let i = 0; i < 8; i++) { c.strokeStyle = '#3a6a3a'; c.lineWidth = 14; c.beginPath(); c.moveTo(100 + i * 260, H); c.quadraticCurveTo(160 + i * 260, 500, 60 + i * 260, 300); c.stroke(); }
      plein(c, '#6a4a2a'); c.beginPath(); c.ellipse(960, 900, 360, 90, 0, Math.PI, 0); remplir(c);
      menure(c, 900, 860, 1.6, { t, lyre: clamp((t - T.leo) / 1.5), chante: 1, danse: 1 });
      const bruits = [['📷', T.vingt + 1], ['🔔', T.vingt + 2], ['🚨', T.alarme]]; bruits.forEach(([e, a], i) => { if (t > a) { const k = pop(t - a, .5); titre(c, ['CLIC !', 'DING !', 'POUIN-POUIN !'][i], 1300 + i * 100, 300 + i * 160, 50 * k, { couleur: JAUNE }); } });
    }
    C.dessine(c, t);
    noir(c, 1 - t / .6);
  };
}

// ===================================================================== 6. FABIEN, la frégate
const DEC_ILE = { ciel: ['#5ac0f0', '#e8f8ff'], horizon: 700, soleil: [1600, 180, 'rgba(255,240,180,.9)'], eau: [680, '#2aa0c8'], sol: ['#e8d8a0', '#c8b070'] };
const etatFabien = (t) => { const [n, p] = cycle(t, 7); return { ballon: .6 + .4 * Math.sin(t * 1.5) ** 2, ailes: fen(p, .5, .8, .05) }; };
function secFabien() {
  return sectionAnimal({ sid: 's6', num: 6, prenom: 'Fabien', espece: 'frégate superbe  ·  îles tropicales  ·  le ballon rouge', ancre: 'fregate', decor: ['ile', DEC_ILE], X: 860, Y: 600, S: 1.3, cote: 'g', ambiance: 'ocean',
    dessin: (c, x, y, s, o, t, T) => { const E = etatFabien(t), a = o.act, vol = fen(t, T.vole, T.vole + 9, .3) > .5; if (vol) { const u = (t - T.vole) * .25; fregate(c, 400 + ((u * 1200) % 1600), 300 + Math.sin(t * 2) * 50, s * .7, { t, vol: 1 }); return; } fregate(c, x, y, s, { ...o, t, ballon: Math.max(fen(t, T.gonfle, S_fin('s6') + 1, .8), a * E.ballon) * (1 + fen(t, T.match, S_fin('s6') + 1, .4) * .25), ailes: Math.max(a * E.ailes, fen(t, T.panique, T.tambour + 2, .2)), tete: fen(t, T.panique, T.tambour + 2, .2) }); },
    monde: (c, t, T) => { plein(c, '#3a7a3a'); c.beginPath(); for (let i = 0; i < 6; i++) { c.moveTo(380 + i * 280 + 220, 720); c.ellipse(380 + i * 280, 720, 220, 140, 0, 0, Math.PI, true); } remplir(c); if (t > T.voisins - .3 && t < T.vole) for (const x of [380, 1420, 1700]) fregate(c, x, 610, .6, { t: t + x, ballon: .7 + .3 * Math.sin(t * 1.3 + x), ailes: fen(t, T.panique, T.tambour + 2, .2), tete: fen(t, T.panique, T.tambour + 2, .2) }); if (t > T.panique - .5 && t < T.tambour + 3) { c.save(); c.translate(((t - T.panique) * 300) % W, 160); c.scale(.4, .4); fregate(c, 0, 0, 1, { t, vol: 1 }); c.restore(); }
      if (t > T.vole && t < T.vole + 9) { const u = (t - T.vole) * .25; c.save(); c.translate(560 + ((u * 1200) % 1600), 280 + Math.sin(t * 2 + 1) * 50); oiseauPerche(c, 0, 0, 1.2, 'drongo', { t, aile: Math.abs(Math.sin(t * 12)) }); if (Math.sin(t * 2) > 0) poissonFin(c, 40, 40, .7, Math.PI / 2, '#c8d8e0'); c.restore(); } },
    jeu: [['s6_00', 'noir', 1.6, 'fier'], ['s6_03', 'parfait', 1.6, 'clin'], ['s6_04', 'marche', 1.6, 'fier']],
    gags: (C, T) => {
      T.gonfle = M('s6_00', 'gonfle'); T.voisins = M('s6_01', 'seul'); T.panique = M('s6_02', 'panique'); T.tambour = M('s6_02', 'tambour'); T.vole = M('s6_03', 'pourchasse'); T.match = M('s6_04', 'marche');
      v0(C, 's6_00', 'baudruche', '#fff0f4', (c, d) => { plein(c, '#e0202a'); c.beginPath(); c.ellipse(320, 200, 100, 120, 0, 0, 7); remplir(c); c.strokeStyle = T2; c.lineWidth = 3; c.beginPath(); c.moveTo(320, 320); c.quadraticCurveTo(300, 380, 330, 420); c.stroke(); emo(c, '?', 470, 120, 60, d); }, 'g', 'IL A AVALÉ UN BALLON ?');
      C.cpt(M('s6_00', 'deux') - .1, 0, 2, ' M', W * .3, 300, 150, 'd\'envergure (et plus)', M('s6_00', 'poche') - .1);
      C.cpt(M('s6_01', 'heures') - .1, 0, 6, ' H', W * .3, 300, 150, 'assis, ballon gonflé', M('s6_01', 'seul') - .1);
      v(C, 's6_01', 'anniversaire', '#fff0f4', (c, d) => { for (let i = 0; i < 5; i++) { plein(c, ['#e0202a', '#f4d040', '#3a8ad8', '#3ac06a', '#e04a8a'][i]); c.beginPath(); c.ellipse(120 + i * 100, 160 + Math.sin(d * 2 + i) * 10, 40, 50, 0, 0, 7); remplir(c); } lbl(c, 'JOYEUX ANNIVERSAIRE ?', 320, 380, 34, '#e04a8a'); }, 'g', 'ON DIRAIT UN ANNIVERSAIRE');
      C.eti(M('s6_02', 'choisis') - .1, '« CHOISIS-MOI ! MOI ! »', W * .5, 160, F('s6_02') + .3);
      v(C, 's6_03', 'impermeables', '#2aa0c8', (c, d) => { fregate(c, 320, 260 + clamp(d / 1.5) * 80, .35, { t: d, ferme: d > 1.2 ? 1 : 0 }); c.fillStyle = '#2a7ab0'; c.fillRect(0, 300, 640, 140); lbl(c, 'GLOU', 470, 380, 40, '#fff', '#2a7ab0'); }, 'g', 'PAS IMPERMÉABLE');
      v(C, 's6_04', 'foraine', '#fff0f4', (c, d) => { plein(c, '#e04a3a'); c.beginPath(); c.moveTo(120, 200); c.lineTo(320, 80); c.lineTo(520, 200); c.closePath(); remplir(c); c.fillStyle = '#fff'; for (let i = 0; i < 5; i++) c.fillRect(140 + i * 80, 200, 40, 180); lbl(c, 'BALLONS : 2 €', 320, 400, 34, ROUGE); }, 'g', 'ÇA S\'ACHÈTE À LA FÊTE FORAINE');
      matchTombe(C, T.match + .2, S_fin('s6'));
    },
    fiche: { prenom: 'FABIEN', ligne: 'LE BALLON ROUGE', val: .45 },
  });
}

// ===================================================================== 5. VICTOR, le crabe violoniste
const DEC_VASE = { ciel: ['#f0c890', '#fde8c8'], horizon: 600, soleil: [1500, 520, 'rgba(255,210,150,.9)'], eau: [580, '#6a90a0'], sol: ['#8a7a5a', '#5a4a3a'] };
function secVictor() {
  return sectionAnimal({ sid: 's5', num: 5, prenom: 'Victor', espece: 'crabe violoniste  ·  plages de vase  ·  la pince géante', ancre: 'crabeViolon', decor: ['vase', DEC_VASE], X: 860, Y: GSOL, S: 1.6, cote: 'g', ambiance: 'mangrove',
    dessin: (c, x, y, s, o, t, T) => { const sans = t > T.perd && t < T.repousse, leg = t >= T.repousse && t < S_fin('s5') - 8; crabeViolon(c, x + (fen(t, T.guide, T.guide + 6, .3) ? Math.sin(t * 2) * 60 : 0), y, s, { ...o, t, agite: Math.max(o.act, fen(t, T.agite, T.agite + 8, .3), fen(t, T.coucou, S_fin('s5') + 1, .3), fen(t, T.guide, T.guide + 6, .3)), sans, legere: leg, sourire: sans ? -.5 : .5 }); },
    monde: (c, t, T) => { c.fillStyle = '#3a2a1a'; for (let i = 0; i < 14; i++) { c.beginPath(); c.ellipse((i * 157) % W, GSOL - 40 + (i % 3) * 50, 30, 10, 0, 0, 7); c.fill(); } plein(c, '#3a2a1a'); c.beginPath(); c.ellipse(1200, GSOL + 10, 60, 18, 0, 0, 7); remplir(c);
      if (t > T.stade - .3 && t < T.stade + 9) for (let i = 0; i < 10; i++) crabeViolon(c, 120 + i * 190 + (i > 3 && i < 6 ? 600 : 0), GSOL - 180 + (i % 2) * 30, .55, { t: t + i * .3, agite: 1 });
      if (t > T.oiseau - .3 && t < T.oiseau + 3) { const u = clamp((t - T.oiseau) / 3); oiseauPerche(c, lerp(-100, 1200, u), lerp(200, 520, Math.sin(u * Math.PI)), 1.4, 'drongo', { t, aile: Math.abs(Math.sin(t * 14)) }); } },
    jeu: [['s5_00', 'rond', 1.6, 'tourne'], ['s5_03', 'appartement', 1.6, 'fier']],
    gags: (C, T) => {
      T.agite = M('s5_01', 'agite'); T.stade = M('s5_01', 'stade'); T.oiseau = M('s5_02', 'oiseau'); T.perd = M('s5_02', 'perd'); T.repousse = M('s5_02', 'repousse'); T.guide = M('s5_03', 'guide'); T.coucou = M('s5_04', 'coucou');
      C.cpt(M0('s5_00', 'heures') - .3, 0, 2, ' H', W * .3, 300, 150, 'de coucou', M('s5_00', 'numero'));
      v(C, 's5_00', 'moitie', '#f4ecd8', (c, d) => { balance(c, 320, 330, 1, 0); trace(c, ell(220, 230, 60, 30), '#3a8ad8', 4); trace(c, ell(420, 220, 70, 36), '#e0a020', 4); lbl(c, 'PINCE ≈ RESTE DU CORPS', 320, 70, 28); }, 'g', 'PRESQUE LA MOITIÉ DE SON POIDS');
      v(C, 's5_00', 'droit', '#f4ecd8', (c, d) => { bonhomme(c, 260 + Math.sin(d * 3) * 40, 410, .4, { animal: 'chat', haut: '#3a8ad8', bas: '#2a2a3a', yeux: 'ronds', jambes: d * 8 }); plein(c, '#e0a020'); c.beginPath(); c.ellipse(420 + Math.sin(d * 3) * 40, 260, 110, 70, 0, 0, 7); remplir(c); fleche(c, 120, 120, 200, 60, 1, ROUGE); }, 'g', 'TU MARCHERAIS EN ROND');
      C.eti(M('s5_01', 'vite') - .1, 'LE PLUS VITE · LE PLUS FORT · LE PLUS HAUT', W * .5, 160, F('s5_01') + .3);
      C.tam(M('s5_02', 'plastique'), 'PINCE EN PLASTIQUE', W * .62, H * .38, F('s5_02') + .4, '#2a8ad8', -.08, 56);
      v(C, 's5_03', 'inspecte', '#5a4a3a', (c, d) => { plein(c, '#8a7a5a'); c.beginPath(); c.rect(0, 0, 640, 440); remplir(c); c.fillStyle = '#3a2a1a'; c.beginPath(); c.moveTo(280, 0); c.quadraticCurveTo(200, 200, 320, 360); c.lineTo(400, 360); c.quadraticCurveTo(300, 200, 360, 0); c.fill(); lbl(c, '★ ★ ☆ ☆ ☆', 320, 400, 36, JAUNE, '#5a4a3a'); }, 'g', 'ELLE INSPECTE LE TERRIER');
      matchTombe(C, M('s5_04', 'coucou') + .3, S_fin('s5'));
    },
    fiche: { prenom: 'VICTOR', ligne: 'LA PINCE GÉANTE', val: .55 },
  });
}

// ===================================================================== 4. MAXIME, le manakin
const DEC_FORET_CA = { ciel: ['#4a8a5a', '#a8d0a0'], horizon: 720, arbres: ['tropical', 12, '#2a6a3a'], collines: ['#3a7a3a', 3], sol: ['#3a5a2a', '#2a3a1a'], brume: 'rgba(200,240,200,.25)' };
const etatMax = (t) => { const [n, p] = cycle(t, 6); return { glisse: p < .6 ? 1 : 0, dx: p < .6 ? -Math.sin(p / .6 * Math.PI) * 200 : 0, claque: fen(p, .65, .9, .02) }; };
function secMaxime() {
  return sectionAnimal({ sid: 's4', num: 4, prenom: 'Maxime', espece: 'manakin à tête rouge  ·  forêts d\'Amérique centrale  ·  le moonwalk', ancre: 'manakin', decor: ['foretca', DEC_FORET_CA], X: 960, Y: 600, S: 2.2, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => { const E = etatMax(t), a = o.act > .5, mw = fen(t, T.moon, T.moon + 8, .3) > .5; const dx = a ? E.dx : mw ? -Math.sin((t - T.moon) * 1.2) * 260 : 0; manakin(c, x + dx, y, s, { ...o, t, glisse: (a && E.glisse) || mw ? 1 : 0, claque: Math.max(a ? E.claque : 0, fen(t, T.clac, T.clac + 4, .1)) }); },
    avant: (c, t, T) => { plein(c, '#5a3a24'); c.beginPath(); c.rect(-20, 590, W + 40, 34); remplir(c); },
    monde: (c, t, T) => { if (t > T.disco - .3) bouleDisco(c, 960, 160, 60, t); const fe = fen(t, T.femelle, T.zappe + 1, .4) || fen(t, T.oui, S_fin('s4') + 1, .4); if (fe) { c.save(); c.globalAlpha = fe; manakin(c, 1550, 600, 1.8, { t, femelle: 1, regard: [-1, 0], ferme: t > T.zappe - .5 && t < T.zappe + 1 ? 1 : 0 }); c.restore(); } },
    jeu: [['s4_00', 'sport', 1.6, 'fier'], ['s4_04', 'style', 1.6, 'fier']],
    gags: (C, T) => {
      T.moon = M('s4_01', 'moonwalk'); T.disco = M('s4_01', 'glisse'); T.clac = M('s4_02', 'claquer'); T.femelle = M('s4_03', 'femelle'); T.zappe = M('s4_03', 'zappe'); T.oui = M('s4_04', 'oui');
      v0(C, 's4_00', 'reculant', '#a8d0a0', (c, d) => { manakin(c, 320 - Math.sin(d * 1.5) * 100, 360, 1.3, { t: d, glisse: 1 }); fleche(c, 420, 100, 220, 100, 1, ROUGE); }, 'g', 'IL AVANCE EN RECULANT');
      v(C, 's4_00', 'short', '#f4ecd8', (c, d) => { plein(c, '#e0202a'); c.beginPath(); c.arc(200, 220, 80, Math.PI, 0); c.closePath(); remplir(c); rond(c, 200, 140, 16, '#fff'); plein(c, '#f4d020'); c.beginPath(); c.rect(370, 180, 170, 100); remplir(c); c.fillStyle = '#f4d020'; lbl(c, 'BONNET', 200, 300, 30); lbl(c, 'SHORT', 455, 320, 30); }, 'g', 'UN BONNET ET UN SHORT DE SPORT');
      v(C, 's4_01', 'clip', '#1a1a2a', (c, d) => { tele(c, 320, 230, 1.2, d); X(c, 320, 230, 110, pop(d, .8)); }, 'g', 'IL N\'A JAMAIS VU DE CLIP');
      C.cpt(M('s4_01', 'milliers') - .1, 0, 1000, ' ANS', W * .3, 300, 130, 'de moonwalk (au moins)', F('s4_01') + .3);
      C.lst(M('s4_02', 'musique') - .1, [['MUSIQUE', M('s4_02', 'musique'), true], ['PAS', M('s4_02', 'pas'), true], ['EFFETS SPÉCIAUX', M('s4_02', 'effets'), true]], 1300, 220, 'SPECTACLE COMPLET', F('s4_02') + .4);
      v(C, 's4_03', 'compare', '#a8d0a0', (c, d) => { for (let i = 0; i < 3; i++) manakin(c, 140 + i * 180, 360, .8, { t: d + i, glisse: 1 }); lbl(c, '?', 320, 80, 70, ROUGE); }, 'g', 'ELLE COMPARE');
      C.tam(T.zappe, 'ZAPPÉ', W * .62, H * .4, T.zappe + 2.5, '#6a6a7a');
      matchTombe(C, T.oui + .2, S_fin('s4'));
    },
    fiche: { prenom: 'MAXIME', ligne: 'LE MOONWALK', val: .7 },
  });
}

// ===================================================================== 3. PAOLO, l'araignée-paon
const DEC_HERBE = { ciel: ['#c8e8a0', '#f4fae8'], horizon: 820, collines: ['#a8d080', 2], sol: ['#8ab050', '#6a9040'] };
const etatPaolo = (t) => { const [n, p] = cycle(t, 8); return { ev: fen(p, .2, .85, .1), danse: fen(p, .35, .8, .05) }; };
function secPaolo() {
  return sectionAnimal({ sid: 's3', num: 3, prenom: 'Paolo', espece: 'araignée-paon  ·  herbes d\'Australie  ·  la danse en couleurs', ancre: 'araigneePaon', decor: ['herbe', DEC_HERBE], X: 860, Y: GSOL, S: 2.4, cote: 'g', ambiance: 'prairie',
    dessin: (c, x, y, s, o, t, T) => { const E = etatPaolo(t), a = o.act; araigneePaon(c, x, y, s, { ...o, t, eventail: Math.max(a * E.ev, fen(t, T.deplie, S_fin('s3') + 1, .5)), danse: Math.max(a * E.danse, fen(t, T.danse, S_fin('s3') + 1, .3)) }); },
    monde: (c, t, T) => { c.strokeStyle = '#5a8a3a'; c.lineWidth = 26; for (let i = 0; i < 8; i++) { c.beginPath(); c.moveTo(i * 280 + 60, H); c.quadraticCurveTo(i * 280 + 120, 400, i * 280 + 40 + Math.sin(t + i) * 20, -20); c.stroke(); } const fe = fen(t, T.risque, T.menu + 2, .4); if (fe) { c.save(); c.globalAlpha = fe; araigneePaon(c, 1780, GSOL, 2.6, { t, femelle: 1, regard: [-1, 0] }); c.restore(); } },
    jeu: [['s3_00', 'colore', 1.6, 'fier'], ['s3_04', 'mignonne', 1.6, 'fier']],
    gags: (C, T) => {
      T.deplie = M('s3_01', 'deplie'); T.danse = M('s3_02', 'danse'); T.risque = M('s3_03', 'risques'); T.menu = M('s3_03', 'menu');
      v0(C, 's3_00', 'riz', '#f4ecd8', (c, d) => { for (let i = 0; i < 7; i++) { c.save(); c.translate(140 + i * 60, 300); c.rotate(i); trace(c, ell(0, 0, 18, 8), '#fff', 3); c.restore(); } araigneePaon(c, 330, 250, .2, { eventail: 1 }); lbl(c, 'TROUVE PAOLO', 320, 80, 34); }, 'g', 'LA TAILLE D\'UN GRAIN DE RIZ');
      v(C, 's3_00', 'crier', '#f4ecd8', (c, d) => { araigneePaon(c, 320, 380, 1.4, { t: d, eventail: 1 }); }, 'g', 'AVANT DE CRIER, REGARDEZ-LE');
      v(C, 's3_01', 'hawaienne', '#bfe8ff', (c, d) => { plein(c, '#f4a020'); c.beginPath(); c.moveTo(180, 100); c.lineTo(460, 100); c.lineTo(520, 180); c.lineTo(470, 220); c.lineTo(460, 400); c.lineTo(180, 400); c.lineTo(170, 220); c.lineTo(120, 180); c.closePath(); remplir(c); for (let i = 0; i < 8; i++) { rond(c, 220 + (i % 3) * 90, 160 + Math.floor(i / 3) * 90, 24, ['#e04a8a', '#3ac06a', '#2a6ad8'][i % 3]); } }, 'g', 'UNE CHEMISE HAWAÏENNE');
      v(C, 's3_02', 'vibrer', '#c8e8a0', (c, d) => { araigneePaon(c, 320, 300, .8, { t: d, eventail: 1, danse: 1 }); c.strokeStyle = '#e04a3a'; c.lineWidth = 4; for (let i = 0; i < 3; i++) { const u = (d + i / 3) % 1; c.globalAlpha = 1 - u; c.beginPath(); c.ellipse(320, 310, 60 + u * 260, 10 + u * 30, 0, 0, Math.PI); c.stroke(); } c.globalAlpha = 1; }, 'g', 'ELLE SENT LA MUSIQUE AVEC SES PATTES');
      v(C, 's3_02', 'membre', '#2a1a4a', (c, d) => { araigneePaon(c, 320, 380, .9, { t: d, eventail: 1, danse: 1 }); lbl(c, 'LE GROUPE : PAOLO', 320, 70, 34, JAUNE, '#2a1a4a'); }, 'g', 'UN GROUPE À UN SEUL MEMBRE');
      C.add((c, t) => { const a = T.risque, b = T.menu + 2; if (t < a || t > b) return; c.save(); c.globalAlpha = fen(t, a, b, .3); c.translate(1520, 260); plein(c, '#f4d020'); c.beginPath(); c.moveTo(0, -90); c.lineTo(100, 80); c.lineTo(-100, 80); c.closePath(); remplir(c); titre(c, 'DANGER', 0, 40, 30, { couleur: BRUN, contour: '#f4d020', ombre: false }); c.restore(); });
      C.tam(M('s3_03', 'diner'), 'AU MENU : PAOLO', W * .4, H * .36, T.menu + 2, ROUGE, -.06, 54);
      matchTombe(C, M('s3_04', 'impossible') + .2, S_fin('s3'), W * .72, 380, 'MATCH (OUF !)');
    },
    fiche: { prenom: 'PAOLO', ligne: 'LA DANSE\nEN COULEURS', val: .85 },
  });
}

// ===================================================================== 2. RAPHAËL, la parotia
const DEC_NG = { ciel: ['#2a5a3a', '#7aa87a'], horizon: 760, arbres: ['tropical', 14, '#1a4a2a'], collines: ['#2a5a3a', 3], sol: ['#4a3a24', '#2a2014'], brume: 'rgba(200,230,200,.2)' };
function secRaphael() {
  return sectionAnimal({ sid: 's2', num: 2, prenom: 'Raphaël', espece: 'parotia (oiseau de paradis)  ·  Nouvelle-Guinée  ·  le tutu', ancre: 'parotia', decor: ['ng', DEC_NG], X: 900, Y: GSOL, S: 1.7, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => { const tu = Math.max(fen(t, T.tutu, S_fin('s2') + 1, .6), o.act * fen(cycle(t, 9)[1], .3, .9, .1)); parotia(c, x, y, s, { ...o, t, tutu: tu, danse: Math.max(fen(t, T.danse, S_fin('s2') + 1, .3), o.act * tu) }); },
    monde: (c, t, T) => { const propre = clamp((t - T.nettoie) / 6); for (let i = 0; i < 40; i++) { const px = 560 + hash(i) * 760, py = GSOL - 20 + hash(i + 4) * 80; if (hash(i + 9) < propre) continue; feuille(c, px, py, .9, i, ['#7a5a2a', '#9a7a3a', '#5a7a2a'][i % 3]); } for (let i = 0; i < 30; i++) feuille(c, (i < 15 ? 80 + hash(i) * 400 : 1400 + hash(i) * 440), GSOL - 20 + hash(i + 4) * 100, .9, i, '#6a5a2a');
      plein(c, '#4a3020'); c.beginPath(); c.rect(1000, 240, 900, 30); remplir(c); if (t > T.femelle - .3) { oiseauPerche(c, 1500, 240, 1.4, 'rousserolle', { t, regard: [-.5, 1] }); } if (t > T.tutu + 2) { const g = c.createRadialGradient(900, GSOL - 140, 10, 900, GSOL - 140, 400); g.addColorStop(0, 'rgba(255,250,200,.35)'); g.addColorStop(1, 'rgba(255,250,200,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); } },
    jeu: [['s2_00', 'banal', 1.6, 'boude'], ['s2_04', 'menage', 1.6, 'fier']],
    gags: (C, T) => {
      T.nettoie = M('s2_01', 'nettoie'); T.femelle = M('s2_02', 'femelle'); T.tutu = M('s2_02', 'transforme'); T.danse = M('s2_03', 'danse');
      v(C, 's2_01', 'chambre', '#f4ecd8', (c, d) => { plein(c, '#a0c0e0'); c.beginPath(); c.rect(80, 260, 220, 100); remplir(c); for (let i = 0; i < 10; i++) { c.save(); c.translate(120 + (i * 53) % 440, 140 + (i * 31) % 220); c.rotate(i); plein(c, ['#e04a3a', '#3a8ad8', '#f4d040'][i % 3]); c.beginPath(); c.rect(-24, -14, 48, 28); remplir(c); c.restore(); } lbl(c, 'TA CHAMBRE', 320, 60, 34, ROUGE); }, 'g', 'JAMAIS RANGÉE COMME ÇA');
      v(C, 's2_02', 'ballerine', '#f8e0f0', (c, d) => { parotia(c, 320, 400, .8, { t: d, tutu: 1, danse: 1 }); }, 'g', 'UN TUTU NOIR');
      v(C, 's2_02', 'disco', '#1a1a2a', (c, d) => { bouleDisco(c, 320, 220, 110, d); }, 'g', 'COMME UNE BOULE DISCO');
      v(C, 's2_03', 'haut', '#7aa87a', (c, d) => { c.save(); c.translate(320, 230); const r = 150; plein(c, '#14141a'); c.beginPath(); for (let i = 0; i < 40; i++) { const a = i / 40 * 6.283, rr = i % 2 ? r * .9 : r; c.lineTo(Math.cos(a) * rr, Math.sin(a) * rr); } c.closePath(); remplir(c); const cl = Math.sin(d * 3) > .6; oeil(c, -40, -20, 24, { iris: '#4ac0ff', trait: T2, paupiere: '#14141a', ferme: cl ? 1 : 0 }); oeil(c, 40, -20, 24, { iris: '#4ac0ff', trait: T2, paupiere: '#14141a' }); c.restore(); }, 'g', 'VU D\'EN HAUT');
      v(C, 's2_03', 'abat', '#f4ecd8', (c, d) => { plein(c, '#e8c070'); c.beginPath(); c.moveTo(220, 100); c.lineTo(420, 100); c.lineTo(500, 260); c.lineTo(140, 260); c.closePath(); remplir(c); c.strokeStyle = T2; c.lineWidth = 10; c.beginPath(); c.moveTo(320, 260); c.lineTo(320, 400); c.stroke(); }, 'g', 'DÉGUISÉ EN ABAT-JOUR');
      matchTombe(C, M('s2_03', 'marche') + .2, S_fin('s2'));
    },
    fiche: { prenom: 'RAPHAËL', ligne: 'LE TUTU', val: 1 },
  });
}

// ===================================================================== 1. LÉOPOLD, le ménure
const DEC_FOUGERES = { ciel: ['#3a6a4a', '#9ac0a0'], horizon: 760, arbres: ['tropical', 12, '#2a5a3a'], collines: ['#3a6a4a', 3], sol: ['#4a3a2a', '#2a2018'], brume: 'rgba(220,240,230,.25)' };
const etatLeopold = (t) => { const [n, p] = cycle(t, 10); return { lyre: fen(p, .2, .9, .1), chante: fen(p, .3, .85, .05) }; };
function secLeopold() {
  return sectionAnimal({ sid: 's1', num: 1, prenom: 'Léopold', espece: 'ménure superbe  ·  forêts humides d\'Australie  ·  tous les bruits du monde', ancre: 'menure', decor: ['fougeres', DEC_FOUGERES], X: 880, Y: GSOL - 40, S: 1.5, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => { const E = etatLeopold(t), a = o.act; menure(c, x, y, s, { ...o, t, lyre: Math.max(a * E.lyre, fen(t, T.voile, S_fin('s1') + 1, .6)), chante: Math.max(a * E.chante, fen(t, T.imite, T.moderne + 1, .2), fen(t, T.final, S_fin('s1') + 1, .2)), danse: fen(t, T.danse, T.musicale + 2, .3) }); },
    monde: (c, t, T) => { for (let i = 0; i < 6; i++) { c.save(); c.translate(150 + i * 340, GSOL + 40); for (let k = 0; k < 7; k++) { c.save(); c.rotate(-1.4 + k * .45); c.strokeStyle = '#3a7a3a'; c.lineWidth = 10; c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(80, -160, 30, -300); c.stroke(); c.restore(); } c.restore(); } plein(c, '#6a4a2a'); c.beginPath(); c.ellipse(880, GSOL - 20, 320, 70, 0, Math.PI, 0); remplir(c);
      const fe = fen(t, T.final - 2, S_fin('s1') + 1, .4); if (fe) { c.save(); c.globalAlpha = fe; menure(c, 1500, GSOL - 30, 1.1, { t, regard: [-1, 0] }); c.restore(); } },
    jeu: [['s1_02', 'frequence', 1.6, 'fier'], ['s1_05', 'telephone', 1.6, 'clin']],
    gags: (C, T) => {
      T.voile = M('s1_01', 'voile'); T.imite = M('s1_03', 'imiter'); T.moderne = M('s1_03', 'moderne'); T.danse = M('s1_04', 'danse'); T.musicale = M('s1_04', 'musicale'); T.final = M('s1_05', 'mille');
      const bulles = [['PERROQUET', '#3ac06a'], ['KOOKABURRA « HA HA HA »', '#a07a50'], ['OISEAU-CLOCHE « DING »', '#e0c020'], ['PERROQUET', '#e04a3a']];
      bulles.forEach(([n, col], i) => C.add((c, t) => { const a = M0('s1_00', ['perroquet', 'kookaburra', 'cloche', 'autre'][i]); if (t < a || t > M0('s1_00', 'meme') + 1.5) return; const k = pop(t - a, .4); c.save(); c.translate(1200 + (i % 2) * 360, 220 + i * 150); c.scale(k, k); plein(c, '#fff'); c.beginPath(); c.ellipse(0, 0, 170, 60, 0, 0, 7); remplir(c); titre(c, n, 0, 0, n.length > 12 ? 22 : 30, { couleur: col, contour: '#fff', ombre: false }); c.restore(); }));
      C.tam(M0('s1_00', 'meme'), 'LE MÊME OISEAU', W * .5, H * .42, M('s1_00', 'numero'), '#2a8a3a');
      v(C, 's1_01', 'estrade', '#9ac0a0', (c, d) => { plein(c, '#6a4a2a'); for (let i = 0; i < 3; i++) { c.beginPath(); c.ellipse(120 + i * 200, 380 - (i % 2) * 120, 70, 24, 0, Math.PI, 0); remplir(c); } const k = Math.floor(d / 1.2) % 3; menure(c, 120 + k * 200, 380 - (k % 2) * 120, .3, { t: d, lyre: 1 }); }, 'g', 'UNE TOURNÉE DE CONCERTS');
      v(C, 's1_02', 'radio', '#f4ecd8', (c, d) => { plein(c, '#a0603a'); c.beginPath(); c.roundRect(120, 140, 400, 220, 30); remplir(c); rond(c, 230, 250, 70, '#3a2a1a'); c.fillStyle = '#f4e8c0'; c.fillRect(340, 180, 140, 50); c.fillStyle = ROUGE; c.fillRect(350 + ((d * 40) % 120), 180, 6, 50); }, 'g', 'LA RADIO DE LA FORÊT');
      C.cpt(M('s1_02', 'dizaines') - .1, 0, 20, ' ESPÈCES', W * .3, 300, 130, 'imitées (et plus)', M('s1_02', 'trompent'));
      const brt = [['CLIC-CLIC ! 📷', 'photo'], ['POUIN-POUIN !', 'alarmes'], ['VRRRRRR !', 'chantier']];
      brt.forEach(([w, m], i) => { const a = M('s1_03', m); son(['photo', 'sirene', 'centrifugeuse'][i], a, .45); C.add((c, t) => { if (t < a || t > T.moderne + 1) return; const k = pop(t - a, .4); titre(c, w, 1320 + (i - 1) * 120, 260 + i * 160, 56 * k, { couleur: [JAUNE, ROUGE, '#ff9a2a'][i] }); }); });
      v(C, 's1_03', 'tronconneuse', '#f4ecd8', (c, d) => { c.save(); c.translate(320, 240); c.rotate(Math.sin(d * 30) * .03); plein(c, '#e07a20'); c.beginPath(); c.roundRect(-160, -60, 180, 120, 20); remplir(c); plein(c, '#a0a0a8'); c.beginPath(); c.roundRect(20, -30, 220, 60, 30); remplir(c); c.restore(); }, 'g', 'IL N\'EN A JAMAIS VU');
      v(C, 's1_04', 'musicale', '#2a1a4a', (c, d) => { menure(c, 320, 400, .5, { t: d, lyre: 1, chante: 1, danse: 1 }); for (let i = 0; i < 5; i++) titre(c, '♪', 80 + i * 120, 80 + Math.sin(d * 3 + i) * 20, 44, { couleur: JAUNE, contour: '#2a1a4a', ombre: false }); }, 'g', 'UNE COMÉDIE MUSICALE');
      matchTombe(C, M('s1_05', 'talentueux') + .2, S_fin('s1'));
    },
    fiche: { prenom: 'LÉOPOLD', ligne: 'TOUS LES BRUITS\nDU MONDE', val: 1.3 },
  });
}

// ===================================================================== CONCLUSION
function secConclusion() {
  return conclusionType({
    decor: ['plateau', { interieur: ['#5a1a3a', '#3a0e2a'], sol: ['#c03a6a', '#8a1a4a'] }],
    fond: (c, t) => { plateau(c, t); for (let i = 0; i < 6; i++) { const x = W / 2 + (i - 2.5) * 300; coeurJ(c, x, 760, 120, '#e04a7a'); } },
    dessins: [(c, x, y, s, t, o) => fregate(c, x, y, .5 * s, { ...o, ballon: 1 }), (c, x, y, s, t, o) => crabeViolon(c, x - 20, y, .7 * s, { ...o, agite: 1 }), (c, x, y, s, t, o) => manakin(c, x, y, 1 * s, { ...o, glisse: 1 }), (c, x, y, s, t, o) => araigneePaon(c, x - 10, y, .9 * s, { ...o, eventail: 1 }), (c, x, y, s, t, o) => parotia(c, x, y, .6 * s, { ...o, tutu: 1 }), (c, x, y, s, t, o) => menure(c, x, y, .5 * s, { ...o, lyre: 1 })],
    noms: ['Fabien', 'Victor', 'Maxime', 'Paolo', 'Raphaël', 'Léopold'], y: 900, pas: 300, echelles: [1.2, 1.2, 1.2, 1.2, 1.2, 1.2],
    commentaire: 'Moi : le ballon de Fabien.', tampon: 'ÉVITE LA TECHNIQUE DE PAOLO',
    gags: (C, T, S) => {
      C.eti(M('sconclusion_00', 'sauf'), 'TOUS EN COUPLE… SAUF LE PRÉSENTATEUR', W * .5, 300, F('sconclusion_00') + .3);
      C.mot(M('sconclusion_01', 'ridicule'), 'BEAUCOUP DE RIDICULE', 'mais ça vaut le coup', '#ff9ac8', F('sconclusion_01') + .3);
      C.tam(M('sconclusion_03', 'semaine'), 'À SUIVRE : LES COLOCS', W * .5, H * .42, S.fin, ROUGE, -.06, 56);
    },
  });
}

monter({ s0: secOuverture(), s6: secFabien(), s5: secVictor(), s4: secMaxime(), s3: secPaolo(), s2: secRaphael(), s1: secLeopold(), sconclusion: secConclusion() },
  { s6: ['N°6', 'FABIEN'], s5: ['N°5', 'VICTOR'], s4: ['N°4', 'MAXIME'], s3: ['N°3', 'PAOLO'], s2: ['N°2', 'RAPHAËL'], s1: ['N°1', 'LÉOPOLD'], sconclusion: ['', 'MATCH'] });
