"""Donne à une vidéo de Grok la voix de référence du personnage (voix de Grok elle aussi) : mêmes mots, même rythme, même jeu, seul le timbre change.
usage : /root/venvs/cb/bin/python meme_voix.py <mouton|renard|narrateur> <vidéo> <sortie.wav> [<vidéo> <sortie.wav> …]"""
import sys, glob, subprocess, numpy as np, torch, time
torch.set_num_threads(3); from chatterbox.models.s3gen import S3Gen; from chatterbox.models.s3tokenizer import S3_SR
REF = {"mouton": [("39/videos/plan_01", .35, 5.0), ("39/videos/plan_03", .0, 4.8)], "renard": [("37/videos/plan_02", .45, 3.8), ("40/videos/plan_02", 1.45, 3.8)], "narrateur": [("39/videos/plan_07", 0, 5.7)]}
def son(f, sr, a=0, d=None): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), *(["-t", str(d)] if d else []), "-i", f, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
t = time.time(); m = S3Gen(); p = glob.glob("/root/.cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*/s3gen.pt")[0]; m.load_state_dict(torch.load(p, map_location="cpu", weights_only=True), strict=False); m.eval()
r = np.concatenate([son(f"../Grok/episode_{f}.mp4", 24000, a, d) for f, a, d in REF[sys.argv[1]]]); D = m.embed_ref(torch.from_numpy(r[:240000]), 24000, device="cpu"); print("prêt", round(time.time() - t), "s")
import soundfile as sf
for v, s in zip(sys.argv[2::2], sys.argv[3::2]):
    y = son(v, S3_SR); 
    with torch.inference_mode(): T, _ = m.tokenizer(torch.from_numpy(y)[None]); w, _ = m.inference(speech_tokens=T, ref_dict=D)
    w = w.squeeze(0).numpy(); sf.write(s, w, 24000); print(s, round(len(w) / 24000, 2), "s pour", round(len(y) / S3_SR, 2), "s ;", round(time.time() - t), "s")
