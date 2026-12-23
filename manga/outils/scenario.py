"""Version lisible d'un scénario : python3 outils/scenario.py le_manipulateur/ep11 -> ep11/SCENARIO.md"""
import json, sys
from pathlib import Path
D = Path(sys.argv[1]); S = json.loads((D / 'script.json').read_text()); L = [f"# Le Manipulateur{' · saison ' + str(S['saison']) if 'saison' in S else ''} · épisode {S['numero']}", f"## {S['titre']}", '']
LIEU = dict(chambre="Chambre d'Inès", toit='Le toit', cuisine='Cuisine', studio='Studio de Maëlle', couloir='Devant la porte d\'Inès', cuisineNuit='Cuisine, la nuit', scene='Salle de spectacle du collège', bureau='Bureau de la principale', college='Devant le collège', couloirCollege='Couloir du collège', pont='Sous le pont', prison='Prison'); av = None
for p in S['plans']:
    l = LIEU.get(p.get('decor') or (p.get('scene') or {}).get('decor')); v = p.get('voix')
    if l and l != av: L += ['', f'### {l}', '']; av = l
    if p['plan'] == 'titre': L += ['', '**— TITRE —**', '']
    if p['plan'] == 'sms': L += [f"> 📱 **{p['expediteur']}** : " + p['message'].replace('\n', ' '), '']
    if p['plan'] == 'contacts': L += ['> 📱 Une par une, Inès efface ses contacts : ' + ', '.join(f'~~{n}~~' for n in p['noms']) + f". Il ne reste que **{p['reste']}**.", '']
    if p['plan'] == 'diplome': L += [f"> 📜 **{p['titre_']} : {p['nom']}** — délivré par : {p['par']} — directrice : **{p['directrice']}**", '']
    if p['plan'] == 'chaine': L += [f"> 📱 Chaîne de {p['compte']} : de {p['abonnes'][0]:,} à {p['abonnes'][1]:,} abonnés.".replace(',', ' '), *('> - ' + ' : '.join(a) for a in p['avis']), '']
    if p['plan'] == 'carte': L += [f"> 💌 *{p['titre']} ♥ — {' '.join(p['lignes'])} — {p['signature']}*", '']
    if p['plan'] == 'carnet': L += ['> 📓 ' + ' / '.join(p['lignes']), '']
    if p['plan'] == 'technique': L += [f"> 🎴 **Technique n°{p['numero']} : {p['nom']}**", *('> - ' + x for x in p['points']), '']
    if v: L += [f"**{v['perso'].capitalize().replace('Ines', 'Inès').replace('Maelle', 'Maëlle').replace('Lea', 'Léa')}**{' *(voix off)*' if v.get('off') else ''} : {v['texte']}", '']
L += ['', f"**À SUIVRE…** {S['suivant']}"]; (D / 'SCENARIO.md').write_text('\n'.join(L) + '\n'); print(D / 'SCENARIO.md')
