"""Extraits des vidéos de Grok qui servent de voix de référence"""
import subprocess, numpy as np
REF = {"mouton": [("39/videos/plan_01", .35, 5.0), ("39/videos/plan_03", .0, 4.8)], "renard": [("37/videos/plan_02", .45, 3.8), ("40/videos/plan_02", 1.45, 3.8)], "narrateur": [("39/videos/plan_07", 0, 5.7)]}
def son(f, sr, a=0, d=None): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), *(["-t", str(d)] if d else []), "-i", f, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
