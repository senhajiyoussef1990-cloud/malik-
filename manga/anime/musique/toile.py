"""Thème de Maëlle (saison 2) : arpège hypnotique de boîte à musique et synthé, nappe douce, cœur qui bat. toile.py -> themes/toile.flac"""
import numpy as np, soundfile as sf
from pathlib import Path
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; BPM = 96; T = 60 / BPM; MES = 4 * T; NB = 24; N = int((NB * MES + 4) * SR); rng = np.random.default_rng(26)
hz = lambda m: 440 * 2 ** ((m - 69) / 12); Z = lambda: np.zeros((N, 2)); lp = lambda x, f, o=2: sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x, axis=0); hp = lambda x, f: sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x, axis=0)
def pose(b, s, t, g=1., pan=.5):
    i = int(t * SR); s = s[:max(0, N - i)]; b[i:i + len(s)] += s[:, None] * g * np.array([np.cos(pan * np.pi / 2), np.sin(pan * np.pi / 2)]) * 1.41
def boite(m, d=1.6):   # lamelle de boîte à musique
    x = np.arange(int(d * SR)) / SR; f = hz(m); return (np.sin(2 * np.pi * f * x + .8 * np.exp(-x * 9) * np.sin(2 * np.pi * f * 3.01 * x)) * np.exp(-x * 3.2) + .25 * np.sin(2 * np.pi * f * 5.4 * x) * np.exp(-x * 14)) * np.minimum(1, x / .002)
def pince(m, clair, d=.5):   # synthé pincé ; « clair » = ouverture du filtre
    x = np.arange(int(d * SR)) / SR; f = hz(m); s = sum(np.sin(2 * np.pi * f * k * x) / k * np.exp(-x * (5 + k * (7 - 5 * clair))) for k in range(1, 9)); return s * np.minimum(1, x / .003) * np.minimum(1, (d - x) / .03)
def nappe(ms, d):   # voix lointaines : dents de scie désaccordées très filtrées
    x = np.arange(int(d * SR)) / SR; s = np.zeros((len(x), 2))
    for m in ms:
        for c in (0, 1):
            for u in (-.07, .03, .08): s[:, c] += 2 * ((hz(m + u * (1 if c else -1)) * x + rng.random()) % 1) - 1
    s = lp(lp(s, 900), 1400) * (.85 + .15 * np.sin(2 * np.pi * .2 * x))[:, None]; e = np.minimum(1, np.minimum(x / 1.1, (d - x) / 1.1))[:, None]; return s * e / len(ms)
AC = [[50, 57, 62, 65, 69], [46, 53, 58, 62, 65], [43, 50, 58, 62, 67], [45, 52, 57, 61, 64]]   # ré m, si b, sol m, la
MO = [0, 2, 3, 4, 3, 2, 4, 3, 0, 2, 3, 4, 3, 4, 2, 3]; CH = {0: [(0, 81), (1.5, 77), (3, 76)], 1: [(0, 77), (2.5, 74)], 2: [(0, 79), (1.5, 74), (3, 70)], 3: [(0, 76), (2, 73), (3.5, 69)]}
arp, clo, nap, bas, bat = Z(), Z(), Z(), Z(), Z()
for b in range(NB):
    a = AC[b % 4]; t0 = b * MES; ouv = .25 + .65 * (.5 - .5 * np.cos(2 * np.pi * b / 12))
    for i, q in enumerate(MO): pose(arp, pince(a[q] + 12, ouv), t0 + i * T / 4 + rng.uniform(0, .004), (.9 if i % 4 == 0 else .6), .3 + .4 * (i % 2))
    if b >= 1:
        for q, m in CH[b % 4]: pose(clo, boite(m + (12 if b % 8 > 5 else 0)), t0 + q * T, .5, .5 + .15 * np.sin(b + q))
    s = nappe([m for m in a[1:4]], MES + 1.6); i = int(max(0, t0 - .5) * SR); s = s[:N - i]; nap[i:i + len(s)] += s
    x = np.arange(int(MES * SR)) / SR; pose(bas, np.tanh(1.5 * np.sin(2 * np.pi * hz(a[0] - 12) * x)) * np.minimum(1, np.minimum(x / .05, (MES - x) / .2)) * (.75 + .25 * np.cos(2 * np.pi * x / T / 2) ** 2), t0)
    for q, g in ((0, 1), (.42, .65), (2, 1), (2.42, .65)): x = np.arange(int(.4 * SR)) / SR; pose(bat, np.sin(2 * np.pi * (46 * x + 30 * (1 - np.exp(-x * 26)) / 26)) * np.exp(-x * 13), t0 + q * T, g)
def echo(x, d, r=.42, n=5):   # écho qui passe de gauche à droite
    y = x.copy(); z = x
    for k in range(1, n + 1): q = int(d * SR); z = lp(np.pad(z, ((q, 0), (0, 0)))[:N, ::-1], 4200, 1) * r; y += z
    return y
w = np.arange(int(2.8 * SR)) / SR; ir = hp(lp(rng.standard_normal((len(w), 2)) * np.exp(-w * 2.3)[:, None], 5500), 220); ir /= np.sqrt((ir ** 2).sum(0)); rev = lambda x, g: x + g * np.stack([fftconvolve(x[:, c], ir[:, c])[:N] for c in (0, 1)], 1)
r = lambda x: x / (np.sqrt(np.mean(x ** 2)) + 1e-9)
m = r(rev(echo(hp(arp, 160), T * .75), .3)) * .5 + r(rev(echo(clo, T * 1.5, .35, 3), .6)) * .42 + r(rev(nap, .4)) * .42 + r(bas) * .36 + r(bat) * .30
m = hp(m, 28); m = np.tanh(m / np.abs(m).max() * 1.6) * .8; m = m[:int(NB * MES * SR)]; m[-SR:] *= np.linspace(1, 0, SR)[:, None]
sf.write(Path(__file__).parent / 'themes/toile.flac', m, SR); E = np.abs(np.fft.rfft(m.mean(1))) ** 2; f = np.fft.rfftfreq(len(m), 1 / SR); print('toile', round(len(m) / SR, 1), 's', {k: round(100 * E[(f >= a) & (f < b)].sum() / E.sum()) for k, a, b in (('grave', 0, 200), ('bas-médium', 200, 800), ('médium', 800, 3000), ('aigu', 3000, 20000))}, 'crête', round(float(np.abs(m).max()), 2))
