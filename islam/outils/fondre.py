#!/usr/bin/env python3
"""Adoucit le passage entre le français et l'arabe : pauses, début et fin des mots, et même ambiance de pièce pour toutes les voix."""
import json, re, subprocess
from pathlib import Path
import numpy as np
from arabe import RESPECT
HZ = 24000; AR = re.compile("[\u0600-\u06ff]")
def lire(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ar", str(HZ), "-ac", "1", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, np.float32)
def ecrire(f, x): subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(HZ), "-ac", "1", "-i", "-", str(f)], input=np.asarray(x, np.float32).tobytes(), check=True)
def morceaux(s, x):
    """-> [(arabe ?, début, fin, mots)] : les morceaux collés sont séparés par un silence absolu"""
    g = []
    for m in s["mots"]:
        a = bool(AR.search(m["mot"]))
        if g and g[-1][0] == a: g[-1][1].append(m)
        else: g.append([a, [m]])
    if "coupes" in s:
        c = []
        for a, d, f in s["coupes"]:                 # deux morceaux arabes séparés par une virgule n'en font qu'un
            if c and c[-1][0] == a: c[-1][2] = f
            else: c.append([a, d, f])
        return [(a, d, f, m) for (a, d, f), (_, m) in zip(c, g, strict=True)]
    z = np.abs(x) < 1e-5; r = []; i = 0
    while i < len(x):
        if z[i]:
            j = i
            while j < len(x) and z[j]: j += 1
            if i > 0 and j < len(x) and any(-5 <= j - i - n <= 1500 for n in (1200, 7200)): r.append((i, j))       # pauses posées par voix_naturelle.py
            i = j
        else: i += 1
    out = []; d = 0; r = [r] if len(g) == 1 else r
    if len(g) > 1 and len(r) != len(g) - 1: raise SystemExit(f"{s['id']} : {len(r)} pauses pour {len(g)} morceaux")
    for k, (a, m) in enumerate(g):
        f, suite = r[k] if k + 1 < len(g) else (len(x), len(x)); out.append((a, d, f, m)); d = suite
    return out

def bord(x, d, f):
    x = x.copy(); n, m = min(int(d * HZ), len(x) // 3), min(int(f * HZ), len(x) // 3); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m) ** 1.5; return x
def piece(x):
    """légère résonance d'une petite pièce, la même pour toutes les voix"""
    g = np.random.default_rng(1); t = np.arange(int(.28 * HZ)) / HZ; ir = np.convolve(g.standard_normal(len(t)) * np.exp(-t / .05), np.ones(5) / 5, "same"); ir /= np.linalg.norm(ir)
    n = len(x) + len(ir); w = np.fft.irfft(np.fft.rfft(x, 2 * n) * np.fft.rfft(ir, 2 * n), 2 * n)[:n]; z = np.zeros(n); z[:len(x)] = x; return z + .13 * w
def fondre(voix, sortie):
    """voix/ (voix.json + sons) -> sortie/ ; les moments des mots sont recalés"""
    sortie.mkdir(parents=True, exist_ok=True); S = json.loads((voix / "voix.json").read_text())
    for s in S:
        x = lire(voix / f"{s['id']}.flac"); net = np.zeros(len(x), bool)
        if any(AR.search(m["mot"]) for m in s["mots"]):
            y, mots, t, net = [], [], 0.0, []; g = morceaux(s, x)
            for k, (a, d, f, m) in enumerate(g):
                z = bord(x[d:f], .012, .05 if a else .03); y.append(z); net.append(np.full(len(z), k in s.get("humain", []), bool)); mots += [dict(v, t=round(max(0, v["t"] - d / HZ) + t, 3)) for v in m]; t += len(z) / HZ
                if k + 1 < len(g):
                    long = g[k + 1][1] - f > .15 * HZ; b = (.24 if len(g) > k + 2 and a and not g[k + 1][3][0]["mot"][0].isupper() else .42) if long else .13
                    if long and any(RESPECT.search(" ".join(w["mot"] for w in q[3])) for q in g[k:k + 2]): b = .28 if a and g[k + 1][3][0]["mot"][0].isupper() else .1      # pas de silence autour d'une marque de respect
                    y.append(np.zeros(int(b * HZ))); net.append(np.zeros(int(b * HZ), bool)); t += int(b * HZ) / HZ
            x = np.concatenate(y); net = np.concatenate(net); s["mots"] = mots; s["duree"] = round(len(x) / HZ, 3)
        z = piece(np.where(net, 0, x)); z[:len(x)] += np.where(net, x, 0)      # le vrai lecteur a déjà sa propre pièce : on n'en ajoute pas
        ecrire(sortie / f"{s['id']}.flac", z)
    (sortie / "voix.json").write_text(json.dumps(S, ensure_ascii=False)); return sortie
