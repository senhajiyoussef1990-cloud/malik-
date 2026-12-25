# Bande-son documentaire de Fabrice : voix de l'épisode, sous-bois, souffle du vent, un insecte qui passe, musique. Aucun bruit de pas.  python son_fabrice.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_fabrice_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(5)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if n > 0: b[i:i + n] += x[:n] * v
def boucle(x, a, b, v, fo=.5): n = int((b - a) * sr); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, v)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
boucle(charge(SO + 'foret_jour.wav'), 0, FIN, 1.15); boucle(charge(SO + 'grillons.wav', 'highpass=f=2500'), 0, FIN, .10); boucle(charge(SO + 'vent.wav'), 0, FIN, .10)
def souffle(d, env): k = int(d * sr); u = np.linspace(0, 1, k); x = np.stack([filtre(g.normal(size=k), 180, 900) + .5 * filtre(g.normal(size=k), 900, 3200) for _ in range(2)], 1); return x * np.interp(u, np.linspace(0, 1, len(env)), env)[:, None]
def insecte(d, f0, c0, c1): k = int(d * sr); u = np.linspace(0, 1, k); f = f0 * (1.04 - .08 * u) * (1 + .02 * np.sin(2 * np.pi * 5 * u * d)); p = np.cumsum(f) / sr; x = filtre(2 * (p % 1) - 1, 150, 2200) * np.sin(np.pi * u) ** 2; c = c0 + (c1 - c0) * u; return np.c_[x * (1 - c) / 1.4, x * (1 + c) / 1.4]
met(souffle(5.2, (0, .25, .5, .45, .8, .7, 1, .9, 0)), 48.3, .10)   # le vent secoue la tige de plus en plus
met(souffle(3.6, (0, .6, .4, .7, 0)), 82.0, .045); met(souffle(3.2, (0, .7, 0)), 45.3, .04)
met(insecte(3.0, 205, -.8, .7), .4, .035); met(insecte(3.4, 188, .8, -.6), 40.0, .030); met(insecte(3.0, 214, -.7, .8), 97.6, .028)
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); y *= 10 ** (-23 / 20) / np.sqrt((y ** 2).mean()) * v / .08; k = int(1.2 * sr); y[:k // 4] *= np.linspace(0, 1, k // 4)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, 1., mus)
import action; ACT = action.melange(ACTION, mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; k = int(1.2 * sr); f_ = np.ones(N); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
for a, b in ((12, 40), (49, 53), (60, 69), (79, 105)): m = env[int(a * sr):int(b * sr), 0] > .8; print(a, b, 'voix %.1f | ambiance %.1f | musiques %.1f dB' % tuple(r(z[int(a * sr):int(b * sr)][m]) for z in (voix, fond * (1 - .3 * env), ACT)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True); os.remove(f'mix_{os.getpid()}.wav')
