"""Monte un clip animé par Grok sur nos voix : chaque mot du clip est calé sur le même mot de notre voix (donc la bouche suit), puis sous-titres et 1080x1920.
usage : /root/venvs/img/bin/python monte_grok.py <dossier de l'épisode> <clip.mp4> <mots du clip.json> <ligne:départ,…> <durée> <sortie.mp4>
Les mots du clip viennent de mots_grok.py (python3 du système)."""
import sys; ARGN = sys.argv[1:]
import cv2, json, subprocess, difflib, re, unicodedata, numpy as np
from moteur import *
import moteur as MO
DOS, CLIP, MG, LIG, DUR, SOR = ARGN; DUR = float(DUR); R = "/home/user/malik-"; FPS = 60
LIG = [(a.split(":")[0], float(a.split(":")[1])) for a in LIG.split(",")]; MOTS = json.load(open(f"{R}/{DOS}/mots.json")); GR = json.load(open(MG))
net = lambda m: re.sub(r"[^a-z]", "", unicodedata.normalize("NFD", m.lower().replace("’", "").replace("'", "")).encode("ascii", "ignore").decode())
NOUS = [(net(m), t + a, t + b) for k, t in LIG for m, a, b in MOTS[k]]; EUX = [(net(m), a, b) for m, a, b in GR if net(m)]
def ancres():
    """couples (instant chez nous, instant dans le clip) sur les mots reconnus des deux côtés"""
    A = []
    for i, j, n in difflib.SequenceMatcher(None, [m[0] for m in NOUS], [m[0] for m in EUX], autojunk=False).get_matching_blocks():
        for q in range(n): A += [(NOUS[i + q][1], EUX[j + q][1]), (NOUS[i + q][2], EUX[j + q][2])]
    print("mots calés", len(A) // 2, "sur", len(NOUS)); return A
A = ancres(); a0, a1 = A[0], (NOUS[-1][2], EUX[-1][2]); A = [(-1., a0[1] - a0[0] - 1.)] + A + ([a1] if a1[0] > A[-1][0] + .05 else []); A.append((A[-1][0] + 60, A[-1][1] + 60))
xs, ys = np.array([a[0] for a in A]), np.array([a[1] for a in A]); tt = np.arange(-1, DUR + 1, .01); y = np.interp(tt, xs, ys); k = np.exp(-.5 * (np.arange(-24, 25) / 8) ** 2); y = np.convolve(np.pad(y, 24, mode="reflect", reflect_type="odd"), k / k.sum(), "valid"); y = np.maximum.accumulate(y)
c = cv2.VideoCapture(CLIP); f0 = c.get(cv2.CAP_PROP_FPS); IM = []
while True:
    ok, i = c.read()
    if not ok: break
    IM.append(i)
def agrandi(i):
    h, w = i.shape[:2]; e = max(1080 / w, 1920 / h); g = cv2.resize(i, None, fx=e, fy=e, interpolation=cv2.INTER_LANCZOS4)[:, :]; u, v = (g.shape[0] - 1920) // 2, (g.shape[1] - 1080) // 2; g = g[u:u + 1920, v:v + 1080].astype(np.float32); return np.clip(g + .35 * (g - cv2.GaussianBlur(g, (0, 0), 1.6)), 0, 255)
ST = HB.SousTitres([(t, MOTS[k]) for k, t in LIG]); n = int(round(DUR * FPS)); s = np.clip(np.interp(np.arange(n) / FPS, tt, y), 0, (len(IM) - 1) / f0)
v = np.diff(s) * FPS; print("vitesse du clip : de", round(float(v.min()), 2), "à", round(float(v.max()), 2), "| extrait du clip", round(float(s[0]), 2), "à", round(float(s[-1]), 2))
fl = [f"[{q + 1}:a]aresample=48000,adelay={int(t * 1000)}:all=1[v{q}]" for q, (_, t) in enumerate(LIG)]; m = len(LIG)
fc = ";".join(fl) + ";" + "".join(f"[v{q}]" for q in range(m)) + f"amix=inputs={m}:normalize=0,apad,atrim=0:{DUR},loudnorm=I=-14:TP=-1.5:LRA=11[a]"
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", *sum([["-i", f"{R}/{DOS}/voix/{k}.mp3"] for k, _ in LIG], []), "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-t", str(DUR), "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", SOR], stdin=subprocess.PIPE)
av, g = -1, None
for q in range(n):
    i = int(round(s[q] * f0)); i = min(i, len(IM) - 1)
    if i != av: g = agrandi(IM[i]); av = i
    o = g.copy(); ST.pose(o, q / FPS); p.stdin.write(o.clip(0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print("ok", SOR)
