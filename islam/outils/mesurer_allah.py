#!/usr/bin/env python3
"""Vérifie le « â » grave de اللَّه. Usage : python mesurer_allah.py son.flac début fin   (pip install praat-parselmouth)
F2 attendu : 1 050 à 1 300 Hz (Saad Al-Ghamidi : 1 150 à 1 250). Au-dessus de 1 450 Hz, on entend « allèh »."""
import sys, numpy as np, parselmouth
from fondre import lire, HZ
x = lire(sys.argv[1]).astype(float)[int(float(sys.argv[2]) * HZ):int(float(sys.argv[3]) * HZ)]; s = parselmouth.Sound(x, HZ); F = s.to_formant_burg(.01, 5, 5000); I = s.to_intensity(100, .01)
v = [(F.get_value_at_time(1, t), F.get_value_at_time(2, t), I.get_value(t)) for t in np.arange(.38, .85, .02) * s.duration]; m = max(i for *_, i in v if i == i)
f2 = np.median([b for a, b, i in v if a > 450 and i > m - 12]); print(round(f2), "Hz", "bon" if f2 < 1300 else "TROP CLAIR"); raise SystemExit(int(f2 >= 1300))
