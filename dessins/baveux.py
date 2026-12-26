"""Trouve les voix abîmées par un étirement (son baveux, tremblant) ou finies par un claquement.
usage : /root/venvs/img/bin/python baveux.py <voix.wav> …        relief : écart entre les harmoniques et le creux qui les sépare (dB) ; attaque : netteté des débuts de syllabe ; au-dessous de 0,8 fois la médiane = à refaire"""
import sys, numpy as np
from hache import lire
def mesure(y):
    W = np.lib.stride_tricks.sliding_window_view(np.pad(y, 512), 1024)[::160] * np.hanning(1024); A = np.abs(np.fft.rfft(W, 2048, axis=1)); e = A[:, 13:256].sum(1); v = e > np.percentile(e, 95) * .15; D = 20 * np.log10(A[:, 13:256] + 1e-6)
    n = 41; P = np.lib.stride_tricks.sliding_window_view(D, n, axis=1); rel = np.median((P.max(2) - np.percentile(P, 15, axis=2)).mean(1)[v])
    w = np.lib.stride_tricks.sliding_window_view(np.pad(y, 64), 128)[::40] * np.hanning(128); B = np.log(np.abs(np.fft.rfft(w, axis=1)) + 1e-3); fl = np.maximum(0, B[2:] - B[:-2]).mean(1); s = np.sort(fl); att = s[int(len(s) * .97):].mean()
    r = np.sqrt(np.convolve(y ** 2, np.ones(80) / 80, "same")); g = r > r.max() * .1; k = np.flatnonzero(g); fin = 0
    if len(k): z = np.flatnonzero(np.diff(k) > 16000 * .2); fin = (len(y) - k[z[-1] + 1]) / 16000 if len(z) and k[-1] - k[z[-1] + 1] < 16000 * .06 else 0
    return rel, att, fin
if __name__ == "__main__":
    R = [(f, *mesure(lire(f))) for f in sys.argv[1:]]; mr, ma = np.median([r[1] for r in R]), np.median([r[2] for r in R])
    for f, r, a, z in sorted(R, key=lambda q: q[1] / mr + q[2] / ma): print(f"{f.split('/')[-1]:16s} relief {r:5.1f} ({r / mr:.2f})  attaque {a:.2f} ({a / ma:.2f}) {'<< claquement à ' + format(z, '.2f') + ' s de la fin' if z else ''}")
