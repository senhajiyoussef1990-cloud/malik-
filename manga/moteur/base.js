// Moteur manga — outils communs et effets graphiques
'use strict';
const W = 1080, H = 1920;
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const lerp = (a, b, k) => a + (b - a) * k;
const seg = (t, a, b) => clamp((t - a) / (b - a));
const easeOut = k => 1 - Math.pow(1 - k, 3);
const easeIn = k => k * k * k;
const easeInOut = k => k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
const backOut = k => { const s = 1.7; k -= 1; return k * k * ((s + 1) * k + s) + 1; };
// bruit doux (somme de sinus) dans [-1,1] et regard « par saccades »
function bruit(t, seed) { return (Math.sin(t * 1.0 + seed) * .5 + Math.sin(t * 2.31 + seed * 1.7) * .3 + Math.sin(t * 4.13 + seed * 2.9) * .2); }
function saccade(t, seed, periode = 1.7) { const n = Math.floor(t / periode + seed), r = rng(n * 7919 + seed)(); const k = seg((t / periode + seed) % 1, 0, .08); return lerp(rng((n - 1) * 7919 + seed)(), r, easeOut(k)) * 2 - 1; }
function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let x = Math.imul(seed ^ seed >>> 15, 1 | seed); x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; }; }
const ENCRE = '#2a1a22';
let EPAIS = 1;
function trait(c, w, col = ENCRE) { c.lineWidth = w * EPAIS; c.strokeStyle = col; c.lineJoin = 'round'; c.lineCap = 'round'; }
function poly(c, pts) { c.beginPath(); pts.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.closePath(); }
function toile() { const e = document.createElement('canvas'); e.width = W; e.height = H; return e; }

// trame (screentone)
const TRAME = (() => {
  const p = document.createElement('canvas'); p.width = p.height = 14;
  const g = p.getContext('2d'); g.fillStyle = '#000';
  g.beginPath(); g.arc(3.5, 3.5, 2.4, 0, 7); g.arc(10.5, 10.5, 2.4, 0, 7); g.fill();
  return p;
})();
function trame(c, alpha, x = 0, y = 0, w = W, h = H) { c.save(); c.globalAlpha = alpha; c.fillStyle = c.createPattern(TRAME, 'repeat'); c.fillRect(x, y, w, h); c.restore(); }

function lignesFocus(c, cx, cy, rIn, n, seed, col = 'rgba(0,0,0,.85)') {
  const r = rng(seed); c.fillStyle = col; c.beginPath();
  for (let i = 0; i < n; i++) {
    const a = r() * Math.PI * 2, ri = rIn * (1 + r() * .5), w = .004 + r() * .012;
    c.moveTo(cx + Math.cos(a) * ri, cy + Math.sin(a) * ri);
    c.lineTo(cx + Math.cos(a - w) * 2400, cy + Math.sin(a - w) * 2400);
    c.lineTo(cx + Math.cos(a + w) * 2400, cy + Math.sin(a + w) * 2400);
  }
  c.fill();
}
function lignesVitesse(c, t, seed, col, vertical = false) {
  const r = rng(seed + Math.floor(t * 20)); c.fillStyle = col;
  for (let i = 0; i < 60; i++) { const a = r() * (vertical ? W : H), l = 200 + r() * 700, b = r() * (vertical ? H : W), e = 2 + r() * 5; vertical ? c.fillRect(a, b - l / 2, e, l) : c.fillRect(b - l / 2, a, l, e); }
}
function onomato(c, txt, x, y, taille, rot, rempl, contour, vertical = false) {
  c.save(); c.translate(x, y); c.rotate(rot);
  c.font = `bold ${taille}px "IPAGothic", sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle';
  const chars = vertical ? [...txt] : [txt];
  chars.forEach((ch, i) => {
    const yy = vertical ? (i - (chars.length - 1) / 2) * taille * .95 : 0;
    c.lineJoin = 'round'; c.lineWidth = taille * .22; c.strokeStyle = contour; c.strokeText(ch, 0, yy);
    c.fillStyle = rempl; c.fillText(ch, 0, yy);
  });
  c.restore();
}
function secousse(c, force, t) { c.translate(Math.sin(t * 91) * force, Math.cos(t * 73) * force); }
function vignette(c, force, col = '0,0,0') {
  const g = c.createRadialGradient(W / 2, H / 2, H * .25, W / 2, H / 2, H * .75);
  g.addColorStop(0, `rgba(${col},0)`); g.addColorStop(1, `rgba(${col},${force})`);
  c.fillStyle = g; c.fillRect(0, 0, W, H);
}
function etincelles(c, t, n, seed, col = '#fff') {
  const r = rng(seed);
  for (let i = 0; i < n; i++) {
    const x = r() * W, y = r() * H * .8 + 100, ph = r() * 7, s = (12 + r() * 22) * Math.max(0, Math.sin(t * 4 + ph));
    c.save(); c.translate(x, y); c.fillStyle = col; c.beginPath();
    c.moveTo(0, -s); c.quadraticCurveTo(0, 0, s, 0); c.quadraticCurveTo(0, 0, 0, s); c.quadraticCurveTo(0, 0, -s, 0); c.quadraticCurveTo(0, 0, 0, -s); c.fill(); c.restore();
  }
}
function petales(c, t, n, seed, zoom = 1) {
  const r = rng(seed);
  for (let i = 0; i < n; i++) {
    const x0 = r() * W * 1.4, y0 = r() * H, vit = 120 + r() * 220, ph = r() * 7, taille = (10 + r() * 12) * zoom;
    const x = ((x0 + t * vit) % (W * 1.4)) - 150, y = (y0 + t * vit * .35 + Math.sin(t * 2 + ph) * 60) % H;
    c.save(); c.translate(x, y); c.rotate(t * 3 + ph); c.scale(1, Math.cos(t * 4 + ph));
    c.fillStyle = r() > .5 ? '#ffc4d8' : '#ffe0ea';
    c.beginPath(); c.moveTo(0, -taille); c.quadraticCurveTo(taille, 0, 0, taille); c.quadraticCurveTo(-taille, 0, 0, -taille); c.fill();
    c.restore();
  }
}
function pluieLumiere(c, t, n, seed, col) { // poussière / bokeh
  const r = rng(seed); c.save(); c.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) {
    const x = (r() * W + Math.sin(t * .5 + i) * 30), y = (r() * H - t * (10 + r() * 30) + H * 10) % H, rr = 6 + r() * 30;
    const g = c.createRadialGradient(x, y, 0, x, y, rr); g.addColorStop(0, col); g.addColorStop(1, 'rgba(0,0,0,0)');
    c.fillStyle = g; c.fillRect(x - rr, y - rr, rr * 2, rr * 2);
  }
  c.restore();
}
// texte multiligne centré, renvoie la hauteur
const colle = s => String(s).replace(/ ([!?:;»€%])/g, '\u00a0$1').replace(/« /g, '«\u00a0');   // ponctuation française : jamais seule en début de ligne
function texteBloc(c, txt, x, y, largeurMax, taille, interligne = 1.25) {
  const mots = colle(txt).split(' '), lignes = []; let l = '';
  for (const m of mots) { const e = l ? l + ' ' + m : m; if (c.measureText(e).width > largeurMax && l) { lignes.push(l); l = m; } else l = e; }
  if (l) lignes.push(l);
  lignes.forEach((li, i) => { const yy = y + i * taille * interligne; if (c.lineWidth > 0 && c.__contour) c.strokeText(li, x, yy); c.fillText(li, x, yy); });
  return lignes.length * taille * interligne;
}
function decoupeLignes(c, txt, largeurMax) {
  const mots = colle(txt).split(' '), lignes = []; let l = '';
  for (const m of mots) { const e = l ? l + ' ' + m : m; if (c.measureText(e).width > largeurMax && l) { lignes.push(l); l = m; } else l = e; }
  if (l) lignes.push(l); return lignes;
}

// grain de papier + trait d'encre tremblé (filtres SVG #crayon0..3 dans index.html)
const GRAIN = (() => { const p = document.createElement('canvas'); p.width = p.height = 256; const g = p.getContext('2d'), im = g.createImageData(256, 256), r = rng(99);
  for (let i = 0; i < im.data.length; i += 4) { const v = 200 + r() * 55; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; } g.putImageData(im, 0, 0); return p; })();
function grainPapier(c, a = .12) { c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalCompositeOperation = 'multiply'; c.globalAlpha = a; c.fillStyle = c.createPattern(GRAIN, 'repeat'); c.fillRect(0, 0, W, H); c.restore(); }
// éclairage par décor : direction d'où vient la lumière, couleur du contre-jour, ombre propre, étalonnage
const AMBIANCES = {
  rue: { lum: [.2, -1], rim: '255,214,150', ombre: '150,90,120', grade: '255,170,90', fort: .22, bloom: .5 },
  toit: { lum: [0, -1], rim: '255,190,120', ombre: '140,60,110', grade: '255,140,80', fort: .22, bloom: .55 },
  toitNuit: { lum: [.6, -1], rim: '170,190,255', ombre: '40,40,100', grade: '90,110,220', fort: .18, bloom: .35 },
  cuisine: { lum: [-1, -.4], rim: '255,232,180', ombre: '170,110,90', grade: '255,190,120', fort: .14, bloom: .35 },
  cuisineSol: { lum: [-1, -.4], rim: '255,232,180', ombre: '170,110,90', grade: '255,190,120', fort: .14, bloom: .35 },
  cuisineNuit: { lum: [0, -1], rim: '255,200,140', ombre: '50,50,110', grade: '80,100,200', fort: .16, bloom: .3 },
  cuisineNuitSol: { lum: [0, -1], rim: '255,200,140', ombre: '50,50,110', grade: '80,100,200', fort: .16, bloom: .3 },
  seminaire: { lum: [0, -1], rim: '255,222,160', ombre: '70,40,110', grade: '200,120,255', fort: .12, bloom: .45 },
  college: { lum: [1, -.6], rim: '255,214,150', ombre: '150,90,120', grade: '255,175,100', fort: .2, bloom: .45 },
  pont: { lum: [-1, -.6], rim: '255,180,110', ombre: '50,50,120', grade: '130,110,230', fort: .16, bloom: .5 },
  studio: { lum: [-.8, -.6], rim: '255,140,210', ombre: '70,30,110', grade: '230,110,220', fort: .16, bloom: .55 },
  lycee: { lum: [1, -.6], rim: '255,214,150', ombre: '150,90,120', grade: '255,175,100', fort: .2, bloom: .45 },
  classe: { lum: [-1, -.5], rim: '255,236,190', ombre: '140,110,100', grade: '255,210,150', fort: .12, bloom: .4 },
  couloir: { lum: [0, -1], rim: '230,240,255', ombre: '60,70,110', grade: '170,200,230', fort: .14, bloom: .35 },
  gymnase: { lum: [-.6, -1], rim: '255,230,180', ombre: '120,90,80', grade: '255,200,140', fort: .14, bloom: .35 },
  gymnaseNuit: { lum: [.6, -1], rim: '200,210,255', ombre: '30,30,80', grade: '90,110,220', fort: .2, bloom: .35 },
  gymnaseFete: { lum: [0, -1], rim: '255,120,220', ombre: '60,30,110', grade: '220,110,255', fort: .16, bloom: .6 },
  gymnaseCasse: { lum: [0, -1], rim: '255,120,220', ombre: '60,30,110', grade: '220,110,255', fort: .16, bloom: .6 },
  chambre: { lum: [0, -1], rim: '160,190,255', ombre: '40,50,110', grade: '100,140,255', fort: .14, bloom: .3 },
};
let AMB = AMBIANCES.rue;
const TAMP = {};
const tampon = n => TAMP[n] || (TAMP[n] = toile());
function avecCrayon(c, t, f) {
  const B = tampon('crayon'), e = B.getContext('2d'); e.setTransform(1, 0, 0, 1, 0, 0); e.filter = 'none'; e.globalAlpha = 1; e.globalCompositeOperation = 'source-over'; e.clearRect(0, 0, W, H);
  e.setTransform(c.getTransform()); f(e); e.setTransform(1, 0, 0, 1, 0, 0);
  const A = AMB, [lx, ly] = A.lum, n = Math.hypot(lx, ly) || 1, ux = lx / n, uy = ly / n;
  // ombre propre : bande large côté opposé à la lumière
  const R = tampon('rim'), r = R.getContext('2d'); r.setTransform(1, 0, 0, 1, 0, 0); r.globalCompositeOperation = 'source-over'; r.filter = 'none'; r.clearRect(0, 0, W, H);
  r.drawImage(B, 0, 0); r.globalCompositeOperation = 'destination-out'; r.drawImage(B, -ux * 26, -uy * 26);
  r.globalCompositeOperation = 'source-in'; r.fillStyle = `rgb(${A.ombre})`; r.fillRect(0, 0, W, H);
  e.save(); e.globalCompositeOperation = 'multiply'; e.globalAlpha = .55; e.filter = 'blur(6px)'; e.drawImage(R, 0, 0); e.restore();
    // contre-jour : liseré lumineux côté lumière
  r.globalCompositeOperation = 'source-over'; r.clearRect(0, 0, W, H); r.drawImage(B, 0, 0); r.globalCompositeOperation = 'destination-out'; r.drawImage(B, ux * 7, uy * 7);
  r.globalCompositeOperation = 'source-in'; r.fillStyle = `rgb(${A.rim})`; r.fillRect(0, 0, W, H);
  e.save(); e.globalCompositeOperation = 'lighter'; e.globalAlpha = .75; e.filter = 'blur(1.2px)'; e.drawImage(R, 0, 0); e.restore();
  c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.filter = `url(#crayon${Math.floor(t * 8) % 4})`; c.drawImage(B, 0, 0); c.restore();
}
// halo (bloom) + étalonnage chaud/froid + brume lumineuse
function etalonnage(c, cv) {
  const A = AMB, T = tampon('bloom'), e = T.getContext('2d');
  e.setTransform(1, 0, 0, 1, 0, 0); e.globalCompositeOperation = 'copy'; e.filter = 'brightness(.62) contrast(2.2) blur(28px)'; e.drawImage(cv, 0, 0); e.filter = 'none'; e.globalCompositeOperation = 'source-over';
  c.save(); c.setTransform(1, 0, 0, 1, 0, 0);
  c.globalCompositeOperation = 'screen'; c.globalAlpha = A.bloom; c.drawImage(T, 0, 0);
  c.globalAlpha = 1; c.globalCompositeOperation = 'soft-light';
  const g = c.createLinearGradient(W * (.5 + A.lum[0] * .5), H * (.5 + A.lum[1] * .5), W * (.5 - A.lum[0] * .5), H * (.5 - A.lum[1] * .5));
  g.addColorStop(0, `rgba(${A.grade},${A.fort * 2.2})`); g.addColorStop(1, `rgba(${A.grade},${A.fort * .6})`); c.fillStyle = g; c.fillRect(0, 0, W, H);
  c.restore();
}
const deux = t => Math.floor(t * 12) / 12; // animation « en deux » (12 poses / s)
