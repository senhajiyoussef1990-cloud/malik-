# Bande-son documentaire de Gérard : voix de l'épisode, ambiance de chaque milieu, eau, souffle ; rien dans l'espace. Aucun bruit de pas. python son_gerard.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_gerard_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(7)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = max(0, int(t * sr)); n = min(len(x), N - i)
    if n > 0: b[i:i + n] += (x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)])).astype(np.float32)
def nappe(x, db):   # boucle sans raccord audible, ramenée au niveau voulu
    k = int(.6 * sr); r = np.linspace(0, 1, k)[:, None] ** .5; y = x[:-k].copy() if len(x) > 3 * k else x.copy()
    if len(x) > 3 * k: y[:k] = x[:k] * r + x[-k:] * r[::-1]
    return y * 10 ** (db / 20) / np.sqrt((y ** 2).mean())
def air(a, b, db, grave=1.): n = int(12 * sr); x = filtre(g.normal(size=(n, 2)), a, b); u = np.arange(n) / sr; return nappe((x * (1 + .35 * np.sin(2 * np.pi * u / 4) + .2 * np.sin(2 * np.pi * u / 2.4 + 1))[:, None]).astype(np.float32), db)
AMB = dict(vert=[nappe(charge(SO + 'foret_jour.wav', 'lowpass=f=6500'), -41), air(180, 900, -50)], jard=[nappe(charge(SO + 'foret_jour.wav'), -37), air(200, 1400, -46)], mer=[nappe(charge(SO + 'ocean.wav'), -35)], mont=[nappe(charge(SO + 'vent.wav', 'lowpass=f=1800'), -36)],
 gel=[nappe(charge(SO + 'hiver.wav', 'lowpass=f=3000'), -37)], sec=[air(150, 1100, -43), nappe(charge(SO + 'prairie.wav', 'highpass=f=1500'), -50)], nuit=[air(120, 700, -46), nappe(charge(SO + 'grillons.wav', 'highpass=f=2200'), -45)], chaud=[air(45, 240, -34), air(300, 1800, -44)], uv=[air(60, 300, -42)], esp=[])
MILIEU = dict(g_jardin='jard', g_ouv1='vert', g_mer='mer', g_mont='mont', g_glace='gel', g_gel='gel', g_gelg='gel', g_antar='gel', g_vert='vert', g_grain='sec', g_tun='sec', g_tunh='sec', g_tunf='sec', g_tete='sec', g_rentre='sec', g_tonnelet='sec', g_jour='sec', g_soir='sec', g_chaud='chaud', g_uv='uv', g_esp='esp', g_espg='esp', g_esps='esp', g_eau='sec', g_regonfle='vert')
SEG = []   # suites de plans dans le même milieu : une seule nappe, fondue aux deux bouts
for a, b, p, *_ in S:
    m = MILIEU.get(p[0] if isinstance(p, tuple) else p, 'vert')
    for a_, b_, m_ in ([(a, a + 3.4, 'sec'), (a + 3.4, b, 'nuit')] if isinstance(p, tuple) and 'g_nuit' in p else [(a, b, m)]):
        if SEG and SEG[-1][2] == m_: SEG[-1][1] = b_
        else: SEG.append([a_, b_, m_])
for a, b, m in SEG:
    for x in AMB[m]:
        a_, b_ = max(0, a - .15), min(FIN, b + .15); n = int((b_ - a_) * sr); d = int(a * sr) % len(x); y = np.roll(x, -d, 0); y = np.tile(y, (n // len(y) + 1, 1))[:n].copy(); k = min(int(.3 * sr), n // 3); r = np.linspace(0, 1, k)[:, None] ** .5; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a_, 1.)
def bulle(f, d=.07): k = int(d * sr); u = np.arange(k) / sr; return np.sin(2 * np.pi * np.cumsum(f * (1 + 2.2 * u / d * .35)) / sr) * np.exp(-u * 42) * np.minimum(1, u / .003)   # petite bulle d'eau qui éclate
def craque(): k = int(.05 * sr); return filtre(g.normal(size=k), 1800, 7000) * np.exp(-np.arange(k) / sr * 110)
goutte = charge(SO + 'plouf.wav', 'lowpass=f=3800'); glace = charge(SO + 'glace.wav', 'lowpass=f=5000')
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
for a, b, p, *_ in S:
    p = p[0] if isinstance(p, tuple) else p; L_ = b - a
    if p in ('g_large', 'g_dos', 'g_dessus', 'g_loin'): [met(bulle(g.uniform(620, 1150)), a + q, .020, pan=g.uniform(-.5, .5)) for q in np.sort(g.uniform(.3, L_ - .2, 2))]   # gouttelettes au loin
    if p == 'g_tonnelet': [met(craque(), a + q, .030 * g.uniform(.5, 1), pan=g.uniform(-.2, .2)) for q in g.uniform(.4, 3.7, 9)]   # la peau qui se plisse
    if p in ('g_gel', 'g_antar'): met(glace, a + .35, .035, pan=.2)
    if p == 'g_eau': met(goutte, a + .64, .30); [met(bulle(g.uniform(420, 900)), a + q, .055, pan=g.uniform(-.3, .3)) for q in g.uniform(.95, L_, 7)]
    if p == 'g_regonfle': [met(bulle(g.uniform(300, 780), .09), a + q, .040, pan=g.uniform(-.3, .3)) for q in g.uniform(.1, L_ - .2, int(4 * L_))]
    if p == 'g_uv': k = int(L_ * sr); u = np.arange(k) / sr; met(np.sin(2 * np.pi * 96 * u) * (.7 + .3 * np.sin(2 * np.pi * .7 * u)) * np.minimum(1, np.minimum(u, L_ - u) / .4), a, .010)
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, v, mus)
import action; ACT = action.melange(ACTION, mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
for a, b in ((4, 25), (36, 58), (60, 80), (82, 104), (106, 116), (118, 148), (150, 174)): print('%d-%d s : voix %.1f | ambiance %.1f | musique %.1f dB' % ((a, b) + tuple(r(z[a * sr:b * sr]) for z in (voix, fond, ACT))))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True); os.remove(f'mix_{os.getpid()}.wav')
