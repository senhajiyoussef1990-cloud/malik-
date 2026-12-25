"""Mots dits dans un clip de Grok, avec leurs instants. usage : HF_HUB_OFFLINE=1 python3 mots_grok.py clip.mp4 sortie.json"""
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
from chiffres import en_lettres
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
M = [[w.word.strip(), round(w.start, 2), round(w.end, 2)] for s in WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4).transcribe(a, language="fr", word_timestamps=True)[0] for w in s.words]; M = en_lettres(M)
json.dump(M, open(sys.argv[2], "w"), ensure_ascii=False); print(" ".join(m[0] for m in M))
