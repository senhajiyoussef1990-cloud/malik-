# recoit.py dossier branche… : récupère les plans terminés des machines auxiliaires
import sys, os, subprocess, tarfile, io
REP = sys.argv[1]; D = os.environ.get('DEPOT', '/home/user/malik-'); g = lambda *a: subprocess.run(['git', '-C', D, *a], capture_output=True)
for BR in sys.argv[2:]:
    if g('fetch', '-q', 'origin', BR).returncode: print(BR, ': pas encore de branche'); continue
    L = [x for x in g('ls-tree', '-r', '--name-only', 'FETCH_HEAD', 'rendus/').stdout.decode().split() if '.tar' in x]; P = sorted(set(x.split('/')[-1].split('.tar')[0] for x in L)); n = 0
    P = [p for p in P if p in 's_goeil s_glarge s_gdessus s_degel_g s_gface s_gele_g s_saute s_ciel s_froid s_profil s_fin s_givre s_marche s_saut'.split()]   # jamais mes propres plans : l'aide part d'anciennes archives
    for p in P:
        if os.path.exists(f'{REP}/{p}/recu'): continue
        b = b''.join(g('show', f'FETCH_HEAD:{x}').stdout for x in sorted(L) if x.split('/')[-1].split('.tar')[0] == p); tarfile.open(fileobj=io.BytesIO(b)).extractall(REP, filter='data'); open(f'{REP}/{p}/recu', 'w').write(BR); n += 1
    print(BR, len(P), 'plans, nouveaux', n, ':', ' '.join(P))
