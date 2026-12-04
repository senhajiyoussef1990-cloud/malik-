"""Écrit le script.json des épisodes de « 30 jours » : python3 outils/trente_jours.py 1"""
import json, sys
from pathlib import Path
V = lambda perso, texte, jeu, off=False: dict(perso=perso, texte=texte, jeu=jeu, **({'off': True} if off else {}))
A = lambda perso, expr, x, y, **k: dict(perso=perso, expr=expr, x=x, y=y, **k)
def G(id, decor, perso, expr, amb, texte, jeu, off=False, qui=None, **k):
    return dict(id=id, plan='gros', decor=decor, perso=perso, expr=expr, ambiance=amb, voix=V(qui or (perso if not off else 'NOAH'), texte, jeu, off), **k)
S = lambda id, decor, amb, voix, cam, acteurs, **k: dict(id=id, plan='scene', decor=decor, ambiance=amb, voix=voix, cam=cam, acteurs=acteurs, **k)
SMS = lambda id, heure, date, message, signature, fond='chambre', amb='menace', d=6.0: dict(id=id, plan='sms', ambiance=amb, duree=d, heure=heure, date=date, expediteur='Numéro masqué', fond=fond, message=message, signature=signature, sfx=[dict(nom='vibre', a=.6), dict(nom='vibre', a=1.4)])
TITRE = lambda id, jour: dict(id=id, plan='titre', jour=jour, duree=3.4, ambiance='choc', sfx=[dict(nom='impact', a=1.0)])
FIN = lambda id, perso, expr, jour: dict(id=id, plan='fin', duree=5, ambiance='fin', perso=perso, expr=expr, grand=f'J-{jour}', appel='Abonne-toi à PsychoSaga pour suivre le compte à rebours', sfx=[dict(nom='impact', a=0)])
IMPACT = lambda a=0: [dict(nom='impact', a=a)]
DEUX = [[0, 540, 1060, 1.15], [4.5, 540, 1020, 1.3]]

def ep01():
    return dict(serie='30 JOURS', numero=1, titre='J-30', suivant='Demain · Épisode 2 : J-29', rythme=1.12, plans=[
    S('p01', 'chambre', 'menace', V('NOAH', "Trois heures douze du matin. Je ne dormais pas. Je ne dors jamais vraiment.", '[tired, quiet, narrating]', True),
      [[0, 540, 1040, 1.4], [5, 540, 1000, 1.7]], [A('NOAH', 'fatigue', 540, 1830, pose='regardeTel')]),
    SMS('p02', '03:12', 'lundi 15 décembre', "Dans 30 jours, quelqu'un de ta classe va disparaître.\nToi seul peux l'empêcher.\nNe le dis à personne.", 'J-30', d=9.5),
    G('p03', 'chambre', 'NOAH', 'choc', 'menace', "Une blague. Forcément une blague. Pourtant… je n'ai plus fermé l'œil.", '[inner voice, uneasy]', True, effet='focus', onomato='ドクン'),
    TITRE('p04', 30),
    S('p05', 'lycee', 'calme', V('SARAH', "Noah ! Encore une nuit blanche ? T'as une tête de zombie !", '[cheerful, teasing]'), DEUX,
      [A('NOAH', 'fatigue', 380, 1830, pose='mainsPoches', regard=1), A('SARAH', 'joie', 1180, 1810, pistes=[[0, 'course', [700, 1810], 520, 'brasOuverts']], regard=-1)]),
    G('p06', 'lycee', 'NOAH', 'fatigue', 'calme', "Ça va. J'ai juste… mal dormi.", '[tired, evasive]'),
    G('p07', 'lycee', 'SARAH', 'sceptique', 'calme', "Menteur. Tu me le diras, hein ? Je te connais par cœur.", '[warm, a little worried]', cadrage='contre'),
    G('p07b', 'lycee', 'NOAH', 'sombre', 'tension', "Sarah me croirait. Elle me croit toujours. Et si c'était justement elle… la prochaine ?", '[inner voice, worried]', True),
    S('p08', 'classe', 'calme', V('MOREL', "On se calme ! Je vous présente Jade. Elle arrive en cours d'année, alors soyez sympas.", '[tired teacher, kind]'), [[0, 600, 1060, 1.1], [5, 600, 1030, 1.2]],
      [A('MOREL', 'neutre', 760, 1790, pose='presente', regard=-1), A('JADE', 'neutre', 420, 1810, pose='mainsPoches', regard=1)]),
    G('p09', 'classe', 'JADE', 'neutre', 'tension', "En cours d'année. Le matin même où le message est arrivé.", '[inner voice, suspicious]', True),
    S('p10', 'classe', 'tension', V('JADE', "C'est libre ? Merci… Noah.", '[calm, soft, mysterious]'), DEUX,
      [A('NOAH', 'neutre', 360, 1830, pose='assis', regard=1), A('JADE', 'ruse', 720, 1810, pose='repos', regard=-1)]),
    G('p11', 'classe', 'NOAH', 'choc', 'tension', "Attends. Comment tu connais mon prénom ?", '[surprised, whisper]'),
    G('p12', 'classe', 'JADE', 'ruse', 'tension', "C'est écrit sur ta trousse.", '[amused, cool]', cadrage='contre', onomato='ニヤ'),
    G('p13', 'classe', 'THEO', 'excite', 'famille', "Bienvenue, la nouvelle ! T'es dans la meilleure classe du lycée. Enfin… la plus bruyante !", '[joking, loud, cheerful]', onomato='ワッ'),
    G('p14', 'classe', 'LUCAS', 'ruse', 'tension', "Ferme-la, Théo. Personne ne rit à tes blagues.", '[mocking, cold]', cadrage='contre'),
    G('p15', 'classe', 'THEO', 'joie', 'famille', "Toi non. Mais toi, tu ne souris jamais !", '[laughing it off, cheeky]'),
    G('p15b', 'classe', 'MOREL', 'sceptique', 'tension', "Lucas. Théo. Ça suffit. Ouvrez vos cahiers.", '[firm, weary]'),
    dict(G('p16', 'classe', 'ILYES', 'neutre', 'tension', "Toute la classe a ri. Sauf Ilyès. Lui, il ne rit jamais. Il regarde.", '[inner voice, slow]', True, effet='ombre'), voix=dict(perso='NOAH', texte="Toute la classe a ri. Sauf Ilyès. Lui, il ne rit jamais. Il regarde.", dit="Toute la classe a ri. Sauf Ilyèsse. Lui, il ne rit jamais. Il regarde.", jeu='[inner voice, slow]', off=True)),
    S('p17', 'couloir', 'menace', V('LUCAS', "Tu te crois drôle, devant la nouvelle ?", '[threatening, low]'), [[0, 540, 1050, 1.25], [4, 540, 1020, 1.45]],
      [A('THEO', 'inquiet', 340, 1830, pose='recule', regard=1), A('LUCAS', 'sombre', 700, 1810, pose='pointe', regard=-1)], sfx=[dict(nom='impact', a=.2)], onomato='ガン'),
    G('p18', 'couloir', 'THEO', 'sourireTriste', 'menace', "Relax, Lucas… C'était pour rire.", '[nervous laugh, quiet]'),
    S('p19', 'couloir', 'tension', V('NOAH', "Trente élèves dans le couloir. Trente témoins. Et personne n'a bougé. Moi non plus.", '[inner voice, ashamed]', True), [[0, 540, 1080, 1.0], [5, 540, 1060, 1.1]],
      [A('SARAH', 'inquiet', 150, 1860, pose='mainsBouche', regard=1), A('NOAH', 'honte', 360, 1880, pose='mainsPoches', regard=1), A('THEO', 'inquiet', 560, 1800, pose='teteBasse'),
       A('LUCAS', 'ruse', 760, 1800, pose='brasCroises', regard=-1), A('ILYES', 'neutre', 960, 1860, pose='mainsPoches', regard=-1)]),
    S('p19b', 'couloir', 'tension', V('FAURE', "Qu'est-ce qui se passe, ici ? Tout le monde en cours. Maintenant.", '[stern, cold, authoritative]'), [[0, 540, 1060, 1.1], [4, 540, 1030, 1.25]],
      [A('FAURE', 'sceptique', 1200, 1800, pistes=[[0, 'marche', [720, 1800], 300, 'repos']], regard=-1), A('LUCAS', 'neutre', 380, 1810, pose='mainsPoches', regard=1)]),
    G('p19c', 'couloir', 'FAURE', 'sceptique', 'menace', "Elle n'a rien vu. Ou elle n'a pas voulu voir.", '[inner voice, bitter]', True, cadrage='contre'),
    dict(id='p20', plan='technique', ambiance='calme', etiquette='PSYCHO', numero=1, nom="L'EFFET DU TÉMOIN", illustration='temoin', pad=1.2,
         points=["Plus il y a de témoins, moins chacun se sent responsable.", "Tout le monde attend que quelqu'un d'autre réagisse… et personne ne bouge.", "Pour le briser : agir le premier, ou désigner quelqu'un. « Toi, va chercher un adulte. »"],
         voix=V('NOAH', "Ça s'appelle l'effet du témoin. Plus on est nombreux à voir, moins chacun se sent obligé d'agir. Tout le monde attend… que quelqu'un d'autre le fasse.", '[calm, explanatory]', True)),
    S('p21', 'couloir', 'tension', V('NOAH', "Sarah… Il faut que je te montre un truc. Cette nuit, j'ai reçu…", '[hesitant, low]'), DEUX,
      [A('NOAH', 'inquiet', 380, 1830, pose='regardeTel', regard=1), A('SARAH', 'inquiet', 700, 1810, pose='repos', regard=-1)]),
    SMS('p22', '10:24', 'lundi 15 décembre', "J'ai dit : personne.\nJe te vois, Noah.", 'J-30', fond='couloir', d=8.0),
    G('p23', 'couloir', 'NOAH', 'choc', 'choc', "Il me voyait. Là. Maintenant. Quelqu'un dans ce couloir.", '[inner voice, scared, quick]', True, effet='focus', onomato='ドン', sfx=IMPACT()),
    dict(id='p24', plan='planche', ambiance='menace', voix=V('NOAH', "Jade, sur son téléphone. Ilyès, qui me fixait. Lucas… qui souriait.", '[inner voice, tense]', True), cases=[
        dict(poly=[[30, 140], [1050, 140], [1050, 680], [30, 780]], debut=0, scene=dict(decor='couloir', cam=[[0, 540, 980, 2.2]], acteurs=[A('JADE', 'neutre', 540, 1790, pose='regardeTel')]), dx=-1),
        dict(poly=[[30, 820], [1050, 720], [1050, 1260], [30, 1300]], debut=1.4, scene=dict(decor='couloir', cam=[[0, 540, 960, 2.4]], acteurs=[A('ILYES', 'sombre', 540, 1790)]), dx=1),
        dict(poly=[[30, 1340], [1050, 1300], [1050, 1880], [30, 1880]], debut=2.8, scene=dict(decor='couloir', cam=[[0, 540, 960, 2.4]], acteurs=[A('LUCAS', 'ruse', 540, 1790, pose='brasCroises')]), dy=1, focus=True)]),
    G('p25', 'couloir', 'SARAH', 'inquiet', 'tension', "Noah ? Tu voulais me montrer quoi ?", '[worried, gentle]'),
    G('p26', 'couloir', 'NOAH', 'sombre', 'tension', "Rien. Laisse tomber.", '[cold, scared]'),
    S('p27', 'toitNuit', 'menace', V('NOAH', "Le soir, j'ai regardé la photo de classe. Vingt-huit visages. L'un d'eux allait disparaître.", '[inner voice, quiet, heavy]', True),
      [[0, 540, 1040, 1.2], [5, 540, 1000, 1.45]], [A('NOAH', 'triste', 540, 1830, pose='regardeTel')]),
    dict(id='p28', plan='photo', fond='toitNuit', ambiance='menace', duree=5.0, legende='Terminale B — photo de classe', figee=1.0, sfx=[dict(nom='impact', a=1.0)],
         scene=dict(decor='lycee', cam=[[0, 540, 1080, 1.0]], acteurs=[A('LUCAS', 'ruse', 160, 1830, pose='brasCroises'), A('SARAH', 'joie', 330, 1850), A('NOAH', 'fatigue', 480, 1860, pose='mainsPoches'),
             A('THEO', 'joie', 630, 1850, pose='brasLeves'), A('JADE', 'neutre', 790, 1850, pose='mainsPoches'), A('ILYES', 'neutre', 950, 1840, pose='mainsPoches')])),
    G('p28b', 'toitNuit', 'NOAH', 'determine', 'tension', "Alors j'ai répondu. Trois mots : « Qui es-tu ? »", '[inner voice, determined]', True),
    SMS('p28c', '23:41', 'lundi 15 décembre', "Quelqu'un qui n'a pas su l'empêcher, la dernière fois.", '?', fond='toitNuit', d=9.0),
    G('p28d', 'toitNuit', 'NOAH', 'choc', 'menace', "La dernière fois ? Ça… ça s'était déjà produit ?", '[shocked, whisper]', effet='focus', onomato='ゾク'),
    SMS('p29', '23:59', 'lundi 15 décembre', "Indice n°1 :\ncelui qui va disparaître rit plus fort que tous les autres.", 'J-29', fond='toitNuit', d=9.5),
    G('p30', 'classe', 'THEO', 'joie', 'choc', "Plus fort que tous les autres… Théo ?", '[inner voice, shocked, whisper]', True, effet='focus', final=True, pad=2.2),
    FIN('p31', 'THEO', 'sourireTriste', 29),
    ])

EPISODES = {1: ep01}
if __name__ == '__main__':
    for n in sys.argv[1:]:
        ep = EPISODES[int(n)](); d = Path(__file__).resolve().parent.parent / 'trente_jours' / f'ep{int(n):02d}'; d.mkdir(parents=True, exist_ok=True)
        (d / 'script.json').write_text(json.dumps(ep, ensure_ascii=False, indent=1)); print('ok', d, len(ep['plans']), 'plans')
