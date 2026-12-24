# Bande-son documentaire de Sandrine : voix de l'épisode, sous-bois d'automne, gel, dégel, printemps, mâle qui chante. python son_sandrine.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_sandrine_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(6)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)], np.float32)
def boucle(x, a, b, v, fo=1.2): b = min(b, FIN); n = int((b - a) * sr); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, v)
rms = lambda x: np.sqrt((x ** 2).mean()) + 1e-9
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
# saisons : (son, début, fin, niveau)
SON = {n: charge(SO + n + '.wav', e) for n, e in (('foret_jour', 'anull'), ('vent', 'lowpass=f=1800'), ('hiver', 'highpass=f=90'), ('grillons', 'highpass=f=2500'), ('lac', 'anull'))}
for n, a, b, v in (('foret_jour', 0, 34, .013), ('vent', 0, 36, .009), ('hiver', 32, 73, .013), ('foret_jour', 71.5, 94.5, .017), ('hiver', 92.8, 97.2, .012), ('foret_jour', 95.8, 101, .017), ('hiver', 99.8, 105, .013), ('foret_jour', 103.8, FIN, .013), ('vent', 104, FIN, .007), ('lac', 82.8, 88, .010), ('lac', 98, 100.8, .010)): boucle(SON[n], a, b, v / rms(SON[n]))
def craque(d=.05, f=(1800, 9000)): k = int(d * sr); u = np.arange(k) / sr; x = filtre(g.normal(size=k) * (1 + 6 * (g.random(k) > .99)), *f) * np.exp(-u * 70); return x + .5 * np.sin(2 * np.pi * (2300 + 2600 * g.random()) * u) * np.exp(-u * 90)
def goutte(f): k = int(.09 * sr); u = np.linspace(0, 1, k); return np.sin(2 * np.pi * np.cumsum(f * (1 + .55 * u)) / sr) * np.sin(np.pi * u) ** .6 * np.exp(-4 * u)
def coeur():   # deux coups sourds
    k = int(.42 * sr); u = np.arange(k) / sr; p = lambda t0, f, a: a * np.sin(2 * np.pi * f * np.clip(u - t0, 0, 9)) * np.exp(-np.clip(u - t0, 0, 9) * 24) * (u > t0); return p(0, 62, 1.) + p(.15, 78, .55)
def oie(f0): d = .16 + .10 * g.random(); k = int(d * sr); u = np.linspace(0, 1, k); f = f0 * np.interp(u, [0, .25, 1], [.78, 1.12, .92]); p = 2 * np.pi * np.cumsum(f) / sr; x = sum(h * np.sin((i + 1) * p) for i, h in enumerate((1, .9, .7, .5, .3, .2))); return filtre(x, 350, 3200) * np.sin(np.pi * u) ** .5
def couac(): d = .13; k = int(d * sr); u = np.linspace(0, 1, k); f = np.interp(u, [0, .3, 1], [430, 560, 470]); p = np.cumsum(f) / sr; x = (2 * (p % 1) - 1) * (.55 + .45 * np.sin(2 * np.pi * 85 * u * d)); return filtre(x + .15 * g.normal(size=k), 500, 2600) * np.sin(np.pi * u) ** .6   # la grenouille des bois mâle « cancane »
def loin(x): y = np.concatenate([x, np.zeros(int(.6 * sr))]); z = y.copy(); [z.__iadd__(np.concatenate([np.zeros(int(r * sr)), y])[:len(y)] * a_) for r, a_ in ((.061, .30), (.127, .22), (.21, .16), (.33, .10))]; return z
def quand(d, m, v, a, b, t):
    if isinstance(m, tuple): return []
    q = a + (t * 24 - d) / v / 24; return [q] if a <= q < b else []
CH = (.35, .62, 1.55, 1.82)
for a, b, p, d, m, v, *_ in S:
    Q = lambda t: quand(d, m, v, a, b, t)
    if p == 's_ciel':
        for q in np.sort(g.random(9)) * 2.1: met(loin(oie(430 + 110 * g.random())), a + q, .030, pan=.5 - .5 * q)
    if p == 's_givre' or (isinstance(p, tuple) and p[1] == 's_gele_g'): [met(craque(), a + (b - a) * (.25 + .7 * g.random()), .035 * (.4 + g.random()), pan=.6 * (g.random() * 2 - 1)) for _ in range(12)]
    if isinstance(p, tuple) and p[1] == 's_degel_p': [met(goutte(900 + 900 * g.random()), a + q, .022, pan=.6 * (g.random() * 2 - 1)) for q in np.sort(g.random(5)) * (b - a)]
    if 's_degel_p' in p: [met(coeur(), t, .17) for k in range(1, 7) for t in Q((k + .25) / 1.15) if a < 80]
    if p == 's_mare': [met(loin(couac()), t, .085, pan=.25) for c in CH + tuple(x + 2.3 for x in CH) for t in Q(c) if c < 2.3]
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); k = int(1.5 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, v, mus)
import action; ACT = action.melange(ACTION, mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
for a, b in ((6, 20), (34, 48), (49, 68), (75, 91), (105, 111)): print(a, b, 'voix %.1f | ambiance %.1f | musique %.1f dB' % tuple(r(z[int(a * sr):int(b * sr)]) for z in (voix, fond, ACT)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True); os.remove(f'mix_{os.getpid()}.wav')
