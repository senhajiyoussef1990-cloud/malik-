#!/usr/bin/env python3
"""Monte une leçon horizontale. Usage : python monter_cours.py lecon01 dossier_voix sortie.mp4 [--images 3 12.5 …]"""
import argparse, json, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from monter import calage, son, RACINE, COEURS
FPS = 25; p = argparse.ArgumentParser(); p.add_argument("lecon"); p.add_argument("voix"); p.add_argument("sortie"); p.add_argument("--images", nargs="*", type=float)
a = p.parse_args(); voix, sortie = Path(a.voix), Path(a.sortie); d = calage(voix); sortie.parent.mkdir(parents=True, exist_ok=True)
don = sortie.parent / "donnees.json"; don.write_text(json.dumps(d, ensure_ascii=False))
def node(*x): subprocess.run(["node", str(Path(__file__).with_name("rendu_cours.js")), str(RACINE / "cours/cours.html"), str(don), str(RACINE / "cours" / a.lecon / "tableaux.json"), *map(str, x)], check=True)
if a.images:
    with ThreadPoolExecutor(COEURS) as x: list(x.map(lambda k: node("images", sortie.parent, *a.images[k::COEURS]), range(min(COEURS, len(a.images)))))
    raise SystemExit(print(d["fin"]))
n = int((d["fin"] + .3) * FPS); N = 16; c = [n * i // N for i in range(N + 1)]; tmp = sortie.parent / "parts"; tmp.mkdir(exist_ok=True); parts = [tmp / f"p{i:02}.mp4" for i in range(N)]
with ThreadPoolExecutor(COEURS) as x: list(x.map(lambda i: node(c[i], c[i + 1], parts[i]), range(N)))
(tmp / "l.txt").write_text("".join(f"file '{q.resolve()}'\n" for q in parts)); son(d, voix, tmp / "son.wav")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "l.txt"), "-i", str(tmp / "son.wav"), "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11",
                "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", str(sortie)], check=True)
print(sortie, d["fin"], "s")
