// node rendu.js [--images 1,5.5,12] [--scene scene_proto.js]
//   sans --images : rend la vidéo complète sortie/prototype.mp4 (avec voix et ambiance)
//   avec --images : écrit travail/img_<t>.jpg pour vérifier le dessin
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { spawn, execFileSync } = require('child_process');
const D = __dirname, FPS = 30, args = process.argv.slice(2);
const opt = (k) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : null; };
const stills = opt('--images') ? opt('--images').split(',').map(Number) : null;
const scene = opt('--scene') || 'scene_proto.js';
const SCRIPTS = ['commun.js', 'tardigrade.js', 'decor_mousse.js', 'axolotl.js', 'decor_canal.js', 'grenouille.js', 'decor_foret.js', 'rat_taupe.js', 'decor_tunnel.js', 'requin.js', 'decor_arctique.js', 'meduse.js', 'decor_nuit.js', 'mise_en_scene.js', 'ouverture.js', 'kevin_intro.js', 'gags.js', scene];
(async () => {
  fs.mkdirSync(path.join(D, 'travail'), { recursive: true }); fs.mkdirSync(path.join(D, 'sortie'), { recursive: true });
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const errs = []; pg.on('pageerror', e => errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  const police = fs.readFileSync(path.join(D, 'fonts/Montserrat.ttf')).toString('base64');
  await pg.setContent(`<style>@font-face{font-family:Montserrat;src:url(data:font/ttf;base64,${police}) format('truetype');font-weight:100 900}body{margin:0}</style><canvas id="c" width="1920" height="1080"></canvas><span style="font:900 20px Montserrat">a</span>`);
  await pg.evaluate(() => document.fonts.ready);
  for (const s of SCRIPTS) if (fs.existsSync(path.join(D, s))) await pg.addScriptTag({ path: path.join(D, s) });
  if (errs.length) { console.error('ERREURS', errs); process.exit(1); }
  const img = (t) => pg.evaluate((t) => { const cv = document.getElementById('c'), c = cv.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, 1920, 1080); frame(c, t); return cv.toDataURL('image/jpeg', .93); }, t);
  if (stills) {
    for (const t of stills) fs.writeFileSync(path.join(D, `travail/img_${t}.jpg`), Buffer.from((await img(t)).split(',')[1], 'base64'));
  } else {
    const T = await pg.evaluate(() => DUREE), PISTES = await pg.evaluate(() => PISTES), muet = path.join(D, 'travail/muet.mp4');
    const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', muet], { stdio: ['pipe', 'inherit', 'inherit'] });
    const N = Math.round(T * FPS);
    for (let i = 0; i < N; i++) {
      const d = await img(i / FPS); if (!ff.stdin.write(Buffer.from(d.split(',')[1], 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      if (i % 150 === 0) console.log(`image ${i}/${N}`);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
    // pistes : [fichier, début (s), volume]
    const ins = [], filt = [];
    PISTES.forEach(([f, t0, vol], i) => { ins.push('-i', path.join(D, f)); filt.push(`[${i + 1}]adelay=${Math.round(t0 * 1000)}:all=1,volume=${vol}[a${i}]`); });
    filt.push(PISTES.map((_, i) => `[a${i}]`).join('') + `amix=inputs=${PISTES.length}:normalize=0,apad,loudnorm=I=-16:TP=-1.5[s]`);
    execFileSync('ffmpeg', ['-y', '-v', 'error', '-i', muet, ...ins, '-filter_complex', filt.join(';'), '-map', '0:v', '-map', '[s]', '-t', String(T),
      '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', path.join(D, 'sortie/prototype.mp4')]);
    console.log('ok', T, 's');
  }
  await b.close(); if (errs.length) { console.error('ERREURS', errs.slice(0, 5)); process.exit(1); }
})();
