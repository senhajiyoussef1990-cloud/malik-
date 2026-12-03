"""Voix d'un épisode avec ElevenLabs (modèle v3 + indications de jeu).
usage : python3 outils/voix_eleven.py le_manipulateur/ep01 [id ...]   (sans id : seulement les répliques manquantes)"""
import json, sys, subprocess, urllib.request, time
from pathlib import Path
ICI = Path(__file__).resolve().parent.parent
VOIX = json.loads((ICI / 'voix_design' / 'voix_choisies.json').read_text())
ep = Path(sys.argv[1]); seuls = sys.argv[2:]; (ep / 'voix').mkdir(exist_ok=True)
for p in json.loads((ep / 'script.json').read_text())['plans']:
    if 'voix' not in p or (seuls and p['id'] not in seuls): continue
    out = ep / 'voix' / f"{p['id']}.wav"
    if out.exists() and not seuls and (ep / 'voix' / f"{p['id']}.eleven").exists(): continue
    v = p['voix']; texte = (v.get('jeu', '') + ' ' + v.get('dit', v['texte'])).strip()
    corps = json.dumps({'text': texte, 'model_id': 'eleven_v3', 'language_code': 'fr', 'voice_settings': {'stability': 0.5, 'similarity_boost': 0.8}}).encode()
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOIX[v['perso']]}?output_format=mp3_44100_128", data=corps, headers={'xi-api-key': 'proxy', 'Content-Type': 'application/json'})
    for essai in range(4):
        try: mp3 = urllib.request.urlopen(req, timeout=180).read(); break
        except Exception as e: print('  nouvel essai', p['id'], e); time.sleep(3 * (essai + 1))
    else: sys.exit(f"échec {p['id']}")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', '-', '-ac', '1', '-ar', '44100', str(out)], input=mp3, check=True)
    (ep / 'voix' / f"{p['id']}.eleven").write_text(texte)
    print('ok', p['id'], v['perso'], flush=True)
