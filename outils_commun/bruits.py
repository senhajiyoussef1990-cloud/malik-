"""Petits bruitages faits maison (libres) : sfx_toc (on frappe à la porte), sfx_vibre (téléphone), sfx_piece (pièce), sfx_porte (porte qui grince et s'ouvre), sfx_cles. usage : /root/venvs/img/bin/python bruits.py"""
import numpy as np, wave, os
from scipy.signal import butter, lfilter
D = os.path.dirname(os.path.abspath(__file__)); SR = 48000; g = np.random.default_rng(4)
t = lambda d: np.arange(int(SR * d)) / SR
def ecrit(n, x, p=.8): x = x / np.abs(x).max() * p; w = wave.open(f"{D}/sfx_{n}.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes()); w.close(); print(n, round(len(x) / SR, 2))
def bande(x, a, b): B, A = butter(2, [a / SR * 2, b / SR * 2], "band"); return lfilter(B, A, x)
def coup(f=150): u = t(.22); return (np.sin(2 * np.pi * f * u) * np.exp(-u * 34) + .5 * np.sin(2 * np.pi * f * 2.7 * u) * np.exp(-u * 60) + .6 * bande(g.normal(0, 1, len(u)), 300, 1800) * np.exp(-u * 90))
def pose(L, d): x = np.zeros(int(SR * d)); [x.__setitem__(slice(int(a * SR), int(a * SR) + len(s)), x[int(a * SR):int(a * SR) + len(s)] + s * v) for a, s, v in L]; return x
ecrit("toc", pose([(0, coup(150), 1), (.2, coup(158), .85), (.4, coup(146), 1)], .8))
u = t(.42); v = np.sin(2 * np.pi * 172 * u) * (1 + .5 * np.sin(2 * np.pi * 31 * u)) + .4 * np.sin(2 * np.pi * 344 * u) + .15 * g.normal(0, 1, len(u)); v = bande(v, 120, 1500) * np.minimum(1, np.minimum(u / .02, (.42 - u) / .04)); ecrit("vibre", pose([(0, v, 1), (.56, v, 1)], 1.02), .6)
u = t(.55); ecrit("piece", sum(a * np.sin(2 * np.pi * f * u) * np.exp(-u * k) for f, a, k in ((3120, 1, 9), (4710, .7, 12), (6890, .4, 18), (2050, .3, 14))) * np.minimum(1, u / .002), .5)
u = t(.75); f = 240 + 170 * u + 26 * np.sin(2 * np.pi * 7 * u); s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (.6 + .4 * np.sin(2 * np.pi * 23 * u)); ecrit("porte", bande(s, 500, 2600) * np.sin(np.pi * np.clip(u / .75, 0, 1)) ** .7, .4)
