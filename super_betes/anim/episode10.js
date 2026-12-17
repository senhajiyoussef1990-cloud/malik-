// Saison 2, épisode 2 « Les Déguisés » : le championnat de cache-cache Super-Bêtes. Chaque gag est calé sur un mot de la narration (saison.js).
const TRANSITION = { couleur: ['#3a8a4a', '#0e3a1a'], mot: 'CACHÉ', fin: 'TROUVÉS !', bandeau: 'CHAMPIONNAT DE CACHE-CACHE' };
const FICHE_S2 = { entete: 'CHAMPIONNAT DE CACHE-CACHE', couleur: '#2a7a3a', champ: 'DÉGUISEMENT', jauge: 'INVISIBILITÉ', tampon: 'INTROUVABLE' };
Object.assign(ANCRES, { phasme: [224, -74, 35], kallima: [84, -54, 30], chenilleSerpent: [156, -38, 30], poissonPierre: [124, -176, 45], ibijau: [20, -268, 45], seiche: [100, -22, 50] });
const loupeM = (c, x, y, r) => { c.save(); c.strokeStyle = BRUN; c.lineWidth = r * .16; c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke(); c.lineWidth = r * .22; c.lineCap = 'round'; c.beginPath(); c.moveTo(x + r * .7, y + r * .7); c.lineTo(x + r * 1.5, y + r * 1.5); c.stroke(); c.fillStyle = 'rgba(200,230,255,.25)'; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.restore(); };
function girafeSimple(c, x, y, s, t = 0) { c.save(); c.translate(x, y); c.scale(s, s); c.strokeStyle = T2; c.lineWidth = 64; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.lineTo(30, -380); c.stroke(); c.strokeStyle = '#f0c060'; c.lineWidth = 52; c.stroke(); for (let i = 0; i < 5; i++) rond(c, 8 + i * 5, -40 - i * 70, 12, '#b87a3a'); trace(c, lisse([[0, -380], [90, -400], [110, -370], [40, -350]]), '#f0c060', 6); oeil(c, 50, -390, 9, { iris: '#1a1008' }); for (const dx of [10, 30]) { c.strokeStyle = T2; c.lineWidth = 6; c.beginPath(); c.moveTo(dx, -400); c.lineTo(dx, -430); c.stroke(); rond(c, dx, -432, 7, '#b87a3a'); } c.restore(); }
const buisson = (c, x, y, s, col = '#4a9a3a') => { c.save(); c.translate(x, y); c.scale(s, s); for (const [dx, dy, r] of [[-80, -40, 70], [0, -70, 90], [90, -40, 70]]) trace(c, ell(dx, dy, r, r * .8), col, 6); c.restore(); };
const algueS = (c, x, y, h, t, col = '#4a9a5a') => { c.strokeStyle = BRUN; c.lineWidth = 18; c.lineCap = 'round'; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + Math.sin(t) * 30, y - h / 2, x + Math.sin(t * 1.3) * 20, y - h); c.stroke(); c.strokeStyle = col; c.lineWidth = 10; c.stroke(); };

// ===================================================================== OUVERTURE : les candidats normaux, puis Simone
function secOuverture() {
  const S = TL.S.s0, C = Calques();
  const T = { elephant: M('s0_00', 'elephant'), girafe: M('s0_00', 'girafe'), trouves: M('s0_00', 'trouves'), elimines: M('s0_00', 'elimines'), simone: M('s0_01', 'simone'), vue: M('s0_01', 'vue'), bienvenue: M('s0_02', 'bienvenue') };
  C.tam(T.elimines, 'ÉLIMINÉS', W * .7, H * .3, T.simone - .8, ROUGE);
  C.eti(M('s0_01', 'debut'), 'ELLE ÉTAIT LÀ DEPUIS LE DÉBUT', W * .5, 150, M('s0_01', 'vue') - .2);
  C.eti(M('s0_02', 'halloween') - .3, 'MIEUX DÉGUISÉS QUE TOI À HALLOWEEN', W * .5, 150, T.bienvenue - .2);
  C.add((c, t) => titreS2(c, t, T.bienvenue, S.fin, 2, 'LES DÉGUISÉS', '#8af07a'), true);
  son('ding', T.elephant, .4); son('ding', T.girafe, .4); son('pop', T.trouves, .4); son('tampon', T.elimines, .5); son('whoosh', T.simone - 4, .5); son('bulles', T.simone - 1, .4); son('fanfare', T.bienvenue, .45);
  const t2 = T.simone - 4;
  return (c, t) => {
    if (t < t2) {
      ciel(c, '#9ad0f0', '#e8f8ff'); c.save(); c.scale(3, 2.57); c.restore();
      const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#9ad0f0'); g.addColorStop(1, '#e8f8ff'); c.fillStyle = g; c.fillRect(0, 0, W, H);
      plein(c, '#d8b880'); c.beginPath(); c.rect(0, 760, W, 320); remplir(c);
      arbre(c, 'feuillu', 300, 800, 520, '#4a9a3a', () => .5);
      bonhomme(c, 420, 900, .75, { animal: 'lapin', haut: '#e04a4a', bas: '#3a3a5a', brasG: 2.6, brasD: -2.6, yeux: 'fermes', bouche: 'o' });
      if (Math.floor(t * 1.2) % 2) lbl(c, ['1…', '2…', '3…', '4…'][Math.floor(t) % 4], 420, 360, 50, BRUN);
      plein(c, '#c8c8d0'); c.beginPath(); c.rect(1000, 380, 30, 520); remplir(c); elephant(c, 1060, 930, .5, { t });
      girafeSimple(c, 1560, 900, 1, t); buisson(c, 1560, 920, 1.1);
      if (t > T.trouves) { lbl(c, 'TROUVÉ !', 1060, 300, 50, ROUGE); } if (t > T.trouves + .6) lbl(c, 'TROUVÉE !', 1600, 380, 50, ROUGE);
    } else {
      const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#3a8ab8'); g.addColorStop(1, '#1a4a6a'); c.fillStyle = g; c.fillRect(0, 0, W, H);
      c.fillStyle = '#d8c8a0'; c.beginPath(); c.moveTo(0, 700); c.quadraticCurveTo(W / 2, 660, W, 720); c.lineTo(W, H); c.lineTo(0, H); c.fill();
      for (let i = 0; i < 9; i++) algueS(c, 100 + i * 220, 760 + (i % 2) * 40, 200 + (i % 3) * 80, t + i);
      const k = clamp((t - T.simone + 1.5) / 1.2), part = clamp((t - T.simone - 1) / 3);
      seiche(c, 960 + part * 900, 760 - part * 200, .9, { t, motif: k < .5 ? 'sable' : 'raye', camo: 1 - k, ferme: k < .3 ? 1 : 0 });
    }
    C.dessine(c, t);
    noir(c, 1 - t / .6);
  };
}

// ===================================================================== 6. PHILIPPE, le phasme
const DEC_FORET_T = { ciel: ['#6aa86a', '#c8e8b0'], horizon: 700, arbres: ['tropical', 12, '#2a6a3a'], collines: ['#4a8a4a', 3], brume: 'rgba(220,240,200,.5)', sol: ['#4a7a3a', '#2a4a1a'], herbes: ['#3a7a2a', '#5a9a3a'] };
const etatPhilippe = (t) => { const [n, p] = cycle(t, 12); const avance = p < .3 ? ease(p / .3) : p < .5 ? 1 : p < .8 ? 1 - ease((p - .5) / .3) : 0; return { dx: avance * 160, marche: (p < .3 || (p > .5 && p < .8)) ? t * 2.5 : 0, oiseau: fen(p, .35, .7, .05) }; };
function activitePhilippe(c, t, k) { const E = etatPhilippe(t); if (k <= 0 || E.oiseau <= 0) return; c.save(); c.globalAlpha = k * E.oiseau; oiseau(c, 1500, 520 + Math.sin(t * 2) * 4, 1.6, t); emote(c, '?', 1540, 420, 40, t, 1); c.restore(); }
function secPhilippe() {
  const Y = 640;
  return sectionAnimal({ sid: 's6', num: 6, prenom: 'Philippe', espece: 'phasme  ·  forêts tropicales  ·  déguisé en brindille', ancre: 'phasme', decor: ['forett', DEC_FORET_T], X: 820, Y, S: 1.3, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => { const E = etatPhilippe(t), a = o.act; phasme(c, x + E.dx * a, y, s * (1 + fen(t, T.long, T.long + 6, .5) * .3), { ...o, t, balance: Math.max(a, fen(t, T.balance, T.balance + 8, .5)), marche: a * E.marche + fen(t, T.balance, T.balance + 8) * t * 2.5 }); },
    activite: (c, t, T, k) => activitePhilippe(c, t, k),
    monde: (c, t, T) => { plein(c, '#6a4a2a'); c.beginPath(); c.moveTo(-50, Y - 6); c.quadraticCurveTo(900, Y - 30, 2000, Y); c.lineTo(2000, Y + 40); c.quadraticCurveTo(900, Y + 14, -50, Y + 34); c.closePath(); remplir(c); for (let i = 0; i < 6; i++) { c.save(); c.translate(200 + i * 300, Y + 10); c.rotate(.6 + (i % 2) * .4); trace(c, ell(70, 0, 80, 26), i % 2 ? '#4a9a3a' : '#5aa848', 5); c.restore(); }
      if (t < T.trouve) { const k = (t - TL.S.s6.debut) * .4; loupeM(c, 900 + Math.sin(k) * 600, 500 + Math.cos(k * 1.3) * 120, 90); } },
    jeu: [['s6_00', 'humour', 1.6, 'clin'], ['s6_01', 'dejeuner', 1.4, 'fier'], ['s6_03', 'brindille', 1.6, 'fier']],
    gags: (C, T) => {
      T.trouve = M('s6_00', 'numero'); T.balance = M('s6_02', 'balance'); T.long = M('s6_03', 'soixante');
      C.eti(M0('s6_00', 'pattes') - .3, 'LA BRINDILLE QUI A DES PATTES', W * .5, 160, T.trouve);
      v(C, 's6_00', 'fantome', '#e8e8f8', (c, d) => { plein(c, '#fff'); c.beginPath(); c.moveTo(220, 340); c.lineTo(220, 160); c.quadraticCurveTo(320, 40, 420, 160); c.lineTo(420, 340); for (let i = 0; i < 4; i++) c.lineTo(395 - i * 50, 320 + (i % 2) * 20); c.closePath(); remplir(c); rond(c, 290, 180, 14, BRUN); rond(c, 350, 180, 14, BRUN); lbl(c, 'PHASMA = FANTÔME', 320, 390, 30, '#6a3aa0'); }, 'g', 'UN NOM DE FANTÔME');
      v(C, 's6_01', 'noeuds', '#c8e8b0', (c, d) => { c.save(); c.translate(320, 220); c.scale(2.4, 2.4); phasme(c, -60, 30, .4, { t: d }); c.restore(); c.strokeStyle = ROUGE; c.lineWidth = 5; for (const px of [150, 260, 380]) { c.beginPath(); c.arc(px, 200, 34, 0, 7); c.stroke(); } }, 'g', 'DES NŒUDS DE BOIS');
      v(C, 's6_01', 'oiseaux', '#c8e8b0', (c, d) => { plein(c, '#6a4a2a'); c.beginPath(); c.rect(0, 300, 640, 20); remplir(c); phasme(c, 260, 300, .45, { t: d }); oiseau(c, 200 + d * 120, 120, 1.5, d); emote(c, '?', 260 + d * 120, 80, 40, d, 1); }, 'g', 'L\'OISEAU NE VOIT RIEN');
      v(C, 's6_01', 'dejeuner', '#f4ecd8', (c, d) => { plat(c, 320, 280, 1.4, (k) => { for (let i = 0; i < 3; i++) { k.save(); k.rotate(-.2 + i * .2); k.fillStyle = '#8a6a3a'; k.fillRect(-90, -20 - i * 10, 180, 12); k.restore(); } }); X(c, 320, 230, 110, pop(d, .8)); }, 'g', 'PERSONNE NE MANGE DU BOIS');
      v(C, 's6_02', 'slow', '#2a1a3a', (c, d) => { for (let i = 0; i < 12; i++) rond(c, hash(i) * 640, hash(i + 2) * 200, 5, ['#ff5a7a', '#5ad0ff', JAUNE][i % 3]); c.save(); c.translate(320, 300); c.rotate(Math.sin(d * 2) * .1); phasme(c, -60, 0, .5, { t: d, balance: 1 }); c.restore(); emo(c, 'coeurs', 360, 140, 70, d); }, 'g', 'UN SLOW AVEC LA FORÊT');
      C.cpt(M('s6_03', 'soixante') - .1, 0, 60, ' CM', W * .3, 300, 150, 'le plus long insecte du monde', M('s6_03', 'brindille') - .2);
      v(C, 's6_03', 'bois', '#f4ecd8', (c, d) => { for (let i = 0; i < 5; i++) { c.save(); c.translate(160 + i * 60, 300 - i * 18); c.rotate(-.3 + i * .15); plein(c, '#8a6a3a'); c.beginPath(); c.rect(-120, -10, 240, 20); remplir(c); c.restore(); } if (d > 1) { oeil(c, 420, 220, 14, { iris: '#1a1008' }); lbl(c, '!', 470, 150, 60, ROUGE); } }, 'g', 'LE BOIS MORT…');
      C.tam(M('s6_04', 'rate'), 'INTROUVABLE', W * .62, H * .55, F('s6_04') + .5, '#2a7a3a', .2, 64);
    },
    fiche: { prenom: 'PHILIPPE', ligne: 'UNE BRINDILLE\n(QUI DANSE LE SLOW)', val: .8 },
  });
}

// ===================================================================== 5. FERNANDE, le papillon feuille-morte
const DEC_FORET_A = { ciel: ['#a8c890', '#e8f0d0'], horizon: 700, arbres: ['tropical', 10, '#4a7a3a'], collines: ['#6a8a4a', 3], sol: ['#8a6a3a', '#5a3a1a'], herbes: ['#7a7a3a', '#9a8a4a'] };
const etatFernande = (t) => { const [n, p] = cycle(t, 7); return { ouvert: fen(p, .55, .75, .06) }; };
function activiteFernandeFond(c, t, k) { if (k <= 0) return; c.save(); c.globalAlpha = k; for (let i = 0; i < 4; i++) { const q = (t * .12 + i / 4) % 1; feuille(c, 300 + i * 420 + Math.sin(t + i) * 60, -60 + q * 1100, 2, t + i, ['#c0642a', '#a87848', '#8a4a2a'][i % 3]); } c.restore(); }
function secFernande() {
  const Y = 600;
  return sectionAnimal({ sid: 's5', num: 5, prenom: 'Fernande', espece: 'papillon feuille-morte  ·  forêts d\'Asie  ·  déguisée en feuille sèche', ancre: 'kallima', decor: ['foreta', DEC_FORET_A], X: 960, Y, S: 1.5, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => { const E = etatFernande(t); kallima(c, x, y, s, { ...o, t, ouvert: Math.max(o.act * E.ouvert, fen(t, T.bleu - 1.5, T.bleu + 1.2, .3), fen(t, T.coucou - .5, T.coucou + 2.5, .2)), teinte: 0 }); },
    activiteFond: (c, t, T, k) => activiteFernandeFond(c, t, k),
    monde: (c, t, T) => { plein(c, '#5a3a24'); c.beginPath(); c.moveTo(-50, Y + 10); c.lineTo(2000, Y - 30); c.lineTo(2000, Y); c.lineTo(-50, Y + 36); c.closePath(); remplir(c);
      for (let i = 0; i < 5; i++) kallima(c, 260 + i * 180 - (i > 2 ? -560 : 0), Y + 6 - i * 4, .9, { t, teinte: i + 1, ferme: 1 });
      if (t > T.oiseau - .5 && t < T.coucou + 2.5) { const f = t > T.coucou ? clamp((t - T.coucou) / 1.5) : 0; oiseau(c, 1350 + f * 600, Y - 40 - f * 400, 1.8, t); if (f > 0) emote(c, '!', 1400 + f * 600, Y - 160 - f * 400, 50, t, 1); } },
    jeu: [['s5_01', 'detail', 1.6, 'fier'], ['s5_02', 'modele', 1.6, 'fier'], ['s5_04', 'casquette', 1.6, 'clin']],
    gags: (C, T) => {
      T.bleu = M0('s5_00', 'orange'); T.oiseau = M('s5_03', 'decouvre'); T.coucou = M('s5_03', 'coucou');
      v(C, 's5_00', 'rateau', '#f4e0c0', (c, d) => { for (let i = 0; i < 14; i++) feuille(c, 140 + hash(i) * 360, 300 + hash(i + 2) * 60, 1.6, i, ['#c0642a', '#a87848', '#8a4a2a'][i % 3]); c.save(); c.translate(520, 330); c.rotate(-.5 + Math.sin(d * 3) * .1); plein(c, '#8a5a2a'); c.beginPath(); c.rect(-8, -300, 16, 300); remplir(c); plein(c, '#5a5a6a'); c.beginPath(); c.rect(-60, -10, 120, 16); remplir(c); c.restore(); lbl(c, 'NOVEMBRE', 220, 80, 36, '#c0642a'); }, 'g', 'DE QUOI RAMASSER AU RÂTEAU');
      v(C, 's5_01', 'nervure', '#f4e8d0', (c, d) => { c.save(); c.translate(260, 380); c.scale(1.5, 1.5); kallima(c, 0, 0, 1, { t: d }); c.restore(); c.strokeStyle = ROUGE; c.lineWidth = 5; c.beginPath(); c.arc(300, 190, 40, 0, 7); c.stroke(); lbl(c, 'NERVURE', 470, 160, 30, ROUGE); }, 'g', 'UNE NERVURE AU MILIEU');
      v(C, 's5_01', 'moisissure', '#f4e8d0', (c, d) => { c.save(); c.translate(320, 200); c.scale(2.2, 2.2); for (let i = 0; i < 8; i++) rond(c, -60 + hash(i) * 120, -60 + hash(i + 2) * 120, 10 + hash(i + 3) * 10, 'rgba(70,100,50,.6)'); c.restore(); loupeM(c, 320, 200, 120); lbl(c, 'MOISI EXPRÈS', 320, 380, 32, '#5a7a3a'); }, 'g', 'DES TACHES DE MOISISSURE');
      v(C, 's5_02', 'different', '#f4e8d0', (c, d) => { for (let i = 0; i < 4; i++) kallima(c, 90 + i * 140, 360, .55, { t: d, teinte: i }); }, 'g', 'TOUTES DIFFÉRENTES');
      v(C, 's5_03', 'visage', '#bfe4ff', (c, d) => { kallima(c, 260, 380, .9, { t: d, ouvert: pop(d, .4) }); oiseau(c, 520, 200, 2, d); emote(c, '!', 540, 120, 60, d, pop(d, .6)); }, 'g', 'BLEU ET ORANGE EN PLEIN VISAGE');
      v(C, 's5_04', 'cinema', '#1a1a2a', (c, d) => { kallima(c, 300, 380, .9, { t: d }); c.fillStyle = '#1a1a1a'; c.beginPath(); c.roundRect(340, 136, 50, 26, 8); c.roundRect(396, 136, 50, 26, 8); c.fill(); plein(c, '#e04a4a'); c.beginPath(); c.ellipse(390, 120, 70, 24, 0, Math.PI, 0); remplir(c); for (let i = 0; i < 6; i++) { const q = (d * 2 + i) % 3; if (q < .15) { c.fillStyle = '#fff'; c.beginPath(); c.arc(80 + i * 90, 60, 30, 0, 7); c.fill(); } } }, 'g', 'UNE STAR INCOGNITO');
    },
    fiche: { prenom: 'FERNANDE', ligne: 'UNE FEUILLE MORTE\n(UN PEU MOISIE)', val: .9 },
  });
}

// ===================================================================== 4. SERGE, la chenille-serpent
const DEC_FORET_AM = { ciel: ['#5a8a5a', '#a8d0a0'], horizon: 700, arbres: ['tropical', 14, '#1a5a2a'], collines: ['#3a7a3a', 3], brume: 'rgba(200,230,200,.4)', sol: ['#3a6a2a', '#1a3a12'], herbes: ['#2a6a2a', '#4a8a3a'] };
const etatSerge = (t) => { const [n, p] = cycle(t, 10); return { serpent: fen(p, .55, .85, .06), oiseau: fen(p, .3, .78, .05), fuit: clamp((p - .7) / .1) }; };
function activiteSerge(c, t, k) { const E = etatSerge(t); if (k <= 0 || E.oiseau <= 0) return; c.save(); c.globalAlpha = k * E.oiseau; const fx = 1500 + E.fuit * 400, fy = 400 - E.fuit * 300; oiseau(c, fx, fy, 1.8, t); if (E.fuit > 0) emote(c, '!', fx + 20, fy - 80, 50, t, 1); c.restore(); }
function secSerge() {
  const Y = 660;
  return sectionAnimal({ sid: 's4', num: 4, prenom: 'Serge', espece: 'chenille-serpent (sphinx)  ·  forêts d\'Amérique tropicale  ·  déguisé en serpent', ancre: 'chenilleSerpent', decor: ['foretam', DEC_FORET_AM], X: 860, Y, S: 1.5, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => { const E = etatSerge(t), sp = Math.max(o.act * E.serpent, fen(t, T.serpent, T.serpent + 1.4, .2), fen(t, T.serpent2, T.serpent2 + 1.2, .2), fen(t, T.retourne, T.retourne + 7, .4), fen(t, T.frappe - .5, T.frappe + 5, .3)); chenilleSerpent(c, x, y, s, { ...o, t, serpent: sp, frappe: fen(t, T.frappe, T.frappe + 4, .2) * Math.max(0, Math.sin(t * 6)), mange: o.act * (1 - E.serpent) }); },
    activite: (c, t, T, k) => activiteSerge(c, t, k),
    monde: (c, t, T) => { plein(c, '#5a3a24'); c.beginPath(); c.moveTo(-50, Y + 4); c.quadraticCurveTo(900, Y - 20, 2000, Y + 6); c.lineTo(2000, Y + 50); c.quadraticCurveTo(900, Y + 20, -50, Y + 44); c.closePath(); remplir(c); for (let i = 0; i < 7; i++) { c.save(); c.translate(150 + i * 280, Y + 14); c.rotate(.5 + (i % 2) * .5); trace(c, ell(90, 0, 100, 36), i % 2 ? '#3a8a3a' : '#4a9a48', 5); c.restore(); } },
    jeu: [['s4_00', 'imitation', 1.6, 'fier'], ['s4_02', 'theatre', 1.6, 'fier'], ['s4_03', 'jours', 1.6, 'clin']],
    gags: (C, T) => {
      T.serpent = M0('s4_00', 'serpent'); T.serpent2 = M0('s4_00', 'serpent', 2); T.retourne = M('s4_01', 'retourne'); T.frappe = M('s4_02', 'frapper');
      v(C, 's4_00', 'venin', '#e8f0e0', (c, d) => { chenilleSerpent(c, 300, 340, .7, { t: d }); ['DENTS', 'VENIN'].forEach((w, i) => { lbl(c, w, 160 + i * 300, 100, 36); X(c, 160 + i * 300, 100, 60, pop(d, .5 + i * .4)); }); }, 'g', 'RIEN DU TOUT');
      v(C, 's4_01', 'dessins', '#e8f0e0', (c, d) => { c.save(); c.translate(320, 210); c.scale(2.2, 2.2); for (const sg of [-1, 1]) { rond(c, 0, sg * 30, 24, '#1a1a1a'); rond(c, -8, sg * 30 - 8, 8, '#fff'); } c.restore(); lbl(c, 'FAUX YEUX', 320, 380, 34, ROUGE); }, 'g', 'DES YEUX DESSINÉS');
      v(C, 's4_01', 'placard', '#f4ecd8', (c, d) => { plein(c, '#a8784a'); c.beginPath(); c.rect(140, 40, 360, 340); remplir(c); const k = pop(d, .5); c.save(); c.translate(140, 40); c.scale(1 - k * .8, 1); plein(c, '#c8985a'); c.beginPath(); c.rect(0, 0, 180, 340); remplir(c); c.restore(); if (k > .3) chenilleSerpent(c, 300, 300, .4, { t: d, serpent: 1 }); }, 'g', 'LE COSTUME ÉTAIT DANS LE PLACARD');
      v(C, 's4_02', 'theatre', '#3a0a1a', (c, d) => { plein(c, '#a01a2a'); c.beginPath(); c.rect(0, 0, 120, 420); c.rect(520, 0, 120, 420); remplir(c); plein(c, '#8a5a2a'); c.beginPath(); c.rect(0, 340, 640, 80); remplir(c); chenilleSerpent(c, 300, 340, .55, { t: d, serpent: 1, frappe: Math.max(0, Math.sin(d * 4)) }); }, 'g', 'IL FAIT DU THÉÂTRE');
      v(C, 's4_03', 'poker', '#1a5a3a', (c, d) => { for (let i = 0; i < 2; i++) { c.save(); c.translate(250 + i * 140, 220); c.rotate(-.15 + i * .3); plein(c, '#fff'); c.beginPath(); c.roundRect(-60, -90, 120, 180, 12); remplir(c); lbl(c, '2', 0, 0, 70, i ? ROUGE : BRUN, '#fff'); c.restore(); } lbl(c, 'ALL IN', 320, 380, 40, JAUNE, '#1a5a3a'); }, 'g', 'UNE PAIRE DE DEUX');
      v(C, 's4_04', 'prix', '#2a1a0a', (c, d) => { c.save(); c.translate(320, 240); plein(c, '#f0c030'); c.beginPath(); c.moveTo(-40, 100); c.lineTo(40, 100); c.lineTo(20, 40); c.lineTo(50, -60); c.lineTo(-50, -60); c.lineTo(-20, 40); c.closePath(); remplir(c); c.restore(); chenilleSerpent(c, 330, 170, .22, { t: d, serpent: 1 }); lbl(c, 'MEILLEUR SERPENT', 320, 390, 30, JAUNE, '#2a1a0a'); }, 'g', 'LE PRIX DU MEILLEUR SERPENT');
    },
    fiche: { prenom: 'SERGE', ligne: 'UN SERPENT\n(SANS DENTS)', val: .85 },
  });
}

// ===================================================================== 3. ROLAND, le poisson-pierre
const DEC_RECIF = { mer: ['#3a9ac0', '#0a3a5a'], sol: ['#c8b890', '#8a7a5a'], rochers: 5, teinte: 'rgba(20,80,110,.1)' };
const etatRoland = (t) => { const [n, p] = cycle(t, 7); return { p, aspire: fen(p, .78, .86, .03) }; };
function activiteRoland(c, t, k) { const E = etatRoland(t); if (k <= 0 || E.p > .8) return; c.save(); c.globalAlpha = k; poissonFin(c, 1900 - E.p * 600, 720 + Math.sin(t * 3) * 10, 1, Math.PI, '#f0c040'); c.restore(); }
function secRoland() {
  return sectionAnimal({ sid: 's3', num: 3, prenom: 'Roland', espece: 'poisson-pierre  ·  récifs de l\'Indo-Pacifique  ·  déguisé en caillou', ancre: 'poissonPierre', decor: ['recif', DEC_RECIF], X: 1000, Y: GSOL, S: 1.3, cote: 'g', ambiance: 'sousmarin',
    dessin: (c, x, y, s, o, t, T) => { const E = etatRoland(t); poissonPierre(c, x, y, s, { ...o, t, aspire: Math.max(o.act * E.aspire, fen(t, T.mange, T.mange + .4, .05), fen(t, T.aspire, T.aspire + .4, .05)), epines: fen(t, T.epines, T.epines + 8, .3), chapeau: t > T.chapeau - 1 ? 1 : 0, ferme: Math.max(o.ferme, fen(t, T.clin, T.clin + .5, .1)) }); },
    activite: (c, t, T, k) => activiteRoland(c, t, k),
    monde: (c, t, T) => { for (let i = 0; i < 8; i++) algueS(c, 80 + i * 260, GSOL + 40, 220 + (i % 3) * 60, t + i, i % 2 ? '#3a8a5a' : '#c86a8a'); for (let i = 0; i < 5; i++) { plein(c, '#8a8070'); c.beginPath(); c.ellipse(200 + i * 400, GSOL + 20, 110, 60, 0, Math.PI, 0); remplir(c); }
      if (t < T.mange) poissonFin(c, 1700 - clamp((t - TL.S.s3.debut - 2) / 5) * 400, 760, 1, Math.PI, '#5ad0f0');
      if (t > T.flaque - .5 && t < T.flaque + 6) { c.fillStyle = 'rgba(160,220,255,.5)'; c.beginPath(); c.ellipse(1000, GSOL, 500, 60, 0, 0, 7); c.fill(); } },
    jeu: [['s3_00', 'fier', 1.6, 'fier'], ['s3_02', 'touristes', 1.6, 'clin'], ['s3_04', 'fini', 1.6, 'immobile']],
    gags: (C, T) => {
      T.mange = M0('s3_00', 'manger'); T.clin = T.mange + 1; T.aspire = M('s3_01', 'aspire'); T.epines = M('s3_02', 'epines'); T.flaque = M('s3_03', 'flaque'); T.chapeau = M('s3_04', 'patient');
      son('gloup', T.mange, .5); son('gloup', T.aspire, .5);
      v(C, 's3_00', 'photogenique', '#3a9ac0', (c, d) => { poissonPierre(c, 320, 360, .7, { t: d }); for (let i = 0; i < 4; i++) { if ((d * 2 + i) % 3 < .2) { c.fillStyle = 'rgba(255,255,255,.9)'; c.beginPath(); c.arc(80 + i * 160, 60, 40, 0, 7); c.fill(); } } lbl(c, 'CHEEESE', 320, 70, 40, JAUNE, '#3a9ac0'); }, 'g', 'PAS TRÈS PHOTOGÉNIQUE');
      v(C, 's3_01', 'heures', '#3a9ac0', (c, d) => { horloge(c, 160, 180, 110, d * 8); poissonPierre(c, 440, 380, .5, { t: d }); lbl(c, 'IMMOBILE', 440, 110, 34, '#fff', '#3a9ac0'); }, 'g', 'IL ATTEND DES HEURES');
      v(C, 's3_01', 'nu', '#3a9ac0', (c, d) => { const k = d % 1.8; poissonPierre(c, 300, 380, .6, { t: d, aspire: k > 1 && k < 1.15 ? 1 : 0 }); if (k < 1) poissonFin(c, 600 - k * 280, 230, .7, Math.PI, '#f0c040'); lbl(c, 'MOINS DE 0,02 S', 320, 60, 32, ROUGE, '#fff'); }, 'g', 'TROP RAPIDE POUR L\'ŒIL');
      v(C, 's3_02', 'venimeux', '#f4ecd8', (c, d) => { plein(c, JAUNE); c.beginPath(); c.moveTo(320, 40); c.lineTo(520, 360); c.lineTo(120, 360); c.closePath(); remplir(c); rond(c, 320, 240, 60, '#fff'); rond(c, 300, 230, 12, BRUN); rond(c, 340, 230, 12, BRUN); lbl(c, '!', 320, 310, 40); }, 'g', 'LE PLUS VENIMEUX DU MONDE');
      v(C, 's3_02', 'nus', '#f4e8c0', (c, d) => { vsol(c, 320, '#e8d8a0'); poissonPierre(c, 340, 330, .45, { t: d, epines: 1 }); const k = clamp(d / 1); c.save(); c.translate(300, 40 + k * 140); plein(c, '#f2c7a0'); c.beginPath(); c.ellipse(0, 0, 50, 90, 0, 0, 7); remplir(c); c.restore(); if (k >= 1) lbl(c, 'AÏE !', 520, 100, 50, ROUGE); }, 'g', 'METTEZ DES CHAUSSURES');
      v(C, 's3_03', 'chaussures', '#bfe4ff', (c, d) => { vsol(c, 330, '#e8d8a0'); for (const dx of [-70, 70]) { plein(c, '#e04a4a'); c.beginPath(); c.roundRect(260 + dx, 250, 120, 70, 20); remplir(c); plein(c, '#fff'); c.beginPath(); c.rect(260 + dx, 300, 120, 20); remplir(c); } lbl(c, 'CHAUSSURES D\'EAU', 320, 90, 34, '#2a6ab0'); }, 'g', 'S\'IL VOUS PLAÎT');
      C.tam(M('s3_04', 'jamais', 2), 'IMMOBILE À VIE', W * .65, H * .3, F('s3_04') + .3, '#2a6ab0');
    },
    fiche: { prenom: 'ROLAND', ligne: 'UN CAILLOU\n(QUI PIQUE ET QUI MANGE)', val: 1 },
  });
}

// ===================================================================== 2. NICOLE, l'ibijau gris
const DEC_NUIT_T = { ciel: ['#0e1430', '#2a3a5a'], horizon: 700, etoiles: 120, lune: [1550, 180], arbres: ['tropical', 12, '#0e2418'], collines: ['#14243a', 3], sol: ['#1a2a1a', '#0a140a'], herbes: ['#1a3a1a', '#2a4a2a'], teinte: 'rgba(20,30,80,.12)' };
const etatNicole = (t) => { const [n, p] = cycle(t, 8); return { p, gueule: fen(p, .7, .8, .04), yeux: fen(p, .55, .85, .08) * .35 }; };
function activiteNicole(c, t, k) { const E = etatNicole(t); if (k <= 0) return; c.save(); c.globalAlpha = k; if (E.p < .72) { const q = E.p / .72; papillon(c, lerp(1500, 1080, q) + Math.sin(t * 5) * 30, lerp(200, 140, q) + Math.cos(t * 4) * 30, .9, t); } for (let i = 0; i < 3; i++) papillon(c, 300 + i * 500 + Math.sin(t + i) * 80, 300 + Math.cos(t * 1.3 + i) * 60, .6, t + i); c.restore(); }
function secNicole() {
  const Y = 650;
  return sectionAnimal({ sid: 's2', num: 2, prenom: 'Nicole', espece: 'ibijau gris  ·  forêts d\'Amérique tropicale  ·  déguisée en branche cassée', ancre: 'ibijau', decor: ['nuitt', DEC_NUIT_T], X: 1000, Y, S: 1.1, cote: 'g', ambiance: 'grillons',
    dessin: (c, x, y, s, o, t, T) => { const E = etatNicole(t); ibijau(c, x, y, s, { ...o, t, yeux: Math.max(o.act * E.yeux, fen(t, T.ouvre, T.ouvre + 3, .2), fen(t, T.nuit, T.nuit + 6, .4)), gueule: Math.max(o.act * E.gueule, fen(t, T.bouche, T.bouche + 1.5, .2)) }); },
    activite: (c, t, T, k) => activiteNicole(c, t, k),
    monde: (c, t, T) => { plein(c, '#6a645a'); c.beginPath(); c.moveTo(900, GSOL + 60); c.lineTo(950, Y + 20); c.lineTo(1040, Y + 10); c.lineTo(1080, GSOL + 60); c.closePath(); remplir(c); c.beginPath(); c.moveTo(-50, 760); c.quadraticCurveTo(500, 700, 960, 740); c.lineTo(960, 780); c.quadraticCurveTo(500, 740, -50, 800); c.closePath(); remplir(c); },
    jeu: [['s2_00', 'noel', 1.6, 'triste'], ['s2_02', 'quand', 1.6, 'clin'], ['s2_04', 'fera', 1.6, 'immobile']],
    gags: (C, T) => {
      T.ouvre = M0('s2_00', 'ouvrir'); T.bouche = M('s2_03', 'bouche'); T.nuit = M('s2_03', 'nuit');
      v(C, 's2_00', 'bouche', '#1a2040', (c, d) => { ibijau(c, 320, 400, .9, { t: d, yeux: 1, gueule: pop(d, .5) }); }, 'g', 'UNE ÉNORME BOUCHE');
      v(C, 's2_01', 'ciel', '#bfe4ff', (c, d) => { plein(c, '#8a8478'); c.beginPath(); c.rect(280, 200, 80, 220); remplir(c); ibijau(c, 320, 210, .5, { t: d }); fleche(c, 440, 300, 440, 60, 1, ROUGE); lbl(c, 'BEC EN L\'AIR', 520, 360, 28, ROUGE); }, 'g', 'DANS LE PROLONGEMENT DU BOIS');
      v(C, 's2_02', 'fentes', '#f4ecd8', (c, d) => { c.save(); c.translate(320, 230); c.scale(3, 3); plein(c, '#8a8478'); c.beginPath(); c.ellipse(0, 0, 60, 40, 0, 0, 7); remplir(c); c.strokeStyle = T2; c.lineWidth = 3; c.beginPath(); c.moveTo(-40, 0); c.lineTo(40, 0); c.stroke(); for (const px of [-14, 14]) rond(c, px + Math.sin(d * 2) * 6, 0, 3, '#f8d020'); c.restore(); }, 'g', 'DES FENTES DANS LES PAUPIÈRES');
      v(C, 's2_02', 'perturbant', '#1a2040', (c, d) => { ibijau(c, 320, 400, .9, { t: d, regard: [-.2, .3] }); emo(c, '!', 380, 150, 60, d); }, 'g', 'ELLE TE REGARDE QUAND MÊME');
      v(C, 's2_03', 'fantome', '#0e1430', (c, d) => { for (let i = 0; i < 5; i++) { const q = ((d * .5 + i / 5) % 1); c.save(); c.globalAlpha = 1 - q; titre(c, '♪', 200 + i * 60, 300 - q * 200, 50, { couleur: '#cfe6ff', contour: '#2a3a5a' }); c.restore(); } ibijau(c, 480, 400, .6, { t: d, yeux: 1, gueule: .5 }); lbl(c, 'HOUUU-HOU-HOU', 280, 70, 32, '#cfe6ff', '#0e1430'); }, 'g', 'UN CHANT DE FANTÔME');
      C.tam(M('s2_04', 'branche', 2), 'INTROUVABLE', W * .66, H * .42, F('s2_04') + .4, '#2a7a3a', .1);
    },
    fiche: { prenom: 'NICOLE', ligne: 'UNE BRANCHE CASSÉE\n(QUI TE REGARDE)', val: 1.05 },
  });
}

// ===================================================================== 1. SIMONE, la seiche
const DEC_MED = { mer: ['#4aa0c8', '#1a4a7a'], sol: ['#d8c8a0', '#a89870'], rochers: 4, teinte: 'rgba(30,90,140,.1)' };
const ZONES_S = [[-420, 'sable'], [0, 'cailloux'], [420, 'algue']];
const etatSimone = (t) => { const [n, p] = cycle(t, 12), z = n % 3, z2 = (n + 1) % 3, k = p > .75 ? ease((p - .75) / .25) : 0; return { dx: lerp(ZONES_S[z][0], ZONES_S[z2][0], k), motif: k > .5 ? ZONES_S[z2][1] : ZONES_S[z][1], camo: p > .15 && p < .65 ? .75 : 0 }; };
function secSimone() {
  return sectionAnimal({ sid: 's1', num: 1, prenom: 'Simone', espece: 'seiche commune  ·  mers d\'Europe et d\'Afrique  ·  déguisée en tout ce qu\'elle veut', ancre: 'seiche', decor: ['med', DEC_MED], X: 900, Y: 640, S: 1.1, cote: 'g', ambiance: 'sousmarin',
    dessin: (c, x, y, s, o, t, T) => { const E = etatSimone(t), a = o.act > .5;
      let motif = a ? E.motif : 'raye'; if (t > T.texture && t < T.texture + 6) motif = 'algue'; if (t > T.nuages - .5 && t < T.nuages + 7) motif = 'nuages'; if (t < T.change + 4 && t > T.change) motif = ['raye', 'sable', 'cailloux', 'algue'][Math.floor((t - T.change) * 2) % 4];
      const fin = fen(t, T.fin, S_fin('s1') + 1, .8); seiche(c, x + (a ? E.dx * o.act : 0), y + Math.sin(t) * 10, s, { ...o, t, motif, camo: Math.max(a ? E.camo * o.act : 0, fin * .95), bosses: fen(t, T.texture, T.texture + 6, .4), ferme: Math.max(o.ferme, fen(t, T.clin, T.clin + .4, .1)) }); },
    monde: (c, t, T) => { for (let i = 0; i < 6; i++) rond(c, 840 + i * 70, 800 + (i % 2) * 30, 40, '#8a8478'); for (let i = 0; i < 6; i++) algueS(c, 1280 + i * 70, 860, 200, t + i, '#4a8a3a');
      if (t > T.nuages - .5 && t < T.nuages + 7) crabe(c, 1350, 820, .6, { t }); },
    jeu: [['s1_00', 'desole', 1.6, 'triste'], ['s1_03', 'garde', 1.6, 'clin'], ['s1_04', 'diner', 1.6, 'fier']],
    gags: (C, T) => {
      T.change = M0('s1_00', 'change'); T.texture = M('s1_02', 'texture'); T.nuages = M('s1_04', 'nuages'); T.fin = M('s1_05', 'peut'); T.clin = M('s1_05', 'devant');
      v(C, 's1_00', 'perruche', '#f4ecd8', (c, d) => { plein(c, '#fff'); c.beginPath(); c.ellipse(220, 240, 110, 46, .2, 0, 7); remplir(c); oiseau(c, 440, 300, 2.2, d); lbl(c, 'OS DE SEICHE', 220, 120, 32); }, 'g', 'UN COUSIN DE SIMONE ?');
      v(C, 's1_01', 'cellules', '#f4e8e0', (c, d) => { for (let i = 0; i < 6; i++) for (let j = 0; j < 4; j++) { const r = 10 + 24 * Math.abs(Math.sin(d * 2 + i * .7 + j)); rond(c, 90 + i * 92, 70 + j * 90, r, ['#c8502a', '#e0a020', '#5a3a2a'][(i + j) % 3]); } }, 'g', 'DES MILLIONS DE PETITS SACS DE COULEUR');
      v(C, 's1_01', 'tele', '#1a1a2a', (c, d) => { tele(c, 320, 230, 1.2, d); seiche(c, 320, 210, .35, { t: d, motif: ['raye', 'sable', 'nuages', 'algue'][Math.floor(d * 2) % 4] }); }, 'g', 'UN ÉCRAN DE TÉLÉ VIVANT');
      v(C, 's1_02', 'tee', '#f4ecd8', (c, d) => { const col = ['#e04a4a', '#4a8ad8', '#3ab04a'][Math.floor(d * 1.5) % 3]; plein(c, col); c.beginPath(); c.moveTo(120, 120); c.lineTo(200, 80); c.lineTo(260, 110); c.lineTo(320, 80); c.lineTo(380, 120); c.lineTo(340, 170); c.lineTo(320, 160); c.lineTo(320, 340); c.lineTo(160, 340); c.lineTo(160, 160); c.lineTo(140, 170); c.closePath(); remplir(c); seiche(c, 500, 230, .3, { t: d, motif: 'algue' }); }, 'g', 'TU CHANGES DE TEE-SHIRT');
      v(C, 's1_03', 'vert', '#f4f4f4', (c, d) => { for (let i = 0; i < 2; i++) { rond(c, 180 + i * 140, 180, 60, i ? '#3ab04a' : '#e04a4a'); } seiche(c, 420, 320, .35, { t: d }); c.fillStyle = '#1a1a1a'; c.beginPath(); c.roundRect(430, 270, 70, 30, 10); c.fill(); lbl(c, '« GRIS ? »', 470, 140, 40, BRUN); }, 'g', 'ROUGE OU VERT ?');
      v(C, 's1_04', 'hypnotise', '#2a6a9a', (c, d) => { seiche(c, 260, 220, .5, { t: d, motif: 'nuages' }); crabe(c, 520, 380, .4, { t: 0 }); c.strokeStyle = '#fff'; c.lineWidth = 3; for (let i = 0; i < 3; i++) { c.beginPath(); c.arc(530, 280, 20 + i * 14 + (d * 20 % 14), 0, 7); c.stroke(); } }, 'g', 'ELLE HYPNOTISE SON DÎNER');
      C.tam(M('s1_05', 'championne'), 'CHAMPIONNE DU MONDE', W * .5, H * .3, M('s1_05', 'peut') - .2, '#2a7a3a', -.08, 72);
    },
    fiche: { prenom: 'SIMONE', ligne: 'TOUT CE QU\'ELLE VEUT', val: 1.3 },
  });
}

// ===================================================================== CONCLUSION
function secConclusion() {
  return conclusionType({
    decor: ['cour', { ciel: ['#9ad0f0', '#e8f8ff'], horizon: 700, arbres: ['feuillu', 6, '#4a9a3a'], sol: ['#d8b880', '#a88850'] }],
    fond: (c, t) => { pancarteBuffet(c, W / 2, 150, 1, 'CHAMPIONNAT DE CACHE-CACHE'); bonhomme(c, 90, 900, .5, { animal: 'lapin', haut: '#e04a4a', bas: '#3a3a5a', yeux: 'ronds', bouche: 'o' }); },
    dessins: [(c, x, y, s, t, o) => { plein(c, '#6a4a2a'); c.beginPath(); c.rect(x - 140, y - 6, 280, 12); remplir(c); phasme(c, x - 40, y - 6, .3 * s, o); }, (c, x, y, s, t, o) => kallima(c, x - 20, y, .55 * s, o), (c, x, y, s, t, o) => chenilleSerpent(c, x - 10, y, .5 * s, { ...o, serpent: 1 }), (c, x, y, s, t, o) => poissonPierre(c, x - 10, y, .4 * s, o), (c, x, y, s, t, o) => ibijau(c, x, y, .45 * s, { ...o, yeux: 1 }), (c, x, y, s, t, o) => seiche(c, x - 20, y - 60, .4 * s, o)],
    noms: ['Philippe', 'Fernande', 'Serge', 'Roland', 'Nicole', 'Simone'], y: 900, pas: 290, echelles: [1.2, 1.2, 1.2, 1.2, 1.2, 1.2],
    commentaire: 'Moi : en narrateur !', tampon: 'ÇA NE COMPTE PAS. ON TE VERRAIT.',
    gags: (C, T, S) => {
      C.tam(M('sconclusion_00', 'personne'), 'PERSONNE TROUVÉ', W * .5, H * .4, M('sconclusion_01', 'lecon') - .2, ROUGE);
      C.mot(M('sconclusion_01', 'voie'), 'PAS VU, PAS PRIS', 'parfois, il suffit qu\'on ne vous voie pas', '#9fe0ff', F('sconclusion_01') + .3);
      C.tam(M('sconclusion_03', 'semaine'), 'À SUIVRE : LES DORMEURS', W * .5, H * .42, S.fin, '#6a3aa0', -.06, 56);
    },
  });
}

monter({ s0: secOuverture(), s6: secPhilippe(), s5: secFernande(), s4: secSerge(), s3: secRoland(), s2: secNicole(), s1: secSimone(), sconclusion: secConclusion() },
  { s6: ['N°6', 'PHILIPPE'], s5: ['N°5', 'FERNANDE'], s4: ['N°4', 'SERGE'], s3: ['N°3', 'ROLAND'], s2: ['N°2', 'NICOLE'], s1: ['N°1', 'SIMONE'], sconclusion: ['', 'TROUVÉS !'] });
