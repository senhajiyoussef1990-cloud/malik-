"""L'appel à la prière par un seul muezzin : deux takbîr au début comme dans la Risâla (chapitre 9), chaque attestation deux fois.
Les phrases sont celles d'un vrai muezzin (formules.MU) ; son appel d'origine a quatre takbîr au début et un autre ordre. Coupes dans les silences seulement.
Le son reste hors du dépôt. Second appel (iqâma) : un seul lecteur, sans coupe, sauf « قد قامت الصلاة » qu'il dit deux fois et le livre une seule.
Usage : python adhan.py dossier   -> dossier/adhan-v2.flac et iqama-v2.flac ; affiche le début de chaque ligne"""
import subprocess, sys
from pathlib import Path
import numpy as np
from formules import MU, IQ, HZ, lire
from fondre import ecrire
P = dict(T=(.7, 5.4), A=(18.9, 30.6), B=(31.3, 45.8), C=(46.4, 60.4), D=(60.7, 75), H=(75.2, 85.4), I=(85.6, 109), F=(109.1, 117.8), G=(117.9, 138), Z=(138.1, 160))
LIGNES = [("T", 0), ("AB", 0), ("CD", 0), ("HI", 0), ("FG", 0), ("Z", 0)]     # chaque attestation deux fois, comme le muezzin ; la reprise du livre est expliquée, pas jouée (choix du propriétaire)
def fabriquer(dossier):
    x = lire(dossier / MU.replace("/", "-")); y, debuts = [], []
    for l, db in LIGNES:
        debuts.append(round(sum(map(len, y)) / HZ, 2))
        for k in l:
            a, b = P[k]; z = x[int(a * HZ):int(b * HZ)].copy() * 10 ** (db / 20); n = int(.05 * HZ), int(.4 * HZ); z[:n[0]] *= np.linspace(0, 1, n[0]); z[-n[1]:] *= np.linspace(1, 0, n[1]) ** 2; y.append(z)
    y = np.concatenate(y); y *= .09 / np.sqrt(np.mean(y[np.abs(y) > .1 * np.abs(y).max()] ** 2)); y *= min(1, .95 / np.abs(y).max()); ecrire(dossier / "adhan-v2.flac", y); return debuts, len(y) / HZ
def iqama(dossier):
    p = dossier / IQ.replace("/", "-")
    if not p.exists(): subprocess.run(["curl", "-fsSL", "--retry", "3", "-m", "60", "-o", str(p), "https://archive.org/download/" + IQ], check=True)
    x = lire(p); m = []
    for a, b in ((.45, 27), (30.79, 49.6)): z = x[int(a * HZ):int(b * HZ)].copy(); n = int(.01 * HZ), int(.3 * HZ); z[:n[0]] *= np.linspace(0, 1, n[0]); z[-n[1]:] *= np.linspace(1, 0, n[1]); m.append(z)
    y = np.concatenate(m); y *= .09 / np.sqrt(np.mean(y[np.abs(y) > .1 * np.abs(y).max()] ** 2)); y *= min(1, .95 / np.abs(y).max()); ecrire(dossier / "iqama-v2.flac", y); return len(y) / HZ
if __name__ == "__main__": print(*fabriquer(Path(sys.argv[1])), iqama(Path(sys.argv[1])))
