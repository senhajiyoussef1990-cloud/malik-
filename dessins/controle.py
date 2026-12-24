"""Contrôles d'un épisode rendu : planche d'images et repérage des images figées ou des sauts.
usage : python controle.py <video> planche <sortie.jpg> <début> <fin> <pas> [colonnes] | sauts"""
import subprocess, sys, cv2, numpy as np
V, Q = sys.argv[1], sys.argv[2]
if Q == "planche":
    o, a, b, p = sys.argv[3], *map(float, sys.argv[4:7]); n = int(sys.argv[7]) if len(sys.argv) > 7 else 10; w, h = 216, 384
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", V, "-vf", f"fps={1 / p},scale={w}:{h}:flags=area", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout; F = np.frombuffer(r, np.uint8).reshape(-1, h, w, 3).copy()
    for i, f in enumerate(F): cv2.putText(f, f"{a + i * p:.1f}", (6, 376), 0, .5, (0, 0, 0), 3); cv2.putText(f, f"{a + i * p:.1f}", (6, 376), 0, .5, (0, 255, 255), 1)
    F = list(F) + [np.zeros_like(F[0])] * (-len(F) % n); cv2.imwrite(o, np.vstack([np.hstack(F[i:i + n]) for i in range(0, len(F), n)])); print(len(F), "images")
else:
    w, h = 108, 192; p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", V, "-vf", f"scale={w}:{h}:flags=area", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE); D = []; q = None
    while True:
        r = p.stdout.read(w * h)
        if len(r) < w * h: break
        f = np.frombuffer(r, np.uint8).astype(np.float32); D.append(0 if q is None else float(np.abs(f - q).mean())); q = f
    D = np.array(D); print(len(D), "images"); fig = np.where(D[1:] < .004)[0] + 1; g = np.split(fig, np.where(np.diff(fig) > 1)[0] + 1) if len(fig) else []; print("figées :", [(round(x[0] / 60, 2), len(x)) for x in g if len(x) > 2])
    m = np.array([np.median(D[max(0, i - 6):i + 7]) for i in range(len(D))]); print("sauts :", [(round(i / 60, 2), round(float(D[i]), 1)) for i in range(1, len(D)) if D[i] > 6 and D[i] > 5 * m[i]])
