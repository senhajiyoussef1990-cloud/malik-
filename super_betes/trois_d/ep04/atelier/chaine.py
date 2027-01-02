# chaine.py dossier voies [mots des séquences] : calcule toutes les séquences de l'épisode à la suite, sans temps mort entre elles ; reprend là où il s'est arrêté
import sys, os, subprocess, importlib, threading, time, glob, signal
from PIL import Image
ICI = os.getcwd(); EP3 = os.path.abspath('../ep3'); REP, VOIES = os.path.abspath(sys.argv[1]), int(sys.argv[2]); sys.path[:0] = [ICI, EP3]
SEQ = [('plan_gilbert_n', 'gilbert', ICI), ('plan_ouverture_n', 'gilbert', ICI), ('plan_dede_n', 'drongo', ICI), ('plan_vanessa_n', 'vanessa_nature', ICI), ('plan_jessica_n', 'jessica_nature', ICI), ('plan_jeanmichel_n', 'jeanmichel_nature', ICI), ('plan_mireille_n', 'mireille_nature', ICI), ('plan_tz_fabrice', 'fabrice', EP3), ('plan_tz_rocky', 'rocky', EP3), ('plan_tz_bruno', 'bruno', EP3)]
if 'SEQ' in os.environ: SEQ = [(*x.split(':'), ICI) for x in os.environ['SEQ'].split(',')]   # SEQ=plan_kevin_n:kevin_nature
if len(sys.argv) > 3: SEQ = [s for s in SEQ if any(k in s[0] for k in sys.argv[3].split(','))]
env = dict(os.environ); env.setdefault('ECHELLE', '1.5'); env['OMP_NUM_THREADS'] = str(max(1, 4 // VOIES)); v = threading.Lock(); ve = threading.Lock(); PROC = set(); T0 = time.time(); FAIT = [0]
NS = [(m, s, d, p, max(n, getattr(M, 'BOUCLE', {}).get(p, 0))) for m, s, d in SEQ for M in (importlib.import_module(m),) for p, n in sorted(M.besoin().items(), key=lambda z: -z[1])]
if 'SEULS' in os.environ: NS = [x for x in NS if x[3] in os.environ['SEULS'].split(',')]
im = lambda p, i: f'{REP}/{p}/animal/{i:04d}'
def fini(p, n): return os.path.exists(f'{REP}/{p}/decor/0040.png') and all(os.path.exists(im(p, i) + '.png') or os.path.exists(im(p, i) + '.webp') for i in range(n + 1))
def lumiere(p):   # un plan commencé garde son réglage de lumière jusqu'au bout
    f = f'{REP}/{p}/spp.txt'
    if not os.path.exists(f): open(f, 'w').write('6' if glob.glob(f'{REP}/{p}/animal/*.png') else env.get('SPP', '6'))
    return open(f).read()
def envoie(p, n):   # machine auxiliaire : le plan terminé part sur la branche temporaire
    if 'BRANCHE' in env and fini(p, n):
        with ve: q = subprocess.run([sys.executable, ICI + '/envoi.py', REP, p, env['DEPOT'], env['BRANCHE']], capture_output=True, text=True); print('      ', (q.stdout + q.stderr).strip()[-300:], flush=True)
def verifie(p):   # une image coupée net par un arrêt est refaite
    T_ = sorted(glob.glob(f'{REP}/{p}/*/*.png'), key=os.path.getmtime)
    for f in [x for x in T_[:-4] if os.path.getsize(x) < 20000] + T_[-4:]:   # disque plein : fichiers vides ou tronqués
        try: Image.open(f).load(); assert '/decor/' in f or os.path.getsize(f[:-3] + 'txt') > 5
        except Exception: print('image abîmée, refaite :', f, flush=True); os.remove(f)
def large(p, mode):   # vues larges de Nadine : seuls la toile, l'araignée et les oiseaux sont recalculés, posés sur le décor fixe
    import re; b = re.sub(r'\d+$', '', p)
    return dict(CALQUE=f'{REP}/{p}/decor/0040.png', SPP='24', SEUIL='.01', **(dict(CACHE='1') if b == 'n_large' else {})) if mode == 'animal' and b in ('n_fil', 'n_dessous', 'n_riviere', 'n_large') else {}
def un(m, s, d, p, n):
    t = time.time(); os.makedirs(f'{REP}/{p}', exist_ok=True); a0 = len(glob.glob(f'{REP}/{p}/animal/*.png'))
    for mode, li in (('decor', '40'), ('animal', f'0-{n}'), ('animal', f'0-{n}')):
        if fini(p, n): break
        if mode == 'decor' and os.path.exists(f'{REP}/{p}/decor/0040.png'): continue
        q = subprocess.Popen(['nice', '-n', '5', '../v/bin/python', s + '.py', f'{REP}/{p}/{mode}', p, mode, li], cwd=d, env={**env, 'SPP': lumiere(p), 'BITS': '16' if mode == 'decor' else '8', **large(p, mode)}, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True); PROC.add(q); o = q.communicate()[0]; PROC.discard(q); open(f'{REP}/{p}/{mode}.log', 'a').write('\n'.join(x for x in o.split('\n') if 'IMAGE' in x or 'Error' in x or 'line' in x) + '\n')
    k = len(glob.glob(f'{REP}/{p}/animal/*.png')); dt = time.time() - t; print(f'{time.strftime("%H:%M")} {m[5:-2]:<11} {p:<11} {"FINI" if fini(p, n) else "INCOMPLET"} {k}/{n + 1}  {dt / 60:.1f} min  {dt / max(1, k - a0):.1f} s/image', flush=True); envoie(p, n)
def fin(*_): [q.terminate() for q in list(PROC)]; os._exit(0)
signal.signal(signal.SIGTERM, fin)
for x in NS: verifie(x[3])
FILE = [x for x in NS if not fini(x[3], x[4])]; R = sum(x[4] + 1 - len(glob.glob(f'{REP}/{x[3]}/animal/*.png')) for x in FILE); print(f'{time.strftime("%H:%M")} reste {len(FILE)} plans, {R} images sur {sum(x[4] + 1 for x in NS)}', flush=True)
if 'BRANCHE' in env: [envoie(x[3], x[4]) for x in NS if fini(x[3], x[4]) and not os.path.exists(f'{REP}/{x[3]}/envoye')]
def voie():
    while True:
        with v:
            if not FILE: return
            x = FILE.pop(0)
        un(*x)
T = [threading.Thread(target=voie) for _ in range(VOIES)]; [t.start() for t in T]; [t.join() for t in T]; print('TOUT FINI' if all(fini(x[3], x[4]) for x in NS) else 'INCOMPLET', flush=True)
