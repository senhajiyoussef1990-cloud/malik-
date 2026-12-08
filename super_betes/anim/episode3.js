// Épisode 3 « Les Costauds » : même mécanique que les épisodes 1 et 2, chaque gag est calé sur un mot de la narration.
const VOIX = '../ep03_les_costauds/voix/', PAUSE = .55, NOTE_TITRE = 'MUSCLE-MÈTRE';
const MANQUE = [];
const TL = (() => {
  const R = {}, S = {}, ordre = []; let t = 0;
  for (const s of EP.sections) {
    const sec = { id: s.id, debut: t };
    const dur = (r) => EP.repliques[r].duree, mots = (r) => EP.repliques[r].mots;
    let u = s.id === 's0' ? .6 : t + 1.0;
    s.repliques.forEach((r, i) => { R[r] = { t: u, d: dur(r), mots: mots(r) }; u += dur(r) + (s.id === 's0' ? .7 : PAUSE); });
    t = u + (s.id === 's0' ? 2.6 : .9);
    sec.fin = t; S[s.id] = sec; ordre.push(sec);
  }
  return { R, S, ordre, duree: t };
})();
const DUREE = TL.duree;
const norm = (s) => s.replace(/œ/g, 'oe').replace(/Œ/g, 'OE').replace(/^.*['’]/, '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '');
function M(id, mot, n = 1, frac = .5) {
  const r = TL.R[id], w = norm(mot); let k = 0;
  for (const [a, , m] of r.mots) if (norm(m).startsWith(w) && ++k === n) return r.t + a;
  MANQUE.push(`${id}:${mot}`); return r.t + r.d * frac;
}
function P(id, mot, n = 1, avant = .12, apres = .3) {
  const r = TL.R[id], w = norm(mot); let k = 0, i = -1;
  r.mots.forEach(([, , m], j) => { if (i < 0 && norm(m).startsWith(w) && ++k === n) i = j; });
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
    // carte de combattant en fin de section, avec le record tamponné
    carte: (a, b, prenom, num, disc, portrait, record) => { add((c, t) => { const k = fenetre(t, a, b, .35); if (k <= 0) return; c.save(); c.globalAlpha = k; carteCombattant(c, W - 330, lerp(-300, 420, easeOut((t - a) / .5)), 1.2, prenom, num, disc, portrait, .05, t > a + 1 ? record : null); c.restore(); }, true); son('whoosh', a, .35); SECOUSSES.push(a + 1); son('tampon', a + 1, .55); },
    dessineI: (c, t) => { for (const f of I) f(c, t); },
    dessine: (c, t) => { for (const f of I) f(c, t); if (!R.some(([a, b]) => t > a + .1 && t < b - .1)) for (const f of L) f(c, t); for (const f of G) f(c, t); },
  };
}
const fondus = (c, t, S) => noir(c, Math.max(1 - (t - S.debut) / .45, sstep(S.fin - .45, S.fin, t)));
const fen = fenetre;

// ---------------------------------------------------------------- éléments propres à l'épisode
function carteCombattant(c, x, y, s, prenom, num, disc, portrait, ang = 0, record = null) {
  c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s);
  c.fillStyle = 'rgba(0,0,0,.3)'; c.fillRect(-150, -170, 316, 400);
  c.fillStyle = '#1e2a4a'; c.strokeStyle = BRUN; c.lineWidth = 6; c.beginPath(); c.roundRect(-160, -180, 320, 400, 18); c.fill(); c.stroke();
  c.fillStyle = '#ffd23f'; c.beginPath(); c.roundRect(-160, -180, 320, 64, [18, 18, 0, 0]); c.fill(); titre(c, 'COMBATTANT ' + num, 0, -148, 28, { couleur: BRUN, contour: '#ffd23f', ombre: false });
  c.save(); c.beginPath(); c.roundRect(-130, -100, 260, 190, 12); c.fillStyle = '#e8eef8'; c.fill(); c.clip(); c.translate(0, 0); portrait(c); c.restore();
  titre(c, prenom, 0, 125, 50, { couleur: CREME, contour: '#0e1630' });
  titre(c, disc, 0, 180, 26, { couleur: '#9fe0ff', contour: '#0e1630', poids: 800 });
  if (record) { c.save(); c.translate(40, 20); c.rotate(-.18); c.strokeStyle = ROUGE; c.lineWidth = 8; c.strokeRect(-150, -42, 300, 84); titre(c, record, 0, 0, 44, { couleur: ROUGE, contour: CREME, ombre: false }); c.restore(); }
  c.restore();
}
// affiche de combat qui traverse l'écran (transition entre deux candidats) ; k = 0..1
function affiche(c, k, [num, nom]) {
  const L = lerp(W, -1.4 * W, ease(k)), w = 1.3 * W;
  c.save(); c.translate(L, 0); c.rotate(-.02);
  c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(-30, -40, w, H + 80);
  const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#d02a2a'); g.addColorStop(1, '#7a0e1a'); c.fillStyle = g; c.fillRect(0, -40, w, H + 80);
  c.fillStyle = 'rgba(255,210,63,.18)'; for (let i = 0; i < 16; i++) { c.save(); c.translate(W * .62, H / 2); c.rotate(i * Math.PI / 8); c.fillRect(0, -40, 1600, 80); c.restore(); }
  c.translate(W * .62, H / 2);
  titre(c, num ? 'CANDIDAT ' + num : 'LE PODIUM', 0, -120, 70, { couleur: CREME, contour: BRUN, espace: 6 });
  titre(c, nom, 0, 20, 160, { couleur: JAUNE, contour: BRUN });
  c.rotate(-.06); c.fillStyle = '#1a1a1a'; c.fillRect(-300, 120, 600, 90); titre(c, 'CHAMPIONNAT DES COSTAUDS', 0, 165, 40, { couleur: '#fff', contour: '#1a1a1a', ombre: false });
  c.restore();
}
function griffeChat(c, x, y, s, ang) { c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); plein(c, '#f0c890'); c.beginPath(); c.ellipse(0, -120, 200, 150, 0, 0, 7); remplir(c); for (let i = 0; i < 4; i++) { const gx = -120 + i * 80; plein(c, '#f4f0ea'); c.beginPath(); c.moveTo(gx - 18, 0); c.quadraticCurveTo(gx + 10, 120, gx + 40, 170); c.quadraticCurveTo(gx + 10, 80, gx + 18, 0); c.closePath(); remplir(c); } c.restore(); }
function immeuble(c, x, y, h, w = 220) { plein(c, '#8aa0c0'); c.beginPath(); c.rect(x - w / 2, y - h, w, h); remplir(c); c.fillStyle = '#ffe8a0'; for (let yy = y - h + 30; yy < y - 30; yy += 46) for (let xx = x - w / 2 + 24; xx < x + w / 2 - 30; xx += 52) c.fillRect(xx, yy, 28, 26); }
function grue(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); c.strokeStyle = '#e0a020'; c.lineWidth = 26; c.lineCap = 'square'; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -900); c.lineTo(700, -900); c.stroke(); c.strokeStyle = BRUN; c.lineWidth = 4; c.beginPath(); c.moveTo(600, -900); c.lineTo(600, -560); c.stroke(); c.restore(); }
function camion(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#3a7ad0'); c.beginPath(); c.roundRect(-220, -170, 300, 150, 12); remplir(c); plein(c, '#e0a020'); c.beginPath(); c.roundRect(80, -130, 130, 110, 14); remplir(c); c.fillStyle = '#bfe4ff'; c.fillRect(140, -115, 50, 44); for (const wx of [-150, 0, 150]) { rond(c, wx, -12, 34, '#1a1a1a'); rond(c, wx, -12, 14, '#9a9a9a'); } c.restore(); }
function tartine(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#e8b060'); c.beginPath(); c.roundRect(-130, -100, 260, 200, 40); remplir(c); c.fillStyle = '#f4dca0'; c.beginPath(); c.roundRect(-105, -78, 210, 156, 30); c.fill(); c.fillStyle = '#c03040'; for (let i = 0; i < 6; i++) rond(c, -60 + (i % 3) * 60, -30 + Math.floor(i / 3) * 60, 20, '#c03040'); c.restore(); }
function aquarium(c, x, y, w, h, fis, t) { c.save(); c.translate(x, y); c.fillStyle = 'rgba(120,200,240,.45)'; c.strokeStyle = BRUN; c.lineWidth = 12; c.beginPath(); c.rect(-w / 2, -h, w, h); c.fill(); c.stroke(); c.fillStyle = '#d8c890'; c.fillRect(-w / 2 + 6, -60, w - 12, 54); c.restore(); if (fis > 0) fissure(c, t, t - fis * 2, t + 5, x + w * .2, y - h * .55); }
function bulleCavitation(c, x, y, k) {
  // k 0..1 : la bulle grossit (0..0.6) puis s'effondre en éclair (0.6..1)
  if (k <= 0 || k >= 1) return; const r = k < .6 ? 140 * Math.sin(k / .6 * Math.PI / 2) : 140 * (1 - (k - .6) / .25);
  if (r > 2) { const g = c.createRadialGradient(x - r * .3, y - r * .3, 2, x, y, r); g.addColorStop(0, 'rgba(255,255,255,.9)'); g.addColorStop(.4, 'rgba(200,240,255,.35)'); g.addColorStop(1, 'rgba(160,220,255,.2)'); c.fillStyle = g; c.strokeStyle = 'rgba(255,255,255,.8)'; c.lineWidth = 4; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.stroke(); }
  if (k > .8) { const e = (k - .8) / .2; c.save(); c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(x, y, 0, x, y, 260 * e + 20); g.addColorStop(0, `rgba(255,255,220,${1 - e})`); g.addColorStop(1, 'rgba(255,255,200,0)'); c.fillStyle = g; c.fillRect(x - 300, y - 300, 600, 600); c.strokeStyle = `rgba(255,255,255,${1 - e})`; c.lineWidth = 6; c.beginPath(); c.arc(x, y, 300 * e, 0, 7); c.stroke(); c.restore(); }
}
function ring(c, x, y, w, k) {
  // cordes et poteaux d'un ring de boxe autour de (x, y) ; k = apparition 0..1
  if (k <= 0) return; c.save(); c.globalAlpha = k; const h = 420 * easeOut(k);
  for (const sx of [-1, 1]) { plein(c, '#d0d4dc'); c.beginPath(); c.roundRect(x + sx * w / 2 - 16, y - h - 40, 32, h + 40, 10); remplir(c); plein(c, ROUGE); c.beginPath(); c.roundRect(x + sx * w / 2 - 24, y - h - 60, 48, 50, 10); remplir(c); }
  for (let i = 0; i < 3; i++) { const yy = y - h * (.35 + i * .3); c.strokeStyle = ['#e0303a', '#f4f4f4', '#2a6ad0'][i]; c.lineWidth = 14; c.beginPath(); c.moveTo(x - w / 2, yy); c.quadraticCurveTo(x, yy + 26, x + w / 2, yy); c.stroke(); }
  c.restore();
}
function graine(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s, s); trace(c, ell(0, 0, 70, 46, .2), '#d8b060', 7); c.strokeStyle = 'rgba(120,80,30,.5)'; c.lineWidth = 4; c.beginPath(); c.moveTo(-50, -6); c.quadraticCurveTo(0, -20, 50, 6); c.stroke(); c.restore(); }

// ===================================================================== OUVERTURE : le championnat
function secOuverture() {
  const S = TL.S.s0, C = Calques(), HX = 720, RX = 1320;
  const T = { champion: M('s0_00', 'championnat'), voici: M('s0_00', 'voici'), kilos: M('s0_00', '120'), soul: M('s0_00', 'soul'), deux: M('s0_00', 'deux'), impr: M('s0_00', 'impressionnant'),
    roger: M('s0_01', 'roger'), bousier: M('s0_01', 'bousier'), taille: M('s0_01', 'taille'), six: M('s0_01', 'six'), echauf: M('s0_01', 'echauffement'),
    parle: M('s0_02', 'parle'), costauds: M('s0_02', 'costauds'), previens: M('s0_02', 'previens'), gros: M('s0_02', 'gros'), gagner: M('s0_02', 'gagner'), bienvenue: M('s0_02', 'bienvenue'), episode: M('s0_02', 'episode') };
  const entre = F('s0_00') + .1, leve = D('s0_01') - .3;
  son('tension', 0, .3); ambiance('public', 0, S.fin, .2); son('foule', T.soul + .6, .35); son('klaxon', leve - .1, .55); son('ressort', leve, .3);
  C.eti(T.kilos, '120 KG DE MUSCLES', W * .32, 170, T.deux - .1, .04);
  C.cpt(T.deux - .1, 0, 2, '× SON POIDS', W * .28, 330, 120, 'impressionnant', D('s0_01') - .4);
  C.carton(T.roger, T.roger + 4.5, 'N°3', 'ROGER', 'bousier  ·  un centimètre  ·  pas d\'échauffement');
  C.mot(T.six, '6 AUTOBUS', 'à sa taille', JAUNE, F('s0_01') + .5);
  C.eti(T.gros, 'LES GROS BRAS VONT PERDRE', W * .5, 160, T.bienvenue - .2);
  return (c, t) => {
    const lHum = sstep(T.soul - .3, T.soul + .6, t) * (1 - sstep(leve, leve + .5, t)), choc = t > leve;
    const rx = cle(t, [[entre, 2200], [entre + 1.6, RX]]), rMarche = t > entre && t < entre + 1.6 ? t : 0, lRog = sstep(leve, leve + 1.2, t);
    const cam = t < entre ? { x: cle(t, [[0, -160], [entre, -120]]), y: cle(t, [[0, 60], [entre, 20]]), z: cle(t, [[0, 1.25], [entre, 1.15]]) } : t < T.parle ? { x: cle(t, [[entre, 0], [leve, 140]]), y: cle(t, [[entre, 0], [leve, 80]]), z: cle(t, [[entre, 1], [leve, 1.25]]) } : { x: 0, y: 0, z: cle(t, [[T.parle, 1.25], [T.parle + 2, 1]]) };
    sceneArene(c, t, cam, (c) => {
      // le culturiste
      const tr = choc ? Math.sin(t * 30) * 2 : Math.sin(t * 40) * 4 * lHum;
      bonhomme(c, HX + tr, ASOL - 40, 1.25, { slip: 1, brasG: lerp(.3, 2.9, lHum), brasD: lerp(-.3, -2.9, lHum), yeux: choc ? 'ronds' : lHum > .5 ? 'fermes' : 'ouverts', bouche: choc ? 'o' : 'sourire', sueur: lHum });
      const by = lerp(ASOL - 60, ASOL - 40 - 600 * 1.25, lHum) + (choc ? (t - leve) * 0 : 0);
      haltere(c, HX + tr, choc ? ASOL - 50 : by, .7, 'disques');
      // Roger
      if (t > entre) {
        if (lRog > 0) haltere(c, rx + 40, ASOL - 70 - lRog * 230, .62, 'bus');
        bousier(c, rx, ASOL - 40, .75, { marche: rMarche, ferme: clignement(t, 3), sourire: .8 + lRog * .5, regard: lRog > .5 ? [-.12, .25] : [.5, 0], pousse: lRog });
      }
      if (choc && t < T.parle) for (let i = 0; i < 1; i++) { const d = t - leve - 1; if (d > 0 && d < 4) { c.save(); c.fillStyle = '#222'; c.beginPath(); c.ellipse(lerp(200, 1700, d / 4), 330 + Math.sin(d * 9) * 20, 10, 7, 0, 0, 7); c.fill(); c.restore(); } }
    }, { applaudit: fen(t, T.soul + .5, leve, .3) + fen(t, T.bienvenue, S.fin, .3), projo: 1 });
    C.dessine(c, t);
    const kl = fen(t, T.bienvenue, S.fin - .1, .25);
    if (kl > 0) {
      const e = 1 + (1 - easeOut((t - T.bienvenue) / .5)) * .6;
      c.save(); c.fillStyle = `rgba(10,5,20,${kl * .45})`; c.fillRect(0, 0, W, H); c.restore();
      titre(c, 'SUPER-BÊTES', W / 2, H * .3, 170, { couleur: JAUNE, contour: BRUN, alpha: kl, echelle: e, espace: 6 });
      titre(c, 'ÉPISODE 3  ·  LES COSTAUDS', W / 2, H * .3 + 130, 58, { couleur: CREME, contour: BRUN, poids: 800, alpha: fen(t, T.episode, S.fin - .1, .3), espace: 5 });
    }
    noir(c, Math.max(1 - t / .6, sstep(S.fin - .5, S.fin, t)));
  };
}

// ===================================================================== N°6 GINETTE, la puce
function secGinette() {
  const S = TL.S.s6, C = Calques(), GX = 860, GY = PESOL + 10, GS = 1.35;
  const T = {
    num: M('s6_00', 'numero'), prenom: M('s6_00', 'ginette'), puce: M('s6_00', 'puce'), chat: M('s6_00', 'chat'), mm: M('s6_00', 'millimetres'), ailes: M('s6_00', 'ailes'), probleme: M('s6_00', 'probleme'),
    plate: M('s6_01', 'plate'), glisse: M('s6_01', 'glisse'), gratte: M('s6_01', 'gratte'), leche: M('s6_01', 'leche'), tortille: M('s6_01', 'tortille'), promene: M('s6_01', 'promene'), loyer: M('s6_01', 'loyer'),
    talent: M('s6_02', 'talent'), saut: M('s6_02', 'saut'), muscles: M('s6_02', 'muscles'), ressort: M('s6_02', 'ressort'), resiline: M('s6_02', 'resiline'), comprime: M('s6_02', 'comprime'), bloque: M('s6_02', 'bloque'), souris: M('s6_02', 'souris'),
    libere: M('s6_03', 'libere'), envole: M('s6_03', 'envole'), cent: M('s6_03', '100'), immeuble: M('s6_03', 'immeuble'), pain: M('s6_03', 'pain'),
    violent: M('s6_04', 'violent'), gravite: M('s6_04', 'gravite'), pilote: M('s6_04', 'pilote'), rien: M('s6_04', 'rien'), decoiffe: M('s6_04', 'decoiffe'),
    bond: M('s6_05', 'bond'), chat2: M('s6_05', 'chat'), chien: M('s6_05', 'chien'), canape: M('s6_05', 'canape', 2), toi: M('s6_05', 'toi'), demenage: M('s6_05', 'demenage'),
    forte: M('s6_06', 'forte'), truc: M('s6_06', 'truc'), ressort2: M('s6_06', 'ressort'),
  };
  C.num(T.num, 6);
  C.carton(T.prenom, T.prenom + 5, 'N°6', 'GINETTE', 'puce du chat  ·  partout  ·  saut en hauteur');
  C.cpt(T.mm - .2, 0, 3, ' MM', W * .74, 300, 140, 'taille adulte', T.ailes - .2);
  C.tam(T.ailes + .2, 'SANS AILES', W * .7, H * .3, T.probleme + 1, '#2a6ad0');
  C.eti(T.plate, 'PLATE COMME UNE FEUILLE', W * .5, 150, T.glisse + 1);
  C.lst(T.gratte - .2, [['IL SE GRATTE', T.gratte, false], ['IL SE LÈCHE', T.leche, false], ['IL SE TORTILLE', T.tortille, false]], W - 470, 170, 'LE CHAT', T.promene + .3);
  C.eti(T.loyer, 'LOYER : 0 €', W * .5, 160, F('s6_01') + .5);
  C.mot(T.resiline, 'LA RÉSILINE', 'un caoutchouc naturel', '#ff9ad0', T.comprime - .1);
  C.eti(T.souris, 'PIÈGE ARMÉ', W * .66, 170, F('s6_02') + .4);
  C.cpt(T.cent - .2, 0, 100, ' × SA TAILLE', W * .5, 300, 140, 'en un seul saut', T.immeuble - .3);
  C.cpt(T.gravite - .3, 0, 100, ' G', W * .72, 300, 160, 'au décollage (et plus)', T.pilote - .2);
  C.add((c, t) => { const k = fen(t, T.pilote - .1, T.rien - .1, .3); if (k <= 0) return; c.save(); c.globalAlpha = k; cadran(c, W - 320, 360, 150, .55, 'PILOTE : 9 G', t); c.restore(); });
  C.eti(T.decoiffe, 'DÉGÂTS : UNE MÈCHE', W * .5, 160, F('s6_04') + .5);
  C.lst(T.chat2 - .2, [['LE CHAT', T.chat2, false], ['LE CHIEN', T.chien, false], ['LE CANAPÉ', T.canape, false], ['TOI', T.toi, true]], W - 470, 150, 'ADRESSES DE GINETTE', T.demenage + .5);
  C.carte(F('s6_06') - 1.6, S.fin, 'GINETTE', 'N°6', 'SAUT EN HAUTEUR', (c) => puce(c, -10, 80, .45, { regard: [-.1, .2], sourire: .9 }), '× 100');
  ambiance('ronronne', S.debut, S.fin, .14); son('ressort', T.comprime - .1, .5); son('boing', T.libere, .6); son('whoosh', T.libere + .1, .5); son('boing', T.bond, .45); son('whoosh', T.gratte - .2, .4);
  const JEU = [
    ...actions('s6_00', [['numero', .8, 'take'], ['ginette', 1.6, 'fier', { e: 'eclair' }], ['ailes', 1.2, 'non'], ['probleme', 1.6, 'tremble', { e: 'sueur' }]]),
    ...actions('s6_01', [['promene', 1.6, 'danse'], ['dehors', 1.4, 'fier']]),
    ...actions('s6_02', [['talent', 1.4, 'fier', { e: 'eclair' }], ['muscles', 1, 'non']]),
    ...actions('s6_04', [['rien', 1.4, 'fier'], ['decoiffe', 1.4, 'clin']]),
    ...actions('s6_06', [['forte', 1.2, 'non'], ['ressort', 1.6, 'fier', { e: 'eclair' }]]),
  ];
  const ins = C.ins;
  ins(P('s6_03', 'immeuble'), '#8fd0ff', (c, d) => { sol(c, 940, '#7ac04a'); immeuble(c, W / 2 + 120, 940, 760, 300); const k = clamp(d / 1.4), x = lerp(500, 1450, k), y = 940 - Math.sin(k * Math.PI) * 900; c.save(); c.translate(x, y); c.rotate((k - .5) * .6); bonhomme(c, 0, 0, .5, { brasG: 2.4, brasD: -2.4, yeux: 'ronds', bouche: 'o' }); c.restore(); titre(c, '50 ÉTAGES', 320, 220, 90, { couleur: CREME, contour: BRUN }); titre(c, '… pour aller chercher le pain', 420, 320, 40, { couleur: '#fff', contour: BRUN, poids: 800 }); });
  ins(P('s6_04', 'pilote'), '#9ab0d0', (c, d) => { c.fillStyle = '#3a4a6a'; c.fillRect(0, 0, W, H); bonhomme(c, W / 2 - 300, 900, 1.2, { yeux: d > .8 ? 'fermes' : 'ronds', bouche: 'o', haut: '#6a7a4a', sueur: 1 }); cadran(c, W / 2 + 350, H / 2, 220, clamp(d / 1.2) * .6, '9 G', d); titre(c, 'BORD DU MALAISE', W / 2 + 350, 180, 70, { couleur: '#ffb070', contour: BRUN }); });
  const proche = V(GX + 150, GY - 160, 1.9), moyen = V(GX + 60, GY - 150, 1.35), large = V(GX, GY - 250, 1.05), haut = V(GX, GY - 650, 1.2);
  const cam0 = [[S.debut, 0, 0, 1.05], [T.prenom - .3, ...moyen], [T.puce, ...proche], [T.chat, ...large], [T.ailes, ...proche], [D('s6_01'), ...moyen], [T.gratte - .2, ...large], [T.promene, ...moyen],
    [D('s6_02'), ...moyen], [T.ressort, ...proche], [T.comprime, ...moyen], [T.libere - .1, ...large], [T.envole + .2, ...haut], [T.libere + 1.8, ...moyen], [D('s6_04'), ...moyen], [T.rien, ...proche], [D('s6_05'), ...large], [D('s6_06'), ...moyen], [T.ressort2, ...proche]];
  const cam = rythme(cam0, 's6', [() => moyen, () => proche, () => large]);
  return (c, t) => {
    const acc = sstep(T.comprime - .2, T.comprime + .6, t) * (1 - sstep(T.libere - .05, T.libere + .05, t));
    // vol : départ à « libère », hors champ vers le haut, retombe à « décoiffé »
    const v1 = t > T.libere && t < T.libere + 2.1 ? (t - T.libere) : -1, monte = v1 >= 0 ? Math.min(1, v1 / .35) : 0, redescend = sstep(T.libere + 1.3, T.libere + 2, t);
    const yVol = v1 >= 0 ? lerp(0, -1400, easeOut(monte)) * (1 - redescend) : 0;
    const bond2 = fen(t, T.bond - .1, T.bond + .9, .1) * Math.sin(clamp((t - T.bond + .1) / 1) * Math.PI) * 500;
    const enVol = Math.max(v1 >= 0 ? 1 - redescend : 0, bond2 > 10 ? 1 : 0);
    const griffe = fen(t, T.gratte - .3, T.leche, .2), gx = cle(t, [[T.gratte - .3, -400], [T.leche, 2300]]);
    scenePelage(c, t, plans(t, cam), (c) => {
      // trait de vitesse pendant le saut
      if (v1 >= 0 && monte < 1) { c.save(); c.strokeStyle = 'rgba(255,255,255,.7)'; c.lineWidth = 16; c.lineCap = 'round'; c.beginPath(); c.moveTo(GX, GY - 100); c.lineTo(GX, GY - 100 + yVol); c.stroke(); c.restore(); }
      jouer(c, 'puce', GX, GY + yVol - bond2, GS, t, JEU, { ferme: clignement(t, 6), sourire: .6 }, (o) => puce(c, GX, GY + yVol - bond2, GS, { ...o, accroupi: acc, vol: enVol, joues: fen(t, T.gravite - .4, T.rien, .3) }), 6);
      if (acc > .05) ressort(c, GX - 260, GY - 20, .9, acc);
    });
    if (griffe > 0) griffeChat(c, gx, -60, 2.2, .3);
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== N°5 FABRICE, la fourmi
function secFabrice() {
  const S = TL.S.s5, C = Calques(), FX = 980, FY = FSOL + 10, FS = 1.4;
  const T = {
    num: M('s5_00', 'numero'), prenom: M('s5_00', 'fabrice'), fourmi: M('s5_00', 'fourmi'), dome: M('s5_00', 'dome'), milliers: M('s5_00', 'milliers'), transport: M('s5_00', 'transport'), camion: M('s5_00', 'camion'),
    costaudes: M('s5_01', 'costaudes'), graines: M('s5_01', 'graines'), feuilles: M('s5_01', 'feuilles'), insectes: M('s5_01', 'insectes'), lourds: M('s5_01', 'lourds'), dix: M('s5_01', '10'),
    ingenieurs: M('s5_02', 'ingenieurs'), secret: M('s5_02', 'secret'), cruelle: M('s5_02', 'cruelle'), centri: M('s5_02', 'centrifugeuse'), cou: M('s5_02', 'cou'),
    tenu: M('s5_03', 'tenu'), encore: M('s5_03', 'encore'), lache: M('s5_03', 'lache'), trois: M('s5_03', '3'), force: M('s5_03', 'force'), attache: M('s5_03', 'attache'), tete: M('s5_03', 'tete'), corps: M('s5_03', 'corps'),
    solide: M('s5_04', 'solide'), grue: M('s5_04', 'grue'), camion2: M('s5_04', 'camion'), tester: M('s5_04', 'tester'), demande: M('s5_04', 'demande'),
    salle: M('s5_05', 'salle'), articulation: M('s5_05', 'articulation'), robots: M('s5_05', 'robots'), rentrer: M('s5_05', 'rentrer'), graine: M('s5_05', 'graine'),
  };
  C.num(T.num, 5);
  C.carton(T.prenom, T.prenom + 5, 'N°5', 'FABRICE', 'fourmi des bois  ·  Amérique du Nord  ·  résistance du cou');
  C.eti(T.milliers, 'DES MILLIERS DE COLLÈGUES', W * .5, 150, T.transport - .1);
  C.tam(T.camion, 'SANS CAMION', W * .7, H * .3, F('s5_00') + .6, '#2a6ad0');
  C.lst(T.graines - .2, [['GRAINES', T.graines, true], ['FEUILLES', T.feuilles, true], ['INSECTES', T.insectes, true]], W - 450, 170, 'IL TRANSPORTE', T.lourds + 1);
  C.eti(T.dix, 'TOI : 10 ANS DE DÉMÉNAGEMENTS', W * .5, 160, F('s5_01') + .5);
  C.eti(T.cruelle, 'EXPÉRIENCE (UN PEU) CRUELLE', W * .5, 150, T.centri - .2);
  C.cpt(T.trois - .2, 0, 5000, ' ×', W * .5, 300, 150, 'son poids, avant de lâcher', T.force - .2);
  C.eti(T.attache, 'SECRET DE FABRICATION', W * .66, 170, F('s5_03') + .4, .05);
  C.tam(T.tester + .2, 'NE PAS ESSAYER', W * .7, H * .3, T.demande + 1, ROUGE);
  C.mot(T.robots, 'DES ROBOTS PLUS FORTS', 'inspirés de son cou', '#8fd0ff', T.rentrer - .2);
  C.carte(F('s5_05') - 1.6, S.fin, 'FABRICE', 'N°5', 'RÉSISTANCE DU COU', (c) => fourmi(c, -40, 70, .45, { regard: [-.1, .2], sourire: .9 }), '× 5 000');
  ambiance('foret_jour', S.debut, S.fin, .13); son('centrifugeuse', P('s5_02', 'centrifugeuse')[0] + .2, .45); son('crunch', T.lache + .1, .4); son('pop', T.graine, .4);
  const JEU = [
    ...actions('s5_00', [['numero', .8, 'take'], ['fabrice', 1.6, 'fier', { e: 'eclair' }], ['transport', 1.4, 'fier'], ['camion', 1.2, 'non']]),
    ...actions('s5_01', [['costaudes', 1.4, 'fier'], ['10', 1.6, 'rire']]),
    ...actions('s5_02', [['cruelle', 1.4, 'tremble', { e: 'sueur' }], ['cou', 1.4, 'take', { e: '!' }]]),
    ...actions('s5_04', [['tester', 1.4, 'non'], ['demande', 1.8, 'boude']]),
    ...actions('s5_05', [['articulation', 1.6, 'fier', { e: 'eclair' }], ['robots', 1.4, 'take', { e: '?' }], ['rentrer', 1.6, 'triste', { e: 'larme' }]]),
  ];
  const ins = C.ins;
  ins(P('s5_02', 'centrifugeuse'), '#c8d8e8', (c, d) => { c.fillStyle = '#e8eef4'; c.fillRect(0, 0, W, H); centrifugeuse(c, W / 2 - 200, H / 2 + 40, 1.1, d * d * 6, d); cadran(c, W - 380, H / 2, 170, clamp(d / 3), '× POIDS', d); titre(c, 'CENTRIFUGEUSE', W / 2 - 200, 120, 70, { couleur: '#3a5a8a', contour: '#fff' }); });
  ins(P('s5_04', 'grue'), '#ffd080', (c, d) => { sol(c, 980, '#9a9a9a'); grue(c, 400, 980, 1); const k = clamp((d - .3) / .8), yb = 420 + k * 0; c.strokeStyle = BRUN; c.lineWidth = 6; c.beginPath(); c.moveTo(1000, 420); c.lineTo(1000, 440); c.stroke(); c.save(); c.translate(1000, 440); c.rotate(Math.PI); bonhomme(c, 0, -520, .9, { yeux: 'ronds', bouche: 'o', brasG: .8, brasD: -.8 }); c.restore(); c.strokeStyle = BRUN; c.lineWidth = 6; c.beginPath(); c.moveTo(1000, 900); c.lineTo(1000, 930); c.stroke(); camion(c, 1000, 930 + Math.sin(d * 3) * 6, .5 + k * .1); titre(c, 'SUSPENDU PAR LE COU', 1400, 220, 60, { couleur: CREME, contour: BRUN }); });
  const proche = V(FX + 220, FY - 180, 1.9), moyen = V(FX + 100, FY - 160, 1.35), large = V(FX - 200, FY - 300, 1.05), cou = V(FX + 180, FY - 180, 2.3);
  const cam0 = [[S.debut, 0, 0, 1.05], [T.prenom - .3, ...moyen], [T.fourmi, ...proche], [T.dome, ...large], [T.transport, ...moyen], [D('s5_01'), ...large], [T.graines, ...moyen], [T.dix, ...proche],
    [D('s5_02'), ...moyen], [T.cou, ...cou], [D('s5_03'), ...cou], [T.force, ...moyen], [T.attache, ...cou], [D('s5_04'), ...moyen], [T.tester, ...proche], [D('s5_05'), ...moyen], [T.robots, ...large], [T.rentrer, ...proche]];
  const cam = rythme(cam0, 's5', [() => moyen, () => proche, () => large]);
  return (c, t) => {
    const porte = t < T.dix + 1 || t > T.graine - .5 ? 1 : 0, tire = fen(t, T.tenu - .2, T.lache + .6, .3) * (.5 + .5 * Math.abs(Math.sin(t * 3)));
    const marche = (t > T.transport && t < T.dix) || t > T.rentrer + .3 ? t : 0, fx = FX + (t > T.rentrer + .3 ? -(t - T.rentrer - .3) * 260 : 0);
    sceneForet3(c, t, plans(t, cam), (c) => {
      jouer(c, 'fourmi', fx, FY, FS, t, JEU, { ferme: clignement(t, 5), sourire: .6 }, (o) => {
        fourmi(c, fx, FY, FS, { ...o, marche, porte, cou: tire });
        if (porte) graine(c, fx + (360 + tire * 50) * FS, FY - 150 * FS - porte * 40, 1.1);
      }, 5);
      if (tire > 0) { c.save(); c.strokeStyle = 'rgba(255,255,255,.8)'; c.lineWidth = 6; for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(fx + 170 * FS, FY - 128 * FS + sg * 40); c.lineTo(fx + 170 * FS + sg * 0 + 60, FY - 128 * FS + sg * 60); c.stroke(); } c.restore(); }
    });
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== N°4 BRUNO, le crocodile marin
function secBruno() {
  const S = TL.S.s4, C = Calques(), BX = 700, BS = 1.15;
  const T = {
    num: M('s4_00', 'numero'), prenom: M('s4_00', 'bruno'), croco: M('s4_00', 'crocodile'), reptile: M('s4_00', 'reptile'), cinq: M('s4_00', 'cinq'), tonne: M('s4_00', 'tonne'), petit: M('s4_00', 'petit'), point: M('s4_00', 'point'),
    fleuves: M('s4_01', 'fleuves'), mer: M('s4_01', 'mer'), traverser: M('s4_01', 'traverser'), vacances: M('s4_01', 'vacances'), plage: M('s4_01', 'plage'), peur: M('s4_01', 'peur'),
    an: M('s4_02', '2012'), capteur: M('s4_02', 'capteur'), seize: M('s4_02', '16'), puissante: M('s4_02', 'puissante'),
    comparer: M('s4_03', 'comparer'), voiture: M('s4_03', 'voiture'), machoire: M('s4_03', 'machoire'), tartine: M('s4_03', 'tartine'), genant: M('s4_03', 'genant'),
    secret: M('s4_04', 'secret'), honteux: M('s4_04', 'honteux'), ferment: M('s4_04', 'ferment'), enormes: M('s4_04', 'enormes'), ouvrent: M('s4_04', 'ouvrent'), petits: M('s4_04', 'petits'), adhesif: M('s4_04', 'adhesif'), scotch: M('s4_04', 'scotch'),
    quatrieme: M('s4_05', 'quatrieme'), enorme: M('s4_05', 'enorme'), ecrase: M('s4_05', 'ecrase'), forts: M('s4_05', 'forts'),
  };
  C.num(T.num, 4);
  C.carton(T.prenom, T.prenom + 5, 'N°4', 'BRUNO', 'crocodile marin  ·  Australie et Asie  ·  morsure');
  C.mot(T.reptile, 'LE PLUS GRAND REPTILE', 'vivant', '#a8ff6a', T.cinq - .2);
  C.lst(T.cinq - .2, [['+ DE 5 MÈTRES', T.cinq, true], ['+ D\'UNE TONNE', T.tonne, true]], W - 470, 170, 'FICHE TECHNIQUE', T.point - .2);
  C.tam(T.point, 'COSTAUD. POINT.', W * .68, H * .3, F('s4_00') + .7);
  C.lst(T.fleuves - .2, [['FLEUVES', T.fleuves, true], ['MANGROVES', M('s4_01', 'mangroves'), true], ['MER', T.mer, true]], W - 450, 170, 'IL NAGE DANS', T.traverser + 1);
  C.eti(T.peur, 'LES TOURISTES ONT PEUR', W * .5, 160, F('s4_01') + .5);
  C.cpt(T.seize - .2, 0, 16414, ' N', W * .5, 300, 150, 'record mesuré en 2012', T.puissante + 1.5);
  C.eti(T.tartine, 'TOI : NIVEAU TARTINE', W * .5, 150, T.genant + .6);
  C.add((c, t) => { const k = fen(t, T.ferment - .2, T.adhesif - .3, .3); if (k <= 0) return; c.save(); c.globalAlpha = k; cadran(c, W - 300, 300, 120, t < T.ouvrent ? 1.05 : .08, t < T.ouvrent ? 'FERMER' : 'OUVRIR', t); c.restore(); });
  C.tam(T.scotch + .2, 'VAINCU PAR DU SCOTCH', W * .62, H * .3, F('s4_04') + .6, '#8a8a8a');
  C.eti(T.ecrase, 'LA SUITE : PLUS PETIT, PLUS FORT', W * .5, 150, F('s4_05') + .5);
  C.carte(F('s4_05') - 1.6, S.fin, 'BRUNO', 'N°4', 'MORSURE', (c) => crocodile(c, -150, 60, .32, { regard: [-.1, .2], sourire: .9 }), '16 414 N');
  ambiance('mangrove', S.debut, S.fin, .14); son('plouf', T.prenom - .2, .45); son('machoire', P('s4_02', 'capteur')[0] + 1.4, .6); son('machoire', T.voiture + .5, .5); son('whoosh', T.adhesif - .2, .4); son('plouf', T.quatrieme, .3);
  const JEU = [
    ...actions('s4_00', [['bruno', 1.6, 'fier', { e: 'eclair' }], ['tonne', 1.4, 'gonfle'], ['point', 1.4, 'fier']]),
    ...actions('s4_01', [['vacances', 1.6, 'danse'], ['peur', 1.4, 'rire']]),
    ...actions('s4_03', [['tartine', 1.6, 'rire']]),
    ...actions('s4_04', [['honteux', 1.6, 'retrecit'], ['scotch', 2, 'boude']]),
    ...actions('s4_05', [['fort', 1.4, 'fier'], ['ecrase', 1.6, 'take', { e: '?' }]]),
  ];
  const ins = C.ins;
  ins(P('s4_02', 'capteur'), '#e8e0c0', (c, d) => { sol(c, 900, '#8aa070'); crocodile(c, 780, 900, 1, { gueule: d < 1.3 ? .7 : 0, regard: [.5, 0], sourire: .4 }); c.strokeStyle = '#7a5a3a'; c.lineWidth = 16; c.beginPath(); c.moveTo(1900, 640); c.lineTo(1400, 760); c.stroke(); plein(c, '#d0d8e8'); c.beginPath(); c.roundRect(1330, 740, 110, 60, 10); remplir(c); cadran(c, 1500, 300, 160, d < 1.3 ? .2 : 1.05, 'FORCE', d); if (d > 1.3 && d < 1.6) { SECOUSSES; } titre(c, 'LE CAPTEUR', 520, 200, 64, { couleur: BRUN, contour: '#fff' }); });
  ins(P('s4_03', 'voiture'), '#ffd080', (c, d) => { sol(c, 920, '#8aa070'); crocodile(c, 760, 920, 1, { gueule: .25, regard: [-.1, .25], sourire: .6 }); voiture(c, 1080, 760 - (1 - easeOut(clamp(d / .6))) * 500, .7, d, false); titre(c, '≈ 1,7 TONNE', 1500, 260, 90, { couleur: CREME, contour: BRUN }); titre(c, 'dans une seule mâchoire', 1500, 360, 42, { couleur: '#fff', contour: BRUN, poids: 800 }); });
  const surf = EAU + 200, proche = V(BX + 450 * BS, EAU - 120, 1.9), moyen = V(BX + 250 * BS, EAU - 100, 1.3), large = V(BX + 200, EAU - 200, 1.05);
  const cam0 = [[S.debut, 0, 0, 1.05], [T.prenom - .3, ...moyen], [T.croco, ...proche], [T.reptile, ...large], [T.point, ...proche], [D('s4_01'), ...large], [T.vacances, ...moyen],
    [D('s4_02'), ...moyen], [D('s4_03'), ...moyen], [T.tartine, ...proche], [D('s4_04'), ...moyen], [T.ferment, ...proche], [T.adhesif, ...moyen], [D('s4_05'), ...large], [T.ecrase, ...moyen]];
  const cam = rythme(cam0, 's4', [() => moyen, () => proche, () => large]);
  return (c, t) => {
    const sort = sstep(T.prenom - .4, T.prenom + .4, t), y = lerp(surf + 40, EAU + 60, sort);
    const sourit = fen(t, D('s4_01') - .2, T.vacances, .3), gueule = Math.max(fen(t, T.ferment - .3, T.ferment + .7, .2) * .8, fen(t, T.ouvrent - .1, T.petits + .3, .2) * .15 * (1 + Math.sin(t * 20)));
    const scotchK = sstep(T.adhesif, T.adhesif + .4, t), rx = cle(t, [[T.adhesif - .6, -300], [T.adhesif, BX + 560 * BS]]);
    const bx = BX + (t > T.vacances && t < T.peur + 1 ? Math.sin(t * 2) * 30 : 0);
    sceneMangrove(c, t, plans(t, cam), (c) => {
      jouer(c, 'croco', bx, y, BS, t, JEU, { ferme: clignement(t, 4), sourire: .5 + sourit * .8 }, (o) => crocodile(c, bx, y, BS, { ...o, gueule, scotch: scotchK }), 4);
      if (t > T.adhesif - .6 && t < T.adhesif + .1) rouleauScotch(c, rx, y - 140 * BS, .8, t * 10);
      if (sourit > 0) for (let i = 0; i < 5; i++) etoile(c, bx + (340 + i * 60) * BS, y - (90 + (i % 2) * 20) * BS, 16 * sourit * (1 + Math.sin(t * 8 + i) * .4), '#fffbe0');
      if (t > T.vacances && t < T.peur + 1.5) { c.save(); c.globalAlpha = fen(t, T.vacances, T.peur + 1.5, .3); c.translate(bx + 100 * BS, y - 200 * BS); c.rotate(-.2); c.fillStyle = '#ff6a8a'; c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.ellipse(0, 0, 70, 22, 0, 0, 7); c.fill(); c.stroke(); c.fillStyle = '#1a1a1a'; for (const dx of [-30, 30]) { c.beginPath(); c.ellipse(dx + 280, 10, 34, 22, 0, 0, 7); c.fill(); } c.restore(); }
    });
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== N°3 ROGER, le bousier
function secRoger() {
  const S = TL.S.s3, C = Calques(), RX = 1180, RY = BSOL + 20, RS = 1.5, BOX = 620;
  const T = {
    num: M('s3_00', 'numero'), vu: M('s3_00', 'vu'), prenom: M('s3_00', 'roger'), bousier: M('s3_00', 'bousier'), cm: M('s3_00', 'centimetre'), cornes: M('s3_00', 'cornes'), bouses: M('s3_00', 'bouses'), volont: M('s3_00', 'volontairement'),
    boules: M('s3_01', 'boules'), tunnels: M('s3_01', 'tunnels'), oeufs: M('s3_01', 'oeufs'), bebes: M('s3_01', 'bebes'), frigo: M('s3_01', 'frigo'), menu: M('s3_01', 'menu'),
    defend: M('s3_02', 'defend'), rival: M('s3_02', 'rival'), pousse: M('s3_02', 'pousse'), terre: M('s3_02', 'terre'), ejecter: M('s3_02', 'ejecter'),
    fil: M('s3_03', 'fil'), poids: M('s3_03', 'poids'), lache: M('s3_03', 'lache'), record: M('s3_03', 'record'), insecte: M('s3_03', 'insecte'), autobus: M('s3_03', 'autobus'),
    regime: M('s3_04', 'regime'), faibles: M('s3_04', 'faibles'), mange: M('s3_04', 'mange'), legumes: M('s3_04', 'legumes'),
    champion: M('s3_05', 'champion'), famille: M('s3_05', 'famille'), troisieme: M('s3_05', 'troisieme'), petit: M('s3_05', 'petit'),
  };
  C.num(T.num, 3);
  C.carton(T.prenom, T.prenom + 5, 'N°3', 'ROGER', 'bousier taureau  ·  Europe  ·  traction');
  C.lst(T.cm - .2, [['1 CENTIMÈTRE', T.cm, true], ['2 CORNES', T.cornes, true], ['ADRESSE : UNE BOUSE', T.bouses, true]], W - 520, 170, 'SIGNALEMENT', T.volont + .4);
  C.tam(T.volont + .1, 'VOLONTAIREMENT', W * .7, H * .3, F('s3_00') + .6, '#7a5228');
  C.eti(T.frigo, 'FRIGO INTÉGRÉ', W * .5, 150, T.menu - .1);
  C.eti(T.menu, 'MENU : BOUSE', W * .5, 150, F('s3_01') + .5);
  C.cpt(T.record - .1, 0, 1141, ' ×', W * .5, 300, 150, 'son poids : record des insectes', T.autobus - .1);
  C.mot(T.autobus, '6 AUTOBUS PLEINS', 'à notre échelle', JAUNE, F('s3_03') + .5);
  C.tam(T.faibles + .1, 'TOUT FAIBLE', W * .7, H * .3, T.mange - .2, '#2a6ad0');
  C.eti(T.legumes, 'LES LÉGUMES : NON MERCI', W * .5, 160, F('s3_04') + .5);
  C.eti(T.petit, 'QUELQU\'UN DE PLUS PETIT…', W * .5, 160, F('s3_05') + .6);
  C.carte(F('s3_05') - 1.6, S.fin, 'ROGER', 'N°3', 'TRACTION', (c) => bousier(c, -40, 70, .5, { regard: [-.1, .2], sourire: .9 }), '× 1 141');
  ambiance('prairie', S.debut, S.fin, .14); son('poing', T.pousse, .35); son('whoosh', T.ejecter, .4); son('fanfare', T.record + 1.4, .35); son('ralenti', T.faibles, .4);
  const JEU = [
    ...actions('s3_00', [['vu', 1.2, 'clin'], ['roger', 1.6, 'fier', { e: 'eclair' }], ['volontairement', 1.8, 'fier', { e: 'coeurs' }]]),
    ...actions('s3_01', [['boules', 1.2, 'non'], ['frigo', 1.6, 'danse']]),
    ...actions('s3_03', [['record', 1.6, 'fier', { e: 'eclair' }]]),
    ...actions('s3_04', [['regime', 2.4, 'retrecit'], ['mange', 1.6, 'danse', { e: 'coeurs' }], ['legumes', 1.4, 'non']]),
    ...actions('s3_05', [['champion', 1.6, 'fier', { e: 'eclair' }], ['troisieme', 1.6, 'triste'], ['petit', 1.6, 'take', { e: '?' }]]),
  ];
  const ins = C.ins;
  ins(P('s3_01', 'tunnels'), '#8a6a4a', (c, d) => { c.fillStyle = '#7ac0f0'; c.fillRect(0, 0, W, 360); bouse(c, W / 2, 380, 1.3, d); c.fillStyle = '#6a4a2a'; c.fillRect(0, 370, W, H); c.strokeStyle = '#3a2410'; c.lineWidth = 70; c.lineCap = 'round'; c.beginPath(); c.moveTo(W / 2, 380); c.lineTo(W / 2 - 40, 620); c.lineTo(W / 2 - 300, 760); c.moveTo(W / 2 - 40, 620); c.lineTo(W / 2 + 280, 820); c.stroke(); c.fillStyle = '#f4e8c8'; for (let i = 0; i < 3; i++) rond(c, W / 2 - 330 + i * 30, 770, 14, '#f4e8c8'); bousier(c, W / 2 + 260, 830, .45, { sourire: 1 }); c.fillStyle = '#d0a8c8'; c.fillRect(W / 2 + 200, 780, 20, 20); titre(c, 'SOUS LA BOUSE', W / 2, 960, 60, { couleur: CREME, contour: BRUN }); });
  ins(P('s3_02', 'rival'), '#c86a4a', (c, d) => { c.fillStyle = '#5a3a20'; c.fillRect(0, 0, W, H); c.fillStyle = '#3a2410'; c.beginPath(); c.roundRect(200, 420, W - 400, 360, 180); c.fill(); const push = Math.sin(d * 3) * 40, ej = clamp((d - 1.6) / .6); bousier(c, W / 2 - 300 + push, 760, .9, { pousse: 1, sourire: -.4, marche: d }); c.save(); c.translate(W / 2 + 330 + push + ej * 900, 760 - ej * 300); c.rotate(ej * 4); c.scale(-1, 1); bousier(c, 0, 0, .9, { pousse: 1, sourire: -.6, marche: d }); c.restore(); titre(c, 'CORNE CONTRE CORNE', W / 2, 200, 80, { couleur: JAUNE, contour: BRUN }); });
  ins(P('s3_03', 'fil'), '#e0e8f0', (c, d) => { c.fillStyle = '#f4f0ea'; c.fillRect(0, 0, W, H); sol(c, 800, '#d8d0c0'); bousier(c, 600, 800, 1.2, { pousse: .5, sourire: -.2, ferme: .4 }); c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.moveTo(420, 650); c.lineTo(260, 560); c.lineTo(260, 380); c.stroke(); const n = Math.min(8, Math.floor(d * 3)); for (let i = 0; i < n; i++) { plein(c, '#5a6a7a'); c.beginPath(); c.roundRect(200, 380 - i * 50, 120, 44, 8); remplir(c); } titre(c, '+ DU POIDS…', 1300, 300, 80, { couleur: BRUN, contour: '#fff' }); titre(c, 'JUSQU\'À CE QU\'IL LÂCHE', 1300, 400, 46, { couleur: ROUGE, contour: '#fff', poids: 800 }); });
  const proche = V(RX + 260, RY - 170, 1.9), moyen = V(RX + 100, RY - 160, 1.35), large = V(RX - 200, RY - 260, 1.05);
  const cam0 = [[S.debut, 0, 0, 1.05], [T.prenom - .3, ...moyen], [T.bousier, ...proche], [T.bouses, ...large], [T.volont, ...proche], [D('s3_01'), ...moyen], [T.frigo, ...large], [D('s3_02'), ...moyen],
    [D('s3_03'), ...moyen], [T.record, ...proche], [T.autobus, ...large], [D('s3_04'), ...moyen], [T.faibles, ...proche], [T.mange, ...large], [D('s3_05'), ...moyen], [T.petit, ...proche]];
  const cam = rythme(cam0, 's3', [() => moyen, () => proche, () => large]);
  return (c, t) => {
    const muscles = 1 - fen(t, T.regime, T.mange - .1, .5), mange = fen(t, T.mange, T.legumes, .3);
    scenePre(c, t, plans(t, cam), (c) => {
      bouse(c, BOX, BSOL + 30, 1.3, t);
      for (let i = 0; i < 5; i++) { const ph = t * 2 + i * 1.6; c.fillStyle = '#222'; c.beginPath(); c.ellipse(BOX + Math.cos(ph) * 200, BSOL - 250 + Math.sin(ph * 1.3) * 60, 9, 6, 0, 0, 7); c.fill(); }
      jouer(c, 'bousier', RX, RY, RS, t, JEU, { ferme: clignement(t, 3), sourire: .6 }, (o) => bousier(c, RX, RY, RS, { ...o, muscles, regard: mange > 0 ? [-.6, .2] : o.regard }), 3);
      if (t > T.regime && t < T.mange) { c.save(); c.globalAlpha = fen(t, T.regime, T.mange, .3); plein(c, '#8ad04a'); c.beginPath(); c.ellipse(RX + 420, RY - 40, 80, 40, -.3, 0, 7); remplir(c); c.restore(); }
    });
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== N°2 MIMI, l'acarien
function secMimi() {
  const S = TL.S.s2, C = Calques(), MX = 960, MY = MOSOL + 10, MS = 1.4;
  const T = {
    num: M('s2_00', 'numero'), prenom: M('s2_00', 'mimi'), voyez: M('s2_00', 'voyez'), non: M('s2_00', 'non'), acarien: M('s2_00', 'acarien'), mm: M('s2_00', 'millimetre'), point: M('s2_00', 'point'), la: M('s2_00', 'la', 2),
    terre: M('s2_01', 'terre'), champignons: M('s2_01', 'champignons'), algues: M('s2_01', 'algues'), pique: M('s2_01', 'pique'), mord: M('s2_01', 'mord'), gene: M('s2_01', 'gene'), monstre: M('s2_01', 'monstre'),
    an: M('s2_02', '2007'), griffes: M('s2_02', 'griffes'), capteur: M('s2_02', 'capteur'), resiste: M('s2_02', 'resiste'), cinq: M('s2_02', 'cinq'),
    contre: M('s2_03', 'contre'), roger: M('s2_03', 'roger', 2), poussiere: M('s2_03', 'poussiere'), insecte: M('s2_03', 'insecte', 2), huit: M('s2_03', 'huit'), araignees: M('s2_03', 'araignees'),
    goutte: M('s2_04', 'goutte'), piscine: M('s2_04', 'piscine'), vent: M('s2_04', 'vent'), tornade: M('s2_04', 'tornade'), accroche: M('s2_04', 'accroche'), assurance: M('s2_04', 'assurance'),
    celebre: M('s2_05', 'celebre'), film: M('s2_05', 'film'), forts: M('s2_05', 'forts'), respecte: M('s2_05', 'respecte'),
  };
  C.num(T.num, 2);
  C.carton(T.acarien - .2, T.acarien + 4.5, 'N°2', 'MIMI', 'acarien des mousses  ·  tropiques  ·  force pure');
  C.eti(T.voyez, 'MIMI ?', W * .5, 160, T.acarien - .3);
  C.lst(T.champignons - .2, [['CHAMPIGNONS', T.champignons, true], ['ALGUES', T.algues, true]], W - 450, 170, 'AU MENU', T.pique - .1);
  C.lst(T.pique - .2, [['PIQUE', T.pique, false], ['MORD', T.mord, false], ['GÊNE', T.gene, false]], W - 450, 170, 'ELLE NE…', T.monstre - .2);
  C.tam(T.monstre + .1, 'MONSTRE', W * .68, H * .3, F('s2_01') + .6, ROUGE, -.1, 110);
  C.cpt(T.resiste - .2, 0, 1180, ' ×', W * .5, 300, 150, 'son poids, accrochée par les griffes', T.cinq - .2);
  C.eti(T.cinq, '5 FOIS PLUS QUE PRÉVU', W * .5, 160, F('s2_02') + .5);
  C.eti(T.huit, '8 PATTES : COUSINE DES ARAIGNÉES', W * .5, 150, F('s2_03') + .5);
  C.eti(T.piscine, 'UNE GOUTTE = UNE PISCINE', W * .5, 150, T.vent - .1);
  C.eti(T.tornade, 'UN COUP DE VENT = UNE TORNADE', W * .5, 150, T.accroche);
  C.mot(T.assurance, 'ASSURANCE HABITATION', 'ses griffes', '#8fd0ff', F('s2_04') + .4);
  C.tam(T.respecte + .1, 'RESPECTE LA MOUSSE', W * .62, H * .3, F('s2_05') + .6, '#3a8a3a');
  C.carte(F('s2_05') - 1.6, S.fin, 'MIMI', 'N°2', 'FORCE PURE', (c) => acarien(c, -20, 70, .55, { regard: [-.1, .2], sourire: .9 }), '× 1 180');
  ambiance('mousse', S.debut, S.fin, .14); son('vent', T.vent - .1, .5); son('fanfare', T.poussiere, .3); son('pop', T.point + .3, .5);
  const JEU = [
    ...actions('s2_00', [['acarien', 1.6, 'fier', { e: 'eclair' }], ['point', 1.4, 'emote', { e: 'coeurs' }]]),
    ...actions('s2_01', [['pique', 1, 'non'], ['gene', 1.2, 'oui'], ['monstre', 1.6, 'gonfle', { e: 'eclair' }]]),
    ...actions('s2_02', [['resiste', 1.6, 'fier', { e: 'eclair' }]]),
    ...actions('s2_03', [['poussiere', 1.6, 'danse'], ['huit', 1.4, 'clin']]),
    ...actions('s2_05', [['celebre', 1.4, 'triste'], ['forts', 1.6, 'fier', { e: 'eclair' }]]),
  ];
  const ins = C.ins;
  ins(P('s2_03', 'contre'), '#ffd23f', (c, d) => { sol(c, 900, '#c8b890'); bousier(c, 560, 900, 1.3, { sourire: d > 1.6 ? -1 : .6, regard: [.6, 0], ferme: d > 1.6 ? .4 : 0 }); acarien(c, 1380, 900, .9, { sourire: 1, regard: [-.12, .25], couronne: clamp((d - 1.6) / .5) }); titre(c, '1 141', 560, 300, 130, { couleur: '#cfd6e0', contour: BRUN }); titre(c, '1 180', 1380, 300, 150 + Math.sin(clamp(d / .5) * Math.PI) * 20, { couleur: JAUNE, contour: BRUN }); titre(c, 'CONTRE', W / 2, 300, 60, { couleur: '#fff', contour: BRUN }); });
  const proche = V(MX + 120, MY - 150, 1.9), moyen = V(MX + 40, MY - 140, 1.35), large = V(MX, MY - 300, 1.05);
  const cam0 = [[S.debut, 0, 0, 1.05], [T.acarien - .2, ...moyen], [T.point + .6, ...proche], [D('s2_01'), ...large], [T.champignons, ...moyen], [T.monstre, ...proche], [D('s2_02'), ...moyen], [T.resiste, ...proche],
    [D('s2_04'), ...large], [T.vent, ...moyen], [T.accroche, ...proche], [D('s2_05'), ...moyen], [T.respecte, ...large]];
  const cam = rythme(cam0, 's2', [() => moyen, () => proche, () => large]);
  return (c, t) => {
    // invisible jusqu'à « acarien » : un tout petit point au centre ; à « point » un gros point devient Mimi
    const apparait = sstep(T.acarien - .5, T.acarien + .3, t), vent = fen(t, T.vent - .1, T.accroche + 1.5, .3), agrippe = fen(t, T.vent - .2, T.assurance + 1, .3);
    sceneMousse3(c, t, plans(t, cam), (c) => {
      const s = lerp(.12, MS, apparait);
      if (apparait < .99) rond(c, MX, MY - 20, 7, '#5a2a14');
      if (apparait > 0) { c.save(); c.globalAlpha = apparait; jouer(c, 'acarien', MX + vent * Math.sin(t * 30) * 4, MY, s, t, JEU, { ferme: clignement(t, 2), sourire: .7 }, (o) => acarien(c, MX + vent * Math.sin(t * 30) * 4, MY, s, { ...o, agrippe, couronne: fen(t, T.poussiere, F('s2_03') + 1, .3) }), 2); c.restore(); }
      if (vent > 0) for (let i = 0; i < 8; i++) { const q = ((t * 1.6 + i / 8) % 1); feuille(c, lerp(-100, W + 100, q), 200 + i * 80 + Math.sin(t * 5 + i) * 40, .6, t * 8 + i, '#6ab840'); }
    }, { vent });
    // le point de la phrase
    const kp = fen(t, T.point - .1, T.point + 1.6, .2);
    if (kp > 0) { const g = easeOut(clamp((t - T.point) / .5)); c.save(); c.globalAlpha = kp; titre(c, 'C\'EST LA TAILLE DE CE POINT', W / 2 - 60, H * .3, 62, { couleur: CREME, contour: BRUN }); rond(c, W / 2 + 470, H * .3 + 20, 10 + g * 30, BRUN); c.restore(); }
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== N°1 ROCKY, la crevette-mante
function secRocky() {
  const S = TL.S.s1, C = Calques(), RX = 820, RY = SSOL + 30, RS = 1.45;
  const T = {
    num: M('s1_00', 'numero'), champion: M('s1_00', 'champion'), prenom: M('s1_00', 'rocky'), crevette: M('s1_00', 'crevette'), quinzaine: M('s1_00', 'quinzaine'), couleurs: M('s1_00', 'couleurs'), feutres: M('s1_00', 'feutres'),
    ni: M('s1_01', 'ni'), cousin: M('s1_01', 'cousin'), arnaque: M('s1_01', 'arnaque'), tete: M('s1_01', 'tete'), massues: M('s1_01', 'massues'), boxer: M('s1_01', 'boxer'),
    crabes: M('s1_02', 'crabes'), armure: M('s1_02', 'armure'), frappe: M('s1_02', 'frappe'), km: M('s1_02', '80'), eau: M('s1_02', 'eau'), gravite: M('s1_02', 'gravite'), rapides: M('s1_02', 'rapides'),
    fou: M('s1_03', 'fou'), rapide: M('s1_03', 'rapide'), bulle: M('s1_03', 'bulle'), explose: M('s1_03', 'explose'), onde: M('s1_03', 'onde'), deux: M('s1_03', 'deux'), seul: M('s1_03', 'seul'),
    aquarium: M('s1_04', 'aquarium'), vitre: M('s1_04', 'vitre'), verre: M('s1_04', 'verre'), crevette2: M('s1_04', 'crevette', 2),
    yeux: M('s1_05', 'yeux'), cote: M('s1_05', 'cote'), lumiere: M('s1_05', 'lumiere'), poing: M('s1_05', 'poing'), ring: M('s1_05', 'ring'), injuste: M('s1_05', 'injuste'),
    grande: M('s1_06', 'grande'), lourde: M('s1_06', 'lourde'), vitesse: M('s1_06', 'vitesse'), championne: M('s1_06', 'championne'), main: M('s1_06', 'main'),
  };
  C.num(T.num, 1);
  C.carton(T.prenom, T.prenom + 5, 'N°1', 'ROCKY', 'crevette-mante paon  ·  océans Indien et Pacifique  ·  coup de poing');
  C.eti(T.champion, 'CHAMPION TOUTES CATÉGORIES', W * .5, 150, T.prenom - .1);
  C.cpt(T.quinzaine - .2, 0, 15, ' CM', W * .74, 300, 140, 'poids plume', T.couleurs - .1);
  C.lst(T.ni - .2, [['UNE CREVETTE', T.ni, false], ['UNE MANTE', M('s1_01', 'mante'), false], ['COUSIN DES CRABES', T.cousin, true]], W - 500, 170, 'ROCKY, C\'EST…', T.arnaque + .4);
  C.tam(T.arnaque + .1, 'NOM : ARNAQUE', W * .7, H * .3, T.tete - .1, '#8a3ab8');
  C.mot(T.massues, 'DEUX MASSUES', 'repliées sous la tête', '#ff8a6a', T.boxer + .8);
  C.cpt(T.km - .2, 0, 80, ' KM/H', W * .5, 300, 150, 'sous l\'eau', T.gravite - .3);
  C.mot(T.gravite, '+ DE 10 000 G', 'à l\'accélération', JAUNE, T.rapides + .4);
  C.eti(T.bulle, 'UNE BULLE DE VIDE', W * .5, 150, T.explose + .3);
  C.tam(T.deux + .1, '2 COUPS EN 1', W * .68, H * .3, F('s1_03') + .6, ROUGE, -.1, 100);
  C.eti(T.verre, 'VERRE TRÈS ÉPAIS', W * .5, 150, T.crevette2 - .1);
  C.eti(T.lumiere, 'ELLE VOIT CE QU\'ON NE VOIT PAS', W * .5, 150, T.poing - .1);
  C.tam(T.injuste, 'INJUSTE', W * .7, H * .3, F('s1_05') + .6, '#2a6ad0');
  C.mot(T.vitesse, 'LA VITESSE', 'la vraie formule de la force', JAUNE, T.championne - .1);
  C.add((c, t) => confettis(c, t, T.championne + .1, S.fin));
  C.carte(F('s1_06') - 1.4, S.fin, 'ROCKY', 'N°1', 'COUP DE POING', (c) => crevetteMante(c, -60, 80, .42, { regard: [-.1, .2], sourire: .9, gants: 1, t: 1 }), 'CHAMPIONNE');
  ambiance('sousmarin', S.debut, S.fin, .14); son('cloche', T.prenom - .3, .5); son('fanfare', T.prenom + .2, .3); son('poing', T.frappe + .15, .7); son('crunch', T.frappe + .25, .5); son('poing', T.deux + .1, .5); son('verre', T.vitre + .2, .6); son('foule', T.championne, .5); son('cloche', T.main + .5, .4);
  SECOUSSES.push(T.frappe + .15, T.explose + .1);
  const JEU = [
    ...actions('s1_00', [['champion', 1, 'take'], ['rocky', 1.8, 'fier', { e: 'eclair' }], ['couleurs', 1.6, 'danse']]),
    ...actions('s1_01', [['arnaque', 1.4, 'clin'], ['boxer', 1.8, 'fier', { e: 'eclair' }]]),
    ...actions('s1_04', [['crevette', 1.6, 'boude', {}, 2]]),
    ...actions('s1_05', [['yeux', 1.6, 'fier'], ['injuste', 1.6, 'rire']]),
    ...actions('s1_06', [['grande', 1, 'non'], ['championne', 2.2, 'danse'], ['main', 1.6, 'fier']]),
  ];
  const ins = C.ins;
  ins(P('s1_03', 'bulle'), '#1e5a7a', (c, d) => { c.fillStyle = '#1e5a7a'; c.fillRect(0, 0, W, H); crevetteMante(c, 520, 760, 1.6, { frappe: 1, t: d, regard: [.6, 0], sourire: .8 }); const k = clamp((d - .3) / 1.6); bulleCavitation(c, 1300, 640, k); crabe(c, 1520, 820, .8, { casse: d > 1.6 ? 1 : 0 }); titre(c, 'AU RALENTI', W / 2, 140, 70, { couleur: '#9fe0ff', contour: '#0e2a3a' }); });
  ins(P('s1_04', 'aquarium'), '#9ad0f0', (c, d) => { c.fillStyle = '#f0e6d6'; c.fillRect(0, 0, W, H); aquarium(c, 780, 900, 900, 600, d > 1 ? 1 : 0, d); c.save(); c.beginPath(); c.rect(330, 300, 900, 600); c.clip(); crevetteMante(c, 760, 830, .9, { frappe: d > .9 && d < 1.3 ? 1 : 0, t: d, regard: [.6, 0] }); c.restore(); bonhomme(c, 1520, 980, 1.1, { haut: '#8ab0e0', bas: '#8ab0e0', yeux: d > 1 ? 'ronds' : 'ouverts', bouche: d > 1 ? 'o' : 'sourire', brasG: d > 1 ? 2.6 : .3, brasD: d > 1 ? -2.6 : -.3 }); titre(c, 'L\'AQUARIOPHILE', 1520, 360, 50, { couleur: BRUN, contour: '#fff' }); });
  const proche = V(RX + 330, RY - 220, 1.9), moyen = V(RX + 150, RY - 180, 1.35), large = V(RX + 200, RY - 300, 1.05), yeux = V(RX + 390, RY - 320, 2.4);
  const cam0 = [[S.debut, 0, 0, 1.05], [T.prenom - .3, ...moyen], [T.crevette, ...proche], [T.couleurs, ...large], [D('s1_01'), ...moyen], [T.tete, ...proche], [T.boxer, ...moyen], [D('s1_02'), ...large], [T.frappe - .1, ...V(RX + 600, RY - 200, 1.5)], [T.km, ...moyen],
    [D('s1_03'), ...moyen], [D('s1_05'), ...yeux], [T.poing, ...moyen], [T.injuste, ...proche], [D('s1_06'), ...large], [T.championne, ...moyen], [T.main, ...proche]];
  const cam = rythme(cam0, 's1', [() => moyen, () => proche, () => large]);
  return (c, t) => {
    const ringK = Math.max(fen(t, T.prenom - .4, T.feutres + .5, .4), fen(t, D('s1_06') - .2, S.fin, .4)), gants = Math.max(fen(t, T.boxer - .2, D('s1_02'), .3), fen(t, T.championne - .3, S.fin, .3));
    const frappe = fen(t, T.frappe, T.frappe + .35, .05), crabX = cle(t, [[T.crabes - .4, 2300], [T.crabes + 1.2, RX + 760]]), casse = sstep(T.frappe + .1, T.frappe + .5, t), crabVis = t > T.crabes - .4 && t < T.frappe + 2;
    sceneRecif(c, t, plans(t, cam), (c) => {
      ring(c, RX + 300, RY + 40, 1300, ringK);
      if (crabVis) crabe(c, crabX, RY, .8, { casse, t, fier: t < T.frappe ? 1 : 0 });
      jouer(c, 'crevette', RX, RY, RS, t, JEU, { ferme: clignement(t, 1), sourire: .7 }, (o) => crevetteMante(c, RX, RY, RS, { ...o, frappe, gants, t, ceinture: fen(t, T.championne, S.fin, .3) }), 1);
      if (frappe > 0) { c.save(); c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(RX + 620 * RS, RY - 80 * RS, 0, RX + 620 * RS, RY - 80 * RS, 300); g.addColorStop(0, 'rgba(255,255,220,.9)'); g.addColorStop(1, 'rgba(255,255,200,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore(); }
      if (fen(t, T.explose, T.explose + .5, .05) > 0) bulleCavitation(c, RX + 600 * RS, RY - 100 * RS, clamp((t - T.explose + .3) / .8));
    });
    C.dessine(c, t);
    fondus(c, t, S);
  };
}

// ===================================================================== CONCLUSION : le podium
function secConclusion() {
  const S = TL.S.sconclusion, C = Calques();
  const T = {
    ginette: M('sconclusion_00', 'ginette'), fabrice: M('sconclusion_00', 'fabrice'), bruno: M('sconclusion_00', 'bruno'), roger: M('sconclusion_00', 'roger'), mimi: M('sconclusion_00', 'mimi'), rocky: M('sconclusion_00', 'rocky'),
    lecon: M('sconclusion_01', 'lecon'), gros: M('sconclusion_01', 'gros'), petits: M('sconclusion_01', 'petits'), ressort: M('sconclusion_01', 'ressort'), artic: M('sconclusion_01', 'articulation'), poing: M('sconclusion_01', 'poing'),
    bras: M('sconclusion_02', 'bras'), r2: M('sconclusion_02', 'roger'), m2: M('sconclusion_02', 'mimi'), comm: M('sconclusion_02', 'commentaire'), b2: M('sconclusion_02', 'bruno'), ecoute: M('sconclusion_02', 'ecoute'),
    abonne: M('sconclusion_03', 'abonne'), rocky2: M('sconclusion_03', 'rocky'), porte: M('sconclusion_03', 'porte'), frappe: M('sconclusion_03', 'frappe', 2),
  };
  C.mot(T.petits, 'LES PETITS', 'les vrais costauds', JAUNE, F('sconclusion_01') + .6); son('fanfare', T.petits, .4);
  C.add((c, t) => confettis(c, t, T.petits + .1, F('sconclusion_01') + 1.5));
  C.add((c, t) => boiteCommentaire(c, t, T.comm - .3, T.b2 - .2, W * .5, 220, 'Mimi. Elle s\'accroche à la table et Roger peut rentrer chez lui.'));
  C.eti(T.ecoute, 'TU N\'AS RIEN ÉCOUTÉ.', W * .5, 160, F('sconclusion_02') + .5);
  C.add((c, t) => boutonAbonne(c, t, T.abonne - .3, S.fin + 3, W * .5, H * .22, T.abonne + 1.3)); son('pop', T.abonne + 1.3, .6); son('ding', T.abonne + 1.4, .4);
  const fin = T.frappe + .4; son('poing', fin, .7); son('verre', fin + .05, .6); SECOUSSES.push(fin);
  ambiance('public', S.debut, S.fin, .16); son('foule', T.petits + .2, .4);
  const cites = [[T.ginette], [T.fabrice], [T.bruno, T.b2], [T.roger, T.r2], [T.mimi, T.m2], [T.rocky, T.rocky2]];
  const accent = (t, i) => Math.max(...cites[i].map(a => fen(t, a - .1, a + 2, .25)));
  const noms = ['GINETTE', 'FABRICE', 'BRUNO', 'ROGER', 'MIMI', 'ROCKY'], HM = [60, 90, 120, 150, 190, 250];
  return (c, t) => {
    const pod = ASOL - 20;
    sceneArene(c, t, { x: 0, y: 60, z: 1.06 }, (c) => {
      podium(c, W / 2, pod, .85);
      const dessins = [
        (x, y, s) => puce(c, x + 40, y, .4 * s, { ferme: clignement(t, 1), sourire: .9, regard: [-.1, .2] }),
        (x, y, s) => fourmi(c, x + 10, y, .38 * s, { ferme: clignement(t, 2), sourire: .9, regard: [-.1, .2] }),
        (x, y, s) => crocodile(c, x - 10, y, .19 * s, { ferme: clignement(t, 3), sourire: .9, regard: [-.1, .2] }),
        (x, y, s) => bousier(c, x - 30, y, .5 * s, { ferme: clignement(t, 4), sourire: .9, regard: [-.1, .2] }),
        (x, y, s) => { acarien(c, x, y, .42 * s, { ferme: clignement(t, 5), sourire: .9, regard: [-.1, .2] }); },
        (x, y, s) => crevetteMante(c, x + 30, y, .36 * s, { sourire: 1, regard: [-.1, .2], gants: 1, ceinture: 1, t, frappe: fen(t, T.frappe, T.frappe + .5, .05) }),
      ];
      for (let i = 0; i < 6; i++) {
        const a = accent(t, i), x = W / 2 + (-750 + i * 300) * .85;
        let hop = 0; for (const ct of cites[i]) { const d = t - ct; if (d > 0 && d < 1) hop += Math.abs(Math.sin(d / .5 * Math.PI)) * 50; }
        const fete = fen(t, T.petits, F('sconclusion_01') + 1.2, .4) + fen(t, T.abonne + 1.3, S.fin + 3, .4), dz = Math.sin(t * 8 + i * 1.3);
        const y = pod - HM[i] * .85 - hop - Math.abs(dz) * 24 * fete;
        c.save(); c.translate(x, y); c.rotate(dz * .08 * fete); c.translate(-x, -y); dessins[i](x, y, 1.05 + a * .2); c.restore();
        if (i === 4) { const k = fen(t, T.mimi - .2, T.mimi + 3, .3); if (k > 0) { c.save(); c.globalAlpha = k; c.strokeStyle = BRUN; c.lineWidth = 10; c.beginPath(); c.arc(x + 10, y - 60, 70, 0, 7); c.stroke(); c.lineWidth = 16; c.beginPath(); c.moveTo(x + 60, y - 10); c.lineTo(x + 110, y + 40); c.stroke(); c.restore(); } }
        titre(c, noms[i], x, y - 190 - a * 20, 38 + a * 8, { couleur: a > .5 ? JAUNE : '#fff', contour: '#1a1a1a', ombre: false });
      }
    }, { applaudit: fen(t, T.petits, F('sconclusion_01') + 1.5, .3) + fen(t, T.abonne, S.fin + 3, .3), projo: 1, public: 1 });
    C.dessine(c, t);
    if (t > fin) { fissure(c, t, fin, S.fin + 9, W * .62, H * .45); const k = fen(t, fin, fin + 1.2, .1); if (k > 0) titre(c, 'POW !', W * .62, H * .45, 180 * (1 + (1 - easeOut(clamp((t - fin) / .3))) * .5), { couleur: JAUNE, contour: BRUN, alpha: k }); }
    const kt = fen(t, F('sconclusion_03') + .9, S.fin + 9, .5);
    if (kt > 0) { c.save(); c.fillStyle = `rgba(15,5,20,${kt * .7})`; c.fillRect(0, 0, W, H); c.restore(); titre(c, 'SUPER-BÊTES', W / 2, H * .45, 170, { couleur: JAUNE, contour: BRUN, alpha: kt, echelle: 1 + (1 - easeOut(kt)) * .3 }); titre(c, 'ABONNE-TOI !', W / 2, H * .45 + 130, 60, { couleur: CREME, contour: BRUN, alpha: kt }); }
    noir(c, 1 - (t - S.debut) / .45);
  };
}

// ---------- assemblage ----------
const SECTIONS = { s0: secOuverture(), s6: secGinette(), s5: secFabrice(), s4: secBruno(), s3: secRoger(), s2: secMimi(), s1: secRocky(), sconclusion: secConclusion() };
TL.S.sconclusion.fin += 2.5;
const DUREE_FINALE = TL.S.sconclusion.fin;
function frame(c, t) {
  let amp = 0; for (const a of SECOUSSES) if (t > a && t < a + .6) amp += Math.exp(-(t - a) * 7);
  if (amp > .01) { c.translate(W / 2, H / 2); c.scale(1 + .035 * amp, 1 + .035 * amp); c.rotate(Math.sin(t * 90) * .008 * amp); c.translate(-W / 2 + Math.sin(t * 97) * 16 * amp, -H / 2 + Math.cos(t * 83) * 12 * amp); }
  for (const s of TL.ordre) if (t < s.fin || s === TL.ordre[TL.ordre.length - 1]) { SECTIONS[s.id](c, t); break; }
  c.setTransform(1, 0, 0, 1, 0, 0);
  for (let i = 0; i < TL.ordre.length - 1; i++) { const d = t - TL.ordre[i].fin; if (Math.abs(d) < .55) affiche(c, (d + .55) / 1.1, TITRES_AFFICHE[TL.ordre[i + 1].id]); }
}
const TITRES_AFFICHE = { s6: ['N°6', 'GINETTE'], s5: ['N°5', 'FABRICE'], s4: ['N°4', 'BRUNO'], s3: ['N°3', 'ROGER'], s2: ['N°2', 'MIMI'], s1: ['N°1', 'ROCKY'], sconclusion: ['', 'LE PODIUM'] };
for (let i = 0; i < TL.ordre.length - 1; i++) son('whoosh', TL.ordre[i].fin - .45, .5);
