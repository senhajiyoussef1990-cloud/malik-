// Décor « Méditerranée de nuit » : eau bleu nuit, rayons de lune, plancton qui scintille, posidonies au fond.
const NUIT = {};
function prepNuit() {
  if (NUIT.ok) return; NUIT.ok = true;
  const r = rng(88), cv = toile(W, H), k = cv.getContext('2d');
  let g = k.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#1b4d7a'); g.addColorStop(.4, '#0d2a4f'); g.addColorStop(1, '#040c1e');
  k.fillStyle = g; k.fillRect(0, 0, W, H);
  const lune = k.createRadialGradient(W * .7, -80, 0, W * .7, -80, 700); lune.addColorStop(0, 'rgba(200,230,255,.55)'); lune.addColorStop(1, 'rgba(200,230,255,0)'); k.fillStyle = lune; k.fillRect(0, 0, W, H);
  // posidonies (longues herbes de Méditerranée) floues au fond, puis plus nettes
  couche(k, 10, (q) => { for (let i = 0; i < 60; i++) herbe(q, r() * W, H + 20, 200 + r() * 260, 18 + r() * 14, 0, r() * 6, 'rgba(20,60,70,.8)', 'rgba(10,40,50,.8)'); });
  couche(k, 3, (q) => { for (let i = 0; i < 30; i++) herbe(q, r() * W, H + 30, 160 + r() * 200, 20 + r() * 12, 0, r() * 6, '#1d5a5a', '#0f3c40'); });
  NUIT.fond = cv;
  NUIT.plancton = Array.from({ length: 320 }, () => [r() * W, r() * H, .6 + r() * 2.4, r() * 10, .2 + r() * .9, r() < .2]);
}
function sceneNuit(c, t, cam, dessinActeurs) {
  prepNuit();
  const vue = (k) => { c.translate(W / 2, H / 2); c.scale(1 + (cam.z - 1) * k, 1 + (cam.z - 1) * k); c.translate(-W / 2 - cam.x * k, -H / 2 - cam.y * k); };
  c.save(); vue(.3); c.drawImage(NUIT.fond, -100, -60, W + 200, H + 120); c.restore();
  // rayons de lune
  c.save(); c.globalCompositeOperation = 'screen';
  for (let i = 0; i < 5; i++) { const x0 = W * .45 + i * 160 + Math.sin(t * .3 + i) * 30, a = .05 + .03 * Math.sin(t * .6 + i * 2); const gr = c.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, `rgba(190,225,255,${a})`); gr.addColorStop(1, 'rgba(190,225,255,0)'); c.fillStyle = gr; c.beginPath(); c.moveTo(x0, 0); c.lineTo(x0 + 60, 0); c.lineTo(x0 - 160, H); c.lineTo(x0 - 320, H); c.closePath(); c.fill(); }
  c.restore();
  // plancton bioluminescent (certains grains scintillent en bleu-vert)
  c.save(); c.globalCompositeOperation = 'screen';
  for (const [x0, y0, rr, ph, pr, bio] of NUIT.plancton) {
    const x = ((x0 + Math.sin(t * .25 + ph) * 25 - cam.x * pr * .4) % W + W) % W, y = ((y0 - t * 6 * pr) % H + H) % H;
    if (bio) { const a = Math.max(0, Math.sin(t * 1.7 + ph * 3)); const gg = c.createRadialGradient(x, y, 0, x, y, rr * 7); gg.addColorStop(0, `rgba(90,255,220,${.7 * a})`); gg.addColorStop(1, 'rgba(90,255,220,0)'); c.fillStyle = gg; c.fillRect(x - rr * 7, y - rr * 7, rr * 14, rr * 14); }
    else rond(c, x, y, rr, `rgba(200,230,255,${.15 + .2 * pr})`);
  }
  c.restore();
  c.save(); vue(1); dessinActeurs(c); c.restore();
  const v = c.createRadialGradient(W / 2, H / 2, H * .4, W / 2, H / 2, H * 1.05); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,4,14,.65)');
  c.fillStyle = v; c.fillRect(0, 0, W, H);
}
