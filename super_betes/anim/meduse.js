// Josiane, la méduse immortelle — vue de face. Origine : centre de l'ombrelle.
// Ombrelle transparente, estomac rouge-orangé en croix au centre, dizaines de tentacules fins, visage mignon.
// o : { t, ferme, regard, sourire, pulse: phase de nage, age: 0..1 (vieillit : canne + lunettes), brille: 0..1 }
function meduse(c, x, y, s, o = {}) {
  const { t = 0, ferme = 0, regard = [0, .2], sourire = .8, pulse = 0, age = 0, brille = .6 } = o;
  c.save(); c.translate(x, y); c.scale(s, s);
  const p = Math.sin(pulse), lw = 1 + p * .08, lh = 1 - p * .1;
  // halo lumineux
  c.save(); c.globalCompositeOperation = 'screen'; const hg = c.createRadialGradient(0, 0, 20, 0, 0, 320); hg.addColorStop(0, `rgba(160,230,255,${.35 * brille})`); hg.addColorStop(1, 'rgba(160,230,255,0)'); c.fillStyle = hg; c.beginPath(); c.arc(0, 0, 320, 0, 7); c.fill(); c.restore();
  // tentacules (derrière)
  const n = 36, R = 150 * lw;
  c.lineCap = 'round';
  for (let i = 0; i < n; i++) {
    const k = i / (n - 1), bx = lerp(-R * .95, R * .95, k), by = 40 * lh, L = 180 + Math.sin(i * 2.7) * 50;
    c.beginPath(); c.moveTo(bx, by);
    for (let j = 1; j <= 10; j++) { const q = j / 10; c.lineTo(bx + (k - .5) * 60 * q + Math.sin(t * 2 + i + q * 5) * 14 * q, by + L * q * (1 + p * .1)); }
    c.strokeStyle = `rgba(255,${190 + (i % 3) * 20},${200 + (i % 2) * 30},.55)`; c.lineWidth = 2.5; c.stroke();
  }
  // ombrelle (cloche) transparente
  const cloche = new Path2D(); cloche.moveTo(-R, 40 * lh);
  cloche.bezierCurveTo(-R * 1.02, -110 * lh, -R * .55, -175 * lh, 0, -178 * lh); cloche.bezierCurveTo(R * .55, -175 * lh, R * 1.02, -110 * lh, R, 40 * lh);
  for (let i = 8; i >= 0; i--) { const xx = lerp(-R, R, i / 8); cloche.quadraticCurveTo(xx + R / 8, 52 * lh, xx, 40 * lh); }
  cloche.closePath();
  const cg = c.createRadialGradient(-40, -110, 10, 0, -40, 220); cg.addColorStop(0, 'rgba(235,250,255,.55)'); cg.addColorStop(.6, 'rgba(170,220,245,.3)'); cg.addColorStop(1, 'rgba(120,190,230,.45)');
  c.fillStyle = cg; c.fill(cloche); c.strokeStyle = 'rgba(220,245,255,.9)'; c.lineWidth = 5; c.stroke(cloche);
  // canaux radiaires + estomac rouge-orangé (le « cœur » visible)
  c.save(); c.clip(cloche); c.strokeStyle = 'rgba(255,170,150,.45)'; c.lineWidth = 4;
  for (let a = 0; a < 4; a++) { const an = -Math.PI / 2 + (a - 1.5) * .55; c.beginPath(); c.moveTo(0, -10); c.quadraticCurveTo(Math.cos(an) * 80, -10 + Math.sin(an) * 40, Math.cos(an) * R, 30); c.stroke(); }
  c.restore();
  const eg = c.createRadialGradient(0, -20, 5, 0, -10, 70); eg.addColorStop(0, '#ffcf6a'); eg.addColorStop(.5, '#f06a3a'); eg.addColorStop(1, '#b8302a');
  c.save(); c.translate(0, 18); c.scale(.72, .72); c.globalAlpha = .8; c.fillStyle = eg; c.beginPath();
  for (let a = 0; a < 4; a++) { const an = a * Math.PI / 2 + Math.PI / 4, ex = Math.cos(an) * 46, ey = Math.sin(an) * 34 - 10; c.ellipse(ex * .55, ey * .55 - 4, 26, 18, an, 0, 7); }
  c.fill(); c.beginPath(); c.ellipse(0, -10, 34, 28, 0, 0, 7); c.fill(); c.restore();
  // reflets de l'ombrelle
  c.fillStyle = 'rgba(255,255,255,.7)'; c.beginPath(); c.ellipse(-70, -120, 38, 14, -.6, 0, 7); c.fill();
  c.fillStyle = 'rgba(255,255,255,.4)'; c.beginPath(); c.ellipse(-100, -70, 10, 22, -.3, 0, 7); c.fill();
  // visage
  oeil(c, -52, -105, 20, { iris: '#1c3a5c', ferme, rx: regard[0], ry: regard[1], trait: '#3a6a8a', paupiere: '#cfe9f6', ratio: 1.15 });
  oeil(c, 52, -105, 20, { iris: '#1c3a5c', ferme, rx: regard[0], ry: regard[1], trait: '#3a6a8a', paupiere: '#cfe9f6', ratio: 1.15 });
  c.fillStyle = 'rgba(255,140,170,.45)'; c.beginPath(); c.ellipse(-84, -76, 18, 9, 0, 0, 7); c.ellipse(84, -76, 18, 9, 0, 0, 7); c.fill();
  c.strokeStyle = '#3a6a8a'; c.lineWidth = 5; c.beginPath(); c.moveTo(-22, -76); c.quadraticCurveTo(0, -76 + sourire * 22, 22, -76); c.stroke();
  // vieillesse : petites lunettes rondes + canne
  if (age > 0) {
    c.save(); c.globalAlpha = age; c.strokeStyle = '#5a4a3a'; c.lineWidth = 5;
    c.beginPath(); c.arc(-52, -105, 28, 0, 7); c.stroke(); c.beginPath(); c.arc(52, -105, 28, 0, 7); c.stroke(); c.beginPath(); c.moveTo(-24, -107); c.quadraticCurveTo(0, -117, 24, -107); c.stroke();
    c.strokeStyle = '#7a4a24'; c.lineWidth = 10; c.beginPath(); c.moveTo(150, 60); c.lineTo(170, 290); c.moveTo(150, 60); c.quadraticCurveTo(150, 30, 120, 34); c.stroke();
    c.restore();
  }
  c.restore();
}

// Polype : petite tige fixée au fond, couronne de tentacules. Origine : au sol.
function polype(c, x, y, s, t = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  c.strokeStyle = 'rgba(255,190,170,.9)'; c.lineWidth = 14; c.lineCap = 'round';
  c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(12 + Math.sin(t) * 6, -70, 0, -140); c.stroke();
  c.fillStyle = 'rgba(255,170,150,.95)'; c.beginPath(); c.ellipse(0, -150, 26, 20, 0, 0, 7); c.fill();
  c.strokeStyle = 'rgba(255,220,210,.9)'; c.lineWidth = 4;
  for (let i = 0; i < 12; i++) { const a = -Math.PI + i / 11 * Math.PI; c.beginPath(); c.moveTo(Math.cos(a) * 20, -156 + Math.sin(a) * 10); c.quadraticCurveTo(Math.cos(a) * 50, -170 + Math.sin(a) * 40 + Math.sin(t * 2 + i) * 6, Math.cos(a) * 62, -150 + Math.sin(a) * 60); c.stroke(); }
  rond(c, -8, -154, 4, '#3a6a8a'); rond(c, 8, -154, 4, '#3a6a8a');
  c.restore();
}
