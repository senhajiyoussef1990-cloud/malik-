// Épisode 6 « Les Rapides » : la « Brigade des records » et son radar. Chaque gag est calé sur un mot de la narration (saison.js).
const TRANSITION = { couleur: ['#d03a2a', '#5a0e0a'], mot: 'PV', fin: 'LE CLASSEMENT', bandeau: 'BRIGADE DES RECORDS' };
// la fiche de fin de section = l'avis de contravention, tamponné
function FICHE(c, x, y, s, f, tampon) {
  pv(c, x, y, s, f.prenom, f.vitesse, .04, null);
  if (tampon) { c.save(); c.translate(x, y - 20 * s); c.rotate(-.2); c.scale(s, s); c.strokeStyle = f.couleur || ROUGE; c.lineWidth = 9; c.strokeRect(-150, -42, 300, 84); titre(c, f.tampon, 0, 0, f.tampon.length > 11 ? 28 : 40, { couleur: f.couleur || ROUGE, contour: '#fff', ombre: false }); c.restore(); }
}
const route = (c, y) => { c.fillStyle = '#4a4a52'; c.fillRect(0, y, 640, 420 - y); c.strokeStyle = '#fff'; c.lineWidth = 6; c.setLineDash([40, 30]); c.beginPath(); c.moveTo(0, y + (420 - y) / 2); c.lineTo(640, y + (420 - y) / 2); c.stroke(); c.setLineDash([]); };
const ecran = (c, x, y, txt, col = '#ff3a2a') => { plein(c, '#1a1a1a'); c.beginPath(); c.roundRect(x - 120, y - 40, 240, 80, 10); remplir(c); lbl(c, txt, x, y, 44, col, '#1a1a1a'); };

// ===================================================================== OUVERTURE : la voiture flashée, puis Frédéric
function secOuverture() {
  const S = TL.S.s0, C = Calques();
  const T = { voiture: M('s0_00', 'voiture'), flash: M('s0_00', 'flashee'), impr: M('s0_00', 'impressionnant'), fred: M('s0_01', 'frederic'), plie: M('s0_01', 'plie'), tomber: M('s0_01', 'tomber'), record: M('s0_01', '389'), menti: M('s0_02', 'menti'), bienvenue: M('s0_02', 'bienvenue') };
  C.lst(M('s0_01', 'moteur') - .1, [['MOTEUR', M('s0_01', 'moteur'), false], ['ESSENCE', M('s0_01', 'essence'), false]], 420, 200, 'FICHE TECHNIQUE DE FRÉDÉRIC', T.plie - .1);
  C.eti(T.menti, "L'UN D'EUX A MENTI SUR SON CV", W * .5, 150, T.bienvenue - .2);
  C.add((c, t) => titreEpisode(c, t, T.bienvenue, S.fin, 6, 'LES RAPIDES', '#ff8a5a'), true);
  son('klaxon', T.voiture, .35); son('flash', T.flash, .55); son('whoosh', T.tomber, .6); son('flash', T.record, .6); son('fissure', T.record + .4, .4); son('fanfare', T.bienvenue, .45);
  SECOUSSES.push(T.record);
  return (c, t) => {
    const ciel = c.createLinearGradient(0, 0, 0, H); ciel.addColorStop(0, '#7ac0f0'); ciel.addColorStop(1, '#e8f4ff'); c.fillStyle = ciel; c.fillRect(0, 0, W, H);
    c.fillStyle = '#8ac060'; c.fillRect(0, 700, W, 380); c.fillStyle = '#4a4a52'; c.fillRect(0, 780, W, 200); c.strokeStyle = '#fff'; c.lineWidth = 10; c.setLineDash([80, 60]); c.beginPath(); c.moveTo(-((t * 900) % 140), 880); c.lineTo(W, 880); c.stroke(); c.setLineDash([]);
    const fl = Math.max(fen(t, T.flash, T.flash + .3, .05), fen(t, T.record, T.record + .3, .05));
    const aff = t > T.record ? '389' : t > T.flash ? '250' : '';
    radar(c, 1500, 790, 1.1, fl, aff, fen(t, T.record + .3, S.fin, .5), t);
    if (t < T.fred) { const k = clamp((t - T.voiture + 1.5) / 3); voitureCourse(c, lerp(-500, 2400, k), 900, 1, t); }
    if (t > T.fred - .5) { const p = clamp((t - T.plie) / (T.record - T.plie)); if (t < T.plie) faucon(c, 900, 520 + Math.sin(t * 2) * 10, .9, { t, sourire: .9, gonfle: .5 }); else { const y = lerp(-200, 1400, p); faucon(c, 1400, y, .9, { t, pique: 1, membrane: 1 }); for (let i = 0; i < 6; i++) { c.strokeStyle = 'rgba(255,255,255,.7)'; c.lineWidth = 6; c.beginPath(); c.moveTo(1320 + i * 30, y - 200 - i * 40); c.lineTo(1320 + i * 30, y - 500 - i * 40); c.stroke(); } } }
    figurants(c, t, FIGURANTS.s0); C.dessine(c, t);
    if (t > T.impr && t < T.fred) bonhomme(c, 300, 960, .9, { animal: 'chien', haut: '#1a2a5a', bas: '#1a2a5a', brasD: -.8, bouche: 'sourire', lunettes: 1 });
    noir(c, 1 - t / .6);
  };
}

// ===================================================================== 6. HUGO, le voilier
const DEC_OCEAN = { mer: ['#3aa0e0', '#0a3a6a'], horizon: 520, teinte: 'rgba(30,120,200,.15)' };
function secHugo() {
  return sectionAnimal({ sid: 's6', num: 6, prenom: 'Hugo', espece: 'voilier de l\'Indo-Pacifique  ·  océans chauds  ·  vitesse surestimée', ancre: 'voilier', decor: ['ocean', DEC_OCEAN], X: 1150, Y: 600, S: .8, cote: 'g', ambiance: 'ocean',
    dessin: (c, x, y, s, o, t, T) => voilier(c, x + Math.sin(t * .7) * 30, y + Math.sin(t * 1.1) * 12, s, { ...o, t, rayures: fen(t, T.rayures, T.rayures + 6, .6), coup: t > T.coup && t < T.coup + 1 ? Math.sin((t - T.coup) * Math.PI) : o.act * etatHugo(t).coup }),
    activite: (c, t, T, k) => activiteHugo(c, t, k),
    monde: (c, t, T) => { if (t > T.sardines - 1) for (let i = 0; i < 40; i++) { const a = t * 1.5 + i * .5, r = 120 + (i % 5) * 20; sardine(c, 1650 + Math.cos(a) * r, 560 + Math.sin(a) * r * .6, .9, a + 1.6); } },
    jeu: [['s6_00', 'sait', 1.6, 'fier'], ['s6_02', 'cv', 1.6, 'boude'], ['s6_03', 'talent', 1.4, 'fier'], ['s6_04', 'equipe', 1.6, 'danse'], ['s6_04', 'verra', 1.4, 'clin']],
    gags: (C, T) => {
      T.rayures = M('s6_04', 'rayures'); T.coup = M('s6_03', 'coup'); T.sardines = M('s6_03', 'sardines');
      v(C, 's6_00', 'epee', '#bfe4ff', (c, d) => { voilier(c, 330, 220, .45, { t: d }); lbl(c, '+ DE 2 M', 320, 380, 40, '#1a5aa0'); }, 'g', 'UNE ÉPÉE ET UNE VOILE');
      v(C, 's6_01', '110', '#f4ead8', (c, d) => { c.save(); c.translate(320, 220); c.rotate(-.05); plein(c, '#f0c040'); c.beginPath(); c.rect(-120, -170, 240, 340); remplir(c); lbl(c, 'CRAC-CRAC', 0, -130, 30, ROUGE, '#f0c040'); voilier(c, 0, -20, .22, { t: d }); lbl(c, '110 KM/H !', 0, 100, 40, ROUGE, '#fff'); c.restore(); }, 'g', 'VU SUR LES PAQUETS DE CÉRÉALES');
      v(C, 's6_02', 'filme', '#3aa0e0', (c, d) => { eauV(c, 0, '#3aa0e0'); bonhomme(c, 160, 400, .5, { animal: 'loutre', haut: '#1a1a2a', bas: '#1a1a2a', lunettes: 1, brasD: -1.4 }); plein(c, '#2a2a2a'); c.beginPath(); c.roundRect(200, 200, 70, 50, 8); remplir(c); voilier(c, 460, 200, .25, { t: d }); if (Math.sin(d * 3) > .8) { c.fillStyle = 'rgba(255,255,255,.6)'; c.fillRect(0, 0, 640, 420); } }, 'g', 'LES CHERCHEURS ONT MESURÉ');
      C.cpt(M('s6_02', 'environ') - .1, 110, 35, ' KM/H', W * .3, 300, 150, 'trois fois moins', M('s6_02', 'apres') - .2);
      C.tam(M('s6_02', 'cv'), 'MENSONGE SUR LE CV', W * .7, H * .3, F('s6_02') + .6, ROUGE);
      v(C, 's6_03', 'groupe', '#3aa0e0', (c, d) => { eauV(c, 0, '#3aa0e0'); for (let i = 0; i < 30; i++) { const a = d * 2 + i * .6; sardine(c, 320 + Math.cos(a) * 100, 210 + Math.sin(a) * 70, .5, a + 1.6); } for (let i = 0; i < 3; i++) voilier(c, 320 + Math.cos(i * 2.1 + d * .4) * 240, 210 + Math.sin(i * 2.1 + d * .4) * 150, .15, { t: d }); }, 'g', 'CHASSE EN ÉQUIPE');
      v(C, 's6_03', 'poignet', '#3aa0e0', (c, d) => { eauV(c, 0, '#3aa0e0'); const k = Math.sin(clamp(d / 1.2) * Math.PI); voilier(c, 260, 210, .32, { t: d, coup: k }); for (let i = 0; i < 6; i++) sardine(c, 470 + (i % 3) * 30 + k * 40 * (i % 2), 200 + Math.floor(i / 3) * 30, .5, k * 2); if (k > .5) lbl(c, 'CLAC !', 470, 100, 40, '#fff', '#0a3a6a'); }, 'g', 'UN COUP DE BEC ÉCLAIR');
      v(C, 's6_04', 'couleur', '#3aa0e0', (c, d) => { eauV(c, 0, '#3aa0e0'); voilier(c, 330, 210, .4, { t: d, rayures: .5 + .5 * Math.sin(d * 3) }); }, 'g', 'RAYURES ON / OFF');
      C.tam(M('s6_04', 'annule'), 'PV ANNULÉ', W * .7, H * .3, F('s6_04') + .3, '#2a8a3a');
    },
    fiche: { prenom: 'HUGO', vitesse: '35 KM/H', tampon: 'CV À REVOIR', couleur: '#e0a020' },
  });
}

// ===================================================================== 5. GASTON, le guépard
const DEC_SAVANE6 = { ciel: ['#f0b860', '#fff0c8'], horizon: 620, soleil: [400, 280, 'rgba(255,230,160,.85)'], arbres: ['acacia', 6, '#7a8a3a'], collines: ['#d0a060', 3], sol: ['#e0b060', '#b08040'], herbes: ['#d8b060', '#c8a050'] };
function secGaston() {
  return sectionAnimal({ sid: 's5', num: 5, prenom: 'Gaston', espece: 'guépard  ·  savanes d\'Afrique  ·  sprinter à petite batterie', ancre: 'guepard', decor: ['savane6', DEC_SAVANE6], X: 1050, Y: GSOL, S: 1.0, cote: 'g', ambiance: 'savane',
    dessin: (c, x, y, s, o, t, T) => { const run = fen(t, T.demarre, T.demarre + 4, .3), G = etatGaston(t); guepard(c, x + Math.sin((t - T.demarre) * 1.5) * 300 * run + G.dx * o.act, y, s, { ...o, t, course: Math.max(run, G.course * o.act), phase: t * 9, epuise: Math.max(fen(t, T.epuise, T.epuise + 9, .5), G.epuise * o.act), cri: fen(t, T.cri, T.cri + 2.5, .1) * (Math.sin(t * 10) > 0 ? 1 : 0) }); },
    activite: (c, t, T, k) => activiteGaston(c, t, k),
    monde: (c, t, T) => { if (t > T.repas - 2) plein(c, '#a03a2a'), c.beginPath(), c.ellipse(lerp(1550, 2300, clamp((t - T.vole) / 2.5)), GSOL + 10, 70, 30, 0, 0, 7), remplir(c);
      if (t > T.vole - .5 && t < T.vole + 4) { const k = clamp((t - T.vole + .5) / 2.5); bonhomme(c, lerp(2200, 1700, Math.min(1, k * 2)) + Math.max(0, k * 2 - 1) * 900, GSOL + 30, 1.1, { animal: 'lion', haut: '#2a2a2a', bas: '#2a2a2a', lunettes: 1, brasD: -.4, bouche: 'sourire' }); } },
    jeu: [['s5_00', 'triste', 1.6, 'triste'], ['s5_02', 'pointes', 1.6, 'fier'], ['s5_04', 'diner', 2, 'triste'], ['s5_05', 'quand', 1.6, 'rire']],
    gags: (C, T) => {
      T.demarre = M('s5_01', 'demarre'); T.epuise = M('s5_03', 'epuise'); T.cri = M('s5_05', 'cris'); T.repas = M('s5_04', 'repas'); T.vole = M('s5_04', 'lions');
      v(C, 's5_00', 'jambes', '#fff0c8', (c, d) => { guepard(c, 330, 380, .38, { t: d }); c.strokeStyle = ROUGE; c.lineWidth = 4; c.beginPath(); c.moveTo(560, 380); c.lineTo(560, 280); c.stroke(); lbl(c, 'INTERMINABLES', 320, 60, 34, ROUGE); }, 'g', 'FIN, LÉGER');
      v(C, 's5_00', 'pleure', '#2a1a2a', (c, d) => { plein(c, '#1a1a2a'); c.beginPath(); c.rect(60, 50, 520, 260); remplir(c); lbl(c, 'LE ROI LOUPIOT', 320, 170, 40, '#fff', '#1a1a2a'); lbl(c, 'FIN', 320, 230, 26, '#aaa', '#1a1a2a'); for (let i = 0; i < 3; i++) { const q = (d * 1.2 + i / 3) % 1; c.fillStyle = '#5ab0f0'; c.beginPath(); c.ellipse(220 + i * 100, 330 + q * 70, 8, 12, 0, 0, 7); c.fill(); } }, 'g', 'LES DEUX TRAITS NOIRS');
      v(C, 's5_01', 'collier', '#fff0c8', (c, d) => { c.save(); c.translate(320, 210); plein(c, '#3a3a3a'); c.beginPath(); c.ellipse(0, 0, 160, 50, 0, 0, 7); remplir(c); c.fillStyle = '#e8b050'; c.beginPath(); c.ellipse(0, 0, 130, 30, 0, 0, 7); c.fill(); plein(c, '#5a5a5a'); c.beginPath(); c.roundRect(-40, 30, 80, 60, 10); remplir(c); rond(c, 0, 60, 8, Math.sin(d * 8) > 0 ? '#3aff6a' : '#1a5a2a'); c.restore(); lbl(c, 'GPS', 320, 380, 34); }, 'g', 'COLLIER GPS');
      C.cpt(M('s5_01', 'atteint'), 0, 93, ' KM/H', W * .3, 300, 150, 'mesuré au GPS', M('s5_01', 'surtout') - .2);
      v(C, 's5_01', 'cheval', '#fff0c8', (c, d) => { vsol(c, 340, '#e0b060'); const k = (d * .6) % 1; guepard(c, 100 + k * 500, 340, .2, { course: 1, phase: d * 9, t: d }); c.save(); c.translate(500 - k * 300, 330); plein(c, '#8a5a3a'); c.beginPath(); c.ellipse(0, -60, 70, 34, 0, 0, 7); remplir(c); c.restore(); lbl(c, 'VIRAGE : GASTON 1 – CHEVAL 0', 320, 60, 26, '#2a8a3a'); }, 'g', null);
      v(C, 's5_02', 'crampons', '#fff0c8', (c, d) => { c.save(); c.translate(200, 250); plein(c, '#e8b050'); c.beginPath(); c.ellipse(0, 0, 90, 60, 0, 0, 7); remplir(c); for (let i = 0; i < 4; i++) { plein(c, '#3a3a3a'); c.beginPath(); c.moveTo(-60 + i * 40, 50); c.lineTo(-50 + i * 40, 90); c.lineTo(-40 + i * 40, 50); c.fill(); } c.restore(); lbl(c, '=', 330, 250, 60); c.save(); c.translate(470, 260); plein(c, '#2a6ad0'); c.beginPath(); c.roundRect(-90, -40, 180, 70, 30); remplir(c); for (let i = 0; i < 5; i++) { plein(c, '#fff'); c.beginPath(); c.rect(-70 + i * 32, 30, 14, 20); remplir(c); } c.restore(); }, 'g', 'DES CRAMPONS INTÉGRÉS');
      v(C, 's5_02', 'gouvernail', '#fff0c8', (c, d) => { vsol(c, 340, '#e0b060'); c.strokeStyle = 'rgba(160,110,60,.5)'; c.lineWidth = 8; c.setLineDash([16, 12]); c.beginPath(); c.arc(320, 340, 220, Math.PI, 0); c.stroke(); c.setLineDash([]); const a = Math.PI + clamp(d / 2.5) * Math.PI; c.save(); c.translate(320 + Math.cos(a) * 220, 340 + Math.sin(a) * 220); c.rotate(a + Math.PI / 2); guepard(c, 0, 40, .14, { course: 1, phase: d * 9, t: d }); c.restore(); }, 'g', 'LA QUEUE = UN GOUVERNAIL');
      v(C, 's5_03', 'centaines', '#fff0c8', (c, d) => { vsol(c, 340, '#e0b060'); c.strokeStyle = '#fff'; c.lineWidth = 6; c.beginPath(); c.moveTo(520, 340); c.lineTo(520, 200); c.stroke(); c.fillStyle = ROUGE; c.fillRect(520, 200, 70, 40); lbl(c, '300 M', 555, 220, 20, '#fff', ROUGE); const k = clamp(d / 1.5); guepard(c, 80 + k * 400, 340, .2, { course: k < 1 ? 1 : 0, phase: d * 9, epuise: k >= 1 ? 1 : 0, t: d }); }, 'g', 'QUELQUES CENTAINES DE MÈTRES');
      v(C, 's5_03', 'telephone', '#f4f0e0', (c, d) => { plein(c, '#3a3a3a'); c.beginPath(); c.roundRect(240, 60, 160, 300, 20); remplir(c); c.fillStyle = '#9fd4a0'; c.fillRect(260, 90, 120, 220); c.save(); c.translate(320, 200); plein(c, '#fff'); c.beginPath(); c.roundRect(-40, -70, 80, 140, 10); remplir(c); c.fillStyle = Math.sin(d * 6) > 0 ? ROUGE : '#fff'; c.fillRect(-32, 40, 64, 22); c.restore(); lbl(c, '2 %', 320, 340, 26, ROUGE, '#3a3a3a'); }, 'g', 'L\'AUTONOMIE D\'UN VIEUX TÉLÉPHONE');
      C.tam(M('s5_04', 'volent'), 'VOL À L\'ÉTALAGE', W * .7, H * .3, F('s5_04') + .6, ROUGE);
      v(C, 's5_04', 'fragile', '#fff0c8', (c, d) => { guepard(c, 300, 380, .4, { t: d, sourire: -.5, regard: [.6, .1] }); plein(c, '#fff'); c.beginPath(); c.roundRect(430, 60, 170, 100, 10); remplir(c); lbl(c, 'FRAGILE', 515, 95, 30, ROUGE); lbl(c, '↑ CE CÔTÉ ↑', 515, 135, 18); }, 'g', 'TROP FRAGILE POUR SE BATTRE');
      v(C, 's5_05', 'rugir', '#fff0c8', (c, d) => { guepard(c, 280, 380, .45, { t: d, cri: Math.sin(d * 6) > 0 ? 1 : 0 }); if (Math.sin(d * 6) > 0) lbl(c, 'PIOU', 470, 120, 50, '#e0a020'); else lbl(c, 'ROAR ?', 470, 120, 40, '#aaa'); }, 'g', 'IL NE RUGIT PAS');
      v(C, 's5_05', 'moineau', '#fff0c8', (c, d) => { guepard(c, 200, 380, .36, { t: d, cri: Math.sin(d * 8) > 0 ? 1 : 0 }); oiseau(c, 470, 220, 2.2, d); lbl(c, 'PIOU', 470, 80, 40, '#e0a020'); lbl(c, '=', 330, 220, 60); }, 'g', 'MÊME TALENT VOCAL');
    },
    fiche: { prenom: 'GASTON', vitesse: '93 KM/H', tampon: 'EN PANNE', couleur: '#e0a020' },
  });
}

// ===================================================================== 4. THIBAULT, la cicindèle
const DEC_PLAGE = { ciel: ['#7ac0f0', '#e8f8ff'], horizon: 560, eau: [600, '#3a9ad0'], sol: ['#f4e0b0', '#d8c080'], rochers: 2 };
function secThibault() {
  return sectionAnimal({ sid: 's4', num: 4, prenom: 'Thibault', espece: 'cicindèle (scarabée-tigre)  ·  plages et sentiers  ·  trop rapide pour ses yeux', ancre: 'cicindele', decor: ['plage', DEC_PLAGE], X: 1050, Y: GSOL, S: 1.35, cote: 'g', ambiance: 'ocean',
    dessin: (c, x, y, s, o, t, T) => { const run = Math.max(fen(t, T.court, T.court + 3, .2), fen(t, T.stop, T.stop + 6, .2) * (Math.sin((t - T.stop) * 2.2) > 0 ? 1 : 0)); const C = etatThibault(t), lib = o.act > .5; c.save(); c.translate(x + (lib ? C.dx : 0), 0); if (lib && C.flip) c.scale(-1, 1); cicindele(c, 0, y, s, { ...o, t, course: Math.max(run, lib ? C.course : 0), phase: t * 14, aveugle: Math.max(fen(t, T.aveugle, T.aveugle + 3, .3), run * fen(t, T.stop, T.stop + 6, .2)), antennes: Math.max(fen(t, T.antennes, T.antennes + 5, .3), lib && C.stop ? 1 : 0) }); c.restore(); },
    activite: (c, t, T, k) => activiteThibault(c, t, k),
    jeu: [['s4_00', 'sport', 1.4, 'fier'], ['s4_00', 'chasseur', 1.4, 'clin'], ['s4_04', 'maladroit', 1.6, 'boude']],
    gags: (C, T) => {
      T.court = M('s4_01', 'court'); T.aveugle = M('s4_02', 'aveugle'); T.stop = M('s4_03', 'court'); T.antennes = M('s4_04', 'antennes');
      v(C, 's4_00', 'sport', '#e8f8ff', (c, d) => { cicindele(c, 200, 320, .45, { t: d }); lbl(c, '=', 330, 250, 60); c.save(); c.translate(480, 300); plein(c, '#2aa84a'); c.beginPath(); c.moveTo(-120, 0); c.lineTo(-100, -50); c.lineTo(20, -70); c.lineTo(110, -30); c.lineTo(120, 0); c.closePath(); remplir(c); rond(c, -70, 0, 24, '#1a1a1a'); rond(c, 70, 0, 24, '#1a1a1a'); c.restore(); }, 'g', 'UNE TÊTE DE VOITURE DE SPORT');
      v(C, 's4_01', 'longueur', '#f4e0b0', (c, d) => { vsol(c, 320, '#f4e0b0'); for (let i = 0; i < 17; i++) { c.strokeStyle = i % 2 ? '#c8a060' : '#a07a40'; c.lineWidth = 3; c.strokeRect(40 + i * 33, 300, 30, 16); } const k = clamp(d / 1); cicindele(c, 40 + k * 560, 300, .12, { course: 1, phase: d * 14, t: d }); lbl(c, '× 170 PAR SECONDE', 320, 100, 40, ROUGE); }, 'g', '170 FOIS SA LONGUEUR');
      C.cpt(M('s4_01', 'taille', 2) - .1, 0, 1000, ' KM/H', W * .3, 300, 150, 'à taille humaine', F('s4_01') + .3);
      v(C, 's4_02', 'yeux', '#1a1a1a', (c, d) => { const k = clamp(d / 2); c.fillStyle = `rgba(255,255,255,${1 - k})`; c.fillRect(0, 0, 640, 420); cicindele(c, 320, 330, .5, { course: 1, phase: d * 14, aveugle: k, t: d }); }, 'g', 'TROP DE VITESSE, PLUS D\'IMAGE');
      C.tam(T.aveugle, 'AVEUGLE (TEMPORAIRE)', W * .7, H * .3, F('s4_02') + .6, '#5a5ad0');
      v(C, 's4_03', 'autoroute', '#e8f8ff', (c, d) => { route(c, 260); const cl = Math.floor(d / 1) % 3 === 2; c.save(); c.translate(320, 200); plein(c, '#5a8ad0'); c.beginPath(); c.roundRect(-140, -40, 280, 80, 20); remplir(c); c.restore(); bonhomme(c, 330, 250, .28, { animal: 'souris', haut: '#fff', bas: '#fff', yeux: cl ? 'fermes' : 'ronds', bouche: cl ? 'o' : 'grand' }); if (cl) { c.fillStyle = 'rgba(0,0,0,.85)'; c.fillRect(0, 0, 640, 420); lbl(c, '…', 320, 210, 80, '#fff', '#000'); } }, 'g', 'LES YEUX FERMÉS TOUTES LES 3 S');
      v(C, 's4_03', 'regarder', '#f4e0b0', (c, d) => { vsol(c, 330, '#f4e0b0'); const seg = Math.floor(d / .8), ph = (d / .8) % 1; const x = 60 + Math.min(seg, 4) * 100 + (seg < 5 && seg % 2 === 0 ? ph * 100 : 0); cicindele(c, x, 330, .14, { course: seg % 2 === 0 ? 1 : 0, phase: d * 14, aveugle: seg % 2 === 0 ? 1 : 0, t: d }); lbl(c, seg % 2 ? 'STOP — REGARDE' : 'FONCE', 320, 80, 34, seg % 2 ? '#2a8a3a' : ROUGE); rond(c, 580, 320, 12, '#1a1a1a'); }, 'g', 'COURIR, S\'ARRÊTER, REGARDER');
      v(C, 's4_04', 'cannes', '#e8f8ff', (c, d) => { cicindele(c, 260, 340, .45, { antennes: 1, aveugle: 1, t: d, course: .5, phase: d * 6 }); c.strokeStyle = '#fff'; c.lineWidth = 10; c.beginPath(); c.moveTo(480, 120); c.lineTo(560, 380); c.stroke(); c.fillStyle = ROUGE; for (let i = 0; i < 4; i++) c.fillRect(490 + i * 18, 140 + i * 60, 14, 26); }, 'g', 'DES ANTENNES-CANNES');
      v(C, 's4_04', 'obstacles', '#f4e0b0', (c, d) => { vsol(c, 330, '#f4e0b0'); plein(c, '#8a8478'); c.beginPath(); c.ellipse(450, 330, 60, 50, 0, Math.PI, 0); remplir(c); const k = clamp(d / 1.2); cicindele(c, lerp(100, 360, k), 330, .2, { course: k < 1 ? 1 : 0, phase: d * 14, t: d }); if (k >= 1) { emo(c, 'etoiles', 380, 260, 50, d); lbl(c, 'BONK', 380, 120, 50, ROUGE); } }, 'g', 'SANS LE BOUT DES ANTENNES…');
    },
    fiche: { prenom: 'THIBAULT', vitesse: '170 CORPS/S', tampon: 'PERMIS SUSPENDU', couleur: '#5a5ad0' },
  });
}

// ===================================================================== 3. ODILE, la fourmi à mâchoires-piège
const DEC_SOLFORET = { ciel: ['#6ab08a', '#d0ecd8'], horizon: 560, arbres: ['tropical', 40, '#2a6a3a'], collines: ['#3a7a4a', 5], sol: ['#7a5a32', '#4a3018'], herbes: ['#4a7a2a', '#6a9a3a'], brume: 'rgba(220,240,225,.4)' };
function secOdile() {
  return sectionAnimal({ sid: 's3', num: 3, prenom: 'Odile', espece: 'fourmi à mâchoires-piège  ·  Amérique tropicale  ·  bouche la plus rapide', ancre: 'fourmiP', decor: ['solforet', DEC_SOLFORET], X: 1050, Y: GSOL, S: 1.35, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => { const saut = fen(t, T.saut, T.saut + 1.4, .05), h = Math.sin(clamp((t - T.saut) / 1.2) * Math.PI) * 500 * saut; c.save(); c.translate(x, y - h); if (saut > 0) c.rotate((t - T.saut) * 12 * saut); fourmiPiege(c, 0, 0, s, { ...o, t, ouvert: 1 - Math.max(fen(t, T.clac, T.clac + .6, .02), fen(t, T.saut - .1, T.saut + .2, .02), o.act * etatOdile(t).ferme), marche: t * 2 }); c.restore(); },
    activite: (c, t, T, k) => activiteOdile(c, t, k),
    jeu: [['s3_00', 'train', 2, 'dort'], ['s3_02', 'parler', 1.6, 'clin'], ['s3_04', 'ouest', 1.6, 'fier']],
    gags: (C, T) => {
      T.clac = M('s3_01', 'clac'); T.saut = M('s3_03', 'propulse');
      son('clac', T.clac, .6); son('clac', T.saut - .05, .6); son('boing', T.saut, .5); SECOUSSES.push(T.clac);
      v(C, 's3_00', 'plat', '#d0ecd8', (c, d) => { const a = clamp(d / 1.2); fourmiPiege(c, 300, 360, .55, { ouvert: a, t: d }); lbl(c, Math.round(a * 180) + '°', 520, 100, 50, ROUGE); }, 'g', 'OUVERTES À 180°');
      v(C, 's3_00', 'train', '#e8e0d0', (c, d) => { plein(c, '#5a5a6a'); c.beginPath(); c.rect(0, 340, 640, 80); remplir(c); ecran(c, 470, 90, 'RETARD 20 MIN', '#ffb020'); fourmiPiege(c, 200, 360, .45, { ouvert: 1, t: d }); bonhomme(c, 400, 360, .38, { animal: 'chat', haut: '#4a6a9a', bas: '#3a3a4a', bouche: 'o', yeux: 'fermes' }); }, 'g', 'EN ATTENDANT LE TRAIN');
      v(C, 's3_01', 'poils', '#d0ecd8', (c, d) => { c.save(); c.translate(320, 220); c.scale(2.2, 2.2); c.translate(-100, 30); fourmiPiege(c, 0, 0, .6, { ouvert: 1, t: d }); c.restore(); c.strokeStyle = ROUGE; c.lineWidth = 5; c.beginPath(); c.arc(470, 190, 50 + Math.sin(d * 6) * 5, 0, 7); c.stroke(); lbl(c, 'DÉTENTE', 470, 290, 30, ROUGE); }, 'g', 'LES POILS-DÉTENTES');
      C.cpt(M('s3_01', 'ferment') - .1, 0, 230, ' KM/H', W * .3, 300, 150, 'fermeture des mâchoires', M('s3_01', 'peine') - .2);
      v(C, 's3_01', 'dix', '#1a1a1a', (c, d) => { lbl(c, '0,00013 s', 320, 160, 70, '#3aff6a', '#1a1a1a'); lbl(c, 'CHRONO', 320, 300, 30, '#888', '#1a1a1a'); }, 'g', 'UN DIX-MILLIÈME DE SECONDE');
      v(C, 's3_02', 'clignes', '#fff4e0', (c, d) => { const cl = Math.min(1, d / 2.5); c.save(); c.translate(180, 210); plein(c, '#fff'); c.beginPath(); c.ellipse(0, 0, 110, 70, 0, 0, 7); remplir(c); rond(c, 0, 0, 40, '#5a3a2a'); c.fillStyle = '#f0c8a0'; c.fillRect(-110, -70, 220, 140 * Math.sin(cl * Math.PI)); c.restore(); const n = Math.floor(cl * 400); lbl(c, n + ' CLACS', 470, 210, 50, ROUGE); }, 'g', 'PENDANT UN CLIGNEMENT');
      v(C, 's3_03', 'sol', '#d0ecd8', (c, d) => { vsol(c, 330, '#7a5a32'); const k = clamp((d - .6) / 1.4), h = Math.sin(k * Math.PI) * 260; c.save(); c.translate(320, 330 - h); c.rotate(k * 12); fourmiPiege(c, 0, 0, .28, { ouvert: k > 0 ? 0 : 1, t: d }); c.restore(); if (d > .5 && d < .9) lbl(c, 'CLAC !', 320, 380, 34, ROUGE, '#fff'); }, 'g', 'ÉJECTION PAR LES DENTS');
      C.tam(M('s3_03', 'dents'), 'SIÈGE ÉJECTABLE', W * .7, H * .3, F('s3_03') + .6, '#e0702a');
      v(C, 's3_04', '50', '#2a2a2a', (c, d) => { plein(c, '#3a3a3a'); c.beginPath(); c.roundRect(160, 120, 260, 170, 20); remplir(c); rond(c, 470, 205, 70, '#5a5a5a'); rond(c, 470, 205, 40, '#1a2a4a'); rond(c, 280, 100, 30, ROUGE); lbl(c, '50 000 IMAGES / S', 320, 360, 34, '#fff', '#2a2a2a'); }, 'g', 'IL A FALLU UNE CAMÉRA SPÉCIALE');
      v(C, 's3_04', 'parachute', '#bfe4ff', (c, d) => { ciel(c); const y = 100 + (d * 40) % 200; plein(c, ROUGE); c.beginPath(); c.ellipse(320, y - 80, 110, 60, 0, Math.PI, 0); remplir(c); c.strokeStyle = BRUN; c.lineWidth = 3; for (const dx of [-100, 0, 100]) { c.beginPath(); c.moveTo(320 + dx, y - 80); c.lineTo(320, y + 20); c.stroke(); } fourmiPiege(c, 320, y + 60, .18, { ouvert: 1, t: d }); }, 'g', 'LE PARACHUTE LE PLUS ÉTRANGE');
    },
    fiche: { prenom: 'ODILE', vitesse: '230 KM/H (MÂCHOIRES)', tampon: 'EXCÈS DE MÂCHOIRE', couleur: '#e0702a' },
  });
}

// ===================================================================== 2. MARTINE, le martinet noir
const DEC_VILLE_CIEL = { ciel: ['#5aa0e0', '#f8d8b0'], horizon: 820, ville: '#8a7a8a', sol: ['#9a8a7a', '#6a5a4a'] };
function secMartine() {
  return sectionAnimal({ sid: 's2', num: 2, prenom: 'Martine', espece: 'martinet noir  ·  ciel de tes vacances  ·  10 mois sans se poser', ancre: 'martinet', decor: ['villeciel', DEC_VILLE_CIEL], X: 1100, Y: 460, S: 1.05, cote: 'g', ambiance: 'vent',
    dessin: (c, x, y, s, o, t, T) => martinet(c, x + Math.sin(t * .9) * 60, y + Math.sin(t * 1.4) * 40, s, { ...o, t, bat: 1, bouche: Math.max(fen(t, T.crie, T.crie + 2, .1) * (Math.sin(t * 12) > 0 ? 1 : 0), o.act * etatMartine(t).bouche), masque: fen(t, T.dort, T.dort + 3, .3) }),
    activite: (c, t, T, k) => activiteMartine(c, t, k),
    monde: (c, t) => { for (let i = 0; i < 5; i++) { const a = t * .4 + i * 1.3; martinet(c, 600 + ((a * 300) % 1600), 300 + Math.sin(a * 2) * 120, .3, { t: t + i, bat: 1 }); } },
    jeu: [['s2_00', 'style', 1.6, 'fier'], ['s2_03', 'adresse', 1.6, 'fier'], ['s2_04', 'nulle', 1.4, 'boude']],
    gags: (C, T) => {
      T.crie = M('s2_00', 'crier'); T.dort = M('s2_03', 'dort');
      v(C, 's2_00', 'hurle', '#1a2a5a', (c, d) => { plein(c, '#d8c8b0'); c.beginPath(); c.rect(0, 0, 640, 420); remplir(c); plein(c, '#2a3a6a'); c.beginPath(); c.roundRect(170, 60, 300, 260, 6); remplir(c); for (let i = 0; i < 4; i++) martinet(c, 220 + ((d * 200 + i * 80) % 300), 140 + (i % 2) * 70, .16, { t: d + i, bouche: 1 }); bonhomme(c, 320, 420, .5, { animal: 'chat', haut: '#e8e8f0', bas: '#e8e8f0', yeux: 'ronds', cheveux: 1, bouche: 'grand' }); lbl(c, '21:00', 560, 60, 30, '#fff', '#2a3a6a'); lbl(c, 'SRIIII', 320, 30, 30, ROUGE); }, 'g', 'SOUS TA FENÊTRE');
      v(C, 's2_01', 'pique', '#bfe4ff', (c, d) => { ciel(c); martinet(c, 200 + (d * 160) % 460, 200, .3, { t: d, bat: 1 }); for (let i = 0; i < 4; i++) { c.strokeStyle = 'rgba(255,255,255,.7)'; c.lineWidth = 5; c.beginPath(); c.moveTo(80 + (d * 160) % 460, 180 + i * 14); c.lineTo(160 + (d * 160) % 460, 180 + i * 14); c.stroke(); } OK(c, 560, 340, 30, pop(d, 1)); lbl(c, 'VOL BATTU', 200, 360, 30); }, 'g', 'SANS TOMBER, JUSTE EN BATTANT');
      C.cpt(M('s2_01', 'plus') - .1, 0, 111, ' KM/H', W * .3, 300, 150, 'en battant des ailes', F('s2_01') + .3);
      v(C, 's2_02', 'balise', '#bfe4ff', (c, d) => { ciel(c); martinet(c, 320, 210, .55, { t: d }); plein(c, '#3a3a3a'); c.beginPath(); c.roundRect(300, 240, 40, 22, 4); remplir(c); rond(c, 330, 251, 4, Math.sin(d * 8) > 0 ? '#3aff6a' : '#1a5a2a'); }, 'g', 'UNE MINI-BALISE');
      v(C, 's2_02', 'affilee', '#fff', (c, d) => { const n = Math.min(10, Math.floor(d * 4)); const mois = ['AOÛT', 'SEPT', 'OCT', 'NOV', 'DÉC', 'JANV', 'FÉV', 'MARS', 'AVR', 'MAI']; for (let i = 0; i < 10; i++) { const x = 70 + (i % 5) * 125, y = 100 + Math.floor(i / 5) * 160; plein(c, '#fff'); c.beginPath(); c.rect(x - 50, y - 50, 100, 110); remplir(c); c.fillStyle = ROUGE; c.fillRect(x - 50, y - 50, 100, 26); lbl(c, mois[i], x, y - 37, 16, '#fff', ROUGE); if (i < n) martinet(c, x, y + 20, .1, { t: d }); } }, 'g', '10 MOIS EN L\'AIR');
      C.tam(M('s2_02', 'poser'), 'JAMAIS POSÉE', W * .7, H * .3, F('s2_02') + .6, '#1a6ab0');
      C.lst(M('s2_03', 'mange') - .1, [['MANGER', M('s2_03', 'mange'), true], ['BOIRE', M('s2_03', 'boit'), true], ['DORMIR', M('s2_03', 'dort'), true]], W - 520, 170, 'EN VOL, MARTINE PEUT…', M('s2_03', 'adresse') - .2);
      v(C, 's2_03', 'abonnement', '#bfe4ff', (c, d) => { ciel(c); c.save(); c.translate(320, 210); c.rotate(-.05); plein(c, '#fff'); c.beginPath(); c.roundRect(-200, -110, 400, 220, 16); remplir(c); c.fillStyle = '#1a6ab0'; c.fillRect(-200, -110, 400, 50); lbl(c, 'PASS CIEL ILLIMITÉ', 0, -85, 28, '#fff', '#1a6ab0'); martinet(c, -110, 30, .2, { t: d }); lbl(c, 'MARTINE', 60, 10, 32); lbl(c, 'VALABLE : À VIE', 60, 60, 20); c.restore(); }, 'g', null);
      v(C, 's2_04', 'pattes', '#d8c8b0', (c, d) => { vsol(c, 330, '#9a8a7a'); c.save(); c.translate(320, 320); c.rotate(Math.sin(d * 5) * .3); martinet(c, 0, -30, .45, { t: d, ailes: 0, bat: 0 }); c.restore(); lbl(c, 'PAS À PAS…', 320, 70, 34); emo(c, 'sueur', 360, 230, 50, d); }, 'g', 'PAR TERRE : CATASTROPHE');
      v(C, 's2_04', 'toit', '#d8c8b0', (c, d) => { plein(c, '#a04a3a'); c.beginPath(); c.moveTo(60, 200); c.lineTo(320, 60); c.lineTo(580, 200); c.closePath(); remplir(c); plein(c, '#e8dcc0'); c.beginPath(); c.rect(100, 200, 440, 220); remplir(c); plein(c, '#c8b890'); c.beginPath(); c.ellipse(440, 215, 40, 16, 0, 0, 7); remplir(c); martinet(c, 440, 205, .14, { t: d, ailes: 0, bat: 0 }); }, 'g', 'LE NID : SOUS UN TOIT');
      v(C, 's2_05', 'velo', '#e8f4ff', (c, d) => { vsol(c, 330, '#8ac060'); const k = clamp(d / 1.2); c.save(); c.translate(80 + k * 200, 300); c.rotate(k >= 1 ? 1.2 : 0); bonhomme(c, 0, 30, .3, { animal: 'renard', haut: '#e0a020', bas: '#3a5a8a', yeux: k >= 1 ? 'ronds' : 'ouverts', bouche: k >= 1 ? 'grand' : 'sourire' }); c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.arc(-30, 30, 22, 0, 7); c.arc(30, 30, 22, 0, 7); c.stroke(); c.restore(); if (k >= 1) lbl(c, '3 MÈTRES', 300, 80, 40, ROUGE); martinet(c, 520, 120, .2, { t: d }); }, 'g', 'MOI, AU VÉLO');
    },
    fiche: { prenom: 'MARTINE', vitesse: '111 KM/H', tampon: 'SANS ADRESSE FIXE', couleur: '#1a6ab0' },
  });
}

// ===================================================================== 1. FRÉDÉRIC, le faucon pèlerin
const DEC_TOURS = { ciel: ['#4a90d8', '#e8f4ff'], horizon: 880, ville: '#7a8aa0', sol: ['#8a8a92', '#5a5a62'] };
function secFrederic() {
  return sectionAnimal({ sid: 's1', num: 1, prenom: 'Frédéric', espece: 'faucon pèlerin  ·  partout sauf en Antarctique  ·  le plus rapide du monde', ancre: 'faucon', decor: ['tours', DEC_TOURS], X: 1200, Y: 640, S: 1.0, cote: 'g', ambiance: 'vent',
    dessin: (c, x, y, s, o, t, T) => { const pq = fen(t, T.pique, T.pique + 3.5, .3), dy = pq > 0 ? ((t - T.pique) * 900) % 1600 - 900 : 0, F6 = etatFrederic(t), lib = o.act > .5 && pq <= 0; faucon(c, x, y + dy * pq + (lib ? F6.dy : 0), s, { ...o, t, pique: Math.max(pq, lib ? F6.pique : 0), membrane: fen(t, T.membrane, T.membrane + 2.5, .2) * (Math.sin(t * 6) > 0 ? 1 : 0), gonfle: fen(t, T.prenom, T.prenom + 3, .4) }); },
    activite: (c, t, T, k) => activiteFrederic(c, t, k),
    monde: (c, t) => { plein(c, '#a8a098'); c.beginPath(); c.rect(1050, 640, 380, 500); remplir(c); plein(c, '#8a8278'); c.beginPath(); c.rect(1020, 630, 440, 30); remplir(c); for (let i = 0; i < 3; i++) { c.fillStyle = '#4a5a7a'; c.beginPath(); c.roundRect(1100 + i * 110, 720, 60, 140, [30, 30, 0, 0]); c.fill(); } },
    jeu: [['s1_00', 'doute', 1.6, 'fier'], ['s1_02', 'depassait', 1.6, 'clin'], ['s1_04', 'disparaitre', 1.6, 'triste'], ['s1_04', 'revenus', 1.6, 'danse'], ['s1_05', 'diplome', 2, 'fier']],
    gags: (C, T) => {
      T.pique = M('s1_01', 'plie'); T.membrane = M('s1_03', 'paupiere');
      v(C, 's1_00', 'moustache', '#e8f4ff', (c, d) => { c.save(); c.translate(320, 230); c.scale(2.2, 2.2); c.translate(-70, 280); faucon(c, 0, 0, .9, { t: d, gonfle: 1, regard: [.4, 0] }); c.restore(); }, 'g', 'LA MOUSTACHE');
      v(C, 's1_00', 'continents', '#bfe4ff', (c, d) => { planete(c, 320, 220, 160, d * .3); for (let i = 0; i < 6; i++) { const a = d + i; c.save(); c.translate(320 + Math.cos(a) * 190, 220 + Math.sin(a) * 120); fauconVol(c, 0, 0, .12, d); c.restore(); } }, 'g', 'PARTOUT (SAUF L\'ANTARCTIQUE)');
      v(C, 's1_01', 'goutte', '#bfe4ff', (c, d) => { ciel(c); const k = (d * .5) % 1; faucon(c, 320, -80 + k * 560, .4, { pique: 1, t: d }); c.strokeStyle = '#5ab0f0'; c.lineWidth = 6; c.beginPath(); c.moveTo(540, 150); c.quadraticCurveTo(580, 230, 540, 260); c.quadraticCurveTo(500, 230, 540, 150); c.stroke(); lbl(c, '=', 470, 210, 40); }, 'g', 'EN FORME DE GOUTTE');
      C.cpt(M('s1_01', 'depasse') + .1, 0, 300, ' KM/H', W * .3, 300, 150, 'pendant le piqué', F('s1_01') + .4);
      v(C, 's1_02', 'parachutiste', '#bfe4ff', (c, d) => { ciel(c); const y = 140 + Math.sin(d) * 10; bonhomme(c, 200, y + 120, .4, { animal: 'loutre', haut: '#e0302a', bas: '#e0302a', lunettes: 1, brasG: 2.2, brasD: -2.2, bouche: 'o', yeux: 'ronds' }); faucon(c, 440, ((d * 300) % 600) - 100, .3, { pique: 1, t: d }); lbl(c, '?!', 200, 40, 50, ROUGE); }, 'g', 'IL DÉPASSE LE PARACHUTISTE');
      C.cpt(M('s1_02', 'record') + .1, 0, 389, ' KM/H', W * .3, 300, 160, 'RECORD MESURÉ', M('s1_02', 'faucon') + .4);
      v(C, 's1_03', 'narines', '#e8f4ff', (c, d) => { c.save(); c.translate(320, 210); plein(c, '#f0c040'); c.beginPath(); c.ellipse(0, 0, 160, 110, 0, 0, 7); remplir(c); plein(c, '#1a1a1a'); c.beginPath(); c.arc(0, 0, 40, 0, 7); remplir(c); plein(c, '#d8a020'); c.beginPath(); c.moveTo(-14, -26); c.lineTo(30, 0); c.lineTo(-14, 26); c.closePath(); remplir(c); c.restore(); for (let i = 0; i < 5; i++) { const q = (d * 1.5 + i / 5) % 1; c.strokeStyle = `rgba(90,160,240,${1 - q})`; c.lineWidth = 6; c.beginPath(); c.moveTo(600 - q * 260, 160 + i * 20); c.lineTo(640 - q * 260, 160 + i * 20); c.stroke(); } }, 'g', 'DES CÔNES ANTI-VENT');
      v(C, 's1_03', 'essuie', '#e8f4ff', (c, d) => { plein(c, '#fff'); c.beginPath(); c.ellipse(320, 200, 160, 110, 0, 0, 7); remplir(c); rond(c, 320, 200, 70, '#3a2a1a'); const k = (Math.sin(d * 4) + 1) / 2; c.fillStyle = 'rgba(200,230,255,.7)'; c.beginPath(); c.ellipse(320 - 160 + k * 160, 200, k * 160, 110, 0, 0, 7); c.fill(); lbl(c, 'ESSUIE-GLACE', 320, 370, 34, '#1a6ab0'); }, 'g', 'LA TROISIÈME PAUPIÈRE');
      C.tam(M('s1_03', 'chasse'), 'AVION DE CHASSE', W * .7, H * .3, F('s1_03') + .5, '#1a6ab0');
      v(C, 's1_04', 'coquille', '#f4ead8', (c, d) => { for (let i = 0; i < 3; i++) { const cr = pop(d, .6 + i * .4); oeuf(c, 180 + i * 140, 300, .9, '#e8c8a0', '#a06a3a'); if (cr > 0) { c.strokeStyle = BRUN; c.lineWidth = 4; c.beginPath(); c.moveTo(160 + i * 140, 250); c.lineTo(180 + i * 140, 270); c.lineTo(170 + i * 140, 290); c.lineTo(195 + i * 140, 300); c.stroke(); } } lbl(c, 'PESTICIDE', 320, 70, 36, ROUGE); }, 'g', 'DES COQUILLES TROP FINES');
      v(C, 's1_04', 'interdit', '#f4ead8', (c, d) => { flacon(c, 200, 380, .8, (c) => { c.fillStyle = '#8a8a3a'; c.fillRect(-110, -200, 220, 200); }); X(c, 200, 240, 140, pop(d, .3)); fauconVol(c, 470, 200 - Math.sin(d * 2) * 20, .35, d); OK(c, 470, 350, 30, pop(d, 1.2)); }, 'g', 'INTERDIT → LES FAUCONS REVIENNENT');
      v(C, 's1_04', 'gratte', '#bfe4ff', (c, d) => { ciel(c); plein(c, '#7a8aa0'); c.beginPath(); c.rect(260, 80, 140, 340); remplir(c); for (let i = 0; i < 8; i++) for (let j = 0; j < 3; j++) { c.fillStyle = '#bfe4ff'; c.fillRect(275 + j * 42, 100 + i * 38, 26, 24); } faucon(c, 300, 85, .2, { t: d }); }, 'g', 'VUE SUR LA VILLE');
      v(C, 's1_05', 'mur', '#e8dcc8', (c, d) => { plein(c, '#d8c8a8'); c.beginPath(); c.rect(0, 0, 640, 420); remplir(c); c.save(); c.translate(320, 210); c.rotate(-.03); plein(c, '#c89a3a'); c.beginPath(); c.rect(-170, -150, 340, 300); remplir(c); c.restore(); pv(c, 320, 200, .55, 'FRÉDÉRIC', '389 KM/H', -.03, null); }, 'g', 'ENCADRÉ COMME UN DIPLÔME');
      C.tam(M('s1_05', 'abandonne'), 'RADAR K.-O.', W * .7, H * .3, F('s1_05') + .4, ROUGE);
      C.add((c, t) => confettis(c, t, M('s1_05', 'diplome'), S_fin('s1')));
    },
    fiche: { prenom: 'FRÉDÉRIC', vitesse: '389 KM/H', tampon: 'RECORD DU MONDE', couleur: '#2a8a3a' },
  });
}

// ===================================================================== CONCLUSION : le mur des PV
function secConclusion() {
  return conclusionType({
    decor: ['brigade', { interieur: ['#d8dce8', '#b8bcc8'], sol: ['#8a8a9a', '#5a5a6a'] }],
    fond: (c, t) => { plein(c, '#d03a2a'); c.beginPath(); c.rect(0, 90, W, 130); remplir(c); titre(c, 'BRIGADE DES RECORDS', W / 2, 155, 70, { couleur: '#fff', contour: '#5a0e0a', ombre: false });
      const v = ['35', '93', '9', '230', '111', '389'];
      for (let i = 0; i < 6; i++) { const x = W / 2 + (i - 2.5) * 300; c.save(); c.translate(x, 420); c.rotate(i % 2 ? .04 : -.04); plein(c, '#fff'); c.beginPath(); c.rect(-110, -130, 220, 220); remplir(c); c.fillStyle = '#1a4ad0'; c.fillRect(-110, -130, 220, 44); lbl(c, 'PV', 0, -108, 26, '#fff', '#1a4ad0'); lbl(c, v[i], 0, -20, 64, ROUGE, '#fff'); lbl(c, 'KM/H', 0, 40, 26); c.restore(); } },
    dessins: [(c, x, y, s, t, o) => voilier(c, x, y - 60, .24 * s, o), (c, x, y, s, t, o) => guepard(c, x - 30, y, .26 * s, o), (c, x, y, s, t, o) => cicindele(c, x - 30, y, .38 * s, o), (c, x, y, s, t, o) => fourmiPiege(c, x - 40, y, .36 * s, o), (c, x, y, s, t, o) => martinet(c, x, y - 90, .3 * s, { ...o, bat: 1 }), (c, x, y, s, t, o) => faucon(c, x, y, .42 * s, o)],
    noms: ['Hugo', 'Gaston', 'Thibault', 'Odile', 'Martine', 'Frédéric'], y: 900, pas: 300, echelles: [1.2, 1.2, 1.2, 1.2, 1.2, 1.2],
    commentaire: 'Hugo. Le paquet de céréales l\'a dit.', tampon: 'PV POUR FAUSSE INFORMATION',
    gags: (C, T, S) => { C.tam(M('sconclusion_03', 'parents'), 'PROCHAINEMENT : LES PARENTS', W * .5, H * .42, S.fin, '#e0702a', -.06, 60); C.eti(M('sconclusion_03', 'papa'), 'UN PAPA ENCEINT ?!', W * .5, H * .54, S.fin); },
  });
}

monter({ s0: secOuverture(), s6: secHugo(), s5: secGaston(), s4: secThibault(), s3: secOdile(), s2: secMartine(), s1: secFrederic(), sconclusion: secConclusion() },
  { s6: ['N°6', 'HUGO'], s5: ['N°5', 'GASTON'], s4: ['N°4', 'THIBAULT'], s3: ['N°3', 'ODILE'], s2: ['N°2', 'MARTINE'], s1: ['N°1', 'FRÉDÉRIC'], sconclusion: ['', 'LE CLASSEMENT'] });
