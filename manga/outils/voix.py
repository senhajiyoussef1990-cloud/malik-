"""Voix d'un épisode avec Chatterbox multilingue (open source, tourne sur CPU).
usage : <python du venv chatterbox> outils/voix.py le_manipulateur/ep01 [id ...]
Une réplique déjà générée n'est pas refaite (supprimer son .wav pour la refaire)."""
import json, os, sys, re, subprocess
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
import torch, torchaudio
_l = torch.load; torch.load = lambda *a, **k: _l(*a, **{**k, "map_location": "cpu"})
torch.set_num_threads(os.cpu_count() or 4)
from pathlib import Path
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
ICI = Path(__file__).resolve().parent.parent
# perso : (voix de référence, exagération, cfg)
CASTING = {
    "MALIK":  ("passant", .50, .5),
    "VICTOR": ("client", .42, .45),
    "YANIS":  ("tv-homme", .70, .5),
    "NADIA":  ("tv-femme", .50, .5),
    "INES":   ("eleven-mouton", .65, .5),
    "DURAND": ("passante", .80, .5),
    "LEA":    ("tv-femme", .40, .45),
}
ep = Path(sys.argv[1]).resolve(); seuls = sys.argv[2:]
(ep / "voix").mkdir(exist_ok=True)
graine = int(os.environ.get("GRAINE", "1931"))
m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
for p in json.loads((ep / "script.json").read_text())["plans"]:
    if "voix" not in p or (seuls and p["id"] not in seuls): continue
    out = ep / "voix" / f"{p['id']}.wav"
    if out.exists() and not seuls: continue
    v = p["voix"]; ref, ex, cfg = CASTING[v["perso"]]
    texte = v.get("dit", v["texte"]).replace("’", "'").replace("…", ",").replace("« ", "").replace(" »", "")
    texte = re.sub(r"^[,\s]+", "", texte)
    torch.manual_seed(graine)
    w = m.generate(texte, language_id="fr", audio_prompt_path=str(ICI / "refs" / f"ref-{ref}.wav"), exaggeration=ex, cfg_weight=cfg, temperature=.65)
    torchaudio.save(str(out), w, m.sr); print("ok", p["id"], v["perso"], flush=True)
