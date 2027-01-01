# controle_repetition.py plan_x_n.py … : refuse un film où une image est montrée deux fois, où un plan boucle, ou où un même point de vue revient plus de 2 fois
import sys, os, importlib.util, collections
os.environ.setdefault('SUPER_BETES', '/home/user/malik-/super_betes'); mauvais = 0
for f in sys.argv[1:]:
    sys.path.insert(0, os.path.dirname(os.path.abspath(f))); s = importlib.util.spec_from_file_location('m', f); M = importlib.util.module_from_spec(s); s.loader.exec_module(M)
    vu, fois, rep, tot, ou = collections.defaultdict(set), collections.Counter(), 0, 0, []; BO = getattr(M, 'BOUCLE', {})
    for a, b, p, d, m, v, *K in M.S:
        for q in (p if isinstance(p, tuple) else (p,)):
            n = round((b - a) * 24); R = [d + i * v for i in range(n)]
            if isinstance(m, tuple): L = max(1, m[1] - m[0]); R = [m[0] + L - abs((r - m[0]) % (2 * L) - L) for r in R]   # aller-retour
            elif q in BO: R = [r % (BO[q] + 1) for r in R]
            if v == 0 and len(K) > 1 and K[0] != K[1]: R = [d] if d not in vu[q] else R   # vue fixe montrée une seule fois, avec un mouvement de caméra (image satellite, fuite bouchée)
            R = [int(r) for r in R]; fois[q] += 1; deja = 0; ici = collections.Counter(R)
            deja = sum(1 for r in R if r in vu[q]) + sum(max(0, c - max(1, round(1 / v) if v else 1) - 1) for c in ici.values()); vu[q] |= set(R); rep += deja; tot += n
            if deja: ou.append(f'{a:.1f}s {q} ({deja} images)')
    trop = [f'{p} x{c}' for p, c in fois.items() if c > 2]; ko = rep > 0 or trop; mauvais += bool(ko)
    print(f'{os.path.basename(f)} : {"REFUSÉ" if ko else "OK"} | {100 * rep / tot:.0f} % du film déjà vu | {len(M.S)} prises, {len(fois)} plans | vues trop fréquentes : {trop[:8]}'); [print('   ', x) for x in (ou if '-v' in os.environ.get('DETAIL', '') else [])]
sys.exit(bool(mauvais))
