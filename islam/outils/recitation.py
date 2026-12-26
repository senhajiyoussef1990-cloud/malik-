#!/usr/bin/env python3
"""Versets récités par Saad Al-Ghamidi : vrais enregistrements, jamais une voix de synthèse.
La sourate vient de mp3quran.net (bonne qualité) ; la place des versets est retrouvée grâce au verset seul d'everyayah.com.
Les sons restent hors du dépôt. Usage : python recitation.py dossier 096001-096005 …"""
import subprocess, sys
from pathlib import Path
import numpy as np
def lire(f, hz): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ar", str(hz), "-ac", "1", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, np.float32)
def prendre(url, f):
    if not f.exists(): subprocess.run(["curl", "-fsSL", "-m", "90", "-o", str(f), url], check=True)
def verset(code, dossier):
    """code : "096005" ou "096001-096005". On ne coupe que dans un vrai silence : si le récitateur enchaîne
    deux versets sans reprendre son souffle, le programme refuse et il faut prendre le passage entier."""
    dossier.mkdir(parents=True, exist_ok=True); sortie = dossier / f"{code}-v2.flac"
    if sortie.exists(): return sortie
    un, deux = code[:6], code[-6:]; s = dossier / f"sourate{un[:3]}.mp3"; hz = 8000
    prendre(f"https://server7.mp3quran.net/s_gmd/{un[:3]}.mp3", s); a = lire(s, hz); c2 = np.concatenate([[0], np.cumsum(a.astype(np.float64) ** 2)])
    def place(c):
        f = dossier / f"{c}.mp3"; prendre(f"https://everyayah.com/data/Ghamadi_40kbps/{c}.mp3", f)
        b = lire(f, hz); k = np.flatnonzero(np.abs(b) > .02); b = b[k[0]:k[-1]]; n = 1 << int(np.ceil(np.log2(len(a) + len(b))))
        r = np.fft.irfft(np.fft.rfft(a, n) * np.conj(np.fft.rfft(b, n)), n)[:len(a) - len(b)]
        r = r / np.sqrt(np.maximum(1e-9, (c2[len(b):] - c2[:-len(b)])[:len(r)] * (b @ b))); i = int(np.argmax(r))
        if r[i] < .8: raise SystemExit(f"{c} : passage introuvable")
        return i / hz, (i + len(b)) / hz
    pas = .02; h = int(pas * hz); e = np.array([20 * np.log10(np.sqrt((a[i:i + h] ** 2).mean()) + 1e-5) for i in range(0, len(a) - h, h)]); e = np.convolve(e, np.ones(5) / 5, "same")
    voix = np.median(e[e > -30])      # une vraie respiration est au moins 18 dB sous la voix
    def silence(x, y, ou):
        i, j = max(0, int(x / pas)), min(len(e), int(y / pas)); k = i + int(np.argmin(e[i:j])); print(f"{ou} : {k * pas:.2f} s, niveau {e[k]:.0f} dB")
        if e[k] > max(-36, voix - 18): raise SystemExit(f"{code} : pas de silence au {ou}, le récitateur enchaîne ; élargir le passage")
        return k * pas
    d = silence(place(un)[0] - 1, place(un)[0] + .15, "début"); f = silence(place(deux)[1] - .15, place(deux)[1] + 2.5, "fin"); l = f - d
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(d), "-t", str(l), "-i", str(s), "-af", f"afade=t=in:d=0.05,afade=t=out:st={l - .25}:d=0.25,loudnorm=I=-19:TP=-2", "-ar", "48000", "-ac", "1", str(sortie)], check=True)
    print(code, "durée", round(l, 2)); return sortie
if __name__ == "__main__":
    for c in sys.argv[2:]: print(verset(c, Path(sys.argv[1])))
