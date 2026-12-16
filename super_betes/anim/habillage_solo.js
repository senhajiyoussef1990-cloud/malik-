// Habillage des vidéos « un animal » (16:9) : node habillage_solo.js spec.json dossier_sortie
// Écrit pour chaque vidéo : titre_<id>.png (grand titre de l'accroche, transparent), fin_<id>.png (carte de fin,
// semi-transparente, posée sur l'image figée) et miniature_<id>.jpg (1280×720, sur une image de la vidéo).
// spec.json : [{ id, l1, l2, sticker, prenom, num, episode: 'LES RAPIDES', numero_ep: 6, image: 'chemin.jpg' }]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const D = __dirname, [specF, out] = process.argv.slice(2);
const spec = JSON.parse(fs.readFileSync(specF, 'utf8'));
const police = fs.readFileSync(path.join(D, 'fonts/Montserrat.ttf')).toString('base64');
(async () => {
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await pg.setContent(`<style>@font-face{font-family:Montserrat;src:url(data:font/ttf;base64,${police}) format('truetype');font-weight:100 900}body{margin:0;background:transparent}</style><canvas id="c" width="1920" height="1080"></canvas><span style="font:900 20px Montserrat">a</span>`);
  await pg.evaluate(() => document.fonts.ready);
  for (const f of ['commun.js', 'mise_en_scene.js', 'gags.js']) await pg.addScriptTag({ content: fs.readFileSync(path.join(D, f), 'utf8') });
  for (const s of spec) {
    const img = 'data:image/jpeg;base64,' + fs.readFileSync(s.image).toString('base64');
    for (const quoi of ['titre', 'fin', 'miniature']) {
      const data = await pg.evaluate(async ([s, quoi, img]) => {
        const cv = document.getElementById('c'), c = cv.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, 1920, 1080);
        const ajuste = (txt, taille, max) => { c.font = `900 ${taille}px Montserrat`; return Math.min(taille, taille * max / c.measureText(txt).width); };
        const badge = (x, y, ang, t = 1) => { c.save(); c.translate(x, y); c.rotate(ang); c.scale(t, t); c.fillStyle = ROUGE; c.strokeStyle = BRUN; c.lineWidth = 8; c.beginPath(); c.roundRect(-190, -50, 380, 100, 50); c.fill(); c.stroke(); titre(c, 'SUPER-BÊTES', 0, 2, 50, { couleur: '#fff', contour: '#8a1010', ombre: false }); c.restore(); };
        if (quoi === 'titre') {
          const g = c.createLinearGradient(0, 0, 0, 520); g.addColorStop(0, 'rgba(0,0,0,.55)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, 1920, 520);
          badge(960, 80, -.02, .8);
          c.save(); c.translate(960, 0); c.rotate(-.02);
          titre(c, s.l1, 0, 215, ajuste(s.l1, 120, 1500), { couleur: CREME });
          titre(c, s.l2, 0, 355, ajuste(s.l2, 150, 1650), { couleur: JAUNE });
          c.restore();
        } else if (quoi === 'fin') {
          c.fillStyle = 'rgba(20,10,4,.78)'; c.fillRect(0, 0, 1920, 1080);
          badge(960, 110, -.02, .9);
          titre(c, `${s.prenom} · N°${s.num}`, 960, 270, ajuste(`${s.prenom} · N°${s.num}`, 96, 1500), { couleur: JAUNE });
          titre(c, 'LE CLASSEMENT COMPLET', 960, 420, 80, { couleur: CREME });
          const ep = `« ${s.episode} »`; titre(c, ep, 960, 530, ajuste(ep, 96, 1600), { couleur: '#ffffff' });
          titre(c, `épisode ${s.numero_ep} · sur la chaîne`, 960, 630, 54, { couleur: CREME, poids: 800 });
          boutonAbonne(c, 1, 0, 9, 960, 850, 99);
        } else {
          const im = new Image(); im.src = img; await im.decode(); c.drawImage(im, 200, -54, 2150, 1210);
          const d = c.createLinearGradient(0, 0, 1150, 0); d.addColorStop(0, 'rgba(0,0,0,.7)'); d.addColorStop(.6, 'rgba(0,0,0,.35)'); d.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = d; c.fillRect(0, 0, 1920, 1080);
          titre(c, s.l1, 520, 270, ajuste(s.l1, 140, 940), { couleur: CREME, contour: BRUN });
          titre(c, s.l2, 520, 450, ajuste(s.l2, 180, 960), { couleur: JAUNE, contour: BRUN });
          { c.save(); c.translate(520, 700); c.rotate(-.07); c.font = '900 76px Montserrat'; const w0 = c.measureText(s.sticker).width, ts = Math.min(76, Math.floor(76 * 760 / w0)), w = w0 * ts / 76 + 90;
            c.fillStyle = '#fff'; c.strokeStyle = ROUGE; c.lineWidth = 14; c.beginPath(); c.roundRect(-w / 2, -72, w, 144, 18); c.fill(); c.stroke(); titre(c, s.sticker, 0, 0, ts, { couleur: ROUGE, contour: '#fff', ombre: false }); c.restore(); }
          badge(1700, 100, .08);
          titre(c, s.prenom, 520, 920, ajuste(s.prenom, 90, 900), { couleur: '#fff', contour: BRUN });
          const p = document.createElement('canvas'); p.width = 1280; p.height = 720; p.getContext('2d').drawImage(cv, 0, 0, 1280, 720);
          return p.toDataURL('image/jpeg', .9);
        }
        return cv.toDataURL('image/png');
      }, [s, quoi, img]);
      fs.writeFileSync(path.join(out, quoi === 'miniature' ? `miniature_${s.id}.jpg` : `${quoi}_${s.id}.png`), Buffer.from(data.split(',')[1], 'base64'));
    }
  }
  await b.close();
})();
