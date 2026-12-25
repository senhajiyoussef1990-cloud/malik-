# Bande-son documentaire de Roger : voix de l'épisode, prairie, galerie étouffée, vent, insectes ; aucun bruit de pas ni de creusement. python son_roger.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_roger_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(8)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3)); rms = lambda x: np.sqrt((x ** 2).mean()) + 1e-9
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)], np.float32)
def boucle(x, a, b, v, fo=.5, d0=0): n = int((b - a) * sr); x = np.roll(x, -int(d0 * sr), 0); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, v)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
SOUS = ('r_oeuf', 'r_larve', 'r_entre', 'r_duel'); M = []   # tronçons dessus / dessous
for a, b, p, *_ in S:
    s = p in SOUS
    if M and M[-1][2] == s: M[-1][1] = b
    else: M.append([a, b, s])
pr, te = charge(SO + 'prairie.wav', 'highpass=f=120'), charge(SO + 'terrier.wav', 'lowpass=f=900')
for a, b, s in M: a_, b_ = max(0, a - .25), min(FIN, b + .25); boucle(te if s else pr, a_, b_, (.020 if s else .016) / rms(te if s else pr), .5, a)
def souffle(d, f=(150, 900)): k = int(d * sr); u = np.linspace(0, 1, k); x = filtre(g.normal(size=k), *f) * np.sin(np.pi * u) ** 1.5; return x / rms(x) * .1
def mouche(d=2.4, f=190):   # une mouche passe : bourdon qui se rapproche puis s'éloigne
    k = int(d * sr); u = np.linspace(0, 1, k); h = f * (1.05 - .10 * u) * (1 + .012 * np.sin(2 * np.pi * 7 * u * d)); ph = 2 * np.pi * np.cumsum(h) / sr; x = sum(np.sin(j * ph) / j ** 1.1 for j in range(1, 9)) * np.exp(-((u - .5) / .20) ** 2); p = np.clip((u - .5) * 1.6, -.8, .8); return np.stack([x * (1 - p) / 2, x * (1 + p) / 2], 1).astype(np.float32)
for t in (1.0, 21.6, 86.6, 113.0): met(mouche(2.2 + .8 * g.random(), 175 + 40 * g.random()), t, .020)
for t in np.arange(5, FIN - 4, 9.5):
    if not any(a - 1 < t < b for a, b, s in M if s): met(souffle(3.2, (200, 1100)), t + 2 * g.random(), .045, pan=.5 * g.normal())
for a, b, p, d, *_ in S:
    if p == 'r_ejecte': met(souffle(.55, (120, 700)), a + .30, .30, pan=-.2); met(filtre(g.normal(size=int(.25 * sr)), 60, 180) * np.exp(-np.linspace(0, 7, int(.25 * sr))), a + .98, .35)   # il est poussé dehors, retombe mollement
    if p == 'r_duel': [met(filtre(g.normal(size=int(.05 * sr)), 900, 2600) * np.exp(-np.linspace(0, 8, int(.05 * sr))), a + q, .06, pan=.1) for q in np.arange(.35, b - a - .2, .95)]   # cornes qui se touchent
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); y *= v * .30 / rms(y); k = int(1.6 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, 1, mus)
import action; ACT = action.melange(ACTION, mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(rms(z))
for n_, a, b in (('posé', 5, 40), ('duel', 53, 62), ('charge', 68, 84), ('fin', 88, 116)): print(n_, 'voix %.1f | ambiance %.1f | musique %.1f dB' % tuple(r(z[int(a * sr):int(b * sr)]) for z in (voix, fond, ACT)))
for (k, t), (_, t2) in zip(V, V[1:] + [('', FIN)]): print(k, 'fin voix', round(t + len(charge(VX + k + '.mp3')) / sr, 2), '-> suivante', t2)
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True); os.remove(f'mix_{os.getpid()}.wav')
