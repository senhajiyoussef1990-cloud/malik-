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
  let t = 50, lignes = decoupeLignes(c, p.voix.texte, 900);
  while (p.plan === 'technique' && t > 38 && base - (lignes.length - 1) * t * 1.24 - t * .6 < 1512) { t -= 2; c.font = c.font.replace(/\d+px/, t + 'px'); lignes = decoupeLignes(c, p.voix.texte, 900); }   // les trois encadrés restent dégagés
  const pas = t * 1.24, y0 = base - (lignes.length - 1) * pas;
  lignes.forEach((l, i) => {
    c.lineWidth = 12; c.strokeStyle = 'rgba(0,0,0,.92)'; c.strokeText(l, 540, y0 + i * pas);
    c.fillStyle = off ? '#ffe9a8' : '#fff'; c.fillText(l, 540, y0 + i * pas);
  });
  c.restore();
}
// « Précédemment… » : image désaturée, bandeau rouge, petite barre de retour en arrière
function bandeauRecap(c, t, k, p) {
  c.save(); c.globalCompositeOperation = 'saturation'; c.fillStyle = 'rgba(128,128,128,.55)'; c.fillRect(0, 0, W, H); c.restore();
  c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = 'rgba(255,225,190,.35)'; c.fillRect(0, 0, W, H); c.restore();
  const a = easeOut(seg(t, .1, .5));
  c.save(); c.translate((1 - a) * -700, 0);
  c.fillStyle = '#d02a40'; c.beginPath(); c.moveTo(0, 70); c.lineTo(640, 70); c.lineTo(590, 150); c.lineTo(0, 150); c.fill();
  c.fillStyle = '#fff'; c.font = '900 52px "Inter", sans-serif'; c.textAlign = 'left'; c.fillText('PRÉCÉDEMMENT…', 50, 130);
  c.restore();
  if (Math.floor(t * 2) % 2 === 0) { c.fillStyle = '#ff3344'; c.beginPath(); c.arc(1000, 110, 16, 0, 7); c.fill(); }
  c.fillStyle = 'rgba(255,255,255,.85)'; c.font = '800 34px "Inter"'; c.textAlign = 'right'; c.fillText('◀◀', 970, 122);
  // lignes de balayage façon cassette
  c.fillStyle = 'rgba(0,0,0,.08)'; for (let y = (t * 120) % 8; y < H; y += 8) c.fillRect(0, y, W, 2);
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
  const pk = 1 - easeOut(seg(k, 0, .24)), vivant = !['technique', 'enquete', 'sms', 'feed', 'carte', 'contacts', 'diplome', 'chaine', 'affiche', 'titre', 'fin', 'site404', 'appBanque', 'appGains'].includes(p.plan);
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
  // barreaux de prison
  if (p.barreaux) { c.fillStyle = 'rgba(0,0,0,.3)'; c.fillRect(0, 0, W, H); for (let i = 0; i < 7; i++) { const x = 70 + i * 160, g = c.createLinearGradient(x - 24, 0, x + 24, 0); g.addColorStop(0, '#0c0c12'); g.addColorStop(.35, '#7a7a8a'); g.addColorStop(1, '#08080c'); c.fillStyle = g; c.fillRect(x - 24, 0, 48, H); } }
  // gyrophares de police : rouge / bleu en alternance
  if (p.gyro) for (const [x, col, ph] of [[0, '255,40,60', 0], [W, '40,100,255', Math.PI]]) {
    const a = Math.max(0, Math.sin(t * 10 + ph)) * .6; if (a <= 0) continue;
    const g = c.createRadialGradient(x, 260, 40, x, 260, 1500); g.addColorStop(0, `rgba(${col},${a})`); g.addColorStop(1, `rgba(${col},0)`);
    c.save(); c.globalCompositeOperation = 'screen'; c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore();
  }
  // flash blanc sur les impacts
  for (const s of p.sfx || []) if (s.nom === 'impact') { const f = 1 - seg(k, s.a, s.a + .25); if (k >= s.a && f > 0) { c.fillStyle = `rgba(255,255,255,${f * .9})`; c.fillRect(0, 0, W, H); } }
  // fondu au noir au début et à la fin de l'épisode
  if (t < .5) { c.fillStyle = `rgba(0,0,0,${1 - t / .5})`; c.fillRect(0, 0, W, H); }
  if (t > EPISODE.duree - .6) { c.fillStyle = `rgba(0,0,0,${seg(t, EPISODE.duree - .6, EPISODE.duree)})`; c.fillRect(0, 0, W, H); }
  etalonnage(c, cv);
  grainPapier(c, .08);
  if (p.recap) bandeauRecap(c, t, k, p);
  sousTitre(c, p, k);
}
window.dessiner = dessiner; window.charger = charger;
