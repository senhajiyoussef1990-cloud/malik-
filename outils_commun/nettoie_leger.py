"""Nettoyage léger des répliques, à partir des originaux de voix/brut/ : garde la fin douce des mots (« s'ouvrent », « l'appât »), que nettoie_voix.py efface parfois.
usage : python3 nettoie_leger.py <ep>/voix [id ...]"""
import glob, os, subprocess, sys, numpy as np, noisereduce as nr
from scipy.io import wavfile
d = sys.argv[1]
for b in sorted(glob.glob(f"{d}/brut/*.mp3")):
    k = os.path.basename(b)[:-4]
    if sys.argv[2:] and k not in sys.argv[2:]: continue
    t = f"{d}/{k}.tmp.wav"; subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", b, "-ac", "1", "-ar", "44100", t], check=True); sr, y = wavfile.read(t); y = y.astype(np.float32) / 32768
    fr = 1024; e = np.array([np.sqrt(np.mean(y[i:i + fr] ** 2)) for i in range(0, len(y) - fr, fr)]); calme = np.concatenate([y[i * fr:(i + 1) * fr] for i in np.argsort(e)[:max(4, len(e) // 8)]]); z = nr.reduce_noise(y=y, sr=sr, y_noise=calme, prop_decrease=.6, stationary=True)
    env = np.convolve(np.abs(z), np.ones(1323) / 1323, mode="same"); s = np.percentile(env, 95) * .012; g = np.convolve(np.clip((env - s) / s, 0, 1), np.ones(2646) / 2646, mode="same"); z = z * g; n = int(.012 * sr); z[:n] *= np.linspace(0, 1, n); z[-n:] *= np.linspace(1, 0, n)
    wavfile.write(t, sr, (np.clip(z, -1, 1) * 32767).astype(np.int16)); subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", t, "-af", "highpass=f=70", "-t", f"{len(y) / sr:.3f}", "-c:a", "libmp3lame", "-q:a", "2", f"{d}/{k}.mp3"], check=True); os.remove(t)
print("nettoyage léger fait")
