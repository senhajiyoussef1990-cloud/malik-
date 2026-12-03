"""Enregistre dans le compte ElevenLabs les voix choisies au casting -> voix_design/voix_choisies.json"""
import json, urllib.request
from pathlib import Path
D = Path(__file__).resolve().parent.parent / 'voix_design'
CHOIX = {'RAYAN': 1, 'VICTOR': 3, 'NADIA': 2, 'YANIS': 1, 'LEA': 2, 'DURAND': 1}
props = json.loads((D / 'propositions.json').read_text())
def api(url, corps):
    req = urllib.request.Request('https://api.elevenlabs.io' + url, data=json.dumps(corps).encode(), headers={'xi-api-key': 'proxy', 'Content-Type': 'application/json'})
    return json.loads(urllib.request.urlopen(req, timeout=120).read())
f = D / 'voix_choisies.json'; res = json.loads(f.read_text()) if f.exists() else {}
for nom, n in CHOIX.items():
    if nom in res: continue
    p = props[nom][n - 1]
    r = api('/v1/text-to-voice', {'voice_name': f'Le Manipulateur - {nom.title()}', 'voice_description': p['description'][:1000], 'generated_voice_id': p['generated_voice_id']})
    res[nom] = r['voice_id']; print(nom, r['voice_id']); f.write_text(json.dumps(res, indent=1))
if 'INES' not in res:
    r = api('/v1/voices/add/5cc99f2e87c019d658f24d98dc4f68b799b736d0754de390b874ffb3828c91de/x10MLxaAmShMYt7vs7pl', {'new_name': 'Le Manipulateur - Ines'})
    res['INES'] = r['voice_id']; print('INES', r['voice_id']); f.write_text(json.dumps(res, indent=1))
