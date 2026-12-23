"""Teaser de la saison 2, version anime : reprend le script et les voix de s2_teaser et les enrichit (rappel de la saison 1, Léa à l'image, montage rapide avant le titre).
usage : python3 outils/saison2_anime.py  ->  le_manipulateur/epS2/{script.json,voix,travail/episode.json}"""
import json, shutil, subprocess
from pathlib import Path
R = Path(__file__).resolve().parent.parent / 'le_manipulateur'; A, B = R / 's2_teaser', R / 'epS2'; (B / 'voix').mkdir(parents=True, exist_ok=True)
S = json.loads((A / 'script.json').read_text()); P = {p['id']: p for p in S['plans']}
for f in (A / 'voix').glob('*.wav'):
    if f.stem != 't06': shutil.copy(f, B / 'voix' / f.name)
for nom, a, b in (('t06', 0, 1.05), ('t06b', 1.15, 4.8)):   # « Celle de Lyon. » sur le carnet, la suite sur le visage de Léa
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(a), '-to', str(b), '-i', A / 'voix/t06.wav', B / 'voix' / f'{nom}.wav'], check=True)
P['t01'].update(coupes=[1.45, 2.53], sfx=[], mouv=[None, None, [1.0, 1.04, .5, .5, .3, .3]])
P['t02'].update(fondImage='t01b', basCom=1335)
P['t06']['voix']['texte'] = 'Celle de Lyon.'; P['t06'].update(avant=1.55, pad=1.5, onomato_a=2.3)
P['t07'].update(coupes=[2.2, 4.85], decor='prison')
P['t10']['cases'][2]['scene'].update(decor='chambre', acteurs=[dict(perso='INES', expr='ebloui', x=540, y=1810)])
P['t10']['cases'][1]['fy'] = .5; P['t10']['cases'][2]['fy'] = .62
P['t11'].update(ambiance='toile')
neufs = {
 't01': dict(id='t01b', plan='scene', decor='chambre', ambiance='toile', duree=3.1, sfx=[dict(nom='vibre', a=.15), dict(nom='glitch', a=1.7)], acteurs=[dict(perso='INES', expr='ebloui', x=540, y=1860)]),
 't06': dict(id='t06b', plan='gros', decor='pont', perso='LEA', expr='sombre', ambiance='menace', voix=dict(perso='LEA', texte='Elle ne vole pas ton argent, Rayan. Elle vole ta place.', jeu='[low, serious, warning]')),
 't10': [dict(id='t10b', plan='gros', decor='studio', perso='RAYAN', expr='determine', ambiance='tension', duree=1.7, effet='focus', sfx=[dict(nom='impact', a=0)]),
         dict(id='t10c', plan='scene', decor='rue', ambiance='tension', duree=3.6, effet='vitesse', coupes=[.8, 1.6], sfx=[dict(nom='swish', a=0), dict(nom='swish', a=.75), dict(nom='swish', a=1.55)], acteurs=[dict(perso='NADIA', expr='triste', x=540, y=1860)])]}
L = []
for p in S['plans']:
    L.append(p); n = neufs.get(p['id'], []); L += n if isinstance(n, list) else [n]
S['plans'] = L; (B / 'script.json').write_text(json.dumps(S, ensure_ascii=False, indent=1))
subprocess.run(['python3', Path(__file__).parent / 'preparer.py', B], check=True)
