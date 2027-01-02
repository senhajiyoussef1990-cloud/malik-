#!/usr/bin/env python3
"""Reprend les sons d'une fabrication interrompue : garde chaque phrase déjà dite dont le texte n'a pas changé.
Usage : python reprendre_voix.py dossier_des_parties/ islam/cours/"""
import json, shutil, sys
from pathlib import Path
P, C = map(Path, sys.argv[1:3]); pris = reste = 0
for L in sorted(C.glob("lecon*/")):
    seg = {s["id"]: s for s in json.loads((L / "segments.json").read_text())}; V = L / "voix"; V.mkdir(exist_ok=True); f = V / "voix.json"
    d = {s["id"]: s for s in json.loads(f.read_text())} if f.exists() else {}; avant = pris
    for p in sorted(P.glob(f"*/{L.name}/voix/part*.json")):
        for s in json.loads(p.read_text()):
            i = s["id"]; son = p.parent / f"{i}.flac"
            if i in seg and seg[i]["texte"] == s["texte"] and son.exists():
                shutil.copy(son, V / son.name); d[i] = dict(s, silence=seg[i]["silence"], scene=seg[i]["scene"]); pris += 1
    reste += sum(d.get(i, {}).get("texte") != s["texte"] for i, s in seg.items())
    if pris > avant: f.write_text(json.dumps(list(d.values()), ensure_ascii=False, indent=1))
print(f"phrases reprises : {pris}, à dire : {reste}")
