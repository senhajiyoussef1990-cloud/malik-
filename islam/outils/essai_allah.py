#!/usr/bin/env python3
"""Plusieurs prononciations de اللَّه par la même voix, seules puis dans une phrase française."""
import asyncio, json, subprocess, sys
from pathlib import Path
import edge_tts, numpy as np
from faster_whisper import WhisperModel
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); HZ = 24000; AR, FR = "ar-SA-HamedNeural", "fr-FR-RemyMultilingualNeural"
async def dire(t, v, r):
    for _ in range(4):
        try:
            son, mots = b"", []
            async for m in edge_tts.Communicate(t, v, rate=r, boundary="WordBoundary").stream():
                if m["type"] == "audio": son += m["data"]
                elif m["type"] == "WordBoundary": mots.append((m["text"], m["offset"] / 1e7, m["duration"] / 1e7))
            x = subprocess.run(["ffmpeg", "-v", "error", "-i", "-", "-ar", str(HZ), "-ac", "1", "-f", "f32le", "-"], input=son, stdout=subprocess.PIPE, check=True).stdout
            return np.frombuffer(x, np.float32), mots
        except Exception as e: print(t, e); await asyncio.sleep(3)
def net(x, fin=.22):
    f = np.flatnonzero(np.abs(x) > .004); x = x[max(0, f[0] - 900):min(len(x), f[-1] + int(HZ * fin))].copy()
    x *= .09 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)); x[:200] *= np.linspace(0, 1, 200); x[-1200:] *= np.linspace(1, 0, 1200); return x
# nom : (texte, débit, mot à garder : None = tout)
V = {"actuel": ("اللَّه", "-6%", None), "sans-voyelles": ("الله", "-6%", None), "sans-voyelles-lent": ("الله.", "-20%", None), "avec-damma": ("اللَّهُ", "-15%", None),
     "hamza": ("أَللَّه", "-12%", None), "apres-huwa": ("هُوَ اللَّه", "-12%", -1), "apres-ya": ("يَا اللَّه", "-12%", -1), "apres-qala": ("قَالَ الله", "-12%", -1), "apres-abdu": ("عَبْدُ الله", "-12%", -1)}
def sauver(n, x): subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(HZ), "-ac", "1", "-i", "-", str(out / f"{n}.flac")], input=x.astype(np.float32).tobytes(), check=True)
async def tout():
    a, _ = await dire("Attester qu'il n'y a de dieu que", FR, "-6%"); b, _ = await dire("et que cette leçon parle de Lui.", FR, "-6%"); res = []; w = WhisperModel("small", compute_type="int8")
    for n, (t, r, k) in V.items():
        x, m = await dire(t, AR, r); brut = m
        if k is not None: x = x[max(0, int((m[k][1] - .02) * HZ)):]
        x = net(x); sauver(n, x); p = np.concatenate([net(a, .05), np.zeros(1700), x, np.zeros(4000)]); sauver(n + "-phrase", p)
        h = [" ".join(s.text for s in w.transcribe(str(out / f"{f}.flac"), language=l)[0]) for f, l in ((n, "ar"), (n + "-phrase", "fr"))]
        res.append(dict(nom=n, texte=t, debit=r, duree=round(len(x) / HZ, 2), mots=brut, entendu=h)); print(res[-1], flush=True)
    (out / "essai.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
asyncio.run(tout())
