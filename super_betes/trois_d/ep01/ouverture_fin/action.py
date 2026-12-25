# Musiques d'action (Kevin MacLeod, CC BY 4.0) : (titre, seconde de départ dans le morceau, début, fin, niveau dB, arrêt net)
import numpy as np, os
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/musique_libre/'; sr = 48000
C = dict(
 g=[('Movement Proposition', 4, 35.9, 52.4, -20, 1), ('Stormfront', 32, 92.2, 103.4, -21, 0)],
 d=[('Chase', 24, 45.9, 60.0, -20, 0), ('Chase', 60, 96.8, 109.0, -21, 0)],
 v=[('Stormfront', 32, 61.5, 71.7, -21, 0), ('Volatile Reaction', 24, 71.5, 83.2, -20, 0), ('Hitman', 52, 94.4, 104.0, -20, 0)],
 j=[('Stormfront', 32, 73.8, 79.1, -21, 0), ('Movement Proposition', 4, 78.95, 88.4, -20, 0)],
 m=[('Chase', 24, 45.2, 57.4, -20, 0), ('Volatile Reaction', 24, 96.0, 107.3, -20, 0)],
 p=[('Stormfront', 32, 62.4, 69.6, -21, 0), ('Movement Proposition', 4, 69.3, 82.5, -20, 0), ('Hitman', 52, 100.0, 109.4, -20, 0)],
 o=[('Hitman', 12, 26.2, 41.9, -21, 0)],
 f=[('Clash Defiant', 0, 43.3, 52.2, -21, 0)])
def melange(l, mus, env, charge):   # l : lettre de l'épisode 2, ou liste ACTION du plan   # la musique d'ambiance s'efface pendant l'action ; l'action passe sous la voix et remonte entre les phrases
    N = len(mus); act = np.zeros_like(mus); garde = np.ones(N, np.float32); t = np.arange(N) / sr
    for nom, t0, a, b, db, net in (l if isinstance(l, list) else C[l]):
        y = charge(B_ + nom + '.mp3')[int(t0 * sr):int((t0 + b - a) * sr)].copy(); y *= 10 ** ((db - 1.5) / 20) / np.sqrt((y ** 2).mean()); fi, fo = int(.35 * sr), int((.06 if net else 1.0) * sr); y[:fi] *= np.linspace(0, 1, fi)[:, None]; y[-fo:] *= np.linspace(1, 0, fo)[:, None]
        i = int(a * sr); n = min(len(y), N - i); act[i:i + n] += y[:n]; garde = np.minimum(garde, np.clip(np.maximum(a - t, t - b) / .8 + .0, 0, 1)); print('action', nom, a, b)
    return mus * garde[:, None] * (1 - .45 * env) + act * (1 - .62 * env)
