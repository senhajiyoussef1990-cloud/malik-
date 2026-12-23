"""Lèvres automatiques : à partir des mots minutés, renvoie [(instant, forme)].
Formes : F = lèvres fermées (m, b, p), M = entrouverte, I = étirée (i, é), O = arrondie (o, u, ou, eu), A = grande ouverte (a, an), R = repos."""
import re, unicodedata
SONS = [("eaux", "O"), ("eau", "O"), ("oin", "OM"), ("ien", "IM"), ("ain", "M"), ("ein", "M"), ("aim", "M"), ("oui", "OI"), ("ou", "O"), ("oi", "OA"), ("au", "O"), ("œ", "O"), ("eu", "O"), ("on", "O"), ("om", "O"), ("ai", "I"), ("ei", "I"),
        ("an", "A"), ("am", "A"), ("en", "A"), ("em", "A"), ("in", "M"), ("un", "O"), ("qu", "M"), ("ch", "O"), ("j", "O"), ("a", "A"), ("à", "A"), ("â", "A"), ("o", "O"), ("ô", "O"), ("u", "O"), ("û", "O"), ("i", "I"), ("î", "I"), ("y", "I"),
        ("é", "I"), ("è", "M"), ("ê", "M"), ("e", "M"), ("m", "F"), ("b", "F"), ("p", "F"), ("f", "M"), ("v", "M")]
MUETS = {"dans": "dans"}
def formes(mot):
    """suite des formes d'un mot (les lettres finales muettes sont ignorées)"""
    s = re.sub(r"[^a-zàâäéèêëîïôöùûüçœ]", "", mot.lower().replace("’", "").replace("-", "")); s = re.sub(r"(?<=[a-zéèàê])(es|e|s|t|d|x|z|p|ent)$", "", s) if len(s) > 3 else s; r = ""
    while s:
        for g, f in SONS:
            if s.startswith(g): r += f; s = s[len(g):]; break
        else: s = s[1:]
    out = ""
    for f in r:
        if not out or out[-1] != f: out += f
    return out or "M"
def levres(mots, pause=.10, mini=.07):
    """mots : [(texte, début, fin)] → [(instant, forme)] ; au moins « mini » s par forme (sinon la bouche tremble)"""
    r = []
    for i, (w, a, b) in enumerate(mots):
        f = formes(w); n = max(1, min(len(f), int((b - a) / mini)))
        if n < len(f): f = "".join(f[round(k * (len(f) - 1) / max(1, n - 1))] for k in range(n)) if n > 1 else next((c for c in f if c in "AOI"), f[0])
        for k, c in enumerate(f): r.append((a + (b - a) * k / len(f), c))
        s = mots[i + 1][1] if i + 1 < len(mots) else b + 9
        if s - b > pause: r.append((b, "R"))
    return r
def forme(tab, t):
    r = "R"
    for a, f in tab:
        if t >= a: r = f
        else: break
    return r if tab and t >= tab[0][0] else None
if __name__ == "__main__":
    for w in "Quatre-vingt-dix-neuf centimes grille-pain Exactement boutique reste vide trois pourquoi commentaire renard moutons beaucoup": pass
    print({w: formes(w) for w in "quatre-vingt-dix-neuf centimes grille-pain exactement boutique vide trois pourquoi commentaire renard moutons l’œil".split()})
