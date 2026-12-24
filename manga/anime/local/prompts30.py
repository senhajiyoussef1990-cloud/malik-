"""prompts30.py : images_30jours.txt -> surcharge_epJNN.json (épisodes 2 à 30), puis plans.py les transforme en liste de dessins"""
import json, re, subprocess, sys
F = 'facing viewer, centered'
CAD = {'PO': f'portrait, head and shoulders, {F}', 'FA': f'portrait, face, {F}, full face visible', 'UP': f'upper body, {F}', 'TQ': 'upper body, three-quarter view, face visible', 'CU': f'extreme close-up, eyes, {F}',
       'BK': 'from behind, upper body', 'LI': 'portrait, face, lying in bed, head on pillow', 'xx': ''}
B = ', blurry background'
LIEU = {'CL': 'high school classroom, school desks, windows, daylight' + B, 'TB': 'high school classroom, green chalkboard behind, daylight', 'CO': 'high school hallway, lockers, windows, daylight' + B, 'LY': 'in front of a high school building, trees, morning light' + B,
        'CLW': 'high school classroom, windows, daylight', 'CD': 'high school hallway, lockers, dark, dim light' + B, 'CD2': 'high school classroom, dark, dim light, backlighting' + B, 'DESK': 'school desk, daylight',
        'CH': 'teenage bedroom, indoors, night, dark, blue moonlight through window' + B, 'CHJ': 'teenage bedroom, indoors, morning light through window' + B, 'WALL': 'bedroom wall covered with photos and red strings, indoors, night, desk lamp light' + B,
        'RT': 'school rooftop, chain-link fence, orange sunset sky' + B, 'TN': 'school rooftop, chain-link fence, night sky, city lights' + B, 'RJ': 'school rooftop, chain-link fence, blue sky, daylight' + B, 'KN': 'small apartment kitchen, indoors, night, warm lamp light' + B,
        'RU': 'european city street, evening, street lights' + B, 'GY': 'high school gymnasium, indoors, wooden floor, windows, daylight' + B, 'GN': 'basketball court, basketball hoop, dark empty gymnasium, indoors, night, moonlight through high windows',
        'GF': 'school gymnasium party, string lights, colorful party lights, night' + B, 'GC': 'school gymnasium, high balcony, string lights, night, dramatic light' + B, 'GYV': 'basketball court, basketball hoop, high school gymnasium, wooden floor, daylight', 'NUIT': 'night sky, trees, moonlight', 'CHV': 'teenage bedroom, night, dark', 'COV': 'high school hallway, lockers, windows, daylight', 'LYV': 'in front of a high school building, trees, daylight',
        'CAN': 'high school cafeteria, tables, windows, daylight' + B, 'PROF': 'school teachers room, desks, shelves with folders, lockers, daylight' + B, 'BU': 'school principal office, bookshelves, window, daylight' + B, 'CHL': 'teenage bedroom, indoors, night, warm desk lamp light' + B, 'GNV': 'basketball court, basketball hoop, dark gymnasium, night, dramatic backlight', 'GCV': 'gymnasium, string lights, night, dramatic light',
        'FETE': 'school gymnasium, night', 'LYS': 'in front of a high school building, blue sky, bright sunlight' + B, 'PAPIER': 'white paper, pencil texture', 'NOIR': 'black background, dark shadows', 'BAL': 'indoors, sunlight, depth of field' + B, 'BALN': 'indoors, night, string lights, dramatic light, depth of field' + B}
E = {}; ep = None
for l in open('images_30jours.txt'):
    l = l.strip()
    if l.startswith('## '): ep = l[3:].strip(); E[ep] = {}; continue
    if not l or l[0] == '#': continue
    m = re.fullmatch(r'(\S+) (\S+) (\S+) \| (.+) @(\w+)', l); assert m, l
    cle, k, cad, txt, lieu = m.groups(); o = dict(perso='' if k == '-' else k)
    if q := re.search(r' (\d+)x(\d+)', txt): o['w'], o['h'] = int(q[1]), int(q[2]); txt = txt.replace(q[0], '')
    if q := re.search(r' g=(\d+)', txt): o['graine'] = int(q[1]); txt = txt.replace(q[0], '')
    if k != '-' and cad not in ('BK', 'CU') and not re.search(r'mouth|lips|teeth', txt): txt += ', closed mouth'
    assert cle not in E[ep], (ep, cle); o.update(action=', '.join(x for x in (CAD[cad], txt) if x), decor=LIEU[lieu]); E[ep][cle] = o
if __name__ == '__main__':
    n = 0
    for ep in sys.argv[1:] or E:
        json.dump(E[ep], open(f'surcharge_epJ{ep}.json', 'w'), indent=0, ensure_ascii=False); from plans import construit, DECOR
        J = construit(f'J{ep}'); oubli = [j['cle'] for j in J if j['cle'] not in E[ep]]; n += len(J); print(ep, len(J), 'images', '| sans description :' if oubli else '', *oubli)
    print('total', n)
