// Fiches personnages de « 30 jours » : node outils/casting_30j.js → trente_jours/casting/*.png + PLANCHE_PERSONNAGES.jpg
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const path = require('path'), fs = require('fs');
const D = path.join(__dirname, '..', 'trente_jours', 'casting'); fs.mkdirSync(D, { recursive: true });
const ROLES = [['NOAH', 'Noah', 'Le héros · 17 ans', 'fatigue', 'toitNuit', '#7ab8ff'], ['SARAH', 'Sarah', 'La meilleure amie · 17 ans', 'joie', 'rue', '#ffc04a'],
  ['JADE', 'Jade', 'La nouvelle · 17 ans', 'ruse', 'toitNuit', '#4ae0c0'], ['THEO', 'Théo', 'Le clown de la classe · 16 ans', 'excite', 'rue', '#8ae06a'],
  ['LUCAS', 'Lucas', 'Le caïd · 18 ans', 'sombre', 'rue', '#ff5a6a'], ['ILYES', 'Ilyès', 'Le silencieux · 17 ans', 'neutre', 'toitNuit', '#c8a0ff'],
  ['MOREL', 'M. Morel', 'Le prof principal · 52 ans', 'inquiet', 'cuisine', '#e0b080'], ['FAURE', 'Mme Faure', 'La proviseure · 58 ans', 'sceptique', 'seminaire', '#c0c0d8']];
(async () => {
  const nav = await chromium.launch(); const page = await nav.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on('pageerror', e => { console.error(e); process.exit(1); });
  await page.goto('file://' + path.join(__dirname, '..', 'moteur', 'index.html')); await page.evaluate(() => document.fonts.ready);
  const pngs = [];
  for (const [id, nom, role, expr, decor, coul] of ROLES) {
    const png = await page.evaluate(([id, nom, role, expr, decor, coul]) => {
      const c = document.getElementById('c').getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0);
      decorFlou(c, decor, 2, 10); c.fillStyle = 'rgba(5,4,12,.55)'; c.fillRect(0, 0, 1080, 1920);
      dessinePerso(c, id, expr, 540, 900, 1.45, 3, { lumiere: .3, cligne: false });
      const g = c.createLinearGradient(0, 1250, 0, 1920); g.addColorStop(0, 'rgba(5,4,12,0)'); g.addColorStop(.35, 'rgba(5,4,12,.94)'); c.fillStyle = g; c.fillRect(0, 1250, 1080, 670);
      c.textAlign = 'center'; c.fillStyle = '#fff'; c.font = '900 120px "Inter Display", "Inter"'; c.fillText(nom.toUpperCase(), 540, 1620);
      c.fillStyle = coul; c.font = '700 52px "Inter"'; c.fillText(role, 540, 1700);
      c.fillStyle = '#fff'; c.font = '800 44px "Inter"'; c.fillText('30 JOURS · PSYCHOSAGA', 540, 120);
      return document.getElementById('c').toDataURL('image/png');
    }, [id, nom, role, expr, decor, coul]);
    const f = path.join(D, `${id}.png`); fs.writeFileSync(f, Buffer.from(png.split(',')[1], 'base64')); pngs.push(f);
  }
  await nav.close();
  const args = ['-y', '-v', 'error']; pngs.forEach(p => args.push('-i', p));
  const sc = pngs.map((_, i) => `[${i}]scale=540:960[s${i}]`).join(';');
  args.push('-filter_complex', `${sc};${pngs.map((_, i) => `[s${i}]`).join('')}xstack=inputs=8:layout=0_0|w0_0|w0+w1_0|w0+w1+w2_0|0_h0|w0_h0|w0+w1_h0|w0+w1+w2_h0`, '-q:v', '3', path.join(D, 'PLANCHE_PERSONNAGES.jpg'));
  execFileSync('ffmpeg', args); console.log('ok');
})();
