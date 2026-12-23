# lance_n.py plan_xxx script dossier voies : calcule tous les plans d'un découpage ; reprend là où il s'est arrêté
import sys, os, subprocess, importlib, threading, time, glob
sys.path.insert(0, os.getcwd()); mod, script, rep, voies = sys.argv[1:5]; D = importlib.import_module(mod); N = {p: max(f, D.BOUCLE.get(p, 0)) for p, f in D.besoin().items()}; ORDRE = sorted(N, key=lambda p: -N[p]); v = threading.Lock(); env = dict(os.environ); env.setdefault('ECHELLE', '1.5'); env['OMP_NUM_THREADS'] = str(max(1, 4 // int(voies)))
def fini(p): return os.path.exists(f'{rep}/{p}/decor/0040.png') and all(os.path.exists(f'{rep}/{p}/animal/{i:04d}.png') for i in range(N[p] + 1))
def un(p):
    t = time.time(); os.makedirs(f'{rep}/{p}', exist_ok=True)
    for mode, li in (('decor', '40'), ('animal', f'0-{N[p]}'), ('animal', f'0-{N[p]}')):
        if fini(p): break
        r = subprocess.run(['nice', '-n', '5', '../v/bin/python', script + '.py', f'{rep}/{p}/{mode}', p, mode, li], env=dict(env, BITS='16' if mode == 'decor' else '8'), capture_output=True, text=True); open(f'{rep}/{p}/{mode}.log', 'w').write('\n'.join(x for x in (r.stdout + r.stderr).split('\n') if 'IMAGE' in x or 'Error' in x or 'line' in x))
    print(f'PLAN {p} {"FINI" if fini(p) else "INCOMPLET"} {len(glob.glob(f"{rep}/{p}/animal/*.png"))}/{N[p] + 1} en {(time.time() - t) / 60:.1f} min  {time.strftime("%H:%M")}', flush=True)
def voie():
    while True:
        with v:
            if not ORDRE: return
            p = ORDRE.pop(0)
        if not fini(p): un(p)
T = [threading.Thread(target=voie) for _ in range(int(voies))]; [t.start() for t in T]; [t.join() for t in T]; print('TOUT FINI' if all(fini(p) for p in N) else 'INCOMPLET', sum(N.values()) + len(N), 'images', flush=True)
