"""Génère toute la narration d'un épisode Super-Bêtes avec ElevenLabs (voix « Super-Bêtes – Narrateur », modèle v3).

Usage : python3 super_betes/outils/narration_elevenlabs.py super_betes/ep01_les_immortels
  1. lit script.md et en extrait les répliques 🗨️ (une réplique = un fichier audio), section par section ;
  2. génère chaque réplique absente, la ralentit de 8 % (atempo 0,92), puis la transcrit (Scribe) avec le minutage des mots ;
  3. compare la transcription au texte ; si elle s'en écarte trop, régénère (2 essais de plus au maximum) ;
  4. écrit voix/repliques.json : sections → répliques {id, texte, fichier, duree, mots:[[début, fin, mot]...], score}.
Les répliques déjà présentes et validées ne sont pas régénérées : relancer ne coûte que ce qui manque.
Le proxy de la session fournit la clé ElevenLabs.
"""
import json, os, re, subprocess, sys, unicodedata, difflib, urllib.request, uuid

VOIX = "tZk9xH5SOQzlKBDobEYV"
API = "https://api.elevenlabs.io/v1"
ep = sys.argv[1]
dossier = os.path.join(ep, "voix"); os.makedirs(dossier, exist_ok=True)
sortie = os.path.join(dossier, "repliques.json")
etat = json.load(open(sortie)) if os.path.exists(sortie) else {}

def requete(url, data=None, headers=None, brut=False):
    req = urllib.request.Request(url, data=data, headers=headers or {})
    with urllib.request.urlopen(req, timeout=180) as r: return r.read() if brut else json.loads(r.read())

def sections_du_script():
    secs, cur = [], None
    for l in open(os.path.join(ep, "script.md"), encoding="utf-8"):
        if l.startswith("## ") and not l.startswith("## Vérification"):
            m = re.match(r"## (\S+)", l); cur = {"id": "s" + m.group(1).strip(".").lower(), "titre": l[3:].strip(), "repliques": []}; secs.append(cur)
        elif l.startswith("## Vérification"): break
        elif "🗨️" in l and cur is not None:
            t = l.split("🗨️", 1)[1].strip().replace("**", "").replace("*", "")
            cur["repliques"].append(t)
    return secs

def normal(t):
    t = re.sub(r"\[[^\]]*\]", " ", t).lower()
    t = unicodedata.normalize("NFD", t); t = "".join(ch for ch in t if unicodedata.category(ch) != "Mn")
    t = re.sub(r"[^a-z0-9 ]+", " ", t)
    for a, b in [("trente cinq", "35"), ("un", "1")]: pass
    t = t.replace("roje", "roger")
    return t.split()

def score(attendu, obtenu):
    return difflib.SequenceMatcher(None, normal(attendu), normal(obtenu)).ratio()

# orthographe phonétique envoyée à la voix seulement (le texte, les sous-titres et le minutage gardent le vrai nom)
PRONONCE = {"Roger": "Rojé"}
def pour_voix(t):
    for a, b in PRONONCE.items(): t = t.replace(a, b)
    return t
# graphies que la transcription (Scribe) donne pour nos prénoms : remises à l'orthographe du script
ORTHO = {"Jackie": "Jacky", "Basil": "Basile", "mobilette": "mobylette"}
def vrai_nom(m):
    for a, b in PRONONCE.items(): m = m.replace(b, a)
    for a, b in ORTHO.items(): m = re.sub(r"\b" + a + r"\b", b, m)
    return m

def tts(texte, mp3):
    texte = pour_voix(texte)
    corps = json.dumps({"text": texte, "model_id": "eleven_v3", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}).encode()
    brut = requete(f"{API}/text-to-speech/{VOIX}", corps, {"Content-Type": "application/json"}, brut=True)
    tmp = mp3 + ".brut.mp3"; open(tmp, "wb").write(brut)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "atempo=0.92", "-ar", "44100", "-c:a", "libmp3lame", "-b:a", "192k", mp3], check=True)
    os.remove(tmp)

def stt(mp3):
    b = "----" + uuid.uuid4().hex
    parts = []
    for k, v in [("model_id", "scribe_v1"), ("language_code", "fra"), ("timestamps_granularity", "word"), ("tag_audio_events", "true")]:
        parts.append(f"--{b}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode())
    parts.append(f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"a.mp3\"\r\nContent-Type: audio/mpeg\r\n\r\n".encode() + open(mp3, "rb").read() + b"\r\n")
    parts.append(f"--{b}--\r\n".encode())
    return requete(f"{API}/speech-to-text", b"".join(parts), {"Content-Type": f"multipart/form-data; boundary={b}"})

def duree(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())

secs = sections_du_script(); total = 0
BUDGET = int(os.environ.get("BUDGET", "10000000"))   # caractères maximum envoyés pendant ce lancement
for s in secs:
    for i, texte in enumerate(s["repliques"]):
        rid = f"{s['id']}_{i:02d}"; mp3 = os.path.join(dossier, rid + ".mp3")
        old = etat.get(rid)
        if old and old.get("provisoire"): old = None; os.path.exists(mp3) and os.remove(mp3)   # voix provisoire muette : on enregistre la vraie
        if old and old.get("texte") == texte and os.path.exists(mp3) and old.get("score", 0) >= .85: continue
        meilleur = None
        if not old and os.path.exists(mp3):   # audio déjà enregistré (réutilisé) : on le vérifie sans le régénérer
            r = stt(mp3); sc = score(texte, r.get("text", ""))
            if sc >= .85:
                etat[rid] = {"id": rid, "section": s["id"], "texte": texte, "fichier": rid + ".mp3", "duree": round(duree(mp3), 3), "score": round(sc, 3), "transcription": r.get("text", ""),
                             "mots": [[round(w["start"], 3), round(w["end"], 3), vrai_nom(w["text"])] for w in r.get("words", []) if w.get("type") == "word"], "evenements": [w["text"] for w in r.get("words", []) if w.get("type") == "audio_event"]}
                print(f"{rid} réutilisé, score {sc:.2f}", flush=True); json.dump(etat, open(sortie, "w"), ensure_ascii=False, indent=1); continue
        for essai in range(3):
            if total + len(texte) > BUDGET:
                if meilleur: break
                print(f"budget atteint ({total} caractères) : arrêt avant {rid}", flush=True); json.dump(etat, open(sortie, "w"), ensure_ascii=False, indent=1); sys.exit(2)
            tts(texte, mp3); total += len(texte)
            r = stt(mp3); sc = score(texte, r.get("text", ""))
            evenements = [w["text"] for w in r.get("words", []) if w.get("type") == "audio_event"]
            mots = [[round(w["start"], 3), round(w["end"], 3), vrai_nom(w["text"])] for w in r.get("words", []) if w.get("type") == "word"]
            info = {"id": rid, "section": s["id"], "texte": texte, "fichier": rid + ".mp3", "duree": round(duree(mp3), 3), "mots": mots, "score": round(sc, 3), "transcription": r.get("text", ""), "evenements": evenements}
            print(f"{rid} essai {essai + 1} score {sc:.2f} {info['duree']:.1f}s {evenements if evenements else ''}", flush=True)
            if meilleur is None or sc > meilleur["score"]: meilleur = info; os.replace(mp3, mp3 + ".garde")
            if sc >= .86: break
        os.replace(mp3 + ".garde", mp3); etat[rid] = meilleur
        json.dump(etat, open(sortie, "w"), ensure_ascii=False, indent=1)
plan = [{"id": s["id"], "titre": s["titre"], "repliques": [f"{s['id']}_{i:02d}" for i in range(len(s["repliques"]))]} for s in secs]
json.dump({"sections": plan, "repliques": etat}, open(os.path.join(dossier, "episode.json"), "w"), ensure_ascii=False, indent=1)
print("caractères envoyés :", total)
