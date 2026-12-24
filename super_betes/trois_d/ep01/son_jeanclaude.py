# Bande-son documentaire de Papy Jean-Claude : voix de l'épisode, grand fond, craquements lointains de la banquise, remous lents. python son_jeanclaude.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_jeanclaude_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(6)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)], np.float32)
def boucle(x, a, b, v, fo=.5): n = int((b - a) * sr); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, v)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
rms = lambda x: np.sqrt((x ** 2).mean()) + 1e-9
y = charge(SO + 'abysses.wav'); boucle(y, 0, FIN, .022 / rms(y))
y = charge(SO + 'ocean.wav', 'lowpass=f=900'); boucle(y, 0, FIN, .007 / rms(y))
def eau(d, f=(55, 420)): k = int(d * sr); u = np.linspace(0, 1, k); return filtre(g.normal(size=k), *f) * np.sin(np.pi * u ** .6) ** 1.6
def echo(x): y = np.concatenate([x, np.zeros(int(1.6 * sr))]); return sum(np.concatenate([np.zeros(int(r * sr)), y])[:len(y)] * a for r, a in ((0, 1), (.19, .42), (.41, .30), (.73, .20), (1.15, .12)))
def craque():   # la banquise travaille au loin : craquement grave et glissant, avec longue résonance
    d = .5 + .5 * g.random(); k = int(d * sr); u = np.linspace(0, 1, k); f = 150 + 160 * g.random(); p = np.cumsum(f * (1 + 1.4 * np.exp(-7 * u))) / sr; x = np.sin(2 * np.pi * p) * np.exp(-6 * u) + .5 * filtre(g.normal(size=k) * (1 + 8 * (g.random(k) > .997)), 180, 1500) * np.exp(-9 * u); return echo(x * np.minimum(1, u * 60))
for a, b, p, d, m, v, *_ in S:
    L_ = b - a
    if p in ('jc_banquise', 'jc_dessous', 'jc_bouche'): [met(craque(), a + q, .035 + .03 * g.random(), pan=1.1 * (g.random() - .5)) for q in ((.6, 2.5) if L_ > 3 else (.7,))]
    if p in ('jc_queue', 'jc_surgit', 'jc_loin'): met(eau(2.4), a + .3, .16 if p != 'jc_surgit' else .24); L_ > 4.5 and met(eau(2.2), a + 2.6, .15)
    if p in ('jc_gros', 'jc_passe', 'jc_dessus'): met(eau(min(2.4, L_)), a + .1, .075, pan=.25)
met(eau(.5, (120, 900)), 11.6, .16, pan=.35); met(eau(.4, (130, 1000)), 12.5, .11, pan=.45)   # la morue s'en va
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; y *= .125 / rms(y); met(y, a, v / .08, mus)
import action; mus = mus * .40; ACT = action.melange(ACTION, mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(rms(z))
for nom, i, j in (('ouverture', 0, 5), ('action', 8.6, 11.7), ('milieu', 34, 60), ('fin', 99, 121)): print(nom, 'voix %.1f | ambiance %.1f | musique %.1f dB' % tuple(r(z[int(i * sr):int(j * sr)]) for z in (voix, fond, ACT)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True); os.remove(f'mix_{os.getpid()}.wav')
