"""Aligne le texte exact sur les mots entendus dans un clip de Grok"""
import difflib, re, unicodedata
net = lambda m: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", m.lower().replace("’", "").replace("'", "")).encode("ascii", "ignore").decode())
def jetons(t):
    """mots du texte exact ; la ponctuation isolée (« ! », « ? ») reste collée au mot d'avant"""
    r = []
    for m in t.split():
        if net(m) or not r: r.append(m)
        else: r[-1] += " " + m
    return r
def cale(txt, eux):
    """donne à chaque mot du texte exact l'instant où Grok le dit ; signale ce qui n'a pas été reconnu"""
    a, b = [net(m) for m in txt], []
    for m in eux: b.append(m)
    T = [None] * len(a); la, lb = "".join(a), "".join(m[0] for m in b); pa = [i for i, m in enumerate(a) for _ in m]; pb = [i for i, m in enumerate(b) for _ in m[0]]
    for i, j, n in difflib.SequenceMatcher(None, la, lb, autojunk=False).get_matching_blocks():                        # au niveau des lettres : « m 'a écrit » = « m'a écrit »
        for r in range(n):
            q, w = pa[i + r], b[pb[j + r]]; T[q] = (min(T[q][0], w[1]), max(T[q][1], w[2])) if T[q] else (w[1], w[2])
    ex = [0] * len(a)
    for i, j, n in difflib.SequenceMatcher(None, la, lb, autojunk=False).get_matching_blocks():
        for q in range(n): ex[pa[i + q]] += 1
    faux = [m for m, x, k in zip(txt, a, ex) if k < len(x) and not re.fullmatch(r"\d+|un|deux|trois|dix|cent|mille", x)]; print("   mots à réécouter :", faux) if faux else None      # mal prononcé, ou seulement mal reconnu
    vus = [k for k, x in enumerate(T) if x]; R = []
    for k in range(len(T)):
        if T[k]: R.append(T[k]); continue
        av = max([v for v in vus if v < k], default=None); ap = min([v for v in vus if v > k], default=None); x = T[av][1] if av is not None else eux[0][1]; y = T[ap][0] if ap is not None else eux[-1][2]; n = (ap if ap is not None else len(T)) - (av if av is not None else -1) - 1; r = k - (av if av is not None else -1) - 1; y = max(y, x + .08 * n); R.append((x + (y - x) * r / n, x + (y - x) * (r + 1) / n))
    return R, difflib.SequenceMatcher(None, la, lb, autojunk=False).ratio()
