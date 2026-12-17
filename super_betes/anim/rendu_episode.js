// Rendu d'un épisode complet : node rendu_episode.js [--ep ../ep01_les_immortels] [--images 10,95.5] [--de 0 --a 60] [--pages 3]
//   --images : écrit travail/ep_<t>.jpg ; sinon rend la vidéo en parallèle (plusieurs pages Chromium), puis mixe voix + bruitages.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { spawn, execFileSync } = require('child_process');
const D = __dirname, FPS = 30, args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const ep = path.resolve(D, opt('--ep', '../ep01_les_immortels')), nomEp = path.basename(ep);
const stills = opt('--images') ? opt('--images').split(',').map(Number) : null, NP = +opt('--pages', 3);
const SCRIPTS = ['commun.js', 'tardigrade.js', 'decor_mousse.js', 'axolotl.js', 'decor_canal.js', 'grenouille.js', 'decor_foret.js', 'rat_taupe.js', 'decor_tunnel.js', 'requin.js', 'decor_arctique.js', 'meduse.js', 'decor_nuit.js', 'mise_en_scene.js', 'gags.js', 'acteur.js', 'inserts.js', 'ep2_animaux.js', 'ep3_animaux.js', 'vignettes.js', 'sans_humains.js', 'vignettes_ep1.js', 'ouverture.js', 'kevin_intro.js', 'activites.js', 'episode1.js'];
if (nomEp.startsWith('ep02')) SCRIPTS.splice(0, SCRIPTS.length, 'commun.js', 'muets_saison.js', 'mise_en_scene.js', 'gags.js', 'acteur.js', 'inserts.js', 'ep2_animaux.js', 'ep2_decors.js', 'ep3_animaux.js', 'vignettes.js', 'sans_humains.js', 'vignettes_ep2.js', 'tacles_saison.js', 'activites.js', 'episode2.js');
if (nomEp.startsWith('ep03')) SCRIPTS.splice(0, SCRIPTS.length, 'commun.js', 'muets_saison.js', 'mise_en_scene.js', 'gags.js', 'acteur.js', 'inserts.js', 'ep2_animaux.js', 'ep2_decors.js', 'ep3_animaux.js', 'ep3_decors.js', 'vignettes.js', 'sans_humains.js', 'tacles_saison.js', 'activites.js', 'episode3.js');
const SAISON = ['commun.js', 'muets_saison.js', 'mise_en_scene.js', 'gags.js', 'acteur.js', 'inserts.js', 'ep2_animaux.js', 'ep2_decors.js', 'ep3_animaux.js', 'ep3_decors.js', 'vignettes.js', 'sans_humains.js', 'activites.js', 'ep4_animaux.js', 'ep5_animaux.js', 'ep6_animaux.js', 'ep7_animaux.js', 'ep8_animaux.js', 'saison.js', 'figurants_saison.js', 'tacles_saison.js'];
const NUM = +nomEp.slice(2, 4); if (NUM >= 4) SCRIPTS.splice(0, SCRIPTS.length, ...SAISON, ...(NUM === 8 ? ['tardigrade.js', 'meduse.js'] : []), ...(NUM >= 9 ? ['saison2.js', `ep${NUM}_animaux.js`] : []), `episode${NUM}.js`);
const EPJ = fs.readFileSync(path.join(ep, 'voix/episode.json'), 'utf8');
const police = fs.readFileSync(path.join(D, 'fonts/Montserrat.ttf')).toString('base64');
async function page(b) {
  const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const errs = []; pg.on('pageerror', e => errs.push(String(e))); pg.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await pg.setContent(`<style>@font-face{font-family:Montserrat;src:url(data:font/ttf;base64,${police}) format('truetype');font-weight:100 900}body{margin:0}</style><canvas id="c" width="1920" height="1080"></canvas><span style="font:900 20px Montserrat">a</span>`);
  await pg.evaluate(() => document.fonts.ready);
  await pg.addScriptTag({ content: `const EP = ${EPJ}; const EP_NOM = ${JSON.stringify(nomEp)};` });
  for (const s of SCRIPTS) await pg.addScriptTag({ path: path.join(D, s) });
  if (errs.length) { console.error('ERREURS', errs); process.exit(1); }
  pg.errs = errs;
  pg.img = (t) => pg.evaluate((t) => { const cv = document.getElementById('c'), c = cv.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, 1920, 1080); frame(c, t); return cv.toDataURL('image/jpeg', .92); }, t);
  return pg;
}
(async () => {
  const trav = path.join(D, 'travail'), sortie = path.join(D, 'sortie'); fs.mkdirSync(trav, { recursive: true }); fs.mkdirSync(sortie, { recursive: true });
  const b = await chromium.launch(); const p0 = await page(b);
  const manque = await p0.evaluate(() => [...new Set(MANQUE)]); if (manque.length) console.log('mots introuvables :', manque.join(', '));
  const T = await p0.evaluate(() => DUREE_FINALE), PISTES = await p0.evaluate(() => PISTES);
  fs.writeFileSync(path.join(D, 'travail', `tl_${nomEp}.json`), JSON.stringify(await p0.evaluate(() => ({ S: TL.S, R: TL.R, duree: DUREE_FINALE }))));
  if (fs.existsSync(path.join(ep, 'musique/fond.wav'))) PISTES.push([path.relative(D, path.join(ep, 'musique/fond.wav')), 0, .5]);
  if (args.includes('--tl')) { fs.writeFileSync(path.join(D, 'travail', `ev_${nomEp}.json`), JSON.stringify(await p0.evaluate(() => ({ P: PISTES, I: INSERTS })))); await b.close(); return; }
  console.log('durée', T.toFixed(1), 's', 'pistes', PISTES.length);
  if (args.includes('--inserts')) { const L = await p0.evaluate(() => INSERTS); console.log(L.length, 'inserts', JSON.stringify(L.map(x => x[0]))); }
  if (stills) {
    for (const t of stills) fs.writeFileSync(path.join(trav, `ep_${t}.jpg`), Buffer.from((await p0.img(t)).split(',')[1], 'base64'));
    if (p0.errs.length) console.error('ERREURS', p0.errs.slice(0, 5));
    await b.close(); return;
  }
  const de = +opt('--de', 0), a = Math.min(+opt('--a', T), T), N0 = Math.round(de * FPS), N1 = Math.round(a * FPS);
  const pages = [p0]; for (let i = 1; i < NP; i++) pages.push(await page(b));
  const tranche = Math.ceil((N1 - N0) / NP), t0 = Date.now(); let fait = 0;
  await Promise.all(pages.map(async (pg, k) => {
    const i0 = N0 + k * tranche, i1 = Math.min(N1, i0 + tranche);
    const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', path.join(trav, `seg_${k}.mp4`)], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = i0; i < i1; i++) {
      const d = await pg.img(i / FPS); if (!ff.stdin.write(Buffer.from(d.split(',')[1], 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      if (++fait % 300 === 0) { const s = (Date.now() - t0) / 1000; console.log(`${fait}/${N1 - N0} images, ${(fait / s).toFixed(1)} img/s, reste ~${((N1 - N0 - fait) / (fait / s) / 60).toFixed(0)} min`); }
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
    if (pg.errs.length) console.error('ERREURS page', k, pg.errs.slice(0, 3));
  }));
  await b.close();
  fs.writeFileSync(path.join(trav, 'segments.txt'), pages.map((_, k) => `file 'seg_${k}.mp4'`).join('\n'));
  const muet = path.join(trav, 'muet_ep.mp4');
  execFileSync('ffmpeg', ['-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(trav, 'segments.txt'), '-c', 'copy', muet]);
  // audio : pistes décalées de « de »
  const pj = path.join(trav, 'pistes.json'); fs.writeFileSync(pj, JSON.stringify(PISTES.filter(([, t]) => t < a).map(([f, t, v, d]) => d ? [path.join(D, f), t - de, v, d] : [path.join(D, f), t - de, v])));
  const wav = path.join(trav, 'mix.wav');
  execFileSync('/root/venvs/cb/bin/python', [path.join(D, '../outils/mixage.py'), pj, String(a - de), wav], { stdio: 'inherit' });
  const out = path.join(sortie, de === 0 && a === T ? `${nomEp}.mp4` : `${nomEp}_${de}-${a}.mp4`);
  execFileSync('ffmpeg', ['-y', '-v', 'error', '-i', muet, '-i', wav, '-map', '0:v', '-map', '1:a', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', out]);
  console.log('ok', out, ((Date.now() - t0) / 60000).toFixed(1), 'min');
})();
