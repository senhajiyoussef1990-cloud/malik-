"""Minute chaque mot des répliques (Whisper) et les aligne sur le texte écrit → <ep>/mots.json : {id: [[mot, début, fin], …]}
usage : python3 minute_mots.py <dossier_episode> [id ...]   (python du système : faster_whisper)"""
import json, os, sys, re, unicodedata, difflib, subprocess, numpy as np
def audio(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
net = lambda s: re.sub(r"[^a-z0-9]", "", "".join(c for c in unicodedata.normalize("NFD", s.lower().replace("œ", "oe")) if unicodedata.category(c) != "Mn"))
def mots_du(txt):
    """mots affichés : la ponctuation double reste avec le mot, les nombres composés se coupent aux traits d'union longs"""
    r = []
    for w in txt.replace("quatre-vingt-dix", "quatre-vingt- dix").split():
        if r and re.fullmatch(r"[?!:;»…]+", w): r[-1] += " " + w
        else: r.append(w)
    return r
def bords(a, sr=16000):
    e = np.sqrt(np.convolve(a ** 2, np.ones(320) / 320, "same")); k = np.where(e > max(.012, e.max() * .05))[0]; return (k[0] / sr, k[-1] / sr) if len(k) else (0, len(a) / sr)
def aligne(texte, dit, W, a0, a1):
    """texte : affiché ; dit : prononcé (mêmes mots) ; W : [(mot, début, fin)] entendus"""
    M = mots_du(texte); D = mots_du(dit); D = D if len(D) == len(M) else M; s = ""; I = []
    for i, w in enumerate(D): n = net(w) or "x"; s += n; I += [i] * len(n)
    h, H = "", []
    for w, a, b in W: n = net(w); h += n; H += [(a + (b - a) * k / len(n), a + (b - a) * (k + 1) / len(n)) for k in range(len(n))]
    P = {}
    for bl in difflib.SequenceMatcher(None, s, h, autojunk=False).get_matching_blocks():
        if bl.size >= 2 or len(s) < 8:
            for k in range(bl.size): P[bl.a + k] = H[bl.b + k]
    X = sorted(P); deb = np.interp(range(len(s)), [-1] + X + [len(s)], [a0] + [P[x][0] for x in X] + [a1]); fin = np.interp(range(len(s)), [-1] + X + [len(s)], [a0] + [P[x][1] for x in X] + [a1]); out = []; I = np.array(I)
    for i, w in enumerate(M): k = np.where(I == i)[0]; out.append([w, max(0., float(deb[k[0]])), float(fin[k[-1]])])
    out[0][1] = min(out[0][1], a0 + .05); out[-1][2] = max(out[-1][2], a1 - .02)
    for p, q in zip(out, out[1:]):
        p[2] = min(p[2], q[1]) if q[1] > p[1] + .04 else p[1] + .06; q[1] = max(q[1], p[2])
    return [[w, round(a, 2), round(max(b, a + .06), 2)] for w, a, b in out]
def cale(J, a, sr=16000):
    """un mot qui ouvre une phrase commence après le silence, pas avant : on le recale sur le son"""
    e = np.sqrt(np.convolve(a ** 2, np.ones(480) / 480, "same"))[::160] > .012; J = [list(w) for w in J]
    for i in range(1, len(J)):
        if J[i - 1][0][-1] not in ".?!…:": continue
        x, y = int(J[i][1] * 100), int((J[i + 1][1] if i + 1 < len(J) else J[i][2]) * 100); s = e[x:y]; z = np.where(~s)[0]
        if len(z) < 18: continue
        r = np.split(z, np.where(np.diff(z) > 1)[0] + 1); r = [q for q in r if len(q) >= 18 and x + q[-1] <= J[i][2] * 100 + 6]
        if r and r[-1][-1] < len(s) - 1: d = x + r[-1][-1] + 1; J[i][1] = round(float(d / 100 - .02), 2); J[i][2] = round(max(J[i][2], J[i][1] + .1), 2); J[i - 1][2] = round(max(J[i - 1][2], (x + r[-1][0]) / 100), 2)
    return J
if __name__ == "__main__":
    R = os.path.abspath(sys.argv[1]); SEUL = sys.argv[2:]
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8"); f = f"{R}/mots.json"; J = json.load(open(f)) if os.path.exists(f) else {}
    for L in json.load(open(f"{R}/lignes.json")):
        if SEUL and L["id"] not in SEUL or not os.path.exists(f"{R}/voix/{L['id']}.mp3"): continue
        a = audio(f"{R}/voix/{L['id']}.mp3"); T_ = net(L.get("dit", L["text"])); E_ = []
        for kw in (dict(initial_prompt=L.get("dit", L["text"])), {}, dict(beam_size=1), dict(initial_prompt=L.get("dit", L["text"]), vad_filter=True)):   # on garde l'écoute la plus proche du texte
            W = [(w.word, w.start, w.end) for s in m.transcribe(a, language="fr", word_timestamps=True, **kw)[0] for w in s.words]; E_.append((sum(b.size for b in difflib.SequenceMatcher(None, T_, "".join(net(w[0]) for w in W), autojunk=False).get_matching_blocks()) / len(T_), W))
            if E_[-1][0] > .88: break
        W = max(E_, key=lambda x: x[0])[1]
        J[L["id"]] = aligne(L["text"], L.get("dit", L["text"]), W, *bords(a)); J[L["id"]] = cale(J[L["id"]], a); print(L["id"], round(len(a) / 16000, 2), " ".join(f"{w}@{x}" for w, x, _ in J[L["id"]]), flush=True)
    json.dump(J, open(f, "w"), ensure_ascii=False, indent=0); json.dump({k: round(len(audio(f"{R}/voix/{k}.mp3")) / 16000, 3) for k in J if os.path.exists(f"{R}/voix/{k}.mp3")}, open(f"{R}/durees.json", "w"), indent=0)
