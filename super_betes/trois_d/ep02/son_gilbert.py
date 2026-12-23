# Bande-son documentaire de Gilbert : voix de l'épisode, forêt, pas dans les feuilles, souffle, mouches, musique très basse. python son_gilbert.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_gilbert_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(5)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)], np.float32)
def boucle(x, a, b, v, fo=.5): n = int((b - a) * sr); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, v)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
NU_ = {'n_route', 'n_nez', 'n_routeg'}
boucle(charge(SO + 'foret_route.wav'), 0, 10.1, .55); boucle(charge(SO + 'grillons.wav'), 0, 10.1, .26); boucle(charge(SO + 'foret_jour.wav'), 9.7, FIN, .50); boucle(charge(SO + 'vent.wav'), 9.7, FIN, .10); boucle(charge(SO + 'grillons.wav'), 107.2, 110.2, .30, .7)
def feuilles(d=.20, dur=24, f=(900, 7500)): k = int(d * sr); x = g.normal(size=k) * (1 + 5 * (g.random(k) > .996)); return filtre(x, *f) * np.exp(-np.arange(k) / sr * dur) * np.minimum(1, np.arange(k) / (.004 * sr))
def souffle(d, f=(500, 3200), forme=.6): k = int(d * sr); return filtre(g.normal(size=k), *f) * np.sin(np.linspace(0, np.pi, k)) ** forme
for a, b, p, d, m, v, *_ in S:
    p = p if isinstance(p, str) else p[0]; q = d / 24
    if p in ('n_marche', 'n_vient', 'n_loin', 'n_queue', 'n_recule'):   # quatre pattes dans les feuilles
        c = .80 / abs(v); vol = dict(n_marche=.20, n_vient=.17, n_loin=.13, n_queue=.20, n_recule=.16)[p]; t = a + .06
        while t < b - .05: met(feuilles(.16, 30), t, vol * (.6 + .7 * g.random()), pan=.3 * g.normal()); t += c / 4 * (1 + .12 * g.normal())
    if p in ('n_approche', 'n_part'):   # pas feutrés du renard
        t = a + .1
        while t < b - .05: met(feuilles(.20, 24, (400, 4200)), t, .20 * (.6 + .6 * g.random()), pan=.3); t += .25 * (1 + .08 * g.normal())
    if p == 'n_fouille':
        for t in np.arange(a + .1, b - .2, .21): met(feuilles(.24, 16), t + .05 * g.normal(), .17 * (.4 + g.random()))
    if p in ('n_gueule', 'n_face', 'n_recule'):   # souffle rauque
        t = a + (.45 if p == 'n_gueule' and d == 0 else .6 if p == 'n_face' else .0)
        while t < min(b - .3, a + (.9 if p == 'n_recule' else 99)): met(souffle(.62, (700, 4200), .5) * (1 + .35 * np.sin(np.arange(int(.62 * sr)) / sr * 2 * np.pi * 31)), t, .20); t += 1.15
    if p in ('n_portrait', 'n_profil', 'n_degout'):   # reniflements
        for t in np.arange(a + .5, min(b - .2, a + 1.8), .24): met(souffle(.10, (1800, 7000), 1.), t, .055)
    if p == 'n_renifle':
        for t in np.arange(a + 1.35, a + 2.9, .24): met(souffle(.13, (1100, 5200), 1.), t, .13, pan=.2)
    if p == 'n_mouches':   # bourdonnement qui passe d'une oreille à l'autre
        n = int((b - a) * sr); tt = np.arange(n) / sr
        for k in range(3): f = 205 + 23 * k + 14 * np.sin(tt * (3.1 + k) + k) + 5 * np.sin(tt * 17 + k); ph = np.cumsum(f) / sr; x = (2 * (ph % 1) - 1); x = filtre(x, 180, 3000) * np.clip(.35 + .65 * np.sin(tt * (1.9 + .4 * k) + 2 * k), 0, 1) * np.minimum(1, np.minimum(tt, tt[::-1]) / .3); pa = .8 * np.sin(tt * (1.3 + .3 * k) + k); met(np.c_[x * np.sqrt((1 - pa) / 2), x * np.sqrt((1 + pa) / 2)].astype(np.float32), a, .075)
    if p == 'n_nez':
        for t in (1.55, 1.95, 2.3, 2.62, 2.95): met(feuilles(.16, 20, (700, 5200)), a + t, .10)
    if p == 'n_chute':   # les pattes cèdent, puis le corps bascule dans les feuilles
        met(feuilles(.35, 10), a + 1.0, .16); k = int(.35 * sr); tt = np.arange(k) / sr; met(np.sin(2 * np.pi * (70 * tt - 40 * tt * tt)) * np.exp(-tt * 16), a + 1.72, .34); met(feuilles(.7, 6), a + 1.68, .30)
    if p == 'n_reveil':
        for t in (1.95, 2.3, 3.55, 3.75, 3.95, 4.15, 4.4, 4.7): met(feuilles(.28, 14), a + t, .17 * (.6 + .6 * g.random()))
    if p == 'n_degout': x = souffle(.20, (900, 6000), .4); met(x, a + 2.05, .22); met(x, a + 2.45, .16)
co = charge(SO + 'coeur.wav', 'lowpass=f=160')[:int(.8 * sr)]
for t, v in ((62.35, .55), (63.0, .5), (63.85, .42), (64.95, .32)): met(co, t, v)
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, v, mus)
x = voix + fond * (1 - .30 * env) + mus * (1 - .45 * env); f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9); print('voix %.1f | ambiance %.1f | musique %.1f dB' % tuple(r(z[int(30 * sr):int(50 * sr)]) for z in (voix, fond, mus)))
w = wave.open('mix_g.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'mix_g.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True)
