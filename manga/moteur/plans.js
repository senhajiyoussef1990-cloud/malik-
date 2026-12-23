// Moteur manga — types de plans. Chaque plan : PLANS[type](c, X) avec
// X = { t: temps global, k: temps dans le plan, d: durée du plan, plan: objet du script, parle: ouverture de bouche 0..1 }
'use strict';
const TAMPONS = [toile(), toile(), toile()];
const ECLAIRAGE = {
  gymnase: [.25, '255,230,180', 0], gymnaseNuit: [.45, '140,160,255', 0], gymnaseFete: [.5, '255,120,220', 0], gymnaseCasse: [.5, '255,120,220', 0],
  lycee: [.35, '255,200,130', .1], classe: [.3, '255,230,170', 0], couloir: [.25, '220,235,255', 0],
  pont: [.4, '255,170,100', .2], college: [.35, '255,200,130', .1], studio: [.5, '255,130,210', 0],
  cuisineSol: [.25, '255,200,140', 0], cuisineNuitSol: [.35, '120,140,255', 0],
  toit: [.6, '255,150,80', 1], toitNuit: [.5, '120,140,255', .55], seminaire: [.5, '255,205,120', 0],
  rue: [.35, '255,190,120', .15], cuisine: [.25, '255,200,140', 0], cuisineNuit: [.35, '120,140,255', 0], chambre: [.4, '120,170,255', 0],
};
function decorFlou(c, nom, t, flou, zoom = 1) {
  const e = TAMPONS[0].getContext('2d'); e.setTransform(1, 0, 0, 1, 0, 0); e.filter = 'none';
  DECORS[nom](e, t, { zoom });
  c.save(); c.filter = `blur(${flou}px)`; c.drawImage(TAMPONS[0], -30, -30, W + 60, H + 60); c.restore();
}
function dessinePerso(c, nom, expr, x, y, s, t, o = {}) {
  c.save(); c.translate(x, y); c.scale(s, s);
  buste(c, etat(nom, expr, t, o));
  c.restore();
}
function enNB(c, dessin, filtre = 'grayscale(1) contrast(1.35)') {
  const e = TAMPONS[1].getContext('2d'); e.setTransform(1, 0, 0, 1, 0, 0); e.filter = 'none'; e.clearRect(0, 0, W, H);
  dessin(e);
  c.save(); c.filter = filtre; c.drawImage(TAMPONS[1], 0, 0); c.restore();
}
function cadreCases(c, X, cases) {
  // cases : [{poly, debut, dx, dessin(c)}]
  c.fillStyle = '#f3efe6'; c.fillRect(0, 0, W, H); trame(c, .07);
  for (const p of cases) {
    const k = easeOut(seg(X.k, p.debut, p.debut + .35)); if (k <= 0) continue;
    c.save(); c.translate(p.dx * (1 - k) * 1100, 0);
    poly(c, p.poly); c.save(); c.clip(); p.dessin(c); c.restore();
    poly(c, p.poly); trait(c, 10); c.stroke(); c.restore();
  }
}
const CASES3 = [[[40, 160], [1040, 160], [1040, 720], [40, 880]], [[40, 920], [1040, 760], [1040, 1320], [40, 1250]], [[40, 1290], [1040, 1360], [1040, 1760], [40, 1760]]];

function mains(c, x, y, s, t, ph, couleur = '#fff') { // une paire de mains qui applaudit
  const e = Math.abs(Math.sin(t * 9 + ph)) * 40;
  c.save(); c.translate(x, y); c.scale(s, s);
  for (const k of [-1, 1]) { c.save(); c.translate(k * (14 + e), 0); c.rotate(k * .25); c.beginPath(); c.roundRect(-30, -90, 60, 150, 30); c.fillStyle = couleur; c.fill(); trait(c, 5); c.stroke(); trait(c, 3); c.beginPath(); c.moveTo(-k * 10, -70); c.lineTo(-k * 10, -20); c.stroke(); c.restore(); }
  c.restore();
}

// ---------- cadrages des gros plans : varie d'un plan à l'autre ----------
function hachage(str) { let h = 7; for (const ch of str) h = (h * 31 + ch.charCodeAt(0)) | 0; return Math.abs(h); }
const CADRAGES = ['tiers', 'recul', 'travelling', 'face', 'contre', 'tiers2'];
function cadrageGros(p, X) {
  let nom = p.cadrage || CADRAGES[hachage(p.id) % CADRAGES.length];
  let k = seg(X.k, 0, X.d), u = easeInOut(k);
  // plans longs : coupe dans l'axe vers un cadrage serré à mi-parcours
  if (X.d > 5.2 && X.k > X.d * .5) { nom = 'serre'; k = seg(X.k, X.d * .5, X.d); u = easeInOut(k); }
  const v = { nom, u, z: 1, cx: 0, cy: 0, roulis: 0, px: 540, py: 1040, s: 1.55, flou: 9, tourne: 0 };
  switch (nom) {
    case 'face': v.z = 1 + .07 * u; break;
    case 'tiers': case 'tiers2': { const sens = nom === 'tiers' ? -1 : 1;
      v.px = 540 + sens * 170; v.py = 1110; v.s = 1.32; v.flou = 5; v.tourne = -sens * .35; v.regard = [-sens * .55, 0];
      v.cx = sens * lerp(-50, 50, u); break; }
    case 'travelling': v.px = 540; v.py = 1080; v.s = 1.42; v.flou = 6; v.cx = lerp(-150, 110, u); v.tourne = lerp(.3, -.2, u); break;
    case 'recul': v.z = lerp(1.45, 1.0, easeOut(k)); v.cy = lerp(160, 0, easeOut(k)); break;
    case 'contre': v.py = 1100; v.s = 1.6; v.roulis = lerp(-.05, -.025, u); v.cy = lerp(-260, 0, easeOut(k)); v.z = 1.03; break;
    case 'serre': v.py = 1240; v.s = 2.0; v.z = 1 + .06 * u; v.flou = 12; break;
  }
  return v;
}
// geste automatique selon l'expression, pendant la réplique
const GESTES = { charme: 'paume', ruse: 'index', persuasif: 'paume', excite: 'paume', joie: 'paume', presse: 'index', determine: 'poing', sombre: 'poing' };
function gesteAuto(p, X, cote) {
  const type = p.geste || GESTES[p.expr]; if (!type || (p.voix && p.voix.off) || !p.voixDuree || p.plan === 'duo' && X.d < 3) return null;
  if (cote === undefined) cote = hachage(p.id) % 2 ? 1 : -1;
  const d0 = p.voixDebut + .15, d1 = p.voixDebut + p.voixDuree;
  const k = Math.min(seg(X.k, d0, d0 + .45), 1 - seg(X.k, d1 - .1, d1 + .4));
  return k > 0 ? { type, k, cote } : null;
}
// objets flous au premier plan qui glissent (profondeur)
function premierPlan(c, p, X, v) {
  if (!['tiers', 'tiers2', 'travelling'].includes(v.nom)) return;
  const nuit = p.decor.includes('Nuit') || p.decor === 'seminaire';
  c.save(); c.filter = 'blur(18px)'; c.fillStyle = nuit ? 'rgba(8,4,18,.92)' : 'rgba(40,20,30,.85)';
  const dx = -v.cx * 1.8, sens = v.px > 540 ? -1 : 1;
  if (p.decor === 'seminaire') { for (const [x, y] of [[sens < 0 ? 40 : 1040, 1900], [sens < 0 ? 260 : 820, 2010]]) { c.beginPath(); c.ellipse(x + dx, y, 170, 200, 0, 0, 7); c.fill(); } }
  else { c.beginPath(); c.roundRect((sens < 0 ? -60 : 1000) + dx, -100, 140, H + 200, 30); c.fill(); }
  c.restore();
}

// ---------- plans « scène » : personnages en pied qui jouent, caméra animée ----------
function camScene(cles, k) {
  cles = cles || [[0, 540, 960, 1]];
  let i = 0; while (i + 1 < cles.length && cles[i + 1][0] <= k) i++;
  const a = cles[i], b = cles[i + 1];
  if (!b) return a.slice(1);
  const u = easeInOut(seg(k, a[0], b[0]));
  return a.slice(1).map((v, j) => lerp(v, b[j + 1] ?? v, u));
}
function gesticule(pose, parle, t) { // bras qui accompagnent la parole
  if (!parle) return pose;
  const p = { ...pose, bd: [...pose.bd] };
  if (pose.md === 'ouverte' && pose.bd[0] < .5) { p.bd[0] += .25 * parle + .1 * Math.sin(t * 3.1); p.bd[1] += .5 * parle; }
  return p;
}

// cibles des contacts (main sur l'épaule, étreinte…)
function ciblesContact(ct, moi, lui) {
  const s = lui.s, pres = (Math.abs(lui.epD[0] - moi.cou[0]) < Math.abs(lui.epG[0] - moi.cou[0])) ? lui.epD : lui.epG;
  if (ct.ou === 'main') { const p = lui.mainD; return ct.main === 'g' ? { g: p } : { d: p }; }
  if (ct.ou === 'epaule') { const p = [pres[0], pres[1] + 6 * s]; return ct.main === 'g' ? { g: p } : { d: p }; }
  // étreinte : les deux mains dans le dos de l'autre
  return { d: [lui.epD[0] + 6 * s, lui.dos[1] + 50 * s], g: [lui.epG[0] - 6 * s, lui.dos[1] + 40 * s] };
}
function dessineScene(c, p, X, enCase) {
  const ecl = ECLAIRAGE[p.decor] || [0, '255,255,255', 0];
  const [cx, cy, z, roulis = 0] = camScene(p.cam, X.k);
  c.save();
  if (p.effet === 'focus' || p.secousse) secousse(c, p.secousse || 4, X.t);
  const hx = bruit(X.t * .7, 11) * 5, hy = bruit(X.t * .6, 23) * 4;
  c.translate(540, 960); c.rotate(roulis); c.scale(z, z); c.translate(-cx + hx, -cy + hy);
  decorFlou(c, p.decor, X.t, p.flou ?? 1.2);
  if (p.effet === 'ombre') { c.fillStyle = 'rgba(10,5,30,.4)'; c.fillRect(-600, -600, W + 1200, H + 1200); }
  if (p.effet === 'vitesse') lignesVitesse(c, X.t, 3, 'rgba(255,255,255,.3)');
  const qui = p.voix && !p.voix.off ? p.voix.perso : null;
  const ambi = a => ({ vent: ecl[2] + (a.vent || 0), lumiere: ecl[0] * .7, lumiereCol: ecl[1], tourne: a.tourne, extra: a.extra, sac: a.sac });
  const tA = a => deux(X.k) + (a.perso.charCodeAt(0) % 5);
  const kq = deux(X.k);
  const L = p.acteurs.map(a => { const v = evalActeur(a, kq); return { a, v, parle: a.perso === qui ? X.parle : 0 }; });
  for (const e of L) { e.pose = gesticule(e.v.pose, e.parle, X.t); e.r = personnage(c, e.a.perso, e.v.expr, e.v.x, e.v.y, e.v.s, tA(e.a), e.pose, { sens: e.v.sens, orient: e.v.orient, mesure: true }); }
  const par = Object.fromEntries(L.map(e => [e.a.perso, e]));
  for (const e of L) for (const ct of e.a.contacts || []) {
    const k = easeInOut(seg(X.k, ct.de, ct.de + .35)) * (1 - seg(X.k, (ct.a ?? 99) - .3, ct.a ?? 99)); if (k <= 0 || !par[ct.vers]) continue;
    e.ik = { ...ciblesContact(ct, e.r, par[ct.vers].r), k, coude: ct.coude }; if (ct.dessus) e.dessus = true;
  }
  L.sort((u, v) => u.v.y - v.v.y);
  const dessine = (e, parties) => personnage(c, e.a.perso, e.v.expr, e.v.x, e.v.y, e.v.s, tA(e.a), e.pose, { sens: e.v.sens, orient: e.v.orient, ecrase: e.v.ecrase, parle: e.parle, ik: e.ik, parties, ...ambi(e.a) });
  const c0 = c;
  avecCrayon(c0, X.t, c => {
  const dessine = (e, parties) => personnage(c, e.a.perso, e.v.expr, e.v.x, e.v.y, e.v.s, tA(e.a), e.pose, { sens: e.v.sens, orient: e.v.orient, ecrase: e.v.ecrase, parle: e.parle, ik: e.ik, parties, ...ambi(e.a) });
  for (const e of L) dessine(e, e.dessus ? 'corps' : 'tout');
  for (const e of L) if (e.dessus) dessine(e, 'bras');
  // objets (téléphone qui tombe…)
  for (const ob of p.objets || []) {
    const e = par[ob.acteur]; if (!e || X.k < ob.lache) continue;
    const v0 = evalActeur(e.a, ob.lache), r0 = personnage(c, e.a.perso, v0.expr, v0.x, v0.y, v0.s, ob.lache, v0.pose, { sens: v0.sens, orient: v0.orient, mesure: true });
    const m0 = ob.main === 'g' ? r0.mainG : r0.mainD, dt = X.k - ob.lache, g = 2600, vy0 = -260;
    const tSol = (-vy0 + Math.sqrt(vy0 * vy0 + 2 * g * (ob.sol - m0[1]))) / g;
    let yy, rotA, xx = m0[0] + (ob.vx ?? -90) * Math.min(dt, tSol + .2);
    if (dt < tSol) { yy = m0[1] + vy0 * dt + .5 * g * dt * dt; rotA = dt * 9; }
    else { const b = dt - tSol, rb = Math.max(0, Math.sin(Math.min(b, .28) / .28 * Math.PI)) * 40; yy = ob.sol - rb; rotA = tSol * 9 + Math.min(b, .28) * 6; }
    c.save(); c.translate(xx, yy); c.rotate(dt < tSol + .28 ? rotA : Math.PI / 2 + .1); c.fillStyle = '#16161e'; c.beginPath(); c.roundRect(-16, -30, 32, 60, 6); c.fill(); trait(c, 3); c.stroke(); c.fillStyle = '#7fd0ff'; c.fillRect(-12, -25, 24, 50); c.restore();
    if (dt >= tSol && dt < tSol + .3 && !enCase) onomato(c, ob.son || 'ガシャ', xx + 40, ob.sol - 140, 70, -.15, '#fff', ENCRE);
  }
  });
  if (p.effet === 'focus') lignesFocus(c, cx, cy, 420 / z, 150, 1 + Math.floor(X.t * 15) % 3, 'rgba(20,5,30,.5)');
  if (p.effet === 'etoiles') etincelles(c, X.t, 14, 5, '#fff6b0');
  c.restore();
  if (p.effet === 'larmes') { c.fillStyle = 'rgba(40,60,140,.18)'; c.fillRect(0, 0, W, H); }
  if (p.effet === 'ombre' && !enCase) vignette(c, .7, '10,5,30');
  if (p.onomato && !enCase) { const a = seg(X.k, .3, .6); c.globalAlpha = a; onomato(c, p.onomato, p.onomatoX || 200, 520, 110, -.1, '#fff', ENCRE); c.globalAlpha = 1; }
}

function illustrationEscalier(c, X) { // petites marches puis une très grande : chaque « oui » monte d'un cran
  const marches = [['oui', 60], ['oui', 60], ['oui', 70], ['OUI ?', 190]], x0 = 110, yb = 975;
  let x = x0, y = yb;
  marches.forEach(([mot, h], i) => {
    const k = easeOut(seg(X.k, .5 + i * .45, .9 + i * .45)); if (k <= 0) return;
    const w = i === 3 ? 260 : 190;
    c.save(); c.globalAlpha = k; c.fillStyle = i === 3 ? '#d02a40' : '#3a3346'; c.fillRect(x, y - h * k, w, h * k + 4); trait(c, 4); c.strokeRect(x, y - h * k, w, h * k + 4);
    c.font = '900 40px "Inter"'; c.textAlign = 'center'; c.fillStyle = '#fff'; c.fillText(mot, x + w / 2, y - h * k + 50); c.restore();
    x += w; y -= h;
  });
  // le petit personnage qui monte
  const pas = clamp((X.k - .9) / .45, 0, 3.2), i = Math.floor(pas), u = pas - i;
  let px = x0 + 95, py = yb - 60; for (let j = 0; j < Math.min(i, 3); j++) { px += 190; py -= [60, 70, 190][j]; }
  if (i < 3) { px += 190 * u; py -= ([60, 70, 190][i] || 0) * easeOut(clamp(u * 1.5)) * (i < 2 ? 1 : 0); }
  if (X.k > .9) { c.save(); c.translate(px, py - Math.abs(Math.sin(u * Math.PI)) * 30); c.fillStyle = '#262d55'; c.beginPath(); c.arc(0, -110, 34, 0, 7); c.fill(); c.beginPath(); c.moveTo(-46, 0); c.quadraticCurveTo(-42, -70, 0, -76); c.quadraticCurveTo(42, -70, 46, 0); c.fill(); c.fillStyle = '#d02a40'; c.fillRect(-30, -86, 60, 16); c.restore();
    if (pas > 2.2) onomato(c, '!?', 860, 700, 80, .1, '#d02a40', '#fff'); }
}

function illustrationCadeau(c, X) { // un petit cadeau part… un gros retour revient
  const bonhomme = (x, y, col, sc = 1) => { c.save(); c.translate(x, y); c.scale(sc, sc); c.fillStyle = col; c.beginPath(); c.arc(0, -110, 34, 0, 7); c.fill(); c.beginPath(); c.moveTo(-46, 0); c.quadraticCurveTo(-42, -70, 0, -76); c.quadraticCurveTo(42, -70, 46, 0); c.fill(); c.restore(); };
  const boite = (x, y, s, col) => { c.fillStyle = col; c.fillRect(x - s / 2, y - s, s, s); trait(c, 4); c.strokeRect(x - s / 2, y - s, s, s); c.fillStyle = '#ffd25a'; c.fillRect(x - s * .08, y - s, s * .16, s); c.fillRect(x - s / 2, y - s * .58, s, s * .16); c.beginPath(); c.ellipse(x - s * .16, y - s - 8, s * .18, s * .1, -.5, 0, 7); c.ellipse(x + s * .16, y - s - 8, s * .18, s * .1, .5, 0, 7); c.fill(); };
  const y = 975, a = easeOut(seg(X.k, .4, .8));
  if (a > 0) { c.globalAlpha = a; bonhomme(170, y, '#5a3a6a', 1.6); bonhomme(910, y, '#262d55', 1.6); c.fillStyle = '#d02a40'; c.fillRect(862, y - 138, 96, 24); c.globalAlpha = 1; }
  // aller : petit cadeau
  const u = easeInOut(seg(X.k, .9, 1.9));
  if (u > 0) { const x = lerp(260, 800, u); boite(x, 640 - Math.sin(u * Math.PI) * 40, 80, '#4ad0c0');
    trait(c, 6, '#3a3346'); c.beginPath(); c.moveTo(260, 670); c.lineTo(260 + 540 * u, 670); c.stroke(); c.fillStyle = '#3a3346'; c.font = '800 44px "Inter"'; c.textAlign = 'center'; c.fillText('petit cadeau', 540, 726); }
  // retour : grand
  const v = easeInOut(seg(X.k, 2.4, 3.4));
  if (v > 0) { const x = lerp(800, 300, v); boite(x, 880 - Math.sin(v * Math.PI) * 30, 160 * (.55 + .45 * v), '#d02a40');
    trait(c, 6, '#d02a40'); c.beginPath(); c.moveTo(800, 905); c.lineTo(800 - 540 * v, 905); c.stroke(); c.fillStyle = '#d02a40'; c.font = '900 54px "Inter"'; c.textAlign = 'center'; c.fillText('GROS RETOUR', 540, 968);
    if (v > .9) onomato(c, '!?', 960, 660, 90, .1, '#d02a40', '#fff'); }
}

function illustrationBulles(c, X) { // deux pensées s'entrechoquent… la vérité est rayée et remplacée
  const a = easeOut(seg(X.k, .4, .8)); if (a <= 0) return;
  c.save(); c.globalAlpha = a;
  // tête de profil au centre
  c.fillStyle = '#3a3346'; c.beginPath(); c.ellipse(540, 845, 115, 125, 0, 0, 7); c.fill(); c.beginPath(); c.moveTo(455, 930); c.quadraticCurveTo(540, 1000, 625, 930); c.lineTo(660, 990); c.lineTo(420, 990); c.fill();
  const choc = seg(X.k, 1.6, 2.4), tremble = X.k > 1.6 && X.k < 3.2 ? Math.sin(X.t * 60) * 6 : 0;
  const bulle = (x, y, txt, col, k) => { if (k <= 0) return; c.save(); c.globalAlpha = a * k; c.translate(x + tremble, y); c.scale(.6 + .4 * k, .6 + .4 * k);
    c.fillStyle = '#fff'; c.beginPath(); c.roundRect(-235, -90, 470, 180, 70); c.fill(); trait(c, 6, col); c.stroke();
    c.fillStyle = col; c.font = '800 46px "Inter"'; c.textAlign = 'center'; decoupeLignes(c, txt, 400).forEach((l, j, L) => c.fillText(l, 0, 16 - (L.length - 1) * 27 + j * 54)); c.restore(); };
  bulle(275, 620, "J'ai convaincu mes amis", '#3a3346', easeOut(seg(X.k, .8, 1.2)));
  const raye = seg(X.k, 2.6, 3.0), remplace = easeOut(seg(X.k, 3.2, 3.6));
  if (remplace < 1) bulle(805, 620, 'Victor est un escroc', '#d02a40', easeOut(seg(X.k, 1.2, 1.6)) * (1 - remplace));
  if (raye > 0 && remplace < 1) { trait(c, 12, '#d02a40'); c.beginPath(); c.moveTo(590, 570); c.lineTo(590 + 430 * raye, 680); c.stroke(); }
  bulle(805, 620, 'Victor a raison', '#2a8a5a', remplace);
  if (choc > 0 && choc < 1 || (X.k > 1.6 && X.k < 3.2)) { c.fillStyle = '#ffd25a'; trait(c, 4); c.beginPath(); c.moveTo(560, 520); c.lineTo(500, 640); c.lineTo(550, 640); c.lineTo(510, 760); c.lineTo(610, 600); c.lineTo(555, 600); c.lineTo(600, 520); c.closePath(); c.fill(); c.stroke(); }
  if (remplace > .9) onomato(c, 'ホッ', 760, 860, 64, .1, '#2a8a5a', '#fff');
  c.restore();
}

function illustrationAncre(c, X) { // un premier prix énorme… puis le « petit » prix paraît une affaire
  const etiquette = (x, y, txt, col, k, rot) => { if (k <= 0) return; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k);
    c.fillStyle = col; c.beginPath(); c.moveTo(-200, -80); c.lineTo(150, -80); c.lineTo(210, 0); c.lineTo(150, 80); c.lineTo(-200, 80); c.closePath(); c.fill(); trait(c, 6); c.stroke();
    c.fillStyle = '#f3efe6'; c.beginPath(); c.arc(160, 0, 14, 0, 7); c.fill(); trait(c, 4); c.stroke();
    c.fillStyle = '#fff'; c.font = '900 86px "Inter"'; c.textAlign = 'center'; c.fillText(txt, -20, 30); c.restore(); };
  // ancre au bout d'une chaîne
  const a = easeOut(seg(X.k, .4, .9));
  if (a > 0) { c.save(); c.globalAlpha = a; trait(c, 8, '#3a3346'); c.setLineDash([18, 10]); c.beginPath(); c.moveTo(150, 520); c.quadraticCurveTo(170, 640, 260, 650); c.stroke(); c.setLineDash([]);
    c.translate(140, 500); trait(c, 14, '#3a3346'); c.beginPath(); c.moveTo(0, -60); c.lineTo(0, 60); c.moveTo(-36, -30); c.lineTo(36, -30); c.moveTo(-60, 30); c.quadraticCurveTo(0, 110, 60, 30); c.stroke(); c.beginPath(); c.arc(0, -78, 18, 0, 7); c.stroke(); c.restore(); }
  etiquette(560, 650, '5 000 €', '#5a5266', backOut(seg(X.k, .6, 1.1)), -.06);
  const raye = seg(X.k, 1.6, 1.9); if (raye > 0) { trait(c, 14, '#d02a40'); c.beginPath(); c.moveTo(360, 690); c.lineTo(360 + 420 * raye, 610 - 20 * raye); c.stroke(); }
  etiquette(600, 880, '500 €', '#d02a40', backOut(seg(X.k, 2.0, 2.5)) * .8, .05);
  if (X.k > 2.5) { c.save(); c.globalAlpha = seg(X.k, 2.5, 2.8); c.fillStyle = '#2a8a5a'; c.font = '900 46px "Inter"'; c.textAlign = 'center'; c.translate(780, 800); c.rotate(.1); c.fillText('« une affaire ! »', 0, 0); c.restore(); }
  if (X.k > 3.2) onomato(c, '!?', 200, 900, 80, -.1, '#d02a40', '#fff');
}

function illustrationEscalade(c, X) { // des piles de pièces qui montent : « j'ai déjà trop mis pour arrêter »
  const piles = [['500 €', 2], ['2 000 €', 5], ['5 000 €', 9], ['TOUT', 14]], x0 = 170, base = 960;
  piles.forEach(([mot, n], i) => {
    const k = easeOut(seg(X.k, .5 + i * .5, 1.0 + i * .5)); if (k <= 0) return;
    const x = x0 + i * 245, m = Math.round(n * k);
    for (let j = 0; j < m; j++) { const y = base - j * 26; c.fillStyle = i === 3 ? '#d02a40' : '#e0a830'; c.beginPath(); c.ellipse(x, y, 80, 20, 0, 0, 7); c.fill(); trait(c, 4); c.stroke();
      c.fillStyle = i === 3 ? '#ff6a7a' : '#ffd25a'; c.beginPath(); c.ellipse(x, y - 5, 66, 13, 0, 0, 7); c.fill(); }
    c.fillStyle = i === 3 ? '#d02a40' : '#3a3346'; c.font = '900 40px "Inter"'; c.textAlign = 'center'; c.fillText(mot, x, base - m * 26 - 30);
  });
  const fl = easeOut(seg(X.k, 1.2, 2.6)); if (fl > 0) { trait(c, 10, '#d02a40'); c.beginPath(); c.moveTo(150, 900); c.quadraticCurveTo(500, 860, 150 + 760 * fl, 900 - 420 * fl * fl); c.stroke(); }
  if (X.k > 2.7) { c.save(); c.globalAlpha = seg(X.k, 2.7, 3.0); c.fillStyle = '#d02a40'; c.font = '900 42px "Inter"'; c.textAlign = 'left'; c.translate(110, 560); c.rotate(-.06); c.fillText("« J'ai déjà trop mis", 0, 0); c.fillText('pour arrêter… »', 40, 52); c.restore(); }
}

function illustrationCadre(c, X) { // le même chiffre, deux cadres : « perdu » ou « investi »
  const cadre = (x, k, sombre) => {
    if (k <= 0) return; c.save(); c.globalAlpha = k; c.translate(x, 740); c.scale(.7 + .3 * k, .7 + .3 * k); c.rotate(sombre ? -.04 : .04);
    c.fillStyle = sombre ? '#2a2630' : '#e0a830'; c.fillRect(-215, -210, 430, 420); trait(c, 6); c.strokeRect(-215, -210, 430, 420);
    c.fillStyle = sombre ? '#4a4452' : '#ffd25a'; c.fillRect(-190, -185, 380, 370);
    c.fillStyle = sombre ? '#1c1a22' : '#fff8e0'; c.fillRect(-160, -155, 320, 310);
    c.fillStyle = sombre ? '#ff6a7a' : '#2e8a4a'; c.font = '900 66px "Inter"'; c.textAlign = 'center'; c.fillText('18 000 €', 0, 10);
    c.fillStyle = sombre ? '#aaa' : ENCRE; c.font = '900 44px "Inter"'; c.fillText(sombre ? '« PERDUS »' : '« INVESTIS »', 0, 100);
    c.font = '48px "Inter"'; c.fillText(sombre ? '☠' : '★', 0, -80); c.restore();
  };
  cadre(290, easeOut(seg(X.k, .5, 1.0)), true);
  cadre(790, easeOut(seg(X.k, 1.4, 1.9)), false);
  if (X.k > 2.2) { c.save(); c.globalAlpha = seg(X.k, 2.2, 2.5); c.fillStyle = '#d02a40'; c.font = '900 40px "Inter"'; c.textAlign = 'center'; c.translate(540, 520); c.rotate(-.03); c.fillText('MÊMES FAITS. AUTRE CADRE.', 0, 0); c.restore(); }
}
function illustrationSablier(c, X) { // le temps qui file + « plus que 1 »
  const x = 300, y = 740, f = clamp(seg(X.k, .4, X.d - 1));
  c.save(); c.translate(x, y); c.rotate(Math.sin(X.t * 2) * .03);
  c.fillStyle = '#7a4a22'; c.fillRect(-150, -240, 300, 30); c.fillRect(-150, 210, 300, 30); trait(c, 5); c.strokeRect(-150, -240, 300, 30); c.strokeRect(-150, 210, 300, 30);
  const verre = () => { c.beginPath(); c.moveTo(-120, -210); c.lineTo(120, -210); c.quadraticCurveTo(120, -60, 14, 0); c.quadraticCurveTo(120, 60, 120, 210); c.lineTo(-120, 210); c.quadraticCurveTo(-120, 60, -14, 0); c.quadraticCurveTo(-120, -60, -120, -210); c.closePath(); };
  verre(); c.fillStyle = 'rgba(200,230,255,.35)'; c.fill();
  c.save(); verre(); c.clip(); c.fillStyle = '#e0a830';
  const hh = 190 * (1 - f); c.fillRect(-130, -10 - hh, 260, hh);
  c.beginPath(); c.moveTo(-125, 210); c.lineTo(125, 210); c.lineTo(0, 210 - 200 * f); c.closePath(); c.fill();
  if (f < 1) c.fillRect(-4, -5, 8, 215); c.restore();
  verre(); trait(c, 6); c.stroke(); c.restore();
  const n = Math.max(1, 5 - Math.floor(seg(X.k, .8, 2.6) * 4.99));
  c.save(); c.translate(760, 620); c.rotate(-.06); const bl = n === 1 && Math.floor(X.t * 4) % 2;
  c.fillStyle = bl ? '#fff' : '#d02a40'; c.beginPath(); c.roundRect(-210, -70, 420, 140, 20); c.fill(); trait(c, 6); c.stroke();
  c.fillStyle = bl ? '#d02a40' : '#fff'; c.font = '900 44px "Inter"'; c.textAlign = 'center'; c.fillText('DERNIÈRE CHANCE', 0, 16); c.restore();
  c.fillStyle = ENCRE; c.font = '700 44px "Inter"'; c.textAlign = 'center'; c.fillText('Plus que', 760, 790);
  c.fillStyle = '#d02a40'; c.font = '900 150px "Inter"'; c.fillText(String(n), 760, 940);
}
function illustrationLoupe(c, X) { // on ne voit que ce qui confirme ce qu'on croit déjà
  const pts = [[180, 600, 1], [330, 860, 0], [470, 640, 1], [620, 900, 0], [760, 600, 0], [880, 820, 1], [250, 760, 0], [560, 780, 1], [900, 560, 0]];
  const lx = lerp(200, 860, easeInOut(seg(X.k, .4, X.d - 1.2))), ly = 720 + Math.sin(X.k * 2) * 60, R = 150;
  for (const [x, y, ok] of pts) {
    const dans = Math.hypot(x - lx, y - ly) < R;
    c.save(); c.globalAlpha = ok ? (dans ? 1 : .45) : .18; c.translate(x, y);
    c.fillStyle = ok ? '#2e9a52' : '#d02a40'; c.font = `900 ${dans && ok ? 110 : 70}px "Inter"`; c.textAlign = 'center'; c.fillText(ok ? '✓' : '✗', 0, 30); c.restore();
  }
  c.save(); c.translate(lx, ly); trait(c, 26, '#3a2a1a'); c.beginPath(); c.moveTo(R * .72, R * .72); c.lineTo(R * 1.5, R * 1.5); c.stroke();
  c.fillStyle = 'rgba(180,220,255,.25)'; c.beginPath(); c.arc(0, 0, R, 0, 7); c.fill(); trait(c, 14, ENCRE); c.stroke();
  c.strokeStyle = 'rgba(255,255,255,.7)'; c.lineWidth = 8; c.beginPath(); c.arc(0, 0, R - 30, 3.6, 4.4); c.stroke(); c.restore();
  if (X.k > 2.4) { c.save(); c.globalAlpha = seg(X.k, 2.4, 2.7); c.fillStyle = '#d02a40'; c.font = '900 40px "Inter"'; c.textAlign = 'center'; c.translate(540, 520); c.rotate(-.03); c.fillText('ON NE VOIT QUE CE QU\'ON CROIT DÉJÀ', 0, 0); c.restore(); }
}
function coeur(c, x, y, r, coul) { c.save(); c.translate(x, y); c.scale(r / 50, r / 50); c.fillStyle = coul; c.beginPath(); c.moveTo(0, 42); c.bezierCurveTo(-80, -12, -44, -66, 0, -26); c.bezierCurveTo(44, -66, 80, -12, 0, 42); c.fill(); c.restore(); }
function illustrationCoeurs(c, X) { // une pluie de cœurs, la jauge monte… puis plus rien : la personne s'éteint
  const coupe = X.d * .62, plein = seg(X.k, .4, coupe - .4), vide = seg(X.k, coupe, coupe + .5), r = rng(21), gris = vide > .5;
  c.save(); c.translate(540, 900); const s = 1 + .05 * Math.sin(X.t * 5) * (1 - vide), y = 26 * vide; c.scale(s, s);
  c.fillStyle = gris ? '#8a8796' : '#e8b420'; c.beginPath(); c.arc(0, -150 + y, 74, 0, 7); c.fill(); trait(c, 6); c.stroke(); c.beginPath(); c.moveTo(-120, 70); c.quadraticCurveTo(-112, -70 + y, 0, -74 + y); c.quadraticCurveTo(112, -70 + y, 120, 70); c.closePath(); c.fill(); c.stroke();
  trait(c, 7); for (const q of [-1, 1]) { c.beginPath(); gris ? (c.moveTo(q * 40, -150 + y), c.lineTo(q * 16, -156 + y)) : c.arc(q * 28, -152 + y, 12, Math.PI, 0); c.stroke(); }
  c.beginPath(); c.arc(0, (gris ? -98 : -132) + y, 20, gris ? Math.PI + .5 : .4, gris ? -.5 : Math.PI - .4); c.stroke(); c.restore();
  for (let i = 0; i < 34; i++) { const a = r() * 6.28, v = .5 + r() * .6, d0 = r(), t = 32 + r() * 34, nait = .3 + i / 34 * (coupe - 1.2); if (X.k < nait || X.k > coupe + .35) continue;
    const k = ((X.k - nait) * v + d0 * .2) % 1, R = lerp(560, 120, k); c.globalAlpha = Math.min(1, k * 4) * (1 - vide); coeur(c, 540 + Math.cos(a) * R, 740 + Math.sin(a) * R * .42, t * (1 - k * .35), ['#ff3b7a', '#ff8ac0', '#e0408a'][i % 3]); }
  c.globalAlpha = 1; const h = 380 * plein * (1 - vide);   // jauge d'affection
  c.fillStyle = '#fff'; c.beginPath(); c.roundRect(906, 560, 64, 400, 32); c.fill(); c.save(); c.beginPath(); c.roundRect(906, 560, 64, 400, 32); c.clip(); c.fillStyle = '#ff3b7a'; c.fillRect(906, 960 - h, 64, h); c.restore(); trait(c, 6); c.beginPath(); c.roundRect(906, 560, 64, 400, 32); c.stroke(); coeur(c, 938, 520, 34, gris ? '#8a8796' : '#ff3b7a');
  c.fillStyle = gris ? '#3a3346' : '#d02a40'; c.font = '900 42px "Inter"'; c.textAlign = 'left'; c.save(); c.translate(80, 560); c.rotate(-.05); c.fillText(gris ? 'PUIS… PLUS RIEN.' : 'TROP. TROP VITE.', 0, 0); c.restore();
}
function illustrationFils(c, X) { // une personne reliée aux siens ; les fils sont coupés un par un, il n'en reste qu'un, rose
  const noms = [['AMIS', 190, 620], ['FRÈRE', 170, 860], ['MAMAN', 420, 570]], cx = 500, cy = 830, pas = (X.d - 2.6) / 3, seul = seg(X.k, 1 + 3 * pas - .2, 1 + 3 * pas + .4);
  const bonhomme = (x, y, r, coul, triste) => { c.save(); c.translate(x, y); c.fillStyle = coul; c.beginPath(); c.moveTo(-r * 1.5, r * 2.1); c.quadraticCurveTo(-r * 1.4, r * .7, 0, r * .7); c.quadraticCurveTo(r * 1.4, r * .7, r * 1.5, r * 2.1); c.closePath(); c.fill(); trait(c, 5); c.stroke(); c.beginPath(); c.arc(0, 0, r, 0, 7); c.fill(); c.stroke();
    if (triste !== undefined) { trait(c, 5); for (const q of [-1, 1]) { c.beginPath(); c.arc(q * r * .38, -r * .05, 4, 0, 7); c.stroke(); } c.beginPath(); triste ? c.arc(0, r * .72, r * .3, Math.PI + .5, -.5) : c.arc(0, r * .25, r * .3, .4, Math.PI - .4); c.stroke(); } c.restore(); };
  noms.forEach(([nom, x, y], i) => { const t = 1 + i * pas + pas * .6, k = seg(X.k, t, t + .3), mx = (x + cx) / 2, my = (y + cy) / 2, ch = 70 * easeOut(k);
    trait(c, 7, k ? '#8a8796' : '#e0a830'); c.beginPath(); c.moveTo(x, y); c.lineTo(lerp(mx, x, k * .5), lerp(my, y, k * .5) + ch); c.moveTo(cx, cy); c.lineTo(lerp(mx, cx, k * .5), lerp(my, cy, k * .5) + ch); c.stroke();
    c.save(); c.globalAlpha = 1 - .65 * k; c.translate(-90 * easeOut(k), 0); bonhomme(x, y, 40, '#7a86c8'); c.fillStyle = ENCRE; c.font = '900 30px "Inter"'; c.textAlign = 'center'; c.fillText(nom, x, y - 58); c.restore();
    if (k > 0 && k < 1) { c.save(); c.globalAlpha = 1 - k; onomato(c, 'チョキ', mx + 30, my - 60, 70, -.1, '#d02a40', '#fff'); c.restore(); } });
  trait(c, 9 + 5 * seul, '#ff3b7a'); c.beginPath(); c.moveTo(cx, cy); c.quadraticCurveTo(700, 860 + Math.sin(X.t * 3) * 10, 850, 720); c.stroke();
  c.save(); c.translate(850, 720); const z = 1 + .35 * seul; c.scale(z, z); c.fillStyle = '#ff3b7a'; c.beginPath(); c.roundRect(-62, -100, 124, 200, 22); c.fill(); trait(c, 6); c.stroke(); coeur(c, 0, 4, 40, '#fff'); c.restore();
  bonhomme(cx, cy, 58, seul > .5 ? '#a9a6b4' : '#e8b420', seul > .5);
}
function illustrationTitres(c, X) { // on habille quelqu'un de titres (veste, médaille, micro, tampon) : plus il en porte, plus la foule s'incline
  const T = [.9, 1.9, 2.9, 3.9].map(t => t * Math.min(1, X.d / 8)), k = T.map(t => backOut(seg(X.k, t, t + .35))), n = T.filter(t => X.k >= t).length, x = 540, y = 700;
  for (let r = 0; r < 2; r++) for (let i = 0; i < 9 - r; i++) { const q = seg(X.k, T[Math.min(3, (i * 5 + r) % 4)] + .25, T[Math.min(3, (i * 5 + r) % 4)] + .6), px = 110 + i * 108 + r * 54, py = 905 + r * 45; if (Math.abs(px - x) < 60 && !r) continue;
    c.save(); c.translate(px, py); c.rotate((px < x ? 1 : -1) * .5 * easeOut(q)); c.fillStyle = r ? '#5a5470' : '#7a7390'; c.beginPath(); c.arc(0, -34 + 14 * q, 24, 0, 7); c.fill(); c.beginPath(); c.moveTo(-34, 40); c.quadraticCurveTo(-30, -8 + 14 * q, 0, -8 + 14 * q); c.quadraticCurveTo(30, -8 + 14 * q, 34, 40); c.fill(); c.restore(); }
  const h = seg(X.k, T[3], T[3] + .5); if (h > 0) { c.save(); c.globalAlpha = .55 * h; c.translate(x, y - 40); c.rotate(X.t * .3); for (let i = 0; i < 14; i++) { c.rotate(Math.PI / 7); c.fillStyle = '#ffd25a'; c.beginPath(); c.moveTo(-14, -130); c.lineTo(14, -130); c.lineTo(34, -250); c.lineTo(-34, -250); c.fill(); } c.restore(); }
  c.save(); c.translate(x, y); const z = 1 + .04 * n; c.scale(z, z); trait(c, 6); c.fillStyle = '#e8b420'; c.beginPath(); c.moveTo(-100, 140); c.quadraticCurveTo(-95, 14, 0, 10); c.quadraticCurveTo(95, 14, 100, 140); c.closePath(); c.fill(); c.stroke();
  if (k[0] > 0) { c.save(); c.globalAlpha = Math.min(1, k[0]); c.fillStyle = '#fff'; c.beginPath(); c.moveTo(-104, 142); c.quadraticCurveTo(-98, 12, -22, 10); c.lineTo(0, 80); c.lineTo(22, 10); c.quadraticCurveTo(98, 12, 104, 142); c.closePath(); c.fill(); c.stroke(); c.fillStyle = '#ff8ac0'; c.beginPath(); c.moveTo(-22, 10); c.lineTo(0, 80); c.lineTo(22, 10); c.fill(); c.stroke(); c.restore(); }
  c.fillStyle = '#e8b420'; c.beginPath(); c.arc(0, -52, 58, 0, 7); c.fill(); trait(c, 6); c.stroke(); for (const q of [-1, 1]) { c.beginPath(); c.arc(q * 21, -56, 8, Math.PI, 0); c.stroke(); } c.beginPath(); c.arc(0, -40, 18, .4, Math.PI - .4); c.stroke();
  if (k[1] > 0) { c.save(); c.translate(52, 92); c.scale(k[1], k[1]); c.fillStyle = '#d02a40'; c.fillRect(-12, -44, 24, 34); c.fillStyle = '#ffd25a'; c.beginPath(); c.arc(0, 6, 24, 0, 7); c.fill(); trait(c, 4); c.stroke(); c.fillStyle = ENCRE; c.font = '900 24px "Inter"'; c.textAlign = 'center'; c.fillText('★', 0, 15); c.restore(); }
  if (k[2] > 0) { c.save(); c.translate(-88, 6); c.rotate(-.5); c.scale(k[2], k[2]); c.fillStyle = '#2a2630'; c.beginPath(); c.roundRect(-9, 0, 18, 78, 8); c.fill(); c.beginPath(); c.arc(0, -8, 24, 0, 7); c.fill(); trait(c, 4, '#8a8796'); c.stroke(); c.restore(); }
  c.restore();
  if (k[3] > 0) { c.save(); c.translate(830, 590); c.rotate(.12); const q = lerp(2, 1, Math.min(1, seg(X.k, T[3], T[3] + .2))); c.scale(q, q); c.fillStyle = '#d02a40'; c.beginPath(); c.roundRect(-140, -46, 280, 92, 14); c.fill(); trait(c, 5); c.stroke(); c.fillStyle = '#fff'; c.font = '900 50px "Inter"'; c.textAlign = 'center'; c.fillText('EXPERTE', 0, 18); c.restore(); }
}
function illustrationToutes(c, X) { // les neuf techniques de la saison, qui s'allument une à une
  const noms = ['PREUVE SOCIALE', 'PIED DANS LA PORTE', 'RÉCIPROCITÉ', 'DISSONANCE', 'ANCRAGE', 'ESCALADE', 'RECADRAGE', 'RARETÉ', 'BIAIS DE CONFIRMATION'];
  const lk = seg(X.k, 2.4, 3.4); if (lk > 0) { trait(c, 6, '#ffd25a'); c.setLineDash([14, 10]); c.beginPath(); for (let i = 0; i < 9 * lk; i++) { const x = 210 + (i % 3) * 330, y = 560 + Math.floor(i / 3) * 150; i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke(); c.setLineDash([]); }
  noms.forEach((nom, i) => {
    const k = easeOut(seg(X.k, .3 + i * .22, .6 + i * .22)); if (k <= 0) return;
    const x = 210 + (i % 3) * 330, y = 560 + Math.floor(i / 3) * 150;
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(((i * 7) % 5 - 2) * .015);
    c.fillStyle = i % 2 ? '#262d55' : '#d02a40'; c.beginPath(); c.roundRect(-150, -58, 300, 116, 16); c.fill(); trait(c, 5); c.stroke();
    c.fillStyle = '#ffd25a'; c.font = '900 30px "Inter"'; c.textAlign = 'center'; c.fillText(String(i + 1), -118, -20);
    c.fillStyle = '#fff'; c.font = '800 28px "Inter"'; decoupeLignes(c, nom, 250).forEach((l, j, L) => c.fillText(l, 6, 12 - (L.length - 1) * 16 + j * 32));
    c.restore();
  });
}

function illustrationMot(c, X) { // un grand symbole dans un cercle, avec des points qui tournent autour
  const k = backOut(seg(X.k, .2, .6)), cx = 540, cy = 740;
  c.save(); c.translate(cx, cy); c.scale(k, k);
  c.fillStyle = '#262d55'; c.beginPath(); c.arc(0, 0, 170, 0, 7); c.fill(); trait(c, 6); c.stroke();
  for (let i = 0; i < 10; i++) { const a = X.t * .8 + i * .628; c.fillStyle = i % 3 ? '#ffd25a' : '#d02a40'; c.beginPath(); c.arc(Math.cos(a) * 230, Math.sin(a) * 230 * .55, 12, 0, 7); c.fill(); }
  c.fillStyle = '#fff'; c.font = '900 150px "Inter"'; c.textAlign = 'center'; c.textBaseline = 'middle'; const s = X.plan.symbole || '?'; const w = c.measureText(s).width; if (w > 280) c.scale(280 / w, 280 / w); c.fillText(s, 0, 8); c.restore();
}

function illustrationTemoin(c, X) { // une victime au centre, des témoins qui regardent… puis un seul qui agit
  const cx = 540, cy = 760, k = X.k;
  const v = easeOut(seg(k, .2, .5)); c.save(); c.translate(cx, cy + 40); c.scale(v, v);
  c.fillStyle = '#d02a40'; c.beginPath(); c.arc(0, -70, 34, 0, 7); c.fill(); c.beginPath(); c.roundRect(-36, -30, 72, 100, 24); c.fill(); trait(c, 5); c.stroke(); c.restore();
  for (let i = 0; i < 8; i++) {
    const a = Math.PI * (1.08 + i * .12), x = cx + Math.cos(a) * 400, y = cy + 70 + Math.sin(a) * -170 * -1 - 60;
    const e = easeOut(seg(k, .4 + i * .12, .7 + i * .12)); if (e <= 0) continue;
    const agit = i === 5 && k > 3.2;
    c.save(); c.translate(x, y + Math.sin(a) * 0); c.scale(e * .8, e * .8);
    c.fillStyle = agit ? '#ffd25a' : '#5a5266'; c.beginPath(); c.arc(0, -70, 30, 0, 7); c.fill(); c.beginPath(); c.roundRect(-32, -34, 64, 90, 22); c.fill(); trait(c, 4); c.stroke();
    c.fillStyle = '#fff'; c.beginPath(); c.ellipse(34, -130, 30, 26, 0, 0, 7); c.fill(); trait(c, 3); c.stroke();
    c.fillStyle = agit ? '#d02a40' : '#5a5266'; c.font = '900 38px "Inter"'; c.textAlign = 'center'; c.fillText(agit ? '!' : '?', 34, -116); c.restore();
  }
}

// ---------- 30 JOURS : un schéma animé pour chaque « Psycho » qui n'a pas de symbole simple (zone libre : y 520 à 980) ----------
function silhouette(c, x, y, e, coul, corne = 0) { // buste ; corne : 0 à 1, il se change en monstre
  c.save(); c.translate(x, y); c.scale(e, e); c.fillStyle = coul; trait(c, 5);
  if (corne > 0) for (const s of [-1, 1]) { c.beginPath(); c.moveTo(s * 12, -155); c.quadraticCurveTo(s * 34, -165 - 18 * corne, s * 52, -150 - 62 * corne); c.quadraticCurveTo(s * 78, -160, s * 48, -122); c.closePath(); c.fill(); c.stroke(); }
  c.beginPath(); c.arc(0, -110, 52, 0, 7); c.fill(); c.stroke(); c.beginPath(); c.moveTo(-100, 70); c.quadraticCurveTo(-96, -44, 0, -50); c.quadraticCurveTo(96, -44, 100, 70); c.closePath(); c.fill(); c.stroke();
  c.restore();
}
function pastille(c, x, y, txt, coul, k, rot = 0, taille = 42) { if (k <= 0) return; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); c.font = `900 ${taille}px "Inter"`; c.textAlign = 'center'; const w = c.measureText(txt).width + 50; c.fillStyle = coul; c.beginPath(); c.roundRect(-w / 2, -taille * .9, w, taille * 1.7, 16); c.fill(); trait(c, 5); c.stroke(); c.fillStyle = '#fff'; c.fillText(txt, 0, taille * .32); c.restore(); }
const PSYCHO30 = {
  8(c, X) { // Zeigarnik : l'épisode se fige juste avant la fin
    const k = backOut(seg(X.k, .2, .6)), av = .94 * easeInOut(seg(X.k, .8, 3.6)), fige = X.k > 3.6; c.save(); c.translate(540, 745); c.scale(k, k);
    c.fillStyle = '#15121d'; c.beginPath(); c.roundRect(-350, -215, 700, 430, 28); c.fill(); trait(c, 8); c.stroke();
    c.save(); c.beginPath(); c.roundRect(-330, -195, 660, 300, 16); c.clip(); c.fillStyle = '#262d55'; c.fillRect(-330, -195, 660, 300);
    const o = 26 + 60 * av; c.fillStyle = '#ffd25a'; c.beginPath(); c.moveTo(40, -150); c.lineTo(40 + o, -165); c.lineTo(40 + o, 110); c.lineTo(40, 105); c.fill(); c.globalAlpha = .25; c.beginPath(); c.moveTo(40, 105); c.lineTo(40 + o, 110); c.lineTo(-60 + o, 200); c.lineTo(-160, 200); c.fill(); c.globalAlpha = 1;   // une porte s'ouvre
    silhouette(c, -150 + 90 * av, 60, .95, '#0c0a12'); c.restore();
    c.fillStyle = '#4a4458'; c.beginPath(); c.roundRect(-320, 140, 640, 20, 10); c.fill(); c.fillStyle = '#d02a40'; c.beginPath(); c.roundRect(-320, 140, 640 * av, 20, 10); c.fill(); c.beginPath(); c.arc(-320 + 640 * av, 150, fige ? 18 + 5 * Math.sin(X.t * 8) : 16, 0, 7); c.fill();
    c.restore(); if (fige) pastille(c, 540, 650, 'À SUIVRE…', '#d02a40', backOut(seg(X.k, 3.7, 4.1)), -.06, 74);
  },
  9(c, X) { // illusion de contrôle : on appuie dix fois, l'ascenseur ne vient pas plus vite
    const k = easeOut(seg(X.k, .2, .6)), cad = .42, i = Math.floor((X.k - 1) / cad), n = clamp(i + 1, 0, 10), u = n < 10 && X.k > 1 ? ((X.k - 1) / cad) % 1 : 1, presse = X.k > 1 && X.k < 1 + 10 * cad && u < .45; c.save(); c.globalAlpha = k;
    c.fillStyle = '#5a5266'; c.beginPath(); c.roundRect(130, 560, 400, 420, [14, 14, 0, 0]); c.fill(); trait(c, 7); c.stroke(); c.fillStyle = '#c9c4d2'; c.fillRect(165, 640, 162, 340); c.fillRect(333, 640, 162, 340); trait(c, 5); c.strokeRect(165, 640, 162, 340); c.strokeRect(333, 640, 162, 340);
    c.fillStyle = '#15121d'; c.beginPath(); c.roundRect(250, 575, 160, 54, 10); c.fill(); c.fillStyle = '#ff5a5a'; c.font = '900 40px "Inter"'; c.textAlign = 'center'; c.fillText('4 ▲', 330, 617);   // il reste au 4e étage
    c.fillStyle = '#fff'; c.beginPath(); c.roundRect(610, 660, 150, 210, 24); c.fill(); trait(c, 6); c.stroke(); c.fillStyle = X.k > 1 ? '#ffd25a' : '#e4dfd4'; c.beginPath(); c.arc(685, 765, presse ? 42 : 48, 0, 7); c.fill(); c.stroke(); c.fillStyle = ENCRE; c.font = '900 46px "Inter"'; c.fillText('▼', 685, 783);
    const d = presse ? 0 : 34; c.save(); c.translate(722 + d, 800 + d); c.rotate(-.75); c.fillStyle = '#ffd9bd'; trait(c, 6); c.beginPath(); c.roundRect(-20, 0, 40, 130, 20); c.fill(); c.stroke(); c.fillStyle = '#262d55'; c.beginPath(); c.roundRect(-46, 112, 92, 110, 16); c.fill(); c.stroke(); c.restore();
    c.restore(); if (n > 0) { c.save(); c.translate(885, 625); c.scale(1 + (presse ? .12 : 0), 1 + (presse ? .12 : 0)); c.fillStyle = '#d02a40'; c.font = '900 104px "Inter"'; c.textAlign = 'center'; c.fillText('×' + n, 0, 36); c.restore(); }
    if (n >= 10 && X.k > 5.4) pastille(c, 330, 800, 'toujours au 4e', '#262d55', backOut(seg(X.k, 5.4, 5.8)), -.05, 40);
  },
  10(c, X) { // prophétie autoréalisatrice : on lui colle des étiquettes, il finit par leur ressembler
    const e = seg(X.k, 4.4, 5.6), m = i => Math.round(lerp([0x5a, 0x52, 0x66][i], [0xb0, 0x18, 0x30][i], e)); const sec = e > 0 && e < 1 ? Math.sin(X.t * 60) * 7 : 0;
    silhouette(c, 540 + sec, 880, 1.65 * easeOut(seg(X.k, .1, .5)), `rgb(${m(0)},${m(1)},${m(2)})`, e);
    if (e > .4) { c.fillStyle = '#ffd25a'; for (const s of [-1, 1]) { c.beginPath(); c.moveTo(540 + sec + s * 14, 700); c.lineTo(540 + sec + s * 58, 682); c.lineTo(540 + sec + s * 46, 712); c.closePath(); c.fill(); } }
    pastille(c, 235, 660, 'méchant', '#3a3346', backOut(seg(X.k, 1, 1.3)), -.1, 48); pastille(c, 850, 640, 'violent', '#3a3346', backOut(seg(X.k, 2, 2.3)), .09, 48); pastille(c, 205, 860, 'menteur', '#3a3346', backOut(seg(X.k, 3, 3.3)), .07, 48); pastille(c, 865, 850, 'coupable', '#d02a40', backOut(seg(X.k, 3.8, 4.1)), -.08, 50);
  },
  14(c, X) { // mémoire reconstructive : à chaque récit, le même souvenir change
    const T = Math.max(1.5, (X.d - 1.2) / 4), i = clamp(Math.floor(X.k / T), 0, 3), u = X.k - i * T, k = easeOut(seg(X.k, .1, .5)); c.save(); c.translate(540, 745); c.rotate(-.03 + .02 * (i % 2)); c.scale(k, k);
    c.fillStyle = '#fff'; c.fillRect(-270, -225, 540, 450); trait(c, 6); c.strokeRect(-270, -225, 540, 450); c.save(); c.beginPath(); c.rect(-240, -195, 480, 320); c.clip();
    c.fillStyle = ['#bfe0f5', '#f7c98a', '#2a3158', '#8f97ab'][i]; c.fillRect(-240, -195, 480, 320); c.fillStyle = ['#7fb36a', '#c59a5a', '#1c2240', '#5d6474'][i]; c.fillRect(-240, 60, 480, 70);
    c.fillStyle = ['#ffd25a', '#ff8a4a', '#f3efe6', '#c9ced8'][i]; c.beginPath(); c.arc(150, -120, i === 3 ? 0 : 38, 0, 7); c.fill(); if (i === 3) { trait(c, 5, '#dfe6f2'); for (let j = 0; j < 16; j++) { const x = -230 + j * 31, y = -190 + ((X.t * 420 + j * 97) % 320); c.beginPath(); c.moveTo(x, y); c.lineTo(x - 10, y + 34); c.stroke(); } }
    silhouette(c, [-20, -20, -90, -110][i], 80, .95, ['#2a8a5a', '#d02a40', '#d02a40', '#15121d'][i]); if (i >= 2) silhouette(c, 110, 80, i === 3 ? 1.15 : .9, i === 3 ? '#15121d' : '#262d55'); if (i === 3) { c.fillStyle = '#ff5a5a'; for (const s of [-1, 1]) { c.beginPath(); c.arc(110 + s * 20, -48, 8, 0, 7); c.fill(); } }
    c.restore(); c.fillStyle = ENCRE; c.font = '900 46px "Inter"'; c.textAlign = 'center'; c.fillText(['ce qui s\'est passé', '1er récit', '2e récit', '3e récit'][i], 0, 190); if (i && u < .22) { c.fillStyle = `rgba(255,255,255,${1 - u / .22})`; c.fillRect(-270, -225, 540, 450); } c.restore();
  },
  16(c, X) { // vision tunnel : la lampe reste sur le suspect, l'appel à l'aide est dans le noir
    const k = easeOut(seg(X.k, .1, .5)), R = lerp(520, 150, easeInOut(seg(X.k, .9, 2.4))); c.save(); c.globalAlpha = k; c.beginPath(); c.roundRect(80, 530, 920, 440, 28); c.clip(); c.fillStyle = '#d9d2e6'; c.fillRect(80, 530, 920, 440);
    for (const [x, y] of [[180, 900], [360, 940], [720, 930]]) silhouette(c, x, y, .9, '#7a7290'); silhouette(c, 540, 900, 1.15, '#3a3346'); c.fillStyle = '#fff'; c.font = '900 80px "Inter"'; c.textAlign = 'center'; c.fillText('?', 540, 890); silhouette(c, 890, 920, .9, '#d02a40');
    const g = c.createRadialGradient(540, 790, R * .85, 540, 790, R); g.addColorStop(0, 'rgba(10,8,18,0)'); g.addColorStop(1, 'rgba(10,8,18,.93)'); c.fillStyle = g; c.fillRect(80, 530, 920, 440); c.restore(); trait(c, 7); c.beginPath(); c.roundRect(80, 530, 920, 440, 28); c.stroke();
    pastille(c, 540, 600, 'LE SUSPECT ?', '#262d55', backOut(seg(X.k, 2.4, 2.8)), -.03, 44);
    if (X.k > 4) { c.save(); c.globalAlpha = .45 + .45 * Math.sin(X.t * 5); pastille(c, 890, 730, 'à l\'aide', '#d02a40', backOut(seg(X.k, 4, 4.4)), .06, 40); c.restore(); }
  },
  18(c, X) { // Pygmalion : le même élève, deux regards
    const k = easeOut(seg(X.k, .1, .5)), g = easeInOut(seg(X.k, 2.6, 5.2)); trait(c, 6, '#b9b2a4'); c.setLineDash([16, 14]); c.beginPath(); c.moveTo(540, 540); c.lineTo(540, 970); c.stroke(); c.setLineDash([]);
    silhouette(c, 290, 900, (1.45 - .4 * g) * k, '#7a7290'); if (X.k > 1.6) { c.fillStyle = '#d02a40'; c.beginPath(); c.arc(290, 900 - 100 * (1.45 - .4 * g), 17 * backOut(seg(X.k, 1.6, 1.9)), 0, 7); c.fill(); trait(c, 4); c.stroke(); }   // nez de clown
    if (g > .2) for (let i = 0; i < 10; i++) { const a = X.t * .5 + i * .628; c.fillStyle = i % 2 ? '#ffd25a' : '#ffb03a'; c.save(); c.globalAlpha = g; c.translate(790 + Math.cos(a) * 190, 790 + Math.sin(a) * 150); c.rotate(a); c.fillRect(-9, -9, 18, 18); c.restore(); }
    silhouette(c, 790, 900, (1.45 + .35 * g) * k, '#262d55'); pastille(c, 290, 580, '« un clown »', '#7a7290', backOut(seg(X.k, 1, 1.4)), -.05, 44); pastille(c, 790, 565, '« tu peux y arriver »', '#2a8a5a', backOut(seg(X.k, 2, 2.4)), .03, 38);
  },
  24(c, X) { // normalisation du danger : à chaque « ça passe », le panneau s'efface… et le danger reste
    const n = 5, T = Math.max(.7, (X.d - 3.4) / n), fait = clamp((X.k - 1) / T, 0, n), fin = X.k > 1 + n * T + .3, vu = fin ? 1 : 1 - .17 * Math.floor(fait), k = backOut(seg(X.k, .1, .5)); c.save(); c.translate(540 + (fin && X.k < 1.8 + n * T ? Math.sin(X.t * 60) * 9 : 0), 690); c.scale(k, k); c.globalAlpha = Math.max(.12, vu);
    c.fillStyle = fin ? '#d02a40' : '#ffd25a'; c.lineJoin = 'round'; trait(c, 12); c.beginPath(); c.moveTo(0, -160); c.lineTo(180, 130); c.lineTo(-180, 130); c.closePath(); c.fill(); c.stroke(); c.fillStyle = fin ? '#fff' : ENCRE; c.font = '900 200px "Inter"'; c.textAlign = 'center'; c.fillText('!', 0, 105); c.restore();
    for (let i = 0; i <= n; i++) { const x = 165 + i * 150, ok = i < n && fait > i + .2; c.fillStyle = '#fff'; c.beginPath(); c.roundRect(x - 56, 855, 112, 112, 18); c.fill(); trait(c, 5); c.stroke(); c.font = '900 76px "Inter"'; c.textAlign = 'center'; if (ok) { c.fillStyle = '#2e9a52'; c.fillText('✓', x, 938); } if (i === n && fin) { c.fillStyle = '#d02a40'; c.fillText('✗', x, 938); } }
  },
};
function toileAraignee(c, cx, cy, k, col) { // toile d'araignée qui se tisse (saison 2)
  c.save(); c.strokeStyle = col; c.lineWidth = 3; const n = 14, R = 1400;
  c.beginPath(); for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 + .2; c.moveTo(cx, cy); c.lineTo(cx + Math.cos(a) * R * Math.min(1, k * 2), cy + Math.sin(a) * R * Math.min(1, k * 2)); } c.stroke();
  const tours = Math.floor(12 * k); for (let j = 1; j <= tours; j++) { const r = j * 95; c.beginPath();
    for (let i = 0; i <= n; i++) { const a = i / n * Math.PI * 2 + .2, a0 = (i - .5) / n * Math.PI * 2 + .2, x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r; i ? c.quadraticCurveTo(cx + Math.cos(a0) * r * .9, cy + Math.sin(a0) * r * .9, x, y) : c.moveTo(x, y); } c.stroke(); }
  c.restore();
}
function avatar(c, nom, expr, x, y, r, t) { c.save(); c.beginPath(); c.arc(x, y, r, 0, 7); c.fillStyle = '#f6d0e0'; c.fill(); c.clip(); c.translate(x, y + r * .25); c.scale(r / 300, r / 300); tete(c, etat(nom, expr, t)); c.restore(); trait(c, 4, '#ff6ab8'); c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke(); }

const PLANS = {
  scene(c, X) { dessineScene(c, X.plan, X); vignette(c, .3); },
  // une photo tendue vers la caméra (scène miniature dans un cadre de polaroïd)
  photo(c, X) {
    const p = X.plan;
    decorFlou(c, p.fond || 'pont', X.t, 14); c.fillStyle = 'rgba(10,8,25,.45)'; c.fillRect(0, 0, W, H);
    const a = easeOut(seg(X.k, 0, .6)), z = lerp(.6, 1, a) * lerp(1, 1.12, easeInOut(seg(X.k, .6, X.d)));
    c.save(); c.translate(540, 900 + (1 - a) * 700); c.rotate(lerp(-.25, -.05, a)); c.scale(z, z);
    c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 40; c.fillStyle = '#f6f1e6'; c.fillRect(-400, -470, 800, 900); c.shadowBlur = 0;
    c.save(); c.beginPath(); c.rect(-360, -430, 720, 680); c.clip(); c.translate(-540, -960 - 90); c.translate(0, 0);
    c.save(); c.translate(540, 960); c.scale(.72, .72); c.translate(-540, -960);
    dessineScene(c, { ...p.scene, voix: null }, { ...X, k: p.figee ?? 1, parle: 0 }, true); c.restore();
    c.fillStyle = 'rgba(255,200,120,.12)'; c.fillRect(0, 0, W * 2, H * 2); c.restore();
    c.font = '600 48px "Comic Sans MS", cursive'; c.fillStyle = '#2a2a3a'; c.textAlign = 'center'; c.fillText(p.legende || '', 0, 360);
    c.restore();
    if (X.k > (p.choc ?? 1.2)) { c.globalAlpha = seg(X.k, p.choc ?? 1.2, (p.choc ?? 1.2) + .3); onomato(c, 'ドン', 900, 300, 120, .1, '#fff', ENCRE); c.globalAlpha = 1; }
    vignette(c, .55);
  },
  // planche manga : chaque case est une mini-scène animée
  planche(c, X) {
    const p = X.plan;
    c.fillStyle = '#f3efe6'; c.fillRect(0, 0, W, H); trame(c, .06);
    for (const k of p.cases) {
      const ap = easeOut(seg(X.k, k.debut || 0, (k.debut || 0) + .3)); if (ap <= 0) continue;
      const pts = k.poly, cxp = pts.reduce((u, q) => u + q[0], 0) / pts.length, cyp = pts.reduce((u, q) => u + q[1], 0) / pts.length;
      c.save(); c.translate((k.dx || 0) * (1 - ap) * 1100, (k.dy || 0) * (1 - ap) * 900);
      poly(c, pts); c.save(); c.clip();
      c.translate(cxp - 540, cyp - 960);
      dessineScene(c, { ...p, ...k.scene, voix: p.voix, objets: k.scene.objets }, X, true);
      if (k.nb) { c.globalCompositeOperation = 'saturation'; c.fillStyle = '#000'; c.fillRect(-500, -500, W + 1000, H + 1000); c.globalCompositeOperation = 'source-over'; trame(c, .1, -500, -500, W + 1000, H + 1000); }
      if (k.vitesse) lignesVitesse(c, X.t, 5, 'rgba(255,255,255,.5)');
      if (k.focus) lignesFocus(c, 540, 960, 380, 120, 1 + Math.floor(X.t * 15) % 3, 'rgba(0,0,0,.7)');
      c.restore();
      poly(c, pts); trait(c, 10); c.stroke(); c.restore();
      if (k.onomato) { c.globalAlpha = ap; onomato(c, k.onomato, (k.onomato_xy || [880, pts[0][1] + 160])[0], (k.onomato_xy || [880, pts[0][1] + 160])[1], 100, -.1, '#fff', ENCRE); c.globalAlpha = 1; }
    }
  },
  toitLarge(c, X, nuit = false) {
    const zoom = lerp(1, 1.16, easeInOut(seg(X.k, 0, X.d)));
    const dec = nuit ? 'toitNuit' : 'toit';
    DECORS[dec](c, X.t, { zoom });
    couche(c, X.t, zoom, 1, () => silhouetteDos(c, X.t, 560, 1562, 1.05, nuit ? { vent: .5, liseret: '#7080ff' } : {}));
    if (!nuit) petales(c, X.t, 34, 5); else pluieLumiere(c, X.t, 10, 3, 'rgba(150,170,255,.2)');
    c.fillStyle = '#000'; c.fillRect(0, 0, W, 150); c.fillRect(0, H - 150, W, 150);
  },
  toitNuitLarge(c, X) { PLANS.toitLarge(c, X, true); },

  gros(c, X) {
    const p = X.plan, ecl = ECLAIRAGE[p.decor] || [0, '255,255,255', 0];
    const v = cadrageGros(p, X), u = v.u;
    c.save();
    if (p.effet === 'focus' || p.final) secousse(c, 2 + 6 * seg(X.k, 0, X.d), X.t);
    // caméra « à l'épaule » : légère dérive permanente
    const hx = bruit(X.t * .7, 11) * 6, hy = bruit(X.t * .6, 23) * 5;
    c.translate(540, 960); c.rotate(v.roulis + bruit(X.t * .4, 5) * .004); c.scale(v.z, v.z); c.translate(-540 + v.cx + hx, -960 + v.cy + hy);
    // décor en parallaxe (bouge moins vite que le perso)
    c.save(); c.translate(-v.cx * .6, -v.cy * .5); c.translate(540, 960); c.scale(1 + (v.z - 1) * -.4, 1 + (v.z - 1) * -.4); c.translate(-540, -960);
    decorFlou(c, p.decor, X.t, v.flou); c.restore();
    if (p.effet === 'focus') lignesFocus(c, v.px, v.py - 220, 520, 160, 1 + Math.floor(X.t * 15) % 3, p.decor.includes('Nuit') ? 'rgba(160,170,255,.35)' : 'rgba(30,5,20,.55)');
    if (p.effet === 'vitesse') lignesVitesse(c, X.t, 3, 'rgba(255,255,255,.35)');
    if (p.effet === 'ombre') { c.fillStyle = 'rgba(10,5,30,.45)'; c.fillRect(-200, -200, W + 400, H + 400); }
    let y = v.py;
    if (p.entree === 'saut') y += (1 - backOut(seg(X.k, 0, .45))) * 800;
    const extra = { vent: ecl[2], lumiere: ecl[0], lumiereCol: ecl[1], parle: X.parle, tourne: v.tourne, regard: v.regard };
    if (!extra.regard) delete extra.regard;
    if (p.final) { extra.lueur = seg(X.k, X.d - 1.6, X.d - 1.2); }
    const g = gesteAuto(p, X); if (g) extra.geste = g;
    avecCrayon(c, X.t, c => dessinePerso(c, p.perso, p.expr, v.px, y, v.s, deux(X.t), extra));
    premierPlan(c, p, X, v);
    if (p.effet === 'etoiles') etincelles(c, X.t, 14, 5, '#fff6b0');
    if (p.effet === 'larmes') { c.fillStyle = 'rgba(40,60,140,.18)'; c.fillRect(-200, -200, W + 400, H + 400); }
    c.restore();
    if (p.effet === 'ombre') vignette(c, .75, '10,5,30');
    if (p.onomato) { const a = seg(X.k, .4, .8); c.globalAlpha = a; onomato(c, p.onomato, 120, 640 + Math.sin(X.t * 30) * 5, 110, -.08, '#5a1a7a', '#fff', true); onomato(c, p.onomato, 960, 1150 + Math.cos(X.t * 30) * 5, 110, .08, '#5a1a7a', '#fff', true); c.globalAlpha = 1; }
    vignette(c, .35);
  },

  duo(c, X) {
    const p = X.plan, ecl = ECLAIRAGE[p.decor] || [0, '255,255,255', 0];
    const qui = p.voix && p.voix.perso;
    const [g, gE] = p.gauche, [d, dE] = p.droite;
    // la caméra glisse vers celui qui parle et resserre
    const cible = qui === g ? 300 : qui === d ? 790 : 540;
    const m = easeInOut(seg(X.k, .2, Math.min(2.2, X.d)));
    const cx = lerp(0, (540 - cible) * .45, m), z = lerp(1.02, 1.16, m);
    const hx = bruit(X.t * .7, 11) * 5, hy = bruit(X.t * .6, 23) * 4;
    c.save(); c.translate(540, 1000); c.scale(z, z); c.translate(-540 + cx + hx, -1000 + hy);
    c.save(); c.translate(-cx * .6, 0); decorFlou(c, p.decor, X.t, 7); c.restore();
    const base = { vent: ecl[2] * .5, lumiere: ecl[0], lumiereCol: ecl[1] };
    const gg = qui === g ? gesteAuto({ ...p, perso: g, expr: gE }, X, -1) : null, gd = qui === d ? gesteAuto({ ...p, perso: d, expr: dE }, X, 1) : null;
    // celui qui écoute recule un peu dans le flou
    const ecoute = n => qui && qui !== n ? m : 0;
    avecCrayon(c, X.t, c => {
    c.save(); c.filter = `blur(${ecoute(g) * 2.5}px)`;
    dessinePerso(c, g, gE, 300 - ecoute(g) * 30, 1150, 1.05 - ecoute(g) * .05, X.t, { ...base, tourne: .45, regard: [.5, 0], parle: qui === g ? X.parle : 0, geste: gg });
    c.filter = `blur(${ecoute(d) * 2.5}px)`;
    dessinePerso(c, d, dE, 790 + ecoute(d) * 30, 1180, 1.05 - ecoute(d) * .05, X.t + 1.3, { ...base, tourne: -.45, regard: [-.5, 0], parle: qui === d ? X.parle : 0, geste: gd });
    c.restore();
    });
    c.restore();
    vignette(c, .35);
  },

  seminaireLarge(c, X) {
    const z = lerp(1, 1.12, easeInOut(seg(X.k, 0, X.d)));
    c.save(); c.translate(540, 1100); c.scale(z, z); c.translate(-540, -1100);
    DECORS.seminaire(c, X.t);
    dessinePerso(c, 'VICTOR', 'charme', 540, 1110, .42, X.t, { lumiere: .5, lumiereCol: '255,205,120', parle: .3 * Math.abs(Math.sin(X.t * 7)) });
    c.fillStyle = '#2a1840'; poly(c, [[400, 1240], [680, 1240], [650, 1480], [430, 1480]]); c.fill(); trait(c, 5); c.stroke();
    c.fillStyle = '#ffd25a'; c.beginPath(); c.arc(540, 1320, 26, 0, 7); c.fill();
    const rangs = [[1640, .8, '#1c1030'], [1800, 1.0, '#120a22'], [1990, 1.25, '#07040f']];
    rangs.forEach(([y, s, col], i) => { for (let x = -60 + i * 40; x < W + 100; x += 190 * s) silhouettePublic(c, x, y + Math.sin(X.t * 3 + x) * 4, s, (x * 7 + i) | 0, col); });
    silhouettePublic(c, 380, 1990, 1.25, 3, '#07040f', { pointes: true, echarpe: '#7a1020' });
    silhouettePublic(c, 680, 2000, 1.25, 4, '#07040f', { casquette: true });
    c.restore();
    onomato(c, 'ザワ', 860, 520, 110, .12, '#fff', ENCRE); onomato(c, 'ザワ', 200, 760, 90, -.1, '#fff', ENCRE);
  },

  foule(c, X) {
    decorFlou(c, 'seminaire', X.t, 10);
    c.fillStyle = 'rgba(10,5,25,.45)'; c.fillRect(0, 0, W, H);
    c.save(); c.globalCompositeOperation = 'lighter';
    const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, 'rgba(255,230,170,.5)'); g.addColorStop(1, 'rgba(255,230,170,.05)');
    c.fillStyle = g; c.beginPath(); c.moveTo(500, -20); c.lineTo(580, -20); c.lineTo(900, H); c.lineTo(180, H); c.fill(); c.restore();
    const leve = backOut(seg(X.k, 0, .5));
    personnage(c, 'DURAND', 'excite', 540, 2020 + (1 - leve) * 300, 1.08, X.t, melangePose(POSES.repos(), POSES.brasLeves(), seg(X.k, .3, .7)), { lumiere: .4, lumiereCol: '255,220,150', parle: X.parle, tourne: 0 });
    const ap = X.k > 1.0;
    for (const [x, y, s] of [[90, 1700, 1.3], [300, 1820, 1.4], [800, 1820, 1.4], [1000, 1700, 1.3], [-40, 1500, 1.1], [1120, 1500, 1.1]]) {
      silhouettePublic(c, x, y + 120, s, x | 0, '#0a0614');
      if (ap) mains(c, x + 20, y - 240 * s * .6, s * .8, X.t, x, '#2a1a3a');
    }
    if (ap) { onomato(c, 'パチパチ', 250, 520, 90, -.15, '#fff', ENCRE); onomato(c, 'パチパチ', 830, 700, 90, .12, '#fff', ENCRE); }
  },

  cases(c, X) {
    cadreCases(c, X, [
      { poly: CASES3[0], debut: 0, dx: -1, dessin: e => {
        e.fillStyle = PERSOS.RAYAN.peau; e.fillRect(0, 0, W, H);
        e.save(); e.translate(540, 520); e.scale(5, 5); e.translate(-72, -30);
        tete(e, etat('RAYAN', 'ebloui', X.t, { lumiere: 0, lueur: 0, cligne: false })); e.restore();
        e.save(); e.globalCompositeOperation = 'lighter'; const g = e.createRadialGradient(560, 520, 10, 560, 520, 420); g.addColorStop(0, 'rgba(255,210,120,.45)'); g.addColorStop(1, 'rgba(255,200,100,0)'); e.fillStyle = g; e.fillRect(0, 0, W, H); e.restore();
      } },
      { poly: CASES3[1], debut: .5, dx: 1, dessin: e => enNB(e, f => {
        f.fillStyle = '#fff'; f.fillRect(0, 0, W, H); trame(f, .3);
        lignesFocus(f, 540, 1040, 200, 90, 6, 'rgba(0,0,0,.6)');
        for (let i = 0; i < 6; i++) mains(f, 160 + i * 160, 1060 + (i % 2) * 90, 1.1, X.t, i * 1.3);
        onomato(f, 'パチパチ', 820, 900, 100, .1, '#000', '#fff');
      }) },
      { poly: CASES3[2], debut: 1.0, dx: -1, dessin: e => enNB(e, f => {
        f.fillStyle = '#ddd'; f.fillRect(0, 0, W, H); lignesVitesse(f, X.t, 5, 'rgba(0,0,0,.35)');
        f.save(); f.translate(540, 1500); f.scale(.72, .72); buste(f, etat('YANIS', 'excite', X.t, { parle: 0 })); f.restore();
        mains(f, 820, 1640, 1.2, X.t, 0, '#f0c8a8');
        trame(f, .2, 0, 1300, W, 500);
      }, 'grayscale(1) contrast(1.5)') },
    ]);
  },

  signature(c, X) {
    cadreCases(c, X, [
      { poly: [[40, 160], [1040, 160], [1040, 820], [40, 900]], debut: 0, dx: 1, dessin: e => enNB(e, f => {
        f.fillStyle = '#eee'; f.fillRect(0, 0, W, H); trame(f, .25);
        f.save(); secousse(f, 3, X.t); f.translate(540, 560); f.scale(1.25, 1.25);
        tete(f, etat('RAYAN', 'inquiet', X.t, { sueur: 1, regard: [0, .6] })); f.restore();
        lignesVitesse(f, X.t, 8, 'rgba(0,0,0,.25)', true);
        onomato(f, 'ドキ', 880, 300, 120, .15, '#000', '#fff'); onomato(f, 'ドキ', 190, 760, 90, -.15, '#000', '#fff');
      }) },
      { poly: [[40, 940], [1040, 860], [1040, 1760], [40, 1760]], debut: .6, dx: -1, dessin: e => {
        e.fillStyle = '#2a1e3a'; e.fillRect(0, 0, W, H);
        e.save(); e.translate(540, 1330); e.rotate(-.06);
        e.fillStyle = '#fbf8f0'; e.fillRect(-380, -380, 760, 820); trait(e, 4, '#998'); e.strokeRect(-380, -380, 760, 820);
        e.fillStyle = '#222'; e.font = '800 34px "Inter", sans-serif'; e.textAlign = 'center'; e.fillText("CONTRAT D'ADHÉSION", 0, -310);
        e.font = '600 26px "Inter", sans-serif'; e.fillStyle = '#7a5a10'; e.fillText('CERCLE INVEST — Programme Élite', 0, -268);
        e.fillStyle = '#bbb'; for (let i = 0; i < 9; i++) e.fillRect(-320, -220 + i * 34, 640 - (i % 3) * 90, 10);
        e.fillStyle = '#fff3c0'; e.fillRect(-330, 100, 660, 70); e.fillStyle = '#111'; e.font = '800 40px "Inter", sans-serif'; e.fillText('Montant : 18 000 €', 0, 150);
        trait(e, 3, '#444'); e.beginPath(); e.moveTo(-60, 330); e.lineTo(320, 330); e.stroke(); e.font = '500 22px "Inter"'; e.fillStyle = '#444'; e.textAlign = 'left'; e.fillText('Signature :', -260, 335);
        // signature qui s'écrit
        const sk = seg(X.k, 3.0, 3.9);
        if (sk > 0) { trait(e, 6, '#1a2a8a'); e.beginPath(); const n = Math.floor(sk * 40); for (let i = 0; i <= n; i++) { const u = i / 40; const x = -40 + u * 330, y = 310 + Math.sin(u * 26) * 22 * (1 - u * .5) - u * 10; i ? e.lineTo(x, y) : e.moveTo(x, y); } e.stroke(); }
        // main + stylo
        const mk = easeOut(seg(X.k, 1.4, 2.6)), sx = -40 + sk * 330, sy = 310 + Math.sin(sk * 26) * 22;
        e.save(); e.translate(lerp(600, sx, mk), lerp(700, sy, mk)); e.rotate(-.5);
        e.fillStyle = '#1a1a2a'; e.fillRect(-8, -230, 16, 220); e.fillStyle = '#e0b43a'; e.fillRect(-8, -230, 16, 30); e.beginPath(); e.moveTo(-8, -10); e.lineTo(8, -10); e.lineTo(0, 10); e.fill();
        e.fillStyle = PERSOS.RAYAN.peau; e.beginPath(); e.ellipse(40, -90, 70, 52, .3, 0, 7); e.fill(); trait(e, 5); e.stroke();
        e.beginPath(); e.ellipse(6, -50, 22, 40, .2, 0, 7); e.fill(); e.stroke();
        e.fillStyle = '#2b1624'; e.fillRect(60, -170, 160, 120); e.restore();
        if (X.k > 4.0) { const sc = 1 + 2 * (1 - easeOut(seg(X.k, 4.0, 4.25))); e.save(); e.translate(170, -40); e.rotate(-.25); e.scale(sc, sc); e.globalAlpha = seg(X.k, 4.0, 4.15); e.strokeStyle = '#d02a40'; e.lineWidth = 10; e.strokeRect(-170, -60, 340, 120); e.fillStyle = '#d02a40'; e.font = '900 80px "Inter"'; e.textAlign = 'center'; e.fillText('VALIDÉ', 0, 28); e.restore(); }
        e.restore();
      } },
    ]);
  },

  // une page du carnet noir de Victor : notes manuscrites, une ligne entourée en rouge
  carnet(c, X) {
    const p = X.plan;
    c.fillStyle = '#1a1210'; c.fillRect(0, 0, W, H); trame(c, .08);
    const lp = c.createRadialGradient(540, 900, 100, 540, 900, 1100); lp.addColorStop(0, 'rgba(255,200,120,.25)'); lp.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = lp; c.fillRect(0, 0, W, H);
    const a = easeOut(seg(X.k, 0, .5)), z = lerp(.85, 1, a) * lerp(1, 1.1, easeInOut(seg(X.k, .5, X.d)));
    c.save(); c.translate(540, 980); c.rotate(lerp(.12, -.03, a)); c.scale(z, z);
    c.fillStyle = '#0c0a0c'; c.beginPath(); c.roundRect(-440, -700, 880, 1400, 26); c.fill();
    c.fillStyle = '#f2e8d2'; c.fillRect(-405, -665, 810, 1330); trait(c, 3, 'rgba(0,0,0,.4)'); c.strokeRect(-405, -665, 810, 1330);
    c.strokeStyle = 'rgba(80,110,180,.25)'; c.lineWidth = 2; for (let y = -540; y < 640; y += 70) { c.beginPath(); c.moveTo(-380, y); c.lineTo(380, y); c.stroke(); }
    c.strokeStyle = 'rgba(200,60,60,.35)'; c.beginPath(); c.moveTo(-300, -665); c.lineTo(-300, 665); c.stroke();
    c.fillStyle = '#c02030'; c.fillRect(300, -700, 40, 260);
    c.fillStyle = '#1a1a2a'; c.textAlign = 'left'; c.font = '700 58px "Comic Sans MS", cursive'; c.fillText(p.titre || '', -270, -575);
    const L = p.lignes || [];
    L.forEach((l, i) => {
      const deb = .6 + i * (X.d - 2.2) / L.length, f = seg(X.k, deb, deb + .7); if (f <= 0) return;
      const y = -450 + i * 140; c.font = '600 46px "Comic Sans MS", cursive'; c.fillStyle = '#1a1a2a';
      const txt = l.slice(0, Math.ceil(l.length * f)); let yy = y;
      for (const ll of decoupeLignes(c, txt, 640)) { c.fillText(ll, -270, yy); yy += 56; }
      if (i === p.entoure && X.k > deb + .9) {
        const e = easeOut(seg(X.k, deb + .9, deb + 1.5)), w = Math.min(680, c.measureText(l).width) + 60;
        trait(c, 8, '#d02a40'); c.beginPath(); c.ellipse(-270 + w / 2 - 30, y - 14 + (yy - y - 56) / 2, w / 2 + 10, 50 + (yy - y - 56) / 2, -.03, -1, -1 + e * 6.6); c.stroke();
      }
    });
    c.restore();
    if (p.onomato && X.k > (p.onomato_a ?? X.d - 1.6)) { c.globalAlpha = seg(X.k, p.onomato_a ?? X.d - 1.6, (p.onomato_a ?? X.d - 1.6) + .3); onomato(c, p.onomato, 900, 260, 110, .1, '#fff', ENCRE); c.globalAlpha = 1; }
    vignette(c, .7);
  },

  // liste de contacts : le doigt efface les noms un par un, il n'en reste qu'un ; le dernier effacé fait hésiter
  contacts(c, X) {
    const p = X.plan, k = X.k, N = p.noms || [], n = N.length, H0 = p.temps || N.map((_, i) => X.d * (.17 + .15 * i + (i === n - 1 ? .08 : 0)));
    decorFlou(c, p.fond || 'chambre', X.t, 14); c.fillStyle = 'rgba(10,5,25,.6)'; c.fillRect(0, 0, W, H);
    const z = lerp(1, 1.1, easeInOut(seg(k, 0, X.d))); c.save(); c.translate(540, 960); c.scale(z, z); c.rotate(-.015); c.translate(-540, -960);
    c.fillStyle = '#0a0a10'; c.beginPath(); c.roundRect(170, 220, 740, 1440, 76); c.fill(); trait(c, 6, '#e0408a'); c.stroke(); c.save(); c.beginPath(); c.roundRect(194, 246, 692, 1388, 56); c.clip(); c.fillStyle = '#17101f'; c.fillRect(194, 246, 692, 1388);
    c.fillStyle = '#fff'; c.font = '900 60px "Inter"'; c.textAlign = 'left'; c.fillText('Contacts', 240, 400); c.fillStyle = '#ff8ac8'; c.font = '600 34px "Inter"'; const reste = n - H0.filter(t => k >= t).length + 1; c.fillText(`${reste} contact${reste > 1 ? 's' : ''}`, 240, 455);
    let y = 540; const ligne = (nom, y, dx, a, rose) => { c.save(); c.globalAlpha = a; c.translate(dx, 0); c.fillStyle = rose ? '#5a1f42' : '#2a2036'; c.beginPath(); c.roundRect(224, y, 632, 170, 30); c.fill(); if (rose) { trait(c, 5, '#ff6ab8'); c.stroke(); }
      c.fillStyle = rose ? '#ff6ab8' : '#6a5f86'; c.beginPath(); c.arc(316, y + 85, 52, 0, 7); c.fill(); c.fillStyle = '#fff'; c.font = '900 48px "Inter"'; c.textAlign = 'center'; c.fillText(nom[0], 316, y + 102); c.textAlign = 'left'; c.font = '700 48px "Inter"'; c.fillText(nom, 400, y + 102); c.restore(); };
    N.forEach((nom, i) => { const t = H0[i], g = easeInOut(seg(k, t - .55, t)), v = easeOut(seg(k, t, t + .3)); if (v >= 1) return;
      c.save(); c.globalAlpha = 1 - v; c.fillStyle = '#d02a40'; c.beginPath(); c.roundRect(224, y, 632, 170, 30); c.fill(); c.fillStyle = '#fff'; c.font = '800 38px "Inter"'; c.textAlign = 'right'; if (g > .15) c.fillText('Supprimer', 830, y + 98); c.restore();
      const hes = i === n - 1 ? Math.sin(X.t * 22) * 5 * seg(k, H0[i - 1] + .5, t - .5) * (1 - g) : 0; ligne(nom, y, -230 * g - 700 * v + hes, 1 - v);
      if (g > 0 && !v) { c.fillStyle = 'rgba(255,255,255,.45)'; c.beginPath(); c.arc(760 - 230 * g, y + 95, 46, 0, 7); c.fill(); } y += 200 * (1 - v); });
    ligne(p.reste || '', y, 0, 1, true); c.restore(); c.restore();
    const fin = seg(k, H0[n - 1] + .5, H0[n - 1] + 1.1); if (fin > 0) { c.save(); c.globalAlpha = fin; toileAraignee(c, 540, 700, fin, 'rgba(255,120,200,.4)'); c.restore(); } vignette(c, .65);
  },

  // faux diplôme : tout a l'air officiel… jusqu'à ce qu'on lise qui l'a délivré
  diplome(c, X) {
    const p = X.plan, k = X.k, a = easeOut(seg(k, 0, .5)), t1 = X.d * .5, t2 = X.d * .68, zoom = easeInOut(seg(k, t1 - .4, t1 + .4)), z = lerp(.9, 1, a) * lerp(1, 1.22, zoom);
    const f = c.createRadialGradient(540, 900, 100, 540, 900, 1200); f.addColorStop(0, '#2c3350'); f.addColorStop(1, '#090a14'); c.fillStyle = f; c.fillRect(0, 0, W, H);
    c.save(); c.translate(540 + 30 * zoom, 900 - 200 * zoom); c.rotate(lerp(.1, -.02, a) * (1 - zoom * .6)); c.scale(z, z); c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 50; c.fillStyle = '#fbf6e8'; c.fillRect(-460, -350, 920, 720); c.shadowBlur = 0;
    trait(c, 10, '#c9a24a'); c.strokeRect(-430, -320, 860, 660); trait(c, 3, '#c9a24a'); c.strokeRect(-412, -302, 824, 624); c.textAlign = 'center'; c.fillStyle = '#3a2f1a';
    c.font = '700 64px "Georgia", serif'; c.fillText('CERTIFICAT', 0, -205); c.font = 'italic 34px "Georgia", serif'; c.fillText('est décerné à', 0, -140); c.font = 'italic 700 84px "Georgia", serif'; c.fillStyle = '#b02868'; c.fillText(p.nom || '', 0, -40); c.fillStyle = '#3a2f1a'; c.font = '700 46px "Georgia", serif'; c.fillText('« ' + (p.titre_ || '') + ' »', 0, 40);
    c.textAlign = 'left'; c.font = '30px "Georgia", serif'; c.fillText('Délivré par :', -370, 150); c.font = '700 38px "Georgia", serif'; c.fillText(p.par || '', -370, 196); c.font = '30px "Georgia", serif'; c.fillText('Directrice :', -370, 250); c.font = 'italic 700 42px "Georgia", serif'; c.fillText(p.directrice || '', -190, 252);
    c.save(); c.translate(290, 190); c.rotate(.15); c.fillStyle = '#d8ac3c'; c.beginPath(); for (let i = 0; i < 40; i++) { const r = i % 2 ? 92 : 80, q = i / 40 * Math.PI * 2; c.lineTo(Math.cos(q) * r, Math.sin(q) * r); } c.fill(); trait(c, 4, '#a07a20'); c.beginPath(); c.arc(0, 0, 64, 0, 7); c.stroke(); coeur(c, 0, 2, 38, '#fff2c8'); c.restore();
    const cercle = (x, y, rx, ry, t) => { const e = easeOut(seg(k, t, t + .5)); if (e > 0) { trait(c, 9, '#d02a40'); c.beginPath(); c.ellipse(x, y, rx, ry, -.03, -1, -1 + e * 6.5); c.stroke(); } }; cercle(-222, 182, 170, 42, t1); cercle(-40, 238, 180, 40, t2); cercle(0, -66, 330, 72, t2 + .35); c.restore();
    const u = seg(k, t2 + .7, t2 + 1); if (u > 0) { c.save(); c.translate(540, 1330); c.rotate(-.08); const q = lerp(2.4, 1, easeOut(u)); c.scale(q, q); c.globalAlpha = u; c.strokeStyle = '#d02a40'; c.lineWidth = 12; c.strokeRect(-330, -80, 660, 160); c.fillStyle = '#d02a40'; c.font = '900 96px "Inter"'; c.textAlign = 'center'; c.fillText('BIDON', 0, 34); c.restore(); }
    vignette(c, .55);
  },

  // la chaîne de Rayan et Yanis : les commentaires tombent, le compteur s'effondre ; le dernier message fait plus mal que les autres
  chaine(c, X) {
    const p = X.plan, k = X.k, L = p.avis || [], n = L.length, pas = X.d * .6 / n, [a0, a1] = p.abonnes || [1, 0], ab = Math.round(lerp(a0, a1, easeInOut(seg(k, .5, X.d * .8)))), z = lerp(1, 1.08, easeInOut(seg(k, 0, X.d)));
    decorFlou(c, p.fond || 'rue', X.t, 14); c.fillStyle = 'rgba(8,8,20,.62)'; c.fillRect(0, 0, W, H); c.save(); c.translate(540, 960); c.scale(z, z); c.rotate(.015); c.translate(-540, -960);
    c.fillStyle = '#0a0a10'; c.beginPath(); c.roundRect(170, 200, 740, 1440, 76); c.fill(); trait(c, 6, '#333'); c.stroke(); c.save(); c.beginPath(); c.roundRect(194, 226, 692, 1388, 56); c.clip(); c.fillStyle = '#12141f'; c.fillRect(194, 226, 692, 1388);
    const g = c.createLinearGradient(0, 226, 0, 520); g.addColorStop(0, '#d0702a'); g.addColorStop(1, '#7a2438'); c.fillStyle = g; c.fillRect(194, 226, 692, 240); avatar(c, 'RAYAN', 'joie', 480, 466, 84, X.t); avatar(c, 'YANIS', 'joie', 610, 466, 84, X.t);
    c.textAlign = 'center'; c.fillStyle = '#fff'; c.font = '900 48px "Inter"'; c.fillText(p.compte || '', 540, 620); c.fillStyle = '#ff5a6e'; c.font = '900 72px "Inter"'; c.fillText(ab.toLocaleString('fr-FR'), 540, 706); c.fillStyle = '#c0c4d8'; c.font = '600 32px "Inter"'; c.fillText('abonnés', 540, 750);
    if (Math.floor(X.t * 5) % 2 && k > .5 && k < X.d * .8) { c.fillStyle = '#ff5a6e'; c.font = '900 56px "Inter"'; c.fillText('▼', 790, 700); }
    L.forEach(([qui, txt], i) => { const t = .7 + i * pas, e = backOut(seg(k, t, t + .3)); if (e <= 0) return; const der = i === n - 1, y = 800 + i * 186; c.save(); c.translate(540, y + 78); c.scale(e, e); c.translate(-540, -y - 78);
      c.fillStyle = der ? '#5a1f42' : '#22263a'; c.beginPath(); c.roundRect(230, y, 620, 160, 26); c.fill(); if (der) { trait(c, 5, '#ff6ab8'); c.stroke(); } c.textAlign = 'left'; c.fillStyle = der ? '#ff9ad0' : '#8a90b8'; c.font = '700 32px "Inter"'; c.fillText(qui, 264, y + 56); c.fillStyle = '#fff'; c.font = '700 40px "Inter"'; c.fillText(txt, 264, y + 114); c.restore(); });
    c.restore(); c.restore(); vignette(c, .6);
  },

  // petite carte cadeau rose, écrite à la main ; la signature arrive en dernier et la toile apparaît
  carte(c, X) {
    const p = X.plan, a = easeOut(seg(X.k, 0, .5)), z = lerp(.8, 1, a) * lerp(1, 1.1, easeInOut(seg(X.k, .5, X.d))), L = p.lignes || [], fs = X.d * .55, sg = seg(X.k, fs, fs + .35);
    const f = c.createRadialGradient(540, 900, 100, 540, 900, 1200); f.addColorStop(0, '#5a2348'); f.addColorStop(1, '#12060f'); c.fillStyle = f; c.fillRect(0, 0, W, H);
    c.save(); c.translate(540, 920 + (1 - a) * 500); c.rotate(lerp(.2, -.05, a)); c.scale(z, z);
    c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 50; c.fillStyle = '#ffe3ef'; c.beginPath(); c.roundRect(-430, -430, 860, 860, 34); c.fill(); c.shadowBlur = 0;
    c.save(); c.beginPath(); c.roundRect(-430, -430, 860, 860, 34); c.clip(); toileAraignee(c, 430, -430, seg(X.k, fs, fs + 1.2), 'rgba(200,40,120,.38)'); c.restore();
    trait(c, 6, '#e0408a'); c.beginPath(); c.roundRect(-400, -400, 800, 800, 22); c.stroke(); c.textAlign = 'center'; c.fillStyle = '#b02868'; c.font = 'italic 700 84px "Comic Sans MS", cursive'; c.fillText(p.titre || '', -30, -240); coeur(c, 230, -268, 44, '#ff3b7a');
    c.fillStyle = '#3a1a2c'; c.font = '600 88px "Comic Sans MS", cursive'; L.forEach((l, i) => { const d = .45 + i * (fs - .5) / Math.max(1, L.length); c.fillText(l.slice(0, Math.ceil(l.length * seg(X.k, d, d + .5))), 0, -50 + i * 120); });
    if (sg > 0) { c.save(); c.translate(210, 300); c.scale(lerp(2.2, 1, easeOut(sg)), lerp(2.2, 1, easeOut(sg))); c.globalAlpha = sg; c.rotate(-.1); c.fillStyle = '#d02a40'; c.font = 'italic 900 190px "Comic Sans MS", cursive'; c.fillText(p.signature || '', 0, 0); c.restore(); }
    c.restore(); vignette(c, .6);
  },

  // un réseau social dans un téléphone : vidéo en direct, cœurs, commentaires, compteur d'abonnés
  feed(c, X) {
    const p = X.plan;
    decorFlou(c, p.fond || 'chambre', X.t, 14); c.fillStyle = 'rgba(10,5,25,.55)'; c.fillRect(0, 0, W, H);
    const a = easeOut(seg(X.k, 0, .5)), z = lerp(.8, 1, a) * lerp(1, 1.08, easeInOut(seg(X.k, .5, X.d)));
    c.save(); c.translate(540, 960 + (1 - a) * 400); c.rotate(lerp(.08, -.02, a)); c.scale(z, z); c.translate(-540, -960);
    c.fillStyle = '#0a0a10'; c.beginPath(); c.roundRect(200, 200, 680, 1460, 70); c.fill(); trait(c, 6, '#333'); c.stroke();
    c.save(); c.beginPath(); c.roundRect(224, 226, 632, 1408, 52); c.clip(); c.fillStyle = '#000'; c.fillRect(224, 226, 632, 1408);
    c.save(); c.translate(540, 900); c.scale(.62, .62); c.translate(-540, -960);
    dessineScene(c, { ...p.scene, voix: p.voix ? { perso: p.voix.perso } : null }, X, true); c.restore();
    let g = c.createLinearGradient(0, 226, 0, 460); g.addColorStop(0, 'rgba(0,0,0,.7)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(224, 226, 632, 240);
    g = c.createLinearGradient(0, 1150, 0, 1634); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.85)'); c.fillStyle = g; c.fillRect(224, 1150, 632, 484);
    // en-tête
    avatar(c, p.perso || 'MAELLE', 'joie', 296, 310, 40, X.t);
    c.textAlign = 'left'; c.fillStyle = '#fff'; c.font = '800 34px "Inter"'; c.fillText(p.compte || '@maelle.ardent', 350, 302); c.fillStyle = '#ff6ab8'; c.fillText('✓', 350 + c.measureText(p.compte || '@maelle.ardent').width + 8, 302);
    const [a0, a1] = p.abonnes || [1980000, 2000000], ab = Math.round(lerp(a0, a1, easeInOut(seg(X.k, .3, X.d - .5))));
    c.fillStyle = '#ddd'; c.font = '600 26px "Inter"'; c.fillText(ab.toLocaleString('fr-FR') + ' abonnés', 350, 340);
    c.fillStyle = '#e0245e'; c.beginPath(); c.roundRect(700, 280, 130, 46, 10); c.fill(); c.fillStyle = '#fff'; c.font = '800 26px "Inter"'; c.textAlign = 'center'; c.fillText('● LIVE', 765, 312);
    // icônes à droite
    const lk = Math.round(lerp(p.likes || 84000, (p.likes || 84000) * 1.12, seg(X.k, 0, X.d)));
    c.font = '70px "Inter"'; c.fillStyle = '#ff3b7a'; c.fillText('♥', 800, 1120); c.fillStyle = '#fff'; c.font = '700 26px "Inter"'; c.fillText((lk / 1000).toFixed(1).replace('.', ',') + 'k', 800, 1158);
    c.font = '56px "Inter"'; c.fillText('💬', 800, 1250); c.font = '56px "Inter"'; c.fillText('↗', 800, 1350);
    // cœurs qui montent
    const rh = rng(5); for (let i = 0; i < 16; i++) { const v = .4 + rh() * .6, kk = ((X.t * v * .6 + rh()) % 1), x = 800 + Math.sin(X.t * 2 + i) * 30 - kk * 60, y = 1080 - kk * 600;
      c.globalAlpha = (1 - kk) * .9; c.fillStyle = ['#ff3b7a', '#ff8ac0', '#ffd0e6'][i % 3]; c.font = `${30 + 20 * rh()}px "Inter"`; c.fillText('♥', x, y); } c.globalAlpha = 1;
    // commentaires
    const L = p.commentaires || [], n = L.length;
    L.forEach((txt, i) => {
      const deb = .7 + i * (X.d - 1.4) / Math.max(1, n), k2 = easeOut(seg(X.k, deb, deb + .3)); if (k2 <= 0) return;
      const rang = L.filter((_, j) => j > i && X.k >= .7 + j * (X.d - 1.4) / n).length; if (rang > 3) return;
      const y = (p.basCom || 1470) - rang * 92 + (1 - k2) * 60; c.globalAlpha = k2 * (1 - rang * .2);
      c.fillStyle = 'rgba(0,0,0,.45)'; c.beginPath(); c.roundRect(244, y - 46, 520, 76, 20); c.fill();
      c.textAlign = 'left'; c.fillStyle = '#ffb0d8'; c.font = '700 24px "Inter"'; c.fillText(txt[0], 264, y - 18); c.fillStyle = '#fff'; c.font = '500 28px "Inter"'; c.fillText(txt[1], 264, y + 16); c.globalAlpha = 1;
    });
    c.restore(); c.restore();
    vignette(c, .6);
  },

  // affiche de la saison 2
  affiche(c, X) {
    decorFlou(c, 'studio', X.t, 8); c.fillStyle = 'rgba(12,4,24,.5)'; c.fillRect(0, 0, W, H);
    toileAraignee(c, 540, 620, 1, 'rgba(255,150,220,.2)');
    const z = lerp(1, 1.05, seg(X.k, 0, X.d));
    c.save(); c.translate(540, 700); c.scale(2.0 * z, 2.0 * z); tete(c, etat('MAELLE', 'charme', X.t, { reflet: 1 })); c.restore();
    const g = c.createLinearGradient(0, 900, 0, H); g.addColorStop(0, 'rgba(10,4,20,0)'); g.addColorStop(.35, 'rgba(10,4,20,.92)'); g.addColorStop(1, '#07030e'); c.fillStyle = g; c.fillRect(0, 900, W, H);
    for (const [nom, ex, x, y, s] of [['RAYAN', 'determine', 250, 1160, .62], ['INES', 'ebloui', 830, 1180, .55]]) { c.save(); c.translate(x, y); c.scale(s, s); tete(c, etat(nom, ex, X.t)); c.restore(); }
    const g2 = c.createLinearGradient(0, 1150, 0, 1400); g2.addColorStop(0, 'rgba(7,3,14,0)'); g2.addColorStop(1, '#07030e'); c.fillStyle = g2; c.fillRect(0, 1150, W, 260);
    c.save(); c.translate(540, 1460); c.rotate(-.06); c.fillStyle = '#e0408a'; c.beginPath(); c.moveTo(-620, -90); c.lineTo(620, -110); c.lineTo(600, 100); c.lineTo(-600, 90); c.fill();
    c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.transform(1, 0, -.15, 1, 0, 0);
    c.font = '900 52px "Inter"'; c.lineWidth = 12; c.strokeStyle = '#07030e'; c.strokeText('LE', -330, -95); c.fillStyle = '#fff'; c.fillText('LE', -330, -95);
    c.font = '900 124px "Inter Display", "Inter"'; c.lineWidth = 20; c.strokeText('MANIPULATEUR', 0, 6); c.fillText('MANIPULATEUR', 0, 6); c.restore();
    c.textAlign = 'center'; c.fillStyle = '#ffd0ea'; c.font = '900 64px "Inter"'; c.fillText('SAISON 2 · LA TOILE', 540, 1660);
    c.fillStyle = '#fff'; c.font = 'italic 600 38px "Inter"'; c.fillText('« Elle ne veut pas ton argent.', 540, 1750); c.fillText('Elle veut ta place. »', 540, 1800);
    vignette(c, .5);
  },

  // tableau d'enquête : liège, polaroïds des suspects, ficelles rouges qui se tendent une à une
  enquete(c, X) {
    const p = X.plan, k = X.k;
    c.fillStyle = '#b8864e'; c.fillRect(0, 0, W, H); const r = rng(5); for (let i = 0; i < 900; i++) { c.fillStyle = `rgba(${r() > .5 ? '90,50,20' : '230,190,130'},.35)`; c.fillRect(r() * W, r() * H, 3, 3); }
    c.save(); const z = lerp(1, 1.08, easeInOut(seg(k, 0, X.d))); c.translate(540, 960); c.scale(z, z); c.translate(-540, -960);
    const pos = {}, posI = []; (p.photos || []).forEach(([nom, expr, leg], i) => { const x = 220 + (i % 3) * 320, y = 400 + Math.floor(i / 3) * 560 + (i % 2) * 60; posI.push([x, y]); if (!pos[nom]) pos[nom] = [x, y]; });
    const liens = p.liens || []; liens.forEach(([a, b], i) => { const e = seg(k, .8 + i * .45, 1.2 + i * .45); if (e <= 0 || !pos[a] || !pos[b]) return;
      const [x0, y0] = pos[a], [x1, y1] = pos[b]; trait(c, 5, '#c81e2e'); c.beginPath(); c.moveTo(x0, y0 - 150); c.lineTo(lerp(x0, x1, e), lerp(y0 - 150, y1 - 150, e)); c.stroke(); });
    (p.photos || []).forEach(([nom, expr, leg], i) => { const [x, y] = posI[i], e = backOut(seg(k, .1 + i * .12, .4 + i * .12)); if (e <= 0) return;
      c.save(); c.translate(x, y); c.rotate(((i * 5) % 7 - 3) * .03); c.scale(e, e);
      c.fillStyle = '#f8f6f0'; c.shadowColor = 'rgba(0,0,0,.4)'; c.shadowBlur = 16; c.fillRect(-130, -190, 260, 320); c.shadowBlur = 0;
      c.fillStyle = '#2a2a3a'; c.fillRect(-112, -172, 224, 224); c.restore();
      c.save(); c.translate(x, y); c.rotate(((i * 5) % 7 - 3) * .03); c.scale(e, e); avatar(c, nom, expr, 0, -60, 104, X.t);
      c.fillStyle = '#2a2a3a'; c.font = '600 34px "Comic Sans MS", cursive'; c.textAlign = 'center'; c.fillText(leg || nom, 0, 100);
      if ((p.barres || []).includes(nom) && k > 2.5) { trait(c, 12, 'rgba(200,20,40,.85)'); c.beginPath(); c.moveTo(-120, -170); c.lineTo(120, 110); c.moveTo(120, -170); c.lineTo(-120, 110); c.stroke(); }
      c.fillStyle = '#d02a40'; c.beginPath(); c.arc(0, -190, 14, 0, 7); c.fill(); c.restore(); });
    if (p.centre) { const e = backOut(seg(k, 2.2, 2.6)); c.save(); c.translate(540, 1720); c.scale(e, e); c.rotate(-.05); c.fillStyle = '#fff6a0'; c.fillRect(-300, -80, 600, 160); trait(c, 3); c.strokeRect(-300, -80, 600, 160);
      c.fillStyle = '#c81e2e'; c.font = '900 52px "Comic Sans MS", cursive'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(p.centre, 0, 0); c.restore(); }
    c.restore(); vignette(c, .45);
  },
  technique(c, X) {
    const p = X.plan;
    c.fillStyle = '#f3efe6'; c.fillRect(0, 0, W, H); trame(c, .06);
    lignesFocus(c, 540, 420, 340, 90, 12, 'rgba(0,0,0,.07)');
    const a = easeOut(seg(X.k, 0, .35));
    c.save(); c.translate((1 - a) * -1100, 0); c.fillStyle = '#d02a40'; c.beginPath(); c.moveTo(0, 190); c.lineTo(760, 190); c.lineTo(700, 290); c.lineTo(0, 290); c.fill();
    c.font = '900 56px "Inter", sans-serif'; c.fillStyle = '#fff'; c.textAlign = 'left'; c.fillText(`${p.etiquette || 'TECHNIQUE'} N°${p.numero}`, 60, 262); c.restore();
    const b = backOut(seg(X.k, .2, .55));
    c.save(); c.translate(540, 420); c.scale(b, b); c.rotate(-.04);
    c.font = '900 92px "Inter Display", "Inter", sans-serif'; c.textAlign = 'center'; c.lineJoin = 'round';
    { const lw = c.measureText(p.nom).width; if (lw > 940) c.scale(940 / lw, 940 / lw); }
    c.lineWidth = 18; c.strokeStyle = '#fff'; c.strokeText(p.nom, 0, 0); c.fillStyle = ENCRE; c.fillText(p.nom, 0, 0); c.restore();
    if (p.etiquette === 'PSYCHO' && PSYCHO30[p.numero]) PSYCHO30[p.numero](c, X); else if (p.illustration === 'titres') illustrationTitres(c, X); else if (p.illustration === 'fils') illustrationFils(c, X); else if (p.illustration === 'coeurs') illustrationCoeurs(c, X); else if (p.illustration === 'temoin') illustrationTemoin(c, X); else if (p.illustration === 'mot') illustrationMot(c, X); else if (p.illustration === 'escalier') illustrationEscalier(c, X); else if (p.illustration === 'cadeau') illustrationCadeau(c, X); else if (p.illustration === 'bulles') illustrationBulles(c, X); else if (p.illustration === 'ancre') illustrationAncre(c, X); else if (p.illustration === 'escalade') illustrationEscalade(c, X); else if (p.illustration === 'cadre') illustrationCadre(c, X); else if (p.illustration === 'sablier') illustrationSablier(c, X); else if (p.illustration === 'loupe') illustrationLoupe(c, X); else if (p.illustration === 'toutes') illustrationToutes(c, X); else {
    // illustration : tout le monde lève la main… puis Rayan aussi
    const yb = 860;
    for (let i = 0; i < 7; i++) {
      const x = 130 + i * 137, rayan = i === 3;
      const leve = rayan ? easeOut(seg(X.k, 2.6, 3.0)) : easeOut(seg(X.k, .6 + i * .12, .9 + i * .12));
      c.save(); c.translate(x, yb);
      c.fillStyle = rayan ? '#262d55' : '#3a3346';
      trait(c, 14, c.fillStyle); c.beginPath(); c.moveTo(30, -60); c.lineTo(50 + 10 * leve, -60 - 130 * leve); c.stroke();
      c.beginPath(); c.arc(0, -110, 40, 0, 7); c.fill(); c.beginPath(); c.moveTo(-60, 60); c.quadraticCurveTo(-55, -50, 0, -55); c.quadraticCurveTo(55, -50, 60, 60); c.fill();
      if (rayan) { c.fillStyle = '#d02a40'; c.fillRect(-36, -70, 72, 18); if (X.k < 2.6) onomato(c, '?', 0, -200, 70, 0, '#d02a40', '#fff'); }
      c.restore();
    }
    trait(c, 6, '#d02a40'); c.setLineDash([16, 12]); c.beginPath(); c.moveTo(80, 960); c.lineTo(1000, 960); c.stroke(); c.setLineDash([]);
    }
    // points
    const n = p.points.length;
    p.points.forEach((txt, i) => {
      const deb = 1.0 + i * (X.d - 2) / n, k = easeOut(seg(X.k, deb, deb + .35)); if (k <= 0) return;
      const der = i === n - 1, y = 1000 + i * 168;
      c.save(); c.globalAlpha = k; c.translate((1 - k) * 80, 0);
      c.fillStyle = der ? '#262d55' : '#fff'; c.beginPath(); c.roundRect(70, y, 940, 148, 22); c.fill(); trait(c, 5); c.stroke();
      c.fillStyle = der ? '#ffd25a' : '#d02a40'; c.font = '900 64px "Inter", sans-serif'; c.textAlign = 'center'; c.fillText(der ? '✓' : String(i + 1), 135, y + 96);
      c.fillStyle = der ? '#fff' : ENCRE; c.font = '700 40px "Inter", sans-serif'; c.textAlign = 'left';
      let L = decoupeLignes(c, txt, 800), pasL = 50; if (L.length > 2) { c.font = '700 36px "Inter", sans-serif'; pasL = 42; L = decoupeLignes(c, txt, 800); }   // un long texte reste dans sa case
      L.forEach((l, j) => c.fillText(l, 190, y + 74 + (pasL === 50 ? 14 : 12) - (L.length - 1) * (pasL / 2 - (pasL === 50 ? 1 : 0)) + j * pasL));
      c.restore();
    });
  },

  site404(c, X) {
    c.fillStyle = '#05060c'; c.fillRect(0, 0, W, H);
    const gl = (Math.floor(X.t * 30) % 11 === 0) || (X.k > .3 && X.k < .5);
    const dessin = (e, dx) => {
      e.save(); e.translate(dx, 0);
      e.fillStyle = '#1b1e2a'; e.beginPath(); e.roundRect(60, 200, 960, 1360, 36); e.fill();
      e.fillStyle = '#2a2e40'; e.beginPath(); e.roundRect(60, 200, 960, 110, [36, 36, 0, 0]); e.fill();
      e.fillStyle = '#11131c'; e.beginPath(); e.roundRect(110, 228, 860, 56, 28); e.fill();
      e.fillStyle = '#8a90a8'; e.font = '500 32px "Inter"'; e.textAlign = 'left'; e.fillText('🔒 cercle-invest.fr/mon-compte', 140, 268);
      e.textAlign = 'center'; e.fillStyle = '#e8ecf8'; e.font = '900 260px "Inter Display", "Inter"'; e.fillText('404', 540, 800);
      e.font = '700 52px "Inter"'; e.fillText('Cette page n\'existe plus.', 540, 900);
      e.fillStyle = '#8a90a8'; e.font = '500 36px "Inter"'; e.fillText('Le domaine a été supprimé.', 540, 970);
      e.restore();
    };
    if (gl) { c.save(); c.globalCompositeOperation = 'lighter'; c.globalAlpha = .7; c.filter = 'sepia(1) hue-rotate(-50deg) saturate(6)'; dessin(c, -12); c.filter = 'sepia(1) hue-rotate(150deg) saturate(6)'; dessin(c, 12); c.restore(); }
    else dessin(c, 0);
    if (gl) { const r = rng(Math.floor(X.t * 30)); for (let i = 0; i < 6; i++) { const y = 200 + r() * 1300; c.drawImage(c.canvas, 0, y, W, 30, (r() - .5) * 80, y, W, 30); } }
    const tk = easeOut(seg(X.k, 2.6, 3.0));
    if (tk > 0) { c.save(); c.translate(0, (1 - tk) * 300); c.globalAlpha = tk; c.fillStyle = '#d02a40'; c.beginPath(); c.roundRect(110, 1180, 860, 200, 26); c.fill();
      c.fillStyle = '#fff'; c.font = '800 44px "Inter"'; c.textAlign = 'center'; c.fillText('📞 Appel impossible', 540, 1260); c.font = '500 36px "Inter"'; c.fillText('Le numéro n\'est plus attribué', 540, 1320); c.restore(); }
    // reflet de Rayan dans l'écran
    c.save(); c.globalAlpha = .12; silhouettePublic(c, 540, 1800, 2.6, 2, '#9aa8ff', { pointes: true }); c.restore();
    vignette(c, .7);
  },

  sms(c, X) {
    const p = X.plan;
    DECORS[p.fond || 'chambre'](c, X.t);
    c.save();
    const vib = (X.k > .6 && X.k < 1.0) || (X.k > 1.4 && X.k < 1.8);
    if (vib) c.translate(Math.sin(X.t * 120) * 10, 0);
    const z = lerp(1, 1.08, easeInOut(seg(X.k, 0, X.d))); c.translate(540, 1000); c.scale(z, z); c.translate(-540, -1000);
    c.fillStyle = '#0a0a10'; c.beginPath(); c.roundRect(200, 240, 680, 1380, 70); c.fill(); trait(c, 6, '#333'); c.stroke();
    const ec = c.createLinearGradient(0, 270, 0, 1590); ec.addColorStop(0, '#1c2350'); ec.addColorStop(1, '#3a1a4a');
    c.fillStyle = ec; c.beginPath(); c.roundRect(224, 266, 632, 1328, 52); c.fill();
    c.fillStyle = '#fff'; c.textAlign = 'center'; c.font = '200 150px "Inter"'; c.fillText(p.heure || '23:47', 540, 480);
    c.font = '500 34px "Inter"'; c.fillText(p.date || 'mardi 3 décembre', 540, 540);
    const nk = easeOut(seg(X.k, .6, 1.0));
    if (nk > 0) {
      c.save(); c.translate(0, (1 - nk) * -300); c.globalAlpha = nk;
      c.fillStyle = 'rgba(255,255,255,.92)'; c.beginPath(); c.roundRect(250, 640, 580, 420, 34); c.fill();
      c.fillStyle = '#555'; c.font = '600 28px "Inter"'; c.textAlign = 'left'; c.fillText('MESSAGES · maintenant', 290, 692);
      c.fillStyle = '#111'; c.font = '800 36px "Inter"'; c.fillText(p.expediteur || 'Numéro masqué', 290, 745);
      const txt = p.message, n = Math.floor(txt.length * seg(X.k, 1.2, 3.4));
      c.font = '500 36px "Inter"'; let y = 800;
      for (const l of txt.slice(0, n).split('\n')) { for (const ll of decoupeLignes(c, l, 500)) { c.fillText(ll, 290, y); y += 48; } }
      if (X.k > 3.6) { c.fillStyle = '#d02a40'; c.font = '900 64px "Inter"'; c.textAlign = 'right'; c.globalAlpha = nk * seg(X.k, 3.6, 3.9); c.fillText(p.signature, 790, 1030); }
      c.restore();
    }
    c.restore();
    if (X.k > 3.6 && !p.doux) { c.globalAlpha = seg(X.k, 3.6, 4.0); onomato(c, 'ゴゴゴ', 110, 900, 100, -.08, '#5a1a7a', '#fff', true); onomato(c, 'ゴゴゴ', 970, 1200, 100, .08, '#5a1a7a', '#fff', true); c.globalAlpha = 1; }
    vignette(c, .6);
  },

  titre(c, X) {
    if (EPISODE.serie === '30 JOURS') return titre30(c, X);
    c.fillStyle = '#07050c'; c.fillRect(0, 0, W, H);
    lignesFocus(c, 540, 960, 380, 130, 8, 'rgba(255,255,255,.07)');
    const P_ = X.plan, coul = P_.couleur || '#d02a40';
    if (P_.toile) toileAraignee(c, 540, 470, seg(X.k, 0, 1.2), 'rgba(255,150,220,.16)');
    // yeux dorés de Victor dans l'ombre (ou ceux de Maëlle)
    c.save(); c.globalAlpha = .9 * seg(X.k, .1, .8); c.translate(540, 470); c.scale(1.6, 1.6);
    for (const s of [1, -1]) { c.save(); c.translate(s * 72, 0); c.scale(s, 1); c.fillStyle = P_.yeux || '#ffd25a'; c.shadowColor = P_.yeuxHalo || '#ffb020'; c.shadowBlur = 40; c.beginPath(); c.moveTo(-50, 4); c.quadraticCurveTo(0, -36, 58, -18); c.quadraticCurveTo(20, 22, -50, 4); c.fill(); c.fillStyle = '#000'; c.shadowBlur = 0; c.beginPath(); c.ellipse(4, -6, 6, 14, 0, 0, 7); c.fill(); c.restore(); }
    c.restore();
    const p = easeOut(seg(X.k, 0, .3));
    c.save(); c.translate(540, 980); c.rotate(-.12); const r = rng(12); c.fillStyle = coul; c.beginPath(); const L = 1400 * p;
    c.moveTo(-700, -70); for (let i = 0; i <= 30; i++) c.lineTo(-700 + L * i / 30, -110 + Math.sin(i * 1.3) * 12 + r() * 14); for (let i = 30; i >= 0; i--) c.lineTo(-700 + L * i / 30, 110 - Math.sin(i) * 14 - r() * 18); c.fill(); c.restore();
    const tk = backOut(seg(X.k, .15, .5));
    c.save(); c.translate(540, 980); c.rotate(-.12); c.scale(tk, tk); c.transform(1, 0, -.15, 1, 0, 0);
    c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
    c.font = '900 60px "Inter", sans-serif'; c.lineWidth = 14; c.strokeStyle = '#07050c'; c.strokeText('LE', -330, -95); c.fillStyle = '#fff'; c.fillText('LE', -330, -95);
    c.font = '900 132px "Inter Display", "Inter", sans-serif'; c.lineWidth = 22; c.strokeText('MANIPULATEUR', 0, 10); c.fillText('MANIPULATEUR', 0, 10);
    c.restore();
    c.globalAlpha = seg(X.k, .6, 1.0);
    onomato(c, P_.kanji || '操る者', 540, 1250, 110, 0, coul, '#07050c');
    c.font = '700 44px "Inter"'; c.textAlign = 'center'; c.fillStyle = '#ffb3c0';
    c.fillText(P_.ligne || `ÉPISODE ${EPISODE.numero} · ${EPISODE.titre.toUpperCase()}`, 540, 1420);
    c.globalAlpha = 1;
  },

  fin(c, X) {
    c.fillStyle = '#05040a'; c.fillRect(0, 0, W, H);
    lignesFocus(c, 540, 900, 300, 120, 21, 'rgba(255,210,90,.06)');
    c.save(); c.globalAlpha = seg(X.k, .2, 1.2); c.translate(540, 640); c.scale(2.2, 2.2);
    tete(c, etat(X.plan.perso || 'VICTOR', X.plan.expr || 'ruse', X.t, { ombreYeux: .85, reflet: 1, cligne: false })); c.restore();
    c.fillStyle = 'rgba(5,4,10,.55)'; c.fillRect(0, 0, W, H);
    const a = backOut(seg(X.k, .5, .9));
    c.save(); c.translate(540, 1240); c.scale(a, a); c.rotate(-.06);
    c.font = '900 130px "Inter Display", "Inter"'; c.textAlign = 'center'; c.lineJoin = 'round'; c.lineWidth = 20; c.strokeStyle = '#05040a'; const gt = X.plan.grand || 'À SUIVRE…'; c.strokeText(gt, 0, 0); c.fillStyle = '#fff'; c.fillText(gt, 0, 0); c.restore();
    c.globalAlpha = seg(X.k, 1.2, 1.6); c.font = '700 46px "Inter"'; c.textAlign = 'center'; c.fillStyle = '#ffd25a'; c.fillText(EPISODE.suivant, 540, 1360);
    c.font = '600 36px "Inter"'; c.fillStyle = '#aaa'; c.fillText(X.plan.appel || 'Abonne-toi pour ne pas rater la suite', 540, 1450); c.globalAlpha = 1;
  },
};

// carton-titre de « 30 JOURS » : compte à rebours numérique rouge qui se fige sur le jour de l'épisode
function titre30(c, X) {
  const P_ = X.plan, j = P_.jour || 30, k = X.k;
  c.fillStyle = '#05050a'; c.fillRect(0, 0, W, H);
  lignesFocus(c, 540, 900, 380, 130, 8, 'rgba(255,60,80,.06)');
  // chiffre qui défile puis se fige
  const roule = k < .9 ? Math.floor(k * 40) % 30 + 1 : j;
  const gl = k < 1.1 && Math.sin(X.t * 60) > .3;
  c.save(); c.translate(540 + (gl ? Math.sin(X.t * 90) * 14 : 0), 720); c.textAlign = 'center'; c.textBaseline = 'middle';
  c.font = '200 360px "Inter"'; c.shadowColor = '#ff2a40'; c.shadowBlur = 50; c.fillStyle = '#ff3a50'; c.fillText(`J-${roule}`, 0, 0);
  if (gl) { c.globalCompositeOperation = 'screen'; c.fillStyle = 'rgba(60,200,255,.6)'; c.fillText(`J-${roule}`, 10, 0); }
  c.restore();
  const tk = backOut(seg(k, .9, 1.3));
  c.save(); c.translate(540, 1110); c.scale(tk, tk); c.rotate(-.05); c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
  c.font = '900 190px "Inter Display", "Inter"'; c.lineWidth = 24; c.strokeStyle = '#05050a'; c.strokeText('30 JOURS', 0, 0); c.fillStyle = '#fff'; c.fillText('30 JOURS', 0, 0);
  c.fillStyle = '#ff3a50'; c.fillRect(-420, 100, 840 * seg(k, 1.1, 1.8), 12); c.restore();
  c.globalAlpha = seg(k, 1.4, 1.8);
  onomato(c, P_.kanji || '三十日', 540, 1340, 100, 0, '#ff3a50', '#05050a');
  c.font = '700 44px "Inter"'; c.textAlign = 'center'; c.fillStyle = '#ffb3c0';
  c.fillText(P_.ligne || `ÉPISODE ${EPISODE.numero} · ${EPISODE.titre.toUpperCase()}`, 540, 1500);
  c.font = '600 32px "Inter"'; c.fillStyle = '#888'; c.fillText('UNE SÉRIE PSYCHOSAGA', 540, 1570);
  c.globalAlpha = 1; vignette(c, .5);
}

// ---------- écrans de téléphone ----------
function telephone(c, X, fond, dessin) {
  DECORS[fond](c, X.t);
  c.save(); const z = lerp(1, 1.06, easeInOut(seg(X.k, 0, X.d))); c.translate(540, 1000); c.scale(z, z); c.translate(-540, -1000);
  c.fillStyle = '#0a0a10'; c.beginPath(); c.roundRect(170, 200, 740, 1440, 76); c.fill(); trait(c, 6, '#333'); c.stroke();
  c.save(); c.beginPath(); c.roundRect(194, 226, 692, 1388, 56); c.clip(); c.fillStyle = '#f4f6fa'; c.fillRect(194, 226, 692, 1388); dessin(c); c.restore();
  c.fillStyle = '#000'; c.beginPath(); c.roundRect(470, 244, 140, 36, 18); c.fill();
  c.restore(); vignette(c, .55);
}
function montantAnime(v) { return Math.round(v).toLocaleString('fr-FR').replace(/ | /g, ' ') + ',00 €'; }
PLANS.appBanque = (c, X) => telephone(c, X, 'chambre', e => {
  e.fillStyle = '#1d4e89'; e.fillRect(194, 226, 692, 420);
  e.fillStyle = '#fff'; e.textAlign = 'left'; e.font = '700 34px "Inter"'; e.fillText('Ma Banque', 240, 340);
  e.font = '500 30px "Inter"'; e.fillStyle = '#cfe0f5'; e.fillText('Livret d\'épargne — N. BENALI', 240, 420);
  e.fillStyle = '#fff'; e.font = '900 88px "Inter"'; e.fillText(montantAnime(18000 * easeOut(seg(X.k, .4, 2.2))), 240, 540);
  const lignes = [['Virement épargne', '+100,00 €'], ['Virement épargne', '+150,00 €'], ['Prime de nuit', '+80,00 €'], ['Virement épargne', '+100,00 €'], ['Virement épargne', '+120,00 €']];
  lignes.forEach(([a, b], i) => { const y = 740 + i * 120; e.fillStyle = '#fff'; e.fillRect(220, y - 70, 640, 100); e.fillStyle = '#333'; e.font = '600 32px "Inter"'; e.textAlign = 'left'; e.fillText(a, 250, y); e.fillStyle = '#1a8a4a'; e.textAlign = 'right'; e.fillText(b, 830, y); });
  e.fillStyle = '#1d4e89'; e.beginPath(); e.roundRect(240, 1420, 600, 110, 55); e.fill(); e.fillStyle = '#fff'; e.font = '800 40px "Inter"'; e.textAlign = 'center'; e.fillText('Faire un virement', 540, 1490);
  // pouce qui hésite au-dessus du bouton
  const h = Math.sin(X.t * 2.5) * 20;
  e.fillStyle = PERSOS.RAYAN.peau; e.beginPath(); e.ellipse(620 + h, 1600, 90, 130, -.4, 0, 7); e.fill(); trait(e, 5); e.stroke();
});
PLANS.appGains = (c, X) => telephone(c, X, 'chambre', e => {
  e.fillStyle = '#120a24'; e.fillRect(194, 226, 692, 1388);
  e.fillStyle = '#ffd25a'; e.textAlign = 'center'; e.font = '800 40px "Inter"'; e.fillText('◎ CERCLE INVEST', 540, 350);
  const k = seg(X.k, .3, X.d - .6), gain = k < .45 ? lerp(0, 12, k / .45) : lerp(12, 20, (k - .45) / .55);
  e.fillStyle = '#fff'; e.font = '900 92px "Inter"'; e.fillText(montantAnime(18000 * (1 + gain / 100)), 540, 520);
  e.fillStyle = '#3dff9a'; e.font = '800 56px "Inter"'; e.fillText(`▲ +${gain.toFixed(1).replace('.', ',')} %`, 540, 610);
  trait(e, 10, '#3dff9a'); e.beginPath(); const n = Math.floor(2 + k * 28);
  for (let i = 0; i < n; i++) { const x = 230 + i * 21, y = 1150 - Math.pow(i / 30, 1.6) * 380 - Math.sin(i * 1.7) * 20; i ? e.lineTo(x, y) : e.moveTo(x, y); } e.stroke();
  e.fillStyle = 'rgba(61,255,154,.12)'; e.lineTo(230 + (n - 1) * 21, 1250); e.lineTo(230, 1250); e.fill();
  for (const [t0, txt] of [[1.2, '🎉 +12 % cette semaine !'], [3.0, '🚀 +20 % ! Invitez un ami']]) {
    const a = easeOut(seg(X.k, t0, t0 + .3)) * (t0 < 2 ? 1 - seg(X.k, 2.7, 3.0) : 1); if (a <= 0) continue;
    e.save(); e.translate(0, (1 - a) * -200); e.globalAlpha = a; e.fillStyle = 'rgba(255,255,255,.95)'; e.beginPath(); e.roundRect(220, 250, 640, 110, 24); e.fill();
    e.fillStyle = '#111'; e.font = '700 36px "Inter"'; e.fillText(txt, 540, 320); e.restore();
  }
  e.fillStyle = '#ffd25a'; e.beginPath(); e.roundRect(240, 1400, 600, 110, 55); e.fill(); e.fillStyle = '#120a24'; e.font = '800 40px "Inter"'; e.fillText('Réinvestir mes gains', 540, 1470);
});
