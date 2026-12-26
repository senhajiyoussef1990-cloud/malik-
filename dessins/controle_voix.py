"""Contrôle avant livraison : voix étirée (baveuse), voix lente, claquement de fin.
usage : /root/venvs/img/bin/python controle_voix.py <épisode> …      seuils : débit 4,4 à 7 (moins si l'enregistrement d'origine est lui-même lent) ; attaques au moins 0,6 fois celles de la source"""
import sys, os, json, numpy as np
import grok_plans as GP; from hache import lire, mesure; from baveux import mesure as bave
def source(ep, k): return f"../{GP.DOS[ep]}/voix/{k}.mp3"
if __name__ == "__main__":
    mal = 0
    for ep in map(int, sys.argv[1:]):
        TX = {l["id"]: l for l in json.load(open(f"../{GP.DOS[ep]}/lignes.json"))}; O = {}
        if ep in (34, 39):                                                              # voix de Grok : fichier par plan
            for o in json.load(open("../Grok/ordres.json")):
                f = f"voix_grok/{ep}_{o['plan']:02d}.wav"
                if o["episode"] == ep and o["voix"] and all(k in TX for k in o["voix"]) and os.path.exists(f): O[f] = (o["voix"], f"../Grok/episode_{ep}/videos/plan_{o['plan']:02d}.mp4")
        for k in TX:
            f = f"voix_ici/{ep}_{k}.wav"
            if os.path.exists(f): O[f] = ([k], source(ep, k))
        for f, (K, s) in sorted(O.items()):
            t = " ".join(TX[k]["text"] for k in K); y, z = lire(f), lire(s); m = mesure(y, t)["debit"]; m0 = np.mean([mesure(lire(source(ep, k)), TX[k]["text"])["debit"] for k in K]); a, b = bave(y), bave(z); q = a[1] / b[1]; P = []
            if m < min(4.4, .85 * m0): P.append(f"LENTE {m:.1f} (origine {m0:.1f})")
            if m > 7.4: P.append(f"RAPIDE {m:.1f}")
            if q < .6: P.append(f"BAVEUSE {q:.2f}")
            if a[2] and "voix_ici" in f: P.append("CLAQUEMENT de fin")
            if P: mal += 1; print(ep, os.path.basename(f), ",".join(K), TX[K[0]]["who"], " ; ".join(P))
    print("à refaire :", mal)
