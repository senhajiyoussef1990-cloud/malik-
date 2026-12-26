#!/usr/bin/env python3
"""Formules de la foi dites par un vrai lecteur (Hamad Al-Duraihim, recueil Hisn al-Mouslim), à la place de la voix de synthèse.
Comme les récitations, ces sons restent hors du dépôt : ils sont pris sur archive.org et glissés au montage.
Chaque extrait est une phrase entière, prise entre deux respirations ; on garde la fin naturelle du son."""
import json, re, shutil, subprocess
import numpy as np
from fondre import lire, ecrire, HZ, AR
SOURCE = "https://archive.org/download/mp3-smart-muzakir/{}.mp3"
FORMULES = {"لا اله الا الله": (245, 3.86, 8.05, .9, 1.3, 2.5, 7), "صلي الله عليه وسلم": (250, .66, 3.3, .7, .2, 1.2, 1),
            "اشهد ان لا اله الا الله واشهد ان محمدا عبده ورسوله": (52, 25.15, 33.28, .5, 0, 1, 0),
            "اشهد ان لا اله الا الله": (52, 25.15, 28.98, .5, 0, 1, 0), "واشهد ان محمدا عبده ورسوله": (52, 28.95, 33.28, .5, 0, 1, 0),
            "بسم الله": (178, 6.94, 8.6, .6, .4, .75, 9), "يرحمك الله": (188, 11.48, 13.9, .7, 1.1, 1.6, 8),
            "اشهد ان لا اله الا الله وحده لا شريك له واشهد ان محمدا عبده ورسوله": (13, 7.22, 17.16, .3, 0, 1, 0),
            "اللهم اجعلني من التوابين واجعلني من المتطهرين": (14, 1.1, 7.0, .5, 0, 1, 0),
            "استغفرك واتوب اليك": (15, 8.3, 11.7, .5, 0, 1, 0)}
# fichier, début, fin, fondu de sortie ; puis montée douce du volume (de, à, dB) : le lecteur baisse la voix sur le dernier mot
nu = lambda s: re.sub(r"[^\u0621-\u064a ]", "", re.sub("[أإآٱ]", "ا", s).replace("ى", "ي")).strip()
def extrait(cle, dossier):
    n, d, f, fondu, m0, m1, db = FORMULES[cle]; dossier.mkdir(parents=True, exist_ok=True); p = dossier / f"formule{n}.mp3"
    if not p.exists(): subprocess.run(["curl", "-fsSL", "--retry", "3", "-m", "60", "-o", str(p), SOURCE.format(n)], check=True)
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
