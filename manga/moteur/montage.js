// Moteur manga — montage : trouve le plan courant, synchro des lèvres, sous-titres
'use strict';
const cv = document.getElementById('c');
const ctx = cv.getContext('2d');
let EPISODE = null;
function charger(ep) { EPISODE = ep; window.DUREE = ep.duree; }

function ouvertureBouche(p, k) {
  if (!p.env) return 0;
  const i = Math.floor((k - p.voixDebut) * EPISODE.fps);
  if (i < 0 || i >= p.env.length) return 0;
  const v = (p.env[i] + (p.env[i + 1] ?? p.env[i])) / 2;
  return clamp((v - .08) * 1.4);
}
function sousTitre(c, p, k) {
  if (!p.voix || p.plan === 'titre' || p.plan === 'fin') return;
  if (k < p.voixDebut - .05 || k > p.voixDebut + p.voixDuree + .25) return;
  const off = p.voix.off;
  c.save();
  c.font = `${off ? 'italic ' : ''}800 50px "Inter", sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
  const base = p.plan === 'technique' ? 1760 : 1660;
  const lignes = decoupeLignes(c, p.voix.texte, 900), y0 = base - (lignes.length - 1) * 62;
  lignes.forEach((l, i) => {
    c.lineWidth = 12; c.strokeStyle = 'rgba(0,0,0,.92)'; c.strokeText(l, 540, y0 + i * 62);
    c.fillStyle = off ? '#ffe9a8' : '#fff'; c.fillText(l, 540, y0 + i * 62);
  });
  c.restore();
}
function dessiner(t) {
  const c = ctx; c.setTransform(1, 0, 0, 1, 0, 0); c.filter = 'none'; c.globalAlpha = 1; c.globalCompositeOperation = 'source-over';
  const plans = EPISODE.plans;
  let i = plans.findIndex(p => t < p.debut + p.duree); if (i < 0) i = plans.length - 1;
  const p = plans[i], k = t - p.debut;
  AMB = AMBIANCES[p.decor || (p.cases && p.cases[0].scene && p.cases[0].scene.decor) || ({ toitLarge: 'toit', toitNuitLarge: 'toitNuit', seminaireLarge: 'seminaire', foule: 'seminaire' })[p.plan]] || AMBIANCES.cuisine;
  const X = { t, k, d: p.duree, plan: p, parle: p.voix && p.voix.off ? 0 : ouvertureBouche(p, k) };
  c.save();
  // petit « punch » de caméra à chaque coupe
  const pk = 1 - easeOut(seg(k, 0, .24)), vivant = !['technique', 'sms', 'titre', 'fin', 'site404', 'appBanque', 'appGains'].includes(p.plan);
  c.translate(540, 960);
  if (pk > 0 && i > 0) { c.scale(1 + .09 * pk, 1 + .09 * pk); c.rotate((i % 2 ? 1 : -1) * .014 * pk); }
  // poussée continue de la caméra pendant tout le plan
  if (vivant) { const z = 1 + .05 * easeInOut(seg(k, 0, p.duree)); c.scale(z, z); }
  c.translate(-540, -960);
  // secousse d'écran sur les impacts
  for (const s of p.sfx || []) if (s.nom === 'impact' && k >= s.a && k < s.a + .5) { const f = 1 - seg(k, s.a, s.a + .5), r = rng(Math.floor(t * 30))(); c.translate(540, 960); c.scale(1 + .07 * f, 1 + .07 * f); c.translate(-540, -960); c.translate((r - .5) * 60 * f, (rng(Math.floor(t * 30) + 7)() - .5) * 50 * f); }
  PLANS[p.plan](c, X);
  c.restore();
  c.setTransform(1, 0, 0, 1, 0, 0); c.filter = 'none'; c.globalAlpha = 1;
  // flash blanc sur les impacts
  for (const s of p.sfx || []) if (s.nom === 'impact') { const f = 1 - seg(k, s.a, s.a + .25); if (k >= s.a && f > 0) { c.fillStyle = `rgba(255,255,255,${f * .9})`; c.fillRect(0, 0, W, H); } }
  // fondu au noir au début et à la fin de l'épisode
  if (t < .5) { c.fillStyle = `rgba(0,0,0,${1 - t / .5})`; c.fillRect(0, 0, W, H); }
  if (t > EPISODE.duree - .6) { c.fillStyle = `rgba(0,0,0,${seg(t, EPISODE.duree - .6, EPISODE.duree)})`; c.fillRect(0, 0, W, H); }
  etalonnage(c, cv);
  grainPapier(c, .08);
  sousTitre(c, p, k);
}
window.dessiner = dessiner; window.charger = charger;
