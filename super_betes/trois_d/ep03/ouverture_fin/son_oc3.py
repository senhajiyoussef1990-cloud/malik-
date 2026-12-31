# Bande-son de l'ouverture ou de la conclusion : voix, ambiance du milieu de chaque plan, musique. python son_oc3.py plan_ouverture3_n sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
import importlib; D_ = importlib.import_module(sys.argv[1]); S, V, FIN, MUSIQUES, DOSSIER = D_.S, D_.V, D_.FIN, D_.MUSIQUES, D_.DOSSIER
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(6)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)], np.float32)
def boucle(x, a, b, v, fo=.5): n = int((b - a) * sr); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, v)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
def sable(d, k_=1.): k = int(d * sr); u = np.linspace(0, 1, k); return filtre(g.normal(size=k) * (1 + 4 * (g.random(k) > .992)), 500, 4200) * np.sin(np.pi * u) ** 1.3 * (.6 + .4 * np.sin(2 * np.pi * 5 * u * d)) * k_
def eau(d, f=(70, 520)): k = int(d * sr); u = np.linspace(0, 1, k); return filtre(g.normal(size=k), *f) * np.sin(np.pi * u ** .6) ** 1.6
def bulle(f=600): d = .07 + .05 * g.random(); k = int(d * sr); u = np.linspace(0, 1, k); return np.sin(2 * np.pi * np.cumsum(f * (1 + .7 * u)) / sr) * np.sin(np.pi * u) ** .7 * np.exp(-2.5 * u)
rms = lambda x: np.sqrt((x ** 2).mean()) + 1e-9
MIL = dict(ro=(('prairie', .013),), h=(('prairie', .013),), b=(('mangrove', .012),), bs=(('lac', .014),), g=(('ronronne', .007),), f=(('foret_jour', .014),), m=(('foret_jour', .012), ('mousse', .008)), rk=(('ocean', .012), ('abysses', .009)))
SP = {}; X_ = {}
def ambiance(p): return SP.get(p, p.split('_')[0])
i = 0
while i < len(S):   # plans voisins du même milieu : une seule ambiance continue, fondue avec la suivante
    j = i
    while j + 1 < len(S) and ambiance(S[j + 1][2]) == ambiance(S[i][2]): j += 1
    for f, v in MIL[ambiance(S[i][2])]: X_.setdefault(f, charge(SO + f + '.wav')); boucle(X_[f], max(0, S[i][0] - .15), min(FIN, S[j][1] + .15), v / rms(X_[f]), .3)
    i = j + 1
for a, b, p, d, m, v, *_ in S:
    if p == 'h_tombe':   # la barre touche l'herbe, rebondit une fois : choc sourd et tintement bref des disques
        for t, k_ in ((a + .56, 1.), (a + .92, .38)): n_ = int(.5 * sr); u = np.arange(n_) / sr; met((np.sin(2 * np.pi * (62 * u - 30 * u * u)) * np.exp(-u * 11) + .35 * filtre(g.normal(size=n_), 90, 700) * np.exp(-u * 26) + .05 * sum(np.sin(2 * np.pi * q * u) for q in (1180, 1735, 2410)) * np.exp(-u * 15)).astype(np.float32), t, .30 * k_)
    if p == 'h_ombre':   # les disques tintent quand la barre décolle, arrive aux épaules, puis se bloque en haut
        for t, k_ in ((a + .42, .7), (a + 1.64, 1.), (a + 2.68, .8)): n_ = int(.4 * sr); u = np.arange(n_) / sr; met((sum(np.sin(2 * np.pi * q * u) for q in (1180, 1735, 2410)) * np.exp(-u * 17) * .05 + .10 * filtre(g.normal(size=n_), 200, 1500) * np.exp(-u * 40)).astype(np.float32), t, .22 * k_)
    if p in ('g_detente',): met(charge(SO + 'whoosh.wav'), a + .55, .07)
    if p == 'rk_frappe': met(charge(SO + 'poing.wav', 'lowpass=f=900'), a + 1.15, .22)
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, v, mus)
import action; ACT = action.melange(D_.ACTION, mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(rms(z)); print('voix %.1f | ambiance %.1f | musique %.1f dB' % tuple(r(z[int(5 * sr):int(40 * sr)]) for z in (voix, fond, mus)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[2]], check=True)
