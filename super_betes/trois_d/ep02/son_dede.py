# Bande-son documentaire de Dédé : voix de l'épisode, savane, cris du drongo (synthétisés), ailes, sable, bec, musique très basse. python son_dede.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_dede_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(5)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)], np.float32)
def boucle(x, a, b, v, fo=.5): n = int((b - a) * sr); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, v)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
boucle(charge(SO + 'savane.wav'), 0, FIN, .42); boucle(charge(SO + 'vent.wav'), 0, FIN, .16)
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
for a, b, p, d, m, v, *_ in S:
    Q = lambda t: quand(d, m, v, a, b, t)
    if p in ('k_cri', 'k_crig'):
        for i, (x, y) in enumerate(CRIS):
            for t in Q(x): met(reverb(cri(i + (3 if p == 'k_crig' else 0), y - x)), t, .13 if p == 'k_crig' else .11, pan=-.12)
    if p in ('k_creuse', 'k_creuseg', 'k_large', 'k_dos'):
        for t in np.arange(a + .05, b - .1, .13): met(grain_(.12, (500, 6000), 26), t, {'k_creuse': .17, 'k_creuseg': .19}.get(p, .045) * (.5 + .8 * g.random()), pan=.1)
    if p in ('k_vol', 'k_descend', 'k_loin') or p == 'k_ramasse':
        t0, t1 = dict(k_vol=(.3, 2.9), k_descend=(.1, 1.6), k_loin=(1.15, 3.4), k_ramasse=(2.55, 3.4))[p]
        for q in np.arange(t0, t1, .19):
            for t in Q(q): met(aile(), t, .20 * (1 if p != 'k_loin' else max(.1, 1 - (q - 1.15) / 2.2)), pan=.25 - .5 * (q - t0) / (t1 - t0))
    if p == 'k_descend': [met(grain_(.14, (300, 4000), 22), t, .16) for t in Q(1.30)]
    if p == 'k_ramasse': [met(grain_(.05, (900, 6500), 60), t, .30) for t in Q(.96)]
    if p == 'k_trouve':   # il croque
        for q in np.arange(.15, 3.9, .285):
            if not 2.2 < q < 3.45: [met(grain_(.07, (1200, 7500), 50, .97), t, .10) for t in Q(q)]
    if p == 'k_mange':
        for q in (.65, 1.0, 1.35):
            for t in Q(q): k = int(.12 * sr); tt = np.arange(k) / sr; met((np.sin(2 * np.pi * 420 * tt) + .5 * np.sin(2 * np.pi * 910 * tt)) * np.exp(-tt * 55), t, .20)
        [met(ton(.12, (380, 210), (1, .3), .0), t, .10) for t in Q(2.5)]
    if p == 'k_alerte':   # aboiement d'alarme des suricates
        for q in (.55, .80, 1.05, 1.6, 1.85): [met(reverb(ton(.085, (980, 1350, 900), (1, .8, .6, .5, .3), .5)), t, .10, pan=.1) for t in Q(q)]
    if p == 'k_fuite':
        for q in np.arange(.45, 2.2, .09): [met(grain_(.10, (260, 3800), 34), t, .15 * (.5 + .8 * g.random()), pan=.4 - .5 * q / 2.2) for t in Q(q)]
    if p == 'k_tetes': [met(grain_(.20, (400, 5000), 14), t, .10) for q in (.35, 1.0) for t in Q(q)]
    if p == 'k_lisse': [met(grain_(.09, (1500, 8000), 30), t, .06) for q in np.arange(.6, 3.3, .29) for t in Q(q)]
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, v, mus)
x = voix + fond * (1 - .30 * env) + mus * (1 - .45 * env); f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9); print('voix %.1f | ambiance %.1f | musique %.1f dB' % tuple(r(z[int(26 * sr):int(41 * sr)]) for z in (voix, fond, mus)))
w = wave.open('mix_d.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'mix_d.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True)
