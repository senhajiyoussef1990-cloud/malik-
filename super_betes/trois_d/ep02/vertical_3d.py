#!/usr/bin/env python3
"""Versions verticales 9:16 des six animaux de l'épisode 2 en 3D (Shorts, Reels, Facebook).
  python vertical_3d.py gilbert [dede …]      (à lancer dans le dossier de travail b3d/ep2, après film.sh)
Accroche (voix des solos, sur des images 3D qui montrent ce que dit la phrase) + séquence complète + carte de fin."""
import json, os, re, subprocess, sys, importlib, numpy as np
SB = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; ANIM = SB + 'anim/'; NOM = 'ep02_les_arnaqueurs'; SOLO = SB + NOM + '/solos/'; sys.path[:0] = ['.', SB + 'outils']
from solos_saison1 import SOLOS
import action
MOTS = json.load(open(SB + NOM + '/voix/repliques.json')); ET = json.load(open(SOLO + 'solos.json')); Y = 600; FPS = 24; sr = 48000
# accroche : (instant dans la séquence, durée) ; la dernière image va jusqu'au bout. FINV : images derrière la carte de fin. COUPE : fin avancée (Shorts < 3 min)
A = dict(
 gilbert=('s6', 'g', 'Ep02_n6_Gilbert_3D', [(59.7, 2.0), (88.8, 2.2), (113.6, 3.4), (127.3, 9)], 137.5, None),
 dede=('s5', 'd', 'Ep02_n5_Dede_3D', [(87.4 - 2.1, 2.1), (90.4, 2.2), (92.9, 1.6), (51.6, 1.9), (59.95, 2.1), (134.6, 9)], 139.0, None),
 vanessa=('s4', 'v', 'Ep02_n4_Vanessa_3D', [(61.6, 2.4), (42.7, 3.0), (68.3, 3.2), (79.3, .5), (116.3, 2.7), (104.0, 9)], 119.0, None),
 jessica=('s3', 'j', 'Ep02_n3_Jessica_3D', [(5.5, 3.4), (50.7, 1.9), (58.5, 1.5), (82.1, 1.8), (95.3, 9)], 104.7, None),
 jeanmichel=('s2', 'm', 'Ep02_n2_Jean-Michel_3D', [(116.1, 2.85), (119.1, 3.0), (126.7, 3.6), (168.85, 2.5), (19.5, 9)], 171.5, 138.8),
 mireille=('s1', 'p', 'Ep02_n1_Mireille_3D', [(74.7, 2.2), (96.3, 2.2), (94.0, 2.1), (22.0, 3.4), (46.95, 9)], 148.7, None))
FLOU = 'scale=-2:480,crop=270:480,boxblur=12:2,scale=1080:1920,eq=brightness=-0.14:saturation=1.1'
def run(*a): subprocess.run(list(a), check=True)
def son(f, d=None): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
def rms(x): return np.sqrt((x ** 2).mean()) + 1e-9
COUPE_VOIX = dict(gilbert_fait_le_mort_accroche=1.6)   # « Allongé sur le dos » : à l'image il est couché sur le côté
def parle(cle, d, mus, t0):   # voix neuve + musique très basse, au même niveau que la séquence
    v = son(SOLO + cle + '.mp3')[int(COUPE_VOIX.get(cle, 0) * sr):].copy(); v[:480] *= np.linspace(0, 1, 480)[:, None]; o = np.zeros((int(d * sr), 2), np.float32); i = int(.4 * sr); n = min(len(v), len(o) - i); o[i:i + n] = v[:n] * (10 ** (-20.5 / 20) / rms(v)); m = son(SB + f'musique_libre/{mus}.mp3')[int(t0 * sr):int(t0 * sr) + len(o)]; m = m * (10 ** (-33 / 20) / rms(m)); k = int(.4 * sr); m[:k] *= np.linspace(0, 1, k)[:, None]; m[-k:] *= np.linspace(1, 0, k)[:, None]; o[:len(m)] += m; return np.clip(o, -.98, .98)
def temps(t): t = max(0, t); return f'{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}'
def sous_titres(mots, f, fin):
    src = open(SB + 'outils/vertical.py', encoding='utf-8').read(); src = src[src.index('def ass_temps'):src.index('FLOU = ')]; e = dict(re=re, open=open); exec(src, e); e['sous_titres'](mots, f, fin)
def un(a):
    sid, l, film, plans, tf, coupe = A[a]; M = importlib.import_module(f'plan_{a}_n'); c = SOLOS[NOM][sid]; i = c['id']; n = 7 - int(sid[1:]); W = f'vert/{i}'; os.makedirs('vert', exist_ok=True); os.makedirs('vert/sortie', exist_ok=True); F = f'films/{film}.mp4'
    q = lambda x: round(x * FPS) / FPS; cv = COUPE_VOIX.get(i + '_accroche', 0); da = q(ET[i + '_accroche']['duree'] - cv + .75); df = q(ET[i + '_fin']['duree'] + 1.0); deb = q(max(0, M.V[0][1] - .5)); fin = q(coupe or M.FIN - .05); db = fin - deb; T = da + db + df; print(a, f'{da:.1f} + {db:.1f} + {df:.1f} = {T:.1f} s', flush=True); assert T < 179.5
    # sous-titres
    mots = [(x + .4 - cv, y + .4 - cv, m) for x, y, m in ET[i + '_accroche']['mots'] if x >= cv]
    for k, t in M.V: mots += [(t + x - deb + da, t + y - deb + da, m) for x, y, m in MOTS[k]['mots'] if t + y < fin]
    mots += [(x + .4 + da + db, y + .4 + da + db, m) for x, y, m in ET[i + '_fin']['mots']]; sous_titres(sorted(mots), W + '.ass', T)
    L = open(W + '.ass', encoding='utf-8').read().split('\n'); lim = temps(da + db); open(W + '.ass', 'w', encoding='utf-8').write('\n'.join(x.replace(',Sous,,0,0,0,,', ',Sous,,0,0,1335,,') if x.startswith('Dialogue') and x.split(',')[1] >= lim else x for x in L))   # carte de fin : sous le bouton
    # son
    s = son(F)[int(deb * sr):int(fin * sr)].copy(); k = int(.12 * sr); s[:k] *= np.linspace(0, 1, k)[:, None]
    if coupe: k = int(.9 * sr); s[-k:] *= np.linspace(1, 0, k)[:, None]
    s = np.vstack([s, np.zeros((max(0, int(db * sr) - len(s)), 2), np.float32)])[:int(db * sr)]; x = np.vstack([parle(i + '_accroche', da, M.MUSIQUES[0][0], 0), s, parle(i + '_fin', df, M.MUSIQUES[-1][0], 20)]); x.astype(np.float32).tofile(W + '.f32')
    # habillage : bandeau du haut, carte de fin, couverture
    run('ffmpeg', '-v', 'error', '-y', '-ss', str(plans[0][0] + .8), '-i', F, '-frames:v', '1', '-q:v', '2', W + '_image.jpg'); sp = json.load(open(f'{ANIM}travail/solos/{NOM}/{i}_spec.json'))
    for z in sp: z.update(y_video=Y, titre_ep='LES ARNAQUEURS', image=os.path.abspath(W + '_image.jpg'))
    json.dump(sp, open(W + '_spec.json', 'w'), ensure_ascii=False); run('node', ANIM + 'habillage_vertical.js', W + '_spec.json', 'vert')
    # image
    E = []; reste = da
    for t, d in plans: d = q(min(d, reste)); reste -= d; E += [(t, d)] if d > 0 else []
    ent = []; fc = ''
    for j, (t, d) in enumerate(E): ent += ['-ss', f'{t:.3f}', '-t', f'{d:.3f}', '-i', F]; fc += f'[{j}:v]setpts=PTS-STARTPTS,fps=24[p{j}];'
    j = len(E); ent += ['-ss', f'{deb:.3f}', '-t', f'{db:.3f}', '-i', F, '-ss', f'{tf:.3f}', '-t', '3.4', '-i', F, '-loop', '1', '-framerate', '24', '-t', f'{T:.3f}', '-i', f'vert/haut_{i}.png', '-loop', '1', '-framerate', '24', '-t', f'{df:.3f}', '-i', f'vert/finv_{i}.png', '-f', 'f32le', '-ar', str(sr), '-ac', '2', '-i', W + '.f32']
    fc += ''.join(f'[p{z}]' for z in range(j)) + f'[{j}:v]concat=n={j + 1}:v=1:a=0,split[x][y];[x]{FLOU}[bf];[y]scale=1080:608:flags=lanczos[ff];[bf][ff]overlay=0:{Y},setsar=1[v1];' + (f'[v1]fade=out:st={da + db - .5:.3f}:d=0.5[v1b];' if coupe else '[v1]null[v1b];')
    fc += f'[{j + 1}:v]{FLOU},tpad=stop_mode=clone:stop_duration={df:.3f},trim=duration={df:.3f},setsar=1,fps=24[g];[{j + 3}:v]format=rgba,fade=in:st=0:d=0.4:alpha=1[h2];[g][h2]overlay=0:0,fade=out:st={df - .5:.3f}:d=0.5[v3];[{j + 2}:v]format=rgba[h];[v1b][h]overlay=0:0:shortest=1[v2];[v2][v3]concat=n=2:v=1:a=0,ass={W}.ass:fontsdir={ANIM}fonts/statique[v]'
    out = f'vert/sortie/{n}_{i}.mp4'; run('ffmpeg', '-v', 'error', '-y', *ent, '-filter_complex', fc, '-map', '[v]', '-map', f'{j + 4}:a', '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '24', '-c:a', 'aac', '-b:a', '192k', '-t', f'{T:.3f}', '-movflags', '+faststart', out); os.replace(f'vert/miniature_v_{i}.jpg', f'vert/sortie/couverture_{i}.jpg'); print('FAIT', out, f'{T:.1f} s', flush=True)
if __name__ == '__main__':
    for a in sys.argv[1:]: un(a)
