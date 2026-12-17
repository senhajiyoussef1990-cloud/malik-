// Saison 2, épisode 7 « Les Colocataires » : l'Agence Super-Bêtes Colocation. Chaque gag est calé sur un mot de la narration (saison.js).
const TRANSITION = { couleur: ['#3ab08a', '#0e4a3a'], mot: 'COLOC', fin: 'BAIL SIGNÉ', bandeau: 'AGENCE SUPER-BÊTES COLOCATION · BAUX SIGNÉS SANS DISPUTE' };
const FICHE_S2 = { entete: 'CONTRAT DE COLOCATION', couleur: '#2a9a7a', champ: 'COLOCATAIRE', jauge: 'ENTENTE', tampon: 'COLOCS POUR LA VIE', tamponCouleur: '#2a8a6a' };
Object.assign(ANCRES, { piqueBoeuf: [66, -88, 30], poissonClown: [70, -14, 35], crabeBoxeur: [0, -136, 35], labre: [96, -10, 30], fourmiAcacia: [82, -70, 30], paresseux: [190, 198, 45] });
const contrat = (C, a, b, txt = 'COLOCS POUR LA VIE', x = W * .72, y = 380) => C.add((c, t) => { if (t < a - .3 || t > b) return; c.save(); c.translate(x, lerp(-260, y, easeOut((t - a) / .6))); c.rotate(-.05); plein(c, '#fffaf0'); c.beginPath(); c.rect(-150, -110, 300, 220); remplir(c); titre(c, 'CONTRAT', 0, -70, 30, { couleur: BRUN, contour: '#fffaf0', ombre: false }); c.strokeStyle = 'rgba(80,60,40,.4)'; c.lineWidth = 4; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(-110, -30 + i * 26); c.lineTo(110, -30 + i * 26); c.stroke(); } c.rotate(-.15); titre(c, txt, 0, 70, txt.length > 14 ? 22 : 30, { couleur: '#2a8a6a', contour: '#fffaf0', ombre: false }); c.restore(); });

// ===================================================================== OUVERTURE
function secOuverture() {
  const S = TL.S.s0, C = Calques();
  const T = { normal: M('s0_00', 'normaux'), vaisselle: M('s0_00', 'vaisselle'), tele: M('s0_00', 'tele'), yaourt: M('s0_00', 'yaourt'), mardi: M('s0_00', 'mardi'), paulin: M('s0_01', 'paulin'), centaines: M('s0_01', 'centaines'), poils: M('s0_01', 'poils'), lent: M('s0_01', 'lent'), presque: M('s0_02', 'presque'), bienvenue: M('s0_02', 'bienvenue') };
  C.eti(T.normal - .1, 'COLOCATAIRES NORMAUX', W * .5, 280, T.vaisselle);
  C.lst(T.vaisselle - .1, [['LA VAISSELLE', T.vaisselle, false], ['LA TÉLÉ', T.tele, false], ['LE DERNIER YAOURT', T.yaourt, false]], 1300, 220, 'SUJETS DE DISPUTE', T.mardi);
  C.tam(T.mardi, 'SILENCE DEPUIS MARDI', W * .5, H * .42, T.paulin - .6, '#6a6a7a', -.06, 50);
  C.cpt(T.centaines - .1, 0, 300, ' COLOCS', W * .3, 300, 130, 'dans ses poils', T.lent - .2);
  C.eti(T.presque - .1, 'ENFIN… PRESQUE TOUS', W * .5, 160, T.bienvenue - .2);
  C.add((c, t) => titreS2(c, t, T.bienvenue, S.fin, 7, 'LES COLOCATAIRES', '#8af0c8'), true);
  son('ding', T.normal, .4); son('verre', T.vaisselle, .5); son('pouf', T.tele, .4); son('tampon', T.mardi, .5); son('foret_jour', T.paulin - .5, .3); son('fanfare', T.bienvenue, .45);
  return (c, t) => {
    if (t < T.paulin - .5) {
      c.fillStyle = '#f0e0c0'; c.fillRect(0, 0, W, H); c.fillStyle = 'rgba(255,255,255,.3)'; for (let x = 0; x < W; x += 120) c.fillRect(x, 0, 60, 760); plein(c, '#b8a080'); c.beginPath(); c.rect(0, 760, W, 320); remplir(c);
      plein(c, '#f4f8ff'); c.beginPath(); c.roundRect(1450, 260, 260, 500, 16); remplir(c); plein(c, '#f4e060'); c.beginPath(); c.rect(1500, 330, 160, 90); remplir(c); titre(c, 'C\'EST MON', 1580, 360, 22, { couleur: BRUN, contour: '#f4e060', ombre: false }); titre(c, 'FROMAGE', 1580, 392, 22, { couleur: BRUN, contour: '#f4e060', ombre: false });
      plein(c, '#a07050'); c.beginPath(); c.rect(560, 640, 640, 40); remplir(c);
      for (let i = 0; i < 4; i++) { plein(c, '#fff'); c.beginPath(); c.ellipse(700 + i * 30, 630 - i * 14, 60, 14, 0, 0, 7); remplir(c); }
      if (t > T.tele - .2) tele(c, 1000, 560, .6, t);
      if (t > T.yaourt - .2) { plein(c, '#fff'); c.beginPath(); c.roundRect(870, 560, 50, 70, 8); remplir(c); }
      const fache = t > T.vaisselle - .3;
      bonhomme(c, 420, 920, .75, { animal: 'chat', haut: '#3a8ad8', bas: '#2a2a3a', bouche: fache ? 'o' : 'sourire', sourcils: fache ? 1 : 0 }); bonhomme(c, 1340, 920, .75, { animal: 'chat', haut: '#e0a020', bas: '#2a2a3a', bouche: fache ? 'o' : 'sourire', sourcils: fache ? 1 : 0 });
      if (fache && t < T.mardi) { emote(c, 'colere', 420, 560, 70, t, 1); emote(c, 'colere', 1340, 560, 70, t, 1); }
    } else {
      c.fillStyle = '#3a6a4a'; c.fillRect(0, 0, W, H); const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#5a8a5a'); g.addColorStop(1, '#2a4a2a'); c.fillStyle = g; c.fillRect(0, 0, W, H);
      plein(c, '#5a3a24'); c.beginPath(); c.rect(-20, 300, W + 40, 34); remplir(c);
      const z = clamp((t - T.poils) / 1.2); c.save(); c.translate(W / 2, 520); c.scale(1 + z * 1.2, 1 + z * 1.2); c.translate(-W / 2, -520); paresseux(c, 860, 316, 1.4, { t, vert: 1, papillons: clamp((t - T.centaines + .5) / 1), tourne: clamp((t - T.lent) / 2) }); c.restore();
    }
    C.dessine(c, t);
    noir(c, 1 - t / .6);
  };
}

// ===================================================================== 6. PIERRETTE, le pique-bœuf
const DEC_SAVANE_J = { ciel: ['#8ac8f0', '#f8f0d0'], horizon: 660, soleil: [1600, 200, 'rgba(255,240,170,.9)'], arbres: ['acacia', 6, '#6a7a3a'], collines: ['#c8b070', 3], sol: ['#c8a868', '#a08050'], herbes: ['#b8a050', '#c8b060'] };
const etatPierrette = (t) => { const [n, p] = cycle(t, 6); return { pique: p < .7 ? 1 : 0, saut: fen(p, .75, .95, .04) }; };
function secPierrette() {
  const BX = 860;
  return sectionAnimal({ sid: 's6', num: 6, prenom: 'Pierrette', espece: 'pique-bœuf  ·  savanes d\'Afrique  ·  colocataire : un buffle', ancre: 'piqueBoeuf', decor: ['savanej', DEC_SAVANE_J], X: 900, Y: GSOL - 300, S: 1.2, cote: 'g', ambiance: 'savane',
    dessin: (c, x, y, s, o, t, T) => { const E = etatPierrette(t), a = o.act, al = fen(t, T.alarme, T.alarme + 3, .2) > .5; if (al) { piqueBoeuf(c, x + (t - T.alarme) * 200, y - (t - T.alarme) * 160, s, { ...o, t, vol: 1, crie: 1 }); return; } const pos = fen(t, T.corne, S_fin('s6') + 1, .3) > .5 ? [1180, GSOL - 400] : [x + Math.sin(t * .5) * 120 * a, y]; piqueBoeuf(c, pos[0], pos[1] - E.saut * a * 30, s, { ...o, t, pique: Math.max(a * E.pique, fen(t, T.tiques, T.tiques + 6, .3), fen(t, T.plaie, T.plaie + 4, .3)) }); },
    avant: (c, t, T) => { if (t > T.lion - .3 && t < T.lion + 6) lion(c, 1700, GSOL + 20, .5, t); },
    monde: (c, t, T) => { buffle(c, BX, GSOL, 1.05, { t, tete: fen(t, T.alarme + .5, T.alarme + 5, .3), grimace: fen(t, T.plaie, T.plaie + 4, .2) }); if (t > T.tiques - .3 && t < T.tiques + 6) { const n = Math.floor(clamp((t - T.tiques) / 5) * 8); for (let i = n; i < 8; i++) tique(c, BX - 200 + i * 50, GSOL - 400 + (i % 2) * 20, 1.4); } },
    jeu: [['s6_00', 'rhinoceros', 1.6, 'fier'], ['s6_03', 'peu', 1.6, 'clin']],
    gags: (C, T) => {
      T.tiques = M('s6_01', 'tiques'); T.alarme = M('s6_02', 'crie'); T.lion = M('s6_02', 'colocataire'); T.plaie = M('s6_03', 'plaie'); T.corne = M('s6_04', 'compliquee');
      C.cpt(M0('s6_00', 'huit') - .2, 0, 800, ' KG', W * .3, 300, 130, 'de colocataire', M0('s6_00', 'oreille'));
      C.cpt(M('s6_01', 'dizaines') - .1, 0, 100, ' TIQUES', W * .3, 300, 130, 'par jour (et plus)', M('s6_01', 'buffle'));
      C.lst(M('s6_01', 'nettoyage') - .1, [['BUFFLE : LAVÉ GRATIS', M('s6_01', 'nettoyage'), true], ['PIERRETTE : NOURRIE', M('s6_01', 'ambulant'), true]], 1250, 220, 'LE CONTRAT', F('s6_01') + .3);
      v(C, 's6_02', 'fumee', '#f4ecd8', (c, d) => { plein(c, '#fff'); c.beginPath(); c.arc(320, 200, 110, 0, 7); remplir(c); rond(c, 320, 200, 30, Math.sin(d * 8) > 0 ? ROUGE : '#8a2a2a'); lbl(c, 'BIP ! BIP !', 320, 380, 40, ROUGE); }, 'g', 'LE DÉTECTEUR DE FUMÉE DE LA SAVANE');
      v(C, 's6_03', 'frigo', '#f4ecd8', (c, d) => { plein(c, '#f4f8ff'); c.beginPath(); c.roundRect(200, 60, 240, 340, 16); remplir(c); piqueBoeuf(c, 340, 260, .7, { t: d, pique: 1 }); lbl(c, '« JUSTE UN PEU »', 320, 420, 30, ROUGE); }, 'g', 'ELLE PIQUE DANS LE FRIGO');
      contrat(C, M('s6_04', 'tient') + .1, S_fin('s6'), 'COLOCS POUR LA VIE ?');
    },
    fiche: { prenom: 'PIERRETTE', ligne: 'UN BUFFLE', val: .5 },
  });
}

// ===================================================================== 5. CLÉMENT, le poisson-clown
const DEC_RECIF2 = { mer: ['#3ab0d8', '#0e5a8a'], sol: ['#f0e0b0', '#d0b880'], coraux: 1 };
function secClement() {
  const AX = 900, AY = GSOL;
  return sectionAnimal({ sid: 's5', num: 5, prenom: 'Clément', espece: 'poisson-clown  ·  récifs de corail  ·  colocataire : une anémone', ancre: 'poissonClown', decor: ['recif2', DEC_RECIF2], X: 900, Y: 540, S: 1.3, cote: 'g', ambiance: 'ocean',
    dessin: (c, x, y, s, o, t, T) => { const a = o.act, ch = fen(t, T.chasse, T.chasse + 4, .3); const dx = a ? Math.sin(t * .9) * 160 : ch ? Math.sin((t - T.chasse) * 2) * 400 : 0, dy = a ? Math.sin(t * 1.7) * 60 : 0; poissonClown(c, x + dx, y + dy, s, { ...o, t }); },
    monde: (c, t, T) => { anemone(c, AX, AY, 1.5, t, '#c86ab0', fen(t, T.pique, T.pique + 3, .2)); if (t > T.pique - .3 && t < T.pique + 3) { const u = clamp((t - T.pique) / 3); poissonFin(c, 1500 - u * 300, 520 + (u > .4 ? (u - .4) * 400 : 0), 1.6, u > .4 ? Math.PI * .6 : Math.PI, '#e8d040'); if (u > .4) emote(c, 'etoiles', 1500 - u * 300, 420, 60, t, 1); }
      if (t > T.chasse - .3 && t < T.chasse + 4) { const u = clamp((t - T.chasse) / 4); poissonFin(c, 1200 + u * 900, 420, 1.5, 0, '#f4f4f4'); }
      if (t > T.famille - .3 && t < T.femelle + 6) { const fem = t > T.femelle; poissonClown(c, 620, 300, fem ? 0 : .9, { t, grand: 1 }); poissonClown(c, 1250, 330, fem ? .9 : .7, { t: t + 1, grand: fem ? 1 : 0 }); for (let i = 0; i < 3; i++) poissonClown(c, 1350 + i * 110, 470 + i * 30, .4, { t: t + i }); } },
    jeu: [['s5_00', 'maison', 1.6, 'fier'], ['s5_02', 'honnete', 1.6, 'oui']],
    gags: (C, T) => {
      T.pique = M('s5_01', 'touche'); T.chasse = M('s5_02', 'chasse'); T.famille = M('s5_03', 'males'); T.femelle = M('s5_03', 'disparait');
      v(C, 's5_00', 'film', '#1a1a2a', (c, d) => { tele(c, 320, 230, 1.2, d); poissonClown(c, 320, 210, .5, { t: d }); emo(c, '?', 470, 110, 50, d); }, 'g', 'LA STAR D\'UN FILM');
      v(C, 's5_01', 'harpons', '#0e5a8a', (c, d) => { c.strokeStyle = '#fff'; c.lineWidth = 6; for (let i = 0; i < 5; i++) { const k = clamp((d - i * .2) / .4); c.beginPath(); c.moveTo(100, 100 + i * 60); c.lineTo(100 + k * 300, 100 + i * 60); c.stroke(); c.beginPath(); c.moveTo(100 + k * 300, 100 + i * 60); c.lineTo(90 + k * 300, 90 + i * 60); c.stroke(); } }, 'g', 'DES PETITS HARPONS VENIMEUX');
      v(C, 's5_01', 'creme', '#bfe4ff', (c, d) => { plein(c, '#f4f8ff'); c.beginPath(); c.roundRect(120, 140, 160, 220, 20); remplir(c); lbl(c, 'CRÈME', 200, 250, 30, '#3a8ad8'); poissonClown(c, 450, 250, .7, { t: d }); c.fillStyle = 'rgba(255,255,255,.4)'; c.beginPath(); c.ellipse(450, 250, 110, 80, 0, 0, 7); c.fill(); }, 'g', 'UNE CRÈME PROTECTRICE');
      v(C, 's5_01', 'alarme', '#f4ecd8', (c, d) => { plein(c, '#e8e8f0'); c.beginPath(); c.roundRect(200, 100, 240, 280, 16); remplir(c); for (let i = 0; i < 9; i++) { plein(c, '#fff'); c.beginPath(); c.roundRect(230 + (i % 3) * 66, 150 + Math.floor(i / 3) * 66, 50, 50, 8); remplir(c); lbl(c, String(i + 1), 255 + (i % 3) * 66, 175 + Math.floor(i / 3) * 66, 26); } }, 'g', 'IL A LE CODE DE L\'ALARME');
      C.lst(M('s5_02', 'chasse') - .1, [['SÉCURITÉ', M('s5_02', 'chasse'), true], ['MÉNAGE', M('s5_02', 'nettoie'), true], ['AÉRATION', M('s5_02', 'circuler'), true]], 1300, 220, 'CLÉMENT PAIE SON LOYER', F('s5_02') + .3);
      v(C, 's5_03', 'hollywood', '#2a1a4a', (c, d) => { lbl(c, 'HOLLYWOOD', 320, 140, 60, JAUNE, '#2a1a4a'); for (let i = 0; i < 5; i++) etoile(c, 120 + i * 100, 280, 24, JAUNE); }, 'g', 'UN PEU ARRANGÉ');
      contrat(C, M('s5_04', 'ocean') + .2, S_fin('s5'));
    },
    fiche: { prenom: 'CLÉMENT', ligne: 'UNE ANÉMONE\nDE MER', val: .85 },
  });
}

// ===================================================================== 4. BOBBY, le crabe boxeur
function secBobby() {
  return sectionAnimal({ sid: 's4', num: 4, prenom: 'Bobby', espece: 'crabe boxeur  ·  récifs de l\'océan Indien  ·  colocataires : deux petites anémones', ancre: 'crabeBoxeur', decor: ['recif2', DEC_RECIF2], X: 860, Y: GSOL, S: 1.8, cote: 'g', ambiance: 'ocean',
    dessin: (c, x, y, s, o, t, T) => { const seule = t > T.perd && t < T.coupe + 1.5; crabeBoxeur(c, x, y, s, { ...o, t, boxe: Math.max(o.act, fen(t, T.agite, T.agite + 5, .3), fen(t, T.fidele, S_fin('s4') + 1, .3)), frotte: fen(t, T.frotte, T.frotte + 6, .3), seule }); },
    monde: (c, t, T) => { if (t > T.agite - .5 && t < T.agite + 5) { const u = clamp((t - T.agite + .5) / 5); const fuit = u > .5; poissonFin(c, fuit ? 1300 + (u - .5) * 1400 : 1700 - u * 800, 520, 2, fuit ? 0 : Math.PI, '#e8a040'); if (fuit) emote(c, 'etoiles', 1300 + (u - .5) * 1400, 420, 60, t, 1); }
      if (t > T.frotte - .3 && t < T.frotte + 6) for (let i = 0; i < 12; i++) rond(c, 560 + i * 50, GSOL + 10 + (i % 2) * 8, 5, '#c8a070');
      if (t > T.coupe && t < T.coupe + 4) { const k = clamp((t - T.coupe) / 1.5); c.save(); c.translate(1400, 420); for (const sg of [-1, 1]) { c.save(); c.translate(sg * k * 60, 0); for (let i = 0; i < 6; i++) { const a = (sg < 0 ? Math.PI / 2 : -Math.PI / 2) + i / 6 * Math.PI; c.strokeStyle = '#f8f0f8'; c.lineWidth = 6; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(a) * 60, Math.sin(a) * 60); c.stroke(); } c.restore(); } c.restore(); } },
    jeu: [['s4_00', 'pince', 1.6, 'fier'], ['s4_04', 'litteralement', 1.6, 'clin']],
    gags: (C, T) => {
      T.agite = M('s4_01', 'agite'); T.frotte = M('s4_02', 'frotte'); T.perd = M('s4_03', 'perd'); T.coupe = M('s4_03', 'dechire'); T.fidele = M('s4_04', 'fidele');
      v0(C, 's4_00', 'pompons', '#f8e0f0', (c, d) => { for (const x of [200, 440]) { for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2 + d; c.strokeStyle = '#e04a8a'; c.lineWidth = 8; c.beginPath(); c.moveTo(x, 220); c.lineTo(x + Math.cos(a) * 80, 220 + Math.sin(a) * 80); c.stroke(); } } lbl(c, 'POM-POM ?', 320, 400, 40, '#e04a8a'); }, 'g', 'DES POMPONS ?');
      v0(C, 's4_00', 'armes', '#f4ecd8', (c, d) => { crabeBoxeur(c, 320, 400, 1.6, { t: d, boxe: 1 }); }, 'g', 'NON : DES ARMES');
      v(C, 's4_00', 'monnaie', '#f4ecd8', (c, d) => { rond(c, 320, 260, 140, '#d8b040'); crabeBoxeur(c, 320, 330, .9, { t: d }); }, 'g', 'GRAND COMME UNE PIÈCE');
      v(C, 's4_01', 'boxeur', '#2a2a3a', (c, d) => { plein(c, '#c03a3a'); c.beginPath(); c.rect(60, 300, 520, 20); remplir(c); for (const x of [80, 560]) { c.strokeStyle = '#fff'; c.lineWidth = 8; c.beginPath(); c.moveTo(x, 80); c.lineTo(x, 320); c.stroke(); } crabeBoxeur(c, 320, 300, .9, { t: d, boxe: 1 }); }, 'g', 'IL FRAPPE AVEC SES COLOCS');
      v(C, 's4_02', 'fourchettes', '#f4ecd8', (c, d) => { c.strokeStyle = '#8a8a90'; c.lineWidth = 12; c.beginPath(); c.moveTo(200, 400); c.lineTo(200, 200); c.stroke(); for (let i = -1; i <= 1; i++) { c.beginPath(); c.moveTo(200 + i * 20, 200); c.lineTo(200 + i * 20, 120); c.stroke(); } lbl(c, '=', 320, 260, 60); for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2; c.strokeStyle = '#e04a8a'; c.lineWidth = 6; c.beginPath(); c.moveTo(450, 240); c.lineTo(450 + Math.cos(a) * 60, 240 + Math.sin(a) * 60); c.stroke(); } }, 'g', 'DES GANTS-FOURCHETTES');
      v(C, 's4_02', 'taxi', '#f4ecd8', (c, d) => { voiture(c, 320, 330, .9, d, false); plein(c, '#f4d020'); c.beginPath(); c.rect(260, 150, 120, 40); remplir(c); lbl(c, 'TAXI', 320, 170, 28); }, 'g', 'UN TAXI GRATUIT');
      C.tam(M('s4_03', 'fabrique'), 'COPIER-COLLER', W * .62, H * .38, F('s4_03') + .4, '#3a8ad8');
      contrat(C, T.fidele + .2, S_fin('s4'));
    },
    fiche: { prenom: 'BOBBY', ligne: 'DEUX PETITES\nANÉMONES', val: .9 },
  });
}

// ===================================================================== 3. LOLA, le labre nettoyeur
function secLola() {
  return sectionAnimal({ sid: 's3', num: 3, prenom: 'Lola', espece: 'labre nettoyeur  ·  récifs de corail  ·  colocataires : tout le récif', ancre: 'labre', decor: ['recif2', DEC_RECIF2], X: 1240, Y: 520, S: 1.4, cote: 'g', ambiance: 'ocean',
    dessin: (c, x, y, s, o, t, T) => { const mo = fen(t, T.croque, T.croque + 1, .1), ms = fen(t, T.massage, T.massage + 3, .2); const dans = fen(t, T.bouche0, T.bouche0 + 4, .4); labre(c, x - dans * 280 + ms * Math.sin(t * 10) * 10, y + dans * 10, s, { ...o, t, danse: Math.max(o.act, fen(t, T.station, T.station + 6, .3)), mord: mo > .5, tache: fen(t, T.miroir, S_fin('s3'), .3) }); },
    monde: (c, t, T) => { plein(c, '#a08a6a'); c.beginPath(); c.ellipse(1300, GSOL + 20, 300, 160, 0, Math.PI, 0); remplir(c); const mer = t < T.miroir - 1; if (mer) merou(c, 700, 500, 1, { t, gueule: fen(t, T.bouche0 - .5, T.bouche0 + 5, .4) || fen(t, T.station + 1, T.croque, .4), sursaut: fen(t, T.croque, T.croque + 1.2, .1) });
      if (t > T.queue - .3 && t < T.queue + 8) { for (let i = 0; i < 3; i++) { const x = 1700 + i * 180; [() => merou(c, x, 260, .3, { t }), () => tortue(c, x, 270, .6, t), () => { c.save(); c.translate(x, 260); c.scale(.5, .5); plein(c, '#7a8a9a'); c.beginPath(); c.ellipse(0, 0, 140, 40, 0, 0, 7); remplir(c); c.restore(); }][i](); } }
      if (t > T.miroir - .5) { plein(c, '#c8e0f0'); c.beginPath(); c.roundRect(1560, 300, 200, 300, 16); remplir(c); c.save(); c.beginPath(); c.rect(1570, 310, 180, 280); c.clip(); c.translate(1660, 460); c.scale(-1, 1); labre(c, 0, 0, .9, { t, tache: 1 }); c.restore(); } },
    jeu: [['s3_00', 'recif', 1.6, 'fier'], ['s3_02', 'malade', 1.6, 'oui'], ['s3_05', 'parasites', 1.6, 'clin']],
    gags: (C, T) => {
      T.bouche0 = M0('s3_00', 'entrer'); T.station = M('s3_01', 'station'); T.queue = M('s3_01', 'queue'); T.croque = M('s3_03', 'croque'); T.massage = M('s3_03', 'massage'); T.miroir = M('s3_04', 'miroir');
      v(C, 's3_00', 'beaute', '#f8e0f0', (c, d) => { plein(c, '#fff'); c.beginPath(); c.roundRect(120, 100, 400, 200, 20); remplir(c); lbl(c, 'SALON LOLA', 320, 160, 40, '#e04a8a'); lbl(c, 'OUVERT 24/24', 320, 240, 30, '#2a8a3a'); }, 'g', 'LE SALON DE BEAUTÉ DU RÉCIF');
      v(C, 's3_01', 'requin', '#3ab0d8', (c, d) => { c.save(); c.translate(320, 240); plein(c, '#7a8a9a'); c.beginPath(); c.ellipse(0, 0, 200, 60, 0, 0, 7); remplir(c); c.beginPath(); c.moveTo(-20, -50); c.lineTo(20, -130); c.lineTo(60, -50); c.closePath(); remplir(c); oeil(c, 140, -10, 12, { iris: '#1a1008', trait: T2, paupiere: '#7a8a9a' }); c.restore(); lbl(c, 'TICKET N° 47', 320, 400, 34, '#fff', '#3ab0d8'); }, 'g', 'UN REQUIN QUI ATTEND POLIMENT');
      C.cpt(M('s3_02', 'milliers') - .1, 0, 1000, ' CLIENTS', W * .3, 300, 130, 'par jour (et plus)', M('s3_02', 'enleve'));
      v(C, 's3_02', 'medecin', '#f4ecd8', (c, d) => { plein(c, '#fff'); c.beginPath(); c.rect(220, 100, 200, 200); remplir(c); c.fillStyle = ROUGE; c.fillRect(300, 130, 40, 140); c.fillRect(250, 180, 140, 40); }, 'g', 'LE MÉDECIN DE QUARTIER');
      C.tam(M('s3_03', 'mord'), 'ELLE MORD…', W * .4, H * .34, M('s3_03', 'masse') - .1, ROUGE, -.06, 50);
      C.tam(M('s3_03', 'masse'), '…PUIS ELLE MASSE', W * .4, H * .34, F('s3_03') + .5, '#2a8a6a', .04, 50);
      contrat(C, M('s3_05', 'pourboire') + .1, S_fin('s3'));
    },
    fiche: { prenom: 'LOLA', ligne: 'TOUS LES POISSONS\nDU RÉCIF', val: .8 },
  });
}

// ===================================================================== 2. AGATHE, la fourmi de l'acacia
const DEC_SAV_CA = { ciel: ['#8ac8f0', '#f8f0d0'], horizon: 680, soleil: [1600, 180, 'rgba(255,240,170,.9)'], arbres: ['acacia', 5, '#6a8a3a'], collines: ['#b8b070', 3], sol: ['#b8a060', '#8a7840'], herbes: ['#a89a50', '#b8a860'] };
function secAgathe() {
  return sectionAnimal({ sid: 's2', num: 2, prenom: 'Agathe', espece: 'fourmi de l\'acacia  ·  Amérique centrale  ·  colocataire : un arbre épineux', ancre: 'fourmiAcacia', decor: ['savca', DEC_SAV_CA], X: 760, Y: GSOL, S: 1.6, cote: 'g', ambiance: 'prairie',
    dessin: (c, x, y, s, o, t, T) => { const at = Math.max(fen(t, T.chenille, T.jardin + 2, .3)), porte = fen(t, T.grains, T.grains + 6, .3) > .5; fourmiAcacia(c, x + (o.act ? Math.sin(t * .8) * 200 : 0), y, s, { ...o, t, marche: o.act || porte ? t * 10 : 0, attaque: at > .5 ? Math.abs(Math.sin(t * 6)) : 0, casque: fen(t, T.armes - 3, S_fin('s2') + 1, .3), porte }); },
    monde: (c, t, T) => { acacia(c, 1300, GSOL, 1.5, t); for (let i = 0; i < 6; i++) { const u = (t * .2 + i / 6) % 1; fourmiAcacia(c, 1300 + Math.sin(u * 20) * 8, GSOL - u * 560, .35, { t }); }
      const ch = fen(t, T.chenille, T.chenille + 3, .2); if (ch) { const fuit = t > T.chenille + 1.5; chenille(c, fuit ? 1100 - (t - T.chenille - 1.5) * 600 : 1150, GSOL - 400, 1, t); }
      if (t > T.brouter - .3 && t < T.brouter + 3) { const u = clamp((t - T.brouter) / 3), fuit = u > .5; c.save(); c.translate(fuit ? 1700 + (u - .5) * 1200 : 1800 - u * 100, GSOL); if (fuit) c.scale(-1, 1); bonhomme(c, 0, 0, .7, { animal: 'cochon', haut: '#a0a0a0', bas: '#6a6a6a', yeux: fuit ? 'ronds' : 'ouverts', bouche: fuit ? 'o' : 'sourire', jambes: t * 10 }); c.restore(); if (fuit) emote(c, 'eclair', 1800, GSOL - 400, 60, t, 1); } },
    jeu: [['s2_00', 'nerveuse', 1.6, 'tremble'], ['s2_04', 'armes', 1.6, 'fier']],
    gags: (C, T) => {
      T.grains = M('s2_02', 'grains'); T.chenille = M('s2_03', 'chenille'); T.brouter = M('s2_03', 'brouter'); T.jardin = M('s2_03', 'jardinage'); T.armes = M('s2_04', 'armes');
      C.lst(M('s2_00', 'logement') - .1, [['LOGEMENT', M('s2_00', 'logement'), true], ['NOURRITURE', M('s2_00', 'nourriture'), true], ['SÉCURITÉ', M('s2_00', 'securite'), true]], 1250, 220, 'LE CONTRAT', F('s2_00') + .4);
      v(C, 's2_01', 'creuses', '#f8f0d0', (c, d) => { c.save(); c.translate(320, 240); c.scale(3, 3); plein(c, '#e8d8b0'); c.beginPath(); c.moveTo(-60, 20); c.quadraticCurveTo(0, 10, 60, -40); c.quadraticCurveTo(10, 40, -60, 40); c.closePath(); remplir(c); c.fillStyle = '#5a3a1a'; c.beginPath(); c.ellipse(-10, 28, 30, 6, -.1, 0, 7); c.fill(); for (let i = 0; i < 4; i++) rond(c, -30 + i * 14, 28, 3, '#f4f0e0'); c.restore(); lbl(c, 'APPARTEMENT', 320, 70, 36, '#2a8a6a'); }, 'g', 'UN APPARTEMENT DANS UNE ÉPINE');
      C.tam(M('s2_01', 'cambrioler'), 'ANTIVOL INCLUS', W * .62, H * .38, F('s2_01') + .4, '#2a8a6a');
      v(C, 's2_02', 'nectar', '#f8f0d0', (c, d) => { for (let i = 0; i < 3; i++) { c.save(); c.translate(160 + i * 160, 220); c.rotate(.3); trace(c, ell(0, 0, 70, 26), '#6a9a3a', 4); c.restore(); rond(c, 160 + i * 160, 200, 12, '#f4d040'); } }, 'g', 'DU NECTAR SUCRÉ');
      v(C, 's2_02', 'cantine', '#f4ecd8', (c, d) => { pancarteBuffet(c, 320, 100, .8, 'CANTINE DE L\'ACACIA'); plat(c, 320, 320, 1, d); for (let i = 0; i < 5; i++) rond(c, 260 + i * 30, 300, 10, '#f4a020'); }, 'g', 'L\'ARBRE FAIT LA CANTINE');
      C.lst(M('s2_03', 'chenille') - .1, [['CHENILLE', M('s2_03', 'chenille'), false], ['CRIQUET', M('s2_03', 'criquet'), false], ['GROS ANIMAL', M('s2_03', 'brouter'), false]], 1250, 220, 'ATTAQUE !', M('s2_03', 'coupent'));
      v(C, 's2_03', 'jardinage', '#c8e8a0', (c, d) => { for (let i = 0; i < 4; i++) { const k = clamp((d - i * .3) / .4); c.save(); c.translate(130 + i * 120, 360); c.rotate(k * 1.4); c.strokeStyle = '#4a8a3a'; c.lineWidth = 10; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -160); c.stroke(); c.restore(); } fourmiAcacia(c, 560, 380, .6, { t: d, attaque: 1 }); }, 'g', 'ELLE FAIT AUSSI LE JARDINAGE');
      contrat(C, T.armes + .2, S_fin('s2'));
    },
    fiche: { prenom: 'AGATHE', ligne: 'UN ARBRE\nÉPINEUX', val: 1.05 },
  });
}

// ===================================================================== 1. PAULIN, le paresseux à trois doigts
const DEC_FORET_P = { ciel: ['#4a7a5a', '#a8d0a0'], horizon: 760, arbres: ['tropical', 14, '#2a6a3a'], collines: ['#3a7a3a', 3], sol: ['#4a3a24', '#2a2014'], brume: 'rgba(220,240,220,.25)' };
function secPaulin() {
  return sectionAnimal({ sid: 's1', num: 1, prenom: 'Paulin', espece: 'paresseux à trois doigts  ·  forêts d\'Amérique centrale  ·  colocataires : des centaines', ancre: 'paresseux', decor: ['foretp', DEC_FORET_P], X: 760, Y: 260, S: 1.4, cote: 'g', ambiance: 'foret_jour',
    dessin: (c, x, y, s, o, t, T) => { const desc = fen(t, T.descend, T.remonte, .1); if (desc > .5) { const u = clamp((t - T.descend) / 4), v_ = clamp((T.remonte - t) / 3); const yy = lerp(y, GSOL - 340, Math.min(u, v_)); c.save(); c.translate(1300, yy); c.rotate(Math.PI / 2); paresseux(c, 0, 0, s * .8, { ...o, t, vert: 1, papillons: 1 }); c.restore(); return; } paresseux(c, x, y, s, { ...o, t, vert: 1, tourne: o.act ? (Math.sin(t * .3) + 1) / 2 : 0, papillons: fen(t, T.papillons, S_fin('s1') + 1, .5), mange: fen(t, T.leche, T.leche + 6, .3) > .5 }); },
    monde: (c, t, T) => { plein(c, '#5a3a24'); c.beginPath(); c.rect(-20, 250, W + 40, 34); remplir(c); c.strokeStyle = T2; c.lineWidth = 70; c.beginPath(); c.moveTo(1300, 0); c.lineTo(1300, H); c.stroke(); c.strokeStyle = '#6a4a2a'; c.lineWidth = 56; c.stroke();
      if (t > T.crotte - .2 && t < T.boucle + 6) { plein(c, '#5a3a1a'); c.beginPath(); c.ellipse(1400, GSOL + 10, 50, 26, 0, Math.PI, 0); remplir(c); if (t > T.pondre) for (let i = 0; i < 4; i++) papillonNuit(c, 1360 + i * 30, GSOL - 40 - Math.abs(Math.sin(t * 3 + i)) * 40, 1, t + i); } },
    jeu: [['s1_00', 'pousse', 1.6, 'dort'], ['s1_05', 'temps', 2, 'oui']],
    gags: (C, T) => {
      T.papillons = M('s1_02', 'papillons'); T.descend = M('s1_03', 'descend'); T.crotte = M('s1_03', 'crotte'); T.pondre = M('s1_03', 'pondre'); T.remonte = M('s1_03', 'maternite'); T.boucle = M('s1_04', 'nutriments'); T.leche = M('s1_04', 'lecherait');
      v(C, 's1_01', 'fentes', '#e8f0d8', (c, d) => { c.save(); c.translate(320, 220); c.rotate(-.2); plein(c, '#c8b890'); c.beginPath(); c.roundRect(-240, -40, 480, 80, 40); remplir(c); for (let i = 0; i < 6; i++) { c.fillStyle = '#5a9a3a'; c.beginPath(); c.ellipse(-180 + i * 72, 0, 22, 10, 0, 0, 7); c.fill(); } c.restore(); lbl(c, 'UN POIL, AU MICROSCOPE', 320, 380, 28); }, 'g', 'DES ALGUES DANS LES POILS');
      v(C, 's1_01', 'jardin', '#c8e8a0', (c, d) => { paresseux(c, 320, 40, .6, { t: d, vert: 1 }); for (let i = 0; i < 5; i++) { c.strokeStyle = '#4a8a3a'; c.lineWidth = 5; c.beginPath(); c.moveTo(220 + i * 40, 160); c.lineTo(220 + i * 40, 130 - Math.sin(d + i) * 10); c.stroke(); } }, 'g', 'UN JARDIN SUR LE DOS');
      v(C, 's1_02', 'immeuble', '#bfe4ff', (c, d) => { plein(c, '#c8b890'); c.beginPath(); c.rect(200, 60, 240, 340); remplir(c); for (let i = 0; i < 12; i++) { c.fillStyle = JAUNE; c.fillRect(220 + (i % 3) * 74, 80 + Math.floor(i / 3) * 80, 50, 50); papillonNuit(c, 245 + (i % 3) * 74, 105 + Math.floor(i / 3) * 80, .7, d + i); } }, 'g', 'PAULIN EST UN IMMEUBLE');
      C.cpt(M('s1_02', 'centaines') - .1, 0, 100, ' PAPILLONS', W * .3, 300, 120, 'sur un seul paresseux (et plus)', M('s1_02', 'immeuble'));
      C.eti(T.descend - .1, '1 FOIS PAR SEMAINE : TOILETTES', W * .5, 160, T.crotte + 2);
      v(C, 's1_04', 'service', '#f4ecd8', (c, d) => { const P = [[320, 80, 'PAULIN'], [520, 240, 'CROTTE'], [320, 400, 'PAPILLONS'], [120, 240, 'ALGUES']]; P.forEach(([x, y, n], i) => { lbl(c, n, x, y, 28, ['#6a5a40', '#6a3a1a', '#a08060', '#4a8a3a'][i]); const [x2, y2] = P[(i + 1) % 4]; fleche(c, x + (x2 - x) * .25, y + (y2 - y) * .25, x + (x2 - x) * .75, y + (y2 - y) * .75, (d * .8 + i * .25) % 1 < .5 ? 1 : .4, BRUN); }); }, 'g', 'UNE BOUCLE PARFAITE');
      v(C, 's1_04', 'frigo', '#f4ecd8', (c, d) => { plein(c, '#f4f8ff'); c.beginPath(); c.roundRect(220, 60, 200, 340, 16); remplir(c); X(c, 320, 230, 100, pop(d, .7)); paresseux(c, 480, 160, .4, { t: d, vert: 1, mange: 1 }); }, 'g', 'LE FRIGO, C\'EST LUI');
      C.add((c, t) => { const a = M('s1_05', 'trophee'); if (t < a - .3 || t > S_fin('s1')) return; const k = clamp((t - a) / 4); c.save(); c.translate(W * .72, lerp(-300, 380, k)); plein(c, '#f4c030'); c.beginPath(); c.moveTo(-80, -100); c.lineTo(80, -100); c.quadraticCurveTo(70, 20, 0, 30); c.quadraticCurveTo(-70, 20, -80, -100); remplir(c); c.beginPath(); c.rect(-20, 30, 40, 50); c.rect(-60, 80, 120, 30); remplir(c); titre(c, 'MEILLEUR COLOC', 0, 150, 30, { couleur: '#2a8a6a' }); c.restore(); });
    },
    fiche: { prenom: 'PAULIN', ligne: 'DES ALGUES, DES PAPILLONS\nET PLEIN D\'AUTRES', val: 1.4 },
  });
}

// ===================================================================== CONCLUSION
function secConclusion() {
  return conclusionType({
    decor: ['agencecoloc', { interieur: ['#e0f0e0', '#b8d8c0'], sol: ['#8a6a4a', '#6a4a2a'] }],
    fond: (c, t) => { c.fillStyle = '#e0f0e0'; c.fillRect(0, 0, W, 760); pancarteBuffet(c, W / 2, 110, 1, 'AGENCE SUPER-BÊTES COLOCATION'); for (let i = 0; i < 6; i++) { const x = W / 2 + (i - 2.5) * 300; plein(c, '#fffaf0'); c.beginPath(); c.rect(x - 110, 260, 220, 300); remplir(c); c.strokeStyle = 'rgba(80,60,40,.35)'; c.lineWidth = 4; for (let k = 0; k < 5; k++) { c.beginPath(); c.moveTo(x - 80, 310 + k * 40); c.lineTo(x + 80, 310 + k * 40); c.stroke(); } } },
    dessins: [(c, x, y, s, t, o) => { buffle(c, x, y, .25 * s, { t }); piqueBoeuf(c, x - 10, y - 110 * s, .5 * s, o); }, (c, x, y, s, t, o) => { anemone(c, x, y, .45 * s, t); poissonClown(c, x, y - 90, .4 * s, o); }, (c, x, y, s, t, o) => crabeBoxeur(c, x, y, .8 * s, { ...o, boxe: 1 }), (c, x, y, s, t, o) => labre(c, x, y - 60, .7 * s, o), (c, x, y, s, t, o) => fourmiAcacia(c, x - 10, y, .8 * s, { ...o, casque: 1 }), (c, x, y, s, t, o) => { plein(c, '#5a3a24'); c.beginPath(); c.rect(x - 110, y - 250, 220, 14); remplir(c); paresseux(c, x - 30, y - 243, .45 * s, { ...o, vert: 1, papillons: 1 }); }],
    noms: ['Pierrette', 'Clément', 'Bobby', 'Lola', 'Agathe', 'Paulin'], y: 900, pas: 300, echelles: [1.2, 1.2, 1.2, 1.2, 1.2, 1.2],
    commentaire: 'Moi : Paulin (pour le calme).', tampon: 'ATTENDS-TOI À DES PAPILLONS',
    gags: (C, T, S) => {
      C.eti(M('sconclusion_00', 'crotte'), 'MIEUX QUE MES COLOCATAIRES', W * .5, 700, F('sconclusion_00') + .3);
      C.mot(M('sconclusion_01', 'associent'), 'ILS S\'ASSOCIENT', 'des services échangés… et parfois inséparables', '#8af0c8', F('sconclusion_01') + .3);
      C.tam(M('sconclusion_03', 'semaine'), 'GRAND FINAL : LES MALINS', W * .5, H * .42, S.fin, ROUGE, -.06, 54);
    },
  });
}

monter({ s0: secOuverture(), s6: secPierrette(), s5: secClement(), s4: secBobby(), s3: secLola(), s2: secAgathe(), s1: secPaulin(), sconclusion: secConclusion() },
  { s6: ['N°6', 'PIERRETTE'], s5: ['N°5', 'CLÉMENT'], s4: ['N°4', 'BOBBY'], s3: ['N°3', 'LOLA'], s2: ['N°2', 'AGATHE'], s1: ['N°1', 'PAULIN'], sconclusion: ['', 'BAIL SIGNÉ'] });
