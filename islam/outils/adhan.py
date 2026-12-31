#!/usr/bin/env python3
"""L'appel à la prière par Aaqib Azeez (domaine public, CC0) : deux takbîr au début comme dans la Risâla (chapitre 9), chaque attestation deux fois.
Son appel d'origine dit deux fois la ligne des deux takbîr : une est retirée. Coupes dans les silences seulement.
Second appel (iqâma) : les mêmes phrases, une fois chacune ; « قد قامت الصلاة », absent de l'appel, est dit par la voix arabe du cours.
Usage : python adhan.py adhan.mp3   -> cours/recitations/adhan.flac et iqama.flac ; affiche le début de chaque ligne"""
import sys
from pathlib import Path
import numpy as np
import timbre_arabe
from fondre import ecrire
from formules import HZ, lire, lente
I = Path(__file__).resolve().parents[1] / "cours"; R = I / "recitations"
LIGNES = [(.55, 5.6), (11.4, 27.2), (28.75, 46.2), (47.75, 59.5), (60.1, 70.9), (71.9, 85.2)]
niveau = lambda y: y * .09 / np.sqrt(np.mean(y[np.abs(y) > .1 * np.abs(y).max()] ** 2))
def coller(M, pause):
    y, d = [], []
    for z in M: z = z.copy(); n = int(.03 * HZ), int(.2 * HZ); z[:n[0]] *= np.linspace(0, 1, n[0]); z[-n[1]:] *= np.linspace(1, 0, n[1]) ** 1.5; d.append(round(sum(map(len, y)) / HZ, 2)); y += [z, np.zeros(int(pause * HZ), np.float32)]
    y = np.concatenate(y); return y * min(1, .95 / np.abs(y).max()), d
if __name__ == "__main__":
    x = niveau(lire(sys.argv[1])); y, d = coller([x[int(a * HZ):int(b * HZ)] for a, b in LIGNES], .4); ecrire(R / "adhan.flac", y); print("adhan", d, round(len(y) / HZ, 1))
    F = lambda n: lire(I / f"formules/adhan-{n}.flac"); y, d = coller([F("takbir"), F("s1"), F("s2"), F("salah"), F("falah"), lente(timbre_arabe.fichier("قَدْ قَامَتِ الصَّلَاةُ")), F("takbir"), F("la-ilaha")], .35); ecrire(R / "iqama.flac", y); print("iqama", d, round(len(y) / HZ, 1))
