"""Partitions originales des moments forts : strategie (gothique), larmes (flûte japonaise), action (tambours et cuivres).
Mélodies et accords écrits note à note, joués par une banque d'instruments échantillonnés (fluidsynth), mixés piste par piste.
usage : partitions.py [nom ...] -> partitions/<nom>.flac"""
import re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import mido, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; ICI = Path(__file__).resolve().parent
SF = ['/usr/share/sounds/sf3/MuseScore_General_Full.sf3', '/usr/share/sounds/sf2/FluidR3_GM.sf2']
PC = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11); rng = np.random.default_rng(7)
def note(s): m = re.fullmatch(r'([A-G])([#b]?)(-?\d)', s); return PC[m[1]] + {'#': 1, 'b': -1, '': 0}[m[2]] + 12 * (int(m[3]) + 1)
def chant(txt, t=0, v=90, tr=0):
    """'D4:1.5 r:.5' -> [(temps, durée, note, force)]"""
    L = []
    for w in txt.split():
        n, d = w.split(':'); d = float(d)
        if n != 'r': L.append((t, d, note(n) + tr, v))
        t += d
    return L
TYPES = {'': (0, 4, 7), 'm': (0, 3, 7), '7': (0, 4, 7, 10), 'maj7': (0, 4, 7, 11), 'm9': (0, 3, 7, 14), 'sus': (0, 5, 7), '5': (0, 7)}
def acc(s, tr=0): m = re.fullmatch(r'([A-G][#b]?)(\w*)', s); r = (note(m[1] + '4') + tr) % 12; return r, TYPES[m[2]]
def pres(r, lo): return lo + (r - lo) % 12           # la fondamentale la plus proche au-dessus de lo
def tenu(acs, t, lo, v=70, bat=4, tr=0):               # accords tenus, voix resserrées à partir de lo
    L = []
    for i, a in enumerate(acs):
        r, q = acc(a, tr)
        for n in sorted({pres((r + x) % 12, lo) for x in q}): L.append((t + i * bat, bat * .98, n, v))
    return L
def motif(acs, t, lo, deg, pas, v=70, bat=4, tr=0, tenue=.9, acc_=8):   # arpège : degrés de l'accord répétés
    L = []; k = 0
    for i, a in enumerate(acs):
        r, q = acc(a, tr); b = pres(r, lo)
        for j in range(int(round(bat / pas))):
            d = deg[j % len(deg)]
            if d is None: continue
            n = b + q[d % len(q)] + 12 * (d // len(q)) if d >= 0 else b + q[d % len(q)] - 12
            L.append((t + i * bat + j * pas, pas * tenue, n, v + (acc_ if j * pas % 1 == 0 else 0)))
    return L
def basse(acs, t, lo, rythme, v=90, tr=0, bat=4):     # rythme : [(temps, durée, demi-tons au-dessus de la fondamentale)]
    return [(t + i * bat + a, d, pres(acc(x, tr)[0], lo) + s, v) for i, x in enumerate(acs) for a, d, s in rythme]
def frappe(txt, n, t, mes=1, v=95, pas=.25):           # 'x..x' : x fort, o doux
    return [(t + m * len(txt) * pas + i * pas, .2, n, v if c == 'x' else int(v * .62)) for m in range(mes) for i, c in enumerate(txt) if c in 'xo']
def oct_(L, k=12, dv=0): return L + [(a, b, n + k, v + dv) for a, b, n, v in L]
def allure(bpm, rub, b):   # tempo au temps b ; rub = (force, longueur de phrase en temps)
    if not rub: return bpm
    f, L = rub; x = (b % L) / L; return bpm * (1 + f * .5 * np.sin(np.pi * x) - f * 1.6 * max(0, x - .8) / .2)
def duree(bpm, rub, b): return sum(60 / allure(bpm, rub, k) for k in range(int(b))) + (b - int(b)) * 60 / allure(bpm, rub, int(b))
def midi(notes, bpm, prog, tambour, chemin, jeu, rub=None):
    F = mido.MidiFile(ticks_per_beat=480); T = mido.MidiTrack(); F.tracks.append(T); c = 9 if tambour else 0; ev = [(480 * k, -1, mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(allure(bpm, rub, k)))) for k in range(int(max(n[0] + n[1] for n in notes)) + 2 if rub else 1)] + [(0, 0, mido.Message('program_change', channel=c, program=prog))]
    for t, d, n, v in notes:
        h = rng.normal(0, .008) if jeu != 'fixe' else 0; a = max(0, int((t + h) * 480)); b = a + max(20, int(d * 480)); v = int(np.clip(v + rng.normal(0, 4), 12, 127))
        ev += [(a, 2, mido.Message('note_on', channel=c, note=int(n), velocity=v)), (b, 1, mido.Message('note_off', channel=c, note=int(n)))]
        if jeu == 'souffle':   # flûte : la note est attrapée par en dessous puis vibre
            for k in range(7): ev.append((max(0, a - 1) + k * 14, 1, mido.Message('pitchwheel', channel=c, pitch=int(-3600 * (1 - k / 6) ** 1.5))))
            for k in range(8): ev.append((a + int(d * 480 * (.3 + .08 * k)), 1, mido.Message('control_change', channel=c, control=1, value=int(min(90, 13 * k)) if d >= 1 else 0)))
            ev.append((b, 0, mido.Message('control_change', channel=c, control=1, value=0)))
        if jeu == 'archet' and d >= 1:   # cordes, chœur, cuivres : la note gonfle
            for k in range(8): ev.append((a + int(d * 480 * k / 8), 1, mido.Message('control_change', channel=c, control=11, value=int(88 + 39 * np.sin(np.pi * (k + 1) / 9)))))
    p = 0
    for t, _, m in sorted(ev, key=lambda e: (e[0], e[1])): T.append(m.copy(time=t - p)); p = t
    F.save(chemin)
def filt(x, lo=None, hi=None, o=2):
    b = ([lo, hi], 'band') if lo and hi else (lo, 'high') if lo else (hi, 'low'); return sosfilt(butter(o, b[0], b[1], fs=SR, output='sos'), x, axis=0)
def salle(d, lo=180, hi=6500): n = int(d * SR); r = filt(rng.standard_normal((n, 2)) * np.exp(-np.arange(n) / SR * 6.9 / d)[:, None], lo, hi); r = np.pad(r, ((int(.018 * SR), 0), (0, 0))); return r / np.sqrt((r ** 2).sum(0))
def actif(x):   # niveau quand la piste joue
    w = SR // 10; e = np.sqrt(np.mean(x[:len(x) // w * w].reshape(-1, w, 2) ** 2, (1, 2)) + 1e-14); return np.sqrt(np.mean(np.sort(e)[-max(1, int((e > e.max() * .12).sum())):] ** 2))
def ampli(x): m = filt(x, 110, None); m = np.tanh(m / actif(m) * 2.6); m = filt(filt(m, 90, 4600, 2), None, 5200); return m
class Morceau:
    def __init__(s, bpm, mesures, salle_=2.4, rub=None): s.bpm, s.d, s.p, s.r, s.rub = bpm, duree(bpm, rub, mesures * 4), [], salle_, rub
    def piste(s, notes, prog, db, pan=0, rev=.25, tambour=False, jeu='', banque=0, amp=False, echo=0, lo=None, hi=None): s.p.append((notes, prog, db, pan, rev, tambour, jeu, banque, amp, echo, lo, hi))
    def rend(s, sortie):
        N = int((s.d + 5) * SR); sec, env = np.zeros((N, 2)), np.zeros((N, 2))
        with tempfile.TemporaryDirectory() as D:
            def joue(i):   # seuls les instruments utiles sont chargés, quatre pistes à la fois
                q = s.p[i]; subprocess.run(['fluidsynth', '-ni', '-q', '-R', '0', '-C', '0', '-g', '0.6', '-o', 'synth.dynamic-sample-loading=1', '-r', str(SR), '-F', f'{D}/{i}.wav', SF[q[7]], f'{D}/{i}.mid'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
            for i, q in enumerate(s.p): midi(q[0], s.bpm, q[1], q[5], f'{D}/{i}.mid', q[6], s.rub)
            with ThreadPoolExecutor(4) as X: list(X.map(joue, range(len(s.p))))
            for i, (notes, prog, db, pan, rev, tb, jeu, bq, amp, echo, lo, hi) in enumerate(s.p):
                x, _ = sf.read(f'{D}/{i}.wav', always_2d=True); x = x[:N]; x = np.pad(x, ((0, N - len(x)), (0, 0)))
                if amp: x = ampli(x)
                if lo or hi: x = filt(x, lo, hi)
                if echo:
                    k = int(echo * 60 / s.bpm * SR); y = x.copy()
                    for e in (1, 2, 3): y[k * e:] += x[:-k * e][:, ::(-1) ** e] * .42 ** e
                    x = y
                x = x / actif(x) * 10 ** (db / 20) * .1; x = x * [np.sqrt(2) * np.cos((pan + 1) * np.pi / 4), np.sqrt(2) * np.sin((pan + 1) * np.pi / 4)]; sec += x; env += x * rev
        R = salle(s.r); h = np.stack([fftconvolve(env[:, c], R[:, c])[:N] for c in (0, 1)], 1); m = filt(sec + h * 1.6, 28)
        w = int(.03 * SR); e = np.sqrt(np.convolve((m ** 2).mean(1), np.ones(w) / w, 'same') + 1e-9); seuil = np.quantile(e, .8); m = m * np.minimum(1, (seuil / e) ** .35)[:, None]   # liant
        m = m / np.quantile(np.abs(m), .9995) * .85; m = np.tanh(m * 1.15) / np.tanh(1.15) * .88; f = int(3.5 * SR); m[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5; sf.write(sortie, m, SR, subtype='PCM_24'); return len(m) / SR

def strategie():
    M = Morceau(132, 36, 2.8); A = 'Dm Dm Bb A Dm F Gm A'.split(); B = 'Dm9 Dm9 Bbmaj7 Bbmaj7 Gm Gm A A7'.split(); C = 'Dm Bb Gm A Dm Eb A Dm'.split()
    plain = chant('D3:1 E3:1 F3:1 E3:1 D3:1 C#3:1 D3:2 F3:1 G3:1 A3:1 G3:1 F3:1 E3:1 Eb3:1 D3:1', 0, 84)
    vA = chant('r:.5 D5:.5 E5:.5 F5:.5 E5:1 D5:1 A4:2 r:1 A4:.5 C#5:.5 D5:1.5 C5:.5 Bb4:1 D5:1 C#5:3 r:1 r:.5 D5:.5 E5:.5 F5:.5 A5:1 F5:1 C5:2 F5:1 G5:1 Bb5:1.5 A5:.5 G5:1 F5:1 E5:2 C#5:2', 16, 96)
    vC = 'A4:1.5 D5:.5 D5:1 C#5:.5 D5:.5 F5:1.5 E5:.5 D5:2 Bb4:1 D5:1 G5:1 F5:1 E5:1.5 F5:.5 E5:1 C#5:1 D5:1.5 E5:.5 F5:1 A5:1 G5:1.5 F5:.5 Eb5:2 C#5:1 E5:1 G5:1 E5:1 D5:4'
    c1, c2 = chant(vC, 80, 104), chant(vC, 112, 112)
    contre = chant('F5:2 A5:2 D5:2 F5:2 G5:2 Bb5:2 A5:2 G5:2 F5:2 D5:2 Bb5:2 G5:2 E5:2 C#5:2 D5:4', 112, 84)
    pno = chant('r:1 A4:.5 F4:.5 E4:1 D4:1 r:1 A4:.5 F4:.5 E4:2 r:1 A4:.5 F4:.5 D4:1 C4:1 Bb3:4 r:1 Bb4:.5 G4:.5 F4:1 D4:1 r:1 Bb4:.5 A4:.5 G4:2 r:1 G4:.5 E4:.5 C#4:1 E4:1 A3:4', 48, 82)
    M.piste([(t, 4, 62, 100) for t in (0, 4, 8, 12)] + [(t, 4, 50, 90) for t in (0, 8)] + [(144 - 4, 4, 62, 110)] + [(t, 4, 74, 70) for t in range(48, 80, 8)], 14, -5, 0, .7)
    M.piste(oct_(plain, -12) + tenu(A, 16, 50, 66) + oct_(c1, -12) + oct_(c2, -12) + tenu(C, 112, 57, 80), 52, 1.5, 0, .55, jeu='archet')
    M.piste([(0, 16, 38, 70), (0, 16, 50, 64), (0, 16, 57, 58)] + tenu(C, 80, 50, 84) + tenu(C, 112, 50, 90) + basse(C, 80, 38, [(0, 4, 0)], 90) + basse(C, 112, 38, [(0, 4, 0)], 95), 19, -5, 0, .5)
    cl = [0, 2, 3, 2, 4, 2, 3, 2, 5, 2, 4, 2, 3, 2, 1, 2]
    M.piste(motif(A, 16, 50, cl, .25, 84) + motif(C, 80, 50, cl, .25, 88) + motif(C, 112, 50, cl, .25, 92), 6, -4, -.35, .22)
    M.piste(vA, 40, 0, .2, .4, jeu='archet')
    M.piste(oct_(vA, 0) + oct_(c1) + oct_(c2) + contre, 48, 0, .15, .4, jeu='archet')
    M.piste(motif(A, 16, 50, [0, 0, 2, 0, 1, 0, 2, 1], .5, 88, tenue=.4) + motif(C, 80, 50, [0, 0, 2, 0, 1, 0, 2, 1], .5, 96, tenue=.4) + motif(C, 112, 50, [0, 0, 2, 0, 1, 0, 2, 1], .5, 100, tenue=.4), 48, -2.5, .4, .25)
    M.piste(motif(B, 48, 50, [0, 2, 3, 4, 5, 4, 3, 2], .5, 86, tenue=1.2), 27, -1, -.3, .35, echo=.75)
    M.piste(pno, 0, -.5, .1, .4); M.piste([(t + .02, d, n - 12, v - 12) for t, d, n, v in pno], 0, -5, .1, .4)
    M.piste(motif(B, 48, 62, [None, 0, None, 2], .5, 70, tenue=.4), 45, -6, .5, .4)
    r8 = [(i * .5, .42, 12 if i in (3, 7) else 0) for i in range(8)]
    M.piste(basse(A, 16, 26, r8, 100) + basse(B, 48, 26, [(0, 1.4, 0), (1.5, .4, 0), (2.5, 1.4, 0)], 88) + basse(C, 80, 26, r8, 108) + basse(C, 112, 26, r8, 112), 34, 0, 0, .05)
    pw = [(0, 1.4, 0), (1.5, .45, 0), (2, .9, 0), (3, .45, 0), (3.5, .45, 0)]
    for pan, h in ((-.75, .01), (.75, -.01)): g = basse(C, 80, 38, pw, 100) + basse(C, 112, 38, pw, 104) + basse(A[4:], 32, 38, [(0, 3.8, 0)], 90); M.piste([(t + h, d, n + k, v) for t, d, n, v in g for k in (0, 7, 12)], 27, -3.5, pan, .12, amp=True)
    kit = frappe('x..x..x.', 36, 16, 16, 108, .5) + frappe('..x...x.', 38, 16, 16, 104, .5) + frappe('xoxoxoxo', 42, 16, 16, 74, .25 * 2)
    kit += frappe('x.......', 36, 48, 8, 90, .5) + frappe('xoooxoooxoooxooo', 42, 48, 8, 56) + frappe('....x...', 37, 48, 8, 70, .5) + frappe('xxxxxxxxxxxxxxxx', 38, 76, 1, 92)
    kit += frappe('x.xx..x.', 36, 80, 16, 114, .5) + frappe('..x...x.', 38, 80, 16, 114, .5) + frappe('xoxoxoxo', 46, 80, 16, 70, .5) + [(t, 1, 49, 112) for t in (16, 32, 48, 80, 96, 112, 128, 140)] + [(140, 1, 36, 120)]
    M.piste(kit, 0, 1, 0, .12, True)
    M.piste([(t, 2, n, 110) for t in (0, 16, 48, 80, 96, 112, 128, 140) for n in (38, 45)] + [(76 + i * .25, .25, 45, 60 + 3 * i) for i in range(16)], 47, -2, 0, .45)
    return M

def larmes():
    M = Morceau(70, 20, 3.4); I = 'Fmaj7 G'.split(); A = 'Am F C G F Em F Am'.split(); C = 'F G Em Am F G E7 Am'.split(); O = 'Fmaj7 Am'.split(); tout = I + A + C + O
    fl = chant('E5:1.5 D5:.5 C5:1 A4:1 C5:1 D5:.5 C5:.5 A4:2 G4:1 A4:.5 C5:.5 E5:1.5 D5:.5 D5:3 r:1 A5:1.5 G5:.5 E5:1 C5:1 D5:.5 E5:.5 G5:1 E5:2 A4:1 C5:1 D5:1 E5:.5 D5:.5 A4:3 r:1', 8, 96)
    vi = chant('A5:1.5 B5:.5 C6:2 B5:1 A5:.5 G5:.5 D5:2 G5:1.5 A5:.5 B5:1 G5:1 E5:1 A5:1 C6:2 A5:1 C6:1 E6:1.5 D6:.5 D6:1 B5:1 G5:1 B5:1 B5:1.5 A5:.5 G#5:1 E5:1 A5:4', 40, 100)
    fin = chant('E5:1 D5:.5 C5:.5 A4:2 A4:4', 72, 84)
    vc = chant('A3:2 C4:2 A3:2 F3:2 G3:2 E3:2 B3:2 G3:2 C4:2 A3:2 B3:2 G3:2 A3:2 F3:2 E3:4', 8, 74) + chant('F3:2 A3:2 G3:2 B3:2 E3:2 B3:2 C4:2 A3:2 F3:1 A3:1 C4:2 B3:2 D4:2 E4:2 D4:2 C4:4', 40, 92) + chant('A3:4 E3:4', 72, 70)
    ar = [0, 2, 3, 4, 5, 4, 3, 2]
    M.piste(motif(tout[:-1], 0, 45, ar, .5, 62, tenue=2.2) + [(76, 4, n, 60) for n in (45, 52, 57, 60, 64)] + [(a, b, n, v - 22) for a, b, n, v in vi], 0, 0, -.1, .4)
    M.piste(motif(I + A, 0, 57, [0, None, 2, 3, None, 4, 3, 2], .5, 76, tenue=1.5) + motif(O[:1], 72, 57, [0, None, 2, 3, None, 4, 3, 2], .5, 66, tenue=1.5) + [(6 + k * .125, .5, n, 64 + 3 * k) for k, n in enumerate((69, 72, 74, 76, 79, 81, 84, 88))], 107, -3.5, .4, .45)
    M.piste(fl + fin + [(a, b, n, v - 6) for a, b, n, v in vi if a >= 56], 77, 2, .05, .6, jeu='souffle')
    M.piste([(a, b, n, v - 14) for a, b, n, v in fl + fin], 73, -7, .05, .6, jeu='souffle')
    M.piste(oct_(vi, -12), 48, 2, -.1, .5, jeu='archet'); M.piste(vi, 40, -3, -.2, .5, jeu='archet')
    M.piste(tenu(A[4:], 24, 55, 52) + tenu(C, 40, 55, 72) + tenu(O, 72, 55, 48), 48, -4.5, .3, .5, jeu='archet')
    M.piste(vc, 42, -2, .3, .45, jeu='archet')
    M.piste(basse(C, 40, 33, [(0, 3.9, 0)], 80) + basse(A[4:], 24, 33, [(0, 3.9, 0)], 60), 43, -4, .1, .3, jeu='archet')
    M.piste(tenu(C, 40, 60, 66), 53, -5, 0, .7, jeu='archet')
    M.piste([(t, 3, 81, 50) for t in (0, 8, 24, 72)] + [(40, 3, 84, 62), (56, 3, 88, 66)], 14, -12, .4, .9)
    M.piste([(38 + k * .125, .125, 45, 30 + 4 * k) for k in range(16)] + [(40, 2, 41, 84), (56, 2, 41, 92), (68, 2, 45, 84)], 47, -7, 0, .6)
    return M

# --- trois façons de pleurer : peu de notes, un seul instrument qui chante, de l'espace
def adieu():   # flûte seule et guitare
    M = Morceau(60, 18, 4.0, (.09, 16)); I = 'Dm Dm'.split(); A = 'Dm Dm Bbmaj7 C Dm F Gm Am'.split(); C = 'Bb C Am Dm Gm Am Bb Dm'.split()
    a = chant('A4:2 D5:1 E5:1 F5:3 E5:.5 D5:.5 D5:1.5 C5:.5 A4:2 G4:3 r:1 A4:2 D5:1 F5:1 A5:3 G5:.5 F5:.5 G5:1.5 F5:.5 D5:2 E5:3 r:1', 8, 84)
    b = chant('F5:1 A5:1 D6:2 C6:1.5 Bb5:.5 G5:2 A5:1 C6:1 E6:1.5 D6:.5 D6:3 r:1 Bb5:1.5 A5:.5 G5:1 D5:1 A5:1.5 G5:.5 E5:2 F5:1.5 E5:.5 D5:1 C5:1 D5:4', 40, 98)
    M.piste(motif(I + A, 0, 50, [0, 2, 3, 4, None, 3, 2, None], .5, 62, tenue=2.6) + motif(C[:-1], 40, 50, [0, 2, 3, 4, 5, 4, 3, 2], .5, 70, tenue=2.4) + [(68 + k * .25, 4, n, 58) for k, n in enumerate((38, 45, 50, 53, 57, 62))], 24, -1, -.15, .45)
    M.piste(a + [(x, d, n - 12, v) for x, d, n, v in b if x >= 56] , 77, 2.5, .05, .65, jeu='souffle')
    M.piste(b, 48, 1.5, -.1, .6, jeu='archet'); M.piste([(x, d, n - 12, v) for x, d, n, v in b], 42, -3, .2, .5, jeu='archet')
    M.piste(tenu(A[4:], 24, 53, 40) + tenu(C, 40, 53, 62), 48, -6.5, .25, .6, jeu='archet'); M.piste(basse(C, 40, 36, [(0, 3.9, 0)], 66), 43, -6, 0, .35, jeu='archet')
    return M
def priere():   # valse lente, voix sans paroles, piano, puis tout l'orchestre à cordes
    M = Morceau(84, 24, 3.8, (.08, 12)); I = 'Em Cmaj7 G D'.split(); A = 'Em D Cmaj7 G Am Em B B7'.split(); C = 'C D Bm Em C D G Em Am B7 Em Em'.split()
    a = chant('E5:2 F#5:1 G5:2 F#5:.5 E5:.5 B4:3 D5:2 B4:1 C5:2 E5:1 G5:1.5 F#5:.5 E5:1 F#5:3 D#5:2 r:1', 12, 80); a2 = chant('E5:2 F#5:1 G5:2 A5:1 B5:2 G5:1 A5:1.5 G5:.5 D5:1 E5:1 G5:1 C6:1 B5:2 G5:1 F#5:2 A5:1 B5:2 r:1', 36, 90)
    c = chant('G5:1 C6:1 E6:1 D6:2 A5:1 B5:1 D6:1 F#6:1 E6:3 E6:1.5 D6:.5 C6:1 D6:1.5 C6:.5 A5:1 B5:2 D6:1 B5:3 C6:1.5 B5:.5 A5:1 F#5:1 A5:1 D#5:1 E5:6', 60, 104)
    ar = [0, 2, 3, 4, 3, 2]
    M.piste(motif(I + A + A, 0, 45, ar, .5, 58, bat=3, tenue=2.4) + motif(C[:-1], 60, 40, ar, .5, 72, bat=3, tenue=2.4) + [(93, 3, n, 50) for n in (40, 47, 52, 55, 59)], 0, 0, -.1, .4, hi=5200)
    M.piste(a + a2, 53, 1.5, 0, .7, jeu='archet'); M.piste(c, 52, -2, 0, .7, jeu='archet')
    M.piste(chant('B5:1.5 A5:.5 G5:1 E5:3 r:3 D5:1 E5:.5 G5:.5 F#5:1', 0, 74), 77, -1, .3, .7, jeu='souffle')
    M.piste(c, 48, 2, -.15, .55, jeu='archet'); M.piste([(x, d, n - 12, v - 6) for x, d, n, v in c], 40, -3, .1, .5, jeu='archet')
    M.piste(chant('B3:3 A3:3 G3:3 B3:3 C4:3 B3:3 A3:3 F#3:3', 36, 66) + chant('E4:3 F#4:3 D4:3 G4:3 G4:3 F#4:3 D4:3 E4:3 E4:3 D#4:3 E3:6', 60, 84), 42, -3, .3, .5, jeu='archet')
    M.piste(tenu(A, 36, 55, 46, bat=3) + tenu(C, 60, 55, 72, bat=3), 48, -5, .25, .6, jeu='archet'); M.piste(basse(C, 60, 28, [(0, 2.9, 0)], 76, bat=3), 43, -5, 0, .35, jeu='archet')
    M.piste([(60 + 6 * k, 2, 41, 62) for k in range(5)], 116, -9, 0, .8)
    return M
def souvenir():   # piano feutré, violoncelle, violon
    M = Morceau(62, 20, 3.6, (.1, 16)); I = 'Fmaj7 G Em Am'.split(); A = 'Fmaj7 G Em Am Dm G C E'.split(); C = 'F G Em Am Dm E'.split()
    p = chant('E5:2 C5:1 D5:1 D5:2 B4:2 B4:1 D5:1 G5:1.5 E5:.5 E5:3 r:1', 0, 70); vc = chant('A3:2 C4:1 E4:1 D4:3 B3:1 G3:1 B3:1 E4:1.5 D4:.5 C4:3 r:1 D4:1 F4:1 A4:1.5 G4:.5 F4:1 D4:1 B3:1 D4:1 E4:2 G4:1 E4:1 E4:2 G#4:2', 16, 88)
    v = chant('C6:1.5 B5:.5 A5:1 C6:1 D6:2 B5:1 G5:1 B5:1 G5:1 E6:2 C6:1 B5:.5 A5:.5 E5:2 F5:1 A5:1 D6:1.5 C6:.5 B5:2 G#5:2 A5:4', 48, 100); f = chant('r:1 E5:1 C5:1 B4:1 A4:4', 72, 58)
    M.piste(motif(I + A, 0, 41, [0, 1, 3, 4, None, 3, None, None], .5, 52, tenue=3.4) + motif(C, 48, 41, [0, 1, 3, 4, 5, 4, 3, 1], .5, 64, tenue=2.6) + [(72, 7, n, 46) for n in (45, 52, 57)] + p + f, 0, 1, 0, .4, hi=4200)
    M.piste(vc + chant('A3:2 C4:2 B3:2 D4:2 G3:2 B3:2 C4:2 A3:2 D4:2 F4:2 E4:2 D4:2 C4:4', 48, 76), 42, 1.5, .15, .5, jeu='archet'); M.piste(v, 40, 1.5, -.15, .55, jeu='archet')
    M.piste(tenu(A[4:], 32, 55, 40) + tenu(C, 48, 55, 60) + tenu(['Am'], 72, 57, 40), 48, -6, .2, .6, jeu='archet')
    return M

def action():
    M = Morceau(100, 30, 2.6); A = 'Dm Dm Bb C Dm F Gm A'.split(); C = 'Bb C Dm F Bb C A Dm'.split(); T = 2
    cor = chant('D4:1.5 A4:.5 A4:1 G4:.5 F4:.5 E4:1 F4:.5 G4:.5 A4:2 Bb4:1.5 A4:.5 G4:1 F4:1 G4:1.5 A4:.5 G4:1 E4:1 D4:1.5 A4:.5 D5:1.5 C5:.5 C5:1 A4:1 F4:1 A4:1 Bb4:1 D5:1 C5:.5 Bb4:.5 G4:1 A4:1.5 B4:.5 C#5:2', 16, 96)
    tx = 'D5:1.5 C5:.5 D5:1 F5:1 E5:1.5 D5:.5 C5:1 E5:1 F5:1.5 G5:.5 A5:2 A5:1 G5:.5 F5:.5 C5:2 D5:1 F5:1 Bb5:1.5 A5:.5 G5:1.5 F5:.5 E5:1 G5:1 A5:1.5 G5:.5 E5:1 C#5:1 D5:4'
    h1, h2 = chant(tx, 48, 108), chant(tx, 80, 116, T); fin = [(112, 6)]
    tri = 1 / 3; ost = [0, 0, 1, 0, 2, 0, 1, 0, 2, 0, 1, 0]   # galop de triolets
    M.piste(motif(A[:2], 8, 38, ost, tri, 84, tenue=.7) + motif(A, 16, 38, ost, tri, 88, tenue=.7) + motif(C, 48, 38, ost, tri, 100, tenue=.7) + motif(C, 80, 38, ost, tri, 106, tr=T, tenue=.7), 48, -1, .25, .25)
    M.piste(motif(C, 48, 62, [0, 1, 2, 3, 2, 1] * 2, tri, 84, tenue=.7) + motif(C, 80, 62, [0, 1, 2, 3, 2, 1] * 2, tri, 92, tr=T, tenue=.7), 48, -4, -.4, .3)
    M.piste(cor + [(a, b, n - 12, v) for a, b, n, v in h1 + h2] + [(112, 6, n, 116) for n in (52, 59, 64, 68)], 60, 2, -.25, .45, jeu='archet')
    M.piste(h1 + h2 + [(112, 6, n, 116) for n in (64, 68, 71, 76)], 56, 1, .2, .35, jeu='archet')
    M.piste(tenu(A[4:], 32, 50, 72) + tenu(C, 48, 50, 96) + tenu(C, 80, 50, 104, tr=T) + [(112, 6, n, 118) for n in (40, 52, 56, 59)], 57, -3, .35, .3, jeu='archet')
    M.piste(basse(A[4:], 32, 26, [(0, 3.9, 0)], 90) + basse(C, 48, 26, [(0, 1.9, 0), (2, 1.9, 0)], 104) + basse(C, 80, 26, [(0, 1.9, 0), (2, 1.9, 0)], 110, tr=T) + [(112, 6, 28, 118)], 58, -2, 0, .2)
    M.piste(oct_(h1) + oct_(h2) + tenu(A[4:], 32, 62, 66), 48, 0, -.15, .4, jeu='archet')
    M.piste(tenu(C, 48, 57, 90) + tenu(C, 80, 57, 104, tr=T) + [(a, b, n, v - 10) for a, b, n, v in h2] + [(112, 6, n, 118) for n in (64, 68, 71, 76)], 52, 0, 0, .6, jeu='archet')
    tk = [(b + a, .5, n, v) for b in range(0, 112, 4) for a, n, v in ((0, 45, 122), (2 * tri, 45, 84), (1, 48, 100), (1 + 2 * tri, 45, 88), (2, 45, 116), (2 + 2 * tri, 48, 92), (3, 48, 104), (3 + tri, 48, 84), (3 + 2 * tri, 45, 96))] + [(112, 2, 45, 127), (112, 2, 38, 127)]
    M.piste(tk, 116, 2, 0, .4)
    M.piste([(b + a, .8, n, v) for b in range(0, 112, 4) for a, n, v in ((0, 38, 112), (2, 38, 96), (3, 45, 92), (3.5, 45, 84))] + [(44 + k * tri / 2, .2, 45, 60 + 2.6 * k) for k in range(24)] + [(76 + k * tri / 2, .2, 47, 64 + 2.6 * k) for k in range(24)] + [(112 + k * tri / 2, .2, 40, 118 - k) for k in range(24)], 47, 0, 0, .4)
    cc = [(b + k * tri, .2, 38, 92 if k % 3 == 0 else 50) for b in range(0, 112, 4) for k in range(12)] + [(b + 3 + k * tri / 2, .15, 38, 58 + 6 * k) for b in list(range(12, 48, 16)) + [44, 60, 76, 92, 108] for k in range(6)]
    M.piste(cc, 48, -3.5, .15, .3, True)
    M.piste([(t, 3, n, 118) for t in (0, 16, 48, 64, 80, 96, 112) for n in (49, 57)] + frappe('x...x...', 36, 48, 16, 112, .5) + frappe('..x...x.', 38, 48, 16, 108, .5), 0, -1, 0, .25, True)
    ch = [(0, 1.9, 0), (2, .6, 0), (2 + 2 * tri, .6, 0), (3, .9, 0)]
    for pan, h in ((-.8, .01), (.8, -.01)): g = basse(C, 80, 38, ch, 100, tr=T); M.piste([(t + h, d, n + k, v) for t, d, n, v in g for k in (0, 7, 12)], 27, -5, pan, .12, amp=True)
    return M
if __name__ == '__main__':
    D = ICI / 'partitions'; D.mkdir(exist_ok=True)
    for n in sys.argv[1:] or ('strategie', 'larmes', 'action'): print(n, round(globals()[n]().rend(D / f'{n}.flac'), 1), 's', flush=True)
