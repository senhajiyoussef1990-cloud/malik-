# textes.py : textes de publication des six versions verticales de l'épisode 3 (durée et musiques lues dans les films)
import glob, importlib, os, re, subprocess, sys; sys.path.insert(0, '.')
R = '/home/user/malik-/super_betes/'; V = R + 'anim/sortie/verticales/ep03_les_costauds/'; D = R + 'trois_d/ep03/textes_verticales/'; os.makedirs(D, exist_ok=True); tout = []
for a, i in dict(ginette='ginette_100_fois', fabrice='fabrice_cou_acier', bruno='bruno_machoire', roger='roger_six_autobus', mimi='mimi_bat_roger', rocky='rocky_poing_80kmh').items():
    if not glob.glob(f'vert/sortie/*{i}.mp4'): print('en attente :', a); continue
    m = glob.glob(f'vert/sortie/*{i}.mp4')[0]; d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', m], capture_output=True, text=True).stdout)
    M = importlib.import_module(f'plan_{a}_n'); mus = sorted({x[0] for x in M.MUSIQUES} | {x[0] for x in getattr(M, 'ACTION', [])}); s = open(V + f'texte_{i}.md').read()
    s = re.sub(r'vertical \(\d:\d\d\)', f'vertical ({int(d // 60)}:{int(d % 60):02d})', s); s = re.sub(r'(Animation originale|Images 3D originales)\. Musique : .*? de Kevin', lambda _: 'Images 3D originales. Musique : ' + ', '.join(f'« {x} »' for x in mus) + ' de Kevin', s)
    open(D + f'texte_{i}.md', 'w').write(s); tout.append(s.strip()); assert d < 180 and 'Images 3D' in s; print(a, round(d, 1), mus)
open('Ep03_textes_verticales.md', 'w').write('\n\n---\n'.join(tout) + '\n')
