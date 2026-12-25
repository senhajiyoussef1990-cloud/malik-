"""Enchaîne les clips de Grok d'un épisode sur nos voix. usage : /root/venvs/img/bin/python assemble_grok.py <épisode> <premier plan> <dernier plan> <sortie.mp4>
Chaque mot dit dans le clip est calé sur le même mot de notre voix. Les plans muets (narrateur) sont étalés sur la durée de la voix."""
import sys; ARGN = sys.argv[1:]
import time, cv2, json, subprocess, difflib, re, unicodedata, os, numpy as np
import pickle
from moteur import *
import grok_plans as GP
EP, P0, P1, SOR = int(ARGN[0]), int(ARGN[1]), int(ARGN[2]), ARGN[3]; FPS = 60; DOS = GP.R_ + GP.DOS[EP]; GK = f"{GP.R_}Grok/episode_{EP}/videos"
TMP = f"/tmp/claude-0/s/045238460676/scratchpad/asm{EP}"; os.makedirs(TMP, exist_ok=True)
QUI = {l["id"]: l["who"] for l in json.load(open(f"{DOS}/lignes.json"))}; MOTS = json.load(open(f"{DOS}/mots.json")); ORD = {o["plan"]: o for o in json.load(open(GP.R_ + "Grok/ordres.json")) if o["episode"] == EP}
net = lambda m: re.sub(r"[^a-z]", "", unicodedata.normalize("NFD", m.lower().replace("’", "").replace("'", "")).encode("ascii", "ignore").decode())
def mots_clip(n):
    """mots dits dans le clip (faster-whisper, python du système), gardés en cache tant que le clip ne change pas"""
    v = f"{GK}/plan_{n:02d}.mp4"; j = f"{TMP}/mots_{n:02d}.json"
    if not os.path.exists(j) or os.path.getmtime(j) < os.path.getmtime(v): subprocess.run(["python3", "mots_grok.py", v, j], env=dict(os.environ, HF_HUB_OFFLINE="1"), check=True)
    return [(net(m), a, b) for m, a, b in json.load(open(j)) if net(m)]
def prepare():
    """place les voix : petit temps avant la première, 0,28 s entre deux répliques, court silence avant la coupe"""
    T, t = [], 0.
    for n in range(P0, P1 + 1):
        u, L = .30 if n == P0 else .16, []
        for k in ORD[n]["voix"]: L.append((k, round(u, 3))); u += MOTS[k][-1][2] + .28
        d = round((u - .28 + .24) * FPS) / FPS; T.append(dict(n=n, t=t, d=d, L=L, muet=all(QUI[k] == "narr" for k, _ in L))); t += d
    return T, t
def temps(p):
    """instant du clip pour chaque image du plan"""
    v = f"{GK}/plan_{p['n']:02d}.mp4"; c = cv2.VideoCapture(v); f0 = c.get(cv2.CAP_PROP_FPS); N = int(c.get(cv2.CAP_PROP_FRAME_COUNT)); fin = (N - 1) / f0; n = int(round(p["d"] * FPS)); q = np.arange(n) / FPS
    if p["muet"]: return np.clip(q * min(max(fin / p["d"], .75), 1.5), 0, fin), f0
    dit = [(net(m), t + a, t + b) for k, t in p["L"] if QUI[k] != "narr" for m, a, b in MOTS[k]]; eux = mots_clip(p["n"]); A = []
    for i, j, m in difflib.SequenceMatcher(None, [x[0] for x in dit], [x[0] for x in eux], autojunk=False).get_matching_blocks():
        for r in range(m): A += [(dit[i + r][1], eux[j + r][1]), (dit[i + r][2], eux[j + r][2])]
    print(f"plan {p['n']} : {len(A) // 2} mots calés sur {len(dit)}"); d0, e0 = dit[0], eux[0]
    if A[0][0] > d0[1] + .02: A = [(d0[1], e0[1])] + A
    if dit[-1][2] > A[-1][0] + .02: A.append((dit[-1][2], max(eux[-1][2], A[-1][1] + .01)))
    narr = QUI[p["L"][0][0]] == "narr"; A = ([(0., 0.)] if narr else [(-1., A[0][1] - A[0][0] - 1.)]) + A + [(A[-1][0] + 60, A[-1][1] + 60)]
    xs, ys = np.array([a[0] for a in A]), np.array([a[1] for a in A]); tt = np.arange(-1, p["d"] + 1, .01); y = np.interp(tt, xs, ys); z = y
    for g in (8, 12, 17, 23):                                                 # lissage : plus fort seulement si une pause du clip ferait un mouvement trop rapide
        r = 3 * g; k = np.exp(-.5 * (np.arange(-r, r + 1) / g) ** 2); y = np.maximum.accumulate(np.convolve(np.pad(z, r, mode="reflect", reflect_type="odd"), k / k.sum(), "valid")); s = np.clip(np.interp(q, tt, y), 0, fin); w = np.diff(s) * FPS
        if w.max() < 2.4: break
    print(f"   vitesse {w.min():.2f} à {w.max():.2f}, clip de {s[0]:.2f} à {s[-1]:.2f} s"); return s, f0
def agrandi(i):
    h, w = i.shape[:2]; e = max(1080 / w, 1920 / h); g = cv2.resize(i, None, fx=e, fy=e, interpolation=cv2.INTER_LANCZOS4); u, v = (g.shape[0] - 1920) // 2, (g.shape[1] - 1080) // 2; g = g[u:u + 1920, v:v + 1080].astype(np.float32); return np.clip(g + .35 * (g - cv2.GaussianBlur(g, (0, 0), 1.6)), 0, 255)
def rend(p):
    cv2.setNumThreads(1); s, f0 = p["s"], p["f0"]; c = cv2.VideoCapture(f"{GK}/plan_{p['n']:02d}.mp4"); IM = []
    alt = f"grok/{EP}_plan_{p['n']:02d}_corrige.mp4"
    if os.path.exists(alt): c = cv2.VideoCapture(alt)                       # clip retouché ici (ex. jambes du renard)
    while True:
        ok, i = c.read()
        if not ok: break
        IM.append(i)
    ST = HB.SousTitres([(t, MOTS[k]) for k, t in p["L"]]) if p["L"] else None; o_ = f"{TMP}/p{p['n']:02d}.mp4"; w = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", o_], stdin=subprocess.PIPE); av = -1
    for q in range(len(s)):
        i = min(int(round(s[q] * f0)), len(IM) - 1)
        if i != av: g = agrandi(IM[i]); av = i
        o = g.copy()
        if ST: ST.pose(o, q / FPS)
        w.stdin.write(o.clip(0, 255).astype(np.uint8).tobytes())
    w.stdin.close(); w.wait(); return o_
if __name__ == "__main__" and len(ARGN) > 4:                                  # un seul plan, dans son propre programme (un partage de mémoire bloquait OpenCV)
    rend(pickle.load(open(ARGN[4], "rb"))); sys.exit()
if __name__ == "__main__":
    T, TOT = prepare()
    for p in T: p["s"], p["f0"] = temps(p)
    F, J = [], []
    for p in T:
        while sum(j.poll() is None for j in J) >= 3: time.sleep(.3)
        pickle.dump(p, open(f"{TMP}/p{p['n']:02d}.pkl", "wb")); J.append(subprocess.Popen([sys.executable, "assemble_grok.py", *ARGN[:4], f"{TMP}/p{p['n']:02d}.pkl"])); F.append(f"{TMP}/p{p['n']:02d}.mp4")
    assert all(j.wait() == 0 for j in J), "un plan n'a pas été calculé"
    open(TMP + "/l.txt", "w").write("".join(f"file {f}\n" for f in F)); V = [(k, p["t"] + t) for p in T for k, t in p["L"]]; m = len(V)
    fc = ";".join(f"[{q + 1}:a]aresample=48000,adelay={int(t * 1000)}:all=1[v{q}]" for q, (_, t) in enumerate(V)) + ";" + "".join(f"[v{q}]" for q in range(m)) + f"amix=inputs={m}:normalize=0,apad,atrim=0:{TOT:.3f},loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", TMP + "/l.txt", *sum([["-i", f"{DOS}/voix/{k}.mp3"] for k, _ in V], []), "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-t", f"{TOT:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", SOR], check=True); print("ok", SOR, round(TOT, 2), "s", [(p["n"], round(p["t"], 2)) for p in T])
