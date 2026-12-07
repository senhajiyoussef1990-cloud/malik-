// Décor « océan Arctique » : plafond de banquise vu de dessous, lumière froide qui filtre, neige marine, profondeur bleu nuit.
const ARC = {};
function prepArctique() {
  if (ARC.ok) return; ARC.ok = true;
  const r = rng(61), cv = toile(W, H), k = cv.getContext('2d');
  let g = k.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#4f8fb0'); g.addColorStop(.3, '#1f5576'); g.addColorStop(.7, '#0c2c45'); g.addColorStop(1, '#05141f');
  k.fillStyle = g; k.fillRect(0, 0, W, H);
  // banquise : blocs de glace par-dessus, avec fissures lumineuses
  const bordG = []; let x = -60;
  while (x < W + 120) { bordG.push([x, 70 + r() * 30]); bordG.push([x + 40 + r() * 40, 130 + r() * 70]); x += 140 + r() * 160; }
  const glace = new Path2D(); glace.moveTo(-60, -40); lisse(bordG, false, glace); glace.lineTo(W + 120, -40); glace.closePath();
  g = k.createLinearGradient(0, 0, 0, 210); g.addColorStop(0, '#e8f6ff'); g.addColorStop(.6, '#9fd0ea'); g.addColorStop(1, '#5f9fc4');
  k.fillStyle = g; k.fill(glace); k.strokeStyle = 'rgba(230,250,255,.9)'; k.lineWidth = 4; k.stroke(glace);
  k.save(); k.clip(glace); for (let i = 0; i < 40; i++) { const x0 = r() * W; k.strokeStyle = 'rgba(255,255,255,.5)'; k.lineWidth = 2; k.beginPath(); k.moveTo(x0, 0); k.lineTo(x0 + (r() - .5) * 80, 60 + r() * 140); k.stroke(); } k.restore();
  // silhouettes de rochers au fond
  couche(k, 8, (q) => { q.fillStyle = 'rgba(5,18,28,.9)'; q.beginPath(); q.moveTo(0, H); for (let x = 0; x <= W; x += 60) q.lineTo(x, H - 140 - Math.sin(x / 230) * 60 - r() * 40); q.lineTo(W, H); q.closePath(); q.fill(); });
  ARC.fond = cv;
  ARC.neige = Array.from({ length: 260 }, () => [r() * W, r() * H, .8 + r() * 2.6, r() * 10, .3 + r() * .9]);
}
function sceneArctique(c, t, cam, dessinActeurs) {
  prepArctique();
  const vue = (k) => { c.translate(W / 2, H / 2); c.scale(1 + (cam.z - 1) * k, 1 + (cam.z - 1) * k); c.translate(-W / 2 - cam.x * k, -H / 2 - cam.y * k); };
  c.save(); vue(.3); c.drawImage(ARC.fond, -100, -60, W + 200, H + 120); c.restore();
  // rayons froids sous la glace
  c.save(); c.globalCompositeOperation = 'screen';
  for (let i = 0; i < 6; i++) { const x0 = 150 + i * 320 + Math.sin(t * .2 + i) * 40, a = .06 + .04 * Math.sin(t * .5 + i * 1.9); const gr = c.createLinearGradient(0, 150, 0, H); gr.addColorStop(0, `rgba(170,230,255,${a})`); gr.addColorStop(1, 'rgba(170,230,255,0)'); c.fillStyle = gr; c.beginPath(); c.moveTo(x0, 150); c.lineTo(x0 + 70, 150); c.lineTo(x0 + 260, H); c.lineTo(x0 + 90, H); c.closePath(); c.fill(); }
  c.restore();
  // la profondeur assombrit et bleuit le personnage
  c.save(); vue(1); dessinActeurs(c); c.restore();
  c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = 'rgba(150,190,220,1)'; c.fillRect(0, 0, W, H); c.restore();
  // neige marine
  c.save(); c.globalCompositeOperation = 'screen';
  for (const [x0, y0, rr, ph, pr] of ARC.neige) { const x = ((x0 + Math.sin(t * .3 + ph) * 20 - cam.x * pr * .5) % W + W) % W, y = ((y0 + t * 14 * pr) % H + H) % H; rond(c, x, y, rr, `rgba(220,240,255,${.25 + .3 * pr})`); }
  c.restore();
  const v = c.createRadialGradient(W / 2, H / 2, H * .4, W / 2, H / 2, H * 1.05); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,8,15,.65)');
  c.fillStyle = v; c.fillRect(0, 0, W, H);
}
