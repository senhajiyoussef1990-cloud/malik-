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
// bouche dessinée à montrer : cadence anime (12 images/s), trois positions, retour au dessin d'origine dans les silences
const BOUCHES = {};
function levreDe(cle, X) {
  const b = BOUCHES[cle], p = X.plan; if (!b || !p.voix || p.voix.off) return null;
  const k = Math.floor(X.k * 12) / 12; if (k < p.voixDebut - .04 || k > p.voixDebut + p.voixDuree) return null;
  // une même position ne tient jamais plus de 2 temps : la bouche bat au rythme des syllabes
  let e = 'f', tenue = 0;
  for (let n = Math.ceil((p.voixDebut - .04) * 12), N = Math.round(k * 12); n <= N; n++) {
    const v = ouvertureBouche(p, n / 12); let s = v < .12 ? 'f' : v < .42 ? 'm' : 'o';
    if (s !== 'f' && s === e && tenue >= 2) s = s === 'o' ? 'm' : v > .27 ? 'o' : 'f';
    tenue = s === e ? tenue + 1 : 1; e = s;
  }
  return e === b[4] ? null : { im: IMAGES[`bouche_${cle}_${e}`], b };
}
function plein(c, X, cles, p) {
  const n = cles.length, m = Math.min(n - 1, Math.floor(X.k / X.d * n)), d = X.d / n, k = X.k - m * d, im = IMAGES[cles[m]];
  const M = MOUV[(hachage(p.id) + m * 2) % MOUV.length], u = easeInOut(seg(k, 0, d));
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
    PLANS[nom] = (c, X) => { const i = X.plan.id, L = [i, i + '_2', i + '_3'].filter(k => IMAGES[k]); if (!IMAGES[i]) return avant(c, X); plein(c, X, L, X.plan);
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
    if (im) { let w = 1080, h = 1080, cy = 960;
      if (src.cases) { const P = src.cases[i].poly, a = P.map(q => q[0]), b = P.map(q => q[1]); w = Math.max(...a) - Math.min(...a) + 60; h = Math.max(...b) - Math.min(...b); const moy = b.reduce((u, v) => u + v, 0) / b.length; cy = 960 + (Math.max(...b) + Math.min(...b)) / 2 - moy; h += 40; }
      const u = easeInOut(seg(X.k, 0, X.d)); couvre(c, im, 540, cy, w, h, 1.02 + .1 * (i % 2 ? 1 - u : u), .5, .36); return; }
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
window.chargerImages = chargerImages; window.chargerBouches = b => Object.assign(BOUCHES, b);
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
