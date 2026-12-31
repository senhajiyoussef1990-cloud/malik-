# Bande-son documentaire de Monique : voix de l'épisode, savane, vent léger, pépiements de la colonie, ailes. Aucun bruit de pas. python son_monique.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_monique_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(5)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None):
    b = fond if b is None else b; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += (x[:n] * v).astype(np.float32)
def boucle(x, a, b, v, fo=.5): n = int((b - a) * sr); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, v)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
rms = lambda x: np.sqrt((x ** 2).mean()) + 1e-9
NU = [(68.0, 69.6), (75.2, 77.8)]   # nuit : grillons, plus d'oiseaux
y = charge(SO + 'savane.wav', 'highpass=f=110,lowpass=f=7500')[int(1.2 * sr):int(6.2 * sr)]; boucle(np.concatenate([y, y[::-1]]), 0, FIN, .0085 / rms(y), 1.)
y = charge(SO + 'grillons.wav', 'highpass=f=1800'); [boucle(y, a, b, .011 / rms(y), .4) for a, b in NU]
P_ = charge(SO + 'piaille.wav', 'asetrate=48000*1.42,aresample=48000,highpass=f=2600,lowpass=f=7800'); CR = [P_[int(a / 1.42 * sr):int(b / 1.42 * sr)] for a, b in ((.23, .41), (.49, .68), (.93, 1.08), (1.18, 1.35), (1.39, 1.58), (1.66, 1.88), (1.96, 2.17))]; CR = [c * np.hanning(len(c))[:, None] ** .4 / rms(c) for c in CR]
def pepie(a, b, v, dens):   # petits cris secs, dispersés à gauche et à droite, par grappes
    t = a
    while t < b:
        k = 1 + int(4 * g.random()); pan = .25 + .5 * g.random(); u = t; w = v * (.35 + .65 * g.random())
        for _ in range(k):
            c = CR[g.integers(len(CR))]
            if not any(x - .3 < u < y_ for x, y_ in NU): met(c * np.array([1 - pan, pan]) * 1.4, u, w)
            u += .11 + .10 * g.random()
        t = u + g.exponential(1 / dens)
pepie(.3, FIN - 2, .0075, .9); [pepie(a, b, .016, 2.2) for a, b, p, *_ in S if p in ('m_voisins', 't_trous', 'n_bas', 'n_vie')]
def souffle(a, b, v):   # rafale : bruit large dont la force et la hauteur ondulent, sans sifflement
    n = int((b - a) * sr); t = np.arange(n) / sr; e = .62 + .25 * np.sin(3.1 * t) * np.sin(1.7 * t + 1) + .13 * np.sin(.9 * t + 2); x = np.stack([filtre(g.normal(size=n), 90, 420) + .45 * e * filtre(g.normal(size=n), 420, 1500) for _ in range(2)], 1); k = int(.45 * sr); w = np.ones(n); w[:k] = np.linspace(0, 1, k); w[-k:] = np.linspace(1, 0, k); met(x / rms(x) * (e * w)[:, None], a, v)
def ailes(a, b, v):   # froufrou d'ailes très discret
    n = int((b - a) * sr); t = np.arange(n) / sr; e = (.5 + .5 * np.sin(2 * np.pi * 10.5 * t)) ** 2 * np.sin(np.pi * np.clip(t / (b - a), 0, 1)) ** .6; x = np.stack([filtre(g.normal(size=n), 250, 1700) for _ in range(2)], 1); met(x / rms(x) * e[:, None], a, v)
ailes(.15, 1.3, .035); souffle(64.0, 67.4, .012); souffle(111.4, 116.6, .012)
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y / rms(y) * .022, a, 1., mus); print(nom, 'rms fichier %.3f' % rms(y))
import action; ACT = action.melange(ACTION, mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9); print('voix %.1f | ambiance %.1f | musique %.1f dB' % tuple(r(z[int(4 * sr):int(60 * sr)]) for z in (voix, fond, mus)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True)
