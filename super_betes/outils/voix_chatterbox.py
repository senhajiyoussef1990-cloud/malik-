"""Génère les répliques du narrateur Super-Bêtes avec Chatterbox multilingue (licence MIT), sans crédit ElevenLabs.

Usage : /root/venvs/cb/bin/python super_betes/outils/voix_chatterbox.py repliques.json
repliques.json = [{"text": "...", "out": "chemin.wav", "exaggeration": 0.6, "cfg": 0.4, "seed": 7}, ...]
Référence : super_betes/voix_narrateur/reference/ref_narrateur.wav, un extrait de la voix « Super-Bêtes – Narrateur »
créée dans ElevenLabs. C'est une voix inventée, pas celle d'une personne réelle.
Les indications de jeu entre crochets ([amused]…) sont retirées : Chatterbox ne les comprend pas.
"""
import json, os, re, sys, time
import torch, torchaudio

_load = torch.load
torch.load = lambda *a, **k: _load(*a, **{**k, "map_location": "cpu"})
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

ici = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(ici, "..", "voix_narrateur", "reference", "ref_narrateur.wav")

def nettoyer(t):
    t = re.sub(r"\[[^\]]*\]", " ", t).replace("…", "...")
    return re.sub(r"\s+", " ", t).strip()

repliques = json.load(open(sys.argv[1]))
torch.set_num_threads(os.cpu_count() or 4)
model = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
for r in repliques:
    t0 = time.time(); torch.manual_seed(r.get("seed", 7))
    texte = nettoyer(r["text"])
    wav = model.generate(texte, language_id="fr", audio_prompt_path=r.get("ref", REF),
                         exaggeration=r.get("exaggeration", 0.6), cfg_weight=r.get("cfg", 0.4), temperature=r.get("temperature", 0.75))
    os.makedirs(os.path.dirname(os.path.abspath(r["out"])), exist_ok=True)
    torchaudio.save(r["out"], wav, model.sr)
    print(f"{time.time() - t0:5.1f}s  {texte}", flush=True)
