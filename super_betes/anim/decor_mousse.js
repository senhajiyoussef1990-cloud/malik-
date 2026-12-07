// Décor « monde de la mousse » vu au macro : fond flou (bokeh), tapis de mousse, branche moussue au premier plan,
// goutte de rosée, rayons de lumière et poussières. Monde de 2400×1350 ; la caméra en montre une partie.
const MW = 2400, MH = 1350, SOL_Y = 860;  // SOL_Y : dessus de la branche où marche le tardigrade
function solY(x) { return SOL_Y + Math.sin(x / 380) * 18 + Math.sin(x / 150 + 1) * 4; }

// une tige de mousse avec ses petites feuilles pointues et sa rosette au sommet
function brinMousse(c, x, yb, h, r, teintes, penche = 0) {
  const [cf, cm, cc] = teintes;
  const pts = [], n = 9;
  for (let i = 0; i <= n; i++) { const k = i / n; pts.push([x + penche * h * k * k + Math.sin(k * 3 + x) * 6, yb - h * k]); }
  c.strokeStyle = cf; c.lineWidth = 5; c.lineCap = 'round'; c.beginPath(); c.moveTo(...pts[0]); for (const p of pts) c.lineTo(...p); c.stroke();
  for (let i = 2; i <= n; i++) {
    const [px, py] = pts[i], k = i / n, L = 26 + 16 * (1 - Math.abs(k - .7)), cote = i % 2 ? 1 : -1;
    for (const sd of [cote, -cote * .6]) {
      const a = -Math.PI / 2 + sd * (0.75 + r() * .35) + penche * .3;
      const tx = px + Math.cos(a) * L, ty = py + Math.sin(a) * L, nx = -Math.sin(a) * 6, ny = Math.cos(a) * 6;
      const f = new Path2D(); f.moveTo(px, py); f.quadraticCurveTo((px + tx) / 2 + nx, (py + ty) / 2 + ny, tx, ty); f.quadraticCurveTo((px + tx) / 2 - nx, (py + ty) / 2 - ny, px, py);
      c.fillStyle = sd > 0 ? cc : cm; c.fill(f);
      c.strokeStyle = 'rgba(20,50,15,.35)'; c.lineWidth = 1.2; c.stroke(f);
    }
  }
  const [tx, ty] = pts[n];
  for (let k = 0; k < 7; k++) {
    const a = -Math.PI / 2 + (k - 3) * .42, L = 30 + r() * 10, ex = tx + Math.cos(a) * L, ey = ty + Math.sin(a) * L;
    const f = new Path2D(); f.moveTo(tx, ty); f.quadraticCurveTo(tx + Math.cos(a + .3) * L * .5, ty + Math.sin(a + .3) * L * .5, ex, ey); f.quadraticCurveTo(tx + Math.cos(a - .3) * L * .5, ty + Math.sin(a - .3) * L * .5, tx, ty);
    c.fillStyle = k % 2 ? cc : cm; c.fill(f);
  }
}

const MOUSSE = {};
function prepMousse() {
  if (MOUSSE.ok) return; MOUSSE.ok = true;
  const r = rng(42);
  // 1. fond : dégradé chaud + bokeh + mousse lointaine floue
  const bg = toile(MW, MH), b = bg.getContext('2d');
  let g = b.createLinearGradient(0, 0, 0, MH);
  g.addColorStop(0, '#e9f2b8'); g.addColorStop(.35, '#a9cf6e'); g.addColorStop(.7, '#4f8a3a'); g.addColorStop(1, '#1f3d1c');
  b.fillStyle = g; b.fillRect(0, 0, MW, MH);
  const soleil = b.createRadialGradient(560, 180, 0, 560, 180, 900); soleil.addColorStop(0, 'rgba(255,250,210,.9)'); soleil.addColorStop(1, 'rgba(255,250,210,0)');
  b.fillStyle = soleil; b.fillRect(0, 0, MW, MH);
  couche(b, 22, (b) => { for (let i = 0; i < 70; i++) {
    const x = r() * MW, y = r() * MH * .75, rr = 25 + r() * 85;
    b.fillStyle = `rgba(${230 + r() * 25 | 0},${240 + r() * 15 | 0},${150 + r() * 80 | 0},${.12 + r() * .3})`; b.beginPath(); b.arc(x, y, rr, 0, 7); b.fill();
  } });
  couche(b, 10, (b) => { for (let i = 0; i < 90; i++) brinMousse(b, r() * MW, MH * .78 + r() * 120, 180 + r() * 260, r, ['#3e6f2c', '#4f8536', '#669c44'], (r() - .5) * .6); });
  couche(b, 4, (b) => { for (let i = 0; i < 110; i++) brinMousse(b, r() * MW, SOL_Y + 40 + r() * 60, 120 + r() * 170, r, ['#2f5a22', '#4d8a33', '#7cb34f'], (r() - .5) * .5); });
  MOUSSE.fond = bg;

  // 2. branche moussue nette (le sol du tardigrade)
  const br = toile(MW, MH), k = br.getContext('2d');
  const haut = []; for (let x = -20; x <= MW + 20; x += 20) haut.push([x, solY(x) + 6]);
  const forme = new Path2D(); forme.moveTo(-20, MH + 20); for (const p of haut) forme.lineTo(...p); forme.lineTo(MW + 20, MH + 20); forme.closePath();
  g = k.createLinearGradient(0, SOL_Y - 30, 0, MH); g.addColorStop(0, '#7a6a3c'); g.addColorStop(.25, '#5b4a28'); g.addColorStop(1, '#241a0c');
  k.fillStyle = g; k.fill(forme);
  // écorce : stries et nœuds
  k.save(); k.clip(forme);
  for (let i = 0; i < 260; i++) {
    const x = r() * MW, y = SOL_Y + 40 + r() * 400, L = 60 + r() * 220;
    k.strokeStyle = r() < .5 ? 'rgba(30,20,8,.35)' : 'rgba(180,160,110,.18)'; k.lineWidth = 2 + r() * 4;
    k.beginPath(); k.moveTo(x, y); k.bezierCurveTo(x + L * .3, y + (r() - .5) * 16, x + L * .7, y + (r() - .5) * 16, x + L, y + (r() - .5) * 10); k.stroke();
  }
  // le tronc est rond : ombre vers le bas
  const rondeur = k.createLinearGradient(0, SOL_Y, 0, SOL_Y + 480); rondeur.addColorStop(0, 'rgba(0,0,0,0)'); rondeur.addColorStop(1, 'rgba(10,6,2,.6)');
  k.fillStyle = rondeur; k.fillRect(0, SOL_Y, MW, 500);
  // manteau de mousse qui recouvre le dessus du tronc, bord inférieur effiloché
  const manteau = new Path2D(); manteau.moveTo(-20, SOL_Y - 40);
  for (let x = -20; x <= MW + 20; x += 20) manteau.lineTo(x, solY(x) + 8);
  for (let x = MW + 20; x >= -20; x -= 16) manteau.lineTo(x, solY(x) + 70 + Math.sin(x / 55) * 22 + Math.sin(x / 23) * 10 + r() * 14);
  manteau.closePath();
  const gm = k.createLinearGradient(0, SOL_Y - 20, 0, SOL_Y + 110); gm.addColorStop(0, '#8cc456'); gm.addColorStop(.5, '#5e9a36'); gm.addColorStop(1, '#2f5a1e');
  k.fillStyle = gm; k.fill(manteau);
  k.save(); k.clip(manteau);
  for (let i = 0; i < 5000; i++) { const x = r() * MW, y = solY(x) + r() * 110; k.fillStyle = ['rgba(180,230,110,.5)', 'rgba(40,80,20,.45)', 'rgba(120,180,70,.5)'][r() * 3 | 0]; k.beginPath(); k.arc(x, y, 1.5 + r() * 3, 0, 7); k.fill(); }
  k.restore();
  for (let x = -20; x < MW + 20; x += 5) { const y0 = solY(x) + 62 + Math.sin(x / 55) * 22 + Math.sin(x / 23) * 10; k.strokeStyle = r() < .5 ? '#3f7426' : '#2d5a1c'; k.lineWidth = 2 + r() * 2; k.beginPath(); k.moveTo(x, y0); k.lineTo(x + (r() - .5) * 8, y0 + 8 + r() * 18); k.stroke(); }
  const lum = k.createLinearGradient(0, SOL_Y, 0, SOL_Y + 120); lum.addColorStop(0, 'rgba(255,240,180,.35)'); lum.addColorStop(1, 'rgba(255,240,180,0)');
  k.fillStyle = lum; k.fillRect(0, SOL_Y - 40, MW, 200);
  k.restore();
  // coussinet de mousse vert vif sur le dessus de la branche
  for (let x = -20; x < MW + 20; x += 7) {
    const y = solY(x) + 10, h = 14 + r() * 26;
    k.strokeStyle = ['#5f9c3a', '#7fbf4a', '#9fd65e', '#4d8530'][r() * 4 | 0]; k.lineWidth = 3 + r() * 3; k.lineCap = 'round';
    k.beginPath(); k.moveTo(x, y + 8); k.quadraticCurveTo(x + (r() - .5) * 10, y - h * .5, x + (r() - .5) * 14, y - h + 14); k.stroke();
  }
  // touffes de mousse plus hautes, à distance du chemin du tardigrade
  for (const x of [120, 300, 1180, 1960, 2150, 2300]) for (let j = 0; j < 7; j++) brinMousse(k, x + (r() - .5) * 120, solY(x) + 16, 90 + r() * 120, r, ['#3b6b26', '#5d9a38', '#93cc58'], (r() - .5) * .5);
  MOUSSE.branche = br;

  // 3. premier plan flou (gros brins de mousse aux coins)
  const fg = toile(MW, MH), f = fg.getContext('2d');
  couche(f, 16, (f) => {
    for (let i = 0; i < 10; i++) brinMousse(f, r() * 320, MH + 60, 380 + r() * 260, r, ['#173214', '#25481c', '#2f5a22'], .2 + r() * .3);
    for (let i = 0; i < 10; i++) brinMousse(f, MW - r() * 320, MH + 60, 380 + r() * 260, r, ['#173214', '#25481c', '#2f5a22'], -.2 - r() * .3);
  });
  MOUSSE.avant = fg;
  MOUSSE.poussieres = Array.from({ length: 90 }, () => [r() * MW, r() * MH, 1 + r() * 3.5, r() * 10, .3 + r() * .7]);
}

// goutte de rosée posée sur la branche
function goutte(c, x, r, t) {
  const y = solY(x) - r * .86;
  c.save();
  // ombre de contact + tache lumineuse focalisée (caustique) derrière
  c.fillStyle = 'rgba(20,30,8,.35)'; c.beginPath(); c.ellipse(x - 10, solY(x) + 8, r * .9, r * .16, 0, 0, 7); c.fill();
  c.fillStyle = 'rgba(255,255,200,.55)'; c.beginPath(); c.ellipse(x + r * .35, solY(x) + 6, r * .42, r * .09, 0, 0, 7); c.fill();
  const p = new Path2D(); p.ellipse(x, y, r, r * .9, 0, 0, 7);
  // réfraction : le fond vu à travers la goutte, inversé et agrandi
  c.save(); c.clip(p); c.translate(x, y); c.scale(-1.5, -1.5); c.translate(-x, -y - r * .3);
  c.drawImage(MOUSSE.fond, x - 400, y - 300, 800, 600, x - 400, y - 300, 800, 600); c.restore();
  halo(c, p, x, y, r * .3, r, [[0, 'rgba(240,255,235,.18)'], [.7, 'rgba(200,240,200,.12)'], [1, 'rgba(30,70,30,.5)']]);
  c.strokeStyle = 'rgba(30,60,25,.6)'; c.lineWidth = 3; c.stroke(p);
  // reflets
  c.fillStyle = 'rgba(255,255,255,.9)'; c.beginPath(); c.ellipse(x - r * .38, y - r * .45, r * .2, r * .11, -.6, 0, 7); c.fill();
  c.fillStyle = 'rgba(255,255,255,.5)'; c.beginPath(); c.ellipse(x - r * .14, y - r * .58, r * .06, r * .04, -.6, 0, 7); c.fill();
  c.strokeStyle = 'rgba(255,255,240,.55)'; c.lineWidth = 5; c.beginPath(); c.ellipse(x, y, r * .82, r * .72, 0, .3, 1.4); c.stroke();
  c.restore();
}

// rayons de lumière et poussières en suspension (dessinés en coordonnées écran)
function lumiere(c, t, force = 1) {
  c.save(); c.globalCompositeOperation = 'screen';
  for (let i = 0; i < 5; i++) {
    const x0 = 200 + i * 300 + Math.sin(t * .3 + i) * 30, a = (.06 + .04 * Math.sin(t * .7 + i * 2)) * force;
    const g = c.createLinearGradient(x0, 0, x0 + 500, H); g.addColorStop(0, `rgba(255,250,200,${a})`); g.addColorStop(1, 'rgba(255,250,200,0)');
    c.fillStyle = g; c.beginPath(); c.moveTo(x0, -50); c.lineTo(x0 + 120 + i * 20, -50); c.lineTo(x0 + 760, H + 50); c.lineTo(x0 + 450, H + 50); c.closePath(); c.fill();
  }
  c.restore();
}
function poussieres(c, t, cam, force = 1) {
  c.save(); c.globalCompositeOperation = 'screen';
  for (const [x0, y0, rr, ph, pr] of MOUSSE.poussieres) {
    const x = ((x0 + t * 12 * pr - cam.x * pr * .4) % W + W) % W, y = ((y0 + Math.sin(t * .5 + ph) * 30 - t * 6 * pr) % H + H) % H;
    const a = (.25 + .35 * Math.sin(t * 1.3 + ph)) * force;
    const g = c.createRadialGradient(x, y, 0, x, y, rr * 4); g.addColorStop(0, `rgba(255,252,220,${a})`); g.addColorStop(1, 'rgba(255,252,220,0)');
    c.fillStyle = g; c.fillRect(x - rr * 4, y - rr * 4, rr * 8, rr * 8);
  }
  c.restore();
}
// cam = { x, y, z } : centre visé dans le monde et zoom. dessinActeurs(c) dessine les personnages en coordonnées monde.
function sceneMousse(c, t, cam, dessinActeurs, o = {}) {
  prepMousse();
  const { nuit = 0 } = o;
  const vue = (k) => { c.translate(W / 2, H / 2); c.scale(cam.z, cam.z); c.translate(-(MW / 2 + (cam.x - MW / 2) * k), -(MH / 2 + (cam.y - MH / 2) * k)); };
  c.save(); vue(.35); c.drawImage(MOUSSE.fond, 0, 0); c.restore();
  c.save(); vue(1); c.drawImage(MOUSSE.branche, 0, 0); goutte(c, 1520, 120, t); dessinActeurs(c); c.restore();
  lumiere(c, t, 1 - nuit * .7);
  c.save(); vue(1.5); c.drawImage(MOUSSE.avant, 0, 0); c.restore();
  poussieres(c, t, cam, 1 - nuit * .5);
  // étalonnage : ambiance dramatique (nuit) puis vignette
  if (nuit > 0) {
    c.save(); c.globalCompositeOperation = 'multiply'; c.fillStyle = `rgba(40,60,110,${nuit * .75})`; c.fillRect(0, 0, W, H); c.restore();
    c.save(); c.globalCompositeOperation = 'screen'; const g = c.createRadialGradient(W * .52, H * .55, 50, W * .52, H * .55, 700);
    g.addColorStop(0, `rgba(120,200,255,${nuit * .25})`); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore();
  }
  const v = c.createRadialGradient(W / 2, H / 2, H * .45, W / 2, H / 2, H * 1.05); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(10,15,5,${.45 + nuit * .4})`);
  c.fillStyle = v; c.fillRect(0, 0, W, H);
}
