"""essais.py fichier.txt : plusieurs graines par dessin, tracées d'un seul coup. Lignes : JNN n cle PERSO CADRAGE | texte @LIEU  -> anime/epESSAI/images/JNN-cle-lettre-i.jpg"""
import json, os, re, subprocess, sys
from prompts30 import CAD, LIEU
J = []
for q, l in enumerate(open(sys.argv[1])):
    l = l.strip()
    if not l: continue
    e, n, cle, k, cad, txt, lieu = re.fullmatch(r'(\S+) (\d) (\S+) (\S+) (\S+) \| (.+) @(\w+)', l).groups()
    if k != '-' and cad not in ('BK', 'CU') and not re.search(r'mouth|lips|teeth', txt): txt += ', closed mouth'
    for i in range(int(n)): J.append(dict(cle=f'{e}-{cle}-{chr(97 + q % 26)}{i + 1}', perso='' if k == '-' else k, action=', '.join(x for x in (CAD[cad], txt) if x), decor=LIEU[lieu], w=768, h=1344, graine=9300 + q * 10 + i))
os.makedirs('../epESSAI/images', exist_ok=True); json.dump(J, open('../epESSAI/images.json', 'w'), indent=0, ensure_ascii=False); print(len(J), 'essais')
