"""Étale un plan muet animé ici sur toute la durée d'une réplique du narrateur (les personnages gardent la bouche fermée), et pose sa voix dessus.
usage : /root/venvs/img/bin/python narre.py <plan.mp4> <sortie.mp4> <voix.wav> [début-fin en images]      mouvement continu à 60 images par seconde, demi-tours amortis si le plan est trop court"""
import sys, os, numpy as np, fluide as F
from double import lire, FPS, SR
P, O, v = sys.argv[1:4]; V = F.images(P); d, e = map(int, sys.argv[4].split("-")) if len(sys.argv) > 4 else (0, len(V)); V = V[d:e]; h, l = V[0].shape[:2]
y = np.concatenate([np.zeros(int(.3 * SR), np.float32), lire(v), np.zeros(int(.8 * SR), np.float32)]); T = int(np.ceil(len(y) / SR * FPS)); y = np.pad(y, (0, T * SR // FPS - len(y))); x = F.balade(len(V), T); print("  ", F.bilan(x)); x = F.a60(x)
w = f"/tmp/claude-0/s/045238460676/scratchpad/narre_{os.getpid()}.f32"; y.astype(np.float32).tofile(w); p = F.Plan(V); F.ecris(lambda k: p(x[k]), len(x), l, h, w, SR, O); os.remove(w); print("ok", O, f"{len(x) / F.FS:.2f} s")
