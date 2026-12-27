#!/usr/bin/env python3
"""Contrôle des liaisons dans la voix française (« les‿envoyés », « c'est‿une », « en‿arabe »).
Un modèle qui reconnaît les sons du français compare deux lectures de la phrase, avec et sans la liaison, et dit laquelle on entend.
Usage : python liaisons.py islam/cours/lecon01 …   (pip install torch transformers ; apt install espeak-ng)"""
import difflib, functools, json, re, subprocess, sys
from pathlib import Path
import numpy as np
V = "aeiouyhàâäéèêëîïôöùûüœæ"; NON = r"(?:onze|oui|huit|hau[ts]|héros|hors|hont|hasard|haine|haï|hanche|hâte|halte|hurl|heurt|hiss|houss|hache|hardi|harcel|hiérarch)\w*"      # pas de liaison devant ces mots
# attendues : la phrase est refaite tant qu'elles manquent ; souhaitées : on garde l'essai qui en a le plus
ATT = {"z": "les des ces ses mes tes nos vos aux nous vous ils elles dans sans chez deux trois six dix très plusieurs quelques certains autres", "n": "un mon ton son en on bon aucun", "t": "est sont ont quand tout vingt grand petit"}
SOU = {"z": "pas appris es jamais plus puis mais avons allons apprenons connaissances indispensables envoyés hommes moitiés toujours voyons étudierons", "t": "doit doivent peut peuvent vont font voulait vivait était profiteront remplissent tient croit sait dit met lit réfléchit conduit reprend traduit simplement tirent"}
S = {w: (c, k) for k, T in ((1, SOU), (2, ATT)) for c, l in T.items() for w in l.split()}
def attendues(texte):
    """-> [(rang du mot, consonne, force)] ; jamais par-dessus une ponctuation"""
    M = [m for m in re.finditer(r"(?:[^\W\d_]+['’])*[^\W\d_]+", texte)]; r = []
    for i, (a, b) in enumerate(zip(M, M[1:])):
        w = re.split(r"['’]", a[0].lower())[-1]; n = b[0].lower()
        if texte[a.end():b.start()].strip(" \u00a0") not in ("", "-") or n[0] not in V or re.fullmatch(NON, n) or w not in S or n in ("ou",) or (n == "et" and w != "vingt") or (n == "on" and w == "on"): continue
        if w == "tout" and n in ("est", "a"): continue
        c, k = S[w]; r.append((i, c, 2 if texte[a.end():b.start()] == "-" else k))      # « dit-on » : toujours obligatoire
    return [m[0] for m in M], r
@functools.lru_cache(None)
def sons(w): return re.sub(r"[ˈˌ\s\-‿\u200d]|\(.*?\)", "", subprocess.run(["espeak-ng", "-v", "fr", "-q", "--ipa", {"à": "a", "y": "i", "fils": "fisse", "tous": "tou", "plus": "plu", "six": "si"}.get(w.lower(), w)], capture_output=True, text=True).stdout)
class Oreille:
    def __init__(self):
        import torch; from transformers import Wav2Vec2ForCTC; from huggingface_hub import hf_hub_download
        n = "Cnam-LMSSC/wav2vec2-french-phonemizer"; self.t = torch; self.m = Wav2Vec2ForCTC.from_pretrained(n).eval(); self.v = json.load(open(hf_hub_download(n, "vocab.json")))
    def logits(self, x16):
        t = self.t; x = t.tensor((x16 - x16.mean()) / (x16.std() + 1e-7), dtype=t.float32)[None]
        with t.no_grad(): return t.log_softmax(self.m(x).logits[0], -1)
    def transcrire(self, x16):
        I = {i: c for c, i in self.v.items()}; L = self.logits(x16).argmax(-1).tolist()
        return "".join(I[c] for k, c in enumerate(L) if (k == 0 or L[k - 1] != c) and c != self.v["[PAD]"]).replace("|", " ")
    def score(self, L, mots):
        ids = [self.v[c] for c in "|".join(mots) if c in self.v]
        return -float(self.t.nn.functional.ctc_loss(L[:, None], self.t.tensor([ids]), [len(L)], [len(ids)], blank=self.v["[PAD]"], reduction="sum"))
    def entendre(self, x16, texte, essais=None):
        """-> [(mot, mot suivant, consonne, force, avance)] ; avance > 0 : la liaison s'entend"""
        mots, A = attendues(texte); A = essais(mots) if essais else A
        if not A: return []
        L = self.logits(x16); P = [sons(m) for m in mots]; r = []
        for i, c, k in A:
            def avec(a, b): return self.score(L, P[:i] + [a, b] + P[i + 2:])
            a, b = P[i], P[i + 1]; a0 = a[:-1] if a.endswith(c) else a; bo = {"bɔ̃": ["bɔn"]}.get(a0, [])
            r.append((mots[i], mots[i + 1], c, k, round(max([avec(z, b) for z in [a0 + c] + bo] + [avec(a0, c + b)]) - avec(a0, b), 1)))
        return r
def simple(p):
    """sons ramenés à l'essentiel : on compare des mots, pas des accents"""
    for u, v in (("nj", "ɲ"), ("œ̃", "I"), ("ɛ̃", "I"), ("ɑ̃", "A"), ("ɔ̃", "O"), ("ɔ̃", "O")): p = p.replace(u, v)
    return "".join({"ɛ": "e", "ɔ": "o", "ɑ": "a", "œ": "ø", "ɥ": "y", "ə": "", "ʁ": "r", "ɹ": "r", "ɾ": "r", "g": "ɡ", "ŋ": "n", "ː": "", "h": ""}.get(c, c) for c in p if c not in "\u0303 ")
def mal_dits(texte, entendu):
    """mots dont les sons entendus s'écartent nettement de la prononciation attendue -> [(mot, attendu, entendu)]"""
    mots = attendues(texte)[0]; P = [simple(sons(m)) for m in mots]; E = simple(entendu); A = "".join(P); place = [None] * len(A); r, o = [], 0
    for i, j, n in difflib.SequenceMatcher(None, A, E, autojunk=False).get_matching_blocks():
        for k in range(n): place[i + k] = j + k
    for m, p in zip(mots, P):
        ok = sum(x is not None for x in place[o:o + len(p)]); avant = [x for x in place[:o] if x is not None]; o += len(p); apres = [x for x in place[o:] if x is not None]
        if p and (ok / len(p) < .7 or len(p) <= 3 and ok < len(p)): r.append((m, p, E[(avant[-1] + 1 if avant else 0):(apres[0] if apres else len(E))]))
    return r
def vers16(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], stdout=subprocess.PIPE, check=True).stdout, np.float32)
if __name__ == "__main__":
    from fondre import morceaux, lire
    O = Oreille(); T = []
    for d in map(Path, sys.argv[1:]):
        for s in json.loads((d / "voix/voix.json").read_text()):
            f = d / "voix" / f"{s['id']}.flac"; x = vers16(f); AR = "[\u0600-\u06ff]"; fr = [z for z in re.split(f"{AR}(?:[{AR[1:-1]}\\s،]*{AR})?", s["texte"]) if re.search(r"[^\W\d_]", z)]
            for a, i, j, m in morceaux(s, lire(f)):
                if a:                              # les voyelles de l'arabe, à comparer avec la phonétique de l'écran
                    if j - i > 6000: print("ARABE", d.name, s["id"], " ".join(w["mot"] for w in m), "->", O.transcrire(x[i * 2 // 3:j * 2 // 3]))
                    continue
                y = x[i * 2 // 3:j * 2 // 3]; t = fr.pop(0)
                if len(y) < 4000: continue
                E = O.entendre(y, t)
                print("SONS", d.name, s["id"], t.strip(), "->", O.transcrire(y))
                for z in mal_dits(t, O.transcrire(y)): print("SON ?", d.name, s["id"], f"{z[0]} : attendu {z[1]}, entendu {z[2]}")
                for r in E: T.append(r); print("LIAISON", d.name, s["id"], f"{r[0]}‿{r[1]}", "force", r[3], "avance", r[4], "" if r[4] > 0 else "MANQUE")
                # témoins : liaisons interdites, qui ne doivent jamais s'entendre
                def faux(M): return [(k, c, 0) for k, (u, v) in enumerate(zip(M, M[1:])) for c in "tn" if v[0].lower() in V and v.lower() != "y" and u.lower() in ("et", "coran", "leçon", "mot", "livre", "lui")]
                for r in O.entendre(y, t, faux): print("TEMOIN", f"{r[0]}‿{r[1]}", r[2], r[4])
    print("TOTAL", len(T), "manquent", sum(r[4] <= 0 for r in T), "dont attendues", sum(r[4] <= 0 and r[3] == 2 for r in T))
# Dernière écoute complète demandée : voix des dix leçons, nouveaux débuts, leçons 8 à 10 refaites
