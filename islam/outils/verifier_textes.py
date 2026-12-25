#!/usr/bin/env python3
"""Contrôle le texte de la voix de chaque épisode : mots arabes en arabe avec voyelles, formule entière, durée."""
import re, sys
from pathlib import Path
from generer_plan import INTERDITS, VOYELLES, RACINE
fautes = 0
for f in sorted((RACINE / "episodes").glob("ep*.md")):
    voix = f.read_text().split("## Texte de la voix")[1].split("\n## ")[0]
    pb = [f"« {m[0]} » à écrire en arabe" for m in INTERDITS.finditer(voix)]
    if "ﷺ" in voix: pb.append("écrire la formule entière à la place de ﷺ")
    pb += [f"sans voyelles : {m}" for m in re.findall(r"[\u0621-\u0652\u0670]{3,}", voix) if not VOYELLES.search(m)]
    pauses = sum(map(int, re.findall(r"silence (\d+) s", voix)))
    mots = len(re.sub(r"\[.*?\]|[^\w\s'’\u064b-\u0652]", " ", voix).split())
    duree = round(mots / 2.7 + pauses)   # environ 160 mots par minute
    fautes += len(pb)
    print(f"{f.stem} : {mots} mots, environ {duree} s", *pb, sep="\n  - " if pb else "")
sys.exit(bool(fautes))
