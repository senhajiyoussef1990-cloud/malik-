// Épisode 2 « Les Arnaqueurs » : minutage construit à partir de EP (voix/episode.json, injecté par rendu_episode.js).
// Même mécanique que l'épisode 1 : chaque gag est calé sur un mot de la narration (horodatages Scribe).
const VOIX = '../ep02_les_arnaqueurs/voix/', PAUSE = .55, NOTE_TITRE = 'ARNAQUE-MÈTRE';
const MANQUE = [];
const TL = (() => {
  const R = {}, S = {}, ordre = []; let t = 0;
  for (const s of EP.sections) {
    const sec = { id: s.id, debut: t };
    const dur = (r) => EP.repliques[r].duree, mots = (r) => EP.repliques[r].mots;
    let u = s.id === 's0' ? .6 : t + 1.0 + (typeof MUET !== 'undefined' && MUET[s.id] ? MUET_D : 0);
    s.repliques.forEach((r, i) => { R[r] = { t: u, d: dur(r), mots: mots(r) }; u += dur(r) + (s.id === 's0' ? .7 : PAUSE); });
    t = u + (s.id === 's0' ? 2.6 : .9);
    sec.fin = t; S[s.id] = sec; ordre.push(sec);
    if (typeof MUET !== 'undefined' && MUET[s.id]) { const r = R[s.repliques[0]], nm = (x) => x.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); const i = r.mots.findIndex(([, , m]) => nm(m).startsWith('numero')); r.saute = i > 0 && nm(r.mots[i - 1][2]).startsWith('et') ? i - 1 : Math.max(0, i); }
  }
  return { R, S, ordre, duree: t };
})();
const DUREE = TL.duree;
const norm = (s) => s.replace(/œ/g, 'oe').replace(/Œ/g, 'OE').replace(/^.*['’]/, '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '');
function M(id, mot, n = 1, frac = .5) {
  const r = TL.R[id], w = norm(mot); let k = 0;
  for (const [j, [a, , m]] of r.mots.entries()) if (j >= (r.saute || 0) && norm(m).startsWith(w) && ++k === n) return r.t + a;
  MANQUE.push(`${id}:${mot}`); return r.t + r.d * frac;
}
function P(id, mot, n = 1, avant = .12, apres = .3) {
  const r = TL.R[id], w = norm(mot); let k = 0, i = -1;
  r.mots.forEach(([, , m], j) => { if (i < 0 && j >= (r.saute || 0) && norm(m).startsWith(w) && ++k === n) i = j; });
  if (i < 0) { MANQUE.push(`${id}:${mot}`); return [r.t, r.t + r.d]; }
  let a = i; while (a > 0 && !/[.!?…]$/.test(r.mots[a - 1][2])) a--;
  let e = i; while (e < r.mots.length - 1 && !/[.!?…]$/.test(r.mots[e][2])) e++;
  const t0 = r.t + r.mots[a][0] - avant; return [t0, Math.max(t0 + 1.6, r.t + r.mots[e][1] + apres)];
}
function debutsPhrases(sid) {
  const out = [];
  for (const id of EP.sections.find(s => s.id === sid).repliques) { const r = TL.R[id]; r.mots.forEach(([a], j) => { if (j === 0 || /[.!?…]$/.test(r.mots[j - 1][2])) out.push(r.t + a - .05); }); }
  return out;
}
function rythme(cam, sid, presets, ecart = 1.6) {
  const out = cam.slice(); let k = 0;
  for (const ts of debutsPhrases(sid)) if (!out.some(([t0]) => Math.abs(t0 - ts) < ecart)) out.push([ts, ...presets[k++ % presets.length](ts)]);
  return out.sort((a, b) => a[0] - b[0]);
}
const SECOUSSES = [], INSERTS = [];
const D = (id) => TL.R[id].t, F = (id) => TL.R[id].t + TL.R[id].d;
const PISTES = [];
for (const [id, r] of Object.entries(TL.R)) PISTES.push([VOIX + id + '.mp3', r.t, 1]);
const son = (nom, t, vol = .4) => PISTES.push([`sons/${nom}.wav`, t, vol]);
const ambiance = (nom, a, b, vol = .12) => PISTES.push([`sons/${nom}.wav`, a, vol, b - a]);
const derive = (z, d) => z * (1 + .025 * ease(d / 10));
function plans(t, L) {
  let i = 0; while (i + 1 < L.length && t >= L[i + 1][0]) i++;
  const [t0, ...a] = L[i], cur = [a[0], a[1], derive(a[2], t - t0)];
  if (i === 0) return { x: cur[0], y: cur[1], z: cur[2] };
  const [tp, ...p] = L[i - 1], prev = [p[0], p[1], derive(p[2], t0 - tp)], k = ease((t - t0) / .4);
  return { x: lerp(prev[0], cur[0], k), y: lerp(prev[1], cur[1], k), z: lerp(prev[2], cur[2], k) };
}
const doux = (z) => 1 + (z - 1) * .6;
function V(px, py, z = 1) { z = doux(z); const mx = W / 2 * (1 - 1 / z), my = H / 2 * (1 - 1 / z); return [clamp(px - W / 2, -mx, mx), clamp(py - H / 2, -my, my), z]; }
const LARGE = [0, 0, 1];
function Calques() {
  const L = [], I = [], G = [], R = [], add = (f, garde = false) => (garde ? G : L).push(f);
  return {
    L, add,
    ins: (r, couleur, dessin) => { INSERTS.push([+(r[0] + .6).toFixed(1), +(r[1] - r[0]).toFixed(1)]); R.push(r); I.push((c, t) => insert(c, t, r[0], r[1], couleur, (c, d) => dessin(c, d, r[0]))); son('whoosh', r[0], .45); son('pop', r[0] + .15, .3); },
    eti: (a, txt, x = W * .5, y = 150, b = a + 3.2, ang = -.05) => { add((c, t) => etiquette(c, t, a, b, txt, x, y, ang)); son('whoosh', a, .22); },
    tam: (a, txt, x = W * .72, y = H * .3, b = a + 2.6, coul = ROUGE, ang = -.12, taille = 72) => { SECOUSSES.push(a); add((c, t) => tampon(c, t, a, b, txt, x, y, coul, ang, taille)); son('tampon', a, .55); },
    mot: (a, txt, sous, coul = '#8fd0ff', b = a + 3) => { add((c, t) => motCle(c, t, txt, a, b, coul, sous)); son('whoosh', a, .3); },
    cpt: (a, v0, v1, suf, x, y, taille, sous, b = a + 3.5) => { add((c, t) => compteur(c, t, a, b, v0, v1, suf, x, y, taille, sous)); son('ding', a + 1.3, .35); },
    lst: (a, items, x, y, titreL, b) => { add((c, t) => liste(c, t, a, b, items, x, y, titreL)); items.forEach(([, ti]) => son('pop', ti, .4)); },
    num: (a, n) => { SECOUSSES.push(a + .3); add((c, t) => grandNumero(c, t, a, n), true); son('whoosh', a, .45); son('tampon', a + .3, .3); },
    carton: (a, b, p, nom, esp) => { add((c, t) => cartonPrenom(c, t, a, b, p, nom, esp), true); son('pop', a + .25, .4); },
    // fiche de police en fin de section, tamponnée
    fiche: (a, b, prenom, num, chef, portrait, tamp) => { add((c, t) => { const k = fenetre(t, a, b, .35); if (k <= 0) return; c.save(); c.globalAlpha = k; fichePolice(c, W - 330, lerp(-300, 400, easeOut((t - a) / .5)), 1.25, prenom, num, chef, portrait, .05, t > a + 1 ? tamp : null); c.restore(); }, true); son('whoosh', a, .35); SECOUSSES.push(a + 1); son('tampon', a + 1, .55); },
    dessineI: (c, t) => { for (const f of I) f(c, t); },
    dessine: (c, t) => { for (const f of I) f(c, t); if (!R.some(([a, b]) => t > a + .1 && t < b - .1)) for (const f of L) f(c, t); for (const f of G) f(c, t); },
  };
}
const fondus = (c, t, S) => noir(c, Math.max(1 - (t - S.debut) / .45, sstep(S.fin - .45, S.fin, t)));
const fen = fenetre;
// petits accessoires propres à l'épisode
function scarabee(c, x, y, s, d = 0) { c.save(); c.translate(x, y); c.scale(s, s); c.strokeStyle = T2; c.lineWidth = 6; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(-20 + i * 20, 10); c.lineTo(-30 + i * 22 + Math.sin(d * 20 + i) * 5, 34); c.stroke(); } trace(c, ell(0, 0, 50, 34), '#2a6a4a', 6); c.strokeStyle = 'rgba(0,0,0,.5)'; c.lineWidth = 4; c.beginPath(); c.moveTo(0, -34); c.lineTo(0, 34); c.stroke(); trace(c, ell(48, 4, 18, 16), '#1a3a2a', 5); rond(c, -16, -14, 8, 'rgba(255,255,255,.35)'); c.restore(); }
function gyrophare(c, x, y, s, t) { c.save(); c.translate(x, y); c.scale(s, s); trace(c, lisse([[-40, 0], [-34, -60], [34, -60], [40, 0]]), '#e0202a', 6); c.fillStyle = '#555'; c.fillRect(-55, 0, 110, 20); c.save(); c.globalCompositeOperation = 'screen'; const a = t * 8; for (const sg of [-1, 1]) { const g = c.createRadialGradient(0, -30, 0, 0, -30, 300); g.addColorStop(0, 'rgba(255,60,60,.7)'); g.addColorStop(1, 'rgba(255,60,60,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(0, -30); c.arc(0, -30, 300, a + sg * 1.6 - .3, a + sg * 1.6 + .3); c.closePath(); c.fill(); } c.restore(); c.restore(); }
function telephone(c, x, y, s, d, txt, rep) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#2a2a34'); c.beginPath(); c.roundRect(-190, -360, 380, 720, 50); remplir(c); c.fillStyle = '#f4f0ea'; c.fillRect(-160, -300, 320, 600);
  c.fillStyle = '#ff5a8a'; c.fillRect(-160, -300, 320, 80); titre(c, 'LUCIO-MATCH', 0, -260, 34, { couleur: '#fff', contour: '#a02050', ombre: false });
  if (d > .3) { c.fillStyle = '#d8e0ea'; c.beginPath(); c.roundRect(-140, -190, 230, 90, 24); c.fill(); titre(c, txt, -25, -145, 26, { couleur: BRUN, contour: '#d8e0ea', ombre: false, poids: 800 }); }
  if (d > 1.1) { c.fillStyle = '#ff5a8a'; c.beginPath(); c.roundRect(-80, -60, 220, 90, 24); c.fill(); titre(c, rep, 30, -15, 26, { couleur: '#fff', contour: '#ff5a8a', ombre: false, poids: 800 }); }
  if (d > 1.6) coeurForme(c, 0, 160, 70 * (1 + Math.sin(d * 8) * .08), '#ff4a6a');
  c.restore(); }
function araignee(c, x, y, s, d, beurk) { c.save(); c.translate(x, y); c.scale(s, s); c.strokeStyle = T2; c.lineWidth = 9; c.lineCap = 'round'; for (let i = 0; i < 4; i++) for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(sg * (70 + i * 10), -60 + i * 25, sg * (110 + i * 12), 40 + i * 20 + Math.sin(d * 8 + i) * 6); c.stroke(); } trace(c, ell(0, -10, 70, 60), '#3a2a2a', 7); trace(c, ell(0, 50, 44, 38), '#4a3434', 7); for (const dx of [-18, 18]) oeil(c, dx, 40, 13, { iris: '#1a1010', trait: T2, ferme: beurk ? .5 : 0 }); if (beurk) { c.fillStyle = '#8ad04a'; for (let i = 0; i < 5; i++) rond(c, 60 + i * 30 + d * 40, 80 + Math.sin(i) * 20, 10 - i, '#8ad04a'); } c.restore(); }
function frites(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = '#f2c040'; c.strokeStyle = BRUN; c.lineWidth = 5; for (let i = 0; i < 7; i++) { c.save(); c.rotate((i - 3) * .08); c.beginPath(); c.rect(-70 + i * 20, -170, 18, 150); c.fill(); c.stroke(); c.restore(); } trace(c, lisse([[-90, -60], [90, -60], [70, 60], [-70, 60]]), ROUGE, 7); titre(c, 'M', 0, 0, 50, { couleur: JAUNE, contour: '#8a1010', ombre: false }); c.restore(); }
function billet(c, x, y, s, ang = 0) { c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); plein(c, '#9ad0a0'); c.beginPath(); c.rect(-260, -130, 520, 260); remplir(c); c.strokeStyle = '#3a7a4a'; c.lineWidth = 5; c.strokeRect(-230, -100, 460, 200); titre(c, '100', -150, -50, 60, { couleur: '#2a6a3a', contour: '#9ad0a0', ombre: false }); c.save(); c.beginPath(); c.arc(80, 0, 80, 0, 7); c.clip(); oeuf(c, 80, 20, 1.4, '#d8d0a8', '#7a6a4a', 4); c.restore(); c.restore(); }
function bouffee(c, x, y, r, d, col = 'rgba(150,200,90,') { for (let i = 0; i < 7; i++) { const q = (d * .5 + i / 7) % 1, an = i * 2.1; c.fillStyle = `${col}${(1 - q) * .55})`; c.beginPath(); c.arc(x + Math.cos(an) * q * r * .8, y - q * r * .9 + Math.sin(an) * 20, r * (.25 + q * .5), 0, 7); c.fill(); } }
function chrono(c, x, y, r, txt, d) { c.save(); c.translate(x, y); trace(c, ell(0, 0, r, r), CREME, 10); c.fillStyle = BRUN; c.fillRect(-18, -r - 30, 36, 26); c.strokeStyle = ROUGE; c.lineWidth = 10; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(d * 6 - 1.57) * r * .8, Math.sin(d * 6 - 1.57) * r * .8); c.stroke(); rond(c, 0, 0, 12, BRUN); titre(c, txt, 0, r + 60, 64, { couleur: JAUNE, contour: BRUN }); c.restore(); }

// ===================================================================== OUVERTURE : la « victime »
function secOuverture() {
  const S = TL.S.s0, C = Calques(), GX = 860, GY = RSOL + 20;
  const T = { h: M('s0_00', '22'), victime: M('s0_00', 'victime'), dos: M('s0_00', 'dos'), langue: M('s0_00', 'langue'), pouls: M('s0_00', 'pouls'), odeur: M('s0_00', 'odeur'),
    gilbert: M('s0_01', 'gilbert'), oui: M('s0_01', 'oui'), pasMort: M('s0_01', 'mort'), flemme: M('s0_01', 'flemme'),
    mentent: M('s0_02', 'mentent'), trichent: M('s0_02', 'trichent'), volent: M('s0_02', 'volent'), amateur: M('s0_02', 'amateur'), bienvenue: M('s0_02', 'bienvenue'), episode: M('s0_02', 'episode') };
  const leve = D('s0_01') - .2;
  son('tension', 0, .35); son('klaxon', D('s0_01') - .15, .55); ambiance('pluie', 0, T.oui + 1.5, .22); son('sirene', .2, .25);
  C.add((c, t) => { const k = fen(t, T.h - .2, T.victime, .25); if (k > 0) titre(c, '22 H 40', W * .5, H * .2, 140, { couleur: '#fff', contour: '#111', alpha: k, espace: 10 }); });
  C.eti(T.victime, 'UNE VICTIME', W * .3, 160, T.pouls - .2, .05);
  C.eti(T.pouls, 'PAS DE POULS', W * .7, 170, T.odeur - .1, -.05);
  C.mot(T.odeur, 'ODEUR ÉPOUVANTABLE', 'confirmée par les mouches', '#a8ff6a', D('s0_01') - .3);
  C.carton(T.gilbert, T.gilbert + 5, 'N°6', 'GILBERT', 'opossum  ·  « victime »  ·  en pleine forme');
  C.tam(T.pasMort + .2, 'PAS MORT', W * .72, H * .32, T.flemme - .1, VERT);
  C.eti(T.flemme, 'MOTIF : LA FLEMME', W * .5, 160, F('s0_01') + .4);
  C.lst(T.mentent - .3, [['ILS MENTENT', T.mentent, false], ['ILS TRICHENT', T.trichent, false], ['ILS VOLENT', T.volent, false]], W - 450, 180, 'AU PROGRAMME', T.amateur - .1);
  C.eti(T.amateur, 'GILBERT : UN AMATEUR', W * .5, 160, T.bienvenue - .2);
  const ferme = (t) => t < leve ? 1 : Math.max(clignement(t, 7), t < leve + .9 ? (Math.sin((t - leve) * 9) > 0 ? 1 : 0) : 0);
  return (c, t) => {
    const mort = 1 - sstep(T.oui - .2, T.oui + .5, t), x = GX + sstep(T.mentent, S.fin, t) * 1300, marche = t > T.mentent ? t * 1.4 : 0;
    const ouvert = t > leve && t < T.oui;
    const cam = t < leve ? { x: cle(t, [[0, -200], [leve, -60]]), y: cle(t, [[0, 40], [leve, 120]]), z: cle(t, [[0, 1.05], [leve, 1.35]]) } : t < T.mentent ? { x: -60, y: 120, z: 1.4 } : { x: cle(t, [[T.mentent, -60], [T.mentent + 2, 120]]), y: 0, z: cle(t, [[T.mentent, 1.4], [T.mentent + 2, 1.1]]) };
    sceneRoute(c, t, cam, (c) => {
      // contour à la craie
      c.save(); c.globalAlpha = fen(t, .6, T.mentent + 1, .4); c.strokeStyle = 'rgba(255,255,255,.9)'; c.lineWidth = 8; c.setLineDash([26, 12]); c.beginPath(); c.ellipse(GX - 40, GY - 90, 560, 150, 0, 0, 7); c.stroke(); c.restore();
      opossum(c, x, GY, 1.05, { mort, langue: mort * (t > T.langue - .4 ? 1 : .6), ferme: mort > .5 ? 0 : ferme(t), regard: ouvert ? [Math.sin(t * 3) * .7, 0] : [-.1, .2], marche, sourire: .8 });
      if (ouvert) { c.save(); c.translate(x, GY); c.scale(1.05, 1.05); c.translate(0, -95); c.rotate(Math.PI); c.translate(0, 95); oeil(c, 205, -160, 19, { iris: '#1a1210', rx: Math.sin(t * 3) * .8, trait: T2, paupiere: '#f4efe8' }); c.restore(); }
      if (t < T.oui) bouffee(c, x - 420, GY - 120, 220, t);
      for (let i = 0; i < 4; i++) { const ph = t * 2 + i * 1.6; c.save(); c.globalAlpha = fen(t, T.odeur, T.oui, .3); c.fillStyle = '#222'; c.beginPath(); c.ellipse(x - 200 + Math.cos(ph) * 160, GY - 320 + Math.sin(ph * 1.3) * 60, 10, 7, 0, 0, 7); c.fill(); c.restore(); }
    }, { nuit: 1 - sstep(T.bienvenue - 1, T.bienvenue, t) * .5, pluie: 1 - sstep(T.oui, T.oui + 1.5, t) * .7, ruban: 1 - sstep(T.mentent, T.mentent + 1, t), gyro: 1 - sstep(T.oui, T.oui + 1, t) });
    C.dessine(c, t);
    const kl = fen(t, T.bienvenue, S.fin - .1, .25);
    if (kl > 0) {
      const e = 1 + (1 - easeOut((t - T.bienvenue) / .5)) * .6;
      c.save(); c.fillStyle = `rgba(10,5,20,${kl * .45})`; c.fillRect(0, 0, W, H); c.restore();
      titre(c, 'SUPER-BÊTES', W / 2, H * .3, 170, { couleur: JAUNE, contour: BRUN, alpha: kl, echelle: e, espace: 6 });
      titre(c, 'ÉPISODE 2  ·  LES ARNAQUEURS', W / 2, H * .3 + 130, 58, { couleur: CREME, contour: BRUN, poids: 800, alpha: fen(t, T.episode, S.fin - .1, .3), espace: 5 });
    }
    noir(c, Math.max(1 - t / .6, sstep(S.fin - .5, S.fin, t)));
  };
}

// ===================================================================== N°6 GILBERT
function secGilbert() {
  const S = TL.S.s6, C = Calques(), GX = 760, GY = RSOL + 30, GS = 1.15;
  const T = {
    num: M('s6_00', 'numero'), prenom: M('s6_00', 'gilbert'), opossum: M('s6_00', 'opossum'), tete: M('s6_00', 'tete'), queue: M('s6_00', 'queue'), pasRat: M('s6_00', 'rat', 3), marsu: M('s6_00', 'marsupial'), poche: M('s6_00', 'poche'),
    dents: M('s6_01', '50'), mamm: M('s6_01', 'mammifere'), renard: M('s6_01', 'renard'), sort: M('s6_01', 'sort'), envie: M('s6_01', 'envie'),
    meurt: M('s6_02', 'meurt'), semblant: M('s6_02', 'semblant'), langue: M('s6_02', 'langue'), bave: M('s6_02', 'bave'), coeur: M('s6_02', 'coeur'), fort: M('s6_02', 'fort'), evan: M('s6_02', 'evanouissement'),
    atout: M('s6_03', 'atout'), liquide: M('s6_03', 'liquide'), cadavre: M('s6_03', 'cadavre'), trois: M('s6_03', 'trois'),
    pred: M('s6_04', 'predateurs'), renifle: M('s6_04', 'renifle'), va: M('s6_04', 'va'), minutes: M('s6_04', 'minutes'), heures: M('s6_04', 'heures'), cas: M('s6_04', 'cas'),
    releve: M('s6_05', 'releve'), bobo: M('s6_05', 'bobo'), excuses: M('s6_05', 'excuses'), remords: M('s6_05', 'remords'), annule: M('s6_05', 'annule'),
    millions: M('s6_06', 'millions'), preuve: M('s6_06', 'preuve'), courage: M('s6_06', 'courage'),
  };
  C.num(T.num, 6);
  C.carton(T.prenom, T.prenom + 5, 'N°6', 'GILBERT', 'opossum  ·  Amérique du Nord  ·  faux décès');
  C.lst(T.tete - .3, [['TÊTE DE RAT', T.tete, true], ['QUEUE DE RAT', T.queue, true], ['UN RAT', T.pasRat, false]], W - 450, 170, 'SIGNALEMENT', T.marsu - .1);
  C.cpt(T.dents - .2, 0, 50, ' DENTS', W * .72, 300, 150, 'record d\'Amérique du Nord', T.renard - .2);
  C.eti(T.envie, 'ENVIE DE SE BATTRE : 0', W * .5, 150, F('s6_01') + .4);
  C.tam(T.meurt + .2, 'DÉCÉDÉ', W * .7, H * .28, T.semblant - .05, '#333');
  C.tam(T.semblant + .3, 'POUR DE FAUX', W * .7, H * .28, T.langue, ROUGE, .08);
  C.add((c, t) => moniteur(c, t, T.coeur - .3, T.fort - .2, (tt) => tt < T.coeur + .8 ? 1 : .25, W - 340, 220, .5));
  C.eti(T.fort, 'C\'EST UN RÉFLEXE', W * .5, 150, T.evan - .2);
  C.eti(T.cadavre, 'PARFUM : CADAVRE', W * .66, 160, T.trois - .2, .05);
  C.mot(T.trois, 'MORT DEPUIS 3 JOURS', 'selon son parfum', '#a8ff6a', F('s6_03') + .5);
  C.eti(T.pred, 'LA VIANDE AVARIÉE ? NON MERCI', W * .5, 150, T.renifle - .1);
  C.add((c, t) => { const k = fen(t, T.minutes - .2, F('s6_04') + .5, .3); if (k <= 0) return; c.save(); c.globalAlpha = k; chrono(c, W - 330, 330, 110, t < T.heures ? '10 MIN' : t < T.cas ? '3 HEURES' : '… AU CAS OÙ', t * (t > T.heures ? 4 : 1)); c.restore(); });
  C.lst(T.bobo - .3, [['BOBO', T.bobo, false], ['EXCUSES', T.excuses, false], ['REMORDS', T.remords, false]], W - 450, 170, 'BILAN', T.annule - .1);
  C.tam(T.annule + .2, 'COMBAT ANNULÉ', W * .7, H * .3, F('s6_05') + .5, '#2a6ad0');
  C.mot(T.millions, 'DES DIZAINES DE MILLIONS D\'ANNÉES', 'de faux décès', JAUNE, T.preuve - .1);
  C.eti(T.courage, 'COURAGE : FACULTATIF', W * .4, 160, F('s6_06') + .4, .04);
  C.fiche(F('s6_06') - 1.6, S.fin, 'GILBERT', 'N°6', 'FAUX DÉCÈS', (c) => opossum(c, -20, 60, .32, { regard: [-.1, .2], sourire: .9 }), 'SANS SUITE');
  ambiance('foret_route', S.debut, S.fin, .1); son('renard', T.renifle, .5); son('pet', T.liquide, .45); son('crunch', T.meurt, .3); son('gloup', T.bave, .4); son('ralenti', T.coeur, .3); son('bulles', T.liquide, .4); son('boing', T.releve, .4);
  const JEU = [
    ...actions('s6_00', [['numero', .8, 'take'], ['gilbert', 1.6, 'fier', { e: 'eclair' }], ['tete', 1.2, 'penche'], ['rat', 1.2, 'non', {}, 3], ['marsupial', 1.4, 'fier'], ['poche', 1.6, 'emote', { e: 'coeurs' }]]),
    ...actions('s6_01', [['50', 1.4, 'fier'], ['renard', 1, 'take', { e: '!' }], ['servir', 1.6, 'tremble', { e: 'sueur' }]]),
    ...actions('s6_05', [['bobo', 1, 'non'], ['remords', 1.4, 'fier'], ['annule', 1.8, 'danse']]),
    ...actions('s6_06', [['millions', 1.6, 'fier', { e: 'eclair' }], ['courage', 1.6, 'clin']]),
  ];
  const ins = C.ins;
  ins(P('s6_00', 'marsupial'), '#ffb070', (c, d) => { sol(c, 940, '#c8a070'); opossum(c, 760, 940, 1.2, { regard: [-.1, .2], sourire: 1 }); for (let i = 0; i < 4; i++) { const k = clamp((d - .3 - i * .25) / .3); c.save(); c.globalAlpha = k; opossum(c, 640 + i * 95, 860 - k * 30, .22, { regard: [-.1, .3], sourire: 1 }); c.restore(); } titre(c, 'MARSUPIAL', W / 2 + 300, 260, 100, { couleur: CREME, contour: BRUN }); titre(c, 'comme le kangourou', W / 2 + 300, 360, 44, { couleur: '#fff', contour: BRUN, poids: 800 }); });
  ins(P('s6_02', 'evanouissement'), '#c8a0e0', (c, d) => { sol(c, 900, '#8a6a9a'); c.save(); c.translate(W / 2 - 300, 880); c.rotate(-Math.PI / 2 * easeOut(clamp(d / .5))); bonhomme(c, 0, 0, 1.3, { animal: 'chien', yeux: 'fermes', bouche: 'o', brasG: 1, brasD: -1, haut: '#e0a030' }); c.restore(); emote(c, 'etoiles', W / 2 - 100, 760, 160, d, 1); titre(c, 'AUTOMATIQUE', W / 2 + 300, 260, 90, { couleur: CREME, contour: BRUN }); });
  ins(P('s6_04', 'predateurs'), '#8ad04a', (c, d) => { plein(c, '#f4f0ea'); c.beginPath(); c.ellipse(W / 2, H / 2 + 120, 380, 90, 0, 0, 7); remplir(c); plein(c, '#7a8a3a'); c.beginPath(); c.ellipse(W / 2, H / 2 + 60, 240, 110, .1, 0, 7); remplir(c); bouffee(c, W / 2, H / 2 - 20, 260, d); croix(c, W / 2, H / 2, 300, clamp((d - .6) / .3)); titre(c, 'BEURK', W / 2, 160, 110, { couleur: '#c8ff7a', contour: BRUN }); });
  const proche = V(GX + 220, GY - 230, 1.6), moyen = V(GX + 200, GY - 200, 1.25), duo = V(1150, GY - 250, 1.15), tete = V(GX + 260, GY - 200, 2);
  const cam0 = [[S.debut, 0, 0, 1.05], [T.prenom - .3, ...moyen], [T.tete - .2, ...tete], [T.marsu, ...moyen], [D('s6_01'), ...proche], [T.renard - .2, ...duo], [T.sort, ...tete], [T.envie, ...duo],
  [D('s6_02'), ...moyen], [T.langue - .2, ...tete], [T.coeur, ...moyen], [D('s6_03'), ...duo], [T.liquide, ...V(GX - 100, GY - 250, 1.3)], [T.cadavre, ...V(1500, GY - 300, 1.5)], [D('s6_04'), ...duo], [T.va, ...LARGE], [T.minutes, ...moyen],
  [D('s6_05'), ...moyen], [T.annule, ...proche], [D('s6_06'), ...LARGE], [T.courage, ...proche]];
  const cam = rythme(cam0, 's6', [() => moyen, () => proche, () => duo, () => tete]);
  const ACT = activiteGilbert(T, S, JEU, GX, GY, GS);
  return (c, t) => {
    const r0 = TL.R.s6_00, ig = r0.mots.findIndex(([, , m]) => norm(m).startsWith('gratter')), finMuet = r0.t + (ig >= 0 ? r0.mots[ig][0] : 0);
    const muetMort = typeof MUET !== 'undefined' && MUET.s6 === 'mort' ? sstep(S.debut, S.debut + .3, t) - sstep(finMuet - .1, finMuet + .5, t) : 0;
    const mort = Math.max(muetMort, sstep(T.meurt - .1, T.meurt + .4, t) - sstep(T.releve - .2, T.releve + .5, t), ACT.mort(t));
    const kA = libre(t, JEU);
    const dents = fen(t, T.sort, T.envie, .2), langue = Math.max(muetMort, sstep(T.langue - .2, T.langue + .3, t) * mort);
    const renardX = cle(t, [[T.renard - .5, 2300], [T.renard + .8, 1700], [T.va, 1700], [T.va + 2.5, 2500]]), renMarche = t > T.renard - .5 && t < T.renard + .8 || t > T.va ? t : 0;
    const nez = fen(t, T.cadavre - .3, T.va + .5, .3), renifle = fen(t, T.renifle - .1, T.renifle + 1.4, .2);
    sceneRoute(c, t, plans(t, cam), (c) => {
      if (t > T.renard - .6 && t < T.va + 3) renard(c, renardX - renifle * 80, GY, .95, { sens: -1, marche: renMarche, nez, regard: [.6, .1], ferme: clignement(t, 4), sourire: -.3 * nez + .3 });
      ACT.dessine(c, t, kA, mort);
      jouer(c, 'opossum', GX, GY, GS, t, JEU, { ferme: clignement(t, 6), sourire: .6 }, (o) => opossum(c, GX, GY, GS, { ...o, mort, langue, dents, ferme: mort > .5 ? 0 : o.ferme }), 6);
      if (mort > .5 && t > T.bave) for (let i = 0; i < 3; i++) { const q = ((t - T.bave) * .7 + i / 3) % 1; rond(c, GX + 300 * GS, GY - 60 + q * 50, 8 * (1 - q), 'rgba(220,240,255,.8)'); }
      if (t > T.liquide - .2 && t < T.va + 2) bouffee(c, GX - 260, GY - 100, 380, t);
      for (let i = 0; i < 5; i++) { const d = t - T.cadavre - .3 - i * .25; if (d > 0 && d < 3) { c.save(); c.fillStyle = '#222'; c.beginPath(); c.ellipse(1350 + i * 70, 300 + Math.min(d, 1) * 500 + Math.sin(d * 10) * 10 * (1 - Math.min(d, 1)), 10, 7, 0, 0, 7); c.fill(); c.restore(); } }
    });
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== N°5 DÉDÉ
function secDede() {
  const S = TL.S.s5, C = Calques(), BX = 600, BY = BRANCHE[1] - 6, DS = .9, SUR = [[950, KSOL + 40], [1090, KSOL + 50], [1230, KSOL + 36]];
  const T = {
    num: M('s5_00', 'numero'), prenom: M('s5_00', 'dede'), drongo: M('s5_00', 'drongo'), rouges: M('s5_00', 'rouges'), kalahari: M('s5_00', 'kalahari'), idee: M('s5_00', 'idee'), rarement: M('s5_00', 'rarement'),
    manger: M('s5_01', 'manger'), fatigue: M('s5_01', 'fatigue'), metier: M('s5_01', 'metier'), regarde: M('s5_01', 'regarde'),
    morceau: M('s5_02', 'morceau'), attention: M('s5_02', 'attention'), aigle: M('s5_02', 'aigle'), jamais: M('s5_02', 'jamais'), foncent: M('s5_02', 'foncent'), descend: M('s5_02', 'descend'), ramasse: M('s5_02', 'ramasse'),
    garde: M('s5_03', 'garde'), danger: M('s5_03', 'danger'), confiance: M('s5_03', 'confiance'), ami: M('s5_03', 'ami'), frites: M('s5_03', 'frites'),
    loup: M('s5_04', 'loup'), ignorer: M('s5_04', 'ignorer'), voix: M('s5_04', 'voix'), imite: M('s5_04', 'imite'), oiseaux: M('s5_04', 'oiseaux'), cris: M('s5_04', '50'), imitateur: M('s5_04', 'imitateur'), poches: M('s5_04', 'poches'),
    rapporte: M('s5_05', 'rapporte'), voles: M('s5_05', 'voles'), ment: M('s5_05', 'ment'), dose: M('s5_05', 'dose'), gestion: M('s5_05', 'gestion'),
    preuve: M('s5_06', 'preuve'), morale: M('s5_06', 'morale'),
  };
  C.num(T.num, 5);
  C.carton(T.prenom, T.prenom + 5, 'N°5', 'DÉDÉ', 'drongo  ·  Kalahari  ·  fausses alertes');
  C.eti(T.rouges, 'YEUX ROUGES (DE NAISSANCE)', W * .5, 150, T.kalahari);
  C.eti(T.idee, 'IL A UNE IDÉE', W * .7, 160, T.rarement - .1, .05);
  C.tam(T.rarement + .3, 'MAUVAISE IDÉE', W * .7, H * .3, F('s5_00') + .5);
  C.lst(T.manger - .3, [['MANGER', T.manger, true], ['CHERCHER', T.fatigue, false], ['REGARDER LES AUTRES', T.regarde, true]], W - 450, 170, 'LE PLAN DE DÉDÉ', F('s5_01') + .4);
  C.mot(T.attention, '« ATTENTION, UN AIGLE ! »', 'dit Dédé', '#ff8a6a', T.jamais - .2);
  C.tam(T.jamais, 'AUCUN AIGLE', W * .7, H * .3, T.foncent, ROUGE);
  C.eti(T.ramasse, 'MERCI POUR LE REPAS', W * .5, 150, F('s5_02') + .5);
  C.eti(T.garde, 'GARDE DU CORPS OFFICIEL', W * .5, 150, T.confiance - .2);
  C.lst(T.ignorer, [['CRI DE SURICATE', T.imite, true], ['CRI D\'OISEAUX', T.oiseaux, true]], W - 450, 170, 'NOUVELLES VOIX', T.cris - .2);
  C.cpt(T.cris - .2, 0, 51, ' CRIS', W * .7, 300, 150, 'dans son répertoire', T.imitateur - .1);
  C.eti(T.poches, 'IL FAIT LES POCHES DU PUBLIC', W * .5, 150, F('s5_04') + .4);
  C.tam(T.voles, 'RÉCIDIVISTE', W * .7, H * .3, T.ment - .1);
  C.eti(T.dose, 'DOSAGE : JUSTE ASSEZ', W * .5, 150, T.gestion - .1);
  C.mot(T.gestion, 'C\'EST DE LA GESTION', 'presque', JAUNE, F('s5_05') + .5);
  C.eti(T.morale, 'MORALE : 0', W * .66, 160, F('s5_06') + .4, .05);
  C.fiche(F('s5_06') - .4, S.fin, 'DÉDÉ', 'N°5', 'FAUSSES ALERTES', (c) => oiseauPerche(c, -20, 100, .55, 'drongo', { regard: [-.1, .2] }), 'RÉCIDIVISTE');
  ambiance('savane', S.debut, S.fin, .12); son('sirene', T.attention, .45); son('klaxon', T.jamais, .35); son('whoosh', T.foncent, .5); son('crunch', T.ramasse + .4, .5);
  [T.imite, T.oiseaux].forEach(a => son('boing', a, .35));
  const JEU = [
    ...actions('s5_00', [['numero', .8, 'take'], ['dede', 1.6, 'fier', { e: 'eclair' }], ['rouges', 1.2, 'regarde', { r: [-.12, .25] }], ['idee', 1.4, 'emote', { e: '!' }], ['rarement', 1.6, 'clin']]),
    ...actions('s5_01', [['manger', 1.4, 'emote', { e: 'coeurs' }], ['fatigue', 1.6, 'dort'], ['regarde', 2.2, 'regarde', { r: [.4, .6] }]]),
    ...actions('s5_02', [['morceau', 1.4, 'take', { e: '!' }]]),
    ...actions('s5_03', [['garde', 1.6, 'fier'], ['danger', 1.2, 'take'], ['confiance', 1.6, 'clin'], ['frites', 1.6, 'rire']]),
    ...actions('s5_04', [['ignorer', 1.6, 'triste'], ['voix', 1.4, 'emote', { e: 'notes' }], ['imitateur', 1.8, 'fier', { e: 'notes' }], ['poches', 1.6, 'rire']]),
    ...actions('s5_05', [['rapporte', 1.6, 'danse'], ['ment', 1.2, 'emote', { e: '?' }], ['dose', 1.6, 'oui'], ['gestion', 1.8, 'fier']]),
    ...actions('s5_06', [['preuve', 1.4, 'fier'], ['morale', 1.6, 'clin']]),
  ];
  const ins = C.ins;
  ins([T.jamais - .25, T.foncent - .15], '#7ad0ff', (c, d) => { aigle(c, W / 2, H / 2, 2, d); croix(c, W / 2, H / 2, 300, clamp((d - .5) / .25)); });
  ins(P('s5_03', 'frites'), '#ffd23f', (c, d) => { sol(c, 940, '#c8904a'); bonhomme(c, 700, 1010, 1.3, { animal: 'cochon', haut: '#3a7bd5', bouche: d > 1 ? 'o' : 'sourire', yeux: d > 1 ? 'ronds' : 'ouverts', brasD: -.6 }); bonhomme(c, 1250, 1010, 1.3, { haut: '#1d1f2a', bouche: 'grand', brasG: 2.4, cheveux: 'court', couleurCheveux: '#111' }); frites(c, lerp(880, 1130, easeOut(clamp((d - .5) / .5))), 640, 1.2); titre(c, 'TON « AMI »', 1250, 220, 70, { couleur: CREME, contour: BRUN }); });
  ins(P('s5_04', 'imite'), '#e0a060', (c, d) => { const bulles = [[460, 380, (c) => suricate(c, 0, 120, .5, { regard: [0, 0] })], [960, 330, (c) => oiseauPerche(c, -20, 120, .45, 'rousserolle', {})], [1460, 380, (c) => oiseauPerche(c, -20, 120, .45, 'coucou', {})]]; bulles.forEach(([x, y, f], i) => { const k = clamp((d - i * .35) / .3); if (k <= 0) return; c.save(); c.translate(x, y); c.scale(k, k); plein(c, '#fff'); c.beginPath(); c.ellipse(0, 0, 200, 170, 0, 0, 7); remplir(c); c.save(); c.beginPath(); c.ellipse(0, 0, 190, 160, 0, 0, 7); c.clip(); f(c); c.restore(); c.restore(); }); oiseauPerche(c, W / 2, 1060, .9, 'drongo', { bec: Math.abs(Math.sin(d * 9)), regard: [-.1, .2] }); });
  const proche = V(BX + 80, BY - 240, 1.7), moyen = V(BX + 40, BY - 160, 1.3), sur = V(1090, KSOL - 200, 1.35), duo = V(840, 600, 1.05);
  const cam0 = [[S.debut, 0, 0, 1.05], [T.prenom - .3, ...moyen], [T.rouges - .2, ...proche], [T.kalahari, ...LARGE], [T.idee, ...proche], [D('s5_01'), ...moyen], [T.regarde, ...sur],
  [D('s5_02'), ...sur], [T.attention - .2, ...proche], [T.foncent, ...LARGE], [D('s5_03'), ...moyen], [T.confiance, ...sur], [D('s5_04'), ...duo], [T.voix, ...proche], [T.cris, ...moyen], [D('s5_05'), ...LARGE], [T.dose, ...proche], [D('s5_06'), ...moyen]];
  const cam = rythme(cam0, 's5', [() => moyen, () => duo, () => proche, () => sur]);
  // trajet de Dédé : descend chercher le scarabée puis remonte
  const vol = (t) => { const a = T.descend - .2, b = T.ramasse + 1.3, c2 = b + 1.2; if (t < a || t > c2) return [BX, BY, 0]; const pts = [[a, [BX, BY]], [T.ramasse - .1, [SUR[0][0] + 60, KSOL + 20]], [b, [SUR[0][0] + 60, KSOL + 20]], [c2, [BX, BY]]]; const p = cle(t, pts); return [p[0], p[1] - Math.sin(clamp((t - a) / (c2 - a)) * Math.PI * 2) * 60, 1]; };
  const ACT = activiteDede(T, S, JEU);
  return (c, t) => {
    const cache = sstep(T.foncent - .1, T.foncent + .5, t) - sstep(T.descend + 3, T.descend + 4.5, t) + (sstep(T.imite, T.imite + .5, t) - sstep(T.imite + 3, T.imite + 4, t));
    const ignore = fen(t, T.loup, T.voix, .4);
    const [dx, dy, vole] = vol(t), crie = fen(t, T.attention, T.aigle + .8, .15) + fen(t, T.imite, T.oiseaux + 1, .15);
    sceneKalahari(c, t, plans(t, cam), (c) => {
      if (t > T.morceau - .5 && t < T.ramasse + .4) scarabee(c, SUR[0][0] + 110, KSOL + 20, .9, t);
      SUR.forEach(([x, y], i) => { const k = clamp(cache - i * .1); c.save(); c.beginPath(); c.rect(x - 200, 0, 400, y + 2); c.clip(); suricate(c, x, y + k * 380, .85, { regard: i === 0 && t < T.foncent ? [.5, .4] : ignore > .3 ? [-.4, 0] : [-.7, -.4], ferme: clignement(t, 10 + i) + ignore * .5, peur: fen(t, T.attention, T.foncent + .5, .2) ? t : 0, sourire: i === 0 && t > T.morceau && t < T.attention ? 1 : .3 }); c.restore(); });
      jouer(c, 'drongo', dx, dy, DS, t, JEU, { ferme: clignement(t, 5), sourire: .5 }, (o) => oiseauPerche(c, dx, dy, DS, 'drongo', { ...o, bec: Math.max(crie * Math.abs(Math.sin(t * 14)), ACT.bec(t, Math.max(.7, libre(t, JEU)) * (1 - vole))), aile: vole * Math.abs(Math.sin(t * 16)) }), 5);
      ACT.dessine(c, t, dx, dy, Math.max(.7, libre(t, JEU)) * (1 - vole));
      if (t > T.ramasse && t < T.ramasse + 1.4) scarabee(c, dx + 110, dy - 240, .5 * (1 - clamp((t - T.ramasse - .3) / .4)), t);
      if (crie > 0 && t < T.aigle + 1) gyrophare(c, BX + 40, BY - 360, 1, t);
    });
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== N°4 VANESSA
function secVanessa() {
  const S = TL.S.s4, C = Calques(), VX = 720, VY = PSOL - 40, VS = 1.1;
  const T = {
    num: M('s4_00', 'numero'), prenom: M('s4_00', 'vanessa'), luciole: M('s4_00', 'luciole'), allume: M('s4_00', 'allume'), mignon: M('s4_00', 'mignon'), poetique: M('s4_00', 'poetique'), piege: M('s4_00', 'piege'),
    drague: M('s4_01', 'drague'), code: M('s4_01', 'code'), flashs: M('s4_01', 'flashs'), male: M('s4_01', 'male'), femelle: M('s4_01', 'femelle'), herbe: M('s4_01', 'herbe'), applis: M('s4_01', 'applis'),
    grande: M('s4_02', 'grande'), amour: M('s4_02', 'amour'), diner: M('s4_02', 'diner'),
    connait: M('s4_03', 'connait'), repond: M('s4_03', 'repond'), parfaite: M('s4_03', 'parfaite'), vie: M('s4_03', 'vie'), descend: M('s4_03', 'descend'), pose: M('s4_03', 'pose'),
    mange: M('s4_04', 'mange'), fatale: M('s4_04', 'fatale'), dernier: M('s4_04', 'dernier'),
    arme: M('s4_05', 'arme'), chimiques: M('s4_05', 'chimiques'), recupere: M('s4_05', 'recupere'), araignees: M('s4_05', 'araignees'), pretendants: M('s4_05', 'pretendants'), spray: M('s4_05', 'spray'),
    messieurs: M('s4_06', 'messieurs'), seconde: M('s4_06', 'seconde'), mefiez: M('s4_06', 'mefiez'), peut: M('s4_06', 'peut'),
  };
  C.num(T.num, 4);
  C.carton(T.prenom, T.prenom + 5, 'N°4', 'VANESSA', 'luciole Photuris  ·  Amérique du Nord  ·  faux rendez-vous');
  C.eti(T.mignon, 'MIGNON', W * .3, 170, T.poetique, .05); C.eti(T.poetique, 'POÉTIQUE', W * .7, 170, T.piege, -.05);
  C.tam(T.piege, 'PIÈGE', W * .5, H * .3, F('s4_00') + .6, ROUGE, -.08, 110);
  C.eti(T.flashs, 'UN CODE PAR ESPÈCE', W * .5, 150, T.male - .1);
  C.eti(T.grande, 'UN PEU PLUS GRANDE', W * .66, 160, T.amour - .2, .05);
  C.lst(T.amour - .2, [['L\'AMOUR', T.amour, false], ['UN DÎNER', T.diner, true]], W - 450, 170, 'ELLE CHERCHE', F('s4_02') + .6);
  C.eti(T.connait, 'ELLE CONNAÎT LE CODE DES AUTRES', W * .5, 150, T.repond - .1);
  C.eti(T.vie, 'L\'AMOUR DE SA VIE (5 SECONDES)', W * .5, 150, T.descend);
  C.mot(T.fatale, 'FEMME FATALE', 'c\'est le nom scientifique (presque)', '#ff7aa0', T.dernier - .1);
  C.eti(T.dernier, 'PREMIER RENDEZ-VOUS = DERNIER', W * .5, 150, F('s4_04') + .5);
  C.eti(T.recupere, 'RECYCLAGE', W * .3, 170, T.araignees - .1, .05);
  C.tam(T.spray, 'ANTI-AGRESSION', W * .7, H * .3, F('s4_05') + .5, '#8a3ab8');
  C.mot(T.mefiez, 'MÉFIEZ-VOUS', 'c\'est peut-être Vanessa', '#ff7aa0', F('s4_06') + .5);
  C.fiche(F('s4_06') - .3, S.fin, 'VANESSA', 'N°4', 'FAUX RENDEZ-VOUS', (c) => luciole(c, 0, -20, .6, { lumiere: .7, lunettes: 1, sourire: .8 }), 'DANGEREUSE');
  ambiance('grillons', S.debut, S.fin, .14); son('flash', T.allume, .4); son('flash', T.repond, .4); son('flash', T.femelle, .35); son('crunch', T.mange, .7); SECOUSSES.push(T.mange); son('coeur', T.descend, .4);
  const JEU = [
    ...actions('s4_00', [['numero', .8, 'take'], ['vanessa', 1.6, 'fier', { e: 'coeurs' }], ['mignon', 1.2, 'oui'], ['piege', 1.6, 'clin']]),
    ...actions('s4_02', [['grande', 1.4, 'gonfle'], ['amour', 1.2, 'non'], ['diner', 1.8, 'rire']]),
    ...actions('s4_03', [['connait', 1.6, 'fier'], ['repond', 1.4, 'clin'], ['parfaite', 1.4, 'emote', { e: 'coeurs' }]]),
    ...actions('s4_04', [['fatale', 1.8, 'fier', { e: 'eclair' }], ['dernier', 1.6, 'clin']]),
    ...actions('s4_05', [['arme', 1.4, 'fier'], ['araignees', 1.4, 'rire'], ['spray', 1.8, 'fier']]),
    ...actions('s4_06', [['messieurs', 1.4, 'regarde', { r: [-.12, .25] }], ['vanessa', 1.8, 'clin', {}, 1]]),
  ];
  // séquences de flashs : le mâle « bip — bip-bip », la femelle « bip »
  const flashM = (t) => { const p = ((t - T.code) % 2.4 + 2.4) % 2.4; return (p < .25) || (p > .6 && p < .75) || (p > .9 && p < 1.05) ? 1 : 0; };
  const ins = C.ins;
  ins(P('s4_01', 'applis'), '#ff8fb0', (c, d) => { telephone(c, W / 2, H / 2 + 20, 1.1, d, 'bip — bip-bip', 'bip ;)'); });
  ins(P('s4_05', 'araignees'), '#3a2a5a', (c, d) => { sol(c, 920, '#2a3a2a'); luciole(c, 1300, 760, .9, { lumiere: .6, lunettes: 1, sourire: .9 }); araignee(c, 700, 720, 1.4, d, d > 1); titre(c, d > 1 ? 'BEURK !' : 'MIAM ?', 700, 300, 90, { couleur: d > 1 ? '#a8ff6a' : CREME, contour: BRUN }); });
  ins(P('s4_06', 'seconde'), '#ff8fb0', (c, d) => { telephone(c, W / 2, H / 2 + 20, 1.1, d, 'Salut toi', 'Exactement ;)'); titre(c, '0,4 s', W / 2 + 420, H / 2, 90, { couleur: JAUNE, contour: BRUN }); });
  const proche = V(VX + 120, VY - 20, 1.8), moyen = V(VX + 200, VY - 80, 1.3), duo = V(1000, 600, 1.1);
  const cam0 = [[S.debut, 0, 0, 1.05], [T.prenom - .3, ...moyen], [T.allume, ...proche], [T.mignon, ...moyen], [D('s4_01'), ...LARGE], [T.code, ...duo], [T.applis, ...moyen], [D('s4_02'), ...proche],
  [D('s4_03'), ...duo], [T.descend, ...V(1000, 650, 1.35)], [T.mange, ...proche], [T.fatale, ...moyen], [D('s4_05'), ...moyen], [D('s4_06'), ...proche]];
  const cam = rythme(cam0, 's4', [() => moyen, () => duo, () => proche]);
  const ACT = activiteVanessa(T, S, JEU);
  return (c, t) => {
    const mangé = t > T.mange + .15;
    const mx = cle(t, [[S.debut, 1400], [T.descend - .3, 1350], [T.pose, VX + 330]]), my = cle(t, [[S.debut, 380], [T.descend - .3, 420], [T.pose, VY - 20]]) + Math.sin(t * 2) * 20 * (t < T.pose ? 1 : 0);
    const lumV = t > T.repond && t < T.descend ? (Math.sin(t * 6) > .6 ? 1 : .25) : t > T.femelle && t < T.applis ? (((t - T.femelle) % 2.4) > 1.2 && ((t - T.femelle) % 2.4) < 1.45 ? 1 : .2) : .3 + .2 * Math.sin(t * 2);
    scenePrairie(c, t, plans(t, cam), (c) => {
      if (!mangé) luciole(c, mx, my, .6, { male: 1, lumiere: t > T.code && t < T.descend ? flashM(t) : .6, vole: t < T.pose ? 1 : 0, t, regard: [-.6, .3], coeur: fen(t, T.vie - .2, T.mange, .2), sourire: 1, ferme: clignement(t, 8) });
      const kV = libre(t, JEU, .6), vx = VX + ACT.dx(t, kV), vy = VY + ACT.dy(t, kV);
      ACT.dessine(c, t, vx, vy, kV);
      jouer(c, 'luciole', vx, vy, VS, t, JEU, { ferme: clignement(t, 4), sourire: .6 }, (o) => luciole(c, vx, vy, VS, { ...o, lumiere: lumV, vole: ACT.vol(t, kV), t, lunettes: sstep(T.grande - .3, T.grande, t) - sstep(T.connait - .2, T.connait, t) + sstep(T.messieurs, T.messieurs + .3, t) }), 4);
      if (t > T.mange && t < T.mange + 3) { const d = t - T.mange; c.save(); c.translate(VX + 320 + Math.sin(d * 4) * 60, VY - 300 + d * 120); c.rotate(d * 3); c.globalAlpha = 1 - d / 3; c.fillStyle = 'rgba(220,240,255,.8)'; c.strokeStyle = 'rgba(60,80,110,.9)'; c.lineWidth = 3; const a = ell(0, 0, 60, 18); c.fill(a); c.stroke(a); c.restore(); }
    });
    // écran du code morse
    const km = fen(t, T.code - .2, T.applis - .2, .3);
    if (km > 0) { c.save(); c.globalAlpha = km; c.fillStyle = 'rgba(10,15,30,.85)'; c.strokeStyle = JAUNE; c.lineWidth = 6; c.beginPath(); c.roundRect(W / 2 - 420, 70, 840, 220, 30); c.fill(); c.stroke(); titre(c, 'MÂLE :', W / 2 - 260, 135, 40, { couleur: CREME, contour: '#000' }); titre(c, 'FEMELLE :', W / 2 - 260, 225, 40, { couleur: CREME, contour: '#000' });
      [[0, 1], [1, 0], [1.6, 0]].forEach(([dx, long], i) => { const on = flashM(t) && Math.floor((((t - T.code) % 2.4) + 2.4) % 2.4 / .35) >= i; c.fillStyle = on ? '#e8ff70' : '#3a4a20'; c.beginPath(); c.roundRect(W / 2 - 60 + dx * 160, 115, long ? 120 : 40, 40, 20); c.fill(); });
      if (t > T.femelle) { c.fillStyle = lumV > .9 ? '#e8ff70' : '#3a4a20'; c.beginPath(); c.roundRect(W / 2 - 60, 205, 40, 40, 20); c.fill(); }
      c.restore(); }
    if (t > T.mange - .05 && t < T.mange + .5) { noir(c, 1 - clamp((t - T.mange - .25) / .25)); titre(c, 'CROC.', W / 2, H / 2, 160, { couleur: '#fff', contour: '#000', alpha: fen(t, T.mange, T.mange + .5, .1) }); }
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== N°3 JESSICA
function secJessica() {
  const S = TL.S.s3, C = Calques(), JX = 900, JY = JBR[1] + 14, JS = 1.5;
  const T = {
    num: M('s3_00', 'numero'), prenom: M('s3_00', 'jessica'), pardon: M('s3_00', 'pardon'), fleur: M('s3_00', 'fleur'), bien: M('s3_00', 'bien'), mante: M('s3_00', 'mante'), asie: M('s3_00', 'asie'),
    blanche: M('s3_01', 'blanche'), petales: M('s3_01', 'petales'), brillante: M('s3_01', 'brillante'), parfaite: M('s3_01', 'parfaite'), filtre: M('s3_01', 'filtre'), filtre2: M('s3_01', 'filtre', 2),
    cachait: M('s3_02', 'cachait'), chercheurs: M('s3_02', 'chercheurs'), montre: M('s3_02', 'montre'), imite: M('s3_02', 'imite'), idee: M('s3_02', 'idee'),
    mieux: M('s3_03', 'mieux'), experience: M('s3_03', 'experience'), vues: M('s3_03', 'vues'), influenceuse: M('s3_03', 'influenceuse'),
    abeille: M('s3_04', 'abeille'), pose: M('s3_04', 'pose'), referme: M('s3_04', 'referme'), eclair: M('s3_04', 'eclair'), nectar: M('s3_04', 'nectar', 2), rembourse: M('s3_04', 'remboursement'), client: M('s3_04', 'client'),
    court: M('s3_05', 'court'), chasse: M('s3_05', 'chasse'), jolie: M('s3_05', 'jolie'), diner: M('s3_05', 'diner'), reve: M('s3_05', 'reve'),
  };
  C.num(T.num, 3);
  C.carton(T.bien, T.bien + 5, 'N°3', 'JESSICA', 'mante orchidée  ·  Asie du Sud-Est  ·  fausse fleur');
  C.lst(T.blanche - .2, [['BLANCHE ET ROSE', T.blanche, true], ['PATTES-PÉTALES', T.petales, true], ['SYMÉTRIQUE', T.parfaite, true]], W - 450, 170, 'PROFIL', T.filtre - .1);
  C.tam(T.filtre2, '#NOFILTER', W * .7, H * .3, F('s3_01') + .6, '#d0408a');
  C.eti(T.cachait, 'ON CROYAIT : CAMOUFLAGE', W * .5, 150, T.chercheurs);
  C.tam(T.montre, 'ELLE SE MONTRE', W * .7, H * .3, T.imite - .1, VERT);
  C.mot(T.idee, 'L\'IDÉE PARFAITE D\'UNE FLEUR', 'pas une fleur en particulier', '#ffb0d8', F('s3_02') + .5);
  C.add((c, t) => barres(c, t, T.experience - .2, T.influenceuse - .1, [['VRAIE FLEUR', 2, '#7ac04a', '2 visites', T.experience], ['JESSICA', 6, '#f3a6c8', '6 visites', T.experience + .8]], 6, 440, 330, 640)); son('ding', T.experience + 1.5, .4);
  C.mot(T.influenceuse, 'INFLUENCEUSE', 'plus de vues que les originaux', '#ffb0d8', F('s3_03') + .5);
  C.lst(T.nectar - .2, [['NECTAR', T.nectar, false], ['REMBOURSEMENT', T.rembourse, false], ['SERVICE CLIENT', T.client, false]], W - 450, 170, 'POLITIQUE DE LA BOUTIQUE', F('s3_04') + .5);
  C.lst(T.court - .2, [['COURIR', T.court, false], ['CHASSER', T.chasse, false], ['ÊTRE JOLIE', T.jolie, true]], W - 450, 170, 'TECHNIQUE DE CHASSE', T.reve - .2);
  C.eti(T.reve, 'LE RÊVE, HONNÊTEMENT', W * .5, 150, F('s3_05') + .4);
  C.fiche(F('s3_05') - .5, S.fin, 'JESSICA', 'N°3', 'FAUSSE FLEUR', (c) => mante(c, -40, 160, .5, { regard: [-.1, .2], sourire: .9 }), 'TROP JOLIE');
  son('abeille', T.abeille - .4, .35); son('abeille', T.experience, .25); son('clac', T.referme, .6); son('scintille', T.brillante, .4); son('scintille', T.filtre, .4); son('crunch', T.referme, .6); SECOUSSES.push(T.referme);
  const JEU = [
    ...actions('s3_00', [['bien', 1.6, 'tourne'], ['mante', 1.6, 'fier', { e: 'eclair' }]]),
    ...actions('s3_01', [['brillante', 1.6, 'fier'], ['filtre', 1.4, 'clin', {}, 2]]),
    ...actions('s3_02', [['montre', 2, 'danse', { e: 'coeurs' }], ['idee', 1.6, 'fier']]),
    ...actions('s3_03', [['vues', 1.8, 'fier', { e: 'eclair' }]]),
    ...actions('s3_04', [['client', 1.6, 'clin']]),
    ...actions('s3_05', [['jolie', 1.8, 'fier', { e: 'coeurs' }], ['reve', 1.6, 'rire']]),
  ];
  const ins = C.ins;
  ins(P('s3_03', 'influenceuse'), '#ffb0d8', (c, d) => { plein(c, '#2a2a34'); c.beginPath(); c.roundRect(W / 2 - 300, 120, 600, 860, 50); remplir(c); c.fillStyle = '#fdf4f8'; c.fillRect(W / 2 - 270, 180, 540, 740); c.save(); c.beginPath(); c.rect(W / 2 - 270, 260, 540, 480); c.clip(); c.fillStyle = '#9ad0a0'; c.fillRect(0, 0, W, H); mante(c, W / 2 - 20, 760, .9, { regard: [-.1, .2], sourire: 1, eclat: 1, t: d }); c.restore(); titre(c, '@jessica.orchidee', W / 2, 220, 34, { couleur: BRUN, contour: '#fdf4f8', ombre: false }); coeurForme(c, W / 2 - 180, 800, 34, '#ff4a6a'); titre(c, `${(1.2 + d * 3.4).toFixed(1).replace('.', ',')} M`, W / 2 - 60, 800, 44, { couleur: BRUN, contour: '#fdf4f8', ombre: false, align: 'left' }); titre(c, '6 abeilles aiment ça', W / 2, 870, 30, { couleur: '#a04a70', contour: '#fdf4f8', ombre: false, poids: 700 }); });
  const proche = V(JX + 100, JY - 290, 1.9), moyen = V(JX + 60, JY - 220, 1.35), fleur = V(1500, JY - 120, 1.8);
  const cam0 = [[S.debut, ...fleur], [T.bien - .2, ...moyen], [T.asie, ...LARGE], [D('s3_01'), ...moyen], [T.filtre, ...proche], [D('s3_02'), ...LARGE], [T.montre, ...moyen], [D('s3_03'), ...moyen],
  [D('s3_04'), ...V(JX + 200, JY - 300, 1.15)], [T.pose, ...proche], [T.referme + .6, ...moyen], [D('s3_05'), ...LARGE], [T.jolie, ...proche]];
  const cam = rythme(cam0, 's3', [() => moyen, () => proche, () => LARGE]);
  const ACT = activiteJessica(T, S, JEU, JX, JY, JS);
  return (c, t) => {
    const ab = t > T.abeille - .5 && t < T.referme + .15;
    const bx = cle(t, [[T.abeille - .5, -200], [T.pose, JX + 220]]), by = cle(t, [[T.abeille - .5, 300], [T.pose, JY - 330]]) + Math.sin(t * 5) * 30 * (t < T.pose ? 1 : 0);
    const frappe = Math.max(fen(t, T.referme - .05, T.referme + 1.6, .08), ACT.frappe(t)), eclat = fen(t, T.brillante, T.filtre2 + 1.5, .3) + fen(t, T.vues, T.influenceuse + 1, .3);
    sceneJungle(c, t, plans(t, cam), (c) => {
      ACT.dessine(c, t);
      c.save(); c.translate(JX, JY); c.rotate(ACT.balance(t, libre(t, JEU))); c.translate(-JX, -JY);
      jouer(c, 'mante', JX, JY, JS, t, JEU, { ferme: clignement(t, 3), sourire: .7 }, (o) => mante(c, JX, JY, JS, { ...o, frappe, t, eclat }), 3);
      c.restore();
      if (ab) abeille(c, bx, by, .75, t, { coeurs: fen(t, T.abeille, T.pose, .3), regard: [.5, .2] });
      // abeilles de l'expérience : elles préfèrent Jessica
      for (let i = 0; i < 4; i++) { const d = t - T.experience - i * .4; if (d < 0 || t > T.influenceuse + 1) continue; abeille(c, lerp(-100, JX + 120 + Math.cos(t * 2 + i * 1.6) * 260, easeOut(d / 1.2)), lerp(200 + i * 80, JY - 300 + Math.sin(t * 2.4 + i * 1.6) * 120, easeOut(d / 1.2)), .4, t + i, { coeurs: .7 }); }
    });
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== N°2 JEAN-MICHEL
function secJeanMichel() {
  const S = TL.S.s2, C = Calques(), JX = 360, JY = 790, NX = NID[0], NY = NID[1];
  const T = {
    num: M('s2_00', 'numero'), prenom: M('s2_00', 'jean'), coucou: M('s2_00', 'coucou'), horloge: M('s2_00', 'horloge'), resp: M('s2_00', 'responsabilites'),
    nid: M('s2_01', 'nid'), couve: M('s2_01', 'couve'), nourrit: M('s2_01', 'nourrit'), enfants: M('s2_01', 'enfants'), depose: M('s2_01', 'depose'), demander: M('s2_01', 'demander'),
    plan: M('s2_02', 'plan'), maman: M('s2_02', 'maman'), jours: M('s2_02', 'jours'), absente: M('s2_02', 'absente'), pose: M('s2_02', 'pose'), pond: M('s2_02', 'pond'), dizaine: M('s2_02', 'dizaine'), repart: M('s2_02', 'repart'), emporte: M('s2_02', 'emporte'), compte: M('s2_02', 'compte'), madame: M('s2_02', 'madame'), parti: M('s2_02', 'parti'),
    ressemble: M('s2_03', 'ressemble'), couleur: M('s2_03', 'couleur'), revient: M('s2_03', 'revient'), compteOeufs: M('s2_03', 'compte'), rien: M('s2_03', 'rien'), billet: M('s2_03', 'billet'),
    bebe: M('s2_04', 'bebe'), eclot: M('s2_04', 'eclot'), rose: M('s2_04', 'rose'), terrible: M('s2_04', 'terrible'), pousse: M('s2_04', 'pousse'), un: M('s2_04', 'un', 4), dos: M('s2_04', 'dos'), jour: M('s2_04', 'jour'), colocs: M('s2_04', 'colocataires'),
    nourrit2: M('s2_05', 'nourrit'), insectes: M('s2_05', 'insectes'), grossit: M('s2_05', 'grossit'), maman2: M('s2_05', 'maman'), percher: M('s2_05', 'percher'), question: M('s2_05', 'question'),
    secret: M('s2_06', 'secret'), bec: M('s2_06', 'bec'), cris: M('s2_06', 'cris'), nichee: M('s2_06', 'nichee'), quatre: M('s2_06', 'quatre'),
    bete: M('s2_07', 'bete'), reperer: M('s2_07', 'reperer'), jeter: M('s2_07', 'jeter'), imitent: M('s2_07', 'imitent'), course: M('s2_07', 'course'), afrique: M('s2_07', 'afrique'), vacances: M('s2_07', 'vacances'),
  };
  C.num(T.num, 2);
  C.carton(T.prenom, T.prenom + 5, 'N°2', 'JEAN-MICHEL', 'coucou gris  ·  Europe  ·  abandon d\'enfant');
  C.add((c, t) => { const k = fen(t, T.horloge - .2, T.resp + 1.6, .3); if (k <= 0) return; c.save(); c.globalAlpha = k; c.translate(W * .84, 330); trace(c, lisse([[-140, -100], [0, -200], [140, -100], [140, 180], [-140, 180]]), '#8a5a32', 9); trace(c, ell(0, 20, 100, 100), CREME, 8); c.strokeStyle = BRUN; c.lineWidth = 10; c.beginPath(); c.moveTo(0, 20); c.lineTo(0, -50); c.moveTo(0, 20); c.lineTo(40 * Math.cos(t * 3), 20 + 40 * Math.sin(t * 3)); c.stroke(); const s = fen(t, T.horloge, T.horloge + 1.2, .2); if (s > 0) oiseauPerche(c, 0, -110 + 30 * (1 - s), .3, 'coucou', { bec: 1 }); c.restore(); }); son('boing', T.horloge, .4);
  C.lst(T.nid - .3, [['CONSTRUIRE UN NID', T.nid, false], ['COUVER', T.couve, false], ['NOURRIR', T.nourrit, false]], W - 450, 170, 'CHEZ LES COUCOUS', T.enfants - .1);
  C.eti(T.demander, 'SANS DEMANDER', W * .5, 150, F('s2_01') + .5);
  C.eti(T.plan, 'LE PLAN', W * .25, 160, T.absente - .3, .05);
  C.add((c, t) => { const k = fen(t, T.pose, T.repart + .6, .2); if (k <= 0) return; c.save(); c.globalAlpha = k; chrono(c, W - 300, 300, 100, `${Math.min(10, Math.floor((t - T.pose) * 3))} S`, t - T.pose); c.restore(); });
  C.eti(T.emporte, 'UN ŒUF EMPORTÉ, POUR LE COMPTE', W * .5, 150, T.madame - .2);
  C.eti(T.parti, 'JEAN-MICHEL : DÉJÀ PARTI', W * .5, 150, F('s2_02') + .5);
  C.add((c, t) => { const k = fen(t, T.compteOeufs, T.rien + .8, .2); if (k <= 0) return; const n = clamp(Math.floor((t - T.compteOeufs) / .35) + 1, 1, 4); c.save(); c.globalAlpha = k; titre(c, ['UN', 'DEUX', 'TROIS', 'QUATRE'][n - 1] + '…', W / 2, 160, 80, { couleur: CREME, contour: BRUN }); c.restore(); });
  C.tam(T.rien, 'RIEN VU', W * .7, H * .3, T.billet - .1, '#7a4a24');
  C.eti(T.terrible, 'ATTENTION, SCÈNE CHOQUANTE', W * .5, 150, T.pousse - .1);
  C.cpt(T.colocs - .4, 0, 3, ' COLOCS VIRÉS', W * .66, 300, 110, 'en un jour', F('s2_04') + .6);
  C.eti(T.question, 'AUCUNE QUESTION', W * .5, 150, F('s2_05') + .5);
  C.eti(T.bec, 'J\'AI FAIM ! J\'AI FAIM !', W * .66, 170, T.nichee - .2, .05);
  C.mot(T.quatre, '1 BÉBÉ = 4 BOUCHES', 'à lui tout seul', '#ffb040', F('s2_06') + .5);
  C.mot(T.course, 'COURSE AUX ARMEMENTS', 'depuis des millions d\'années', '#8fd0ff', T.afrique - .1);
  C.fiche(F('s2_07') - 1.2, S.fin, 'JEAN-MICHEL', 'N°2', 'ABANDON D\'ENFANT', (c) => oiseauPerche(c, -20, 120, .48, 'coucou', { regard: [-.1, .2], lunettes: 1 }), 'EN FUITE');
  ambiance('roseaux', S.debut, S.fin, .12); son('piaille', T.secret, .4); son('piaille', T.insectes, .3); son('eclosion', T.eclot - .2, .5); son('pop', T.pond, .6); son('fissure', T.eclot, .3); son('crunch', T.eclot + .3, .3); son('fanfare', T.course, .25);
  const JEU = [
    ...actions('s2_00', [['numero', .8, 'take'], ['jean', 1.6, 'fier'], ['coucou', 1.2, 'oui'], ['responsabilites', 1.8, 'clin']]),
    ...actions('s2_01', [['enfants', 1.6, 'fier'], ['demander', 1.6, 'rire']]),
    ...actions('s2_02', [['plan', 1.4, 'fier', { e: '!' }], ['madame', 1.4, 'take'], ['parti', 1.4, 'clin']]),
  ];
  const ins = C.ins;
  ins(P('s2_01', 'enfants'), '#7ad0ff', (c, d) => { vagues(c, 880, d, '#3a9ad8'); plein(c, '#f6d58a'); c.beginPath(); c.ellipse(W * .4, H + 120, 900, 300, 0, 0, 7); remplir(c); palmier(c, 300, 900, 400, d); soleil(c, 1550, 230, 100, d); oiseauPerche(c, 900, 930, 1.2, 'coucou', { lunettes: 1, regard: [-.1, .2], sourire: 1 }); titre(c, 'PENDANT CE TEMPS…', W / 2 + 200, 130, 64, { couleur: CREME, contour: BRUN }); });
  ins(P('s2_03', 'billet'), '#9ad0a0', (c, d) => { billet(c, W / 2 - 300, H / 2, 1.1 + Math.sin(d * 4) * .02, -.08); oeuf(c, W / 2 + 380, H / 2 + 20, 3, '#d8d0a8', '#7a6a4a', 7); titre(c, 'FAUX', W / 2 + 380, 200, 90, { couleur: ROUGE, contour: '#fff' }); });
  ins(P('s2_07', 'reperer'), '#bfe4f4', (c, d) => { oeuf(c, W / 2 - 200, H / 2 + 60, 3.4, '#d8d0a8', '#7a6a4a', 2); oiseauPerche(c, W / 2 + 350, 920, 1.4, 'rousserolle', { regard: [-.8, .3] }); loupe(c, 1, 0, 9, W / 2 - 150, H / 2); titre(c, 'CONTRÔLE QUALITÉ', W / 2, 140, 70, { couleur: BRUN, contour: '#fff' }); });
  ins(P('s2_07', 'afrique'), '#ffb060', (c, d) => { sol(c, 900, '#e0b060'); palmier(c, 1500, 900, 480, d); soleil(c, 380, 230, 110, d); c.fillStyle = '#d04a3a'; c.fillRect(700, 820, 420, 30); oiseauPerche(c, 900, 830, 1.1, 'coucou', { lunettes: 1, regard: [-.1, .2], sourire: 1.2, ferme: .3 }); titre(c, 'AFRIQUE · TOUT L\'HIVER', W / 2, 130, 64, { couleur: CREME, contour: BRUN }); });
  const proche = V(NX, NY - 160, 1.9), vNid = V(NX, NY - 120, 1.4), jm = V(JX + 80, JY - 260, 1.6);
  const cam0 = [[S.debut, ...jm], [T.coucou, ...V(JX + 80, JY - 260, 1.9)], [T.horloge, ...jm], [D('s2_01'), ...LARGE], [D('s2_02'), ...LARGE], [T.absente - .3, ...vNid], [T.pond, ...proche], [T.madame, ...jm], [T.parti + .3, ...LARGE],
  [D('s2_03'), ...vNid], [T.compteOeufs, ...proche], [D('s2_04'), ...vNid], [T.eclot, ...proche], [T.pousse, ...vNid], [D('s2_05'), ...vNid], [T.grossit, ...V(NX, NY - 260, 1.3)], [D('s2_06'), ...V(NX + 60, NY - 260, 1.6)], [D('s2_07'), ...LARGE]];
  const cam = rythme(cam0, 's2', [() => vNid, () => proche, () => LARGE]);
  const ACT = activiteJeanMichel(T, S, JEU);
  return (c, t) => {
    // rousserolle : sur le nid, s'absente, revient, nourrit, se perche sur la tête du bébé
    const roAbs = t > T.absente + .3 && t < T.revient - .3, roX = cle(t, [[T.absente, NX - 20], [T.absente + 1.4, 2200], [T.revient - 1.6, 2200], [T.revient, NX - 20], [T.grossit + 2, NX - 20], [T.percher, NX + 30]]);
    const gros = sstep(T.grossit - .3, T.grossit + 3, t), roY = cle(t, [[T.absente, NY - 40], [T.absente + 1.4, 300], [T.revient - 1.6, 300], [T.revient, NY - 40], [T.grossit + 2, NY - 40], [T.percher, NY - 40 - 250 * gros]]);
    // maman coucou : arrive, pond, emporte un œuf
    const maX = cle(t, [[T.pose - 1.2, -300], [T.pose, NX + 40], [T.repart, NX + 40], [T.repart + 1.8, -400]]), maY = cle(t, [[T.pose - 1.2, 300], [T.pose, NY - 40], [T.repart, NY - 40], [T.repart + 1.8, 200]]), maVol = t < T.pose || t > T.repart;
    const naissance = t > T.eclot;
    // œufs : 4 au départ, +1 coucou, -1 emporté ; puis poussés un par un
    const oeufs = [[-70, 0, 1], [-25, 0, 2], [25, 0, 3], [70, 0, 5]];
    sceneRoseaux(c, t, plans(t, cam), (c) => {
      nid(c, NX, NY, 1);
      oeufs.forEach(([dx, dy, g], i) => {
        if (i === 3 && t > T.emporte) return;           // celui-ci part dans le bec de la maman
        const pousse = T.pousse + .3 + i * .9, d = t - pousse;
        if (naissance && i < 3 && d > 1.6) return;
        let x = NX + dx, y = NY - 40 + dy; if (naissance && i < 3 && d > 0) { x += d * 160; y -= Math.sin(clamp(d / .5) * 1.4) * 60 - Math.max(0, d - .5) ** 2 * 900; }
        oeuf(c, x, y, .8, '#d8d0a8', '#7a6a4a', g);
      });
      if (t > T.pond + .3 && !naissance) oeuf(c, NX + 10, NY - 50, .9, '#d8d0a8', '#7a6a4a', 9);
      if (naissance) bebeCoucou(c, NX + 10 + Math.sin(fen(t, T.pousse, T.dos + 1, .2) * t * 6) * 20, NY - 20, .6, { bec: fen(t, T.secret, F('s2_06'), .3) * Math.abs(Math.sin(t * 7)) + fen(t, T.insectes, T.grossit, .3) * .8, gros, t, ferme: gros > .5 ? clignement(t, 3) : .8 });
      nid(c, NX, NY, 1, true);
      if (!roAbs) oiseauPerche(c, roX, roY, .9, 'rousserolle', { ferme: clignement(t, 2), regard: t > T.compteOeufs && t < T.rien ? [.2, .7] : [-.1, .2], sourire: .6, aile: (t > T.absente && t < T.absente + 1.4) || (t > T.revient - 1.6 && t < T.revient) ? Math.abs(Math.sin(t * 18)) : 0 });
      if (t > T.insectes && t < T.percher) scarabee(c, roX + 110, roY - 205, .25, t);
      if (t > T.pose - 1.2 && t < T.repart + 1.8) { oiseauPerche(c, maX, maY, .9, 'coucou', { aile: maVol ? Math.abs(Math.sin(t * 16)) : 0, regard: [.4, .2], ferme: clignement(t, 4) }); c.save(); c.fillStyle = '#ff5a8a'; c.translate(maX + 20, maY - 330); c.beginPath(); c.moveTo(0, 0); c.lineTo(-40, -24); c.lineTo(-40, 24); c.closePath(); c.moveTo(0, 0); c.lineTo(40, -24); c.lineTo(40, 24); c.closePath(); c.fill(); c.restore(); if (t > T.emporte) oeuf(c, maX + 160, maY - 240, .6, '#d8d0a8', '#7a6a4a', 5); }
      // Jean-Michel, aux jumelles dans les roseaux, puis parti avec sa valise
      const jx = cle(t, [[T.parti - .2, JX], [T.parti + 1.6, -400]]);
      if (t < T.parti + 1.6) jouer(c, 'coucou', jx, JY, 1, t, JEU, { ferme: clignement(t, 5), sourire: .6 }, (o) => oiseauPerche(c, jx, JY, 1, 'coucou', { ...o, jumelles: Math.max(fen(t, T.plan, T.madame, .3), ACT.jumelles(t, libre(t, JEU) * (t < T.parti - .5 ? 1 : 0))), lunettes: fen(t, T.parti - .5, T.parti + 2, .2), aile: t > T.parti ? Math.abs(Math.sin(t * 16)) : 0 }), 2);
    });
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== N°1 MIREILLE
function secMireille() {
  const S = TL.S.s1, C = Calques(), MX = 960, MY = SSOL + 40, MS = .95;
  const T = {
    num: M('s1_00', 'numero'), ennemi: M('s1_00', 'ennemi'), prenom: M('s1_00', 'mireille'), quelque: M('s1_00', 'quelque'), pieuvre: M('s1_00', 'pieuvre'), indonesie: M('s1_00', 'indonesie'), annee: M('s1_00', '1998'), passer: M('s1_00', 'passer'),
    sable: M('s1_01', 'sable'), rochers: M('s1_01', 'rochers'), corail: M('s1_01', 'corail'), nulle: M('s1_01', 'nulle'), molle: M('s1_01', 'molle'), poisson: M('s1_01', 'poisson'), calamar: M('s1_01', 'calamar'),
    plan: M('s1_02', 'plan'), approche: M('s1_02', 'approche'), etale: M('s1_02', 'etale'), rascasse: M('s1_02', 'rascasse'), epines: M('s1_02', 'epines'), freine: M('s1_02', 'freine'), cactus: M('s1_02', 'cactus'),
    role: M('s1_03', 'role'), coller: M('s1_03', 'coller'), plat: M('s1_03', 'plat'), trou: M('s1_03', 'trou'), serpent: M('s1_03', 'serpent'), evite: M('s1_03', 'evite'),
    choisit: M('s1_04', 'choisit'), petit: M('s1_04', 'petit'), joue: M('s1_04', 'joue'), ennemi2: M('s1_04', 'ennemi'), camouflage: M('s1_04', 'camouflage'), casting: M('s1_04', 'casting'),
    coquille: M('s1_05', 'coquille'), dents: M('s1_05', 'dents'), epines2: M('s1_05', 'epines'), poison: M('s1_05', 'poison'), cerveau: M('s1_05', 'cerveau'), talent: M('s1_05', 'talent'), photo: M('s1_05', 'photo'),
    regardes: M('s1_06', 'regardes'), sol: M('s1_06', 'sol'), sait: M('s1_06', 'sait', 2),
  };
  C.num(T.num, 1);
  C.mot(T.ennemi, 'L\'ENNEMIE PUBLIQUE N°1', '', '#ff8a6a', T.prenom + .3);
  C.carton(T.pieuvre - .4, T.pieuvre + 4.5, 'N°1', 'MIREILLE', 'pieuvre mimétique  ·  Indonésie  ·  toutes les identités');
  C.eti(T.quelque, 'MIREILLE ?', W * .5, 160, T.pieuvre - .5);
  C.eti(T.annee, 'DÉCOUVERTE EN 1998 SEULEMENT', W * .5, 150, T.passer - .1);
  C.lst(T.rochers - .2, [['ROCHERS', T.rochers, false], ['CORAIL', T.corail, false], ['CACHETTE', T.nulle, false]], W - 450, 170, 'DANS LE QUARTIER', T.molle - .1);
  C.eti(T.calamar, 'BUFFET À VOLONTÉ', W * .5, 150, F('s1_01') + .5);
  C.mot(T.rascasse, 'RASCASSE VOLANTE', 'épines venimeuses (en apparence)', '#ff8a6a', T.freine - .2);
  C.eti(T.cactus, 'PERSONNE NE CROQUE UN CACTUS', W * .5, 150, F('s1_02') + .5);
  C.tam(T.plat + .2, 'RÔLE N°2 : LA SOLE', W * .7, H * .28, T.trou - .2, '#2a6ad0');
  C.tam(T.serpent + .2, 'RÔLE N°3 : LE SERPENT', W * .7, H * .28, T.evite + 1, '#1a1a1a');
  C.tam(T.casting, 'CASTING', W * .5, H * .3, F('s1_04') + .6, '#8a3ab8', -.08, 110);
  C.lst(T.coquille - .2, [['COQUILLE', T.coquille, false], ['DENTS', T.dents, false], ['ÉPINES', T.epines2, false], ['POISON', T.poison, false]], W - 450, 150, 'ARMES', T.cerveau - .1);
  C.mot(T.cerveau, 'UN CERVEAU', 'et un talent d\'acteur incroyable', '#8fd0ff', T.photo - .2);
  C.eti(T.sol, '… OU UNE SOLE ?', W * .5, 160, F('s1_06') + .6);
  ambiance('sousmarin', S.debut, S.fin, .15); son('pouf', T.rascasse - .2, .5); son('pouf', T.plat - .2, .5); son('pouf', T.trou - .1, .5); son('pouf', T.sol - .2, .4); son('photo', P('s1_05', 'photo')[0] + .3, .5); son('whoosh', T.freine, .5); son('fanfare', T.casting, .3);
  const JEU = [
    ...actions('s1_00', [['pieuvre', 1.6, 'fier', { e: 'eclair' }], ['passer', 1.6, 'clin']]),
    ...actions('s1_01', [['molle', 1.4, 'gonfle'], ['delicieuse', 1.4, 'fier'], ['poisson', 1.2, 'take', { e: '!' }], ['calamar', 1.6, 'tremble', { e: 'sueur' }]]),
    ...actions('s1_05', [['cerveau', 1.6, 'fier', { e: 'eclair' }], ['talent', 1.6, 'danse']]),
    ...actions('s1_06', [['regardes', 1.4, 'regarde', { r: [-.12, .25] }]]),
  ];
  const portraits = [(c) => pieuvre(c, 0, 80, .4, { t: 1, regard: [-.1, .2] }), (c) => pieuvre(c, 0, 0, .3, { mode: 'rascasse', t: 1 }), (c) => pieuvre(c, 0, -20, .35, { mode: 'sole', t: 1 }), (c) => pieuvre(c, 0, 30, .25, { mode: 'serpent', t: 1 })];
  const ins = C.ins;
  ins(P('s1_05', 'photo'), '#2a1a3a', (c, d) => { liege(c); const k = Math.floor(d * 2.5) % 4; fichePolice(c, W / 2, H / 2 + 20, 1.9, 'MIREILLE', 'N°1', 'TOUTES LES IDENTITÉS', portraits[k], -.03, null); for (let i = 0; i < 4; i++) fichePolice(c, [260, 1660, 300, 1640][i], [260, 300, 820, 800][i], .8, ['GILBERT', 'DÉDÉ', 'VANESSA', 'J.-MICHEL'][i], 'N°' + (6 - i), '?', (c) => {}, [.08, -.06, -.04, .07][i]); [[260, 260], [1660, 300], [300, 820], [1640, 800]].forEach(([x, y], i) => filRouge(c, x, y - 140, W / 2, H / 2 - 330, clamp((d - .3 - i * .2) / .4))); });
  son('pop', P('s1_05', 'photo')[0] + 1, .4); son('pop', P('s1_05', 'photo')[0] + 1.4, .4);
  const proche = V(MX + 20, MY - 160, 1.9), moyen = V(MX, MY - 180, 1.35), duo = V(760, 650, 1.1);
  const cam0 = [[S.debut, 0, 0, 1.05], [T.prenom, ...V(MX, MY - 60, 1.6)], [T.pieuvre, ...moyen], [T.indonesie, ...LARGE], [T.passer, ...proche], [D('s1_01'), ...LARGE], [T.molle, ...proche], [T.poisson, ...duo],
  [D('s1_02'), ...duo], [T.rascasse - .2, ...moyen], [T.freine, ...duo], [D('s1_03'), ...moyen], [T.plat, ...V(MX, MY - 60, 1.4)], [T.trou, ...moyen], [D('s1_04'), ...duo], [T.casting, ...moyen], [D('s1_05'), ...proche], [T.cerveau, ...moyen], [D('s1_06'), ...LARGE]];
  const cam = rythme(cam0, 's1', [() => moyen, () => proche, () => duo]);
  const mode = (t) => t > T.rascasse - .2 && t < T.role ? 'rascasse' : t > T.plat - .2 && t < T.trou - .1 ? 'sole' : (t > T.trou - .1 && t < D('s1_04')) || (t > T.joue && t < T.camouflage + 1.5) ? 'serpent' : t > T.sol - .2 ? 'sole' : 'normal';
  const changements = [T.rascasse - .2, T.role, T.plat - .2, T.trou - .1, D('s1_04'), T.joue, T.camouflage + 1.5, T.sol - .2];
  const ACT = activiteMireille(T, S, JEU);
  return (c, t) => {
    const cachee = 1 - sstep(T.pieuvre - .6, T.pieuvre + .2, t);
    const pX = cle(t, [[T.poisson - .6, -400], [T.poisson + .6, 380], [T.freine, 470], [T.freine + 1.5, -500]]), pVisible = t > T.poisson - .6 && t < T.freine + 1.5;
    const dX = cle(t, [[T.petit - .4, 1800], [T.petit + .6, 1300], [T.joue + .4, 1300], [T.joue + 1.4, 2300]]), dVisible = t > T.petit - .4 && t < T.joue + 1.4;
    const solX = (mode(t) === 'sole' ? MX + Math.sin(t * .8) * 120 : MX) + ACT.dx(t, libre(t, JEU, .6));
    sceneSable(c, t, plans(t, cam), (c) => {
      if (pVisible) poisson(c, pX, 560, .9, { t, couleur: '#6a8aa0', sens: t > T.freine ? -1 : 1, bouche: t < T.freine ? .7 : 0, salive: t < T.rascasse ? 1 : 0, regard: [.6, .3], sourire: t > T.freine ? -1 : .4 });
      if (dVisible) poisson(c, dX, 620, .35, { t, couleur: '#f0c020', sens: t < T.joue + .4 ? -1 : 1, sourire: t < T.joue ? .8 : -1, regard: [.4, .4] });
      if (cachee > .01) { c.save(); c.globalAlpha = cachee; for (const dx of [-26, 26]) { trace(c, ell(MX + dx, MY - 30, 22, 26), '#a8a090', 6); oeil(c, MX + dx, MY - 32, 16, { iris: '#c8901a', rx: Math.sin(t * 2) * .6, trait: T2, paupiere: '#a8a090' }); } c.restore(); }
      if (cachee < .99) { c.save(); c.globalAlpha = 1 - cachee; c.translate(0, cachee * 200);
        const m = mode(t);
        let pop = 1; for (const a of changements) { const d = t - a; if (d > 0 && d < .4) pop = 1 + Math.sin(d / .4 * Math.PI) * .12; }
        c.save(); c.filter = `hue-rotate(${ACT.teinte(t, libre(t, JEU, .6)).toFixed(1)}deg)`;
        jouer(c, 'pieuvre', solX, MY, MS * pop, t, JEU, { ferme: clignement(t, 9), sourire: .6 }, (o) => pieuvre(c, solX, m === 'serpent' ? MY + 20 : MY, MS * pop, { ...o, mode: m, t, chapeau: fen(t, T.cerveau, F('s1_05'), .3) }), 9);
        c.restore();
        for (const a of changements) { const d = t - a; if (d > 0 && d < .7) for (let i = 0; i < 10; i++) { const an = i / 10 * 6.283; rond(c, solX + Math.cos(an) * (80 + d * 400), MY - 150 + Math.sin(an) * (60 + d * 250), 16 * (1 - d / .7), 'rgba(30,20,40,.6)'); } }
        c.restore(); }
    });
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== CONCLUSION : la salle d'identification
function secConclusion() {
  const S = TL.S.sconclusion, C = Calques();
  const T = {
    gilbert: M('sconclusion_00', 'gilbert'), dede: M('sconclusion_00', 'dede'), vanessa: M('sconclusion_00', 'vanessa'), jessica: M('sconclusion_00', 'jessica'), jm: M('sconclusion_00', 'jean'), mireille: M('sconclusion_00', 'mireille'), deguisee: M('sconclusion_00', 'deguisee'),
    griffes: M('sconclusion_01', 'griffes'), ruse: M('sconclusion_01', 'ruse'), drolement: M('sconclusion_01', 'drolement'),
    avocat: M('sconclusion_02', 'avocat'), g2: M('sconclusion_02', 'gilbert'), d2: M('sconclusion_02', 'dede'), m2: M('sconclusion_02', 'mireille'), comm: M('sconclusion_02', 'commentaire'), reponds: M('sconclusion_02', 'reponds'), parler: M('sconclusion_02', 'parler'),
    prochaine: M('sconclusion_03', 'prochaine'), muscles: M('sconclusion_03', 'muscles'), costauds: M('sconclusion_03', 'costauds'), abonne: M('sconclusion_03', 'abonne'), aigle: M('sconclusion_03', 'aigle'),
  };
  C.mot(T.ruse, 'LA RUSE', 'l\'arme des petits', JAUNE, F('sconclusion_01') + .6); son('fanfare', T.ruse, .4);
  C.add((c, t) => confettis(c, t, T.ruse + .1, F('sconclusion_01') + 1.5));
  C.add((c, t) => boiteCommentaire(c, t, T.comm - .3, T.reponds, W * .5, 220, 'Gilbert, sans hésiter. Il ferait annuler le procès.'));
  C.eti(T.parler, 'ON VA DEVOIR PARLER.', W * .5, 160, F('sconclusion_02') + .5);
  C.mot(T.prochaine, 'LA PROCHAINE FOIS', 'les plus grands costauds de la nature', '#ffb070', T.abonne - .3);
  C.add((c, t) => boutonAbonne(c, t, T.abonne - .3, S.fin + 3, W * .5, H * .22, T.abonne + 1.3)); son('pop', T.abonne + 1.3, .6); son('ding', T.abonne + 1.4, .4);
  son('klaxon', T.aigle + .3, .5);
  const cites = [[T.gilbert, T.g2], [T.dede, T.d2, T.aigle], [T.vanessa], [T.jessica], [T.jm, T.reponds], [T.mireille, T.m2]];
  const accent = (t, i) => Math.max(...cites[i].map(a => fen(t, a - .1, a + 2, .25)));
  const noms = ['GILBERT', 'DÉDÉ', 'VANESSA', 'JESSICA', 'J.-MICHEL', 'MIREILLE'];
  const scene = (c, t) => {
    salleIdentification(c, t);
    const dessins = [
      (x, y, s) => opossum(c, x - 40, y, .5 * s, { mort: t < T.g2 ? 1 : 0, langue: t < T.g2 ? 1 : 0, regard: [-.1, .2], sourire: .9, ferme: clignement(t, 1) }),
      (x, y, s) => oiseauPerche(c, x - 10, y, 1.05 * s, 'drongo', { regard: [-.1, .2], ferme: clignement(t, 2), bec: fen(t, T.aigle, T.aigle + 1, .1) * Math.abs(Math.sin(t * 14)) }),
      (x, y, s) => luciole(c, x + 10, y - 230, .8 * s, { lumiere: .5 + .5 * Math.sin(t * 3), lunettes: 1, t, sourire: .8 }),
      (x, y, s) => mante(c, x - 40, y, .85 * s, { regard: [-.1, .2], eclat: accent(t, 3), t, sourire: .8 }),
      (x, y, s) => oiseauPerche(c, x - 10, y, .95 * s, 'coucou', { regard: [-.1, .2], lunettes: 1, ferme: clignement(t, 4) }),
      (x, y, s) => pieuvre(c, x, y - 60, .62 * s, { mode: t > T.deguisee && t < T.deguisee + 3 ? 'sole' : 'normal', t, regard: [-.1, .2], ferme: clignement(t, 5) }),
    ];
    for (let i = 0; i < 6; i++) {
      const a = accent(t, i), x = 200 + i * 304;
      let hop = 0; for (const ct of cites[i]) { const d = t - ct; if (d > 0 && d < 1) hop += Math.abs(Math.sin(d / .5 * Math.PI)) * 60; }
      const fete = fen(t, T.ruse, F('sconclusion_01') + 1.2, .4) + fen(t, T.abonne + 1.3, S.fin + 3, .4), dz = Math.sin(t * 8 + i * 1.3);
      const y = 880 - hop - Math.abs(dz) * 30 * fete;
      c.save(); c.translate(x, y); c.rotate(dz * .1 * fete); c.translate(-x, -y); dessins[i](x, y, 1 + a * .2); c.restore();
      c.fillStyle = '#1a1a1a'; c.fillRect(x - 110, 940, 220, 70); titre(c, noms[i], x, 975, 34 + a * 6, { couleur: a > .5 ? JAUNE : '#fff', contour: '#1a1a1a', ombre: false });
    }
  };
  return (c, t) => {
    scene(c, t);
    C.dessine(c, t);
    const kt = fen(t, F('sconclusion_03') - .6, S.fin + 9, .5);
    if (kt > 0) { c.save(); c.fillStyle = `rgba(15,5,20,${kt * .7})`; c.fillRect(0, 0, W, H); c.restore(); titre(c, 'SUPER-BÊTES', W / 2, H * .45, 170, { couleur: JAUNE, contour: BRUN, alpha: kt, echelle: 1 + (1 - easeOut(kt)) * .3 }); titre(c, 'ABONNE-TOI !', W / 2, H * .45 + 130, 60, { couleur: CREME, contour: BRUN, alpha: kt }); }
    noir(c, 1 - (t - S.debut) / .45);
  };
}

// ---------- assemblage ----------
const VIGS = Calques(); vignettes2(VIGS);
const SECTIONS = { s0: secOuverture(), s6: secGilbert(), s5: secDede(), s4: secVanessa(), s3: secJessica(), s2: secJeanMichel(), s1: secMireille(), sconclusion: secConclusion() };
TL.S.sconclusion.fin += 2.5;
const DUREE_FINALE = TL.S.sconclusion.fin;
function frame(c, t) {
  let amp = 0; for (const a of SECOUSSES) if (t > a && t < a + .6) amp += Math.exp(-(t - a) * 7);
  if (amp > .01) { c.translate(W / 2, H / 2); c.scale(1 + .035 * amp, 1 + .035 * amp); c.rotate(Math.sin(t * 90) * .008 * amp); c.translate(-W / 2 + Math.sin(t * 97) * 16 * amp, -H / 2 + Math.cos(t * 83) * 12 * amp); }
  for (const s of TL.ordre) if (t < s.fin || s === TL.ordre[TL.ordre.length - 1]) { SECTIONS[s.id](c, t); break; }
  c.setTransform(1, 0, 0, 1, 0, 0);
  if (!INSERTS.some(([x, d]) => t > x - .6 && t < x - .6 + d)) VIGS.dessine(c, t);
  for (let i = 0; i < TL.ordre.length - 1; i++) { const d = t - TL.ordre[i].fin; if (Math.abs(d) < .55) dossier(c, (d + .55) / 1.1, TITRES_DOSSIER[TL.ordre[i + 1].id]); }
}
const TITRES_DOSSIER = { s6: ['N°6', 'GILBERT'], s5: ['N°5', 'DÉDÉ'], s4: ['N°4', 'VANESSA'], s3: ['N°3', 'JESSICA'], s2: ['N°2', 'JEAN-MICHEL'], s1: ['N°1', 'MIREILLE'], sconclusion: ['', 'LES SUSPECTS'] };
for (let i = 0; i < TL.ordre.length - 1; i++) son('whoosh', TL.ordre[i].fin - .45, .5);
// dossier de police qui traverse l'écran (de droite à gauche) ; k = 0..1
function dossier(c, k, [num, nom]) {
  const L = lerp(W, -1.4 * W, ease(k)), w = 1.3 * W;
  c.save(); c.translate(L, 0); c.rotate(-.02);
  c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(-30, -40, w, H + 80);
  c.fillStyle = '#d8b878'; c.fillRect(0, -40, w, H + 80); c.fillStyle = '#c8a462'; c.fillRect(0, -40, 60, H + 80);
  c.fillStyle = '#d8b878'; c.beginPath(); c.roundRect(-140, 120, 160, 120, 20); c.fill();
  const r = rng(3); for (let i = 0; i < 400; i++) rond(c, r() * w, r() * H, 1 + r() * 2, 'rgba(120,80,30,.15)');
  c.translate(W * .62, H / 2);
  titre(c, 'DOSSIER ' + num, 0, -110, 70, { couleur: BRUN, contour: '#d8b878', ombre: false, espace: 6 });
  titre(c, nom, 0, 20, 150, { couleur: BRUN, contour: '#d8b878', ombre: false });
  c.rotate(-.12); c.strokeStyle = ROUGE; c.lineWidth = 10; c.strokeRect(-260, 110, 520, 110); titre(c, 'CONFIDENTIEL', 0, 165, 64, { couleur: ROUGE, contour: '#d8b878', ombre: false });
  c.restore();
}
