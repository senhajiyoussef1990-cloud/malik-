# Bande-son documentaire de Bruno : voix de l'épisode, mangrove, mer, clapotis, souffle, mâchoires, éclaboussures (aucun bruit de pas). python son_bruno.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_bruno_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(5)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += (x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)])).astype(np.float32)
def norme(x, db): return x * 10 ** (db / 20) / (np.sqrt((x ** 2).mean()) + 1e-9)
def boucle(x, a, b, fo=.5): n = int((b - a) * sr); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, 1)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
MANG, MER, SOUS, CLAP = norme(charge(SO + 'mangrove.wav'), -38), norme(charge(SO + 'ocean.wav'), -33), norme(charge(SO + 'ocean.wav', 'lowpass=f=320'), -33), norme(charge(SO + 'lac.wav'), -37)
LIEU = lambda p: 'mer' if p in ('b_mer', 'b_plage') else 'sous' if p == 'b_sous' else 'eau' if p in ('b_dessus', 'b_tronc', 'b_oeil', 'b_claque', 'b_face', 'b_nage', 'b_plonge') else 'berge'
Z = []   # l'ambiance suit le lieu, en fondus doux
for a, b, p, *_ in S:
    l = LIEU(p)
    if Z and Z[-1][2] == l: Z[-1][1] = b
    else: Z.append([a, b, l])
for a, b, l in Z:
    a, b = max(0, a - .35), min(FIN, b + .35)
    for x in dict(mer=[MER], sous=[SOUS], eau=[MANG, CLAP], berge=[MANG])[l]: boucle(np.roll(x, -int(a * sr) % len(x), 0), a, b, .6)
def quand(d, m, v, a, b, t):   # instants du film où l'image du plan passe par t (secondes du plan)
    R = []; prev = None
    for i in range(round((b - a) * 24)):
        if isinstance(m, tuple): L = m[1] - m[0]; j = int(d - m[0] + i * v) % (2 * L); f = m[0] + (j if j <= L else 2 * L - j); sens = 1 if j <= L else -1
        else: f = d + i * v; sens = 1
        if prev is not None and sens > 0 and prev < t * 24 <= f: R.append(a + i / 24)
        prev = f
    return R
def reverb(x, n=5): y = np.concatenate([x, np.zeros(int(.7 * sr))]); z = y.copy(); [z.__iadd__(np.concatenate([np.zeros(int(r * sr)), y])[:len(y)] * a_) for r, a_ in ((.043, .20), (.091, .14), (.153, .10), (.24, .07), (.37, .05), (.52, .03))]; return z
def clac():   # deux mâchoires qui se ferment : choc sourd, claquement d'os, air chassé
    k = int(.6 * sr); u = np.arange(k) / sr; f = 95 * np.exp(-u * 9) + 42; x = 1.0 * np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-u * 13); n = g.normal(size=k); x += 1.5 * filtre(n, 700, 3200) * np.exp(-u * 95) + .9 * filtre(g.normal(size=k), 180, 800) * np.exp(-u * 42)
    for d in (.006, .013, .021): j = int(d * sr); x[j:] += .5 * filtre(g.normal(size=k - j), 1100, 4800) * np.exp(-u[:k - j] * 170)
    return reverb(x)
def gerbe(d, force=1.):   # gerbe d'eau : souffle large puis pluie de gouttes
    k = int(d * sr); u = np.arange(k) / sr; x = filtre(g.normal(size=k), 160, 5200) * np.minimum(1, u / .035) * np.exp(-u * 4.2) + .7 * filtre(g.normal(size=k), 60, 320) * np.minimum(1, u / .02) * np.exp(-u * 8)
    for _ in range(int(120 * d)): t = .12 + (d - .25) * g.random() ** 1.4; j = int(t * sr); m = int(.035 * sr); w = np.arange(m) / sr; f = 900 + 2200 * g.random(); x[j:j + m] += (.16 * g.random() * np.exp(-t * 1.6) * np.sin(2 * np.pi * (f + 5000 * w) * w) * np.exp(-w * 130))[:len(x[j:j + m])]
    return x * force
def souffle(d, f=(180, 1500)): k = int(d * sr); return filtre(g.normal(size=k), *f) * np.sin(np.linspace(0, np.pi, k)) ** 1.6 * (1 + .25 * np.sin(2 * np.pi * 23 * np.arange(k) / sr))
def grave(d, f0=38):   # grondement très grave du mâle
    k = int(d * sr); u = np.arange(k) / sr; p = np.cumsum(f0 * (1 + .05 * np.sin(2 * np.pi * 1.7 * u))) / sr; x = np.maximum(0, np.sin(2 * np.pi * p)) ** 6 - .15; return filtre(x, 45, 420) * np.sin(np.pi * u / d) ** .8 * (1 + .15 * g.normal(size=k))
def remous(d): k = int(d * sr); u = np.arange(k) / sr; return filtre(g.normal(size=k), 220, 1700) * (.35 + .65 * np.sin(2 * np.pi * .55 * u) ** 2) * np.minimum(1, np.minimum(u, d - u) / .5)
for a, b, p, d, m, v, *_ in S:
    Q = lambda t: quand(d, m, v, a, b, t); L_ = b - a
    if p == 'b_claque':
        [met(norme(gerbe(1.0, .6), -27), t, 1, pan=.1) for t in Q(.62)]; [met(clac(), t, .30) for t in Q(1.04)]; [met(norme(gerbe(1.9), -23), t, 1) for t in Q(1.50)]
    if p == 'b_machoire': [met(clac(), t, .30, pan=.1) for t in Q(3.10)]; [met(norme(souffle(1.6), -41), t, 1) for t in Q(.8)]
    if p in ('b_nage', 'b_dessus', 'b_mer'): met(norme(remous(L_), -39), a, 1, pan=.15)
    if p == 'b_face': met(norme(remous(L_), -43), a, 1)
    if p in ('b_gueule', 'b_ferme'): met(norme(souffle(1.5), -42), a + .4, 1, pan=.15)
    if p == 'b_large': met(norme(grave(min(1.9, L_ - .2)), -36), a + .1, 1, pan=.1)
    if p == 'b_sous': x = charge(SO + 'bulles.wav', 'lowpass=f=1600'); n = min(len(x), int(L_ * sr)); y = x[:n].copy(); k = int(.3 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(norme(y, -42), a, 1)
    if p == 'b_plonge':
        met(norme(gerbe(1.6, .5), -39), a + .9, 1); x = charge(SO + 'bulles.wav'); n = min(len(x), int(1.9 * sr)); y = x[:n].copy(); k = int(.4 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(norme(y, -36), a + 1.8, 1, pan=.15)
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(norme(y, 20 * np.log10(v) - 7), a, 1, mus)
import action; ACT = action.melange(ACTION, mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9); print('voix %.1f | ambiance %.1f | musique %.1f dB' % tuple(r(z[int(12 * sr):int(100 * sr)]) for z in (voix, fond, ACT)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True); os.remove(f'mix_{os.getpid()}.wav')
