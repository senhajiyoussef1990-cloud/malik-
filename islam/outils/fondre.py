#!/usr/bin/env python3
"""Une seule voix pour les deux langues. 1) `python fondre.py convertir segs_voix/ sortie/ ref.wav [mots…]` : l'arabe garde sa prononciation
et prend le timbre du professeur (Chatterbox VC, licence MIT). 2) `fondre()` recolle avec des pauses, un volume et une pièce communs."""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
HZ = 24000; AR = re.compile("[\u0600-\u06ff]")
def lire(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ar", str(HZ), "-ac", "1", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, np.float32)
def ecrire(f, x): subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(HZ), "-ac", "1", "-i", "-", str(f)], input=np.asarray(x, np.float32).tobytes(), check=True)
def morceaux(s, x):
    """-> [(arabe ?, début, fin, mots)] : les morceaux collés sont séparés par un silence absolu"""
    g = []
    for m in s["mots"]:
        a = bool(AR.search(m["mot"]))
        if g and g[-1][0] == a: g[-1][1].append(m)
        else: g.append([a, [m]])
    z = np.abs(x) < 1e-5; r = []; i = 0
    while i < len(x):
        if z[i]:
            j = i
            while j < len(x) and z[j]: j += 1
            if i > 0 and j < len(x) and any(-5 <= j - i - n <= 1500 for n in (1200, 7200)): r.append((i, j))       # pauses posées par voix_naturelle.py
            i = j
        else: i += 1
    out = []; d = 0; r = [r] if len(g) == 1 else r
    if len(g) > 1 and len(r) != len(g) - 1: raise SystemExit(f"{s['id']} : {len(r)} pauses pour {len(g)} morceaux")
    for k, (a, m) in enumerate(g):
        f, suite = r[k] if k + 1 < len(g) else (len(x), len(x)); out.append((a, d, f, m)); d = suite
    return out
if __name__ == "__main__" and sys.argv[1] == "convertir":
    import torch
    from chatterbox.vc import ChatterboxVC
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    from faster_whisper import WhisperModel
    from huggingface_hub import hf_hub_download
    charge = torch.load; torch.load = lambda *a, **k: charge(*a, **{**k, "map_location": "cpu"})
    V, out = Path(sys.argv[2]), Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True); ref = hf_hub_download("kyutai/tts-voices", sys.argv[4]); W = WhisperModel("small", compute_type="int8"); M = ChatterboxVC.from_pretrained("cpu"); E = {}
    def conv(nom, x):
        p = np.concatenate([np.zeros(6000), x, np.zeros(6000)]); ecrire("/tmp/e.wav", p); torch.manual_seed(7); y = M.generate("/tmp/e.wav", target_voice_path=ref).numpy().reshape(-1); ecrire(out / f"{nom}.flac", y)
        E[nom] = " ".join(s.text for s in W.transcribe(str(out / f"{nom}.flac"), language="ar")[0]); print(nom, round(len(x) / HZ, 2), round(len(y) / HZ, 2), E[nom], flush=True)
    for s in json.loads((V / "voix.json").read_text()):
        if AR.search(s["texte"]):
            x = lire(V / f"{s['id']}.flac")
            for k, (a, d, f, _) in enumerate(morceaux(s, x)):
                if a: conv(f"{s['id']}-{k}", x[d:f])
    for f in map(Path, sys.argv[5:]): conv("mot-" + f.stem, lire(f))
    T = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
    for n, t in (("ar1", "الله"), ("ar2", "الحَمْدُ لِلَّهِ. اللَّهُ. اللَّهُ أَكْبَر."), ("ar3", "هُوَ اللَّه.")):
        torch.manual_seed(5); y = T.generate(t, language_id="ar", audio_prompt_path=ref, exaggeration=.4, cfg_weight=.4).numpy().reshape(-1); ecrire(out / f"mot-{n}.flac", y); E["mot-" + n] = " ".join(s.text for s in W.transcribe(str(out / f"mot-{n}.flac"), language="ar")[0]); print(n, round(len(y) / HZ, 2), E["mot-" + n], flush=True)
    (out / "entendu.json").write_text(json.dumps(E, ensure_ascii=False, indent=1))
