// Épisode 5 « Les Empoisonneurs » : « Centre antipoison Super-Bêtes ». Chaque gag est calé sur un mot de la narration (saison.js).
const TRANSITION = { couleur: ['#6a3aa0', '#2a0e4a'], mot: 'FLACON', fin: 'LE BILAN', bandeau: 'CENTRE ANTIPOISON SUPER-BÊTES' };
// étiquette de produit dangereux : portrait, prénom, mode d'emploi, jauge de têtes de mort, tampon
function FICHE(c, x, y, s, f, tampon) {
  c.save(); c.translate(x, y); c.rotate(-.04); c.scale(s, s);
  c.fillStyle = 'rgba(0,0,0,.3)'; c.fillRect(-150, -190, 320, 430);
  c.fillStyle = '#fffbe8'; c.strokeStyle = BRUN; c.lineWidth = 6; c.beginPath(); c.roundRect(-160, -200, 320, 430, 14); c.fill(); c.stroke();
  for (let i = 0; i < 8; i++) { c.fillStyle = i % 2 ? '#1a1a1a' : '#f2c020'; c.beginPath(); c.moveTo(-160 + i * 40, -200); c.lineTo(-120 + i * 40, -200); c.lineTo(-140 + i * 40, -148); c.lineTo(-180 + i * 40, -148); c.fill(); }
  c.save(); c.beginPath(); c.roundRect(-130, -138, 260, 170, 10); c.fillStyle = '#e8f0d8'; c.fill(); c.clip(); f.portrait(c); c.restore();
  titre(c, f.prenom, 0, 72, 46, { couleur: BRUN, contour: '#fffbe8', ombre: false });
  titre(c, f.mode, 0, 116, f.mode.length > 20 ? 19 : 23, { couleur: '#6a3aa0', contour: '#fffbe8', ombre: false, poids: 800 });
  for (let i = 0; i < 5; i++) teteMort(c, -104 + i * 52, 178, 20, i < f.cranes ? '#fff' : 'rgba(0,0,0,.12)');
  if (tampon) { c.save(); c.translate(0, -40); c.rotate(-.2); c.strokeStyle = ROUGE; c.lineWidth = 9; c.strokeRect(-150, -42, 300, 84); titre(c, f.tampon, 0, 0, f.tampon.length > 12 ? 28 : 36, { couleur: ROUGE, contour: '#fffbe8', ombre: false }); c.restore(); }
  c.restore();
}
const nuit = (c) => ciel(c, '#0e1a3a', '#2a3a6a');
const cranes = (c, x, y, n, k = 1, r = 26) => { for (let i = 0; i < n; i++) if (k * n > i) teteMort(c, x + (i - (n - 1) / 2) * r * 2.3, y, r); };

// ===================================================================== OUVERTURE : la bijouterie, puis Dorothée
function secOuverture() {
  const S = TL.S.s0, C = Calques();
  const T = { merveille: M('s0_00', 'merveille'), bonbon: M('s0_00', 'bonbon'), pouce: M('s0_00', 'pouce'), mettez: M('s0_00', 'mettez'), doro: M('s0_01', 'dorothee'), crocs: M('s0_01', 'crocs'), griffes: M('s0_01', 'griffes'), dard: M('s0_01', 'dard'), bouger: M('s0_01', 'bouger'), dizaine: M('s0_01', 'dizaine'), mechants: M('s0_02', 'mechants'), bienvenue: M('s0_02', 'bienvenue') };
  C.lst(T.crocs - .1, [['CROCS', T.crocs, false], ['GRIFFES', T.griffes, false], ['DARD', T.dard, false]], 120, 200, "L'ARSENAL DE DOROTHÉE", T.dizaine - .2);
  C.add((c, t) => { const k = fen(t, T.dizaine - .1, M('s0_02', 'toxiques') - .2, .3); if (k <= 0) return; c.save(); c.globalAlpha = k; cranes(c, W * .5, 200, 10, clamp((t - T.dizaine) / 1.5), 52); c.restore(); });
  C.eti(T.mechants - .6, "LES PLUS DANGEREUX N'ONT PAS L'AIR MÉCHANTS", W * .5, 150, T.bienvenue - .2);
  C.add((c, t) => titreEpisode(c, t, T.bienvenue, S.fin, 5, 'LES EMPOISONNEURS', '#c8a0ff'), true);
  son('scintille', T.merveille, .45); son('ding', T.bonbon, .4); son('sirene', T.mettez, .35); son('tampon', T.dizaine, .4); son('fanfare', T.bienvenue, .45);
  return (c, t) => {
    // vitrine de bijouterie : coussin de velours, cloche de verre, renard vendeur
    c.fillStyle = '#3a1a3a'; c.fillRect(0, 0, W, H); for (let i = 0; i < 8; i++) { c.fillStyle = 'rgba(255,220,150,.06)'; c.beginPath(); c.moveTo(200 + i * 220, 0); c.lineTo(300 + i * 220, 0); c.lineTo(500 + i * 200, H); c.lineTo(380 + i * 200, H); c.fill(); }
    plein(c, '#5a3a2a'); c.beginPath(); c.rect(0, 820, W, 260); remplir(c);
    plein(c, '#7a1a3a'); c.beginPath(); c.roundRect(760, 700, 400, 130, 40); remplir(c);
    const z = 1 + .25 * fen(t, T.doro - .3, T.mechants, .6); c.save(); c.translate(960, 760); c.scale(z, z); c.translate(-960, -760);
    grenouilleDoree(c, 960, 720, .9, { t, sourire: .8, regard: [.2, .2], ferme: clignement(t, 5) });
    const v = 1 - fen(t, T.doro - .5, S.fin, .5); if (v > 0) { c.save(); c.globalAlpha = v; c.fillStyle = 'rgba(200,240,255,.18)'; c.strokeStyle = 'rgba(255,255,255,.7)'; c.lineWidth = 6; c.beginPath(); c.moveTo(780, 720); c.lineTo(780, 420); c.quadraticCurveTo(960, 280, 1140, 420); c.lineTo(1140, 720); c.fill(); c.stroke(); c.restore(); }
    c.restore();
    for (let i = 0; i < 6; i++) { const a = t * 2 + i; etoile(c, 960 + Math.cos(a) * 260, 600 + Math.sin(a * 1.3) * 120, 12 + 6 * Math.sin(a * 3), '#fff6b0'); }
    bonhomme(c, 460, 900, 1, { animal: 'renard', haut: '#1a1a2a', bas: '#1a1a2a', brasD: -1.1 - .3 * Math.sin(t * 2), bouche: t > T.mettez ? 'o' : 'sourire', yeux: t > T.mettez ? 'ronds' : 'ouverts' });
    // le pouce (une patte de raton laveur) qui s'approche… et recule
    if (t > T.pouce - .3 && t < T.doro) { const k = fen(t, T.pouce - .3, T.doro, .4), rec = clamp((t - T.mettez) / .4); c.save(); c.translate(lerp(1800, 1300, k) + rec * 500, 560); plein(c, '#8a8a8a'); c.beginPath(); c.ellipse(0, 0, 160, 70, 0, 0, 7); remplir(c); plein(c, '#3a3a3a'); c.beginPath(); c.ellipse(-150, -20, 50, 34, -.3, 0, 7); remplir(c); c.restore(); if (t > T.mettez) X(c, 1300, 500, 120, (t - T.mettez) / .4); }
    C.dessine(c, t);
    noir(c, 1 - t / .6);
  };
}

// ===================================================================== 6. LAURENT, le loris lent
const DEC_NUIT_ASIE = { ciel: ['#0a1430', '#24365e'], horizon: 640, etoiles: 120, lune: [1600, 180], arbres: ['tropical', 26, '#1a3a2a'], collines: ['#14283a', 4], sol: ['#2a4a2a', '#14281a'], herbes: ['#2a5a2a', '#3a6a3a'], teinte: 'rgba(20,30,80,.18)' };
function secLaurent() {
  return sectionAnimal({ sid: 's6', num: 6, prenom: 'Laurent', espece: 'loris lent  ·  Asie du Sud-Est  ·  peluche armée', ancre: 'loris', decor: ['nuitasie', DEC_NUIT_ASIE], X: 1200, Y: 600, S: .95, cote: 'g', ambiance: 'grillons',
    dessin: (c, x, y, s, o, t, T) => loris(c, x, y, s, { ...o, t, bras: Math.max(fen(t, T.bras, T.bras + 7, .8), o.act * etatLaurent(t).bras), glande: fen(t, T.glande, T.glande + 6, .4), leche: Math.max(fen(t, T.leche, T.leche + 2.5, .4), o.act * etatLaurent(t).leche), dents: fen(t, T.mordre, T.mordre + 1.5, .2) }),
    activite: (c, t, T, k) => activiteLaurent(c, t, k),
    monde: (c, t, T) => { c.strokeStyle = BRUN; c.lineWidth = 56; c.lineCap = 'round'; c.beginPath(); c.moveTo(1950, 560); c.quadraticCurveTo(1400, 640, 700, 580); c.stroke(); c.strokeStyle = '#5a3a24'; c.lineWidth = 40; c.stroke(); for (let i = 0; i < 6; i++) { c.fillStyle = '#2a5a3a'; c.beginPath(); c.ellipse(760 + i * 200, 560 - (i % 2) * 30, 60, 26, .4 * (i % 3 - 1), 0, 7); c.fill(); } },
    jeu: [['s6_00', 'ordinateur', 2.5, 'dort'], ['s6_01', 'peur', 1.4, 'tremble'], ['s6_03', 'hopital', 1.4, 'fier'], ['s6_04', 'timide', 1.6, 'boude'], ['s6_04', 'arriere', 1.4, 'clin']],
    gags: (C, T) => {
      T.bras = M('s6_01', 'leve'); T.glande = M('s6_02', 'glande'); T.leche = M('s6_02', 'leche'); T.mordre = M('s6_01', 'mordre');
      v(C, 's6_00', 'boule', '#24365e', (c, d) => { plein(c, '#fff'); c.beginPath(); c.roundRect(70, 90, 500, 260, 20); remplir(c); lbl(c, 'MISE À JOUR…', 320, 150, 40, '#3a5ad0'); c.fillStyle = '#ddd'; c.fillRect(120, 220, 400, 40); c.fillStyle = '#3a8ad0'; c.fillRect(120, 220, 400 * Math.min(.03 + d * .004, .07), 40); lbl(c, '1 % · encore 4 h', 320, 310, 28); }, 'g', 'VITESSE DE LAURENT');
      v(C, 's6_01', 'internet', '#24365e', (c, d) => { plein(c, '#1a1a1a'); c.beginPath(); c.roundRect(120, 60, 400, 300, 20); remplir(c); c.save(); c.beginPath(); c.rect(140, 80, 360, 230); c.clip(); c.fillStyle = '#e8dcc0'; c.fillRect(140, 80, 360, 230); loris(c, 320, 300, .5, { bras: 1, t: d, sourire: .3 }); c.restore(); lbl(c, '♥ 2,4 M', 230, 335, 26, ROUGE, '#1a1a1a'); lbl(c, 'TROP MIGNON !!!', 400, 335, 22, '#fff', '#1a1a1a'); }, 'g', 'LA VIDÉO VIRALE');
      v(C, 's6_01', 'peur', '#3a1a1a', (c, d) => { loris(c, 320, 400, .62, { bras: 1, dents: pop(d, .8), t: d, sourire: -.5, regard: [0, .2] }); lbl(c, 'CE N\'EST PAS UN CÂLIN', 320, 50, 32, ROUGE); }, 'g', 'POSITION DE DÉFENSE');
      v(C, 's6_02', 'huile', '#24365e', (c, d) => { c.save(); c.translate(320, 210); c.scale(1.4, 1.4); plein(c, '#c89a68'); c.beginPath(); c.roundRect(-160, -40, 160, 70, 34); c.roundRect(-20, -150, 70, 180, 34); remplir(c); const g = .5 + .5 * Math.sin(d * 6); c.fillStyle = `rgba(160,255,120,${.4 + .4 * g})`; c.beginPath(); c.arc(0, 0, 30 + g * 8, 0, 7); c.fill(); c.restore(); lbl(c, 'GLANDE À VENIN', 320, 360, 32, '#2a8a3a'); }, 'g', 'LE COUDE DE LAURENT');
      v(C, 's6_02', 'salive', '#f4f0e0', (c, d) => { const st = [['HUILE', '#c0f080'], ['+', null], ['SALIVE', '#9fd4ff'], ['=', null], ['VENIN', '#8a2aa0']]; st.forEach(([s, col], i) => { if (d < i * .5) return; const x = 70 + i * 125; if (col) { plein(c, col); c.beginPath(); c.arc(x, 190, 52, 0, 7); remplir(c); lbl(c, s, x, 280, 24); if (i === 4) teteMort(c, x, 190, 26); } else lbl(c, s, x, 190, 60); }); }, 'g', 'LA RECETTE');
      C.tam(M('s6_02', 'primates'), 'PRIMATE VENIMEUX', W * .7, H * .3, M('s6_02', 'seul') - .2, '#6a3aa0');
      C.eti(M('s6_02', 'seul'), 'SE LÉCHER LE COUDE = DANGER', W * .5, 150, F('s6_02') + .4);
      v(C, 's6_03', 'douloureux', '#fff0f0', (c, d) => { bonhomme(c, 320, 400, .62, { animal: 'cochon', haut: '#4a8ac0', bas: '#3a3a4a', brasD: -1.2, sueur: 1, yeux: 'ronds', bouche: 'grand' }); plein(c, '#fff'); c.beginPath(); c.roundRect(440, 140, 60, 40, 8); remplir(c); c.strokeStyle = ROUGE; c.lineWidth = 6; c.beginPath(); c.moveTo(470, 145); c.lineTo(470, 175); c.moveTo(455, 160); c.lineTo(485, 160); c.stroke(); lbl(c, 'AÏE', 160, 100, 60, ROUGE); }, 'g', 'ÇA GUÉRIT MAL');
      v(C, 's6_03', 'territoire', '#24365e', (c, d) => { c.strokeStyle = '#5a3a24'; c.lineWidth = 26; c.beginPath(); c.moveTo(0, 300); c.lineTo(640, 300); c.stroke(); const k = Math.sin(d * 4); loris(c, 200 + k * 10, 300, .36, { bras: 1, dents: 1, t: d }); c.save(); c.translate(440 - k * 10, 300); c.scale(-1, 1); loris(c, 0, 0, .36, { bras: 1, dents: 1, t: d }); c.restore(); lbl(c, 'MA BRANCHE !', 320, 60, 34, ROUGE); }, 'g', 'QUERELLE DE VOISINS');
      C.tam(M('s6_03', 'hopital'), 'URGENCES', W * .7, H * .3, F('s6_03') + .6, ROUGE);
      v(C, 's6_04', 'chatouilles', '#24365e', (c, d) => { loris(c, 220, 380, .45, { bras: 1, t: d, sourire: -.4 }); const k = clamp(d / 1.2); c.save(); c.translate(lerp(560, 460, k) + clamp((d - 1.4) / .5) * 200, 260); plein(c, '#8a8a8a'); c.beginPath(); c.ellipse(0, 0, 90, 40, 0, 0, 7); remplir(c); c.restore(); X(c, 470, 260, 80, pop(d, 1.2)); fleche(c, 480, 340, 620, 340, pop(d, 1.4), '#2a8a3a'); }, 'g', 'UN PAS EN ARRIÈRE');
    },
    fiche: { prenom: 'LAURENT', mode: 'NE PAS CHATOUILLER', cranes: 2, tampon: 'NE PAS CARESSER', portrait: (c) => { nuit(c); loris(c, 0, 50, .3, { sourire: .8, regard: [0, .3] }); } },
  });
}

// ===================================================================== 5. PIERROT, le pitohui
const DEC_GUINEE = { ciel: ['#7ac8d8', '#e0f4e8'], horizon: 600, collines: ['#3a7a4a', 6], arbres: ['tropical', 44, '#2a6a3a'], sol: ['#5a8a3a', '#3a5a2a'], herbes: ['#4a8a3a', '#6aaa4a'], brume: 'rgba(230,245,235,.4)' };
function secPierrot() {
  return sectionAnimal({ sid: 's5', num: 5, prenom: 'Pierrot', espece: 'pitohui bicolore  ·  Nouvelle-Guinée  ·  plumes toxiques', ancre: 'pitohui', decor: ['guinee', DEC_GUINEE], X: 1300, Y: 560, S: 1.15, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => pitohui(c, x, y, s, { ...o, t, chante: Math.max(fen(t, T.chante, T.chante + 2, .2), o.act * etatPierrot(t).chante) }),
    activite: (c, t, T, k) => activitePierrot(c, t, k),
    monde: (c, t) => { c.strokeStyle = BRUN; c.lineWidth = 40; c.lineCap = 'round'; c.beginPath(); c.moveTo(1950, 600); c.quadraticCurveTo(1500, 540, 1000, 600); c.stroke(); c.strokeStyle = '#6a4a2a'; c.lineWidth = 26; c.stroke(); },
    jeu: [['s5_00', 'joli', 1.4, 'fier'], ['s5_01', 'griffe', 1.2, 'take'], ['s5_02', 'collectionne', 1.6, 'fier'], ['s5_03', 'poubelle', 1.6, 'boude'], ['s5_04', 'immangeable', 1.6, 'rire']],
    gags: (C, T) => {
      T.chante = M('s5_00', 'chante');
      v(C, 's5_00', 'merle', '#e0f4e8', (c, d) => { pitohui(c, 220, 330, .55, { t: d }); c.save(); c.translate(460, 330); plein(c, '#1a1a1a'); c.beginPath(); c.ellipse(0, -110, 90, 60, 0, 0, 7); remplir(c); rond(c, 50, -150, 34, '#1a1a1a'); plein(c, '#f0a020'); c.beginPath(); c.moveTo(80, -150); c.lineTo(120, -140); c.lineTo(80, -135); c.fill(); rond(c, 60, -158, 6, '#fff'); c.restore(); lbl(c, '=', 340, 220, 60); }, 'g', 'TAILLE D\'UN MERLE');
      C.tam(M('s5_00', 'toxique'), 'TOXIQUE', W * .7, H * .3, F('s5_00') + .5, '#6a3aa0');
      v(C, 's5_01', 'filets', '#e0f4e8', (c, d) => { c.strokeStyle = 'rgba(60,40,20,.6)'; c.lineWidth = 2; for (let i = 0; i < 20; i++) { c.beginPath(); c.moveTo(60 + i * 26, 40); c.lineTo(60 + i * 26, 300); c.stroke(); c.beginPath(); c.moveTo(60, 40 + i * 13); c.lineTo(580, 40 + i * 13); c.stroke(); } pitohui(c, 320, 220, .4, { t: d, regard: [-.3, .2] }); bonhomme(c, 140, 410, .5, { animal: 'loutre', haut: '#7a9a5a', bas: '#5a4a3a', brasD: -.8, chapeau: 1 }); lbl(c, '1989', 520, 90, 44, ROUGE); }, 'g', 'UN JEUNE CHERCHEUR');
      v(C, 's5_01', 'bouche', '#fff0e0', (c, d) => { const b = pop(d, 1); bonhomme(c, 320, 410, .7, { animal: 'loutre', haut: '#7a9a5a', bas: '#5a4a3a', brasD: -2.4, bouche: b > 0 ? 'grand' : 'o', yeux: b > 0 ? 'ronds' : 'ouverts', sueur: b }); if (b > 0) for (let i = 0; i < 5; i++) { const a = -1.6 + (i - 2) * .3; c.fillStyle = ['#ff5a1a', '#ffb01a'][i % 2]; c.beginPath(); c.ellipse(320 + Math.cos(a) * 200, 150 + Math.sin(a) * 60, 20, 40 + Math.sin(d * 20 + i) * 10, a + 1.57, 0, 7); c.fill(); } }, 'g', 'ÇA BRÛLE !');
      C.eti(M('s5_01', 'science'), 'LEÇON N°1 : NE PAS LÉCHER PIERROT', W * .5, 150, F('s5_01') + .4);
      v(C, 's5_02', 'grenouilles', '#f4f0e0', (c, d) => { pitohui(c, 170, 320, .45, { t: d }); lbl(c, '=', 320, 230, 70); grenouilleDoree(c, 470, 320, .5, { t: d }); lbl(c, 'MÊME POISON', 320, 380, 30, '#6a3aa0'); }, 'g', 'LA MÊME FAMILLE DE POISON');
      v(C, 's5_02', 'coleopteres', '#e0f4e8', (c, d) => { for (let i = 0; i < 5; i++) { const k = 1 - pop(d, .4 + i * .35); if (k > 0) { c.save(); c.globalAlpha = k; bombardier(c, 360 + i * 50, 340, .18, {}); c.restore(); } } pitohui(c, 170, 340, .45, { t: d, chante: Math.sin(d * 8) > 0 ? 1 : 0 }); flacon(c, 540, 330, .4, (c) => { c.fillStyle = '#8a2aa0'; c.fillRect(-110, -300 + 290 * (1 - clamp(d / 2.5)), 220, 300); }); }, 'g', 'IL FAIT LE PLEIN');
      C.tam(M('s5_02', 'collectionne'), 'COLLECTIONNEUR', W * .7, H * .3, F('s5_02') + .6, '#e0702a');
      v(C, 's5_03', 'poubelle', '#e0f4e8', (c, d) => { plein(c, '#7a8a8a'); c.beginPath(); c.roundRect(200, 180, 240, 220, 14); remplir(c); plein(c, '#5a6a6a'); c.save(); c.translate(320, 180); c.rotate(-.3 * Math.abs(Math.sin(d * 3))); c.beginPath(); c.roundRect(-140, -30, 280, 34, 10); remplir(c); c.restore(); pitohui(c, 320, 180, .35, { t: d, sourire: -.5 }); for (let i = 0; i < 3; i++) { const q = (d + i / 3) % 1; c.strokeStyle = `rgba(120,160,40,${1 - q})`; c.lineWidth = 6; c.beginPath(); c.moveTo(250 + i * 70, 160 - q * 100); c.quadraticCurveTo(270 + i * 70, 140 - q * 100, 250 + i * 70, 120 - q * 100); c.stroke(); } }, 'g', '« L\'OISEAU POUBELLE »');
      v(C, 's5_03', 'siecles', '#f4f0e0', (c, d) => { for (let i = 0; i < 3; i++) bonhomme(c, 110 + i * 90, 400, .4, { animal: ['sanglier', 'cochon', 'sanglier'][i] || 'cochon', haut: ['#c04a2a', '#e0a020', '#2a8a5a'][i], bas: '#4a3a2a', bouche: 'sourire', brasD: -1.8 }); lbl(c, 'ON SAVAIT !', 200, 120, 34, '#2a8a3a'); bonhomme(c, 500, 400, .4, { animal: 'loutre', haut: '#fff', bas: '#3a3a4a', lunettes: 1, yeux: 'ronds' }); lbl(c, 'EURÊKA !', 500, 120, 34, '#3a5ad0'); }, 'g', 'LE VILLAGE AVAIT DES SIÈCLES D\'AVANCE');
      v(C, 's5_04', 'rapaces', '#e0f4e8', (c, d) => { pitohui(c, 220, 330, .42, { t: d }); const k = clamp(d / 1), r = clamp((d - 1.2) / .6); faucon(c, lerp(560, 320, k) + r * 300, lerp(120, 260, k) - r * 200, .3, { t: d, regard: [-.4, .2] }); if (d > 1.1) { lbl(c, 'BEURK', 420, 100, 50, '#6a8a1a'); } }, 'g', 'ON NE RECOMMENCE PAS');
      v(C, 's5_04', 'anniversaire', '#fff0f8', (c, d) => { plein(c, '#f4c0d8'); c.beginPath(); c.roundRect(170, 240, 300, 120, 14); remplir(c); plein(c, '#8ac060'); c.beginPath(); c.roundRect(170, 220, 300, 40, 14); remplir(c); for (let i = 0; i < 4; i++) { c.fillStyle = '#5ab0f0'; c.fillRect(220 + i * 60, 170, 12, 50); c.fillStyle = '#ffb01a'; c.beginPath(); c.ellipse(226 + i * 60, 160 + Math.sin(d * 9 + i) * 3, 7, 12, 0, 0, 7); c.fill(); } lbl(c, 'GÂTEAU DE TATA', 320, 400, 26); teteMort(c, 320, 300, 30); }, 'g', 'IMMANGEABLE');
    },
    fiche: { prenom: 'PIERROT', mode: 'NE PAS LÉCHER', cranes: 2, tampon: 'IMMANGEABLE', portrait: (c) => { c.fillStyle = '#e0f4e8'; c.fillRect(-130, -138, 260, 170); pitohui(c, -20, 30, .36, { sourire: .8, regard: [0, .2] }); } },
  });
}

// ===================================================================== 4. PATRICE, l'ornithorynque
const DEC_RIVIERE_AUS = { ciel: ['#e88a5a', '#f8d8a0'], horizon: 600, soleil: [1500, 480, 'rgba(255,200,120,.9)'], arbres: ['feuillu', 22, '#3a5a3a'], collines: ['#5a6a4a', 4], eau: [690, '#5a7ab0'], sol: ['#7a8a4a', '#4a5a2a'], herbes: ['#6a7a3a', '#8a9a4a'] };
function secPatrice() {
  return sectionAnimal({ sid: 's4', num: 4, prenom: 'Patrice', espece: 'ornithorynque  ·  Australie  ·  éperon venimeux', ancre: 'ornitho', decor: ['rivaus', DEC_RIVIERE_AUS], X: 1150, Y: GSOL, S: 1.25, cote: 'g', ambiance: 'roseaux',
    dessin: (c, x, y, s, o, t, T) => ornithorynque(c, x, y, s, { ...o, t, eperon: fen(t, T.eperon, T.eperon + 6, .4), goutte: fen(t, T.glande, T.glande + 4, .3) }),
    activite: (c, t, T, k) => activitePatrice(c, t, k),
    monde: (c, t, T) => { if (t > T.oeufs && t < T.oeufs + 4) for (let i = 0; i < 2; i++) oeuf(c, 1550 + i * 60, GSOL + 10, .35, '#f4ecd0', 'rgba(0,0,0,0)'); },
    jeu: [['s4_00', 'farce', 1.6, 'boude'], ['s4_01', 'oeufs', 1.4, 'fier'], ['s4_01', 'cases', 1.6, 'danse'], ['s4_04', 'copine', 1.8, 'clin'], ['s4_05', 'timide', 1.4, 'penche']],
    gags: (C, T) => {
      T.eperon = M('s4_02', 'eperon'); T.glande = M('s4_02', 'glande'); T.oeufs = M('s4_01', 'oeufs');
      v(C, 's4_00', 'canard', '#f8ecd8', (c, d) => { const parts = [['BEC DE CANARD', '#3a3a3e'], ['QUEUE DE CASTOR', '#5a3a24'], ['PATTES PALMÉES', '#e0a070'], ['FOURRURE', '#7a5234']]; parts.forEach(([s, col], i) => { if (d < i * .45) return; plein(c, col); c.beginPath(); c.roundRect(60, 60 + i * 80, 70, 56, 12); remplir(c); lbl(c, s, 320, 88 + i * 80, 30); OK(c, 560, 88 + i * 80, 18, pop(d, i * .45 + .2)); }); }, 'g', 'LE CATALOGUE');
      v(C, 's4_00', 'cousu', '#f8ecd8', (c, d) => { ornithorynque(c, 320, 330, .55, { t: d, sourire: -.2 }); c.strokeStyle = '#1a1a1a'; c.lineWidth = 4; c.setLineDash([10, 8]); c.beginPath(); c.moveTo(440, 160); c.lineTo(460, 320); c.stroke(); c.setLineDash([]); bonhomme(c, 120, 400, .4, { animal: 'hibou', haut: '#3a2a4a', bas: '#3a2a4a', lunettes: 1, yeux: 'ronds' }); lbl(c, 'UNE FARCE ?', 140, 70, 34, ROUGE); }, 'g', 'LES SAVANTS N\'Y CROYAIENT PAS');
      C.lst(M('s4_01', 'mammifere') - .1, [['MAMMIFÈRE', M('s4_01', 'mammifere'), true], ['POND DES ŒUFS', M('s4_01', 'pond'), true], ['DU LAIT SANS TÉTINES', M('s4_01', 'tetine'), true]], W - 540, 170, 'LE FORMULAIRE DE PATRICE', F('s4_01') + .3);
      v(C, 's4_01', 'cases', '#fff', (c, d) => { plein(c, '#fff'); c.beginPath(); c.rect(140, 40, 360, 340); remplir(c); for (let i = 0; i < 6; i++) { c.strokeStyle = BRUN; c.lineWidth = 4; c.strokeRect(170, 70 + i * 50, 30, 30); if (d > .2 + i * .2) OK(c, 185, 85 + i * 50, 10, 1); c.fillStyle = '#ccc'; c.fillRect(220, 80 + i * 50, 240, 10); } }, 'g', 'TOUT COCHÉ');
      v(C, 's4_02', 'eperon', '#f8ecd8', (c, d) => { c.save(); c.translate(320, 220); c.scale(2, 2); plein(c, '#e0a070'); c.beginPath(); c.ellipse(0, 20, 80, 30, 0, 0, 7); remplir(c); plein(c, '#f4f0e0'); c.beginPath(); c.moveTo(-50, 0); c.lineTo(-90, -60); c.lineTo(-30, -6); c.fill(); c.stroke(); c.restore(); const g = .5 + .5 * Math.sin(d * 6); c.fillStyle = `rgba(160,60,200,${.4 + .5 * g})`; c.beginPath(); c.ellipse(140, 90, 12, 18, 0, 0, 7); c.fill(); lbl(c, 'ÉPERON', 460, 120, 40, ROUGE); }, 'g', 'L\'ARME SECRÈTE');
      C.tam(M('s4_02', 'mammiferes'), 'MAMMIFÈRE VENIMEUX', W * .7, H * .3, F('s4_02') + .6, '#6a3aa0');
      v(C, 's4_03', 'douleur', '#fff0f0', (c, d) => { const j = Math.min(21, Math.floor(d * 5)); plein(c, '#fff'); c.beginPath(); c.rect(100, 60, 440, 300); remplir(c); c.fillStyle = ROUGE; c.fillRect(100, 60, 440, 50); lbl(c, 'CALENDRIER', 320, 86, 26, '#fff', ROUGE); for (let i = 0; i < 21; i++) { const x = 130 + (i % 7) * 58, y = 150 + Math.floor(i / 7) * 66; lbl(c, String(i + 1), x + 10, y, 22); if (i < j) X(c, x + 10, y, 18, 1); } }, 'g', 'DES JOURS. DES SEMAINES.');
      v(C, 's4_03', 'medicaments', '#f4f0e0', (c, d) => { for (let i = 0; i < 5; i++) { const k = pop(d, i * .3); if (k > 0) { c.save(); c.translate(120 + i * 100, 200); c.scale(k, k); plein(c, ['#f04a4a', '#4a8af0', '#f0d020', '#4ac06a', '#f08a2a'][i]); c.beginPath(); c.roundRect(-30, -14, 60, 28, 14); remplir(c); c.restore(); } } X(c, 320, 200, 150, pop(d, 1.8)); }, 'g', 'RIEN NE MARCHE');
      v(C, 's4_04', 'amours', '#fff0f8', (c, d) => { for (let i = 0; i < 6; i++) etoile(c, 320 + Math.cos(d + i) * 260, 210 + Math.sin(d + i) * 160, 14, '#ff8ac0'); ornithorynque(c, 330, 330, .5, { t: d, eperon: 1, goutte: 1 }); emo(c, 'coeurs', 400, 230, 60, d); }, 'g', 'SAISON DES AMOURS = SAISON DU VENIN');
      v(C, 's4_04', 'males', '#5a7ab0', (c, d) => { eauV(c, 0, '#5a7ab0'); const k = Math.sin(d * 5) * 20; ornithorynque(c, 180 + k, 320, .32, { nage: 1, eperon: 1, t: d }); c.save(); c.translate(460 - k, 320); c.scale(-1, 1); ornithorynque(c, 0, 0, .32, { nage: 1, eperon: 1, t: d }); c.restore(); lbl(c, 'C\'EST MA RIVIÈRE', 320, 60, 32, '#fff', '#3a5a90'); }, 'g', 'DUEL À L\'ÉPERON');
      v(C, 's4_05', 'photo', '#f8ecd8', (c, d) => { ornithorynque(c, 320, 340, .45, { t: d, sourire: 1 }); if (Math.sin(d * 3) > .9) { c.fillStyle = 'rgba(255,255,255,.7)'; c.fillRect(0, 0, 640, 420); } c.strokeStyle = '#fff'; c.lineWidth = 8; c.strokeRect(80, 60, 480, 320); X(c, 220, 330, 50, pop(d, 1.5)); }, 'g', 'LE BEC : OUI. LES PATTES : NON.');
    },
    fiche: { prenom: 'PATRICE', mode: 'NE PAS TOUCHER LES PATTES', cranes: 2, tampon: 'DOULEUR GARANTIE', portrait: (c) => { c.fillStyle = '#f8d8a0'; c.fillRect(-130, -138, 260, 170); ornithorynque(c, -10, 20, .3, { sourire: .8, eperon: 1 }); } },
  });
}

// ===================================================================== 3. BERTRAND, le bombardier
const DEC_SOUSBOIS = { ciel: ['#9ac89a', '#e4f0d0'], horizon: 560, arbres: ['feuillu', 30, '#3a6a3a'], collines: ['#4a7a4a', 4], sol: ['#8a6a3a', '#5a3a1a'], herbes: ['#5a8a3a', '#7aa04a'], rochers: 3 };
function secBertrand() {
  return sectionAnimal({ sid: 's3', num: 3, prenom: 'Bertrand', espece: 'coléoptère bombardier  ·  Japon  ·  artillerie arrière', ancre: 'bombardier', decor: ['sousbois', DEC_SOUSBOIS], X: 1050, Y: GSOL, S: 1.9, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => bombardier(c, x, y, s, { ...o, t, jet: Math.max(o.act * etatBertrand(t).jet, fen(t, T.explose, T.explose + 1.5, .1), fen(t, T.mitraille, T.mitraille + 2.5, .1) * (Math.sin(t * 40) > 0 ? 1 : .4)), angleJet: t > T.viser && t < T.viser + 3 ? Math.sin((t - T.viser) * 2) * .7 : 0, gluant: fen(t, T.ressortis, T.ressortis + 4, .3) }),
    activite: (c, t, T, k) => activiteBertrand(c, t, k),
    monde: (c, t, T) => { for (let i = 0; i < 9; i++) { c.fillStyle = ['#a8602a', '#c88a3a', '#8a4a1a'][i % 3]; c.beginPath(); c.ellipse(400 + i * 170, GSOL + 30 + (i % 2) * 20, 60, 22, i, 0, 7); c.fill(); } },
    jeu: [['s3_00', 'mensonge', 1.6, 'clin'], ['s3_01', 'peur', 1.2, 'tremble'], ['s3_03', 'gober', 1.2, 'take'], ['s3_04', 'pied', 1.8, 'fier']],
    gags: (C, T) => {
      T.explose = M('s3_01', 'explose'); T.mitraille = M('s3_02', 'mitraillette'); T.viser = M('s3_02', 'viser'); T.ressortis = M('s3_04', 'ressortis');
      son('pet', T.explose, .5); son('poing', T.explose + .05, .4); SECOUSSES.push(T.explose);
      v(C, 's3_00', 'scarabee', '#e4f0d0', (c, d) => { bombardier(c, 320, 330, .9, { t: d, sourire: .9, regard: [0, .3] }); lbl(c, 'INOFFENSIF', 320, 60, 40, '#2a8a3a'); X(c, 320, 60, 130, pop(d, 1.6)); }, 'g', 'UN SCARABÉE NORMAL ?');
      v(C, 's3_01', 'reservoirs', '#f4f0e0', (c, d) => { c.save(); c.translate(320, 230); plein(c, '#e0702a'); c.beginPath(); c.ellipse(0, 0, 230, 140, 0, 0, 7); remplir(c); plein(c, '#9fd4ff'); c.beginPath(); c.ellipse(-90, -10, 60, 70, 0, 0, 7); remplir(c); plein(c, '#c0f080'); c.beginPath(); c.ellipse(40, -10, 50, 60, 0, 0, 7); remplir(c); plein(c, '#5a3a3a'); c.beginPath(); c.ellipse(150, 0, 40, 34, 0, 0, 7); remplir(c); c.restore(); lbl(c, 'PRODUITS', 230, 340, 22); lbl(c, 'ENZYMES', 360, 340, 22); lbl(c, 'BOUM', 470, 340, 22, ROUGE); }, 'g', 'VUE EN COUPE');
      C.eti(T.explose + .1, 'BOUM.', W * .5, 150, F('s3_01') + .6);
      C.cpt(M('s3_02', 'cent') - .1, 0, 100, ' °C', W * .3, 300, 150, "comme l'eau qui bout", M('s3_02', 'sort', 2) - .2);
      v(C, 's3_02', 'centaines', '#e4f0d0', (c, d) => { bombardier(c, 400, 330, .55, { t: d, jet: Math.sin(d * 40) > 0 ? 1 : .3 }); lbl(c, 'TA-TA-TA-TA', 200, 80, 40, ROUGE); }, 'g', '500 TIRS PAR SECONDE');
      v(C, 's3_02', 'directions', '#e4f0d0', (c, d) => { bombardier(c, 320, 300, .5, { t: d, jet: 1, angleJet: Math.sin(d * 2.5) * .9 }); for (let i = 0; i < 3; i++) { const a = -1 + i; c.save(); c.translate(320, 260); c.rotate(a); rond(c, 0, -170, 16, ROUGE); rond(c, 0, -170, 8, '#fff'); c.restore(); } }, 'g', 'TIR À 270°');
      v(C, 's3_03', 'crapauds', '#e4f0d0', (c, d) => { crapaud(c, 280, 380, .7, { t: d, bouche: fen(d, .6, 1.4, .2) }); bombardier(c, lerp(560, 360, clamp(d / 1.2)), 360, .25, { t: d }); if (d > 1.3) { lbl(c, 'GLOUP', 470, 120, 50, '#3a8a3a'); } }, 'g', 'GOBÉ.');
      v(C, 's3_03', 'interieur', '#e4f0d0', (c, d) => { const sec = Math.sin(d * 18) > 0; crapaud(c, 320 + (sec ? 6 : -6), 380, .75, { t: d, degout: 1 }); c.save(); c.globalAlpha = .9; plein(c, '#3a2a1a'); c.beginPath(); c.ellipse(320, 280, 90, 60, 0, 0, 7); remplir(c); bombardier(c, 320, 310, .2, { jet: sec ? 1 : 0, t: d }); c.restore(); if (sec) lbl(c, 'POUF', 460, 110, 40, ROUGE); }, 'g', 'IL TIRE DE L\'INTÉRIEUR');
      v(C, 's3_04', 'vomi', '#e4f0d0', (c, d) => { const k = pop(d, .8); crapaud(c, 260, 380, .7, { t: d, bouche: k, degout: 1 }); if (k > 0) { bombardier(c, 260 + k * 260, 380, .24, { t: d, gluant: 1, marche: d * 3 }); } }, 'g', 'RETOUR À L\'ENVOYEUR');
      C.cpt(M('s3_04', 'heure') - 1, 0, 107, ' MIN', W * .3, 300, 150, 'le record dans le crapaud', M('s3_04', 'bombardiers') - .1);
      v(C, 's3_04', 'essuyes', '#e4f0d0', (c, d) => { bombardier(c, 220, 360, .45, { t: d, gluant: 1 - clamp(d / 2) }); c.save(); c.translate(240 + Math.sin(d * 8) * 30, 230); c.rotate(.3); plein(c, '#fff'); c.beginPath(); c.rect(-40, -30, 80, 60); remplir(c); c.restore(); lbl(c, '★☆☆☆☆', 460, 120, 34, '#e0a020'); lbl(c, 'HÔTE : CRAPAUD', 460, 170, 24); }, 'g', 'L\'INVITÉ PARFAIT');
    },
    fiche: { prenom: 'BERTRAND', mode: 'NE PAS AVALER', cranes: 1, tampon: 'IRRITANT (ET FIER)', portrait: (c) => { c.fillStyle = '#e4f0d0'; c.fillRect(-130, -138, 260, 170); bombardier(c, 0, 20, .45, { sourire: .8, jet: .6 }); } },
  });
}

// ===================================================================== 2. CORINNE, le cône géographique
const DEC_RECIF = { mer: ['#2aa0c8', '#0a3a5a'], horizon: 520, sol: ['#f0e0b0', '#d0b880'], rochers: 3, teinte: 'rgba(20,120,180,.2)' };
function secCorinne() {
  return sectionAnimal({ sid: 's2', num: 2, prenom: 'Corinne', espece: 'cône géographique  ·  récifs de l\'Indo-Pacifique  ·  harpon intégré', ancre: 'cone', decor: ['recif', DEC_RECIF], X: 1150, Y: GSOL, S: 1.3, cote: 'g', ambiance: 'sousmarin',
    dessin: (c, x, y, s, o, t, T) => cone(c, x, y, s, { ...o, t, entonnoir: Math.max(fen(t, T.bouche, T.bouche + 3, .4), o.act * etatCorinne(t).entonnoir), harpon: Math.max(fen(t, T.harpon, T.harpon + 4, .2), o.act * etatCorinne(t).harpon) }),
    activite: (c, t, T, k) => activiteCorinne(c, t, k),
    monde: (c, t, T) => { for (let i = 0; i < 4; i++) { const x = 600 + i * 260, y = 560 + (i % 2) * 80; if (t > T.mou && t < T.avale) { const k = clamp((t - T.mou) / 3); poisson(c, x + k * 200 + Math.sin(t + i) * 10, y + k * 60, .5, { t: t * (1 - k * .9), couleur: '#f0a040' }); } else if (t < T.mou) poisson(c, x + Math.sin(t * .8 + i) * 120, y, .5, { t, couleur: ['#f0a040', '#5ab0f0', '#f05a8a', '#f0d040'][i] }); }
      for (let i = 0; i < 6; i++) { c.fillStyle = ['#f06a8a', '#f0a040', '#a05ad0'][i % 3]; c.beginPath(); c.ellipse(200 + i * 330, GSOL - 40, 80, 120, 0, Math.PI, 0); c.fill(); } },
    jeu: [['s2_00', 'probleme', 1.4, 'clin'], ['s2_01', 'lente', 2, 'dort'], ['s2_01', 'faim', 1.4, 'triste'], ['s2_02', 'triche', 1.6, 'clin'], ['s2_04', 'coquille', 1.5, 'boude'], ['s2_05', 'complique', 1.6, 'penche']],
    gags: (C, T) => {
      T.bouche = M('s2_02', 'ouvre'); T.harpon = M('s2_03', 'harpon'); T.mou = M('s2_02', 'mous'); T.avale = M('s2_02', 'avale');
      v(C, 's2_00', 'carte', '#f4ecd8', (c, d) => { cone(c, 320, 360, .8, { t: d, sourire: .9 }); for (let i = 0; i < 3; i++) etoile(c, 200 + i * 120, 100 + Math.sin(d * 3 + i) * 10, 14, '#ffe060'); }, 'g', 'JOLI COQUILLAGE');
      v(C, 's2_00', 'ramasser', '#f0e0b0', (c, d) => { cone(c, 320, 380, .6, { t: d }); const k = clamp(d / 1.2); c.save(); c.translate(320, lerp(-40, 220, k)); plein(c, '#c8a080'); c.beginPath(); c.ellipse(0, 0, 70, 90, 0, 0, 7); remplir(c); c.restore(); X(c, 320, 180, 120, pop(d, 1.3)); }, 'g', 'NE PAS RAMASSER');
      v(C, 's2_01', 'poissons', '#2aa0c8', (c, d) => { cone(c, 120, 380, .35, { t: d }); lbl(c, '0,01 KM/H', 130, 220, 26, '#fff', '#0a3a5a'); poisson(c, 300 + d * 120, 200, .6, { t: d }); lbl(c, '30 KM/H', 480, 100, 30, '#fff', '#0a3a5a'); }, 'g', 'SUR LE PAPIER, IMPOSSIBLE');
      v(C, 's2_02', 'endormis', '#0a2a4a', (c, d) => { for (let i = 0; i < 3; i++) poisson(c, 160 + i * 170, 200 + i * 30, .45, { t: 0 }); emo(c, 'zzz', 330, 160, 50, d); const k = clamp(d / 2); c.fillStyle = `rgba(180,120,255,${.35 * k})`; c.beginPath(); c.ellipse(320, 280, 300 * k, 120 * k, 0, 0, 7); c.fill(); cone(c, 320, 400, .35, { t: d, entonnoir: .5 }); }, 'g', 'LE NUAGE CHIMIQUE');
      v(C, 's2_02', 'insuline', '#f4f0e0', (c, d) => { flacon(c, 160, 360, .7, (c) => { c.fillStyle = '#9fd4ff'; c.fillRect(-110, -200, 220, 200); }); lbl(c, 'INSULINE', 160, 230, 28, '#1a5aa0', '#fff'); thermometre(c, 460, 360, .7, clamp(.9 - d * .3), '#5ab0f0'); lbl(c, 'SUCRE', 460, 90, 30); }, 'g', 'LE SUCRE S\'EFFONDRE');
      v(C, 's2_02', 'filet', '#2aa0c8', (c, d) => { cone(c, 280, 380, .55, { t: d, entonnoir: 1 }); const k = clamp((d - .8) / 1.2); if (k < 1) poisson(c, lerp(520, 400, k), lerp(160, 300, k), .4 * (1 - k * .6), { t: 0 }); if (k >= 1) lbl(c, 'GLOUP', 470, 120, 50, '#fff', '#0a3a5a'); }, 'g', 'BOUCHE-FILET');
      v(C, 's2_03', 'dent', '#f4f0e0', (c, d) => { c.save(); c.translate(320, 210); c.rotate(-.5); plein(c, '#f4f0e0'); c.beginPath(); c.moveTo(-220, -14); c.lineTo(200, -4); c.lineTo(240, 0); c.lineTo(200, 4); c.lineTo(-220, 14); c.closePath(); remplir(c); c.fillStyle = '#8a2aa0'; c.fillRect(-200, -4, 380 * clamp(d / 1.5), 8); c.restore(); lbl(c, 'DENT-HARPON', 320, 380, 34, ROUGE); }, 'g', 'UNE DENT CREUSE');
      C.tam(M('s2_03', 'paralyse'), 'PARALYSIE EN SECONDES', W * .7, H * .3, F('s2_03') + .6, '#6a3aa0');
      v(C, 's2_04', 'ramasse', '#f0e0b0', (c, d) => { bonhomme(c, 220, 410, .6, { animal: 'raton', haut: '#e0a020', bas: '#4a6a9a', brasD: -1.6, bouche: 'sourire' }); cone(c, 420, 320, .32, { t: d, harpon: pop(d, 1.2) }); if (d > 1.2) { lbl(c, '?!', 420, 120, 60, ROUGE); } }, 'g', 'QUELQU\'UN DEDANS');
      v(C, 's2_05', 'medicament', '#f4f0e0', (c, d) => { flacon(c, 320, 380, .9, (c) => { c.fillStyle = '#7ad07a'; c.fillRect(-110, -260, 220, 260); }); plein(c, '#fff'); c.beginPath(); c.roundRect(220, 200, 200, 90, 10); remplir(c); lbl(c, 'ANTIDOULEUR', 320, 230, 24, '#2a8a3a'); lbl(c, 'AU VENIN DE CÔNE', 320, 264, 18); }, 'g', 'UN VRAI MÉDICAMENT');
      C.eti(M('s2_05', 'complique'), 'STATUT : C\'EST COMPLIQUÉ', W * .5, 150, F('s2_05') + .4);
    },
    fiche: { prenom: 'CORINNE', mode: 'NE PAS RAMASSER', cranes: 4, tampon: 'NE PAS RAMASSER', portrait: (c) => { c.fillStyle = '#9fd4f4'; c.fillRect(-130, -138, 260, 170); cone(c, -10, 20, .34, { sourire: .8 }); } },
  });
}

// ===================================================================== 1. DOROTHÉE, la grenouille dorée
const DEC_COLOMBIE = { ciel: ['#6ab0a0', '#d8f0d8'], horizon: 560, collines: ['#2a6a4a', 6], arbres: ['tropical', 50, '#1a5a3a'], sol: ['#4a7a3a', '#2a4a1a'], herbes: ['#3a7a3a', '#5a9a4a'], brume: 'rgba(220,245,230,.4)', pluie: 0 };
function secDorothee() {
  return sectionAnimal({ sid: 's1', num: 1, prenom: 'Dorothée', espece: 'grenouille dorée (Phyllobates terribilis)  ·  Colombie  ·  5 cm', ancre: 'doree', decor: ['colombie', DEC_COLOMBIE], X: 1250, Y: GSOL, S: 1.25, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => grenouilleDoree(c, x, y, s, { ...o, t, serviette: fen(t, T.manger, T.manger + 5, .3), terne: fen(t, T.captivite, T.captivite + 6, 1) }),
    activite: (c, t, T, k) => activiteDorothee(c, t, k),
    monde: (c, t) => { for (let i = 0; i < 5; i++) { c.fillStyle = '#2a7a3a'; c.strokeStyle = BRUN; c.lineWidth = 6; c.beginPath(); c.ellipse(600 + i * 300, GSOL + 20, 140, 40, (i % 2 - .5) * .3, 0, 7); c.fill(); c.stroke(); } },
    jeu: [['s1_00', 'terrible', 1.6, 'fier'], ['s1_01', 'fluo', 1.6, 'danse'], ['s1_01', 'dernier', 1.4, 'clin'], ['s1_04', 'bio', 1.6, 'fier'], ['s1_05', 'tranquille', 2, 'dort'], ['s1_05', 'reine', 2, 'fier']],
    gags: (C, T) => {
      T.manger = M('s1_04', 'condition'); T.captivite = M('s1_04', 'captivite');
      C.eti(M('s1_00', 'nom'), 'PHYLLOBATES TERRIBILIS', W * .5, 150, F('s1_00') + .4);
      v(C, 's1_01', 'cachent', '#d8f0d8', (c, d) => { for (let i = 0; i < 3; i++) { c.fillStyle = '#3a7a3a'; c.beginPath(); c.ellipse(130 + i * 190, 330, 90, 50, 0, 0, 7); c.fill(); } lbl(c, 'LES AUTRES', 320, 60, 30); for (let i = 0; i < 3; i++) { c.fillStyle = '#4a8a3a'; c.beginPath(); c.arc(130 + i * 190, 300, 14, 0, 7); c.fill(); rond(c, 134 + i * 190, 296, 5, '#111'); } }, 'g', 'TOUT LE MONDE SE CACHE');
      v(C, 's1_01', 'panneau', '#d8f0d8', (c, d) => { c.save(); c.translate(320, 200); c.rotate(Math.PI / 4); plein(c, '#ffd21a'); c.beginPath(); c.roundRect(-130, -130, 260, 260, 20); remplir(c); c.restore(); grenouilleDoree(c, 320, 260, .5, { t: d }); lbl(c, 'ATTENTION', 320, 380, 34, ROUGE); }, 'g', 'PANNEAU D\'AVERTISSEMENT');
      C.mot(M('s1_01', 'mange'), '« MANGE-MOI. »', 'ce sera ton dernier repas', '#ffd21a', F('s1_01') + .3);
      v(C, 's1_02', 'batrachotoxine', '#f4f0e0', (c, d) => { flacon(c, 320, 380, .9, (c) => { c.fillStyle = '#ffd21a'; c.fillRect(-110, -260, 220, 260); }); cranes(c, 320, 260, 5, clamp(d / 1.5), 18); lbl(c, 'BATRACHOTOXINE', 320, 50, 30, '#6a3aa0'); }, 'g', null);
      C.add((c, t) => { const a = M('s1_02', 'dizaine'), k = fen(t, a - .1, a + 2.6, .3); if (k <= 0) return; c.save(); c.globalAlpha = k; cranes(c, W * .5, 220, 10, clamp((t - a) / 1.2), 34); c.restore(); });
      v(C, 's1_02', 'flechettes', '#d8f0d8', (c, d) => { grenouilleDoree(c, 320, 360, .5, { t: d, sourire: -.2 }); const k = clamp(d / 1.5); c.save(); c.translate(lerp(560, 360, k), 260); c.rotate(.4); c.strokeStyle = '#8a6a3a'; c.lineWidth = 8; c.beginPath(); c.moveTo(-160, 0); c.lineTo(60, 0); c.stroke(); plein(c, '#f4f0e0'); c.beginPath(); c.moveTo(60, -10); c.lineTo(100, 0); c.lineTo(60, 10); c.fill(); c.restore(); }, 'g', 'UNE FLÉCHETTE, UN FROTTEMENT');
      C.cpt(M('s1_02', 'mois') - .6, 0, 12, ' MOIS', W * .3, 300, 150, 'de poison sur la pointe', F('s1_02') + .4);
      v(C, 's1_03', 'insectes', '#d8f0d8', (c, d) => { for (let i = 0; i < 6; i++) { const k = 1 - pop(d, .3 + i * .3); if (k > 0) { c.save(); c.globalAlpha = k; rond(c, 360 + (i % 3) * 70, 200 + Math.floor(i / 3) * 80, 14, '#1a1a1a'); c.restore(); } } grenouilleDoree(c, 200, 360, .5, { t: d, serviette: 1 }); }, 'g', 'AU MENU : FOURMIS ET ACARIENS');
      v(C, 's1_03', 'stocke', '#f4f0e0', (c, d) => { grenouilleDoree(c, 320, 380, .7, { t: d }); const g = .5 + .5 * Math.sin(d * 4); c.strokeStyle = `rgba(160,60,200,${.4 + .5 * g})`; c.lineWidth = 10; c.beginPath(); c.ellipse(320, 250, 200, 140, 0, 0, 7); c.stroke(); lbl(c, 'STOCKAGE : LA PEAU', 320, 60, 32, '#6a3aa0'); }, 'g', null);
      v(C, 's1_04', 'grillons', '#f4ecd8', (c, d) => { for (let i = 0; i < 4; i++) { c.save(); c.translate(380 + (i % 2) * 90, 160 + Math.floor(i / 2) * 70); plein(c, '#8a6a3a'); c.beginPath(); c.ellipse(0, 0, 34, 14, 0, 0, 7); remplir(c); c.restore(); } grenouilleDoree(c, 180, 360, .5, { t: d, terne: clamp(d / 2.5), serviette: 1 }); cranes(c, 180, 90, 5, 1 - clamp(d / 2.5), 16); }, 'g', 'RÉGIME GRILLONS = PLUS DE POISON');
      C.tam(M('s1_04', 'bio'), 'LABEL BIO', W * .7, H * .3, F('s1_04') + .6, '#2a8a3a');
      v(C, 's1_05', 'cellules', '#f4f0e0', (c, d) => { for (let i = 0; i < 6; i++) { plein(c, '#ffe880'); c.beginPath(); c.arc(140 + (i % 3) * 120, 150 + Math.floor(i / 3) * 120, 50, 0, 7); remplir(c); rond(c, 140 + (i % 3) * 120, 150 + Math.floor(i / 3) * 120, 14, '#c89a20'); } plein(c, '#fff'); c.beginPath(); c.roundRect(470, 160, 140, 90, 10); remplir(c); lbl(c, 'POISON ?', 540, 190, 22); lbl(c, 'BOF.', 540, 225, 28, '#2a8a3a'); }, 'g', 'IMMUNISÉE');
      C.mot(M('s1_05', 'reine'), 'LA REINE', 'des empoisonneurs', '#ffd21a', S_fin('s1') - .2);
      C.add((c, t) => confettis(c, t, M('s1_05', 'reine'), S_fin('s1')));
    },
    fiche: { prenom: 'DOROTHÉE', mode: 'NE PAS TOUCHER. NI REGARDER.', cranes: 5, tampon: 'NE PAS LÉCHER', portrait: (c) => { c.fillStyle = '#d8f0d8'; c.fillRect(-130, -138, 260, 170); grenouilleDoree(c, 0, 30, .38, { sourire: .8, regard: [0, .3] }); } },
  });
}

// ===================================================================== CONCLUSION : l'armoire du centre antipoison
function secConclusion() {
  return conclusionType({
    decor: ['antipoison', { interieur: ['#e0e8e0', '#c0c8c0'], sol: ['#a0a8a8', '#6a7070'] }],
    fond: (c, t) => { plein(c, '#6a3aa0'); c.beginPath(); c.rect(0, 90, W, 130); remplir(c); titre(c, 'CENTRE ANTIPOISON SUPER-BÊTES', W / 2, 155, 64, { couleur: '#fff', contour: '#2a0e4a', ombre: false });
      const n = [2, 2, 2, 1, 4, 5], col = ['#c0f080', '#f0a040', '#a05ad0', '#e0702a', '#5ab0f0', '#ffd21a'];
      for (let i = 0; i < 6; i++) { const x = W / 2 + (i - 2.5) * 300; flacon(c, x, 640, .75, (c) => { c.fillStyle = col[i]; c.fillRect(-110, -220, 220, 220); }); cranes(c, x, 480, n[i], 1, 16); } },
    dessins: [(c, x, y, s, t, o) => loris(c, x - 20, y, .32 * s, o), (c, x, y, s, t, o) => pitohui(c, x - 30, y, .5 * s, o), (c, x, y, s, t, o) => ornithorynque(c, x - 40, y, .36 * s, o), (c, x, y, s, t, o) => bombardier(c, x - 30, y, .55 * s, o), (c, x, y, s, t, o) => cone(c, x - 30, y, .45 * s, o), (c, x, y, s, t, o) => grenouilleDoree(c, x - 20, y, .55 * s, o)],
    noms: ['Laurent', 'Pierrot', 'Patrice', 'Bertrand', 'Corinne', 'Dorothée'], y: 900, pas: 300, echelles: [1.2, 1.2, 1.2, 1.2, 1.2, 1.2],
    commentaire: 'Moi j\'ai léché un pitohui. Je confirme.', tampon: 'NE PAS LÉCHER. NI LE COUDE.',
    gags: (C, T, S) => { C.tam(M('sconclusion_03', 'rapides'), 'PROCHAINEMENT : LES RAPIDES', W * .5, H * .4, S.fin, '#1a6ab0', -.06, 60); C.eti(M('sconclusion_03', 'menti'), 'L\'UN D\'EUX A MENTI SUR SON CV', W * .5, H * .52, S.fin); },
  });
}

monter({ s0: secOuverture(), s6: secLaurent(), s5: secPierrot(), s4: secPatrice(), s3: secBertrand(), s2: secCorinne(), s1: secDorothee(), sconclusion: secConclusion() },
  { s6: ['N°6', 'LAURENT'], s5: ['N°5', 'PIERROT'], s4: ['N°4', 'PATRICE'], s3: ['N°3', 'BERTRAND'], s2: ['N°2', 'CORINNE'], s1: ['N°1', 'DOROTHÉE'], sconclusion: ['', 'LE BILAN'] });
