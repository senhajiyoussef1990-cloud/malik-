#!/usr/bin/env python3
"""Voix d'un épisode : un mp3 par phrase, le moment de chaque mot, et une réécoute automatique.
Usage : python voix.py segments.json sortie/ --voix fr-FR-RemyMultilingualNeural --debit=-2%"""
import argparse, asyncio, json, re
from pathlib import Path
import edge_tts

p = argparse.ArgumentParser()
p.add_argument("segments"); p.add_argument("sortie")
p.add_argument("--voix", default="fr-FR-RemyMultilingualNeural"); p.add_argument("--debit", default="-2%")
a = p.parse_args()
sortie = Path(a.sortie); sortie.mkdir(parents=True, exist_ok=True)
segs = json.loads(Path(a.segments).read_text())

async def dire(s):
    for essai in range(4):
        try:
            mots, son = [], b""
            async for m in edge_tts.Communicate(s["texte"], a.voix, rate=a.debit, boundary="WordBoundary").stream():
                if m["type"] == "audio": son += m["data"]
                elif m["type"] == "WordBoundary":
                    mots.append(dict(mot=m["text"], t=m["offset"] / 1e7, d=m["duration"] / 1e7))
            assert son
            (sortie / f"{s['id']}.mp3").write_bytes(son)
            return dict(s, mots=mots)
        except Exception as e:
            print(s["id"], "nouvel essai", e); await asyncio.sleep(3)
    raise SystemExit(f"voix impossible : {s['id']}")

async def tout():
    return [await dire(s) for s in segs]
res = asyncio.run(tout())

from faster_whisper import WhisperModel
w = WhisperModel("small", compute_type="int8")
for s in res:
    arabe = not re.search("[a-z]", s["texte"], re.I)
    t, _ = w.transcribe(str(sortie / f"{s['id']}.mp3"), language="ar" if arabe else "fr")
    s["entendu"] = " ".join(x.text.strip() for x in t)
    print(s["id"], "|", s["texte"], "|", s["entendu"], flush=True)
(sortie / "voix.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
