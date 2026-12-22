// Rendu d'un épisode : node outils/rendu.js le_manipulateur/ep01 [--images 1,4.5,7] [--de 10 --a 20]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path'), fs = require('fs');
const ep = path.resolve(process.argv[2]);
const arg = n => { const i = process.argv.indexOf(n); return i > 0 ? process.argv[i + 1] : null; };
(async () => {
  const E = JSON.parse(fs.readFileSync(path.join(ep, 'travail', 'episode.json'), 'utf8'));
  const nav = await chromium.launch();
  const page = await nav.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on('pageerror', e => { console.error('Erreur page :', e); process.exit(1); });
  page.on('console', m => console.log('[page]', m.text()));
  await page.goto('file://' + path.join(__dirname, '..', 'moteur', 'index.html'));
  await page.evaluate(E => charger(E), E);
  await page.evaluate(() => document.fonts.ready);
  if (arg('--anime')) { // illustrations anime : --anime anime/ep01 (images/*.jpg)
    const n = path.resolve(arg('--anime'), 'nettes'), d = fs.existsSync(n) ? n : path.resolve(arg('--anime'), 'images'), urls = {};
    for (const f of fs.readdirSync(d)) if (f.endsWith('.jpg')) urls[f.slice(0, -4)] = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(d, f)).toString('base64');
    const o = path.resolve(arg('--anime'), '..', 'fiches', 'officielles');
    for (const f of fs.readdirSync(o)) if (f.endsWith('_portrait.png')) urls['fiche_' + f.slice(0, -13)] = 'data:image/png;base64,' + fs.readFileSync(path.join(o, f)).toString('base64');
    await page.addScriptTag({ path: path.join(__dirname, '..', 'moteur', 'anime.js') });
    const bd = path.resolve(arg('--anime'), 'bouches'), bj = path.join(bd, 'bouches.json');   // bouches animées
    if (fs.existsSync(bj)) { const B = JSON.parse(fs.readFileSync(bj)); for (const k in B) if (B[k]) for (const s of 'fmeou') if (s !== B[k][4]) urls[`bouche_${k}_${s}`] = 'data:image/png;base64,' + fs.readFileSync(path.join(bd + '_n', `${k}_${s}.png`)).toString('base64');
      await page.evaluate(([b, p]) => chargerBouches(b, p), [B, JSON.parse(fs.readFileSync(path.join(bd, 'pistes.json')))]); }
    let lot = {}, poids = 0; const envoie = async () => { await page.evaluate(u => chargerImages(u), lot); lot = {}; poids = 0; };   // par paquets : tout d'un coup fait tomber le navigateur
    for (const k in urls) { lot[k] = urls[k]; poids += urls[k].length; if (poids > 2e7) await envoie(); }
    if (poids) await envoie();
  }
  const capture = t => page.evaluate(t => { dessiner(t); return document.getElementById('c').toDataURL('image/jpeg', .92); }, t).then(u => Buffer.from(u.split(',')[1], 'base64'));
  if (arg('--images')) {
    const d = path.join(arg('--anime') ? path.resolve(arg('--anime')) : ep, 'travail', 'captures'); fs.mkdirSync(d, { recursive: true });
    for (const t of arg('--images').split(',').map(Number)) fs.writeFileSync(path.join(d, `t${t}.jpg`), await capture(t));
  } else {
    const de = Number(arg('--de') || 0), a = Number(arg('--a') || E.duree);
    const sortie = arg('--sortie') || path.join(ep, 'travail', 'image.mp4');
    const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', String(E.fps), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '19', '-preset', 'medium', sortie], { stdio: ['pipe', 'inherit', 'inherit'] });
    const n0 = Math.round(de * E.fps), n1 = Math.round(a * E.fps);
    for (let f = n0; f < n1; f++) { if (!ff.stdin.write(await capture(f / E.fps))) await new Promise(r => ff.stdin.once('drain', r)); if (f % 300 === 0) console.log(`image ${f}/${n1}`); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await nav.close();
})();
