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

// ===================================================================== épisode 2
const apresMuet = (S) => S.debut + 6;
function dechet(c, x, y, s, ang, k) {
  c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); c.strokeStyle = BRUN; c.lineWidth = 4;
  if (k % 3 === 0) { c.fillStyle = '#f2d03a'; c.beginPath(); c.moveTo(-30, 0); c.quadraticCurveTo(0, -36, 30, 0); c.quadraticCurveTo(0, -14, -30, 0); c.fill(); c.stroke(); }          // peau de banane
  else if (k % 3 === 1) { c.fillStyle = '#f4ecd0'; c.beginPath(); c.ellipse(0, 0, 14, 22, 0, 0, 7); c.fill(); c.stroke(); c.fillStyle = '#d23a2a'; c.beginPath(); c.ellipse(0, -22, 16, 7, 0, 0, 7); c.ellipse(0, 22, 16, 7, 0, 0, 7); c.fill(); c.stroke(); } // trognon
  else { c.fillStyle = '#b8c4cc'; c.beginPath(); c.roundRect(-14, -24, 28, 48, 6); c.fill(); c.stroke(); c.fillStyle = ROUGE; c.fillRect(-14, -6, 28, 14); }  // canette
  c.restore();
}
// GILBERT : il fouille une poubelle ; au moindre bruit (une canette qui tombe), il fait le mort.
function activiteGilbert(T, S, JEU, GX, GY, GS) {
  const d0 = apresMuet(S), lancers = [], peurs = [];
  for (let a = d0; a < S.fin - 2; a += 1.7) lancers.push(a);
  for (let a = d0 + 6; a < S.fin - 3; a += 11) if (libre(a, JEU, .6) > .99 && libre(a + 1.8, JEU, .6) > .99) peurs.push(a);
  peurs.forEach(a => son('clac', a, .3));
  const bx = GX + 430 * GS, by = GY;
  return {
    mort: (t) => { let m = 0; for (const a of peurs) m = Math.max(m, fenetre(t, a + .15, a + 1.9, .12)); return m; },
    dessine: (c, t, k, mortK) => {
      if (t < d0 - 1) return;
      poubelle(c, bx, by, 1.3);
      lancers.forEach((a, i) => { const d = t - a; if (d < 0 || d > 1.2 || mortK > .3) return; const p = d / 1.2;
        c.save(); c.globalAlpha = k * (1 - p * p); dechet(c, bx - 40 - p * 420, by - 250 - Math.sin(p * Math.PI) * 220 + p * 230, 1.2, p * 9 + i, i); c.restore(); });
      peurs.forEach((a, i) => { const d = t - a; if (d < -.3 || d > 2) return; dechet(c, bx + 120 + clamp(d / .3) * 40, by - 270 + clamp(d / .35) ** 2 * 250, 1.3, clamp(d / .35) * 2.4, 2); });
    },
  };
}
// DÉDÉ : sur sa branche, il imite les cris des autres (fausses alertes) en boucle.
function activiteDede(T, S, JEU) {
  const d0 = apresMuet(S), cris = [];
  for (let a = d0; a < S.fin - 2; a += 2.6) cris.push(a);
  return {
    bec: (t, k) => { let b = 0; for (const a of cris) { const d = t - a; if (d > 0 && d < .9) b = Math.abs(Math.sin(d * 14)) * k; } return b; },
    dessine: (c, t, x, y, k) => cris.forEach((a, i) => {
      const d = t - a; if (d < 0 || d > 1.6 || k <= .05) return; const q = d / 1.6;
      c.save(); c.globalAlpha = k * (1 - q); c.translate(x + 110 + q * 90, y - 290 - q * 120); c.rotate(Math.sin(d * 6) * .15); c.scale(1.7, 1.7);
      if (i % 3 === 2) titre(c, '!', 0, 0, 70, { couleur: JAUNE, contour: BRUN }); else { c.fillStyle = ['#ff7a5a', '#7ad0ff', '#b48aff'][i % 3]; c.strokeStyle = BRUN; c.lineWidth = 4; c.beginPath(); c.ellipse(0, 0, 16, 12, -.3, 0, 7); c.fill(); c.stroke(); c.beginPath(); c.moveTo(14, -2); c.lineTo(14, -52); c.lineTo(34, -42); c.stroke(); }
      c.restore();
    }),
  };
}
// VANESSA : elle voltige au-dessus des herbes en clignotant.
function activiteVanessa(T, S, JEU) {
  const d0 = apresMuet(S);
  return {
    vol: (t, k) => t < d0 ? 0 : k,
    dy: (t, k) => t < d0 ? 0 : -k * (90 + Math.sin(t * 1.7) * 40),
    dx: (t, k) => t < d0 ? 0 : k * Math.sin(t * .6) * 120,
    dessine: (c, t, x, y, k) => { if (t < d0 || k <= .05) return; for (let i = 0; i < 8; i++) { const [n, p] = cycle(t, 1.4, i * .175); plancton(c, x - 40 - p * 160 + Math.sin(n + i) * 30, y + 20 + Math.sin(p * 6 + i) * 30, 5, k * (1 - p), t + i); } },
  };
}
// JESSICA : elle se balance comme une fleur dans le vent et attrape les mouches qui s'approchent.
function activiteJessica(T, S, JEU, JX, JY, JS) {
  const d0 = apresMuet(S), prises = [];
  for (let a = d0; a < S.fin - 3; a += 6.5) if (libre(a + 2.2, JEU, .4) > .99) prises.push(a);
  prises.forEach(a => son('clac', a + 2.2, .25));
  return {
    balance: (t, k) => t < d0 ? 0 : Math.sin(t * 1.3) * .045 * k,
    frappe: (t) => { let f = 0; for (const a of prises) f = Math.max(f, fenetre(t, a + 2.1, a + 2.9, .08)); return f; },
    dessine: (c, t) => prises.forEach((a, i) => { const d = t - a; if (d < 0 || d > 2.25) return; const q = easeOut(clamp(d / 2.1));
      mouche(c, lerp(JX + 900, JX + 260 * JS * .8, q) + Math.sin(d * 9) * 30, lerp(JY - 700, JY - 330 * JS, q) + Math.cos(d * 7) * 25, 1.3, t); }),
  };
}
// JEAN-MICHEL : caché dans les roseaux, il repère aux jumelles le prochain nid à squatter.
function activiteJeanMichel(T, S, JEU) {
  const d0 = apresMuet(S);
  return {
    jumelles: (t, k) => t < d0 ? 0 : k * clamp(sstep(.15, .3, ((t - d0) / 5) % 1) - sstep(.8, .95, ((t - d0) / 5) % 1)),
    regard: (t) => [.3 + Math.sin(t * .9) * .5, .1],
  };
}
// MIREILLE : elle rampe sur le sable en changeant de couleur.
function activiteMireille(T, S, JEU) {
  const d0 = apresMuet(S);
  return {
    dx: (t, k) => t < d0 ? 0 : Math.sin((t - d0) * .45) * 160 * k,
    teinte: (t, k) => t < d0 ? 0 : Math.sin((t - d0) * .7) * 45 * k,
  };
}

// ===================================================================== épisode 3
function bouleBouse(c, x, y, r, ang) { c.save(); c.translate(x, y); c.rotate(ang); trace(c, ell(0, 0, r, r), '#6a4a26', 7); c.strokeStyle = 'rgba(40,25,10,.55)'; c.lineWidth = 5; for (let i = 0; i < 5; i++) { c.beginPath(); c.arc(0, 0, r * (.3 + i * .13), i, i + 1.6); c.stroke(); } c.fillStyle = 'rgba(160,120,60,.6)'; for (let i = 0; i < 6; i++) { c.beginPath(); c.ellipse(Math.cos(i * 2) * r * .6, Math.sin(i * 2) * r * .6, 6, 3, i, 0, 7); c.fill(); } c.restore(); }
function coquillage(c, x, y, s, casse, t) {
  c.save(); c.translate(x, y); c.scale(s, s);
  if (casse < .5) { trace(c, ell(0, -40, 60, 44), '#e8c89a', 6); c.strokeStyle = '#a8784a'; c.lineWidth = 5; c.beginPath(); for (let a = 0; a < 12; a += .3) c.lineTo(Math.cos(a) * a * 4.4, -40 + Math.sin(a) * a * 3.2); c.stroke(); }
  else for (let i = 0; i < 6; i++) { const an = i / 6 * 6.283, d = (casse - .5) * 2; c.save(); c.translate(Math.cos(an) * d * 120, -40 + Math.sin(an) * d * 80 + d * d * 60); c.rotate(d * 4 + i); trace(c, lisse([[-18, -10], [16, -14], [10, 14]], true), '#e8c89a', 5); c.restore(); }
  c.restore();
}
// GINETTE : elle bondit sans arrêt dans les poils du chien, et entre deux sauts elle boit un coup.
function activiteGinette(T, S, JEU) {
  const d0 = apresMuet(S), sauts = [];
  for (let a = d0; a < S.fin - 2; a += 3.4) if (libre(a, JEU, .2) > .99 && libre(a + .8, JEU, .2) > .99) sauts.push(a);
  sauts.forEach(a => son('boing', a, .18));
  return {
    saut: (t) => { for (const a of sauts) { const d = t - a; if (d > 0 && d < .8) return Math.sin(d / .8 * Math.PI) * 380; } return 0; },
    dessine: (c, t, x, y, s, k) => { if (t < d0 || k < .3) return; const [n, p] = cycle(t, 3.4, 1.2); if (p > .3 && p < .85) for (let i = 0; i < 2; i++) { const q = ((t * 1.5 + i / 2) % 1); rond(c, x + 215 * s, y - 30 * s - q * 40, 9 * (1 - q), '#d23a3a'); } },
  };
}
// FABRICE : il soulève sa miette au-dessus de sa tête comme un haltérophile ; d'autres fourmis passent avec leur chargement.
function activiteFabrice(T, S, JEU) {
  const d0 = apresMuet(S);
  return {
    leve: (t, k) => t < d0 ? 0 : k * Math.max(0, Math.sin((t - d0) * 1.6)) ,
    dessineFond: (c, t, y, s) => { if (t < d0) return; for (let i = 0; i < 4; i++) { const [n, p] = cycle(t - d0, 9, i * 2.25), x = lerp(-300, W + 300, p); c.save(); c.translate(x, y - 40); c.scale(.45, .45); fourmi(c, 0, 0, s, { marche: t * 6 + i, porte: 1, sourire: .5, regard: [.6, 0] }); graine(c, 360 * s, -190 * s, 1.1); c.restore(); } },
  };
}
// BRUNO : des poissons sautent hors de l'eau, il claque des mâchoires.
function activiteBruno(T, S, JEU) {
  const d0 = apresMuet(S), prises = [];
  for (let a = d0; a < S.fin - 2; a += 5.2) if (libre(a + 1, JEU, .4) > .99) prises.push(a);
  prises.forEach(a => son('machoire', a + 1.05, .3));
  return {
    gueule: (t) => { let g = 0; for (const a of prises) { const d = t - a; if (d > .3 && d < 1.05) g = Math.max(g, sstep(.3, .8, d) * .9); } return g; },
    dessine: (c, t, x, y, s) => prises.forEach((a, i) => { const d = t - a; if (d < 0 || d > 1.5) return;
      if (d < 1.05) { const p = d / 1.05; poisson(c, x + (720 - p * 160) * s, y - 60 * s - Math.sin(p * Math.PI) * 220 * s, .5, { t, couleur: '#8ab0c0', regard: [-.5, .3], sourire: -1 }); }
      else for (let j = 0; j < 8; j++) { const q = (d - 1.05) / .45, an = j / 8 * Math.PI; rond(c, x + 560 * s + Math.cos(an) * q * 160, y - 40 * s - Math.sin(an) * q * 140 + q * q * 120, 10 * (1 - q), 'rgba(220,240,255,.8)'); } }),
  };
}
// ROGER : il pousse sa boule de bouse de toutes ses forces.
function activiteRoger(T, S, JEU) {
  const d0 = apresMuet(S);
  return {
    effort: (t, k) => t < d0 ? 0 : k * Math.sin(t * 2.2) * 18,
    dessine: (c, t, x, y, s, k) => { if (t < d0) return; c.save(); c.globalAlpha = clamp(k * 3); bouleBouse(c, x + 330 * s + Math.sin(t * 2.2) * 18 * k, y - 95 * s, 95 * s, t * .8 * k); c.restore(); },
  };
}
// MIMI : elle grignote des peaux mortes qui tombent comme de la neige.
function activiteMimi(T, S, JEU) {
  const d0 = apresMuet(S);
  for (let a = d0; a < S.fin - 1; a += 2.2) son('crunch', a, .06);
  return {
    dessine: (c, t, x, y, s, k) => { if (t < d0 || k <= .05) return;
      for (let i = 0; i < 9; i++) { const [n, p] = cycle(t, 2.6, i * .29), h = hash(n * 9 + i), x0 = x - 500 + h * 1100, x1 = x + 150 * s, y1 = y - 90 * s, q = sstep(.55, 1, p);
        c.save(); c.globalAlpha = k * (1 - sstep(.92, 1, p)); c.translate(lerp(x0, x1, q) + Math.sin(p * 9 + i) * 30 * (1 - q), lerp(-60 + p * 700, y1, q)); c.rotate(p * 5 + i); c.fillStyle = 'rgba(245,232,210,.95)'; c.strokeStyle = 'rgba(150,120,90,.8)'; c.lineWidth = 2; c.beginPath(); c.moveTo(-18, -6); c.lineTo(10, -14); c.lineTo(20, 4); c.lineTo(-8, 12); c.closePath(); c.fill(); c.stroke(); c.restore(); } },
  };
}
// ROCKY : elle casse des coquillages à coups de poing.
function activiteRocky(T, S, JEU) {
  const d0 = apresMuet(S), coups = [];
  for (let a = d0; a < S.fin - 2; a += 4.5) if (libre(a + 1.6, JEU, .4) > .99) coups.push(a);
  coups.forEach(a => son('poing', a + 1.6, .3));
  return {
    frappe: (t) => { let f = 0; for (const a of coups) f = Math.max(f, fenetre(t, a + 1.55, a + 1.9, .05)); return f; },
    dessine: (c, t, x, y, s) => coups.forEach(a => { const d = t - a; if (d < 0 || d > 3) return; const arrive = easeOut(clamp(d / 1)), casse = clamp((d - 1.6) / .8);
      c.save(); c.globalAlpha = 1 - sstep(2.5, 3, d); coquillage(c, lerp(x + 1100 * s, x + 600 * s, arrive), y, 1.1, casse, t); c.restore(); }),
  };
}

// ===================================================================== épisodes 4 à 8 (sectionAnimal : cfg.activite / cfg.activiteFond, o.act = 0..1 quand l'animal est libre)
const pulse = (t, per, a, b, ph = 0) => { const [, p] = cycle(t, per, ph); return fenetre(p, a, b, .06); };
function copeaux(c, x, y, t, k, coul = '#e8c48a', n = 8, per = .9) {
  for (let i = 0; i < n; i++) { const [m, p] = cycle(t, per, i * per / n), h = hash(m * 11 + i);
    c.save(); c.globalAlpha = k * (1 - p); c.translate(x - p * (120 + h * 220), y - Math.sin(p * Math.PI) * (120 + h * 120) + p * 80); c.rotate(p * 9 + i); c.fillStyle = coul; c.strokeStyle = BRUN; c.lineWidth = 2.5;
    c.beginPath(); c.ellipse(0, 0, 13, 5, 0, 0, 7); c.fill(); c.stroke(); c.restore(); }
}
function souche(c, x, y, s, entaille) {
  c.save(); c.translate(x, y); c.scale(s, s); const e = 18 + entaille * 30;
  trace(c, lisse([[-55, 0], [-50, -110], [-e, -150], [-50, -190], [-48, -320], [48, -320], [50, -190], [e, -150], [50, -110], [55, 0]], true), '#9a6a3a', 7);
  c.strokeStyle = 'rgba(60,35,15,.5)'; c.lineWidth = 4; for (const dx of [-25, 0, 25]) { c.beginPath(); c.moveTo(dx, -300); c.lineTo(dx, -200); c.moveTo(dx, -100); c.lineTo(dx, -10); c.stroke(); }
  c.fillStyle = '#f0d49a'; c.beginPath(); c.ellipse(0, -150, e - 4, 22, 0, 0, 7); c.fill(); c.restore();
}
function fil(c, x0, y0, x1, y1, k, t) { c.save(); c.globalAlpha = k * (.6 + .3 * Math.sin(t * 5)); c.strokeStyle = '#fff'; c.lineWidth = 3; c.beginPath(); c.moveTo(x0, y0); c.quadraticCurveTo((x0 + x1) / 2, (y0 + y1) / 2 + 40, x1, y1); c.stroke(); c.restore(); }
function sable(c, x, y, t, k, coul = '230,215,170') { for (let i = 0; i < 7; i++) { const [m, p] = cycle(t, 1.2, i * .17), h = hash(m * 5 + i); nuage(c, x - p * (80 + h * 140), y - p * 60 - h * 30, 14 + p * 36, k * (1 - p) * .7, coul); } }
function boulettes(c, x, y, n) { const rangs = [4, 3, 2, 1]; let k = 0; for (let r = 0; r < 4; r++) for (let i = 0; i < rangs[r]; i++) { if (k++ >= n) return; rond(c, x + (i - (rangs[r] - 1) / 2) * 34, y - 17 - r * 30, 18, (i + r) % 2 ? '#a86a3a' : '#b87a44'); c.strokeStyle = BRUN; c.lineWidth = 3; c.beginPath(); c.arc(x + (i - (rangs[r] - 1) / 2) * 34, y - 17 - r * 30, 18, 0, 7); c.stroke(); } }

// ===================================================================== épisode 5
const phase = (t, per, ph = 0) => cycle(t, per, ph)[1];
function langue(c, x0, y0, x1, y1, k, coul = '#e8708a') { if (k <= 0) return; const x = lerp(x0, x1, k), y = lerp(y0, y1, k); c.save(); c.lineCap = 'round'; c.strokeStyle = BRUN; c.lineWidth = 14; c.beginPath(); c.moveTo(x0, y0); c.lineTo(x, y); c.stroke(); c.strokeStyle = coul; c.lineWidth = 8; c.stroke(); rond(c, x, y, 9, coul); c.restore(); }
function papillon(c, x, y, s, t, coul = '#d8c8a0') { c.save(); c.translate(x, y); c.scale(s, s); const b = Math.abs(Math.sin(t * 18)); c.fillStyle = coul; c.strokeStyle = BRUN; c.lineWidth = 3; for (const sg of [-1, 1]) { c.beginPath(); c.ellipse(sg * 14 * b, -6, 18 * b + 3, 14, sg * .5, 0, 7); c.fill(); c.stroke(); } c.fillStyle = '#5a4030'; c.beginPath(); c.ellipse(0, 0, 5, 14, 0, 0, 7); c.fill(); c.restore(); }
function coleo(c, x, y, s, t, ang = 0, vole = 0, dir = 1) { c.save(); c.translate(x, y); c.rotate(ang); c.scale(s * dir, s); c.strokeStyle = BRUN; c.lineWidth = 3;
  if (vole) { c.fillStyle = 'rgba(220,240,255,.7)'; const b = Math.sin(t * 60) * .4; for (const sg of [-1, 1]) { c.save(); c.rotate(sg * (.7 + b)); c.beginPath(); c.ellipse(0, -18, 8, 18, 0, 0, 7); c.fill(); c.stroke(); c.restore(); } }
  else for (let i = -1; i <= 1; i++) { c.beginPath(); c.moveTo(i * 8, 4); c.lineTo(i * 11 + Math.sin(t * 20 + i) * 3, 14); c.stroke(); }
  c.fillStyle = '#2a6a4a'; c.beginPath(); c.ellipse(0, 0, 16, 11, 0, 0, 7); c.fill(); c.stroke(); c.fillStyle = '#1a1a1a'; c.beginPath(); c.arc(15, 0, 6, 0, 7); c.fill(); c.fillStyle = 'rgba(255,255,255,.45)'; c.beginPath(); c.ellipse(-3, -4, 8, 3, 0, 0, 7); c.fill(); c.restore(); }
function fourmiPetite(c, x, y, s, t, dir = 1, coul = '#3a2418', marche = 1) { c.save(); c.translate(x, y); c.scale(s * dir, s); c.strokeStyle = BRUN; c.lineWidth = 3;
  for (let i = -1; i <= 1; i++) { const a = Math.sin(t * 22 * marche + i * 2) * 5; c.beginPath(); c.moveTo(i * 9, -8); c.lineTo(i * 12 + a, 4); c.stroke(); }
  c.beginPath(); c.moveTo(30, -16); c.quadraticCurveTo(40, -32, 48, -28); c.stroke();
  for (const [px, r] of [[-20, 11], [2, 8], [24, 9]]) { c.fillStyle = coul; c.beginPath(); c.arc(px, -12, r, 0, 7); c.fill(); c.stroke(); } c.restore(); }
function crevette(c, x, y, s, t) { c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = '#f0a090'; c.strokeStyle = BRUN; c.lineWidth = 3; for (let i = 0; i < 4; i++) { c.beginPath(); c.ellipse(-i * 11, Math.sin(t * 8 + i) * 2 + i * 3, 9 - i, 7 - i, 0, 0, 7); c.fill(); c.stroke(); } c.beginPath(); c.moveTo(6, -4); c.lineTo(30, -16); c.stroke(); c.restore(); }
// Laurent : un papillon de nuit approche, il lève lentement la patte, l'attrape… et se lèche
const etatLaurent = (t) => { const p = phase(t, 8); return { bras: fenetre(p, .3, .66, .12), leche: fenetre(p, .7, .92, .05), p }; };
function activiteLaurent(c, t, k) { if (k <= .05) return; const { p } = etatLaurent(t); if (p < .55) { const u = p / .55; papillon(c, lerp(1750, 1340, easeOut(u)) + Math.sin(t * 5) * 30 * (1 - u), 215 + Math.sin(t * 3.3) * 50 * (1 - u), 2.2, t); } }
// Pierrot : des scarabées (sa source de poison) arrivent en vol, clac
const etatPierrot = (t) => { const p = phase(t, 5.5); return { chante: fenetre(p, .5, .66, .04), p }; };
function activitePierrot(c, t, k) { if (k <= .05) return; const { p } = etatPierrot(t); if (p < .58) { const u = p / .58; coleo(c, lerp(1880, 1525, u ** .8), 260 + Math.sin(u * 9) * 40 * (1 - u) + 76 * u, 2.3, t, 0, 1, -1); } else if (p < .66) coleo(c, 1520, 338, 2.3 * (1 - (p - .58) / .08), t, 0, 0, -1); }
// Patrice : fouille la vase avec le bec, nuages de boue, petites proies gobées
function activitePatrice(c, t, k) { if (k <= .05) return; const bx = 1150 + 330 * 1.25, by = GSOL - 20; for (let i = 0; i < 5; i++) { const [m, p] = cycle(t, 1.6, i * .32), h = hash(m * 3 + i); nuage(c, bx + 30 - p * (60 + h * 120), by - p * (40 + h * 50), 16 + p * 40, k * (1 - p) * .8, '120,90,60'); }
  const [m, p] = cycle(t, 4.5); if (p < .5) crevette(c, bx + 200 - p * 340, by - 20 + Math.sin(p * 20) * 8, 2.2, t); else if (p < .58) crevette(c, bx + 30, by - 20, 2.2 * (1 - (p - .5) / .08), t); }
// Bertrand : une fourmi s'approche par derrière… PSCHHHT, elle repart en fumant
const etatBertrand = (t) => { const p = phase(t, 6.5); return { jet: fenetre(p, .5, .64, .02), p }; };
function activiteBertrand(c, t, k) { if (k <= .05) return; const { p } = etatBertrand(t), y = GSOL + 4; if (p < .52) fourmiPetite(c, lerp(250, 610, easeOut(p / .52)), y, 2.6, t, 1); else { const u = (p - .52) / .48; fourmiPetite(c, lerp(610, -100, u ** 1.5), y, 2.6, t * 2, -1, u < .15 ? '#3a2418' : '#1a1a1a'); for (let i = 0; i < 3; i++) nuage(c, lerp(610, -100, u ** 1.5) + 40 + i * 30, y - 70 - i * 34 - Math.sin(t * 6 + i) * 6, 18 + i * 7, (1 - u) * .8, '200,200,200'); } }
// Corinne : un poisson passe, entonnoir, harpon, aspiré
const etatCorinne = (t) => { const p = phase(t, 9); return { entonnoir: fenetre(p, .36, .8, .06), harpon: fenetre(p, .52, .64, .02), p }; };
function activiteCorinne(c, t, k) { if (k <= .05) return; const { p } = etatCorinne(t), hx = 1150 + 250 * 1.3, hy = GSOL - 10 * 1.3;
  if (p < .55) poissonFin(c, lerp(2000, hx + 330, easeOut(p / .55)), hy - 40 + Math.sin(t * 4) * 20 * (1 - p), 2.4, Math.PI + Math.sin(t * 9) * .08, '#f4b040');
  else if (p < .78) { const u = clamp((p - .64) / .14); poissonFin(c, lerp(hx + 330, hx + 40, u), hy - 40 + 30 * u, 2.4 * (1 - u * .7), Math.PI + .3, '#c8c0a0'); } }
// Dorothée : une file de fourmis passe devant elle, la langue en attrape une toutes les 3 s
const etatDorothee = (t) => { const [m, p] = cycle(t, 3.2); return { lg: fenetre(p, .45, .62, .07), p, m }; };
function activiteDorothee(c, t, k) { if (k <= .05) return; const { p, lg } = etatDorothee(t), mx = 1250 + 206 * 1.25, my = GSOL - 96 * 1.25, ay = GSOL + 8;
  for (let i = 0; i < 5; i++) { const x = 1980 - ((t * 70 + i * 180) % 900); if (Math.abs(x - 1700) < 30 && p > .5 && p < .62) continue; fourmiPetite(c, x, ay, 1.6, t + i, -1); }
  langue(c, mx, my, 1700, ay - 12, lg); }

// ===================================================================== épisode 6
function pigeonVol(c, x, y, s, t, dir = 1) { c.save(); c.translate(x, y); c.scale(s * dir, s); const b = Math.sin(t * 14) * .7; c.strokeStyle = BRUN; c.lineWidth = 3;
  c.fillStyle = '#8a94a4'; c.save(); c.rotate(-.3 - b); c.beginPath(); c.ellipse(-6, -30, 14, 34, -.2, 0, 7); c.fill(); c.stroke(); c.restore();
  c.fillStyle = '#a8b0bc'; c.beginPath(); c.ellipse(0, 0, 40, 20, 0, 0, 7); c.fill(); c.stroke(); c.fillStyle = '#6a7484'; c.beginPath(); c.moveTo(-36, -4); c.lineTo(-64, -12); c.lineTo(-64, 10); c.closePath(); c.fill(); c.stroke();
  c.fillStyle = '#7a8494'; c.beginPath(); c.arc(36, -10, 15, 0, 7); c.fill(); c.stroke(); c.fillStyle = '#e8a040'; c.beginPath(); c.moveTo(49, -10); c.lineTo(60, -6); c.lineTo(49, -3); c.fill(); rond(c, 40, -14, 3, '#c03020'); c.restore(); }
function plume(c, x, y, s, ang) { c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); c.fillStyle = '#d8dce4'; c.strokeStyle = BRUN; c.lineWidth = 2; c.beginPath(); c.ellipse(0, 0, 16, 6, 0, 0, 7); c.fill(); c.stroke(); c.beginPath(); c.moveTo(-18, 0); c.lineTo(16, 0); c.stroke(); c.restore(); }
// Hugo : un banc de sardines tourne devant lui, coup d'épée, deux sardines sonnées
const etatHugo = (t) => { const p = phase(t, 7); return { coup: Math.sin(clamp((p - .5) / .14) * Math.PI), p }; };
function activiteHugo(c, t, k) { if (k <= .05) return; const { p } = etatHugo(t), cx = 1740, cy = 610, ser = p > .5 && p < .64 ? .55 : 1;
  c.save(); c.globalAlpha = k; for (let i = 0; i < 16; i++) { const a = t * 1.6 + i * .39, r = (90 + hash(i) * 80) * ser; sardine(c, cx + Math.cos(a) * r * 1.4, cy + Math.sin(a) * r * .6, 1.25, a + Math.PI / 2); }
  if (p > .6) { const u = (p - .6) / .4; for (let i = 0; i < 2; i++) { const x = 1640 + i * 90, y = 590 - u * 160 - i * 30; c.save(); c.globalAlpha = k * (1 - u); sardine(c, x, y, 1.3, Math.PI * .5 + u * 6 + i); etoile(c, x + Math.cos(t * 6 + i) * 34, y - 34, 11, '#ffd23f'); c.restore(); } }
  c.restore(); }
// Gaston : sprint aller-retour… puis il souffle, langue pendante
const etatGaston = (t) => { const p = phase(t, 12); const run = fenetre(p, 0, .3, .03); return { course: run, dx: Math.sin(clamp(p / .3) * Math.PI * 2) * 380, epuise: fenetre(p, .34, .95, .05), p }; };
function activiteGaston(c, t, k) { if (k <= .05) return; const { course, dx, epuise } = etatGaston(t); if (course > .1) sable(c, 1050 + dx * k - 220, GSOL - 20, t, k * course, '210,180,120');
  if (epuise > .3) for (let i = 0; i < 2; i++) { const [m, q] = cycle(t, 1.1, i * .55); rond(c, 1050 + 250 + 70 + i * 20, GSOL - 300 - 40 + q * 90, 7 * (1 - q), `rgba(140,200,255,${k * (1 - q)})`); } }
// Thibault : sprint, arrêt net (il ne voit plus rien), re-sprint
const etatThibault = (t) => { const [m, p] = cycle(t, 3.4), run = fenetre(p, 0, .42, .03), u = easeOut(clamp(p / .42)), aller = m % 2 === 0; return { course: run, dx: aller ? u * 300 : 300 - u * 300, flip: !aller, stop: p > .45 }; };
function activiteThibault(c, t, k) { if (k <= .05) return; const { course, dx, flip } = etatThibault(t); if (course > .1) sable(c, 1050 + dx * k + (flip ? 220 : -60), GSOL - 10, t, k * course); }
// Odile : un moucheron passe entre ses mâchoires… CLAC, éjecté
const etatOdile = (t) => { const p = phase(t, 4.2); return { ferme: fenetre(p, .5, .62, .01), p }; };
function activiteOdile(c, t, k) { if (k <= .05) return; const { p } = etatOdile(t), jx = 1050 + 280 * 1.35, jy = GSOL - 134 * 1.35;
  if (p < .5) mouche(c, lerp(1900, jx + 20, easeOut(p / .5)) + Math.sin(t * 7) * 30 * (1 - p * 2), jy - 120 * (1 - p * 2) + Math.sin(t * 9) * 16, 1.8, t);
  else { const u = (p - .5) / .5; c.save(); c.translate(jx + u * 900, jy - Math.sin(u * Math.PI) * 420 - u * 200); c.rotate(u * 25); mouche(c, 0, 0, 1.8, t); c.restore(); if (u < .2) etoile(c, jx + 10, jy, 40 * (1 - u * 5), '#fff6b0'); } }
// Martine : elle vole bouche ouverte dans un nuage de moucherons
const etatMartine = (t) => { const p = phase(t, 2.6); return { bouche: fenetre(p, .4, .7, .06), p }; };
function activiteMartine(c, t, k) { if (k <= .05) return; const { p } = etatMartine(t), mx = 1100 + Math.sin(t * .9) * 60 + 190 * 1.05, my = 460 + Math.sin(t * 1.4) * 40 - 6;
  for (let i = 0; i < 9; i++) { const h = hash(i * 7); rond(c, 1500 + h * 400 + Math.sin(t * 3 + i) * 30, 300 + hash(i * 3) * 340 + Math.cos(t * 4 + i) * 20, 5, `rgba(40,30,30,${k * .8})`); }
  if (p < .6) mouche(c, lerp(mx + 300, mx + 10, p / .6), my + Math.sin(t * 8) * 20 * (1 - p), 1.3, t); }
// Frédéric : il plane, repère un pigeon plus bas, pique… le rate de peu, plumes
const etatFrederic = (t) => { const p = phase(t, 11), u = clamp((p - .42) / .3); return { pique: fenetre(p, .42, .72, .02), dy: Math.sin(u * Math.PI) * 360, p, u }; };
function activiteFrederic(c, t, k) { if (k <= .05) return; const { p, u } = etatFrederic(t), px = lerp(500, 1900, p) + (p > .57 ? (p - .57) * 1400 : 0);
  pigeonVol(c, px, 1010 - (p > .57 ? (p - .57) * 300 : 0), 1.3, t * (p > .57 ? 2 : 1));
  if (p > .55) { const q = clamp((p - .55) / .35); c.save(); c.globalAlpha = k * (1 - q); for (let i = 0; i < 6; i++) plume(c, 1200 + (hash(i) - .5) * 200 * q + 30, 990 + q * 120 + i * 10, 1.4, t * 2 + i); c.restore(); } }

// ===================================================================== épisode 7
function bulles(c, x, y, t, k, n = 6, per = 2.2, h = 300) { for (let i = 0; i < n; i++) { const [m, p] = cycle(t, per, i * per / n), hh = hash(m * 7 + i); c.save(); c.globalAlpha = k * (1 - p) * .8; c.strokeStyle = 'rgba(230,250,255,.95)'; c.lineWidth = 3; c.beginPath(); c.arc(x + (hh - .5) * 60 + Math.sin(p * 9 + i) * 12, y - p * h, 6 + hh * 8, 0, 7); c.stroke(); c.restore(); } }
function algue(c, x, y, hauteur, t, coul = '#3a8a4a') { c.save(); c.lineCap = 'round'; c.strokeStyle = BRUN; c.lineWidth = 26; c.beginPath(); c.moveTo(x, y); for (let i = 1; i <= 10; i++) c.lineTo(x + Math.sin(t * 1.3 + i * .6) * 14 * i / 10, y - hauteur * i / 10); c.stroke(); c.strokeStyle = coul; c.lineWidth = 16; c.stroke(); c.restore(); }
// Brigitte : elle sonde la terre avec son long bec et en tire des vers
const etatBrigitte = (t) => { const p = phase(t, 5); return { renifle: fenetre(p, .1, .5, .05) * (Math.sin(t * 14) > 0 ? 1 : .4), p }; };
function activiteBrigitte(c, t, k) { if (k <= .05) return; const { p } = etatBrigitte(t), bx = 1100 + 356 * 1.2, by = GSOL - 42 * 1.2 + 30;
  if (p > .1 && p < .5) for (let i = 0; i < 4; i++) { const [m, q] = cycle(t, .7, i * .17); motte(c, bx + 20 + q * (40 + hash(m + i) * 80), by - Math.sin(q * Math.PI) * 70, 9 * (1 - q * .5), q * 5, '#6a4426'); }
  if (p > .5 && p < .8) { const u = (p - .5) / .3; c.save(); c.globalAlpha = k * (u < .8 ? 1 : (1 - u) * 5); c.translate(bx + 6, by + 10 - u * 30); c.rotate(1.4); ver(c, 0, 0, 1.3 * (1 - u * .6), t); c.restore(); } }
// Sabine : elle creuse, ses bébés grignotent sa peau (vrai menu des bébés cécilies)
function activiteSabine(c, t, k) { if (k <= .05) return; const hx = 600, hy = GSOL - 70;
  for (let i = 0; i < 4; i++) { const [m, q] = cycle(t, .9, i * .22); motte(c, hx - 30 - q * (60 + hash(m + i) * 90), hy - Math.sin(q * Math.PI) * 80, 11, q * 5, '#5a3a22'); }
  const bb = [[820, GSOL - 150, -1], [1010, GSOL - 160, 1], [1200, GSOL - 150, -1], [1390, GSOL - 160, 1]];
  c.save(); c.globalAlpha = k; bb.forEach(([x, y, d], i) => { const n = Math.sin(t * 6 + i * 2) * 8; c.save(); c.translate(x + n * d, y); c.scale(d, 1); ver(c, 0, 0, .9, t + i, '#b8a0b8'); c.restore(); const [m, q] = cycle(t, 1.3, i * .3); rond(c, x + d * 40 + q * 20 * d, y - 6 - q * 20, 5 * (1 - q), '#f0e0d8'); }); c.restore(); }
// Pascale : nage à plat et gobe les crevettes qui passent
const etatPascale = (t) => { const p = phase(t, 5.5); return { dx: fenetre(p, .5, .62, .04) * 40, nage: Math.sin(t * 1.2) * 30, p }; };
function activitePascale(c, t, k) { if (k <= .05) return; const { p, nage } = etatPascale(t), mx = 1050 + nage + 300 * 1.3, my = GSOL - 40 - 34 * 1.3; bulles(c, 1050 - 200, GSOL - 80, t, k * .7, 4);
  if (p < .52) crevette(c, lerp(1900, mx + 30, easeOut(p / .52)), my - 30 + Math.sin(t * 5) * 20 * (1 - p), 1.8, t); else if (p < .6) crevette(c, mx + 10, my, 1.8 * (1 - (p - .52) / .08), t); }
// Marcel : il se dandine dans le blizzard (et protège l'œuf quand il l'a)
function activiteMarcel(c, t, k) { if (k <= .05) return; c.save(); c.globalAlpha = k; for (let i = 0; i < 40; i++) { const h = hash(i * 3), x = ((h * 2400 - t * (180 + h * 160)) % 2400 + 2400) % 2400 - 200, y = ((hash(i * 5) * 1200 + t * (90 + h * 80)) % 1200) - 60; rond(c, x, y, 3 + h * 5, 'rgba(255,255,255,.85)'); } c.restore(); }
// Hippolyte : accroché à son algue, il aspire des crevettes
const etatHippolyte = (t) => { const p = phase(t, 4.6); return { p }; };
function activiteHippolyteFond(c, t, k) { algue(c, 1150 - 10, GSOL + 60, 380, t); algue(c, 1150 - 120, GSOL + 60, 300, t + 1, '#4a9a5a'); }
function activiteHippolyte(c, t, k) { if (k <= .05) return; const { p } = etatHippolyte(t), mx = 1150 + 150, my = GSOL - 20 - 360;
  if (p < .55) crevette(c, lerp(1750, mx + 34, easeOut(p / .55)), my + 60 * (1 - p * 1.8) + Math.sin(t * 4) * 16, 1.4, t);
  else if (p < .62) { const u = (p - .55) / .07; crevette(c, lerp(mx + 34, mx + 6, u), my, 1.4 * (1 - u), t); for (let i = 0; i < 3; i++) rond(c, mx + 30 + i * 18, my - 10 + Math.sin(i) * 8, 4, 'rgba(230,250,255,.8)'); } }
// Odette : elle souffle de l'eau propre sur ses œufs et les nettoie
function activiteOdette(c, t, k) { if (k <= .05) return; const x0 = 1150 + 70 * 1.05, y0 = GSOL - 20 - 200 * 1.05;
  for (let i = 0; i < 10; i++) { const [m, p] = cycle(t, 1.4, i * .14), h = hash(m * 3 + i); c.save(); c.globalAlpha = k * (1 - p) * .9; c.strokeStyle = 'rgba(220,245,255,.95)'; c.lineWidth = 4; c.beginPath(); c.arc(lerp(x0, 1150 - 140 + h * 300, p), lerp(y0, GSOL - 50, p) + Math.sin(p * 8) * 10, 9 + h * 9, 0, 7); c.stroke(); c.restore(); }
  for (let i = 0; i < 5; i++) { const [m, p] = cycle(t, 2.4, i * .48), h = hash(m * 5 + i); rond(c, 1150 - 140 + h * 300 + p * 160, GSOL - 50 - p * 120, 8 * (1 - p), `rgba(120,100,60,${k * (1 - p)})`); } }

// ===================================================================== épisode 8
function sourisD(c, x, y, s, dir = 1) { c.save(); c.translate(x, y); c.scale(dir, 1); souris(c, 0, 0, s); c.restore(); }
function ondesSon(c, x, y, t, k, dir = -1, coul = '255,255,255') { for (let i = 0; i < 3; i++) { const q = (t * 2 + i / 3) % 1; c.save(); c.globalAlpha = k * (1 - q) * .8; c.strokeStyle = `rgba(${coul},1)`; c.lineWidth = 5; c.beginPath(); c.arc(x, y, 20 + q * 140, dir < 0 ? Math.PI - .6 : -.6, dir < 0 ? Math.PI + .6 : .6); c.stroke(); c.restore(); } }
// Mélanie : une chauve-souris arrive en sonar… zigzag, ratée
const etatMelanie = (t) => { const p = phase(t, 6.5), e = fenetre(p, .44, .9, .1), u = clamp((p - .44) / .46); return { dx: Math.sin(u * Math.PI * 3) * 90 * e, dy: Math.sin(u * Math.PI) * 170 * e, p }; };
function activiteMelanie(c, t, k) { if (k <= .05) return; const { p } = etatMelanie(t); let bx, by;
  if (p < .5) { const u = p / .5; bx = lerp(2150, 1220, u); by = lerp(380, 630, u); } else { const u = (p - .5) / .5; bx = lerp(1220, 300, u); by = lerp(630, 200, u) - Math.sin(u * 3) * 60; }
  c.save(); c.globalAlpha = k; chauveSouris(c, bx, by, .7, t, 1); c.restore(); if (p < .5) ondesSon(c, bx - 60, by, t, k, -1, '200,220,255'); }
// Raymond : une souris passe et repasse, il la suit, langue, sonnette
const etatRaymond = (t) => { const p = phase(t, 8), mx = 1500 + Math.sin(p * Math.PI * 2) * 260; return { mx, dir: Math.cos(p * Math.PI * 2) > 0 ? 1 : -1, sonnette: fenetre(p, .2, .35, .05) + fenetre(p, .7, .85, .05) }; };
function activiteRaymond(c, t, k) { if (k <= .05) return; const { mx, dir } = etatRaymond(t); c.save(); c.globalAlpha = k; sourisD(c, mx, GSOL + 10 + Math.abs(Math.sin(t * 14)) * -6, .32, dir); c.restore(); }
// Éléonore : douche à la trompe, puis elle tape du pied
const etatEleonore = (t) => { const p = phase(t, 9); return { trompe: fenetre(p, .05, .55, .1), patte: fenetre(p, .65, .75, .03) + fenetre(p, .82, .92, .03), p }; };
function activiteEleonore(c, t, k) { if (k <= .05) return; const { p, trompe } = etatEleonore(t), tx = 900 + lerp(430, 560, trompe) * .8, ty = GSOL + 40 + lerp(-120, -560, trompe) * .8;
  if (p > .15 && p < .5) for (let i = 0; i < 18; i++) { const [m, q] = cycle(t, .8, i * .8 / 18), h = hash(m * 3 + i); rond(c, tx - q * (140 + h * 260), ty - Math.sin(q * 2.4) * 120 + q * q * 200, 7 + h * 5, `rgba(140,200,255,${k * (1 - q * .6)})`); }
  for (const [a, b] of [[.65, .75], [.82, .92]]) if (p > b && p < b + .1) { const u = (p - b) / .1; nuage(c, 900 + 280 * .8, GSOL + 40, 30 + u * 60, k * (1 - u), '210,180,130'); } }
// Hector : il tourne la tête… repère une souris dans la paille, plonge, la rate
const etatHector = (t) => { const p = phase(t, 12), u = clamp((p - .5) / .3); return { tourne: Math.sin(clamp((p - .08) / .3) * Math.PI) * 1.4, vol: fenetre(p, .5, .8, .03), dx: -Math.sin(u * Math.PI) * 480, dy: Math.sin(u * Math.PI) * 330, p, u }; };
function activiteHector(c, t, k) { if (k <= .05) return; const { p, u } = etatHector(t), mx = 640 + (p > .62 ? (p - .62) * 1600 : 0); if (p < .95) { c.save(); c.globalAlpha = k; sourisD(c, mx, GSOL - 10, .26, p > .62 ? -1 : 1); c.restore(); }
  if (p > .62 && p < .8) for (let i = 0; i < 8; i++) { const q = clamp((p - .62) / .18); c.save(); c.globalAlpha = k * (1 - q); c.translate(640 + (hash(i) - .5) * 260 * q, GSOL - 40 - Math.sin(q * 3) * 120 * hash(i + 3)); c.rotate(i + q * 5); c.fillStyle = '#e8c860'; c.fillRect(-18, -3, 36, 6); c.restore(); } }
// Étienne : il tapote la terre avec son étoile et aspire un ver
const etatEtienne = (t) => { const p = phase(t, 4.4); return { tapote: fenetre(p, .1, .55, .05), p }; };
function activiteEtienne(c, t, k) { if (k <= .05) return; const { p } = etatEtienne(t), ex = 1050 + 262 * 1.6, ey = GSOL - 96 * 1.6;
  if (p < .55) { c.save(); c.globalAlpha = k; ver(c, lerp(ex + 260, ex + 70, easeOut(p / .55)), ey + 60, 1.4, t); c.restore(); }
  else if (p < .66) { const u = (p - .55) / .11; ver(c, lerp(ex + 70, ex + 10, u), ey + 20 * (1 - u), 1.4 * (1 - u), t * 2); } }
// Colette : sur la plage de nuit, elle creuse son nid, le sable vole derrière elle
function activiteColette(c, t, k) { if (k <= .05) return; sable(c, 1150 - 200, GSOL - 30, t, k, '220,200,150'); sable(c, 1150 - 120, GSOL - 20, t + .6, k * .8, '220,200,150'); }
