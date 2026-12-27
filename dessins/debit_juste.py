"""Ramène une voix trop lente au débit de la parole normale : blancs raccourcis, puis débit resserré par recollage de périodes (ffmpeg atempo, sans son baveux ; jamais au ralenti).
usage : /root/venvs/cb/bin/python debit_juste.py <épisode> <réplique> …      essais lus dans <brouillon>/vt et <brouillon>/anc, résultat : voix_ici/<ép>_<réplique>.wav ; VISE=5.1 syllabes par seconde"""
import sys, os, glob, json, subprocess, numpy as np
import grok_plans as GP; from hache import lire, mesure
S = "/tmp/claude-0/s/045238460676/scratchpad"; SR = 24000; VISE = float(os.environ.get("VISE", 5.1)); MAXI = 1.38; BLANC = .30
def son(f, af="anull"): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-af", af, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
def blancs(y, garde):
    """aucun silence de plus de `garde` secondes à l'intérieur de la réplique ; coupe au milieu du blanc, fondu de 10 ms"""
    r = np.sqrt(np.convolve(y ** 2, np.ones(SR // 100) * 100 / SR, "same")); b = r < r.max() * .02; i = 0; M = []; d = 0; f = SR // 100
    while i < len(b):
        if b[i]:
            j = i
            while j < len(b) and b[j]: j += 1
            if j - i > garde * SR and i > 0 and j < len(b): c = i + int(garde * SR * .5); e = j - int(garde * SR * .5); M.append(y[d:c]); d = e
            i = j
        else: i += 1
    M.append(y[d:]); o = M[0]
    for m in M[1:]: k = np.linspace(0, 1, f, dtype=np.float32); o = np.concatenate([o[:-f], o[-f:] * (1 - k) + m[:f] * k, m[f:]])
    return o
def queue(y, sr=SR):
    """coupe le petit claquement isolé que la voix de synthèse laisse parfois après le dernier mot"""
    r = np.sqrt(np.convolve(y ** 2, np.ones(sr // 200) * 200 / sr, "same")); a = r > r.max() * .004; B = np.flatnonzero(np.diff(np.r_[0, a.astype(int), 0])).reshape(-1, 2); G = [list(B[0])]
    for i, j in B[1:]:
        if i - G[-1][1] < .05 * sr: G[-1][1] = j
        else: G.append([i, j])
    while len(G) > 1 and G[-1][1] - G[-1][0] < .06 * sr and G[-1][0] - G[-2][1] > .07 * sr: G.pop()
    e = min(len(y), G[-1][1] + int(.03 * sr)); y = y[:e].copy() if e < len(y) - .02 * sr else y; f = int(.02 * sr); y[-f:] *= np.linspace(1, 0, f, dtype=np.float32); return y
DITE = lambda l: l.get("dit", l["text"])          # nombres écrits en toutes lettres : les syllabes se comptent sur ce qui est dit
if __name__ == "__main__":
    import soundfile as sf
    EP = int(sys.argv[1]); TX = {l["id"]: l for l in json.load(open(f"{GP.R_}{GP.DOS[EP]}/lignes.json"))}; L = []
    for k in sys.argv[2:]:
        for f in sorted(glob.glob(f"{S}/vt/{EP}_{k}_*.wav")) or [f"{S}/anc/{EP}_{k}.wav"]: L.append((k, f))
    json.dump([[f, TX[k]["text"]] for k, f in L], open(S + "/dj.json", "w")); R = json.loads(subprocess.run(["python3", "nettete.py", S + "/dj.json"], env=dict(os.environ, HF_HUB_OFFLINE="1"), capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1])
    for k in sys.argv[2:]:
        C = [(v - .06 * max(0, VISE - mesure(lire(f), DITE(TX[k]))["debit"]), v, f) for (q, f), (v, m) in zip(L, R) if q == k]; _, v, f = max(C); d = mesure(lire(f), DITE(TX[k]))["debit"]; t = float(np.clip(VISE / d, 1, MAXI)); y0 = queue(son(f))
        sf.write(S + "/dj.wav", blancs(y0, BLANC * t), SR); y = son(S + "/dj.wav", f"atempo={t:.3f}"); sf.write(f"voix_ici/{EP}_{k}.wav", y * .9 / abs(y).max(), SR); print(EP, k, f"{os.path.basename(f)} netteté {v:.2f}, débit {d:.1f} -> {mesure(lire(f'voix_ici/{EP}_{k}.wav'), DITE(TX[k]))["debit"]:.1f} (x{t:.2f}), {len(y0) / SR:.2f} -> {len(y) / SR:.2f} s", flush=True)
