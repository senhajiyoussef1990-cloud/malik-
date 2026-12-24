# Bande-son documentaire de Jean-Michel : voix de l'épisode, roselière, chant du coucou, ailes, œufs, cris de famine. python son_jeanmichel.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_jeanmichel_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(5)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)], np.float32)
def boucle(x, a, b, v, fo=.5): n = int((b - a) * sr); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, v)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
AF = [a for a, b, p, *_ in S if p.startswith('c_afrique')][0]; boucle(charge(SO + 'roseaux.wav'), 0, AF, 1.); boucle(charge(SO + 'foret_jour.wav'), 0, AF, .45); boucle(charge(SO + 'savane.wav'), AF - .3, FIN, 1.); boucle(charge(SO + 'grillons.wav'), AF - .3, FIN, .15)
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
def coucou(k=1.): x = np.concatenate([ton(.20, (640 * k, 672 * k, 655 * k), (1, .10, .03), 0, .30), np.zeros(int(.13 * sr)), ton(.27, (520 * k, 528 * k, 512 * k), (1, .12, .03), 0, .30)]); return reverb(x)
def pioupiou(d, f=6200, h=(1, .15)): return ton(d, (f * .93, f * 1.08, f * .95), h, .04, .5, trem=.03)
CHANTS = (.50, 1.72, 2.94); ROU = 0
for t in (9.6, 10.8, 40.2, 41.4, 66.6): met(coucou(.98).astype(np.float32), t, .035, pan=.5)   # un coucou au loin
for a, b, p, d, m, v, *_ in S:
    Q = lambda t: quand(d, m, v, a, b, t); L_ = b - a; bat_ = lambda t, n, f, vol, F=(180, 2400), D_=.07: [met(aile(F, D_), t + i / f + .004 * g.normal(), vol * (1 - .5 * i / n)) for i in range(n)]
    if p == 'c_chante': [met(coucou().astype(np.float32), t - .06, .30) for c in CHANTS for t in Q(c)]
    if p == 'c_part': [(met(grain_(.06, (900, 7000), 40), t, .10), bat_(t, 9, 11, .16)) for t in Q(1.18)]
    if p == 'c_arrive': [bat_(t, 7, 6.2, .24, (90, 1300), .13) for t in Q(.10)]; [met(grain_(.16, (500, 6000), 22, .985), t, .20) for t in Q(1.20)]; [met(grain_(.12, (600, 6000), 26, .985), t, .10) for t in Q(2.8)]
    if p == 'c_pond': [met(grain_(.35, (700, 6500), 9, .985), t, .05) for q in (.25, .7, 1.15) for t in Q(q)]; [met(grain_(.12, (600, 6000), 26, .985), t, .12) for t in Q(2.2)]; [met(ton(.035, (1500, 1200), (1, .5, .3), .2), t, .06) for t in Q(2.9)]
    if p in ('c_vol', 'c_vole'): bat_(a + .1, int(L_ * 4.1), 4.1, .10, (90, 1100), .16)
    if p == 'c_loin': [met(grain_(.10, (700, 5000), 30), t, .10) for t in Q(1.1)]; [bat_(t, 9, 4.6, .15, (90, 1100), .15) for t in Q(1.12)]
    if p == 'c_retour': [bat_(t, 3, 10, .13) for t in Q(.95)]; [met(grain_(.07, (900, 7000), 34, .985), t, .10) for t in Q(1.20)]
    if p in ('c_nid', 'c_retour', 'c_compte'): [met(ton(.05, (2600, 3300, 2400), (1, .5, .3, .2), .45), t, .022) for q in (.9, 1.02, 2.7, 2.82) for t in Q(q)]
    if p in ('c_poussin', 'c_seul'): [met(pioupiou(.10, 5200), a + q, .030) for q in np.arange(.5, L_ - .3, .47)]
    if p == 'c_pousse': [met(grain_(.16, (500, 5000), 18, .985), t, .09) for i in range(6) for t in Q(.37 + .45 * i)]
    if p == 'c_chute': [met(grain_(.10, (900, 6000), 26, .985), t, .16) for t in Q(.97)]; [met(grain_(.09, (300, 2600), 40), t, .16) for t in Q(1.75)]
    if p == 'c_jette': [met(ton(.03, (1700, 1300), (1, .5, .3), .2), t, .08) for t in Q(1.32)]; [met(grain_(.09, (300, 2600), 40), t, .13) for t in Q(3.0)]
    if p in ('c_geant', 'c_tete', 'c_bec'):   # cris de famine : trilles aigus très rapides, comme toute une nichée
        vol = .055 if p == 'c_bec' else .034; t = a + .05
        while t < b - .15:
            if not any(z < t < z + .75 for z in Q(1.72)) or p == 'c_bec': met(pioupiou(.055 + .02 * g.random(), 6000 + 700 * g.random(), (1, .2, .06)), t, vol * (.7 + .5 * g.random()), pan=.15 * g.normal())
            t += .085 + .03 * g.random() + (.14 if g.random() < .12 else 0)
        [met(grain_(.05, (900, 6000), 50), t, .09) for t in Q(1.60)]
    if p == 'c_apporte': [met(filtre(g.normal(size=int(.25 * sr)), 1500, 6000) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 42 * np.arange(int(.25 * sr)) / sr))) * np.hanning(int(.25 * sr)), a + q, .022) for q in np.arange(.4, L_ - .3, .8)]
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, v, mus)
import action; ACT = action.melange('m', mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9); print('voix %.1f | ambiance %.1f | musique %.1f dB' % tuple(r(z[int(39 * sr):int(60 * sr)]) for z in (voix, fond, mus)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True)
