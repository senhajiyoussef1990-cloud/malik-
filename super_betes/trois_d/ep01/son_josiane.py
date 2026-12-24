# Bande-son documentaire de Josiane : voix de l'épisode, eau profonde, battements feutrés, bulles, tortue. python son_josiane.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_josiane_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(8)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3)); rms = lambda x: np.sqrt((x ** 2).mean()) + 1e-9
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)], np.float32)
def boucle(x, a, b, v, fo=1.5): n = int((b - a) * sr); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, v)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
for f, v in (('abysses', .017), ('ocean', .007)): x = charge(SO + f + '.wav', 'lowpass=f=1400'); boucle(x, 0, FIN, v / rms(x))
def eau(d, f=(70, 520)): k = int(d * sr); u = np.linspace(0, 1, k); x = filtre(g.normal(size=k), *f) * np.sin(np.pi * u ** .6) ** 1.6; return x / rms(x) * .1
def bulle(f=600): d = .06 + .05 * g.random(); k = int(d * sr); u = np.linspace(0, 1, k); return np.sin(2 * np.pi * np.cumsum(f * (1 + .7 * u)) / sr) * np.sin(np.pi * u) ** .7 * np.exp(-2.5 * u)
BAT = dict(jo_banc=1.15, jo_nage=1.2, jo_estomac=1., jo_dessous=1., jo_tent=1., jo_remonte=1.15)   # battements par seconde
for a, b, p, d, m, v, *_ in S:
    if p in BAT:
        for q in np.arange(.1, b - a - .3, 1 / BAT[p]): met(eau(.55, (80, 340)), a + q, .16 * (.8 + .4 * g.random()), pan=.3 * g.normal())
    if p == 'jo_bourgeon': met(eau(.7, (120, 700)), a + max(.1, 1.45 - d / 24), .20); [met(bulle(800 + 500 * g.random()), a + 1.6 + .14 * i, .012, pan=.2) for i in range(3)]
    if p == 'jo_repousse' and d < 50: [met(bulle(500 + 700 * g.random()), a + .7 + .33 * i + .1 * g.random(), .010, pan=.4 * g.normal()) for i in range(9)]
    if p == 'jo_tortue': met(eau(2.2, (40, 260)), a, .42, pan=.3); met(eau(.55, (90, 900)), a + 1.78, .55); [met(bulle(300 + 400 * g.random()), a + 2.2 + .07 * i, .030, pan=-.2) for i in range(7)]; met(eau(1.6, (40, 240)), a + 2.2, .42)
for t in np.cumsum(3 + 5 * g.random(24)):
    if t < FIN - 3: [met(bulle(450 + 600 * g.random()), t + .11 * i, .010, pan=.6 * np.sin(t)) for i in range(g.integers(1, 5))]
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); y *= v * .30 / rms(y); k = int(1.6 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, v / v, mus)
import action; ACT = action.melange(ACTION, mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(rms(z))
for n_, a, b in (('posé', 5, 40), ('action', 46, 55), ('tortue', 89.6, 93)): print(n_, 'voix %.1f | ambiance %.1f | musique %.1f dB' % tuple(r(z[int(a * sr):int(b * sr)]) for z in (voix, fond, ACT)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True); os.remove(f'mix_{os.getpid()}.wav')
