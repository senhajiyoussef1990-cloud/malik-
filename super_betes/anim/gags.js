// Gags visuels réutilisables : tampons, compteurs, listes, moniteur cardiaque, note d'immortalité, effets.
// Tous dessinés en coordonnées écran (après le décor), sauf mention « monde ».
const CREME = '#fff6dc', BRUN = '#3a1d0c', JAUNE = '#ffd23f', ROUGE = '#d7263d', VERT = '#3fbf5f';

// tampon qui s'écrase sur l'écran
function tampon(c, t, a, b, txt, x, y, coul = ROUGE, ang = -.12, taille = 78) {
  const k = fenetre(t, a, b, .15); if (k <= 0) return;
  const e = 1 + (1 - easeOut((t - a) / .25)) * 1.2;
  c.save(); c.globalAlpha = k; c.translate(x, y); c.rotate(ang); c.scale(e, e);
  c.font = `900 ${taille}px Montserrat`; const w = c.measureText(txt).width + 80;
  c.fillStyle = 'rgba(255,246,220,.55)'; c.strokeStyle = coul; c.lineWidth = 12; c.beginPath(); c.roundRect(-w / 2, -taille * .9, w, taille * 1.8, 20); c.fill(); c.stroke();
  titre(c, txt, 0, 0, taille, { couleur: coul, contour: CREME, ombre: false });
  c.restore();
}
// grand nombre qui défile jusqu'à sa valeur
function compteur(c, t, a, b, v0, v1, suffixe, x, y, taille = 150, sous = '', coul = JAUNE) {
  const k = fenetre(t, a, b, .3); if (k <= 0) return;
  const v = Math.round(lerp(v0, v1, easeOut((t - a) / 1.3))), e = 1 + Math.sin(clamp((t - a - 1.2) / .3) * Math.PI) * .12;
  titre(c, `${v}${suffixe}`, x, y, taille, { couleur: coul, contour: BRUN, alpha: k, echelle: e });
  if (sous) titre(c, sous, x, y + taille * .75, taille * .3, { couleur: CREME, contour: BRUN, poids: 800, alpha: k });
}
// liste à cocher : items [[texte, t d'apparition, ok]]
function liste(c, t, a, b, items, x, y, titreL = '') {
  const k = fenetre(t, a, b, .3); if (k <= 0) return;
  const n = items.length, h = 100 * n + (titreL ? 90 : 30), w = 700;
  c.save(); c.globalAlpha = k; c.translate(x + lerp(300, 0, easeOut((t - a) / .45)), y);
  c.fillStyle = 'rgba(255,246,220,.94)'; c.strokeStyle = BRUN; c.lineWidth = 8; c.beginPath(); c.roundRect(-w / 2, 0, w, h, 28); c.fill(); c.stroke();
  let yy = titreL ? 60 : 15;
  if (titreL) titre(c, titreL, 0, 48, 44, { couleur: BRUN, contour: CREME, ombre: false });
  items.forEach(([txt, ti, ok], i) => {
    const kk = clamp((t - ti) / .25); if (kk <= 0) return;
    const cy = yy + 50 + i * 100, ps = 1 + Math.sin(kk * Math.PI) * .3;
    c.save(); c.globalAlpha *= kk;
    c.save(); c.translate(-w / 2 + 70, cy); c.scale(ps, ps); c.fillStyle = ok ? VERT : ROUGE; c.beginPath(); c.arc(0, 0, 32, 0, 7); c.fill();
    c.strokeStyle = '#fff'; c.lineWidth = 9; c.lineCap = 'round'; c.beginPath();
    if (ok) { c.moveTo(-14, 0); c.lineTo(-4, 12); c.lineTo(16, -12); } else { c.moveTo(-12, -12); c.lineTo(12, 12); c.moveTo(12, -12); c.lineTo(-12, 12); }
    c.stroke(); c.restore();
    titre(c, txt, -w / 2 + 130, cy, 46, { align: 'left', couleur: BRUN, contour: CREME, ombre: false });
    c.restore();
  });
  c.restore();
}
// barres comparatives : [[étiquette, valeur, couleur, texte]]
function barres(c, t, a, b, items, max, x, y, w = 900) {
  const k = fenetre(t, a, b, .3); if (k <= 0) return;
  c.save(); c.globalAlpha = k; c.translate(x, y);
  c.fillStyle = 'rgba(255,246,220,.94)'; c.strokeStyle = BRUN; c.lineWidth = 8; c.beginPath(); c.roundRect(-40, -40, w + 420, items.length * 130 + 50, 28); c.fill(); c.stroke();
  items.forEach(([lab, v, col, txt, ti = a], i) => {
    const yy = i * 130, p = easeOut((t - ti - .2) / 1.4) * v / max;
    if (t < ti) return;
    titre(c, lab, 0, yy + 10, 38, { align: 'left', couleur: BRUN, contour: CREME, ombre: false });
    c.fillStyle = col; c.beginPath(); c.roundRect(0, yy + 40, Math.max(20, w * p), 50, 14); c.fill(); c.strokeStyle = BRUN; c.lineWidth = 5; c.stroke();
    titre(c, txt, Math.max(20, w * p) + 20, yy + 66, 40, { align: 'left', couleur: BRUN, contour: CREME, ombre: false, alpha: clamp((t - ti - 1) / .3) });
  });
  c.restore();
}
// cœur dessiné
function coeurForme(c, x, y, r, col = ROUGE) {
  c.save(); c.translate(x, y); c.scale(r / 50, r / 50); c.fillStyle = col; c.strokeStyle = BRUN; c.lineWidth = 7;
  c.beginPath(); c.moveTo(0, 40); c.bezierCurveTo(-70, -5, -45, -60, 0, -25); c.bezierCurveTo(45, -60, 70, -5, 0, 40); c.fill(); c.stroke(); c.restore();
}
// moniteur cardiaque : vie(t) 0 = ligne plate, 1 = bat ; rythme en battements/s
function moniteur(c, t, a, b, vie, x, y, rythme = 1.2) {
  const k = fenetre(t, a, b, .3); if (k <= 0) return;
  const w = 520, h = 260;
  c.save(); c.globalAlpha = k; c.translate(x, y);
  c.fillStyle = '#10221a'; c.strokeStyle = BRUN; c.lineWidth = 10; c.beginPath(); c.roundRect(-w / 2, -h / 2, w, h, 26); c.fill(); c.stroke();
  c.strokeStyle = 'rgba(80,255,140,.12)'; c.lineWidth = 2; for (let i = -5; i <= 5; i++) { c.beginPath(); c.moveTo(i * 46, -h / 2 + 10); c.lineTo(i * 46, h / 2 - 10); c.stroke(); }
  c.save(); c.beginPath(); c.rect(-w / 2 + 14, -h / 2 + 14, w - 28, h - 28); c.clip();
  c.strokeStyle = '#5dff8f'; c.lineWidth = 6; c.shadowColor = '#5dff8f'; c.shadowBlur = 16; c.beginPath();
  for (let px = -w / 2 + 14; px <= w / 2 - 14; px += 4) {
    const tt = t - (w / 2 - px) / 300, v = vie(tt), ph = ((tt * rythme) % 1 + 1) % 1;
    const pic = ph < .06 ? -Math.sin(ph / .06 * Math.PI) * 90 : ph < .1 ? Math.sin((ph - .06) / .04 * Math.PI) * 30 : 0;
    const yy = 20 + pic * v; px === -w / 2 + 14 ? c.moveTo(px, yy) : c.lineTo(px, yy);
  }
  c.stroke(); c.restore();
  const v = vie(t), ph = ((t * rythme) % 1 + 1) % 1, bat = v > .5 && ph < .15 ? 1.2 : 1;
  coeurForme(c, -w / 2 + 60, -h / 2 + 52, 28 * bat, v > .5 ? ROUGE : '#666');
  titre(c, v > .5 ? `${Math.round(rythme * 60)} BPM` : '0 BPM', w / 2 - 30, -h / 2 + 52, 34, { align: 'right', couleur: v > .5 ? '#5dff8f' : '#ff6b6b', contour: '#10221a', ombre: false });
  c.restore();
}
// note d'immortalité : grande jauge /10 qui se remplit
function note(c, t, a, b, val, prenom) {
  const k = fenetre(t, a, b, .35); if (k <= 0) return;
  const p = easeOut((t - a - .3) / 1.6) * val, e = 1 + Math.sin(clamp((t - a - 1.8) / .35) * Math.PI) * .15;
  c.save(); c.fillStyle = `rgba(10,10,20,${k * .45})`; c.fillRect(0, 0, W, H);
  c.globalAlpha = k; c.translate(W / 2, H * .5 + lerp(80, 0, easeOut((t - a) / .4)));
  c.fillStyle = CREME; c.strokeStyle = BRUN; c.lineWidth = 10; c.beginPath(); c.roundRect(-560, -230, 1120, 460, 40); c.fill(); c.stroke();
  titre(c, (typeof NOTE_TITRE !== 'undefined' ? NOTE_TITRE : 'IMMORTALITÉ-MÈTRE'), 0, -165, 52, { couleur: BRUN, contour: CREME, ombre: false, espace: 4 });
  for (let i = 0; i < 10; i++) {
    const x0 = -470 + i * 94, f = clamp(p - i);
    c.fillStyle = 'rgba(58,29,12,.12)'; c.beginPath(); c.roundRect(x0, -95, 82, 120, 16); c.fill();
    if (f > 0) { c.fillStyle = i < 4 ? '#f6a33a' : i < 7 ? JAUNE : i < 9 ? '#8ad14a' : '#40c9ff'; c.beginPath(); c.roundRect(x0, -95, 82 * f, 120, 16); c.fill(); }
    c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.roundRect(x0, -95, 82, 120, 16); c.stroke();
  }
  const txt = (Number.isInteger(val) ? `${val}` : `${val}`.replace('.', ',')) + ' / 10';
  titre(c, txt, 0, 120, 110, { couleur: BRUN, contour: JAUNE, echelle: e, alpha: clamp((t - a - 1.6) / .3) });
  titre(c, prenom, 0, 200, 34, { couleur: '#7a4a24', contour: CREME, poids: 800, ombre: false, alpha: clamp((t - a - 1.6) / .3) });
  c.restore();
}
// grand numéro de classement (transition)
function grandNumero(c, t, a, num) {
  const d = t - a; if (d < 0 || d > 2.2) return;
  const k = fenetre(t, a, a + 2.2, .3), e = .4 + easeOut(d / .45) * .6 + d * .05, r = (1 - easeOut(d / .5)) * -.6;
  c.save(); c.fillStyle = `rgba(20,10,0,${k * .35})`; c.fillRect(0, 0, W, H);
  c.globalAlpha = k; c.translate(W / 2, H / 2); c.rotate(r - .06); c.scale(e, e);
  c.fillStyle = JAUNE; c.strokeStyle = BRUN; c.lineWidth = 14; c.beginPath(); c.roundRect(-230, -230, 460, 460, 70); c.fill(); c.stroke();
  titre(c, 'N°', 0, -110, 70, { couleur: BRUN, contour: JAUNE, ombre: false });
  titre(c, String(num), 0, 50, 300, { couleur: BRUN, contour: JAUNE, ombre: false });
  c.restore();
}
// effet magnétoscope « rembobinage »
function vhs(c, t, a, b) {
  const k = fenetre(t, a, b, .2); if (k <= 0) return;
  c.save(); c.globalAlpha = k;
  for (let i = 0; i < 4; i++) { const y = ((t * 900 + i * 300) % (H + 200)) - 100; c.fillStyle = 'rgba(255,255,255,.12)'; c.fillRect(0, y, W, 18 + hash(i + Math.floor(t * 20)) * 30); }
  c.fillStyle = 'rgba(0,0,0,.18)'; for (let y = 0; y < H; y += 6) c.fillRect(0, y, W, 2);
  if (Math.floor(t * 3) % 2 === 0) titre(c, '◀◀  REMBOBINAGE', 120, 110, 64, { align: 'left', couleur: '#ffffff', contour: '#202020', poids: 800 });
  c.restore();
}
// fissure de miroir depuis (x, y)
function fissure(c, t, a, b, x, y) {
  const k = fenetre(t, a, b, .3); if (k <= 0) return;
  const p = easeOut((t - a) / .35), r = rng(7);
  c.save(); c.globalAlpha = k; c.strokeStyle = 'rgba(255,255,255,.9)'; c.lineWidth = 5; c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 6;
  for (let i = 0; i < 14; i++) {
    let a0 = i / 14 * 7 + r(), px = x, py = y; c.beginPath(); c.moveTo(px, py);
    for (let j = 0; j < 6; j++) { a0 += (r() - .5) * .6; const L = (90 + r() * 140) * p; px += Math.cos(a0) * L; py += Math.sin(a0) * L; c.lineTo(px, py); }
    c.stroke();
  }
  c.beginPath(); for (let i = 1; i <= 3; i++) { c.moveTo(x + 70 * i * p, y); c.arc(x, y, 70 * i * p, 0, 7); } c.stroke();
  c.restore();
}
// confettis qui tombent
function confettis(c, t, a, b) {
  const k = fenetre(t, a, b, .4); if (k <= 0) return;
  const d = t - a, cols = [JAUNE, ROUGE, '#40c9ff', VERT, '#ff8fd0', CREME];
  c.save(); c.globalAlpha = k;
  for (let i = 0; i < 160; i++) {
    const x = hash(i) * W + Math.sin(d * 2 + i) * 40, y = -40 + (d * (250 + hash(i + 9) * 300) + hash(i + 3) * 400) - 400, an = d * (3 + hash(i + 5) * 5) + i;
    if (y < -40 || y > H + 40) continue;
    c.save(); c.translate(x, y); c.rotate(an); c.scale(1, Math.abs(Math.cos(an * 1.3)) + .2); c.fillStyle = cols[i % cols.length]; c.fillRect(-10, -6, 20, 12); c.restore();
  }
  c.restore();
}
// icône « pause » géante
function iconePause(c, t, a, b, x = W / 2, y = H / 2) {
  const k = fenetre(t, a, b, .25); if (k <= 0) return;
  const e = 1 + (1 - easeOut((t - a) / .3)) * .5;
  c.save(); c.globalAlpha = k * .92; c.translate(x, y); c.scale(e, e);
  c.fillStyle = 'rgba(255,246,220,.9)'; c.strokeStyle = BRUN; c.lineWidth = 10; c.beginPath(); c.arc(0, 0, 170, 0, 7); c.fill(); c.stroke();
  c.fillStyle = BRUN; c.beginPath(); c.roundRect(-70, -80, 48, 160, 12); c.roundRect(22, -80, 48, 160, 12); c.fill();
  c.restore();
}
// pancarte suspendue (ex. « NE PAS DÉRANGER »), monde
function pancarte(c, x, y, txt, k, t) {
  if (k <= 0) return;
  c.save(); c.globalAlpha = k; c.translate(x, y - (1 - easeOut(k)) * 300); c.rotate(Math.sin(t * 2.2) * .06);
  c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.moveTo(-90, -200); c.lineTo(0, -280); c.lineTo(90, -200); c.stroke();
  c.font = '900 42px Montserrat'; const lignes = txt.split('\n'), w = Math.max(...lignes.map(l => c.measureText(l).width)) + 70;
  c.fillStyle = ROUGE; c.beginPath(); c.roundRect(-w / 2, -200, w, 60 + lignes.length * 50, 18); c.fill(); c.stroke();
  lignes.forEach((l, i) => titre(c, l, 0, -150 + i * 50, 42, { couleur: '#fff', contour: '#7a1020', ombre: false }));
  c.restore();
}
// frise chronologique : evts [[année, texte, t d'apparition, couleur]]
function frise(c, t, a, b, evts, an0, an1, marque) {
  const k = fenetre(t, a, b, .35); if (k <= 0) return;
  const x0 = 180, x1 = W - 180, y = H - 230, X = (an) => lerp(x0, x1, (an - an0) / (an1 - an0));
  c.save(); c.globalAlpha = k;
  c.fillStyle = 'rgba(255,246,220,.94)'; c.strokeStyle = BRUN; c.lineWidth = 8; c.beginPath(); c.roundRect(x0 - 100, y - 170, x1 - x0 + 200, 300, 30); c.fill(); c.stroke();
  c.strokeStyle = BRUN; c.lineWidth = 10; c.lineCap = 'round'; c.beginPath(); c.moveTo(x0, y); c.lineTo(x0 + (x1 - x0) * easeOut((t - a) / .8), y); c.stroke();
  evts.forEach(([an, txt, ti, col], i) => {
    const kk = clamp((t - ti) / .3); if (kk <= 0) return; const x = X(an), haut = i % 2 === 0;
    c.save(); c.globalAlpha *= kk; rond(c, x, y, 18, col); c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.arc(x, y, 18, 0, 7); c.stroke();
    titre(c, txt, x, haut ? y - 70 : y + 70, 40, { couleur: col === JAUNE ? BRUN : col, contour: CREME, ombre: false, echelle: 1 + Math.sin(kk * Math.PI) * .2 });
    titre(c, String(an), x, haut ? y - 115 : y + 112, 28, { couleur: '#7a4a24', contour: CREME, poids: 700, ombre: false });
    c.restore();
  });
  if (marque) { const [an, txt, ti] = marque, kk = clamp((t - ti) / .3); if (kk > 0) { const x = X(an); c.globalAlpha = k * kk; c.fillStyle = '#40c9ff'; c.beginPath(); c.moveTo(x, y + 25); c.lineTo(x - 22, y + 60); c.lineTo(x + 22, y + 60); c.fill(); titre(c, txt, x, y + 90, 36, { couleur: '#1a6a9a', contour: CREME, ombre: false }); } }
  c.restore();
}
// loupe de scientifique qui balaie
function loupe(c, t, a, b, x, y) {
  const k = fenetre(t, a, b, .3); if (k <= 0) return;
  const px = x + Math.sin((t - a) * 1.4) * 140, py = y + Math.cos((t - a) * 1.1) * 60;
  c.save(); c.globalAlpha = k;
  c.strokeStyle = '#4a3020'; c.lineWidth = 34; c.lineCap = 'round'; c.beginPath(); c.moveTo(px + 120, py + 120); c.lineTo(px + 260, py + 260); c.stroke();
  c.fillStyle = 'rgba(200,240,255,.18)'; c.strokeStyle = '#d0a040'; c.lineWidth = 22; c.beginPath(); c.arc(px, py, 160, 0, 7); c.fill(); c.stroke();
  c.fillStyle = 'rgba(255,255,255,.5)'; c.beginPath(); c.ellipse(px - 60, py - 70, 50, 20, -.7, 0, 7); c.fill();
  c.restore();
}
// petit objet dessiné : tasse de café
function tasse(c, x, y, s, k) {
  if (k <= 0) return; const e = s * (1 + Math.sin(clamp(k) * Math.PI) * .25);
  c.save(); c.globalAlpha = clamp(k * 2); c.translate(x, y); c.scale(e, e);
  c.strokeStyle = BRUN; c.lineWidth = 7; c.fillStyle = '#fff';
  c.beginPath(); c.moveTo(-50, -50); c.lineTo(50, -50); c.lineTo(40, 50); c.lineTo(-40, 50); c.closePath(); c.fill(); c.stroke();
  c.beginPath(); c.arc(58, -5, 22, -1.3, 1.3); c.stroke();
  c.fillStyle = '#6b3a1a'; c.beginPath(); c.ellipse(0, -50, 50, 10, 0, 0, 7); c.fill(); c.stroke();
  c.strokeStyle = 'rgba(255,255,255,.8)'; c.lineWidth = 5; for (let i = -1; i <= 1; i++) { c.beginPath(); c.moveTo(i * 18, -70); c.bezierCurveTo(i * 18 + 14, -95, i * 18 - 14, -110, i * 18, -135); c.stroke(); }
  c.restore();
}
// morceau de sucre (monde ou écran)
function sucre(c, x, y, s, ang) {
  c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s);
  c.fillStyle = '#ffffff'; c.strokeStyle = '#8a7a6a'; c.lineWidth = 4; c.beginPath(); c.roundRect(-22, -22, 44, 44, 7); c.fill(); c.stroke();
  c.fillStyle = 'rgba(180,170,160,.5)'; for (let i = 0; i < 5; i++) c.fillRect(-14 + hash(i) * 26, -14 + hash(i + 4) * 26, 4, 4);
  c.restore();
}
// feuille morte (monde)
function feuille(c, x, y, s, ang, col = '#c0642a') {
  c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s);
  c.fillStyle = col; c.strokeStyle = '#5a2a10'; c.lineWidth = 4;
  c.beginPath(); c.moveTo(-60, 0); c.quadraticCurveTo(-10, -45, 60, 0); c.quadraticCurveTo(-10, 45, -60, 0); c.fill(); c.stroke();
  c.beginPath(); c.moveTo(-70, 0); c.lineTo(55, 0); c.stroke(); c.restore();
}
// oiseau en V qui vole
function oiseau(c, x, y, s, t) {
  const b = Math.sin(t * 9) * 18; c.save(); c.translate(x, y); c.scale(s, s);
  c.strokeStyle = '#2a2420'; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); c.moveTo(-40, -b); c.quadraticCurveTo(-18, -8, 0, 4); c.quadraticCurveTo(18, -8, 40, -b); c.stroke(); c.restore();
}
// escargot de mer (dépasse le requin)
function escargot(c, x, y, s, t) {
  c.save(); c.translate(x, y); c.scale(s, s);
  c.fillStyle = '#c9a48a'; c.strokeStyle = '#4a3020'; c.lineWidth = 5;
  c.beginPath(); c.moveTo(-70, 0); c.quadraticCurveTo(-60, -20 + Math.sin(t * 4) * 3, 20, -14); c.lineTo(80, -30); c.lineTo(76, -10); c.quadraticCurveTo(40, 6, -70, 0); c.fill(); c.stroke();
  c.fillStyle = '#e3874f'; c.beginPath(); c.arc(-5, -45, 42, 0, 7); c.fill(); c.stroke();
  c.beginPath(); c.arc(-5, -45, 26, .5, 6); c.stroke(); c.beginPath(); c.arc(-5, -45, 11, 1, 6); c.stroke();
  c.beginPath(); c.moveTo(70, -26); c.lineTo(88, -62); c.moveTo(76, -24); c.lineTo(104, -52); c.stroke();
  rond(c, 88, -64, 6, '#222'); rond(c, 104, -54, 6, '#222');
  c.restore();
}
// tortue de mer (mange Josiane)
function tortue(c, x, y, s, t, bouche = 0) {
  c.save(); c.translate(x, y); c.scale(s, s);
  const n = Math.sin(t * 3) * .35;
  c.fillStyle = '#7fae5a'; c.strokeStyle = '#2f4a20'; c.lineWidth = 7;
  for (const [px, py, an] of [[-90, 60, 2.4 + n], [80, 70, .7 - n], [-80, -55, -2.3 - n], [90, -60, -.8 + n]]) { c.save(); c.translate(px, py); c.rotate(an); c.beginPath(); c.ellipse(55, 0, 70, 24, 0, 0, 7); c.fill(); c.stroke(); c.restore(); }
  c.beginPath(); c.ellipse(195, 0, 62, 48, 0, 0, 7); c.fill(); c.stroke();
  oeil(c, 215, -16, 13, { iris: '#1a1a1a', trait: '#2f4a20', paupiere: '#7fae5a', rx: .5 });
  c.fillStyle = '#4a2a1a'; c.beginPath(); c.ellipse(248, 12, 10, 4 + bouche * 14, 0, 0, 7); c.fill();
  const g = c.createRadialGradient(-20, -30, 10, 0, 0, 160); g.addColorStop(0, '#b78a4a'); g.addColorStop(1, '#6a4a22');
  c.fillStyle = g; c.beginPath(); c.ellipse(0, 0, 150, 115, 0, 0, 7); c.fill(); c.stroke();
  c.strokeStyle = 'rgba(60,35,15,.7)'; c.lineWidth = 5;
  for (const [px, py] of [[0, 0], [-80, -40], [80, -40], [-80, 40], [80, 40]]) { c.beginPath(); for (let i = 0; i < 6; i++) { const an = i / 6 * 6.283; c.lineTo(px + Math.cos(an) * 40, py + Math.sin(an) * 34); } c.closePath(); c.stroke(); }
  c.restore();
}
// papillon et chenille (icônes)
function papillon(c, x, y, s, t) {
  c.save(); c.translate(x, y); c.scale(s, s); const b = .6 + Math.abs(Math.sin(t * 6)) * .4;
  for (const sg of [-1, 1]) { c.save(); c.scale(sg * b, 1); c.fillStyle = '#ff9a3a'; c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.ellipse(45, -30, 45, 38, -.4, 0, 7); c.fill(); c.stroke(); c.beginPath(); c.ellipse(35, 30, 30, 26, .4, 0, 7); c.fill(); c.stroke(); c.restore(); }
  c.fillStyle = BRUN; c.beginPath(); c.ellipse(0, 0, 9, 50, 0, 0, 7); c.fill(); c.restore();
}
function chenille(c, x, y, s, t) {
  c.save(); c.translate(x, y); c.scale(s, s);
  for (let i = 5; i >= 0; i--) { const yy = -Math.abs(Math.sin(t * 4 - i * .7)) * 10; c.fillStyle = i === 0 ? '#9ad44a' : '#7cc03a'; c.strokeStyle = '#2f5a10'; c.lineWidth = 5; c.beginPath(); c.arc(i * -34, yy, i === 0 ? 30 : 26, 0, 7); c.fill(); c.stroke(); }
  rond(c, 10, -8, 6, '#222'); c.restore();
}
// flèche épaisse
function fleche(c, x0, y0, x1, y1, k = 1, col = BRUN) {
  if (k <= 0) return; const xx = lerp(x0, x1, easeOut(k)), yy = lerp(y0, y1, easeOut(k)), an = Math.atan2(y1 - y0, x1 - x0);
  c.save(); c.strokeStyle = col; c.fillStyle = col; c.lineWidth = 16; c.lineCap = 'round'; c.beginPath(); c.moveTo(x0, y0); c.lineTo(xx, yy); c.stroke();
  c.translate(xx, yy); c.rotate(an); c.beginPath(); c.moveTo(20, 0); c.lineTo(-24, -28); c.lineTo(-24, 28); c.closePath(); c.fill(); c.restore();
}
// décor « espace » : étoiles, Terre en bas, soleil éblouissant
const ESPACE = {};
function sceneEspace(c, t, dessinActeurs) {
  if (!ESPACE.etoiles) { const r = rng(5); ESPACE.etoiles = Array.from({ length: 400 }, () => [r() * W, r() * H, .5 + r() * 2.2, r() * 9]); }
  c.fillStyle = '#03040c'; c.fillRect(0, 0, W, H);
  for (const [x, y, rr, ph] of ESPACE.etoiles) rond(c, (x - t * 8 * rr + W * 4) % W, y, rr, `rgba(255,255,255,${.4 + .5 * Math.abs(Math.sin(t * 1.3 + ph))})`);
  const g = c.createRadialGradient(W / 2, H + 1500, 1400, W / 2, H + 1500, 1720); g.addColorStop(0, '#2a7ad0'); g.addColorStop(.9, '#7ac0ff'); g.addColorStop(1, 'rgba(120,190,255,0)');
  c.fillStyle = g; c.beginPath(); c.arc(W / 2, H + 1500, 1720, 0, 7); c.fill();
  c.save(); c.beginPath(); c.arc(W / 2, H + 1500, 1640, 0, 7); c.clip(); c.fillStyle = 'rgba(80,160,70,.7)'; for (let i = 0; i < 6; i++) { c.beginPath(); c.ellipse(200 + i * 330 - (t * 10 % 330), H - 40 + hash(i) * 40, 160, 50, hash(i + 2), 0, 7); c.fill(); } c.restore();
  const s = c.createRadialGradient(W * .85, H * .15, 0, W * .85, H * .15, 600); s.addColorStop(0, 'rgba(255,255,230,1)'); s.addColorStop(.08, 'rgba(255,250,200,.8)'); s.addColorStop(1, 'rgba(255,230,150,0)');
  c.save(); c.globalCompositeOperation = 'screen'; c.fillStyle = s; c.fillRect(0, 0, W, H); c.restore();
  dessinActeurs(c);
}
// boîte de commentaire YouTube stylisée
function boiteCommentaire(c, t, a, b, x, y, txt) {
  const k = fenetre(t, a, b, .3); if (k <= 0) return;
  const n = Math.floor(clamp((t - a - .4) / 1.6) * txt.length), curseur = Math.floor(t * 2.5) % 2 === 0 ? '|' : '';
  c.save(); c.globalAlpha = k; c.translate(x, y + lerp(80, 0, easeOut((t - a) / .4)));
  c.fillStyle = '#ffffff'; c.strokeStyle = BRUN; c.lineWidth = 8; c.beginPath(); c.roundRect(-520, -110, 1040, 220, 30); c.fill(); c.stroke();
  rond(c, -430, -20, 45, '#40c9ff'); titre(c, 'TOI', -430, -20, 30, { couleur: '#fff', contour: '#1a6a9a', ombre: false });
  titre(c, 'Ajouter un commentaire…', -360, -55, 30, { align: 'left', couleur: '#999', contour: '#fff', poids: 600, ombre: false });
  titre(c, txt.slice(0, n) + curseur, -360, 10, 40, { align: 'left', couleur: '#202020', contour: '#fff', poids: 700, ombre: false });
  c.fillStyle = '#065fd4'; c.beginPath(); c.roundRect(300, 40, 190, 54, 27); c.fill(); titre(c, 'ENVOYER', 395, 67, 26, { couleur: '#fff', contour: '#065fd4', ombre: false });
  c.restore();
}
// bouton « S'ABONNER » avec clic
function boutonAbonne(c, t, a, b, x, y, clic) {
  const k = fenetre(t, a, b, .3); if (k <= 0) return;
  const fait = t > clic, e = 1 + (t > clic && t < clic + .3 ? -.1 : 0) + Math.sin(clamp((t - a) / .4) * Math.PI) * .1;
  c.save(); c.globalAlpha = k; c.translate(x, y); c.scale(e, e);
  c.fillStyle = fait ? '#606060' : '#e1251b'; c.strokeStyle = BRUN; c.lineWidth = 8; c.beginPath(); c.roundRect(-300, -70, 600, 140, 70); c.fill(); c.stroke();
  titre(c, fait ? 'ABONNÉ  ✓' : 'S\'ABONNER', 0, 0, 62, { couleur: '#fff', contour: fait ? '#404040' : '#8a1010', ombre: false });
  c.restore();
  // la main qui clique
  const mx = x + 180 + lerp(260, 0, easeOut((t - clic + 1) / .8)), my = y + 40 + lerp(200, 0, easeOut((t - clic + 1) / .8)) + (Math.abs(t - clic) < .15 ? 14 : 0);
  if (t > clic - 1 && t < clic + 1.2) {
    c.save(); c.globalAlpha = k; c.translate(mx, my); c.rotate(-.4);
    c.fillStyle = '#fff'; c.strokeStyle = BRUN; c.lineWidth = 7; c.beginPath(); c.roundRect(-18, -90, 36, 100, 18); c.roundRect(-50, -10, 100, 90, 30); c.fill(); c.stroke(); c.restore();
  }
}
