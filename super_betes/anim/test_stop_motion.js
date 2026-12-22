// Test « stop motion » : 12 images/s, figurine en pâte à modeler, décor en carton et papier découpé.
const FPS = 12;
const alea = (n, k) => { const x = Math.sin(n * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
function calque(w = 1920, h = 1080) { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; return cv; }
// textures fixes (le décor ne bouge pas entre deux photos, seule la lumière varie)
const BRUIT = (() => { const cv = calque(512, 512), c = cv.getContext('2d'), im = c.createImageData(512, 512);
  for (let i = 0; i < im.data.length; i += 4) { const v = 128 + (Math.random() - .5) * 90; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; }
  c.putImageData(im, 0, 0); return cv; })();
const EMPREINTES = (() => { const cv = calque(512, 512), c = cv.getContext('2d'); c.fillStyle = '#808080'; c.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 260; i++) { const x = Math.random() * 512, y = Math.random() * 512, r = 6 + Math.random() * 22;
    const g = c.createRadialGradient(x - r * .3, y - r * .3, 1, x, y, r); g.addColorStop(0, 'rgba(255,255,255,.22)'); g.addColorStop(.7, 'rgba(128,128,128,0)'); g.addColorStop(1, 'rgba(0,0,0,.18)');
    c.fillStyle = g; c.beginPath(); c.ellipse(x, y, r, r * (.5 + Math.random() * .5), Math.random() * 3, 0, 7); c.fill(); }
  return cv; })();
function carton(c) {
  const g = c.createLinearGradient(0, 0, 0, 1080); g.addColorStop(0, '#c8dfe8'); g.addColorStop(.62, '#a9cbd6'); g.addColorStop(.62, '#b08a5a'); g.addColorStop(1, '#8a6a42');
  c.fillStyle = g; c.fillRect(0, 0, 1920, 1080);
  // cannelures du carton au fond
  c.globalAlpha = .08; c.strokeStyle = '#3a4a50'; c.lineWidth = 3; for (let x = 0; x < 1920; x += 14) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, 670); c.stroke(); } c.globalAlpha = 1;
  // planches de la table
  c.globalAlpha = .18; c.strokeStyle = '#4a3018'; c.lineWidth = 2; for (let y = 700; y < 1080; y += 70) { c.beginPath(); c.moveTo(0, y); c.lineTo(1920, y + 6); c.stroke(); } c.globalAlpha = 1;
  c.globalCompositeOperation = 'overlay'; c.globalAlpha = .35; c.fillStyle = c.createPattern(BRUIT, 'repeat'); c.fillRect(0, 0, 1920, 1080);
  c.globalAlpha = 1; c.globalCompositeOperation = 'source-over';
}
// un élément en papier découpé : liseré blanc + ombre portée sur le carton
function papier(c, dessin, dx = 0, dy = 0) {
  const L = calque(), k = L.getContext('2d'); dessin(k);
  const B = calque(), kb = B.getContext('2d'); for (let a = 0; a < 8; a++) kb.drawImage(L, Math.cos(a * .785) * 5, Math.sin(a * .785) * 5);
  kb.globalCompositeOperation = 'source-in'; kb.fillStyle = '#f4efe2'; kb.fillRect(0, 0, 1920, 1080); kb.globalCompositeOperation = 'source-over'; kb.drawImage(L, 0, 0);
  kb.globalCompositeOperation = 'source-atop'; kb.globalAlpha = .25; kb.fillStyle = kb.createPattern(BRUIT, 'repeat'); kb.fillRect(0, 0, 1920, 1080);
  c.save(); c.shadowColor = 'rgba(30,20,10,.45)'; c.shadowBlur = 14; c.shadowOffsetX = 10; c.shadowOffsetY = 12; c.drawImage(B, dx, dy); c.restore();
}
// la figurine en pâte à modeler : relief, empreintes de doigts, ombre douce
function pate(c, dessin, n, dx, dy, rot) {
  const L = calque(), k = L.getContext('2d'); dessin(k);
  // relief : empreintes + grain, découpés à la forme de la figurine puis fondus en « lumière douce »
  const T = calque(), kt = T.getContext('2d'); kt.drawImage(EMPREINTES, (n * 7) % 40 - 20, (n * 5) % 30 - 15, 1920, 1920);
  kt.globalAlpha = .5; kt.drawImage(BRUIT, 0, 0, 1920, 1920); kt.globalAlpha = 1;
  kt.globalCompositeOperation = 'destination-in'; kt.drawImage(L, 0, 0);
  k.globalCompositeOperation = 'soft-light'; k.drawImage(T, 0, 0); k.drawImage(T, 0, 0);
  k.globalCompositeOperation = 'source-atop';
  const g = k.createLinearGradient(700, 250, 1250, 1000); g.addColorStop(0, 'rgba(255,250,235,.28)'); g.addColorStop(.55, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(40,20,0,.32)');
  k.globalAlpha = 1; k.fillStyle = g; k.fillRect(0, 0, 1920, 1080);
  c.save(); c.translate(960 + dx, 700 + dy); c.rotate(rot); c.translate(-960, -700);
  c.shadowColor = 'rgba(20,10,0,.5)'; c.shadowBlur = 30; c.shadowOffsetX = 18; c.shadowOffsetY = 16; c.drawImage(L, 0, 0); c.restore();
}
function image(c, n) {
  const t = n / FPS;                                  // une « photo » toutes les 1/12 s
  const tr = (a, b) => Math.max(0, Math.min(1, (t - a) / (b - a)));
  carton(c);
  // décor : bambous en papier découpé (posés, ils bougent d'un pixel quand on frôle la table)
  const j = (k, a) => (alea(Math.floor(n / 6), k) - .5) * a;
  papier(c, (k) => { for (let i = 0; i < 9; i++) bambou(k, 120 + i * 210 + (i % 3) * 30, 700, 560 + (i % 4) * 70, i % 2 ? '#7ab84a' : '#8ac858', (i % 3 - 1) * .05); }, j(1, 2), j(2, 2));
  papier(c, (k) => { k.fillStyle = '#e8c040'; k.beginPath(); k.arc(1640, 170, 80, 0, 7); k.fill(); }, j(3, 1), j(4, 1));   // soleil en papier
  // la figurine : à chaque photo, l'animateur la repose à la main → petits décalages
  const dx = (alea(n, 5) - .5) * 5, dy = (alea(n, 6) - .5) * 3, rot = (alea(n, 7) - .5) * .006;
  const mache = t < 9 ? 1 : 0, bb = t < 6 ? 1 - tr(.5, 6) * .75 : t < 7.5 ? 0 : tr(7.5, 9);
  const regard = t > 6 && t < 7.6 ? [-.1, .1] : [.5, .1];
  const dort = tr(10.5, 12.5);
  pate(c, (k) => panda(k, 960, 830, 1.2, { t: Math.floor(t * 4) / 4, mache, bambou: Math.max(.25, bb), couche: dort, ferme: Math.max(dort, t > 7.6 && t < 7.9 ? 1 : 0), sourire: t > 6 && t < 7.6 ? 1 : .6 }), n, dx, dy, rot);
  // miettes en pâte : s'accumulent photo après photo
  const nb = Math.min(12, Math.floor(t * 1.2));
  pate(c, (k) => { for (let i = 0; i < nb; i++) { k.save(); k.translate(700 + alea(i, 9) * 160, 960 + alea(i, 10) * 50); k.rotate(alea(i, 11) * 3); k.fillStyle = '#c8d890'; k.strokeStyle = '#4a5a20'; k.lineWidth = 3; k.beginPath(); k.ellipse(0, 0, 16, 7, 0, 0, 7); k.fill(); k.stroke(); k.restore(); } }, n, 0, 0, 0);
  if (dort > .9) { c.save(); c.font = '900 70px Montserrat'; c.fillStyle = '#fff'; c.strokeStyle = '#26262a'; c.lineWidth = 8; const z = Math.floor(t * 3) % 3; for (let i = 0; i <= z; i++) { c.strokeText('Z', 560 + i * 55, 470 - i * 65); c.fillText('Z', 560 + i * 55, 470 - i * 65); } c.restore(); }
  // lumière qui varie légèrement d'une photo à l'autre + vignettage d'objectif
  c.fillStyle = `rgba(255,240,210,${alea(n, 12) * .05})`; c.fillRect(0, 0, 1920, 1080);
  const v = c.createRadialGradient(960, 540, 500, 960, 540, 1200); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.45)'); c.fillStyle = v; c.fillRect(0, 0, 1920, 1080);
  if (t < 2.2) { c.save(); c.globalAlpha = Math.min(1, (2.2 - t) * 2); c.font = '900 64px Montserrat'; c.textAlign = 'center'; c.fillStyle = '#fff'; c.strokeStyle = '#26262a'; c.lineWidth = 10; c.strokeText('TEST · STOP MOTION', 960, 120); c.fillText('TEST · STOP MOTION', 960, 120); c.restore(); }
}
