"""Écrit le script.json des épisodes 7 à 10 : python3 outils/saison_fin.py 7 [8 9 10]
(le « Précédemment… » est ajouté ensuite par outils/recap.py)"""
import json, sys
from pathlib import Path
V = lambda perso, texte, jeu, off=False: dict(perso=perso, texte=texte, jeu=jeu, **({'off': True} if off else {}))
A = lambda perso, expr, x, y, **k: dict(perso=perso, expr=expr, x=x, y=y, **k)
def G(id, decor, perso, expr, amb, texte, jeu, off=False, qui=None, **k):
    return dict(id=id, plan='gros', decor=decor, perso=perso, expr=expr, ambiance=amb, voix=V(qui or (perso if not off else 'RAYAN'), texte, jeu, off), **k)
S = lambda id, decor, amb, voix, cam, acteurs, **k: dict(id=id, plan='scene', decor=decor, ambiance=amb, voix=voix, cam=cam, acteurs=acteurs, **k)
H2 = [[[30, 140], [1050, 140], [1050, 880], [30, 980]], [[30, 1020], [1050, 920], [1050, 1880], [30, 1880]]]
H3 = [[[30, 140], [1050, 140], [1050, 680], [30, 780]], [[30, 820], [1050, 720], [1050, 1260], [30, 1300]], [[30, 1340], [1050, 1300], [1050, 1880], [30, 1880]]]
def C(poly, debut, decor, cam, acteurs, **k): return dict(poly=poly, debut=debut, scene=dict(decor=decor, cam=cam, acteurs=acteurs), **k)
P = lambda id, amb, voix, cases, **k: dict(id=id, plan='planche', ambiance=amb, voix=voix, cases=cases, **k)
TITRE = lambda id: dict(id=id, plan='titre', duree=3.2, ambiance='choc', sfx=[dict(nom='impact', a=.1)])
FIN = lambda id: dict(id=id, plan='fin', duree=4.5, ambiance='fin', sfx=[dict(nom='impact', a=0)])
IMPACT = lambda a=0: [dict(nom='impact', a=a)]
DEUX = [[0, 540, 1060, 1.15], [4.5, 540, 1020, 1.3]]

def ep07():
    return dict(serie='LE MANIPULATEUR', numero=7, titre='Le passé de Léa', suivant='Épisode 8 : L\'appât', rythme=1.18, plans=[
    S('p01', 'pont', 'tension', V('LEA', "Sylvie ? Il veut que tu arnaques la collègue de ta mère ?", '[shocked, angry]'), DEUX,
      [A('LEA', 'choc', 700, 1770, pose='brasOuverts', regard=-1), A('RAYAN', 'inquiet', 380, 1830, pose='mainsPoches', regard=1)]),
    G('p02', 'pont', 'RAYAN', 'inquiet', 'tension', "Avant vendredi. Sinon, je ne sais pas ce qu'il va me faire.", '[worried, quick]'),
    G('p02b', 'pont', 'LEA', 'sombre', 'menace', "Il teste ta loyauté. En te salissant les mains. C'est comme ça qu'il m'a eue, moi aussi.", '[cold, bitter]', cadrage='contre'),
    G('p02c', 'pont', 'RAYAN', 'sceptique', 'tension', "Toi ? Il t'a eue, toi aussi ?", '[surprised]'),
    TITRE('p03'),
    G('p04', 'pont', 'LEA', 'sourireTriste', 'calme', "Tu veux vraiment savoir ? Alors écoute bien.", '[quiet, sad]'),
    P('p05', 'calme', V('LEA', "J'avais dix-sept ans. Mes parents m'avaient mise dehors. Je dormais dans le métro.", '[quiet, memory]', True), [
        C(H2[0], 0, 'rue', [[0, 540, 1040, 1.3], [4, 540, 1020, 1.4]], [A('LEA', 'triste', 540, 1770, pose='teteBasse', sac=True)], dx=-1, nb=True),
        C(H2[1], 2.6, 'rue', [[0, 540, 1000, 2.2]], [A('LEA', 'fatigue', 540, 1790, pose='genoux')], dy=1, nb=True)]),
    P('p06', 'calme', V('LEA', "Un soir, un homme m'a offert un repas. Puis un toit. Puis un travail.", '[quiet, memory]', True), [
        C(H3[0], 0, 'rue', [[0, 560, 1040, 1.3]], [A('VICTOR', 'charme', 700, 1740, pose='presente', regard=-1), A('LEA', 'triste', 380, 1790, pose='teteBasse', regard=1)], dx=-1, nb=True),
        C(H3[1], 1.5, 'cuisineSol', [[0, 560, 1060, 1.4]], [A('LEA', 'sourireTriste', 540, 1790, pose='repos')], dx=1, nb=True),
        C(H3[2], 3.0, 'seminaire', [[0, 560, 1060, 1.4]], [A('VICTOR', 'joie', 680, 1740, pose='brasOuverts', regard=-1), A('LEA', 'joie', 400, 1790, regard=1)], dy=1, nb=True)]),
    P('p07', 'menace', V('VICTOR', "Tu n'es pas une arnaqueuse, Léa. Tu es une coach. Tu aides les gens à oser.", '[warm, persuasive, memory]', True), [
        C(H2[0], 0, 'seminaire', [[0, 540, 960, 2.3], [4, 540, 950, 2.5]], [A('VICTOR', 'charme', 540, 1740)], dx=-1, nb=True),
        C(H2[1], 2.8, 'seminaire', [[0, 540, 980, 2.4]], [A('LEA', 'ebloui', 540, 1770)], dy=1, nb=True, focus=True)]),
    G('p08', 'pont', 'LEA', 'sombre', 'menace', "Il ne mentait jamais sur les faits. Jamais. Il changeait juste le cadre autour.", '[cold, precise]'),
    P('p09', 'calme', V('LEA', "Un vieux monsieur a tout perdu à cause de moi. Et tu sais ce qu'il m'a écrit ? « Merci de m'avoir donné de l'espoir. »", '[sad, memory]', True), [
        C(H2[0], 0, 'seminaire', [[0, 560, 1050, 1.3]], [A('LEA', 'charme', 680, 1770, pose='presente', regard=-1), A('DURAND', 'excite', 380, 1780, regard=1)], dx=-1, nb=True),
        C(H2[1], 3.2, 'chambre', [[0, 540, 1000, 1.9], [3, 540, 980, 2.1]], [A('LEA', 'choc', 540, 1790, pose='regardeTel')], dy=1, nb=True, focus=True)]),
    G('p10', 'pont', 'RAYAN', 'choc', 'tension', "Il te remerciait… de l'avoir ruiné ?", '[shocked, quiet]'),
    G('p11', 'pont', 'LEA', 'determine', 'tension', "Ce soir-là, j'ai volé le carnet noir de Victor. Tous les noms. Tous les comptes. Et je suis partie.", '[determined, low]'),
    G('p12', 'pont', 'RAYAN', 'choc', 'choc', "Le carnet que Ferrand cherche… c'est toi qui l'as.", '[shocked, intense]', effet='focus', onomato='ドン', sfx=IMPACT(), pad=.8),
    G('p13', 'pont', 'LEA', 'persuasif', 'tension', "Ta mission, accepte-la. Va voir Sylvie. Mais présente-lui l'offre… dans le bon cadre.", '[conspiratorial]'),
    G('p13b', 'pont', 'RAYAN', 'sceptique', 'tension', "Le bon cadre ?", '[confused]'),
    G('p13c', 'pont', 'LEA', 'ruse', 'tension', "Victor dit : « doubler ». Toi, tu diras : « tout perdre ». Mêmes faits. Autre cadre.", '[sly, clearly]', cadrage='contre'),
    dict(id='p14', plan='technique', ambiance='calme', numero=7, nom='LE RECADRAGE', illustration='cadre', pad=1.4,
         points=["On ne change pas les faits. On change la façon de les présenter.", "« Une perte » devient « un investissement »… et la décision change.", "Se protéger : reformuler soi-même. « Concrètement, je risque quoi ? »"],
         voix=V('RAYAN', "Ça s'appelle le recadrage. On ne touche pas aux faits. On change juste le cadre autour… et la décision change avec.", '[calm, explanatory]', True)),
    S('p15', 'cuisineSol', 'famille', V('NADIA', "Rayan, voici Sylvie. Elle voulait rencontrer le génie de la famille !", '[warm, proud, teasing]'), [[0, 560, 1080, 1.05], [5, 560, 1040, 1.15]],
      [A('RAYAN', 'neutre', 300, 1810, pose='mainsPoches', regard=1), A('NADIA', 'joie', 560, 1790, pose='presente', regard=1), A('SYLVIE', 'joie', 820, 1790, pose='repos', regard=-1)]),
    G('p16', 'cuisine', 'INES', 'joie', 'famille', "C'est toi la dame qui a hérité ? Tu vas acheter une maison ?", '[cheerful, curious]', onomato='ワッ'),
    G('p16b', 'cuisine', 'SYLVIE', 'joie', 'famille', "Peut-être, ma puce ! Mais d'abord, je voulais l'avis de ton frère.", '[warm, amused]'),
    G('p17', 'cuisine', 'RAYAN', 'determine', 'tension', "Le dossier de Victor était dans mon sac. Je l'ai sorti… et j'ai tout dit. Mais à ma façon.", '[inner voice, tense]', True),
    S('p18', 'cuisineSol', 'tension', V('RAYAN', "On vous promet de doubler votre héritage. Mais si ça rate… vous perdez tout. Tout, d'un coup.", '[serious, slow]'), [[0, 560, 1080, 1.1], [5, 520, 1040, 1.3]],
      [A('RAYAN', 'sombre', 360, 1810, pose='presente', regard=1), A('SYLVIE', 'inquiet', 720, 1790, pose='mainsBouche', regard=-1)]),
    G('p19', 'cuisine', 'SYLVIE', 'inquiet', 'tension', "Tout ? Même ce que ma tante m'a laissé ?", '[worried, quiet]'),
    G('p20', 'cuisine', 'NADIA', 'sombre', 'tension', "Nous, on a tout perdu. Dix-huit mille euros, partis en une nuit.", '[bitter, slow, clearly]', cadrage='contre'),
    G('p21', 'cuisine', 'SYLVIE', 'determine', 'famille', "Alors c'est non. Je préfère dormir tranquille.", '[firm, relieved]', onomato='キッ'),
    S('p21b', 'cuisineSol', 'famille', V('RAYAN', "Pour la première fois, j'avais retourné ses armes contre lui.", '[warm, proud inner voice]', True), [[0, 560, 1080, 1.15], [4, 560, 1060, 1.25]],
      [A('RAYAN', 'joie', 380, 1810, pose='repos', regard=1, contacts=[dict(de=.3, a=9, vers='NADIA', ou='epaule', main='g')]), A('NADIA', 'joie', 660, 1790, pose='mainsBouche', regard=-1), A('INES', 'joie', 860, 1860, pose='saute', regard=-1)]),
    S('p22', 'seminaire', 'menace', V('VICTOR', "Alors, Rayan ? Notre chère Sylvie ?", '[smooth, expectant]'), [[0, 640, 1080, 1.05], [4, 700, 1020, 1.25]],
      [A('RAYAN', 'neutre', 360, 1800, pose='mainsPoches', regard=1), A('VICTOR', 'charme', 760, 1740, pose='mainsPoches', regard=-1), A('FERRAND', 'sombre', 980, 1790, pose='brasCroises', regard=-1)]),
    G('p23', 'seminaire', 'RAYAN', 'neutre', 'tension', "Elle réfléchit. Elle a besoin d'un peu de temps.", '[calm, lying]'),
    G('p23b', 'seminaire', 'FERRAND', 'sombre', 'menace', "Les gens qui réfléchissent… ne signent jamais.", '[cold, slow]', cadrage='contre'),
    G('p24', 'seminaire', 'VICTOR', 'ruse', 'menace', "Vendredi, Rayan. Pas un jour de plus.", '[soft, deadly]', effet='focus', onomato='ゴゴゴ'),
    S('p25', 'pont', 'tension', V('RAYAN', "Léa ? Tu es là ?", '[worried, calling]'), [[0, 540, 1060, 1.1], [4, 540, 1020, 1.3]],
      [A('RAYAN', 'inquiet', -120, 1830, pistes=[[0, 'course', [480, 1830], 420, 'brasOuverts']], regard=1)], sfx=[dict(nom='swish', a=0)]),
    S('p26', 'pont', 'menace', V('RAYAN', "Personne. Juste sa boucle d'oreille rouge, par terre. Elle ne l'enlevait jamais.", '[inner voice, scared]', True), [[0, 540, 1100, 1.3], [5, 540, 1150, 1.7]],
      [A('RAYAN', 'choc', 540, 1830, pose='genoux', regard=1)]),
    S('p27', 'pont', 'tension', V('RAYAN', "Allez, décroche… Décroche !", '[panicking, whisper]'), [[0, 540, 1040, 1.4], [3, 540, 1000, 1.7]],
      [A('RAYAN', 'inquiet', 540, 1830, pose='telephone')], sfx=[dict(nom='vibre', a=.3)]),
    G('p28', 'pont', 'RAYAN', 'choc', 'choc', "Le numéro que vous avez demandé n'est plus attribué.", '[robotic, neutral, flat]', True, qui='SYLVIE', sfx=[dict(nom='glitch', a=0)]),
    G('p29', 'pont', 'RAYAN', 'choc', 'choc', "Ils l'ont trouvée.", '[shocked, clearly]', effet='focus', onomato='ドン', sfx=IMPACT(), pad=1.0),
    S('p30', 'cuisineNuitSol', 'menace', V('NADIA', "Allô ?", '[tired, surprised]'), [[0, 560, 1060, 1.2], [3, 560, 1020, 1.4]],
      [A('NADIA', 'fatigue', 560, 1790, pose='telephone')], sfx=[dict(nom='vibre', a=0)]),
    G('p31', 'cuisineNuit', 'NADIA', 'neutre', 'menace', "Madame Benali ? Bonsoir. Je m'appelle Victor Sorel.", '[smooth, polite, phone]', True, qui='VICTOR'),
    G('p32', 'cuisineNuit', 'NADIA', 'inquiet', 'menace', "Comment vous avez eu mon numéro ?", '[worried]'),
    G('p33', 'cuisineNuit', 'NADIA', 'choc', 'menace', "Il faut qu'on parle de votre fils.", '[slow, soft, menacing]', True, qui='VICTOR', effet='focus', onomato='ゴゴゴ', final=True, pad=2.4),
    FIN('p34'),
    ])

EPISODES = {7: ep07}
if __name__ == '__main__':
    for n in sys.argv[1:]:
        s = EPISODES[int(n)](); d = Path(f'le_manipulateur/ep{int(n):02d}'); d.mkdir(parents=True, exist_ok=True)
        f = d / 'script.json'
        if f.exists():  # garde le récap déjà inséré
            old = json.load(open(f)); s['plans'] = [p for p in old['plans'] if p.get('recap')] + s['plans']
        json.dump(s, open(f, 'w'), ensure_ascii=False, indent=1); print(f, len(s['plans']), 'plans')
