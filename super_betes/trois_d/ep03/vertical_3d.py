#!/usr/bin/env python3
"""Versions verticales 9:16 des six animaux de l'épisode 3 en 3D (Shorts, Reels, Facebook).
  python vertical_3d.py ginette [bruno …]      (à lancer dans le dossier de travail b3d/ep3b, après film.sh)
Accroche (voix des solos, sur des images 3D qui montrent ce que dit la phrase) + séquence complète + carte de fin."""
import json, os, re, subprocess, sys, importlib, numpy as np
SB = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; ANIM = SB + 'anim/'; NOM = 'ep03_les_costauds'; SOLO = SB + NOM + '/solos/'; sys.path[:0] = ['.', SB + 'outils']
from solos_saison1 import SOLOS
MOTS = json.load(open(SB + NOM + '/voix/repliques.json')); ET = json.load(open(SOLO + 'solos.json')); Y = 600; FPS = 24; sr = 48000
# accroche : (instant dans la séquence, durée) ; la dernière image va jusqu'au bout. FINV : images derrière la carte de fin. COUPE : fin avancée (Shorts < 3 min)
A = dict(   # dernière valeur : instant de l'image de couverture (l'animal doit y être bien visible)
 ginette=('s6', '', 'Ep03_n6_Ginette_3D', [(83.55, 3.75), (103.95, 2.8), (30.05, 9)], 126.6, None, 84.2),
 fabrice=('s5', '', 'Ep03_n5_Fabrice_3D', [(48.85, 4.1), (78.4, 3.6), (22.95, 9)], 101.15, None, 24.0),
 bruno=('s4', '', 'Ep03_n4_Bruno_3D', [(28.95, 3.55), (69.45, 3.1), (88.45, 4.0), (20.15, 9)], 106.4, None, 31.5),
 roger=('s3', '', 'Ep03_n3_Roger_3D', [(66.15, 3.95), (98.25, 3.1), (89.35, 2.6), (10.95, 9)], 112.45, None, 13.0),
 mimi=('s2', '', 'Ep03_n2_Mimi_3D', [(3.65, 3.7), (47.45, 2.7), (62.05, 3.1), (15.15, 9)], 128.85, None, 62.8),
 rocky=('s1', '', 'Ep03_n1_Rocky_3D', [(51.15, 4.45), (77.05, 3.7), (83.05, 2.9), (13.85, 9)], 129.25, None, 51.9))
FLOU = 'scale=-2:480,crop=270:480,boxblur=12:2,scale=1080:1920,eq=brightness=-0.14:saturation=1.1'
def run(*a): subprocess.run(list(a), check=True)
def son(f, d=None): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
def rms(x): return np.sqrt((x ** 2).mean()) + 1e-9
COUPE_VOIX = {}
for k_, e_ in ET.items():   # « Voici X, numéro N des … » n'est plus dit dans l'accroche : la séquence annonce déjà le numéro et le prénom (demande de l'utilisateur)
    j_ = [j for j, m in enumerate(e_['mots']) if m[2].lower().startswith('voici')] if k_.endswith('_accroche') else []
    if j_: e_['duree'] = min(e_['mots'][j_[-1]][0] - .05, e_['mots'][j_[-1] - 1][1] + .45) - .35; e_['mots'] = e_['mots'][:j_[-1]]
def parle(cle, d, mus, t0):   # voix neuve + musique très basse, au même niveau que la séquence
    v = son(SOLO + cle + '.mp3')[int(COUPE_VOIX.get(cle, 0) * sr):].copy(); v[:480] *= np.linspace(0, 1, 480)[:, None]; o = np.zeros((int(d * sr), 2), np.float32); i = int(.4 * sr); n = min(len(v), len(o) - i); o[i:i + n] = v[:n] * (10 ** (-20.5 / 20) / rms(v)); m = son(SB + f'musique_libre/{mus}.mp3')[int(t0 * sr):int(t0 * sr) + len(o)]; m = m * (10 ** (-33 / 20) / rms(m)); k = int(.4 * sr); m[:k] *= np.linspace(0, 1, k)[:, None]; m[-k:] *= np.linspace(1, 0, k)[:, None]; o[:len(m)] += m; return np.clip(o, -.98, .98)
def temps(t): t = max(0, t); return f'{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}'
def sous_titres(mots, f, fin):
    src = open(SB + 'outils/vertical.py', encoding='utf-8').read(); src = src[src.index('def ass_temps'):src.index('FLOU = ')]; e = dict(re=re, open=open); exec(src, e); e['sous_titres'](mots, f, fin)
def un(a):
    sid, l, film, plans, tf, coupe, ti = A[a]; M = importlib.import_module(f'plan_{a}_n'); c = SOLOS[NOM][sid]; i = c['id']; n = 7 - int(sid[1:]); W = f'vert/{i}'; os.makedirs('vert', exist_ok=True); os.makedirs('vert/sortie', exist_ok=True); F = f'films/{film}.mp4'
    q = lambda x: round(x * FPS) / FPS; cv = COUPE_VOIX.get(i + '_accroche', 0); da = q(ET[i + '_accroche']['duree'] - cv + .75); df = q(ET[i + '_fin']['duree'] + 1.0); deb = q(max(0, M.V[0][1] - .5)); fin = q(coupe or M.FIN - .05); db = fin - deb; T = da + db + df; print(a, f'{da:.1f} + {db:.1f} + {df:.1f} = {T:.1f} s', flush=True); assert T < 179.5
    # sous-titres
    mots = [(x + .4 - cv, y + .4 - cv, m) for x, y, m in ET[i + '_accroche']['mots'] if x >= cv]
    for k, t in M.V: mots += [(t + x - deb + da, t + y - deb + da, m) for x, y, m in MOTS[k]['mots'] if t + y < fin]
    mots += [(x + .4 + da + db, y + .4 + da + db, m) for x, y, m in ET[i + '_fin']['mots']]; mots = [(x, y, m.replace('Kevin', 'Kévin')) for x, y, m in mots]; sous_titres(sorted(mots), W + '.ass', T)
    L = open(W + '.ass', encoding='utf-8').read().split('\n'); lim = temps(da + db); open(W + '.ass', 'w', encoding='utf-8').write('\n'.join(x.replace(',Sous,,0,0,0,,', ',Sous,,0,0,1335,,') if x.startswith('Dialogue') and x.split(',')[1] >= lim else x for x in L))   # carte de fin : sous le bouton
    # son
    s = son(F)[int(deb * sr):int(fin * sr)].copy(); k = int(.12 * sr); s[:k] *= np.linspace(0, 1, k)[:, None]
    if coupe: k = int(.9 * sr); s[-k:] *= np.linspace(1, 0, k)[:, None]
    s = np.vstack([s, np.zeros((max(0, int(db * sr) - len(s)), 2), np.float32)])[:int(db * sr)]; x = np.vstack([parle(i + '_accroche', da, M.MUSIQUES[0][0], 0), s, parle(i + '_fin', df, M.MUSIQUES[-1][0], 20)]); x.astype(np.float32).tofile(W + '.f32')
    # habillage : bandeau du haut, carte de fin, couverture
    run('ffmpeg', '-v', 'error', '-y', '-ss', str(ti), '-i', F, '-frames:v', '1', '-q:v', '2', W + '_image.jpg'); sp = json.load(open(f'{ANIM}travail/solos/{NOM}/{i}_spec.json'))
    for z in sp: z.update(y_video=Y, titre_ep='LES COSTAUDS', image=os.path.abspath(W + '_image.jpg'))
    json.dump(sp, open(W + '_spec.json', 'w'), ensure_ascii=False); run('node', ANIM + 'habillage_vertical.js', W + '_spec.json', 'vert')
    # image
    E = []; reste = da
    for t, d in plans: d = q(min(d, reste)); reste -= d; E += [(t, d)] if d > 0 else []
    ent = []; fc = ''
    for j, (t, d) in enumerate(E): ent += ['-ss', f'{t:.3f}', '-t', f'{d:.3f}', '-i', F]; fc += f'[{j}:v]setpts=PTS-STARTPTS,fps=24[p{j}];'
    j = len(E); ent += ['-ss', f'{deb:.3f}', '-t', f'{db:.3f}', '-i', F, '-ss', f'{tf:.3f}', '-t', '3.4', '-i', F, '-loop', '1', '-framerate', '24', '-t', f'{T:.3f}', '-i', f'vert/haut_{i}.png', '-loop', '1', '-framerate', '24', '-t', f'{df:.3f}', '-i', f'vert/finv_{i}.png', '-f', 'f32le', '-ar', str(sr), '-ac', '2', '-i', W + '.f32']
    fc += ''.join(f'[p{z}]' for z in range(j)) + f'[{j}:v]concat=n={j + 1}:v=1:a=0,split[x][y];[x]{FLOU}[bf];[y]scale=1080:608:flags=lanczos[ff];[bf][ff]overlay=0:{Y},setsar=1[v1];' + (f'[v1]fade=out:st={da + db - .5:.3f}:d=0.5[v1b];' if coupe else '[v1]null[v1b];')
    fc += f'[{j + 1}:v]{FLOU},tpad=stop_mode=clone:stop_duration={df:.3f},trim=duration={df:.3f},setsar=1,fps=24[g];[{j + 3}:v]format=rgba,fade=in:st=0:d=0.4:alpha=1[h2];[g][h2]overlay=0:0,fade=out:st={df - .5:.3f}:d=0.5[v3];[{j + 2}:v]format=rgba[h];[v1b][h]overlay=0:0:shortest=1[v2];[v2][v3]concat=n=2:v=1:a=0,ass={W}.ass:fontsdir={ANIM}fonts/statique[v]'
    out = f'vert/sortie/{n}_{i}.mp4'; run('ffmpeg', '-v', 'error', '-y', *ent, '-filter_complex', fc, '-map', '[v]', '-map', f'{j + 4}:a', '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '24', '-c:a', 'aac', '-b:a', '192k', '-t', f'{T:.3f}', '-movflags', '+faststart', out); os.remove(W + '.f32'); os.replace(f'vert/miniature_v_{i}.jpg', f'vert/sortie/couverture_{i}.jpg'); print('FAIT', out, f'{T:.1f} s', flush=True)
if __name__ == '__main__':
    for a in sys.argv[1:]: un(a)
