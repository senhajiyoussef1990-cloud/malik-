#!/usr/bin/env python3
"""Mots arabes isolés (dits au milieu du français) avec le timbre de la voix française (« fabieng », Kyutai, CC0) : choix du propriétaire.
La prononciation reste celle de cours/arabe/ ; seul le timbre change (conversion Chatterbox, licence MIT). Sons dans cours/arabe_timbre/.
Les phrases arabes entières, et tout ce qui contient le nom de Dieu, gardent la voix d'avant. Le Coran et les lecteurs humains ne sont jamais touchés.
Usage : python timbre_arabe.py --reste (combien il en manque)   puis   python timbre_arabe.py [--part 0/10] (sons dans neufs/)   puis   --menage"""
import difflib, re, subprocess, sys
from pathlib import Path
import arabe
D = arabe.DOSSIER.parent / "arabe_timbre"
def isole(t):
    n = re.sub(r"[^\u0621-\u064a ]", "", re.sub("[أإآٱ]", "ا", t))
    return not re.search("الله|لله|السلام|الصلاة|الفلاح|سبحانه|استغفرك", n)
def fichier(t):
    """le son à utiliser au montage"""
    p = D / (arabe.fichier(t).stem + ".flac"); return p if isole(t) and p.exists() else arabe.fichier(t)
PART = next(([int(x) for x in b.split('/')] for a, b in zip(sys.argv, sys.argv[1:]) if a == "--part"), [0, 1])
def manquants(): return [t for t in arabe.textes() if isole(t) and not (D / (arabe.fichier(t).stem + ".flac")).exists()][PART[0]::PART[1]]
def menage():
    utiles = {arabe.fichier(t).stem for t in arabe.textes() if isole(t)}
    for f in D.glob("*.flac"): f.unlink() if f.stem not in utiles else None
def tout():
    import torch, torchaudio; from huggingface_hub import hf_hub_download; from chatterbox.vc import ChatterboxVC; from liaisons import Oreille, vers16
    N = Path("neufs"); N.mkdir(exist_ok=True)
    ref = hf_hub_download("kyutai/tts-voices", "unmute-prod-website/fabieng-enhanced-v2.wav"); V = ChatterboxVC.from_pretrained("cpu"); O = Oreille()
    for t in manquants():
        src = arabe.fichier(t); but = O.transcrire(vers16(src)); mieux = (-1, "")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-ac", "1", "a.wav"], check=True)
        for graine in range(6):                          # plusieurs essais : on garde celui dont les sons sont les plus proches de l'original
            torch.manual_seed(graine); torchaudio.save("b.wav", V.generate("a.wav", target_voice_path=ref), V.sr); e = O.transcrire(vers16("b.wav"))
            k = difflib.SequenceMatcher(None, but, e, autojunk=False).ratio()
            if k > mieux[0]: mieux = (k, e); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "b.wav", str(N / (src.stem + ".flac"))], check=True)
            if k == 1: break
        print(f"TIMBRE {mieux[0]:.2f} | {t} | avant {but} | après {mieux[1]}", flush=True)
if __name__ == "__main__": print(len(manquants())) if "--reste" in sys.argv else menage() if "--menage" in sys.argv else tout()
