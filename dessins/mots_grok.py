"""Mots dits dans un clip de Grok, avec leurs instants. usage : HF_HUB_OFFLINE=1 python3 mots_grok.py clip.mp4 sortie.json"""
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
from chiffres import en_lettres
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
W = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
def ecoute(x, t0=0.):
    return [[w.word.strip(), round(float(w.start) + t0, 2), round(float(w.end) + t0, 2)] for s in W.transcribe(x, language="fr", word_timestamps=True)[0] if not any(m in s.text for m in ("Sous-titr", "Amara")) for w in s.words]
M = ecoute(a); r = np.sqrt(np.convolve(a ** 2, np.ones(1600) / 1600, "same")); fort = np.where(r > max(r.max() * .12, .01))[0] / 16000
def bord(d, f):
    """réécoute seul un bout de parole que la première écoute a sauté, au début ou à la fin du clip"""
    if ((fort > d) & (fort < f)).sum() / 16000 < .25: return []
    d, f = max(0., d), min(len(a) / 16000, f); x = np.concatenate([np.zeros(4800, np.float32), a[int(d * 16000):int(f * 16000)], np.zeros(8000, np.float32)]); L = ecoute(x, d - .3); return [[m, round(max(d, u), 2), round(min(f, v), 2)] for m, u, v in L if u < f - .02]
if M:                                                                                                     # premier mot entendu, mais daté trop tard : il commence au premier son tenu
    g = np.split(fort, np.where(np.diff(fort) > .03)[0] + 1); d = next((float(x[0]) for x in g if len(x) > 1920), None)
if M and d is not None and d < M[0][1] - .1 and ((fort > d) & (fort < M[0][1])).sum() / 16000 < .3: M[0][1] = round(d, 2)
if M: M = bord(0., M[0][1]) + M + bord(M[-1][2] + .15, 99.)
M = en_lettres(M)
json.dump(M, open(sys.argv[2], "w"), ensure_ascii=False); print(" ".join(m[0] for m in M))
