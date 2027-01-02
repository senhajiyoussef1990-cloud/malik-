#!/usr/bin/env python3
"""Rien d'inventé : chaque citation « … » d'une leçon et chaque ligne arabe des sources doit se trouver dans les livres.
Usage : python verifier_sources.py lecon01 --arabe risala1.txt risala2.txt --francais risala_fr.txt --coran quran_fr.json"""
import argparse, json, re, runpy, unicodedata
from pathlib import Path
p = argparse.ArgumentParser(); p.add_argument("lecon"); p.add_argument("--arabe", nargs="+"); p.add_argument("--francais"); p.add_argument("--coran"); a = p.parse_args()
L = runpy.run_path(str(Path(__file__).resolve().parents[1] / "cours" / a.lecon / "lecon.py"))
OCR = [("format communaut", "formant communaut"), ("donnc la", "donné la"), ("et Fautre", "et l'autre"), ("entrame", "entraîne"), ("dormer a qui vous a prive", "donner à qui vous a privé"), ("dormer a qui", "donner à qui"), ("vos meres qui vous allaites", "vos mères qui vous ont allaités"), ("Celio qui", "Celui qui"), ("hammdm", "hammam"), ("saldm", "salam"), ("dans les manages", "dans les mariages"), ("Pattitude", "l'attitude"), ("zakdt", "zakât"), ("rue du gibier", "tue du gibier"), ("reparation sous", "réparation sous")]
def lire(f):
    s = open(f).read()
    for a, b in OCR: s = re.sub(r"\s+".join(map(re.escape, a.split())), b, s)
    return s
def ar(s):
    s = re.sub(r"PageV\d+P\d+|ms\d+|[أإآٱ]", lambda m: "ا" if len(m[0]) == 1 else "", s)
    return re.sub(r"[^\u0621-\u064a]", "", s.replace("ى", "ي").replace("ئ", "ي").replace("ؤ", "و").replace("ـ", ""))
def fr(s):
    s = re.sub("سُنَّة", "sunna", re.sub("وَاجِب", "wajib", s))      # dits en arabe, écrits en lettres latines dans la traduction
    s = unicodedata.normalize("NFD", s.lower().replace("œ", "oe").replace("cceur", "coeur").replace("cosur", "coeur"))
    return re.sub(r"[^a-z]", "", re.sub(r"\[.*?\]|<.*?>", "", s))
Q = json.load(open(a.coran)); livres = [ar(open(f).read()) for f in a.arabe]; brut = lire(a.francais)
# fautes de numérisation connues, et « salam » que nous écrivons « salut »
for x, y in ((r"\bII\b", "Il"), (r"(?s)(avant\s+d.en\s+avoir\s+pris)\s.{0,900}?(livraison,\s+si\s+l.achat)", r"\1 \2"), (r"\btaions\b", "talons"), (r"\bpares\b", "parcs"), (r"(?s)(quand\s+on\s+n.est\s+pas\s+sur)\s.{0,2600}?(de\s+leur\s+purete,)", r"\1 \2"), (r"\{bulug\)", ""), (r"<[^<>\n]{0,4}[)>]|[<>]", ""), (r"\{al-qadar\)", ""), (r"s.est\s+manifests\b", "s est manifeste"), (r"\bSurma\b", "Sunna"), (r"\bgouvemer\b", "gouverner"), (r"\be'est\b", "c'est"), (r"\b6\s+(mon|Prophete)", r"o \1"), (r"\bcsuvres\b", "oeuvres"), (r"\btoumera\b", "tournera"), (r"\bdone\b", "donc"), (r"\bdisapprobation", "desapprobation"), (r"\boil\b", "ou"), (r"\braeme\b", "meme"), (r"\(jandba\)m", ""), (r"\brhomme\b", "l'homme"), (r"(?s)commencant\s+par\s+la\s+\(\s*1.{0,260}?partie\s+anterieure", "commencant par la partie anterieure"), (r"\bappait\b", "apparait"), (r"(?s)sur\s+la\s+face\s+=\^\s+30.{0,150}?etc\s+externe", "sur la face externe"), (r"\b[I1]'", "l'"), (r"<[^<>\s]{0,3}[)>]", ""), ("afm", "afin"), (r"\bceuvres", "oeuvres"), (r"\bespnt\b", "esprit"), (r"\btoumer\b", "tourner"), (r"\bSata\b", "Safa"), (r"\bd\$ ta\b", "de ta"), (r"\bceil\b", "oeil"), (r"\bmines\b", "ruines"), (r"\bvceu\b", "voeu"), (r"\brallaitement\b", "l'allaitement"), (r"\bsejoumera\b", "sejournera"), (r"\bjeiine\b", "jeune"), (r"\b(que|si|et|ou|ce\s+que)\s+Ton\b", r"\1 l'on"), (r"acte\s+est\s+subordonne\s+a\b", "acte est subordonnee a"), (r"(?s)fais\s+que\s+je\s+sois\s+du\s.{0,260}?nombre\s+des\s+repentants", "fais que je sois du nombre des repentants"), ("husnaf>", "husna)"), (r"\([^()]*\)", ""), ("appns", "appris"), (r"\b(saldm|salam)\b", "salut")): brut = re.sub(x, y, brut)
brutfr = lambda s: fr(s).replace("muhammad", "")      # dit en arabe, comme le nom de Dieu
entier = lambda s: brutfr(re.sub(r"[\[\]]", "", s))       # avec les mots que le traducteur met entre crochets : ils sont dans le livre
livre = brutfr(re.sub(r"\[[^\]]{0,200}\]", "", brut)) + "|" + entier(brut) + "|" + brutfr(brut) + "|" + brutfr(lire(a.francais)) + "|" + brutfr(re.sub(r"<[^<>\n]{0,4}[)>]|[<>]|[({][^(){}\n]{1,30}\)", "", lire(a.francais)).replace("manifests", "manifeste")); faux = n = 0
def dit(ok, quoi, ou):
    global faux, n; n += 1; faux += not ok; print("OK   " if ok else "ÉCART", ou, "|", quoi[:90])
ref = None
for l in L["SOURCES"].split("\n"):
    if m := re.match(r"\*\*Coran (\d+):(\d+)\*\*", l): ref = Q[int(m[1]) - 1]["verses"][int(m[2]) - 1]
    elif l.startswith("**Risâla"): ref = None
    elif l.startswith("> "):
        sans = lambda s: ar(s).replace("ا", "")
        dit(sans(l) in sans(ref["text"]) if ref else any(ar(l) in x for x in livres), l[2:], "Coran " if ref else "arabe ")
sans_nom = lambda s: s.replace("allah", "")      # le nom de Dieu est dit en arabe
hami = " ".join(sans_nom(fr(" ".join(v["translation"] for v in Q[int(n) - 1]["verses"]))) for n in sorted(set(re.findall(r"\*\*Coran (\d+):", L["SOURCES"]))))
vus = set()
for t in L["T"]:
    textes = [x for x, _ in t["d"]] + [str(e.get(k, "")) for e in t["e"] for k in "fxs"] + [str(m[1]) for e in t["e"] for m in e.get("m", [])]
    for x in textes:
        for q in re.findall(r"« (.*?) »", x):
            for m in filter(None, (fr(z) for z in q.split("…"))):
                if m not in vus: vus.add(m); dit(m.replace('muhammad', '') in livre or sans_nom(m) in hami, q, "franç.")
    for e in t["e"]:                              # l'arabe affiché en citation doit être dans la liste des sources
        if e["t"] in ("cit",) and e.get("a"): dit(ar(e["a"].replace("<br>", " ")) in ar(L["SOURCES"]), e["a"], "affiché")
# tout l'arabe dit ou affiché, et pas seulement les citations : ce qui n'est pas mot pour mot dans le livre est signalé
hors = {}; tout = livres + [ar(v["text"]) for s in Q for v in s["verses"]]
for t in L["T"]:
    for x in [x for x, _ in t["d"]] + [str(e.get(k, "")).replace("<br>", " ") for e in t["e"] for k in ("a", "x", "y", "f", "s")]:
        for m in re.findall(r"[\u0621-\u0652\u0670\u0671][\u0621-\u0652\u0670\u0671 ،]*", x):
            if ar(m) and not any(ar(m) in y for y in tout): hors[m.strip(" ،")] = t.get("h", "")
for m, h in hors.items(): print("PAS MOT POUR MOT DANS LE LIVRE |", m, "|", h)
print(n, "contrôles,", faux, "écarts"); raise SystemExit(bool(faux))
