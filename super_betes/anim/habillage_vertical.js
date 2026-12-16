// Habillage des vidéos « un animal » en vertical 9:16 (Shorts, Reels, Facebook) : node habillage_vertical.js spec.json dossier_sortie
// Écrit pour chaque vidéo : haut_<id>.png (1080×1920 transparent : bandeau titre au-dessus de l'image),
// finv_<id>.png (1080×1920 : carte de fin) et miniature_v_<id>.jpg (1080×1920, couverture pour Reels / Shorts).
// spec.json : même format que pour habillage_solo.js (+ y_video : haut de la zone vidéo).
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const D = __dirname, [specF, out] = process.argv.slice(2);
const spec = JSON.parse(fs.readFileSync(specF, 'utf8'));
const police = fs.readFileSync(path.join(D, 'fonts/Montserrat.ttf')).toString('base64');
(async () => {
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.setContent(`<style>@font-face{font-family:Montserrat;src:url(data:font/ttf;base64,${police}) format('truetype');font-weight:100 900}body{margin:0;background:transparent}</style><canvas id="c" width="1080" height="1920"></canvas><span style="font:900 20px Montserrat">a</span>`);
  await pg.evaluate(() => document.fonts.ready);
  for (const f of ['commun.js', 'mise_en_scene.js', 'gags.js']) await pg.addScriptTag({ content: fs.readFileSync(path.join(D, f), 'utf8') });
  for (const s of spec) {
    const img = 'data:image/jpeg;base64,' + fs.readFileSync(s.image).toString('base64');
    for (const quoi of ['haut', 'finv', 'miniature_v']) {
      const data = await pg.evaluate(async ([s, quoi, img]) => {
        const W = 1080, cv = document.getElementById('c'), c = cv.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, W, 1920);
        const ajuste = (txt, taille, max) => { c.font = `900 ${taille}px Montserrat`; return Math.min(taille, taille * max / c.measureText(txt).width); };
        const badge = (x, y, ang, t = 1) => { c.save(); c.translate(x, y); c.rotate(ang); c.scale(t, t); c.fillStyle = ROUGE; c.strokeStyle = BRUN; c.lineWidth = 8; c.beginPath(); c.roundRect(-190, -50, 380, 100, 50); c.fill(); c.stroke(); titre(c, 'SUPER-BÊTES', 0, 2, 50, { couleur: '#fff', contour: '#8a1010', ombre: false }); c.restore(); };
        const pastille = (txt, x, y, taille, fond, coul) => { c.save(); c.font = `900 ${taille}px Montserrat`; const w = c.measureText(txt).width + taille * 1.2, h = taille * 1.7;
          c.fillStyle = fond; c.strokeStyle = BRUN; c.lineWidth = 6; c.beginPath(); c.roundRect(x - w / 2, y - h / 2, w, h, h / 2); c.fill(); c.stroke(); c.fillStyle = coul; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(txt, x, y + taille * .06); c.restore(); };
        const Y = s.y_video;
        const image = async (x, y, w, h) => { const im = new Image(); im.src = img; await im.decode(); const k = Math.max(w / im.width, h / im.height); c.drawImage(im, x + (w - im.width * k) / 2, y + (h - im.height * k) / 2, im.width * k, im.height * k); };
        const bandeau = () => {
          badge(W / 2, 92, -.02, .72);
          pastille(`N°${s.num} · ${s.prenom}`, W / 2, 196, 46, JAUNE, BRUN);
          c.save(); c.translate(W / 2, 0); c.rotate(-.02);
          titre(c, s.l1, 0, 318, ajuste(s.l1, 96, 980), { couleur: CREME });
          titre(c, s.l2, 0, 436, ajuste(s.l2, 116, 1000), { couleur: JAUNE });
          c.restore();
        };
        if (quoi === 'haut') {
          const g = c.createLinearGradient(0, 0, 0, Y); g.addColorStop(0, 'rgba(0,0,0,.5)'); g.addColorStop(1, 'rgba(0,0,0,.15)'); c.fillStyle = g; c.fillRect(0, 0, W, Y);
          bandeau();
          // liseré autour de l'image
          c.fillStyle = BRUN; c.fillRect(0, Y - 8, W, 8); c.fillRect(0, Y + 608, W, 8);
          c.fillStyle = JAUNE; c.fillRect(0, Y - 4, W, 4); c.fillRect(0, Y + 608, W, 4);
          // rappel en bas
          pastille(`Classement complet : épisode ${s.numero_ep}`, W / 2, 1585, 34, 'rgba(255,246,220,.92)', BRUN);
        } else if (quoi === 'finv') {
          c.fillStyle = 'rgba(20,10,4,.78)'; c.fillRect(0, 0, W, 1920);
          badge(W / 2, 330, -.02, .9);
          titre(c, `${s.prenom} · N°${s.num}`, W / 2, 480, ajuste(`${s.prenom} · N°${s.num}`, 92, 960), { couleur: JAUNE });
          titre(c, 'LE CLASSEMENT', W / 2, 640, 84, { couleur: CREME });
          titre(c, 'COMPLET', W / 2, 735, 84, { couleur: CREME });
          titre(c, `« SUPER-BÊTES #${s.numero_ep}`, W / 2, 870, ajuste(`« SUPER-BÊTES #${s.numero_ep}`, 80, 960), { couleur: '#ffffff' });
          titre(c, `${s.titre_ep} »`, W / 2, 965, ajuste(`${s.titre_ep} »`, 80, 960), { couleur: '#ffffff' });
          titre(c, `épisode ${s.numero_ep} · sur la chaîne`, W / 2, 1065, 50, { couleur: CREME, poids: 800 });
          boutonAbonne(c, 1, 0, 9, W / 2, 1210, 99);
        } else {
          c.save(); c.filter = 'blur(28px) brightness(.8)'; await image(-60, -60, W + 120, 2040); c.restore();
          await image(0, 650, W, 608); c.fillStyle = BRUN; c.fillRect(0, 642, W, 8); c.fillRect(0, 1258, W, 8);
          const g = c.createLinearGradient(0, 0, 0, 1920); g.addColorStop(0, 'rgba(0,0,0,.65)'); g.addColorStop(.3, 'rgba(0,0,0,.15)'); g.addColorStop(.7, 'rgba(0,0,0,.15)'); g.addColorStop(1, 'rgba(0,0,0,.6)'); c.fillStyle = g; c.fillRect(0, 0, W, 1920);
          badge(W / 2, 130, -.02, .9);
          c.save(); c.translate(W / 2, 0); c.rotate(-.03);
          titre(c, s.l1, 0, 330, ajuste(s.l1, 130, 1000), { couleur: CREME, contour: BRUN });
          titre(c, s.l2, 0, 490, ajuste(s.l2, 150, 1010), { couleur: JAUNE, contour: BRUN });
          c.restore();
          { c.save(); c.translate(W / 2, 1420); c.rotate(-.06); c.font = '900 76px Montserrat'; const w0 = c.measureText(s.sticker).width, ts = Math.min(76, Math.floor(76 * 860 / w0)), w = w0 * ts / 76 + 90;
            c.fillStyle = '#fff'; c.strokeStyle = ROUGE; c.lineWidth = 14; c.beginPath(); c.roundRect(-w / 2, -72, w, 144, 18); c.fill(); c.stroke(); titre(c, s.sticker, 0, 0, ts, { couleur: ROUGE, contour: '#fff', ombre: false }); c.restore(); }
          pastille(`N°${s.num} · ${s.prenom}`, W / 2, 1620, 56, JAUNE, BRUN);
          return cv.toDataURL('image/jpeg', .9);
        }
        return cv.toDataURL('image/png');
      }, [s, quoi, img]);
      fs.writeFileSync(path.join(out, quoi === 'miniature_v' ? `miniature_v_${s.id}.jpg` : `${quoi}_${s.id}.png`), Buffer.from(data.split(',')[1], 'base64'));
    }
  }
  await b.close();
})();
