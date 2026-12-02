# Bande-son synthétisée en code (aucun fichier externe) : python3 son.py sortie/son.wav
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
SR, D = 48000, 12.0
n = int(SR * D); t = np.arange(n) / SR
rng = np.random.default_rng(1)
out = np.zeros(n)
def bruit(lo, hi, dur):
    b = rng.standard_normal(int(SR * dur)); return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), b)
def place(sig, debut, gain=1.0):
    i = int(debut * SR); j = min(n, i + len(sig)); out[i:j] += sig[:j - i] * gain
def env(m, a, r):
    x = np.linspace(0, 1, m); return np.minimum(1, x / max(a, 1e-4)) * np.clip((1 - x) / max(r, 1e-4), 0, 1)
# vent sur le toit (0–3.6 s)
v = bruit(200, 1200, 3.8); v *= (0.6 + 0.4 * np.sin(np.linspace(0, 9, len(v)))) * env(len(v), .3, .3); place(v, 0, .25)
# nappe grave
nap = np.sin(2 * np.pi * 55 * t) * .5 + np.sin(2 * np.pi * 82.4 * t) * .3
out += nap * np.clip(t / 2, 0, 1) * np.clip((9.0 - t) / .2, 0, 1) * .08
# whoosh d'entrée des cases
for d in (3.6, 4.05, 4.5):
    w = bruit(400, 5000, .35) * env(int(.35 * SR), .6, .4); place(w, d, .5)
# « ting » de l'œil qui s'ouvre
m = int(1.2 * SR); x = np.arange(m) / SR
place((np.sin(2 * np.pi * 2800 * x) + .5 * np.sin(2 * np.pi * 4200 * x)) * np.exp(-x * 5), 5.1, .25)
# grondement « ゴゴゴ » qui monte
g = bruit(30, 160, 2.7); g *= np.linspace(.2, 1, len(g)) * (1 + .5 * np.sin(np.linspace(0, 60, len(g)))); place(g, 6.4, .9)
# cri / montée
place(bruit(800, 6000, 1.2) * np.linspace(0, 1, int(1.2 * SR)) ** 2, 7.8, .35)
# impact « ドン!! »
m = int(1.8 * SR); x = np.arange(m) / SR
boom = np.sin(2 * np.pi * (90 * x - 30 * x * x)) * np.exp(-x * 2.5) + bruit(40, 3000, 1.8) * np.exp(-x * 6) * .8
place(boom, 9.0, 1.0)
# coup de pinceau du titre + accord final
place(bruit(1500, 8000, .4) * env(int(.4 * SR), .3, .6), 9.5, .45)
m = int(2.5 * SR); x = np.arange(m) / SR
acc = sum(np.sin(2 * np.pi * f * x) for f in (220, 277.2, 329.6, 440)) * np.exp(-x * 1.2) * env(m, .02, .3)
place(acc, 9.75, .12)
out = np.tanh(out * 1.4) * .9
wavfile.write(sys.argv[1], SR, (out * 32767).astype(np.int16))
