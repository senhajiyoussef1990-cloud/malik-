// Jeu d'acteur : les animaux réagissent à la voix off.
// Une action = [début, durée, type, opts] ; opts.e = symbole (émotion) au-dessus de la tête.
// jouer() déforme l'animal (saut, écrasement, frisson, penché, fierté…) autour de son point d'origine,
// lui donne une expression (yeux, sourire, regard) et dessine les symboles d'émotion.
// Ancres : position de l'œil dans le repère de l'animal, et taille de référence des symboles (unités de l'animal).
const ANCRES = { grenouille: [140, -172, 43], rat: [206, -118, 47], requin: [362, -50, 95], tardi: [206, -168, 90], axo: [112, -50, 105], meduse: [0, -105, 60], opossum: [205, -160, 45], drongo: [80, -262, 45], coucou: [92, -300, 50], rousserolle: [60, -196, 35], luciole: [132, -6, 55], mante: [115, -300, 45], pieuvre: [10, -60, 70], suricate: [54, -318, 40], puce: [165, -122, 45], fourmi: [248, -150, 50], croco: [362, -192, 80], bousier: [196, -100, 45], acarien: [120, -110, 45], crevette: [276, -215, 50] };

// enveloppe d'une action : monte en .18 s, redescend sur .25 s
const env = (t, a, d) => fenetre(t, a, a + d, Math.min(.25, d / 3));
const bosse = (p) => Math.sin(clamp(p) * Math.PI);

function jeu(t, actions) {
  const r = { dx: 0, dy: 0, rot: 0, sx: 1, sy: 1, ferme: 0, sourire: 0, regard: null, emotes: [], marche: 0 };
  for (const [a, d, type, o = {}] of actions) {
    if (t < a - .3 || t > a + d + .4) continue;
    const k = env(t, a, d), p = (t - a) / d;
    if (k <= 0) continue;
    switch (type) {
      case 'hop': { const n = o.n || 1, h = o.h || 110, q = clamp(p) * n, f = q - Math.floor(q); r.dy -= Math.sin(f * Math.PI) * h * (p < 1 ? 1 : 0); const ec = f < .12 || f > .88 ? .12 : -.06; r.sy *= 1 + ec * (p < 1 ? 1 : 0); r.sx *= 1 - ec * .6 * (p < 1 ? 1 : 0); r.sourire += .5 * k; break; }
      case 'take': { const b = bosse(p * 2.2); r.sy *= 1 + .22 * b; r.sx *= 1 - .1 * b; r.dy -= 45 * b; r.regard = [-.1, .25]; if (!o.e) r.emotes.push(['!', k, a]); break; }
      case 'tremble': r.dx += Math.sin(t * 70) * 7 * k; r.rot += Math.sin(t * 55) * .012 * k; r.sourire -= .5 * k; break;
      case 'penche': r.rot += (o.a || .12) * k; r.regard = [-.1, .25]; break;
      case 'fier': r.sx *= 1 + .07 * k; r.sy *= 1 + .09 * k; r.rot -= .05 * k; r.ferme = Math.max(r.ferme, .4 * k); r.sourire += .8 * k; r.regard = [-.1, .25]; break;
      case 'non': r.rot += Math.sin(t * 14) * .07 * k; r.sourire -= .3 * k; break;
      case 'oui': r.sy *= 1 - .05 * Math.abs(Math.sin(t * 9)) * k; r.dy += 6 * Math.abs(Math.sin(t * 9)) * k; r.sourire += .3 * k; break;
      case 'danse': r.rot += Math.sin(t * 8) * .1 * k; r.dy -= Math.abs(Math.sin(t * 8)) * 28 * k; r.dx += Math.sin(t * 8) * 12 * k; r.sourire += .9 * k; r.ferme = Math.max(r.ferme, .3 * k); break;
      case 'tourne': r.sx *= lerp(1, -1, ease(k)); break;
      case 'retrecit': r.sx *= 1 - .14 * k; r.sy *= 1 - .18 * k; r.dx += Math.sin(t * 60) * 4 * k; r.sourire -= .7 * k; r.regard = [-.1, .3]; break;
      case 'gonfle': r.sx *= 1 + .12 * k; r.sy *= 1 + .1 * k; r.ferme = Math.max(r.ferme, .9 * k); r.sourire -= .4 * k; break;
      case 'dort': r.ferme = Math.max(r.ferme, k); r.sy *= 1 - .03 * Math.sin(t * 2.5) * k; if (!o.e) r.emotes.push(['zzz', k, a]); break;
      case 'rire': r.dy -= Math.abs(Math.sin(t * 17)) * 16 * k; r.ferme = Math.max(r.ferme, .7 * k); r.sourire += 1.4 * k; r.rot += Math.sin(t * 17) * .02 * k; break;
      case 'boude': r.rot -= .05 * k; r.sourire -= 1 * k; r.ferme = Math.max(r.ferme, .45 * k); if (!o.e) r.emotes.push(['colere', k, a]); break;
      case 'regarde': r.regard = o.r; break;
      case 'clin': r.ferme = Math.max(r.ferme, bosse(p) > .3 ? 1 : 0); r.sourire += .6 * k; break;
      case 'triste': r.sourire -= 1 * k; r.ferme = Math.max(r.ferme, .35 * k); r.sy *= 1 - .04 * k; r.regard = [.1, .5]; if (!o.e) r.emotes.push(['larme', k, a]); break;
      case 'emote': break;
    }
    if (o.e) r.emotes.push([o.e, k, a]);
    if (o.ferme !== undefined) r.ferme = Math.max(r.ferme, o.ferme * k);
    if (o.regard) r.regard = o.regard;
  }
  return r;
}
// regard vivant par défaut : il alterne entre la caméra et ailleurs, avec de petits mouvements d'yeux
function regardVivant(t, graine = 1, defaut = [.5, 0]) {
  const n = Math.floor(t / 2.7 + hash(graine) * 3), h = hash(n * 3.7 + graine);
  const cible = h < .45 ? [-.12, .25] : h < .75 ? defaut : [defaut[0] * -.4 + (hash(n + 9) - .5) * .4, (hash(n + 5) - .3) * .4];
  return [cible[0] + Math.sin(t * 1.7 + graine) * .04, cible[1] + Math.cos(t * 1.3 + graine) * .03];
}

// dessine un animal avec son jeu ; dessin(o) reçoit l'expression calculée (regard, ferme, sourire)
// base = { ferme, sourire, regard } de la scène ; renvoie le jeu pour d'éventuels besoins
// ouverture muette d'un animal : son petit numéro en musique, puis il se fait surprendre par le narrateur
function muetJeu(sid) {
  if (typeof MUET === 'undefined' || !MUET[sid] || !TL.S[sid]) return [];
  const a = TL.S[sid].debut + .7, d = MUET_D - .5, sec = EP.sections.find((x) => x.id === sid), r = TL.R[sec.repliques[0]];
  // l'animal est « pris sur le fait » au début de la dernière phrase de l'approche (avant « Numéro… »)
  const fin = Math.max(1, r.saute || 1); let j = fin - 1; while (j > 0 && !/[.!?…]$/.test(r.mots[j - 1][2])) j--;
  const pris = r.t + (r.mots[j] ? r.mots[j][0] : 0);
  const R = {
    danse: [[a, d, 'danse', { e: 'notes' }]],
    dort: [[a, d + .3, 'dort']],
    mort: [[a, d + .3, 'dort', { e: '_' }]],
    immobile: [],
    fier: [[a, 1.1, 'fier', { e: 'etoiles' }], [a + 1.4, 1.1, 'fier'], [a + 2.8, 1.1, 'fier', { e: 'coeurs' }]],
    hop: [[a, d, 'hop', { n: 5, h: 80 }]],
    tourne: [[a, .9, 'tourne'], [a + 1.2, .9, 'tourne'], [a + 2.4, .9, 'tourne'], [a + 3.1, 1, 'emote', { e: '?' }]],
    gonfle: [[a, 1.6, 'gonfle'], [a + 2.1, 1.6, 'gonfle']],
  }[MUET[sid]] || [];
  return [...R, [pris, 1.1, 'take']];
}
// réactions aux tacles du narrateur (ép. 2-3 ; les ép. 4+ passent par sectionAnimal)
let TACLE_JEU = null;
function tacleJeu() {
  if (TACLE_JEU) return TACLE_JEU; TACLE_JEU = [];
  if (typeof TACLES_AUTO === 'undefined' || !TACLES_AUTO) return TACLE_JEU;
  for (const sec of EP.sections) TACLE_JEU.push(...muetJeu(sec.id));
  const reac = [['take', {}], ['boude', {}], ['regarde', { r: [0, .15] }], ['colere', {}], ['non', {}], ['triste', {}]]; let i = 0;
  for (const rid of Object.keys(TACLES)) { const r = TL.R[rid], n = TACLES[rid]; if (!r || r.mots.length < n) continue; const [ty, o] = reac[i++ % reac.length]; TACLE_JEU.push([r.t + r.mots[r.mots.length - n][0] + .1, 1.8, ty, o]); }
  return TACLE_JEU;
}
function jouer(c, espece, x, y, s, t, actions, base, dessin, graine = 1) {
  const j = jeu(t, tacleJeu().length ? actions.concat(tacleJeu()) : actions), respire = 1 + .018 * Math.sin(t * 2.3 + graine);
  const regard = j.regard || base.regard || regardVivant(t, graine);
  const o = { ferme: Math.max(base.ferme || 0, j.ferme), sourire: (base.sourire ?? .7) + j.sourire, regard };
  c.save(); c.translate(x + j.dx, y + j.dy); c.rotate(j.rot); c.scale(j.sx, j.sy * respire); c.translate(-x, -y);
  dessin(o);
  c.restore();
  const [ax, ay, u] = ANCRES[espece], hx = x + j.dx + ax * s * j.sx, hy = y + j.dy + ay * s * j.sy;
  for (const [e, k, a] of j.emotes) emote(c, e, hx, hy, u * s, t - a, k, espece === 'grenouille' || espece === 'tardi' ? 1 : 1);
  return j;
}

// symboles d'émotion (dessinés à la main, aucune police spéciale)
function emote(c, e, x, y, u, d, k) {
  if (k <= 0) return;
  const pop = 1 + bosse(clamp(d / .3)) * .35, z = u / 100 * 1.6;
  c.save(); c.globalAlpha *= clamp(k * 1.5); c.translate(x, y); c.scale(z, z); c.lineCap = 'round'; c.lineJoin = 'round';
  switch (e) {
    case '!': case '?': {
      c.translate(60, -190); c.scale(pop, pop); c.rotate(.12 + Math.sin(d * 9) * .05);
      titre(c, e, 0, 0, 150, { couleur: e === '!' ? JAUNE : '#9fe0ff', contour: BRUN }); break;
    }
    case 'coeurs': for (let i = 0; i < 3; i++) { const q = ((d * .7 + i / 3) % 1); c.globalAlpha = clamp(k * 1.5) * (1 - q); coeurForme(c, -40 + i * 60 + Math.sin(d * 3 + i) * 20, -120 - q * 170, 30 + i * 6, '#ff5a7a'); } break;
    case 'zzz': for (let i = 0; i < 3; i++) { const q = ((d * .5 + i / 3) % 1); c.save(); c.globalAlpha *= 1 - q; titre(c, 'Z', 40 + q * 110, -110 - q * 170, 50 + q * 50, { couleur: '#cfe6ff', contour: '#2a3a5a' }); c.restore(); } break;
    case 'sueur': { const q = (d * .8) % 1; c.translate(-90, -80 + q * 60); c.fillStyle = '#8fd4ff'; c.strokeStyle = '#1a5a8a'; c.lineWidth = 6; c.beginPath(); c.moveTo(0, -40); c.quadraticCurveTo(26, 0, 0, 18); c.quadraticCurveTo(-26, 0, 0, -40); c.fill(); c.stroke(); break; }
    case 'larme': for (let i = 0; i < 2; i++) { const q = ((d * .9 + i * .5) % 1); c.save(); c.translate(-10 + i * 6, 40 + q * 150); c.globalAlpha *= 1 - q * .7; c.fillStyle = '#8fd4ff'; c.strokeStyle = '#1a5a8a'; c.lineWidth = 5; c.beginPath(); c.moveTo(0, -24); c.quadraticCurveTo(16, 0, 0, 12); c.quadraticCurveTo(-16, 0, 0, -24); c.fill(); c.stroke(); c.restore(); } break;
    case 'etoiles': for (let i = 0; i < 5; i++) { const an = d * 3 + i / 5 * 6.283; etoile(c, Math.cos(an) * 120, -150 + Math.sin(an) * 30, 22, JAUNE); } break;
    case 'eclair': for (let i = 0; i < 4; i++) { const q = ((d * 1.2 + i / 4) % 1), b = bosse(q); etoile(c, [-110, 110, 160, -60][i], [-150, -170, -40, -230][i], 30 * b, '#fffbe0'); } break;
    case 'colere': {
      c.translate(110, -150); c.scale(pop, pop); c.strokeStyle = '#e0283a'; c.lineWidth = 16;
      for (const [sx, sy] of [[1, 1], [-1, 1], [1, -1], [-1, -1]]) { c.beginPath(); c.moveTo(sx * 12, sy * 40); c.quadraticCurveTo(sx * 14, sy * 14, sx * 40, sy * 12); c.stroke(); }
      for (let i = 0; i < 2; i++) { const q = (d * 1.2 + i * .5) % 1; c.globalAlpha = (1 - q) * .8; rond(c, -90 + i * 40, -40 - q * 120, 18 + q * 22, '#f0f0f0'); } break;
    }
    case 'notes': for (let i = 0; i < 3; i++) { const q = ((d * .6 + i / 3) % 1); c.save(); c.globalAlpha *= 1 - q; c.translate(-60 + i * 70 + Math.sin(d * 4 + i) * 20, -100 - q * 180); c.fillStyle = BRUN; c.beginPath(); c.ellipse(0, 0, 18, 13, -.4, 0, 7); c.fill(); c.fillRect(13, -70, 7, 70); c.fillRect(13, -70, 30, 10); c.restore(); } break;
    case 'froid': for (let i = 0; i < 6; i++) { const an = i / 6 * 6.283 + d; c.strokeStyle = '#bfe8ff'; c.lineWidth = 8; c.beginPath(); c.moveTo(Math.cos(an) * 150, -60 + Math.sin(an) * 90); c.lineTo(Math.cos(an) * 190, -60 + Math.sin(an) * 115); c.stroke(); } break;
  }
  c.restore();
}
function etoile(c, x, y, r, col) {
  if (r <= 0) return; c.save(); c.translate(x, y); c.fillStyle = col; c.strokeStyle = BRUN; c.lineWidth = 4; c.beginPath();
  for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283 - Math.PI / 2, rr = i % 2 ? r * .4 : r; c.lineTo(Math.cos(a) * rr, Math.sin(a) * rr); }
  c.closePath(); c.fill(); c.stroke(); c.restore();
}
// liste d'actions depuis le texte : A('s6_00', [['sandrine', 1.2, 'fier', {e:'eclair'}, n], ...])
function actions(id, liste) { return liste.map(([mot, d, type, o = {}, n = 1]) => [M(id, mot, n), d, type, o]); }
