"""Étale un plan muet animé ici sur toute la durée d'une réplique du narrateur (les personnages gardent la bouche fermée), et pose sa voix dessus.
usage : /root/venvs/img/bin/python narre.py <plan.mp4> <sortie.mp4> <voix.wav> [début-fin en images]      moins de 12 dessins par seconde : le geste repart en arrière au lieu de ralentir encore"""
import sys, os, subprocess, numpy as np
from double import taille, lire, FPS, SR
P, O, v = sys.argv[1:4]; l, h, im = taille(P)
d, e = map(int, sys.argv[4].split("-")) if len(sys.argv) > 4 else (0, len(im)); y = np.concatenate([np.zeros(int(.3 * SR), np.float32), lire(v), np.zeros(int(.8 * SR), np.float32)]); T = int(np.ceil(len(y) / SR * FPS)); y = np.pad(y, (0, T * SR // FPS - len(y))); n = e - d
r = max(.5, (n - 1) / (T - 1)); x = np.arange(T) * r; x = np.where(x > n - 1, 2 * (n - 1) - x, x); F = d + np.clip(x.round(), 0, n - 1).astype(int); w = f"/tmp/claude-0/s/045238460676/scratchpad/narre_{os.getpid()}.f32"; y.astype(np.float32).tofile(w)
q = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{l}x{h}", "-r", str(FPS), "-i", "-", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", w, "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", O], stdin=subprocess.PIPE)
[q.stdin.write(im[i].tobytes()) for i in F]; q.stdin.close(); q.wait(); os.remove(w); print("ok", O, f"{T / FPS:.2f} s, {r * FPS:.0f} dessins par seconde")
