// Aperçu d'un dessin : node apercu_dessin.js scripts.js,... code.js sortie.jpg  (code.js définit frame(c))
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const D = __dirname, [liste, code, out] = process.argv.slice(2);
const police = fs.readFileSync(path.join(D, 'fonts/Montserrat.ttf')).toString('base64');
(async () => {
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1920, height: 1080 } }); const errs = [];
  pg.on('pageerror', e => errs.push(String(e)));
  await pg.setContent(`<style>@font-face{font-family:Montserrat;src:url(data:font/ttf;base64,${police}) format('truetype');font-weight:100 900}body{margin:0}</style><canvas id="c" width="1920" height="1080"></canvas><span style="font:900 20px Montserrat">a</span>`);
  await pg.evaluate(() => document.fonts.ready);
  for (const s of liste.split(',')) await pg.addScriptTag({ path: path.join(D, s) });
  await pg.addScriptTag({ path: path.resolve(code) });
  const d = await pg.evaluate(() => { const cv = document.getElementById('c'), c = cv.getContext('2d'); frame(c); return cv.toDataURL('image/jpeg', .85); });
  fs.writeFileSync(out, Buffer.from(d.split(',')[1], 'base64')); if (errs.length) console.error(errs); await b.close();
})();
