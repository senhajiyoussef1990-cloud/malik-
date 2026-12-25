"""Nouvelle bande-son : voix d'origine + thèmes composés + ambiances de lieu + bruitages.
usage : mixe.py NN [--sans-voix] -> anime/epNN/travail/son.wav
essai : mixe.py NN essai.json sortie.wav, avec {"plan": "theme"} qui remplace la musique de ces plans, sans toucher à son.wav"""
import json, re, sys, subprocess
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; ICI = Path(__file__).resolve().parent; MUET = '--sans-voix' in sys.argv; sys.argv = [a for a in sys.argv if a != '--sans-voix']; n_ = sys.argv[1]; sys.path.insert(0, str(ICI.parent / 'local')); from serie import dossier; EP = dossier(n_)
E = json.loads((EP / 'travail/episode.json').read_text()); R = E.get('rythme', 1); N = int(E['duree'] * SR); rng = np.random.default_rng(int(re.sub(r'\D', '', n_)))
OUT = ICI.parent / f'ep{n_}' / 'travail'; OUT.mkdir(parents=True, exist_ok=True)
Z = lambda: np.zeros((N + 4 * SR, 2)); voix, mus, amb, fxb = Z(), Z(), Z(), Z()
def filt(x, lo=None, hi=None, o=2):
    b = ([lo, hi], 'band') if lo and hi else (lo, 'high') if lo else (hi, 'low'); return sosfilt(butter(o, b[0], b[1], fs=SR, output='sos'), x, axis=0)
def st(x): return np.stack([x, x], 1) if x.ndim == 1 else x
def pose(b, s, t, g=1.0):
    s = st(s); i = int(t * SR); k = max(0, -i); i = max(0, i); j = min(len(b), i + len(s) - k)
    if j > i: b[i:j] += s[k:k + j - i] * g
rms = lambda x: np.sqrt(np.mean(x ** 2) + 1e-12); br = lambda d: rng.standard_normal((int(d * SR), 2)); T_ = lambda d: np.arange(int(d * SR)) / SR
def bords(n, a, r): i = np.arange(n) / SR; return np.clip(np.minimum(i / max(a, .001), (n / SR - i) / max(r, .001)), 0, 1)[:, None] ** .8
def salle(d): x = T_(d); return br(d) * np.exp(-x * 6.9 / d)[:, None]
RV = salle(2.2); RV = filt(RV, 150, 5000); RV /= np.sqrt((RV ** 2).sum(0)); PT = filt(salle(.7), 200, 6000); PT /= np.sqrt((PT ** 2).sum(0))
def rev(x, ir=RV, g=.35): x = st(x); return np.pad(x, ((0, len(ir) - 1), (0, 0))) + g * np.stack([fftconvolve(x[:, c], ir[:, c]) for c in (0, 1)], 1)
P = E['plans']
# --- voix d'origine
act = np.zeros(len(voix))
for p in P:
    if 'voix' not in p or MUET: continue
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(EP / 'voix' / f"{p['id']}.wav"), '-af', f'atempo={R}', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'])
    x = np.frombuffer(raw, np.int16) / 32768; a, b = p['voixCoupe']; x = x[int(a * SR):int(b * SR)]; x = filt(x, 80) ; x = x / rms(x) * .09
    t = p['debut'] + p['voixDebut']; pose(voix, rev(x, PT, .16 if p['voix'].get('off') else .05), t); i = int(t * SR); act[i:i + len(x)] = 1
# --- musique
TH = {}
def theme(nom):
    if nom not in TH:
        base, _, debut = nom.partition('@'); x, _ = sf.read(ICI / 'themes' / f'{base}.flac'); w = SR // 2; e = np.array([rms(x[i:i + w]) for i in range(0, len(x) - w, w)]); m = np.median(e)
        d = int(np.argmax(e > .6 * m)) * w; f = len(e) - int(np.argmax(e[::-1] > .6 * m)); x = x[0 if debut else d:f * w]
        TH[nom] = [x / rms(x) * .09, int(float(debut or 0) * SR)]   # 'action@18.6' : on entre à 18,6 s du thème
    return TH[nom]
def prend(nom, d):  # suite du thème là où il s'était arrêté, bouclé en fondu
    x, pos = theme(nom); n = int(d * SR); s = np.zeros((n, 2)); k = 0; f = SR * 2
    while k < n:
        q = x[pos:pos + n - k + f]; fin = pos + len(q) >= len(x); q = q * bords(len(q), .02 if k == 0 else 2, 2 if fin else .02); m = min(len(q), n - k); s[k:k + m] += q[:m]
        if fin and m == len(q) and len(q) > f: k += len(q) - f; pos = 0
        else: pos = (pos + m) % len(x); break
    TH[nom][1] = pos; return s
# --- repères : à partir de tel plan, telle musique, jusqu'au repère suivant (reperes.json)
# 'theme@12.5' : entre à 12,5 s ; 'theme^p10' : son sommet tombe sur p10 ; 'theme~p23' : sa mélodie commence sur p23 ; '>' : la batterie entre ; 'auto' : ambiance du plan
MARQUES = {'^': {'strategie': 36.36, 'action': 28.8, 'adieu': 39.26, 'priere': 42.16, 'souvenir': 45.59, 'horloge': 40.0, 'masque': 31.3, 'course': 31.58, 'pluie': 42.07, 'trente': 25.81, 'vent': 41.6, 'vent2': 51.0},
           '~': {'adieu': 7.8, 'priere': 8.43, 'souvenir': 15.2, 'horloge': 8.0, 'masque': 10.43, 'course': 6.32, 'pluie': 8.36, 'trente': 5.14, 'vent': .5, 'vent2': .6}, '>': {'strategie': 7.27}}   # partitions.py et partitions30.py
REP = json.loads((ICI / 'reperes.json').read_text()).get(n_, {}); DEB = {p['id']: p['debut'] for p in P}; FORCE = {}; cle = 'auto'
assert set(REP) <= set(DEB), set(REP) - set(DEB)
for p in P:
    suite = REP.get(p['id']) == 'suite'   # la musique passe par-dessus le titre
    if p['id'] in REP and not suite:
        cle = REP[p['id']]; m = re.fullmatch(r'(\w+)([\^~>])(\w+)', cle)
        if m:
            t = MARQUES[m[2]][m[1]] - (DEB[m[3]] - p['debut']); cle = f'{m[1]}@{max(0, t):.2f}'
            if t < -.5: print('repère trop loin', n_, p['id'], round(t, 1))
    if cle != 'auto' and (suite or p['plan'] not in ('titre', 'fin')): FORCE[p['id']] = cle
if len(sys.argv) > 3: FORCE = {**FORCE, **json.loads(Path(sys.argv[2]).read_text())}
seg = []
for i, p in enumerate(P):
    a = FORCE.get(p['id']) or p.get('ambiance', 'calme'); t0 = p['debut']; t1 = P[i + 1]['debut'] if i + 1 < len(P) else E['duree']
    if seg and seg[-1][0] == a: seg[-1][2] = t1
    else: seg.append([a, t0, t1])
i = 1
while i < len(seg):  # pas de changement de musique pour moins de 4 s
    if seg[i][2] - seg[i][1] < 4 and seg[i][0] not in ('choc', 'fin', 'silence'): seg[i - 1][2] = seg[i][2]; seg.pop(i)
    elif seg[i][0] == seg[i - 1][0]: seg[i - 1][2] = seg[i][2]; seg.pop(i)
    else: i += 1
k = int(.3 * SR); c = np.concatenate([[0], np.cumsum(act)]); q = np.arange(len(act)) - k // 2; L = len(act)
duck = 1 - .62 * (c[np.clip(q + k, 0, L)] - c[np.clip(q, 0, L)]) / k   # la musique s'efface sous les voix
nt = 0; nc = int(re.sub(r'\D', '', n_)) % 2
for a, t0, t1 in seg:
    d = t1 - t0; nom = a
    if a == 'fin':   # le thème en cours s'éteint sur l'écran de fin
        av = seg[len(seg) - 2][0]; s = prend(av if '@' in av else 'menace', d); pose(mus, s * bords(len(s), .05, 2.8), t0, 1.0 if '@' in av else 1.2); continue
    if a == 'silence': continue
    if a == 'choc' and d < 5: continue  # silence : seul l'impact résonne
    if a == 'tension': nom = ('tension', 'tension2')[nt % 2]; nt += 1
    if a == 'calme' and n_[0] == 'J': nom = ('calme', 'calme2')[nc % 2]; nc += 1
    suite = seg[-1][0] == 'fin' and t1 == seg[-1][1] and '@' in a; s = prend(nom, d if suite else d + 1.0)
    if nom.startswith('vent'): s = s * (.09 / rms(s)) ** .75   # la voix seule du début reste audible sous les répliques
    if nom.startswith('vent') and float(nom.split('@')[1]) > 20: i0 = int(t0 * SR); g = duck[i0:i0 + len(s)] ** .5; s = s[:len(g)] * g[:, None]   # l'envolée passe derrière les répliques
    pose(mus, s * bords(len(s), .5 if t0 else .05, .001 if suite else 1.2), t0, 1.4 if nom.split('@')[0] in ('adieu', 'priere', 'souvenir', 'pluie', 'vent', 'vent2') else 1)   # les thèmes intimes passent un peu devant
mus *= duck[:, None]
# --- 30 JOURS : le tic-tac du compte à rebours, sous les moments tendus ; il accélère d'épisode en épisode
if n_[0] == 'J':
    def tic(aigu): x = T_(.035); y = np.sin(2 * np.pi * (2500 if aigu else 1650) * x) + .7 * filt(br(.035), 1800, 7000)[:, 0]; return rev(y * np.exp(-x * 230), PT, .5)
    pas = 60 / (76 + 1.5 * (int(n_[1:]) - 1)); TIC = [tic(True), tic(False)]
    for a, t0, t1 in seg:
        if not re.match('menace|tension|strategie|silence', a): continue
        for i, t in enumerate(np.arange(t0 + .1, t1 - .1, pas)): pose(mus, TIC[i % 2], t, .16 * min(1, .35 + (t - t0) / 3) * duck[min(int(t * SR), len(duck) - 1)] ** .5)
# --- ambiance du lieu
def lieu(nom, d):
    x = T_(d); o = lambda f, a=.4: (1 - a + a * np.sin(2 * np.pi * f * x + rng.uniform(0, 6)))[:, None]
    if 'toit' in nom: return filt(br(d), 150, 700) * o(.13) * o(.31, .3) * .10
    if nom == 'prison':   # bourdonnement des néons et gouttes d'eau qui résonnent
        s = filt(br(d), None, 160) * .07 + (np.sin(2 * np.pi * 100 * x) * .004 + np.sin(2 * np.pi * 200 * x) * .002)[:, None]
        for t in np.arange(.7, d - .3, 1.9): y = T_(.09); g = rev(np.sin(2 * np.pi * (900 * y + 4500 * y ** 2)) * np.exp(-y * 45) * .05, g=.9); pose(s, g[:max(0, int((d - t) * SR))], t)
        return s
    if nom == 'studio': return filt(br(d), None, 180) * .05 + (np.sin(2 * np.pi * 120 * x) * (1 + .3 * np.sin(2 * np.pi * 7 * x)) * .004)[:, None]   # néon
    if nom == 'pont': return filt(br(d), 400, 2600) * o(.7, .25) * o(1.9, .15) * .022 + filt(br(d), None, 140) * .10
    if nom in ('rue', 'college'): return filt(br(d), None, 260) * o(.09) * .12 + filt(br(d), 500, 1800) * o(.17) * .012
    if nom == 'seminaire': return sum(filt(br(d), f, f * 1.5) * o(r, .5) for f, r in ((260, 2.3), (480, 3.1), (900, 3.9))) * .028
    s = filt(br(d), None, 200) * .035 + (np.sin(2 * np.pi * 100 * x) * .003)[:, None]
    if 'cuisine' in nom or nom == 'chambre':  # horloge
        for t in np.arange(0, d - .05, 1.0): y = T_(.04); pose(s, np.sin(2 * np.pi * 2300 * y) * np.exp(-y * 190), t, .014)
    return s
def decor(p):
    d = p.get('decor')
    if not d: d = (re.findall(r'"decor": "(\w+)"', json.dumps(p)) or [None])[0]
    return 'toit' if p['plan'].startswith('toit') else 'seminaire' if p['plan'] in ('seminaireLarge', 'foule') else d
cur = []
for p in P:
    d = decor(p)
    if cur and d == cur[-1][0]: cur[-1][2] = p['debut'] + p['duree']
    else: cur.append([d, p['debut'], p['debut'] + p['duree']])
for d, a, b in cur:
    if d: s = lieu(d, b - a + .4); pose(amb, s * bords(len(s), .3, .4), a)
# --- bruitages
def impact():
    x = T_(2.6); b = np.sin(2 * np.pi * (38 * x + 55 * (1 - np.exp(-x * 9)) / 9)) * np.exp(-x * 1.7); c = br(2.6) * np.exp(-x * 26)[:, None]
    return rev(np.tanh(st(b) * 1.6) * .55 + filt(c, 60, 2500) * .4, g=.5)
def montee(d=1.6): x = T_(d) / d; return (filt(br(d), 900, 7000) * .5 + filt(br(d), 200, 900)) * (x ** 3)[:, None] * .16
def souffle(d=.4): x = T_(d) / d; return filt(br(d), 400, 4500) * (np.sin(np.pi * x ** .7) ** 2)[:, None] * .12
def foule(): d = 4.5; return rev(sum(filt(br(d), f, f * 1.4) * (.6 + .4 * np.sin(T_(d) * r))[:, None] for f, r in ((300, 14), (600, 19), (1100, 23))) * bords(int(d * SR), .5, 2) * .09, g=.4)
def bravo():
    d = 3.6; s = np.zeros((int(d * SR), 2)); y = np.exp(-np.arange(900) / 130)
    for _ in range(1500): i = rng.integers(0, len(s) - 900); g = rng.uniform(.2, 1); pan = rng.uniform(.2, .8); s[i:i + 900] += (rng.standard_normal(900) * y * g)[:, None] * [1 - pan, pan]
    return rev(filt(s, 700, 5500) * bords(len(s), .3, 1.6) * .10, g=.45)
def stylo(): x = T_(1.0); return filt(br(1.0), 2500, 8000) * (np.abs(np.sin(x * 23) * np.sin(x * 7)))[:, None] * .10
def glitch(): x = T_(.5); return (np.sign(np.sin(2 * np.pi * 180 * x)) * (np.sin(2 * np.pi * 17 * x) > 0) * np.exp(-x * 4) * .07)
def vibre():
    x = T_(.55); v = np.tanh(3 * np.sin(2 * np.pi * 155 * x)) * (np.sin(2 * np.pi * 12 * x) > -.6); s = st(v * .09); y = T_(.9)
    pose(s := np.pad(s, ((0, SR), (0, 0))), sum(np.sin(2 * np.pi * f * y) * np.exp(-y * 7) for f in (1318, 1976)) * .045, .05); return rev(s, PT, .2)
FX = dict(impact=impact, swish=souffle, foule=foule, applaudissements=bravo, stylo=stylo, glitch=glitch, vibre=vibre)
for i, p in enumerate(P):
    for s in p.get('sfx', []):
        t = p['debut'] + s['a']; pose(fxb, FX[s['nom']](), t)
        if s['nom'] == 'impact' and t > 2: pose(fxb, montee(), t - 1.6)
    if p['plan'] == 'planche' and i: pose(fxb, souffle(), p['debut'] - .15)
    if p['plan'] in ('titre', 'fin'): pose(fxb, impact(), p['debut'] + .3); pose(fxb, montee(1.2), p['debut'] - .9)
mix = voix * 1.15 + mus * .85 + amb * 1.3 + fxb * .8; mix = mix[:N]; mix[-SR // 3:] *= np.linspace(1, 0, SR // 3)[:, None]
SON = Path(sys.argv[3]) if len(sys.argv) > 3 else OUT / 'son.wav'; BRUT = SON.with_suffix('.brut.wav')
sf.write(BRUT, mix * .5, SR, subtype='FLOAT')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', BRUT, '-af', 'loudnorm=I=-14:TP=-3:LRA=9,alimiter=limit=0.72:level=false', '-ar', '48000', SON], check=True); (BRUT).unlink()
if MUET: print(f'ep{n_} son sans voix ok', round(N / SR, 1), 's'); sys.exit()
on = act[:N] > 0; print(f'ep{n_} son ok', round(N / SR, 1), 's | voix/musique dB', round(20 * np.log10(rms(voix[:N][on] * 1.15) / rms(mus[:N][on] * .85)), 1), '| musique hors voix dB', round(20 * np.log10(rms(mus[:N][~on] * .85) / rms(voix[:N][on] * 1.15)), 1), '| effets', round(20 * np.log10(rms(fxb[:N]) / rms(voix[:N][on])), 1), 'amb', round(20 * np.log10(rms(amb[:N] * 1.3) / rms(voix[:N][on])), 1), [(a, round(t1 - t0)) for a, t0, t1 in seg])
