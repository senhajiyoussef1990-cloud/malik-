# envoi.py dossier plan (dépôt) branche : pousse un plan terminé depuis un dépôt jetable, puis remplace les PNG locaux par des webp (disque limité)
import sys, os, glob, io, tarfile, subprocess, time, tempfile, shutil, cv2, numpy as np
REP, P, _, BR = sys.argv[1:5]; B = '/tmp/claude-0/s/010040596427/scratchpad/b3d/'; url = open(B + 'url.txt').read().strip(); D = tempfile.mkdtemp(dir=B, prefix='env_'); rq = np.random.default_rng(1)
def g(*a): r = subprocess.run(['git', '-C', D, *a], capture_output=True, text=True); assert r.returncode == 0, (a[0], r.stderr[-250:]); return r.stdout
try:
    os.makedirs(D + '/rendus'); f_ = f'{D}/rendus/{P}.tar'; W = {}
    with tarfile.open(f_, 'w') as T:
        def met(nom, b): i = tarfile.TarInfo(f'{P}/{nom}'); i.size = len(b); T.addfile(i, io.BytesIO(b))
        x = cv2.imread(f'{REP}/{P}/decor/0040.png', cv2.IMREAD_UNCHANGED)[..., :3]; x = x if x.dtype == np.uint8 else np.clip(x / 257 + rq.random(x.shape) - .5, 0, 255).round().astype(np.uint8); met('decor/0040.png', cv2.imencode('.png', x, [cv2.IMWRITE_PNG_COMPRESSION, 9])[1].tobytes())
        for t in sorted(glob.glob(f'{REP}/{P}/animal/*.txt')):
            b = t[:-3]; w = open(b + 'webp', 'rb').read() if not os.path.exists(b + 'png') else cv2.imencode('.webp', cv2.imread(b + 'png'), [cv2.IMWRITE_WEBP_QUALITY, 97])[1].tobytes(); W[b] = w; met('animal/' + os.path.basename(b) + 'webp', w); met('animal/' + os.path.basename(t), open(t, 'rb').read())
    mo = os.path.getsize(f_) / 1e6
    if mo > 90: subprocess.run(['split', '-b', '80M', f_, f_ + '.'], check=True); os.remove(f_)
    g('init', '-q'); g('config', 'remote.origin.url', url); g('config', 'remote.origin.promisor', 'true'); g('config', 'remote.origin.partialclonefilter', 'blob:none'); g('config', 'user.name', 'Claude'); g('config', 'user.email', 'noreply@anthropic.com')
    for k in range(6):
        try:
            g('fetch', '-q', '--filter=blob:none', '--depth', '1', 'origin', BR); g('update-ref', 'refs/heads/tmp', 'FETCH_HEAD'); g('symbolic-ref', 'HEAD', 'refs/heads/tmp'); g('read-tree', 'HEAD'); g('add', '-f', '--ignore-removal', 'rendus')
            g('commit', '-q', '-m', f'Rendu temporaire : {P}\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01KFtbtw7JnjgBvNRRYwXw9L'); g('push', '-q', 'origin', f'HEAD:refs/heads/{BR}'); break
        except AssertionError as e:
            print('nouvel essai', e, flush=True); time.sleep(2 ** k)
    else: raise SystemExit(f'ÉCHEC envoi {P}')
    for b, w in W.items():
        if os.path.exists(b + 'png'): open(b + 'webp', 'wb').write(w); os.remove(b + 'png')
    open(f'{REP}/{P}/envoye', 'w').write('ok'); print(f'envoyé {P} {mo:.0f} Mo')
finally: shutil.rmtree(D, ignore_errors=True)
