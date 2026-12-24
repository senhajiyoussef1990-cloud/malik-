"""Bruitages fabriqués ici : éboulement, plouf, goutte. usage : python bruits_neufs.py"""
import os, wave, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); F = 48000; g = np.random.default_rng(5)
def passe_bas(x, fc): a = np.exp(-2 * np.pi * np.asarray(fc) / F); a = np.broadcast_to(a, x.shape); y = np.zeros_like(x); s = 0.; [y.__setitem__(i, s := (1 - a[i]) * x[i] + a[i] * s) for i in range(len(x))]; return y
def ecris(n, x):
    x = x / np.abs(x).max() * .85; w = wave.open(f"{D}/sfx_{n}.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(F); w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close(); print(n, len(x) / F, "s")
t = np.arange(int(1.25 * F)) / F; x = passe_bas(g.normal(0, 1, len(t)), 240) * 3 * np.exp(-2.2 * t)          # grondement
for i in range(16):                                                      # pierres qui tombent
    a = int((.03 + .055 * i + g.uniform(0, .03)) * F); n = int(.16 * F); u = np.arange(n) / F
    if a + n < len(x): x[a:a + n] += (np.sin(2 * np.pi * g.uniform(70, 150) * u) * .8 + passe_bas(g.normal(0, 1, n), 900) * 1.2) * np.exp(-u * 30) * g.uniform(.4, 1)
ecris("eboule", x * np.minimum(1, (t[-1] - t) / .2))
t = np.arange(int(.9 * F)) / F; b = g.normal(0, 1, len(t)); x = passe_bas(b, 500 + 2600 * np.exp(-6 * t)) * np.exp(-5 * t) * np.minimum(1, t / .012)
for i in range(7): a = int((.16 + .075 * i + g.uniform(0, .03)) * F); n = int(.06 * F); u = np.arange(n) / F; x[a:a + n] += .16 * np.sin(2 * np.pi * (g.uniform(380, 700) + 2800 * u) * u) * np.exp(-u * 45)       # bulles
ecris("plouf", x)
