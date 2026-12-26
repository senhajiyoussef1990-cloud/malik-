#!/usr/bin/env python3
"""Versets récités par Saad Al-Ghamidi : vrais enregistrements, jamais une voix de synthèse.
La sourate vient de mp3quran.net (bonne qualité) ; le découpage est retrouvé grâce au verset seul d'everyayah.com.
Les sons restent hors du dépôt. Usage : python recitation.py dossier 096001 096005 …"""
import subprocess, sys
from pathlib import Path
import numpy as np
def lire(f, hz): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ar", str(hz), "-ac", "1", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, np.float32)
def prendre(url, f):
    if not f.exists(): subprocess.run(["curl", "-fsSL", "-m", "90", "-o", str(f), url], check=True)
def verset(code, dossier):
    dossier.mkdir(parents=True, exist_ok=True); sortie = dossier / f"{code}.flac"
    if sortie.exists(): return sortie
    s, v = dossier / f"sourate{code[:3]}.mp3", dossier / f"{code}.mp3"
    prendre(f"https://server7.mp3quran.net/s_gmd/{code[:3]}.mp3", s); prendre(f"https://everyayah.com/data/Ghamadi_40kbps/{code}.mp3", v)
    hz = 8000; a, b = lire(s, hz), lire(v, hz); f = np.flatnonzero(np.abs(b) > .02); b = b[f[0]:f[-1]]
    n = 1 << int(np.ceil(np.log2(len(a) + len(b)))); c = np.fft.irfft(np.fft.rfft(a, n) * np.conj(np.fft.rfft(b, n)), n)[:len(a) - len(b)]
    e = np.sqrt(np.maximum(1e-9, np.convolve(a * a, np.ones(len(b)), "valid")[:len(c)] * (b @ b))); r = c / e; i = int(np.argmax(r))
    print(code, "trouvé à", round(i / hz, 2), "s, durée", round(len(b) / hz, 2), "ressemblance", round(float(r[i]), 3))
    if r[i] < .8: raise SystemExit(f"{code} : découpage incertain, à vérifier")
    d, l = max(0, i / hz - .12), len(b) / hz + .3
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(d), "-t", str(l), "-i", str(s), "-af", f"afade=t=in:d=0.06,afade=t=out:st={l - .15}:d=0.15,loudnorm=I=-19:TP=-2", "-ar", "48000", "-ac", "1", str(sortie)], check=True)
    return sortie
if __name__ == "__main__":
    for c in sys.argv[2:]: print(verset(c, Path(sys.argv[1])))
