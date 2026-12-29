#!/usr/bin/env python3
"""Essai : garder la prononciation de la voix arabe (cours/arabe/) et lui donner le timbre de la voix française (« fabieng », Kyutai, CC0).
Conversion de voix par Chatterbox (licence MIT). Sons rangés dans cours/essai/ ; rien n'est remplacé dans les leçons."""
import subprocess
from pathlib import Path
import torchaudio
from huggingface_hub import hf_hub_download
from chatterbox.vc import ChatterboxVC
from arabe import fichier
MOTS = ["التَّوْبَة", "الوُضُوء", "المَغْرِب", "السَّلَامُ عَلَيْكُم", "وَعَلَيْكُمُ السَّلَام", "مَالِكُ بْنُ أَنَس"]
D = Path(__file__).resolve().parents[1] / "cours/essai"; D.mkdir(exist_ok=True)
ref = hf_hub_download("kyutai/tts-voices", "unmute-prod-website/fabieng-enhanced-v2.wav"); V = ChatterboxVC.from_pretrained("cpu")
for i, m in enumerate(MOTS):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(fichier(m)), "-ac", "1", "a.wav"], check=True)
    torchaudio.save("b.wav", V.generate("a.wav", target_voice_path=ref), V.sr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "b.wav", str(D / f"{i}.flac")], check=True); print(i, m)
