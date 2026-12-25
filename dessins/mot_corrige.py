"""Plan 1 de l'épisode 39 : « l'arvent » redevient « l'argent », mot repris de notre phrase mise à la voix du mouton de Grok, posé au même endroit et à la même durée"""
import subprocess, numpy as np, soundfile as sf, librosa, sys
son = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
SR = 24000; g = son("../Grok/episode_39/videos/plan_01.mp4"); n = son(sys.argv[1])
def bornes(y, a, b):                                                                    # fin réelle de la parole entre a et b
    r = np.sqrt(np.convolve(y ** 2, np.ones(480) / 480, "same")); k = np.where(r[int(a * SR):int(b * SR)] > r.max() * .06)[0]; return a + k[-1] / SR
ga, gb = 4.86, bornes(g, 4.86, 5.9); na, nb = 3.50, bornes(n, 3.5, 4.1); print("Grok", ga, round(gb, 2), "| nous", na, round(nb, 2))
m = n[int((na - .02) * SR):int((nb + .04) * SR)]; r = len(m) / SR / (gb + .04 - ga + .02); m = librosa.effects.time_stretch(m, rate=float(np.clip(r, .72, 1.3))); rms = lambda x: np.sqrt((x ** 2).mean())
m *= rms(g[int(ga * SR):int(gb * SR)]) / rms(m); i = int((ga - .02) * SR); f = int(.02 * SR); e = np.ones(len(m)); e[:f] = np.linspace(0, 1, f); e[-f:] = np.linspace(1, 0, f); o = g.copy(); fin = max(i + len(m), int((gb + .1) * SR)); w = np.ones(len(g)); w[i:fin] = 0; w[i:i + f] = np.linspace(1, 0, f); w[fin:fin + f] = np.linspace(0, 1, f); o *= w; o[i:i + len(m)] += m * e; sf.write("voix_grok/39_01.wav", o, SR); print("étiré", round(r, 2), "pic", round(float(abs(o).max()), 2))
