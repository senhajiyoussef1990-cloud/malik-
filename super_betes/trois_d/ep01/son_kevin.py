# Bande-son documentaire de Kévin : voix de l'épisode, fond du canal, remous de nage, petites bulles, ver gobé. python son_kevin.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_kevin_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(5)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)], np.float32)
def boucle(x, a, b, v, fo=.5): n = int((b - a) * sr); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, v)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
rms = lambda x: np.sqrt((x ** 2).mean()) + 1e-9
def bulle(f, d=.07): k = int(d * sr); u = np.linspace(0, 1, k); return np.sin(2 * np.pi * np.cumsum(f * (1 + .7 * u)) / sr) * np.sin(np.pi * u) ** .7 * np.exp(-2.5 * u)
def remous(d, f=(60, 480)): k = int(d * sr); u = np.linspace(0, 1, k); return filtre(g.normal(size=k), *f) * np.sin(np.pi * u ** .7) ** 1.6
for f, v, e in (('abysses', .016, 'highpass=f=45'), ('lac', .010, 'lowpass=f=900')): y = charge(SO + f + '.wav', e); boucle(y, 0, FIN, v / rms(y), 1.)
lent = np.repeat(np.interp(np.arange(N), np.linspace(0, N, 40), .5 + .5 * g.random(40))[:, None], 2, 1); b_ = np.stack([filtre(g.normal(size=N), 60, 420) for _ in range(2)], 1); fond += (b_ / rms(b_) * .010 * lent).astype(np.float32)
t = 1.2
while t < FIN - 2:   # chapelets de petites bulles, rares et lointains
    f = 500 + 500 * g.random(); p_ = 1.2 * (g.random() - .5)
    for i in range(g.integers(2, 6)): met(bulle(f * (.8 + .6 * g.random()), .04 + .05 * g.random()).astype(np.float32), t + .11 * i + .05 * g.random(), .016 * (.5 + g.random()), pan=p_)
    t += 3.5 + 4.5 * g.random()
for a, b, p, d, m, v, *_ in S:
    p0 = p if isinstance(p, str) else p[0]
    if p0 in ('k_nage', 'k_dessous'):   # coups de queue : remous sourds
        for q in np.arange(.1, b - a - .5, .52): met(remous(.75).astype(np.float32), a + q, .10, pan=-.2 + .4 * q / (b - a))
    if p0 in ('k_sourire', 'k_profil', 'k_branchie', 'k_oeil'): met(remous(.5, (120, 900)).astype(np.float32), a + .7, .030)
    if p0 == 'k_aspire': met(remous(.30, (200, 2600)).astype(np.float32), a + 2.28, .30); met(charge(SO + 'gloup.wav'), a + 2.42, .34)
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, v, mus)
import action; ACT = action.melange(ACTION, mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9); print('voix %.1f | ambiance %.1f | musique %.1f dB' % tuple(r(z[int(41 * sr):int(80 * sr)]) for z in (voix, fond, mus)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True)
