#!/usr/bin/env python3
"""Voix d'un épisode : un son par phrase, le moment de chaque mot, et une réécoute automatique.
Usage : python voix.py segments.json sortie/ --voix fr-FR-RemyMultilingualNeural --debit=-2%"""
import argparse, asyncio, json, re, subprocess
from pathlib import Path
import edge_tts
import numpy as np

p = argparse.ArgumentParser()
p.add_argument("segments"); p.add_argument("sortie")
p.add_argument("--voix", default="en-AU-WilliamMultilingualNeural"); p.add_argument("--arabe", default="en-AU-WilliamMultilingualNeural"); p.add_argument("--debit", default="-8%")
a = p.parse_args(); HZ = 24000
sortie = Path(a.sortie); sortie.mkdir(parents=True, exist_ok=True)
segs = json.loads(Path(a.segments).read_text())

AR = r"[\u0600-\u06ff][\u0600-\u06ff\s]*[\u0600-\u06ff]"

ALLAH = Path(__file__).resolve().parents[1] / "cours/sons/allah.flac"      # le mot seul : vraie voix humaine

async def phrase(texte, voix):
    if re.sub(r"[^\u0621-\u064a]", "", texte) == "الله":
        x = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ALLAH), "-ar", str(HZ), "-ac", "1", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout
        x = np.frombuffer(x, np.float32); return x, [dict(mot=texte.strip(" .,"), t=0.0, d=round(len(x) / HZ, 3))]
    for essai in range(4):
        try:
            mots, son = [], b""
            async for m in edge_tts.Communicate(texte, voix, rate=a.debit, boundary="WordBoundary").stream():
                if m["type"] == "audio": son += m["data"]
                elif m["type"] == "WordBoundary":
                    mots.append(dict(mot=m["text"], t=m["offset"] / 1e7, d=m["duration"] / 1e7))
            assert son and mots
            x = subprocess.run(["ffmpeg", "-v", "error", "-i", "-", "-ar", str(HZ), "-ac", "1", "-f", "f32le", "-"], input=son, stdout=subprocess.PIPE, check=True).stdout
            return np.frombuffer(x, np.float32), mots
        except Exception as e:
            print(texte, "nouvel essai", e); await asyncio.sleep(3)
    raise SystemExit(f"voix impossible : {texte}")

async def dire(s):
    """Le français est dit par la voix française, l'arabe par la voix arabe, puis on recolle."""
    son, mots, t0 = [], [], 0.0
    if a.arabe == a.voix: morceaux = [s["texte"]]      # une seule voix pour les deux langues : phrase entière
    else: morceaux = [m for m in re.split(f"({AR})", s["texte"]) if re.search(r"\w", m)]
    for k, m in enumerate(morceaux):
        x, w = await phrase(m if len(morceaux) == 1 or k == len(morceaux) - 1 else m.strip(" ,:«»"), a.arabe if re.search(AR, m) else a.voix)
        fort = np.flatnonzero(np.abs(x) > 0.008)
        d, f = max(0, fort[0] - 600), min(len(x), fort[-1] + 1400)      # coupe les blancs du début et de la fin
        x = x[d:f].copy(); x *= 0.09 / max(1e-4, np.sqrt(np.mean(x[np.abs(x) > 0.01] ** 2)))   # même volume
        mots += [dict(mot=y["mot"], t=round(max(0, y["t"] - d / HZ) + t0, 3), d=round(y["d"], 3)) for y in w]
        suite = morceaux[k + 1] if k + 1 < len(morceaux) else ""      # respiration là où le texte a une ponctuation
        blanc = .28 if re.search(r"[,.:;!?،]\W*$", m) or re.match(r"\W*[,.:;!?]", suite) else .07
        son += [x, np.zeros(int(HZ * blanc), np.float32)]; t0 += len(x) / HZ + blanc
    son = np.concatenate(son)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(HZ), "-ac", "1", "-i", "-", str(sortie / f"{s['id']}.wav")], input=son.tobytes(), check=True)
    return dict(s, mots=mots, duree=round(len(son) / HZ, 3))

async def tout():
    return [await dire(s) for s in segs]
res = asyncio.run(tout())

from faster_whisper import WhisperModel
w = WhisperModel("small", compute_type="int8")
for s in res:
    arabe = not re.search("[a-z]", s["texte"], re.I)
    t, _ = w.transcribe(str(sortie / f"{s['id']}.wav"), language="ar" if arabe else "fr")
    s["entendu"] = " ".join(x.text.strip() for x in t)
    print(s["id"], "|", s["texte"], "|", s["entendu"], flush=True)
(sortie / "voix.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
