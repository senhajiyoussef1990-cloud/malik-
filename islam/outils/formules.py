#!/usr/bin/env python3
"""Formules de la foi dites par de vrais lecteurs, à la place de la voix de synthèse.
Comme les récitations, ces sons restent hors du dépôt : ils sont pris sur archive.org et glissés au montage.
Chaque extrait est une phrase entière, prise entre deux respirations ; on garde la fin naturelle du son."""
import json, re, shutil, subprocess
import numpy as np
from fondre import lire, ecrire, HZ, AR
H, C = "HisnulMuslimAudio_201510/n{}", "Shahadah/Shahadah.ogg"     # recueil Hisn al-Mouslim (lecteur non nommé) ; shahada seule (lecteur non nommé)
S1, S2 = "اشهد ان لا اله الا الله", "واشهد ان محمدا رسول الله"
FORMULES = {S1: (C, .3, 3.55, .1, 0, 1, 0), S2: (C, 3.7, 6.93, .1, 0, 1, 0), S1 + " " + S2: (C, .3, 6.93, .1, 0, 1, 0),
            "لا اله الا الله": (H.format("245.mp3"), 1.86, 4.7, .4, 0, 1, 0), "بسم الله": (H.format("10.mp3"), .08, 1.96, .4, 0, 1, 0),
            "يرحمك الله": (H.format("182.mp3"), 1.92, 3.95, .4, 0, 1, 0), "استغفرك واتوب اليك": (H.format("190.mp3"), 6.2, 8.58, .3, 0, 1, 0),
            S1 + " وحده لا شريك له واشهد ان محمدا عبده ورسوله": (H.format("13.mp3"), .06, 8.62, .4, 0, 1, 0),
            "اللهم اجعلني من التوابين واجعلني من المتطهرين": (H.format("14.mp3"), .06, 5.68, .4, 0, 1, 0)}
# fichier, début, fin, fondu de sortie ; puis montée douce du volume (de, à, dB) : le lecteur baisse la voix sur le dernier mot
nu = lambda s: re.sub(r"[^\u0621-\u064a ]", "", re.sub("[أإآٱ]", "ا", s).replace("ى", "ي")).strip()
def extrait(cle, dossier):
    n, d, f, fondu, m0, m1, db = FORMULES[cle]; dossier.mkdir(parents=True, exist_ok=True); p = dossier / n.replace("/", "-")
    if not p.exists(): subprocess.run(["curl", "-fsSL", "--retry", "3", "-m", "60", "-o", str(p), "https://archive.org/download/" + n], check=True)
    x = lire(p)[int(d * HZ):int(f * HZ)].copy(); x *= 10 ** (np.interp(np.arange(len(x)) / HZ, [m0, m1], [0, db]) / 20); x *= .09 / np.sqrt(np.mean(x[np.abs(x) > .1 * np.abs(x).max()] ** 2)); a, b = int(.02 * HZ), int(fondu * HZ)
    x[:a] *= np.linspace(0, 1, a); x[-b:] *= np.linspace(1, 0, b) ** 2; return x
def humaines(voix, dossier, tmp):
    """Copie de la voix, où chaque formule connue est dite par le lecteur."""
    S = json.loads((voix / "voix.json").read_text()); fait = 0; shutil.copytree(voix, tmp, dirs_exist_ok=True)
    for s in S:
        g = []
        for m in s["mots"]:
            a = bool(AR.search(m["mot"])); g[-1][1].append(m) if g and g[-1][0] == a else g.append((a, [m]))
        cles = [nu(" ".join(m["mot"] for m in l)) if a else None for a, l in g]
        if not any(c in FORMULES for c in cles): continue
        x = lire(voix / f"{s['id']}.flac"); C = s.get("coupes") or [[g[0][0], 0, len(x)]]; y, t, mots, coupes = [], 0, [], []
        for (a, d, f), (_, l), c in zip(C, g, cles, strict=True):
            if y: y.append(np.zeros(int(.3 * HZ), np.float32)); t += len(y[-1])
            z = extrait(c, dossier) if c in FORMULES else x[d:f]; k = len(z) / HZ * .75
            mots += [dict(m, t=round(t / HZ + (k * i / len(l) if c in FORMULES else m["t"] - d / HZ), 3)) for i, m in enumerate(l)]
            y.append(z); coupes.append([a, t, t + len(z)]); t += len(z); fait += c in FORMULES
        x = np.concatenate(y); ecrire(tmp / f"{s['id']}.flac", x); s.update(humain=[k for k, c in enumerate(cles) if c in FORMULES], mots=mots, coupes=coupes, duree=round(len(x) / HZ, 3))
    (tmp / "voix.json").write_text(json.dumps(S, ensure_ascii=False)); print(fait, "formules dites par un vrai lecteur"); return tmp
