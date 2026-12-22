// Test stop motion : node outils/rendu_stop_motion.js 180  (images dans /tmp/stop_img, puis ffmpeg -framerate 12)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const D = '/home/user/malik-/super_betes/anim', N = +process.argv[2] || 180;
const police = fs.readFileSync(path.join(D, 'fonts/Montserrat.ttf')).toString('base64');
(async () => {
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1920, height: 1080 } }); const errs = [];
  pg.on('pageerror', e => errs.push(String(e))); pg.on('console', m => errs.push(m.text()));
  await pg.setContent(`<style>@font-face{font-family:Montserrat;src:url(data:font/ttf;base64,${police}) format('truetype');font-weight:100 900}body{margin:0}</style><canvas id="c" width="1920" height="1080"></canvas><span style="font:900 20px Montserrat">a</span>`);
  await pg.evaluate(() => document.fonts.ready);
  for (const s of ['commun.js', 'mise_en_scene.js', 'gags.js', 'acteur.js', 'inserts.js', 'ep2_animaux.js', 'saison2.js', 'ep9_animaux.js']) await pg.addScriptTag({ path: path.join(D, s) });
  await pg.addScriptTag({ path: path.join(D, 'test_stop_motion.js') });
  for (let n = 0; n < N; n++) {
    const d = await pg.evaluate((n) => { const cv = document.getElementById('c'), c = cv.getContext('2d'); c.setTransform(1,0,0,1,0,0); image(c, n); return cv.toDataURL('image/jpeg', .92); }, n);
    fs.writeFileSync(`/tmp/stop_img/${String(n).padStart(4, '0')}.jpg`, Buffer.from(d.split(',')[1], 'base64'));
  }
  if (errs.length) console.error(errs.slice(0, 5)); await b.close();
})();
