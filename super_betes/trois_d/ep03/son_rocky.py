# Bande-son documentaire de Rocky : voix de l'épisode, mer vue de dessous, crépitement lointain du récif, coup de massue, bulle, coquille (aucun bruit de pas). python son_rocky.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_rocky_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(5)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)], np.float32)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
def norme(x, db): return x * 10 ** (db / 20) / (np.sqrt((x ** 2).mean()) + 1e-9)
def boucle(x, a, b, fo=.8): n = int((b - a) * sr); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, 1)
boucle(norme(charge(SO + 'ocean.wav', 'lowpass=f=300'), -33), 0, FIN); boucle(norme(charge(SO + 'abysses.wav', 'lowpass=f=500'), -41), 0, FIN)
for _ in range(int(FIN * 9)):   # le récif crépite doucement, au loin
    k = int(.006 * sr); u = np.arange(k) / sr; met((filtre(g.normal(size=k), 2500, 9000) * np.exp(-u * 900)).astype(np.float32), (FIN - .1) * g.random(), .010 + .030 * g.random() ** 4, pan=.8 * (2 * g.random() - 1))
def salle(x, d=.8):   # l'eau étouffe et prolonge les chocs
    y = np.concatenate([x, np.zeros(int(d * sr))]); z = y.copy()
    for r, a in ((.017, .30), (.037, .24), (.071, .18), (.127, .12), (.211, .08), (.330, .05)): k = int(r * sr); z[k:] += filtre(y[:-k], 80, 1500) * a
    return z
def choc(d=.5, dur=1.):   # coup sec et lourd
    k = int(d * sr); u = np.arange(k) / sr; f = 120 * np.exp(-u * 11) + 44; return salle(1.2 * np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-u * 9) + dur * 1.6 * filtre(g.normal(size=k), 900, 6500) * np.exp(-u * 130) + .8 * filtre(g.normal(size=k), 200, 1100) * np.exp(-u * 32))
def casse(d=1.):   # éclats de coquille
    k = int(d * sr); x = np.zeros(k)
    for _ in range(26): j = int(.55 * d * sr * g.random() ** 2); m_ = int(.05 * sr); w = np.arange(m_) / sr; f = 1300 + 2600 * g.random(); y = (np.sin(2 * np.pi * f * w) * .5 + filtre(g.normal(size=m_), 1200, 6000)) * np.exp(-w * (90 + 90 * g.random())) * g.random(); x[j:j + m_] += y[:len(x[j:j + m_])]
    return salle(x, .5)
def elan(d): k = int(d * sr); u = np.linspace(0, 1, k); return filtre(g.normal(size=k), 90, 700) * u ** 2.2 * np.minimum(1, (1 - u) * 14)   # l'eau que l'on fend
def bulles(d, v=-38): x = charge(SO + 'bulles.wav', 'lowpass=f=2600'); y = x[:int(d * sr)].copy(); k = int(.25 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; return norme(y, v)
def quand(d, m, v, a, b, t): return [] if isinstance(m, tuple) or not (d <= t * 24 < d + (b - a) * 24 * v) else [a + (t * 24 - d) / 24 / v]
P_ = lambda x, v, t: met((x / np.abs(x).max()).astype(np.float32), t, v)
for a, b, p, d, m, v, *_ in S:
    Q = lambda t: quand(d, m, v, a, b, t)
    if p == 'r_frappe': [(P_(choc(), .62, t), met(norme(elan(.10), -24).astype(np.float32), t - .10, 1)) for t in Q(1.23)]; [(P_(choc(.35, 1.4), .34, t), P_(casse(), .24, t + .01), met(bulles(1.3), t + .05, 1)) for t in Q(1.40)]
    if p == 'r_menace': [met(norme(elan(.16), -31).astype(np.float32), t - .06, 1) for q in (1.32, 2.07) for t in Q(q)]
    if p == 'r_ralenti': met(norme(elan(b - a - .3), -33).astype(np.float32), a + .1, 1); [P_(choc(.7, .5), .36, t) for t in Q(3.18)]
    if p == 'r_bulle': [P_(choc(.7, .5), .40, t) for t in Q(.42)]; [met(norme(elan(1.6), -36).astype(np.float32), t, 1) for t in Q(2.4)]; [(P_(choc(.5, 1.6), .52, t), P_(casse(1.3), .26, t + .03), met(bulles(1.5), t + .1, 1)) for t in Q(4.16)]; met(bulles(2.6, -40), a + .7, 1)
    if p == 'r_onde': [(P_(choc(.6, 1.2), .50, t), P_(casse(1.3), .26, t + .02), met(bulles(1.8), t + .1, 1)) for t in Q(.64)]
    if p == 'r_sort': met(bulles(1.4, -42), a + .9, 1)
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES:   # chaque musique est ramenée au même niveau, nettement sous la voix
    y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); y *= v / .09 * 10 ** (-28 / 20) / np.sqrt((y ** 2).mean()); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, 1., mus)
import action; ACT = action.melange(ACTION, mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
for a, b in ((12, 25), (26, 45), (49, 61), (67, 70), (73, 87), (91, 103), (105, 131)): print(a, b, 'voix %.1f | ambiance %.1f | musique+action %.1f dB' % tuple(r(z[int(a * sr):int(b * sr)]) for z in (voix, fond, ACT)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True); os.remove(f'mix_{os.getpid()}.wav')
