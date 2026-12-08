// Aperçu d'un dessin : [TAILLE=LxH] node apercu_dessin.js scripts.js,... code.js sortie.jpg|png  (code.js définit frame(c))
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const D = __dirname, [liste, code, out] = process.argv.slice(2);
const [LX, LY] = (process.env.TAILLE || '1920x1080').split('x').map(Number); // ex. TAILLE=2560x1440 ; sortie .png possible
const police = fs.readFileSync(path.join(D, 'fonts/Montserrat.ttf')).toString('base64');
(async () => {
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: LX, height: LY } }); const errs = [];
  pg.on('pageerror', e => errs.push(String(e)));
  await pg.setContent(`<style>@font-face{font-family:Montserrat;src:url(data:font/ttf;base64,${police}) format('truetype');font-weight:100 900}body{margin:0}</style><canvas id="c" width="${LX}" height="${LY}"></canvas><span style="font:900 20px Montserrat">a</span>`);
  await pg.evaluate(() => document.fonts.ready);
  for (const s of liste.split(',')) await pg.addScriptTag({ path: path.join(D, s) });
  await pg.addScriptTag({ path: path.resolve(code) });
  const d = await pg.evaluate((png) => { const cv = document.getElementById('c'), c = cv.getContext('2d'); frame(c); return cv.toDataURL(png ? 'image/png' : 'image/jpeg', .9); }, out.endsWith('.png'));
  fs.writeFileSync(out, Buffer.from(d.split(',')[1], 'base64')); if (errs.length) console.error(errs); await b.close();
})();
