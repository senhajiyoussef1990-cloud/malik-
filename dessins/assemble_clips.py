"""Enchaîne les clips de Grok d'un épisode avec LEURS voix (on ne les remplace plus), et ajoute les sous-titres au texte exact.
usage : /root/venvs/img/bin/python assemble_clips.py <épisode> <premier plan> <dernier plan> <sortie.mp4>"""
import sys; ARGN = sys.argv[1:]
import time, pickle, cv2, json, subprocess, difflib, re, unicodedata, os, numpy as np
from moteur import *
import grok_plans as GP, tv_grok as TV
EP, P0, P1, SOR = int(ARGN[0]), int(ARGN[1]), int(ARGN[2]), ARGN[3]; FPS = 60; DOS = GP.R_ + GP.DOS[EP]; GK = f"{GP.R_}Grok/episode_{EP}/videos"
TMP = f"/tmp/claude-0/s/045238460676/scratchpad/asm{EP}"; os.makedirs(TMP, exist_ok=True); FIN = "Arrête de suivre les moutons. Suis le renard… et pense par toi-même !"
TXT = {l["id"]: l["text"] for l in json.load(open(f"{DOS}/lignes.json"))}; TXT["fin"] = FIN; ORD = {o["plan"]: o for o in json.load(open(GP.R_ + "Grok/ordres.json")) if o["episode"] == EP}
net = lambda m: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", m.lower().replace("’", "").replace("'", "")).encode("ascii", "ignore").decode())
def clip(n): a = f"grok/{EP}_plan_{n:02d}_corrige.mp4"; return a if os.path.exists(a) else f"{GK}/plan_{n:02d}.mp4"       # clip retouché ici s'il existe
def son(n): a = f"voix_grok/{EP}_{n:02d}.wav"; return a if os.path.exists(a) else clip(n)                       # voix remise au timbre de référence (meme_voix.py)
def nb(n): return "Black and white" in ORD[n]["consigne"]                                                      # plan de la fable, joué dans la télé
TELE = next(n for n in sorted(ORD) if "/dos." in ORD[n]["image"]); ENT, SORT = 1.35, 1.15
def ecoute(n):
    v = son(n); j = f"{TMP}/mots_{n:02d}.json"
    if not os.path.exists(j) or os.path.getmtime(j) < os.path.getmtime(v): subprocess.run(["python3", "mots_grok.py", v, j], env=dict(os.environ, HF_HUB_OFFLINE="1"), check=True, stdout=subprocess.DEVNULL)
    return [(net(m), a, b) for m, a, b in json.load(open(j)) if net(m)]
def jetons(t):
    """mots du texte exact ; la ponctuation isolée (« ! », « ? ») reste collée au mot d'avant"""
    r = []
    for m in t.split():
        if net(m) or not r: r.append(m)
        else: r[-1] += " " + m
    return r
def cale(txt, eux):
    """donne à chaque mot du texte exact l'instant où Grok le dit ; signale ce qui n'a pas été reconnu"""
    a, b = [net(m) for m in txt], []
    for m in eux: b.append(m)
    T = [None] * len(a); la, lb = "".join(a), "".join(m[0] for m in b); pa = [i for i, m in enumerate(a) for _ in m]; pb = [i for i, m in enumerate(b) for _ in m[0]]
    for i, j, n in difflib.SequenceMatcher(None, la, lb, autojunk=False).get_matching_blocks():                        # au niveau des lettres : « m 'a écrit » = « m'a écrit »
        for r in range(n):
            q, w = pa[i + r], b[pb[j + r]]; T[q] = (min(T[q][0], w[1]), max(T[q][1], w[2])) if T[q] else (w[1], w[2])
    ex = [0] * len(a)
    for i, j, n in difflib.SequenceMatcher(None, la, lb, autojunk=False).get_matching_blocks():
        for q in range(n): ex[pa[i + q]] += 1
    faux = [m for m, x, k in zip(txt, a, ex) if k < len(x) and not re.fullmatch(r"\d+|un|deux|trois|dix|cent|mille", x)]; print("   mots à réécouter :", faux) if faux else None      # mal prononcé, ou seulement mal reconnu
    vus = [k for k, x in enumerate(T) if x]; R = []
    for k in range(len(T)):
        if T[k]: R.append(T[k]); continue
        av = max([v for v in vus if v < k], default=None); ap = min([v for v in vus if v > k], default=None); x = T[av][1] if av is not None else eux[0][1]; y = T[ap][0] if ap is not None else eux[-1][2]; n = (ap if ap is not None else len(T)) - (av if av is not None else -1) - 1; r = k - (av if av is not None else -1) - 1; y = max(y, x + .08 * n); R.append((x + (y - x) * r / n, x + (y - x) * (r + 1) / n))
    return R, difflib.SequenceMatcher(None, la, lb, autojunk=False).ratio()
def prepare():
    T, t = [], 0.; N = [n for n in range(P0, P1 + 1) if os.path.exists(clip(n))]; M = [n for n in range(P0, P1 + 1) if n not in N]; print("plans pas encore reçus :", M) if M else None; tv = os.path.exists(clip(TELE))
    for r_, n in enumerate(N):
        entree = ENT if tv and nb(n) and (r_ == 0 or not nb(N[r_ - 1])) and N[0] != n else 0; sortie = SORT if tv and nb(n) and r_ + 1 < len(N) and not nb(N[r_ + 1]) else 0
        c = cv2.VideoCapture(clip(n)); f0 = c.get(cv2.CAP_PROP_FPS); fin = c.get(cv2.CAP_PROP_FRAME_COUNT) / f0; ids = ORD[n]["voix"]
        if ids:
            eux = ecoute(n); J = [(k, m) for k in ids for m in jetons(TXT[k])]; C_, ok = cale([m for _, m in J], eux); a = max(0., eux[0][1] - (.30 if n == P0 else .16)); b = min(fin, eux[-1][2] + .34); S = [[k, [[m, x - a, y - a] for (q, m), (x, y) in zip(J, C_) if q == k]] for k in ids]
            print(f"plan {n:2d} : texte reconnu à {ok:.0%}, coupe {a:.2f} à {b:.2f} s" + ("   << À RÉÉCOUTER : " + " ".join(m[0] for m in eux) if ok < .9 else ""))
        else: a, b, S = 0., min(fin, 3.4), []
        if n == TELE: a, b = .9, TV.T0
        if sortie: b = min(fin, b + .7)
        d = round((b - a) * FPS) / FPS; T.append(dict(n=n, t=t, a=a, d=d, S=S, f0=f0, entree=entree, sortie=sortie)); t += d
    return T, t
def agrandi(i):
    h, w = i.shape[:2]; e = max(1080 / w, 1920 / h); g = cv2.resize(i, None, fx=e, fy=e, interpolation=cv2.INTER_LANCZOS4); u, v = (g.shape[0] - 1920) // 2, (g.shape[1] - 1080) // 2; g = g[u:u + 1920, v:v + 1080].astype(np.float32); return np.clip(g + .35 * (g - cv2.GaussianBlur(g, (0, 0), 1.6)), 0, 255)
def rend(p):
    cv2.setNumThreads(1)
    def lit(f):
        c = cv2.VideoCapture(f); R = []
        while True:
            ok, i = c.read()
            if not ok: return R
            R.append(i)
    IM = lit(clip(p["n"])); PI, vp = (lit(clip(TELE)), -1) if p["entree"] or p["sortie"] else (None, -1); FO = TV.ecran(agrandi(PI[72]).astype(np.uint8)) if PI else None
    ST = HB.SousTitres([(S[0][1], [[m, x - S[0][1], y - S[0][1]] for m, x, y in S]) for _, S in p["S"]]) if p["S"] else None
    w = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", f"{TMP}/p{p['n']:02d}.mp4"], stdin=subprocess.PIPE); av = -1
    for q in range(int(round(p["d"] * FPS))):
        i = min(int((p["a"] + q / FPS) * p["f0"] + 1e-6), len(IM) - 1)
        if i != av: g = agrandi(IM[i]); av = i
        o = g.copy(); t = q / FPS; k = t / p["entree"] if t < p["entree"] else (p["d"] - t) / p["sortie"] if p["d"] - t < p["sortie"] else 1
        if k < 1:                                                                                              # la caméra entre dans la télé, ou en ressort
            j = int((TV.T0 + (t if t < p["entree"] else p["sortie"] - (p["d"] - t)) * (TV.T1 - TV.T0) / ENT) * 24)
            if j != vp: pi = agrandi(PI[j]).astype(np.uint8); al = TV.allume(pi, FO); vp = j
            o = TV.image(pi, al, g.astype(np.uint8), k, min(1, t / .25) if t < p["entree"] else 1)
        if ST: ST.pose(o, q / FPS)
        w.stdin.write(o.clip(0, 255).astype(np.uint8).tobytes())
    w.stdin.close(); assert w.wait() == 0
def niveau(p):
    """volume de la parole du plan, pour que toutes les voix aient la même force"""
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{p['a']:.3f}", "-t", f"{p['d']:.3f}", "-i", son(p["n"]), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768; r = np.sqrt(np.convolve(y ** 2, np.ones(800) / 800, "same")); r = r[r > r.max() * .25]; return 20 * math.log10(float(np.sqrt((r ** 2).mean())) + 1e-6)
if __name__ == "__main__" and len(ARGN) > 4: rend(pickle.load(open(ARGN[4], "rb"))); sys.exit()
if __name__ == "__main__":
    T, TOT = prepare(); J = []
    for p in T:
        while sum(j.poll() is None for j in J) >= 3: time.sleep(.3)
        pk, mp, im = f"{TMP}/p{p['n']:02d}.pkl", f"{TMP}/p{p['n']:02d}.mp4", {k: v for k, v in p.items() if k != "t"}
        if os.path.exists(mp) and os.path.exists(pk) and {k: v for k, v in pickle.load(open(pk, "rb")).items() if k != "t"} == im and os.path.getmtime(mp) > max(os.path.getmtime(f) for f in (clip(p["n"]), "tv_grok.py")): continue      # image inchangée
        pickle.dump(p, open(pk, "wb")); J.append(subprocess.Popen([sys.executable, "assemble_clips.py", *ARGN[:4], f"{TMP}/p{p['n']:02d}.pkl"]))
    assert all(j.wait() == 0 for j in J), "un plan n'a pas été calculé"
    open(TMP + "/l.txt", "w").write("".join(f"file {TMP}/p{p['n']:02d}.mp4\n" for p in T)); m = len(T)
    fc = ";".join(f"[{q + 1}:a]atrim={p['a']:.3f}:{p['a'] + p['d']:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume={(-18 - niveau(p)) if p['S'] else 0:.1f}dB,afade=t=in:d=0.03,afade=t=out:st={p['d'] - .06:.3f}:d=0.06[v{q}]" for q, p in enumerate(T)) + ";" + "".join(f"[v{q}]" for q in range(m)) + f"concat=n={m}:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", TMP + "/l.txt", *sum([["-i", son(p["n"])] for p in T], []), "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-t", f"{TOT:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", SOR], check=True); print("ok", SOR, round(TOT, 2), "s")
