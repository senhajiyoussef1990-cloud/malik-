"""Vérifie chaque réplique avec Whisper (texte reconnu vs texte attendu).
usage : <python venv> outils/verifier.py le_manipulateur/ep01 [id ...]"""
import json, sys, re, unicodedata, subprocess
import numpy as np
from pathlib import Path
from difflib import SequenceMatcher
from faster_whisper import WhisperModel
ep = Path(sys.argv[1]); seuls = sys.argv[2:]
m = WhisperModel('small', device='cpu', compute_type='int8')
norm = lambda s: re.sub(r'[^a-z0-9 ]', ' ', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode()).split()
mauvais = []
for p in json.loads((ep / 'script.json').read_text())['plans']:
    if 'voix' not in p or (seuls and p['id'] not in seuls): continue
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(ep / 'voix' / f"{p['id']}.wav"), '-ac', '1', '-ar', '16000', '-f', 's16le', '-'])
    segs, _ = m.transcribe(np.frombuffer(raw, np.int16).astype(np.float32) / 32768, language='fr', beam_size=5)
    lu = ' '.join(s.text for s in segs)
    r = SequenceMatcher(None, norm(p['voix']['texte']), norm(lu)).ratio()
    print(f"{p['id']} {r:.2f} | {lu.strip()}")
    if r < .8: mauvais.append(p['id'])
print('A_REFAIRE', ' '.join(mauvais))
