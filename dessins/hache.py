"""Mesure ce qui rend une voix hachée ou ralentie : trous courts dans la parole, tremblement de la force (12 à 40 Hz), et débit (syllabes par seconde de parole).
usage : /root/venvs/cb/bin/python hache.py <fichier.wav[@début-fin]>=<texte> …"""
import sys, re, subprocess, numpy as np
def lire(f):
    f, _, z = f.partition("@"); o = []
    if z: a, b = map(float, z.split("-")); o = ["-ss", str(a), "-t", str(b - a)]
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *o, "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
def syllabes(t): t = re.sub(r"[’']", "", t.lower()); return sum(len(re.findall(r"[aeiouyàâéèêëîïôùûœ]+", re.sub(r"(?<=[^aeiouyéèê])es?$|ent$(?<=[a-z]{5})", "", m)) or [1]) for m in re.findall(r"\w+", t))
def mesure(y, texte=""):
    p = 80; n = len(y) // p; e = np.sqrt(np.array([(y[max(0, i * p - 80):i * p + 160] ** 2).mean() for i in range(n)]) + 1e-12); h = np.percentile(e, 95); d = 20 * np.log10(e / h)      # force toutes les 5 ms
    b = d < -32; tr = []; i = 0
    while i < n:
        if b[i]:
            j = i
            while j < n and b[j]: j += 1
            tr.append((i, j)); i = j
        else: i += 1
    T = [(j - i) * 5 for i, j in tr if i > 8 and j < n - 8]; court = [t for t in T if 15 <= t < 170]; longs = [t for t in T if t >= 170]; parle = (n - sum(j - i for i, j in tr if (j - i) * 5 >= 170 or i <= 8 or j >= n - 8)) * .005
    v = np.clip(d, -40, 0); v = v - v.mean(); F = np.abs(np.fft.rfft(v * np.hanning(n))) ** 2; q = np.fft.rfftfreq(n, .005); trem = F[(q > 12) & (q < 40)].sum() / F[(q > 1.5) & (q < 8)].sum()
    return dict(trous=len(court) / parle, ms=sum(court) / parle / 10, trem=trem, debit=syllabes(texte) / parle if texte else 0, pauses=len(longs), parle=parle)
if __name__ == "__main__":
    for a in sys.argv[1:]: f, _, t = a.partition("="); m = mesure(lire(f), t); print(f"{f.split('/')[-1]:28s} trous {m['trous']:.1f}/s  {m['ms']:4.1f}% du temps  tremblement {m['trem']:.2f}  débit {m['debit']:.1f} syll/s  pauses {m['pauses']}  parole {m['parle']:.1f} s")
