"""ajoute_scenes.py EP063 fichier.js : place les scènes des phrases ajoutées juste avant la scène finale (ré-exécutable).
1re ligne du fichier « R:mots rouges|G:mots verts », 2e ligne « Q:[[n° de phrase ajoutée, repère, mot], …] »."""
import json, re, sys
E, f = sys.argv[1:3]; L = open(f, encoding='utf-8').read().split('\n'); R, G = L[0].split('|'); Q = json.loads(L[1][2:]); corps = '\n'.join(L[2:]).strip('\n')
p = f'{E}/scenes.js'; T = open(p, encoding='utf-8').read(); T = re.sub(r'// >>> ajouts\n.*?// <<< ajouts\n', '', T, flags=re.S)
m = re.search(r'(?m)^// \d+\. fin\n', T); T = T[:m.start()]+'// >>> ajouts\n'+corps+'\n// <<< ajouts\n'+T[m.start():]
import os
deja = re.search(r'fonds3\(\[(.*?)\]', T).group(1); noms_f = sorted({x for x in re.findall(r"'([a-z]+)'", corps) if os.path.exists(f'fonds/{x}.jpg') and f"'{x}'" not in deja})
mots = lambda s: json.dumps(s[2:].split(), ensure_ascii=False)
T = T.replace('const SCENES=[', f'// >>> ajouts\n{mots(R)}.forEach(w=>RED_W.add(w));{mots(G)}.forEach(w=>GREEN_W.add(w));{f"fonds3({json.dumps(noms_f)});" if noms_f else ''}\n// <<< ajouts\nconst SCENES=[', 1); open(p, 'w', encoding='utf-8').write(T)
k = json.load(open(f'{E}/kit.json')); n = len(k['scenes']); a = len(re.findall(r'(?m)^// (?!>>>|<<<|\d+\.)', corps)); i0 = n-1-a
c = json.load(open(f'{E}/cues.json')); noms = {x[1] for x in Q}
json.dump([x for x in c if x[1] not in noms]+[[i0+j, nom, mot] for j, nom, mot in Q], open(f'{E}/cues.json', 'w'), ensure_ascii=False); print(E, n, 'scènes dont', a, 'ajoutées')
