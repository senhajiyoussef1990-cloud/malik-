"""Voix d'une réplique neuve, au timbre de référence (mouton, renard, narrateur), sans passer par Grok : notre enregistrement est converti, plusieurs essais, le plus net est gardé.
usage : /root/venvs/cb/bin/python voix_ici.py <épisode> <réplique> [réplique …]      résultat : voix_ici/<ép>_<réplique>.wav ; PLUS=1 : neuf essais au lieu de trois ; AMORCE=<réplique> : cette réplique est dite juste avant, puis coupée (quand la première consonne se perd)"""
import sys, os, glob, json, subprocess, shutil, numpy as np, torch, librosa, soundfile as sf; torch.set_num_threads(3)
from chatterbox.models.s3gen import S3Gen; from chatterbox.models.s3tokenizer import S3_SR; from meme_voix_ref import REF, son
import grok_plans as GP
EP = int(sys.argv[1]); SR = 24000; DOS = GP.R_ + GP.DOS[EP]; TX = {l["id"]: l for l in json.load(open(f"{DOS}/lignes.json"))}; REFV = {"mouton": "mouton", "renard": "renard", "narr": "narrateur"}; os.makedirs("voix_ici", exist_ok=True); TMP = "/tmp/claude-0/s/045238460676/scratchpad/vi"; os.makedirs(TMP, exist_ok=True)
def lire(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
ESSAIS = ((0., 1.), (.02, 1.), (.01, 1.)) if not os.environ.get("PLUS") else tuple((d, 1.) for d in (.03, .005, .015, .025, .035, .04, .045, .05, .06))      # PLUS=1 : davantage d'essais. Jamais d'étirement (librosa time_stretch) : la voix devient baveuse et tremblante
M = S3Gen(); M.load_state_dict(torch.load(glob.glob("/root/.cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*/s3gen.pt")[0], map_location="cpu", weights_only=True), strict=False); M.eval(); D = {}
L = []
for k in sys.argv[2:]:
    q = REFV[TX[k]["who"]]; y = lire(f"{DOS}/voix/{k}.mp3")
    if q not in D: D[q] = M.embed_ref(torch.from_numpy(np.concatenate([son(f"../Grok/episode_{f}.mp4", SR, a, d) for f, a, d in REF[q]])[:240000]), SR, device="cpu")
    am = np.concatenate([lire(f"{DOS}/voix/{os.environ['AMORCE']}.mp3"), np.zeros(int(.4 * SR), np.float32)]) if os.environ.get("AMORCE") else np.zeros(0, np.float32); am = am[:len(am) // 960 * 960]      # nombre entier de pas de 40 ms
    for e, (dec, lent) in enumerate(ESSAIS):
        x = np.concatenate([am, np.zeros(int(dec * SR), np.float32), y])
        with torch.inference_mode(): T, _ = M.tokenizer(torch.from_numpy(librosa.resample(x, orig_sr=SR, target_sr=S3_SR))[None]); w, _ = M.inference(speech_tokens=T, ref_dict=D[q])
        w = w.squeeze(0).numpy()[max(0, len(am) + int(dec * SR) - int(.06 * SR) * (len(am) > 0)):]; f = f"{TMP}/{EP}_{k}_{e}.wav"; sf.write(f, w * .9 / abs(w).max(), SR); L.append((k, f))
json.dump([[f, TX[k]["text"]] for k, f in L], open(TMP + "/net.json", "w")); R = json.loads(subprocess.run(["python3", "nettete.py", TMP + "/net.json"], env=dict(os.environ, HF_HUB_OFFLINE="1"), capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1])
for k in sys.argv[2:]:
    v, manque, f = max(((v, m, f) for (q, f), (v, m) in zip(L, R) if q == k), key=lambda z: z[0]); mieux = not os.environ.get("PLUS") or v > float(os.environ.get("MINI", 0)); shutil.copyfile(f, f"voix_ici/{EP}_{k}.wav") if mieux else None; print(k, f"netteté {v:.2f}", f[-5], f"<< À RÉÉCOUTER {manque}" if manque else "", flush=True)
