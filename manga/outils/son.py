"""Bande-son d'un épisode : voix + musique d'ambiance + bruitages, tout synthétisé en code.
usage : python3 outils/son.py le_manipulateur/ep01  ->  ep01/travail/son.wav"""
import json, sys, subprocess
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt
SR = 48000
ep = Path(sys.argv[1]); E = json.loads((ep / 'travail' / 'episode.json').read_text()); RYTHME = E.get('rythme', 1)
N = int(E['duree'] * SR) + SR; rng = np.random.default_rng(7)
voix = np.zeros(N); musique = np.zeros(N); sfx = np.zeros(N)

def filtre(x, lo=None, hi=None, ordre=2):
    if lo and hi: s = butter(ordre, [lo, hi], 'band', fs=SR, output='sos')
    elif lo: s = butter(ordre, lo, 'high', fs=SR, output='sos')
    else: s = butter(ordre, hi, 'low', fs=SR, output='sos')
    return sosfilt(s, x)
def bruit(d, lo=None, hi=None): return filtre(rng.standard_normal(int(d * SR)), lo, hi)
def place(buf, sig, t0, g=1.0):
    i = int(t0 * SR); j = min(len(buf), i + len(sig))
    if j > i: buf[i:j] += sig[:j - i] * g
def env(n, a, r): x = np.linspace(0, 1, n); return np.minimum(1, x / max(a, 1e-4)) * np.clip((1 - x) / max(r, 1e-4), 0, 1)
def lire(f):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(f), '-af', f'atempo={RYTHME}', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'])
    return np.frombuffer(raw, np.int16).astype(np.float64) / 32768
hz = lambda n: 440 * 2 ** ((n - 69) / 12)

# ---------- voix ----------
actif = np.zeros(N)
for p in E['plans']:
    if 'voix' not in p: continue
    x = lire(ep / 'voix' / f"{p['id']}.wav"); d0, d1 = p['voixCoupe']
    x = x[int(d0 * SR):int(d1 * SR)]
    x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * .09   # niveau homogène
    if p['voix'].get('off'): x = filtre(x, 90, None) * 1.0  # voix intérieure
    t0 = p['debut'] + p['voixDebut']; place(voix, x, t0)
    place(actif, np.ones(len(x)), t0)
    if p['voix'].get('off'):  # légère réverbération pour la voix intérieure
        for dl, g in ((.045, .25), (.09, .15), (.14, .08)): place(voix, x, t0 + dl, g)

# ---------- musique par ambiance ----------
def piano(f, d=2.5, v=.5):
    n = int(d * SR); x = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * h * x) / h ** 1.6 for h in (1, 2, 3, 4)) * np.exp(-x * 2.2)
    return s * env(n, .004, .2) * v
def nappe(fs, d, v=.12):
    n = int(d * SR); x = np.arange(n) / SR; s = np.zeros(n)
    for f in fs:
        for det in (-.15, .15): s += ((2 * ((f + det) * x % 1) - 1))
    return filtre(s, None, 900) * env(n, .35, .25) * v / len(fs)
def basse(f, d, v=.35):
    n = int(d * SR); x = np.arange(n) / SR
    return np.sin(2 * np.pi * f * x) * np.exp(-x * 7) * env(n, .005, .1) * v
def tambour(d=.5, v=.6):
    n = int(d * SR); x = np.arange(n) / SR
    return np.sin(2 * np.pi * (55 + 90 * np.exp(-x * 30)) * x) * np.exp(-x * 9) * v
ACCORDS = {  # notes MIDI
    'calme': [[57, 64, 69, 72], [53, 60, 65, 69], [48, 55, 64, 67], [55, 62, 67, 71]],
    'famille': [[53, 60, 64, 69], [48, 55, 64, 67], [57, 64, 67, 72], [55, 62, 65, 71]],
    'tension': [[50, 57, 62, 65], [50, 56, 62, 65], [46, 53, 58, 62], [49, 56, 61, 64]],
    'seminaire': [[48, 55, 60, 64], [55, 62, 67, 71], [57, 64, 69, 72], [53, 60, 65, 69]],
    'choc': [[45, 52, 57, 60], [44, 51, 56, 59]], 'toile': [[50, 57, 62, 65], [46, 53, 58, 62], [43, 50, 55, 58], [45, 52, 57, 61]], 'menace': [[38, 45, 50, 53], [37, 44, 49, 53]], 'fin': [[45, 52, 57, 60, 64]],
}

# ---------- palette musicale de « 30 JOURS » : tic-tac qui accélère, nappes froides, cloches de verre, battement de cœur ----------
def cloche(f, d=2.0, v=.3):
    n = int(d * SR); x = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * r * x) * a * np.exp(-x * (2.5 + 2 * r)) for r, a in ((1, 1), (2.76, .45), (5.4, .2), (8.9, .08)))
    return s * env(n, .002, .05) * v
def froid(fs, d, v=.1):  # nappe en sinus/triangle désaccordés, très filtrée
    n = int(d * SR); x = np.arange(n) / SR; s = np.zeros(n)
    for f in fs:
        for det in (-.8, 0, .8): s += np.sin(2 * np.pi * (f + det) * x) + .3 * (2 * np.abs(2 * ((f + det) * x % 1) - 1) - 1)
    s = filtre(s, 120, 1400) * (1 + .25 * np.sin(2 * np.pi * .3 * x))
    return s * env(n, .6, .35) * v / len(fs)
def tic(aigu=True, v=.12):
    n = int(.03 * SR); x = np.arange(n) / SR; f = 2600 if aigu else 1700
    return (np.sin(2 * np.pi * f * x) + filtre(rng.standard_normal(n), 2000, 7000) * .6) * np.exp(-x * 260) * v
def coeur(v=.6):
    n = int(.9 * SR); x = np.arange(n) / SR; s = np.zeros(n)
    for t0, g in ((0, 1), (.24, .7)):
        i = int(t0 * SR); y = x[:n - i]; s[i:] += np.sin(2 * np.pi * (48 + 30 * np.exp(-y * 25)) * y) * np.exp(-y * 11) * g
    return s * v
ACC30 = {'calme': [[50, 57, 62, 65], [46, 53, 57, 62], [43, 50, 55, 58], [45, 52, 57, 61]], 'famille': [[53, 57, 60, 65], [48, 55, 60, 64], [50, 57, 62, 65], [46, 53, 58, 62]],
         'tension': [[50, 57, 62, 65], [49, 56, 61, 64], [46, 53, 58, 62], [45, 52, 57, 61]], 'menace': [[38, 45, 50, 53], [37, 44, 49, 52]], 'choc': [[45, 52, 57, 60], [44, 51, 56, 59]], 'fin': [[50, 57, 62, 65, 69]]}
def musique30(a, d, num):
    bpm = 80 + (num - 1) * 1.4  # le tic-tac accélère au fil des épisodes
    b = 60 / bpm; mesure = 4 * b; acc = ACC30.get(a, ACC30['calme']); m = np.zeros(int((d + 4) * SR)); k = 0; t = 0.0
    while t < d:
        ch = acc[k % len(acc)]
        place(m, froid([hz(n) for n in ch], mesure + 1.0, .14 if a != 'menace' else .18), t)
        if a != 'choc':  # tic-tac de l'horloge, sur chaque temps
            for j in range(4): place(m, tic(j % 2 == 0, .10 if a in ('calme', 'famille') else .14), t + j * b)
        if a in ('calme', 'famille'):
            mot = [ch[3] + 12, ch[2] + 12, ch[1] + 12, ch[2] + 12] if a == 'calme' else [ch[1] + 12, ch[2] + 12, ch[3] + 12, ch[3] + 19]
            for j, n in enumerate(mot): place(m, cloche(hz(n), 2.2, .16), t + j * b)
        if a == 'tension':
            for j in range(16): place(m, basse(hz(ch[0] - 12), .18, .28 if j % 4 else .38), t + j * b / 4)
            for j in (0, 3): place(m, cloche(hz(ch[3] + 24), 1.4, .09), t + j * b + b / 2)
        if a == 'menace':
            place(m, coeur(.75), t); place(m, coeur(.75), t + 2 * b)
            place(m, filtre(rng.standard_normal(int(mesure * SR)), 60, 300) * env(int(mesure * SR), .5, .5) * .12, t)
        if a in ('choc', 'fin') and k == 0:
            place(m, tambour(1.4, 1.0), t); place(m, cloche(hz(ch[0] + 24), 4.0, .25), t + .05)
            place(m, bruit(3.0, 30, 200) * np.exp(-np.arange(int(3.0 * SR)) / SR * 1.2) * .6, t)
        if a == 'fin':
            for j, n in enumerate([62, 65, 69, 74, 72, 69]): place(m, cloche(hz(n + 12), 2.5, .18), t + .8 + j * .45)
        t += mesure; k += 1
    return m
segs = []
for p in E['plans']:
    a = p.get('ambiance', 'calme')
    if segs and segs[-1][0] == a: segs[-1][2] = p['debut'] + p['duree']
    else: segs.append([a, p['debut'], p['debut'] + p['duree']])
TRENTE = E.get('serie') == '30 JOURS'
for a, t0, t1 in segs:
    d = t1 - t0
    if TRENTE:
        m = musique30(a, d, E.get('numero', 1)); m = m[:int((d + .8) * SR)]; m *= np.minimum(1, np.minimum(np.arange(len(m)) / (.25 * SR), (len(m) - np.arange(len(m))) / (.8 * SR)))
        place(musique, m, t0); continue
    acc = ACCORDS[a]; m = np.zeros(int((d + 3) * SR))
    mesure = {'calme': 3.2, 'famille': 2.8, 'tension': 2.4, 'seminaire': 2.2, 'choc': 3.0, 'menace': 3.0, 'fin': 4.5, 'toile': 2.4}[a]
    k = 0; t = 0.0
    while t < d:
        ch = acc[k % len(acc)]
        place(m, nappe([hz(n) for n in ch], mesure + .6, .16 if a != 'seminaire' else .1), t)
        if a in ('calme', 'famille'):
            for j, n in enumerate([ch[1], ch[2], ch[3], ch[2]] if a == 'famille' else [ch[3] + 12, ch[2] + 12]):
                place(m, piano(hz(n), 2.4, .22), t + j * mesure / (4 if a == 'famille' else 2))
        if a == 'tension':
            for j in range(8): place(m, basse(hz(ch[0] - 12), .3, .4), t + j * mesure / 8)
            place(m, bruit(mesure, 3000, 9000) * np.linspace(0, .05, int(mesure * SR)), t)
        if a == 'seminaire':
            for j in range(4): place(m, tambour(.4, .4), t + j * mesure / 4)
            for j in (0, 2): place(m, piano(hz(ch[3] + 12), 1.0, .2), t + j * mesure / 4 + mesure / 8)
        if a == 'toile':  # arpège synthé hypnotique (saison 2)
            for j in range(8): place(m, piano(hz(ch[[0, 2, 3, 1][j % 4]] + 12 + (12 if j >= 4 else 0)), .6, .15), t + j * mesure / 8)
            for j in range(4): place(m, tambour(.35, .45), t + j * mesure / 4)
        if a == 'menace':
            for j in (0, .32): place(m, tambour(.6, .7), t + j)
            place(m, basse(hz(ch[0] - 12), mesure, .3), t)
        if a in ('choc', 'fin') and k == 0: place(m, tambour(1.2, 1.0), t); place(m, bruit(2.5, 30, 200) * np.exp(-np.arange(int(2.5 * SR)) / SR * 1.5) * .6, t)
        # pulsation : charleston en croches + grosse caisse, pour garder l'énergie
        if a in ('tension', 'menace', 'seminaire', 'famille', 'calme', 'toile'):
            nb = 8; vh = {'tension': .09, 'menace': .07, 'seminaire': .07, 'famille': .045, 'calme': .035, 'toile': .06}[a]
            for j in range(nb):
                ch_ = bruit(.05, 6000, 14000) * np.exp(-np.arange(int(.05 * SR)) / SR * 90)
                place(m, ch_ * vh * (1.4 if j % 2 else 1), t + j * mesure / nb)
            for j in ((0, .5) if a in ('calme', 'famille') else () if a == 'toile' else (0, .25, .5, .625, .75)): place(m, tambour(.35, .5 if a in ('tension', 'menace') else .3), t + j * mesure)
        t += mesure; k += 1
    m = m[:int((d + .8) * SR)]; m *= np.minimum(1, np.minimum(np.arange(len(m)) / (.25 * SR), (len(m) - np.arange(len(m))) / (.8 * SR)))
    place(musique, m, t0)
# la musique baisse quand quelqu'un parle
_k = int(.25 * SR); _c = np.concatenate([[0], np.cumsum(actif, dtype=float)]); _i = np.arange(len(actif)) - _k // 2  # moyenne glissante (= convolve 'same', en O(n))
lisse = (_c[np.clip(_i + _k, 0, len(actif))] - _c[np.clip(_i, 0, len(actif))]) / _k
musique *= 1 - .55 * np.clip(lisse, 0, 1)

# ---------- bruitages ----------
def fx(nom):
    if nom == 'impact':
        n = int(1.6 * SR); x = np.arange(n) / SR
        return np.sin(2 * np.pi * (80 * x - 25 * x * x)) * np.exp(-x * 2.8) + bruit(1.6, 40, 3000) * np.exp(-x * 7) * .7
    if nom == 'swish': n = int(.35 * SR); return bruit(.35, 500, 6000) * env(n, .6, .4) * .8
    if nom == 'foule':
        n = int(5 * SR); b = bruit(5, 250, 1800); return b * (.6 + .4 * np.sin(np.arange(n) / SR * 3)) * env(n, .15, .2) * .25
    if nom == 'applaudissements':
        n = int(3.5 * SR); s = np.zeros(n)
        for _ in range(900):
            i = rng.integers(0, n - 2000); s[i:i + 600] += rng.standard_normal(600) * np.exp(-np.arange(600) / 90)
        return filtre(s, 800, 7000) * env(n, .1, .35) * .12
    if nom == 'stylo':
        n = int(1.0 * SR); b = bruit(1.0, 2000, 8000); return b * (np.abs(np.sin(np.arange(n) / SR * 40)) ** 2) * env(n, .05, .2) * .5
    if nom == 'glitch':
        n = int(.6 * SR); x = np.arange(n) / SR; return np.sign(np.sin(2 * np.pi * 180 * x)) * (np.sin(2 * np.pi * 13 * x) > 0) * .15 * env(n, .02, .2)
    if nom == 'vibre':
        n = int(.4 * SR); x = np.arange(n) / SR; return np.sin(2 * np.pi * 140 * x) * (np.sign(np.sin(2 * np.pi * 25 * x)) * .5 + .5) * .35 * env(n, .02, .1)
    raise ValueError(nom)
for p in E['plans']:
    for s in p.get('sfx', []): place(sfx, fx(s['nom']), p['debut'] + s['a'])
    if p['plan'] in ('gros', 'scene', 'planche', 'photo') and p['debut'] > 1: place(sfx, fx('swish'), p['debut'] - .12, .35)  # petit souffle à chaque coupe
    if p['plan'] == 'titre' or p['plan'] == 'fin': place(sfx, bruit(.5, 1500, 9000) * env(int(.5 * SR), .2, .6) * .4, p['debut'])
    if p['plan'] in ('toitLarge', 'toitNuitLarge'):
        n = int(p['duree'] * SR); v = bruit(p['duree'], 200, 1100); place(sfx, v * (.6 + .4 * np.sin(np.arange(n) / SR * 2.3)) * env(n, .1, .1) * .18, p['debut'])

mix = voix * 1.0 + musique * .7 + sfx * .8
mix = np.tanh(mix * 1.3) * .92
mix = mix[:int(E['duree'] * SR)]
import scipy.io.wavfile as wf
wf.write(ep / 'travail' / 'son.wav', SR, (mix * 32767).astype(np.int16))
print('son ok', round(len(mix) / SR, 1), 's')
