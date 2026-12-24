# Bande-son documentaire de Bernard : voix de l'épisode, air sourd du terrier, pépiements de la colonie, souffle et cœur qui ralentissent. python son_bernard.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_bernard_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(5)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)], np.float32)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
def salle(x, d=.7):   # réverbération mate et courte d'une galerie de terre
    y = np.concatenate([x, np.zeros(int(d * sr))]); z = y.copy()
    for r, a in ((.011, .35), (.019, .28), (.031, .22), (.047, .16), (.071, .11), (.103, .07), (.149, .045)): k = int(r * sr); z[k:] += filtre(y[:-k], 150, 2600) * a
    return z
# air du terrier : grave et sourd, qui respire lentement, un peu différent à gauche et à droite
t_ = np.arange(N) / sr; ANX = np.interp(t_, [0, 92.0, 93.5, 110.4, 111.4, FIN], [1, 1, .55, .55, 1, 1])
for c in (0, 1): x = filtre(g.normal(size=N), 45, 240); x = x / x.std() * .013 * (1 + .35 * np.sin(2 * np.pi * .071 * t_ + c)) + (lambda y: y / y.std())(filtre(g.normal(size=N), 300, 1100)) * .0028 * (1 + .5 * np.sin(2 * np.pi * .11 * t_ + 2 * c)); fond[:, c] += (x * ANX).astype(np.float32)
def pepie(d=.16, f0=4200, f1=2700, r=.0):   # pépiement doux, descendant
    k = int(d * sr); u = np.linspace(0, 1, k); f = f0 + (f1 - f0) * u ** .7 + 130 * np.sin(2 * np.pi * 27 * u * d); p = 2 * np.pi * np.cumsum(f) / sr; return salle((np.sin(p) + .22 * np.sin(2 * p) + r * filtre(g.normal(size=k), 2500, 6000)) * np.sin(np.pi * u) ** .8 * (1 - .5 * u))
def souffle(d, f=(350, 2600), forme=.8): k = int(d * sr); return salle(filtre(g.normal(size=k), *f) * np.sin(np.linspace(0, np.pi, k)) ** forme, .3)
def goutte(): k = int(.09 * sr); u = np.arange(k) / sr; return salle(np.sin(2 * np.pi * (900 * u + 4200 * u * u)) * np.exp(-u * 55), 1.)
dens = dict(b_tas=(.55, .030), b_tasd=(.6, .024), b_file=(.7, .032), b_croise=(.55, .036), b_course=(.7, .030), b_marche=(.9, .022), b_recule=(1.1, .018))
for a, b, p, d, m, v, *_ in S:
    if p in dens:
        e, vol = dens[p]; t = a + .15 + .3 * g.random()
        while t < b - .25: h = 1 + .22 * g.normal(); met(pepie(.09 + .12 * g.random(), 4100 * h, 2700 * h, .2).astype(np.float32), t, vol * (.4 + .8 * g.random()), pan=.6 * g.normal() if p != 'b_marche' else .2); t += e * (.4 + 1.2 * g.random())
    if p == 'b_souris':
        for t in np.arange(a + .4, b - .3, 1.55): [met(souffle(.07, (2200, 8000), 1.).astype(np.float32), t + k * .13, .045) for k in range(4)]
    if p in ('b_dents', 'b_face', 'b_profil') and d < 45:
        for t in np.arange(a + .5, min(b - .2, a + 2.2), .30): met(souffle(.12, (900, 4200), 1.).astype(np.float32), t, .040)
    if p in ('b_immo', 'b_immog', 'b_souffle') and 92 < a < 119:   # souffle de 4 s : 0 -> 48 on inspire, 48 -> 0 on expire
        for t in np.arange(a, b, 1 / 24):
            f = (d + (t - a) * 24) % 96
            if f < 1: met(souffle(1.5, (500, 1900), 1.1).astype(np.float32), t, .075)
            if 48 <= f < 49: met(souffle(1.7, (260, 1100), .9).astype(np.float32), t, .095)
    if p == 'b_reveil': met(souffle(.75, (420, 2600), .7).astype(np.float32), a + .15, .19); [met(souffle(.34, (380, 2200), .9).astype(np.float32), t, .07) for t in (a + 1.05, a + 1.55, a + 2.0)]
for t, pa in ((7.9, -.5), (13.0, .5), (40.3, -.6), (57.0, .6), (75.0, .4), (92.7, -.5), (98.9, .55), (104.3, -.4), (117.9, .5)): met(goutte().astype(np.float32), t, .045, pan=pa)
co = charge(SO + 'coeur.wav', 'lowpass=f=170')[:int(.8 * sr)]; t, e = 92.9, .62   # le cœur ralentit, puis repart au réveil
while t < 110.0: met(co, t, .17 + .12 * (104.6 < t < 108.2)); t += e; e = min(2.0, e * 1.085)
for t in (110.95, 111.5, 112.0, 112.45): met(co, t, .20)
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES:   # chaque musique est ramenée au même niveau, nettement sous la voix
    y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); y *= v / .09 * 10 ** (-28 / 20) / np.sqrt((y ** 2).mean()); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, 1., mus)
import action; ACT = action.melange(ACTION, mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
for a, b in ((12, 26), (36, 55), (56, 62), (66, 84), (93, 110), (111, 127)): print(a, b, 'voix %.1f | ambiance %.1f | musique+action %.1f dB' % tuple(r(z[int(a * sr):int(b * sr)]) for z in (voix, fond, ACT)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True); os.remove(f'mix_{os.getpid()}.wav')
