// Vignettes : une petite case animée qui illustre la phrase en cours (épisodes 1 et 3).
// Utilise son(), fenetre, titre… et les dessins de ep2_animaux.js / ep3_animaux.js.
function vig(C, r, fond, dessin, cote = 'g', legende = null) {
  const [a, b] = r; son('pop', a + .05, .3);
  C.add((c, t) => {
    if (t < a || t > b) return; const d = t - a, kin = easeOut(clamp(d / .3)), kout = sstep(b - .25, b, t);
    const w = 640, h = 420, x0 = cote[0] === 'd' ? W - 60 - w : cote === 'c' ? (W - w) / 2 : 60, y0 = cote === 'c' ? 120 : cote[1] === 'b' ? 400 : 190;
    c.save(); c.translate(x0 + w / 2, y0 + h / 2); const e = lerp(.3, 1, kin) * (1 - kout * .6); c.scale(e, e);
    c.rotate((1 - kin) * (cote[0] === 'd' ? .25 : -.25) + (cote[0] === 'd' ? .025 : cote === 'c' ? 0 : -.025)); c.globalAlpha = 1 - kout; c.translate(-w / 2, -h / 2);
    c.fillStyle = 'rgba(0,0,0,.3)'; c.beginPath(); c.roundRect(14, 16, w, h, 26); c.fill();
    c.fillStyle = '#fff'; c.beginPath(); c.roundRect(-10, -10, w + 20, h + 20, 30); c.fill(); c.strokeStyle = BRUN; c.lineWidth = 8; c.stroke();
    c.save(); c.beginPath(); c.roundRect(0, 0, w, h, 22); c.clip(); c.fillStyle = fond; c.fillRect(0, 0, w, h); dessin(c, d, t);
    if (legende) { const L = typeof legende === 'function' ? legende(d) : legende; if (L) { c.fillStyle = 'rgba(40,20,10,.85)'; c.fillRect(0, h - 62, w, 62); titre(c, L, w / 2, h - 30, 34, { couleur: JAUNE, contour: '#2a140a', ombre: false }); } }
    c.restore(); c.restore();
  });
}
const vsol = (c, y, col) => { c.fillStyle = col; c.fillRect(0, y, 640, 420 - y); c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.moveTo(0, y); c.lineTo(640, y); c.stroke(); };
const X = (c, x, y, r, k = 1) => { if (k <= 0) return; c.save(); c.strokeStyle = ROUGE; c.lineWidth = 22; c.lineCap = 'round'; const q = r * easeOut(clamp(k)); c.beginPath(); c.moveTo(x - q, y - q); c.lineTo(x + q, y + q); c.moveTo(x + q, y - q); c.lineTo(x - q, y + q); c.stroke(); c.restore(); };
const OK = (c, x, y, r, k = 1) => { if (k <= 0) return; c.save(); c.strokeStyle = '#2aa84a'; c.lineWidth = 24; c.lineCap = 'round'; c.lineJoin = 'round'; const q = easeOut(clamp(k)); c.beginPath(); c.moveTo(x - r, y); c.lineTo(x - r * .3, y + r * .7 * q); c.lineTo(x + r, y - r * .8 * q); c.stroke(); c.restore(); };
const bulleTxt = (c, x, y, txt, taille = 40, col = BRUN) => titre(c, txt, x, y, taille, { couleur: '#fff', contour: col });
const chevron = (c, d) => { for (let i = 0; i < 3; i++) { c.fillStyle = `rgba(255,255,255,${.12 + .1 * i})`; c.fillRect(0, ((d * 400 + i * 140) % 560) - 70, 640, 16); } };
const grub = (c, x, y, s, d) => { c.save(); c.translate(x, y + Math.sin(d * 6) * 4); c.scale(s, s); c.strokeStyle = BRUN; c.lineWidth = 34; c.lineCap = 'round'; c.beginPath(); c.arc(0, 0, 40, .6, 4.2); c.stroke(); c.strokeStyle = '#f4ead0'; c.lineWidth = 24; c.stroke(); rond(c, -36, -22, 14, '#c88a3a'); c.restore(); };
const ballePunch = (c, x, y, s) => { c.save(); c.translate(x, y); c.scale(s, s); plein(c, ROUGE); c.beginPath(); c.ellipse(0, 0, 60, 50, 0, 0, 7); remplir(c); c.fillStyle = 'rgba(255,255,255,.5)'; c.beginPath(); c.ellipse(-18, -18, 18, 10, -.4, 0, 7); c.fill(); c.restore(); };
const eclair = (c, x, y, s) => { c.save(); c.translate(x, y); c.scale(s, s); plein(c, JAUNE); c.beginPath(); c.moveTo(20, -120); c.lineTo(-40, 10); c.lineTo(5, 10); c.lineTo(-20, 120); c.lineTo(50, -20); c.lineTo(5, -20); c.closePath(); remplir(c); c.restore(); };

