# Bande-son documentaire de Didier : voix de l'épisode, lac de forêt, filet d'eau, arbre qui tombe, plongeon (aucun bruit de pas ni de rongement). python son_didier.py sortie.wav
import re, subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_didier_n import *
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
def craque(d=1.6):   # le bois qui cède : craquements de plus en plus serrés
    n = int(d * sr); x = np.zeros(n)
    for _ in range(60): i = int(n * .92 * g.random() ** .55); k = int(.05 * sr); u = np.arange(k) / sr; y = (filtre(g.normal(size=k), 300, 3200) + .5 * np.sin(2 * np.pi * (180 + 500 * g.random()) * u)) * np.exp(-u * (90 + 120 * g.random())) * g.random() ** 1.5 * (.3 + .7 * i / n); x[i:i + k] += y[:len(x[i:i + k])]
    return x
def chute(d=1.9):   # souffle du feuillage puis choc sourd au sol
    k = int(d * sr); u = np.arange(k) / sr; f = filtre(g.normal(size=k), 900, 5200) * np.exp(-((u - .42) / .28) ** 2); b = np.where(u > .50, np.sin(2 * np.pi * (62 * (u - .5))) * np.exp(-(u - .5) * 9), 0) * 3.2; t = np.where(u > .5, filtre(g.normal(size=k), 120, 900) * np.exp(-(u - .5) * 7), 0) * 2.2; return f + b + t
def quand(d, m, v, a, b, t): return [] if isinstance(m, tuple) or not (d <= t * 24 < d + (b - a) * 24 * v) else [a + (t * 24 - d) / 24 / v]
P_ = lambda x, v, t: met((x / np.abs(x).max()).astype(np.float32), t, v)
for a, b, p, d, m, v, *_ in S:
    T0_ = dict(d_plonge2=.45).get(p, 0); Q = lambda t: quand(d, m, v, a, b, t - T0_); D = b - a; p = re.sub(r'\d+$', '', p)
    if p == 'd_fuite': met(ruisseau(D + .3, -27 if a < 5 else -32), max(0, a - .15), 1)
    if p == 'd_barrage': met(ruisseau(D, -42), a, 1)
    if p == 'd_ecoute' and a < 10: met(ruisseau(D, -38, .8), a, 1)
    if p == 'd_bouchee': met(ruisseau(D * .6, -46), a, 1)
    if p == 'd_final' and a > 120: met(ruisseau(1.3, -36), a + .1, 1)
    if p in ('d_nage', 'd_hutte'): met(norme(filtre(g.normal(size=(int(D * sr), 2)), 200, 900) * (1 + .5 * np.sin(np.arange(int(D * sr)) / sr * 6.9))[:, None] * np.minimum(1, np.minimum(np.linspace(0, 6, int(D * sr)), np.linspace(6, 0, int(D * sr))))[:, None], -42).astype(np.float32), a, 1)
    if p == 'd_arbre': [P_(craque(), .30, max(a, t - 1.2)) for t in Q(1.6)]; [P_(chute(), .42, t - .50) for t in Q(2.55)]
    if p == 'd_plonge': [met(norme(charge(SO + 'plouf.wav', 'lowpass=f=3000'), -27), t, 1) for t in Q(1.45)]
    if p in ('d_sous', 'd_entree'): x = charge(SO + 'abysses.wav', 'lowpass=f=420'); boucle(norme(x, -33), a, b, .2); met(bulles(D - .2, -36), a + .1, 1)
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES:   # chaque musique est ramenée au même niveau, nettement sous la voix
    y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); y *= v / .09 * 10 ** (-28 / 20) / np.sqrt((y ** 2).mean()); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, 1., mus)
import action; ACT = action.melange(ACTION, mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
for a, b in ((0, 3.5), (4, 9), (12, 35), (36.5, 42), (43, 53), (56, 73), (77, 96), (99, 114), (116, 133)): print(a, b, 'voix %.1f | ambiance %.1f | musique+action %.1f dB' % tuple(r(z[int(a * sr):int(b * sr)]) for z in (voix, fond, ACT)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True); os.remove(f'mix_{os.getpid()}.wav')
