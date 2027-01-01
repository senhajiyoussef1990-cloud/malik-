#!/usr/bin/env python3
"""Formules dites par de vraies voix, toutes sous licence libre (détails et crédits : cours/formules/LISEZ-MOI.md). Les sons coupés sont dans le dépôt : cours/formules/.
Refaire les coupes : python formules_libres.py dossier-des-sources (OD-NNN.mp3 d'OpenDua, adhan.mp3 d'Aaqib Azeez, Shahadah.ogg d'iSurrender)."""
import subprocess, sys
from pathlib import Path
import numpy as np
D = Path(__file__).resolve().parents[1] / "cours/formules"; HZ = 24000
JUMAH, AZEEZ, ISUR = "OpenDua", "Azeez", "iSurrender"
# nom : (voix, [(fichier, début, fin)...]) ; plusieurs morceaux = même lecteur, mots entiers seulement
COUPES = {
 "bismillah": (JUMAH, [("OD-009", 0, 2.28)]), "la-ilaha": (JUMAH, [("OD-245", 0, 4.6)]), "yarhamuka": (JUMAH, [("OD-188-2", 0, 2.95)]),
 "astaghfiruka": (JUMAH, [("OD-015", 12.56, 16.85)]), "shahada-longue": (JUMAH, [("OD-013", .16, 19.18)]), "tawwabin": (JUMAH, [("OD-014", 0, 12.85)]),
 "shahada": (ISUR, [("Shahadah", .3, 6.93)]), "shahada-1": (ISUR, [("Shahadah", .3, 3.55)]), "shahada-2": (ISUR, [("Shahadah", 3.7, 6.93)]), "shahada-2-sans-wa": (ISUR, [("Shahadah", 3.98, 6.93)]),
 "takbir": (JUMAH, [("OD-241", 0, 1.86)]), "samia": (JUMAH, [("OD-038", 0, 4.1)]), "rabbana": (JUMAH, [("OD-118", 24.65, 26.09), ("OD-039", .06, 2.86)]),
 "salam-prophete": (JUMAH, [("OD-052", 9.06, 24.5)]), "qunut-2": (JUMAH, [("OD-118", 0, 15.38)]),
 "salli": (JUMAH, [("OD-053", .16, 13.12)]), "rabbana-atina": (JUMAH, [("OD-235", 0, 14.5)]), "subhana-rabbi-bihamdih": (JUMAH, [("OD-033", 0, 1.88), ("OD-259", 2.08, 5.25)]),
 "subhanallah": (JUMAH, [("OD-069", .1, 3.3)]), "hamdulillah": (JUMAH, [("OD-188-1", 0, 2.36)]), "tahlil": (JUMAH, [("OD-067", 0, 17.82)]),
 "talbiya": (JUMAH, [("OD-233", 0, 20.3)]), "talbiya-1": (JUMAH, [("OD-233", 0, 10.72)]), "talbiya-2": (JUMAH, [("OD-233", 10.9, 20.3)]), "ayibun": (JUMAH, [("OD-207-2", 0, 18.3)]),
 "bismillah-akbar": (JUMAH, [("OD-246", 0, 3.85)]), "in-sha-allah": (JUMAH, [("OD-147", 2.28, 6.55)]),
 "adilla": (JUMAH, [("OD-017", 0, 18.12)]), "kalimat": (JUMAH, [("OD-097", 0, 8.64)]), "yahdikum": (JUMAH, [("OD-188-3", 0, 4.84)]),
 "ighfir-lahu": (JUMAH, [("OD-156", .2, 4.96)]), "abdilhu": (JUMAH, [("OD-156", 31.42, 41.3)]), "hayyina": (JUMAH, [("OD-157", .14, 6.5)]), "saghirina": (JUMAH, [("OD-157", 11.42, 20.86)]),
 "salam": (JUMAH, [("OD-165", .26, 1.70)]),
 "adhan-takbir": (AZEEZ, [("adhan", .55, 5.45)]), "adhan-s1": (AZEEZ, [("adhan", 11.4, 18.75)]), "adhan-s2": (AZEEZ, [("adhan", 28.75, 37.1)]), "adhan-salah": (AZEEZ, [("adhan", 47.75, 52.8)]),
 "adhan-falah": (AZEEZ, [("adhan", 60.1, 64.8)]), "adhan-la-ilaha": (AZEEZ, [("adhan", 77.5, 84.6)])}
def lire(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ar", str(HZ), "-ac", "1", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, np.float32)
def couper(src, nom):
    voix, M = COUPES[nom]; y = []
    for i, (f, a, b) in enumerate(M):
        x = lire(next(src.glob(f + ".*"))); x = x[int(a * HZ):int(b * HZ)].copy(); x *= .09 / np.sqrt(np.mean(x[np.abs(x) > .1 * np.abs(x).max()] ** 2)); x *= min(1, .95 / np.abs(x).max())
        n, m = int(.02 * HZ), int((.05 if i + 1 < len(M) or b - a < 1.6 or nom == "qunut-2" else .15) * HZ); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m) ** 1.5; y += [x] + ([np.zeros(int(.05 * HZ), np.float32)] if i + 1 < len(M) and nom == "rabbana" else [])
    D.mkdir(exist_ok=True); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(HZ), "-ac", "1", "-i", "-", "-sample_fmt", "s16", str(D / f"{nom}.flac")], input=np.concatenate(y).tobytes(), check=True)
if __name__ == "__main__":
    for n in sys.argv[2:] or COUPES: couper(Path(sys.argv[1]), n)
