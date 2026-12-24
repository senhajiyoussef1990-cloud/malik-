# publie_3d.py : sous-titres et chapitres de l'épisode 2 en 3D (temps cumulés des séquences) + son complet ep/son.wav
import importlib, json, re, sys, numpy as np, wave
SB = '/home/user/malik-/super_betes/'; M_ = json.load(open(SB + 'ep02_les_arnaqueurs/voix/repliques.json')); sr = 48000
O = [('ouverture', 'o'), ('gilbert', 'g'), ('dede', 'd'), ('vanessa', 'v'), ('jessica', 'j'), ('jeanmichel', 'm'), ('mireille', 'p'), ('fin', 'f')]; t0 = 0; W = []; X = []; CH = []
for a, l in O:
    M = importlib.import_module(f'plan_{a}_n'); n = round(M.S[-1][1] * 24); d = n / 24; CH.append(t0)
    for k, t in M.V: W += [(t0 + t + x, t0 + t + y, m) for x, y, m in M_[k]['mots'] if not (k == 's0_00' and 2.8 < x < 4.4)]
    w = wave.open(f'son_{l}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2); N = round((t0 + d) * sr) - round(t0 * sr); x = np.vstack([x, np.zeros((max(0, N - len(x)), 2), np.int16)])[:N]; X.append(x); t0 += d
print('durée', t0); w = wave.open('ep/son.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.vstack(X).tobytes()); w.close()
W = [w for w in sorted(W) if not w[2].startswith(('(', '['))]; B = []; c = []
for w in W:
    if c and (len(' '.join(x[2] for x in c + [w])) > 74 or re.search(r'[.!?…]$', c[-1][2]) or w[0] - c[-1][1] > .9): B.append(c); c = []
    c.append(w)
B.append(c); f = lambda x: f'{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(x % 1 * 1000):03d}'
def t_(b): s = ' '.join(x[2] for x in b); return s if len(s) < 42 else (lambda i: s[:i] + '\n' + s[i + 1:])(min((m.start() for m in re.finditer(' ', s)), key=lambda i: abs(i - len(s) / 2)))
open(SB + 'ep02_les_arnaqueurs/sous_titres.srt', 'w').write('\n'.join(f'{i + 1}\n{f(b[0][0] - .05)} --> {f(min(b[-1][1] + .25, B[i + 1][0][0] - .06 if i + 1 < len(B) else 1e9))}\n{t_(b)}\n' for i, b in enumerate(B)))
print(' '.join(f'{int(c // 60)}:{int(c % 60):02d}' for c in CH)); mus = sorted({m[0] for a, l in O for m in importlib.import_module(f'plan_{a}_n').MUSIQUES} | {c[0] for l in __import__('action').C.values() for c in l}); print(mus)
