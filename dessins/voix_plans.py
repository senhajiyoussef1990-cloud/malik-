"""Met les voix de tous les plans reçus au timbre de référence du mouton, du renard et du narrateur (voix de Grok), et répare les mots mal dits.
usage : /root/venvs/cb/bin/python voix_plans.py <épisode> [plan …]      résultat : voix_grok/<ép>_<plan>.wav"""
import sys, os, json, subprocess, time, glob, numpy as np, librosa, soundfile as sf
import grok_plans as GP; from mots_cales import net, jetons, cale
EP = int(sys.argv[1]); DOS = GP.R_ + GP.DOS[EP]; SR = 24000; REFV = {"mouton": "mouton", "renard": "renard", "narr": "narrateur"}
# mots mal dits par Grok : (épisode, plan) : [(réplique, premier mot, dernier mot)], repris de notre enregistrement puis mis à la voix de Grok
MOTS = {(39, 9): [("s07a", "Sur|prénom", None)], (39, 1): [("s01a", "de|l'argent", None)], (39, 21): [("s18a", "en|commentaire", None)], (39, 11): [("s09a", "ne|prénom", None)]}
TX = {l["id"]: l for l in json.load(open(f"{DOS}/lignes.json"))}; TX["fin"] = dict(who="renard", text="Arrête de suivre les moutons. Suis le renard… et pense par toi-même !"); MO = json.load(open(f"{DOS}/mots.json"))
ORD = {o["plan"]: o for o in json.load(open(GP.R_ + "Grok/ordres.json")) if o["episode"] == EP}; TMP = f"/tmp/claude-0/s/045238460676/scratchpad/vp{EP}"; os.makedirs(TMP, exist_ok=True); os.makedirs("voix_grok", exist_ok=True)
clip = lambda n: f"{GP.R_}Grok/episode_{EP}/videos/plan_{n:02d}.mp4"; sortie = lambda n: f"voix_grok/{EP}_{n:02d}.wav"
def lire(f, sr=SR): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
def vieux(n): return os.path.exists(clip(n)) and (not os.path.exists(sortie(n)) or os.path.getmtime(sortie(n)) < os.path.getmtime(clip(n)))
PL = [int(p) for p in sys.argv[2:]] or [n for n in sorted(ORD) if vieux(n)]; PL = [n for n in PL if ORD[n]["voix"] and any(TX[k]["who"] in REFV for k in ORD[n]["voix"])]; print("plans", PL)
J = [subprocess.Popen(["python3", "mots_grok.py", clip(n), f"{TMP}/{n:02d}.json"], env=dict(os.environ, HF_HUB_OFFLINE="1"), stdout=subprocess.DEVNULL) for n in PL[:3]]
for n in PL[3:]: J.append(subprocess.Popen(["python3", "mots_grok.py", clip(n), f"{TMP}/{n:02d}.json"], env=dict(os.environ, HF_HUB_OFFLINE="1"), stdout=subprocess.DEVNULL)); J[-3].wait()
[j.wait() for j in J]
import torch; torch.set_num_threads(3); from chatterbox.models.s3gen import S3Gen; from chatterbox.models.s3tokenizer import S3_SR
from meme_voix_ref import REF, son
M = S3Gen(); M.load_state_dict(torch.load(glob.glob("/root/.cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*/s3gen.pt")[0], map_location="cpu", weights_only=True), strict=False); M.eval(); D = {}
def timbre(y, q):
    """même parole, timbre de référence du personnage"""
    if q not in D: D[q] = M.embed_ref(torch.from_numpy(np.concatenate([son(f"../Grok/episode_{f}.mp4", SR, a, d) for f, a, d in REF[q]])[:240000]), SR, device="cpu")
    with torch.inference_mode(): T, _ = M.tokenizer(torch.from_numpy(librosa.resample(y, orig_sr=SR, target_sr=S3_SR))[None]); w, _ = M.inference(speech_tokens=T, ref_dict=D[q])
    return w.squeeze(0).numpy()
def fond(n): f = int(.02 * SR); e = np.ones(n, np.float32); e[:f] = np.linspace(0, 1, f); e[-f:] = np.linspace(1, 0, f); return e
rms = lambda x: float(np.sqrt((x ** 2).mean()) + 1e-9)
def poser(o, m, i, j):
    """remplace o[i:j] par m, fondus de 20 ms"""
    f = int(.02 * SR); j = max(j, i + len(m)); o = np.pad(o, (0, max(0, j + f - len(o)))); w = np.ones(len(o), np.float32); w[i:j] = 0; w[i:i + f] = np.linspace(1, 0, f); w[j:j + f] = np.linspace(0, 1, f); o = o * w; o[i:i + len(m)] += m * fond(len(m)); return o
def fin_de(y, a, b): r = np.sqrt(np.convolve(y ** 2, np.ones(480) / 480, "same")); k = np.where(r[int(a * SR):int(b * SR)] > r.max() * .06)[0]; return a + (k[-1] / SR if len(k) else b - a)
t0 = time.time()
for n in PL:
    y = lire(clip(n)); L = len(y); eux = [(net(m), a, b) for m, a, b in json.load(open(f"{TMP}/{n:02d}.json")) if net(m)]; ids = ORD[n]["voix"]; JT = [(k, m) for k in ids for m in jetons(TX[k]["text"])]; C, ok = cale([m for _, m in JT], eux); W = {k: [(m, c) for (q, m), c in zip(JT, C) if q == k] for k in ids}; o = y.copy(); G = []
    for k in ids:                                                                                               # répliques voisines du même personnage réunies
        q = TX[k]["who"]
        if G and G[-1][0] == q: G[-1][2] = W[k][-1][1][1]
        else: G.append([q, W[k][0][1][0], W[k][-1][1][1]])
    for g, (q, a, b) in enumerate(G):
        i = 0 if g == 0 else int((G[g - 1][2] + a) / 2 * SR); j = L if g == len(G) - 1 else int((b + G[g + 1][1]) / 2 * SR)
        if q in REFV: m = timbre(y[i:j], REFV[q])[:j - i]; o = poser(o, m * min(1.6, max(.6, rms(y[i:j]) / rms(m))), i, j)
    for k, mots, _ in MOTS.get((EP, n), []):
        A, B = mots.split("|"); wd = W[k]; ia = max(q for q, (m, _) in enumerate(wd) if net(m).startswith(net(A))); ib = max(q for q, (m, _) in enumerate(wd) if net(m).startswith(net(B))); src = lire(f"{DOS}/voix/{k}.mp3"); v = timbre(src, REFV[TX[k]["who"]]); mm = [x for x in MO[k]]; na, nb = mm[-len(wd) + ia][1], fin_de(v, mm[-len(wd) + ib][1], mm[-len(wd) + ib][2] + .12); ga, gb = wd[ia][1][0], fin_de(o, wd[ib][1][0], min(L / SR, wd[ib][1][1] + .3))
        m = v[max(0, int((na - .02) * SR)):int((nb + .04) * SR)]; r = len(m) / SR / (gb - ga + .06); m = librosa.effects.time_stretch(m, rate=float(np.clip(r, .75, 1.3))); m = m * rms(o[int(ga * SR):int(gb * SR)]) / rms(m); o = poser(o, m, max(0, int((ga - .02) * SR)), int((gb + .08) * SR)); print("   mot repris :", mots, "étiré", round(r, 2))
    o = np.pad(o, (0, max(0, L - len(o))))[:L]; sf.write(sortie(n), o * min(1, .98 / abs(o).max()), SR); print(f"plan {n:2d}", [g[0] for g in G], f"texte {ok:.0%}", round(time.time() - t0), "s", flush=True)
