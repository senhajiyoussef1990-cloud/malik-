"""Corrige les fautes de la transcription automatique dans les mots horodatés (sous-titres). Peut être relancé sans danger."""
import json, os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
C = {'ep01_les_immortels': {'s0_01': {9: ('coup', 'cou')}, 's2_00': {56: ('Il', 'Ils'), 58: ('regarde.', 'regardent.')}, 's2_02': {44: ('tonnellet.', 'tonnelet.')}, 's1_04': {7: ('Ces', 'Ses'), 9: ("d'adultes", "d'adulte")}, 's1_05': {1: ('immortel,', 'immortelle,')}, 'sconclusion_03': {27: ('que', "qu'eux…")}},
     'ep02_les_arnaqueurs': {'s5_06': {27: ('tout', 'tous')}, 's4_05': {4: ('est', 'y'), 5: ('également', 'gagne')}, 's2_03': {11: ('même', 'mêmes'), 12: ('tache.', 'taches.')}, 's1_00': {21: ("l'ennemi", "l'ennemie"), 22: ('public', 'publique')}, 's1_01': {12: ('rochers,', 'rocher,')}, 's1_04': {6: ('public.', 'le public.')}, 's1_06': {16: ('sol.', 'sole.')}}}
for ep, L in C.items():
    f = B + ep + '/voix/repliques.json'; M = json.load(open(f)); n = 0
    for k, W in L.items():
        for i, (a, b) in W.items():
            m = M[k]['mots'][i]; assert m[2] in (a, b), (k, i, m); n += m[2] != b; m[2] = b
    for e in M.values():
        for m in e['mots']:
            if 'Kevin' in m[2]: m[2] = m[2].replace('Kevin', 'Kévin'); n += 1
    json.dump(M, open(f, 'w'), ensure_ascii=False, indent=1); print(ep, n, 'corrections')
