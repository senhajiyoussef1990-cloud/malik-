#!/usr/bin/env python3
"""Mots arabes isolés (dits au milieu du français) avec le timbre de la voix française (« fabieng », Kyutai, CC0) : choix du propriétaire.
La prononciation reste celle de cours/arabe/ ; seul le timbre change (conversion Chatterbox ou OpenVoice, licence MIT). Sons dans cours/arabe_timbre/.
Les phrases arabes entières, et tout ce qui contient le nom de Dieu, gardent la voix d'avant. Le Coran et les lecteurs humains ne sont jamais touchés.
Usage : python timbre_arabe.py --reste (combien il en manque)   puis   python timbre_arabe.py [--part 0/10] (sons dans neufs/)   puis   --menage"""
import difflib, re, subprocess, sys
from pathlib import Path
import arabe
D = arabe.DOSSIER.parent / "arabe_timbre"
def isole(t):
    n = re.sub(r"[^\u0621-\u064a ]", "", re.sub("[أإآٱ]", "ا", t))
    return len(n.split()) < 5 and not re.search("ركع|الله|لله|السلام|الصلاة|الفلاح|سبحانه|استغفرك", n)
def fichier(t):
    """le son à utiliser au montage"""
    p = D / (arabe.fichier(t).stem + ".flac"); return p if isole(t) and p.exists() else arabe.fichier(t)
PART = next(([int(x) for x in b.split('/')] for a, b in zip(sys.argv, sys.argv[1:]) if a == "--part"), [0, 1])
def manquants(): return [t for t in arabe.textes() if isole(t) and not (D / (arabe.fichier(t).stem + ".flac")).exists()][PART[0]::PART[1]]
def menage():
    utiles = {arabe.fichier(t).stem for t in arabe.textes() if isole(t)}
    for f in D.glob("*.flac"): f.unlink() if f.stem not in utiles else None
def tout():
    """Deux convertisseurs, plusieurs essais. Chaque essai est réécouté par un modèle arabe : on garde le mieux reconnu, et l'ancienne voix si le mot est abîmé."""
    import numpy as np, torch, torchaudio; from faster_whisper import WhisperModel; from huggingface_hub import hf_hub_download
    from chatterbox.vc import ChatterboxVC; from openvoice.api import ToneColorConverter; from liaisons import Oreille, vers16
    N = Path("neufs"); N.mkdir(exist_ok=True); O = Oreille(); W = WhisperModel("medium", compute_type="int8")
    ref = hf_hub_download("kyutai/tts-voices", "unmute-prod-website/fabieng-enhanced-v2.wav"); V = ChatterboxVC.from_pretrained("cpu")
    class Rien:                                          # OpenVoice réclame un filigrane sonore, inutile ici
        def to(self, _): return self
    sys.modules["wavmark"] = type(sys)("wavmark"); sys.modules["wavmark"].load_model = Rien
    K = ToneColorConverter(hf_hub_download("myshell-ai/OpenVoiceV2", "converter/config.json"), device="cpu"); K.watermark_model = None; K.load_ckpt(hf_hub_download("myshell-ai/OpenVoiceV2", "converter/checkpoint.pth")); cible = K.extract_se([ref])
    nu = lambda s: re.sub(r"[^\u0621-\u064a]", "", re.sub("[أإآٱ]", "ا", s).replace("ى", "ي").replace("ة", "ه"))
    ratio = lambda a, b: difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
    def lire(p, hz): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ar", str(hz), "-ac", "1", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, np.float32)
    def ecrire(p, x, hz): subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(hz), "-ac", "1", "-i", "-", str(p)], input=np.asarray(x, np.float32).tobytes(), check=True)
    for t in manquants():
        src = arabe.fichier(t); x = lire(src, 24000); f = np.flatnonzero(np.abs(x) > .006); x = x[max(0, f[0] - 1200):f[-1] + 2400]; b = np.zeros(12000, np.float32); but = O.transcrire(vers16(src))
        def note(y, hz):
            ecrire("n.wav", np.r_[np.zeros(hz // 3, np.float32), y, np.zeros(hz // 3, np.float32)], hz); e = "".join(s.text for s in W.transcribe("n.wav", language="ar", beam_size=5, condition_on_previous_text=False)[0])
            return .75 * ratio(nu(t), nu(e)) + .25 * ratio(but, O.transcrire(vers16("n.wav"))), e.strip()
        avant = note(x, 24000); E = []
        ecrire("a.wav", np.r_[b, x, b, x, b, x, b], 24000)          # le mot trois fois, entre des silences : un mot seul était mal converti
        for g in range(4):
            torch.manual_seed(g); y = V.generate("a.wav", target_voice_path=ref).numpy().ravel()
            for k in range(3):
                d = int((12000 + k * (len(x) + 12000) - 3000) * V.sr / 24000); z = y[d:d + int((len(x) + 6000) * V.sr / 24000)]; E.append((*note(z, V.sr), "chatterbox", z, V.sr))
        ecrire("a.wav", np.r_[b, x, b], 24000); src_se = K.extract_se(["a.wav"])
        for tau in (.3, .1): z = K.convert("a.wav", src_se, cible, tau=tau); E.append((*note(z, K.hps.data.sampling_rate), "openvoice", z, K.hps.data.sampling_rate))
        C = max((e for e in E if e[2] == "chatterbox"), key=lambda e: e[0]); P = max((e for e in E if e[2] == "openvoice"), key=lambda e: e[0]); seuil = avant[0] - .08
        ecrire(N / f"{src.stem}-cb.flac", C[3], C[4]); ecrire(N / f"{src.stem}-ov.flac", P[3], P[4])
        r = C if C[0] >= seuil else P if P[0] >= seuil else (*avant, "ancienne", x, 24000); ecrire(N / (src.stem + ".flac"), r[3], r[4])
        print(f"TIMBRE {r[2]} | {t} | avant {avant[0]:.2f} {avant[1]} | chatterbox {C[0]:.2f} {C[1]} | openvoice {P[0]:.2f} {P[1]}", flush=True)
if __name__ == "__main__": print(len(manquants())) if "--reste" in sys.argv else menage() if "--menage" in sys.argv else tout()
