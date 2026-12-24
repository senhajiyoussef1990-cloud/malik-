# Bande-son de l'ouverture ou de la conclusion : voix, ambiance du milieu de chaque plan, musique. python son_oc.py plan_ouverture_n sortie.wav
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
for k, t in V:   # « allongée sur le dos » coupé : à l'image, Gilbert est couché sur le côté
    if k == 's0_00': i0, i1 = int((t + 2.8) * sr), int((t + 4.4) * sr); voix[i0:i1] = 0
def sable(d, k_=1.): k = int(d * sr); u = np.linspace(0, 1, k); return filtre(g.normal(size=k) * (1 + 4 * (g.random(k) > .992)), 500, 4200) * np.sin(np.pi * u) ** 1.3 * (.6 + .4 * np.sin(2 * np.pi * 5 * u * d)) * k_
def eau(d, f=(70, 520)): k = int(d * sr); u = np.linspace(0, 1, k); return filtre(g.normal(size=k), *f) * np.sin(np.pi * u ** .6) ** 1.6
def bulle(f=600): d = .07 + .05 * g.random(); k = int(d * sr); u = np.linspace(0, 1, k); return np.sin(2 * np.pi * np.cumsum(f * (1 + .7 * u)) / sr) * np.sin(np.pi * u) ** .7 * np.exp(-2.5 * u)
rms = lambda x: np.sqrt((x ** 2).mean()) + 1e-9
MIL = dict(n=(('foret_jour', .014), ('vent', .008)), nuit=(('grillons', .016), ('vent', .010)), k=(('savane', .018),), v=(('grillons', .018),), j=(('foret_jour', .018),), c=(('roseaux', .018),), m=(('abysses', .020), ('bulles', .006)), recif=(('abysses', .018), ('ocean', .010)), mang=(('mangrove', .018),), four=(('foret_jour', .018),))
SP = dict(n_mortn='nuit', n_dessusn='nuit', n_grosn='nuit', n_degoutn='nuit', frappe='recif', berge='mang', porte='four'); X_ = {}
def ambiance(p): return SP.get(p, p[0])
i = 0
while i < len(S):   # plans voisins du même milieu : une seule ambiance continue, fondue avec la suivante
    j = i
    while j + 1 < len(S) and ambiance(S[j + 1][2]) == ambiance(S[i][2]): j += 1
    for f, v in MIL[ambiance(S[i][2])]: X_.setdefault(f, charge(SO + f + '.wav')); boucle(X_[f], max(0, S[i][0] - .15), min(FIN, S[j][1] + .15), v / rms(X_[f]), .3)
    i = j + 1
for a, b, p, d, m, v, *_ in S:
    if p in ('m_rasc', 'm_fuite'): met(eau(1.1, (60, 480)), a, .40)
    if 0: met(sable(.6), a + .55, .09)
    if 0: [met(sable(.5), a + .35 + .28 * i, .08) for i in range(8)]; met(sable(.9), a + 2.2, .12)
    if p == 'frappe': met(charge(SO + 'poing.wav'), a + .93, .35)
    if p == 'j_frappe': met(charge(SO + 'whoosh.wav'), a + 1.50, .16)
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, v, mus)
import action; ACT = action.melange('o' if 'ouverture' in sys.argv[1] else 'f', mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(rms(z)); print('voix %.1f | ambiance %.1f | musique %.1f dB' % tuple(r(z[int(5 * sr):int(40 * sr)]) for z in (voix, fond, mus)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[2]], check=True)
