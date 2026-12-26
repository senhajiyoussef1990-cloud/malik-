#!/usr/bin/env python3
"""Voix d'une leçon : français par Qwen3-TTS (libre, licence Apache 2.0) sur le timbre d'un vrai lecteur, arabe par la voix arabe,
اللَّه par la voix choisie par le propriétaire (cours/sons/allah.flac). Une phrase coupée par un mot arabe est dite d'un seul souffle, puis le mot est remplacé.
Usage : python voix_naturelle.py segments.json sortie/ --ref fichier.wav [--tableaux 0,1,5] [--part 0/4]   puis   --reunir"""
import argparse, asyncio, difflib, json, re, subprocess, unicodedata
from pathlib import Path
import numpy as np
HZ = 24000; AR = r"[\u0600-\u06ff][\u0600-\u06ff\s،]*[\u0600-\u06ff]"; ALLAH = Path(__file__).resolve().parents[1] / "cours/sons/allah.flac"
nu = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.lower().replace("œ", "oe")) if c.isascii() and c.isalnum())
arabe = lambda s: bool(re.search(AR, s))
# mots que le modèle prononce mal s'ils sont écrits normalement : écritures à essayer tour à tour
ECRIRE = {"Lis": ["Lit", "Li"], "Dis": ["Dit", "Di"], "fils": ["fisse", "fiss", "fisce", "fice"], "sourate": ["sourate", "sourate", "sourat", "sou-rate"]}
CLES = {"lis", "sourate", "islam", "sunnite", "malikite", "dieu", "prophete"}      # doivent être reconnus à la réécoute
SONNE = {"dit": "dis", "di": "dis", "lit": "lis", "lits": "lis", "li": "lis", "lou": "loue", "fisse": "fils", "fiss": "fils", "fisce": "fils", "fice": "fils", "loues": "loue", "sunit": "sunnite", "sunnites": "sunnite"}
son_de = lambda w: SONNE.get(nu(w), nu(w))
mots_de = lambda s: [m for m in re.findall(r"[^\s'’\-]+['’]?", s) if nu(m)]
def lire(b, entree="-"): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", entree, "-ar", str(HZ), "-ac", "1", "-f", "f32le", "-"], input=b, stdout=subprocess.PIPE, check=True).stdout, np.float32)
def niveau(x): return x * (.09 / max(1e-4, np.sqrt(np.mean(x[np.abs(x) > .01] ** 2))))
def rogner(x, marge=.05, seuil=.006, avant=.025):
    f = np.flatnonzero(np.abs(x) > seuil); x = x[max(0, f[0] - int(avant * HZ)):f[-1] + int(marge * HZ)].copy(); n = min(200, len(x) // 4)
    x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x

def blocs(segs):
    """-> liste de blocs ; un bloc = morceaux (segment, texte) dits d'un seul souffle, ou un seul morceau arabe."""
    r, suite = [], False
    for k, s in enumerate(segs):
        for m in (m for m in re.split(f"({AR})", s["texte"]) if re.search(r"\w", m)):
            avant = r[-1][-1] if r else None
            lie = avant and (suite if avant[0] != k else not re.search(r"[:.!?»]\s*$", avant[1]) if arabe(m) else r[-1][0][1] != avant[1] and not re.match(r"\s*[.:!?]", m))
            r[-1].append((k, m)) if lie else r.append([(k, m)])
        suite = s["texte"].rstrip()[-1] not in ".!?…»:" and not arabe(s["texte"][-4:])
    return r

def aligner(morceaux, entendu):
    """moments des mots attendus (d'après la réécoute) ; None si un mot voisin d'une coupe n'a pas été reconnu"""
    att = [(i, w) for i, m in enumerate(morceaux) for w in mots_de(m)]; ent = []
    for w, a, b in entendu:
        w = w.replace("96", "quatre-vingt-seize").replace("112", "cent douze").replace("42", "quarante-deux").replace("33", "trente-trois").replace("21", "vingt et un").replace("50", "cinquante").replace("s'unit", "sunnite")
        p = mots_de(w); ent += [(x, a + (b - a) * j / len(p), a + (b - a) * (j + 1) / len(p)) for j, x in enumerate(p)]
    A, B = [son_de(w) for _, w in att], [son_de(w[0]) for w in ent]; t = [None] * len(att)
    for a, b, n in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
        for j in range(n): t[a + j] = ent[b + j][1:]
    note = difflib.SequenceMatcher(None, "".join(A), "".join(B), autojunk=False).ratio()
    return att, t, note - .1 * sum(x in CLES and t[i] is None for i, x in enumerate(A))      # un mot important mal dit fait refaire la phrase

def main():
    p = argparse.ArgumentParser(); p.add_argument("segments"); p.add_argument("sortie"); p.add_argument("--ref"); p.add_argument("--tableaux"); p.add_argument("--phrases"); p.add_argument("--deja", help="voix existante : on ne refait que les phrases dont le texte a changé"); p.add_argument("--part", default="0/1"); p.add_argument("--reunir", action="store_true"); a = p.parse_args()
    out = Path(a.sortie); out.mkdir(parents=True, exist_ok=True); segs = json.loads(Path(a.segments).read_text())
    if a.tableaux: segs = [s for s in segs if s["scene"] in map(int, a.tableaux.split(","))]
    if a.phrases and not a.reunir: segs = [s for s in segs if s["id"] in a.phrases.split(",")]
    if a.deja and not a.reunir and (v := Path(a.deja) / "voix.json").exists():
        dit = {s["id"]: s["texte"] for s in json.loads(v.read_text())}; segs = [s for s in segs if dit.get(s["id"]) != s["texte"]]
        if not segs: (out / "part0.json").write_text("[]"); print("rien à refaire"); return
    if a.reunir:
        d = {s["id"]: s for s in json.loads((out / "voix.json").read_text())} if (out / "voix.json").exists() else {}
        d |= {s["id"]: s for f in out.glob("part*.json") for s in json.loads(f.read_text())}; manque = [s["id"] for s in segs if s["id"] not in d]
        if manque: raise SystemExit(f"manquent : {manque}")
        [f.unlink() for f in out.glob("*.flac") if f.stem not in {s["id"] for s in segs}]
        (out / "voix.json").write_text(json.dumps([dict(d[s["id"]], silence=s["silence"], scene=s["scene"]) for s in segs], ensure_ascii=False, indent=1)); [f.unlink() for f in out.glob("part*.json")]; return
    import edge_tts, torch
    from faster_whisper import WhisperModel
    from huggingface_hub import hf_hub_download
    from qwen_tts import Qwen3TTSModel
    from liaisons import Oreille, attendues, mal_dits
    torch.set_num_threads(4); W = WhisperModel("small", compute_type="int8"); O = Oreille(); manquent = {}; ref = hf_hub_download("kyutai/tts-voices", a.ref)
    M = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.float32)
    def en16(x): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(HZ), "-ac", "1", "-i", "-", "-ar", "16000", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), stdout=subprocess.PIPE, check=True).stdout, np.float32)
    def ecouter(x, l="fr"):
        x16 = en16(x); return [(w.word, w.start, w.end) for s in W.transcribe(x16, language=l, word_timestamps=True)[0] for w in s.words]
    def parler(texte, graine):
        torch.manual_seed(graine); w, hz = M.generate_voice_clone(text=texte, language="French", ref_audio=ref, x_vector_only_mode=True, max_new_tokens=int(12.5 * (len(texte) / 9 + 5)))
        assert hz == HZ; return niveau(np.asarray(w[0], np.float32))
    async def edge(t):
        voix = "ar-YE-SalehNeural" if "الل" in re.sub(r"[\u064b-\u0670]", "", t) else "ar-SA-HamedNeural"      # Hamed dit « allèh » : le nom de Dieu demande un « â » grave
        for _ in range(5):
            try:
                b = b""
                async for m in edge_tts.Communicate(t, voix, rate="-6%").stream():
                    if m["type"] == "audio": b += m["data"]
                if b: return lire(b)
            except Exception as e: print("nouvel essai", e); await asyncio.sleep(3)
        raise SystemExit("voix arabe impossible")
    def en_arabe(t):
        x = lire(None, str(ALLAH)) if re.sub(r"[^\u0621-\u064a]", "", t) == "الله" else asyncio.run(edge(t))
        return rogner(niveau(x), .06)
    def francais(bloc):
        """-> par morceau français : (son, mots) ; les morceaux arabes intérieurs sont dits « Allah » / « Malik » puis retirés"""
        faux = [("Allah" if "الل" in re.sub(r"[\u064b-\u0670]", "", m) else "Malik") if arabe(m) else m for _, m in bloc]
        mieux = None; oubli = set()
        def ecrit(g):                                    # une vraie pause autour du mot arabe, et une fin de phrase posée
            s = " ".join(("… %s… ", ", %s, ", ". %s. ")[g % 3] % x if arabe(m) else x.strip() for x, (_, m) in zip(faux, bloc)).replace("« ", "").replace(" »", "").strip()
            s = re.sub(r"\s*[…,.]\s*([,.:;!?])", r"\1", re.sub(r"\s+([…,.])", r"\1", s)).lstrip(" .,;:!?…")
            return re.sub(r"\s*:$", (".", "…", " :")[g % 3], s)
        for g in range(10):
            dit = ecrit(g)
            for w, v in ECRIRE.items(): dit = re.sub(rf"\b{w}\b", v[g % len(v)], dit)
            if g > 1 and g % 2 == 0:                                # la liaison oubliée est écrite comme elle se dit : « traduit tainsi »
                for u, v, c in oubli: dit = re.sub(rf"\b{re.escape(u)}([ -]){re.escape(v)}\b", lambda z: f"{u}{z[1]}{c}{v}", dit)
            x = parler(dit, 11 + g); att, t, note = aligner(faux, ecouter(x)); nb = len(faux); bords = []; calme = True
            e = np.sqrt(np.convolve(x ** 2, np.ones(960) / 960, "same")); fin_nette = np.sqrt((x[-720:] ** 2).mean()) < .008
            for i in range(nb - 1):
                q = max(j for j, (k, _) in enumerate(att) if k <= i); l, r = t[q], t[q + 1]
                pl = next((t[j] for j, (k, _) in enumerate(att) if k == i and arabe(bloc[i][1])), None) or next((t[j] for j, (k, _) in enumerate(att) if k == i + 1 and arabe(bloc[i + 1][1])), None)
                if pl: l, r = (l or (pl[0], pl[0])), (r or (pl[1], pl[1]))   # le mot remplacé, reconnu, sert de repère à ses voisins
                if arabe(bloc[i][1]): l = l or (r and (r[0], r[0]))       # le mot remplacé n'a pas besoin d'être reconnu
                if arabe(bloc[i + 1][1]): r = r or (l and (l[1], l[1]))
                if not l or not r: bords = None; break
                avec = arabe(bloc[i][1]) or arabe(bloc[i + 1][1]); c0, c1 = int((min(l[1], r[0]) - .06) * HZ), int((max(l[1], r[0]) + (.2 if avec else .09)) * HZ); c0 = max(0, c0); c = c0 + int(np.argmin(e[c0:c1])); bords.append(c); calme &= bool(e[c] < .005)
            note -= .3 * (not calme) + .15 * (not fin_nette)
            if bords is not None:                                   # liaisons : celles qu'on n'entend pas font refaire la phrase
                b = [0] + bords + [len(x)]; L = [z for i, m in enumerate(faux) if not arabe(bloc[i][1]) and attendues(m)[1] and b[i + 1] - b[i] > HZ // 3 for z in O.entendre(en16(x[b[i]:b[i + 1]]), m)]; sans = [z for z in L if z[4] <= 0]
                douteux = [z for i, m in enumerate(faux) if not arabe(bloc[i][1]) and b[i + 1] - b[i] > HZ // 2 for z in mal_dits(m, O.transcrire(en16(x[b[i]:b[i + 1]])))]; graves = [z for z in douteux if z[0] in ECRIRE]; note -= .03 * min(4, len(douteux)) + .15 * len(graves)
                print("   sons douteux :", [f"{z[0]} ({z[2]})" for z in douteux]) if douteux else None
                oubli |= {z[:3] for z in sans}; note -= sum(.12 if z[3] == 2 else .05 for z in sans); print("   liaisons absentes :", [f"{z[0]}‿{z[1]}" for z in sans]) if sans else None
            print(f"  essai {g} {'silence' if calme else 'PAS DE SILENCE'} {'' if fin_nette else 'FIN COUPÉE'} note {note:.2f} coupes {'ok' if bords is not None else 'non'}", flush=True)
            if bords is not None and (mieux is None or note > mieux[0]): mieux = (note, x, att, t, bords, sans)
            if bords is not None and note > .93 and not sans and not graves: break
        if not mieux or (len(bloc) > 1 and mieux[0] < .75 and any(arabe(m) for _, m in bloc)): return None      # jamais de coupe en plein mot
        note, x, att, t, bords, sans = mieux
        for q, _ in bloc: manquent[q] = [f"{z[0]}‿{z[1]}" for z in sans]
        b = [0] + bords + [len(x)]; res = []
        for i in range(len(faux)):
            if arabe(bloc[i][1]): res.append(None); continue
            y = x[b[i]:b[i + 1]]; d = max(0, np.flatnonzero(np.abs(y) > .003)[0] - int(.05 * HZ)); idx = [j for j, (k, _) in enumerate(att) if k == i]; y = rogner(y, .12, .003, .05); dur = len(y) / HZ; m = []; avant = 0.0
            for r, j in enumerate(idx):
                v = t[j][0] - b[i] / HZ - d / HZ if t[j] else avant + (.25 if r else 0); avant = min(max(v, avant), dur); m.append(dict(mot=att[j][1], t=avant, d=.2))
            res.append((y, m))
        return res
    k, n = map(int, a.part.split("/")); B = blocs(segs); groupes, vus = [], set()       # groupes de segments indépendants
    for b in B:
        s = {x[0] for x in b}
        if groupes and groupes[-1][0] & s: groupes[-1][0].update(s); groupes[-1][1].append(b)
        else: groupes.append([s, [b]])
    poids = [0] * n; choisi = []
    for g in sorted(groupes, key=lambda g: -sum(len(m) for b in g[1] for _, m in b)):
        i = poids.index(min(poids)); poids[i] += sum(len(m) for b in g[1] for _, m in b) + 15
        if i == k: choisi.append(g)
    fait = []
    for ids, bl in choisi:
        sons = []                                                    # (segment, texte, son, mots)
        for b in bl:
            if len(b) == 1 and arabe(b[0][1]): f = [None]
            else:
                f = francais(b)
                if f is None:                                        # repli : chaque morceau à part
                    f = [None if arabe(m) else (francais([(q, m)]) or [None])[0] for q, m in b]
                    if any(z is None and not arabe(m) for z, (_, m) in zip(f, b)): raise SystemExit(f"échec : {b}")
            for (q, m), z in zip(b, f):
                if z is None: x = en_arabe(m); z = (x, [dict(mot=w, t=len(x) / HZ * i / len(m.split()), d=.2) for i, w in enumerate(m.split())])
                sons.append((q, m, *z))
        for q in sorted(ids):
            mm = [z for z in sons if z[0] == q]; x, mots, t0, coupes = [], [], 0.0, []
            for i, (_, m, y, w) in enumerate(mm):
                mots += [dict(mot=v["mot"], t=round(v["t"] + t0, 3), d=v["d"]) for v in w]; x.append(y); n0 = round(t0 * HZ); coupes.append([arabe(m), n0, n0 + len(y)]); t0 += len(y) / HZ
                if i + 1 < len(mm):
                    g = .3 if re.search(r"[,.:;!?،]\W*$", m) or re.match(r"\W*[,.:;!?]", mm[i + 1][1]) else .05; x.append(np.zeros(int(g * HZ), np.float32)); t0 += int(g * HZ) / HZ
            x = np.concatenate(x).astype(np.float32); s = segs[q]; subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(HZ), "-ac", "1", "-i", "-", str(out / f"{s['id']}.flac")], input=x.tobytes(), check=True)
            h = "".join(w[0] for w in ecouter(x, "fr" if re.search("[a-z]", s["texte"], re.I) else "ar")).strip(); fait.append(dict(s, mots=mots, coupes=coupes, liaisons_absentes=manquent.get(q, []), duree=round(len(x) / HZ, 3), entendu=h)); print(s["id"], round(len(x) / HZ, 1), "|", s["texte"], "|", h, flush=True)
    (out / f"part{k}.json").write_text(json.dumps(fait, ensure_ascii=False))
if __name__ == "__main__": main()
