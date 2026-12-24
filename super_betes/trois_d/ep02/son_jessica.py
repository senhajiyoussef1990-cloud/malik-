# Bande-son documentaire de Jessica : voix de l'épisode, forêt tropicale, abeille, frappe, repas. python son_jessica.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_jessica_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(5)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)], np.float32)
def boucle(x, a, b, v, fo=.5): n = int((b - a) * sr); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, v)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
boucle(charge(SO + 'foret_jour.wav'), 0, FIN, 1.15); boucle(charge(SO + 'grillons.wav', 'highpass=f=2500'), 0, FIN, .20); boucle(charge(SO + 'vent.wav'), 0, FIN, .10)
def grain_(d, f, dur=20, ep=.996): k = int(d * sr); x = g.normal(size=k) * (1 + 5 * (g.random(k) > ep)); return filtre(x, *f) * np.exp(-np.arange(k) / sr * dur) * np.minimum(1, np.arange(k) / (.004 * sr))
def ton(d, F, H=(1, .5, .28, .12), rude=0., forme=.35, trem=0.):   # note d'oiseau : hauteur F (points), harmoniques, rudesse
    k = int(d * sr); u = np.linspace(0, 1, k); f = np.interp(u, np.linspace(0, 1, len(F)), F) * (1 + trem * np.sin(2 * np.pi * 34 * u * d)); p = 2 * np.pi * np.cumsum(f) / sr; x = sum(h * np.sin((i + 1) * p + rude * 3 * np.sin(p * .5 + i)) for i, h in enumerate(H)); x = x * (1 + rude * g.normal(size=k) * .35); return x * np.sin(np.pi * u) ** forme * np.minimum(1, (1 - u) * 8)
def cri(i, d):   # répertoire du drongo : claquements métalliques, sifflements, imitations
    return [lambda: ton(d, (2300, 3300, 2500), (1, .6, .4, .3), .35), lambda: ton(d, (3300, 2100), (1, .6, .4, .25), .30), lambda: ton(d, (1900, 3700, 3500, 2300), (1, .35, .15), .08, trem=.05), lambda: ton(d, (2800, 2700), (1, .7, .5, .4), .55), lambda: ton(d, (3900, 2500, 3100), (1, .3, .1), .05), lambda: ton(d, (2200, 3100), (1, .6, .4, .3), .35), lambda: ton(d, (2200, 3100), (1, .6, .4, .3), .35), lambda: ton(d, (3500, 1900, 2600, 1700), (1, .5, .3, .15), .22, trem=.04)][i % 8]()
def aile(f=(140, 1500), d=.10): k = int(d * sr); return filtre(g.normal(size=k), *f) * np.sin(np.linspace(0, np.pi, k)) ** 1.4
def reverb(x, n=5): y = np.concatenate([x, np.zeros(int(.5 * sr))]); z = y.copy(); [z.__iadd__(np.concatenate([np.zeros(int(r * sr)), y])[:len(y)] * a_) for r, a_ in ((.043, .16), (.091, .11), (.153, .08), (.24, .05), (.33, .03))]; return z
CRIS = ((.45, .62), (.72, .90), (1.0, 1.36), (1.75, 1.92), (2.02, 2.40), (2.85, 3.02), (3.12, 3.30), (3.40, 3.80))
def quand(d, m, v, a, b, t):   # instants du film où l'image du plan passe par t (secondes du plan)
    R = []; prev = None
    for i in range(round((b - a) * 24)):
        if isinstance(m, tuple): L = m[1] - m[0]; j = int(d - m[0] + i * v) % (2 * L); f = m[0] + (j if j <= L else 2 * L - j); sens = 1 if j <= L else -1
        else: f = d + i * v; sens = 1
        if prev is not None and sens > 0 and prev < t * 24 <= f: R.append(a + i / 24)
        prev = f
    return R
def bourdon(d, f0=74, f1=66): k = int(d * sr); u = np.arange(k) / sr; f = np.linspace(f0, f1, k) * (1 + .03 * np.sin(2 * np.pi * 5.1 * u)); p = np.cumsum(f) / sr; x = 2 * (p % 1) - 1; return filtre(x, 60, 900) * (1 + .4 * np.sin(2 * np.pi * 11 * u)) + .25 * filtre(g.normal(size=k), 300, 2400) * (.5 + .5 * np.sin(2 * np.pi * p))
def abeille_(d, v0=(0., 1.), f0=228): k = int(d * sr); u = np.arange(k) / sr; f = f0 * (1 + .025 * np.sin(2 * np.pi * 3.1 * u) + .012 * np.sin(2 * np.pi * 9 * u)); p = np.cumsum(f) / sr; x = 2 * (p % 1) - 1; return filtre(x, 150, 2600) * np.interp(u / d, np.linspace(0, 1, len(v0)), v0)
for a, b, p, d, m, v, *_ in S:
    Q = lambda t: quand(d, m, v, a, b, t); L_ = b - a
    if p == 'j_abeille': x = abeille_(L_, (.15, .8, 1, .9, .8)); c = np.linspace(-.55, -.25, len(x)); met(np.c_[x * (1 - c) / 1.4, x * (1 + c) / 1.4].astype(np.float32), a, .085)
    if p == 'j_frappe':   # l'abeille approche, la mante frappe, le bourdon s'étouffe
        x = abeille_(1.62, (.25, .6, 1.)); met(x.astype(np.float32), a, .085, pan=-.3); [met(grain_(.045, (900, 9000), 80), t, .55, pan=-.2) for t in Q(1.61)]; [met(grain_(.12, (200, 2600), 34), t, .30, pan=-.2) for t in Q(1.66)]; x = abeille_(1.1, (.8, .5, .7, .2, .0), 262); met(x.astype(np.float32), a + 1.68, .06, pan=-.2)
    if p == 'j_butine':
        for q in np.arange(.2, L_ - .3, .62): met(abeille_(.22, (0, 1, 0), 240).astype(np.float32), a + q + .05 * g.normal(), .030); met(grain_(.05, (2500, 9000), 60), a + q + .3, .02)
    if p in ('j_mange', 'j_mangep'):
        for q in np.arange(.10, L_ - .1, .476): met(grain_(.055, (1600, 8000), 55, .975), a + q + .02 * g.normal(), .080 * (.6 + .6 * g.random()))
    if 0:
        for q in np.arange(.1, L_ - .1, .29): met(grain_(.05, (900, 7000), 60), a + q + .02 * g.normal(), .040 * (.5 + g.random()))
    if p == 'j_loin': x = abeille_(L_, (0, .3, .7, 1, .9)); met(x.astype(np.float32), a, .040, pan=.35)
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, v, mus)
import action; ACT = action.melange('j', mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9); print('voix %.1f | ambiance %.1f | musique %.1f dB' % tuple(r(z[int(39 * sr):int(60 * sr)]) for z in (voix, fond, mus)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True)
