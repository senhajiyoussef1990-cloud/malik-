// Rendu : node rendu.js [sortie.mp4]  |  node rendu.js --images 1,4.5,7 (captures PNG)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path'), fs = require('fs');
const FPS = 30;
(async () => {
  const navigateur = await chromium.launch();
  const page = await navigateur.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on('pageerror', e => { console.error('Erreur page :', e); process.exit(1); });
  await page.goto('file://' + path.join(__dirname, 'index.html'));
  await page.evaluate(() => document.fonts.ready);
  const capture = t => page.evaluate(t => { dessiner(t); return document.getElementById('c').toDataURL('image/jpeg', .93); }, t)
    .then(u => Buffer.from(u.split(',')[1], 'base64'));
  const i = process.argv.indexOf('--images');
  if (i > 0) {
    fs.mkdirSync(path.join(__dirname, 'captures'), { recursive: true });
    for (const t of process.argv[i + 1].split(',').map(Number)) fs.writeFileSync(path.join(__dirname, 'captures', `t${t}.jpg`), await capture(t));
  } else {
    const sortie = process.argv[2] || path.join(__dirname, 'sortie', 'video_muette.mp4');
    fs.mkdirSync(path.dirname(sortie), { recursive: true });
    const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', FPS, '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', sortie], { stdio: ['pipe', 'inherit', 'inherit'] });
    const n = await page.evaluate(() => DUREE) * FPS;
    for (let f = 0; f < n; f++) { if (!ff.stdin.write(await capture(f / FPS))) await new Promise(r => ff.stdin.once('drain', r)); if (f % 60 === 0) console.log(`image ${f}/${n}`); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await navigateur.close();
})();
