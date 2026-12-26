"""Compare les « s » d'une voix convertie avec ceux de notre enregistrement d'origine (même rythme) : un « s » affaibli s'entend comme un « f ».
usage : /root/venvs/img/bin/python siffle_origine.py <épisode> [réplique …]      perte en dB de chaque « s », au-dessus de 9 dB = à refaire"""
import sys, os, json, subprocess, numpy as np, grok_plans as GP
SR = 24000
def lire(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
def aigu(y):
    F = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(np.pad(y, 384), 768)[::120] * np.hanning(768), 1024, axis=1)); fr = np.fft.rfftfreq(1024, 1 / SR); b = F[:, (fr > 150) & (fr < 3000)].mean(1)
    return np.convolve(F[:, (fr > 4500) & (fr < 9500)].mean(1), np.ones(5) / 5, "same") / np.percentile(b, 95), b / np.percentile(b, 95)
def pertes(orig, conv):
    (h0, b0), (h1, b1) = aigu(lire(orig)), aigu(lire(conv)); n, m = len(b0), len(b1); L = lambda h, b: np.stack([np.log10(b + .02), np.log10(h + .02)], 1)
    C = np.abs(L(h0, b0)[:, None] - L(h1, b1)[None]).sum(2); I = np.arange(n)[:, None]; J = np.arange(m)[None]; C[np.abs(I - J) > 160] = 9.; D = np.full((n + 1, m + 1), 1e9); D[0, :80] = 0                      # recalage local : la conversion peut raccourcir les blancs
    for i in range(1, n + 1):
        d = np.minimum(D[i - 1, :-1], D[i - 1, 1:] + .15) + C[i - 1]; r = D[i]
        for j in range(1, m + 1): v = r[j - 1] + .15 + C[i - 1, j - 1]; r[j] = d[j - 1] if d[j - 1] < v else v
    j = int(np.argmin(D[n, max(1, m - 160):])) + max(1, m - 160); V = np.zeros(n, int); i = n
    while i > 0:
        V[i - 1] = j - 1; q = np.argmin([D[i - 1, j - 1], D[i - 1, j] + .15, D[i, j - 1] + .15]) if j > 1 else 1
        if q == 0: i -= 1; j -= 1
        elif q == 1: i -= 1
        else: j -= 1
    R = []
    for i in range(3, n - 3):
        if h0[i] > 10 ** (-24 / 20) and h0[i] == h0[max(0, i - 12):i + 13].max() and h0[i] > b0[i] * .5: z = h1[max(0, V[i] - 10):V[i] + 11]; R.append((i * 120 / SR, 20 * np.log10(h0[i] / (z.max() + 1e-6))))
    return R
if __name__ == "__main__":
    e = int(sys.argv[1]); T = {l["id"]: l["text"] for l in json.load(open(f"{GP.R_}{GP.DOS[e]}/lignes.json"))}; n = 0
    for k in sys.argv[2:] or T:
        f = f"voix_ici/{e}_{k}.wav"; o = f"{GP.R_}{GP.DOS[e]}/voix/{k}.mp3"
        if not os.path.exists(f): continue
        R = pertes(o, f); M = [x for x in R if x[1] > 9]; n += bool(M); print(k, " ".join(f"{t:.1f}s:{d:.0f}{'<<<' if d > 9 else ''}" for t, d in R), "|", T[k][:70] if M else "")
    print("répliques à réécouter :", n)
