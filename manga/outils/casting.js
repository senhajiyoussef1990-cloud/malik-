// Vidéo de casting : portrait + numéro de proposition + voix. node outils/casting.js
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const path = require('path'), fs = require('fs');
const D = path.join(__dirname, '..', 'voix_design'), T = path.join(D, 'travail'); fs.mkdirSync(T, { recursive: true });
const ROLES = [['RAYAN', 'Rayan', 'Le héros · 19 ans', 'determine', 'toitNuit'], ['VICTOR', 'Victor Sorel', 'Le manipulateur · 47 ans', 'charme', 'seminaire'],
  ['NADIA', 'Nadia', 'La mère · 44 ans', 'sourireTriste', 'cuisine'], ['INES', 'Inès', 'La petite sœur · 12 ans', 'joie', 'cuisine'],
  ['YANIS', 'Yanis', 'Le meilleur ami · 19 ans', 'excite', 'rue'], ['LEA', 'Léa', 'La mentore mystérieuse · 22 ans', 'ruse', 'toitNuit'], ['DURAND', 'Mme Durand', 'La complice du séminaire', 'excite', 'seminaire']];
const NOMS_INES = ['Lucie', 'Morgane', 'Maevys'];
(async () => {
  const nav = await chromium.launch(); const page = await nav.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on('pageerror', e => { console.error(e); process.exit(1); });
  await page.goto('file://' + path.join(__dirname, '..', 'moteur', 'index.html')); await page.evaluate(() => document.fonts.ready);
  const liste = [];
  for (const [id, nom, role, expr, decor] of ROLES) for (let n = 1; n <= 3; n++) {
    const mp3 = path.join(D, `${id}_${n}.mp3`); if (!fs.existsSync(mp3)) continue;
    const sous = id === 'INES' ? `Voix de la bibliothèque : ${NOMS_INES[n - 1]}` : 'Voix créée sur mesure';
    const png = await page.evaluate(([id, nom, role, expr, decor, n, sous]) => {
      const c = document.getElementById('c').getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0);
      decorFlou(c, decor, 2, 10); c.fillStyle = 'rgba(5,4,12,.45)'; c.fillRect(0, 0, 1080, 1920);
      dessinePerso(c, id, expr, 540, 900, 1.45, 2 + n, { lumiere: .3, cligne: false });
      const g = c.createLinearGradient(0, 1250, 0, 1920); g.addColorStop(0, 'rgba(5,4,12,0)'); g.addColorStop(.35, 'rgba(5,4,12,.92)'); c.fillStyle = g; c.fillRect(0, 1250, 1080, 670);
      c.textAlign = 'center'; c.fillStyle = '#fff'; c.font = '900 110px "Inter Display", "Inter"'; c.fillText(nom.toUpperCase(), 540, 1560);
      c.fillStyle = '#ffb3c0'; c.font = '700 46px "Inter"'; c.fillText(role, 540, 1630);
      c.fillStyle = '#d02a40'; c.beginPath(); c.roundRect(290, 1680, 500, 110, 55); c.fill();
      c.fillStyle = '#fff'; c.font = '900 60px "Inter"'; c.fillText(`PROPOSITION ${n}`, 540, 1755);
      c.fillStyle = '#aaa'; c.font = '500 34px "Inter"'; c.fillText(sous, 540, 1850);
      c.fillStyle = '#fff'; c.font = '800 44px "Inter"'; c.fillText('CASTING · LE MANIPULATEUR', 540, 120);
      return document.getElementById('c').toDataURL('image/png');
    }, [id, nom, role, expr, decor, n, sous]);
    const img = path.join(T, `${id}_${n}.png`); fs.writeFileSync(img, Buffer.from(png.split(',')[1], 'base64'));
    const seg = path.join(T, `${id}_${n}.mp4`);
    execFileSync('ffmpeg', ['-y', '-v', 'error', '-loop', '1', '-framerate', '30', '-i', img, '-i', mp3, '-af', 'adelay=400|400,apad=pad_dur=0.8', '-c:v', 'libx264', '-tune', 'stillimage', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '44100', '-ac', '2', '-shortest', seg]);
    liste.push(`file '${seg}'`);
  }
  await nav.close();
  fs.writeFileSync(path.join(T, 'liste.txt'), liste.join('\n'));
  execFileSync('ffmpeg', ['-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(T, 'liste.txt'), '-c', 'copy', '-movflags', '+faststart', path.join(D, 'CASTING_VOIX.mp4')]);
  console.log('ok', liste.length, 'propositions');
})();
