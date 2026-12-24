// Version anime : remplace les personnages dessinés par des illustrations (images[cle]) ; textes, écrans et effets restent ceux du moteur
'use strict';
const IMAGES = {};
async function chargerImages(urls) {
  await Promise.all(Object.entries(urls).map(([k, u]) => new Promise((ok, non) => { const i = new Image(); i.onload = () => { IMAGES[k] = i; ok(); }; i.onerror = non; i.src = u; })));
}
// couvre un rectangle centré (cx, cy, w, h) avec l'image ; z zoom, fx/fy point visé (0..1)
const borne = (v, a, b) => Math.min(b, Math.max(a, v));
function couvre(c, im, cx, cy, w, h, z = 1, fx = .5, fy = .4, levre = null) {
    const s = Math.max(w / im.width, h / im.height) * z, iw = im.width * s, ih = im.height * s;
    c.imageSmoothingQuality = 'high';
    const x = borne(cx - iw * fx, cx + w / 2 - iw, cx - w / 2), y = borne(cy - ih * fy, cy + h / 2 - ih, cy - h / 2);
    c.drawImage(im, x, y, iw, ih);
    if (levre) c.drawImage(levre.im, x + levre.b[0] * iw, y + levre.b[1] * ih, levre.b[2] * iw, levre.b[3] * ih);
}
const MOUV = [ // [zoom début, zoom fin, fx début, fx fin, fy début, fy fin]
  [1.0, 1.14, .5, .5, .3, .2], [1.16, 1.02, .5, .5, .2, .3], [1.12, 1.12, .4, .6, .2, .2], [1.12, 1.12, .6, .4, .2, .2], [1.12, 1.16, .5, .5, .62, .2],
];
// bouche dessinée à montrer : cadence anime (12 images/s) ; la suite des positions vient de l'analyse de la voix (levres.py)
const BOUCHES = {}, PISTES = {};
function levreDe(cle, X) {
  const b = BOUCHES[cle], p = X.plan, s = PISTES[p.id]; if (!b || !s) return null;
  const e = s[Math.floor((X.k - p.voixDebut) * 12)]; return !e || e === b[4] ? null : { im: IMAGES[`bouche_${cle}_${e}`], b };
}
function plein(c, X, cles, p) {
  const n = cles.length, T = p.coupes && p.coupes.length === n - 1 ? [0, ...p.coupes, X.d] : cles.concat(0).map((_, i) => i * X.d / n);   // coupes : instants choisis, sinon parts égales
  let m = 0; while (m < n - 1 && X.k >= T[m + 1]) m++; const d = T[m + 1] - T[m], k = X.k - T[m], im = IMAGES[cles[m]];
  const M = (p.mouv && p.mouv[m]) || MOUV[(hachage(p.id) + m * 2) % MOUV.length], u = easeInOut(seg(k, 0, d));
  c.save();
  if (p.effet === 'focus' || p.final || p.secousse) secousse(c, p.secousse || 3, X.t);
  // coupe interne : petit choc de zoom ; la voix fait très légèrement « respirer » l'image
  const coupe = m > 0 ? .07 * (1 - easeOut(seg(k, 0, .22))) : 0;
  couvre(c, im, 540 + bruit(X.t * .7, 11) * 5, 960 + bruit(X.t * .6, 23) * 4, W + 24, H + 24, lerp(M[0], M[1], u) + coupe + .008 * X.parle, lerp(M[2], M[3], u), lerp(M[4], M[5], u), levreDe(cles[m], X));
  c.restore();
  // poussières de lumière au premier plan : donne de la profondeur
  const R = rng(hachage(p.id)); c.save(); c.globalCompositeOperation = 'screen';
  for (let i = 0; i < 16; i++) { const x = (R() * W + X.t * (12 + R() * 26)) % W, y = H - ((R() * H + X.t * (18 + R() * 40)) % H), r = 3 + R() * 9; c.fillStyle = `rgba(255,235,200,${.06 + .16 * R() * (1 + Math.sin(X.t * 2 + i))})`; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }
  c.restore();
  if (p.effet === 'focus') lignesFocus(c, 540, 760, 520, 160, 1 + Math.floor(X.t * 15) % 3, 'rgba(20,5,25,.5)');
  if (p.effet === 'vitesse') lignesVitesse(c, X.t, 3, 'rgba(255,255,255,.4)');
  if (p.effet === 'etoiles') etincelles(c, X.t, 14, 5, '#fff6b0');
  if (p.effet === 'larmes') { c.fillStyle = 'rgba(40,60,140,.16)'; c.fillRect(0, 0, W, H); }
  if (p.effet === 'ombre') vignette(c, .7, '10,5,30');
  if (p.onomato) { const a = seg(X.k, .4, .8); c.globalAlpha = a; if (p.plan === 'gros') { onomato(c, p.onomato, 120, 440 + Math.sin(X.t * 30) * 5, 100, -.08, '#5a1a7a', '#fff', true); onomato(c, p.onomato, 960, 1250 + Math.cos(X.t * 30) * 5, 100, .08, '#5a1a7a', '#fff', true); } else onomato(c, p.onomato, p.onomatoX || 200, 420, 110, -.1, '#fff', ENCRE); c.globalAlpha = 1; }
  vignette(c, .35);
}
function anime(noms) {
  for (const nom of noms) {
    const avant = PLANS[nom];
    PLANS[nom] = (c, X) => { const i = X.plan.id, L = [i, ...[2, 3, 4, 5, 6, 7].map(n => i + '_' + n)].filter(k => IMAGES[k]); if (!IMAGES[i]) return avant(c, X); plein(c, X, L, X.plan);
      if (nom === 'toitLarge') { petales(c, X.t, 34, 5); c.fillStyle = '#000'; c.fillRect(0, 0, W, 150); c.fillRect(0, H - 150, W, 150); }
      if (nom === 'foule' && X.k > 1) { onomato(c, 'パチパチ', 250, 420, 90, -.15, '#fff', ENCRE); onomato(c, 'パチパチ', 850, 1250, 90, .12, '#fff', ENCRE); }
      if (nom === 'seminaireLarge') { onomato(c, 'ザワ', 860, 420, 110, .12, '#fff', ENCRE); onomato(c, 'ザワ', 200, 700, 90, -.1, '#fff', ENCRE); } };
  }
}
anime(['gros', 'scene', 'toitLarge', 'toitNuitLarge', 'seminaireLarge', 'foule']);
// cases de planche et photo : la mini-scène devient une illustration
const dessineSceneAvant = dessineScene;
dessineScene = function (c, p, X, enCase) {
  if (enCase) {
    const src = X.plan, L = src.cases ? src.cases.map(k => k.scene) : [src.scene], i = L.findIndex(s => s && s.acteurs === p.acteurs), im = IMAGES[`${src.id}_c${i}`];
    if (im && src.plan === 'feed') { const u = easeInOut(seg(X.k, 0, X.d)); couvre(c, im, 540, 1008, 1040, 2300, 1.02 + .12 * u, .5, .4, levreDe(`${src.id}_c0`, X)); return; }
    if (im) { let w = 1080, h = 1080, cy = 960;
      if (src.cases) { const P = src.cases[i].poly, a = P.map(q => q[0]), b = P.map(q => q[1]); w = Math.max(...a) - Math.min(...a) + 60; h = Math.max(...b) - Math.min(...b); const moy = b.reduce((u, v) => u + v, 0) / b.length; cy = 960 + (Math.max(...b) + Math.min(...b)) / 2 - moy; h += 40; }
      const u = easeInOut(seg(X.k, 0, X.d)); couvre(c, im, 540, cy, w, h, 1.02 + .1 * (i % 2 ? 1 - u : u), .5, (src.cases && src.cases[i].fy) || .36); return; }
  }
  return dessineSceneAvant(c, p, X, enCase);
};
// planches écrites à la main de l'épisode 1
const casesAvant = PLANS.cases, signatureAvant = PLANS.signature, cadreAvant = cadreCases;
cadreCases = function (c, X, L) {
  return cadreAvant(c, X, L.map((k, i) => { const im = IMAGES[`${X.plan.id}_c${i}`]; if (!im) return k; const a = k.poly.map(q => q[0]), b = k.poly.map(q => q[1]);
    return { ...k, dessin: e => { couvre(e, im, 540, (Math.max(...b) + Math.min(...b)) / 2, Math.max(...a) - Math.min(...a) + 20, Math.max(...b) - Math.min(...b) + 20, 1.02 + .1 * easeInOut(seg(X.k, 0, X.d)), .5, .4);
      if (X.plan.plan === 'signature') { onomato(e, 'ドキ', 880, 300, 120, .15, '#000', '#fff'); onomato(e, 'ドキ', 190, 740, 90, -.15, '#000', '#fff'); } } }; }));
};
window.chargerImages = chargerImages; window.chargerBouches = (b, p) => { Object.assign(BOUCHES, b); Object.assign(PISTES, p); };
// étalonnage allégé : les illustrations ont déjà leur lumière
const etalAvant = etalonnage;
etalonnage = function (c, cv) { const A = AMB; AMB = { ...A, bloom: A.bloom * .2, fort: A.fort * .4 }; etalAvant(c, cv); AMB = A; };
// carton « À suivre » : le portrait officiel du personnage dans l'ombre
const finAvant = PLANS.fin;
PLANS.fin = (c, X) => {
  const im = IMAGES['fiche_' + (X.plan.perso || 'VICTOR')]; if (!im) return finAvant(c, X);
  const garde = tete; tete = c => { c.setTransform(1, 0, 0, 1, 0, 0); c.filter = 'brightness(.62) contrast(1.35) saturate(.7)'; couvre(c, im, 540, 960, W, H, 1.02 + .08 * seg(X.k, 0, X.d), .5, .2); c.filter = 'none'; vignette(c, .85, '5,3,10'); };
  finAvant(c, X); tete = garde;
};
// saison 2 : prison, live et affiche
AMBIANCES.prison = AMBIANCES.cuisineNuit; if (EPISODE.serie !== '30 JOURS') AMBIANCES.couloir = AMBIANCES.cuisineNuit; AMBIANCES.scene = AMBIANCES.seminaire; AMBIANCES.bureau = AMBIANCES.couloirCollege = AMBIANCES.college || AMBIANCES.rue;
const avatarAvant = avatar;
avatar = function (c, nom, expr, x, y, r, t) {
  const im = IMAGES['fiche_' + nom]; if (!im) return avatarAvant(c, nom, expr, x, y, r, t);
  c.save(); c.beginPath(); c.arc(x, y, r, 0, 7); c.clip(); couvre(c, im, x, y, r * 2, r * 2, 1.05, .5, .3); c.restore(); trait(c, 4, EPISODE.serie === '30 JOURS' ? '#e8ecf4' : '#ff6ab8'); c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke();
};
const feedAvant = PLANS.feed;
PLANS.feed = (c, X) => {   // derrière le téléphone : la chambre de celui qui regarde
  const im = IMAGES[X.plan.fondImage]; if (!im) return feedAvant(c, X);
  const garde = decorFlou; decorFlou = e => { e.save(); e.filter = 'blur(18px)'; couvre(e, im, 540, 960, W + 80, H + 80, 1.1, .5, .4); e.restore(); }; feedAvant(c, X); decorFlou = garde;
};
// 30 JOURS : derrière les SMS et les photos, l'image du plan voisin, floutée, au lieu de l'ancien décor
if (EPISODE.serie === '30 JOURS') {
  const FLOU = {}, fondDe = p => { const L = EPISODE.plans, i = L.indexOf(p); for (let e = 1; e < 8; e++) for (const q of [L[i - e], L[i + e]]) if (q && ['gros', 'scene'].includes(q.plan) && IMAGES[q.id]) return q.id; };
  const flou = id => { if (!FLOU[id]) { const v = document.createElement('canvas'); v.width = W / 4; v.height = H / 4; const e = v.getContext('2d'); e.filter = 'blur(9px) brightness(.62) saturate(1.1)'; couvre(e, IMAGES[id], W / 8, H / 8, W / 4 + 60, H / 4 + 60, 1.25, .5, .4); FLOU[id] = v; } return FLOU[id]; };
  for (const nom of ['sms', 'photo']) { const avantSms = PLANS[nom];
    PLANS[nom] = (c, X) => { const id = fondDe(X.plan); if (!id) return avantSms(c, X); const peint = e => { e.save(); e.imageSmoothingQuality = 'high'; const z = 1.04 + .05 * seg(X.k, 0, X.d); e.drawImage(flou(id), 540 - 540 * z, 960 - 960 * z, W * z, H * z); e.restore(); };
      const d = X.plan.fond || 'chambre', g1 = DECORS[d], g2 = decorFlou; DECORS[d] = peint; decorFlou = peint; avantSms(c, X); DECORS[d] = g1; decorFlou = g2; }; }
}
const afficheAvant = PLANS.affiche;
PLANS.affiche = (c, X) => {
  const i = X.plan.id, M = IMAGES[i], A = IMAGES[i + '_2'], B = IMAGES[i + '_3']; if (!M || !A || !B) return afficheAvant(c, X);
  const z = lerp(1, 1.05, seg(X.k, 0, X.d)), NOIR = '#07030e';
  c.fillStyle = NOIR; c.fillRect(0, 0, W, H); couvre(c, M, 540, 640, W + 20, 1400, 1.0 * z, .5, .385); toileAraignee(c, 540, 480, 1, 'rgba(255,170,225,.22)');
  // en bas : Rayan et Inès dans deux cases penchées
  const cas = (im, P, cx, fy) => { c.save(); c.beginPath(); P.forEach(([x, y], n) => n ? c.lineTo(x, y) : c.moveTo(x, y)); c.closePath(); c.save(); c.clip(); couvre(c, im, cx, 1255, 640, 640, 1.2 * z, .5, fy);
    const g = c.createLinearGradient(0, 1300, 0, 1500); g.addColorStop(0, 'rgba(7,3,14,0)'); g.addColorStop(1, 'rgba(7,3,14,.85)'); c.fillStyle = g; c.fillRect(0, 900, W, 640); c.restore(); trait(c, 12, '#ff8ac8'); c.stroke(); c.restore(); };
  cas(A, [[-20, 1100], [560, 1040], [500, 1620], [-20, 1620]], 262, .43); cas(B, [[584, 1038], [1100, 985], [1100, 1620], [524, 1620]], 815, .35);
  const g = c.createLinearGradient(0, 1420, 0, 1620); g.addColorStop(0, 'rgba(7,3,14,0)'); g.addColorStop(1, NOIR); c.fillStyle = g; c.fillRect(0, 1420, W, 205); c.fillStyle = NOIR; c.fillRect(0, 1620, W, H);
  c.save(); c.translate(540, 1550); c.rotate(-.06); c.fillStyle = '#e0408a'; c.beginPath(); c.moveTo(-620, -90); c.lineTo(620, -110); c.lineTo(600, 100); c.lineTo(-600, 90); c.fill();
  c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.transform(1, 0, -.15, 1, 0, 0);
  c.font = '900 52px "Inter"'; c.lineWidth = 12; c.strokeStyle = NOIR; c.strokeText('LE', -330, -95); c.fillStyle = '#fff'; c.fillText('LE', -330, -95);
  c.font = '900 124px "Inter Display", "Inter"'; c.lineWidth = 20; c.strokeText('MANIPULATEUR', 0, 6); c.fillText('MANIPULATEUR', 0, 6); c.restore();
  c.textAlign = 'center'; c.fillStyle = '#ffd0ea'; c.font = '900 64px "Inter"'; c.fillText('SAISON 2 · LA TOILE', 540, 1735);
  c.fillStyle = '#fff'; c.font = 'italic 600 38px "Inter"'; c.fillText('« Elle ne veut pas ton argent.', 540, 1812); c.fillText('Elle veut ta place. »', 540, 1862); vignette(c, .4);
};
