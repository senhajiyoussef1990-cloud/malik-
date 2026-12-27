#!/usr/bin/env python3
"""Monte une leçon horizontale. Usage : python monter_cours.py lecon01 dossier_voix sortie.mp4 [--images 3 12.5 …]"""
import argparse, json, shutil, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from monter import calage, son, RACINE, COEURS
from recitation import verset
from fondre import fondre
from formules import humaines
FPS = 25; p = argparse.ArgumentParser(); p.add_argument("lecon"); p.add_argument("voix"); p.add_argument("sortie"); p.add_argument("--images", nargs="*", type=float)
p.add_argument("--recit", default="", help="dossier hors du dépôt pour les récitations"); p.add_argument("--tableau", type=int, help="un seul tableau")
def avec_recitation(voix, lecon, recit, tmp):
    """Copie de la voix, avec les versets récités glissés à leur place."""
    R = {r["apres"]: r for r in json.loads((RACINE / "cours" / lecon / "tableaux.json").read_text())["recitations"]}
    if not R: return voix
    shutil.copytree(voix, tmp, dirs_exist_ok=True); v = []
    S = {s["id"]: s for s in json.loads((RACINE / "cours" / lecon / "segments.json").read_text())}
    for s in json.loads((voix / "voix.json").read_text()):
        s["silence"] = S[s["id"]]["silence"]; v.append(s)
        if s["id"] in R:
            r = R[s["id"]]; k = "r" + r["verset"]; shutil.copy(verset(r["verset"], recit), tmp / f"{k}.flac")
            dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(tmp / f"{k}.flac")], capture_output=True, text=True, check=True).stdout)
            v.append(dict(id=k, scene=s["scene"], texte="Appel à la prière" if r["verset"] in ("adhan", "iqama") else "Récitation de Saad Al-Ghamidi", silence=r["silence"], duree=round(dur, 3), mots=[]))
    (tmp / "voix.json").write_text(json.dumps(v, ensure_ascii=False)); return tmp
a = p.parse_args(); voix, sortie = Path(a.voix), Path(a.sortie); sortie.parent.mkdir(parents=True, exist_ok=True); R0 = Path(a.recit or sortie.parent / "recitation")
voix = avec_recitation(fondre(humaines(voix, R0, sortie.parent / "humaine"), sortie.parent / "fondu"), a.lecon, R0, sortie.parent / "voix"); d = calage(voix)
don = sortie.parent / "donnees.json"; don.write_text(json.dumps(d, ensure_ascii=False))
def node(*x): subprocess.run(["node", str(Path(__file__).with_name("rendu_cours.js")), str(RACINE / "cours/cours.html"), str(don), str(RACINE / "cours" / a.lecon / "tableaux.json"), *map(str, x)], check=True)
if a.images:
    with ThreadPoolExecutor(COEURS) as x: list(x.map(lambda k: node("images", sortie.parent, *a.images[k::COEURS]), range(min(COEURS, len(a.images)))))
    raise SystemExit(print(d["fin"]))
n = int((d["fin"] + .3) * FPS); N = 16; t0 = 0
if a.tableau is not None:
    b = [x["t"] for x in d["scenes"]] + [d["fin"]]; t0, n = int(b[a.tableau] * FPS), int(b[a.tableau + 1] * FPS); N = 4
c = [t0 + (n - t0) * i // N for i in range(N + 1)]; tmp = sortie.parent / "parts"; tmp.mkdir(exist_ok=True); parts = [tmp / f"p{i:02}.mp4" for i in range(N)]
with ThreadPoolExecutor(COEURS) as x: list(x.map(lambda i: node(c[i], c[i + 1], parts[i]), range(N)))
(tmp / "l.txt").write_text("".join(f"file '{q.resolve()}'\n" for q in parts)); son(d, voix, tmp / "son.wav")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "l.txt"), "-ss", str(t0 / FPS), "-i", str(tmp / "son.wav"), "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11",
                "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", str(sortie)], check=True)
print(sortie, d["fin"], "s")
