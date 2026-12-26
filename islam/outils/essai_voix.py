#!/usr/bin/env python3
"""Essai de voix : le français dit par une voix française, l'arabe par une voix arabe, puis réécoute automatique."""
import json, re, subprocess, sys
from pathlib import Path
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
T = ["Ce récit nous vient de عُمَرَ بْنِ الخَطَّابِ, compagnon du Prophète, صَلَّى اللَّهُ عَلَيْهِ وَسَلَّم.",
     "Attester qu'il n'y a de dieu que اللَّه, et que مُحَمَّد est Son messager.",
     "أَنْ تَعْبُدَ اللَّهَ كَأَنَّكَ تَرَاهُ، فَإِنْ لَمْ تَكُنْ تَرَاهُ فَإِنَّهُ يَرَاكَ.",
     "C'est le troisième degré : الإِحْسَان."]
segs = [dict(id=f"s{i}", scene=1, texte=t, silence=.5) for i, t in enumerate(T)]
(out / "segments.json").write_text(json.dumps(segs, ensure_ascii=False))
for nom, fr, ar in [("hamed", "fr-FR-RemyMultilingualNeural", "ar-SA-HamedNeural"), ("jamal", "fr-FR-RemyMultilingualNeural", "ar-MA-JamalNeural"),
                    ("taim", "fr-FR-HenriNeural", "ar-JO-TaimNeural")]:
    d = out / nom
    subprocess.run([sys.executable, str(Path(__file__).with_name("voix.py")), str(out / "segments.json"), str(d), "--voix", fr, "--arabe", ar], check=True)
    for w in d.glob("*.wav"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(w), str(w.with_suffix(".flac"))], check=True); w.unlink()
