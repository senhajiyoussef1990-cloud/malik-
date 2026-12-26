"""Réplique lue directement par le modèle de voix au timbre de référence (narrateur, renard, mouton) : plus net que la conversion d'un enregistrement quand la voix est grave.
usage : [GRAINES=1,2,3] /root/venvs/cb/bin/python voix_tts.py <épisode> <réplique> …
essais gardés : <brouillon>/vt/<ép>_<réplique>_<graine>.wav ; choix : voix_ici/<ép>_<réplique>.wav si plus net que l'actuel (note = netteté, puis ressemblance du timbre)"""
import sys, os, json, subprocess, shutil, re, numpy as np, torch, librosa, soundfile as sf; torch.set_num_threads(3)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS; from chatterbox.models.s3gen import S3GEN_SR as SR; from meme_voix_ref import REF, son
import grok_plans as GP; from hache import mesure, lire as lire16
EP = int(sys.argv[1]); K = sys.argv[2:]; TX = {l["id"]: l for l in json.load(open(f"{GP.R_}{GP.DOS[EP]}/lignes.json"))}; REFV = {"mouton": "mouton", "renard": "renard", "narr": "narrateur"}; TMP = "/tmp/claude-0/s/045238460676/scratchpad/vt"; os.makedirs(TMP, exist_ok=True); GR = [int(g) for g in os.environ.get("GRAINES", "1,2,3").split(",")]
DIT = {"50 %": "cinquante pour cent", "2026": "deux mille vingt-six", "2025": "deux mille vingt-cinq", "516": "cinq cent seize", "’": "'", "…": ","}
def dit(t):
    for a, b in DIT.items(): t = t.replace(a, b)
    return re.sub(r"\s+([,.])", r"\1", t)
def fin_propre(w, sr):
    """retire un claquement isolé après un blanc, en fin de réplique"""
    r = np.sqrt(np.convolve(w ** 2, np.ones(sr // 200) * 200 / sr, "same")); k = np.flatnonzero(r > r.max() * .08); z = np.flatnonzero(np.diff(k) > sr * .22)
    return w[:k[z[-1]] + int(.08 * sr)] * np.r_[np.ones(max(0, k[z[-1]] + int(.03 * sr))), np.linspace(1, 0, k[z[-1]] + int(.08 * sr) - max(0, k[z[-1]] + int(.03 * sr)))].astype(np.float32) if len(z) and k[-1] - k[z[-1] + 1] < sr * .07 else w
LENT, VITE = 4.9, 6.8                                                       # débit voulu en syllabes par seconde (nos enregistrements : 5 à 6,5) ; en dehors, l'essai est pénalisé
def vif():
    """le narrateur prend le rythme de notre enregistrement (6 syllabes par seconde), avec le timbre de référence : le rythme de la référence seule est trop lent (3,5)"""
    z = np.concatenate([lire16(f"{GP.R_}livraison/voix/{k}.mp3") for k in ("s03a", "s13a", "s04a")])[:M.ENC_COND_LEN]; v, _ = M.s3gen.tokenizer.forward([z], max_len=M.t3.hp.speech_cond_prompt_len); M.conds.t3.cond_prompt_speech_tokens = torch.atleast_2d(v)
M = ChatterboxMultilingualTTS.from_pretrained(device="cpu"); E = {}
def timbre(y, sr): e = M.ve.embeds_from_wavs([librosa.resample(y, orig_sr=sr, target_sr=16000)], sample_rate=16000)[0]; return e / np.linalg.norm(e)
L = []; q0 = None
for k in sorted(K, key=lambda k: TX[k]["who"]):
    q = REFV[TX[k]["who"]]; r = f"{TMP}/ref_{q}.wav"
    if q != q0: y = np.concatenate([np.concatenate([son(f"../Grok/episode_{f}.mp4", SR, a, d), np.zeros(int(.25 * SR), np.float32)]) for f, a, d in REF[q]]); sf.write(r, y, SR); E[q] = timbre(y, SR); M.prepare_conditionals(r, exaggeration=.5); q0 = q; vif() if q == "narrateur" else None
    for g in GR:
        f = f"{TMP}/{EP}_{k}_{'v' if q == 'narrateur' else ''}{g}.wav"
        if not os.path.exists(f):
            torch.manual_seed(g); w = M.generate(dit(TX[k].get("dit", TX[k]["text"])), language_id="fr", exaggeration=.5, cfg_weight=.3 if q == "narrateur" else .5, temperature=.65).squeeze(0).numpy(); w, _ = librosa.effects.trim(w, top_db=38, frame_length=1024, hop_length=256); w = fin_propre(w, SR); sf.write(f, w * .9 / abs(w).max(), SR)
        w, _ = sf.read(f, dtype="float32"); L.append((k, f, float(E[q] @ timbre(w, SR)), len(w) / SR)); print(k, g, f"{len(w) / SR:.2f} s, timbre {L[-1][2]:.2f}", flush=True)
for k in K:
    a = f"voix_ici/{EP}_{k}.wav"
    if os.path.exists(a): w, s = sf.read(a, dtype="float32"); L.append((k, a, float(E[REFV[TX[k]["who"]]] @ timbre(w, s)), len(w) / s))
json.dump([[f, TX[k]["text"]] for k, f, *_ in L], open(TMP + "/net.json", "w")); R = json.loads(subprocess.run(["python3", "nettete.py", TMP + "/net.json"], env=dict(os.environ, HF_HUB_OFFLINE="1"), capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1])
DB = {f: mesure(lire16(f), TX[k]["text"])["debit"] for k, f, *_ in L}; hors = lambda f: .15 * max(0, LENT - DB[f]) + .15 * max(0, DB[f] - VITE)
for k in K:
    C = sorted(((v + .35 * min(t, .85) - hors(f), v, t, d, f, m) for (q, f, t, d), (v, m) in zip(L, R) if q == k), reverse=True)
    for n, v, t, d, f, m in C: print(k, f"netteté {v:.2f} timbre {t:.2f} débit {DB[f]:.1f} {d:.2f} s", os.path.basename(f), m, flush=True)
    if C[0][4] != f"voix_ici/{EP}_{k}.wav": shutil.copyfile(C[0][4], f"voix_ici/{EP}_{k}.wav")
