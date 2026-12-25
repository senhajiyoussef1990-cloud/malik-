"""Plusieurs passages d'un même plan au timbre de référence (ralenti ou décalé avant conversion) : on garde ensuite celui dont les mots sont les plus nets.
usage : /root/venvs/cb/bin/python voix_variantes.py <épisode> <personnage> <dossier> <plan> …      ou  <plan>=<notre enregistrement> : phrase entière reprise de chez nous, un peu ralentie"""
import sys, glob, subprocess, numpy as np, torch, librosa, soundfile as sf; torch.set_num_threads(3)
from chatterbox.models.s3gen import S3Gen; from chatterbox.models.s3tokenizer import S3_SR; from meme_voix_ref import REF, son
EP, Q, DO = sys.argv[1:4]; SR = 24000; M = S3Gen(); M.load_state_dict(torch.load(glob.glob("/root/.cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*/s3gen.pt")[0], map_location="cpu", weights_only=True), strict=False); M.eval()
D = M.embed_ref(torch.from_numpy(np.concatenate([son(f"../Grok/episode_{f}.mp4", SR, a, d) for f, a, d in REF[Q]])[:240000]), SR, device="cpu"); rms = lambda x: float(np.sqrt((x ** 2).mean()) + 1e-9)
lire = lambda f, *o: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, *o, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
def conv(x):
    with torch.inference_mode(): T, _ = M.tokenizer(torch.from_numpy(librosa.resample(x, orig_sr=SR, target_sr=S3_SR))[None]); w, _ = M.inference(speech_tokens=T, ref_dict=D)
    return w.squeeze(0).numpy()
for q in [a for a in sys.argv[4:] if "=" in a]:
    n, f = q.split("="); y = lire(f"../Grok/episode_{EP}/videos/plan_{int(n):02d}.mp4")
    for nom, tempo, dec in (("e", .9, 0), ("f", .85, .02), ("g", .9, .02), ("h", 1., .01)):
        w = conv(np.concatenate([np.zeros(int(dec * SR), np.float32), lire(f, "-af", f"atempo={tempo}")]))[int(dec * SR):]; w = np.pad(w, (0, max(0, len(y) - len(w)))); w = w * min(1.6, max(.6, rms(y) / rms(w))); sf.write(f"{DO}/{EP}_{int(n):02d}_{nom}.wav", w * min(1, .98 / abs(w).max()), SR); print(n, nom, round(len(w) / SR, 2), flush=True)
for n in [a for a in sys.argv[4:] if "=" not in a]:
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"../Grok/episode_{EP}/videos/plan_{int(n):02d}.mp4", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).copy()
    for nom, lent, dec in (("a", 1.15, 0), ("b", 1., .02), ("c", 1.25, 0), ("d", 1.1, .01)):
        x = librosa.effects.time_stretch(y, rate=1 / lent) if lent != 1 else y; x = np.concatenate([np.zeros(int(dec * SR), np.float32), x])
        with torch.inference_mode(): T, _ = M.tokenizer(torch.from_numpy(librosa.resample(x, orig_sr=SR, target_sr=S3_SR))[None]); w, _ = M.inference(speech_tokens=T, ref_dict=D)
        w = w.squeeze(0).numpy()[int(dec * SR):]; w = librosa.effects.time_stretch(w, rate=lent) if lent != 1 else w; w = np.pad(w, (0, max(0, len(y) - len(w))))[:len(y)]; w = w * min(1.6, max(.6, rms(y) / rms(w))); sf.write(f"{DO}/{EP}_{int(n):02d}_{nom}.wav", w * min(1, .98 / abs(w).max()), SR); print(n, nom, flush=True)
