"""Réplique lue directement par le modèle de voix au timbre de référence (narrateur, renard, mouton) : plus net que la conversion d'un enregistrement quand la voix est grave.
usage : [GRAINES=1,2,3] /root/venvs/cb/bin/python voix_tts.py <épisode> <réplique> …
essais gardés : <brouillon>/vt/<ép>_<réplique>_<graine>.wav ; choix : voix_ici/<ép>_<réplique>.wav si plus net que l'actuel (note = netteté, puis ressemblance du timbre)"""
import sys, os, json, subprocess, shutil, re, numpy as np, torch, librosa, soundfile as sf; torch.set_num_threads(3)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS; from chatterbox.models.s3gen import S3GEN_SR as SR; from meme_voix_ref import REF, son
import grok_plans as GP
EP = int(sys.argv[1]); K = sys.argv[2:]; TX = {l["id"]: l for l in json.load(open(f"{GP.R_}{GP.DOS[EP]}/lignes.json"))}; REFV = {"mouton": "mouton", "renard": "renard", "narr": "narrateur"}; TMP = "/tmp/claude-0/s/045238460676/scratchpad/vt"; os.makedirs(TMP, exist_ok=True); GR = [int(g) for g in os.environ.get("GRAINES", "1,2,3").split(",")]
DIT = {"50 %": "cinquante pour cent", "2026": "deux mille vingt-six", "’": "'", "…": ","}
def dit(t):
    for a, b in DIT.items(): t = t.replace(a, b)
    return re.sub(r"\s+([,.])", r"\1", t)
M = ChatterboxMultilingualTTS.from_pretrained(device="cpu"); E = {}
def timbre(y, sr): e = M.ve.embeds_from_wavs([librosa.resample(y, orig_sr=sr, target_sr=16000)], sample_rate=16000)[0]; return e / np.linalg.norm(e)
L = []; q0 = None
for k in sorted(K, key=lambda k: TX[k]["who"]):
    q = REFV[TX[k]["who"]]; r = f"{TMP}/ref_{q}.wav"
    if q != q0: y = np.concatenate([np.concatenate([son(f"../Grok/episode_{f}.mp4", SR, a, d), np.zeros(int(.25 * SR), np.float32)]) for f, a, d in REF[q]]); sf.write(r, y, SR); E[q] = timbre(y, SR); M.prepare_conditionals(r, exaggeration=.5); q0 = q
    for g in GR:
        f = f"{TMP}/{EP}_{k}_{g}.wav"
        if not os.path.exists(f):
            torch.manual_seed(g); w = M.generate(dit(TX[k].get("dit", TX[k]["text"])), language_id="fr", exaggeration=.5, cfg_weight=.5, temperature=.65).squeeze(0).numpy(); w, _ = librosa.effects.trim(w, top_db=38, frame_length=1024, hop_length=256); sf.write(f, w * .9 / abs(w).max(), SR)
        w, _ = sf.read(f, dtype="float32"); L.append((k, f, float(E[q] @ timbre(w, SR)), len(w) / SR)); print(k, g, f"{len(w) / SR:.2f} s, timbre {L[-1][2]:.2f}", flush=True)
for k in K:
    a = f"voix_ici/{EP}_{k}.wav"
    if os.path.exists(a): w, s = sf.read(a, dtype="float32"); L.append((k, a, float(E[REFV[TX[k]["who"]]] @ timbre(w, s)), len(w) / s))
json.dump([[f, TX[k]["text"]] for k, f, *_ in L], open(TMP + "/net.json", "w")); R = json.loads(subprocess.run(["python3", "nettete.py", TMP + "/net.json"], env=dict(os.environ, HF_HUB_OFFLINE="1"), capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1])
for k in K:
    C = sorted(((v + .35 * min(t, .85), v, t, d, f, m) for (q, f, t, d), (v, m) in zip(L, R) if q == k), reverse=True)
    for n, v, t, d, f, m in C: print(k, f"netteté {v:.2f} timbre {t:.2f} {d:.2f} s", os.path.basename(f), m)
    if C[0][4] != f"voix_ici/{EP}_{k}.wav": shutil.copyfile(C[0][4], f"voix_ici/{EP}_{k}.wav")
