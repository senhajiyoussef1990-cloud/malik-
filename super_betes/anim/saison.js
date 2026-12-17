// Moteur commun des épisodes 4 à 8 : minutage sur les mots de la narration, calques de gags, caméra, décors paramétrés,
// sections types (un animal par section), ouverture et conclusion. Chaque épisode (episodeN.js) ne décrit que son contenu.
const VOIX = '../' + EP_NOM + '/voix/', PAUSE = .55;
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
// prénoms que la transcription écrit autrement (même prononciation)
const ALIAS = { thibault: 'thibaut', pascale: 'pascal' }, nk = (x) => { const n = norm(x); return ALIAS[n] || n; };
function M(id, mot, n = 1, frac = .5) {
  const r = TL.R[id], w = nk(mot); let k = 0;
  for (const [j, [a, , m]] of r.mots.entries()) if (j >= (r.saute || 0) && norm(m).startsWith(w) && ++k === n) return r.t + a;
  MANQUE.push(`${id}:${mot}`); return r.t + r.d * frac;
}
function P(id, mot, n = 1, avant = .12, apres = .3) {
  const r = TL.R[id], w = nk(mot); let k = 0, i = -1;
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
    num: (a, n) => { SECOUSSES.push(a + .3); add((c, t) => grandNumero(c, t, a, n), true); son('whoosh', a, .45); son('tampon', a + .3, .3); son('cloche', a + .1, .35); },
    carton: (a, b, p, nom, esp) => { add((c, t) => cartonPrenom(c, t, a, b, p, nom, esp), true); son('pop', a + .25, .4); },
    // fiche du fil rouge en fin de section (annonce, étiquette, PV, carnet, fiche de héros), tamponnée au bout d'une seconde
    carte: (a, b, cfg) => { add((c, t) => { const k = fenetre(t, a, b, .35); if (k <= 0) return; c.save(); c.globalAlpha = k; FICHE(c, W - 330, lerp(-300, 470, easeOut((t - a) / .5)), 1.15, cfg, t > a + 1); c.restore(); }, true); son('whoosh', a, .35); SECOUSSES.push(a + 1); son('tampon', a + 1, .55); },
    dessineI: (c, t) => { for (const f of I) f(c, t); },
    dessine: (c, t) => { for (const f of I) f(c, t); if (!R.some(([a, b]) => t > a + .1 && t < b - .1)) for (const f of L) f(c, t); for (const f of G) f(c, t); },
  };
}
const fondus = (c, t, S) => noir(c, Math.max(1 - (t - S.debut) / .45, sstep(S.fin - .45, S.fin, t)));
const fen = fenetre;


// ===================================================================== décors paramétrés (pré-rendus une fois)
// o : { ciel:[haut, bas], sol:[haut, bas], horizon, etoiles, lune:[x,y], soleil:[x,y,couleur], collines:[couleur, n], arbres:[type, n, couleur],
//       eau:[y, couleur], mer (fond marin), interieur:[mur, sol], ville:couleur, neige, rochers, herbes:[couleur], brume }
const GSOL = 900, DEC = {};
function arbre(k, type, x, y, h, col, r) {
  k.save(); k.translate(x, y);
  if (type === 'acacia') { k.strokeStyle = '#4a3020'; k.lineWidth = h * .05; k.lineCap = 'round'; k.beginPath(); k.moveTo(0, 0); k.quadraticCurveTo(-h * .05, -h * .5, h * .1, -h * .75); k.moveTo(0, -h * .4); k.lineTo(-h * .25, -h * .7); k.stroke(); k.fillStyle = col; k.beginPath(); k.ellipse(0, -h * .8, h * .55, h * .12, 0, 0, 7); k.fill(); }
  else if (type === 'palmier') { k.strokeStyle = '#7a5a3a'; k.lineWidth = h * .05; k.beginPath(); k.moveTo(0, 0); k.quadraticCurveTo(h * .1, -h * .5, 0, -h); k.stroke(); k.fillStyle = col; for (let i = 0; i < 7; i++) { k.save(); k.translate(0, -h); k.rotate(i / 7 * 6.28 + r()); k.beginPath(); k.ellipse(h * .2, 0, h * .22, h * .05, 0, 0, 7); k.fill(); k.restore(); } }
  else if (type === 'sapin') { k.fillStyle = '#4a3020'; k.fillRect(-h * .03, -h * .15, h * .06, h * .15); k.fillStyle = col; for (let i = 0; i < 3; i++) { k.beginPath(); k.moveTo(-h * (.3 - i * .07), -h * (.1 + i * .25)); k.lineTo(0, -h * (.45 + i * .25)); k.lineTo(h * (.3 - i * .07), -h * (.1 + i * .25)); k.fill(); } }
  else if (type === 'cactus') { k.fillStyle = col; k.beginPath(); k.roundRect(-h * .06, -h, h * .12, h, h * .06); k.fill(); k.beginPath(); k.roundRect(-h * .25, -h * .7, h * .1, h * .35, h * .05); k.roundRect(h * .15, -h * .8, h * .1, h * .3, h * .05); k.fill(); k.fillRect(-h * .2, -h * .45, h * .2, h * .07); k.fillRect(0, -h * .55, h * .2, h * .07); }
  else if (type === 'tropical') { k.strokeStyle = '#5a3a20'; k.lineWidth = h * .06; k.beginPath(); k.moveTo(0, 0); k.lineTo(0, -h * .7); k.stroke(); k.fillStyle = col; for (let i = 0; i < 6; i++) { k.beginPath(); k.ellipse((r() - .5) * h * .5, -h * (.7 + r() * .3), h * (.2 + r() * .15), h * .14, 0, 0, 7); k.fill(); } }
  else { k.fillStyle = '#5a3a20'; k.fillRect(-h * .04, -h * .5, h * .08, h * .5); k.fillStyle = col; for (let i = 0; i < 5; i++) { k.beginPath(); k.arc((r() - .5) * h * .4, -h * (.55 + r() * .3), h * (.15 + r() * .1), 0, 7); k.fill(); } }
  k.restore();
}
function prepDecor(nom, o) {
  if (DEC[nom]) return DEC[nom]; const r = rng(nom.length * 77 + nom.charCodeAt(0)), D = DEC[nom] = {};
  const hz = o.horizon ?? 640;
  const f = toile(W, H), k = f.getContext('2d');
  if (o.interieur) { degrade(k, [[0, o.interieur[0]], [1, o.interieur[0]]]); k.fillStyle = 'rgba(255,255,255,.06)'; for (let x = 0; x < W; x += 120) k.fillRect(x, 0, 60, H); }
  else if (o.mer) { degrade(k, [[0, o.mer[0]], [1, o.mer[1]]]); k.save(); k.globalCompositeOperation = 'screen'; for (let i = 0; i < 9; i++) { const x = r() * W; const g = k.createLinearGradient(0, 0, 0, H); g.addColorStop(0, 'rgba(200,240,255,.18)'); g.addColorStop(1, 'rgba(200,240,255,0)'); k.fillStyle = g; k.beginPath(); k.moveTo(x, 0); k.lineTo(x + 60, 0); k.lineTo(x + 260, H); k.lineTo(x + 120, H); k.fill(); } k.restore(); for (let i = 0; i < 60; i++) { k.fillStyle = 'rgba(255,255,255,.25)'; k.beginPath(); k.arc(r() * W, r() * H, 1 + r() * 2.5, 0, 7); k.fill(); } }
  else degrade(k, [[0, o.ciel[0]], [hz / H, o.ciel[1]], [1, o.ciel[1]]]);
  if (o.etoiles) for (let i = 0; i < o.etoiles; i++) { k.fillStyle = `rgba(255,255,255,${.4 + r() * .6})`; k.beginPath(); k.arc(r() * W, r() * hz * .9, .8 + r() * 2, 0, 7); k.fill(); }
  if (o.lune) { const [x, y] = o.lune; const g = k.createRadialGradient(x, y, 20, x, y, 260); g.addColorStop(0, 'rgba(255,255,230,.5)'); g.addColorStop(1, 'rgba(255,255,230,0)'); k.fillStyle = g; k.fillRect(x - 300, y - 300, 600, 600); k.fillStyle = '#fffbe8'; k.beginPath(); k.arc(x, y, 60, 0, 7); k.fill(); }
  if (o.soleil) { const [x, y, col] = o.soleil; const g = k.createRadialGradient(x, y, 30, x, y, 420); g.addColorStop(0, col); g.addColorStop(1, 'rgba(255,255,255,0)'); k.fillStyle = g; k.fillRect(0, 0, W, H); k.fillStyle = col; k.beginPath(); k.arc(x, y, 80, 0, 7); k.fill(); }
  if (o.ville) couche(k, 2, (q) => { for (let x = -40; x < W; x += 80 + r() * 90) { const h = 120 + r() * 380, w = 70 + r() * 90; q.fillStyle = o.ville; q.fillRect(x, hz - h, w, h + 10); q.fillStyle = 'rgba(255,240,180,.35)'; for (let yy = hz - h + 20; yy < hz - 20; yy += 34) for (let xx = x + 12; xx < x + w - 14; xx += 26) if (r() < .5) q.fillRect(xx, yy, 12, 16); } });
  if (o.collines) couche(k, 6, (q) => { const [col, n] = o.collines; for (let i = 0; i < n; i++) { q.fillStyle = col; q.beginPath(); q.ellipse(r() * W, hz + 40, 300 + r() * 400, 120 + r() * 140, 0, Math.PI, 0); q.fill(); } });
  if (o.arbres && !o.mer) couche(k, 4, (q) => { const [type, n, col] = o.arbres; for (let i = 0; i < n; i++) arbre(q, type, r() * W, hz + 10 + r() * 30, 160 + r() * 200, col, r); });
  if (o.eau) { const [y, col] = o.eau; k.fillStyle = col; k.fillRect(0, y, W, H - y); k.strokeStyle = 'rgba(255,255,255,.35)'; k.lineWidth = 3; for (let i = 0; i < 50; i++) { const x = r() * W, yy = y + 10 + r() * (H - y); k.beginPath(); k.moveTo(x, yy); k.lineTo(x + 30 + r() * 50, yy); k.stroke(); } }
  if (o.brume) { const g = k.createLinearGradient(0, hz - 200, 0, hz + 40); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(1, o.brume); k.fillStyle = g; k.fillRect(0, hz - 200, W, 260); }
  D.fond = f;
  // sol (plan des acteurs)
  const s = toile(W, H), q = s.getContext('2d');
  if (o.sol) { const g = q.createLinearGradient(0, GSOL - 140, 0, H); g.addColorStop(0, o.sol[0]); g.addColorStop(1, o.sol[1]); q.fillStyle = g; q.beginPath(); q.moveTo(0, GSOL - 120); for (let x = 0; x <= W; x += 80) q.lineTo(x, GSOL - 120 + Math.sin(x * .004 + r()) * 14); q.lineTo(W, H); q.lineTo(0, H); q.fill();
    q.fillStyle = 'rgba(0,0,0,.08)'; for (let i = 0; i < 160; i++) { q.beginPath(); q.ellipse(r() * W, GSOL - 100 + r() * 300, 6 + r() * 18, 3 + r() * 6, 0, 0, 7); q.fill(); }
    if (o.herbes) herbes(q, r, 160, GSOL - 110, H, 20, 60, o.herbes);
    if (o.rochers) for (let i = 0; i < o.rochers; i++) { const x = r() * W, y = GSOL - 90 + r() * 160, rr = 30 + r() * 50; q.fillStyle = '#8a8478'; q.strokeStyle = BRUN; q.lineWidth = 6; q.beginPath(); q.ellipse(x, y, rr * 1.5, rr, 0, Math.PI, 0); q.closePath(); q.fill(); q.stroke(); }
    if (o.mer) for (let i = 0; i < 14; i++) { const x = r() * W, h = 120 + r() * 180; q.strokeStyle = BRUN; q.lineWidth = 18; q.lineCap = 'round'; q.beginPath(); q.moveTo(x, GSOL - 80); q.quadraticCurveTo(x + 30, GSOL - 80 - h / 2, x - 10, GSOL - 80 - h); q.stroke(); q.strokeStyle = r() < .5 ? '#3a9a5a' : '#5ab06a'; q.lineWidth = 10; q.stroke(); }
    if (o.neige) { q.fillStyle = 'rgba(255,255,255,.6)'; for (let i = 0; i < 90; i++) { q.beginPath(); q.ellipse(r() * W, GSOL - 100 + r() * 300, 20 + r() * 60, 4 + r() * 8, 0, 0, 7); q.fill(); } } }
  D.sol = s; return D;
}
// scène : décor + acteurs dans le repère du monde (caméra cam = {x, y, z}) ; avant = premier plan ; meteo(c, t) par-dessus
function scene(c, t, cam, nom, o, acteurs, avant = null, vign = .45) {
  const D = prepDecor(nom, o); cadre(c, cam, D.fond, D.sol, acteurs, avant, o.teinte || null, vign);
  if (o.pluie) { c.save(); c.strokeStyle = 'rgba(200,220,255,.4)'; c.lineWidth = 2; for (let i = 0; i < 120; i++) { const x = (hash(i) * W + t * 200) % W, y = (hash(i + 3) * H + t * 1400) % H; c.beginPath(); c.moveTo(x, y); c.lineTo(x - 8, y + 30); c.stroke(); } c.restore(); }
  if (o.flocons) { c.save(); c.fillStyle = 'rgba(255,255,255,.85)'; for (let i = 0; i < 140; i++) { const x = (hash(i) * W - t * 400 * o.flocons + 99999) % W, y = (hash(i + 3) * H + t * 160) % H; c.beginPath(); c.arc(x, y, 2 + hash(i + 7) * 4, 0, 7); c.fill(); } c.restore(); }
  if (o.neigeMarine) { c.save(); c.fillStyle = 'rgba(255,255,255,.5)'; for (let i = 0; i < 90; i++) { const x = (hash(i) * W + Math.sin(t + i) * 20), y = (hash(i + 3) * H + t * 30) % H; c.beginPath(); c.arc(x, y, 1.5 + hash(i + 7) * 2, 0, 7); c.fill(); } c.restore(); }
}

// ===================================================================== sections types
// ancres des nouveaux personnages (œil, et taille des symboles d'émotion)
Object.assign(ANCRES, { castor: [236, -222, 50], tisserin: [104, -188, 40], araignee: [0, -60, 50], termite: [140, -112, 40], jardinier: [112, -205, 45], globe: [80, -140, 50],
  loris: [40, -308, 50], pitohui: [104, -198, 40], ornitho: [160, -118, 45], bombardier: [188, -108, 40], cone: [252, -96, 45], doree: [132, -166, 45],
  voilier: [200, -16, 60], guepard: [266, -314, 45], cicindele: [178, -122, 40], fourmiP: [196, -146, 40], martinet: [126, -14, 40], faucon: [76, -300, 45],
  kiwi: [146, -172, 40], cecilie: [20, -110, 40], pipa: [220, -56, 40], manchot: [48, -534, 50], hippo: [50, -410, 45], odette: [0, -200, 60],
  teigne: [148, -86, 40], crotale: [230, -310, 50], elephant: [340, -500, 70], effraie: [10, -350, 55], condylure: [170, -118, 40], caouanne: [232, -22, 45] });
// une section = un animal. cfg : { sid, num, prenom, espece, ancre, decor:[nom, o], X, Y, S, dessin(c, x, y, s, o, t, T), base,
//   jeu:[[rid, mot, durée, type, opts, n]], monde(c, t, T), avant(c, t, T), gags(C, T, S), fiche:{...}, ambiance, cote ('g' = vignettes à gauche) }
function sectionAnimal(cfg) {
  const S = TL.S[cfg.sid], C = Calques(), reps = EP.sections.find(s => s.id === cfg.sid).repliques;
  const r0 = reps[0], T = { prenom: M(r0, cfg.prenom.toLowerCase()), num: M(r0, 'numero') };
  C.num(T.num, cfg.num);
  C.carton(T.prenom, T.prenom + 5, 'N°' + cfg.num, cfg.prenom.toUpperCase(), cfg.espece);
  if (cfg.gags) cfg.gags(C, T, S);
  const fin = reps[reps.length - 1];
  C.carte(F(fin) - 1.6, S.fin, cfg.fiche);
  if (cfg.ambiance) ambiance(cfg.ambiance, S.debut, S.fin, .13);
  son('cloche', T.prenom - .3, .45);
  const X = cfg.X, Y = cfg.Y, Sc = cfg.S, [ax, ay] = ANCRES[cfg.ancre];
  const hx = X + ax * Sc, hy = Y + ay * Sc;
  const large = [0, 0, 1], moyen = V(hx - (cfg.cote === 'd' ? -200 : 200), hy + 120, 1.3), proche = V(hx - (cfg.cote === 'd' ? -120 : 120), hy + 60, 1.6);
  const cam0 = [[S.debut, ...large], [T.prenom - .2, ...moyen]];
  const cam = rythme(cam0, cfg.sid, [() => large, () => moyen, () => proche, () => moyen]);
  // jeu : actions explicites + une petite réaction automatique au début de chaque phrase sans action
  const JEU = []; for (const [rid, mot, d, type, o = {}, n = 1] of cfg.jeu || []) JEU.push([M(rid, mot, n), d, type, o]);
  // tacles du narrateur : l'animal visé réagit (double take, bouderie, colère, regard caméra)
  const reac = [['take', {}], ['boude', {}], ['regarde', { r: [0, .15] }], ['colere', {}], ['non', {}], ['triste', {}]]; let it = cfg.num;
  for (const rid of reps) { const n = TACLES[rid]; if (!n) continue; const m = TL.R[rid].mots; if (m.length < n) continue; const [ty, o] = reac[it++ % reac.length]; JEU.push([TL.R[rid].t + m[m.length - n][0] + .1, 1.8, ty, o]); }
  const auto = ['oui', 'penche', 'fier', 'regarde', 'hop', 'rire']; let ia = 0;
  for (const ts of debutsPhrases(cfg.sid)) if (!JEU.some(([a]) => Math.abs(a - ts) < 1.5)) { const ty = auto[ia++ % auto.length]; JEU.push([ts + .2, ty === 'hop' ? .8 : 1.2, ty, ty === 'regarde' ? { r: [-.12, .25] } : {}]); }
  JEU.push(...muetJeu(cfg.sid));
  const FIG_S = cfg.figurants ?? FIGURANTS[cfg.sid];
  return (c, t) => {
    scene(c, t, plans(t, cam), cfg.decor[0], cfg.decor[1], (c) => {
      if (cfg.monde) cfg.monde(c, t, T);
      figurants(c, t, FIG_S);
      const act = t > S.debut + 6 && t < S.fin - .8 ? libre(t, JEU) : 0;
      if (cfg.activiteFond) cfg.activiteFond(c, t, T, act);
      jouer(c, cfg.ancre, X, Y, Sc, t, JEU, { ferme: clignement(t, cfg.num), sourire: .7, ...(cfg.base || {}) }, (o) => cfg.dessin(c, X, Y, Sc, { ...o, act }, t, T), cfg.num);
      if (cfg.activite) cfg.activite(c, t, T, act);
      figurants(c, t, FIG_S, 1);
      if (cfg.avant) cfg.avant(c, t, T);
    });
    C.dessine(c, t);
    fondus(c, t, S);
  };
}


// ===================================================================== figurants
// Petite faune qui vit autour de la star, cohérente avec le décor. Tous les dessins regardent à droite, les pieds en (0, 0).
// liste : [[type, x, y, s, o]] ; o : { d: -1 retourne, va: [x0, x1] aller-retour, passe: [x0, x1] traversée en boucle,
//   v: vitesse px/s, vol: amplitude verticale, f: fréquence, saute: hauteur des sauts, ph: phase, ang: inclinaison, de/a: fenêtre de temps,
//   avant: 1 (devant la star), o: options propres au dessin }
const cligne = (t, ph) => ((t * .37 + ph * .71) % 1) < .04 ? 1 : 0;
const FIG = {
  oiseau: (c, s, t) => oiseau(c, 0, 0, s, t), escargot: (c, s, t) => escargot(c, 0, 0, s, t), tortue: (c, s, t) => tortue(c, 0, 0, s, t),
  papillon: (c, s, t) => papillon(c, 0, 0, s, t), chenille: (c, s, t) => chenille(c, 0, 0, s, t), coccinelle: (c, s, t) => coccinelle(c, 0, 0, s, t),
  souris: (c, s, t) => souris(c, 0, 0, s, t), abeille: (c, s, t, m, o) => abeille(c, 0, 0, s, t, o), sardine: (c, s, t) => sardine(c, 0, 0, s, Math.sin(t * 3) * .1),
  bebeHippo: (c, s, t) => bebeHippo(c, 0, 0, s, Math.sin(t * 2) * .2), chauveSouris: (c, s, t) => chauveSouris(c, 0, 0, s, t), araignee: (c, s, t) => { c.strokeStyle = 'rgba(230,230,230,.7)'; c.lineWidth = 2; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -1400); c.stroke(); araignee(c, 0, 0, s, t); },
  lion: (c, s, t) => lion(c, 0, 0, s, t), aigle: (c, s, t) => aigle(c, 0, 0, s, t), ours: (c, s, t) => ours(c, 0, 0, s, t),
  drongo: (c, s, t, m, o) => oiseauPerche(c, 0, 0, s, 'drongo', o), coucou: (c, s, t, m, o) => oiseauPerche(c, 0, 0, s, 'coucou', o), rousserolle: (c, s, t, m, o) => oiseauPerche(c, 0, 0, s, 'rousserolle', o),
  bonhomme: (c, s, t, m, o) => bonhomme(c, 0, 0, s, { jambes: m ? t * 8 : null, ...o }),
};
for (const n of ['opossum', 'suricate', 'luciole', 'mante', 'pieuvre', 'renard', 'poisson', 'puce', 'fourmi', 'crocodile', 'bousier', 'acarien', 'crevetteMante', 'crabe', 'chat', 'chien',
  'castor', 'tisserin', 'araigneeDarwin', 'termite', 'jardinier', 'jardiniere', 'poissonGlobe', 'loris', 'pitohui', 'ornithorynque', 'bombardier', 'crapaud', 'cone', 'grenouilleDoree',
  'voilier', 'guepard', 'cicindele', 'fourmiPiege', 'martinet', 'faucon', 'kiwi', 'cecilie', 'pipa', 'manchot', 'hippocampe', 'pieuvreFonds', 'teigne', 'crotale', 'elephant', 'effraie', 'condylure', 'caouanne'])
  FIG[n] = ((f) => (c, s, t, m, o) => f(c, 0, 0, s, { t, marche: m ? t * 6 : 0, phase: t * 6, course: m ? .5 : 0, ...o }))(eval(n));
function figurants(c, t, liste, avant = 0) {
  if (!liste) return;
  liste.forEach(([ty, x, y, s, o = {}], i) => {
    if (!o.avant !== !avant || (o.de && t < o.de) || (o.a && t > o.a)) return;
    const ph = o.ph ?? i * .37; let px = x, py = y, d = o.d || 1, m = 0;
    if (o.va) { const [x0, x1] = o.va, L = Math.abs(x1 - x0), sg = Math.sign(x1 - x0), p = ((t + ph * 40) * (o.v || 60)) % (2 * L), aller = p < L; px = x0 + sg * (aller ? p : 2 * L - p); d = aller ? sg : -sg; m = 1; }
    if (o.passe) { const [x0, x1] = o.passe, L = Math.abs(x1 - x0), sg = Math.sign(x1 - x0); px = x0 + sg * (((t + ph * 40) * (o.v || 120)) % L); d = sg; m = 1; }
    if (o.vol) py += Math.sin(t * (o.f || 2) + ph * 6) * o.vol;
    if (o.saute) py -= Math.abs(Math.sin(t * (o.f || 3) + ph * 5)) * o.saute;
    c.save(); c.translate(px, py); if (o.ang) c.rotate(o.ang); c.scale(d, 1);
    FIG[ty](c, s, t + ph * 3, m, { ferme: cligne(t, ph), regard: [.3, 0], ...(o.o || {}) });
    c.restore();
  });
}

// ===================================================================== transitions, ouverture, conclusion
// TRANSITION = { couleur:[haut, bas], bandeau: 'SUPER-BÊTES IMMOBILIER', mot: 'ANNONCE' } (défini par l'épisode)
function affiche(c, k, [num, nom]) {
  const L = lerp(W, -1.4 * W, ease(k)), w = 1.3 * W, TR = TRANSITION;
  c.save(); c.translate(L, 0); c.rotate(-.02);
  c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(-30, -40, w, H + 80);
  const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, TR.couleur[0]); g.addColorStop(1, TR.couleur[1]); c.fillStyle = g; c.fillRect(0, -40, w, H + 80);
  c.fillStyle = 'rgba(255,255,255,.12)'; for (let i = 0; i < 16; i++) { c.save(); c.translate(W * .62, H / 2); c.rotate(i * Math.PI / 8); c.fillRect(0, -40, 1600, 80); c.restore(); }
  c.translate(W * .62, H / 2);
  titre(c, num ? TR.mot + ' ' + num : TR.fin, 0, -120, 70, { couleur: CREME, contour: BRUN, espace: 6 });
  titre(c, nom, 0, 20, 160, { couleur: JAUNE, contour: BRUN });
  c.rotate(-.06); c.fillStyle = '#1a1a1a'; c.fillRect(-340, 120, 680, 90); titre(c, TR.bandeau, 0, 165, 40, { couleur: '#fff', contour: '#1a1a1a', ombre: false });
  c.restore();
}
// carton-titre de l'épisode (fin de l'ouverture)
function titreEpisode(c, t, a, b, n, nom, coul) {
  const k = fenetre(t, a, b, .4); if (k <= 0) return;
  c.save(); c.globalAlpha = k; c.fillStyle = `rgba(10,5,20,${.55 * k})`; c.fillRect(0, 0, W, H); c.restore();
  const e = 1 + (1 - easeOut((t - a) / .5)) * .4;
  titre(c, 'SUPER-BÊTES', W / 2, H * .36, 150, { couleur: JAUNE, contour: BRUN, alpha: k, echelle: e });
  titre(c, 'ÉPISODE ' + n, W / 2, H * .52, 56, { couleur: CREME, contour: BRUN, alpha: k, espace: 8 });
  titre(c, nom, W / 2, H * .66, 120, { couleur: coul, contour: BRUN, alpha: k, echelle: e });
}
// conclusion type : les 6 animaux alignés devant un fond, ils sautent quand on les cite.
// cfg : { decor:[nom, o], fond(c, t, T) dans le monde, dessins:[(c, x, y, s, t, o)], noms:[...], y, pas, echelles, gags(C, T, S), commentaire, tampon, final(c, t, T, S) }
function conclusionType(cfg) {
  const S = TL.S.sconclusion, C = Calques(), R = EP.sections.find(s => s.id === 'sconclusion').repliques;
  const nR = R.length, rAbo = R[nR - 1], rCom = R[nR - 2];
  const T = { lecon: M(R[1], 'lecon'), comm: M(rCom, 'commentaire'), abonne: M(rAbo, 'abonne') };
  T.deadpan = debutsPhrases('sconclusion').filter(x => x > T.comm + .3 && x < F(rCom))[0] || T.comm + 2;
  C.add((c, t) => boiteCommentaire(c, t, T.comm - .3, T.deadpan - .1, W * .5, 220, cfg.commentaire));
  C.eti(T.deadpan, cfg.tampon, W * .5, 160, F(rCom) + .5);
  C.add((c, t) => boutonAbonne(c, t, T.abonne - .3, S.fin + 3, W * .5, H * .22, T.abonne + 1.3)); son('pop', T.abonne + 1.3, .6); son('ding', T.abonne + 1.4, .4);
  C.add((c, t) => confettis(c, t, T.lecon, T.lecon + 4));
  if (cfg.gags) cfg.gags(C, T, S);
  const cites = cfg.noms.map(nm => { const out = []; for (const r of R) { let n = 1; for (;;) { const tm = TL.R[r].mots.filter(([, , m]) => norm(m).startsWith(nk(nm))); if (n > tm.length) break; out.push(TL.R[r].t + tm[n - 1][0]); n++; } } return out; });
  const accent = (t, i) => Math.max(0, ...cites[i].map(a => fen(t, a - .1, a + 2, .25)));
  return (c, t) => {
    scene(c, t, { x: 0, y: 40, z: 1.04 }, cfg.decor[0], cfg.decor[1], (c) => {
      if (cfg.fond) cfg.fond(c, t, T);
      figurants(c, t, cfg.figurants ?? FIGURANTS.sconclusion);
      figurants(c, t, cfg.figurants ?? FIGURANTS.sconclusion, 1);
      const n = cfg.dessins.length;
      for (let i = 0; i < n; i++) {
        const a = accent(t, i), x = W / 2 + (i - (n - 1) / 2) * cfg.pas;
        let hop = 0; for (const ct of cites[i]) { const d = t - ct; if (d > 0 && d < 1) hop += Math.abs(Math.sin(d / .5 * Math.PI)) * 50; }
        const fete = fen(t, T.abonne + 1.3, S.fin + 3, .4), dz = Math.sin(t * 8 + i * 1.3);
        const y = cfg.y - hop - Math.abs(dz) * 24 * fete;
        c.save(); c.translate(x, y); c.rotate(dz * .06 * fete); c.translate(-x, -y); cfg.dessins[i](c, x, y, cfg.echelles[i] * (1 + a * .15), t, { ferme: clignement(t, i + 1), sourire: .9, regard: [-.1, .2], t }); c.restore();
        titre(c, cfg.noms[i].toUpperCase(), x, cfg.y + 60, 36 + a * 8, { couleur: a > .5 ? JAUNE : '#fff', contour: '#1a1a1a', ombre: false });
      }
    });
    C.dessine(c, t);
    if (cfg.final) cfg.final(c, t, T, S);
    const kt = fen(t, F(rAbo) + .9, S.fin + 9, .5);
    if (kt > 0) { c.save(); c.fillStyle = `rgba(15,5,20,${kt * .7})`; c.fillRect(0, 0, W, H); c.restore(); titre(c, 'SUPER-BÊTES', W / 2, H * .45, 170, { couleur: JAUNE, contour: BRUN, alpha: kt, echelle: 1 + (1 - easeOut(kt)) * .3 }); titre(c, 'ABONNE-TOI !', W / 2, H * .45 + 130, 60, { couleur: CREME, contour: BRUN, alpha: kt }); }
    noir(c, 1 - (t - S.debut) / .45);
  };
}
// petits outils de dessin communs aux épisodes
const lbl = (c, txt, x, y, t = 34, col = BRUN, fond = '#fff') => titre(c, txt, x, y, t, { couleur: col, contour: fond, ombre: false });
const eauV = (c, y, col = '#5ab0e0') => { c.fillStyle = col; c.fillRect(0, y, 640, 420 - y); c.strokeStyle = 'rgba(255,255,255,.5)'; c.lineWidth = 3; for (let i = 0; i < 8; i++) { c.beginPath(); c.moveTo(40 + i * 80, y + 20 + (i % 3) * 30); c.lineTo(80 + i * 80, y + 20 + (i % 3) * 30); c.stroke(); } };
const ciel = (c, h = '#bfe4ff', b = '#eef8ff') => { const g = c.createLinearGradient(0, 0, 0, 420); g.addColorStop(0, h); g.addColorStop(1, b); c.fillStyle = g; c.fillRect(0, 0, 640, 420); };
const pop = (d, a = 0, dur = .35) => easeOut(clamp((d - a) / dur));
const S_fin = (sid) => TL.S[sid].fin;
const emo = (c, e, x, y, u, d) => emote(c, e, x - 60 * u / 100 * 1.6, y + 160 * u / 100 * 1.6, u, d, 1);
// vignette sur la phrase qui contient le mot : v(C, 's6_00', 'dents', fond, dessin, cote, legende, n)
const v = (C, rid, mot, fond, dessin, cote = 'g', legende = null, n = 1) => vig(C, P(rid, mot, n), fond, dessin, cote, legende);
// assemblage : SECTIONS = { s0: ..., s6: ..., ... } ; TITRES_AFFICHE = { s6: ['N°6', 'DIDIER'], ... }
let SECTIONS = {}, TITRES_AFFICHE = {}, DUREE_FINALE = 0;
function monter(sections, titres) {
  SECTIONS = sections; TITRES_AFFICHE = titres;
  TL.S.sconclusion.fin += 2.5; DUREE_FINALE = TL.S.sconclusion.fin;
  for (let i = 0; i < TL.ordre.length - 1; i++) son('whoosh', TL.ordre[i].fin - .45, .5);
}
function frame(c, t) {
  let amp = 0; for (const a of SECOUSSES) if (t > a && t < a + .6) amp += Math.exp(-(t - a) * 7);
  if (amp > .01) { c.translate(W / 2, H / 2); c.scale(1 + .035 * amp, 1 + .035 * amp); c.rotate(Math.sin(t * 90) * .008 * amp); c.translate(-W / 2 + Math.sin(t * 97) * 16 * amp, -H / 2 + Math.cos(t * 83) * 12 * amp); }
  for (const s of TL.ordre) if (t < s.fin || s === TL.ordre[TL.ordre.length - 1]) { SECTIONS[s.id](c, t); break; }
  c.setTransform(1, 0, 0, 1, 0, 0);
  for (let i = 0; i < TL.ordre.length - 1; i++) { const d = t - TL.ordre[i].fin; if (Math.abs(d) < .55) affiche(c, (d + .55) / 1.1, TITRES_AFFICHE[TL.ordre[i + 1].id]); }
}
