"""Phrase de fin : le « s » de « suivre » manquait dans la prise 39_22 (on entendait « fuivre »). La phrase « Arrête de suivre les moutons. » est reprise de la prise 34_25, même voix, recollée dans les blancs.
usage : /root/venvs/cb/bin/python fin_suivre.py <39_22 avant.wav> voix_grok/34_25.wav voix_grok/39_22.wav"""
import sys, numpy as np, soundfile as sf
a, sr = sf.read(sys.argv[1], dtype="float32"); b, s2 = sf.read(sys.argv[2], dtype="float32"); assert sr == s2 == 24000
def debut(y, t0, t1): r = np.sqrt(np.convolve(y ** 2, np.ones(240) / 240, "same")); z = r[int(t0 * sr):int(t1 * sr)]; return t0 + np.flatnonzero(z > r.max() * .1)[0] / sr
def niveau(y, t0, t1): z = y[int(t0 * sr):int(t1 * sr)]; return np.sqrt((z ** 2).mean())
da, db = debut(a, .3, 1.2), debut(b, .3, 1.2); g = niveau(a, da, da + 1.45) / niveau(b, db, db + 1.45); P0, P1 = da - .06, da + 1.62; k0, k1 = int(P0 * sr), int(P1 * sr); q = int((db - .06) * sr); m = b[q:q + k1 - k0] * g
n = int(.03 * sr); f = np.linspace(0, 1, n, dtype=np.float32); y = a.copy(); y[k0:k1] = m; y[k0:k0 + n] = a[k0:k0 + n] * (1 - f) + m[:n] * f; y[k1 - n:k1] = m[-n:] * (1 - f) + a[k1 - n:k1] * f
sf.write(sys.argv[3], y, sr); print(f"début {da:.2f} / {db:.2f} s, niveau x{g:.2f}, collé de {P0:.2f} à {P1:.2f} s ; reste à la coupure : {20 * np.log10(niveau(a, P1 - .03, P1 + .03) + 1e-6):.0f} et {20 * np.log10(niveau(b, db - .06 + P1 - P0 - .03, db - .06 + P1 - P0) + 1e-6):.0f} dB")
