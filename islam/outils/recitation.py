#!/usr/bin/env python3
"""Versets récités par Aaqib Azeez (lecture Hafs) : vrais enregistrements, jamais une voix de synthèse.
Source : Wikimedia Commons, « Chapter N, … (Murattal) - Recitation of the Holy Qur'an », publié sous CC0 (domaine public) par Atcovi, qui s'en déclare l'auteur. Les passages coupés sont donc dans le dépôt : cours/recitations/.
Ajouter un passage : noter ses deux bornes dans PLACES (prises dans un vrai silence, avant et après le passage), puis python recitation.py sourate.mp3 096001-096005"""
import subprocess, sys
from pathlib import Path
import numpy as np
LECTEUR = "Aaqib Azeez"; D = Path(__file__).resolve().parents[1] / "cours/recitations"
# passage : début et fin, en secondes, dans le fichier de la sourate entière
PLACES = {"004103": (3608.5, 3640.9), "014027": (807.7, 832.0), "021025": (417.1, 439.6), "033040": (1180.3, 1206.9), "050016": (207.6, 224.3),
          "084007-084009": (53.2, 77.4), "001002-001007": (13.3, 58.2), "097001-097005": (7.4, 52.0), "113001-113005": (7.1, 38.4), "114001-114006": (6.3, 43.2),
          "096001-096005": (7.1, 37.3), "099007-099008": (51.2, 70.6), "099007": (51.2, 60.5), "112001-112004": (7.4, 25.1)}
def lire(f, hz): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ar", str(hz), "-ac", "1", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, np.float32)
def verset(code, _=None):
    f = D / f"{code}.flac"
    if not f.exists(): raise SystemExit(f"récitation à préparer : {code} (voir recitation.py)")
    return f
def couper(source, code):
    """On ne coupe que dans un vrai silence : au moins 20 dB sous la voix aux deux bornes, sinon le programme refuse."""
    d, f = PLACES[code]; l = f - d; x = lire(source, 16000)[int(d * 16000):int(f * 16000)]; db = lambda y: 20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-5); n = 1600
    voix = np.median([v for v in (db(x[i:i + 320]) for i in range(0, len(x) - 320, 320)) if v > -35])
    for nom, y in (("début", x[:n]), ("fin", x[-n:])):
        if db(y) > voix - 20: raise SystemExit(f"{code} : pas de silence au {nom}")
    D.mkdir(exist_ok=True); s = D / f"{code}.flac"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(d), "-t", str(l), "-i", str(source), "-af", f"afade=t=in:d=0.05,afade=t=out:st={l - .25}:d=0.25,loudnorm=I=-19:TP=-2", "-ar", "48000", "-ac", "1", "-sample_fmt", "s16", str(s)], check=True); return s
if __name__ == "__main__": print(couper(sys.argv[1], sys.argv[2]))
