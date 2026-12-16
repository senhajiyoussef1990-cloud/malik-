// Épisode 1 « Les Immortels » : minutage construit à partir de EP (voix/episode.json, injecté par rendu_episode.js).
// Chaque gag est calé sur un mot de la narration grâce aux horodatages de Scribe : M('s6_01', 'gèle').
const VOIX = '../ep01_les_immortels/voix/', PAUSE = .55;
const MANQUE = [];
const TL = (() => {
  const R = {}, S = {}, ordre = []; let t = 0;
  for (const s of EP.sections) {
    const sec = { id: s.id, debut: t };
    const dur = (r) => EP.repliques[r].duree, mots = (r) => EP.repliques[r].mots;
    if (s.id === 's0') { [.5, 10.8, 20.8].forEach((p, i) => R[s.repliques[i]] = { t: p, d: dur(s.repliques[i]), mots: mots(s.repliques[i]) }); t = OUV_DUREE; }
    else {
      let u = t + 1.0;
      s.repliques.forEach((r, i) => {
        if (s.id === 's5' && i === 0) { R[r] = { t: t + .6, d: dur(r), mots: mots(r) }; u = t + KEV_DUREE + .3; return; }
        R[r] = { t: u, d: dur(r), mots: mots(r) }; u += dur(r) + PAUSE;
      });
      t = u + .9;
    }
    sec.fin = t; S[s.id] = sec; ordre.push(sec);
  }
  return { R, S, ordre, duree: t };
})();
const DUREE = TL.duree;
const norm = (s) => s.replace(/œ/g, 'oe').replace(/Œ/g, 'OE').replace(/^.*['’]/, '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '');
// instant (absolu) où commence le n-ième mot de la réplique id qui commence par « mot »
function M(id, mot, n = 1, frac = .5) {
  const r = TL.R[id], w = norm(mot); let k = 0;
  for (const [a, , m] of r.mots) if (norm(m).startsWith(w) && ++k === n) return r.t + a;
  MANQUE.push(`${id}:${mot}`); return r.t + r.d * frac;
}
// [début, fin] de la phrase qui contient ce mot (pour caler un insert sur toute la phrase)
function P(id, mot, n = 1, avant = .12, apres = .3) {
  const r = TL.R[id], w = norm(mot); let k = 0, i = -1;
  r.mots.forEach(([, , m], j) => { if (i < 0 && norm(m).startsWith(w) && ++k === n) i = j; });
  if (i < 0) { MANQUE.push(`${id}:${mot}`); return [r.t, r.t + r.d]; }
  let a = i; while (a > 0 && !/[.!?…]$/.test(r.mots[a - 1][2])) a--;
  let e = i; while (e < r.mots.length - 1 && !/[.!?…]$/.test(r.mots[e][2])) e++;
  const t0 = r.t + r.mots[a][0] - avant; return [t0, Math.max(t0 + 1.6, r.t + r.mots[e][1] + apres)];
}
// débuts de phrases d'une section (pour couper la caméra à chaque phrase)
function debutsPhrases(sid) {
  const out = [];
  for (const id of EP.sections.find(s => s.id === sid).repliques) { const r = TL.R[id]; r.mots.forEach(([a], j) => { if (j === 0 || /[.!?…]$/.test(r.mots[j - 1][2])) out.push(r.t + a - .05); }); }
  return out;
}
// ajoute des plans à chaque phrase là où rien n'est prévu ; presets : fonctions t -> [x, y, z]
function rythme(cam, sid, presets, ecart = 1.6) {
  const out = cam.slice(); let k = 0;
  for (const ts of debutsPhrases(sid)) if (!out.some(([t0]) => Math.abs(t0 - ts) < ecart)) out.push([ts, ...presets[k++ % presets.length](ts)]);
  return out.sort((a, b) => a[0] - b[0]);
}
const SECOUSSES = [], INSERTS = [];
const D = (id) => TL.R[id].t, F = (id) => TL.R[id].t + TL.R[id].d;

// ---------- pistes audio ----------
const PISTES = [];
for (const [id, r] of Object.entries(TL.R)) PISTES.push([VOIX + id + '.mp3', r.t, 1]);
const son = (nom, t, vol = .4) => PISTES.push([`sons/${nom}.wav`, t, vol]);
const ambiance = (nom, a, b, vol = .12) => PISTES.push([`sons/${nom}.wav`, a, vol, b - a]);

// ---------- caméra : plans enchaînés [[t, x, y, z]] avec mouvement de .8 s et léger travelling avant ----------
const derive = (z, d) => z * (1 + .025 * ease(d / 10));
function plans(t, L) {
  let i = 0; while (i + 1 < L.length && t >= L[i + 1][0]) i++;
  const [t0, ...a] = L[i], cur = [a[0], a[1], derive(a[2], t - t0)];
  if (i === 0) return { x: cur[0], y: cur[1], z: cur[2] };
  const [tp, ...p] = L[i - 1], prev = [p[0], p[1], derive(p[2], t0 - tp)], k = ease((t - t0) / .4);
  return { x: lerp(prev[0], cur[0], k), y: lerp(prev[1], cur[1], k), z: lerp(prev[2], cur[2], k) };
}
// visée d'un point écran (décors en coordonnées écran), bornée pour ne jamais sortir du décor
// zoom adouci : les gros plans restent lisibles (avant : jusqu'à ×2,7)
const doux = (z) => 1 + (z - 1) * .6;
function V(px, py, z = 1) { z = doux(z); const mx = W / 2 * (1 - 1 / z), my = H / 2 * (1 - 1 / z); return [clamp(px - W / 2, -mx, mx), clamp(py - H / 2, -my, my), z]; }
// visée dans le monde de la mousse
function VM(px, py, z = 1) { z = Math.max(1.05, doux(z)); const hx = W / 2 / z, hy = H / 2 / z; return [clamp(px, hx, MW - hx), clamp(py, hy, MH - hy), z]; }
const LARGE = [0, 0, 1];

// ---------- calques de gags (déclarés une fois, sons enregistrés automatiquement) ----------
function Calques() {
  const L = [], I = [], G = [], R = [], add = (f, garde = false) => (garde ? G : L).push(f);
  return {
    L, add,
    ins: (r, couleur, dessin) => { INSERTS.push([+(r[0] + .6).toFixed(1), +(r[1] - r[0]).toFixed(1)]); R.push(r); I.push((c, t) => insert(c, t, r[0], r[1], couleur, (c, d) => dessin(c, d, r[0]))); son('whoosh', r[0], .45); son('pop', r[0] + .15, .3); },
    dessineI: (c, t) => { for (const f of I) f(c, t); },
    eti: (a, txt, x = W * .5, y = 150, b = a + 3.2, ang = -.05) => { add((c, t) => etiquette(c, t, a, b, txt, x, y, ang)); son('whoosh', a, .22); },
    tam: (a, txt, x = W * .72, y = H * .3, b = a + 2.6, coul = ROUGE, ang = -.12, taille = 72) => { SECOUSSES.push(a); add((c, t) => tampon(c, t, a, b, txt, x, y, coul, ang, taille)); son('tampon', a, .55); },
    mot: (a, txt, sous, coul = '#8fd0ff', b = a + 3) => { add((c, t) => motCle(c, t, txt, a, b, coul, sous)); son('whoosh', a, .3); },
    cpt: (a, v0, v1, suf, x, y, taille, sous, b = a + 3.5) => { add((c, t) => compteur(c, t, a, b, v0, v1, suf, x, y, taille, sous)); son('ding', a + 1.3, .35); },
    lst: (a, items, x, y, titreL, b) => { add((c, t) => liste(c, t, a, b, items, x, y, titreL)); items.forEach(([, ti]) => son('pop', ti, .4)); },
    note: (a, val, prenom, b) => { add((c, t) => note(c, t, a, b, val, prenom), true); son('whoosh', a, .3); son('ding', a + 1.8, .5); if (val >= 10) son('fanfare', a + 1.8, .45); },
    num: (a, n) => { SECOUSSES.push(a + .3); add((c, t) => grandNumero(c, t, a, n), true); son('whoosh', a, .45); son('tampon', a + .3, .3); },
    carton: (a, b, p, nom, esp) => { add((c, t) => cartonPrenom(c, t, a, b, p, nom, esp), true); son('pop', a + .25, .4); },
    dessine: (c, t) => { for (const f of I) f(c, t); if (!R.some(([a, b]) => t > a + .1 && t < b - .1)) for (const f of L) f(c, t); for (const f of G) f(c, t); },
  };
}
const fondus = (c, t, S) => noir(c, Math.max(1 - (t - S.debut) / .45, sstep(S.fin - .45, S.fin, t)));

// ===================================================================== N°6 SANDRINE
function secSandrine() {
  const S = TL.S.s6, C = Calques(), FX = 1000, FY = 930, FS = 2.1;
  const T = {
    num: M('s6_00', 'numero'), prenom: M('s6_00', 'sandrine'), masque: M('s6_00', 'masque'), cambr: M('s6_00', 'cambriole'), look: M('s6_00', 'look'),
    oiseaux: M('s6_01', 'oiseaux'), ours: M('s6_01', 'ours'), etS: M('s6_01', 'sandrine'), feuilles: M('s6_01', 'feuilles'), gele: M('s6_01', 'gele'),
    gele2: M('s6_02', 'gele'), glace: M('s6_02', 'glace'), coeur: M('s6_02', 'coeur'), arrete: M('s6_02', 'arrete'), respire: M('s6_02', 'respire'), glacon: M('s6_02', 'glacon'),
    sucre: M('s6_03', 'sucre'), glucose: M('s6_03', 'glucose'), cell: M('s6_03', 'cellules'), sorbet: M('s6_03', 'sorbet'), ranc: M('s6_03', 'rancunier'),
    mois: M('s6_04', 'mois'), printemps: M('s6_04', 'printemps'),
    battre: M('s6_05', 'battre'), cligne: M('s6_05', 'cligne'), saute: M('s6_05', 'saute'), amour: M('s6_05', 'amoureux'), rancune: M('s6_05', 'rancune'), cafes: M('s6_05', 'cafes'),
    nov: M('s6_06', 'novembre'), avril: M('s6_06', 'avril'), froid: M('s6_06', 'froid'), fact: M('s6_06', 'factures'), noel: M('s6_06', 'noel'), avoue: M('s6_06', 'avoue'),
    annees: M('s6_07', 'quelques'), six: M('s6_07', '6'), fort: M('s6_07', 'fort'),
  };
  C.num(T.num, 6);
  C.carton(T.prenom, T.prenom + 5, 'N°6', 'SANDRINE', 'grenouille des bois  ·  Amérique du Nord');
  C.eti(T.masque, 'MASQUE DE CAMBRIOLEUSE', W * .5, 150, T.cambr - .1);
  C.tam(T.cambr + .3, 'RIEN VOLÉ', W * .74, H * .33, T.look + 1.5, '#7a4a24');
  C.eti(T.ours, 'L\'OURS : AU LIT', W * .72, 160, T.etS);
  C.eti(T.gele + .2, 'PLAN DE SANDRINE : GELER', W * .5, 150, F('s6_01') + .4);
  C.mot(T.glace, '⅔ DE SON EAU', 'se transforme en glace', '#b8ecff', T.coeur - .1);
  C.add((c, t) => moniteur(c, t, T.coeur - .4, T.glacon - .3, (tt) => tt < T.arrete + .2 ? 1 : 0, W - 340, 220, 1.3));
  C.eti(T.glacon, 'UN GLAÇON QUI A DES OPINIONS', W * .5, 150, F('s6_02') + .5);
  son('glace', T.gele, .55); son('ralenti', T.arrete, .3);
  C.eti(T.glucose, 'GLUCOSE PARTOUT !', W * .7, 160, T.cell + 1);
  C.tam(T.sorbet + .2, 'SORBET VIVANT', W * .72, H * .3, T.ranc - .1, '#2a8ad0');
  C.tam(T.ranc, 'UN PEU RANCUNIER', W * .72, H * .3, F('s6_03') + .4, '#8a3ab8', .08);
  son('scintille', T.printemps, .4); son('coeur', T.battre, .7); son('coeur', T.battre + 1.4, .55);
  C.add((c, t) => moniteur(c, t, T.battre - .3, T.saute, (tt) => tt > T.battre ? 1 : 0, W - 340, 220, 1.1));
  C.eti(T.rancune, 'ZÉRO RANCUNE · ZÉRO SÉQUELLE', W * .5, 150, T.cafes - .6);
  C.eti(T.cafes - .4, 'TOI, APRÈS UNE SIESTE', W * .66, 150, F('s6_05') + .4);
  [0, 1, 2].forEach(i => son('pop', T.cafes + .2 + i * .25, .45));
  C.lst(T.nov - .3, [['DODO EN NOVEMBRE', T.nov, true], ['RÉVEIL EN AVRIL', T.avril, true], ['PLUS DE FROID', T.froid, true], ['PLUS DE FACTURES', T.fact, true], ['PLUS DE NOËL EN FAMILLE', T.noel, true]], W - 450, 180, 'LE RÊVE', F('s6_06') + .3);
  C.eti(T.avoue, 'AVOUE.', W * .3, 200, F('s6_06') + .3, .06);
  C.eti(T.annees - .2, 'ESPÉRANCE DE VIE : QUELQUES ANNÉES', W * .5, 150, T.six - .1);
  C.note(T.six - .3, 6, 'SANDRINE', T.fort - .2);
  son('whoosh', T.fort, .4);
  for (let i = 0; i < 3; i++) son('pop', T.feuilles + .9 + i * .45, .3);
  const sauts = [0, 1, 2, 3].map(i => T.saute + i * .9); sauts.forEach(s => son('boing', s, .35));
  const proche = V(FX + 180, FY - 330, 1.6), moyen = V(FX + 60, FY - 270, 1.25), tete = V(FX + 300, FY - 380, 2.1);
  const cam0 = [[S.debut, 0, 0, 1.05], [T.prenom - .3, ...moyen], [T.masque - .2, ...tete], [T.cambr + .6, ...moyen], [D('s6_01'), ...LARGE], [T.etS, ...moyen], [T.gele, ...proche],
  [D('s6_02') + .5, ...moyen], [T.glacon, ...tete], [D('s6_03'), ...proche], [T.sorbet, ...moyen], [D('s6_04'), ...LARGE], [T.printemps, 0, 0, 1.1], [T.battre, ...tete], [T.saute - .3, ...LARGE],
  [T.cafes, ...moyen], [D('s6_06'), ...V(FX - 200, FY - 200, 1.35)], [D('s6_07'), ...proche], [T.six, ...moyen]];
  const cam = rythme(cam0, 's6', [() => moyen, () => proche, () => tete, () => [0, 0, 1.08]]);
  const JEU = [
    ...actions('s6_00', [['numero', .8, 'take'], ['sandrine', 1.6, 'fier', { e: 'eclair' }], ['grenouille', 1.2, 'oui'], ['alaska', 1.4, 'tremble', { e: 'froid' }], ['masque', 1.4, 'penche', { a: .14 }], ['cambrioleuse', 1.4, 'regarde', { r: [.6, -.1], e: 'sueur' }], ['cambriole', 1.6, 'non'], ['look', 1.8, 'danse']]),
    ...actions('s6_01', [['hiver', 1.5, 'tremble', { e: 'froid' }], ['oiseaux', 1.8, 'regarde', { r: [.4, -.6] }], ['soleil', 1, 'hop'], ['ours', .8, 'take', { e: '?' }], ['dormir', 1.6, 'dort'], ['sandrine', 1, 'take', { e: '?' }, 1], ['feuilles', 1.6, 'retrecit', { regard: [0, -.6] }]]),
    ...actions('s6_02', [['non', 1.2, 'non'], ['vrai', 1.4, 'tremble'], ['opinions', 2.4, 'boude']]),
    ...actions('s6_03', [['astuce', 1.2, 'emote', { e: '?' }], ['sucre', 2, 'regarde', { r: [0, -.6], e: 'coeurs' }], ['sorbet', 1.6, 'emote', { e: 'eclair' }], ['rancunier', 2, 'boude']]),
    ...actions('s6_04', [['mois', 2.2, 'dort'], ['printemps', 1.5, 'emote', { e: 'notes' }]]),
    ...actions('s6_05', [['coeur', 1.2, 'take'], ['seul', 1.4, 'emote', { e: 'coeurs' }], ['respire', 1.4, 'gonfle'], ['cligne', .5, 'clin'], ['amoureux', 2.2, 'danse', { e: 'coeurs' }], ['rancune', 1.4, 'fier'], ['sequelle', 1, 'oui'], ['toi', 1, 'regarde', { r: [-.12, .25] }], ['cafes', 2.4, 'rire']]),
    ...actions('s6_06', [['pouvoir', 1.2, 'emote', { e: '?' }], ['congelerais', 1.4, 'tremble', { e: 'froid' }], ['reveillerais', 1.2, 'hop'], ['froid', 1, 'non'], ['chauffage', 1.6, 'danse'], ['noel', 1.4, 'non'], ['avoue', 1, 'clin'], ['reve', 1.6, 'fier', { e: 'eclair' }]]),
    ...actions('s6_07', [['quelques', 2.2, 'triste'], ['6', 1.2, 'oui'], ['joli', 1.2, 'fier'], ['fort', 1, 'take', { e: '?' }]]),
  ];
  const ins = C.ins;
  ins([M('s6_01', 'oiseaux') - .3, M('s6_01', 'ours') - .2], '#7ad0ff', (c, d) => { vagues(c, 860, d, '#3a9ad8'); c.save(); plein(c, '#f6d58a'); c.beginPath(); c.ellipse(W * .3, H + 120, 900, 300, 0, 0, 7); remplir(c); c.restore(); palmier(c, 380, 900, 420, d); soleil(c, 1500, 260, 110, d); for (let i = 0; i < 7; i++) oiseau(c, -200 + d * 700 + (i % 3) * 90 - i * 40, 280 + (i % 4) * 60 + Math.sin(d * 2 + i) * 10, 1.6, d + i); titre(c, 'DIRECTION LE SOLEIL', W * .5, 120, 64, { couleur: CREME, contour: BRUN }); });
  ins([M('s6_01', 'ours') - .2, M('s6_01', 'sandrine') - .1], '#3a2a4a', (c, d) => { sol(c, 900, '#4a6a3a'); grotte(c, W / 2, 900, 620, 520); ours(c, W / 2 - 60, 820, 1.3, d); emote(c, 'zzz', W / 2 + 280, 560, 160, d, 1); });
  ins(P('s6_02', 'coeur'), '#1a2a4a', (c, d) => { coeurGlace(c, W / 2, H / 2, 260, clamp((d - .7) / .3), d); if (d > .7) titre(c, 'STOP', W / 2, H * .82, 110, { couleur: '#bfe8ff', contour: '#1a2a4a', echelle: 1 + (1 - easeOut((d - .7) / .3)) * .6 }); });
  ins(P('s6_03', 'foie'), '#24506e', (c, d) => { c.save(); c.globalAlpha = .85; grenouille(c, 920, 960, 2.4, { regard: [.3, 0], ferme: .5, sourire: .2 }); c.restore(); rond(c, 1020, 700, 70, 'rgba(160,60,40,.9)'); titre(c, 'FOIE', 1020, 700, 36, { couleur: '#fff', contour: '#5a1a10', ombre: false }); for (let i = 0; i < 26; i++) { const q = ((d * .5 + hash(i)) % 1), an = hash(i + 4) * 6.283; sucre(c, 1020 + Math.cos(an) * q * 520, 700 + Math.sin(an) * q * 260, 1.1, i + d * 3); } titre(c, 'GLUCOSE PARTOUT', W / 2, 120, 70, { couleur: '#fff', contour: BRUN }); });
  ins(P('s6_03', 'sucre', 2), '#bfe8ff', (c, d) => { cellule(c, W / 2, H / 2 + 30, 230, d); titre(c, 'GLACE DEHORS', W / 2, 110, 56, { couleur: '#2a6a9a', contour: '#fff' }); titre(c, 'SUCRE DEDANS', W / 2, H - 80, 56, { couleur: '#c06a20', contour: '#fff' }); });
  ins(P('s6_03', 'sorbet'), '#ff8fb0', (c, d) => { coupeGlace(c, W / 2, H / 2 + 60, 1.5, d); titre(c, 'SORBET À LA SANDRINE', W / 2, 110, 64, { couleur: CREME, contour: BRUN }); });
  ins(P('s6_05', 'pendant'), '#c8904a', (c, d) => { const reveil = d > 2.2; bonhomme(c, 620, 1000, 1.5, { animal: 'ours', yeux: reveil ? 'ronds' : 'fermes', bouche: reveil ? 'grand' : 'triste', brasG: .2, brasD: reveil ? 2.6 : .2, cheveux: 'court', haut: '#7a5aa0' }); for (let i = 0; i < 3; i++) tasse(c, 1150 + i * 230, 700, 1.6, clamp((d - .6 - i * .45) / .3)); if (!reveil) emote(c, 'zzz', 700, 370, 170, d, 1); });
  ins([M('s6_06', 'factures') - .6, M('s6_06', 'repas') - .5], '#ffd23f', (c, d) => { for (let i = 0; i < 7; i++) { const an = i / 7 * 6.283, q = easeOut(clamp(d / 1.2)); facture(c, W / 2 + Math.cos(an) * q * 700, H / 2 + Math.sin(an) * q * 380, 1.2, d * 2 + i); } croix(c, W / 2, H / 2, 220, clamp((d - .5) / .3)); });
  ins([M('s6_06', 'repas') - .5, M('s6_06', 'avoue') - .1], '#c03a3a', (c, d) => { sol(c, 900, '#8a5a32'); sapinNoel(c, 360, 900, 520, d); bonhomme(c, 900, 960, 1.1, { animal: 'lapin', cheveux: 'chignon', couleurCheveux: '#cfcfcf', haut: '#2f7a3a', lunettes: 1, bouche: 'o', brasD: 2 }); bonhomme(c, 1200, 960, 1.1, { animal: 'cochon', haut: '#3a7bd5', bouche: 'grand', brasG: 2.2 }); bonhomme(c, 1500, 960, 1.1, { animal: 'renard', cheveux: 'chauve', couleurCheveux: '#999', haut: ROUGE, bouche: 'triste', sueur: 1 }); croix(c, W / 2 + 200, H / 2, 300, clamp((d - .9) / .3)); });
  const mois = ['NOV.', 'DÉC.', 'JANV.', 'FÉV.', 'MARS'];
  const ACT = activiteSandrine(T, S, JEU, FX, FY, FS);
  return (c, t) => {
    const gel = clamp(sstep(T.gele, T.gele + 1.6, t) - sstep(T.printemps, T.printemps + 2.5, t));
    const neige = clamp(sstep(T.oiseaux + 1, T.gele + 1, t) - sstep(T.printemps - .2, T.printemps + 2, t));
    const grognon = fenetre(t, T.glacon, F('s6_02') + .3, .3) + fenetre(t, T.ranc, F('s6_03'), .3);
    const ouvreOeil = fenetre(t, T.glacon + .3, F('s6_02'), .25);
    let x = FX, sy = 0, det = 0;
    for (const s of sauts) { const d = t - s; if (d > 0 && d < .8) { sy = Math.sin(d / .8 * Math.PI) * 260; det = Math.sin(d / .8 * Math.PI); } }
    x += clamp((t - T.saute) / 3.6) * 0 + Math.sin(clamp((t - T.saute) / 3.6) * Math.PI) * 220;
    const kA = libre(t, JEU); x += ACT.tremble(t, kA);
    const clin = fenetre(t, T.cligne, T.cligne + .25, .1) + fenetre(t, T.avoue + .2, T.avoue + .7, .12);
    const ferme = Math.max(gel * (.45 - ouvreOeil * .3), clignement(t, 11), clin);
    const cam2 = plans(t, cam);
    sceneForet(c, t, cam2, (c) => {
      jouer(c, 'grenouille', x, FY - sy, FS, t, JEU, { ferme, sourire: .7 - grognon * 1.1 + fenetre(t, T.amour, T.cafes, .3) * .6, regard: null }, (o) => grenouille(c, x, FY - sy, FS, { ferme: o.ferme, regard: o.regard, sourire: o.sourire, gel, respire: (1 - gel) * t * 2, saut: det }), 6);
      ACT.dessine(c, t, x, FY - sy, kA);
      // feuilles mortes qui la recouvrent
      for (let i = 0; i < 3; i++) {
        const t0 = T.feuilles + i * .45, d = t - t0, k = 1 - sstep(T.printemps, T.printemps + 1.2, t); if (d < 0 || k <= 0) continue;
        const fy = lerp(-200, [FY - 300, FY - 260, FY - 230][i], easeOut(d / 1.0)), fx = [FX - 60, FX + 140, FX + 300][i] + Math.sin(d * 4) * 40 * (1 - clamp(d));
        c.save(); c.globalAlpha = k; feuille(c, fx, fy, 1.6, [.3, -.4, .2][i] + Math.sin(d * 5) * .3 * (1 - clamp(d)), ['#c0642a', '#d4943a', '#a84a22'][i]); c.restore();
      }
      // morceaux de sucre qui pleuvent puis fondent dans Sandrine
      for (let i = 0; i < 10; i++) {
        const t0 = T.sucre + i * .18, d = t - t0; if (d < 0 || d > 2.6) continue;
        const k = 1 - clamp((d - 1.6) / 1); c.save(); c.globalAlpha = k;
        sucre(c, FX - 150 + hash(i) * 520, lerp(-100, FY - 180 - hash(i + 3) * 160, easeOut(d / .8)), 1.4, d * 3 + i); c.restore();
      }
    }, { neige, chuteNeige: clamp(neige * 1.2) });
    // calque givré quand elle est congelée
    if (gel > 0) { c.save(); c.globalAlpha = gel * .18; c.fillStyle = '#d8f2ff'; c.fillRect(0, 0, W, H); c.restore(); }
    // oiseaux qui partent au soleil
    for (let i = 0; i < 7; i++) { const d = t - T.oiseaux - i * .12; if (d > 0 && d < 4) oiseau(c, -150 + d * 650 + (i % 3) * 60, 200 + (i % 4) * 45 - d * 30, .9, t + i); }
    // calendrier des mois d'hiver
    const kc = fenetre(t, D('s6_04') - .2, T.printemps + 2, .3);
    if (kc > 0) {
      const i = clamp(Math.floor((t - D('s6_04')) / .6), 0, 4), pr = t > T.printemps;
      c.save(); c.globalAlpha = kc; c.translate(W * .74, H * .32); c.rotate(.04);
      c.fillStyle = CREME; c.strokeStyle = BRUN; c.lineWidth = 9; c.beginPath(); c.roundRect(-210, -170, 420, 340, 30); c.fill(); c.stroke();
      c.fillStyle = ROUGE; c.beginPath(); c.roundRect(-210, -170, 420, 90, [30, 30, 0, 0]); c.fill(); c.stroke();
      titre(c, 'HIBERNATION', 0, -125, 38, { couleur: '#fff', contour: '#7a1020', ombre: false });
      titre(c, pr ? 'PRINTEMPS !' : mois[i], 0, 40, pr ? 62 : 110, { couleur: pr ? '#2a8a3a' : BRUN, contour: CREME, ombre: false });
      c.restore();
    }
    // trois cafés
    for (let i = 0; i < 3; i++) tasse(c, W * .56 + i * 210, 330, 1.2, clamp((t - T.cafes - .2 - i * .25) / .3) * (1 - sstep(F('s6_05') + .2, F('s6_05') + .5, t)));
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== N°5 KÉVIN
function secKevin() {
  const S = TL.S.s5, C = Calques(), AX = 980, AY = 500;
  const T = {
    perd: M('s5_01', 'perd'), fiche: M('s5_01', 'fiche'), refait: M('s5_01', 'refait'), os: M('s5_01', 'os'), muscles: M('s5_01', 'muscles'), nerfs: M('s5_01', 'nerfs'), sem: M('s5_01', 'semaines'),
    queue: M('s5_02', 'queue'), moelle: M('s5_02', 'moelle'), coeur: M('s5_02', 'coeur'), magasin: M('s5_02', 'magasin'), sept: M('s5_02', 'sept'),
    doigt: M('s5_03', 'doigt'), cicat: M('s5_03', 'cicatrice', 2), defaut: M('s5_03', 'defaut'),
    sci: M('s5_04', 'scientifiques'), med: M('s5_04', 'medecine'),
    eteints: M('s5_05', 'eteints'), mexico: M('s5_05', 'mexico'), pollues: M('s5_05', 'pollues'), lac: M('s5_05', 'lac'), boulot: M('s5_05', 'boulot'),
    note: M('s5_06', 'sept'), vieillit: M('s5_06', 'vieillit'), desole: M('s5_06', 'desole'),
  };
  son('pop', T.perd + .3, .55); son('bulles', T.perd + .3, .3); son('scintille', T.refait, .35);
  C.eti(T.fiche, 'KÉVIN S\'EN FICHE', W * .3, 160, T.refait + .5, .05);
  C.lst(T.os - .3, [['LES OS', T.os, true], ['LES MUSCLES', T.muscles, true], ['LES NERFS', T.nerfs, true]], W - 430, 200, 'UNE VRAIE PATTE', F('s5_01') + .4);
  C.eti(T.sem, 'EN QUELQUES SEMAINES', W * .4, 160, F('s5_01') + .5, .04);
  C.lst(T.queue - .3, [['LA QUEUE', T.queue, true], ['LA MOELLE ÉPINIÈRE', T.moelle, true], ['CŒUR · YEUX · CERVEAU', T.coeur, true]], W - 430, 160, 'RÉPARABLE :', T.magasin);
  son('tampon', T.magasin + .3, .35);
  C.eti(T.doigt, 'NOUS : POINTS DE SUTURE', W * .3, 160, T.cicat - .2, .04);
  C.tam(T.cicat, '0 CICATRICE', W * .7, H * .3, T.defaut - .2, VERT);
  C.eti(T.defaut, 'SEUL DÉFAUT : ZÉRO ANECDOTE', W * .5, 150, F('s5_03') + .4);
  C.add((c, t) => loupe(c, t, T.sci, T.med - .3, W * .52, H * .48)); son('whoosh', T.sci, .3);
  C.mot(T.med, 'LA MÉDECINE', 'pourrait changer grâce à lui', '#7dffb0', F('s5_04') + .5);
  C.tam(T.eteints + .2, 'PRESQUE ÉTEINTS', W * .72, H * .28, T.mexico - .1);
  C.eti(T.mexico, 'QUELQUES CANAUX AUTOUR DE MEXICO', W * .5, 150, T.lac - 1);
  C.eti(T.lac, 'MAIS PAS SON LAC', W * .5, 150, T.boulot - .2);
  C.mot(T.boulot, 'ÇA, C\'EST NOTRE BOULOT', 'protéger son habitat', '#7dffb0', F('s5_05') + .5);
  C.note(T.note - .3, 7, 'KÉVIN', T.vieillit - .1);
  C.eti(T.vieillit, 'IL VIEILLIT QUAND MÊME', W * .5, 150, F('s5_06') + .6);
  const JEU = [
    ...actions('s5_01', [['talent', 1.4, 'fier', { e: 'eclair' }], ['perd', 1, 'take'], ['fiche', 1.6, 'penche', { a: -.12, e: 'notes' }], ['refait', 1.4, 'fier'], ['os', 1, 'oui'], ['muscles', 1.4, 'gonfle'], ['nerfs', 1, 'oui'], ['semaines', 2, 'danse']]),
    ...actions('s5_02', [['queue', 1.4, 'tourne'], ['refait', 1, 'oui', {}, 1], ['moelle', 1.2, 'emote', { e: '?' }], ['refait', 1, 'oui', {}, 2], ['cerveau', 1.2, 'take'], ['refait', 1, 'fier', {}, 3], ['magasin', 2, 'danse'], ['sept', 1.6, 'fier', { e: 'eclair' }]]),
    ...actions('s5_03', [['doigt', 1.4, 'retrecit', { e: 'sueur' }], ['cicatrice', 1.4, 'non', {}, 2], ['histoire', 1.6, 'emote', { e: '?' }, 2], ['defaut', 2, 'triste']]),
    ...actions('s5_04', [['scientifiques', 1.2, 'take'], ['comprendre', 2.2, 'tremble', { e: 'sueur' }], ['pouvoir', 1.4, 'fier'], ['medecine', 1.8, 'fier', { e: 'eclair' }]]),
    ...actions('s5_05', [['eteints', 2, 'triste'], ['mexico', 1.4, 'regarde', { r: [.6, -.2] }], ['pollues', 2, 'retrecit', { e: 'sueur' }], ['reparer', 1.2, 'oui'], ['lac', 2, 'triste'], ['boulot', 2, 'take', { e: 'coeurs' }]]),
    ...actions('s5_06', [['sept', 1.2, 'oui'], ['repare', 1.2, 'fier'], ['vieillit', 1.2, 'take'], ['desole', 1.8, 'triste']]),
  ];
  const ins = C.ins;
  ins(P('s5_00', 'cousin'), '#a0d8a0', (c, d) => { sol(c, 920, '#c8a070'); canape(c, 760, 920, 1.2); bonhomme(c, 760, 1000, 1.25, { animal: 'panda', haut: '#e0a030', bas: '#5a5a7a', bouche: 'sourire', brasG: 1.2, brasD: -1.2 + Math.sin(d * 8) * .2 }); bonhomme(c, 1450, 1000, 1.25, { animal: 'chat', cheveux: 'chignon', couleurCheveux: '#7a5a4a', haut: '#c04a7a', bouche: 'triste', sueur: 1, brasD: 1.4 }); titre(c, '35 ANS', 760, 300, 80, { couleur: CREME, contour: BRUN }); titre(c, 'MAMAN', 1450, 300, 60, { couleur: CREME, contour: BRUN }); });
  ins(P('s5_02', 'magasin'), '#ffd23f', (c, d) => { plein(c, '#fff6dc'); c.beginPath(); c.rect(360, 330, 1200, 620); remplir(c); for (let i = 0; i < 10; i++) { plein(c, i % 2 ? ROUGE : '#fff'); c.beginPath(); c.moveTo(360 + i * 120, 330); c.lineTo(480 + i * 120, 330); c.lineTo(480 + i * 120, 410 + Math.sin(d * 3 + i) * 4); c.quadraticCurveTo(420 + i * 120, 450, 360 + i * 120, 410); c.closePath(); remplir(c); } titre(c, 'KÉVIN & CO · PIÈCES DÉTACHÉES', W / 2, 260, 64, { couleur: BRUN, contour: '#fff' }); ['PATTES', 'QUEUES', 'CŒURS', 'YEUX'].forEach((txt, i) => { const k = clamp((d - .3 - i * .3) / .3); c.save(); c.globalAlpha = k; plein(c, '#c8904a'); c.beginPath(); c.roundRect(430 + i * 280, 560, 220, 200, 16); remplir(c); titre(c, txt, 540 + i * 280, 660, 38, { couleur: '#fff', contour: BRUN, ombre: false }); c.restore(); }); axolotl(c, 1500, 850, .5, { t: d, nage: .3, sourire: 1.4, regard: [-.1, .2] }); });
  { const [a, b] = P('s5_03', 'doigt'), cut = M('s5_03', 'coupe'), sut = M('s5_03', 'suture'), cic = M('s5_03', 'cicatrice'), rac = M('s5_03', 'raconter');
    ins([a, rac - .05], '#ff9a8a', (c, d) => { const tt = a + d, etat = tt < cut + .4 ? 0 : tt < sut ? 1 : tt < cic ? 2 : 3; doigt(c, W / 2 + 120, H / 2 + 40, 1.6, etat); if (tt > cut - .2 && tt < cut + .8) couteau(c, W / 2 - 220, H / 2 - 260 + clamp((tt - cut + .2) / .5) * 300, 1.2, .25); titre(c, ['AÏE', 'AÏE !', 'POINTS DE SUTURE', 'CICATRICE'][etat], W / 2, 150, 80, { couleur: CREME, contour: BRUN }); });
    son('crunch', cut + .1, .5);
    ins([rac - .05, b], '#8a5ac8', (c, d) => { sol(c, 950, '#5a3a7a'); bonhomme(c, 700, 1020, 1.3, { animal: 'chien', haut: '#e0a030', bouche: 'grand', brasG: 2.5, brasD: -.5 }); bonhomme(c, 1150, 1020, 1.2, { animal: 'souris', cheveux: 'chignon', haut: '#40c9ff', yeux: 'ronds', bouche: 'o' }); bonhomme(c, 1450, 1020, 1.2, { animal: 'loutre', haut: '#7ac04a', yeux: 'ronds', bouche: 'o' }); plein(c, '#fff'); c.beginPath(); c.roundRect(240, 120, 560, 240, 40); remplir(c); c.save(); c.beginPath(); c.rect(250, 130, 540, 220); c.clip(); doigt(c, 600, 240, .55, 2); c.restore(); emote(c, 'notes', 1300, 300, 140, d, 1); });
  }
  ins(P('s5_03', 'histoire', 2), '#8a5ac8', (c, d) => { sol(c, 950, '#5a3a7a'); bonhomme(c, 1150, 1020, 1.2, { animal: 'souris', cheveux: 'chignon', haut: '#40c9ff', yeux: 'fermes', bouche: 'triste' }); bonhomme(c, 1450, 1020, 1.2, { animal: 'loutre', haut: '#7ac04a', yeux: 'fermes', bouche: 'triste' }); axolotl(c, 650, 700, .7, { t: d, nage: .3, sourire: 1.2, regard: [.3, 0] }); plein(c, '#fff'); c.beginPath(); c.roundRect(420, 260, 300, 160, 40); remplir(c); titre(c, '…', 570, 330, 90, { couleur: BRUN, contour: '#fff', ombre: false }); emote(c, 'zzz', 1300, 520, 150, d, 1); });
  ins(P('s5_04', 'scientifiques'), '#e8f0ff', (c, d) => { sol(c, 940, '#cfd6e0'); planete(c, W / 2, 240, 120, d); microscope(c, W / 2, 940, 1.6); for (const [x, sx] of [[420, 1], [1500, -1], [1750, -1]]) bonhomme(c, x, 1010, 1.15, { animal: x < 600 ? 'hibou' : x < 1600 ? 'souris' : 'chien', haut: '#ffffff', bas: '#4a5a7a', lunettes: 1, brasD: sx > 0 ? -1.2 : 1.2, bouche: 'o', yeux: 'ronds' }); axolotl(c, 700, 820, .45, { t: d, nage: .3, sourire: 1.3, regard: [-.1, .2] }); });
  ins(P('s5_04', 'medecine'), '#bfe8d0', (c, d) => { croixMedicale(c, W / 2, H / 2, 200 * (1 + Math.sin(d * 5) * .05)); seringue(c, W / 2 + 470, H / 2 + 150, 1.3, -.4); bouclier(c, W / 2 - 520, H / 2 + 40, .9, d); });
  ins(P('s5_05', 'mexico'), '#7a7a4a', (c, d) => { vagues(c, 360, d, '#6a7a4a'); for (let i = 0; i < 9; i++) { const x = (hash(i) * W + d * 40 * (1 + i % 3)) % (W + 200) - 100, y = 420 + hash(i + 2) * 500 + Math.sin(d * 2 + i) * 15; c.save(); c.translate(x, y); c.rotate(d + i); if (i % 2) { plein(c, '#9aa4ae'); c.beginPath(); c.roundRect(-26, -50, 52, 100, 10); remplir(c); c.fillStyle = ROUGE; c.fillRect(-26, -12, 52, 26); } else { plein(c, 'rgba(230,235,240,.7)', '#7a8088', 5); c.beginPath(); c.moveTo(-60, -40); c.quadraticCurveTo(0, -80, 60, -30); c.lineTo(50, 50); c.quadraticCurveTo(0, 70, -55, 45); c.closePath(); remplir(c); } c.restore(); } axolotl(c, W / 2, 760, .7, { t: d, nage: .2, sourire: -.6, regard: [.1, .4], ferme: .3 }); titre(c, 'CANAUX DE MEXICO', W / 2, 140, 70, { couleur: CREME, contour: BRUN }); });
  const proche = V(AX + 60, AY - 40, 1.7), moyen = V(AX, AY, 1.25), patte = V(AX - 60, AY + 120, 2);
  const cam0 = [[S.debut + KEV_DUREE, ...moyen], [T.perd - .3, ...patte], [T.os - .3, ...V(AX + 160, AY + 60, 1.4)], [D('s5_02'), ...moyen], [T.magasin, ...LARGE], [D('s5_03'), ...proche],
  [T.defaut, ...moyen], [D('s5_04'), ...LARGE], [T.med, ...moyen], [D('s5_05'), ...LARGE], [T.lac, ...proche], [D('s5_06'), ...moyen], [T.desole, ...proche]];
  const cam = rythme(cam0, 's5', [() => proche, () => moyen, () => V(AX + 120, AY, 2.1), () => LARGE]);
  const ACT = activiteKevin(T, S, JEU, S.debut + KEV_DUREE);
  return (c, t) => {
    const u = t - S.debut;
    if (u < KEV_DUREE) { plan2(c, u, false); C.dessineI(c, t); fondus(c, t, S); return; }
    const ax = AX + Math.sin((u - KEV_DUREE) * .25) * 60 + ACT.elan(t), ay = AY + Math.sin(u * 1.3) * 10;
    const croiss = t < T.perd + .3 ? 1 : t < T.refait ? 0 : clamp((t - T.refait) / (T.sem - T.refait + .5));
    const poll = clamp(sstep(T.eteints, T.pollues + 1, t) - sstep(T.boulot, T.boulot + 2, t));
    const bulles = [];
    for (let i = 0; i < 14; i++) { const n = Math.floor(u / 1.9) - i, t0 = n * 1.9 + hash(n) * .8, d = u - t0; if (d > 0 && d < 6) bulles.push([ax + 70 + Math.sin(d * 3 + n) * 12 + hash(n + 3) * 40, ay - 120 - d * 110, 5 + hash(n + 1) * 9]); }
    const triste = fenetre(t, T.eteints, T.boulot + 1, .5) + fenetre(t, T.desole, F('s5_06') + .5, .2) * .6;
    sceneCanal(c, u + 30, plans(t, cam), (c) => {
      jouer(c, 'axo', ax, ay, .85, t, JEU, { ferme: clignement(u, 5), sourire: 1.3 - triste * .9 }, (o) => axolotl(c, ax, ay, .85, { t: u * 1.5, nage: .45, ferme: o.ferme, regard: o.regard, sourire: o.sourire, pattes: u * 1.2, croissance: croiss }), 5);
      ACT.dessine(c, t, ax, ay, 1);
      // petit nuage de « pouf » quand la patte disparaît
      const dp = t - T.perd - .3; if (dp > 0 && dp < .8) for (let i = 0; i < 9; i++) { const an = i / 9 * 6.28; rond(c, ax - 40 + Math.cos(an) * dp * 140, ay + 120 + Math.sin(an) * dp * 90, 16 * (1 - dp), `rgba(255,255,255,${.8 * (1 - dp / .8)})`); }
      // déchets qui flottent
      if (poll > 0) for (let i = 0; i < 6; i++) {
        const x = (hash(i) * W * 1.2 + u * (12 + i * 3)) % (W + 200) - 100, y = 180 + hash(i + 2) * 600 + Math.sin(u + i) * 20;
        c.save(); c.globalAlpha = poll; c.translate(x, y); c.rotate(u * .3 + i);
        if (i % 2) { c.fillStyle = '#9aa4ae'; c.strokeStyle = '#4a5058'; c.lineWidth = 4; c.beginPath(); c.roundRect(-22, -40, 44, 80, 8); c.fill(); c.stroke(); c.fillStyle = ROUGE; c.fillRect(-22, -12, 44, 22); }
        else { c.fillStyle = 'rgba(230,235,240,.5)'; c.strokeStyle = 'rgba(200,210,220,.7)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-50, -30); c.quadraticCurveTo(0, -60, 50, -25); c.lineTo(40, 40); c.quadraticCurveTo(0, 55, -45, 35); c.closePath(); c.fill(); c.stroke(); }
        c.restore();
      }
    }, bulles);
    if (poll > 0) { c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = `rgba(170,150,90,${poll * .7})`; c.fillRect(0, 0, W, H); c.restore(); }
    pancarteEcran(c, t, T.magasin, F('s5_02') + .4, 'PIÈCES DÉTACHÉES\nOUVERT 7J/7', W * .74, 330);
    C.dessine(c, t);
    fondus(c, t, S);
  };
}
function pancarteEcran(c, t, a, b, txt, x, y) { const k = fenetre(t, a, b, .3); if (k > 0) pancarte(c, x, y, txt, Math.min(k, easeOut((t - a) / .5)), t); }

// ===================================================================== N°4 BERNARD
function secBernard() {
  const S = TL.S.s4, C = Calques(), BX = 900, BS = 1.9;
  const T = {
    num: M('s4_00', 'numero'), prenom: M('s4_00', 'bernard'), saucisse: M('s4_00', 'saucisse'), poils: M('s4_00', 'poils'), fripe: M('s4_00', 'fripe'), dents: M('s4_00', 'dents'), levres: M('s4_00', 'levres'),
    concours: M('s4_01', 'concours'), fiche: M('s4_01', 'fiche'), heros: M('s4_01', 'super'),
    souris: M('s4_02', 'souris'), trente: M('s4_02', '30'), record: M('s4_02', 'record'), vieillit: M('s4_02', 'vieillit'), gp: M('s4_02', 'grand'), slip: M('s4_02', 'slip'),
    cancer: M('s4_03', 'cancer'), milliers: M('s4_03', 'milliers'),
    collegues: M('s4_04', 'collegues'), air: M('s4_04', 'air'), open: M('s4_04', 'open'), astuce: M('s4_04', 'astuce'), dixhuit: M('s4_04', '18'), carbu: M('s4_04', 'carburant'), ralentit: M('s4_04', 'ralentit'), attend: M('s4_04', 'attend'),
    forme: M('s4_05', 'forme'), plongeur: M('s4_05', 'plongeur'), tete: M('s4_05', 'tete'), refl: M('s4_05', 'reflechis'),
    sept: M('s4_06', 'sept'), miroir: M('s4_06', 'miroir'),
  };
  C.num(T.num, 4);
  C.carton(T.prenom, T.prenom + 4.5, 'N°4', 'BERNARD', 'rat-taupe nu  ·  Afrique de l\'Est');
  C.eti(T.saucisse, 'SAUCISSE × FANTÔME', W * .5, 150, T.poils - .1);
  C.tam(T.poils, '0 POIL', W * .25, H * .3, T.fripe + 1, ROUGE, .1);
  C.eti(T.fripe, 'TOUT FRIPÉ', W * .7, 160, T.dents);
  C.eti(T.levres, 'LES LÈVRES DERRIÈRE LES DENTS. OUI.', W * .5, 150, F('s4_00') + .5);
  C.tam(T.concours + .2, '0 VICTOIRE', W * .7, H * .3, T.fiche + 1, '#7a4a24');
  C.mot(T.heros, 'SUPER-HÉROS', 'version rongeur', JAUNE, F('s4_01') + .6);
  C.add((c, t) => barres(c, t, T.souris - .2, T.vieillit - .1, [['SOURIS', 3, '#c8c8c8', '2 À 3 ANS', T.souris], ['BERNARD', 31, '#f2b8a6', 'PLUS DE 30 ANS !', T.trente - .2]], 37, 440, 330, 640));
  son('pop', T.souris, .4); son('ding', T.trente + 1, .4);
  C.eti(T.record, 'RECORD : PLUS DE 37 ANS', W * .5, 150, T.vieillit);
  C.eti(T.vieillit, 'IL NE VIEILLIT PRESQUE PAS', W * .5, 150, T.gp - .2);
  C.eti(T.gp, 'PAPI · 100 MÈTRES', W * .5, 150, T.slip);
  C.tam(T.slip, 'EN SLIP', W * .5, H * .25, F('s4_02') + .5, '#2a8ad0', -.08, 90);
  C.mot(T.cancer, 'LE CANCER ?', 'extrêmement rare chez lui', '#ffb3c0', F('s4_03') + .5);
  C.eti(T.open, 'OPEN SPACE · SOUS TERRE', W * .5, 150, T.astuce);
  C.cpt(T.dixhuit - .2, 0, 18, ' MIN', W * .5, H * .22, 150, 'sans oxygène', T.carbu - .2);
  C.eti(T.carbu, 'ESSENCE → ÉLECTRIQUE', W * .5, 150, T.ralentit - .2);
  C.add((c, t) => moniteur(c, t, T.ralentit - .3, F('s4_04') + .5, () => 1, W - 340, 220, cle(t, [[T.ralentit, 1.6], [T.ralentit + 1.5, .5]])));
  son('coeur', T.ralentit + .4, .55); son('coeur', T.ralentit + 2.4, .45);
  C.lst(D('s4_05') - .2, [['EN FORME À 80 ANS', T.forme, true], ['APNÉE DE CHAMPION', T.plongeur, true], ['SA TÊTE', T.tete, false]], W - 420, 170, 'LE PACK BERNARD', F('s4_05') + .5);
  son('tension', T.tete - .2, .3);
  C.eti(T.refl, 'RÉFLÉCHIS BIEN.', W * .3, 170, F('s4_05') + .5);
  C.note(T.sept - .3, 7.5, 'BERNARD', T.miroir - .2);
  C.add((c, t) => fissure(c, t, T.miroir + .2, F('s4_06') + .8, W * .56, H * .4)); son('fissure', T.miroir + .2, .55);
  C.add((c, t) => { if (t > T.miroir) etiquette(c, t, T.miroir + .5, F('s4_06') + .8, 'LE MIROIR, CHAQUE MATIN', W * .5, 150); });
  // têtes : la tête est à droite, ~ 330 unités devant l'origine
  const HX = BX + 330 * BS * .5, HY = TSOL - 150;
  const tete = V(HX, HY, 2.1), moyen = V(BX + 100, TSOL - 160, 1.35), proche = V(HX - 60, HY, 1.7);
  const cam0 = [[S.debut, ...LARGE], [T.prenom - .3, ...moyen], [T.saucisse, ...tete], [T.poils, ...moyen], [T.dents - .2, ...V(HX + 70, HY + 40, 2.6)], [D('s4_01'), ...moyen], [T.heros, ...proche],
  [D('s4_02'), ...LARGE], [T.gp, ...V(1000, TSOL - 150, 1.2)], [D('s4_03'), ...proche], [D('s4_04'), ...LARGE], [T.dixhuit, ...moyen], [T.ralentit, ...tete], [D('s4_05'), ...moyen], [T.tete, ...V(HX + 40, HY, 2.6)],
  [D('s4_06'), ...proche], [T.miroir, ...tete]];
  const cam = rythme(cam0, 's4', [() => moyen, () => proche, () => tete, () => V(BX, TSOL - 120, 1.15)]);
  const JEU = [
    ...actions('s4_00', [['numero', .8, 'take'], ['bernard', 1.4, 'fier'], ['bon', 1.2, 'penche', { a: -.1 }], ['mentir', 1, 'emote', { e: 'sueur' }], ['saucisse', 1, 'take'], ['fantome', 1.6, 'tremble', { e: 'sueur' }], ['poils', 1.4, 'retrecit'], ['fripe', 1.4, 'oui'], ['dents', 1.8, 'fier', { e: 'eclair' }], ['levres', 2, 'oui'], ['terre', 1.4, 'emote', { e: '?' }]]),
    ...actions('s4_01', [['concours', 1.8, 'triste'], ['fiche', 1.4, 'non'], ['pouvoirs', 2.2, 'fier', { e: 'eclair' }]]),
    ...actions('s4_02', [['souris', 1.4, 'emote', { e: '?' }], ['bernard', 1.2, 'take', {}, 1], ['30', 1.6, 'fier'], ['record', 1.8, 'danse'], ['vieillit', 1.4, 'fier', { e: 'eclair' }], ['coeur', 1.4, 'oui'], ['slip', 1.6, 'take', { e: 'sueur' }]]),
    ...actions('s4_03', [['cancer', 1.6, 'fier', { e: 'eclair' }], ['milliers', 1.4, 'oui'], ['rare', 1.4, 'danse']]),
    ...actions('s4_04', [['meilleur', 1.2, 'take'], ['collegues', 1.6, 'regarde', { r: [-.5, 0] }], ['entasses', 1.8, 'retrecit'], ['air', 1.6, 'emote', { e: 'sueur' }], ['open', 1.6, 'boude'], ['astuce', 1, 'take'], ['prive', 3.4, 'gonfle', { e: 'sueur' }], ['carburant', 1.6, 'emote', { e: 'eclair' }], ['ralentit', 3, 'dort']]),
    ...actions('s4_05', [['forme', 1.4, 'hop', { n: 2, h: 70 }], ['plongeur', 1.8, 'gonfle'], ['tete', 1.2, 'take'], ['reflechis', 2, 'boude']]),
    ...actions('s4_06', [['sept', 1.2, 'oui'], ['courage', 1.6, 'fier'], ['miroir', 2.2, 'tremble', { e: 'sueur' }]]),
  ];
  const ins = C.ins;
  ins(P('s4_02', 'souris'), '#ffd9a8', (c, d) => { souris(c, 700, 860, 2, d); gateau(c, 1300, 900, 1.6, 3, d, '3'); titre(c, 'UNE SOURIS : 2 À 3 ANS', W / 2, 140, 64, { couleur: BRUN, contour: CREME }); });
  ins(P('s4_02', '30'), '#ffb070', (c, d) => { ratTaupe(c, 620, 900, 1, { sourire: 1.2, regard: [-.1, .2], lunettes: 1 }); gateau(c, 1320, 920, 2, 9, d, '30+'); confettis(c, d + 10, 10, 99); });
  { const [a] = P('s4_02', 'grand'), [, b] = P('s4_02', 'slip'), sl = M('s4_02', 'slip');
    ins([a, b], '#7ac04a', (c, d) => { sol(c, 880, '#c8643a'); c.strokeStyle = '#fff'; c.lineWidth = 8; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(-20, 940 + i * 60); c.lineTo(W + 20, 940 + i * 60); c.stroke(); } const x = 200 + d * 260; c.fillStyle = '#fff'; for (let i = 0; i < 8; i++) if (i % 2) c.fillRect(1700, 880 + i * 25, 30, 25); bonhomme(c, x, 1010, 1.15, { animal: 'tortue', cheveux: 'chauve', couleurCheveux: '#ddd', lunettes: 1, jambes: d * 14, brasG: Math.sin(d * 14) * 1.1, brasD: -Math.sin(d * 14) * 1.1, bouche: 'grand', slip: a + d > sl ? 1 : 0, haut: '#3a7bd5' }); for (let i = 0; i < 6; i++) { c.strokeStyle = 'rgba(255,255,255,.8)'; c.lineWidth = 8; c.beginPath(); c.moveTo(x - 140 - i * 20, 640 + i * 50); c.lineTo(x - 260 - i * 30, 640 + i * 50); c.stroke(); } titre(c, 'PAPI · 100 M', W / 2, 140, 70, { couleur: CREME, contour: BRUN }); });
  }
  ins(P('s4_03', 'cancer'), '#40c9ff', (c, d) => { bouclier(c, W / 2 + 120, H / 2 + 30, 1.6, d); ratTaupe(c, W / 2 - 330, 870, .9, { sourire: 1.1, regard: [.3, 0], lunettes: 0 }); });
  ins(P('s4_04', 'carburant'), '#bfe6ff', (c, d) => { sol(c, 880, '#6a6a72'); c.fillStyle = '#fff'; for (let i = 0; i < 8; i++) c.fillRect(((i * 300 - d * 900) % (W + 300) + W + 300) % (W + 300) - 150, 960, 160, 20); const el = a0 => d > a0; voiture(c, W / 2, 900, 1.6, d, el(M('s4_04', 'electrique') - P('s4_04', 'carburant')[0])); titre(c, 'ESSENCE → ÉLECTRIQUE', W / 2, 140, 70, { couleur: BRUN, contour: CREME }); });
  ins(P('s4_05', 'plongeur'), '#2a7ad0', (c, d) => { for (let i = 0; i < 20; i++) rond(c, hash(i) * W, (hash(i + 3) * H - d * 60 + H) % H, 4 + hash(i) * 6, 'rgba(255,255,255,.3)'); plongeur(c, 760, 620, 1.1, d); ratTaupe(c, 1400, 760, 1, { sourire: 1, regard: [-.4, 0], ferme: .7 }); titre(c, 'BERNARD : 18 MIN', 1400, 450, 54, { couleur: CREME, contour: BRUN }); });
  ins(P('s4_06', 'miroir'), '#e8f0ff', (c, d) => { plein(c, '#c8904a', BRUN, 10); c.beginPath(); c.ellipse(W / 2, H / 2 + 20, 380, 470, 0, 0, 7); remplir(c); plein(c, '#d8ecf8'); c.beginPath(); c.ellipse(W / 2, H / 2 + 20, 330, 420, 0, 0, 7); remplir(c); c.save(); c.clip(); ratTaupe(c, W / 2 - 150, 820, 1.6, { regard: [-.1, .25], sourire: -.4, ferme: .2 }); c.restore(); fissure(c, d, .9, 999, W / 2 + 40, H / 2 - 60); });
  const foule = [[300, .8, 1], [1600, .75, -1], [520, .6, -1], [1380, .62, 1], [1800, .55, 1], [120, .58, -1]];
  const ACT = activiteBernard(T, S, JEU);
  return (c, t) => {
    const course = fenetre(t, T.gp, F('s4_02') + .2, .3);
    const co2 = clamp(sstep(T.air, T.air + 2, t) - sstep(T.attend, F('s4_04') + 1.5, t)) * .75;
    const lun = fenetre(t, T.heros, F('s4_02') + .3, .3);
    const ferme = Math.max(clignement(t, 21), fenetre(t, T.ralentit, F('s4_04'), .5) * .6, fenetre(t, T.refl, T.refl + .5, .12));
    const nf = clamp((t - T.collegues) / 1.5) * (1 - sstep(F('s4_04'), F('s4_04') + .5, t));
    sceneTunnel(c, t, plans(t, cam), (c) => {
      if (nf > 0) foule.forEach(([x, s, dir], i) => { c.save(); c.globalAlpha = clamp(nf * 2 - i * .25); c.translate(x, 0); c.scale(dir, 1); ratTaupe(c, 0, TSOL - 10, s * BS * .55, { marche: t * 3 + i, ferme: clignement(t, i), regard: [.4, 0], sourire: .5, mache: t * 4 + i }); c.restore(); });
      const bx = BX + Math.sin((t - S.debut) * .21) * 60, marche = course > .5 ? t * 14 : t * 2.6;
      const kB = libre(t, JEU) * (1 - course);
      jouer(c, 'rat', bx, TSOL, BS, t, JEU, { ferme, sourire: .6 + fenetre(t, T.fiche, T.heros + 2, .3) * .6 - fenetre(t, T.tete, F('s4_05'), .3) * .5 }, (o) => ratTaupe(c, bx, TSOL, BS, { marche, ferme: o.ferme, regard: o.regard, sourire: o.sourire, lunettes: lun, mache: fenetre(t, T.dents, T.levres + 2, .3) * t * 5 || (kB > .5 ? t * 6 : 0) }), 4);
      ACT.dessine(c, t, bx, TSOL, BS, kB);
    }, { co2 });
    // lignes de vitesse pendant la course
    if (course > 0) { c.save(); c.globalAlpha = course * .7; c.strokeStyle = '#fff6dc'; c.lineWidth = 6; c.lineCap = 'round'; for (let i = 0; i < 10; i++) { const y = 500 + hash(i) * 400, x = ((-t * 2400 + hash(i + 4) * W) % W + W) % W; c.beginPath(); c.moveTo(x, y); c.lineTo(x + 180, y); c.stroke(); } c.restore(); }
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== N°3 PAPY JEAN-CLAUDE
function secPapy() {
  const S = TL.S.s3, C = Calques();
  const T = {
    num: M('s3_00', 'numero'), requin: M('s3_00', 'requin'), enorme: M('s3_00', 'enorme'), cinq: M('s3_00', 'cinq'), fonce: M('s3_00', 'fonce'), vitesse: M('s3_00', 'vitesse'), km: M('s3_00', 'kilometre'),
    papy: M('s3_01', 'papy'), lent: M('s3_01', 'lent'), presse: M('s3_01', 'presse'), vie: M('s3_01', 'vie', 2), long: M('s3_01', 'long'),
    an2016: M('s3_02', '2016', 1, .05), crist: M('s3_02', 'cristallin'), resultat: M('s3_02', 'resultat'), soix: M('s3_02', '270'), quatre: M('s3_02', '400'),
    louis: M('s3_03', 'louis'), elec: M('s3_03', 'electricite'), tele: M('s3_03', 'tele'), internet: M('s3_03', 'internet'), vert: M('s3_03', 'vertebre'),
    adulte: M('s3_04', 'adulte'), adol: M('s3_04', 'adolescence'), crise: M('s3_04', 'crise'), parents: M('s3_04', 'parents'),
    parasite: M('s3_05', 'parasite'), recap: M('s3_05', 'recapitulons'), vieux: M('s3_05', 'vieux'), lentP: M('s3_05', 'lent'), mal: M('s3_05', 'mal'), toujours: M('s3_05', 'toujours'), respect: M('s3_05', 'respect'),
    froid: M('s3_06', 'froid'), cm: M('s3_06', 'centimetre'), lentement: M('s3_06', 'lentement'),
    huit: M('s3_07', 'huit'), mieux: M('s3_07', 'mieux'),
  };
  C.num(T.num, 3);
  son('tension', T.requin, .45);
  C.mot(T.cinq - .2, 'PLUS DE 5 MÈTRES', 'un monstre des abysses', '#8fd0ff', T.fonce + .3);
  C.mot(T.km, '1 KM/H', '…à fond', JAUNE, F('s3_00') + .8); son('ralenti', T.km + .1, .5);
  C.eti(T.km + 2.2, 'DÉPASSÉ PAR UN ESCARGOT', W * .5, 150, D('s3_01') + 1.5);
  C.carton(T.papy, T.papy + 5, 'N°3', 'PAPY JEAN-CLAUDE', 'requin du Groenland  ·  océan Arctique');
  C.eti(T.lent, 'LE PLUS LENT DU MONDE (SANS DOUTE)', W * .5, 150, T.presse - .1);
  C.tam(T.presse, 'PAS PRESSÉ', W * .7, H * .3, T.vie, '#2a8ad0');
  C.eti(T.long, 'TRÈS, TRÈS LONG', W * .5, 150, F('s3_01') + .5);
  C.mot(T.an2016, '2016', 'des scientifiques mènent l\'enquête', '#8fd0ff', T.crist - .1);
  C.eti(T.crist, 'L\'ÂGE ? DANS LE CRISTALLIN DE L\'ŒIL', W * .5, 150, T.resultat);
  C.cpt(T.soix - 1, 0, 270, ' ANS', W * .5, H * .25, 160, 'au moins', T.quatre - .2);
  C.cpt(T.quatre - .2, 270, 400, ' ANS ?', W * .5, H * .25, 170, 'peut-être même', F('s3_02') + .8);
  C.add((c, t) => frise(c, t, M('s3_03', 'franchement') - .3, F('s3_03') + .4, [[1643, 'LOUIS XIV', T.louis, '#b8862a'], [1880, 'ÉLECTRICITÉ', T.elec, '#d08a00'], [1950, 'TÉLÉ', T.tele, '#c03a5a'], [1995, 'INTERNET', T.internet, '#1a6a9a']], 1600, 2030, [1625, 'PAPY NAÎT ?', D('s3_03') + .6]));
  [T.louis, T.elec, T.tele, T.internet].forEach(x => son('pop', x, .4));
  C.eti(T.vert, 'LE VERTÉBRÉ LE PLUS VIEUX CONNU', W * .5, 150, F('s3_03') + .4);
  C.cpt(T.adulte + .2, 0, 150, ' ANS', W * .5, H * .25, 160, 'pour devenir adulte', T.crise - .2);
  C.eti(T.crise, 'CRISE D\'ADO : 150 ANS', W * .5, 150, T.parents);
  C.tam(T.parents, 'COURAGE, LES PARENTS', W * .5, H * .3, F('s3_04') + .5, '#8a3ab8', -.06, 64);
  son('pop', T.parasite + .5, .4);
  C.lst(T.recap, [['VIEUX', T.vieux, false], ['LENT', T.lentP, false], ['VOIT MAL', T.mal, false], ['TOUJOURS LÀ', T.toujours, true]], W - 420, 170, 'BILAN DE PAPY', T.respect);
  C.eti(T.respect, 'RESPECT, PAPY.', W * .5, 150, F('s3_05') + .6); son('anges', T.respect, .3);
  C.mot(T.froid, 'LE FROID', 'tout son corps tourne au ralenti', '#b8ecff', T.cm - .3);
  C.cpt(T.cm - .2, 0, 1, ' CM / AN', W * .5, H * .22, 140, 'de croissance', T.lentement);
  C.eti(T.lentement, 'LENT = LONGTEMPS', W * .5, 150, F('s3_06') + .5);
  C.note(T.huit - .3, 8, 'PAPY JEAN-CLAUDE', T.mieux - 1.2);
  C.eti(T.mieux - .9, 'QUI FAIT MIEUX ?', W * .5, 150, F('s3_07') + .6);
  const JEU = [
    ...actions('s3_00', [['fonce', 2.4, 'tremble', { e: 'sueur' }], ['kilometre', 2, 'fier', { e: 'eclair' }]]),
    ...actions('s3_01', [['papy', 1.4, 'fier'], ['lent', 1.4, 'oui'], ['excuse', 1.2, 'emote', { e: '?' }], ['presse', 1.8, 'dort'], ['vie', 1.6, 'fier', {}, 1], ['long', 2.4, 'dort']]),
    ...actions('s3_02', [['scientifiques', 1.4, 'emote', { e: '?' }], ['cristallin', 1.6, 'penche', { a: .08 }], ['270', 1.2, 'take'], ['400', 2, 'fier', { e: 'etoiles' }]]),
    ...actions('s3_03', [['louis', 1.8, 'fier', { e: 'eclair' }], ['electricite', 1.2, 'emote', { e: '?' }], ['tele', 1.2, 'non'], ['internet', 1.4, 'non'], ['franchement', 2, 'rire'], ['vertebre', 2, 'fier', { e: 'etoiles' }]]),
    ...actions('s3_04', [['rapide', 1.6, 'dort'], ['150', 1.2, 'take'], ['adolescence', 2, 'boude'], ['crise', 1.6, 'boude'], ['parents', 1.8, 'emote', { e: 'sueur' }]]),
    ...actions('s3_05', [['parasite', 1.2, 'take'], ['abime', 1.6, 'tremble'], ['vieux', 1, 'oui'], ['lent', 1, 'dort', {}, 1], ['mal', 1.2, 'emote', { e: '?' }], ['toujours', 1.8, 'fier', { e: 'eclair' }], ['respect', 2, 'emote', { e: 'coeurs' }]]),
    ...actions('s3_06', [['secret', 1.2, 'emote', { e: '?' }], ['froid', 1.6, 'tremble', { e: 'froid' }], ['ralenti', 2, 'dort'], ['centimetre', 1.2, 'oui'], ['longtemps', 1.8, 'fier']]),
    ...actions('s3_07', [['huit', 1.2, 'oui'], ['ira', 2, 'triste'], ['mieux', 1.4, 'emote', { e: '?' }]]),
  ];
  const ins = C.ins;
  ins(P('s3_00', 'cinq'), '#1a3a5a', (c, d) => { requin(c, 900, 560, .75 * easeOut(clamp(d / .6)), { t: d, regard: [.3, 0], sourire: 0 }); bonhomme(c, 1580, 900, .55, { animal: 'ours', haut: '#e0a030', yeux: 'ronds', bouche: 'o', sueur: 1 }); c.strokeStyle = JAUNE; c.lineWidth = 10; c.beginPath(); c.moveTo(380, 860); c.lineTo(1420, 860); c.moveTo(380, 830); c.lineTo(380, 890); c.moveTo(1420, 830); c.lineTo(1420, 890); c.stroke(); titre(c, '5 MÈTRES', 900, 930, 70, { couleur: JAUNE, contour: BRUN }); titre(c, '1,80 M', 1580, 960, 40, { couleur: CREME, contour: BRUN }); });
  ins(P('s3_02', 'cristallin'), '#f6e6c8', (c, d) => { oeilCoupe(c, W / 2, H / 2 + 20, 340, d); titre(c, 'COMME LES CERNES D\'UN ARBRE', W / 2, 120, 60, { couleur: BRUN, contour: CREME }); });
  ins(P('s3_03', 'louis'), '#c8a0ff', (c, d) => { sol(c, 900, '#8a5ac8'); bonhomme(c, 700, 980, 1.4, { animal: 'lion', cheveux: 'perruque', couleurCheveux: '#5a3a1a', haut: '#3a4ad5', bas: ROUGE, bouche: 'sourire', brasD: 1.6 }); requin(c, 1350, 620, .32, { t: d, regard: [-.2, .2], sourire: .8 }); titre(c, 'LOUIS XIV', 700, 170, 80, { couleur: JAUNE, contour: BRUN }); titre(c, 'BÉBÉ PAPY', 1350, 470, 50, { couleur: CREME, contour: BRUN }); });
  { const [a, b] = P('s3_03', 'electricite'), te = M('s3_03', 'tele'), it = M('s3_03', 'internet');
    ins([a, b], '#ffd23f', (c, d) => { const tt = a + d; ampoule(c, 480, 620, 1.7, true); if (tt > te - .1) tele(c, W / 2, 640, 1.2, d); if (tt > it - .1) ordi(c, 1440, 700, 1.1); croix(c, W / 2, H / 2 + 40, 520, clamp((d - (b - a) + 1.0) / .3)); titre(c, 'TOUT ÇA, IL L\'A RATÉ', W / 2, 140, 64, { couleur: BRUN, contour: CREME }); });
  }
  ins(P('s3_04', 'crise'), '#8a3ab8', (c, d) => { porte(c, 1350, 1000, 1.5, clamp((d - .2) / .15)); requin(c, 640, 560, .5, { t: d, regard: [.3, .1], sourire: -1, ferme: .4 }); c.strokeStyle = BRUN; c.lineWidth = 16; c.beginPath(); c.arc(820, 480, 70, Math.PI * 1.1, Math.PI * 1.9); c.stroke(); rond(c, 760, 500, 28, '#1a1a1a'); rond(c, 880, 500, 28, '#1a1a1a'); if (d > .35) titre(c, 'BAM !', 1350, 260, 130, { couleur: ROUGE, contour: '#fff', echelle: 1 + (1 - easeOut(clamp((d - .35) / .2))) * .8 }); });
  ins(P('s3_04', 'parents'), '#ffb070', (c, d) => { requin(c, 640, 520, .45, { t: d, regard: [-.1, .2], sourire: -.8, ferme: .5 }); requin(c, 1300, 680, .45, { t: d + 1, regard: [-.1, .2], sourire: -.8, ferme: .5 }); emote(c, 'sueur', 800, 460, 160, d, 1); emote(c, 'sueur', 1460, 620, 160, d, 1); titre(c, '150 ANS D\'ADO…', W / 2, 140, 64, { couleur: BRUN, contour: CREME }); });
  ins(P('s3_05', 'parasite'), '#c0e0a0', (c, d) => { oeil(c, W / 2, H / 2, 260, { iris: '#1e2a33', trait: '#2e2620', paupiere: '#76695d', rx: Math.sin(d) * .3, ferme: .2, ratio: 1 }); c.strokeStyle = '#e8e070'; c.lineWidth = 30; c.lineCap = 'round'; c.beginPath(); c.moveTo(W / 2 + 60, H / 2 + 40); c.bezierCurveTo(W / 2 + 120, H / 2 + 200, W / 2 + 30 + Math.sin(d * 4) * 60, H / 2 + 320, W / 2 + 90 + Math.sin(d * 4 + 1) * 80, H / 2 + 440); c.stroke(); rond(c, W / 2 + 100, H / 2 + 440, 8, BRUN); titre(c, 'COUCOU', W / 2 + 330, H / 2 + 380, 54, { couleur: CREME, contour: BRUN }); });
  const cam0 = [[S.debut, 0, 0, 1], [T.enorme, ...V(1000, 520, 1.4)], [T.km, ...LARGE], [D('s3_01'), ...V(900, 500, 1.25)], [T.papy - .3, ...V(1150, 470, 1.6)], [T.lent, ...V(900, 520, 1.15)], [D('s3_02'), ...V(1000, 520, 1.3)],
  [T.crist, ...V(1300, 470, 2.4)], [T.resultat, ...V(900, 520, 1.2)], [D('s3_03'), 0, -60, 1.05], [D('s3_04'), ...V(1100, 480, 1.5)], [D('s3_05'), ...V(1300, 470, 2.4)], [T.recap, ...V(900, 520, 1.25)],
  [T.respect, ...V(1150, 470, 1.6)], [D('s3_06'), ...LARGE], [T.cm, ...V(950, 520, 1.3)], [D('s3_07'), ...V(1150, 480, 1.5)]];
  const cam = rythme(cam0, 's3', [() => V(1000, 520, 1.3), () => V(1200, 470, 1.75), () => LARGE, () => V(900, 540, 1.15)]);
  const ACT = activitePapy(T, S);
  return (c, t) => {
    const u = t - S.debut, x = 600 + u * 3.2, y = 520 + Math.sin(u * .4) * 18;
    const sombre = 1 - sstep(T.vitesse, T.km + .3, t);
    sceneArctique(c, t, plans(t, cam), (c) => {
      jouer(c, 'requin', x, y, .95, t, JEU, { ferme: clignement(u, 31, 5), sourire: t > T.km ? .6 : 0, regard: t < T.papy ? [.4, 0] : null }, (o) => requin(c, x, y, .95, { t: u, ferme: o.ferme, regard: o.regard, sourire: o.sourire, bouquet: fenetre(t, T.respect, F('s3_05') + .3, .3), parasite: t > T.parasite ? 1 : 0 }), 3);
      ACT.dessine(c, t, x, y, 1);
      const de = t - T.km - 1.2; if (de > 0 && de < 9) escargot(c, -200 + de * 300, 1010, 1.3, t);
    });
    if (sombre > 0) { c.save(); c.fillStyle = `rgba(0,6,14,${sombre * .65})`; c.fillRect(0, 0, W, H); c.restore(); }
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== N°2 GÉRARD
function secGerard() {
  const S = TL.S.s2, C = Calques();
  const T = {
    num: M('s2_00', 'numero'), salut: M('s2_00', 'salut'), prenom: M('s2_00', 'gerard'), ourson: M('s2_00', 'ourson'), mm: M('s2_00', 'millimetre'),
    mousses: M('s2_00', 'mousses'), mer: M('s2_00', 'mer'), montagne: M('s2_00', 'montagne'), glace: M('s2_00', 'glace'), partout: M('s2_00', 'partout'), jardin: M('s2_00', 'jardin'), regardent: M('s2_00', 'regarde'),
    tardi: M('s2_01', 'tardigrade'), champion: M('s2_01', 'champion'), presses: M('s2_01', 'presses'),
    sec: M('s2_02', 'sec'), tete: M('s2_02', 'tete'), pattes: M('s2_02', 'pattes'), eau: M('s2_02', 'eau'), boule: M('s2_02', 'boule'), tonnelet: M('s2_02', 'tonnel'), deranger: M('s2_02', 'deranger'),
    mange: M('s2_03', 'mange'), bouge: M('s2_03', 'bouge'), vieil: M('s2_03', 'vieillit'), mort: M('s2_03', 'mort'), pause: M('s2_03', 'pause'),
    indes: M('s2_04', 'indestructible'), froid: M('s2_04', 'froid'), surv1: M('s2_04', 'survit', 1), chaleur: M('s2_04', 'chaleur'), surv2: M('s2_04', 'survit', 2), radia: M('s2_04', 'radiations'), surv3: M('s2_04', 'survit', 3), evid: M('s2_04', 'evidemment'),
    an2007: M('s2_05', '2007', 1, .05), espace: M('s2_05', 'espace'), capsule: M('s2_05', 'capsule'), dehors: M('s2_05', 'dehors'), revenus: M('s2_05', 'revenus'), bebes: M('s2_05', 'bebes'), famille: M('s2_05', 'famille'),
    eau2: M('s2_06', 'eau'), sieste: M('s2_06', 'sieste'), japon: M('s2_06', 'japonais'), trente: M('s2_06', '30', 2), dimanche: M('s2_06', 'dimanche'),
    maths: M('s2_07', 'maths'), fini: M('s2_07', 'fini'), combi: M('s2_07', 'combinaison'), sel: M('s2_07', 'sel'),
    neuf: M('s2_08', 'neuf'), pauseF: M('s2_08', 'pause'), rembob: M('s2_08', 'rembobiner'),
  };
  C.num(T.num, 2);
  C.carton(T.prenom, T.prenom + 4.5, 'N°2', 'GÉRARD', 'tardigrade  ·  « ourson d\'eau »  ·  partout');
  C.eti(T.ourson, '« OURSON D\'EAU »', W * .7, 160, T.mm - .1);
  C.eti(T.mm, 'MOINS D\'1 MILLIMÈTRE', W * .7, 160, T.mousses - .2);
  C.lst(T.mousses - .3, [['LES MOUSSES', T.mousses, true], ['LA MER', T.mer, true], ['LA MONTAGNE', T.montagne, true], ['LA GLACE', T.glace, true]], W - 420, 170, 'IL VIT DANS…', T.partout + .5);
  C.tam(T.partout, 'PARTOUT.', W * .7, H * .62, T.jardin, ROUGE, -.1, 90);
  C.eti(T.jardin, 'PEUT-ÊTRE DANS TON JARDIN', W * .5, 150, T.regardent + .2);
  son('tension', T.regardent - .2, .35);
  C.eti(T.tardi, 'TARDIGRADE = « QUI MARCHE LENTEMENT »', W * .5, 150, T.champion + 1);
  C.tam(T.presses, 'LES PRESSÉS NE GAGNENT JAMAIS', W * .5, H * .3, F('s2_01') + .6, '#2a8ad0', -.06, 56);
  C.eti(T.tonnelet, '« TONNELET »', W * .7, 160, T.deranger - .3);
  son('gloup', T.eau, .3); son('crunch', T.boule, .25); son('tampon', T.deranger + .3, .3);
  C.lst(T.mange - .3, [['MANGER', T.mange, false], ['BOUGER', T.bouge, false], ['VIEILLIR', T.vieil, false]], W - 420, 170, 'EN MODE PAUSE :', T.mort);
  C.eti(T.mort, 'PAS LA MORT. PAS LA VIE NON PLUS.', W * .5, 150, T.pause - .1);
  C.add((c, t) => iconePause(c, t, T.pause, F('s2_03') + .5, W * .74, H * .4)); son('tampon', T.pause, .4);
  C.mot(T.froid - .2, '−272 °C', 'presque le zéro absolu', '#b8ecff', T.surv1 + 1.3);
  C.tam(T.surv1, 'IL SURVIT', W * .5, H * .58, T.surv1 + 1.5, VERT, -.08);
  C.mot(T.chaleur - .2, 'PLUS DE 100 °C', 'pendant quelques minutes', '#ffb070', T.surv2 + 1.3);
  C.tam(T.surv2, 'IL SURVIT', W * .5, H * .58, T.surv2 + 1.5, VERT, .06);
  C.mot(T.radia - .2, 'RADIATIONS', 'des centaines de fois la dose mortelle', '#d6ff7a', T.surv3 + 1.3);
  C.tam(T.surv3, 'IL SURVIT', W * .5, H * .58, T.surv3 + 1.4, VERT, -.1);
  C.eti(T.evid, 'ÉVIDEMMENT.', W * .5, 150, F('s2_04') + .6);
  C.mot(T.an2007, '2007', 'des tardigrades dans l\'espace', '#8fd0ff', T.espace + 1.2);
  son('whoosh', T.espace, .5);
  C.tam(T.capsule + .4, 'PAS DE CAPSULE', W * .7, H * .3, T.dehors, ROUGE);
  C.eti(T.dehors, 'DEHORS. DANS LE VIDE.', W * .5, 150, T.revenus - .2);
  [0, 1, 2].forEach(i => son('pop', T.bebes + .2 + i * .3, .4));
  C.eti(T.famille, 'RETOUR DE L\'ESPACE… AVEC UNE FAMILLE', W * .5, 150, F('s2_05') + .6);
  son('gloup', T.eau2, .45); son('boing', T.eau2 + 1, .3);
  C.eti(T.japon, 'JAPON : PLUS DE 30 ANS AU CONGÉLATEUR', W * .5, 150, T.trente);
  C.cpt(T.trente, 0, 30, ' ANS', W * .5, H * .24, 160, 'de sieste', T.dimanche - .2);
  C.eti(T.dimanche, 'MEILLEURE HUMEUR QUE TOI LE DIMANCHE', W * .5, 150, F('s2_06') + .6);
  C.add((c, t) => iconePause(c, t, T.maths, T.fini, W * .74, H * .4)); son('tampon', T.maths, .4);
  C.eti(T.maths - .2, 'CONTRÔLE DE MATHS ? PAUSE.', W * .4, 160, T.fini, .04);
  C.eti(T.combi + .2, 'SANS COMBINAISON', W * .4, 160, T.sel - .2, .04);
  C.eti(T.sel, 'PLUS PETIT QU\'UN GRAIN DE SEL', W * .5, 150, F('s2_07') + .5);
  C.note(T.neuf - .3, 9, 'GÉRARD', T.rembob - 1.2);
  C.eti(T.pauseF, 'PAUSE ≠ IMMORTEL', W * .5, 150, T.rembob - .3);
  C.add((c, t) => vhs(c, t, T.rembob, S.fin)); son('rembobinage', T.rembob, .5);
  // déplacements : il marche sur la branche quand il n'est pas en tonnelet
  const JEU = [
    ...actions('s2_00', [['numero', .8, 'take'], ['reconnais', 1.4, 'fier'], ['ourson', 1.6, 'danse'], ['millimetre', 1.4, 'retrecit'], ['mousses', .8, 'hop', { h: 60 }], ['mer', .8, 'hop', { h: 60 }], ['montagne', .8, 'hop', { h: 60 }], ['glace', 1.2, 'tremble', { e: 'froid' }], ['partout', 1.6, 'fier', { e: 'eclair' }], ['jardin', 1.6, 'penche'], ['regarde', 2.2, 'regarde', { r: [-.12, .25] }]]),
    ...actions('s2_01', [['lentement', 2, 'oui'], ['champion', 1.8, 'fier', { e: 'eclair' }], ['presses', 1.6, 'non']]),
    ...actions('s2_02', [['sec', 1.8, 'tremble', { e: 'sueur' }], ['incroyable', 1.2, 'take'], ['deranger', 2, 'dort']]),
    ...actions('s2_03', [['mange', 4, 'dort'], ['pause', 2, 'dort']]),
    ...actions('s2_04', [['indestructible', 1.8, 'fier', { e: 'eclair' }], ['survit', 1, 'hop', { h: 60 }, 1], ['survit', 1, 'hop', { h: 60 }, 2], ['survit', 1, 'hop', { h: 60 }, 3], ['evidemment', 1.8, 'fier', { e: 'etoiles' }]]),
    ...actions('s2_05', [['bebes', 2.2, 'danse', { e: 'coeurs' }], ['famille', 2, 'fier', { e: 'coeurs' }]]),
    ...actions('s2_06', [['regonfle', 1.2, 'take'], ['pattes', 1, 'hop'], ['tranquillement', 1.8, 'oui', { e: 'notes' }], ['sieste', 1.8, 'dort', {}, 2], ['humeur', 2, 'rire'], ['dimanche', 1.6, 'danse']]),
    ...actions('s2_07', [['pouvoir', 1.2, 'emote', { e: '?' }], ['fini', 1.4, 'hop', { n: 2, h: 80 }], ['espace', 1.6, 'fier', {}, 1], ['combinaison', 1.6, 'fier', { e: 'eclair' }], ['sel', 1.6, 'retrecit']]),
    ...actions('s2_08', [['neuf', 1.2, 'oui'], ['mourir', 2, 'triste'], ['pause', 1.4, 'dort'], ['rembobiner', 1.2, 'take']]),
  ];
  const ins = C.ins;
  { const [a, b] = P('s2_00', 'mousses'), tm = [M('s2_00', 'mousses'), M('s2_00', 'mer'), M('s2_00', 'montagne'), M('s2_00', 'glace')];
    ins([a, b], '#9fe0ff', (c, d) => {
      titre(c, 'IL VIT…', W / 2, H / 2, 110, { couleur: CREME, contour: BRUN, alpha: 1 - clamp((a + d - tm[0] + .1) / .25) });
      const cases = [['#7ac04a', 'MOUSSE'], ['#2a7ad0', 'MER'], ['#c8d0e0', 'MONTAGNE'], ['#e8f8ff', 'GLACE']];
      cases.forEach(([col, txt], i) => {
        const k = clamp((a + d - tm[i] + .1) / .25); if (k <= 0) return; const x = 120 + (i % 2) * 860, y = 80 + Math.floor(i / 2) * 470;
        c.save(); c.translate(x + 400, y + 220); c.scale(easeOut(k), easeOut(k)); c.translate(-400, -220); plein(c, col, BRUN, 10); c.beginPath(); c.roundRect(0, 0, 800, 440, 30); remplir(c);
        if (i === 1) { c.save(); c.beginPath(); c.roundRect(0, 0, 800, 440, 30); c.clip(); plein(c, '#1a5aa0'); c.beginPath(); c.moveTo(0, 440); for (let xx = 0; xx <= 800; xx += 40) c.lineTo(xx, 260 + Math.sin(xx / 70 + d * 3) * 14); c.lineTo(800, 440); c.closePath(); remplir(c); c.restore(); }
        if (i === 2) { plein(c, '#7a7a8a'); c.beginPath(); c.moveTo(150, 430); c.lineTo(400, 120); c.lineTo(650, 430); c.closePath(); remplir(c); plein(c, '#fff'); c.beginPath(); c.moveTo(320, 220); c.lineTo(400, 120); c.lineTo(480, 220); c.lineTo(440, 205); c.lineTo(400, 235); c.lineTo(360, 205); c.closePath(); remplir(c); }
        if (i === 3) for (let k2 = 0; k2 < 4; k2++) { plein(c, 'rgba(190,230,255,.9)', '#6ab0d8', 6); c.beginPath(); c.roundRect(120 + k2 * 150, 280 - (k2 % 2) * 40, 120, 120, 16); remplir(c); }
        if (i === 0) for (let k2 = 0; k2 < 13; k2++) rond(c, 30 + k2 * 62, 420 - (k2 % 3) * 20, 50, ['#4f8536', '#669c44'][k2 % 2]);
        tardigrade(c, 400, i === 2 ? 300 : 360, .32, { marche: d * 4, regard: [-.1, .2], sourire: 1.2 });
        titre(c, txt, 400, 60, 48, { couleur: '#fff', contour: BRUN }); c.restore();
      });
    });
  }
  ins(P('s2_00', 'jardin'), '#9fe0ff', (c, d) => {
    sol(c, 820, '#5aa03a');
    for (let i = 0; i < 6; i++) { const x = 200 + i * 300; c.strokeStyle = '#2f7a3a'; c.lineWidth = 10; c.beginPath(); c.moveTo(x, 820); c.lineTo(x, 640); c.stroke(); for (let k = 0; k < 6; k++) rond(c, x + Math.cos(k) * 40, 620 + Math.sin(k) * 40, 28, ['#ff8fb0', JAUNE, '#c8a0ff'][i % 3]); rond(c, x, 620, 24, JAUNE); }
    const lx = 900 + Math.sin(d * 1.2) * 300;
    c.save(); c.beginPath(); c.arc(lx, 880, 190, 0, 7); c.clip(); c.fillStyle = '#3e6f2c'; c.fillRect(lx - 200, 680, 400, 400); for (let k = 0; k < 3; k++) tardigrade(c, lx - 110 + k * 110, 960, .22, { marche: d * 5 + k, regard: [-.1, .3], sourire: 1 }); c.restore();
    c.strokeStyle = '#4a3020'; c.lineWidth = 34; c.lineCap = 'round'; c.beginPath(); c.moveTo(lx + 140, 1020); c.lineTo(lx + 260, 1140); c.stroke(); c.strokeStyle = '#d0a040'; c.lineWidth = 22; c.beginPath(); c.arc(lx, 880, 190, 0, 7); c.stroke();
    titre(c, 'TON JARDIN', W / 2, 150, 80, { couleur: CREME, contour: BRUN });
  });
  ins(P('s2_04', 'froid'), '#9fd4f0', (c, d) => { thermometre(c, 560, 820, 1.4, .05, '#40a0ff'); for (let i = 0; i < 10; i++) etoile(c, 900 + hash(i) * 800, 200 + hash(i + 3) * 600, 30 * Math.abs(Math.sin(d * 2 + i)), '#ffffff'); tardigrade(c, 1250, 760, .8, { tonne: 1, ferme: .8, sourire: .2 }); c.save(); c.globalAlpha = .45; c.fillStyle = '#d8f2ff'; c.beginPath(); c.roundRect(1000, 420, 500, 420, 40); c.fill(); c.restore(); titre(c, '−272 °C', 560, 150, 90, { couleur: '#fff', contour: '#1a5a8a' }); });
  ins(P('s2_04', 'chaleur'), '#ff8a4a', (c, d) => { thermometre(c, 460, 820, 1.4, .95, ROUGE); marmite(c, 1150, 780, 1.3, d); tardigrade(c, 1150, 610 + Math.sin(d * 6) * 14, .5, { tonne: 1, ferme: .7, sourire: .5 }); titre(c, '+100 °C', 460, 150, 90, { couleur: '#fff', contour: '#8a2a10' }); });
  ins(P('s2_04', 'radiations'), '#d6ff7a', (c, d) => { radiation(c, 600, H / 2, 260, d); c.save(); c.shadowColor = '#b0ff40'; c.shadowBlur = 60; tardigrade(c, 1300, 760, .9, { tonne: 1, ferme: .6, sourire: .6 }); c.restore(); });
  ins(P('s2_05', '2007'), '#1a1a3a', (c, d) => { for (let i = 0; i < 80; i++) rond(c, hash(i) * W, hash(i + 5) * H, 2 + hash(i) * 2, 'rgba(255,255,255,.8)'); sol(c, 960, '#4a4a5a'); fusee(c, W / 2, 700 - Math.max(0, d - .8) ** 2 * 260, 1.1, d); titre(c, '2007', 300, 160, 110, { couleur: JAUNE, contour: BRUN }); });
  ins(P('s2_06', 'japonais'), '#bfe8ff', (c, d) => { congelateur(c, 700, 1000, 1.6, d); tardigrade(c, 700, 860, .35, { tonne: 1, ferme: 1 }); titre(c, '−20 °C', 700, 420, 64, { couleur: '#1a5a8a', contour: '#fff' }); plein(c, '#fff'); c.beginPath(); c.roundRect(1180, 300, 500, 420, 24); remplir(c); c.fillStyle = ROUGE; c.fillRect(1180, 300, 500, 100); titre(c, 'ANNÉES', 1430, 350, 44, { couleur: '#fff', contour: '#7a1020', ombre: false }); titre(c, String(Math.round(lerp(1, 30, clamp(d / 2.2)))), 1430, 560, 170, { couleur: BRUN, contour: '#fff', ombre: false }); });
  ins(P('s2_06', 'dimanche'), '#ffd9a8', (c, d) => {
    plein(c, '#a06a3a'); c.beginPath(); c.roundRect(240, 700, 900, 200, 20); remplir(c); plein(c, '#fff'); c.beginPath(); c.roundRect(260, 640, 860, 90, 30); remplir(c);
    bonhomme(c, 330, 860, .8, { animal: 'chat', yeux: 'fermes', bouche: 'triste', brasG: 0, brasD: 0, tete: 1.2 }); plein(c, '#7ad0ff'); c.beginPath(); c.roundRect(430, 600, 690, 150, 40); remplir(c); emote(c, 'colere', 330, 420, 170, d, 1);
    plein(c, '#fff'); c.beginPath(); c.arc(1500, 300, 140, 0, 7); remplir(c); c.strokeStyle = BRUN; c.lineWidth = 12; c.beginPath(); c.moveTo(1500, 300); c.lineTo(1500, 190); c.moveTo(1500, 300); c.lineTo(1506, 205); c.stroke(); titre(c, 'MIDI', 1500, 490, 54, { couleur: BRUN, contour: CREME });
    tardigrade(c, 1500, 960, .6, { marche: d * 3, regard: [-.1, .2], sourire: 1.4, bouche: .5 }); emote(c, 'notes', 1500, 700, 130, d, 1);
  });
  { const [a, b] = P('s2_07', 'maths'), pz = M('s2_07', 'pause'), fi = M('s2_07', 'fini');
    ins([a, b], '#f0e6c8', (c, d) => { const tt = a + d, pause = tt > pz && tt < fi; bonhomme(c, 960, 820, 1.2, { animal: 'lapin', yeux: pause ? 'fermes' : tt > fi ? 'ronds' : 'ouverts', bouche: tt > fi ? 'grand' : pause ? 'sourire' : 'triste', brasG: tt > fi ? 2.6 : .4, brasD: tt > fi ? -2.6 : -.4, sueur: !pause && tt < fi ? 1 : 0 }); pupitre(c, 960, 860, 1.2, d); if (pause) { iconePause(c, tt, pz, fi, 1500, 360); emote(c, 'zzz', 1000, 320, 150, d, 1); } });
  }
  ins(P('s2_07', 'sel'), '#ffffff', (c, d) => { plein(c, '#f4f4f8', '#9aa4ae', 8); c.beginPath(); c.roundRect(W / 2 - 180, H / 2 - 160, 360, 360, 30); remplir(c); tardigrade(c, W / 2 + 420, H / 2 + 200, .18, { marche: d * 6, regard: [-.1, .2], sourire: 1.2 }); fleche(c, W / 2 + 700, H / 2 - 100, W / 2 + 480, H / 2 + 110, 1, ROUGE); titre(c, 'UN GRAIN DE SEL', W / 2, 170, 64, { couleur: BRUN, contour: '#fff' }); titre(c, 'GÉRARD', W / 2 + 720, H / 2 - 160, 50, { couleur: ROUGE, contour: '#fff' }); });
  const pos = (t) => 700 + clamp((t - S.debut) / (T.sec - S.debut)) * 500 + clamp((t - T.eau2 - 1) / (F('s2_07') - T.eau2)) * 250;
  const marchant = (t) => (t < T.sec - .5) || (t > T.eau2 + 1 && !(t > T.maths && t < T.fini + .6));
  const shot = (t0, dx, dy, z) => [t0, ...VM(pos(t0) + dx, solY(pos(t0)) + dy, z)];
  const cam0 = [shot(S.debut, 0, -200, 1.4), shot(T.prenom - .2, 110, -210, 2.1), shot(T.ourson, 40, -180, 1.5), shot(T.mousses, 300, -260, 1.2), shot(T.jardin, 110, -200, 1.6), shot(T.regardent, 180, -230, 2.6),
  shot(D('s2_01'), 0, -200, 1.3), shot(D('s2_02'), 100, -200, 1.8), shot(T.tonnelet, 60, -160, 2.3), shot(D('s2_03'), 0, -200, 1.5), shot(D('s2_04'), 0, -200, 1.3), shot(T.evid, 60, -160, 2.2),
  shot(T.revenus, 0, -200, 1.4), shot(T.famille, 60, -180, 1.7), shot(D('s2_06'), 0, -200, 1.5), shot(T.japon, 100, -200, 1.3), shot(T.dimanche, 110, -210, 2), shot(D('s2_07'), 0, -200, 1.4),
  shot(T.combi, 100, -220, 1.8), shot(D('s2_08'), 100, -200, 1.6)];
  const cam = rythme(cam0, 's2', [(t) => VM(pos(t) + 110, solY(pos(t)) - 210, 2.1), (t) => VM(pos(t), solY(pos(t)) - 200, 1.4), (t) => VM(pos(t) + 160, solY(pos(t)) - 230, 2.7), (t) => VM(pos(t) + 40, solY(pos(t)) - 190, 1.7)]);
  const tonneK = (t) => clamp(Math.max(cle(t, [[T.tete, 0], [T.pattes + .4, .5], [T.eau + .6, .85], [T.boule + .5, 1]]) * (1 - sstep(T.eau2, T.eau2 + 1.4, t)), fenetre(t, T.maths, T.fini + .4, .4)));
  const ACT = activiteGerard(T, S);
  return (c, t) => {
    const espace = t > T.espace + .2 && t < T.revenus;
    const tx = pos(t), tonne = tonneK(t), kG = Math.max(.6, libre(t, JEU)) * (tonneK(t) > .5 ? 0 : 1), casque = fenetre(t, T.combi, F('s2_07') + .4, .3) || (espace ? 1 : 0);
    const camv = plans(t, cam), sec = clamp(sstep(T.sec, T.sec + 1.5, t) - sstep(T.eau2, T.eau2 + 1.5, t));
    const regard = (t > T.salut && t < T.ourson) || (t > T.regardent - .3 && t < F('s2_00')) || t > D('s2_08') ? [-.15, .25] : [.6, .05];
    const mefiant = fenetre(t, T.regardent - .2, F('s2_00') + .3, .3);
    const joie = fenetre(t, T.famille, F('s2_05'), .3) + fenetre(t, T.dimanche, F('s2_06'), .3);
    if (espace) {
      const d = t - T.espace;
      sceneEspace(c, t, (c) => { c.save(); c.translate(W * .45 + d * 20, H * .45 + Math.sin(d) * 30); c.rotate(Math.sin(d * .6) * .3); tardigrade(c, 0, 120, .9, { marche: d * 2, casque: 1, ferme: .4 + .3 * Math.sin(d), sourire: .4 }); c.restore(); });
    } else {
      sceneMousse(c, t, camv, (c) => {
        jouer(c, 'tardi', tx, solY(tx), 1, t, tonne > .5 ? JEU.filter(a => a[2] === 'dort' || a[2] === 'fier' || a[2] === 'hop') : JEU, { ferme: Math.max(clignement(t, 3), mefiant * .5, joie * .4), sourire: .7 - mefiant * .9 + joie * .7, regard: (t > T.regardent - .3 && t < F('s2_00')) ? [-.15, .25] : null }, (o) => tardigrade(c, tx, solY(tx), 1, { marche: marchant(t) ? t * 3.2 : 0, regard: o.regard, ferme: o.ferme, sourire: o.sourire, bouche: joie * .5 + fenetre(t, T.ourson, T.ourson + 1.6, .3) * .4 + ACT.bouche(t, kG), salut: fenetre(t, T.salut, T.salut + 1.6, .3), respire: t * 2, tonne, casque }), 2);
        ACT.dessine(c, t, tx, solY(tx), kG, marchant(t));
        // bébés tardigrades de retour de l'espace
        for (let i = 0; i < 3; i++) { const k = clamp((t - T.bebes - .2 - i * .3) / .3) * (1 - sstep(F('s2_05') + .2, F('s2_05') + .6, t)); if (k > 0) { const bx = tx - 260 - i * 130; c.save(); c.globalAlpha = k; tardigrade(c, bx, solY(bx), .32 * (.6 + .4 * k), { marche: t * 5 + i, regard: [.6, 0], sourire: 1.2 }); c.restore(); } }
        pancarte(c, tx + 40, solY(tx) - 130, 'NE PAS\nDÉRANGER', fenetre(t, T.deranger + .1, F('s2_03') + .3, .3), t);
      }, { nuit: 0 });
      if (sec > 0) { c.save(); c.globalCompositeOperation = 'soft-light'; c.fillStyle = `rgba(255,170,60,${sec * .55})`; c.fillRect(0, 0, W, H); c.restore(); }
    }
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== N°1 JOSIANE
function secJosiane() {
  const S = TL.S.s1, C = Calques(), JX = 1060, JY = 430;
  const T = {
    num: M('s1_00', 'numero'), ongle: M('s1_00', 'ongle'), mm: M('s1_00', 'millimetres'), cerveau: M('s1_00', 'cerveau'), coeur: M('s1_00', 'coeur'), os: M('s1_00', 'os'), prenom: M('s1_00', 'josiane'),
    jamais: M('s1_00', 'jamais'), sans: M('s1_00', 'cerveau', 2), aide: M('s1_00', 'aide'),
    fond: M('s1_01', 'fond'), polype: M('s1_01', 'polype'), fabrique: M('s1_01', 'fabrique'), meurent: M('s1_01', 'meurent'), cycle: M('s1_01', 'cycle'),
    vieille: M('s1_02', 'vieille'), frigo: M('s1_02', 'frigo'), coule: M('s1_02', 'coule'), boule: M('s1_02', 'boule'), polype2: M('s1_02', 'polype'), bebe: M('s1_02', 'bebe'), remonte: M('s1_02', 'remonte'),
    papillon: M('s1_03', 'papillon'), chenille: M('s1_03', 'chenille'), gm: M('s1_03', 'grand'), bebe3: M('s1_03', 'bebe'), joues: M('s1_03', 'joues'), encore: M('s1_03', 'encore'), limite: M('s1_03', 'limite'),
    reprog: M('s1_04', 'reprogramment'), immortelle: M('s1_04', 'immortelle'),
    invincible: M('s1_05', 'invincible'), tortue: M('s1_05', 'tortue'), mangee: M('s1_05', 'mangee'), malade: M('s1_05', 'malade'), vieillesse: M('s1_05', 'vieillesse'),
    dix: M('s1_06', 'dix'), reine: M('s1_06', 'reine'), legende: M('s1_06', 'legende'),
  };
  C.num(T.num, 1);
  C.eti(T.ongle, 'QUELQUES MILLIMÈTRES', W * .5, 150, T.cerveau - .2);
  C.lst(T.cerveau - .3, [['CERVEAU', T.cerveau, false], ['CŒUR', T.coeur, false], ['OS', T.os, false]], W - 420, 180, 'ELLE N\'A PAS DE…', T.prenom);
  C.carton(T.prenom, T.prenom + 4.5, 'N°1', 'JOSIANE', 'méduse immortelle  ·  Turritopsis  ·  Méditerranée');
  C.mot(T.jamais, 'JAMAIS DE VIEILLESSE', 'peut-être le seul animal au monde', '#90ffe0', T.sans - .2);
  C.eti(T.sans, 'SANS CERVEAU. ÇA AIDE PAS FORCÉMENT.', W * .5, 150, F('s1_00') + .6);
  C.eti(T.polype, 'UN « POLYPE »', W * .3, 160, T.fabrique, .05);
  C.tam(T.meurent, 'FIN', W * .72, H * .3, T.cycle + .3, '#606060', -.12, 90);
  C.eti(T.cycle, 'LE CYCLE NORMAL', W * .5, 150, F('s1_01') + .5);
  C.eti(T.frigo, 'PLUS RIEN DANS LE FRIGO', W * .5, 150, T.coule - .2);
  C.tam(T.coule, 'ELLE NE MEURT PAS', W * .5, H * .28, T.boule + .3, VERT, -.08, 64);
  son('gloup', T.boule, .4);
  C.eti(T.bebe, 'REDEVENUE BÉBÉ', W * .5, 150, T.remonte - .2);
  C.add((c, t) => vhs(c, t, T.remonte - .1, F('s1_02') + .5)); son('rembobinage', T.remonte - .1, .5);
  C.eti(T.gm, 'MAMIE : 90 ANS → BÉBÉ → MAMIE…', W * .5, 150, T.joues - .2);
  C.eti(T.joues, 'PINCE-JOUES ÉTERNEL', W * .5, 150, T.limite - .2);
  C.mot(T.limite, 'SANS LIMITE', 'en théorie', '#90ffe0', F('s1_03') + .6);
  C.mot(T.reprog, 'REPROGRAMMATION', 'cellules adultes → cellules jeunes', '#90ffe0', T.immortelle - .3);
  C.mot(T.immortelle, 'BIOLOGIQUEMENT IMMORTELLE', 'la seule de l\'épisode', JAUNE, F('s1_04') + .8); son('anges', T.immortelle, .45);
  C.tam(T.invincible, 'PAS INVINCIBLE', W * .7, H * .3, T.tortue, ROUGE);
  son('gloup', T.mangee, .6);
  C.eti(T.vieillesse, 'LA VIEILLESSE ? CONNAIS PAS.', W * .5, 150, F('s1_05') + .5);
  C.note(T.dix - .3, 10, 'JOSIANE', T.reine - .15);
  C.add((c, t) => confettis(c, t, T.dix + 1.5, S.fin)); son('scintille', T.dix + 1.6, .4);
  C.mot(T.legende, 'UNE LÉGENDE', 'sans cerveau, mais immortelle', JAUNE, F('s1_06') + .9);
  const JEU = [
    ...actions('s1_00', [['numero', .8, 'take'], ['petite', 1.4, 'retrecit'], ['cerveau', 1.2, 'emote', { e: '?' }], ['coeur', 1.2, 'non'], ['os', 1.6, 'danse'], ['josiane', 1.6, 'fier', { e: 'eclair' }], ['jamais', 2, 'fier', { e: 'etoiles' }], ['aide', 2, 'rire']]),
    ...actions('s1_01', [['nagent', 1.6, 'danse'], ['bebes', 1.2, 'emote', { e: 'coeurs' }], ['meurent', 1.8, 'triste']]),
    ...actions('s1_02', [['vieille', 1.4, 'tremble', { e: 'sueur' }], ['frigo', 1.4, 'emote', { e: '?' }], ['meurt', 1.4, 'non'], ['remonte', 1.6, 'emote', { e: 'etoiles' }]]),
    ...actions('s1_03', [['papillon', 1.2, 'emote', { e: '?' }], ['joues', 2, 'rire'], ['encore', .8, 'hop', { h: 60 }, 1], ['encore', .8, 'hop', { h: 60 }, 2], ['limite', 2, 'fier', { e: 'eclair' }]]),
    ...actions('s1_04', [['reprogramment', 2, 'tremble', { e: 'eclair' }], ['immortelle', 2.4, 'fier', { e: 'etoiles' }]]),
    ...actions('s1_05', [['attention', 1.2, 'take'], ['invincible', 1.6, 'non'], ['tortue', 1.4, 'take'], ['mange', 1.4, 'tremble', { e: 'sueur' }, 1], ['malade', 1.6, 'triste'], ['vieillesse', 1.6, 'non'], ['connait', 1.8, 'fier', { e: 'eclair' }]]),
    ...actions('s1_06', [['dix', 2.4, 'danse', { e: 'coeurs' }], ['reine', 1.8, 'fier', { e: 'etoiles' }], ['gelee', 1.4, 'boude'], ['legende', 2.4, 'fier', { e: 'eclair' }]]),
  ];
  const ins = C.ins;
  ins(P('s1_00', 'ongle'), '#ffd9a8', (c, d) => { doigt(c, W / 2 - 100, H / 2 + 80, 2.2, 0); const k = easeOut(clamp((d - .4) / .4)); c.save(); c.translate(W / 2 + 140, H / 2 - 20); c.scale(k, k); meduse(c, 0, 0, .14, { t: d, pulse: d * 3, regard: [-.1, .2] }); c.restore(); fleche(c, W / 2 + 500, 200, W / 2 + 200, H / 2 - 60, clamp((d - .6) / .4), ROUGE); titre(c, 'JOSIANE', W / 2 + 560, 160, 60, { couleur: ROUGE, contour: CREME }); });
  ins(P('s1_02', 'frigo'), '#bfe8ff', (c, d) => { congelateur(c, 760, 1000, 1.7, d); plein(c, '#d8eef8', '#9aa4ae', 6); c.beginPath(); c.rect(440, 520, 640, 420); remplir(c); for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(440, 640 + i * 110); c.lineTo(1080, 640 + i * 110); c.stroke(); } for (let i = 0; i < 4; i++) { const q = (d * .6 + i / 4) % 1; c.globalAlpha = 1 - q; papillon(c, 700 + i * 90 + Math.sin(d * 3 + i) * 30, 800 - q * 400, .35, d + i); c.globalAlpha = 1; } meduse(c, 1450, 520, .9, { t: d, pulse: d * 2, sourire: -.6, regard: [-.4, .2], ferme: .3 }); titre(c, 'FRIGO VIDE', W / 2, 140, 70, { couleur: '#1a5a8a', contour: '#fff' }); });
  { const a = M('s1_03', 'ou') - .1, b = M('s1_03', 'recommencait') - .3, bb = M('s1_03', 'bebe'), rg = M('s1_03', 'regrandissait');
    ins([a, b], '#ffb0c8', (c, d) => { const tt = a + d, phase = tt < bb ? 0 : tt < rg ? 1 : 2, gr = phase === 2 ? easeOut(clamp((tt - rg) / 1)) : 0;
      if (phase === 0) { bonhomme(c, 700, 1000, 1.3, { animal: 'lapin', cheveux: 'chignon', couleurCheveux: '#d8d8d8', lunettes: 1, haut: '#a04a8a', bouche: 'sourire' }); gateau(c, 1300, 960, 1.6, 6, d, '90'); }
      else { const sc = lerp(.6, 1.3, gr); bonhomme(c, 900, 1000, sc, { animal: 'lapin', cheveux: gr > .6 ? 'chignon' : 'bebe', couleurCheveux: '#d8d8d8', haut: '#ffd9ef', lunettes: gr > .6 ? 1 : 0, bouche: 'sourire', tete: lerp(1.4, 1, gr) }); if (phase === 1) titre(c, 'BÉBÉ', 900, 260, 90, { couleur: '#fff', contour: BRUN }); else titre(c, 'ET ÇA RECOMMENCE', 900, 200, 70, { couleur: '#fff', contour: BRUN }); }
      if (phase >= 1 && tt < bb + .7) vhs(c, tt, bb - .1, bb + .7); });
    son('rembobinage', bb - .1, .35);
  }
  ins([M('s1_03', 'recommencait') - .3, M('s1_03', 'theorie') - .2], '#ff8fb0', (c, d) => { bonhomme(c, 700, 1000, 1.3, { animal: 'lapin', cheveux: 'chignon', couleurCheveux: '#d8d8d8', lunettes: 1, haut: '#a04a8a', bouche: 'grand', brasD: -1.9 - Math.sin(d * 10) * .2 }); bonhomme(c, 1200, 1000, 1.2, { animal: 'cochon', haut: '#3a7bd5', bouche: 'triste', yeux: 'fermes', sueur: 1 }); rond(c, 1145, 490, 34, 'rgba(255,60,90,.6)'); rond(c, 1255, 490, 34, 'rgba(255,60,90,.6)'); emote(c, 'coeurs', 700, 400, 150, d, 1); titre(c, 'ENCORE. ET ENCORE.', W / 2, 140, 70, { couleur: '#fff', contour: BRUN }); });
  ins(P('s1_06', 'coccinelle'), '#c0e0ff', (c, d) => { coccinelle(c, 760, 600, 2.6, d); meduse(c, 1400, 640, .5, { t: d, pulse: d * 3, regard: [-.2, .2], sourire: 1.2, brille: 1 }); couronne(c, 1400, 470, .7); titre(c, 'PLUS PETITE QU\'UNE COCCINELLE', W / 2, 150, 60, { couleur: BRUN, contour: '#fff' }); });
  const proche = V(JX, JY - 40, 1.6), moyen = V(JX, JY + 80, 1.2);
  const cam0 = [[S.debut, ...V(JX, JY, 1.1)], [T.cerveau, ...moyen], [T.prenom, ...proche], [T.sans, ...V(JX, JY - 60, 2)], [D('s1_01'), ...LARGE], [D('s1_02'), ...moyen], [T.coule, ...V(JX, 760, 1.4)],
  [T.remonte, ...V(JX, 820, 1.7)], [D('s1_03'), ...LARGE], [D('s1_04'), ...proche], [D('s1_05'), ...LARGE], [T.malade, ...moyen], [D('s1_06'), ...proche], [T.legende, ...moyen]];
  const cam = rythme(cam0, 's1', [() => proche, () => moyen, () => V(JX, JY - 60, 2.1), () => V(JX, JY, 1.05)]);
  const ACT = activiteJosiane(T, S);
  return (c, t) => {
    // position de Josiane : à droite pendant le cycle, coule au fond puis revient jeune
    const enCycle = fenetre(t, D('s1_01') - .3, F('s1_01') + .6, .8);
    const coule = clamp(sstep(T.coule, T.boule + .5, t) - sstep(F('s1_02') + .2, F('s1_02') + 1.2, t));
    const reduit = clamp(sstep(T.boule, T.polype2, t) - sstep(F('s1_02') + .2, F('s1_02') + 1.2, t));
    const mangee = t > T.mangee && t < T.malade - .3, retour = fenetre(t, T.malade - .4, S.fin + 5, .5);
    const tortueD = t - T.tortue + .3;
    const jx = JX + enCycle * 380 + Math.sin(t * .4) * 30, jy = lerp(JY, 880, coule) + Math.sin(t * 1.1) * 20 - enCycle * 60;
    const age = clamp(sstep(T.vieille - .3, T.vieille + .5, t) - sstep(T.boule, T.boule + .4, t));
    sceneNuit(c, t, plans(t, cam), (c) => {
      // cycle : un polype au fond qui « fabrique » de petites méduses
      const kp = fenetre(t, T.polype - .3, F('s1_01') + .5, .4);
      if (kp > 0) {
        c.save(); c.globalAlpha = kp; polype(c, 560, 1000, 1.6, t);
        for (let i = 0; i < 4; i++) { const d = t - T.fabrique - i * .7; if (d > 0) { const fin = t > T.meurent ? clamp((t - T.meurent) / .6) : 0; c.save(); c.globalAlpha = kp * (1 - fin); meduse(c, 560 + Math.sin(d + i) * 80 + i * 40, 760 - d * 70, .35, { t, pulse: t * 3 + i, brille: .4 }); c.restore(); } }
        c.restore();
      }
      if (!mangee) {
        c.save(); c.globalAlpha = Math.min(1 - reduit * .85, t > T.malade - .4 ? retour : 1);
        const s = 1.6 * (1 - reduit * .7) * (1 - enCycle * .45);
        jouer(c, 'meduse', jx, jy, s, t, JEU, { ferme: Math.max(clignement(t, 41), age * .4), sourire: .9 - age * .5 }, (o) => meduse(c, jx, jy, s, { t, ferme: o.ferme, regard: o.regard, sourire: o.sourire, pulse: t * 2.4, age, brille: .6 + fenetre(t, T.immortelle, F('s1_04') + .5, .4) * .6 + fenetre(t, T.dix, S.fin, .4) * .5 }), 1);
        ACT.dessine(c, t, jx, jy, s, 1 - reduit);
        c.restore();
      }
      if (reduit > .3) { c.save(); c.globalAlpha = clamp((reduit - .3) / .5) * (1 - sstep(F('s1_02') + .2, F('s1_02') + 1, t)); polype(c, jx, 1010, 1.4, t); c.restore(); }
      if (tortueD > 0 && tortueD < 9) {
        const tx = tortueD < 2.6 ? lerp(-500, jx - 260, easeOut(tortueD / 2.6)) : lerp(jx - 260, W + 600, sstep(T.malade - 1.5, T.malade + 3, t));
        tortue(c, tx, jy + 20, .95, t, fenetre(t, T.mangee - .5, T.mangee + .3, .2));
      }
    });
    // papillon → chenille
    const kb = fenetre(t, T.papillon - .2, T.gm - .2, .3);
    if (kb > 0) {
      c.save(); c.globalAlpha = kb; c.fillStyle = 'rgba(255,246,220,.92)'; c.strokeStyle = BRUN; c.lineWidth = 8; c.beginPath(); c.roundRect(W * .5 - 420, 110, 840, 300, 30); c.fill(); c.stroke();
      papillon(c, W * .5 - 220, 260, 1.1, t); fleche(c, W * .5 + 80, 260, W * .5 - 60, 260, clamp((t - T.chenille + .5) / .4), ROUGE);
      if (t > T.chenille - .2) chenille(c, W * .5 + 280, 280, 1, t);
      c.restore();
    }
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== CONCLUSION
function secConclusion() {
  const S = TL.S.sconclusion, C = Calques();
  const T = {
    sandrine: M('sconclusion_00', 'sandrine'), kevin: M('sconclusion_00', 'kevin'), bernard: M('sconclusion_00', 'bernard'), papy: M('sconclusion_00', 'papy'), gerard: M('sconclusion_00', 'gerard'), josiane: M('sconclusion_00', 'josiane'),
    lion: M('sconclusion_01', 'lion'), aigle: M('sconclusion_01', 'aigle'), affiches: M('sconclusion_01', 'affiches'), champions: M('sconclusion_01', 'champions'),
    pause: M('sconclusion_02', 'pause'), pieces: M('sconclusion_02', 'pieces'), rembob: M('sconclusion_02', 'rembobinage'), comm: M('sconclusion_02', 'commentaire'), presque: M('sconclusion_02', 'presque'),
    semaine: M('sconclusion_03', 'semaine'), arnaq: M('sconclusion_03', 'arnaqueurs'), abonne: M('sconclusion_03', 'abonne'), prevenir: M('sconclusion_03', 'prevenir'),
  };
  C.ins(P('sconclusion_01', 'lion'), '#ffb070', (c, d) => { lion(c, W / 2, H / 2, 2.2, d); croix(c, W / 2, H / 2, 300, clamp((d - .5) / .25)); });
  son('tampon', P('sconclusion_01', 'lion')[0] + .5, .5);
  C.ins(P('sconclusion_01', 'aigle'), '#7ad0ff', (c, d) => { aigle(c, W / 2, H / 2, 2, d); croix(c, W / 2, H / 2, 300, clamp((d - .5) / .25)); });
  son('tampon', P('sconclusion_01', 'aigle')[0] + .5, .5);
  C.ins(P('sconclusion_01', 'affiches'), '#2a1a3a', (c, d) => { for (let i = 0; i < 3; i++) { const x = 420 + i * 540; c.save(); c.translate(x, H / 2 + 20); c.rotate((i - 1) * .05); plein(c, ['#c8741a', '#3a7bd5', '#8a3ab8'][i]); c.beginPath(); c.rect(-220, -330, 440, 640); remplir(c); [lion, aigle, lion][i](c, 0, -40, i === 1 ? .9 : 1.1, d); titre(c, ['LE ROI', 'L\'AS DU CIEL', 'LE RETOUR'][i], 0, 230, 52, { couleur: '#fff', contour: BRUN }); c.restore(); } titre(c, 'ET NOS SUPER-BÊTES ?', W / 2, 1010, 54, { couleur: JAUNE, contour: BRUN }); });
  C.mot(T.champions, 'LES VRAIS CHAMPIONS', 'de la survie', JAUNE, F('sconclusion_01') + .8); son('fanfare', T.champions, .4);
  C.add((c, t) => confettis(c, t, T.champions + .1, F('sconclusion_01') + 2));
  C.add((c, t) => boiteCommentaire(c, t, T.comm - .3, F('sconclusion_02') + .6, W * .5, 220, 'Moi je prends la pause de Gérard !'));
  C.eti(T.presque, '…PRESQUE TOUT.', W * .75, 420, F('sconclusion_02') + .6, .06);
  C.mot(T.semaine, 'LA SEMAINE PROCHAINE', 'les plus grands arnaqueurs de la nature', '#ffb070', T.abonne - .3);
  C.add((c, t) => boutonAbonne(c, t, T.abonne - .3, S.fin, W * .5, H * .22, T.abonne + 1.3)); son('pop', T.abonne + 1.3, .6); son('ding', T.abonne + 1.4, .4);
  // les six, alignés ; chacun s'agrandit quand on le cite
  const cites = [[T.sandrine, T.pause], [T.kevin, T.pieces], [T.bernard], [T.papy], [T.gerard, T.pause], [T.josiane, T.rembob]];
  const accent = (t, i) => Math.max(...cites[i].map(a => fenetre(t, a - .1, a + 2, .25)));
  const noms = ['SANDRINE', 'KÉVIN', 'BERNARD', 'PAPY J.-C.', 'GÉRARD', 'JOSIANE'];
  const scene = (c, t) => {
    const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#2b1a4a'); g.addColorStop(.7, '#5a2a5a'); g.addColorStop(1, '#2a1020'); c.fillStyle = g; c.fillRect(0, 0, W, H);
    // projecteurs
    c.save(); c.globalCompositeOperation = 'screen';
    for (let i = 0; i < 6; i++) { const x = 200 + i * 304, a = .08 + accent(t, i) * .25; const gr = c.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, `rgba(255,240,200,${a})`); gr.addColorStop(1, 'rgba(255,240,200,0)'); c.fillStyle = gr; c.beginPath(); c.moveTo(x - 40, 0); c.lineTo(x + 40, 0); c.lineTo(x + 170, H); c.lineTo(x - 170, H); c.closePath(); c.fill(); }
    c.restore();
    c.fillStyle = '#1a0c18'; c.beginPath(); c.ellipse(W / 2, H + 120, W * .7, 330, 0, 0, 7); c.fill();
    const dessins = [
      (x, y, s) => grenouille(c, x - 40, y + 20, .5 * s, { ferme: clignement(t, 1), regard: [-.1, .2], sourire: .9, respire: t * 2 }),
      (x, y, s) => axolotl(c, x - 10, y - 110, .33 * s, { t, nage: .3, ferme: clignement(t, 2), regard: [-.1, .2], sourire: 1.3, pattes: t }),
      (x, y, s) => ratTaupe(c, x - 20, y + 20, .55 * s, { ferme: clignement(t, 3), regard: [-.1, .2], sourire: .7 }),
      (x, y, s) => requin(c, x - 10, y - 150, .24 * s, { t, ferme: clignement(t, 4, 5), regard: [-.1, .2], sourire: .6 }),
      (x, y, s) => tardigrade(c, x, y + 20, .52 * s, { ferme: clignement(t, 5), regard: [-.15, .25], sourire: 1, respire: t * 2 }),
      (x, y, s) => meduse(c, x, y - 190 + Math.sin(t * 1.2) * 10, .6 * s, { t, pulse: t * 2.4, regard: [0, .25], brille: .8 }),
    ];
    for (let i = 0; i < 6; i++) {
      const a = accent(t, i), x = 200 + i * 304;
      let hop = 0; for (const ct of cites[i]) { const d = t - ct; if (d > 0 && d < 1) hop += Math.abs(Math.sin(d / .5 * Math.PI)) * 70; }
      const fete = fenetre(t, T.champions, F('sconclusion_01') + 1.5, .4) + fenetre(t, T.abonne + 1.3, S.fin, .4), dz = Math.sin(t * 8 + i * 1.3);
      const y = 760 - a * 30 - hop - Math.abs(dz) * 35 * fete;
      c.save(); c.translate(x, y); c.rotate(dz * .12 * fete + Math.sin(t * 1.5 + i) * .02); c.translate(-x, -y); dessins[i](x, y, 1 + a * .25); c.restore();
      titre(c, noms[i], x, 900, 40 + a * 10, { couleur: a > .5 ? JAUNE : CREME, contour: BRUN });
    }
  };
  return (c, t) => {
    const fin = sstep(T.prevenir + 1.5, S.fin, t);
    scene(c, t);
    C.dessine(c, t);
    const kt = fenetre(t, F('sconclusion_03') - 1, S.fin + 9, .5);
    if (kt > 0) { c.save(); c.fillStyle = `rgba(15,5,20,${kt * .7})`; c.fillRect(0, 0, W, H); c.restore(); titre(c, 'SUPER-BÊTES', W / 2, H * .45, 170, { couleur: JAUNE, contour: BRUN, alpha: kt, echelle: 1 + (1 - easeOut(kt)) * .3 }); titre(c, 'ABONNE-TOI !', W / 2, H * .45 + 130, 60, { couleur: CREME, contour: BRUN, alpha: kt }); }
    noir(c, Math.max(1 - (t - S.debut) / .45, fin * 0));
  };
}


// ---------- ambiances de fond et bruitages réalistes (outils/bruitages_elevenlabs.py) ----------
(() => {
  const S = TL.S;
  ambiance('hiver', S.s6.debut, M('s6_04', 'printemps') + 1, .16); son('croa', M('s6_05', 'cligne') + .3, .5); son('croa', M('s6_05', 'saute') + .2, .35);
  ambiance('lac', S.s5.debut, S.s5.fin, .13);
  ambiance('terrier', S.s4.debut, S.s4.fin, .15); son('couine', M('s4_00', 'bernard') + .4, .4); son('couine', M('s4_04', 'collegues') + .3, .35);
  ambiance('abysses', S.s3.debut, S.s3.fin, .18);
  ambiance('mousse', S.s2.debut, M('s2_05', 'espace') - .2, .14); son('ronfle', M('s2_02', 'deranger') + .6, .35); son('fusee', M('s2_05', 'espace') - .3, .45);
  ambiance('mousse', M('s2_05', 'revenus'), S.s2.fin, .12);
  ambiance('ocean', S.s1.debut, S.s1.fin, .14);
  son('foule', M('sconclusion_01', 'champions') + .2, .35);
})();

const VIGS = Calques(); vignettes1(VIGS);
// ---------- assemblage ----------
const SECTIONS = { s0: null, s6: secSandrine(), s5: secKevin(), s4: secBernard(), s3: secPapy(), s2: secGerard(), s1: secJosiane(), sconclusion: secConclusion() };
TL.S.sconclusion.fin += 2.5; // carton final tenu après la dernière phrase
const DUREE_FINALE = TL.S.sconclusion.fin;
function frame(c, t) {
  let amp = 0; for (const a of SECOUSSES) if (t > a && t < a + .6) amp += Math.exp(-(t - a) * 7);
  if (amp > .01) { c.translate(W / 2, H / 2); c.scale(1 + .035 * amp, 1 + .035 * amp); c.rotate(Math.sin(t * 90) * .008 * amp); c.translate(-W / 2 + Math.sin(t * 97) * 16 * amp, -H / 2 + Math.cos(t * 83) * 12 * amp); }
  for (const s of TL.ordre) if (t < s.fin || s === TL.ordre[TL.ordre.length - 1]) {
    if (s.id === 's0') plan1(c, t); else SECTIONS[s.id](c, t);
    if (!INSERTS.some(([x, d]) => t > x - .6 && t < x - .6 + d)) VIGS.dessine(c, t);
    return;
  }
}
