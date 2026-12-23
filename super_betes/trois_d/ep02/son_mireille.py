# Bande-son documentaire de Mireille : voix de l'épisode, fond marin, crépitement des crevettes, sable, bras dans l'eau, poisson. python son_mireille.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_mireille_n import *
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
for f, v in (('abysses', .020), ('ocean', .010), ('bulles', .006)): y = charge(SO + f + '.wav'); boucle(y, 0, FIN, v / rms(y))
for t in np.cumsum(g.exponential(.10, int(FIN / .10))):   # crevettes claqueuses : crépitement discret, typique des fonds tropicaux
    if t < FIN - .1: k = int(.006 * sr); met(filtre(g.normal(size=k), 2500, 9000) * np.exp(-np.arange(k) / sr * 900), t, .016 * g.random() ** 2.5, pan=.7 * (g.random() * 2 - 1))
def sable(d, k_=1.): k = int(d * sr); u = np.linspace(0, 1, k); return filtre(g.normal(size=k) * (1 + 4 * (g.random(k) > .992)), 500, 4200) * np.sin(np.pi * u) ** 1.3 * (.6 + .4 * np.sin(2 * np.pi * 5 * u * d)) * k_
def eau(d, f=(70, 520)): k = int(d * sr); u = np.linspace(0, 1, k); return filtre(g.normal(size=k), *f) * np.sin(np.pi * u ** .6) ** 1.6
def bulle(f=600): d = .07 + .05 * g.random(); k = int(d * sr); u = np.linspace(0, 1, k); return np.sin(2 * np.pi * np.cumsum(f * (1 + .7 * u)) / sr) * np.sin(np.pi * u) ** .7 * np.exp(-2.5 * u)
def quand(d, m, v, a, b, t):
    R = []; prev = None
    for i in range(round((b - a) * 24)):
        if isinstance(m, tuple): L = m[1] - m[0]; j = int(d - m[0] + i * v) % (2 * L); f = m[0] + (j if j <= L else 2 * L - j); sens = 1 if j <= L else -1
        else: f = d + i * v; sens = 1
        if prev is not None and sens > 0 and prev < t * 24 <= f: R.append(a + i / 24)
        prev = f
    return R
for a, b, p, d, m, v, *_ in S:
    Q = lambda t: quand(d, m, v, a, b, t); L_ = b - a
    if p in ('m_marche', 'm_large', 'm_dos', 'm_approche', 'm_face'): [met(sable(.30 + .15 * g.random()), a + q + .06 * g.normal(), .055) for q in np.arange(.25, L_ - .3, .38)]
    if p == 'm_vide': [met(sable(.5), t, .07) for t in Q(1.45)]; [met(sable(.35), t, .08) for t in Q(3.0)]
    if p == 'm_yeux': [met(sable(.6), t, .09) for t in Q(.55)]; [met(sable(.3), t, .05) for t in Q(2.8)]
    if p == 'm_sort': [met(sable(.45), t, .06) for i in range(8) for t in Q(.1 + .28 * i)]
    if p == 'm_enfouit': [met(sable(.5), t, .08) for i in range(8) for t in Q(.35 + .28 * i)]; [met(sable(.9), t, .12) for t in Q(2.2)]; [met(bulle(420 + 260 * i), t, .05) for i in range(4) for t in Q(3.1 + .13 * i)]
    if p in ('m_rasc', 'm_fuite'): [met(eau(1.1, (60, 480)), t, .55) for t in Q(.40)]
    if p == 'm_fuite': [met(eau(.35, (140, 1100)), t, .60, pan=.4) for t in Q(1.30)]; [met(eau(.18, (180, 1300)), t, .35, pan=.6) for q in (1.52, 1.68, 1.84) for t in Q(q)]
    if p == 'm_fuites': [met(eau(.35, (140, 1100)), t, .60, pan=.3) for t in Q(1.55)]; [met(eau(.18, (180, 1300)), t, .35, pan=.6) for q in (1.77, 1.93, 2.09) for t in Q(q)]
    if p in ('m_sole', 'm_solep'): [met(eau(.75, (60, 420)), a + q, .30) for q in np.arange(0, L_ - .3, .84)]; [met(sable(.8), a + q, .045) for q in np.arange(.1, L_ - .4, .9)]
    if p in ('m_serp', 'm_serpg', 'm_fuites'): [met(sable(.7), a + q, .050) for q in np.arange(.1, L_ - .4, .62)]
    if p == 'm_rascg': [met(eau(1.3, (55, 380)), a + q, .22) for q in np.arange(0, L_ - .5, 1.4)]
    if p in ('m_poisson', 'm_caillou'): [met(eau(.22, (120, 800)), a + q, .10) for q in np.arange(.1, L_ - .2, .52)]
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, v, mus)
x = voix + fond * (1 - .30 * env) + mus * (1 - .45 * env); f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(rms(z)); print('voix %.1f | ambiance %.1f | musique %.1f dB' % tuple(r(z[int(39 * sr):int(60 * sr)]) for z in (voix, fond, mus)), '| rascasse %.1f' % r(fond[int(69 * sr):int(72 * sr)]))
w = wave.open('mix_p.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'mix_p.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True)
