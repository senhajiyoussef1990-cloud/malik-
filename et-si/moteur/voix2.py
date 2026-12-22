"""Voix « jouée » : assemble les phrases générées une par une (brut/EPxxx_nn.mp3 + mots.json + lot.json) en scènes, avec timing.json.
usage : python voix2.py --brut DOSSIER --lot lot.json --out n EP042 [EP043 …]
Texte inchangé ; silences coupés, pauses selon le rôle de la phrase, durée totale d'au moins 61,5 s quand le texte s'y prête."""
import argparse, json, re, subprocess, sys, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
import voix as V
SR = 48000; C = Path(__file__).resolve().parent.parent / 'survie/cine'
PAUSE = {'q': .32, 's': .4, 'r': .34, 'd': .36, 'c': .36, 'f': .35}
def lit(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
def coupe(x, s=.004):
    i = np.where(np.abs(x) > s)[0]; a = max(0, i[0]-int(.02*SR)); b = min(len(x), i[-1]+int(.07*SR)); y = x[a:b].copy()
    n = int(.012*SR); m = int(.05*SR); y[:n] *= np.linspace(0, 1, n); y[-m:] *= np.linspace(1, 0, m); return y, a/SR
def fait(ep, brut, lot, out, mots):
    k = json.load(open(C/ep/'kit.json')); cu = json.load(open(C/ep/'cues.json')); O = out/ep; (O/'voix').mkdir(parents=True, exist_ok=True)
    V.MAXC = 34; ns = len(k['scenes']); sc = []
    for si in range(ns):
        au, us, rep, t = [], [], [], 0.0; ph = [(i, p, r) for i, (s, p, r) in enumerate(lot[ep]) if s == si]
        for j, (i, p, r) in enumerate(ph):
            x, dec = coupe(lit(brut/f'{ep}_{i:02d}.mp3')); m = [(w, a-dec, b-dec) for w, a, b in mots[f'{ep}_{i:02d}']]
            u, q = V.caler(p, m, t); us += u; rep += [(t+a, w) for _, a, b, w in q]; au.append(x); t += len(x)/SR
            if j < len(ph)-1: n = int(PAUSE[r]*SR); au.append(np.zeros(n, np.float32)); t += n/SR
        a = np.concatenate(au); f = O/'voix'/f's{si+1:02d}.wav'; w = wave.open(str(f), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1)*32767).astype('<i2').tobytes()); w.close()
        mini = 3.6 if si == 0 else 5.5 if si == ns-1 else 2.8; sc.append({'us': [] if si == 0 else us, 'rep': rep, 'dv': len(a)/SR, 'd': max(mini, .25+len(a)/SR+(2.2 if si == ns-1 else .35)), 'f': f.name})
    manque = 61.5-sum(s['d'] for s in sc)  # un peu d'air réparti sur les scènes plutôt qu'une fin interminable
    if manque > 0:
        aj = min(.55, manque/ns)
        for s in sc: s['d'] += aj
    T, caps, cues, scenes = 0.0, [], {}, []
    for si, s in enumerate(sc):
        d = round(round(s['d']*30)/30, 4)
        for u in s['us']: u['t'] += T+.25
        for s2, cle, mot in cu:
            if s2 == si:
                for ta, w in s['rep']:
                    if mot.lower().strip('.') in w.lower(): cues[cle] = round(.25+ta, 3); break
                else: print(ep, 'repère absent', cle, mot)
        cs = [{'s': c[0]['t'], 'toks': [{'w': u['w'].replace(' ', '\u00a0'), 'k': False} for u in c]} for c in V.morceaux(s['us'])]
        fin = T+.25+s['dv']
        for i, c in enumerate(cs): c['e'] = round(min(cs[i+1]['s'] if i+1 < len(cs) else fin+.3, c['s']+3.4, T+d-.03), 3)
        for c in cs: c['s'] = round(c['s'], 3)
        caps += cs; scenes.append({'scene': si+1, 'start': round(T, 3), 'dur': d, 'voix': s['f'], 'voix_dur': round(s['dv'], 3)}); T += d
    json.dump({'episode': 1, 'id': ep, 'slug': V.SLUG.get(ep[2:], 'episode'), 'voice': ['fr-FR-RemyMultilingualNeural'], 'rate': 'joué', 'son': 2, 'title': k['title'], 'duration': round(T, 3), 'scenes': scenes, 'captions': caps, 'cues': cues}, open(O/'timing.json', 'w'), ensure_ascii=False, indent=1)
    print(ep, V.SLUG.get(ep[2:]), f'{T:.1f} s', len(caps), 'sous-titres', flush=True)
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--brut', required=True); p.add_argument('--lot', required=True); p.add_argument('--out', required=True); p.add_argument('eps', nargs='+'); a = p.parse_args()
    B = Path(a.brut); m = json.load(open(B/'mots.json')); l = json.load(open(a.lot))
    for e in a.eps: fait(e, B, l, Path(a.out), m)
