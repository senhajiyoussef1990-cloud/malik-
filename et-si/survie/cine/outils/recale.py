"""recale.py EP055 ancien.json nouveau.json : reporte les débuts de plan et d'étiquette écrits en secondes d'une ancienne voix vers la nouvelle (même texte)."""
import json, re, sys
E, a, b = sys.argv[1:4]; A, B = json.load(open(a)), json.load(open(b))
def points(T, s):
    L = [c for c in T['captions'] if s['start']-.01 <= c['s'] < s['start']+s['dur']]; P = [(0, 0.)]; n = 0
    for c in L:
        k = sum(len(w['w']) for w in c['toks']); P += [(n, c['s']-s['start']), (n+k, c['e']-s['start']-.001)]; n += k
    return P+[(n+1, s['dur'])]
def interp(P, i, o, x):
    for p, q in zip(P, P[1:]):
        if p[i] <= x <= q[i]: return p[o]+(q[o]-p[o])*(x-p[i])/((q[i]-p[i]) or 1)
    return P[-1][o]
f = f'{E}/scenes.js'; T = open(f, encoding='utf-8').read(); B0 = re.split(r'(?m)^(?=// \d+\. )', T); out = [B0[0]]
for n, bl in enumerate(B0[1:]):
    if n >= len(A['scenes'])-1: out.append(bl); continue
    PA, PB = points(A, A['scenes'][n]), points(B, B['scenes'][n]); m = lambda x: f"{interp(PB, 0, 1, interp(PA, 1, 0, float(x))):.2f}"
    bl = re.sub(r'(?m)^( \[)(\d*\.?\d+)(,)', lambda q: q[1]+m(q[2])+q[3], bl)
    bl = re.sub(r"(',322,)([\d.]+)(,[\d.]+)?\]", lambda q: q[1]+m(q[2])+(','+m(q[3][1:]) if q[3] else '')+']', bl); out.append(bl)
open(f, 'w', encoding='utf-8').write(''.join(out))
