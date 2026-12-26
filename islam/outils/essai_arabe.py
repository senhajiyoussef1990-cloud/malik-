#!/usr/bin/env python3
"""Essais : la voix arabe à plusieurs vitesses et avec plusieurs écritures de la fin des mots en « ة »."""
import asyncio, sys
from pathlib import Path
import edge_tts
MOTS = {"tawba": ["التَّوْبَة", "التَّوْبَةُ", "التَّوْبَه", "التَّوْبَهْ", "التَّوْبَا", "أَتَّوْبَا"], "niyya": ["نِيَّة", "نِيَّه", "نِيَّهْ", "نِيَّا"], "chahada": ["شَهَادَة", "شَهَادَه", "شَهَادَهْ", "شَهَادَا"],
        "risala": ["الرِّسَالَة", "الرِّسَالَهْ", "الرِّسَالَا"], "ilm": ["عِلْم", "عِلْمْ"], "rasoul": ["رَسُول"], "tachahhoud": ["تَشَهُّد"],
        "foi": ["الإِيمَانُ بِالقَلْبِ وَالنُّطْقُ بِاللِّسَانِ"], "savoir": ["وَالعِلْمُ أَفْضَلُ الأَعْمَالِ"]}
async def main(s):
    s.mkdir(exist_ok=True); v = "ar-SA-HamedNeural"
    for n, F in MOTS.items():
        for i, t in enumerate(F):
            for r in (6, 25, 35, 45):
                for _ in range(5):
                    try: await edge_tts.Communicate(t, v, rate=f"-{r}%").save(str(s / f"{n}_{i}_{r}.mp3")); break
                    except Exception as e: print(e); await asyncio.sleep(3)
asyncio.run(main(Path(sys.argv[1])))
