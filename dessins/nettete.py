"""Netteté des mots d'un son : part du texte attendu bien reconnue (0 à 1), certitude comprise.
usage : python3 nettete.py liste.json      liste : [[fichier, texte attendu], …]      → une ligne JSON [[note, mots manqués], …]"""
import sys, json, subprocess, difflib, numpy as np
from faster_whisper import WhisperModel
from mots_cales import net, jetons
from chiffres import en_lettres
M = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=3); R = []
for f, txt in json.load(open(sys.argv[1])):
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    E = [[w.word.strip(), w.start, w.end, w.probability] for s in M.transcribe(y, language="fr", beam_size=5, condition_on_previous_text=False, word_timestamps=True)[0] for w in s.words]; E = [(net(m[0]), m[3]) for m in en_lettres(E)]; A = [(net(m), m) for m in jetons(txt)]
    a = "".join(m for m, _ in A); b = "".join(m for m, _ in E); pa = [k for k, (m, _) in enumerate(A) for _ in m]; pb = [p for m, p in E for _ in m]; bon = np.zeros(len(a))      # lettre par lettre : « n » + « 'y » = « n'y »
    for t, i, j, u, v in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if t == "equal": bon[i:j] = pb[u:v]
    pa = np.array(pa); manque = [A[k][1] for k in range(len(A)) if (pa == k).any() and (bon[pa == k] == 0).mean() > .34]; R.append([round(float((bon > 0).mean() * .7 + bon.mean() * .3), 3), manque])
print(json.dumps(R, ensure_ascii=False))
