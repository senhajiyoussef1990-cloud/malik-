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

def ep08():
    return dict(serie='LE MANIPULATEUR', numero=8, titre="L'appât", suivant='Épisode 9 : Le Cercle', rythme=1.18, plans=[
    S('p01', 'cuisineNuitSol', 'menace', V('NADIA', "Il m'a invitée à son gala, samedi. Toi et moi. Il dit que tu es son meilleur élève.", '[shaken, quiet]'), [[0, 560, 1080, 1.1], [4.5, 560, 1040, 1.25]],
      [A('NADIA', 'inquiet', 680, 1790, pose='mainsBouche', regard=-1), A('RAYAN', 'choc', 380, 1810, pose='sursaut', regard=1)]),
    G('p02', 'cuisineNuit', 'RAYAN', 'choc', 'tension', "Maman, tu n'iras pas. Jamais.", '[firm, scared]'),
    G('p02b', 'cuisineNuit', 'NADIA', 'determine', 'menace', "Il sait où on habite, Rayan. Il sait où Inès va à l'école.", '[low, scared, firm]', cadrage='contre'),
    G('p02c', 'cuisineNuit', 'INES', 'inquiet', 'calme', "Maman ? Pourquoi tu pleures ?", '[worried child, clearly]'),
    G('p02d', 'cuisineNuit', 'NADIA', 'sourireTriste', 'calme', "Ce n'est rien, ma puce. Retourne dormir.", '[soft, hiding tears]'),
    G('p02e', 'cuisineNuit', 'RAYAN', 'sombre', 'menace', "Victor ne menaçait jamais. Il laissait juste les autres comprendre.", '[inner voice, cold]', True),
    TITRE('p03'),
    dict(id='p04', plan='sms', ambiance='tension', duree=5.6, heure='02:13', date='mercredi 11 décembre', expediteur='Numéro inconnu',
         sfx=[dict(nom='vibre', a=.6), dict(nom='vibre', a=1.4)], message="Je suis en sécurité.\nFerrand a failli m'avoir.\nLe carnet est caché.\nNe me cherche pas.", signature='— L.'),
    G('p05', 'chambre', 'RAYAN', 'sourireTriste', 'calme', "Elle était vivante. Et Ferrand, lui, était reparti les mains vides.", '[relieved inner voice]', True),
    G('p06', 'chambre', 'RAYAN', 'determine', 'tension', "Ils veulent le carnet ? Alors on va leur donner une raison de venir le chercher.", '[determined, low]', effet='focus'),
    S('p07', 'chambre', 'tension', V('RAYAN', "Victor m'avait appris une chose. On ne court jamais aussi vite que vers ce qui va disparaître.", '[inner voice, calm]', True), [[0, 540, 1060, 1.1], [5, 540, 1020, 1.25]],
      [A('RAYAN', 'ruse', 540, 1810, pose='regardeTel', regard=1)]),
    S('p08', 'seminaire', 'menace', V('RAYAN', "Léa va vendre le carnet. À un journaliste. Dimanche matin.", '[calm, confident]'), [[0, 640, 1080, 1.05], [4, 700, 1020, 1.25]],
      [A('RAYAN', 'determine', 360, 1800, pose='presente', regard=1), A('VICTOR', 'sceptique', 760, 1740, pose='brasCroises', regard=-1), A('FERRAND', 'sombre', 980, 1790, pose='brasCroises', regard=-1)]),
    G('p09', 'seminaire', 'VICTOR', 'sceptique', 'menace', "Et comment tu sais ça, toi ?", '[cold, testing]'),
    G('p10', 'seminaire', 'RAYAN', 'neutre', 'tension', "Elle me fait confiance. Et après dimanche, elle quitte le pays. Pour toujours.", '[calm, convincing]'),
    G('p10b', 'seminaire', 'RAYAN', 'determine', 'tension', "Samedi soir, elle sera seule. C'est votre seule chance. Après, c'est fini.", '[urgent, convincing]'),
    G('p11', 'seminaire', 'FERRAND', 'sombre', 'menace', "Patron. C'est un piège. Ça se voit à des kilomètres.", '[cold, warning]', cadrage='contre'),
    G('p12', 'seminaire', 'VICTOR', 'ruse', 'menace', "Peut-être… Mais un carnet comme celui-là, on ne le laisse pas filer.", '[slow, greedy]', effet='focus', onomato='ゴゴゴ'),
    G('p12b', 'seminaire', 'VICTOR', 'ruse', 'choc', "Et ce sera où, samedi ?", '[quiet, hungry, clearly]', sfx=IMPACT(.2), pad=.8),
    G('p12c', 'seminaire', 'RAYAN', 'neutre', 'tension', "Au gala. Elle viendra me donner le carnet… pendant votre discours.", '[calm, precise]'),
    G('p12d', 'seminaire', 'FERRAND', 'ruse', 'menace', "Alors je m'occuperai de la petite. Personnellement.", '[cold, cruel smile]', cadrage='contre'),
    G('p13', 'seminaire', 'RAYAN', 'ruse', 'tension', "Il avait mordu. Avec ses propres armes.", '[inner voice, triumphant whisper]', True, onomato='キッ'),
    dict(id='p14', plan='technique', ambiance='calme', numero=8, nom='LA RARETÉ', illustration='sablier', pad=1.4,
         points=["Ce qui est rare, ou va disparaître, paraît plus précieux.", "Un délai court empêche de réfléchir : « dernière chance », « plus que 1 »…", "Se protéger : une vraie bonne affaire existera encore demain."],
         voix=V('RAYAN', "Ça s'appelle la rareté. Ce qui va disparaître devient précieux. Et quand le temps presse… on arrête de réfléchir.", '[calm, explanatory]', True)),
    S('p15', 'toit', 'calme', V('YANIS', "Qu'est-ce que tu veux, Rayan ?", '[cold, tired]'), [[0, 540, 1060, 1.1], [4, 560, 1020, 1.25]],
      [A('YANIS', 'sombre', 700, 1800, pose='brasCroises', regard=-1), A('RAYAN', 'neutre', -120, 1810, pistes=[[0, 'marche', [380, 1810], 260, 'mainsPoches']], regard=1)]),
    G('p16', 'toit', 'RAYAN', 'determine', 'tension', "Samedi, au gala, c'est toi qui t'occupes de la régie. Le son. L'écran géant.", '[serious]'),
    G('p16b', 'toit', 'YANIS', 'sceptique', 'tension', "Et alors ? Tu veux que je trahisse le patron ?", '[defensive]'),
    G('p17', 'toit', 'RAYAN', 'sombre', 'tension', "Je ne veux rien. Lis juste ça. C'est une page du carnet de Victor.", '[quiet, serious]'),
    dict(id='p18', plan='carnet', ambiance='menace', titre='Recrues — automne', entoure=3, onomato='ドン', pad=1.0,
         lignes=["Nadia B. — 18 000 € — encaissé.", "Rayan B. — en colère. À garder.", "Yanis D. — 19 ans — naïf, fidèle.", "Utile jusqu'à l'été. Puis : à jeter."],
         voix=V('YANIS', "Yanis D. Dix-neuf ans. Naïf, fidèle. Utile jusqu'à l'été… Puis : à jeter.", '[reading slowly, voice breaking]', True)),
    G('p19', 'toit', 'YANIS', 'triste', 'calme', "Il m'appelait son fils. Il disait que j'étais de la famille.", '[broken, quiet]'),
    G('p19b', 'toit', 'YANIS', 'honte', 'calme', "Et moi, je t'ai traité de jaloux. Devant tout le monde.", '[ashamed, quiet]'),
    G('p20', 'toit', 'YANIS', 'determine', 'tension', "Un truc à jeter. Comme un vieux téléphone.", '[bitter, slow, clearly]', effet='focus'),
    G('p20b', 'toit', 'RAYAN', 'sourireTriste', 'calme', "Je sais ce que ça fait. Moi aussi, j'y ai cru.", '[gentle]'),
    G('p21', 'toit', 'YANIS', 'sombre', 'tension', "Qu'est-ce que tu veux que je fasse ?", '[low, decided]'),
    G('p22', 'toit', 'RAYAN', 'ruse', 'tension', "Samedi, quand Victor parlera… tu laisses tourner la caméra. Et le micro.", '[conspiratorial]', cadrage='contre'),
    S('p23', 'toit', 'famille', V('YANIS', "Comme avant, frère ?", '[warm, emotional]'), [[0, 540, 1060, 1.2], [3.5, 540, 1040, 1.35]],
      [A('RAYAN', 'joie', 400, 1810, pose='repos', regard=1, contacts=[dict(de=.6, a=9, vers='YANIS', ou='epaule', main='g')]), A('YANIS', 'sourireTriste', 680, 1800, pose='presente', regard=-1)]),
    G('p23b', 'toit', 'RAYAN', 'joie', 'famille', "Comme avant.", '[warm, smiling]', pad=.6),
    dict(id='p24', plan='sms', ambiance='tension', duree=5.6, heure='23:31', date='jeudi 12 décembre', expediteur='Numéro inconnu',
         sfx=[dict(nom='vibre', a=.6), dict(nom='vibre', a=1.4)], message="Ton plan est fou.\nJe serai là samedi.\nAvec le carnet.", signature='— L.'),
    S('p25', 'chambre', 'calme', V('RAYAN', "Pour la première fois, on avait un plan. Léa, Yanis et moi. Trois contre le Cercle.", '[hopeful inner voice]', True), [[0, 540, 1060, 1.1], [5, 540, 1020, 1.25]],
      [A('RAYAN', 'determine', 540, 1810, pose='poingLeve', regard=1)]),
    S('p26', 'rue', 'menace', V('RAYAN', "Ce que je ne savais pas… c'est où Yanis est allé, ce soir-là.", '[ominous inner voice]', True), [[0, 540, 1040, 1.1], [5, 640, 1020, 1.3]],
      [A('YANIS', 'sombre', -120, 1800, pistes=[[0, 'marche', [1200, 1800], 200]], regard=1, orients=[[0, 'profil']])], effet='ombre'),
    S('p27', 'seminaire', 'menace', V('YANIS', "Patron. Il faut que je vous parle.", '[low, serious]'), [[0, 640, 1080, 1.05], [4, 700, 1020, 1.25]],
      [A('YANIS', 'sombre', -120, 1800, pistes=[[0, 'marche', [400, 1800], 240, 'mainsPoches']], regard=1), A('VICTOR', 'neutre', 800, 1740, pose='brasCroises', regard=-1)]),
    G('p28', 'seminaire', 'YANIS', 'sombre', 'choc', "Rayan prépare un piège. Pour samedi.", '[cold, quiet]', effet='focus', onomato='ドン', sfx=IMPACT(.2), pad=.8),
    G('p29', 'seminaire', 'VICTOR', 'ruse', 'menace', "Je sais. Merci, Yanis.", '[calm, amused]'),
    G('p30', 'seminaire', 'VICTOR', 'charme', 'menace', "Tu as bien fait de revenir à la maison… mon fils.", '[warm, poisonous]', effet='focus', onomato='ゴゴゴ', final=True, pad=2.4),
    FIN('p31'),
    ])

def ep09():
    return dict(serie='LE MANIPULATEUR', numero=9, titre='Le Cercle', suivant='Épisode 10 : Le Manipulateur', rythme=1.18, plans=[
    S('p01', 'cuisineSol', 'famille', V('INES', "Ramène maman avant minuit ! Sinon elle se transforme en citrouille !", '[cheeky, cheerful]'), [[0, 560, 1080, 1.05], [5, 560, 1040, 1.15]],
      [A('RAYAN', 'sourireTriste', 360, 1810, pose='mainsPoches', regard=1), A('NADIA', 'inquiet', 640, 1790, pose='repos', regard=-1), A('INES', 'joie', 860, 1860, pose='indexLeve', regard=-1)]),
    G('p02', 'cuisine', 'NADIA', 'inquiet', 'calme', "Tu es sûr de toi, Rayan ? On peut encore rester ici.", '[worried, soft]'),
    G('p02b', 'cuisine', 'RAYAN', 'determine', 'tension', "Ce soir, maman, c'est lui qui tombe. Pas nous.", '[firm, quiet]', effet='focus'),
    TITRE('p03'),
    S('p04', 'seminaire', 'seminaire', V('RAYAN', "Trois cents invités. Des costumes, du champagne… et tout le monde regardait Victor comme un dieu.", '[inner voice, tense]', True), [[0, 540, 900, 1.0], [6, 640, 1000, 1.3]],
      [A('VICTOR', 'joie', 700, 1740, pose='brasLeves', regard=-1)], sfx=[dict(nom='applaudissements', a=.5)]),
    S('p05', 'seminaire', 'seminaire', V('VICTOR', "Nadia ! Rayan ! Ma famille préférée ! Entrez, entrez !", '[warm, loud, welcoming]'), [[0, 600, 1080, 1.05], [4, 640, 1040, 1.2]],
      [A('RAYAN', 'neutre', 300, 1810, pose='mainsPoches', regard=1), A('NADIA', 'inquiet', 520, 1790, pose='repos', regard=1), A('VICTOR', 'joie', 1200, 1740, pistes=[[0, 'marche', [820, 1740], 300, 'brasOuverts']], regard=-1)]),
    G('p05b', 'seminaire', 'VICTOR', 'charme', 'menace', "Et la petite Inès n'est pas venue ? Quel dommage.", '[smooth, quietly menacing]'),
    G('p05c', 'seminaire', 'RAYAN', 'sombre', 'tension', "Il connaissait même le prénom de ma sœur.", '[inner voice, cold anger]', True),
    G('p06', 'seminaire', 'NADIA', 'sourireTriste', 'tension', "Ma mère tremblait. Mais elle souriait. Exactement comme on l'avait répété.", '[inner voice]', True),
    G('p07', 'seminaire', 'RAYAN', 'ruse', 'tension', "Régie prête. Caméra prête. Micro prêt. On attend ton signal, frère.", '[whispering, earpiece]', True, qui='YANIS'),
    G('p08', 'seminaire', 'RAYAN', 'joie', 'tension', "Tout se passait exactement comme prévu. Trop bien, peut-être.", '[inner voice, confident]', True),
    S('p09', 'seminaire', 'tension', V('LEA', "Ferrand est trop calme. Ça ne me plaît pas.", '[low, nervous]'), [[0, 560, 1080, 1.15], [4, 560, 1040, 1.3]],
      [A('RAYAN', 'neutre', 380, 1810, pose='mainsPoches', regard=1), A('LEA', 'inquiet', 1200, 1770, pistes=[[0, 'marche', [700, 1770], 320, 'brasCroises']], regard=-1, sac=True)]),
    G('p10', 'seminaire', 'RAYAN', 'sceptique', 'tension', "Tu vois des pièges partout, Léa.", '[dismissive, smiling]'),
    G('p11', 'seminaire', 'LEA', 'sombre', 'menace', "Et toi, tu n'en vois aucun.", '[cold, serious]', cadrage='contre', onomato='キッ'),
    G('p11b', 'seminaire', 'LEA', 'determine', 'tension', "Le carnet est dans mon sac. Si ça tourne mal… tu cours. Tu ne te retournes pas.", '[urgent whisper]'),
    G('p11c', 'seminaire', 'RAYAN', 'determine', 'tension', "Ce soir, on le fait tomber. Toi, moi et Yanis.", '[confident]'),
    G('p11d', 'seminaire', 'LEA', 'sourireTriste', 'calme', "J'espère que tu as raison. Pour une fois, je l'espère vraiment.", '[soft, worried]'),
    P('p12', 'tension', V('RAYAN', "Il y avait des signes. Yanis qui fuyait mon regard. Victor qui ne posait aucune question. Je ne les ai pas vus. Je ne voulais pas les voir.", '[inner voice, regretful]', True), [
        C(H3[0], 0, 'seminaire', [[0, 540, 980, 2.2]], [A('YANIS', 'sombre', 540, 1800, orients=[[0, 'profil']])], dx=-1),
        C(H3[1], 1.8, 'seminaire', [[0, 540, 960, 2.3]], [A('VICTOR', 'ruse', 540, 1740, pose='mainsPoches')], dx=1),
        C(H3[2], 3.8, 'seminaire', [[0, 540, 980, 2.3]], [A('RAYAN', 'joie', 540, 1800)], dy=1)]),
    dict(id='p13', plan='technique', ambiance='calme', numero=9, nom='LE BIAIS DE CONFIRMATION', illustration='loupe', pad=1.4,
         points=["On remarque ce qui confirme ce qu'on croit déjà.", "Le reste, on l'oublie, on l'excuse… ou on ne le voit même pas.", "Se protéger : chercher exprès ce qui pourrait nous donner tort."],
         voix=V('RAYAN', "Ça s'appelle le biais de confirmation. Quand on croit déjà savoir, on ne voit que ce qui nous donne raison. Le reste… on ne le voit pas.", '[calm, explanatory]', True)),
    S('p14', 'seminaire', 'seminaire', V('VICTOR', "Mes amis ! Ce soir, je veux vous présenter mon meilleur élève. Rayan !", '[loud, charismatic, on stage]'), [[0, 540, 960, 1.2], [5, 540, 940, 1.45]],
      [A('VICTOR', 'joie', 540, 1740, pose='brasOuverts')], sfx=[dict(nom='applaudissements', a=3.0)]),
    S('p15', 'seminaire', 'menace', V('VICTOR', "Souris. Ta mère te regarde.", '[whispering, cold]'), [[0, 600, 1040, 1.3], [3.5, 620, 1000, 1.55]],
      [A('RAYAN', 'inquiet', 420, 1800, pose='mainsPoches', regard=1), A('VICTOR', 'charme', 720, 1740, pose='repos', regard=-1, contacts=[dict(de=.2, a=9, vers='RAYAN', ou='epaule', main='d')])]),
    G('p16', 'seminaire', 'RAYAN', 'inquiet', 'menace', "Sa main sur mon épaule pesait une tonne.", '[inner voice, tense]', True),
    G('p17', 'seminaire', 'VICTOR', 'charme', 'seminaire', "Raconte-leur, Rayan. Comment le Cercle a changé ta vie.", '[warm, theatrical]'),
    G('p18', 'seminaire', 'RAYAN', 'determine', 'tension', "Avec plaisir. Le Cercle, c'est…", '[confident, loud]', sfx=[dict(nom='glitch', a=2.0)]),
    G('p19', 'seminaire', 'RAYAN', 'choc', 'choc', "Le micro était coupé. L'écran, tout noir. Et Yanis… avait disparu de la régie.", '[inner voice, panicking]', True, effet='focus', onomato='ドン', sfx=IMPACT()),
    G('p19b', 'seminaire', 'FERRAND', 'ruse', 'menace', "On cherche quelqu'un, ambassadeur ?", '[mocking, cold]', cadrage='contre'),
    S('p20', 'seminaire', 'menace', V('VICTOR', "Bien joué, Rayan. Vraiment. Mais tu as oublié une chose : ici, c'est chez moi.", '[calm, amused, cold]'), [[0, 640, 1060, 1.05], [5, 680, 1020, 1.25]],
      [A('RAYAN', 'choc', 260, 1810, pose='recule', regard=1), A('NADIA', 'inquiet', 520, 1790, pose='mainsBouche', regard=-1), A('FERRAND', 'ruse', 700, 1790, pose='repos', regard=-1, contacts=[dict(de=0, a=9, vers='NADIA', ou='epaule', main='d')]),
       A('VICTOR', 'ruse', 920, 1740, pose='mainsPoches', regard=-1)], effet='ombre'),
    G('p21', 'seminaire', 'NADIA', 'triste', 'menace', "Rayan… Je suis désolée.", '[scared, whisper]'),
    G('p22', 'seminaire', 'VICTOR', 'ruse', 'menace', "Tu appelles Léa. Elle apporte le carnet. Sinon, ta mère rentre à pied… si elle rentre.", '[slow, soft, deadly]', effet='focus', onomato='ゴゴゴ'),
    S('p23', 'seminaire', 'tension', V('RAYAN', "Yanis… Dis-moi que ce n'est pas vrai.", '[broken, pleading]'), [[0, 600, 1060, 1.15], [4, 620, 1020, 1.35]],
      [A('RAYAN', 'triste', 380, 1810, pose='brasOuverts', regard=1), A('YANIS', 'sombre', 1200, 1800, pistes=[[0, 'marche', [740, 1800], 240, 'mainsPoches']], regard=-1)]),
    G('p24', 'seminaire', 'YANIS', 'sombre', 'choc', "Désolé, frère.", '[cold, quiet]', cadrage='contre', effet='focus', onomato='ドン', sfx=IMPACT(.3), pad=1.0),
    G('p24b', 'seminaire', 'YANIS', 'sombre', 'menace', "Le patron m'a fait une meilleure offre. Il paraît que je suis de la famille.", '[cold, flat]'),
    G('p25', 'seminaire', 'RAYAN', 'honte', 'calme', "Le biais de confirmation. Je voulais tellement retrouver mon ami… que je n'ai vu que ce qui m'arrangeait.", '[inner voice, devastated]', True),
    G('p26', 'seminaire', 'VICTOR', 'charme', 'menace', "Tu sais qui m'a parlé de toi, la première fois ? Qui t'a amené à mon séminaire ?", '[soft, amused]'),
    G('p27', 'seminaire', 'RAYAN', 'choc', 'menace', "Yanis…", '[whisper, realizing]'),
    G('p28', 'seminaire', 'VICTOR', 'ruse', 'menace', "C'est moi qui lui ai demandé. De t'amener toi. Pas un autre.", '[slow, cold]'),
    G('p28b', 'seminaire', 'RAYAN', 'choc', 'menace', "Moi ? Pourquoi moi ?", '[shocked whisper]'),
    G('p29', 'seminaire', 'VICTOR', 'ruse', 'menace', "Tu crois que c'est toi qui m'as trouvé, Rayan ? C'est moi qui t'ai choisi.", '[slow, triumphant, deadly]', effet='focus', onomato='ゴゴゴ', final=True, pad=2.4),
    FIN('p30'),
    ])

EPISODES = {7: ep07, 8: ep08, 9: ep09}
if __name__ == '__main__':
    for n in sys.argv[1:]:
        s = EPISODES[int(n)](); d = Path(f'le_manipulateur/ep{int(n):02d}'); d.mkdir(parents=True, exist_ok=True)
        f = d / 'script.json'
        if f.exists():  # garde le récap déjà inséré
            old = json.load(open(f)); s['plans'] = [p for p in old['plans'] if p.get('recap')] + s['plans']
        json.dump(s, open(f, 'w'), ensure_ascii=False, indent=1); print(f, len(s['plans']), 'plans')
