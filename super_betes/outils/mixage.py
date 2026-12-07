"""Mixe les pistes [[fichier, début_s, volume], ...] en un WAV stéréo 48 kHz.
Usage : python mixage.py pistes.json durée_s sortie.wav  (numpy requis ; ffmpeg décode chaque fichier)."""
import json, subprocess, sys
import numpy as np
from scipy.io import wavfile
SR = 48000
pistes, duree, sortie = json.load(open(sys.argv[1])), float(sys.argv[2]), sys.argv[3]
mix = np.zeros(int(duree * SR) + SR, dtype=np.float32); cache = {}
for f, t0, vol in pistes:
    if f not in cache:
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
        cache[f] = np.frombuffer(raw, dtype=np.float32)
    x = cache[f] * vol; i = int(round(t0 * SR))
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), len(mix) - i)
    if n > 0: mix[i:i + n] += x[:n]
mix = mix[:int(duree * SR)]
pic = np.max(np.abs(mix)) or 1
if pic > .98: mix *= .98 / pic
wavfile.write(sortie, SR, (np.stack([mix, mix], 1) * 32767).astype(np.int16))
print("mix", len(pistes), "pistes,", round(duree, 1), "s, pic", round(float(pic), 2))
