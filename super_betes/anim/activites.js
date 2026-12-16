// Activités de fond : chaque animal fait quelque chose qui lui ressemble quand le récit ne lui fait rien jouer d'autre.
// libre(t, JEU) vaut 1 quand aucune action de jeu n'est en cours (0 pendant une réaction, avec un fondu).
const libre = (t, JEU, m = .3) => { let k = 1; for (const [a, d] of JEU) if (t > a - m && t < a + d + m) k = Math.min(k, 1 - fenetre(t, a - m, a + d + m, m)); return k; };
// cycles réguliers : n° du cycle et avancée 0..1
const cycle = (t, per, ph = 0) => { const u = (t + ph) / per; return [Math.floor(u), u - Math.floor(u)]; };
// ajoute des petites actions au jeu (sautillement…) aux instants libres seulement
function ajouteJeu(JEU, liste) { const libres = liste.filter(([a, d]) => !JEU.some(([b, e]) => a < b + e + .3 && a + d > b - .3)); JEU.push(...libres); return libres; }

// petites choses dessinées
function ver(c, x, y, s, t, coul = '#e0607a') {
  c.save(); c.translate(x, y); c.scale(s, s); c.lineCap = 'round';
  c.strokeStyle = BRUN; c.lineWidth = 15; c.beginPath(); for (let i = 0; i <= 8; i++) { const u = i / 8; c.lineTo(-40 + u * 80, Math.sin(u * 6 + t * 9) * 8); } c.stroke();
  c.strokeStyle = coul; c.lineWidth = 9; c.stroke(); c.restore();
}
function mouche(c, x, y, s, t) {
  c.save(); c.translate(x, y); c.scale(s, s);
  c.fillStyle = 'rgba(220,240,255,.75)'; c.strokeStyle = BRUN; c.lineWidth = 2.5; const b = Math.sin(t * 70) * .5;
  for (const sg of [-1, 1]) { c.save(); c.rotate(sg * (.5 + b)); c.beginPath(); c.ellipse(0, -14, 7, 14, 0, 0, 7); c.fill(); c.stroke(); c.restore(); }
  c.fillStyle = '#2a2a30'; c.beginPath(); c.ellipse(0, 0, 12, 8, 0, 0, 7); c.fill(); c.fillStyle = '#c03a3a'; c.beginPath(); c.arc(10, -2, 4, 0, 7); c.fill(); c.restore();
}
function poissonFin(c, x, y, s, ang, coul = '#9ac8e0') {
  c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); c.fillStyle = coul; c.strokeStyle = BRUN; c.lineWidth = 4;
  c.beginPath(); c.moveTo(-40, 0); c.lineTo(-62, -18); c.lineTo(-62, 18); c.closePath(); c.fill(); c.stroke();
  c.beginPath(); c.ellipse(0, 0, 46, 17, 0, 0, 7); c.fill(); c.stroke(); c.fillStyle = 'rgba(255,255,255,.5)'; c.beginPath(); c.ellipse(4, 5, 30, 6, 0, 0, 7); c.fill();
  c.fillStyle = '#fff'; c.beginPath(); c.arc(28, -4, 6, 0, 7); c.fill(); c.fillStyle = '#111'; c.beginPath(); c.arc(30, -4, 3, 0, 7); c.fill(); c.restore();
}
function nuage(c, x, y, r, a, coul = '255,255,255') { c.save(); c.globalAlpha *= a; c.fillStyle = `rgba(${coul},.85)`; for (let i = 0; i < 4; i++) { c.beginPath(); c.arc(x + (i - 1.5) * r * .55, y + Math.sin(i * 2) * r * .25, r * (.5 + .15 * (i % 2)), 0, 7); c.fill(); } c.restore(); }
function motte(c, x, y, r, ang, coul = '#6a4426') { c.save(); c.translate(x, y); c.rotate(ang); c.fillStyle = coul; c.strokeStyle = BRUN; c.lineWidth = 3; c.beginPath(); c.moveTo(-r, 0); c.lineTo(-r * .3, -r * .9); c.lineTo(r * .8, -r * .5); c.lineTo(r, r * .4); c.lineTo(-r * .2, r * .8); c.closePath(); c.fill(); c.stroke(); c.restore(); }
function plancton(c, x, y, r, a, t) { c.save(); c.globalAlpha *= a; const g = c.createRadialGradient(x, y, 0, x, y, r * 3); g.addColorStop(0, 'rgba(200,255,240,.9)'); g.addColorStop(1, 'rgba(120,255,220,0)'); c.fillStyle = g; c.fillRect(x - r * 3, y - r * 3, r * 6, r * 6); c.fillStyle = '#eafff8'; c.beginPath(); c.arc(x, y, r * (.8 + .2 * Math.sin(t * 8)), 0, 7); c.fill(); c.restore(); }

// ===================================================================== épisode 1
// SANDRINE : avant le gel, elle grelotte, souffle de la buée et se couvre de feuilles mortes ;
//            après le dégel, elle gobe des mouches.
function activiteSandrine(T, S, JEU, FX, FY, FS) {
  const debut = S.debut + 1.5, gel = T.gele, dégel = T.printemps + 2.5;
  // une feuille tombe toutes les 2,8 s et reste sur son dos ; elle se tasse pour la caler
  const chutes = []; for (let a = debut; a < gel - 1; a += 2.8) chutes.push(a);
  ajouteJeu(JEU, chutes.map(a => [a + 1.2, .7, 'retrecit', { regard: [0, -.5] }]));
  const places = [[-90, -250, .5], [60, -300, -.3], [-170, -190, .9], [150, -250, .2], [-20, -330, -.6], [-230, -140, 1.2], [220, -200, -.1]];
  const coul = ['#c0642a', '#d4943a', '#a84a22', '#b8782e', '#cf5a2a', '#9a5a22', '#d8a040'];
  // mouches après le dégel : un coup de langue toutes les 3,2 s
  const gobes = []; for (let a = dégel + 1; a < S.fin - 2; a += 3.2) gobes.push(a);
  gobes.forEach(a => { son('clac', a + 1.5, .18); son('gloup', a + 1.75, .25); });
  return {
    tremble: (t, k) => t > debut && t < gel ? Math.sin(t * 55) * 4 * k : 0,
    dessine: (c, t, x, y, k) => {
      const part = 1 - sstep(T.printemps, T.printemps + 1.2, t);
      chutes.forEach((a, i) => {
        const d = t - a; if (d < 0 || part <= 0 || i >= places.length) return;
        const [px, py, ang] = places[i], q = easeOut(clamp(d / 1.3));
        const fx = lerp(x + px * FS * .5 + 260, x + px * FS * .5, q) + Math.sin(d * 5) * 50 * (1 - q), fy = lerp(-150, y + py * FS * .5, q);
        c.save(); c.globalAlpha = part; feuille(c, fx, fy - (1 - part) * 300, 1.5, ang + Math.sin(d * 6) * .4 * (1 - q), coul[i]); c.restore();
      });
      // buée de froid
      if (t > debut && t < gel) { const [n, p] = cycle(t, 2.2); nuage(c, x + 175 * FS + p * 90, y - 120 * FS - p * 40, 18 + p * 30, (1 - p) * .8 * k); }
      // mouches et coups de langue
      if (t > dégel) gobes.forEach((a, i) => {
        const d = t - a; if (d < 0 || d > 2.2) return;
        const mx = x + 175 * FS, my = y - 115 * FS, fx0 = mx + 260 + Math.sin(d * 3 + i) * 60, fy0 = my - 170 + Math.cos(d * 4 + i) * 40;
        if (d < 1.5) { c.save(); c.globalAlpha = clamp(d * 3); mouche(c, fx0, fy0, 1.3, t); c.restore(); }
        else { const q = (d - 1.5) / .4; if (q < 1) { const e = q < .45 ? q / .45 : 1 - (q - .45) / .55, lx = lerp(mx, fx0, e), ly = lerp(my, fy0, e);
          c.save(); c.lineCap = 'round'; c.strokeStyle = BRUN; c.lineWidth = 20; c.beginPath(); c.moveTo(mx, my); c.lineTo(lx, ly); c.stroke(); c.strokeStyle = '#e8708a'; c.lineWidth = 12; c.stroke(); c.restore();
          if (q > .45) mouche(c, lx, ly, 1.1, t); } }
      });
    },
  };
}

// KÉVIN : il gobe des petits vers qui passent devant lui.
function activiteKevin(T, S, JEU, debut) {
  const gobes = []; for (let a = debut + 2; a < S.fin - 2; a += 3.4) gobes.push(a);
  gobes.forEach(a => son('gloup', a + 1.6, .22));
  return {
    elan: (t) => { let e = 0; for (const a of gobes) { const d = t - a - 1.3; if (d > 0 && d < .7) e = Math.max(e, Math.sin(d / .7 * Math.PI)); } return e * 60; },
    dessine: (c, t, ax, ay, k) => gobes.forEach((a, i) => {
      const d = t - a; if (d < 0 || d > 1.62) return;
      const bx = ax + 150, by = ay - 5, q = easeOut(clamp(d / 1.5));
      c.save(); c.globalAlpha = clamp(d * 3) * (d > 1.5 ? 0 : 1); ver(c, lerp(bx + 330, bx + 20, q), lerp(by - 160 + (i % 3) * 90, by, q), 1.25, t + i); c.restore();
    }),
  };
}

// BERNARD : il creuse avec ses dents, la terre vole derrière lui.
function activiteBernard(T, S, JEU) {
  for (let a = S.debut + 2; a < S.fin - 1; a += 2.4) son('pouf', a, .08);
  return {
    dessine: (c, t, bx, y, BS, k) => {
      if (k <= .05) return;
      for (let i = 0; i < 10; i++) {
        const [n, p] = cycle(t, 1.1, i * .11), h = hash(n * 13 + i);
        const x0 = bx + 220 * BS, y0 = y - 40 * BS, vx = -(300 + h * 500), vy = -(380 + hash(n + i * 7) * 300);
        c.save(); c.globalAlpha = k * (1 - p * p); motte(c, x0 + vx * p, y0 + vy * p + 900 * p * p, 9 + h * 10, p * 8 + i); c.restore();
      }
      // tas de terre devant ses dents
      c.save(); c.globalAlpha = k; c.fillStyle = '#6a4426'; c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.ellipse(bx + 300 * BS, y, 70 * BS, 26 * BS + Math.sin(t * 6) * 3, 0, Math.PI, 0); c.fill(); c.stroke(); c.restore();
    },
  };
}

// PAPY JEAN-CLAUDE : il nage au ralenti et tout le monde le double.
function activitePapy(T, S) {
  return {
    dessine: (c, t, x, y, k) => {
      for (let i = 0; i < 4; i++) {
        const [n, p] = cycle(t - S.debut, 4.2, i * 1.05), h = hash(n * 3 + i);
        const yy = y - 260 + h * 520, xx = lerp(x - 1300, x + 1500, p);
        c.save(); c.globalAlpha = k * fenetre(p, 0, 1, .12); poissonFin(c, xx, yy, 1.1 + h * .5, Math.sin(t * 14 + i) * .08, ['#9ac8e0', '#c8d8a0', '#e0b070', '#a0b8e8'][i]);
        c.strokeStyle = 'rgba(255,255,255,.45)'; c.lineWidth = 4; c.lineCap = 'round'; for (let j = 0; j < 3; j++) { c.beginPath(); c.moveTo(xx - 120 - j * 30, yy - 18 + j * 18); c.lineTo(xx - 200 - j * 40, yy - 18 + j * 18); c.stroke(); }
        c.restore();
      }
    },
  };
}

// GÉRARD : quand il ne marche pas, il broute la mousse.
function activiteGerard(T, S) {
  for (let a = S.debut + 3; a < S.fin - 1; a += 2.6) son('crunch', a, .07);
  return {
    bouche: (t, k) => k * (.35 + .35 * Math.sin(t * 11)),
    dessine: (c, t, x, y, k, marche) => {
      if (k <= .05) return;
      for (let i = 0; i < 6; i++) { const [n, p] = cycle(t, .9, i * .15), h = hash(n * 5 + i);
        c.save(); c.globalAlpha = k * (1 - p); c.fillStyle = i % 2 ? '#6ab04a' : '#4a8a3a'; c.strokeStyle = '#2a4a1a'; c.lineWidth = 2;
        c.beginPath(); c.ellipse(x + 240 + h * 60 + p * 120, y - 140 + p * 150 - Math.sin(p * 3) * 70, 24, 13, p * 6, 0, 7); c.fill(); c.stroke(); c.restore(); }
      // touffe de mousse qu'il broute (quand il s'arrête)
      if (!marche) { c.save(); c.globalAlpha = k; for (let j = 0; j < 7; j++) { c.fillStyle = j % 2 ? '#5aa03e' : '#7ac04e'; c.strokeStyle = '#2a4a1a'; c.lineWidth = 3; c.beginPath(); c.ellipse(x + 250 + (j - 3) * 18, y - 20 - (j % 3) * 14 - Math.abs(Math.sin(t * 11 + j)) * 6, 16, 22, (j - 3) * .2, 0, 7); c.fill(); c.stroke(); } c.restore(); }
    },
  };
}

// JOSIANE : elle attrape du plancton qui dérive vers ses tentacules.
function activiteJosiane(T, S) {
  return {
    dessine: (c, t, x, y, s, k) => {
      for (let i = 0; i < 7; i++) {
        const [n, p] = cycle(t, 3.6, i * .51), h = hash(n * 7 + i), an = h * 6.283;
        const x0 = x + Math.cos(an) * 520, y0 = y + 120 * s + Math.sin(an) * 300, x1 = x + (h - .5) * 140 * s, y1 = y + 150 * s + hash(n + i) * 120 * s, q = easeOut(clamp(p / .85));
        plancton(c, lerp(x0, x1, q), lerp(y0, y1, q), 8 + h * 5, k * fenetre(p, 0, .92, .1), t + i);
      }
    },
  };
}
