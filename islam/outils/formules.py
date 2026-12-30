#!/usr/bin/env python3
"""Formules de la foi dites par de vrais lecteurs, à la place de la voix de synthèse.
Comme les récitations, ces sons restent hors du dépôt : ils sont pris sur archive.org et glissés au montage.
Chaque extrait est une phrase entière, prise entre deux respirations ; on garde la fin naturelle du son."""
import json, re, shutil, subprocess
from pathlib import Path
import numpy as np
import arabe, timbre_arabe
from fondre import lire, ecrire, HZ, AR
H, C = "HisnulMuslimAudio_201510/n{}", "Shahadah/Shahadah.ogg"     # recueil Hisn al-Mouslim (lecteur non nommé) ; shahada seule (lecteur non nommé)
S1, S2 = "اشهد ان لا اله الا الله", "واشهد ان محمدا رسول الله"
SALAM = "youtube.com-FsNclDLvupu"      # cours/sons/salam.flac : début de la vidéo youtube.com/watch?v=FsNclDLvupu, licence CC BY
MU = "audio-cutter-best-adhan-mohamed-tarek-i-mosquee-hassan-ii-maroc-creative-abde/AudioCutter_BEST%20ADHAN%20-%20Mohamed%20Tarek%20I%20Mosqu%C3%A9e%20Hassan%20II%20Maroc%20Cr%C3%A9ative_%20%23Abde.mp3"                # muezzin de Casablanca : ses phrases, voir adhan.py
FORMULES = {"الله اكبر الله اكبر": (MU, .7, 5, .3, 0, 1, 0), S2[1:]: (C, 3.98, 6.93, .1, 0, 1, 0), "السلام عليكم ورحمة الله وبركاته": (SALAM, 0, 9, .15, 0, 1, 0), S1: (C, .3, 3.55, .1, 0, 1, 0), S2: (C, 3.7, 6.93, .1, 0, 1, 0), S1 + " " + S2: (C, .3, 6.93, .1, 0, 1, 0),
            "لا اله الا الله": (H.format("245.mp3"), 1.86, 4.7, .4, 0, 1, 0), "بسم الله": (H.format("10.mp3"), .08, 1.96, .4, 0, 1, 0),
            "يرحمك الله": (H.format("182.mp3"), 1.92, 3.95, .4, 0, 1, 0), "استغفرك واتوب اليك": (H.format("190.mp3"), 6.2, 8.58, .3, 0, 1, 0),
            S1 + " وحده لا شريك له واشهد ان محمدا عبده ورسوله": (H.format("13.mp3"), .06, 8.62, .4, 0, 1, 0),
            "اللهم اجعلني من التوابين واجعلني من المتطهرين": (H.format("14.mp3"), .06, 5.68, .4, 0, 1, 0)}
IQ = "iqamah-ust-baihaqie-al-arief/Iqamah%20Ust%20Baihaqie%20Al-Arief%20.mp3"     # second appel complet, un seul lecteur, voir adhan.py
# Leçon 10 : toute l'explication de l'appel est faite avec le même muezzin, phrases entières prises entre deux silences
PAR_LECON = {"lecon10": {S1: (MU, 18.9, 30.6, .4, 0, 1, 0), S2[1:]: (MU, 46.4, 60.4, .4, 0, 1, 0), "حي علي الصلاة": (MU, 75.2, 85.4, .4, 0, 1, 0), "حي علي الفلاح": (MU, 109.1, 117.8, .4, 0, 1, 0),
                         "لا اله الا الله": (MU, 145.97, 159, .4, 0, 1, 0), "قد قامت الصلاة": (IQ, 30.79, 35.4, .3, 0, 1, 0)}}
# fichier, début, fin, fondu de sortie ; puis montée douce du volume (de, à, dB) : le lecteur baisse la voix sur le dernier mot
nu = lambda s: re.sub(r"[^\u0621-\u064a ]", "", re.sub("[أإآٱ]", "ا", s).replace("ى", "ي")).strip()
def extrait(cle, dossier, table=FORMULES):
    n, d, f, fondu, m0, m1, db = table[cle]; dossier.mkdir(parents=True, exist_ok=True); p = dossier / n.replace("/", "-")
    if n == SALAM: p = Path(__file__).resolve().parents[1] / "cours/sons/salam.flac"
    if not p.exists(): subprocess.run(["curl", "-fsSL", "--retry", "3", "-m", "60", "-o", str(p), "https://archive.org/download/" + n], check=True)
    x = lire(p)[int(d * HZ):int(f * HZ)].copy(); x *= 10 ** (np.interp(np.arange(len(x)) / HZ, [m0, m1], [0, db]) / 20); x *= .09 / np.sqrt(np.mean(x[np.abs(x) > .1 * np.abs(x).max()] ** 2)); a, b = int(.02 * HZ), int(fondu * HZ)
    x[:a] *= np.linspace(0, 1, a); x[-b:] *= np.linspace(1, 0, b) ** 2; return x
def lente(p, finale=False):
    """un son de arabe.py, au même niveau que les autres, sans les silences du bord"""
    x = lire(p); f = np.flatnonzero(np.abs(x) > .006); x = x[max(0, f[0] - int(.03 * HZ)):f[-1] + int(.08 * HZ)].copy(); x *= .09 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)); a, b = int(.01 * HZ), int(.05 * HZ)
    if finale:                                             # le « a » final (at-tawba, al-janna) est faible dans la voix : on le remonte doucement
        n = np.flatnonzero(np.abs(x) > .02)[-1]; x *= 10 ** (np.interp(np.arange(len(x)), [n - int(.2 * HZ), n - int(.12 * HZ)], [0, 8]) / 20)
    x[:a] *= np.linspace(0, 1, a); x[-b:] *= np.linspace(1, 0, b); return x
def humaines(voix, dossier, tmp):
    """Copie de la voix, où chaque formule connue est dite par le lecteur, et le reste de l'arabe par la voix lente (arabe.py)."""
    F = FORMULES | PAR_LECON.get(voix.parent.name, {}); S = json.loads((voix / "voix.json").read_text()); fait = lents = 0; shutil.copytree(voix, tmp, dirs_exist_ok=True)
    for s in S:
        T = [m for m in re.split(f"({arabe.AR})", s["texte"]) if re.search(r"\w", m)]; A = [bool(AR.search(m)) for m in T]
        if not any(A): continue
        M = list(s["mots"]); g = []                       # les mots de chaque morceau
        for m, a in zip(T, A): n = len(m.split()) if a else next((i for i, w in enumerate(M) if AR.search(w["mot"])), len(M)); g.append(M[:n]); M = M[n:]
        assert not M and all(g), s["id"]
        x = lire(voix / f"{s['id']}.flac"); C = s.get("coupes") or [[A[0], 0, len(x)]]; y, t, mots, coupes, humain, rang = [], 0, [], [], [], -1
        for i, ((a, d, f), l, m) in enumerate(zip(C, g, T, strict=True)):
            assert a == A[i], s["id"]
            if y: y.append(np.zeros(int((.04 if a and A[i - 1] and arabe.RESPECT.search(m) else .3) * HZ), np.float32)); t += len(y[-1])
            c = nu(m) if a else None; rang += not (a and i and A[i - 1])                # fondre.py réunit deux morceaux arabes voisins
            if c in F: z = extrait(c, dossier, F); humain.append(rang); fait += 1
            elif a and c != "الله": z = lente(timbre_arabe.fichier(m), m.strip(" ،").endswith("ة") and len(m.split()) < 3); lents += 1             # le nom de Dieu seul garde la voix choisie
            else: z = x[d:f]
            k = len(z) / HZ * (.75 if c in F else .9)
            mots += [dict(w, t=round(t / HZ + (k * j / len(l) if a else w["t"] - d / HZ), 3)) for j, w in enumerate(l)]
            y.append(z); coupes.append([a, t, t + len(z)]); t += len(z)
        x = np.concatenate(y); ecrire(tmp / f"{s['id']}.flac", x); s.update(humain=humain, mots=mots, coupes=coupes, duree=round(len(x) / HZ, 3))
    (tmp / "voix.json").write_text(json.dumps(S, ensure_ascii=False)); print(fait, "formules dites par un vrai lecteur,", lents, "textes arabes ralentis"); return tmp
