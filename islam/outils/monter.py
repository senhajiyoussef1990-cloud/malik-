#!/usr/bin/env python3
"""Monte un épisode : calage sur la voix, images, bruitages (sans musique), sous-titres.
Usage : python monter.py ep05 dossier_voix sortie.mp4 [--image 12.5 --vers x.png]"""
import argparse, json, re, subprocess, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

RACINE = Path(__file__).resolve().parents[1]; HZ = 48000; FPS = 30; COEURS = 4
AR = re.compile(r"[\u0600-\u06ff]")
nu = lambda s: re.sub(r"[^\w]|[\u064b-\u0652\u0670]", "", s).lower()

def calage(voix):
    segs, scenes, caps, t = {}, [], [], .25
    for s in json.loads((voix / "voix.json").read_text()):
        if not scenes or scenes[-1]["n"] != s["scene"]: scenes.append(dict(n=s["scene"], t=0 if not scenes else round(t - .15, 3)))
        segs[s["id"]] = dict(t=round(t, 3), dur=s["duree"], sil=s["silence"], mots=s["mots"])
        # chaque mot du texte reçoit le moment du mot prononcé
        jetons, j, dernier = [], 0, 0.0
        for brut in re.findall(r"[\u0600-\u06ff]+(?: [\u0600-\u06ff]+)*[,.!?…]*|\S+", s["texte"]):
            for k in range(j, min(j + 5, len(s["mots"]))):
                x, y = nu(s["mots"][k]["mot"]), nu(brut)
                if x and y and (x in y or y in x): dernier, j = s["mots"][k]["t"], k + 1; break
            if nu(brut) or not jetons: jetons.append(dict(s=brut, t=round(t + dernier, 3), a=bool(AR.search(brut))))
            else: jetons[-1]["s"] += " " + brut
        groupes = [[]]
        for m in jetons:
            g = groupes[-1]
            if g and (sum(len(x["s"]) + 1 for x in g) + len(m["s"]) > 28 or g[-1]["s"][-1] in ".!?…:"): groupes.append(g := [])
            g.append(m)
        fin = t + s["duree"] + min(.35, s["silence"])
        for g, h in zip(groupes, groupes[1:] + [None]): caps.append(dict(t=g[0]["t"], f=h[0]["t"] if h else round(fin, 3), m=g))
        t += s["duree"] + s["silence"]
    return dict(segs=segs, scenes=scenes, caps=caps, fin=round(t, 3))

def node(*x): subprocess.run(["node", str(Path(__file__).with_name("rendu.js")), *map(str, x)], check=True)

def son(d, voix, sortie):
    n = int((d["fin"] + .3) * HZ); v = np.zeros(n); fx = np.zeros(n); rng = np.random.default_rng(3)
    for k, s in d["segs"].items():
        x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(voix / f"{k}.flac"), "-ar", str(HZ), "-ac", "1", "-f", "f32le", "-"],
                                         stdout=subprocess.PIPE, check=True).stdout, np.float32)
        i = int(s["t"] * HZ); v[i:i + len(x)] += x[:n - i]
    def pose(t, x, g):
        i = int(max(0, t) * HZ); x = x[:max(0, n - i)]; fx[i:i + len(x)] += g * x
    T = lambda d: np.arange(int(d * HZ)) / HZ
    def souffle(d=.45):
        e = np.sin(np.pi * T(d) / d) ** 2; x = rng.normal(size=len(e)); return np.convolve(x, np.ones(24) / 24, "same") * e
    def pop(f=420): t = T(.14); return np.sin(2 * np.pi * (f * t + 1500 * t * t)) * np.exp(-t * 32)
    def ding(f=880): t = T(1.1); return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 2.01 * t)) * np.exp(-t * 5)
    def choc(): t = T(.4); return np.sin(2 * np.pi * (95 * t - 60 * t * t)) * np.exp(-t * 11)
    S = d["segs"]
    for s in d["scenes"][1:]: pose(s["t"] - .1, souffle(), .5)
    for i, k in enumerate("d2 d3 d4 d5 d6".split()): pose(S[k]["t"] - .1, pop(360 + 60 * i), .22)
    for i, k in enumerate("e2 e3 e4 e5 e6 e7".split()): pose(S[k]["t"] - .1, pop(360 + 60 * i), .22)
    for k in ("d1", "e1"): pose(S[k]["t"] + .55, choc(), .5)
    pose(S["f3"]["t"] + .3, choc(), .5)
    for k, f in (("d7", 784), ("e8", 880), ("f3", 988), ("g2", 1046), ("i2", 1046)): pose(S[k]["t"], ding(f), .13); pose(S[k]["t"] + .12, ding(f * 1.25), .1)
    for k in ("h1", "h2", "h3"): pose(S[k]["t"] + S[k]["dur"] + .1, pop(700), .14)
    z = S["i1"]["t"] + S["i1"]["dur"]
    for i in range(3): pose(z + i * 1.05, pop(900), .25)
    pose(S["a1"]["t"] - .2, souffle(1.1), .5)
    x = v + fx * .55; x = np.tanh(x * 1.1); x = (np.clip(x, -1, 1) * 32000).astype(np.int16)
    with wave.open(str(sortie), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(HZ); w.writeframes(x.tobytes())

if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("ep"); p.add_argument("voix"); p.add_argument("sortie"); p.add_argument("--images", nargs="*", type=float)
    a = p.parse_args(); voix, sortie = Path(a.voix), Path(a.sortie); d = calage(voix); anim = RACINE / "video" / a.ep / "anim.html"
    sortie.parent.mkdir(parents=True, exist_ok=True)
    don = sortie.parent / "donnees.json"; don.write_text(json.dumps(d, ensure_ascii=False))
    if a.images:
        with ThreadPoolExecutor(COEURS) as x: list(x.map(lambda k: node(anim, don, "images", sortie.parent, *a.images[k::COEURS]), range(min(COEURS, len(a.images)))))
        raise SystemExit(print(d["fin"], [(s["n"], s["t"]) for s in d["scenes"]]))
    n = int((d["fin"] + .3) * FPS); c = [n * i // 8 for i in range(9)]; tmp = sortie.parent / "parts"; tmp.mkdir(exist_ok=True)
    parts = [tmp / f"p{i}.mp4" for i in range(8)]
    with ThreadPoolExecutor(COEURS) as x: list(x.map(lambda i: node(anim, don, c[i], c[i + 1], parts[i]), range(8)))
    (tmp / "l.txt").write_text("".join(f"file '{q.resolve()}'\n" for q in parts)); son(d, voix, tmp / "son.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "l.txt"), "-i", str(tmp / "son.wav"), "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", str(sortie)], check=True)
    print(sortie, d["fin"], "s")
