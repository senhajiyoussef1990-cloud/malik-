"""Personnages d'un seul épisode : garde le son de Grok et reprend seulement les phrases mal dites, depuis notre enregistrement, au timbre du personnage.
usage : /root/venvs/cb/bin/python voix_phrases.py <épisode> <plan> <timbre> <dossier de sortie> <réplique>:<a>-<b>@<début>-<fin> …      a-b dans notre enregistrement, début-fin dans la vidéo"""
import os, sys, glob, subprocess, numpy as np, torch, librosa, soundfile as sf; torch.set_num_threads(3)
from chatterbox.models.s3gen import S3Gen; from chatterbox.models.s3tokenizer import S3_SR; from meme_voix_ref import REF, son
import grok_plans as GP
REF |= {"34filou": [("34/videos/plan_07", .1, 3.05), ("34/videos/plan_10", 1.2, 1.9)], "34cliente": [("34/videos/plan_09", 0, 4.85)]}
EP, N, Q, DO = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]; SR = 24000
def lire(f, *o): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, *o, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
rms = lambda x: float(np.sqrt((x[abs(x) > .01] ** 2).mean()) + 1e-9)
M = S3Gen(); M.load_state_dict(torch.load(glob.glob("/root/.cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*/s3gen.pt")[0], map_location="cpu", weights_only=True), strict=False); M.eval()
D = M.embed_ref(torch.from_numpy(np.concatenate([son(f"../Grok/episode_{f}.mp4", SR, a, d) for f, a, d in REF[Q]])[:240000]), SR, device="cpu")
y = lire(os.environ.get("BASE") or f"../Grok/episode_{EP}/videos/plan_{N:02d}.mp4"); P = []                          # BASE : autre fichier de départ, par exemple un essai de voix_plans.py
for s in sys.argv[5:]: k, r = s.split(":"); (a, b), (c, d) = [map(float, x.split("-")) for x in r.split("@")]; P.append((k, a, b, c, d))
for nom, dec, m in (("p", 0., 1.), ("q", .02, 1.), ("r", .01, .9), ("s", 0., 1.1), ("t", .03, 1.05), ("u", .015, 1.2), ("v", .005, .95), ("w", .025, 1.15)):                                # m : un peu plus court ou plus long que la place
    z = np.zeros(len(y), np.float32)
    for k, a, b, c, d in P: t = float(np.clip((b - a) / ((d - c) * m), .7, 1.4)); x = lire(f"{GP.R_}{GP.DOS[EP]}/voix/{k}.mp3", "-af", f"atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={t}"); x *= .09 / rms(x); f = int(.015 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); i = int(c * SR); z[i:i + len(x)] += x[:len(z) - i]
    with torch.inference_mode(): T, _ = M.tokenizer(torch.from_numpy(librosa.resample(np.concatenate([np.zeros(int(dec * SR), np.float32), z]), orig_sr=SR, target_sr=S3_SR))[None]); w, _ = M.inference(speech_tokens=T, ref_dict=D)
    w = w.squeeze(0).numpy()[int(dec * SR):]; w = np.pad(w, (0, max(0, len(y) - len(w))))[:len(y)]; g = np.zeros(len(y), np.float32)
    for *_, c, d in P: i, j = int(max(0, c - .05) * SR), int(min(len(y) / SR, d + .07) * SR); g[i:j] = 1; w[i:j] *= rms(y[i:j]) / rms(w[i:j])
    f = int(.03 * SR); g = np.convolve(g, np.ones(f) / f, "same").astype(np.float32); o = y * (1 - g) + w * g; sf.write(f"{DO}/{EP}_{N:02d}_{nom}.wav", o * min(1, .98 / abs(o).max()), SR); print(N, nom, flush=True)
