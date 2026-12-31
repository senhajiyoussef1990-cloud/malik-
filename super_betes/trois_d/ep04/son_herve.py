# Bande-son documentaire d'Hervé : voix de l'épisode, fond marin calme, léger brassage de l'eau, courant (aucun bruit de creusement). python son_herve.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_herve_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(5)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)], np.float32)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
def norme(x, db): return x * 10 ** (db / 20) / (np.sqrt((x ** 2).mean()) + 1e-9)
def boucle(x, a, b, fo=.8): n = int((b - a) * sr); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, 1)
boucle(norme(charge(SO + 'ocean.wav', 'lowpass=f=420'), -39), 0, FIN); boucle(norme(charge(SO + 'bulles.wav', 'lowpass=f=900'), -50), 0, FIN)
def souffle(d, v): n = int(d * sr); x = filtre(g.normal(size=(n, 2)), 160, 1100); u = np.linspace(0, 1, n)[:, None]; return norme(x * np.sin(np.pi * u) ** .8 * (1 + .4 * np.sin(7 * u + 1)), v).astype(np.float32)
def eau(d, v): n = int(d * sr); u = np.arange(n)[:, None] / sr; return norme(filtre(g.normal(size=(n, 2)), 60, 380) * (.55 + .45 * np.sin(2 * np.pi * .55 * u + 1) ** 2) * np.minimum(1, np.minimum(u, d - u) / .4), v).astype(np.float32)   # eau doucement brassée
for a, b, p, d, m, v, *_ in S:
    if p in ('h_sillon', 'h_neuf', 'h_ventre'): met(eau(b - a + .5, -38), max(0, a - .2), 1)
    if p == 'h_courant': met(eau(b - a + .8, -31), a - .3, 1)
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES:   # chaque musique est ramenée au même niveau, nettement sous la voix
    y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); y *= v / .09 * 10 ** (-28 / 20) / np.sqrt((y ** 2).mean()); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, 1., mus)
import action; ACT = action.melange(ACTION, mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
for a, b in ((0, 3.5), (4, 12), (13, 32), (34, 58), (60, 74), (76, 87), (89, 107), (109, 126)): print(a, b, 'voix %.1f | ambiance %.1f | musique+action %.1f dB' % tuple(r(z[int(a * sr):int(b * sr)]) for z in (voix, fond, ACT)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True); os.remove(f'mix_{os.getpid()}.wav')
