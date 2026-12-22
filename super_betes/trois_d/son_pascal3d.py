# Bande-son de la séquence de Pascal : voix de l'épisode, forêt, mastication, pas, ventre, musique
import subprocess, sys, os, numpy as np, wave
from plan_montage import *
B = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; SO = B + 'anim/sons/'; VX = B + 'ep09_les_gloutons/voix/'; F = 'aresample=48000,aformat=channel_layouts=stereo'; sr = 48000
def charge(f, extra='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'{extra},{F}', '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
N = int(FIN * sr); bus = np.zeros((N, 2), np.float32); voix = np.zeros((N, 2), np.float32); g = np.random.default_rng(3)
def met(x, t, v, b=None):
    b = bus if b is None else b; i = int(t * sr); n = min(len(x), N - i)
    if i >= 0 and n > 0: b[i:i + n] += x[:n] * v
def boucle(x, a, b, v, fo=.6): n = int((b - a) * sr); y = np.tile(x, (n // len(x) + 1, 1))[:n].copy(); k = int(fo * sr); r = np.linspace(0, 1, k)[:, None]; y[:k] *= r; y[-k:] *= r[::-1]; met(y, a, v)
for k, t in V.items(): met(charge(VX + k + '.mp3'), t, 1.5, voix)
boucle(charge(SO + 'foret_jour.wav'), 0, FIN, .50, .4); boucle(charge(SO + 'vent.wav'), 0, FIN, .10); boucle(charge(SO + 'grillons.wav'), 39.4, 41.5, .35, .5)
cr = charge(SO + 'crunch.wav'); mords = [17.6 + 1.42, 23.9 + 1.15] + [58.6 + x for x in (.62, 1.52, 2.42, 3.32)]
for t in mords: met(cr[:int(.6 * sr)], t, .85)
petits = [charge(SO + 'crunch.wav', f'atrim=0:0.28,afade=t=out:st=0.13:d=0.13,asetrate={int(48000 * r)}')[:int(.3 * sr)] for r in (.84, .89, .94, .99)]
vol = dict(jour=.05, tas=.05, mache=.16, steak=.12, wc=.06, crottes=.05, sourire=.17, intro=.14, ventre=.07, zen=.12, croque=.12, profil=.12)
for j, (t0, t1, plan, dec, bo, vit, *_r) in enumerate(S):
    if plan not in vol: continue
    pas = CYC / (2 if j in (1, 9) else 1); p = .5 * pas - (dec / 24) % CYC
    while p < t1 - t0 - .1:
        ok = p > .05 and not (plan == 'intro' and p > .55) and not (plan == 'ventre' and 1.0 < p < 6.4) and not (plan == 'crottes' and p > 1.6) and not (plan == 'wc' and p > 3.0) and not (plan in ('croque', 'profil') and p < 1.9)
        if ok: met(petits[g.integers(4)], t0 + p, vol[plan] * (.8 + .4 * g.random()))
        p += pas
# pas feutrés dans les feuilles mortes
for t0, d in ((11.0, 6.6), (62.9, 5.2)):
    for ph in (.25, .75, 0, .5):
        for n in range(1, 8):
            p = (n - ph) * 1.22
            if .05 < p < d - .1: k = int(.22 * sr); b = g.normal(size=k); b = np.convolve(b, np.ones(5) / 5, 'same') - np.convolve(b, np.ones(60) / 60, 'same'); b *= np.exp(-np.arange(k) / sr * 22) * (1 + 1.6 * (g.random(k) > .992)); met(np.repeat(b[:, None], 2, 1).astype(np.float32), t0 + p, .17 * (.75 + .4 * g.random()))
garg = charge(SO + 'bulles.wav', 'asetrate=17000,aresample=48000,lowpass=f=420,volume=2.2')[:int(.95 * sr)].copy(); garg *= np.sin(np.linspace(0, np.pi, len(garg)))[:, None] ** .6
for t, v in ((1.0, .9), (2.9, .55), (4.55, .8)): met(garg, 41.3 + t, v)
pl = charge(SO + 'pop.wav', 'asetrate=30000,aresample=48000,lowpass=f=1800')
for t in (.9, 1.75, 2.35, 3.0, 3.35, 3.95): met(pl, 62.9 + t + .38, .45)
met(charge(SO + 'whoosh.wav'), 71.0, .22)
mu = charge(B + 'musique_libre/Local Forecast - Elevator.mp3'); a = 7.3; y = mu[:int((FIN - a) * sr)].copy(); k = int(.5 * sr); y[:k] *= np.linspace(0, 1, k)[:, None]
env = np.abs(voix).max(1); env = np.convolve(env[::480] > .02, np.ones(40) / 40, 'same'); env = np.interp(np.arange(N), np.arange(len(env)) * 480, env); met(y * (1 - .42 * env[int(a * sr):int(a * sr) + len(y)])[:, None], a, float(os.environ.get('MUS', .13)))
x = bus + voix; pk = np.abs(x).max(); x = x / max(1, pk) ; w = wave.open('mix.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32000).astype(np.int16).tobytes()); w.close()
r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9); print('voix %.1f dB, reste %.1f dB' % (r(voix[int(24 * sr):int(41 * sr)]), r(bus[int(24 * sr):int(41 * sr)])))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'mix.wav', '-af', f'loudnorm=I=-15:TP=-1.5,afade=t=in:d=0.4,afade=t=out:st={FIN - .7}:d=0.7', '-ar', '48000', sys.argv[1]], check=True)
