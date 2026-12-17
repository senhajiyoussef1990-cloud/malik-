// Saison 2 (épisodes 9 à 16) : outils communs. Chaque épisode définit FICHE_S2 = { entete, couleur, fond, champ, jauge, tampon, tamponCouleur }
// et chaque section donne fiche: { prenom, ligne, val (0..1.3 : la jauge déborde au-delà de 1) }.
Object.assign(ANIMAUX, {
  hamster: { poil: '#e0a868', clair: '#fff1dc', oreilles: 'rondes', museau: 'chat', oreilleCol: '#c88848' },
  singe: { poil: '#8a5a32', clair: '#e8c8a0', oreilles: 'petites', museau: 'chien' },
});
// fiche de fin de section (ticket, copie, carte d'embarquement…) avec jauge et tampon
function ficheS2(c, x, y, s, f, tampon) {
  const P = FICHE_S2, val = f.val ?? 1;
  c.save(); c.translate(x, y); c.rotate(.03); c.scale(s, s);
  c.fillStyle = 'rgba(0,0,0,.3)'; c.fillRect(-150, -190, 320, 440);
  c.fillStyle = P.fond || '#fffdf4'; c.strokeStyle = BRUN; c.lineWidth = 6; c.beginPath(); c.roundRect(-160, -200, 320, 440, 16); c.fill(); c.stroke();
  c.fillStyle = P.couleur; c.beginPath(); c.roundRect(-160, -200, 320, 64, [16, 16, 0, 0]); c.fill(); c.stroke();
  titre(c, P.entete, 0, -168, P.entete.length > 20 ? 20 : 24, { couleur: '#fff', contour: BRUN, ombre: false });
  titre(c, f.prenom, 0, -96, f.prenom.length > 9 ? 40 : 48, { couleur: P.couleur, contour: '#fff' });
  if (P.champ) titre(c, P.champ, 0, -50, 17, { couleur: '#8a7a6a', contour: '#fff', ombre: false, poids: 700 });
  const lignes = f.ligne.split('\n'); lignes.forEach((l, i) => titre(c, l, 0, -22 + i * 26 - (lignes.length - 1) * 6, l.length > 22 ? 17 : 21, { couleur: BRUN, contour: '#fff', ombre: false, poids: 800 }));
  // jauge
  titre(c, P.jauge, 0, 60, 22, { couleur: BRUN, contour: '#fff', ombre: false });
  c.fillStyle = '#e8e0d0'; c.beginPath(); c.roundRect(-120, 84, 240, 40, 12); c.fill(); c.stroke();
  const w = 236 * Math.min(1, val); const g = c.createLinearGradient(-118, 0, 118, 0); g.addColorStop(0, '#3ad06a'); g.addColorStop(.6, '#ffd23f'); g.addColorStop(1, ROUGE); c.fillStyle = g; c.beginPath(); c.roundRect(-118, 86, w, 36, 10); c.fill();
  if (val > 1) { c.fillStyle = ROUGE; c.beginPath(); c.roundRect(118, 86, 60 * (val - 1) / .3, 36, 10); c.fill(); c.stroke(); titre(c, 'MAX !', 150, 150, 26, { couleur: ROUGE, contour: '#fff', ombre: false }); }
  for (let i = 0; i < 7; i++) { c.fillStyle = BRUN; c.beginPath(); c.arc(-140 + i * 46, 238, 8, 0, Math.PI); c.fill(); } // bord dentelé
  if (tampon) { c.save(); c.translate(10, 180); c.rotate(-.18); c.strokeStyle = P.tamponCouleur || ROUGE; c.lineWidth = 7; const L = P.tampon.length > 14 ? 20 : 30; c.strokeRect(-150, -32, 300, 64); titre(c, P.tampon, 0, 0, L, { couleur: P.tamponCouleur || ROUGE, contour: '#fff', ombre: false }); c.restore(); }
  c.restore();
}
function FICHE(c, x, y, s, f, tampon) { ficheS2(c, x, y, s, f, tampon); }
// petits décors
function bambou(c, x, y, h, col = '#7ab84a', ang = 0) {
  c.save(); c.translate(x, y); c.rotate(ang); c.lineCap = 'butt';
  c.strokeStyle = BRUN; c.lineWidth = 30; c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -h); c.stroke(); c.strokeStyle = col; c.lineWidth = 22; c.stroke();
  for (let k = 60; k < h; k += 90) { c.strokeStyle = BRUN; c.lineWidth = 4; c.beginPath(); c.moveTo(-13, -k); c.lineTo(13, -k); c.stroke(); }
  c.fillStyle = '#5a9a3a'; for (let k = 140; k < h; k += 180) { c.save(); c.translate(8, -k); c.rotate(-.5); c.beginPath(); c.ellipse(40, 0, 44, 10, 0, 0, 7); c.fill(); c.restore(); }
  c.restore();
}
function feuilleChene(c, x, y, s, ang, mord = 0, col = '#5aa040') {
  c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s);
  const p = lisse([[0, 0], [30, -24], [50, -10], [70, -34], [92, -14], [112, -36], [136, -10], [160, 0], [136, 10], [112, 36], [92, 14], [70, 34], [50, 10], [30, 24]]);
  c.save(); if (mord > 0) { const m = new Path2D(); m.rect(-20, -60, 200, 120); for (let i = 0; i < 4; i++) m.arc(170 - mord * 150 + i * 6, 0, 30 + i * 4, 0, 7, true); c.clip(m, 'evenodd'); }
  trace(c, p, col, 5); c.strokeStyle = 'rgba(40,80,20,.6)'; c.lineWidth = 3; c.beginPath(); c.moveTo(0, 0); c.lineTo(150, 0); c.stroke(); c.restore();
  c.restore();
}
function krill(c, x, y, s, t = 0, ang = 0) {
  c.save(); c.translate(x, y); c.rotate(ang + Math.sin(t * 5) * .15); c.scale(s, s);
  c.fillStyle = '#ff8a7a'; c.strokeStyle = '#a03a3a'; c.lineWidth = 3; c.beginPath(); c.ellipse(0, 0, 30, 9, 0, 0, 7); c.fill(); c.stroke();
  c.beginPath(); c.moveTo(-28, 0); c.lineTo(-44, -8); c.lineTo(-44, 8); c.closePath(); c.fill(); c.stroke();
  for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(-16 + i * 8, 7); c.lineTo(-18 + i * 8 + Math.sin(t * 20 + i) * 3, 18); c.stroke(); }
  c.fillStyle = '#111'; c.beginPath(); c.arc(22, -3, 3, 0, 7); c.fill(); c.restore();
}
function nuageKrill(c, x, y, r, t, n = 40, a = 1) { c.save(); c.globalAlpha *= a; for (let i = 0; i < n; i++) krill(c, x + (hash(i) - .5) * r * 2 + Math.sin(t + i) * 10, y + (hash(i + 3) - .5) * r + Math.cos(t * 1.3 + i) * 8, .5 + hash(i + 5) * .4, t + i, hash(i + 9) * .6 - .3); c.restore(); }
function fleurRouge(c, x, y, s, t = 0, col = '#e0303a') {
  c.save(); c.translate(x, y); c.scale(s, s); c.strokeStyle = '#3a7a2a'; c.lineWidth = 8; c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(10, 80, 0, 200); c.stroke();
  c.rotate(Math.sin(t * 1.5) * .05); for (const a of [-.4, 0, .4]) { c.save(); c.rotate(a + 1.6); trace(c, lisse([[0, 0], [60, -18], [110, -10], [120, 0], [110, 10], [60, 18]]), col, 4); c.restore(); }
  c.restore();
}
function sauterelle(c, x, y, s, t = 0, saut = 0) {
  c.save(); c.translate(x, y); c.scale(s, s); const col = '#7ab040';
  c.strokeStyle = BRUN; c.lineWidth = 5; c.beginPath(); c.moveTo(-30, -20); c.lineTo(-70, -60 - saut * 20); c.lineTo(-90, 0); c.stroke();
  trace(c, ell(0, -28, 60, 18), col, 5); trace(c, ell(56, -36, 18, 16), col, 5); rond(c, 62, -40, 4, '#111');
  c.strokeStyle = BRUN; c.lineWidth = 3; c.beginPath(); c.moveTo(66, -50); c.quadraticCurveTo(100, -100, 140, -90 + Math.sin(t * 4) * 6); c.stroke();
  for (const px of [10, 30]) { c.beginPath(); c.moveTo(px, -14); c.lineTo(px + 6, 0); c.stroke(); }
  c.restore();
}
function grillon(c, x, y, s, t = 0) { c.save(); c.translate(x, y); c.scale(s, s); trace(c, ell(0, -18, 40, 14), '#3a2a1a', 4); rond(c, 36, -24, 12, '#3a2a1a'); c.strokeStyle = BRUN; c.lineWidth = 3; c.beginPath(); c.moveTo(-10, -20); c.lineTo(-40, -50); c.lineTo(-56, 0); c.moveTo(40, -32); c.quadraticCurveTo(70, -80, 100, -70 + Math.sin(t * 6) * 5); c.stroke(); c.restore(); }
// mots de l'accroche (avant « Numéro… ») : M et P les sautent normalement
const sansSaute = (id, f) => { const r = TL.R[id], s = r.saute; r.saute = 0; const x = f(); r.saute = s; return x; };
const M0 = (id, mot, n = 1) => sansSaute(id, () => M(id, mot, n));
const v0 = (C, rid, mot, fond, dessin, cote = 'g', legende = null) => vig(C, sansSaute(rid, () => P(rid, mot)), fond, dessin, cote, legende);

// décor et titres communs
const plat = (c, x, y, s, contenu) => { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#fff'); c.beginPath(); c.ellipse(0, 0, 120, 30, 0, 0, 7); remplir(c); if (contenu) contenu(c); c.restore(); };
const cloche = (c, x, y, s, k = 0) => { c.save(); c.translate(x, y - k * 80); c.scale(s, s); plein(c, '#d8dce4'); c.beginPath(); c.ellipse(0, 0, 100, 80, 0, Math.PI, 0); c.closePath(); remplir(c); rond(c, 0, -84, 12, '#d8dce4'); c.restore(); };
const pancarteBuffet = (c, x, y, s, txt = 'BUFFET À VOLONTÉ') => { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#7a2a10'); const w = Math.max(600, txt.length * 34); c.beginPath(); c.roundRect(-w / 2, -70, w, 140, 20); remplir(c); titre(c, txt, 0, 0, 56, { couleur: JAUNE, contour: '#3a0a00', ombre: false }); c.restore(); };
const horloge = (c, x, y, r, a) => { plein(c, '#fff'); c.beginPath(); c.arc(x, y, r, 0, 7); remplir(c); c.strokeStyle = BRUN; c.lineWidth = r * .08; c.lineCap = 'round'; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.sin(a) * r * .75, y - Math.cos(a) * r * .75); c.moveTo(x, y); c.lineTo(x + Math.sin(a / 12) * r * .5, y - Math.cos(a / 12) * r * .5); c.stroke(); };
const balance = (c, x, y, s, pente) => { c.save(); c.translate(x, y); c.scale(s, s); plein(c, '#8a8a9a'); c.beginPath(); c.rect(-10, -200, 20, 200); remplir(c); c.rotate(pente); c.strokeStyle = BRUN; c.lineWidth = 10; c.beginPath(); c.moveTo(-200, -200); c.lineTo(200, -200); c.stroke(); for (const sg of [-1, 1]) { plein(c, '#d8d8e0'); c.beginPath(); c.ellipse(sg * 180, -170, 70, 14, 0, 0, 7); remplir(c); } c.restore(); };
function titreS2(c, t, a, b, n, nom, coul) {
  const k = fenetre(t, a, b, .4); if (k <= 0) return;
  c.save(); c.globalAlpha = k; c.fillStyle = `rgba(10,5,20,${.55 * k})`; c.fillRect(0, 0, W, H); c.restore();
  const e = 1 + (1 - easeOut((t - a) / .5)) * .4;
  titre(c, 'SUPER-BÊTES', W / 2, H * .36, 150, { couleur: JAUNE, contour: BRUN, alpha: k, echelle: e });
  titre(c, 'SAISON 2 · ÉPISODE ' + n, W / 2, H * .52, 56, { couleur: CREME, contour: BRUN, alpha: k, espace: 8 });
  titre(c, nom, W / 2, H * .66, 120, { couleur: coul, contour: BRUN, alpha: k, echelle: e });
}

