// Habillage des Shorts (1080×1920) : node habillage_short.js spec.json dossier_sortie
// Écrit pour chaque Short : titre_<id>.png (bandeau du haut, transparent) et fin_<id>.png (carte de fin plein écran).
// spec.json : [{ id, titre: ['LIGNE 1', 'LIGNE 2'], sous: '(petite phrase)', episode: 'LES IMMORTELS' }]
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
    for (const quoi of ['titre', 'fin']) {
      const png = await pg.evaluate(([s, quoi]) => {
        const cv = document.getElementById('c'), c = cv.getContext('2d'); c.clearRect(0, 0, 1080, 1920);
        const ajuste = (txt, taille, max) => { c.font = `900 ${taille}px Montserrat`; return Math.min(taille, taille * max / c.measureText(txt).width); };
        if (quoi === 'titre') {
          // petite pastille de la chaîne
          c.save(); c.translate(540, 110); c.rotate(-.02); c.fillStyle = ROUGE; c.strokeStyle = BRUN; c.lineWidth = 6;
          c.beginPath(); c.roundRect(-190, -36, 380, 72, 36); c.fill(); c.stroke();
          titre(c, 'SUPER-BÊTES', 0, 2, 40, { couleur: '#fff', contour: '#8a1010', ombre: false }); c.restore();
          const [l1, l2] = s.titre;
          c.save(); c.translate(540, 0); c.rotate(-.025);
          titre(c, l1, 0, 225, ajuste(l1, 104, 980), { couleur: CREME });
          titre(c, l2, 0, 345, ajuste(l2, 124, 1000), { couleur: JAUNE });
          c.restore();
          if (s.sous) titre(c, s.sous, 540, 445, ajuste(s.sous, 46, 900), { couleur: '#ffffff', poids: 800 });
        } else {
          c.fillStyle = 'rgba(20,10,4,.9)'; c.fillRect(0, 0, 1080, 1920);
          titre(c, 'LA SUITE ?', 540, 600, 120, { couleur: JAUNE });
          titre(c, 'ÉPISODE COMPLET', 540, 780, 76, { couleur: CREME });
          titre(c, '« ' + s.episode + ' »', 540, 880, ajuste('« ' + s.episode + ' »', 84, 980), { couleur: '#ffffff' });
          titre(c, 'sur la chaîne', 540, 990, 56, { couleur: CREME, poids: 800 });
          boutonAbonne(c, 1, 0, 9, 540, 1240, 99);
          // flèche vers le bouton
          c.save(); c.translate(540, 1110); c.fillStyle = JAUNE; c.strokeStyle = BRUN; c.lineWidth = 6;
          c.beginPath(); c.moveTo(-28, -30); c.lineTo(28, -30); c.lineTo(28, 0); c.lineTo(52, 0); c.lineTo(0, 44); c.lineTo(-52, 0); c.lineTo(-28, 0); c.closePath(); c.fill(); c.stroke(); c.restore();
        }
        return cv.toDataURL('image/png');
      }, [s, quoi]);
      fs.writeFileSync(path.join(out, `${quoi}_${s.id}.png`), Buffer.from(png.split(',')[1], 'base64'));
    }
  }
  await b.close();
})();
