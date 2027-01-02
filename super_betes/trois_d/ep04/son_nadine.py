# Bande-son documentaire de Nadine : voix de l'épisode, rivière et forêt calmes, vent léger, ailes d'insectes, fil qui se tend (aucun bruit de pas). python son_nadine.py sortie.wav
import re, subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_nadine_n import *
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
boucle(norme(charge(SO + 'lac.wav', 'lowpass=f=3500'), -40), 0, FIN); boucle(norme(charge(SO + 'foret_jour.wav', 'lowpass=f=6000'), -43), 0, FIN)
def ruisseau(d, v, f0=1.):   # filet d'eau : des centaines de petites bulles qui chantent, sur un léger souffle
    n = int(d * sr); x = np.zeros((n, 2))
    for _ in range(int(d * 95)):
        k = int((.018 + .05 * g.random()) * sr); u = np.arange(k) / sr; f = f0 * 420 * 2 ** (2.3 * g.random()); y = np.sin(2 * np.pi * (f * u + f * 1.6 * u * u)) * np.exp(-u * (55 + 90 * g.random())) * np.minimum(1, u / .003) * g.random() ** 2; i = int((n - k) * g.random()); p = g.random(); x[i:i + k] += y[:, None] * np.array([1 - .7 * p, .3 + .7 * p])
    so = filtre(g.normal(size=(n, 2)), 500, 3800); x = x / x.std() + .30 * so / so.std(); k = min(int(.35 * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; x[:k] *= r; x[-k:] *= r[::-1]; return norme(x, v).astype(np.float32)
def bulles(d, v=-38): x = charge(SO + 'bulles.wav', 'lowpass=f=1800'); y = np.tile(x, (int(d * sr) // len(x) + 1, 1))[:int(d * sr)].copy(); k = int(.25 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; return norme(y, v)
def ailes(d, f=31., grave=1.):   # froissement léger d'ailes de libellule
    n = int(d * sr); u = np.arange(n) / sr; x = filtre(g.normal(size=n), 350, 2600) * (.25 + .75 * np.maximum(0, np.sin(2 * np.pi * f * u)) ** 2) + .35 * filtre(np.sign(np.sin(2 * np.pi * f * grave * u)), 60, 900); return x * np.minimum(1, np.minimum(u, d - u) / .12)
def corde(f=96., d=1.8, k=3.2):   # fil qui se tend et vibre, grave et doux
    u = np.arange(int(d * sr)) / sr; x = sum(np.sin(2 * np.pi * f * h * u * (1 + .012 * np.exp(-9 * u))) * np.exp(-u * k * h ** .7) / h ** 1.25 for h in (1, 2, 3, 4.02, 5.03)); return x * np.minimum(1, u / .004)
def goutte():   # petite goutte d'eau
    u = np.arange(int(.22 * sr)) / sr; return np.sin(2 * np.pi * (620 * u + 1500 * u * u)) * np.exp(-u * 26) * np.minimum(1, u / .002)
def souffle(d, v): n = int(d * sr); x = filtre(g.normal(size=(n, 2)), 160, 1100); u = np.linspace(0, 1, n)[:, None]; return norme(x * np.sin(np.pi * u) ** .8 * (1 + .4 * np.sin(7 * u + 1)), v).astype(np.float32)
def quand(d, m, v, a, b, t): return [] if isinstance(m, tuple) or not (d <= t * 24 < d + (b - a) * 24 * v) else [a + (t * 24 - d) / 24 / v]
P_ = lambda x, v, t: met((x / np.abs(x).max()).astype(np.float32), t, v)
for a, b, p, d, m, v, *_ in S:
    T0_ = dict(n_choc2=.35, n_choc3=1.1, n_macro2=.9, n_accroche2=1.3).get(p, 0); Q = lambda t: quand(d, m, v, a, b, t - T0_); D = b - a; p = re.sub(r'\d+$', '', p)
    if p in ('n_large', 'n_riviere', 'n_dessous'): met(ruisseau(D, -46, .8), a, 1)
    if p in ('n_lance', 'n_fil', 'n_accroche'): met(souffle(D + .5, -36), max(0, a - .2), 1)
    if p == 'n_accroche': [P_(corde(150, .8, 7), .07, t) for t in Q(1.5)]
    if p == 'n_choc': [P_(corde(82, 2.0, 2.6), .24, t) for t in Q(.62)]; [P_(ailes(1.0, 33), .10, max(a, t)) for t in Q(.0)]; [P_(ailes(.9, 27), .06, t) for t in Q(.75)]
    if p == 'n_macro': [P_(goutte(), .13, t) for t in Q(.75)]; [P_(corde(110, 1.8, 3.), .15, t) for t in Q(.77)]
    if p == 'n_insectes': met(norme(np.repeat(ailes(D, 29)[:, None], 2, 1) + .5 * filtre(g.normal(size=(int(D * sr), 2)), 420, 700), -40).astype(np.float32), a, 1)
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES:   # chaque musique est ramenée au même niveau, nettement sous la voix
    y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); y *= v / .09 * 10 ** (-28 / 20) / np.sqrt((y ** 2).mean()); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, 1., mus)
import action; ACT = action.melange(ACTION, mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
for a, b in ((0, 3.5), (4, 11), (12, 33), (35, 58), (60, 76), (78, 98), (100, 116), (118, 138)): print(a, b, 'voix %.1f | ambiance %.1f | musique+action %.1f dB' % tuple(r(z[int(a * sr):int(b * sr)]) for z in (voix, fond, ACT)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True); os.remove(f'mix_{os.getpid()}.wav')
