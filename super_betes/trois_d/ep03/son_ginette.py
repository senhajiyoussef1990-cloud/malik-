# Bande-son documentaire de Ginette : voix, pelage, ronronnement lointain, détentes et souffles d'air. Aucun bruit de pas ni de grattement. python son_ginette.py sortie.wav
import subprocess, sys, os, numpy as np, wave
from scipy.signal import butter, sosfilt
from plan_ginette_n import *
B_ = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B_ + 'anim/sons/'; VX = f'{B_}{DOSSIER}/voix/'; sr = 48000; N = int(FIN * sr); g = np.random.default_rng(5)
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},aresample=48000,aformat=channel_layouts=stereo', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fond, voix, mus = (np.zeros((N, 2), np.float32) for _ in range(3))
def filtre(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=sr, output='sos'), x, axis=0)
def met(x, t, v, b=None, pan=0.):
    b = fond if b is None else b; x = np.repeat(np.asarray(x)[:, None], 2, 1) if np.ndim(x) == 1 else x; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += x[:n] * v * np.array([min(1, 1 - pan), min(1, 1 + pan)], np.float32)
def boucle(x, a, b, v, fo=.5):   # raccord fondu entre deux tours
    n = int((b - a) * sr); c = int(.5 * sr); r = np.linspace(0, 1, c)[:, None]; m = x.copy(); m[:c] = m[:c] * r + x[-c:] * (1 - r); m = m[:-c]; y = np.tile(m, (n // len(m) + 1, 1))[:n].copy(); k = min(int(fo * sr), n // 2); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, v)
rms = lambda x: np.sqrt((x ** 2).mean()) + 1e-9; niv = lambda x, db: x * 10 ** (db / 20) / rms(x)
for k, t in V: met(charge(VX + k + '.mp3'), t, 1.5, voix)
sourd = niv(charge(SO + 'terrier.wav', 'lowpass=f=900'), -47); ronron = niv(charge(SO + 'ronronne.wav', 'lowpass=f=700'), -40); vent = niv(charge(SO + 'vent.wav'), -44); piece = niv(charge(SO + 'foret_jour.wav', 'lowpass=f=2600'), -50); salon = niv(charge(SO + 'foret_jour.wav', 'highpass=f=1200'), -46)
def bruissement(L, v, f=(500, 4200)): k = int(L * sr); u = np.linspace(0, 1, k); return niv(np.stack([filtre(g.normal(size=k), *f) for _ in range(2)], 1).astype(np.float32), v) * (np.sin(np.pi * u) ** 1.3)[:, None]
def detente(): k = int(.05 * sr); u = np.arange(k) / sr; return (filtre(g.normal(size=k), 1200, 9000) * np.exp(-u * 150) + .6 * np.sin(2 * np.pi * 900 * u * (1 - 4 * u)) * np.exp(-u * 110)).astype(np.float32)   # claquement sec et minuscule
def quand(d, m, v, a, b, t):   # instants du film où l'image du plan passe par t
    if isinstance(m, tuple): return []
    q = a + (t * 24 - d) / 24 / v; return [q] if a <= q < b else []
DECOR = lambda p: 'large' if p == 'g_large' else 'air' if p == 'g_vol' else 'chien' if p == 'g_chien' else 'salon' if p in ('g_canape', 'g_toi') else 'chat'
i = 0
while i < len(S):   # une ambiance par décor, fondue d'un plan à l'autre
    j = i
    while j + 1 < len(S) and DECOR(S[j + 1][2]) == DECOR(S[i][2]): j += 1
    a, b, k = max(0, S[i][0] - .15), min(FIN, S[j][1] + .15), DECOR(S[i][2]); [boucle(x, a, b, v, .3) for x, v in dict(chat=((sourd, 1), (ronron, 1)), large=((salon, 1), (ronron, .5)), air=((vent, 1.4), (salon, .6)), chien=((sourd, 1), (piece, 1.6)), salon=((salon, 1), (piece, 1)))[k]]; i = j + 1
for a, b, p, d, m, v, *_ in S:
    Q = lambda t: quand(d, m, v, a, b, t); L_ = b - a
    if p in ('g_saut', 'g_detente'): [(met(detente(), t, .20), met(bruissement(.45, -33, (900, 6000)), t + .01, 1.)) for t in Q(1.70 if p == 'g_saut' else 1.15)]
    if p == 'g_large': [(met(detente(), t, .06), met(bruissement(.5, -42, (1200, 6000)), t, 1.)) for h in (.10, 1.15, 2.05, 3.05) for t in Q(h)]
    if p == 'g_vol': met(bruissement(L_, -38, (300, 1800)), a, 1.)
    if p in ('g_chien', 'g_canape'): [met(bruissement(.40, -36, (250, 2400)), t - .06, 1.) for t in Q(.55 if p == 'g_chien' else .50)]
    if p == 'g_secoue': [met(bruissement(.42, -35, (250, 1900)), a + q, 1., pan=.3 * (-1) ** n) for n, q in enumerate(np.arange(.05, L_ - .35, .345))]   # le pelage balayé : un souffle, pas un grattement
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(50) / 50, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env)[:, None]
for nom, a, b, v in MUSIQUES: y = charge(f'{B_}musique_libre/{nom}.mp3')[:int((b - a) * sr)].copy(); y = niv(y, -34.); k = int(1.2 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]; met(y, a, 1, mus); print('musique', nom, a, a + len(y) / sr)
import action; ACT = action.melange(ACTION, mus, env, charge)
x = voix + fond * (1 - .30 * env) + ACT; f_ = np.ones(N); k = int(1.2 * sr); f_[-k:] = np.linspace(1, 0, k); x = x * f_[:, None]; r = lambda z: 20 * np.log10(rms(z)); print('voix %.1f | ambiance %.1f | musique %.1f | musiques mêlées %.1f dB' % tuple(r(z[int(31 * sr):int(48 * sr)]) for z in (voix, fond, mus, ACT))); print('action : voix %.1f | musiques %.1f' % tuple(r(z[int(82 * sr):int(100 * sr)]) for z in (voix, ACT)))
w = wave.open(f'mix_{os.getpid()}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x / max(1, np.abs(x).max()) * 32000).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'mix_{os.getpid()}.wav', '-af', 'loudnorm=I=-15:TP=-1.5', '-ar', '48000', sys.argv[1]], check=True); os.remove(f'mix_{os.getpid()}.wav')
