// Décor « tunnel du rat-taupe » : coupe du sol africain, couches de terre, racines, galerie éclairée chaudement.
// La galerie (sol à TSOL) traverse l'écran ; o.co2 : 0..1 fumée grise.
const TUNNEL = {}, TSOL = 820;
function prepTunnel() {
  if (TUNNEL.ok) return; TUNNEL.ok = true;
  const r = rng(31), cv = toile(W, H), k = cv.getContext('2d');
  // terre en couches
  const couches = [['#c8743e', 0], ['#a95c30', 150], ['#8a4826', 330], ['#6e3820', 560], ['#55291a', 800], ['#3e1e12', 980]];
  for (let i = 0; i < couches.length; i++) {
    const [col, y0] = couches[i]; k.fillStyle = col; k.beginPath(); k.moveTo(0, H);
    for (let x = 0; x <= W; x += 40) k.lineTo(x, y0 + Math.sin(x / 210 + i) * 18 + Math.sin(x / 67 + i * 2) * 6); k.lineTo(W, H); k.closePath(); k.fill();
  }
  // surface et herbe sèche de la savane en haut
  k.fillStyle = '#e8c27a'; k.fillRect(0, 0, W, 40);
  for (let x = 0; x < W; x += 6) { k.strokeStyle = r() < .5 ? '#b89540' : '#d9b660'; k.lineWidth = 3; k.beginPath(); k.moveTo(x, 44); k.lineTo(x + (r() - .5) * 12, 8 - r() * 30); k.stroke(); }
  // cailloux et grain
  for (let i = 0; i < 2500; i++) rond(k, r() * W, 60 + r() * H, 1 + r() * 2.5, r() < .5 ? 'rgba(255,220,170,.18)' : 'rgba(40,15,5,.22)');
  for (let i = 0; i < 45; i++) { const x = r() * W, y = 80 + r() * (H - 80), rr = 8 + r() * 24, p = ell(x, y, rr * 1.4, rr, r() * 3); k.fillStyle = ['#9b8170', '#b8a08a', '#7d6656'][r() * 3 | 0]; k.fill(p); k.strokeStyle = 'rgba(30,15,5,.5)'; k.lineWidth = 2; k.stroke(p); ombrer(k, p, x, y - rr, x, y + rr, [[0, 'rgba(255,240,220,.3)'], [1, 'rgba(0,0,0,.3)']]); }
  // racines qui descendent depuis la surface
  for (let i = 0; i < 16; i++) {
    const pts = []; let x = r() * W, y = 40; const L = 8 + (r() * 10 | 0);
    for (let j = 0; j < L; j++) { pts.push([x, y]); x += (r() - .5) * 40; y += 22 + r() * 18; }
    k.lineCap = 'round';
    for (let j = 1; j < pts.length; j++) { const w = 12 * (1 - j / pts.length) + 1.5; k.strokeStyle = '#3a2214'; k.lineWidth = w + 3; k.beginPath(); k.moveTo(...pts[j - 1]); k.lineTo(...pts[j]); k.stroke(); }
    const p = lisse(pts, false); k.strokeStyle = '#7a5236'; k.lineWidth = 6; k.stroke(p);
    for (let j = 2; j < pts.length - 1; j += 2) { const [bx, by] = pts[j], d = r() < .5 ? -1 : 1; k.strokeStyle = '#5a3a24'; k.lineWidth = 2.5; k.beginPath(); k.moveTo(bx, by); k.quadraticCurveTo(bx + d * 20, by + 10, bx + d * 34, by + 30); k.stroke(); }
  }
  // la galerie : un tube creusé, plus sombre, avec bord éclairé
  const gal = new Path2D(); gal.moveTo(-50, TSOL + 30);
  for (let x = -50; x <= W + 50; x += 40) gal.lineTo(x, TSOL - 330 + Math.sin(x / 260) * 20);
  for (let x = W + 50; x >= -50; x -= 40) gal.lineTo(x, TSOL + 26 + Math.sin(x / 200) * 8);
  gal.closePath();
  const gg = k.createLinearGradient(0, TSOL - 330, 0, TSOL + 30); gg.addColorStop(0, '#3a1c10'); gg.addColorStop(.5, '#5a2e18'); gg.addColorStop(1, '#7a4222');
  k.fillStyle = gg; k.fill(gal); k.save(); k.clip(gal);
  for (let i = 0; i < 900; i++) rond(k, r() * W, TSOL - 330 + r() * 360, 1 + r() * 3, r() < .5 ? 'rgba(255,200,140,.12)' : 'rgba(20,8,2,.25)');
  for (let i = 0; i < 40; i++) { const x = r() * W; k.strokeStyle = 'rgba(30,12,4,.35)'; k.lineWidth = 3; k.beginPath(); k.moveTo(x, TSOL - 300); k.quadraticCurveTo(x + 30, TSOL - 150, x - 10, TSOL); k.stroke(); } // traces de griffes
  k.restore();
  k.strokeStyle = '#2a1208'; k.lineWidth = 10; k.stroke(gal);
  k.strokeStyle = 'rgba(255,190,120,.35)'; k.lineWidth = 4; k.stroke(gal);
  TUNNEL.fond = cv; TUNNEL.gal = gal;
  TUNNEL.grains = Array.from({ length: 70 }, () => [r() * W, TSOL - 320 + r() * 320, 1 + r() * 2.5, r() * 10]);
}
function sceneTunnel(c, t, cam, dessinActeurs, o = {}) {
  prepTunnel();
  const { co2 = 0 } = o;
  const vue = (k) => { c.translate(W / 2, H / 2); c.scale(1 + (cam.z - 1) * k, 1 + (cam.z - 1) * k); c.translate(-W / 2 - cam.x * k, -H / 2 - cam.y * k); };
  c.save(); vue(1); c.drawImage(TUNNEL.fond, 0, 0);
  // lumière chaude au centre de la galerie
  c.save(); c.clip(TUNNEL.gal); c.globalCompositeOperation = 'screen';
  const lum = c.createRadialGradient(W * .55, TSOL - 120, 40, W * .55, TSOL - 120, 900); lum.addColorStop(0, 'rgba(255,190,110,.45)'); lum.addColorStop(1, 'rgba(255,190,110,0)');
  c.fillStyle = lum; c.fillRect(0, 0, W, H); c.restore();
  dessinActeurs(c);
  // poussière de terre en suspension
  c.save(); c.globalCompositeOperation = 'screen';
  for (const [x0, y0, rr, ph] of TUNNEL.grains) rond(c, (x0 + Math.sin(t * .3 + ph) * 20) % W, y0 + Math.sin(t * .5 + ph) * 10, rr, `rgba(255,210,160,${.2 + .15 * Math.sin(t + ph)})`);
  c.restore();
  // fumée de CO₂
  if (co2 > 0) {
    c.save(); c.clip(TUNNEL.gal); c.globalAlpha = co2;
    for (let i = 0; i < 14; i++) { const x = ((i * 170 + t * 40) % (W + 400)) - 200, y = TSOL - 160 + Math.sin(t * .7 + i) * 60, rr = 160 + 40 * Math.sin(i); const g = c.createRadialGradient(x, y, 0, x, y, rr); g.addColorStop(0, 'rgba(150,150,140,.5)'); g.addColorStop(1, 'rgba(150,150,140,0)'); c.fillStyle = g; c.fillRect(x - rr, y - rr, rr * 2, rr * 2); }
    c.restore();
  }
  c.restore();
  const v = c.createRadialGradient(W / 2, H * .6, H * .35, W / 2, H / 2, H * 1.05); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(15,5,0,.6)');
  c.fillStyle = v; c.fillRect(0, 0, W, H);
}
