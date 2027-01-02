#!/usr/bin/env python3
"""Formules de la foi dites par de vrais lecteurs, à la place de la voix de synthèse.
Sons sous licence libre, dans cours/formules/ (coupes : formules_libres.py ; crédits : cours/formules/LISEZ-MOI.md)."""
import json, re, shutil
from pathlib import Path
import numpy as np
import arabe, timbre_arabe
from fondre import lire, ecrire, HZ, AR
S1, S2 = "اشهد ان لا اله الا الله", "واشهد ان محمدا رسول الله"
SALAM = "salam"      # cours/sons/salam.flac : début de la vidéo youtube.com/watch?v=FsNclDLvupu, licence CC BY
# phrase -> son de cours/formules/ (voix libres, voir formules_libres.py)
FORMULES = {"السلام عليكم ورحمة الله وبركاته": SALAM, S1: "shahada-1", S2: "shahada-2", S2[1:]: "shahada-2-sans-wa", S1 + " " + S2: "shahada", "لا اله الا الله": "la-ilaha", "بسم الله": "bismillah", "يرحمك الله": "yarhamuka", "استغفرك واتوب اليك": "astaghfiruka",
            S1 + " وحده لا شريك له واشهد ان محمدا عبده ورسوله": "shahada-longue", "اللهم اجعلني من التوابين واجعلني من المتطهرين": "tawwabin", "الله اكبر": "takbir", "سمع الله لمن حمده": "samia", "اللهم ربنا ولك الحمد": "rabbana", "سبحان ربي العظيم وبحمده": "subhana-rabbi-bihamdih", "اللهم صل علي محمد وعلي ال محمد": "salli", "ربنا اتنا في الدنيا حسنة وفي الاخرة حسنة وقنا عذاب النار": "rabbana-atina",
            "السلام عليك ايها النبي ورحمة الله وبركاته السلام علينا وعلي عباد الله الصالحين": "salam-prophete", "اللهم اياك نعبد ولك نصلي ونسجد واليك نسعي ونحفد نرجو رحمتك": "qunut-2", "سبحان الله": "subhanallah", "الحمد لله": "hamdulillah",
            "لا اله الا الله وحده لا شريك له له الملك وله الحمد وهو علي كل شيء قدير": "tahlil", "السلام عليكم": "salam",
            "لبيك اللهم لبيك لبيك لا شريك لك لبيك ان الحمد والنعمة لك والملك لا شريك لك": "talbiya", "لبيك اللهم لبيك لبيك لا شريك لك لبيك": "talbiya-1", "ان الحمد والنعمة لك والملك لا شريك لك": "talbiya-2", "ايبون تائبون عابدون لربنا حامدون": "ayibun",
            "بسم الله والله اكبر": "bismillah-akbar", "ان شاء الله": "in-sha-allah", "اللهم اني اعوذ بك ان اضل او اضل او ازل او ازل او اظلم او اظلم او اجهل او يجهل علي": "adilla", "اعوذ بكلمات الله التامات من شر ما خلق": "kalimat", "يهديكم الله ويصلح بالكم": "yahdikum", "اللهم اغفر له وارحمه": "ighfir-lahu", "وابدله دارا خيرا من داره واهلا خيرا من اهله": "abdilhu", "اللهم اغفر لحينا وميتنا": "hayyina", "وصغيرنا وكبيرنا وذكرنا وانثانا": "saghirina"}
# Leçon 11 : toute l'explication de l'appel est faite avec le même muezzin
PAR_LECON = {"lecon11": {"الله اكبر الله اكبر": "adhan-takbir", S1: "adhan-s1", S2[1:]: "adhan-s2", "حي علي الصلاة": "adhan-salah", "حي علي الفلاح": "adhan-falah", "لا اله الا الله": "adhan-la-ilaha"}}
nu = lambda s: re.sub(r"[^\u0621-\u064a ]", "", re.sub("[أإآٱ]", "ا", s).replace("ى", "ي")).strip()
def extrait(cle, dossier, table=FORMULES):
    n = table[cle]; I = Path(__file__).resolve().parents[1] / "cours"
    if n != "salam" or cle.endswith("عليكم"): return lire(I / f"formules/{n}.flac").copy()
    x = lire(I / "sons/salam.flac")[:9 * HZ].copy(); x *= .09 / np.sqrt(np.mean(x[np.abs(x) > .1 * np.abs(x).max()] ** 2)); a, b = int(.02 * HZ), int(.15 * HZ); x[:a] *= np.linspace(0, 1, a); x[-b:] *= np.linspace(1, 0, b) ** 2; return x
def respect(m, avant, apres):
    """« اللَّهُ سُبْحَانَهُ وَتَعَالَى » et « مُحَمَّد صَلَّى… » : vrai lecteur (ClArTTS, CC BY 4.0), d'un seul souffle, avec le timbre de la voix française. None si le texte n'en est pas une."""
    son = lambda n: lire(Path(__file__).resolve().parents[1] / f"cours/formules/{n}.flac").copy(); k = int(.41 * HZ); c = nu(m); suivi = lambda t: bool(t and AR.search(t) and nu(t).startswith("سبحانه"))
    if c == "الله" and suivi(apres): return son("allah-subhanahu")[:k]
    if c == "سبحانه وتعالي": return son("allah-subhanahu")[k:]
    if c.endswith("صلي الله عليه وسلم"):
        return son("muhammad-salla")[0 if c.startswith("محمد") else int(.56 * HZ):]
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
            if y: y.append(np.zeros(int((0 if a and A[i - 1] and arabe.RESPECT.search(m) else .3) * HZ), np.float32)); t += len(y[-1])
            c = nu(m) if a else None; rang += not (a and i and A[i - 1])                # fondre.py réunit deux morceaux arabes voisins
            if c in F: z = extrait(c, dossier, F); humain.append(rang); fait += 1
            elif a and (r := respect(m, T[i - 1] if i else '', T[i + 1] if i + 1 < len(T) else '')) is not None: z = r
            elif a and c != "الله": z = lente(timbre_arabe.fichier(m), m.strip(" ،").endswith("ة") and len(m.split()) < 3); lents += 1             # le nom de Dieu seul garde la voix choisie
            else: z = x[d:f]
            k = len(z) / HZ * (.75 if c in F else .9)
            mots += [dict(w, t=round(t / HZ + (k * j / len(l) if a else w["t"] - d / HZ), 3)) for j, w in enumerate(l)]
            y.append(z); coupes.append([a, t, t + len(z)]); t += len(z)
        x = np.concatenate(y); ecrire(tmp / f"{s['id']}.flac", x); s.update(humain=humain, mots=mots, coupes=coupes, duree=round(len(x) / HZ, 3))
    (tmp / "voix.json").write_text(json.dumps(S, ensure_ascii=False)); print(fait, "formules dites par un vrai lecteur,", lents, "textes arabes ralentis"); return tmp
