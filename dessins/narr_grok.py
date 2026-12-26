"""Phrase du narrateur dite par Grok, ramenée au débit normal (même voix, blancs raccourcis, débit resserré), puis plan remonté dessus à vitesse d'origine.
usage : /root/venvs/cb/bin/python narr_grok.py 34_17 39_15 …      voix_grok/<ép>_<plan>.wav -> voix_ici/<ép>_g<plan>.wav -> grok/<ép>_plan_<nn>_redouble.mp4"""
import sys, os, json, subprocess, numpy as np, soundfile as sf
from debit_juste import son, blancs, queue, SR, S; from hache import syllabes
VISE, MAXI = 5.3, 1.38
def mots(f): j = f"{S}/ng_{os.path.basename(f)}.json"; subprocess.run(["python3", "mots_grok.py", f, j], env=dict(os.environ, HF_HUB_OFFLINE="1"), check=True, stdout=subprocess.DEVNULL); return json.load(open(j))
def debit(M): return syllabes(" ".join(m[0] for m in M)) / sum(min(m[2] - m[1], 1.1) for m in M)
if __name__ == "__main__":
    for p in sys.argv[1:]:
        e, n = p.split("_"); f = f"voix_grok/{p}.wav"; M = mots(f); d = debit(M); t = float(np.clip(VISE / d, 1, MAXI)); y = son(f)[max(0, int((M[0][1] - .06) * SR)):int((M[-1][2] + .18) * SR)]; k = int(.02 * SR); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k)
        g = f"{S}/ng_{p}.wav"; sf.write(g, blancs(y, .30 * t), SR); y2 = queue(son(g, f"atempo={t:.3f}")); o = f"voix_ici/{e}_g{n}.wav"; sf.write(o, y2 * .9 / abs(y2).max(), SR)
        c = f"grok/{e}_plan_{n}_corrige.mp4"; c = c if os.path.exists(c) else f"../Grok/episode_{e}/videos/plan_{n}.mp4"
        print(p, f"débit {d:.1f} -> x{t:.2f}, {len(y) / SR:.2f} -> {len(y2) / SR:.2f} s", flush=True); subprocess.run(["/root/venvs/img/bin/python", "narre.py", c, f"grok/{e}_plan_{n}_redouble.mp4", o], check=True, stdout=subprocess.DEVNULL)
