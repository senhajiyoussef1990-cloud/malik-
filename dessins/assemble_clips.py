"""Enchaîne les clips de Grok d'un épisode avec LEURS voix (on ne les remplace plus), et ajoute les sous-titres au texte exact.
usage : /root/venvs/img/bin/python assemble_clips.py <épisode> <premier plan> <dernier plan> <sortie.mp4>"""
import sys; ARGN = sys.argv[1:]
import time, pickle, cv2, json, subprocess, difflib, re, unicodedata, os, numpy as np
from moteur import *
import grok_plans as GP, tv_grok as TV, habille_grok as HG, fluide as FL
EP, P0, P1, SOR = int(ARGN[0]), int(ARGN[1]), int(ARGN[2]), ARGN[3]; FPS = 60; DOS = GP.R_ + GP.DOS[EP]; GK = f"{GP.R_}Grok/episode_{EP}/videos"
TMP = f"/tmp/claude-0/s/045238460676/scratchpad/asm{EP}"; os.makedirs(TMP, exist_ok=True); FIN = "Arrête de suivre les moutons. Suis le renard… et pense par toi-même !"
TXT = {l["id"]: l["text"] for l in json.load(open(f"{DOS}/lignes.json"))}; TXT["fin"] = FIN; ORD = {o["plan"]: o for o in json.load(open(GP.R_ + "Grok/ordres.json")) if o["episode"] == EP}
from mots_cales import net, jetons, cale; from assemble_clips_outils import agrandi
EMP = GP.emprunts(EP)
for k, (e_, n_) in EMP.items(): ORD[k] = next(o for o in json.load(open(GP.R_ + "Grok/ordres.json")) if (o["episode"], o["plan"]) == (e_, n_))
PROPRES = [n for n in sorted(ORD) if n not in EMP]
def lieu_de(n): return EMP.get(n, (EP, n))
def refait(n): a = "grok/{}_plan_{:02d}_redouble.mp4".format(*lieu_de(n)); return a if os.path.exists(a) else None                      # plan de Grok redoublé d'une seule traite (sa voix est dedans)
def clip(n): e_, n_ = lieu_de(n); a = f"grok/{e_}_plan_{n_:02d}_corrige.mp4"; return refait(n) or a if refait(n) or os.path.exists(a) else f"{GP.R_}Grok/episode_{e_}/videos/plan_{n_:02d}.mp4"       # clip retouché ici s'il existe
def son(n): a = "voix_grok/{}_{:02d}.wav".format(*lieu_de(n)); return a if os.path.exists(a) and not refait(n) else clip(n)                       # voix remise au timbre de référence (meme_voix.py)
def nb(n): return "Black and white" in ORD[n]["consigne"]                                                      # plan de la fable, joué dans la télé
TELE = next(n for n in sorted(ORD) if "/dos." in ORD[n]["image"]); ENT, SORT = 1.35, 1.15
def ecoute(n):
    v = son(n); j = f"{TMP}/mots_{n:02d}.json"
    if not os.path.exists(j) or os.path.getmtime(j) < os.path.getmtime(v): subprocess.run(["python3", "mots_grok.py", v, j], env=dict(os.environ, HF_HUB_OFFLINE="1"), check=True, stdout=subprocess.DEVNULL)
    return [(net(m), a, b) for m, a, b in json.load(open(j)) if net(m)]
def prepare():
    T, t = [], 0.; V = [n for n in PROPRES if P0 <= n <= P1]
    if 90 in EMP and any(nb(n) for n in V) and not nb(V[0]): V.insert(next(k for k, n in enumerate(V) if nb(n)), 90)                                  # la télé s'allume juste avant la fable
    if 91 in EMP and P1 >= PROPRES[-1]: V.append(91)
    N = [n for n in V if os.path.exists(clip(n))]; M = [n for n in V if n not in N]; print("plans pas encore reçus :", M) if M else None; tv = os.path.exists(clip(TELE))
    for r_, n in enumerate(N):
        entree = ENT if tv and nb(n) and (r_ == 0 or not nb(N[r_ - 1])) and N[0] != n else 0; sortie = SORT if tv and nb(n) and r_ + 1 < len(N) and not nb(N[r_ + 1]) else 0
        c = cv2.VideoCapture(clip(n)); f0 = c.get(cv2.CAP_PROP_FPS); fin = c.get(cv2.CAP_PROP_FRAME_COUNT) / f0; ids = ORD[n]["voix"]
        if ids:
            eux = ecoute(n); J = [(k, m) for k in ids for m in jetons(TXT[k])]; C_, ok = cale([m for _, m in J], eux); a = max(0., eux[0][1] - (.30 if n == P0 else .16)); b = min(fin, eux[-1][2] + .34); S = [[k, [[m, x - a, y - a] for (q, m), (x, y) in zip(J, C_) if q == k]] for k in ids]
            print(f"plan {n:2d} : texte reconnu à {ok:.0%}, coupe {a:.2f} à {b:.2f} s" + ("   << À RÉÉCOUTER : " + " ".join(m[0] for m in eux) if ok < .9 else ""))
        else: a, b, S = 0., min(fin, 3.4), []
        if n == TELE: a, b = .9, TV.T0
        if sortie: b = min(fin, b + .7)
        if EP != 39 and r_ + 1 < len(N) and N[r_ + 1] == 90: b = min(fin, b + 1.)                              # le renard lève la télécommande
        if "fin" in ids: b = fin                                                                                # le clin d'œil du renard, en entier
        if "s09a" in ids: b = a + S[-1][1][-1][2] + .1 + 3.05                                                   # trois secondes pour réfléchir
        d = round((b - a) * FPS) / FPS; T.append(dict(n=n, t=t, a=a, d=d, S=S, f0=f0, entree=entree, sortie=sortie)); t += d
    return T, t
def rend(p):
    cv2.setNumThreads(1)
    def lit(f):
        c = cv2.VideoCapture(f); R = []
        while True:
            ok, i = c.read()
            if not ok: return R
            R.append(i)
    IM = lit(clip(p["n"])); VUE = FL.Plan(IM); PI, vp = (lit(clip(TELE)), -1) if p["entree"] or p["sortie"] else (None, -1); VPI = FL.Plan(PI) if PI else None; FO = TV.ecran(agrandi(PI[72]).astype(np.uint8)) if PI else None
    ST = HB.SousTitres([(S[0][1], [[m, x - S[0][1], y - S[0][1]] for m, x, y in S]) for _, S in p["S"]]) if p["S"] else None
    w = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", f"{TMP}/p{p['n']:02d}.mp4"], stdin=subprocess.PIPE); av = -1
    for q in range(int(round(p["d"] * FPS))):
        i = (p["a"] + q / FPS) * p["f0"]; nf = len(IM) - 1                                                      # position continue : les images entre deux dessins sont calculées (fluide.py)
        if i > nf: L = min(nf, 1.3 * p["f0"]); i = nf - L * (1 - math.cos(math.pi * .5 * (i - nf) / L)) / 2       # attente : aller-retour lent et amorti sur la fin du plan, le personnage reste vivant
        if abs(i - round(i)) < .05: i = round(i)
        if i != av: g = agrandi(VUE(i)); av = i
        o = g.copy(); t = q / FPS; k = t / p["entree"] if t < p["entree"] else (p["d"] - t) / p["sortie"] if p["d"] - t < p["sortie"] else 1
        if k < 1:                                                                                              # la caméra entre dans la télé, ou en ressort
            j = (TV.T0 + (t if t < p["entree"] else p["sortie"] - (p["d"] - t)) * (TV.T1 - TV.T0) / ENT) * 24
            if j != vp: pi = agrandi(VPI(j)).astype(np.uint8); al = TV.allume(pi, FO); vp = j
            o = TV.image(pi, al, g.astype(np.uint8), k, min(1, t / .25) if t < p["entree"] else 1)
        HG.pose(o, p, t, EP)
        if ST: ST.pose(o, q / FPS)
        w.stdin.write(o.clip(0, 255).astype(np.uint8).tobytes())
    w.stdin.close(); assert w.wait() == 0
def niveau(p):
    """volume de la parole du plan, pour que toutes les voix aient la même force"""
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{p['a']:.3f}", "-t", f"{p['d']:.3f}", "-i", son(p["n"]), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768; r = np.sqrt(np.convolve(y ** 2, np.ones(800) / 800, "same")); r = r[r > r.max() * .25]; return 20 * math.log10(float(np.sqrt((r ** 2).mean())) + 1e-6)
if __name__ == "__main__" and len(ARGN) > 4: rend(pickle.load(open(ARGN[4], "rb"))); sys.exit()
FOND = "-30"
if __name__ == "__main__":
    T, TOT = prepare(); J = []
    if P0 == 1: open(SOR.replace(".mp4", ".srt"), "w").write(HB.SousTitres([(p["t"] + S[0][1], [[m, x - S[0][1], y - S[0][1]] for m, x, y in S]) for p in T for _, S in p["S"]]).srt())
    for p in T:
        while sum(j.poll() is None for j in J) >= int(os.environ.get("PAR", 3)): time.sleep(.3)
        pk, mp, im = f"{TMP}/p{p['n']:02d}.pkl", f"{TMP}/p{p['n']:02d}.mp4", {k: v for k, v in p.items() if k != "t"}
        if os.path.exists(mp) and os.path.exists(pk) and {k: v for k, v in pickle.load(open(pk, "rb")).items() if k != "t"} == im and os.path.getmtime(mp) > max(os.path.getmtime(f) for f in (clip(p["n"]), "tv_grok.py", "habille_grok.py", "fluide.py", *([clip(TELE)] if p["entree"] or p["sortie"] else []))): continue      # image inchangée
        pickle.dump(p, open(pk, "wb")); J.append(subprocess.Popen([sys.executable, "assemble_clips.py", *ARGN[:4], f"{TMP}/p{p['n']:02d}.pkl"]))
    assert all(j.wait() == 0 for j in J), "un plan n'a pas été calculé"
    open(TMP + "/l.txt", "w").write("".join(f"file {TMP}/p{p['n']:02d}.mp4\n" for p in T)); m = len(T)
    fc = ";".join(f"[{q + 1}:a]atrim={p['a']:.3f}:{p['a'] + p['d']:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume={(-18 - niveau(p)) if p['S'] else 0:.1f}dB,apad=whole_dur={p['d']:.3f},afade=t=in:d=0.03,afade=t=out:st={p['d'] - .06:.3f}:d=0.06[v{q}]" for q, p in enumerate(T)) + ";" + "".join(f"[v{q}]" for q in range(m)) + f"concat=n={m}:v=0:a=1[voix]"; FX = [(k, p["t"] + x, g) for p in T for k, x, g in HG.bruits(p, EP)]; assert sum(k == "ding" for k, *_ in FX) <= 1; XF = [f"{GP.R_}outils_commun/sfx_{k}.wav" if os.path.exists(f"{GP.R_}outils_commun/sfx_{k}.wav") else f"{GP.R_}neuf99/audio/sfx_{k}.wav" for k, *_ in FX]
    fc += "".join(f";[{m + 1 + i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g * .5},adelay={max(0, int(x * 1000))}:all=1[x{i}]" for i, (k, x, g) in enumerate(FX)) + ";[voix]" + "".join(f"[x{i}]" for i in range(len(FX))) + f"amix=inputs={len(FX) + 1}:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,volume=1.2dB,alimiter=limit=0.84:level=false[{'a' if EP in (34, 39) else 'sec'}]"
    if EP not in (34, 39): fc += f";anoisesrc=color=brown:r=48000:d={TOT:.3f}:seed=7:a=.5,highpass=f=70,lowpass=f=1100,volume=FONDdB,aformat=channel_layouts=stereo[fond];[sec]aresample=48000[sec2];[sec2][fond]amix=inputs=2:duration=first:normalize=0[a]".replace("FOND", FOND)      # clips animés ici : muets, on ajoute le léger bruit de pièce des clips de Grok
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", TMP + "/l.txt", *sum([["-i", son(p["n"])] for p in T], []), *sum([["-i", f] for f in XF], []), "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-t", f"{TOT:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", SOR], check=True); print("ok", SOR, round(TOT, 2), "s")
