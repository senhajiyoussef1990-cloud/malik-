# Bande-son documentaire de Vanessa : voix de l'épisode, nuit d'été, grillons, ailes, pas minuscules, repas, araignée. python son_vanessa.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_vanessa_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(5)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)], np.float32)
def boucle(x, a, b, v, fo=.5): n = int((b - a) * sr); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, v)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
boucle(charge(SO + 'grillons.wav'), 0, FIN, .42); boucle(charge(SO + 'vent.wav'), 0, FIN, .10)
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
for a, b, p, d, m, v, *_ in S:
    Q = lambda t: quand(d, m, v, a, b, t); L_ = b - a
    if p in ('v_vol', 'v_volp') or p == 'v_descend':   # vol : bourdonnement doux qui passe
        du = min(L_, max(.2, 2.1 - d / 24)) if p == 'v_descend' else L_; x = bourdon(du); k = len(x); x = x * np.minimum(1, np.arange(k) / (.25 * sr)) * np.minimum(1, np.arange(k)[::-1] / (.12 * sr)); c = np.linspace(.35, -.25, k) if p != 'v_vol' else np.linspace(-.25, .2, k); met(np.c_[x * (1 - c) / 1.4, x * (1 + c) / 1.4].astype(np.float32), a, .055)
    if p in ('v_profil', 'v_monte', 'v_deux', 'v_approche', 'v_fin'):   # pattes minuscules sur la feuille
        for q in np.arange(.05, L_ - .1, .115): met(grain_(.022, (2500, 9000), 140), a + q + .01 * g.normal(), .022 * (.4 + g.random()))
    if p == 'v_descend': [met(grain_(.06, (900, 5200), 60), t, .10) for t in Q(2.1)]
    if p == 'v_approche': [met(grain_(.16, (500, 5200), 26), t, .24) for t in Q(3.40)]
    if p in ('v_mange', 'v_mangep'):
        for q in np.arange(.13, L_ - .1, .526): met(grain_(.055, (1600, 8000), 55, .975), a + q + .02 * g.normal(), .075 * (.6 + .6 * g.random()))
    if p == 'v_gros':
        for q in np.arange(1.1, 3.0, .34): [met(grain_(.05, (3000, 9500), 60), t, .02) for t in Q(q)]
    if p in ('v_araignee', 'v_fuit'):
        for q in np.arange(.1, L_ - .1, .15): met(grain_(.035, (1200, 6000), 90), a + q + .015 * g.normal(), .050 * (.5 + .7 * g.random()), pan=-.25)
    if p == 'v_araignee': [met(grain_(.22, (300, 4200), 18), t, .20, pan=-.2) for t in Q(3.17)]
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, v, mus)
x = voix + fond * (1 - .30 * env) + mus * (1 - .45 * env); f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9); print('voix %.1f | ambiance %.1f | musique %.1f dB' % tuple(r(z[int(23 * sr):int(41 * sr)]) for z in (voix, fond, mus)))
w = wave.open('mix_v.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'mix_v.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True)
