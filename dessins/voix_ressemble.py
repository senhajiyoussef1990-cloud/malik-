"""Ressemblance de timbre avec la voix de référence (1 = identique) : son d'origine de Grok et son remis au timbre.
usage : /root/venvs/cb/bin/python voix_ressemble.py <personnage> <fichier> …"""
import sys, glob, subprocess, numpy as np, torch; torch.set_num_threads(3)
from chatterbox.models.s3gen import S3Gen; from meme_voix_ref import REF, son
M = S3Gen(); M.load_state_dict(torch.load(glob.glob("/root/.cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*/s3gen.pt")[0], map_location="cpu", weights_only=True), strict=False); M.eval()
def e(y):
    with torch.inference_mode(): v = M.embed_ref(torch.from_numpy(y.copy())[:240000], 24000, device="cpu")["embedding"].flatten().numpy(); return v / np.linalg.norm(v)
r = e(np.concatenate([son(f"../Grok/episode_{f}.mp4", 24000, a, d) for f, a, d in REF[sys.argv[1]]]))
for f in sys.argv[2:]: print(f[-14:], round(float(r @ e(np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32))), 3), flush=True)
