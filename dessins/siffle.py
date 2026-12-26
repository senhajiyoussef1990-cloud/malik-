"""Cherche les « s » ratés, entendus comme des « f » (cas de « fuivre » dans la phrase de fin) : force du sifflement (5 à 9,5 kHz) de chaque mot qui contient un « s » prononcé, par rapport à la voyelle la plus forte.
usage : python3 siffle.py <voix.wav|video> …      un « s » net est entre -20 et -33 dB ; plus faible que -40 dB = à réécouter"""
import sys, re, subprocess, unicodedata, numpy as np
from faster_whisper import WhisperModel
SR = 24000
def lire(f, sr): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vn", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
def siffle(m):
    """le mot contient-il un « s » sourd prononcé ? (s au début, ss, ç, ce, ci, s après ou avant une consonne)"""
    m = m.lower().strip(" .,!?…:;»«'’-"); return bool(re.search(r"^s(?!h)|ss|ç|c[eéèêiîy]|[nrl]s[aeiouéè]|s[ptcq][a-zé]|tion", m))
if __name__ == "__main__":
    M = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
    for f in sys.argv[1:]:
        W = [w for s in M.transcribe(lire(f, 16000), language="fr", word_timestamps=True)[0] for w in s.words]; y = lire(f, SR); F = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(np.pad(y, 384), 768)[::48] * np.hanning(768), 1024, axis=1)); fr = np.fft.rfftfreq(1024, 1 / SR); h = np.convolve(F[:, (fr > 5000) & (fr < 9500)].mean(1), np.ones(10) / 10, "same"); t = np.arange(len(F)) * 48 / SR; O = []
        for w in W:
            if siffle(w.word):
                z = (t > w.start - .08) & (t < w.end + .05); g = (t > w.start - 1.5) & (t < w.end + 1.5); d = 20 * np.log10(h[z].max() / F[g].max() + 1e-6); O.append((d, w.word.strip(), w.start))
        print(f.split("/")[-1], " ".join(f"{m}@{a:.1f}s:{d:.0f}{' <<<' if d < -40 else ''}" for d, m, a in O), flush=True)
