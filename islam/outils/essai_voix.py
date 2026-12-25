#!/usr/bin/env python3
"""Compare des voix gratuites sur de l'arabe seul et du français mêlé d'arabe, avec réécoute automatique."""
import asyncio, sys
from pathlib import Path
import edge_tts
from faster_whisper import WhisperModel
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
VOIX = """fr-FR-RemyMultilingualNeural de-DE-FlorianMultilingualNeural en-US-AndrewMultilingualNeural
en-US-BrianMultilingualNeural en-AU-WilliamMultilingualNeural it-IT-GiuseppeMultilingualNeural
ar-SA-HamedNeural ar-MA-JamalNeural ar-EG-ShakirNeural""".split()
T = {"ar": "إِسْلَام. إِيمَان. إِحْسَان.", "mixte": "Voilà le premier étage : الإِسْلَام. C'est l'ange جِبْرِيل, venu voir le Prophète, صَلَّى اللَّهُ عَلَيْهِ وَسَلَّم."}
async def un(v, k):
    try: await edge_tts.Communicate(T[k], v).save(str(out / f"{v}_{k}.mp3")); return None
    except Exception as e: return str(e)[:70]
async def tout(): return dict(zip([(v, k) for v in VOIX for k in T], await asyncio.gather(*[un(v, k) for v in VOIX for k in T])))
err = asyncio.run(tout()); w = WhisperModel("small", compute_type="int8")
for (v, k), e in err.items():
    if e: print("ESSAI", v, k, "ERREUR", e); continue
    for l in (["ar"] if k == "ar" else ["fr", "ar"]):
        t, i = w.transcribe(str(out / f"{v}_{k}.mp3"), language=l); print("ESSAI", v, k, l, round(i.duration, 1), "|", " ".join(x.text for x in t), flush=True)
