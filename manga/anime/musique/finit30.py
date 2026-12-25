"""finit30.py DOSSIER nom[:fichier] … : interprétation -> thème prêt à mixer (stéréo resserrée pour téléphone, débuts doux relevés, niveau égal) dans themes/"""
import sys, soundfile as sf, numpy as np
from pathlib import Path
from scipy.signal import fftconvolve
ICI = Path(__file__).resolve().parent
for q in sys.argv[2:]:
    n, _, f = q.partition(':'); x, SR = sf.read(f'{sys.argv[1]}/{f or n + "_0.75_5"}.flac', always_2d=True); mid = x.mean(1); cote = (x[:, 0] - x[:, 1]) / 2 * .55; x = np.stack([mid + cote, mid - cote], 1)
    w = int(2.5 * SR); e = np.sqrt(np.maximum(fftconvolve(np.pad((x ** 2).mean(1), w, 'reflect'), np.hanning(w) / np.hanning(w).sum(), 'same')[w:-w], 0) + 1e-7); fin = int(4 * SR)
    g = (np.median(e) / np.maximum(e, .02)) ** (.5 if n in ('pluie', 'trente') or n.startswith('vent') else .25); g[-fin:] = np.minimum(g[-fin:], g[-fin]); x = x * g[:, None]
    x = x / np.quantile(np.abs(x), .9999) * .85; x = np.tanh(x * 1.05) * .88; sf.write(ICI / f'themes/{n}.flac', x, SR, subtype='PCM_16'); print(n, round(len(x) / SR, 1), 's, perte en mono', round(20 * np.log10(np.sqrt((x.mean(1) ** 2).mean() / (x ** 2).mean())), 1), 'dB')
