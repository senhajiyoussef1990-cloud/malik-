// L'axolotl — vue de profil, tête à droite. Origine : centre de la tête.
// o : { t: temps (ondulation), nage: 0..1 amplitude, ferme, regard, sourire: 0..1, pattes: phase }
const AXO = { peau: '#f7b9c6', ventre: '#fde0e6', fonce: '#d98aa0', trait: '#8c3d56', branchie: '#ec5f7c', branchieClaire: '#ff9fb0' };
function axolotl(c, x, y, s, o = {}) {
  const { t = 0, nage = .5, ferme = 0, regard = [.4, 0], sourire = 1, pattes = 0, croissance = 1 } = o;
  const A = AXO;
  c.save(); c.translate(x, y); c.scale(s, s);
  // colonne vertébrale : du cou jusqu'au bout de la queue, avec ondulation qui grandit vers la queue
  const N = 34, ep = [], L = 660;
  for (let i = 0; i <= N; i++) {
    const k = i / N, px = -70 - L * k;
    const py = 18 + Math.sin(k * 5.2 - t * 3.1) * 30 * nage * Math.pow(k, 1.5) + k * 20;
    ep.push([px, py, k]);
  }
  const normale = (i) => { const a = ep[Math.max(0, i - 1)], b = ep[Math.min(N, i + 1)]; const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy); return [dy / l, -dx / l]; };
  const hCorps = (k) => k < .42 ? lerp(100, 80, k / .42) + Math.sin(k / .42 * Math.PI) * 10 : lerp(80, 3, Math.pow((k - .42) / .58, .85));
  const nageoireHaut = (k) => 46 * sstep(.14, .55, k) * (1 - sstep(.86, 1, k)) + 6 * sstep(.05, .14, k);
  const nageoireBas = (k) => 36 * sstep(.5, .7, k) * (1 - sstep(.88, 1, k));
  const contour = (fh, fb) => { const haut = [], bas = []; for (let i = 0; i <= N; i++) { const [px, py, k] = ep[i], [nx, ny] = normale(i); const hh = hCorps(k) + fh(k), hb = hCorps(k) * .9 + fb(k); haut.push([px - nx * hh, py - ny * hh]); bas.push([px + nx * hb, py + ny * hb]); } return lisse([...haut, ...bas.reverse()]); };
  const pos = (k) => { const i = Math.round(k * N); return [ep[i], normale(i)]; };

  // pattes (loin = derrière le corps, plus sombres)
  const patte = (k, avant, loin, g = 1) => {
    const [[px, py], [nx, ny]] = pos(k), ph = pattes + (avant ? 0 : 1.7) + (loin ? Math.PI : 0);
    if (g < .04) { const [[qx, qy]] = pos(k); rond(c, qx, qy + hCorps(k) * .55, 18, AXO.fonce); return; }
    const ax = px + (loin ? 20 : 0), ay = py + hCorps(k) * .55;
    const a = (avant ? .9 : 1.25) + Math.sin(ph) * .35, Lp = (avant ? 105 : 115) * g;
    const gx = ax + Math.cos(a) * Lp * .55, gy = ay + Math.sin(a) * Lp * .55 + 10;
    const mx = gx + Math.cos(a + (avant ? .9 : -.5)) * Lp * .5, my = gy + Math.sin(a + (avant ? .9 : -.5)) * Lp * .5;
    const col = loin ? '#e39aac' : A.peau;
    c.lineCap = 'round'; c.lineJoin = 'round';
    c.strokeStyle = A.trait; c.lineWidth = 42; c.beginPath(); c.moveTo(ax, ay); c.quadraticCurveTo(gx, gy, mx, my); c.stroke();
    c.strokeStyle = col; c.lineWidth = 32; c.stroke();
    c.strokeStyle = 'rgba(255,255,255,.25)'; c.lineWidth = 8; c.beginPath(); c.moveTo(ax - 6, ay - 4); c.quadraticCurveTo(gx - 8, gy - 6, mx - 6, my - 4); c.stroke();
    // doigts écartés
    const nd = avant ? 4 : 5;
    for (let d = 0; d < nd; d++) {
      const da = a + (avant ? .9 : -.5) + (d - (nd - 1) / 2) * .42, dl = (30 + (d % 2) * 6) * Math.min(1, g * 1.2);
      const ex = mx + Math.cos(da) * dl, ey = my + Math.sin(da) * dl;
      c.strokeStyle = A.trait; c.lineWidth = 16; c.beginPath(); c.moveTo(mx, my); c.lineTo(ex, ey); c.stroke();
      c.strokeStyle = col; c.lineWidth = 9; c.stroke();
      rond(c, ex, ey, 6.5, col);
    }
  };
  // branchies externes (3 de chaque côté) : tige + filaments plumeux
  const branchie = (i, loin) => {
    const bases = [[-62, -100], [-88, -50], [-84, 6]], angles = [-2.2, -2.75, 2.75], longs = [190, 175, 150];
    const [bx, by] = bases[i], a0 = angles[i] + Math.sin(t * 2.2 + i * 1.3) * .1 + (loin ? .18 : 0), Lb = longs[i] * (loin ? .9 : 1);
    const pts = []; for (let j = 0; j <= 12; j++) { const k = j / 12, a = a0 + Math.sin(t * 2.6 + i + k * 2) * .08 * k + (i === 2 ? -.5 : .45) * k * k; pts.push([bx + (loin ? 26 : 0) + Math.cos(a) * Lb * k, by + Math.sin(a) * Lb * k, a]); }
    const coul = loin ? '#c44058' : A.branchie, clair = loin ? '#d8687c' : A.branchieClaire;
    // filaments
    c.lineCap = 'round';
    for (let jj = 4; jj <= 24; jj++) {
      const j = jj / 2, [px, py, a] = [lerp(pts[Math.floor(j)][0], pts[Math.ceil(j)][0], j % 1), lerp(pts[Math.floor(j)][1], pts[Math.ceil(j)][1], j % 1), pts[Math.floor(j)][2]], lf = 46 * Math.sin(j / 12 * Math.PI * .85 + .35);
      for (const sd of [-1, 1]) {
        const fa = a + sd * (1.15 + Math.sin(t * 3 + j) * .08) + (sd > 0 ? .25 : 0);
        const ex = px + Math.cos(fa) * lf, ey = py + Math.sin(fa) * lf;
        c.strokeStyle = loin ? '#9e3048' : '#a8344f'; c.lineWidth = 8; c.beginPath(); c.moveTo(px, py); c.quadraticCurveTo((px + ex) / 2 + Math.cos(a) * 8, (py + ey) / 2 + Math.sin(a) * 8, ex, ey); c.stroke();
        c.strokeStyle = sd > 0 ? coul : clair; c.lineWidth = 4.5; c.stroke();
      }
    }
    // tige
    c.strokeStyle = A.trait; c.lineWidth = 26; c.beginPath(); c.moveTo(pts[0][0], pts[0][1]); for (const p of pts) c.lineTo(p[0], p[1]); c.stroke();
    for (let j = 1; j <= 12; j++) { c.strokeStyle = coul; c.lineWidth = 18 * (1 - j / 16); c.beginPath(); c.moveTo(pts[j - 1][0], pts[j - 1][1]); c.lineTo(pts[j][0], pts[j][1]); c.stroke(); }
    c.strokeStyle = 'rgba(255,220,225,.45)'; c.lineWidth = 4; c.beginPath(); c.moveTo(pts[1][0], pts[1][1] - 4); for (const p of pts.slice(1, 9)) c.lineTo(p[0], p[1] - 4); c.stroke();
  };

  for (let i = 0; i < 3; i++) branchie(i, true);
  patte(.05, true, true); patte(.43, false, true);
  // nageoire translucide (derrière le corps)
  const nag = contour(nageoireHaut, nageoireBas);
  c.save(); c.globalAlpha = .92; c.lineJoin = 'round'; c.strokeStyle = A.trait; c.lineWidth = 7; c.stroke(nag); c.fillStyle = '#fbd3db'; c.fill(nag); c.restore();
  c.save(); c.clip(nag); c.strokeStyle = 'rgba(200,110,135,.35)'; c.lineWidth = 3;
  for (let i = 6; i < N; i += 1) { const [px, py] = ep[i], [nx, ny] = normale(i); c.beginPath(); c.moveTo(px - nx * 40, py - ny * 40); c.lineTo(px - nx * 140, py - ny * 140); c.moveTo(px + nx * 40, py + ny * 40); c.lineTo(px + nx * 120, py + ny * 120); c.stroke(); }
  c.restore();

  // corps + tête fusionnés
  const corps = contour(() => 0, () => 0);
  const tete = lisse([[-125, -104], [-20, -126], [90, -116], [170, -76], [202, -10], [192, 46], [134, 90], [24, 106], [-95, 108], [-138, 30]]);
  const u = silhouette(c, [corps, tete], A.peau, A.trait, 4.5);
  // ventre plus clair, dos plus foncé, lumière qui vient de la surface
  ombrer(c, u, 0, -120, 0, 120, [[0, 'rgba(255,240,245,.55)'], [.35, 'rgba(255,240,245,0)'], [.62, 'rgba(253,224,230,0)'], [.78, 'rgba(253,224,230,.75)'], [1, 'rgba(190,100,125,.35)']]);
  ombrer(c, u, -900, 0, 180, 0, [[0, 'rgba(180,90,115,.35)'], [.6, 'rgba(180,90,115,0)']]);
  // taches pailletées
  c.save(); c.clip(u); const r = rng(11);
  for (let i = 0; i < 160; i++) { const k = r(), [[px, py]] = pos(k * .9); rond(c, px + (r() - .5) * 30, py - hCorps(k * .9) * (r() * 1.2 - .3), 2 + r() * 4, r() < .6 ? 'rgba(255,255,255,.4)' : 'rgba(200,110,135,.25)'); }
  for (let i = 0; i < 40; i++) rond(c, -100 + r() * 260, -100 + r() * 150, 2 + r() * 3.5, r() < .6 ? 'rgba(255,255,255,.4)' : 'rgba(200,110,135,.22)');
  // reflet humide sur le crâne et le dos
  c.fillStyle = 'rgba(255,255,255,.5)'; c.beginPath(); c.ellipse(40, -100, 80, 13, -.08, 0, 7); c.fill();
  c.beginPath(); c.ellipse(-260, -70, 110, 9, .05, 0, 7); c.fill();
  // ligne de la bouche (pli de la joue) et petites côtes sur les flancs
  c.strokeStyle = 'rgba(190,100,125,.4)'; c.lineWidth = 4;
  for (let i = 4; i < 15; i += 1.2) { const j = Math.round(i), [px, py] = ep[j], [nx, ny] = normale(j); c.beginPath(); c.moveTo(px - nx * 50, py - ny * 50); c.quadraticCurveTo(px + 6, py, px + nx * 40, py + ny * 40); c.stroke(); }
  c.restore();
  patte(.05, true, false, croissance); patte(.43, false, false);
  for (let i = 0; i < 3; i++) branchie(i, false);

  // visage : grand sourire, petit œil brillant, narine, joues
  c.lineCap = 'round';
  c.strokeStyle = A.trait; c.lineWidth = 7; c.beginPath(); c.moveTo(200, 6); c.bezierCurveTo(188, 44 + sourire * 18, 124, 62 + sourire * 10, 52, 42); c.stroke();
  c.lineWidth = 5; c.beginPath(); c.moveTo(52, 42); c.quadraticCurveTo(38, 37, 36, 26); c.stroke();
  c.fillStyle = 'rgba(240,120,140,.45)'; c.beginPath(); c.ellipse(78, 24, 32, 16, -.2, 0, 7); c.fill();
  rond(c, 186, -40, 5, A.trait);
  oeil(c, 112, -50, 27, { iris: '#2a1a1e', ferme, rx: regard[0], ry: regard[1], trait: A.trait, paupiere: A.peau, ratio: 1 });
  c.restore();
}
