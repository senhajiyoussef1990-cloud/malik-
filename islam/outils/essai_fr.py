#!/usr/bin/env python3
"""Essai de voix françaises libres. Usage : python essai_fr.py moteur sortie/ voix…"""
import subprocess, sys, time
from pathlib import Path
import numpy as np, torch
from huggingface_hub import hf_hub_download
moteur, out, V = sys.argv[1], Path(sys.argv[2]), sys.argv[3:]; out.mkdir(parents=True, exist_ok=True); torch.set_num_threads(4)
P = ["Bienvenue sur la chaîne. Si tu es curieux, ou que tu viens de te convertir, ou que tu veux tout simplement réapprendre ta religion, tu es au bon endroit.",
     "Que dit notre auteur sur le savoir ? Allons au dernier chapitre du livre. La science est un guide qui conduit au bien."]
nom = lambda v: Path(v).name.split("_")[0].split("-")[0]
def sauver(v, x, hz):
    x = np.asarray(x, np.float32).reshape(-1); f = out / f"{moteur}-{nom(v)}.flac"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(hz), "-ac", "1", "-i", "-", str(f)], input=x.tobytes(), check=True); print(f, round(len(x) / hz, 1), "s, après", round(time.time() - T), "s", flush=True)
ref = lambda v: hf_hub_download("kyutai/tts-voices", v)
T = time.time()
if moteur == "kyutai":
    from moshi.models.loaders import CheckpointInfo
    from moshi.models.tts import DEFAULT_DSM_TTS_REPO, TTSModel
    m = TTSModel.from_checkpoint_info(CheckpointInfo.from_hf_repo(DEFAULT_DSM_TTS_REPO), n_q=24, temp=.6, device="cpu", dtype=torch.bfloat16 if "bf16" in V else torch.float32)
    V = [v for v in V if v != "bf16"]; print("chargé", round(time.time() - T), flush=True)
    for v in V:
        e = m.prepare_script([" ".join(P)], padding_between=1); c = m.make_condition_attributes([m.get_voice_path(v)], cfg_coef=2.0)
        with torch.no_grad():
            r = m.generate([e], [c]); y = []
            with m.mimi.streaming(1):
                for f in r.frames[m.delay_steps:]: y.append(m.mimi.decode(f[:, 1:, :]).numpy()[0, 0])
        x = np.concatenate(y); sauver(v, x[:int((r.end_steps[0] or 10**9) * 1920)], m.mimi.sample_rate)
elif moteur == "chatterbox":
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    charge = torch.load; torch.load = lambda *a, **k: charge(*a, **{**k, "map_location": "cpu"})
    m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
    for v in V: sauver(v, np.concatenate([np.concatenate([m.generate(p, language_id="fr", audio_prompt_path=ref(v), exaggeration=.5, cfg_weight=.4).numpy()[0], np.zeros(9000, np.float32)]) for p in P]), m.sr)
else:
    from qwen_tts import Qwen3TTSModel
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.float32)
    for v in V:
        w, hz = m.generate_voice_clone(text=" ".join(P), language="French", ref_audio=ref(v), x_vector_only_mode=True); sauver(v, w[0], hz)
