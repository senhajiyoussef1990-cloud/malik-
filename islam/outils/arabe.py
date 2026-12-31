#!/usr/bin/env python3
"""Mots et phrases arabes du cours, dits LENTEMENT et jusqu'à la dernière syllabe, pour des élèves qui ne parlent pas arabe.
Chaque texte arabe des leçons est enregistré une fois dans cours/arabe/ ; formules.py le met au montage à la place de l'ancien son.
Usage : python arabe.py   (demande edge-tts ; ne refait que ce qui manque ou a changé)"""
import asyncio, hashlib, json, re
from pathlib import Path
DOSSIER = Path(__file__).resolve().parents[1] / "cours/arabe"; AR = r"[\u0600-\u06ff][\u0600-\u06ff\s،]*[\u0600-\u06ff]"
RESPECT = re.compile("سُبْحَانَهُ|صَلَّى اللَّهُ عَلَيْهِ")      # marques de respect : dites d'un trait, à vitesse naturelle, collées à la phrase
LENT_MOT, LENT_PHRASE = 35, 25          # % de ralentissement : un ou deux mots ; une phrase
CLAIRS = {"الصِّيَام", "السَّهْو", "رَكْعَة", "التَّشَهُّد", "الشَّفْع", "الفَاتِحَة", "القِبْلَة"}      # mots mieux dits par l'autre voix (réécoutés un par un)
def ecrit(t):
    """Écriture envoyée à la voix. « ة » en fin de texte n'était pas dit (« at-tawb ») : écrit « هْ », on entend bien « at-tawba »."""
    if t.strip(" ،") in {"الفَاتِحَة", "القِبْلَة"}: return t.strip(" ،")      # ici « هْ » abîmait le mot
    t = re.sub(r"ة[\u064b-\u0652]*$", "هْ", t.strip(" ،"))
    return {"أَشْهَدُ": "أَشْهَدُو"}.get(t, t)          # sinon la voix s'arrête à « ach-had »
def reglage(t):
    voix = "ar-YE-SalehNeural" if t.strip(" ،") in CLAIRS or re.search("الل|سبحان", re.sub(r"[\u064b-\u0670]", "", t)) else "ar-SA-HamedNeural"      # Hamed dit « allèh »
    return voix, f"-{5 if RESPECT.search(t) else LENT_MOT if len(t.split()) < 3 else LENT_PHRASE}%", ecrit(t)
def fichier(t): return DOSSIER / (hashlib.md5("|".join(reglage(t.strip(" ،"))).encode()).hexdigest()[:12] + ".mp3")
def textes():
    return sorted({m.strip(" ،") for f in DOSSIER.parent.glob("lecon*/segments.json") for s in json.loads(f.read_text()) for m in re.findall(AR, s["texte"])})
async def tout():
    import edge_tts
    DOSSIER.mkdir(exist_ok=True); T = textes(); utiles = {fichier(t).name for t in T}
    for f in DOSSIER.glob("*.mp3"): f.unlink() if f.name not in utiles else None
    for t in T:
        p = fichier(t); v, r, e = reglage(t)
        for _ in range(6):
            if p.exists() and p.stat().st_size > 2000: break
            try: await edge_tts.Communicate(e, v, rate=r).save(str(p))
            except Exception as x: print("nouvel essai", x); await asyncio.sleep(3)
        else: raise SystemExit(f"voix arabe impossible : {t}")
    print(len(T), "textes arabes")
def ecouter():
    """les sons entendus, à comparer avec la phonétique de l'écran"""
    from liaisons import Oreille, vers16
    O = Oreille(); P = {k.strip(" ،"): v for k, v in json.loads((DOSSIER.parent / "phonetique.json").read_text()).items()}
    for t in sorted(textes(), key=len): x = vers16(fichier(t)); print("ENTENDU", f"{len(x) / 16000:.1f} s", t, "|", P.get(t, "?"), "|", O.transcrire(x))
if __name__ == "__main__":
    import sys; ecouter() if "--ecouter" in sys.argv else asyncio.run(tout())
