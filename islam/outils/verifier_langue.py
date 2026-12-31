#!/usr/bin/env python3
"""Aucune faute, ni en français ni en arabe : orthographe, grammaire et typographie de tout ce qui est dit ou affiché.
Usage : python verifier_langue.py [lecon01 …]   (pip install language-tool-python ; Java)   Code 1 s'il reste un point non accepté dans cours/langue_acceptee.json"""
import bisect, json, re, sys
from pathlib import Path
CORAN = "[ٱۡۥۦٖٗٞ۝ۚۖۗ]"      # signes propres au texte du Coran
C = Path(__file__).resolve().parents[1] / "cours"; AR = "[\u0600-\u06ff]"; MOT = r"[\u0621-\u0652\u0670\u0671]+"
SANS = {"UPPERCASE_SENTENCE_START", "POINT", "POINTS_2", "ESPACE_APRES_POINT"}      # titres et citations abrégées ne sont pas des phrases
OK = json.loads((C / "langue_acceptee.json").read_text()); pb = []
def dire(l, ou, quoi, x): pb.append((l, ou, quoi, x)) if not any(re.search(k, f"{quoi} | {x}") for k in OK) else None
def textes(o, cle=""):
    if isinstance(o, str): yield cle, o
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ("phon", "recitations", "t", "verset", "k", "g"): yield from textes(v, k)
    elif isinstance(o, list):
        for v in o: yield from textes(v, cle)
def arabe(l, ou, x):
    if re.search(CORAN, x): return                # texte du Coran : écriture propre au Livre, copiée telle quelle
    for w in re.findall(MOT, x):
        nu = re.sub("[\u064b-\u0652\u0670]", "", w)
        # chaque lettre porte sa voyelle, sauf l'alif, les lettres d'allongement, ل de l'article et la fin (pause)
        for i, m in enumerate(re.finditer("([\u0621-\u064a\u0671])([\u064b-\u0652\u0670]*)", w)):
            c, v = m[1], m[2]; reste = w[m.end():]; avant = w[:m.start()]
            if v or c in "اآىٱ" or not re.search("[\u0621-\u064a]", reste): continue
            if c == "ل" and (avant.endswith("ا") or avant.endswith("ِ") and len(re.sub("[\u064b-\u0652]", "", avant)) <= 2 or avant.endswith("ل") or avant.endswith("لِ")): continue
            if c == "و" and avant.endswith("ُ") or c == "ي" and avant.endswith("ِ"): continue
            if "الل" in nu or "لله" in nu: continue
            dire(l, ou, f"voyelle manquante sur {c}", w); break
        if re.search("[\u064b-\u0650\u0652]{2}", w): dire(l, ou, "deux voyelles sur une lettre", w)
        if nu.startswith("ا") and w[:1] == "ا" and re.match("ا[\u064e\u064f\u0650]", w): dire(l, ou, "hamza manquante", w)
        if re.search("ه\u0652?$", nu) and re.search("(ة|[^ا]ه)$", nu) and re.match("ال.*ه$", nu) and nu not in ("الله", "الوجه"): dire(l, ou, "ه ou ة ?", w)
def typo(l, ou, x):
    x = x.replace("\u00a0", " ")
    for r, q in ((r"  +", "double espace"), (r"[^\s«(]\s?[!?;:](?<! [!?;:])", None), (r"(?<![\s:\d])[?!;]", "espace manquante"), (r"\s[,.](?!\.)", "espace en trop"), (r"«\S|\S»", "guillemets collés"), (r"(?<![\w\u064b-\u0652])([a-zà-ü]+) \1\b", "mot répété"), (r"(?<!\w)oe|\boeuvre|\bcoeur", "œ")):
        if q and (m := re.search(r, x)): dire(l, ou, q, x[max(0, m.start() - 20):m.end() + 20])
    if x.count("«") != x.count("»"): dire(l, ou, "guillemets non fermés", x)
def main():
    import language_tool_python as LT
    fr = LT.LanguageTool("fr"); ar = LT.LanguageTool("ar"); n = 0
    for d in [C / x for x in sys.argv[1:]] or sorted(C.glob("lecon*/")):
        l = d.name; S = json.loads((d / "segments.json").read_text()); T = [(s["id"], s["texte"]) for s in S]
        T += [(f"écran {k}", x.replace("<br>", " ")) for t in json.loads((d / "tableaux.json").read_text())["tableaux"] for k, x in textes(t)]
        F, A = [], []
        for ou, x in dict.fromkeys(T):
            n += 1; typo(l, ou, x); arabe(l, ou, x); f = re.sub(f"{AR}(?:[{AR[1:-1]}\\s،]*{AR})?", "Malik", re.sub(f"(?<!{AR})سُنَّة(?!{AR})", "règle", x))      # « sunna » : mot féminin
            if re.search("[a-zà-ü]{3}", f): F.append((ou, f))
            A += [(ou, re.sub("[\u064b-\u0652\u0670]", "", a)) for a in re.findall(f"{AR}[{AR[1:-1]}\\s،]*{AR}", "" if re.search(CORAN, x) else x)]
        for outil, L, m0 in ((fr, F, ""), (ar, A, "AR ")):       # un seul envoi par leçon et par langue
            deb = []; pos = 0
            for _, x in L: deb.append(pos); pos += len(x) + 2
            for m in outil.check("\n\n".join(x for _, x in L)):
                regle = getattr(m, "rule_id", None) or m.ruleId; long = getattr(m, "error_length", None) or m.errorLength; k = bisect.bisect_right(deb, m.offset) - 1; ou, x = L[k]; o = m.offset - deb[k]
                if regle not in SANS: dire(l, ou, f"{m0}{regle} : {m.message}", f"{x[o:o + long]!r} dans {x}")
    for p in pb: print("FAUTE ?", *p, sep=" | ")
    print("BILAN", n, "textes contrôlés,", len(pb), "à voir"); raise SystemExit(bool(pb))
if __name__ == "__main__": main()
