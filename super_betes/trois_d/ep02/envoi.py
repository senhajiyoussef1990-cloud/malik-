# envoi.py dossier plan dépôt branche : range un plan terminé (images légères + décor) dans une archive et la pousse sur la branche temporaire
import sys, os, glob, io, tarfile, subprocess, time, cv2, numpy as np
REP, P, DEPOT, BR = sys.argv[1:5]; g = lambda *a: subprocess.run(['git', '-C', DEPOT, *a], capture_output=True, text=True); os.makedirs(DEPOT + '/rendus', exist_ok=True); rq = np.random.default_rng(1); f_ = f'{DEPOT}/rendus/{P}.tar'
with tarfile.open(f_, 'w') as T:
    def met(nom, b): i = tarfile.TarInfo(f'{P}/{nom}'); i.size = len(b); T.addfile(i, io.BytesIO(b))
    x = cv2.imread(f'{REP}/{P}/decor/0040.png', cv2.IMREAD_UNCHANGED)[..., :3]; x = x if x.dtype == np.uint8 else np.clip(x / 257 + rq.random(x.shape) - .5, 0, 255).round().astype(np.uint8); met('decor/0040.png', cv2.imencode('.png', x, [cv2.IMWRITE_PNG_COMPRESSION, 9])[1].tobytes())
    for f in sorted(glob.glob(f'{REP}/{P}/animal/*.png')): met('animal/' + os.path.basename(f)[:-3] + 'webp', cv2.imencode('.webp', cv2.imread(f), [cv2.IMWRITE_WEBP_QUALITY, 97])[1].tobytes()); met('animal/' + os.path.basename(f)[:-3] + 'txt', open(f[:-3] + 'txt', 'rb').read())
mo = os.path.getsize(f_) / 1e6; parts = [f_]
if mo > 90: subprocess.run(['split', '-b', '80M', f_, f_ + '.'], check=True); os.remove(f_); parts = sorted(glob.glob(f_ + '.*'))
rel = [os.path.relpath(x, DEPOT) for x in parts]
g('update-index', '--no-assume-unchanged', *rel); g('update-index', '--no-skip-worktree', *rel)   # plan déjà envoyé puis refait : sans ces deux appels séparés, le commit serait vide
g('add', '-f', *parts); g('commit', '-q', '-m', f'Rendu temporaire : {P}\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>')
for k in range(6):
    r = g('push', '-u', 'origin', f'HEAD:{BR}')
    if r.returncode == 0: open(f'{REP}/{P}/envoye', 'w').write('ok'); print(f'envoyé {P} {mo:.0f} Mo'); [os.remove(x) for x in parts]; g('update-index', '--skip-worktree', *[os.path.relpath(x, DEPOT) for x in parts]); break
    time.sleep(2 ** k)
else: print('ÉCHEC envoi', P, r.stderr[-250:])
