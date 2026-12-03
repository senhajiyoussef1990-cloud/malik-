"""Insère le « Précédemment… » au début d'un épisode : python3 outils/recap.py le_manipulateur/ep03"""
import json, sys
from pathlib import Path
V = lambda texte, jeu='[calm, quick, narrating]': dict(perso='RAYAN', texte=texte, jeu=jeu, off=True)
A = lambda perso, expr, x, y, **k: dict(perso=perso, expr=expr, x=x, y=y, **k)
H3 = [[[30, 180], [1050, 180], [1050, 700], [30, 800]], [[30, 840], [1050, 740], [1050, 1260], [30, 1300]], [[30, 1340], [1050, 1300], [1050, 1880], [30, 1880]]]
H2 = [[[30, 180], [1050, 180], [1050, 980], [30, 1080]], [[30, 1120], [1050, 1020], [1050, 1880], [30, 1880]]]
def case(poly, debut, decor, cam, acteurs, **k): return dict(poly=poly, debut=debut, scene=dict(decor=decor, cam=cam, acteurs=acteurs), **k)
def planche(id, voix, cases, **k): return dict(id=id, plan='planche', ambiance='tension', recap=True, pad=2.6, voix=voix, cases=cases, **k)
RECAPS = {
 2: [planche('r01', V("Mon meilleur ami m'a emmené à un séminaire. Victor m'a promis de doubler l'argent de ma mère."), [
        case(H3[0], 0, 'rue', [[0, 540, 1000, 1.35]], [A('YANIS', 'persuasif', 650, 1810, pose='presente', regard=-1), A('RAYAN', 'sceptique', 330, 1790, pose='brasCroises', regard=1)], dx=-1),
        case(H3[1], 1.4, 'seminaire', [[0, 540, 1000, 1.5], [3, 540, 980, 1.65]], [A('VICTOR', 'charme', 540, 1720, pose='brasOuverts')], dx=1),
        case(H3[2], 3.0, 'seminaire', [[0, 560, 1040, 1.6]], [A('RAYAN', 'ebloui', 540, 1790, pose='signe')], dy=1)]),
     planche('r02', V("Dix-huit mille euros. Envolés. Et puis ce message : « Tu veux savoir comment il t'a eu ? »", '[bitter, quick]'), [
        case(H2[0], 0, 'cuisineNuitSol', [[0, 560, 1080, 1.3]], [A('NADIA', 'triste', 620, 1790, pose='mainsBouche'), A('RAYAN', 'honte', 380, 1810, pose='teteBasse', regard=1)], dx=-1),
        case(H2[1], 2.2, 'chambre', [[0, 540, 1040, 1.5], [3, 540, 1000, 1.7]], [A('RAYAN', 'choc', 540, 1810, pose='regardeTel')], dy=1, focus=True)])],
 3: [planche('r01', V("Sous le pont, j'ai rencontré Léa. Elle a travaillé pour Victor. Elle m'a montré comment il m'avait eu."), [
        case(H3[0], 0, 'pont', [[0, 420, 1000, 1.35]], [A('LEA', 'neutre', 300, 1760, pose='brasCroises', regard=1), A('RAYAN', 'choc', 640, 1830, pose='sursaut', regard=-1)], dx=-1),
        case(H3[1], 1.5, 'seminaire', [[0, 560, 1050, 1.45]], [A('LEA', 'charme', 640, 1760, pose='presente', regard=-1), A('DURAND', 'excite', 360, 1780, regard=1)], dx=1, nb=True),
        case(H3[2], 3.0, 'pont', [[0, 540, 1000, 2.2]], [A('LEA', 'ruse', 540, 1770, pose='indexLeve')], dy=1)]),
     planche('r02', V("Et là, elle m'a montré une photo. Yanis… avec Victor.", '[low, tense]'), [
        case(H2[0], 0, 'seminaire', [[0, 560, 1050, 1.25]], [A('VICTOR', 'charme', 700, 1720, regard=-1, contacts=[dict(de=0, a=9, vers='YANIS', ou='epaule', main='g')]), A('YANIS', 'joie', 430, 1760, pose='indexLeve', regard=1)], dx=-1),
        case(H2[1], 2.0, 'pont', [[0, 540, 980, 2.6]], [A('RAYAN', 'choc', 540, 1830)], dy=1, focus=True, onomato='ドン')])],
 4: [planche('r01', V("Premier test de Léa : la réciprocité. Je donne à Yanis… et il m'offre l'adresse de la soirée du Cercle."), [
        case(H3[0], 0, 'pont', [[0, 600, 1000, 1.4]], [A('LEA', 'persuasif', 640, 1770, pose='indexLeve', regard=-1), A('RAYAN', 'neutre', 400, 1830, pose='mainsPoches', regard=1)], dx=-1),
        case(H3[1], 1.6, 'rue', [[0, 540, 1050, 1.35]], [A('RAYAN', 'joie', 380, 1820, pose='presente', regard=1), A('YANIS', 'joie', 700, 1810, pose='presente', regard=-1)], dx=1),
        case(H3[2], 3.2, 'rue', [[0, 640, 1000, 2.2]], [A('YANIS', 'excite', 640, 1810, pose='indexLeve', regard=-1)], dy=1)]),
     planche('r02', V("Mais devant le collège de ma sœur, Yanis distribuait les invitations. Même à ma mère.", '[tense, quick]'), [
        case(H2[0], 0, 'college', [[0, 640, 1060, 1.2]], [A('DURAND', 'joie', 420, 1830, pose='presente', regard=1), A('YANIS', 'charme', 780, 1820, pose='presente', regard=-1)], dx=-1),
        case(H2[1], 2.2, 'college', [[0, 560, 1000, 2.4]], [A('RAYAN', 'choc', 540, 1840)], dy=1, focus=True, onomato='ゴゴゴ')])],
 5: [planche('r01', V("Yanis défend Victor, même face aux preuves. C'est la dissonance cognitive."), [
        case(H3[0], 0, 'toit', [[0, 520, 1050, 1.3]], [A('RAYAN', 'determine', 380, 1810, pose='brasOuverts', regard=1), A('YANIS', 'sombre', 700, 1800, pose='poingsSerres', regard=-1)], dx=-1),
        case(H3[1], 1.5, 'toit', [[0, 600, 1000, 2.2]], [A('YANIS', 'persuasif', 600, 1800, pose='brasCroises')], dx=1),
        case(H3[2], 3.0, 'pont', [[0, 600, 1060, 1.4]], [A('LEA', 'ruse', 640, 1770, pose='indexLeve', regard=-1), A('RAYAN', 'inquiet', 400, 1830, regard=1)], dy=1)]),
     planche('r02', V("Alors je suis allé à la soirée du Cercle. Et Victor connaissait mon prénom.", '[tense, quick]'), [
        case(H2[0], 0, 'seminaire', [[0, 640, 1060, 1.15]], [A('RAYAN', 'inquiet', 420, 1800, pose='sursaut', regard=1), A('VICTOR', 'charme', 860, 1740, pose='mainsPoches', regard=-1)], dx=-1),
        case(H2[1], 2.0, 'seminaire', [[0, 540, 960, 2.4]], [A('VICTOR', 'ruse', 540, 1740)], dy=1, focus=True, onomato='ゴゴゴ')])],
 6: [planche('r01', V("Victor m'a proposé d'entrer dans son cercle. Cinq mille euros… puis cinq cents. L'ancrage."), [
        case(H3[0], 0, 'seminaire', [[0, 560, 1050, 1.3]], [A('VICTOR', 'charme', 680, 1740, pose='presente', regard=-1), A('RAYAN', 'sceptique', 400, 1800, regard=1)], dx=-1),
        case(H3[1], 1.6, 'seminaire', [[0, 540, 960, 2.4]], [A('VICTOR', 'persuasif', 540, 1740, pose='indexLeve')], dx=1),
        case(H3[2], 3.2, 'seminaire', [[0, 540, 980, 2.4]], [A('RAYAN', 'ebloui', 540, 1800)], dy=1)]),
     planche('r02', V("Mais en sortant, son bras droit a pris mon téléphone. Et il a vu le nom de Léa.", '[tense, quick]'), [
        case(H2[0], 0, 'seminaire', [[0, 560, 1060, 1.3]], [A('FERRAND', 'sombre', 680, 1790, pose='regardeTel', regard=-1), A('RAYAN', 'inquiet', 400, 1800, regard=1)], dx=-1),
        case(H2[1], 2.0, 'seminaire', [[0, 540, 980, 2.4]], [A('FERRAND', 'ruse', 540, 1790)], dy=1, focus=True, onomato='ゴゴゴ')])],
 7: [planche('r01', V("Pour sauver ma peau, j'ai fait semblant de rejoindre Victor. J'ai signé. Et Léa m'a donné un téléphone secret."), [
        case(H3[0], 0, 'seminaire', [[0, 480, 1000, 1.6]], [A('RAYAN', 'sombre', 420, 1800, pose='signe', regard=1)], dx=-1),
        case(H3[1], 1.6, 'seminaire', [[0, 540, 980, 2.4]], [A('FERRAND', 'ruse', 540, 1790)], dx=1),
        case(H3[2], 3.2, 'pont', [[0, 540, 1050, 1.3]], [A('LEA', 'neutre', 680, 1770, pose='presente', regard=-1), A('RAYAN', 'determine', 380, 1830, pose='presente', regard=1)], dy=1)]),
     planche('r02', V("Puis Victor m'a donné une mission : faire signer Sylvie, la collègue de ma mère. Avant vendredi.", '[tense, quick]'), [
        case(H2[0], 0, 'cuisineSol', [[0, 560, 1080, 1.3]], [A('NADIA', 'joie', 620, 1790, pose='mainsHanches', regard=-1), A('RAYAN', 'neutre', 380, 1810, regard=1)], dx=-1),
        case(H2[1], 2.2, 'seminaire', [[0, 540, 960, 2.4]], [A('VICTOR', 'ruse', 540, 1740)], dy=1, focus=True, onomato='ゴゴゴ')])],
 8: [planche('r01', V("Léa m'a raconté son passé. Victor ne mentait jamais sur les faits : il changeait le cadre. Alors j'ai recadré à mon tour."), [
        case(H3[0], 0, 'seminaire', [[0, 540, 960, 2.3]], [A('VICTOR', 'charme', 540, 1740)], dx=-1, nb=True),
        case(H3[1], 1.6, 'pont', [[0, 540, 1000, 2.2]], [A('LEA', 'ruse', 540, 1770, pose='indexLeve')], dx=1),
        case(H3[2], 3.2, 'cuisineSol', [[0, 560, 1080, 1.2]], [A('RAYAN', 'sombre', 360, 1810, pose='presente', regard=1), A('SYLVIE', 'determine', 720, 1790, regard=-1)], dy=1)]),
     planche('r02', V("Sylvie a dit non. Mais le lendemain, Léa avait disparu. Et Victor a appelé ma mère.", '[tense, quick]'), [
        case(H2[0], 0, 'pont', [[0, 540, 1100, 1.4]], [A('RAYAN', 'choc', 540, 1830, pose='genoux')], dx=-1),
        case(H2[1], 2.2, 'cuisineNuitSol', [[0, 560, 1000, 2.2]], [A('NADIA', 'choc', 560, 1790, pose='telephone')], dy=1, focus=True, onomato='ゴゴゴ')])],
 9: [planche('r01', V("Léa était vivante. J'ai tendu un piège à Victor : le carnet, samedi, à son gala. Sa dernière chance."), [
        case(H3[0], 0, 'chambre', [[0, 540, 1000, 1.9]], [A('RAYAN', 'sourireTriste', 540, 1810, pose='regardeTel')], dx=-1),
        case(H3[1], 1.6, 'seminaire', [[0, 600, 1060, 1.25]], [A('RAYAN', 'determine', 380, 1800, pose='presente', regard=1), A('VICTOR', 'sceptique', 720, 1740, pose='brasCroises', regard=-1)], dx=1),
        case(H3[2], 3.2, 'toit', [[0, 540, 1060, 1.25]], [A('RAYAN', 'joie', 400, 1810, regard=1), A('YANIS', 'sourireTriste', 680, 1800, pose='presente', regard=-1)], dy=1)]),
     planche('r02', V("Yanis était revenu de notre côté. Du moins, c'est ce que je croyais.", '[tense, quick]'), [
        case(H2[0], 0, 'seminaire', [[0, 640, 1060, 1.2]], [A('YANIS', 'sombre', 420, 1800, regard=1), A('VICTOR', 'neutre', 780, 1740, pose='brasCroises', regard=-1)], dx=-1),
        case(H2[1], 2.0, 'seminaire', [[0, 540, 960, 2.4]], [A('VICTOR', 'charme', 540, 1740)], dy=1, focus=True, onomato='ゴゴゴ')])],
 10: [planche('r01', V("Au gala de Victor, tout devait se jouer. Mais le micro a été coupé. Et Ferrand tenait ma mère."), [
        case(H3[0], 0, 'seminaire', [[0, 540, 960, 1.2]], [A('VICTOR', 'joie', 540, 1740, pose='brasOuverts')], dx=-1),
        case(H3[1], 1.6, 'seminaire', [[0, 540, 980, 2.3]], [A('RAYAN', 'choc', 540, 1800)], dx=1, focus=True),
        case(H3[2], 3.0, 'seminaire', [[0, 600, 1060, 1.3]], [A('NADIA', 'inquiet', 480, 1790, pose='mainsBouche', regard=-1), A('FERRAND', 'ruse', 680, 1790, regard=-1, contacts=[dict(de=0, a=9, vers='NADIA', ou='epaule', main='d')])], dy=1)]),
     planche('r02', V("Puis Yanis nous a trahis. Et Victor m'a dit : « C'est moi qui t'ai choisi. »", '[tense, quick]'), [
        case(H2[0], 0, 'seminaire', [[0, 540, 980, 2.4]], [A('YANIS', 'sombre', 540, 1800)], dx=-1, onomato='ドン'),
        case(H2[1], 2.0, 'seminaire', [[0, 540, 960, 2.4]], [A('VICTOR', 'ruse', 540, 1740)], dy=1, focus=True, onomato='ゴゴゴ')])],
}
ep = Path(sys.argv[1]); f = ep / 'script.json'; d = json.loads(f.read_text())
n = d['numero']
d['plans'] = [p for p in d['plans'] if not p.get('recap')]
if n in RECAPS:
    rec = RECAPS[n]; rec[0]['sfx'] = [dict(nom='glitch', a=0)]
    d['plans'] = rec + d['plans']
f.write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(f"recap ep{n}: {len(RECAPS.get(n, []))} planches")
