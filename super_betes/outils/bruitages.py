"""Synthétise les bruitages de dessin animé de Super-Bêtes (aucun fichier externe, aucun crédit).

Usage : /root/venvs/cb/bin/python super_betes/outils/bruitages.py super_betes/anim/sons
Chaque son est un WAV mono 44,1 kHz normalisé.
"""
import os, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter

SR = 44100
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(3)
t_ = lambda d: np.arange(int(d * SR)) / SR
def env(n, a=.005, r=.1):
    e = np.ones(n); na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e
def filtre(x, f, kind="low", o=2):
    b, a = butter(o, np.array(f) / (SR / 2), btype=kind); return lfilter(b, a, x)
def bruit(d): return rng.standard_normal(int(d * SR))
def save(nom, x, gain=.85):
    x = x / (np.max(np.abs(x)) + 1e-9) * gain
    wavfile.write(os.path.join(out, nom + ".wav"), SR, (x * 32767).astype(np.int16)); print(nom, round(len(x) / SR, 2), "s")
def phase(f): return 2 * np.pi * np.cumsum(f) / SR

# klaxon de vélo « pouet-pouet » : poire en caoutchouc, son nasal
def pouet(d=.22, f0=430):
    t = t_(d); f = f0 * (1 + .04 * np.sin(2 * np.pi * 7 * t)) * (1 - .08 * t / d)
    x = np.sign(np.sin(phase(f))) * .6 + np.sin(2 * phase(f)) * .3
    return filtre(x, [300, 2600], "band") * env(len(t), .01, .05)
save("klaxon", np.concatenate([pouet(), np.zeros(int(.06 * SR)), pouet(.3, 400)]))
# pop
t = t_(.12); save("pop", np.sin(phase(900 * np.exp(-t * 30) + 200)) * np.exp(-t * 40))
# boing (ressort)
t = t_(.7); save("boing", np.sin(phase(220 + 90 * np.sin(2 * np.pi * 11 * t) * np.exp(-t * 4))) * np.exp(-t * 4))
# battement de cœur « boum-boum »
def coup(d=.18, f0=60):
    t = t_(d); return np.sin(phase(f0 * (1 + 1.5 * np.exp(-t * 30)))) * np.exp(-t * 18)
save("coeur", np.concatenate([coup(), np.zeros(int(.12 * SR)), coup(.2, 52) * .8, np.zeros(int(.5 * SR))]))
# crunch (croque)
x = np.concatenate([filtre(bruit(.03), 1800, "high") * np.exp(-t_(.03) * 80) * rng.uniform(.4, 1) for _ in range(9)])
save("crunch", x)
# gloup (avalé)
t = t_(.35); save("gloup", np.sin(phase(180 + 500 * (t / .35) ** 1.5)) * np.sin(np.pi * t / .35) ** 2)
# bulles
x = np.zeros(int(1.2 * SR))
for _ in range(14):
    d = rng.uniform(.04, .09); tt = t_(d); s = np.sin(phase(rng.uniform(500, 1400) * (1 + tt / d * 1.5))) * np.sin(np.pi * tt / d)
    i = int(rng.uniform(0, 1.1) * SR); x[i:i + len(s)] += s[:len(x) - i] * rng.uniform(.3, 1)
save("bulles", x)
# rembobinage de cassette « krrr-krrr »
t = t_(1.6); car = np.sin(phase(1200 + 900 * t / 1.6)) * .3 + filtre(bruit(1.6), [1500, 6000], "band") * .7
save("rembobinage", car * (.6 + .4 * np.sign(np.sin(2 * np.pi * 22 * t))) * env(len(t), .02, .15))
# whoosh
t = t_(.6); save("whoosh", filtre(bruit(.6), [300, 3000], "band") * np.sin(np.pi * t / .6) ** 2)
# tampon (coup sec)
t = t_(.25); save("tampon", (np.sin(phase(np.full(len(t), 90.))) + filtre(bruit(.25), 900) * .8) * np.exp(-t * 25))
# ding (carton)
t = t_(1.2); save("ding", sum(np.sin(2 * np.pi * f * t) * a for f, a in [(1318, 1), (2637, .4), (3950, .15)]) * np.exp(-t * 4))
# scintillement (confettis, givre)
x = np.zeros(int(1.5 * SR))
for _ in range(40):
    d = .15; tt = t_(d); s = np.sin(2 * np.pi * rng.uniform(2500, 6000) * tt) * np.exp(-tt * 30)
    i = int(rng.uniform(0, 1.3) * SR); x[i:i + len(s)] += s * rng.uniform(.2, 1)
save("scintille", x)
# craquement de glace (gel)
x = np.zeros(int(1.4 * SR))
for _ in range(60):
    d = rng.uniform(.005, .02); s = filtre(bruit(d), 2500, "high") * np.exp(-t_(d) * 200)
    i = int((rng.uniform(0, 1.3) ** .7) * SR); x[i:i + len(s)] += s * rng.uniform(.2, 1)
save("glace", x)
# accord majeur doux façon chœur / orgue (révélation, chœur d'anges)
def accord(freqs, d=2.4, vib=5):
    t = t_(d); x = sum(np.sin(phase(f * (1 + .004 * np.sin(2 * np.pi * vib * t + k)))) + .3 * np.sin(2 * phase(f)) for k, f in enumerate(freqs))
    return filtre(x, 2500) * env(len(t), .5, .9)
save("anges", accord([523.25, 659.25, 783.99, 1046.5]))
# fanfare (trois notes ascendantes cuivrées)
def cuivre(f, d):
    t = t_(d); x = sum(np.sin(k * phase(np.full(len(t), f))) / k for k in range(1, 8)); return filtre(x, 3500) * env(len(t), .02, .08)
save("fanfare", np.concatenate([cuivre(392, .16), cuivre(523.25, .16), cuivre(659.25, .16), cuivre(783.99, .7) + cuivre(523.25, .7) * .6]))
# disque qui ralentit (requin « au ralenti »)
t = t_(1.4); save("ralenti", sum(np.sin(phase(f * np.linspace(1, .35, len(t)))) for f in (110, 116.5)) * env(len(t), .02, .3))
# tension dramatique (grave qui monte, pour l'ouverture)
t = t_(3); save("tension", (np.sin(phase(55 + 20 * t / 3)) + .5 * np.sin(phase(82.5 + 30 * t / 3)) + .2 * filtre(bruit(3), 200)) * env(len(t), 1, .3))
# miroir qui se fissure
x = np.zeros(int(.8 * SR))
for _ in range(30):
    d = rng.uniform(.01, .05); tt = t_(d); s = np.sin(2 * np.pi * rng.uniform(3000, 7000) * tt) * np.exp(-tt * 60)
    i = int(rng.uniform(0, .6) * SR); x[i:i + len(s)] += s * rng.uniform(.3, 1)
save("fissure", x)
